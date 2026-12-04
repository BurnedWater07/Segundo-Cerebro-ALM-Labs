# Validação de UI e prototipagem (3)

Consulte [o índice geral](../README.md) para regras de segurança, modos de invocação e integração.

| Skill | Modo / agente | Finalidade e critério de consulta | Dependências / limites |
| --- | --- | --- | --- |
| [break-ui](break-ui/SKILL.md) | S · C | Estressar UI com dados extremos, vazios, RTL, textos e estados; reproduzir falhas. | `CATALOG.md`, ambiente de teste/render; dados sintéticos; toggle de demonstração não deve ir a produção sem aprovação. |
| [mobile-native](mobile-native/SKILL.md) | S · C | Melhorar experiência mobile web/PWA, toque, safe area, viewport, scroll. Não é React Native. | CSS/meta tags, browser/dispositivo real; inspeção remota ou acesso por IP só em ambiente autorizado; preservar zoom. |
| [prototype-emil](prototype-emil/SKILL.md) | M · H/C | Criar variantes realmente diferentes de UI com seletor visual e promover escolha. | `PICKER.md`, stack e browser; criar/remover superfícies somente no escopo autorizado; nome interno `prototype`. |

## Seleção e limites

Use dados sintéticos; protótipos e testes devem ficar no ambiente autorizado. Não promover variantes, remover arquivos nem expor servidor sem autorização. `prototype-emil` é manual e declara `name: prototype`.
