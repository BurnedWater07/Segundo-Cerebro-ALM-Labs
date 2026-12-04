#!/usr/bin/env python3
"""Check exact approved Git snapshot. Does not authenticate, publish or merge."""
import argparse
import json
import os
import pathlib
import re
import subprocess
import sys

REPO='BurnedWater07/Segundo-Cerebro-ALM-Labs'
PROTECTED=('skills/agent-operations/skill-council/',
           'skills/agent-operations/hermes-skill-management/',
           'skills/agent-operations/skill-promotion/',
           'skills/documentation/library-governance/',
           'skills/security/agent-security/')

def verify(repo, manifest, current_base):
    if set(manifest)!={'repository_full_name','round_id','base','head','tree','paths','operation'}:
        raise ValueError('unexpected manifest fields')
    if manifest['repository_full_name']!=REPO or manifest['operation'] not in ('pr','pr-and-merge') or not isinstance(manifest['round_id'],str) or not manifest['round_id'].strip():
        raise ValueError('wrong repository, operation or meeting')
    for key in ('base','head','tree'):
        if not isinstance(manifest[key],str) or not re.fullmatch(r'[0-9a-f]{40}|[0-9a-f]{64}',manifest[key]): raise ValueError('complete object ids required')
    base,head,tree=(manifest[k] for k in ('base','head','tree'))
    if base!=current_base: raise ValueError('remote base differs from approved base')
    env=os.environ.copy(); env['GIT_NO_REPLACE_OBJECTS']='1'; env['GIT_OPTIONAL_LOCKS']='0'; env['GIT_TERMINAL_PROMPT']='0'
    for k in ('GIT_DIR','GIT_WORK_TREE','GIT_INDEX_FILE','GIT_OBJECT_DIRECTORY','GIT_ALTERNATE_OBJECT_DIRECTORIES','GIT_CONFIG','GIT_CONFIG_COUNT','GIT_CONFIG_PARAMETERS','GIT_NAMESPACE','GIT_COMMON_DIR'):
        env.pop(k,None)
    def git(*args):
        r=subprocess.run(['git','-C',str(repo),'-c','core.fsmonitor=false','-c','core.hooksPath=/dev/null','-c','core.quotePath=false',*args],env=env,check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=30)
        return r.stdout
    if git('rev-parse','HEAD').decode().strip()!=head: raise ValueError('HEAD differs from approved commit')
    if git('rev-list','--parents','-n','1',head).decode().split()!=[head,base]: raise ValueError('head must be one commit directly on approved base')
    if git('rev-parse',head+'^{tree}').decode().strip()!=tree: raise ValueError('tree mismatch')
    if git('status','--porcelain=v1','-z','--untracked-files=all','--ignore-submodules=none'): raise ValueError('checkout not clean')
    raw=git('diff-tree','--no-commit-id','--no-renames','--raw','-r','-z',base,head).split(b'\0')
    if raw[-1]!=b'': raise ValueError('invalid diff output')
    raw.pop(); changed=[]
    if len(raw)%2: raise ValueError('invalid diff records')
    for i in range(0,len(raw),2):
        meta,path=raw[i],raw[i+1].decode('utf-8','strict')
        fields=meta.decode('ascii').lstrip(':').split()
        if len(fields)!=5 or fields[0] not in ('000000','100644') or fields[1] not in ('000000','100644'): raise ValueError('nonregular or executable mode change: '+path)
        if not path.startswith('skills/') or any(path.startswith(p) for p in PROTECTED) or path=='skills/SKILLS-PARA-REVISAO.md' or '/scripts/' in path or not path.endswith(('.md','.yaml','.yml','.json','.csv','.txt')):
            raise ValueError('path requires separate operator review: '+path)
        changed.append(path)
    paths=manifest['paths']
    if not isinstance(paths,list) or not paths or not all(isinstance(p,str) for p in paths) or len(paths)!=len(set(paths)) or sorted(paths)!=sorted(changed): raise ValueError('changed path list differs from manifest')
    return {'verified':True,'repository_full_name':REPO,'round_id':manifest['round_id'],'base':base,'head':head,'tree':tree,'paths':sorted(changed),'operation':manifest['operation'],'warning':'mechanical verification only; operator must authenticate approval and remote state'}

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--repo',type=pathlib.Path,required=True); p.add_argument('--approval',type=pathlib.Path,required=True); p.add_argument('--current-base',required=True); a=p.parse_args()
    try:
        m=json.loads(a.approval.read_text(encoding='utf-8')); print(json.dumps(verify(a.repo,m,a.current_base),ensure_ascii=False)); return 0
    except (OSError, ValueError, TypeError, KeyError, UnicodeError, subprocess.SubprocessError) as exc:
        print('Release verification refused: '+str(exc),file=sys.stderr); return 1
if __name__=='__main__': sys.exit(main())
