# Fontes e proveniência

Consulta de elaboração: 04/12/2026. Textos autorais, com referências às fontes públicas; não são cópias integrais dos padrões nem certificação. As URLs devem ser reverificadas antes de uso operacional, principalmente versões, flags, licenças e regras legais. A leitura de documentação não autoriza conexão com sistemas nem o uso de serviços externos.

## Contexto interno (main verificada)

- `desenvolvimento/ambiente.md` e `infraestrutura/inventario.md`: stack declarada e observações históricas; não comprovam estado atual de VPS, containers ou clientes.
- `governanca/regras.md` e `AGENTS.md`: autoridade, sigilo, evidências e aprovação humana; `governanca/colaboracao-por-agentes.md` é proposta não aprovada.
- `skills/SKILLS-PARA-REVISAO.md`: restrições de serviços externos e scripts importados.
- `skills/writing-for-agents/SKILL.md` e `SKILL-MECHANICS.md` na estrutura atual: princípios de carregamento seletivo e critérios de conclusão.
- `integracoes/hermes.md`: estado documentado, não verificação de descoberta efetiva; Codex e template multiagente ainda aguardam integração.

## Referências verificadas nesta elaboração

| Fonte | Aplicação |
| --- | --- |
| [OWASP ASVS 5.0.0](https://asvs.owasp.org/) | Requisitos verificáveis para web, API e critérios de aceite. |
| [OWASP Top 10:2025](https://top10.owasp.org/2025/) / [API Top 10](https://api-security.owasp.org/) / [WSTG](https://wstg.owasp.org/latest/03-The_OWASP_Testing_Framework/0-The_Web_Security_Testing_Framework/) / [Cheat Sheet Series](https://owasp.org/projects/cheat-sheet-series) | Riscos, testes defensivos e controles. Fixar versão WSTG/ASVS quando criar referência de teste; Top 10 não é checklist completo. |
| [Supabase RLS](https://supabase.com/docs/guides/database/postgres/row-level-security) e [checklist de produção](https://supabase.com/docs/guides/security/production-checklist) | Grants, políticas, acesso e testes por identidade. |
| [PostgreSQL 17 RLS](https://www.postgresql.org/docs/17/ddl-rowsecurity.html) / [Redis security](https://redis.io/docs/latest/management/security/) | Privilégios, acesso por linha, rede e ACL. Ajustar à versão real do serviço. |
| [n8n security](https://docs.n8n.io/hosting/securing/overview/) / [WAHA security](https://waha.devlike.pro/docs/how-to/security/) | Controles de workflow, APIs e credenciais. |
| [Docker Engine security](https://docs.docker.com/engine/security/) | Isolamento, daemon e configuração. |
| [ZAP baseline](https://www.zaproxy.org/docs/docker/baseline-scan/) / [Burp Proxy](https://portswigger.net/burp/documentation/desktop/tools/proxy) | Validação dinâmica controlada. |
| [Semgrep CLI](https://docs.semgrep.dev/cli-reference) / [Gitleaks](https://github.com/gitleaks/gitleaks) / [Trivy](https://github.com/aquasecurity/trivy) / [Trivy network](https://trivy.dev/docs/latest/guide/advanced/air-gap/) | Análise local e limites de rede, dependências. |
| [Grafana Alerting](https://grafana.com/docs/grafana/latest/alerting/) / [Wazuh](https://documentation.wazuh.com/current/getting-started/index.html) / [Falco](https://falco.org/) | Observabilidade e avaliação de detecção defensiva. |
| [NIST SP 800-61 Rev.3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) | Resposta a incidentes alinhada ao CSF 2.0. |
| [LGPD](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm) / [ANPD comunicação](https://www.gov.br/anpd/pt-br/canais_atendimento/agente-de-tratamento/comunicado-de-incidente-de-seguranca-cis) / [Regulamento ANPD](https://www.gov.br/anpd/pt-br/assuntos/noticias/anpd-aprova-o-regulamento-de-comunicacao-de-incidente-de-seguranca) | Privacidade, avaliação de risco e comunicação. Rever normas vigentes com o responsável jurídico. |

Outros links nos SKILL.md e no TOOLING.md são ponteiros oficiais/candidatos para consulta futura, não confirmação de versão, disponibilidade ou homologação. A página CISA KEV não foi recuperada nesta consulta: não foi avaliada nenhuma CVE ou entrada KEV. Não use resultados de scanner nem base de advisories desatualizada como prova de segurança.
