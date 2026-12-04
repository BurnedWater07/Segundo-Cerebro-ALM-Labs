# Engenharia de software (4)

Consulte [o índice geral](../README.md) para regras de segurança, modos de invocação e integração.

| Skill | Modo / agente | Finalidade e critério de consulta | Dependências / limites |
| --- | --- | --- | --- |
| [code-review](code-review/SKILL.md) | S · C | Revisar diff em dois eixos: padrões do repositório e aderência à especificação. | Git, ref válida, spec/issue, padrões e subagentes isolados se disponíveis; revisão não concede permissão para corrigir ou publicar. |
| [codebase-design](codebase-design/SKILL.md) | S · C | Projetar módulos profundos, interfaces pequenas, seams e testabilidade. | `DEEPENING.md`, `DESIGN-IT-TWICE.md`; subagentes opcionais para alternativas; respeitar ADRs existentes. |
| [tdd](tdd/SKILL.md) | S · C | Implementação ou correção test-first, red-green-refactor e testes de integração. | Runner já existente, `tests.md`, `mocking.md`, glossário/ADRs; só executar testes do projeto autorizados e inspecionados. |

| [stack-assessment](stack-assessment/SKILL.md) | S · H/C | Avaliar stack e maturidade em 12 categorias, 48 controles, nota ponderada, cobertura, lacunas e plano. | Repositório e evidências autorizados, rubrica e modelo; não instalar, testar ou editar por reflexo. |

## Seleção e limites

Separe especificação, implementação e revisão. `code-review` não é auditoria de segurança; se não houver subagentes isolados, declare a limitação. Para segurança consulte [security](../security/README.md).
