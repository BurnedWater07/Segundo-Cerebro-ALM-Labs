---
name: secure-code-review
description: "Revise código web Node.js/JavaScript/TypeScript, frontend gerado por Lovable, funções server-side, migrations, configuração e diffs com foco em vulnerabilidades e regressões de segurança. Use em PRs, correções de falhas e antes de release; não substitui revisão funcional nem pentest."
---

# Revisão de código seguro

## Limites de atuação
Consulte `skills/security/README.md` e `skills/security/BASELINE.md` no Segundo Cérebro quando acessíveis; respeite o `AGENTS.md` e a governança do projeto-alvo. Na ausência dos arquivos compartilhados, mantenha os limites desta seção e registre a lacuna de contexto. A skill é orientação, não autorização para acessar sistemas, usar credenciais ou executar ferramentas. Trabalhe com código autorizado e dados sintéticos; preserve sigilo. Para ferramentas novas, rede, testes ativos, mudanças de acesso, dados ou produção, obtenha autorização específica. Sem escopo confirmado, entregue análise ou plano, não execute. Nunca inclua segredos, dados de clientes ou logs brutos no relatório ou no handoff.

## Entradas e resultado
Revisão/commit-base, diff, requisitos, stack efetiva, política de acesso e testes autorizados. Entregue achados acionáveis com arquivo/linha, impacto, evidência sanitizada, correção e teste.

## Procedimento
1. Confirme base e escopo. Leia regras do projeto, manifestos/lockfiles, rotas, políticas de acesso e testes relevantes. Revise contexto mínimo além do diff para compreender a origem e o destino dos dados.
2. Siga cada entrada não confiável até operações sensíveis. Procure consultas SQL concatenadas; execução de shell/código; HTML não sanitizado; uploads e caminhos; redirecionamentos; SSRF; desserialização; erros detalhados e dados pessoais em logs. Preferir parâmetros, APIs seguras, validação por esquema, codificação contextual e destinos explicitamente permitidos.
3. Verifique autorização no servidor e no banco, propriedade dos objetos e tenant; não confie em ocultar componentes, IDs, roles ou flags enviados pelo navegador. Inspecione sessões, cookies, CSRF quando houver credenciais enviadas automaticamente, CORS restrito e tratamento de tokens.
4. Em projetos Lovable, revise o código exportado como qualquer outra aplicação: chaves privilegiadas no bundle, chamadas Supabase, migrations/RLS, funções expostas e configuração de build. Nenhuma proteção é presumida pela origem do código.
5. Quando autorizado, use Semgrep com regras locais revisadas e telemetria desabilitada, ou ferramenta equivalente já homologada. Triagem manual de fluxo e contexto é obrigatória; scanner não prova ausência de falhas. Use `secrets-management` para indícios de segredos e `dependency-audit` para componentes.
6. Proponha correções mínimas e testes negativos/positivos com fixtures. Se implementação estiver autorizada, registre o teste falhando antes e passando depois, quando reproduzível. Não abra PR ou faça merge automaticamente.

## Critério de conclusão
Cada achado separa confirmado, suspeito, falso positivo ou não verificado; revisão cobre mudanças de identidade, entrada, armazenamento, dependências e fronteiras afetadas. Falha sem evidência não vira confirmação. Bloqueios de release são recomendações ao responsável.

## Referências
- [OWASP ASVS 5.0](https://asvs.owasp.org/)
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)
- [Semgrep CLI](https://docs.semgrep.dev/cli-reference)
