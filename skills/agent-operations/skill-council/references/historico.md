# Auditoria do aprendizado acumulado

Primeira rodada = constituir inventario; nao presumir que tudo que foi salvo continua correto. A revisao semantica sera gradual, e nao uma reauditoria integral semanal.

## Inventario inicial (local, somente leitura)

1. Hermes: confirmar versao, perfil e `hermes journey --help`; usar `hermes journey list` quando suportado. Consultar catalogo nativo/local/externo, `hermes curator status` e `/skills pending` quando disponiveis. A jornada registra skills criadas OU usadas e memorias; nem todo item e uma skill autoral. Em CLI/desktop ha visualizacao da jornada; nao pressupor `/journey` no Telegram. Nao usar comandos de edicao/exclusao.
2. Codex: catalogar procedimentos que ja foram salvos em skills, instrucoes e notas de projeto autorizadas. Conferir escopo e fonte real, sem presumir uma ferramenta equivalente a Journey. Segundo Cerebro: ler indice, nomes, revisoes e origem; comparar apenas itens pertinentes. Registrar pendencias da publicacao original das 69 skills; nao fingir que estao na main.
3. Criar inventario privado e versionado localmente por ID opaco, origem, tipo, caminho/referencia autorizada, revisao/hash do artefato, ultima revisao, sinal de uso (quando disponivel), estado, risco e proximidade de novo uso. Para skills considerar tambem referencias/assets alterados. Ausencia de telemetria = desconhecido, nao 'sem uso'. Usar metadados e hash local antes de qualquer leitura por modelo. Nao copiar o JSON bruto do Journey, MEMORY.md, USER.md, logs de conversas ou pendencias de skills a outro agente ou ao GitHub. O export pode conter dados pessoais e segredos. A fonte continua local.
4. Separar fatos/preferencias do usuario, procedimentos de projeto, habilidades reutilizaveis e propostas pendentes. O Hermes revisa fatos privados no proprio perfil, sob autorizacao especifica; Codex recebe somente uma abstracao procedural sanitizada se houver beneficio. Nao promover memoria inteira. Nao aprovar/rejeitar pendencias nativas nem arquivar/apagar nada durante inventario.

## Fila de revisao

Prioridade 2: risco, contradicao com regra, mudanca de ferramenta/versao, procedimento critico ou duplicidade com efeito operacional. Prioridade 1: aprendizado reutilizado recentemente ou proximo de uso. Prioridade 0: restante. Evidencia insuficiente permanece pendente de verificacao, nao e conhecimento validado. Para cada item elegivel, inserir candidato `historical-review` com ID canonico, hash de revisao do material sanitizado, uma frase de justificativa e ponteiro de evidencia. Se nao for seguro resumir, deixar fora e reportar quantidade. Fatos sem carater procedural ficam na fonte apropriada.

O lote semanal tem no maximo 3 candidatos e reserva uma vaga historica quando houver estoque e pelo menos duas vagas. Um item antigo nao ganha prioridade so pela idade. Se a primeira auditoria tem muitos itens, o relatorio deve mostrar total e saldo, sem despachar chamadas adicionais. O operador pode autorizar uma rodada maior explicitamente, fora do piloto. Um ciclo sem novo aprendizado pode ainda revisar estoque historico. O preflight continua silencioso quando nada estiver elegivel.

## Avaliacao conjunta

Perguntar por item: o procedimento ainda funciona? Resolve uma tarefa recorrente? Ha evidencia reproduzivel? A fonte oficial mudou? Alguma skill existente cobre a mesma finalidade? Vale para Hermes, Codex, ambos ou apenas um projeto? Existe risco, dependencia ou custo permanente de contexto? Comparar alternativas por `library-governance`.

Classificar destino: manter; corrigir/atualizar; consolidar como proposta; transformar fato em documentacao/memoria adequada; manter somente local; promover como skill corporativa; propor arquivamento (reversivel, exige aprovacao); descartar candidata sem apagar original; bloquear por risco/privacidade/evidencia. Registrar pareceres independentes e decisao, revisao analisada e data. Toda mudanca de conteudo segue a aprovacao exata. Nenhuma exclusao automatica, inclusive de nativas e memorias.

## Reavaliacao continua

Mensalmente comparar inventario/metadados/hash com baseline. A cada 90 dias sugerir triagem de validade dos itens de maior impacto, sem reler todo o acervo. Gerar `recheck` apenas quando houver mudanca, nova evidencia, novo uso relevante, validade vencida com motivo concreto ou pedido explicito. Nao repetir rejeitada sem fato novo. Uma chave de revisao diferente deve refletir material novo ou rechecagem justificada, nao data aleatoria. Registrar motivo, data de ultima verificacao e proxima quando pertinente. Se nao houver fonte confiavel, marcar desconhecido. O Conselho nao minera conversas brutas para fabricar novas propostas.

Fonte oficial consultada em 04/12/2026: https://hermes-agent.nousresearch.com/docs/user-guide/features/memory (Learning Journey), https://hermes-agent.nousresearch.com/docs/user-guide/features/curator e https://hermes-agent.nousresearch.com/docs/user-guide/features/skills . Validar recursos no cliente instalado.
