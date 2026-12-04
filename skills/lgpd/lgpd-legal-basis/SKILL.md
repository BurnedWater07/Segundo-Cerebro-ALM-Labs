---
name: lgpd-legal-basis
description: "Avalie base legal por finalidade de tratamento (arts. 7, 11 e 14), incluindo legítimo interesse, dados sensíveis e melhor interesse de menores."
---

# Bases legais e legítimo interesse

## Limites e autoridade

Consulte `AGENTS.md`, `governanca/regras.md`, `skills/README.md`, `skills/SKILLS-PARA-REVISAO.md` e `skills/lgpd/BASELINE.md` do Segundo Cérebro quando acessiveis; leia as regras do projeto e resolva as skills pelo indice canônico. Se faltarem, mantenha estes limites e registre a lacuna. Use somente acesso autorizado, dados sintéticos ou metadados sanitizados. Consulta não autoriza execução: sem instalacao, scripts importados, API externa, login, acesso a dados reais, escrita, migração, notificação, publicação ou produção sem autorização correspondente. Não registre PII, segredos ou logs brutos no Git, prompts, cards ou handoffs. Separe evidência, proposta e desconhecido. Verifique normas vigentes em fontes oficiais por meio autorizado e encaminhe decisões jurídicas ao controlador/encarregado/jurídico; sem fonte atual, marque pendente. Leia [referências e origem](references/fontes.md) quando houver decisão normativa ou adaptacao do upstream.

## Entradas

Mapa preliminar com finalidades, necessidade, titulares e contratos/obrigações efetivamente aplicáveis.

## Procedimento

1. Separe dados comuns de sensíveis; use as hipóteses do art. 7 ou 11 conforme categoria. Execução contratual e legítimo interesse não são bases autonomas do art. 11; não use consentimento como curinga.
2. Para cada finalidade compare hipóteses plausiveis, necessidade e alternativas menos intrusivas; documente dispositivo, fatos e lacuna. Para contrato, verifique se o titular e parte ou solicitou procedimento preliminar. Para obrigação legal, identifique norma concreta.
3. Para legítimo interesse, registre objetivo legítimo, necessidade, expectativas razoaveis, balanceamento dos direitos, salvaguardas e conclusão da avaliação (LIA); diferencie boa prática de exigencia expressa.
4. Para menores, aplique melhor interesse no caso concreto (Enunciado 1/2023); se consentimento de criança for a base, observe art. 14 e suas ressalvas. Encaminhe a `lgpd-eca-digital-minors` quando houver direcionamento ou acesso provavel.
5. Apresente bases propostas e alternativas rejeitadas ao controlador/jurídico; não habilite tratamento com base ainda não validada.

## Entrega e critério de conclusão

`.lgpd/legal-basis.md` e LIA quando pertinente, por ID do mapa; nenhum parecer definitivo ou base inventada.

## Roteamento

Depende de data-mapping; alimenta consentimento, ROPA, RIPD, retenção e aviso.

