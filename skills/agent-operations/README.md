# Conhecimento, continuidade e evolução de agentes (8)

Consulte [o índice geral](../README.md) para regras de segurança, modos de invocação e integração.

| Skill | Modo / agente | Finalidade e critério de consulta | Dependências / limites |
| --- | --- | --- | --- |
| [handoff](handoff/SKILL.md) | M · H/C | Resumir sessão para outro agente com decisões, pendências e sugestões de skills. | Diretório temporário isolado, contexto da sessão; redactar segredos e dados pessoais; não compartilhar automaticamente. |
| [retro](retro/SKILL.md) | M · H/C | Retrospectiva de sessão e propostas de melhoria do ambiente do agente. | `writing-for-agents`, logs autorizados, padrões e checks do projeto; mudanças de configuração exigem aprovação. |
| [teach](teach/SKILL.md) | M · H | Ensino progressivo com lições, missão e registros de aprendizagem. | `*-FORMAT.md`, workspace dedicado e HTML local; persistência apenas com autorização, sem dados sensíveis. |
| [wait-what](wait-what/SKILL.md) | M · H/C | Reexplicar resposta confusa com contexto e linguagem técnica simplificada. | `GLOSSARY.md` e `GLOSSARY-MAP.md` se existirem; respeitar idioma do usuário. |
| [writing-for-agents](writing-for-agents/SKILL.md) | S · H/C | Escrever instruções curtas, acionáveis e com carregamento progressivo para agentes. | `SKILL-MECHANICS.md` quando escrever skills; não alterar AGENTS.md ou políticas sem aprovação. |

| [hermes-skill-management](hermes-skill-management/SKILL.md) | S · H | Inventariar e gerenciar skills nativas, aprendidas, experimentais e externas. | Versão e perfil verificados; alterações de configuração, nativas e acessos sob aprovação. |
| [skill-council](skill-council/SKILL.md) | M · H/C | Revisão conjunta agendada, estoque histórico, relatório, feedback e segunda revisão. | Cron/Kanban e Codex independente homologados; inbox Python/SQLite autoral; sem publicação autônoma. |
| [skill-promotion](skill-promotion/SKILL.md) | M · H/C | Congelar e conferir diff, aprovação e encaminhar PR/merge autorizado. | Publicador separado, Git e helper autoral revisado; sem credencial de escrita nos agentes. |

## Seleção e limites

Use `handoff` para continuidade, `retro` para retrospectiva e `teach` para aprendizagem, quando solicitados. Para documentação do template ou manutenção da biblioteca, consulte [documentation](../documentation/README.md).
