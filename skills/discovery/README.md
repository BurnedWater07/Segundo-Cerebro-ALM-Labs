# Descoberta, requisitos e modelagem de domínio (5)

Consulte [o índice geral](../README.md) para regras de segurança, modos de invocação e integração.

| Skill | Modo / agente | Finalidade e critério de consulta | Dependências / limites |
| --- | --- | --- | --- |
| [grilling](grilling/SKILL.md) | S · H | Entrevista em rodadas para testar decisões e dependências; pesquisar fatos antes de perguntar. | Contexto do projeto e subagente de pesquisa se disponível; não usar em pedidos de execução já definidos. |
| [grill-me](grill-me/SKILL.md) | M · H | Atalho explícito para `grilling`. | Skill `grilling`; wrapper, não segundo processo. |
| [grill-with-docs](grill-with-docs/SKILL.md) | M · H/C | Entrevista com documentação das decisões e termos. | `grilling` + `domain-modeling`; escrita apenas no projeto autorizado. |
| [domain-modeling](domain-modeling/SKILL.md) | S · H/C | Refinar linguagem de domínio, resolver ambiguidades e registrar ADRs. | `GLOSSARY-FORMAT.md`, `ADR-FORMAT.md`, glossários e ADRs do projeto; não gravar decisões não aprovadas. |
| [to-questionnaire](to-questionnaire/SKILL.md) | M · H | Transformar lacuna de decisão em questionário para especialista ou cliente. | Contexto e perfil do destinatário; gerar rascunho, não enviar sem autorização. |

## Seleção e limites

`grill-me` é um atalho de `grilling`; `grill-with-docs` combina `grilling` e `domain-modeling`. Não execute entrevistas redundantes nem registre decisões não aprovadas.
