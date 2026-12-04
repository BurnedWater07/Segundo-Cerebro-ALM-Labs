# Segurança da ALMI Labs (13 skills)

**Estado:** orientações autorais aprovadas para inclusão em 04/12/2026; homologação operacional pendente. Nenhuma ferramenta foi instalada/homologada e nenhum ambiente foi escaneado. Esta categoria não altera a governança vigente e não autoriza operações por si só.

## Como consultar

Leia primeiro o índice geral `skills/README.md`, `AGENTS.md`, as regras do projeto e a [BASELINE.md](BASELINE.md). Escolha uma skill principal e apenas complementos pertinentes. Use caminhos canônicos. Leia [TOOLING.md](TOOLING.md) apenas se precisar escolher ou avaliar ferramentas. Consulte [FONTES.md](FONTES.md) para referência e proveniência. Use as fichas de `templates/` somente quando o resultado exigir esse artefato.

| Skill | Selecione para | Dependências/entradas e limites | Complementos seletivos |
| --- | --- | --- | --- |
| [threat-modeling](threat-modeling/SKILL.md) | Arquitetura, novas features, fronteiras de confiança | Brief, arquitetura e classificação de dados; sem ferramentas externas | api-security, database-security, agent-security |
| [secure-code-review](secure-code-review/SKILL.md) | Revisão de segurança de PR ou código | Diff, regras, testes; Semgrep local opcional | dependency-audit, secrets-management |
| [api-security](api-security/SKILL.md) | REST, autenticação, autorização, sessões, webhooks | Rotas e matriz de acesso; fixtures locais | database-security, automation-security |
| [database-security](database-security/SKILL.md) | PostgreSQL, Supabase/RLS, Redis, backup | Migrations, roles, psql/pgTAP/Supabase CLI locais opcionais; sem dados reais | api-security, lgpd-compliance |
| [secrets-management](secrets-management/SKILL.md) | Credenciais, build, histórico Git, rotação | Acesso seletivo; Gitleaks local opcional; sem valores reais no contexto | incident-response, agent-security |
| [dependency-audit](dependency-audit/SKILL.md) | CVEs, SBOM, dependências npm, imagens, CI | Lockfiles/digests; Trivy/cache local; advisories externos condicionados | secure-code-review, infrastructure-hardening |
| [infrastructure-hardening](infrastructure-hardening/SKILL.md) | VPS, Swarm, Docker, EasyPanel, Traefik, rede | Inventário e configuração autorizados; ferramentas de host condicionadas | secrets-management, blue-team-monitoring |
| [automation-security](automation-security/SKILL.md) | n8n, WAHA, Redis/filas, eventos e ações | Export sanitizado, fixtures de webhook; sem disparo real | api-security, secrets-management |
| [agent-security](agent-security/SKILL.md) | Hermes, Codex, MCP, skills e subagentes | Inventário de ferramentas e escopo; testes sintéticos offline | threat-modeling, secrets-management |
| [security-testing](security-testing/SKILL.md) | Pentest autorizado, DAST e retestes | ROE aprovado; ZAP/Burp locais opcionais; tráfego exige aprovação | api-security, database-security |
| [blue-team-monitoring](blue-team-monitoring/SKILL.md) | Telemetria, alertas, triagem e detecção | Logs e métricas autorizados; Grafana/Prometheus se verificados | infrastructure-hardening, incident-response |
| [incident-response](incident-response/SKILL.md) | Suspeita ou confirmação de incidente | Responsável, evidências mínimas e autoridade; contenção com aprovação | secrets-management, lgpd-compliance |
| [lgpd-compliance](lgpd-compliance/SKILL.md) | Triagem de privacidade e encaminhamento | Consulte o índice `skills/lgpd/README.md`; não duplique auditoria LGPD | lgpd-audit ou especialista, incident-response |

## Seleção por fase (proposta)

| Fase | Principal | Critério |
| --- | --- | --- |
| Planejar | threat-modeling | Riscos de fronteira e controle/teste por risco |
| Implementar | api-security ou database-security ou automation-security ou agent-security | Selecionar pelo componente alterado; combinar com tdd quando pertinente |
| Revisar | secure-code-review | Segurança de código; revisão funcional/padrões continua separada em code-review |
| Release | dependency-audit ou security-testing | Somente se necessário ao risco; validar gates em templates/RELEASE.md |
| Operar | blue-team-monitoring ou infrastructure-hardening | Detecção e hardening são resultados diferentes |
| Responder | incident-response | Coordenar e preservar evidência; demais skills tratam causas |

### Casos de roteamento
- Novo SaaS com Supabase: `threat-modeling` na arquitetura; `database-security` para RLS e papéis; `api-security` para rotas; depois revisão do diff. Não carregar tudo em cada turno.
- Corrigir isolamento entre clientes: `database-security` principal, `api-security` complementar se houver backend. Usar matriz de isolamento e fixtures A/B.
- Revisar automação WhatsApp: `automation-security` principal, `api-security` se expuser webhook; `agent-security` se entrada alimentar agente.
- Planejar pentest: `security-testing` principal. Sem ROE, entregar plano, não tráfego. Para incidente real, priorizar `incident-response`, não pentest.
- Preparar release: encaminhar achados de código, dependências e segredos ao responsável; teste dinâmico só com autorização própria.

## Integração e manutenção

Hermes tende a coordenar escopo, tarefas e comunicação; Codex tende a revisar/implementar/testar em workspace autorizado; ambos podem consultar qualquer skill. A atribuição não amplia acesso. Delegue identificador, revisão, escopo, restrições e critério de aceite, não credenciais nem logs completos. Se subagentes isolados não existirem, não alegue revisão independente.

A categoria usa apenas Markdown e metadados YAML; nenhum script é incluído. Ferramentas de segurança são candidatas a homologação, salvo as tecnologias registradas na stack, cuja instalação/configuração ainda deve ser verificada. Mesmo ferramentas existentes só podem ser utilizadas dentro do escopo autorizado. Preserve a política de `SKILLS-PARA-REVISAO.md` e os controles do projeto. Não habilite descoberta automática de ações sensíveis apenas pela descrição de uma skill.

## Modelos de trabalho

- [ROE: autorização e regras de engajamento](templates/ROE.md)
- [Ficha de achado](templates/FINDING.md)
- [Ficha de detecção](templates/DETECTION.md)
- [Ficha de incidente](templates/INCIDENT.md)
- [Checklist de release](templates/RELEASE.md)

Atualize este índice quando adicionar/remover skills ou mudar finalidade, dependência ou restrição. Não confunda registro na biblioteca com adoção de política, aprovação para produção ou certificação.
