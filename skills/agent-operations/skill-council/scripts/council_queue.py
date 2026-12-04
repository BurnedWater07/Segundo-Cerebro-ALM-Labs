#!/usr/bin/env python3
"""ALMI council inbox and read-only cron gate. Local state only, no network/LLM."""
import argparse
import datetime as dt
import hashlib
import json
import os
import pathlib
import re
import sqlite3
import sys
import uuid

SCHEMA = '''
CREATE TABLE IF NOT EXISTS candidates (
 id TEXT PRIMARY KEY, topic TEXT NOT NULL, revision TEXT NOT NULL,
 source TEXT NOT NULL, kind TEXT NOT NULL, summary TEXT NOT NULL,
 evidence TEXT NOT NULL, priority INTEGER NOT NULL CHECK(priority BETWEEN 0 AND 2),
 created TEXT NOT NULL, state TEXT NOT NULL DEFAULT 'pending',
 meeting TEXT, disposition TEXT, reviewed TEXT,
 UNIQUE(topic, revision)
);
CREATE TABLE IF NOT EXISTS meetings (
 id TEXT PRIMARY KEY, created TEXT NOT NULL, state TEXT NOT NULL,
 base TEXT NOT NULL, closed TEXT
);
CREATE UNIQUE INDEX IF NOT EXISTS one_active_meeting ON meetings(state) WHERE state='active';
'''
KINDS = ('new', 'improve', 'consolidate', 'restrict', 'historical-review', 'recheck')
OUTCOMES = ('keep', 'published', 'rejected', 'deferred', 'local-only', 'redirect', 'blocked')

def now():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')

def emit(obj):
    print(json.dumps(obj, ensure_ascii=False, sort_keys=True))

def safe_text(value, limit):
    if not value.strip() or len(value) > limit or any(ord(c) < 32 for c in value):
        raise ValueError('invalid or oversized field')
    return value.strip()

def connect(path, read_only=False):
    if not path.is_file():
        raise ValueError('inbox missing: operator must initialize first')
    if path.is_symlink():
        raise ValueError('inbox must not be a symlink')
    db = sqlite3.connect(path.as_uri() + '?mode=ro' if read_only else str(path),
                         uri=read_only, timeout=5, isolation_level=None)
    db.row_factory = sqlite3.Row
    return db

def init(path):
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    if path.is_symlink():
        raise ValueError('inbox must not be a symlink')
    with sqlite3.connect(str(path), timeout=5) as db:
        db.executescript(SCHEMA)
    emit({'initialized': True})

def current(db):
    return db.execute("SELECT id, base FROM meetings WHERE state='active'").fetchone()

def preflight(db):
    active = current(db)
    n = db.execute("SELECT count(*) FROM candidates WHERE state='pending'").fetchone()[0]
    # Do not consume triggers at preflight. Claim only inside the agent run.
    emit({'wakeAgent': bool(n and active is None), 'context': {
        'pending': n, 'active_meeting': active['id'] if active else None}})

def add(db, a):
    topic = safe_text(a.topic, 160).lower()
    if not re.fullmatch(r'[a-z0-9][a-z0-9._:/-]{0,159}', topic):
        raise ValueError('topic must be an opaque/canonical identifier, not raw content')
    revision = a.revision.lower()
    if not re.fullmatch(r'[0-9a-f]{64}', revision):
        raise ValueError('revision must be a SHA-256 of sanitized material/evidence')
    summary, evidence = safe_text(a.summary, 500), safe_text(a.evidence, 300)
    cid = hashlib.sha256((topic+'\0'+revision).encode()).hexdigest()[:24]
    db.execute('BEGIN IMMEDIATE')
    row = db.execute('SELECT id,state FROM candidates WHERE topic=? AND revision=?', (topic, revision)).fetchone()
    if row:
        db.commit(); emit({'id':row['id'],'state':row['state'],'duplicate':True}); return
    db.execute('INSERT INTO candidates(id,topic,revision,source,kind,summary,evidence,priority,created) VALUES(?,?,?,?,?,?,?,?,?)',
               (cid,topic,revision,a.source,a.kind,summary,evidence,a.priority,now()))
    db.commit(); emit({'id':cid,'state':'pending','duplicate':False})

