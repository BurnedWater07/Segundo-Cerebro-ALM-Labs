# Integracao do Conselho: roteiro de homologacao

Estado: piloto proposto. A VPS, perfis, volumes e autenticacao real nao foram inspecionados nesta rodada. Nao instalar nem alterar container automaticamente. Preservar copia local existente, configurações e memorias. Os comandos abaixo sao de diagnostico/operacao assistida, nao um instalador.

## 1. Descobrir e registrar

No perfil Hermes real: `hermes --version`, `hermes skills --help`, `hermes journey --help`, `hermes cron create --help`, `hermes kanban --help`, `hermes curator --help`. Em separado, `codex --version`, `codex exec --help`. Confirmar que Codex CLI e uma execucao independente, com ambiente/sandbox de leitura restrito, e nao apenas Hermes usando o modelo Codex. Confirmar caminhos no container e host, volume persistente, timezone da agenda, entrega Telegram privada/autenticada, origem/escopo de credenciais, skill discovery e suporte a `wakeAgent`. Ler somente campos relevantes, sem `env`, dump de config, auth, logs ou chaves. Se a CLI nao existir, pedir instalacao autorizada; nao montar docker.sock nem acessar root para contornar.

## 2. Preparar ambiente local

Resolver primeiro estado da consolidacao das 69 skills e 403 GitHub. Aplicar incremento deste pacote sobre a proposta consolidada, nao diretamente na main antiga; validar diff, preservacao das 34 importadas, hashes e indices. Usar worktree experimental derivada da revisao oficial, checkout oficial separado; nao sobrescrever copia existente, nao automatizar reset/stash/clean. Proteger AGENTS, governanca, scripts instalados, credenciais e configuracao com permissoes reais. Configurar `skills.create_dir` para area experimental se suportado e isolado; `external_dirs` para biblioteca oficial se necessario. Verificar precedencia e colisao entre copias (nao registrar o mesmo path duas vezes), preferir perfil dedicado. Manter memoria separada. Comecar com gate nativo de escrita ligado; liberar escrita experimental somente apos teste de fronteira. Nao desativar aprovacao global para ganhar conveniencia.

## 3. Instalar helpers revisados (operador)

Copiar `council_queue.py` revisado a diretorio de scripts do perfil Hermes aceito pelo Cron, com arquivo/configuracao protegido; criar volume privado persistente para SQLite. O caminho de script deve permanecer no diretorio autorizado de scripts do perfil. Definir `ALMI_COUNCIL_DB` para execucoes do helper, inclusive preflight do Cron, por wrapper local confiavel se a variavel nao for herdada; confirmar no teste. Inicializar `python3 council_queue.py --db /CAMINHO/PRIVADO/inbox.sqlite3 init` uma vez. Nenhuma dependencia pip/npm. Copiar `verify_release.py` para ambiente de publicacao separado, fora do alcance de escrita dos agentes. O script nao publica; instalar somente apos revisao. Usar Git confiavel, manifesto privado e verificacao remota pelo operador.

## 4. Levantar aprendizado anterior

Seguir `skills/agent-operations/skill-council/references/historico.md`: inventario local do Journey, pendencias, skills existentes e material do Codex. Revisar procedencia e privacidade; registrar candidatos sanitizados, sem copiar memorias brutas. O primeiro lote deve incluir um item historico e, se existir, um novo. Não executar Curator nem apagar/arquivar durante descoberta. Mostrar saldo e origens de aprendizado nao verificadas.

## 5. Homologar em ordem

A. Fila vazia: preflight `wakeAgent:false`, sem inferencia. Adicionar candidato sintetico, duplicar, checar dedupe; iniciar um lote e confirmar segundo claim recusado; preflight falso enquanto aguardando. Testar falha/reinicio, recuperar ID e fechar explicitamente.
B. Hermes: selecionar skill por caminho, dentro/fora do CWD; testar escrita experimental e falha de escrita no oficial/controles; verificar guard e modo manual; comparar status Git antes/depois.
C. Codex: uma revisao manual sintetica sem rede, sem escrita, sem segredos; registrar parecer independente, uso quando disponivel, identificar se modelo/provedor compartilha cota. Nao usar modo de sandbox irrestrito. Verificar leitura do pacote de evidencias e negacao de acesso a dados privados.
D. Kanban: um card vinculado ao ID, bloqueio enquanto aguarda, retomada por feedback do responsavel, nao por polling. Sem consenso e sem permissao: permanecer bloqueado. Teste de selecao parcial gera novo snapshot.
E. Publicador: testar verificacao mecanica em repo temporario, manifesto exato e negativas (base/head/path divergentes, checkout sujo, script/controle). Testar canal de aprovacao autenticado e impossibilidade de agente escrever manifesto ou acessar credencial. Testar PR remoto somente com autorizacao especifica e branch de teste apropriada. Nao afrouxar protecao de main. Rejeicao de permissao bloqueia.
F. Teste de entrega Telegram e orcamento real: mensagens privadas autorizadas; sem log bruto; relatorio com decisoes, metrica de tokens quando disponivel e diff local seguro. Um piloto manual completo antes de ativar agendamento.

## 6. Agendamento (apos homologacao)

Configurar pelo `cronjob_manage` ou CLI real da versao instalada: nome `ALMI Skills Council`, semana sexta-feira 16h, timezone America/Sao_Paulo (verificar conversao do scheduler, nao presumir UTC), script pre-check instalado e somente `skill-council` como skill de entrada. Prompt curto: "Execute a rodada elegivel do Conselho; use o helper para reclamar o lote. Sem candidato ou com reuniao ativa, encerre. Entregue o relatorio, bloqueie aguardando aprovacao; nunca publique nesta fase." Entrega Telegram privado. Sem continuity de transcricoes, sem job de polling LLM e sem cron do Codex duplicado. Usar `wakeAgent:false` na ultima linha quando vazio/ativo; se recurso ausente, operador usa gatilho deterministico local compatível ou mantem manual. Não criar automacao neste ChatGPT: o ciclo precisa rodar na VPS.

Retomada: receber feedback pelo canal autenticado; reconciliar ID/SHA, realizar segunda revisao e, se necessario, novo snapshot e aprovacao. O piloto deixa push/PR/merge a cargo do publicador/operador; automatizar somente depois de estabelecer receptor autenticado, credencial isolada e consumo unico da aprovacao. Arquivar estado apenas apos resultado real. Rollback: pausar cron, preservar worktrees e inbox, restaurar config anterior aprovada e reverter commits por PR, sem apagar memoria ou historico.

## Fontes

- Hermes: https://hermes-agent.nousresearch.com/docs/user-guide/features/skills ; https://hermes-agent.nousresearch.com/docs/user-guide/features/memory ; https://hermes-agent.nousresearch.com/docs/user-guide/features/curator ; https://hermes-agent.nousresearch.com/docs/user-guide/features/cron ; https://hermes-agent.nousresearch.com/docs/guides/cron-script-only ; https://hermes-agent.nousresearch.com/marketplace/skills/hermes/autonomous-ai-agents/codex . Documentacao verificada em 04/12/2026, disponibilidade real depende da versao.
- Segundo Cerebro: `integracoes/hermes.md`, `governanca/regras.md`, `governanca/colaboracao-por-agentes.md`, `AGENTS.md`, indices e `multiagent-template` V3. Proposta nao muda automaticamente regras existentes.
