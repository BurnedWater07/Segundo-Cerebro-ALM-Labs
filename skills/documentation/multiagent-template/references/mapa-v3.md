# Mapa do MultiAgent Project Template V3

Fonte: `MultiAgent-Project-Template-v3.zip`, Biblioteca, 37 arquivos, SHA-256 `7db0e918052709097bc9a001901c6f6ec6db99895387f4ce2a1ec0d67feb24e0`. Leitura estática em 04/12/2026. Os caminhos abaixo são relativos à raiz `MultiAgent-Project-Template/` do ZIP. Nenhum arquivo foi executado. Este mapa resume a V3, não duplica os workflows canônicos. As versões e chaves descritas nos arquivos não foram verificadas em clientes em execução.

## Arquivos de orientação e projeto

| Caminho | Finalidade / quando consultar |
| --- | --- |
| `README.md` | Porta de entrada, cópia/adaptação, clientes e piloto. |
| `AGENTS.md` | Regras comuns: coordenação, escritor, fila, sincronização, entrega e limites. Ler antes de trabalho. |
| `.gitignore` | Base de exclusões de segredos e arquivos locais; adaptar à stack. Não substitui gestão de segredos. |
| `docs/PROJECT_CONTEXT.md` | Fonte do contexto, stack e comandos reais, fila, executor, ambientes, Git, destinos e autorizações. Preencher antes da primeira implementação. |
| `docs/ARCHITECTURE.md` | Componentes, responsabilidades, fluxos, contratos e limites observados. Não impõe framework. |
| `docs/DATABASE.md` | Motor/esquema, migrações, constraints, permissões, isolamento e recuperação; N/A quando não existir banco. |
| `docs/DECISIONS.md` | ADRs: status, contexto, alternativas, consequências, validação, substituição; não aprovar propostas por registro. |
| `docs/WORKFLOW.md` | Estados da fila, checkpoint, falhas, recuperação e piloto Hermes. |
| `docs/RELEASE.md` | Regras e evidências para commit, push/PR, staging, produção e recuperação. |
| `docs/LOVABLE.md` | Projeto-base, Design templates/Remix, sync e publicação separada; confirmar plano e recursos atuais. |
| `tasks/TASK_TEMPLATE.md` | Ficha de tarefa ou modelo do corpo de card Hermes; escopo, aceitação, base, plano, entrega e checkpoint. |
| `tasks/PILOTO_LANDING.example.md` | Exemplo de correção de metadado de landing, sem publicação; não é tarefa real/autorizada. |
| `tasks/active/.gitkeep` e `tasks/completed/.gitkeep` | Mantêm as pastas da fila manual no Git; estado de card Hermes não deve ser duplicado nelas. |

## Clientes e papéis

A V3 fornece seis TOML em `.codex/agents/` e seis definições em `.github/agents/`, com os mesmos nomes de papel. `.codex/config.toml` declara `[agents] enabled = true` e `max_concurrent_threads_per_session = 1`; é proposta/configuração local da V3, não prova de compatibilidade atual. `.github/copilot-instructions.md` encaminha para `AGENTS.md`. `.github/instructions/{backend,database,frontend}.instructions.md` usa globs genéricos que devem ser adaptados.

| Papel | Codex (arquivo `<nome>.toml`) | Copilot (`<nome>.agent.md`) | Limite e retorno |
| --- | --- | --- | --- |
| `orchestrator` | `workspace-write` | read, search, edit, agent; cinco especialistas listados | Coordena e consolida; tarefas pequenas no principal; não criar coordenador dentro do principal nem editar durante escrita de outro executor. |
| `architect` | `read-only` | read, search | Analisa contratos, fluxos, alternativas, plano e riscos; sugere ADR, sem editar. |
| `developer` | `workspace-write` | read, search, edit, execute | Escritor designado da implementação e testes de rotina; valida e entrega evidências. |
| `tester` | `workspace-write` | read, search, edit, execute | Testes/fixtures atribuídos somente após handoff; não altera código de produção. |
| `security` | `read-only` | read, search | Revisão defensiva e de dados sem exploração, ferramentas mutáveis ou escrita; retorna severidade, evidência e correção sugerida. |
| `reviewer` | `read-only` | read, search | Revisa diff estável contra aceite; não corrige nem autoaprova; retorna parecer com limites. |

Permissões efetivas e ferramentas dependem do ambiente; configuração do arquivo não concede acesso. Manter responsabilidades equivalentes nas duas representações se houver alteração autorizada.

## Três workflows

Todos possuem `SKILL.md` canônico em `.github/skills/<nome>/` e um wrapper em `.agents/skills/<nome>/` que aponta para ele. Não manter cópias de regras divergentes. No Codex, a V3 indica `$create-feature`, `$review-pr` e `$database-migration` quando o cliente os apresentar, ou leitura direta da skill local.

| Workflow | Gatilho / sequência |
| --- | --- |
| `create-feature` | Funcionalidade com escopo e aceite definidos; principal planeja; Architect se impacto complexo; escritor implementa; Tester só se justificado; Security se acesso/dados; Reviewer em mudança relevante; corrigir/retestar. |
| `database-migration` | Mudança de esquema versionada; Architect avalia locks/compatibilidade; Security permissões; Developer prepara; Tester valida em base descartável; Reviewer revisa; aplicar em ambiente compartilhado exige autorização específica. |
| `review-pr` | Revisar diff/PR exato sem editar, com Reviewer e Security quando útil. Entregar achados/limites, não publicar comentários ou aprovar PR automaticamente. |

## Aplicabilidade

- Projeto web novo: usar contexto e agentes com regras adaptadas ao código real, não importar stack por causa do kit.
- Projeto existente: mapear arquivos equivalentes, preservar o que já existe, aplicar por diff incremental e evitar dois backlogs.
- Automação ou projeto sem UI/banco: manter controles comuns de segurança e entrega; adaptar globs e marcar documentos/controles realmente não aplicáveis, sem inventar dependências.
- Tarefa simples: principal resolve em um ciclo, não convocar seis papéis para toda tarefa.
- Equipe distribuída entre Hermes/Codex/Lovable: o valor central é impedir concorrência de escrita e preservar continuidade por checkpoint e fila única.
