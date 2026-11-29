---
id: governanca.colaboracao-por-agentes
summary: Proposta de fluxo de acesso, trabalho, revisão e aprovação para colaboração por agentes.
owner: Mateus
access: internal
document_status: draft
sources:
  - AGENTS.md
  - governanca/regras.md
  - decisoes/DEC-0001-repositorio-inicial.md
---

# Colaboração por agentes — proposta

**Estado: proposta não aprovada.** A revisão do texto pelo coordenador não equivale à adoção por Mateus. O rascunho não concede acesso e não substitui a [governança vigente](regras.md) nem a [decisão inicial](../decisoes/DEC-0001-repositorio-inicial.md).

1. **Delimitar o acesso.** O coordenador registra tarefa, repositório, ambiente, ações permitidas, prazo e quem autorizou. Essa descrição não concede permissão técnica. Começar pela leitura das fontes necessárias; escrever somente se houver autorização explícita e apenas no worktree e na branch designados. Se faltar autorização ou acesso, registrar o pré-requisito e não executar a etapa afetada. Preferir acesso temporário e combinar com o responsável a revogação ao fim da tarefa. Não compartilhar credenciais entre agentes nem disponibilizar segredos ou dados de clientes; usar ambiente local e dados sintéticos.
2. **Isolar o trabalho.** Usar uma branch e um worktree por agente e tarefa, a partir da base indicada pelo coordenador. Conferir branch e estado antes de editar; preservar alterações alheias. O agente entrega o diff e não faz merge nem escreve diretamente na branch principal. Publicar branch ou abrir PR só se isso estiver autorizado na rodada.
3. **Validar e revisar.** Para mudanças de comportamento, demonstrar primeiro a falha com um teste, implementar a alteração e rodar novamente o teste e as verificações pertinentes. Para mudanças só documentais, conferir referências, fontes e consistência com as decisões vigentes. Entregar escopo, ambiente, verificações realmente executadas, resultados, lacunas e riscos, sem logs brutos ou dados sensíveis. Testes locais, mesmo quando verdes, não validam a versão publicada. O coordenador ou outro revisor autorizado, distinto do autor, confere o diff e as evidências antes da integração. Mudanças em regras globais, acesso ou segurança exigem revisão humana explícita.
4. **Separar integração de produção.** Revisão de código, testes verdes ou merge não autorizam produção. Antes de deploy, migração remota ou alteração de configuração ou dados em produção, obter aprovação explícita de Mateus para a revisão exata, o ambiente e a operação. Apresentar impacto, validações e plano de reversão ou recuperação. Sem aprovação, não executar; se a revisão ou o escopo mudar, pedir nova aprovação.

## Decisões de Mateus antes de adotar

- Aprovar, ajustar ou rejeitar o fluxo proposto de branch, worktree, revisão e integração. Definir quem pode revisar e quem pode integrar; revisão não é autorização para publicar.
- Definir quem pode conceder e revogar acesso por agente, com que escopo, por quanto tempo e onde registrar a autorização. A adoção do fluxo não autoriza alterações de permissões ou proteção de branch; elas ficam para decisão separada.
- Definir quem pode operar em produção e onde registrar a aprovação específica de cada operação.

Se o fluxo for adotado, registrar a decisão em [Decisões](../decisoes/README.md), indicar se complementa ou substitui algum ponto da DEC-0001 e só então atualizar a governança vigente. Até lá, o rascunho não altera regras nem controles técnicos.
