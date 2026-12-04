---
name: lgpd-encryption-keys
description: "Avalie criptografia em transito, armazenamento, backups e campos, e ciclo de vida de chaves conforme risco."
---

# Criptografia e gestao de chaves

## Limites e autoridade

Consulte `AGENTS.md`, `governanca/regras.md`, `skills/README.md`, `skills/SKILLS-PARA-REVISAO.md` e `skills/lgpd/BASELINE.md` do Segundo Cérebro quando acessiveis; leia as regras do projeto e resolva as skills pelo indice canônico. Se faltarem, mantenha estes limites e registre a lacuna. Use somente acesso autorizado, dados sintéticos ou metadados sanitizados. Consulta não autoriza execução: sem instalacao, scripts importados, API externa, login, acesso a dados reais, escrita, migração, notificação, publicação ou produção sem autorização correspondente. Não registre PII, segredos ou logs brutos no Git, prompts, cards ou handoffs. Separe evidência, proposta e desconhecido. Verifique normas vigentes em fontes oficiais por meio autorizado e encaminhe decisões jurídicas ao controlador/encarregado/jurídico; sem fonte atual, marque pendente. Leia [referências e origem](references/fontes.md) quando houver decisão normativa ou adaptacao do upstream.

## Entradas

Mapa e classificação, arquitetura, requisitos de acesso/consulta, armazenamento, backups, chaves e autorizacoes verificadas sem valores.

## Procedimento

1. Identifique ameaças e camadas: TLS, volume/storage e cifragem de campos. Cada camada tem limites; cifragem de disco não impede leitura por processo autorizado ou comprometido. Hash de senha não e cifragem reversivel.
2. Use primitivas/bibliotecas estabelecidas e autenticadas; se cifragem de campo for indicada, documente AEAD, nonce unico, identificador de chave, contexto autenticado e rotação. Indice cego com HMAC pode revelar igualdade; avalie necessidade e risco, sem criar criptografia caseira.
3. Separe chaves de dados, limite acessos, documente backup/recuperação, rotação, revogação e incidentes. Não guarde chave junto ao ciphertext, em Git, prompt ou logs. KMS externo depende de aprovação e análise de fornecedor/transferência.
4. Teste com chaves descartaveis: round trip, alteração de ciphertext, chave antiga/rotação, perda/restore e isolamento de tenant. Não implemente exemplos TypeScript/Prisma upstream sem revisão e teste local autorizado.

## Entrega e critério de conclusão

`.lgpd/security/encryption.md` com ameaças, camadas, ciclo de chaves e evidências; sem segredos.

## Roteamento

secrets-management, database-security, incident-response.

