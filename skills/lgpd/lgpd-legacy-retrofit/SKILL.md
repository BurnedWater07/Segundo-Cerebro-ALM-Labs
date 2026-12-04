---
name: lgpd-legacy-retrofit
description: "Diagnostique lacunas técnicas e organizacionais de privacidade em sistemas existentes e priorize retrofit incremental."
---

# Adequação de sistemas legados

## Limites e autoridade

Consulte `AGENTS.md`, `governanca/regras.md`, `skills/README.md`, `skills/SKILLS-PARA-REVISAO.md` e `skills/lgpd/BASELINE.md` do Segundo Cérebro quando acessiveis; leia as regras do projeto e resolva as skills pelo indice canônico. Se faltarem, mantenha estes limites e registre a lacuna. Use somente acesso autorizado, dados sintéticos ou metadados sanitizados. Consulta não autoriza execução: sem instalacao, scripts importados, API externa, login, acesso a dados reais, escrita, migração, notificação, publicação ou produção sem autorização correspondente. Não registre PII, segredos ou logs brutos no Git, prompts, cards ou handoffs. Separe evidência, proposta e desconhecido. Verifique normas vigentes em fontes oficiais por meio autorizado e encaminhe decisões jurídicas ao controlador/encarregado/jurídico; sem fonte atual, marque pendente. Leia [referências e origem](references/fontes.md) quando houver decisão normativa ou adaptacao do upstream.

## Entradas

Repositório e revisão autorizados, contexto, inventario, evidências e restrições de produção.

## Procedimento

1. Leia regras e docs do projeto, fixe revisão e escopo. Inspecione schemas, migrations, rotas, SDKs, cookies, logs/configs sanitizados, workflows e manifests. Não acesse produção nem rode scripts ou scanners automaticamente.
2. Cruze achados com mapa, base, direitos, terceiros, retenção, incidentes, controles e transparência. Diferencie presente, parcial, ausente comprovado, não avaliado e não aplicável com justificativa; cite arquivo/linha ou evidência externa autorizada.
3. Classifique P0 risco critico (escalonamento imediato), P1 alto, P2 melhoria; descreva impacto, dono, estimativa, dependências, critério de aceite e reteste. Incidente ativo tem prioridade sobre retrofit.
4. Proponha etapas incrementais e reversiveis, com checkpoint antes de alterar; em sistema multiagente encaminhe a fila oficial, sem duplicar backlog. Se faltarem contratos ou configuração runtime, marque pendente, não declare conformidade.

## Entrega e critério de conclusão

`.lgpd/discovery.md` + `gaps.md` sanitizados, com evidências, plano priorizado e checkpoint.

## Roteamento

Audit pipeline B/C; stack-assessment para maturidade global.

