---
name: lgpd-data-mapping
description: "Mapeie atividades, dados, titulares, sistemas, cookies, SDKs, telemetria e terceiros antes de avaliar base legal, retenção, ROPA e RIPD."
---

# Mapeamento de dados pessoais

## Limites e autoridade

Consulte `AGENTS.md`, `governanca/regras.md`, `skills/README.md`, `skills/SKILLS-PARA-REVISAO.md` e `skills/lgpd/BASELINE.md` do Segundo Cérebro quando acessiveis; leia as regras do projeto e resolva as skills pelo indice canônico. Se faltarem, mantenha estes limites e registre a lacuna. Use somente acesso autorizado, dados sintéticos ou metadados sanitizados. Consulta não autoriza execução: sem instalacao, scripts importados, API externa, login, acesso a dados reais, escrita, migração, notificação, publicação ou produção sem autorização correspondente. Não registre PII, segredos ou logs brutos no Git, prompts, cards ou handoffs. Separe evidência, proposta e desconhecido. Verifique normas vigentes em fontes oficiais por meio autorizado e encaminhe decisões jurídicas ao controlador/encarregado/jurídico; sem fonte atual, marque pendente. Leia [referências e origem](references/fontes.md) quando houver decisão normativa ou adaptacao do upstream.

## Entradas

Requisitos, rotas, schemas/migrations, manifests, export sanitizado de workflows, docs e inventario aprovado.

## Procedimento

1. Identifique por jornada cada coleta, consulta, transformacao, armazenamento, compartilhamento e descarte. Em legado, rastreie origem a destino no código e diferencie fluxo observado, declarado e desconhecido.
2. Inclua Supabase Auth/Storage/RLS, PostgreSQL e backups, Redis (TTL/filas), n8n (histórico de execucoes), WAHA (mensagens/midia), APIs, browser (cookies/storage), logs, observabilidade, Git, agentes/MCP e provedores IA, somente quando presentes.
3. Registre ID, finalidade, titulares, categorias comuns/sensíveis (art. 5), fonte, destino, volume, acesso/roles, operador/controlador por atividade, país/região, base proposta, prazo/gatilho e controles. Triar alto risco e menores; não inferir que todo fornecedor e operador.
4. Marque lacunas de evidência e valide finalidade/necessidade com o responsável. Encaminhe a `lgpd-legal-basis`; reconcilie o mapa apos decisão humana.

## Entrega e critério de conclusão

`.lgpd/data-map.md` sanitizado; todos os fluxos do escopo com ID e fonte; gaps de infraestrutura ou fornecedor sinalizados.

## Roteamento

Precede base legal, ROPA, RIPD, retenção e fornecedores.

