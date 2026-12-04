---
name: lgpd-incident-response
description: "Priorize resposta a incidente suspeito ou ativo envolvendo dados pessoais e prepare runbook e minutas de comunicação para o controlador."
---

# Incidentes com dados pessoais

## Limites e autoridade

Consulte `AGENTS.md`, `governanca/regras.md`, `skills/README.md`, `skills/SKILLS-PARA-REVISAO.md` e `skills/lgpd/BASELINE.md` do Segundo Cérebro quando acessiveis; leia as regras do projeto e resolva as skills pelo indice canônico. Se faltarem, mantenha estes limites e registre a lacuna. Use somente acesso autorizado, dados sintéticos ou metadados sanitizados. Consulta não autoriza execução: sem instalacao, scripts importados, API externa, login, acesso a dados reais, escrita, migração, notificação, publicação ou produção sem autorização correspondente. Não registre PII, segredos ou logs brutos no Git, prompts, cards ou handoffs. Separe evidência, proposta e desconhecido. Verifique normas vigentes em fontes oficiais por meio autorizado e encaminhe decisões jurídicas ao controlador/encarregado/jurídico; sem fonte atual, marque pendente. Leia [referências e origem](references/fontes.md) quando houver decisão normativa ou adaptacao do upstream.

## Entradas

Relato, data/hora da ciencia, papel de cada agente, categorias afetadas, escopo, evidências sanitizadas e contatos autorizados.

## Procedimento

1. Incidente ativo: alerte imediatamente responsável/controlador; registre T+0 da ciencia da afetacao de dados pessoais e fatos conhecidos, sem aguardar auditoria geral. Coordene com `incident-response` de seguranca para contenção, preservação e recuperação autorizadas. Não exponha logs brutos nem atrase escalonamento por falta de certeza.
2. Avalie art. 48 e Res. 15/2024, especialmente art. 5: potencial impacto significativo em interesses/direitos e categorias/critérios previstos. Registre fatos, incertezas, risco aos titulares, papel operador/controlador e decisão humana. Operador informa controlador sem demora injustificada.
3. Confirme marco inicial e prazo vigente: regra geral 3 dias úteis da ciencia pelo controlador de afetacao de dados pessoais para comunicacoes de incidente notificavel, ressalvadas normas especificas. Cheque ATPP elegível, dobra e exceções na norma atual; planeje pelo prazo geral se regime incerto. Não espere relatório final para escalar.
4. Prepare minutas ANPD/titulares com itens dos arts. 6 e 9, fatos e estimativas identificados, medidas e contato confirmado. Se houver necessidade de complementar, verifique prazo especifico e conteudo. Controlador/jurídico decidem e autorizam envio; não protocolar nem contatar titular por conta propria.
5. Preserve registro interno de incidentes com dados pessoais, inclusive não comunicados, pelo mínimo de 5 anos nos termos do art. 10. Registro detalhado em armazenamento restrito, apenas resumo sem PII no Git. Pos-incidente: causa, mitigacao, reteste e backlog.

## Entrega e critério de conclusão

Runbook/registro restrito, minuta e prazo confirmado, decisão de notificação pendente ou aprovada com responsável; tabletop com dados sintéticos em modo preparatorio.

## Roteamento

incident-response técnico; DPO, ROPA, fornecedores, retenção e legacy-retrofit conforme necessidade.

