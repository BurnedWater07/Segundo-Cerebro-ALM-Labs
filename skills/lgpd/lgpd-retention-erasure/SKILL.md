---
name: lgpd-retention-erasure
description: "Defina matriz por finalidade/categoria, descarte verificavel e propagação de direitos, considerando backups, logs e contratos."
---

# Retenção e eliminação de dados

## Limites e autoridade

Consulte `AGENTS.md`, `governanca/regras.md`, `skills/README.md`, `skills/SKILLS-PARA-REVISAO.md` e `skills/lgpd/BASELINE.md` do Segundo Cérebro quando acessiveis; leia as regras do projeto e resolva as skills pelo indice canônico. Se faltarem, mantenha estes limites e registre a lacuna. Use somente acesso autorizado, dados sintéticos ou metadados sanitizados. Consulta não autoriza execução: sem instalacao, scripts importados, API externa, login, acesso a dados reais, escrita, migração, notificação, publicação ou produção sem autorização correspondente. Não registre PII, segredos ou logs brutos no Git, prompts, cards ou handoffs. Separe evidência, proposta e desconhecido. Verifique normas vigentes em fontes oficiais por meio autorizado e encaminhe decisões jurídicas ao controlador/encarregado/jurídico; sem fonte atual, marque pendente. Leia [referências e origem](references/fontes.md) quando houver decisão normativa ou adaptacao do upstream.

## Entradas

Mapa, bases aprovadas, contrato efetivo, exigencias setoriais, inventario de storage/réplicas/backups/filas.

## Procedimento

1. Registre por conjunto: finalidade, fundamento, documento/norma, prazo, marco inicial, destino ao expirar, dono, exceção/legal hold e evidência. Distinga tratamento encerrado (arts. 15-16), conservacao autorizada e exercício de direitos. Prazos prescricionais não autorizam manter tudo por padrao.
2. Revise o contrato do cliente: 60 dias se constar e for aplicável, sem estender a todos os dados; se norma exigir conservacao especifica, segregar, minimizar e bloquear usos incompatíveis. Registro de incidente pessoal: mínimo 5 anos pela Res. 15/2024; não aplique ao conjunto inteiro de logs.
3. Projete eliminação por tenant/titular e finalidade em PostgreSQL/Supabase Storage, Redis TTL, n8n execucoes, WAHA, cache, exportacoes e backups. Defina expiracao, reconciliacao de restores (tombstones/registro mínimo), idempotencia e propagação a terceiros quando cabivel (art. 18, par. 6).
4. Teste com dados sintéticos: dry run, bloqueio, exceção, job repetido, replica, restore e confirmacao de operador. Sem apagar produção, volumes, backups ou contas sem aprovação especifica e plano de recuperação.

## Entrega e critério de conclusão

`.lgpd/retention.md` e plano/testes de descarte, evidências e exceções validadas.

## Roteamento

Legal-basis, DSAR, database-security, vendor-audit.

