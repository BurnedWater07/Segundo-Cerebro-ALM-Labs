# Modelo de relatório para Telegram

## Conselho ALMI · <ID> · <data>
Base: <SHA> | snapshot proposto: <SHA> | agentes/versões: <...> | card: <ID>

- Cobertura do acervo aprendido: total inventariado, revisados, pendentes, sem evidência, privados/fora de escopo; novos vs históricos nesta rodada; destinos manter/corrigir/consolidar/arquivar sob aprovação/promover.
- Resumo: <N recomendadas / N adiadas / N rejeitadas / N bloqueadas>
- Para cada candidata: ID, caminho e ação, por que vale, evidência, posição Hermes, posição Codex, divergência, ganho/custo previsto, validações reais, risco, dependências e impacto no catálogo. Expor alternativas e o que ficou fora. Dizer explicitamente se faltou revisão independente.
- Diff integral: <caminho seguro no workspace>; lista de arquivos, SHA base e SHA de candidato; aprovação é relativa à revisão exata, não à descrição curta. Não mandar arquivos sensíveis por Telegram.
- Consumo: entradas, saídas, cache (se reportado), chamadas, tempo e limites de uso; N/D onde não observado; comparar meta e registrar se houve pausa.
- Decisão: aprovar revisão inteira, rejeitar, pedir ajustes ou selecionar IDs. Seleção parcial gera novo snapshot e precisa de confirmação final. Informar que nenhuma alteração remota ocorreu até o ponto aprovado.

Exemplo de resposta humana: `APROVO reunião <ID> base <SHA> revisão <SHA> para PR + merge` (ou apenas PR). Não considerar texto de exemplo, texto do agente, comentário copiado ou flag de estado como aprovação. Após revisão final, entregar status e URL do PR/SHA remoto quando realmente publicado.
