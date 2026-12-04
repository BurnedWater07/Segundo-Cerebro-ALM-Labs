---
name: lgpd-dpa
description: "Revise minutas de contratos de tratamento e responsabilidades, sem emitir parecer jurídico definitivo."
---

# Contratos e acordos de tratamento (DPA)

## Limites e autoridade

Consulte `AGENTS.md`, `governanca/regras.md`, `skills/README.md`, `skills/SKILLS-PARA-REVISAO.md` e `skills/lgpd/BASELINE.md` do Segundo Cérebro quando acessiveis; leia as regras do projeto e resolva as skills pelo indice canônico. Se faltarem, mantenha estes limites e registre a lacuna. Use somente acesso autorizado, dados sintéticos ou metadados sanitizados. Consulta não autoriza execução: sem instalacao, scripts importados, API externa, login, acesso a dados reais, escrita, migração, notificação, publicação ou produção sem autorização correspondente. Não registre PII, segredos ou logs brutos no Git, prompts, cards ou handoffs. Separe evidência, proposta e desconhecido. Verifique normas vigentes em fontes oficiais por meio autorizado e encaminhe decisões jurídicas ao controlador/encarregado/jurídico; sem fonte atual, marque pendente. Leia [referências e origem](references/fontes.md) quando houver decisão normativa ou adaptacao do upstream.

## Entradas

Papel do terceiro por atividade, mapa, contrato existente, requisitos de seguranca/retenção, jurisdicoes.

## Procedimento

1. Determine se o terceiro atua como operador, controlador independente ou conjunto; alinhe instrumento ao papel e as instrucoes licitas (art. 39). Não imponha modelo de operador a todos.
2. Avalie escopo/finalidade, duracao, categorias, confidencialidade, controles, subcontratacao, direitos, notificação de incidentes, transferências, auditoria/evidências e devolucao/descarte. São boas práticas contratuais, não uma lista taxativa expressa na LGPD.
3. Para a ALMI Labs, confronte contrato de servico com o fluxo real: pos-contrato, dados do cliente, acesso por agentes e provedores. Prazos contratuais não substituem obrigações legais. Valide o prazo de 60 dias somente se estiver no instrumento aplicável, sem presumir regra universal.
4. Registre responsabilidades, lacunas e sugestões de redação; revise mecanismos de transferência com especialista; não altere clausulas-padrao da ANPD quando adotadas. Envie minuta ao jurídico/responsável somente mediante autorização; não assine.

## Entrega e critério de conclusão

Checklist e minuta `.lgpd/vendors/dpa-draft.md` com clausulas propostas, fundamento, risco e aprovação pendente.

## Roteamento

Vendor-audit, international-transfer, retention-erasure.

