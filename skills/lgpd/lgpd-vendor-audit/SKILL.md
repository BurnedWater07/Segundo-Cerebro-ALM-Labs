---
name: lgpd-vendor-audit
description: "Classifique terceiros por papel efetivo, risco, controles, suboperadores, dados e evidências contratuais."
---

# Avaliação de fornecedores

## Limites e autoridade

Consulte `AGENTS.md`, `governanca/regras.md`, `skills/README.md`, `skills/SKILLS-PARA-REVISAO.md` e `skills/lgpd/BASELINE.md` do Segundo Cérebro quando acessiveis; leia as regras do projeto e resolva as skills pelo indice canônico. Se faltarem, mantenha estes limites e registre a lacuna. Use somente acesso autorizado, dados sintéticos ou metadados sanitizados. Consulta não autoriza execução: sem instalacao, scripts importados, API externa, login, acesso a dados reais, escrita, migração, notificação, publicação ou produção sem autorização correspondente. Não registre PII, segredos ou logs brutos no Git, prompts, cards ou handoffs. Separe evidência, proposta e desconhecido. Verifique normas vigentes em fontes oficiais por meio autorizado e encaminhe decisões jurídicas ao controlador/encarregado/jurídico; sem fonte atual, marque pendente. Leia [referências e origem](references/fontes.md) quando houver decisão normativa ou adaptacao do upstream.

## Entradas

Mapa, contratos ou referências autorizadas, provedores e destinos verificados, informações de seguranca fornecidas.

## Procedimento

1. Para cada atividade, determine quem define finalidade e elementos essenciais e quem segue instrucoes. Não classifique um fornecedor inteiro por marca; separe controlador independente/conjunto, operador e atividades mistas.
2. Liste dados e escopo, acesso, localidade efetiva, suboperadores, retenção, seguranca, continuidade, suporte a direitos, incidentes e descarte. Avalie Supabase/cloud, VPS, n8n/WAHA, pagamentos, analytics e IA/MCP quando presentes.
3. Classifique risco pelo impacto aos titulares, volume, sensibilidade, criticidade e acesso; defina periodicidade e evidências requeridas. Certificacao comercial ou DPA público não prova assinatura nem controles reais.
4. Solicite apenas evidências autorizadas, sem login, API, compartilhamento de dados ou contato externo automaticos. Acione DPA/transferência quando pertinentes. Apresente riscos, alternativa e decisão ao controlador.

## Entrega e critério de conclusão

Ficha `.lgpd/vendors/{vendor}.md` por fluxo com papel, risco, evidências, contrato, gaps e dono.

## Roteamento

Data-mapping, DPA e international-transfer.

