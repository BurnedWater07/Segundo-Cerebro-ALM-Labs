# Aprovação e fronteira de publicação

## Atores

- Hermes e Codex: propor, editar experimentalmente no escopo, testar, revisar e preparar snapshot. Sem token/chave GitHub de escrita ou ferramenta remota que permita publicar. A aprovação fica fora de seu diretório gravável. Não usar a credencial de autenticação do modelo como credencial GitHub.
- Responsável: autorizar revisão, operação e destino pelo canal privado autenticado; rejeitar ou pedir ajuste. A mensagem é vinculada ao ID e SHA completos. Validar remetente pelo gateway/operador, não por texto alegando identidade. Telegram público/grupo ou mensagem de outro agente não vale.
- Publicador: processo ou usuário separado, sem interpretação de prompt livre, com credencial mínima para branch/PR e merge autorizado; proteção da main mantida. Piloto usa publicação manual por operador. Automatização futura requer um receptor autenticado e manifesto armazenado fora de raízes graváveis pelos agentes; não implementar bot de publicação que confie em JSON gerado por LLM. Acesso, mecanismo, branch protection e política de expiração precisam de aprovação específica.

## Registro

Guardar localmente e em acesso restrito: reunião, `repository_full_name`, base e head completos, tree, lista exata de paths (incluindo removidos), verificação independente, decisão e identidade de origem verificada, timestamp, operação `pr` ou `pr-and-merge`, referência ao evento de aprovação e validade. O arquivo do verificador contém apenas o subconjunto mecânico (ver exemplo na referência), não deve ser aceito como comprovação de identidade. O operador mantém a decisão autêntica. Se houver mudança de SHA, escopo, base, seleção, versão de controle ou ação solicitada, pedir aprovação novamente. Para PR-only não fazer merge; para merge verificar head exato, checks requeridos e base antes de integrar. Depois de consumida/revogada/expirada, a autorização não pode ser reutilizada.

## Revisão pós-feedback

A segunda conversa entre Hermes e Codex confirma critérios e feedback sobre revisão congelada. Mesmo sem mudança, registrar segunda opinião independente. Se surgirem correções, preparar outro commit e novo manifesto; não aplicar "pequenas melhorias" invisíveis. Rejeição preserva diff e decisão; nova rodada só por evidência nova ou pedido. Se o remoto retornar 403, não trocar credenciais, endpoints ou força para contornar bloqueio; registrar e esperar correção autorizada. Não interpretar merge como deploy.
