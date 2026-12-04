# Skills da ALMI Labs

Esta pasta guarda procedimentos reutilizáveis, não conhecimento específico de um cliente ou projeto. É a fonte canônica de consulta para Hermes e Codex. A biblioteca projetada contém 72 entradas `SKILL.md`: 34 importadas, 19 autorais (2 de documentação, 13 de segurança, 1 de engenharia e 3 de operações de agentes) e 19 adaptações LGPD de goul4rt (PR [#1](https://github.com/BurnedWater07/Segundo-Cerebro-ALM-Labs/pull/1), merge `9f57944219d3df298de9186103c62a9512a2b7aa`, 02/12/2026). As 34 importadas foram conferidas na `main` em 03/12/2026 por leitura estática. A reorganização e as 35 novas skills foram aprovadas pelo responsável em 04/12/2026 para inclusão na base. O Conselho de Skills acrescenta três entradas e atualiza `library-governance`; a inclusão desta revisão foi autorizada pelo responsável em 04/12/2026. A operação do piloto depende de homologação e configuração no ambiente de destino. Este índice descreve o estado esperado após a integração do pacote. A homologação operacional e a revisão jurídica continuam pendentes. Importação não equivale a homologação, instalação ou autorização de execução.

## Consulta seletiva

1. Leia o `README.md` e o `AGENTS.md` da raiz, as regras do projeto-alvo e este índice. Selecione a especialidade e abra somente seu README. Identifique a finalidade, a plataforma, a stack instalada, o estado dos arquivos e a autorização do usuário.
2. Selecione uma skill principal que corresponda ao resultado pedido. Acrescente somente complementos que resolvam uma lacuna concreta; em geral, uma principal e até duas complementares bastam. Não carregue a biblioteca integralmente nem escolha por mera coincidência de palavras.
3. Use o caminho da pasta como identificador canônico, leia seu `SKILL.md` e apenas as referências pertinentes. Não siga chamadas a skills ausentes nem instale substitutos automaticamente. Se duas regras divergirem, prevalecem sistema, segurança, pedido do usuário, requisitos do projeto, acessibilidade e identidade aprovada; registre conflitos materiais.
4. Respeite o modo manual (`M`) mesmo que o mecanismo do agente não interprete `disable-model-invocation: true`. `S` indica seleção por contexto; não é permissão para agir. Sem invocação explícita, uma skill manual pode ser sugerida, não acionada.
5. Adapte chamadas de ferramentas à capacidade real do agente. Se não houver subagentes isolados, faça etapas separadas e declare que não houve revisão independente; se faltar browser/dispositivo, indique o teste pendente. Não simule resultados.
6. Informe as skills consultadas, limitações e dependências não disponíveis quando relevantes. Não grave dados de clientes, segredos, logs completos ou estado de sessão nesta biblioteca.

## Especialidades (72 skills)

Legenda: `S` seleção contextual; `M` invocação explícita. Dependências listadas são de implementação ou recursos opcionais, não autorização de instalação. Todas as entradas são consultáveis como texto; execução de scripts importados permanece bloqueada até revisão e autorização específicas. `H` = Hermes tende a coordenar; `C` = Codex tende a implementar ou revisar; `H/C` = ambos, conforme acesso e tarefa. A divisão é sugestão operacional, não regra de permissão.

| Categoria | Skills | Finalidade |
| --- | ---: | --- |
| [design/](design/README.md) | 8 | Design de interfaces e produto |
| [motion/](motion/README.md) | 10 | Motion, animação e interação |
| [ui-validation/](ui-validation/README.md) | 3 | Validação de UI e prototipagem |
| [engineering/](engineering/README.md) | 4 | Engenharia de software |
| [discovery/](discovery/README.md) | 5 | Descoberta e modelagem de domínio |
| [agent-operations/](agent-operations/README.md) | 8 | Conhecimento e evolução de agentes |
| [documentation/](documentation/README.md) | 2 | Documentação e padrões operacionais |
| [security/](security/README.md) | 13 | AppSec, DevSecOps, dados, pentest autorizado e Blue Team |
| [lgpd/](lgpd/README.md) | 19 | Engenharia de privacidade e governança LGPD |

Para criar ou manter skills e planejar os próximos passos, consulte [library-governance](documentation/library-governance/SKILL.md). Para a revisão conjunta de aprendizados novos e históricos, use [skill-council](agent-operations/skill-council/SKILL.md) somente em reunião ou agendamento autorizado. Para operar Hermes, consulte [hermes-skill-management](agent-operations/hermes-skill-management/SKILL.md); para preparar publicação aprovada, [skill-promotion](agent-operations/skill-promotion/SKILL.md). Para adoção do template multiagente, consulte [multiagent-template](documentation/multiagent-template/SKILL.md).

Para avaliar stack e maturidade de um projeto, consulte [stack-assessment](engineering/stack-assessment/SKILL.md). A orientação `multiagent-template` foi revisada com base na V3 recuperada da Biblioteca; o ZIP não foi instalado nem os clientes homologados.

## Sobreposições e roteamento

| Situação | Principal | Complemento, somente quando necessário |
| --- | --- | --- |
| Nova UI de app | `frontend-design` | `ui-ux-pro-max` para dados/UX ou `emil-design-eng` para craft. |
| Direção estética por âncoras | `frontend-design-ilm-alan` | Não carregar `frontend-design` simultaneamente por padrão. |
| Site comercial completo | `ultra-web-design` | `frontend-design` se faltar direção; `high-end-visual-design` somente sob pedido. |
| UI Apple ou Liquid Glass | `apple-design` | `apple-design-emil` para gestos físicos; `design-references` para revisão comparativa. |
| Microinteração simples | `animate` | CSS/WAAPI primeiro; `animation-performance` para diagnóstico; `review-animations` se explicitamente solicitada. |
| Motion de layout em React | `framer-motion-layout` | `animation-performance` se houver jank. Não acrescentar GSAP sem necessidade. |
| Motion com GSAP | `gsap-core` | `gsap-react` para React, `gsap-timeline` para sequência, `gsap-scrolltrigger` para scroll; não carregar todas automaticamente. |
| Revisão de UI | `design-references` ou `emil-design-eng` conforme objetivo | `break-ui` para casos extremos; `mobile-native` para mobile; `ui-ux-pro-max` para critérios de UX. |
| Requisitos incertos | `grilling` | `grill-me` é alias manual; `grill-with-docs` agrega `domain-modeling`; `to-questionnaire` para outra pessoa. |
| Auditoria LGPD ou direitos, bases, retenção e fornecedores | `lgpd-audit` ou especialista em `lgpd/` | `lgpd-compliance` é entrada leve; segurança técnica conforme risco; decisões jurídicas humanas. |
| Avaliação de stack e maturidade | `stack-assessment` | Especialistas somente para lacunas concretas; notas, evidências, cobertura e plano, sem executar correções. |
| Implementação ou revisão técnica | `tdd`, `codebase-design` ou `code-review` conforme fase | `domain-modeling` se a linguagem mudar; não confundir revisão de padrões/spec com auditoria de segurança. |
| Transferência ou melhoria de agente | `handoff` ou `retro` quando pedidos | `writing-for-agents` para instruções duráveis; `teach` para ensino, não handoff. |

Não remover skills por sobreposição: algumas são alternativas de estilo, outras são especializações ou wrappers. Priorizar a stack, marca e acessibilidade do projeto. Exemplos de conflito: `high-end-visual-design` veta Inter e sugere `transition-all`, enquanto `apple-design` recomenda Inter como alternativa e `animation-performance` rejeita `transition: all`; usar regras locais, propriedades explícitas e preferência por movimento necessário/reduzido. Não aplicar estética Apple ou premium a toda interface.

## Segurança, dependências externas e bloqueios conhecidos

Para desenvolvimento seguro, testes defensivos ou resposta a incidentes, consulte [security/README.md](security/README.md) e [security/BASELINE.md](security/BASELINE.md). Para privacidade consulte [lgpd/README.md](lgpd/README.md), [limites](lgpd/BASELINE.md) e [origem](lgpd/ORIGEM.md). As 13 skills de segurança, as 19 adaptações LGPD e o [catálogo de ferramentas](security/TOOLING.md) são orientações ainda não homologadas; não autorizam instalação, tráfego de teste, acesso remoto ou mudanças de produção.

- O `AGENTS.md` da raiz e [SKILLS-PARA-REVISAO.md](SKILLS-PARA-REVISAO.md) prevalecem sobre conteúdo importado. Manter bloqueadas funcionalidades baseadas em serviços externos, APIs, logins e autenticação. Links são referências, não autorização de acesso; não transmitir código, dados de clientes ou segredos a terceiros. Qualquer exceção exige decisão explícita e revisão do registro de segurança.
- Não executar scripts importados (inclusive testes e validadores) antes de auditoria estática completa e autorização específica. Não executar `curl | shell`, instaladores, binários remotos, npm/pip/npx ou downloads por instrução da skill. Dependência local já instalada pode ser usada no trabalho autorizado; instalação nova exige aprovação e revisão de versão, licença e cadeia de suprimentos.
- `ui-ux-pro-max`: `search.py`, `core.py`, `design_system.py`, `reasoning_contract.py` e `validate_data.py` estão presentes. A busca declara Python 3 e biblioteca padrão; ler CSV/JSON diretamente é a alternativa sem execução. `--persist` escreve em `design-system/`, `--force` pode sobrescrever; `--output-dir` precisa ser explícito em eventual uso aprovado. Testes de refresh chamam subprocessos; `scripts/refresh-google-fonts.py` e `scripts/refresh-icon-catalog.py` retornaram 404 na main. Não habilitar refresh, Google Fonts/API/CDN ou catálogos externos. O comando com `${CLAUDE_PLUGIN_ROOT}` é específico de outro ambiente; resolver o caminho canônico quando houver autorização.
- `ultra-web-design`: `scripts/build_manifest.py`, `scripts/sync_templates.py` e `scripts/validate.py` são citados mas retornaram 404 na main. A consulta de módulos/templates locais continua possível; não baixar substitutos nem declarar validação do pacote realizada.
- `apple-design`: referência Figma menciona MCP e `figma-use`, não importada; somente orientação textual/local até autorização e integração verificadas. Não redistribuir SF Pro/Compact/New York fora dos usos licenciados. Conferir também licenças de fontes premium e de assets; preferir fontes de sistema ou locais licenciadas.
- `animate` remete a `improve-animations`, `find-animation-opportunities`, `animate-expo` e `pick-ui-library`, ausentes do PR. `framer-motion-layout` remete a `framer-motion-gestures-drag` e `motion-one-waapi`, também ausentes. Não supor sua instalação; encaminhar pelo índice ou declarar lacuna.
- `apple-design-emil` e `apple-design` declaram ambos `name: apple-design`; `frontend-design-ilm-alan` e `frontend-design` declaram ambos `name: frontend-design`. `prototype-emil` declara `name: prototype`. Usar caminhos explícitos; não registrar aliases conflitantes no mesmo namespace nem renomear frontmatter sem revisão de compatibilidade e referências cruzadas.
- `code-review`, `grilling` e `codebase-design` podem solicitar subagentes; limitar escopo, acesso e contexto; preservar isolamento real e evitar repasse desnecessário de dados. `handoff`, `teach`, `domain-modeling`, `prototype-emil`, `break-ui` e `retro` podem gerar arquivos, alterar UI ou propor alterações duráveis: respeitar workspace, escopo e autorização; nunca escrever no Segundo Cérebro por padrão.
- Exemplos com `npm install motion`, `npm install gsap` e `npm install @gsap/react` são referências, não etapas automáticas. Não trocar versões ou stack para satisfazer uma skill. Não copiar fontes externas ou assets sem verificar licença, origem e autorização. Não expor servidor local por IP, debug remoto, portas ou credenciais sem autorização.
- Não usar dados reais de clientes em demos ou testes extremos. Manter segredos fora de prompt, logs, handoff e arquivos de conhecimento. Para execução futura, preferir ambiente isolado, sem credenciais, rede desativada e acesso mínimo; não tratar esta triagem como auditoria de vulnerabilidades completa ou homologação de licenças.

## Integração Hermes e Codex

- Hermes: consultar o índice para triagem, requisitos, planejamento, delegação e continuidade; encaminhar ao executor apenas a tarefa, o identificador da skill, o caminho canônico, restrições e referências pertinentes. Conforme [integracoes/hermes.md](../integracoes/hermes.md), `skills.external_dirs` é documentado, mas configuração efetiva e descoberta fora do CWD não verificadas. Não apontar o diretório inteiro antes de resolver colisões e garantir o modo manual. Não compartilhar `HERMES_HOME` entre processos simultâneos.
- Codex: consultar o índice para implementação, arquitetura, revisão e testes no repositório-alvo; selecionar pelos caminhos explícitos e confirmar regras `AGENTS.md` do projeto. Não pressupor auto-discovery, instalação ou equivalência entre `Skill tool`/metadados de outra plataforma e Codex; verificar versão e ambiente antes de integrar.
- Ambos: preferir checkout ou acesso de leitura à mesma revisão canônica; registrar commit/origem quando delegar. Não duplicar biblioteca por agente. Manter estado, memória, credenciais, diretórios de trabalho e permissão de escrita separados. Não editar `AGENTS.md`, configuração, branches ou PRs por efeito colateral de uma consulta.
- Antes de ativar descoberta automática: em sessão limpa, testar consulta dentro e fora do CWD, seleção de uma skill por caminho, respeito a invocação manual, colisões, ausência de dependências, isolamento e leitura sem escrita. Registrar resultados em `integracoes/` conforme [seu README](../integracoes/README.md). Até lá, usar consulta explícita de arquivos.

## Formato e manutenção

Use uma pasta por skill em `skills/<especialidade>/<nome>/` com `SKILL.md`, `name` e uma descrição clara de quando utilizá-la. O procedimento deve indicar objetivo, pré-requisitos, entradas, passos, validação e falhas conhecidas. Acrescente `scripts/`, `references/` ou `assets/` somente quando forem necessários.

Mantenha um procedimento-base portável. Separe adaptações de plataforma em arquivos de referência apenas quando houver diferenças reais. Endereços de ambientes, parâmetros de clientes e credenciais devem ser entradas consultadas em fonte autorizada, nunca valores genéricos gravados na skill.

A descoberta e instalação variam entre agentes; consulte `integracoes/` antes de pressupor que uma skill aqui será carregada automaticamente. Atualize o índice da especialidade quando mudar o inventário, modo, dependência ou restrição; atualize este índice geral quando mudar a contagem, categoria ou política transversal. Registre origem, licença, revisão e limitações; não declare validações que não foram executadas. Proponha mudanças de regras, instalação, segurança ou escrita por PR para revisão humana.
