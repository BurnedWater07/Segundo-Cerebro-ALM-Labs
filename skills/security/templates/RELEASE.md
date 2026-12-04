# Checklist de release seguro (proposta)

Projeto, commit/digest, ambiente, dono, data e escopo: ___

Marque cada item como verificado / falhou / não aplicável com justificativa / não verificado; indique evidência real, não apenas checkbox. Um gate aprovado não autoriza deploy.

- [ ] Riscos de arquitetura e fronteiras alteradas revisados, critérios de aceite definidos.
- [ ] Autenticação e autorização server-side testadas com identidades representativas; isolamento A/B e RLS/grants/Storage quando aplicáveis.
- [ ] Segredos fora de código, bundle, logs, imagens e handoffs; achados críticos triados.
- [ ] Dependências e imagens/lockfiles revisados; fontes, versão, data da base e risco residual registrados.
- [ ] Validação de entradas, limites, sessões, webhooks, erros e destinos conforme risco.
- [ ] Revisão de código seguro e testes de regressão executados quando autorizados; cobertura/limitações explícitas.
- [ ] Testes dinâmicos autorizados quando necessários, ROE e reteste registrados; caso contrário, lacuna registrada.
- [ ] Backup/restauração, migrations e rollback avaliados/testados conforme risco; nenhuma ação destrutiva automática.
- [ ] Exposição de serviços, identidade, permissões, TLS e ambiente de execução revisados.
- [ ] Eventos, alertas, responsáveis, retenção e runbook de incidente definidos; dados pessoais minimizados.
- [ ] P0/P1 corrigidos/retestados ou decisão formal do responsável com exceção justificada, mitigação e expiração; suspeitas críticas escaladas.
- [ ] Aprovação específica de release e, separadamente, de deploy/produção obtida quando aplicável.

Decisão proposta: liberar / bloquear / liberar com exceção formal / não há evidência suficiente. Quem decide: ___
