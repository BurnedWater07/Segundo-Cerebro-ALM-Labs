# Fontes de evidência e seleção especializada

Resolver os nomes pelo `skills/README.md` da revisão canônica; os caminhos podem mudar. A biblioteca de segurança autoral foi proposta em 04/12/2026 e sua publicação precisa ser conferida. Skill ausente: registrar lacuna e avaliar controles localmente, sem instalar substituto. Invocação manual exige pedido explícito. Uma skill complementar não amplia acesso ou escopo.

| Camada / controle | Evidência preferida | Complemento quando houver lacuna |
| --- | --- | --- |
| Segurança web/API | Rotas, middleware, permissões, validação, testes negativos, configuração sanitizada; relatórios locais autorizados | `secure-code-review`, `api-security`, `secrets-management`, `dependency-audit`, `lgpd-compliance`, `threat-modeling` conforme risco |
| PostgreSQL/Supabase | Migrations, schemas, grants, RLS e policies, testes de tenant/role, estatísticas e planos fornecidos, restore testado | `database-security`; `database-migration` do template se houver uma mudança posterior de esquema |
| Redis | Configuração de acesso, TTL/eviction, uso de cache/fila, evidência de consumo, recovery conforme papel | `database-security`, `infrastructure-hardening` |
| Web frontend/Node.js | Manifest e lockfile, componentes, rotas e estado, bundle/análise existente, relatórios de Web Vitals/Lighthouse com ambiente | `animation-performance` se motion for gargalo, `frontend-design`, `ui-ux-pro-max` (consulta de dados/texto), `break-ui`, `mobile-native`, `design-references` |
| Arquitetura e QA | Fluxos, dependências reais, ADRs, testes e CI existentes; artefatos com SHA | `codebase-design`, `tdd` para plano de correção; `code-review` só para diff delimitado |
| Docker/Swarm/EasyPanel/Traefik/Ubuntu | Manifests e configurações sanitizadas, revisão de exposição, limites, healthchecks, backups, evidência de staging | `infrastructure-hardening`, `dependency-audit` |
| n8n/WAHA/APIs | Export sanitizado de workflows, contratos, controle de duplicidade, retries, autenticação, logs sem dados reais | `automation-security`, `api-security` |
| Hermes/Codex/MCP | Regras de projeto, escopo, permissões efetivas, isolamento, handoffs e fila oficial | `agent-security`, `multiagent-template` |
| Grafana/Prometheus | Dashboard e alertas existentes, SLOs, métricas de latência/erros/saturação, teste de alerta documentado | `blue-team-monitoring`, `incident-response` |

Ferramentas candidatas (não instalar/executar por esta referência): Lighthouse/DevTools para desempenho e UX; axe para acessibilidade; testes da stack, Semgrep/Gitleaks/Trivy para evidência defensiva; pgTAP/Supabase CLI para testes descartáveis de banco. Consultar `security/TOOLING.md` e `security/BASELINE.md` se estiverem disponíveis e homologadas. Pentest, scanners ativos, carga, consultas a serviços, acesso a dados, downloads e mudanças exigem escopo e aprovação específicos. Preferir evidências já coletadas.

## Alinhamento com ALMI Labs

Ler `desenvolvimento/ambiente.md` e `infraestrutura/inventario.md` do Segundo Cérebro para conhecer recursos e restrições declarados. Não pressupor que Node.js, Supabase, Redis ou Docker existam num projeto específico. Comparar com o custo de operação real, habilidades da equipe, dependências e SLA. Não recomendar migração de framework, microserviços ou cache adicional sem um problema demonstrado e uma alternativa incremental.

Se a necessidade for verificar versão suportada, CVE, plano comercial, recurso de framework ou padrão atualizado, consultar fonte oficial somente com ferramenta/acesso permitidos; registrar fonte e data. Sem acesso, marcar pendente. A matriz não substitui requisitos formais como ASVS, WCAG, LGPD ou benchmarks da organização.
