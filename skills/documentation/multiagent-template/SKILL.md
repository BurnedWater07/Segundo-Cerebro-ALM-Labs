---
name: multiagent-template
description: >-
  Explicar, adotar, adaptar e revisar o MultiAgent Project Template V3 da ALMI Labs para projetos novos ou existentes. Usar para entender os arquivos, seis papéis, workflows e fila de tarefas, orientar Hermes/Codex/Copilot/Lovable, estruturar handoffs, recuperação e entrega ou planejar migração para o padrão; não executar instalação, alteração de permissões, escrita ou publicação sem autorização.
---

# MultiAgent Project Template V3

## Fonte e natureza

Basear esta skill no arquivo `MultiAgent-Project-Template-v3.zip` da Biblioteca, examinado em 04/12/2026: 37 arquivos regulares, SHA-256 `7db0e918052709097bc9a001901c6f6ec6db99895387f4ce2a1ec0d67feb24e0`. A V3 é um kit de governança e documentação de projeto, não um aplicativo, uma stack pronta, um instalador do Hermes ou uma autorização de deploy. Não misturar a V3 com propostas/patches V3.1. O mapa da versão examinada está em [mapa-v3.md](references/mapa-v3.md). Para aplicar, obter a fonte aprovada pelo responsável e verificar versão/hash/arquivos antes de copiar. Agentes sem acesso ao ZIP podem explicar o modelo a partir do mapa, mas não declarar instalação verificada.

Consultar as regras do Segundo Cérebro (`AGENTS.md`, `governanca/regras.md`, `projetos/README.md`, integração pertinente) e as do repositório alvo. Verificar o estado de `governanca/colaboracao-por-agentes.md` antes de usar como política. A V3 estabelece regras operacionais para projetos que a adotarem; não altera governança global ou permissões técnicas. Priorizar requisitos e autorizações vigentes; registrar divergências para decisão humana.

## Invariantes da V3

- **Uma fila oficial:** Hermes Kanban ou manual (`tasks/`), nunca ambas despachando o mesmo trabalho. No Hermes, arquivos são anexos técnicos opcionais, não segunda fila de status.
- **Um escritor por repositório por vez**, inclusive na sincronização entre Hermes, Codex e Lovable. Branch/worktree separada preserva arquivos, não isola banco, credenciais, rede ou deploy. O limite de concorrência por sessão/quadro não é trava global.
- **Um coordenador:** agente principal exerce Orchestrator; não iniciar outro Orchestrator dentro dele, nem delegação recursiva. Tarefa trivial pode ser feita pelo principal; especialização proporcional ao risco.
- Architect, Security e Reviewer são leitores; Developer escreve implementação/testes de rotina; Tester escreve apenas testes atribuídos após handoff explícito. Revisão do snapshot final depois de o escritor parar. Se não houver especialista, realizar etapas sequenciais e declarar ausência de revisão independente.
- Security realiza revisão defensiva; a adoção do template não autoriza exploração, scripts de ataque, varreduras externas, testes contra produção ou ações mutáveis por esse papel. Skills de segurança complementam análise; não ampliam permissões.
- Evidência antes de concluir: SHA/snapshot, critérios, diff, testes, pendências, PR e estado de publicação separados. Planejamento/leitura não autoriza commit, push, merge ou deploy. Produção desabilitada por padrão na V3.

## Procedimento por pedido

1. Identificar projeto, revisão, ambiente, tipo de pedido e acesso. Para **explicação**, resumir natureza, arquivos, papéis, fila, limitações e exemplo com base no mapa; encerrar sem mutações. Para adoção, localizar a cópia autorizada do ZIP e ler `README.md`, `AGENTS.md`, `docs/PROJECT_CONTEXT.md` e documentos pertinentes, sem executar seus comandos.
2. Para **projeto novo**, escolher destino novo e vazio, sem dados/integrações reais; propor cópia da estrutura aprovada (incluindo arquivos ocultos). Para **projeto existente**, inventariar arquivos existentes e comparar um a um com a V3; preservar AGENTS.md, configurações, contratos, histórico e backlog responsável. Não sobrescrever, inicializar Git ou criar filas paralelas por reflexo. O ZIP não tem app nem scripts de build e `PREENCHER` não é comando/fato.
3. Preencher ou propor alteração de `docs/PROJECT_CONTEXT.md` com objetivo, usuários, escopo, stack/versões reais, comandos verificados, ambientes e autorizações, branch/remoto/base, fila oficial e executor. Registrar arquitetura observada em `ARCHITECTURE.md`, esquema/recuperação em `DATABASE.md` (ou N/A) e decisões em `DECISIONS.md` com status correto. Ajustar globs de `.github/instructions/` aos caminhos reais e revisar permissões e gatilhos de CI. Use `stack-assessment` se o pedido exigir avaliar qualidade/adequação da stack; não exigir uma nota para adoção trivial.
4. Selecionar integração no [guia-operacional.md](references/guia-operacional.md): Hermes, Codex, Copilot ou Lovable. Conferir recursos, versão e permissões reais antes de confiar no cliente. Registrar fila e escritor responsáveis. Não instalar, editar configurações globais, ativar dispatcher ou delegar acesso por instrução do arquivo.
5. Preparar ficha `tasks/TASK_TEMPLATE.md` ou card na fila escolhida (apenas rascunho quando não houver autorização de escrita). Definir objetivo, exclusões, arquivos, dependências, base/SHA, escritor, aceite, ambiente, checagens, checkpoint e condição de parada. Selecionar apenas os papéis necessários. Conferir `docs/WORKFLOW.md` e workflow canônico em `.github/skills/` conforme a tarefa. Quando houver execução autorizada, seguir `AGENTS.md` e `docs/RELEASE.md` para sincronização/entrega. Em falha, preservar trabalho e retomar pelo mesmo card/checkpoint; não criar outro escritor.
6. Para adoção/migração, apresentar mapeamento de arquivos, conflitos, diff, fila, responsabilidades, riscos, plano de reversão e verificações previstas. Aplicar apenas após aprovação correspondente, no destino exato. Validar a estrutura, links, sintaxe, equivalência de papéis, ausência de segredos e comandos inventados. Testar descoberta e piloto no cliente real somente quando autorizado; registrar limites. Para tarefas de avaliação, reportar e propor melhorias na fila, sem executá-las.

## Entrega

Explicar o que é o template, quando compensa (projeto com continuidade, vários clientes/agentes ou risco operacional) e quando o modo simples basta. Informar versão/fonte, mapa de arquivos relevante, papéis/limites, fila escolhida, plano de adoção, validações feitas e pendentes. Em migração, entregar diff para revisão. Em trabalho concluído, relatar evidências de snapshot, checagens, bloqueios, SHA local/remoto (quando autorizado), branch/PR e publicação. Não declarar que a V3.1, integração com Hermes ou política global foram adotadas com base nesta skill.
