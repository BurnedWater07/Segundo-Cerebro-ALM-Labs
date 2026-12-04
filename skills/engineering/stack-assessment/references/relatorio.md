# Modelo de relatório de avaliação

Preencher apenas com informações verificadas ou estados explícitos. Não publicar dados sensíveis. Propor o arquivo de destino no repositório do projeto quando persistência for solicitada; não criar automaticamente.

## 1. Resumo executivo

Projeto | revisão (SHA/snapshot) | ambiente | data | objetivo/maturidade | modalidade (estática, medição autorizada, proposta) | escopo | matriz/perfil de pesos.

- Média ponderada /10: ...; média simples /10: ...; cobertura ponderada: ...%; categorias aplicáveis: ...; denominador observado: ... .
- Classificação da nota: ...; suficiência de evidência: parcial/suficiente no escopo; parecer de bloqueios: bloqueado/pendente/sem bloqueio identificado.
- Principais pontos fortes, riscos, oportunidades, limitações e recomendação de direção.

## 2. Inventário e parecer da stack

| Camada | Tecnologia | Versão declarada / resolvida / implantada | Evidência | Adequação e restrições | Decisão e motivo |
| --- | --- | --- | --- | --- | --- |
| ... | ... | ... | ... | ... | manter / otimizar / atualizar / substituir / remover / investigar |

## 3. Scorecard

| ID / categoria | Peso | Nota /10 | Cobertura k/a e % | Evidência chave | Lacuna ou achado |
| --- | ---: | ---: | --- | --- | --- |
| SEC | 16 | ... | ... | ... | ... |
| DAT | 12 | ... | ... | ... | ... |
| PERF | 10 | ... | ... | ... | ... |
| ARC | 10 | ... | ... | ... | ... |
| UX | 8 | ... | ... | ... | ... |
| UI | 6 | ... | ... | ... | ... |
| QA | 10 | ... | ... | ... | ... |
| OPS | 8 | ... | ... | ... | ... |
| REL | 6 | ... | ... | ... | ... |
| INT | 5 | ... | ... | ... | ... |
| MAI | 5 | ... | ... | ... | ... |
| FIT | 4 | ... | ... | ... | ... |

Para rastreabilidade, anexar cada controle (SEC1 a FIT4) com nota 0-4/U/N/A, justificativa, fonte, tipo (observado estático/testado/declarado), data/revisão e evidência pendente. Apresentar gráfico simples apenas se ajudar; nunca substituir as fontes ou a cobertura.

## 4. Achados e lacunas

| ID | Controle(s) | Estado | Evidência | Impacto/risco | Recomendação | Prioridade |
| --- | --- | --- | --- | --- | --- | --- |
| A-001 | ... | confirmado / hipótese / U | ... | ... | ... | P0/P1/P2/P3 |

Registrar pontos positivos com a mesma disciplina de evidência. Para risco crítico desconhecido, sugerir verificação autorizada, não um exploit.

## 5. Plano de melhoria

| Ordem | Ação e resultado | Achados | Prioridade | Esforço P/M/G | Dependências | Papel sugerido | Aceite/teste |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ... | ... | ... | ... | ... | ... | ... | ... |

Separar correções imediatas, melhorias de próximo ciclo, evolução estrutural e investigações. Para trocas de stack: comparar manter/otimizar versus trocar, explicitar custos, migração e validação. Não prometer aumento numérico da nota sem evidência de reavaliação. Registrar métricas-alvo e como medir.

## 6. Validação e próxima rodada

Fontes, comandos autorizados que realmente rodaram e resultados; testes não realizados, acesso faltante, ambiente, escopo de amostragem, gate de aprovação; mesma revisão/perfil para baseline e comparação; mudanças de matriz declaradas. Se usar template multiagente, encaminhar as ações ao coordenador e propor fichas na fila oficial (não registrar duas filas).
