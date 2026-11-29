---
id: DEC-0001
summary: Repositório e escopo iniciais do segundo cérebro.
owner: Mateus
access: internal
document_status: active
decision_status: accepted
sources:
  - conversa de arquitetura com Mateus
---

# DEC-0001 — Repositório inicial do segundo cérebro

## Escolha

Usar inicialmente um único repositório privado sob a conta GitHub de Mateus: `BurnedWater07/SegundoCerebro-AlmLabs`. Manter nele um contexto da ALM Labs curto e enxuto. O acesso temporário do Hermes usa uma chave de deploy limitada a esse repositório. Quando houver um e-mail dedicado, criar uma conta de automação e revisar a identidade e as permissões de acesso.

## Motivo

A operação é pequena e atualmente há apenas um agente. Um repositório e um fluxo simples são suficientes; políticas elaboradas de acesso ou branches podem esperar até haver necessidade concreta.

## Consequências

- A conta pessoal de Mateus permanece proprietária do repositório durante a etapa inicial; a conta de automação fica para depois da criação de um e-mail dedicado.
- Não definir agora política formal de branches nem permissões por agente.
- Não incluir segredos, credenciais ou dados identificáveis de clientes.
- Reavaliar acesso, identidade de automação e revisão de alterações quando outros agentes forem adicionados ou o risco mudar.

## Estado

Aceita como direção inicial; o remoto histórico e a chave de deploy foram verificados em 2026-11-06. Para localizar o repositório, consulte o [índice de projetos](../projetos/README.md#repositórios-e-fontes-canônicas). A verificação histórica não confirma o acesso atual. Revisar quando existir a conta de automação ou o cenário de acesso mudar.