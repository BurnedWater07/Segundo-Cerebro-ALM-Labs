---
name: skill-council
description: >-
  Coordenar reunião agendada ou solicitada do Conselho de Skills da ALMI Labs entre Hermes e Codex. Use para triagem incremental, auditoria de aprendizados anteriores, revisão cruzada, relatório de propostas, divergências, feedback humano e segunda revisão antes de encaminhar publicação; não publicar nem ampliar permissões.
---

# Conselho de Skills

Usar somente por agendamento explicitamente configurado ou pedido de reunião/retomada. Conferir `governanca/conselho-de-skills.md`, `AGENTS.md`, regras vigentes e [protocolo](references/protocolo.md). Ler `library-governance` para decidir qualidade de candidata, e `skill-promotion` somente na etapa de aprovação/publicação. Uma fila Kanban de reuniões; o helper local é inbox e trava, não outra fila de execução. Se controles não homologados, rodar apenas piloto manual autorizado.

## Ciclo

Antes da primeira rodada, inventariar aprendizados já classificados conforme [revisão histórica](references/historico.md). Registrar candidatos de revisão por metadados e hash, não por transcrições. Em lotes de 2 ou 3, reservar uma vaga para histórico/rechecagem quando houver pendência. Uma revisão pode recomendar manter sem alterar.

1. **Triagem:** executar preflight determinístico instalado pelo operador; sem candidato elegível (novo, histórico ou rechecagem) ou com reunião ativa, encerrar. Reclamar lote atomicamente (até 3 candidatos), registrar um card único com ID da reunião, versão das skills e SHA base. Se agenda perdeu execução, não compensar com múltiplas reuniões. Não iniciar outro Conselho enquanto o anterior estiver pendente. Consultar [fila](references/fila.md) quando precisar operar helper. Sem acesso ao Codex, marcar bloqueio em vez de simular parecer.
2. **Preparação:** Hermes seleciona contexto por delta, identifica alternativas na biblioteca e no catálogo nativo, prioriza com critérios de `library-governance`. Um escritor por vez, branch/worktree isolada; congelar diff experimental e registrar evidências. Usar dados sintéticos e ler somente os arquivos pertinentes. Controle de segurança/governança ou skill nativa exige proposta separada; não autoeditar o mecanismo do Conselho.
3. **Revisão cruzada:** Codex CLI independente recebe fatos, base, arquivos/diff, perguntas e limites; preferir sandbox somente leitura. Ele avalia evidência, benefício, duplicidade, risco e consumo antes de emitir veredito próprio. Hermes responde às objeções; se divergência material e orçamento permitir, enviar uma réplica curta ao Codex. Se não houver consenso, registrar posições e encaminhar ao responsável. Proibir delegação recursiva e simulação de segundo agente. Não confundir provedor de modelo com agente separado.
4. **Relatório:** separar recomendadas, adiadas, descartadas, divergências e bloqueios. Incluir IDs, escopo, pareceres de ambos, evidência, validação, impacto, custos/uso medido, diff e snapshot exato. Usar [modelo](references/relatorio.md). Entregar resultado pelo Cron/Telegram autorizado; manter card e trava aguardando decisão. Encerrar sessão sem espera ativa, sem agendar polls de LLM e sem publicar.
5. **Após feedback:** retomar mesmo ID. Hermes interpreta seleção; Codex faz revisão final da revisão aprovada e do feedback em chamada distinta. Se houver mudança de conteúdo, base, escopo, dependência ou seleção que gere outro snapshot, apresentar novo diff e pedir aprovação desse snapshot. Se não houver mudança, confirmar veredito cruzado e encaminhar ao publicador autorizado via `skill-promotion`. Sem decisão clara ou revisão independente, bloquear publicação.
6. **Fechar:** registrar destino de cada candidata e resultado real (publicado, rejeitado, adiado, bloqueado). Não encerrar/reabrir automaticamente por timeout. Verificar SHA remoto se publicado, preservar revisão anterior, liberar trava somente depois de encerrar card e registrar destinos. Não promover logs, memória, relatórios privados ou dados de sessão ao repositório. Registrar cobertura do estoque histórico e data da próxima revisão quando pertinente.

## Orçamento inicial

Ver [orçamento](references/orcamento.md): até 3 candidatos por ciclo; uma chamada de revisão Codex antes e outra após feedback, uma terceira somente para divergência justificada; dois turnos substantivos por fase do Hermes como meta, sem chamadas extras para formatar. Meta total 20 mil tokens medidos (aviso a 15 mil, suspender novas chamadas a partir de 30 mil se telemetria disponível); não é limite garantido do provedor. Resumir por arquivo/linhas, não carregar transcrições, biblioteca completa ou skills irrelevantes. Se faltar dado de uso, registrar N/D e manter limites de candidatos e chamadas. Não sacrificar validação ou segurança para cumprir orçamento: adiar escopo e informar.
