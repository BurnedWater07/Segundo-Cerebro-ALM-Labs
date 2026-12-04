---
name: lgpd-audit
description: "Orquestre diagnóstico de privacidade em projeto novo, legado ou hibrido, ou triagem de incidente pessoal. Selecione os especialistas pela evidência, produza status e backlog e pause nos checkpoints."
---

# Auditoria LGPD e orquestracao

## Limites e autoridade

Consulte `AGENTS.md`, `governanca/regras.md`, `skills/README.md`, `skills/SKILLS-PARA-REVISAO.md` e `skills/lgpd/BASELINE.md` do Segundo Cérebro quando acessiveis; leia as regras do projeto e resolva as skills pelo indice canônico. Se faltarem, mantenha estes limites e registre a lacuna. Use somente acesso autorizado, dados sintéticos ou metadados sanitizados. Consulta não autoriza execução: sem instalacao, scripts importados, API externa, login, acesso a dados reais, escrita, migração, notificação, publicação ou produção sem autorização correspondente. Não registre PII, segredos ou logs brutos no Git, prompts, cards ou handoffs. Separe evidência, proposta e desconhecido. Verifique normas vigentes em fontes oficiais por meio autorizado e encaminhe decisões jurídicas ao controlador/encarregado/jurídico; sem fonte atual, marque pendente. Leia [referências e origem](references/fontes.md) quando houver decisão normativa ou adaptacao do upstream.

## Entradas

Objetivo, projeto e revisão, escopo autorizado, mapa de dados existente, papel do agente de tratamento, regime ATPP a validar, fase e incidente ativo.

## Procedimento

1. Se houver incidente suspeito ou ativo, priorize `lgpd-incident-response` e `incident-response` de seguranca; registre ciencia e escale imediatamente ao controlador. Não aguarde inventario completo nem execute contenção sem autoridade.
2. Sem incidente, classifique A (novo), B (legado) ou C (hibrido); identifique controlador/operador por atividade e avalie regime ATPP e menores, sem presumir dispensa. B/C: acione `lgpd-legacy-retrofit` para discovery e gaps antes de remediar.
3. A/B/C: mapa preliminar -> base legal -> canal/encarregado -> fornecedores, DPA e transferências quando aplicáveis. Valide a aplicabilidade de ECA Digital no mapa; aplique controles etarios antes de projetar consentimento quando pertinente. Priorize controles conforme risco: consentimento, criptografia, trilhas, retenção, anonimização, direitos e preparação a incidentes. Consolide ROPA, avalie RIPD e gere aviso de privacidade; não trate todas as skills como obrigatórias em toda tarefa.
4. Apresente plano e checkpoints: discovery/gaps, escolhas jurídicas (base legal, ATPP, terceiros/transferências, retenção), ROPA/RIPD, política e comunicacoes. Separe proposta de decisão aprovada. Modele trabalho técnico e jurídico fora do repositório. Leia apenas a proxima skill necessária; consulte o indice da categoria se disponivel.
5. Consolide os artefatos sanitizados em `.lgpd/` do projeto somente se autorizado, ou entregue minuta. Use a fila oficial do MultiAgent V3; `gaps.md` e `STATUS.md` referenciam tarefas, não criam um segundo Kanban. Pare antes de alteração de código, publicação ou envio externo até aprovação especifica.

## Entrega e critério de conclusão

`STATUS.md` com escopo, evidências, regime declarado, etapas, checkpoints, bloqueios e próximos passos; `gaps.md` priorizado por risco, dono e aceite. Não certifique conformidade integral.

## Roteamento

Maestro; todos os demais somente sob demanda.

