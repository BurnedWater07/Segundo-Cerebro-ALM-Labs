---
name: security-testing
description: "Planeje e execute, quando expressamente autorizado, testes defensivos de aplicações web, APIs e ambientes de banco de teste. Use para pentest de escopo delimitado, DAST, validação de vulnerabilidades e retestes; sem autorização, apenas prepare plano e revisão estática."
---

# Testes de segurança autorizados

## Limites de atuação
Consulte `skills/security/README.md` e `skills/security/BASELINE.md` no Segundo Cérebro quando acessíveis; respeite o `AGENTS.md` e a governança do projeto-alvo. Na ausência dos arquivos compartilhados, mantenha os limites desta seção e registre a lacuna de contexto. A skill é orientação, não autorização para acessar sistemas, usar credenciais ou executar ferramentas. Trabalhe com código autorizado e dados sintéticos; preserve sigilo. Para ferramentas novas, rede, testes ativos, mudanças de acesso, dados ou produção, obtenha autorização específica. Sem escopo confirmado, entregue análise ou plano, não execute. Nunca inclua segredos, dados de clientes ou logs brutos no relatório ou no handoff.

## Entradas e resultado
Termo de escopo/ROE aprovado, ativos e proprietário, ambiente, janela, contas sintéticas, métodos permitidos, limites, contato de emergência e retenção de evidências. Entregue plano, matriz de cobertura, achados sanitizados e reteste.

## Procedimento
1. Preencha `templates/ROE.md` da categoria (ou equivalente) e obtenha aprovação explícita para o alvo e métodos. A autorização para desenvolver não autoriza pentest. Confirme propriedade/permissão, ambiente de homologação, allowlist de destinos e exclusões, limite de requisições, condições de parada e rollback. Redirecionamentos/terceiros ficam fora de escopo.
2. Antes de tráfego, revise arquitetura, código e ASVS; mapeie fluxos e rotas a partir de documentação/código, identifique controles e casos negativos. Planeje testes mínimos com fixtures; não busque explorar ativos de terceiros.
3. Para revisão dinâmica, prefira proxy passivo/manual em navegador de teste isolado (ZAP/Burp), tráfego exclusivamente gerado por usuário de teste. ZAP Baseline usa spider, portanto gera requisições e exige autorização de rede mesmo sem scanner ativo. Verifique versão, política de escopo, redirecionamentos, coleta e sanitização antes de uso. Não instale certificados no sistema inteiro nem capture sessões reais.
4. Teste invariantes com casos controlados: identidade ausente, objeto de outro tenant sintético, campo não permitido, política de sessão, cabeçalhos/TLS, entrada fora do esquema, operação repetida. Verifique resposta e ausência de efeito colateral. Para PostgreSQL/Supabase, use `database-security` e fixtures locais; Redis por política e metadados autorizados. Não realize exploração destrutiva, extração de dados, força bruta, persistência, bypass de escopo, DoS ou execução remota de código. Testes ativos adicionais exigem revisão humana especializada, autorização separada e ambiente isolado; não os automatize nesta skill.
5. Nmap e ferramentas de scanners ativos são candidatos somente para inventário autorizado e planejamento por especialista; não executar varredura automaticamente. Não adote ferramentas de exploração automatizada por padrão. Compare resultados com revisão de código; valide falso positivo com evidência mínima não invasiva.
6. Pare diante de dados reais inesperados, latência/erros, efeito fora do previsto, alvo externo, credencial exposta ou perda de visibilidade. Avise responsável, registre evento sem dados brutos e não continue até autorização.
7. Relate cada achado com classe, ativo, pré-condição, comportamento esperado/observado, impacto, evidência redigida, correção e teste de regressão. Reteste só escopo autorizado, após correção; informe limitações de cobertura. Não declare certificação nem segurança absoluta.

## Critério de conclusão
ROE aprovado antes de qualquer teste dinâmico; cada caso tem resultado e cobertura; não há alteração real não autorizada; achados têm correção e reteste pendente ou executado com evidência.

## Referências
- [OWASP WSTG](https://owasp.org/www-project-web-security-testing-guide/)
- [OWASP ASVS](https://asvs.owasp.org/)
- [ZAP Baseline Scan](https://www.zaproxy.org/docs/docker/baseline-scan/)
- [Burp Proxy](https://portswigger.net/burp/documentation/desktop/tools/proxy)
