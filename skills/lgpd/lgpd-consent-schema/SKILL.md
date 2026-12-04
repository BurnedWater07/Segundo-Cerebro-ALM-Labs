---
name: lgpd-consent-schema
description: "Projete registro de consentimento verificavel, granular, versionado e revogavel quando a base legal aprovada for consentimento."
---

# Registro e revogação de consentimento

## Limites e autoridade

Consulte `AGENTS.md`, `governanca/regras.md`, `skills/README.md`, `skills/SKILLS-PARA-REVISAO.md` e `skills/lgpd/BASELINE.md` do Segundo Cérebro quando acessiveis; leia as regras do projeto e resolva as skills pelo indice canônico. Se faltarem, mantenha estes limites e registre a lacuna. Use somente acesso autorizado, dados sintéticos ou metadados sanitizados. Consulta não autoriza execução: sem instalacao, scripts importados, API externa, login, acesso a dados reais, escrita, migração, notificação, publicação ou produção sem autorização correspondente. Não registre PII, segredos ou logs brutos no Git, prompts, cards ou handoffs. Separe evidência, proposta e desconhecido. Verifique normas vigentes em fontes oficiais por meio autorizado e encaminhe decisões jurídicas ao controlador/encarregado/jurídico; sem fonte atual, marque pendente. Leia [referências e origem](references/fontes.md) quando houver decisão normativa ou adaptacao do upstream.

## Entradas

Finalidades e bases aprovadas, UX, versões de aviso, requisitos de menores, modelo de dados.

## Procedimento

1. Separe finalidades; consentimento livre, informado e inequivoco, sem condicionar servico a tratamento desnecessario. Não registre falso consentimento para execução de contrato ou obrigação legal.
2. Proponha eventos append-only de concessao, revogação, substituicao quando aplicável e expiracao, com tenant/titular pseudonimizado, finalidade, versão, origem, timestamp e referência causal. Minimize identificadores; proteja o acesso e defina retenção da prova.
3. Em PostgreSQL/Supabase, avalie constraints, transação, concorrencia, idempotencia, roles, RLS e permissões para escrita; estado efetivo deriva de eventos ordenados. Append-only não equivale a retenção infinita. Evite exigir Prisma se projeto usa SQL/Supabase nativo.
4. Especifique testes sintéticos: conceder/revogar/reconceder, concorrencia, isolamento, mudanca material de finalidade, revogação refletida em jobs/cookies e menores quando aplicável. Não copie trigger SQL upstream nem aplique migration automaticamente.
5. Entregue proposta de schema e UX; revisão jurídica e `database-security` antes de implementacao autorizada.

## Entrega e critério de conclusão

`.lgpd/consent/spec.md` e casos de teste; diff de migration somente se solicitado/aprovado.

## Roteamento

Legal-basis antes; DSAR, retenção e ECA Digital conforme caso.

