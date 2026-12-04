---
name: threat-modeling
description: "Mapeie ameaças e requisitos de segurança ao planejar funcionalidades web, APIs, arquitetura multi-tenant, bancos, integrações n8n/WAHA, agentes ou mudanças de infraestrutura. Use antes de implementação e em mudanças de fronteiras de confiança. Produza riscos priorizados, controles e testes de aceite."
---

# Modelagem de ameaças

## Limites de atuação
Consulte `skills/security/README.md` e `skills/security/BASELINE.md` no Segundo Cérebro quando acessíveis; respeite o `AGENTS.md` e a governança do projeto-alvo. Na ausência dos arquivos compartilhados, mantenha os limites desta seção e registre a lacuna de contexto. A skill é orientação, não autorização para acessar sistemas, usar credenciais ou executar ferramentas. Trabalhe com código autorizado e dados sintéticos; preserve sigilo. Para ferramentas novas, rede, testes ativos, mudanças de acesso, dados ou produção, obtenha autorização específica. Sem escopo confirmado, entregue análise ou plano, não execute. Nunca inclua segredos, dados de clientes ou logs brutos no relatório ou no handoff.

## Entradas e resultado
Brief, arquitetura real, inventário de ativos, papéis, classificação dos dados, dependências e escopo autorizado. Entregue um modelo de ameaças rastreável, não uma lista genérica de vulnerabilidades.

## Procedimento
1. Delimite o produto, ambientes, proprietários, ativos e objetivos de confidencialidade, integridade e disponibilidade. Separe fatos, hipóteses e desconhecidos. Identifique o que não está no escopo.
2. Desenhe o fluxo de dados: navegador → API/Edge Function → PostgreSQL/Supabase/Redis; inclua webhooks, fornecedores, filas, agentes e operadores se presentes. Marque identidades, tenants, conexões externas, segredos e limites de confiança. Não copie endereços nem credenciais para o modelo.
3. Para cada fronteira, avalie STRIDE: falsificação de identidade, adulteração, repúdio, divulgação, indisponibilidade e elevação de privilégios. Acrescente abuso de lógica de negócio, falhas de isolamento, callbacks falsos, cadeia de suprimentos e exposição de contexto por agentes.
4. Avalie probabilidade, impacto sobre pessoas/negócio e evidência disponível. Use a matriz de prioridade em `BASELINE.md` quando disponível; caso contrário, classifique crítico/alto/médio/baixo com justificativa; associe cada risco a um controle verificável e a um proprietário. Distinga risco residual e controles existentes não verificados.
5. Converta controles em tarefas com critérios de aceite. Ex.: para uma API multi-tenant, uma conta A só pode ler e alterar seus próprios objetos; a conta B recebe a resposta de negação definida, sem dados nem efeito colateral. Para webhook, eventos sem autenticidade ou duplicados não disparam operações.
6. Revise com o responsável antes de desenvolver. Se arquitetura ou fluxo de dados mudar, atualize somente os riscos afetados e registre a decisão no projeto.

## Critério de conclusão
Toda fronteira de confiança tem ameaças avaliadas, todo risco alto tem responsável e controle/teste, e riscos não mitigados são explicitados. Não declare que um controle existe só porque foi desenhado.

## Roteamento
`api-security` para endpoints; `database-security` para RLS e dados; `automation-security` para fluxos; `agent-security` para MCP; `lgpd-compliance` quando houver dados pessoais. Use apenas os complementos pertinentes.

## Referências
- [OWASP Threat Modeling](https://owasp.org/www-community/Threat_Modeling)
- [OWASP ASVS](https://asvs.owasp.org/)
- [OWASP API Security](https://api-security.owasp.org/)
