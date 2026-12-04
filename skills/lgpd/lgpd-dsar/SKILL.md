---
name: lgpd-dsar
description: "Projete atendimento verificavel a solicitações de acesso, correção, eliminação, portabilidade, revogação e revisão de decisões automatizadas."
---

# Direitos dos titulares (DSAR)

## Limites e autoridade

Consulte `AGENTS.md`, `governanca/regras.md`, `skills/README.md`, `skills/SKILLS-PARA-REVISAO.md` e `skills/lgpd/BASELINE.md` do Segundo Cérebro quando acessiveis; leia as regras do projeto e resolva as skills pelo indice canônico. Se faltarem, mantenha estes limites e registre a lacuna. Use somente acesso autorizado, dados sintéticos ou metadados sanitizados. Consulta não autoriza execução: sem instalacao, scripts importados, API externa, login, acesso a dados reais, escrita, migração, notificação, publicação ou produção sem autorização correspondente. Não registre PII, segredos ou logs brutos no Git, prompts, cards ou handoffs. Separe evidência, proposta e desconhecido. Verifique normas vigentes em fontes oficiais por meio autorizado e encaminhe decisões jurídicas ao controlador/encarregado/jurídico; sem fonte atual, marque pendente. Leia [referências e origem](references/fontes.md) quando houver decisão normativa ou adaptacao do upstream.

## Entradas

Mapa, canal, identidade/representacao, base legal, matriz de retenção e SLAs vigentes.

## Procedimento

1. Registre tipo de solicitação e recebimento, controlador responsável, canal e identidade verificada proporcionalmente. Aceite representantes e ex-usuários; evite exigir biometria/documento por padrao.
2. Verifique prazos especificos: art. 19 para confirmacao/acesso (simplificado imediato ou declaracao completa até 15 dias); ATPP elegível pode ter simplificado até 15 dias (art. 15 Res. 2/2022) e declaracao completa em dobro. Não aplique esse SLA a todos os direitos; revalide regulação e situacao concreta.
3. Projete fila com estado, prazo, responsável, decisão, justificativa e entrega segura. Acesso/export restrito ao titular; correção, bloqueio, anonimização e eliminação condicionados a direitos e obrigações. Propague quando cabivel ao compartilhamento (art. 18, par. 6). Revogação cessa tratamento correspondente; respeite conservacao legitima.
4. Teste fixtures de tenants, representantes, conta encerrada, idempotencia e entrega expirada. Sem envio real nem consulta a dados pessoais, exceto escopo especifico e autorização.
5. Documente revisão de decisão exclusivamente automatizada e informações exigiveis (art. 20), sem prometer direito ou prazo não confirmado.

## Entrega e critério de conclusão

`.lgpd/dsar/workflow.md` + especificacao de rotas e testes; prazos com fonte e dono.

## Roteamento

Mapa, DPO, retenção, consentimento e api-security.

