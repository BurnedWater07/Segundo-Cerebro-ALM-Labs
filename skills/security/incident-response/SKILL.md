---
name: incident-response
description: "Coordene triagem, contenção, recuperação, evidências e retrospectiva de incidentes em aplicações, dados, automações, infraestrutura e agentes. Use ao suspeitar de vazamento, credencial exposta, alteração indevida, comprometimento ou indisponibilidade. Não execute contenção disruptiva sem autorização."
---

# Resposta a incidentes

## Limites de atuação
Consulte `skills/security/README.md` e `skills/security/BASELINE.md` no Segundo Cérebro quando acessíveis; respeite o `AGENTS.md` e a governança do projeto-alvo. Na ausência dos arquivos compartilhados, mantenha os limites desta seção e registre a lacuna de contexto. A skill é orientação, não autorização para acessar sistemas, usar credenciais ou executar ferramentas. Trabalhe com código autorizado e dados sintéticos; preserve sigilo. Para ferramentas novas, rede, testes ativos, mudanças de acesso, dados ou produção, obtenha autorização específica. Sem escopo confirmado, entregue análise ou plano, não execute. Nunca inclua segredos, dados de clientes ou logs brutos no relatório ou no handoff.

## Entradas e resultado
Sinal inicial, janela temporal, ativos e ambientes afetados, contato do responsável, dados envolvidos, acesso e ações autorizadas. Entregue ficha do incidente, linha do tempo, plano de contenção/recuperação, comunicação e riscos residuais.

## Procedimento
1. Identifique responsável e canal seguro, prioridade inicial e fatos vs. hipóteses. Registre hora UTC e fuso, fonte e impacto conhecido. Evite circular segredo ou dados pessoais; não publique incidentes em GitHub ou canais públicos.
2. Preserve evidência mínima em local autorizado, com origem, horário, integridade (hash quando pertinente) e acesso restrito. Não apague logs, reinicie sistemas ou rode binários suspeitos. Se não houver acesso seguro, registre lacuna e peça operador autorizado.
3. Determine escopo com metadados e logs sanitizados: identidades, serviços, janela, tipo de acesso, efeitos, dados pessoais potencialmente atingidos e dependências. Não exfiltre dados para provar impacto; não persiga sistemas externos. Classifique confirmado/suspeito e atualize hipóteses.
4. Proponha opções de contenção: restringir entrada/egress, isolar serviço, revogar/rotacionar identidade, desabilitar workflow comprometido, suspender deploy afetado. Para cada opção, descreva impacto, dependências, preservação de evidências, reversão e ordem. Execute somente após autorização específica, inclusive em urgência; acione responsável imediatamente.
5. Planeje erradicação da causa (patch, correção de RLS, rotação, configuração) e restauração de backup confiável em ambiente isolado. Valide identidade, integridade, disponibilidade, testes de segurança/regressão e monitoramento reforçado antes de retorno aprovado. Não restaure segredos comprometidos.
6. Se houver dados pessoais, acione `lgpd-compliance` e o controlador/encarregado ou responsável jurídico de imediato. Não envie comunicação à ANPD, clientes ou imprensa automaticamente. Registre momento de ciência e decisões.
7. Faça retrospectiva sem culpabilização: causa, linha do tempo, detecções, resposta, controles ausentes e ações com responsável/prazo. Atualize runbook e reteste; fechamento depende de evidência e aceite do responsável.

## Critério de conclusão
Impacto e incertezas registrados; decisões de contenção e retorno autorizadas; causa mitigada ou risco residual aceito; evidência protegida, obrigações avaliadas e ações de prevenção atribuídas. Sem verificação, mantenha status aberto.

## Referências
- [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [ANPD comunicação de incidente](https://www.gov.br/anpd/pt-br/canais_atendimento/agente-de-tratamento/comunicado-de-incidente-de-seguranca-cis)
