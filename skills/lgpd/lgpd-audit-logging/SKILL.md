---
name: lgpd-audit-logging
description: "Projete registros de auditoria minimizados e detectaveis contra adulteracao para responsabilizacao e seguranca."
---

# Trilhas de auditoria de privacidade

## Limites e autoridade

Consulte `AGENTS.md`, `governanca/regras.md`, `skills/README.md`, `skills/SKILLS-PARA-REVISAO.md` e `skills/lgpd/BASELINE.md` do Segundo Cérebro quando acessiveis; leia as regras do projeto e resolva as skills pelo indice canônico. Se faltarem, mantenha estes limites e registre a lacuna. Use somente acesso autorizado, dados sintéticos ou metadados sanitizados. Consulta não autoriza execução: sem instalacao, scripts importados, API externa, login, acesso a dados reais, escrita, migração, notificação, publicação ou produção sem autorização correspondente. Não registre PII, segredos ou logs brutos no Git, prompts, cards ou handoffs. Separe evidência, proposta e desconhecido. Verifique normas vigentes em fontes oficiais por meio autorizado e encaminhe decisões jurídicas ao controlador/encarregado/jurídico; sem fonte atual, marque pendente. Leia [referências e origem](references/fontes.md) quando houver decisão normativa ou adaptacao do upstream.

## Entradas

Eventos relevantes, finalidade de auditoria, volume, acesso, retenção, arquitetura e riscos.

## Procedimento

1. Escolha eventos necessários (mudancas de acesso, exportacoes, revogacoes, operações administrativas), metadados minimos, tenant, ator pseudonimizado e correlacao. Não registre tokens, CPF, mensagens ou payloads completos.
2. Avalie integridade: roles de escrita/leitura separadas, ordenacao transacional e idempotencia, trilha de acesso. Hash chain, armazenamento WORM ou ancoragem independente são controles opcionais conforme risco; hash chain sem âncora/controle de acesso não prova imutabilidade. Não trate algoritmo como exigencia literal da LGPD.
3. Em PostgreSQL/Supabase, revise grants, RLS e privilegios administrativos. Em n8n/WAHA e Grafana, reduza payload, labels e retenção; restrinja consultas. Use controles existentes e defina prazo por finalidade, não cinco anos para todos os logs.
4. Especifique testes de acesso negado, integridade, concorrencia, redação, retenção e restauracao com dados sintéticos. Não aplique triggers, SQL ou servico externo automaticamente.

## Entrega e critério de conclusão

`.lgpd/security/audit-logging.md` com catalogo de eventos, controles, retenção e testes; gaps separados.

## Roteamento

blue-team-monitoring, database-security, retention-erasure.

