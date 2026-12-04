---
name: library-governance
description: >-
  Criar, atualizar, importar, classificar e auditar skills da ALMI Labs. Use para autoria de procedimentos reutilizáveis, qualidade, redundâncias, dependências, índices, aprendizado local e evolução da biblioteca; encaminhe revisões conjuntas ao skill-council e publicação ao skill-promotion.
---

# Governança da biblioteca de skills (v2)

Consultar `AGENTS.md`, `governanca/regras.md`, `skills/README.md`, `skills/SKILLS-PARA-REVISAO.md` e o índice da especialidade pertinente. Para escrever instruções, localizar `writing-for-agents` e seu `SKILL-MECHANICS.md` pelo catálogo. Conferir o estado de `governanca/conselho-de-skills.md`: uma proposta não concede permissões. Para uma reunião, usar `skill-council`; para operação específica do Hermes, `hermes-skill-management`; para publicação, `skill-promotion`. Não carregá-las todas por padrão.

## Decidir se vale criar uma skill

1. Identificar uma necessidade comprovada: procedimento não trivial repetível, erro recorrente resolvido, lacuna real, correção do responsável ou padrão aprovado. Registrar evidência sanitizada e próximo uso provável. Um fato, preferência ou detalhe de projeto pertence à memória/documentação adequada, não a uma skill global.
2. Procurar por nome, finalidade e gatilhos nos índices e nas competências nativas relevantes. Ler somente as candidatas plausíveis. Se procedimento equivalente existir, preferir patch pequeno ou referência complementar. Criar nova skill apenas se houver finalidade distinta. Para uma sugestão de aprimoramento sem evidência, registrar hipótese ou adiar.
3. Escolher categoria existente e escopo (local experimental, corporativo, nativo). Manter uma pasta canônica `skills/<especialidade>/<nome>/SKILL.md`; preservar nomes importados até revisão de compatibilidade. Registrar origem, versão, licença e dependências. Nunca duplicar pacote só para outro agente.
4. Redigir gatilho breve, entradas, workflow acionável, restrições e critérios de conclusão. Colocar ramos opcionais em referências. Consultar [qualidade.md](references/qualidade.md) para critérios e triagem. Usar descrição curta: toda descrição carregada tem custo permanente. Evitar listas de sinônimos, regras já canônicas e tutorial genérico.
5. Antes de usar, validar estrutura, frontmatter, nomes, links, dependências, modo de invocação e adequação ao cliente. Verificar scripts como texto; nenhum script importado, instalação ou tráfego de teste sem autorização específica. Testar comportamento com exemplos sintéticos e comparar com o procedimento anterior quando aplicável. Atualizar índice da categoria e geral se inventário/gatilho/política mudou.
6. Se houver autorização de aprendizagem local, alterar somente worktree experimental designado, mantendo escritor único, escopo e diff. Proteger políticas, skills do próprio Conselho, configuração, credenciais e upstream nativo. Registrar candidato compacto para revisão; conservar evidências e reversão. Se não houver ambiente autorizado, apenas propor diff. Não promover alterações experimentais por estarem em Git local.

## Evolução

| Fase | Critério de avanço |
| --- | --- |
| Organização | Inventário, índices e conteúdo importado preservados. |
| Identificadores | Colisões, precedência e referências verificadas. |
| Segurança | Origem, licença, scripts e dependências avaliados; escopo explícito. |
| Integração | Descoberta por caminho e em sessão limpa; modos e isolamento testados em Hermes/Codex. |
| Aprendizado | Candidatos com evidência, curadoria conjunta, revisão humana e publicação verificável. |

Consultar [qualidade.md](references/qualidade.md) para criação, melhoria ou consolidação; [aprendizagem.md](references/aprendizagem.md) para capturar candidatos e diferenciar local/nativo/corporativo. Não converter rascunhos de governança em regras ativas. Registrar integração validada em `integracoes/` e decisões aprovadas em `decisoes/`; estado de reunião fica fora da biblioteca, no Kanban e na fila de candidatos.

## Entrega

Relatar revisão base, caminho/escopo, necessidade e alternativas, evidência, riscos/licença/dependências, diff, validações reais e pendências. Para exclusão, atualização de governança, alteração de permissões, publicação ou configuração, obter aprovação específica. Se faltar evidência ou ferramenta, indicar a lacuna e parar na etapa afetada.
