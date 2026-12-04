# Design de interfaces e produto (8)

Consulte [o índice geral](../README.md) para regras de segurança, modos de invocação e integração.

| Skill | Modo / agente | Finalidade e critério de consulta | Dependências / limites |
| --- | --- | --- | --- |
| [frontend-design](frontend-design/SKILL.md) | S · H/C | Direção visual original para UI nova ou redesign; opção geral de criação. | Stack e ativos do projeto; `LICENSE.txt`; fontes locais licenciadas. |
| [frontend-design-ilm-alan](frontend-design-ilm-alan/SKILL.md) | S · H/C | Explorar uma das oito âncoras estéticas com tokens e conteúdo real; alternativa à anterior. | Tokens CSS, fontes/ativos existentes; `LICENSE.txt`; nome interno duplicado. |
| [high-end-visual-design](high-end-visual-design/SKILL.md) | M · H/C | Estética premium, editorial e microinterações, apenas se solicitada. | Exemplos React/Tailwind/Motion, fontes e ícones opcionais; não impor estilo, instalar fontes ou sacrificar desempenho. |
| [ultra-web-design](ultra-web-design/SKILL.md) | S · H/C | Sites comerciais, landing pages, e-commerce, conteúdo, implementação e QA abrangente. Usar caminho mínimo para ajustes pequenos. | `modules/`, `templates/`, stack instalada e browser se disponível; três scripts de manutenção ausentes; não publicar nem criar todos os artefatos automaticamente. |
| [ui-ux-pro-max](ui-ux-pro-max/SKILL.md) | S · H/C | Consultar recomendações de UX, paletas, tipografia, acessibilidade, gráficos e stacks; não substituir direção de marca. | `data/`, `references/`; busca Python 3 declarada sem dependências externas, mas scripts não homologados; ler dados locais sem executar; Google Fonts/API/Phosphor na manutenção. |
| [design-references](design-references/SKILL.md) | S · H/C | Revisão contra um design system escolhido (Material 3, Apple HIG, Tailwind UI, Ant Design, shadcn/ui). | Referências textuais locais; links externos opcionais; `.claude/design-style.md` só se existir e for aplicável. |
| [apple-design](apple-design/SKILL.md) | S · H/C | HIG, Liquid Glass, UI Apple e marketing Apple; usar referências por tipo de superfície. | `references/`; CSS/React/Tailwind opcionais; Figma/MCP não autorizado; SF Pro restrita, preferir fontes locais licenciadas. |
| [emil-design-eng](emil-design-eng/SKILL.md) | S · H/C | Polimento geral de componentes, interação, motion e revisão de craft. | CSS/JS/Motion conforme projeto; sobrepõe skills de motion especializadas; não impor instalação. |

## Seleção e limites

Escolha uma direção visual principal. Use `ui-ux-pro-max` para critérios de UX, não para substituir a marca; `ultra-web-design` para sites completos. Os nomes internos de `frontend-design-ilm-alan` e `frontend-design` colidem. Para UI Apple, complemente com [motion](../motion/README.md) somente se houver gestos ou física de interação.
