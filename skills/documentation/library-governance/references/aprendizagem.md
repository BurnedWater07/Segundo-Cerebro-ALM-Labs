# Aprendizado incremental

Ao fechar tarefa relevante, perguntar internamente: houve procedimento reutilizável, verificado e ainda não coberto? Se não, não criar candidato. Não adicionar uma chamada de modelo só para esta pergunta: aproveitar o resumo de encerramento já produzido. Não analisar conversas inteiras nem fazer mineração ampla de logs por padrão.

- Hermes: aproveitar aprendizado existente, /learn quando solicitado e registro de alteração nativa quando disponível. Não duplicar o que o mecanismo já capturou. Verificar versão e origem; não editar automaticamente skills distribuídas pelo Hermes/Hub. Ver `hermes-skill-management` para separar área experimental de execução oficial.
- Codex: ao terminar tarefa, registrar apenas a descoberta que generaliza. Sem execução automática do Codex para cada novo candidato. O agente pode acrescentar uma proposta pela fila local quando houver descoberta e autorização.
- Capturar mudanças por delta desde o último inventário confiável. Inventário de metadados e hashes é mecânico; avaliar conteúdo apenas se mudou ou houver candidato. Se um candidato já foi resolvido/rejeitado, reabrir somente com evidência nova ou pedido explícito. Uma rotina mensal pode criar um candidato de revisão de metadados, não uma auditoria completa automaticamente.

Formato de candidato: agente, chave temática canônica, tipo (criar/atualizar/consolidar/restringir/revisar), justificativa curta, referência de evidência sem segredo ou dado de cliente, prioridade. Dados de clientes, conversas, tokens, logs e diffs sensíveis ficam fora da fila. Usar o helper descrito no `skill-council` somente quando instalado/validado/autorizado; caso contrário, entregar a ficha compacta ao coordenador. Deduplicar na entrada. Não copiar o banco da fila, relatórios internos, autenticação ou estado do perfil para o GitHub.

Para revisar o que já foi aprendido, seguir `skill-council/references/historico.md` via catálogo. Nunca confundir uso de skill nativa com autoria do agente, nem copiar USER.md, MEMORY.md, sessões ou pendências brutas ao Codex.
