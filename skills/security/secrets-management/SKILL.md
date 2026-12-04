---
name: secrets-management
description: "Previna e responda a exposição de chaves, tokens, senhas, strings de conexão, credenciais de CI, n8n, WAHA, Supabase, Docker e agentes. Use ao revisar configuração, histórico Git, build frontend, acesso a serviços e rotação de credenciais."
---

# Gestão de segredos

## Limites de atuação
Consulte `skills/security/README.md` e `skills/security/BASELINE.md` no Segundo Cérebro quando acessíveis; respeite o `AGENTS.md` e a governança do projeto-alvo. Na ausência dos arquivos compartilhados, mantenha os limites desta seção e registre a lacuna de contexto. A skill é orientação, não autorização para acessar sistemas, usar credenciais ou executar ferramentas. Trabalhe com código autorizado e dados sintéticos; preserve sigilo. Para ferramentas novas, rede, testes ativos, mudanças de acesso, dados ou produção, obtenha autorização específica. Sem escopo confirmado, entregue análise ou plano, não execute. Nunca inclua segredos, dados de clientes ou logs brutos no relatório ou no handoff.

## Entradas e resultado
Inventário de tipos de segredo, proprietários, consumidores, ambiente e mecanismo de armazenamento. Nunca solicite o valor do segredo para produzir um relatório. Entregue mapa de fluxo e plano de remediação/rotação.

## Procedimento
1. Classifique cada item: segredo privilegiado, identificador público, configuração não secreta ou desconhecido. Verifique caminhos de injeção e quem consegue ler; não confunda chave publicável Supabase com chave secret/service_role.
2. Procure referências em código, artefatos de build, arquivos de ambiente, logs, exports n8n, volumes, histórico Git e mensagens do agente. Use somente leitura autorizada e filtros que não revelem valores. Gitleaks com regras locais e relatório redigido é candidato; valide a sintaxe da versão instalada e cubra histórico só quando autorizado. Não use verificação online de tokens.
3. Use mecanismo aprovado para segredos server-side (Docker secrets em Swarm quando adequado, cofre/gerenciador existente, configuração protegida do runtime). Restrinja identidade, leitura e acesso por ambiente; `.env.example` contém placeholders, não valores reais. `.gitignore` não remove segredos já versionados. Variáveis de frontend, imagens e argumentos de build são tratados como potencialmente expostos.
4. Para n8n, proteja e preserve a chave de criptografia das credenciais de forma separada dos backups; não altere-a às cegas. Para Hermes/Codex/MCP, isole credenciais, perfis e escopo de ferramentas; não transfira tokens em handoff ou contexto. Evite socket Docker irrestrito.
5. Se exposição plausível: acione `incident-response`, registre tipo/local/escopo e notifique o responsável sem valor bruto. Prepare rotação/revogação autorizada, identifique consumidores, migração segura, validação e rollback. Segredo antigo comprometido não volta a ser confiável. Remoção de histórico Git, revogação e mudanças de produção exigem aprovação independente.

## Critério de conclusão
Todo segredo de alto privilégio tem proprietário, consumidor, escopo, armazenamento e estratégia de rotação; achados são mascarados e investigados. Não declare incidente encerrado até validação da revogação e dos consumidores, quando autorizada.

## Referências
- [OWASP Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- [Gitleaks](https://github.com/gitleaks/gitleaks)
- [Docker Swarm secrets](https://docs.docker.com/engine/swarm/secrets/)