def claim(db, a):
    if not re.fullmatch(r'[0-9a-f]{40}|[0-9a-f]{64}', a.base):
        raise ValueError('base must be a complete Git object id')
    db.execute('BEGIN IMMEDIATE')
    existing = current(db)
    if existing:
        db.commit(); emit({'claimed':False,'active_meeting':existing['id']}); return
    # Reserve one seat for accumulated learning so a constant stream of new work cannot starve it.
    rows = db.execute("SELECT * FROM candidates WHERE state='pending' ORDER BY priority DESC, created, id LIMIT ?",(a.limit,)).fetchall()
    historical = db.execute("SELECT * FROM candidates WHERE state='pending' AND kind IN ('historical-review','recheck') ORDER BY priority DESC, created, id LIMIT 1").fetchone()
    if historical and a.limit >= 2 and not any(r['kind'] in ('historical-review','recheck') for r in rows):
        rows = rows[:a.limit-1] + [historical]
    if not rows:
        db.commit(); emit({'claimed':False,'reason':'empty'}); return
    mid = 'SC-'+dt.date.today().isoformat()+'-'+uuid.uuid4().hex[:12]
    db.execute("INSERT INTO meetings(id,created,state,base) VALUES(?,?,'active',?)",(mid,now(),a.base))
    db.executemany("UPDATE candidates SET state='claimed',meeting=? WHERE id=? AND state='pending'", [(mid,r['id']) for r in rows])
    db.commit(); emit({'claimed':True,'meeting':mid,'base':a.base,'candidates':[dict(r) for r in rows]})

def status(db, a):
    active = current(db)
    counts = {r['state']:r['n'] for r in db.execute('SELECT state,count(*) n FROM candidates GROUP BY state')}
    out={'active':dict(active) if active else None,'counts':counts}
    if a.meeting:
        meeting = db.execute('SELECT * FROM meetings WHERE id=?',(a.meeting,)).fetchone()
        if not meeting: raise ValueError('unknown meeting')
        out['meeting']=dict(meeting)
        out['candidates']=[dict(r) for r in db.execute('SELECT * FROM candidates WHERE meeting=? ORDER BY id',(a.meeting,))]
    emit(out)

def close(db, a):
    # This records disposition, not approval or actual publication proof.
    decisions={}
    for item in a.result:
        cid, sep, value=item.partition('=')
        if not sep or value not in OUTCOMES or cid in decisions: raise ValueError('invalid result; use ID=disposition')
        decisions[cid]=value
    db.execute('BEGIN IMMEDIATE')
    active=current(db)
    if not active or active['id']!=a.meeting: raise ValueError('meeting is not active')
    ids={r[0] for r in db.execute("SELECT id FROM candidates WHERE meeting=? AND state='claimed'",(a.meeting,))}
    if not ids or ids!=set(decisions): raise ValueError('must account for every claimed candidate exactly once')
    # A blocked meeting remains active until the operator resolves/closes it.
    if 'blocked' in decisions.values() and not a.resolve_blocked:
        raise ValueError('blocked disposition requires explicit operator resolution')
    db.executemany("UPDATE candidates SET state='closed',disposition=?,reviewed=? WHERE id=?", [(v,now(),k) for k,v in decisions.items()])
    db.execute("UPDATE meetings SET state='closed',closed=? WHERE id=?",(now(),a.meeting))
    db.commit(); emit({'closed':a.meeting,'results':decisions})

def main():
    os.umask(0o077)
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--db', default=os.environ.get('ALMI_COUNCIL_DB'), help='explicit operator-configured private database path')
    s=p.add_subparsers(dest='cmd')
    s.add_parser('init'); s.add_parser('preflight')
    a=s.add_parser('add'); a.add_argument('--topic',required=True); a.add_argument('--revision',required=True); a.add_argument('--source',choices=['hermes','codex','operator'],required=True); a.add_argument('--kind',choices=KINDS,required=True); a.add_argument('--summary',required=True); a.add_argument('--evidence',required=True); a.add_argument('--priority',type=int,choices=[0,1,2],default=1)
    c=s.add_parser('claim'); c.add_argument('--base',required=True); c.add_argument('--limit',type=int,choices=[1,2,3],default=3)
    st=s.add_parser('status'); st.add_argument('--meeting')
    z=s.add_parser('close'); z.add_argument('--meeting',required=True); z.add_argument('--result',action='append',required=True); z.add_argument('--resolve-blocked',action='store_true')
    a=p.parse_args(); cmd=a.cmd or 'preflight'
    if not a.db: p.error('--db or ALMI_COUNCIL_DB must be set by operator')
    path=pathlib.Path(a.db).expanduser().absolute()
    try:
        if cmd=='init': init(path); return 0
        db=connect(path, cmd in ('preflight','status'))
        try:
            if cmd=='preflight': preflight(db)
            elif cmd=='add': add(db,a)
            elif cmd=='claim': claim(db,a)
            elif cmd=='status': status(db,a)
            elif cmd=='close': close(db,a)
        finally: db.close()
        return 0
    except (OSError, ValueError, sqlite3.Error) as exc:
        print('Council queue error: '+str(exc),file=sys.stderr)
        if cmd=='preflight': emit({'wakeAgent':False,'error':'inbox unavailable; operator check required'})
        return 1

if __name__=='__main__': sys.exit(main())
