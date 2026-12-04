---
name: blue-team-monitoring
description: "Defina telemetria, alertas, triagem e cobertura defensiva para web/API, PostgreSQL, Supabase, Redis, n8n, Docker e agentes. Use ao implantar observabilidade de segurança, revisar logs, construir detecções ou validar alertas. Priorize ferramentas já existentes."
---

# Monitoramento defensivo (Blue Team)

## Limites de atuação
Consulte `skills/security/README.md` e `skills/security/BASELINE.md` no Segundo Cérebro quando acessíveis; respeite o `AGENTS.md` e a governança do projeto-alvo. Na ausência dos arquivos compartilhados, mantenha os limites desta seção e registre a lacuna de contexto. A skill é orientação, não autorização para acessar sistemas, usar credenciais ou executar ferramentas. Trabalhe com código autorizado e dados sintéticos; preserve sigilo. Para ferramentas novas, rede, testes ativos, mudanças de acesso, dados ou produção, obtenha autorização específica. Sem escopo confirmado, entregue análise ou plano, não execute. Nunca inclua segredos, dados de clientes ou logs brutos no relatório ou no handoff.

## Entradas e resultado
Inventário, riscos, eventos disponíveis, responsáveis, retenção, capacidade e SLOs. Entregue matriz fonte × evento × detecção × ação, com teste de alerta e lacunas.

## Procedimento
1. Levante fontes reais: Traefik/API, autenticação, banco e políticas, n8n/WAHA, SSH/sudo, eventos Docker e agente. Grafana/Prometheus/Node Exporter constam no inventário: métricas não equivalem a logs de segurança, SIEM ou EDR. Confirme se há coleta de logs e timestamps sincronizados antes de concluir cobertura.
2. Defina eventos úteis: falhas/autorização negada agregadas, mudanças de papéis, criação/revogação de credenciais (sem valores), erros de webhook/duplicatas, mudanças de serviço/porta, falha de backup, indisponibilidade e operações administrativas. Evite registrar tokens, bodies, mensagens, queries com dados pessoais; pseudonimize identificadores quando viável, use correlação/UTC e retenção proporcional.
3. Comece pelas fontes já disponíveis: regras de alerta no Grafana/Prometheus para sinais mensuráveis, por exemplo erro anormal, saturação, queda de serviço, atraso de backup; eventos de autenticação/alterações exigem logs ou métricas próprias. Defina baseline, limiar, janela, deduplicação, severidade, responsável, rota de notificação e runbook; não invente métricas que não existem.
4. Quando lacunas justificarem, avalie Loki/coletor local para logs, Wazuh para host/logs e Falco para eventos de runtime de containers. São candidatos, não ferramentas instaladas. Calcule CPU/RAM/disco/retention para VPS de nó único, permissões/kernel, armazenamento, egress e risco de coletar dados de clientes. Não instalar nem conceder acesso privilegiado nesta skill.
5. Valide com eventos sintéticos em ambiente de teste: falha de autenticação controlada, alerta de erro/saturação simulado, falha de backup simulada e recuperação. Confirme geração, entrega ao destinatário autorizado, correlação, falso positivo, runbook e silenciamento com prazo. Não provoque ataque real para testar alerta.
6. Na triagem, correlacione tempo/serviço/identidade, valide fonte e impacto; preserve evidência mínima. Escale suspeita de comprometimento a `incident-response`. Não bloqueie contas, IPs ou reinicie produção automaticamente.

## Critério de conclusão
Cada risco prioritário tem detecção testada ou lacuna explícita; alertas têm proprietário e ação; retenção e custo são avaliados. Nenhum alerta verde prova ausência de incidente.

## Referências
- [Grafana Alerting](https://grafana.com/docs/grafana/latest/alerting/)
- [Prometheus alerting](https://prometheus.io/docs/alerting/latest/overview/)
- [Wazuh](https://documentation.wazuh.com/current/getting-started/index.html)
- [Falco](https://falco.org/docs/)
- [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
