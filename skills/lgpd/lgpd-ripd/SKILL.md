---
name: lgpd-ripd
description: "Avalie riscos aos titulares, necessidade de RIPD e salvaguardas, inclusive IA, perfilamento, dados sensíveis e menores."
---

# Relatório de impacto (RIPD)

## Limites e autoridade

Consulte `AGENTS.md`, `governanca/regras.md`, `skills/README.md`, `skills/SKILLS-PARA-REVISAO.md` e `skills/lgpd/BASELINE.md` do Segundo Cérebro quando acessiveis; leia as regras do projeto e resolva as skills pelo indice canônico. Se faltarem, mantenha estes limites e registre a lacuna. Use somente acesso autorizado, dados sintéticos ou metadados sanitizados. Consulta não autoriza execução: sem instalacao, scripts importados, API externa, login, acesso a dados reais, escrita, migração, notificação, publicação ou produção sem autorização correspondente. Não registre PII, segredos ou logs brutos no Git, prompts, cards ou handoffs. Separe evidência, proposta e desconhecido. Verifique normas vigentes em fontes oficiais por meio autorizado e encaminhe decisões jurídicas ao controlador/encarregado/jurídico; sem fonte atual, marque pendente. Leia [referências e origem](references/fontes.md) quando houver decisão normativa ou adaptacao do upstream.

## Entradas

Mapa, finalidades, bases, arquitetura, evidências de risco e controles.

## Procedimento

1. Aplique o art. 38 da LGPD e orientacoes vigentes da ANPD. Registre requisicao da ANPD se existir. Como parametro, avalie critério geral (larga escala ou impacto significativo em direitos) combinado com especifico (tecnologia emergente, vigilancia pública, decisão exclusivamente automatizada ou dados de vulneraveis/sensíveis) da Res. 2/2022. Critérios não exaustivos para RIPD.
2. Distinga dever concreto, recomendacao preventiva e incerteza normativa; não declare RIPD obrigatório apenas por uso de IA. Avalie contexto e melhor interesse, quando pertinente.
3. Descreva dados, metodologia, necessidade/proporcionalidade, ameaças aos titulares (vinculação, identificação, inferencia, divulgacao, exclusão, discriminacao), probabilidade, impacto, mitigacao e risco residual. Examine LLM/MCP, RAG/embeddings e isolamento de tenants se usados.
4. Para cada risco, proponha controle, teste, dono, prazo e alternativa; checkpoint com controlador/encarregado/jurídico. Se risco alto não mitigado, recomende não iniciar/ampliar até decisão.

## Entrega e critério de conclusão

`.lgpd/RIPD/ripd-{slug}.md` com descricao, metodologia, salvaguardas, risco residual, parecer pendente e data de revisão.

## Roteamento

Data-mapping, legal-basis, ROPA se disponivel; threat-modeling como complemento.

