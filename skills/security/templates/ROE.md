# ROE — autorização e regras de engajamento (preencher antes de tráfego)

**Estado:** rascunho / aprovado / revogado / expirado. Campo em branco significa não autorizado. Este arquivo é modelo, não autorização.

- Projeto, revisão e ambiente (local/homologação/produção):
- Proprietário do ativo e quem tem autoridade para autorizar:
- Registro de aprovação, data, validade, contato de emergência:
- Executor, ferramenta e versão/configuração revisada:
- Alvos permitidos (allowlist exata, métodos, portas/rotas), exclusões e terceiros:
- Contas de teste e privilégios (referência segura, nunca credencial):
- Métodos permitidos (análise local, proxy, crawler, testes de contrato); métodos proibidos:
- Janela, timezone, limite de requisições/concurrency, timeout e orçamento de recursos:
- Dados sintéticos, mascaramento, armazenamento de evidência e prazo de retenção:
- Dependências e egress permitido; comportamento em redirects:
- Critério de parada (efeitos inesperados, dado real, erros, latência, escopo, credencial):
- Plano de recuperação/rollback e responsável autorizado:
- Critérios de aceite, cobertura e reteste:

Aprovação de pentest não autoriza alterações em produção, exploração de terceiros, extração de dados, força bruta, DoS ou execução de código remoto. Sem autorização completa, só plano e análise estática permitida. Registrar qualquer mudança de escopo antes de prosseguir.
