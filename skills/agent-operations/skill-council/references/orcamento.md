# Orçamento de inferência (piloto)

Valores abaixo são escolhas iniciais ajustáveis pelo responsável depois de três reuniões reais, não estimativas garantidas nem limites de faturamento.

| Limite | Piloto |
| --- | --- |
| Frequência | semanal, só se houver candidato elegível (inclusive histórico) |
| Candidatos | até 3 por lote; reservar 1 vaga histórica se houver; deduplicar e priorizar |
| Codex | 1 revisão inicial + 1 após feedback; no máximo 1 chamada adicional para divergência no ciclo normal |
| Hermes | 1 sessão de reunião + 1 retomada após feedback; até 2 turnos substantivos em cada fase como meta |
| Resumo de revisor | até 150 palavras/candidato; apontadores para arquivos |
| Relatório humano | até 500 palavras; diff integral em anexo local |
| Tokens | meta 20.000 por ciclo; alerta 15.000; suspender novas chamadas após 30.000 medidos, se disponível |
| Manutenção geral | metadados/hashes mensalmente; LLM apenas para candidato relevante |

## O que não gastar

1. Pré-check mecânico com `wakeAgent: false` quando vazio, pausado ou com reunião ativa. Nenhuma chamada do Conselho nesses ticks em versão que suporte o recurso. Se não suportar, usar cron do host controlado pelo operador para checar fila e disparar o único job elegível; não criar poll LLM alternativo. Não montar socket Docker para resolver isso.
2. Aproveitar fechamento da tarefa para gerar candidato curto, sem rodada de reflexão extra por tarefa. Capturar alteração de metadados/hashes incrementalmente, nunca reler todas as skills/logs por rotina. Usar Git/validador local para diffs, referências, frontmatter e nomes. Ferramentas determinísticas não precisam de modelo.
3. Perfil do Conselho com toolsets mínimos (arquivos/terminal autorizados, fila, skills; sem browser/MCP/delegação desnecessária), prompt curto, uma skill de entrada, referências sob demanda. Catálogo nativo inteiro pode consumir contexto mesmo sem corpos; medir. Não duplicar descrição e conteúdo em prompt. Não ligar o Curator LLM em paralelo no piloto.
4. Usar modelo já disponível compatível, esforço baixo/médio para triagem e revisão normal; aumentar esforço somente por risco concreto e autorização/orçamento. Não trocar provedor nem acionar fallback pago automaticamente. Segurança e privacidade de dados prevalecem sobre economia.
5. Medir tokens de entrada, cache, saída e raciocínio quando reportados por cada agente; não somar raciocínio/cache duas vezes se já incluídos no total. Codex CLI `--json` pode emitir uso em eventos de conclusão; checar versão, extrair apenas contadores e último parecer, não colar JSONL completo na sessão Hermes. Registrar chamadas, falhas, duração, limites da assinatura e N/D onde telemetria falta. Não estimar custo em reais sem tarifa/modelo conhecidos. Se ambos usarem mesma conta/limite Codex, contabilizar conjuntamente, não prometer cotas independentes.

## Comparação ilustrativa

Se 4 de 4 semanas estiverem vazias, o pré-check custa zero tokens de inferência do Conselho, não zero CPU. Se 2 tiverem candidatos, somente 2 reuniões disparam; a economia de reuniões é 50%, não necessariamente de tokens totais. Meta 20 mil por ciclo x 4 ciclos cheios = 80 mil tokens planejados/mês; 2 ciclos = 40 mil. Medir custo real e ajustar lotes. Não é previsão de uso nem garantia. Aprovações/alterações posteriores podem exigir nova revisão autorizada, registrada no orçamento da mesma reunião. Ao atingir teto, preservar estado e pedir novo orçamento, sem publicar revisão incompleta.

**Estoque anterior:** inventário inicial sem modelo; revisão semântica em lotes semanais, não uma leitura integral. Meta de revisar primeiro o que está em uso, obsoleto, inseguro ou duplicado. Uma vez revisado, só reabrir por delta, evidência nova, revisão de validade vencida com motivo ou pedido. A revisão de validade trimestral é uma sugestão de triagem por metadados, não promessa de ler todo o acervo a cada trimestre.
