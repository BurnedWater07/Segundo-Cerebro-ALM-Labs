---
name: infrastructure-hardening
description: "Revise Ubuntu/VPS, Docker Engine, Swarm, EasyPanel, Traefik, redes, Tailscale e serviços de dados. Use em novos deploys, exposição de portas, configuração de containers, acesso administrativo e hardening. Priorize análise não invasiva e mudanças com rollback."
---

# Hardening de infraestrutura

## Limites de atuação
Consulte `skills/security/README.md` e `skills/security/BASELINE.md` no Segundo Cérebro quando acessíveis; respeite o `AGENTS.md` e a governança do projeto-alvo. Na ausência dos arquivos compartilhados, mantenha os limites desta seção e registre a lacuna de contexto. A skill é orientação, não autorização para acessar sistemas, usar credenciais ou executar ferramentas. Trabalhe com código autorizado e dados sintéticos; preserve sigilo. Para ferramentas novas, rede, testes ativos, mudanças de acesso, dados ou produção, obtenha autorização específica. Sem escopo confirmado, entregue análise ou plano, não execute. Nunca inclua segredos, dados de clientes ou logs brutos no relatório ou no handoff.

## Entradas e resultado
Inventário autorizado, versão, topologia, serviços públicos/privados, requisitos e janela de manutenção. Entregue matriz serviço × exposição esperada × configuração observada, riscos e plano de mudança reversível.

## Procedimento
1. Leia `infraestrutura/inventario.md` no Segundo Cérebro apenas como histórico. Diferencie containers independentes e serviços Swarm; inspecione somente metadados autorizados e campos selecionados, nunca dump completo de environment/inspect. Identifique dependências do EasyPanel antes de propor mudanças.
2. Host: atualizações e versões suportadas; SSH com identidade individual e chaves; MFA/SSO onde aplicável; menor privilégio; serviços e listeners necessários. Compare firewall com portas publicadas, regras Docker/Swarm e Traefik; UFW isoladamente não comprova bloqueio de portas Docker. Não reconfigure SSH/firewall sem acesso de recuperação validado.
3. Containers: usuário não root quando viável, capabilities mínimas, seccomp/AppArmor, sem privileged nem socket Docker irrestrito, mounts mínimos/readonly quando possível, limites CPU/memória e saúde. Imagens pinadas por versão/digest com atualização controlada; segredos por mecanismo aprovado. Revise rede interna e comunicação entre serviços.
4. Reverse proxy: TLS, roteamento explícito, headers apropriados, trusted proxies e limites de requisições; painel EasyPanel/Traefik, Grafana, Redis Commander, n8n editor e Hermes Dashboard/Gateway não devem ficar públicos por acidente. PostgreSQL e Redis exigem rede restrita e autenticação; Tailscale não substitui autorização da aplicação.
5. Proponha inspeção com ferramentas locais autorizadas, como Lynis, Trivy e Docker Bench for Security, após revisão de requisitos. Docker Bench pode exigir visibilidade elevada; não conceda socket/privileged ao agente para rodá-lo. Se acesso limitado, informe o que falta.
6. Para qualquer alteração em produção, peça aprovação do plano específico: configuração antes/depois, impacto, ordem, validação e rollback, com backup/restauração conforme risco. Não reinicie serviços, altere regras ou apague volumes por padrão.

## Critério de conclusão
Cada serviço tem exposição, identidade e restrições verificadas ou desconhecidas explicitamente. Propostas preservam Swarm/EasyPanel, recuperação administrativa e disponibilidade. Mudança só considerada concluída após teste autorizado e evidência de rollback viável.

## Referências
- [Docker Engine security](https://docs.docker.com/engine/security/)
- [Docker packet filtering and firewalls](https://docs.docker.com/engine/network/packet-filtering-firewalls/)
- [Ubuntu security](https://ubuntu.com/security)
- [Tailscale access controls](https://tailscale.com/kb/1018/acls)
