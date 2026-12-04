---
name: lgpd-international-transfer
description: "Identifique fluxos internacionais e avalie mecanismos do art. 33 e Res. 19/2024, incluindo decisões de adequação vigentes."
---

# Transferências internacionais

## Limites e autoridade

Consulte `AGENTS.md`, `governanca/regras.md`, `skills/README.md`, `skills/SKILLS-PARA-REVISAO.md` e `skills/lgpd/BASELINE.md` do Segundo Cérebro quando acessiveis; leia as regras do projeto e resolva as skills pelo indice canônico. Se faltarem, mantenha estes limites e registre a lacuna. Use somente acesso autorizado, dados sintéticos ou metadados sanitizados. Consulta não autoriza execução: sem instalacao, scripts importados, API externa, login, acesso a dados reais, escrita, migração, notificação, publicação ou produção sem autorização correspondente. Não registre PII, segredos ou logs brutos no Git, prompts, cards ou handoffs. Separe evidência, proposta e desconhecido. Verifique normas vigentes em fontes oficiais por meio autorizado e encaminhe decisões jurídicas ao controlador/encarregado/jurídico; sem fonte atual, marque pendente. Leia [referências e origem](references/fontes.md) quando houver decisão normativa ou adaptacao do upstream.

## Entradas

Mapa, países/regiões de armazenamento, acesso, suporte, réplicas, terceiros/suboperadores, instrumentos vigentes.

## Procedimento

1. Identifique exportador/importador e acesso/processamento fora do Brasil, inclusive suporte, backups, CDN e IA. Hospedagem brasileira por si só não comprova ausência de transferência.
2. Verifique decisões de adequação atuais no site oficial da ANPD (ex.: Res. 32/2026, escopo UE/EEE a confirmar), finalidade e exceções. Se não houver adequação, avalie mecanismos validos do art. 33, incluindo clausulas-padrao brasileiras do Anexo II da Res. 19/2024 quando adotadas, sem modificar seu texto. Não presuma que SCCs estrangeiras bastam.
3. Valide base legal do tratamento e do compartilhamento, instrumento contratual, direitos, transparência, seguranca e suboperadores. Registre evidência da região real e acesso; se desconhecido, marque pendente.
4. Apresente opcoes e lacunas ao jurídico/controlador; não mude região, provedor ou contrato, nem transfira dados automaticamente.

## Entrega e critério de conclusão

`.lgpd/transfers/{vendor}.md` por fluxo com mecanismo proposto, fonte/data, evidência contratual e decisão pendente.

## Roteamento

Data-mapping + vendor-audit, DPA, política.

