---
id: desenvolvimento.ambiente
summary: Ambiente conhecido e direção de desenvolvimento desejada.
owner: Mateus
access: internal
document_status: active
sources:
  - declarações diretas de Mateus nesta entrevista
---

# Ambiente de desenvolvimento

## Ambiente atual

- Mateus usa um Steam Deck como máquina local para acessar o Codex e a VPS. [CONFIRMADO PELO MATEUS; fonte: entrevista]
- Desenvolvimento de aplicações é feito atualmente com Lovable; automações são criadas às vezes com n8n. [CONFIRMADO PELO MATEUS; fonte: entrevista]
- O stack conhecido inclui n8n, PostgreSQL, Supabase, Redis, Docker, Docker Swarm, EasyPanel, Lovable, Node.js, Git, APIs REST e WAHA. [DECLARADO POR MATEUS no mapa de infraestrutura; não implica uso em todo projeto]

## Direção desejada

Mateus quer delegar tarefas para que o agente implemente e teste código dos projetos, reduzindo a dependência do Lovable. A intenção é depois aplicar fluxo semelhante à construção e manutenção de automações no n8n. [CONFIRMADO PELO MATEUS; fonte: entrevista]

## Integrações de desenvolvimento

Antes da publicação inicial, em 2026-11-06, o acesso SSH ao repositório `BurnedWater07/SegundoCerebro-AlmLabs` foi validado com uma chave de deploy específica; `git ls-remote` retornou sucesso e nenhuma referência, confirmando que o remoto estava vazio naquele momento. [OBSERVADO; fonte: teste de acesso nesta sessão]

A identidade Git global permanece não configurada. Para esta base, identidade de commit e acesso SSH ficam restritos à configuração local do repositório; não presumir acesso a outros repositórios. O contexto específico de cada projeto será definido ao iniciar o trabalho nele.