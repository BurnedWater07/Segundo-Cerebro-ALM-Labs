# Catálogo seletivo de ferramentas

**Estado:** candidatas, não instaladas nem homologadas nesta entrega. Escolha pelo problema e pela stack efetiva. Prefira ferramentas locais, sem transmitir repositório, dados de clientes ou segredos. O [baseline](BASELINE.md) e as regras do Segundo Cérebro prevalecem. Não execute exemplos, downloads, regras remotas, MCPs ou APIs por força deste documento.

## AppSec e cadeia de suprimentos

| Ferramenta | Uso recomendado | Dependências, limitações e cautelas |
| --- | --- | --- |
| [Semgrep CE](https://docs.semgrep.dev/cli-reference) | SAST de JS/TS/Node e configurações em worktree | Binário e regras locais revisados; desativar métricas; não buscar regras remotas ou logar em plataforma; alcance de análise depende das regras/edição. |
| [Gitleaks](https://github.com/gitleaks/gitleaks) | Detecção de segredos em árvore e histórico autorizado | Configuração local e saída redigida; sem validação online; relatório pode ainda conter metadados sensíveis. |
| [Trivy](https://github.com/aquasecurity/trivy) | CVEs, misconfigurações e SBOM de manifests/imagens locais | Base CVE/checks local com data; bloquear egress, downloads, pull, telemetria e checagem de versão conforme release; use imagem/arquivo já presente sem socket irrestrito. |
| [OSV-Scanner](https://google.github.io/osv-scanner/) / [npm audit](https://docs.npmjs.com/cli/commands/npm-audit) | Triagem de advisories e lockfiles | Podem consultar serviços externos e transmitir metadados; modo offline depende da versão e base. Não executar audit fix ou instalar pacotes automaticamente. |
| [pgTAP](https://pgtap.org/) / [Supabase CLI](https://supabase.com/docs/guides/local-development) | Testes RLS e regressão no banco local | Extensão/CLI e fixtures aprovadas; CLI pode depender de Docker, download de imagens e rede; não instalar nem conectar instância remota automaticamente. |
| psql / redis-cli | Inspeção seletiva de metadados e configuração | Cliente existente, alvo e role aprovados; consultas a banco real exigem escopo explícito. Evitar strings de conexão, leitura de registros e comandos de mutação. |

## Pentest e validação dinâmica

| Ferramenta | Uso recomendado | Restrições |
| --- | --- | --- |
| [OWASP ZAP](https://www.zaproxy.org/docs/docker/baseline-scan/) | DAST passivo e baseline em staging autorizado | Baseline usa spider e gera tráfego; restringir origem, escopo, redirects e recursos. Sem scan ativo automático. Imagem/add-ons podem exigir rede. |
| [Burp Suite Community](https://portswigger.net/burp/documentation/desktop/tools/proxy) | Inspeção manual de tráfego web em laboratório | Proxy/browser de teste isolados, CA somente no perfil de teste, sessão sintética; não interceptar usuários reais. Edições e capacidades diferem. |
| [Nmap](https://nmap.org/) | Inventário de superfície autorizada por especialista | Sondagem de rede é ativa; não executar descoberta ampla ou contra terceiros. Sem scripts de exploração. |
| Framework de testes do projeto | Casos de contrato/negativos, isolamento e reteste | Preferir testes de integração existentes com mocks/fixtures e ambiente local. Não ampliar escopo via ferramentas de rede. |

Não adotar por padrão scanners ativos não revisados, ferramentas de exploração automatizada, coleta de credenciais ou testes destrutivos. Atividades especializadas além da validação não invasiva exigem ROE e revisão humana separada. Não oferecer instruções de exploração como parte de uma skill defensiva.

## Infraestrutura e Blue Team

| Ferramenta | Uso recomendado | Dependências, limitações e cautelas |
| --- | --- | --- |
| Docker CLI / Swarm | Metadados de serviços, configuração, portas, saúde | Acesso Docker é altamente privilegiado; filtrar campos; não montar socket nem solicitar root para ampliar visibilidade. |
| [Lynis](https://cisofy.com/lynis/) | Auditoria de hardening Ubuntu | Pode precisar de privilégios para cobertura maior; revisar testes, escopo e saída. Não autoaplicar recomendações. |
| [Docker Bench for Security](https://github.com/docker/docker-bench-security) | Checklist de configuração Docker | Pode exigir acesso host/socket; uso por operador humano aprovado, nunca conceder acesso irrestrito ao agente. |
| Grafana / Prometheus / Node Exporter | Métricas, alertas e sinais de disponibilidade | Stack declarada, não verificada em execução. Métricas não substituem logs de auditoria; confirmar fontes, regras e receptores. |
| [Loki](https://grafana.com/docs/loki/latest/) / coletor de logs aprovado | Centralizar logs locais | Custos de disco, retenção, redaction, cardinalidade, identidade e rotas. Não enviar logs para cloud sem aprovação. |
| [Wazuh](https://documentation.wazuh.com/current/getting-started/index.html) | Monitoramento de host, integridade e eventos | Componentes de indexação/servidor/agente consomem recursos; avaliar laboratório e capacidade da VPS antes de instalar. |
| [Falco](https://falco.org/docs/) | Detecção de runtime Linux/containers | Kernel/eBPF, permissões e regras dependem da versão; pode exigir acesso elevado, testar overhead e eventos perdidos. |
| Auditoria nativa n8n / Supabase Security Advisor | Checklist específico da plataforma | Disponibilidade varia por edição/versão; leitura autenticada ou API remota depende de aprovação. Não aplicar correções automáticas. |

## Checklist de homologação por ferramenta

1. Confirmar necessidade, alternativa nativa e versão instalada ou proposta. Verificar release oficial, licença, integridade/assinatura e histórico de segurança.
2. Revisar configuração e regras, egress (inclusive update, telemetria, registry), arquivos de entrada/saída, privilégios e efeitos. Não usar regras baixadas sob demanda ou executar scripts importados.
3. Definir laboratório com fixtures, execução sem privilégios, limites de recursos, bloqueio de rede quando aplicável e saída sanitizada. Separar atualização de base de vulnerabilidades da execução do scan.
4. Validar casos positivos e negativos conhecidos e falso positivo; registrar versão, data, regra, cobertura, falhas e consumo de recursos. Não usar dados reais nem serviços de terceiros.
5. Pedir aprovação para adotar a versão/configuração exata, e para integração/CI ou operações externas; documentar dono, atualização e rollback. Não aprovar uma família inteira de ferramentas por nome.

## Prioridade inicial sugerida

Começar com testes nativos/RLS e revisão manual; depois avaliar Gitleaks, Semgrep CE e Trivy em sandbox. ZAP/Burp entram somente com autorização de homologação. Aproveitar Grafana/Prometheus primeiro; adicionar coleta de logs se houver lacunas reais. Avaliar Wazuh/Falco separadamente, com capacidade medida. A lista não obriga instalar todas as ferramentas.
