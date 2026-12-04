# Guia de adoção e operação V3

## Escolher integração

| Ambiente | Entrada e comportamento documentado pela V3 | Verificação pendente antes de ativar |
| --- | --- | --- |
| Hermes | `docs/WORKFLOW.md`; recomendado como dono da fila no piloto. Executor pode usar provedor Codex se configurado e verificado. Arquivos de Codex/Copilot não configuram Hermes nem ativam subagentes nativos do Codex. | Versão, perfil despachante, fila, isolamento, permissões e configuração efetiva; um card por quadro no piloto, sem outro escritor. |
| Codex CLI/extensão | Abrir raiz, principal segue `AGENTS.md`; `.codex/agents/` define papéis e `.agents/skills/` aponta aos workflows. | Descoberta, confiança do projeto, compatibilidade do TOML e sandbox reais; limite por sessão não global. |
| VS Code/Copilot | `.github/copilot-instructions.md`, seletor `orchestrator`, `.github/agents/`, `.github/skills/` e instruções por globs. | Cliente/recursos habilitados e ferramentas reais. A extensão Codex não é Copilot. |
| Lovable | `docs/LOVABLE.md`: incorporar kit em projeto-base limpo, não importar ZIP como app. Design template/Remix quando recurso e plano permitirem; conferir sync, raiz e arquivos ocultos; publicação separada. | Plano e permissão atuais; projeto descartável para teste, revisão do GitHub recebida, herança de arquivos. Cópias de projeto não se atualizam automaticamente. |

As fontes oficiais listadas no README e nos docs da V3 foram consultadas na preparação do kit; funcionalidades podem mudar. Conferir documentação correspondente ao cliente instalado antes de aplicar configurações. Se não puder verificar, declarar pendência; não ampliar permissões para resolver descoberta.

## Fila oficial e estados

| Manual em `tasks/` | Hermes descrito no `docs/WORKFLOW.md` | Critério |
| --- | --- | --- |
| Ideia/planejada | `triage` | Escopo, base ou dependência ainda não resolvidos. |
| Pronta | `ready`; `todo` para card especificado que espera dependência | Aceite, responsável, escopo e validação definidos; despacho somente sem dependência aberta. |
| Em execução | `running` | Um escritor, checkpoint com base/SHA e local real. |
| Em revisão | `review` se existir no cliente; senão revisão manual antes de fechar | Escritor parado, snapshot estável. |
| Bloqueada | `blocked` | Evidência da causa e condição de retomada. |
| Concluída | `done` | Critérios e evidências; no manual mover ficha para completed. Entrega não implica deploy. |

Não cadastrar novos estados ou trocar configuração por esta tabela. Verificar disponibilidade real. Em fila Hermes, use a ficha como formato de card/anexo, não duplique status ou dependências em `tasks/`.

## Adoção incremental

1. Identificar a fonte da V3 e o destino autorizado. Ler os arquivos e comparar o estado atual. Propor matriz de ação (adicionar, mesclar, manter, N/A, pendente), com motivo e riscos. Nunca copiar sobre diretório não vazio indiscriminadamente. Verificar a raiz e arquivos ocultos.
2. Definir contexto real, comandos reais, fila única e papéis. Para cada campo `PREENCHER` decidir valor com evidência, N/A justificado ou pendência; não inventar instalação/build. Manter integração a ambientes desabilitada até autorização; checar efeito colateral de CI/push/PR.
3. Validar em modo estático: links dos wrappers, nomes de papéis, ferramentas, globs, conflitos, templates, ausência de valores de segredos. Registrar origem e adaptações na documentação do projeto. Entregar diff antes de mudança relevante.
4. Após aprovação, usar piloto de baixo risco sem publicação. A V3 recomenda começar com um especialista simultâneo por sessão Codex e um card em execução por quadro Hermes; verificar chaves/limites na versão instalada. Testar dois cards inofensivos para checar limite e dependências separadamente, sem trabalho ativo; rodar três tarefas pequenas e registrar tempo, retomadas, conflitos, agentes e checagens. Não elevar concorrência de escrita automaticamente.

## Handoff e recuperação

Usar ficha real `tasks/TASK_TEMPLATE.md`. Encaminhar ID/fila, objetivo/exclusões, critérios, base/branch/worktree, escritor ativo ou liberado, snapshot/diff (incluindo mudanças não commitadas relevantes), dependências, testes e próxima ação. Não usar chat como único checkpoint nem enviar logs brutos/segredos.

Se falhar ou estourar orçamento: consultar estado do card, evidências e atividade real do worker em modo leitura; verificar worktree e diff; preservar alterações. Não iniciar outro escritor, reiniciar por contador, limpar ou resetar automaticamente. A V3 prevê uma nova tentativa deliberada após causa transitória identificada; se repetir ou faltar acesso, bloquear com evidência e condição de retomada. Reusar card e checkpoint. Qualquer intervenção no host exige autorização.

## Entrega e publicação

Ler o `AGENTS.md` e `docs/RELEASE.md` da versão instalada. A V3 orienta fetch no início/retomada e antes da entrega se houver remoto configurado/acesso; conferir base e branch, preservar trabalho alheio e aceitar fast-forward somente quando seguro e autorizado. Sem pull/stash/rebase/reset/force-push automático. Commit local apenas de trabalho validado e autorizado; push/PR apenas no destino habilitado; confirmar SHA remoto após push. Não presumir `origin/main`. Sem merge automático; staging/produção exigem condições e permissão próprias. Banco, login, permissões, pagamentos e integrações que enviam mensagens exigem aprovação específica de produção. Recuperação de dados não equivale a reverter código.

## Exemplos de roteamento

| Pedido | Fluxo sugerido, sujeito à autorização |
| --- | --- |
| Corrigir texto de landing | Principal ou Developer sozinho; diff e check local; Reviewer opcional; sem publicação por padrão. |
| Criar dashboard | Coordenador define aceite; Architect se contrato complexo; Developer escreve; Tester se validação adicional; Reviewer em snapshot final; Security se dados/permissões. |
| Migração Supabase | `database-migration`, Architect/Security analisam, Developer prepara, Tester valida descartável após handoff, Reviewer revisa. Sem aplicação compartilhada implícita. |
| Avaliar stack de projeto existente | `stack-assessment` gera notas e backlog proposto; Architect/Security/Reviewer somente no escopo de leitura, sem trabalho de implementação. Coordenador prioriza e encaminha na fila oficial se autorizado. |

## Relação com a biblioteca

A V3 tem três workflows locais de projeto; as skills do Segundo Cérebro são referências transversais. Consultar o README geral e os READMEs especializados para selecionar complementos, em vez de copiar a biblioteca para cada projeto. Não assumir descoberta automática ou compatibilidade de wrappers fora da V3. Em caso de conflito com permissões do papel ou instruções vigentes, limitar o escopo e registrar divergência; nenhuma skill concede acesso.
