---
name: api-security
description: "Projete e revise a segurança de APIs REST, Node.js, Supabase Data API/Edge Functions e webhooks. Use em autenticação, autorização por objeto/função/propriedade, sessões, rate limiting, SSRF e fluxos sensíveis. Produza contrato de acesso e testes de abuso não destrutivos."
---

# Segurança de APIs

## Limites de atuação
Consulte `skills/security/README.md` e `skills/security/BASELINE.md` no Segundo Cérebro quando acessíveis; respeite o `AGENTS.md` e a governança do projeto-alvo. Na ausência dos arquivos compartilhados, mantenha os limites desta seção e registre a lacuna de contexto. A skill é orientação, não autorização para acessar sistemas, usar credenciais ou executar ferramentas. Trabalhe com código autorizado e dados sintéticos; preserve sigilo. Para ferramentas novas, rede, testes ativos, mudanças de acesso, dados ou produção, obtenha autorização específica. Sem escopo confirmado, entregue análise ou plano, não execute. Nunca inclua segredos, dados de clientes ou logs brutos no relatório ou no handoff.

## Entradas e resultado
Rotas/OpenAPI ou handlers, papéis e tenants, esquema de entrada/saída, identidade emissora, integrações e limites de negócio. Entregue matriz endpoint × identidade × operação × recurso e testes de aceite.

## Procedimento
1. Inventarie rotas públicas, autenticadas, administrativas e internas, versões e funções desativadas. Identifique dados, operações com efeito financeiro ou de escrita e destinos externos.
2. Verifique autenticação server-side: JWT com assinatura, algoritmo permitido, emissor, audiência, validade e chaves apropriadas; sessões/cookies com flags adequadas e proteção CSRF quando aplicável. Identidade de serviço e de usuário devem ser distintas. Não invente implementação criptográfica.
3. Autorize cada função, objeto e campo no servidor, e no banco quando aplicável. Derive tenant e papel de identidade verificada, nunca de campos confiados ao cliente. Faça allowlist de campos aceitos/retornados; rejeite alterações de propriedades administrativas não autorizadas.
4. Limite tamanho, paginação, concorrência, tempo e frequência por identidade e operação, considerando proxies confiáveis. Use limites de negócio e idempotência em operações sensíveis; trate erros sem vazar dados, IDs internos ou detalhes de stack. CORS não é autenticação; configure origens específicas.
5. Para fetch e webhooks, fixe destinos e métodos conforme necessidade, valide assinatura/autenticidade quando suportada, timestamp e replay; valide redirecionamentos e política de egress, inclusive destinos internos. Separe interfaces públicas do painel/admin.
6. Gere testes locais/staging com contas sintéticas anônima, A, B, admin e serviço conforme contrato. Verifique acesso permitido, negação entre tenants, métodos/atributos indevidos, token expirado/inválido, repetição de evento e limites sem carga abusiva. Confirme ausência de efeitos colaterais em negações. Nunca use sessões de clientes para testar.

## Critério de conclusão
Todas as rotas em escopo têm política explícita e evidência de testes de autorização negativos e positivos. Operações críticas têm limites e logs sanitizados; riscos não testados permanecem abertos.

## Referências
- [OWASP API Top 10 2023](https://api-security.owasp.org/)
- [OWASP REST Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html)
- [Supabase product security](https://supabase.com/docs/guides/security/product-security)
