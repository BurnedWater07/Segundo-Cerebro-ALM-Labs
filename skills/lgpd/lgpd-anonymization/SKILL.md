---
name: lgpd-anonymization
description: "Reduza identificabilidade em analytics, testes, IA e compartilhamento, avaliando risco residual de reidentificação."
---

# Anonimização e pseudonimização

## Limites e autoridade

Consulte `AGENTS.md`, `governanca/regras.md`, `skills/README.md`, `skills/SKILLS-PARA-REVISAO.md` e `skills/lgpd/BASELINE.md` do Segundo Cérebro quando acessiveis; leia as regras do projeto e resolva as skills pelo indice canônico. Se faltarem, mantenha estes limites e registre a lacuna. Use somente acesso autorizado, dados sintéticos ou metadados sanitizados. Consulta não autoriza execução: sem instalacao, scripts importados, API externa, login, acesso a dados reais, escrita, migração, notificação, publicação ou produção sem autorização correspondente. Não registre PII, segredos ou logs brutos no Git, prompts, cards ou handoffs. Separe evidência, proposta e desconhecido. Verifique normas vigentes em fontes oficiais por meio autorizado e encaminhe decisões jurídicas ao controlador/encarregado/jurídico; sem fonte atual, marque pendente. Leia [referências e origem](references/fontes.md) quando houver decisão normativa ou adaptacao do upstream.

## Entradas

Finalidade, categorias, quasi-identificadores, destinatarios, dados auxiliares plausiveis e requisitos de utilidade.

## Procedimento

1. Determine se dados efetivamente anonimos são viaveis conforme arts. 5 e 12, considerando meios razoaveis disponiveis. Pseudonimização continua sujeita a LGPD; hash de CPF não garante anonimização.
2. Escolha minimização, supressao, agregacao, generalizacao ou tokenizacao conforme risco. Segregue tabela de correspondencia e chaves; para analytics evite grupos raros e cruzamentos que revelem identidade. Avalie privacidade diferencial quando justificada, sem prometer anonimato por parametro isolado.
3. Teste risco residual com dados sintéticos e cenarios de ligacao/inferencia, registre limites, utilidade e critério de aceitacao. Não tente reidentificar pessoas reais nem exponha datasets.
4. Avalie PostgreSQL/Supabase views e acesso, Redis, logs, n8n e prompts/embeddings; não suponha que mascarar frontend remove dados de backend. Se risco permanecer, trate como dado pessoal e restrinja compartilhamento.

## Entrega e critério de conclusão

`.lgpd/security/anonymization.md` com técnica, ameaças, testes, risco residual e decisão do controlador.

## Roteamento

Data-mapping, RIPD, retention-erasure.

