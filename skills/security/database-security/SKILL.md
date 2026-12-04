---
name: database-security
description: "Projete e audite PostgreSQL, Supabase e Redis, incluindo isolamento multi-tenant, RLS, grants, funções/views, Storage, Realtime, conexões, migrações, backups e restauração. Use em novas tabelas, alterações de políticas, incidentes de exposição ou revisão de persistência."
---

# Segurança de bancos de dados

## Limites de atuação
Consulte `skills/security/README.md` e `skills/security/BASELINE.md` no Segundo Cérebro quando acessíveis; respeite o `AGENTS.md` e a governança do projeto-alvo. Na ausência dos arquivos compartilhados, mantenha os limites desta seção e registre a lacuna de contexto. A skill é orientação, não autorização para acessar sistemas, usar credenciais ou executar ferramentas. Trabalhe com código autorizado e dados sintéticos; preserve sigilo. Para ferramentas novas, rede, testes ativos, mudanças de acesso, dados ou produção, obtenha autorização específica. Sem escopo confirmado, entregue análise ou plano, não execute. Nunca inclua segredos, dados de clientes ou logs brutos no relatório ou no handoff.

## Entradas e resultado
Esquema/migrations, versão real, papéis, matriz de acesso, fluxos de dados, ambiente e estratégia de backup. Entregue inventário de objetos e permissões, matriz de isolamento e alterações propostas com rollback.

## Procedimento
1. Leia migrations, schemas expostos, grants, roles e políticas do repositório. Se inspeção de instância estiver autorizada, use acesso somente leitura e consultas de metadados; não leia registros reais, não imprima strings de conexão, não altere objetos. Confirme versão e se Supabase é hospedado ou autogerenciado.
2. PostgreSQL: separe owner/migrator, runtime e leitura; privilégios mínimos por schema/tabela/função, sem superuser, ownership ou BYPASSRLS para runtime ordinário. Revise acesso de PUBLIC, default privileges, pg_hba, TLS e conexões privadas. Use parâmetros SQL e transações; confirme limites/timeout.
3. Supabase: revise grants + RLS em todas as tabelas expostas e cada operação (SELECT, INSERT, UPDATE, DELETE), USING e WITH CHECK conforme aplicável. Negação por padrão; tenant deriva de identidade e associação verificadas. Revise funções SECURITY DEFINER (search_path fixo e EXECUTE mínimo), views e RPC, Storage/buckets e políticas de objetos, Realtime/publicações e contexto de acesso. Chaves publishable/anon podem estar no cliente com políticas corretas; secret/service_role e chaves de bypass ficam exclusivamente em backend autorizado.
4. Use a [matriz de isolamento](references/tenant-matrix.md) com fixtures sintéticas e papéis efetivos, não apenas owner/admin. Verifique que RLS e grants funcionam juntos. No Redis, revise rede privada, ACL por serviço e comando, TLS onde aplicável, separação por instância quando necessário, TTL e persistência; prefixos e bancos lógicos não são fronteiras de segurança.
5. Revise backups criptografados, acesso, retenção, RPO/RTO acordados e recuperação em ambiente isolado. Teste restauração com dados sintéticos ou cópia explicitamente aprovada. Inclua migrações compatíveis e plano de rollback sem perda de dados; não rode DDL, dumps de produção, restauração ou limpeza sem aprovação.
6. Use psql/pgTAP ou Supabase CLI local, se já homologados e autorizados; SQL deve ser revisado e apontado explicitamente para ambiente de teste. Security Advisor pode ser evidência complementar somente por acesso autorizado, sem APIs externas automáticas.

## Critério de conclusão
Objetos expostos têm decisões verificáveis de grants/RLS; teste entre tenants passa com identidades representativas; backups não são considerados recuperáveis até restauração testada. Documente lacunas e riscos por objeto.

## Referências
- [PostgreSQL 17 RLS](https://www.postgresql.org/docs/17/ddl-rowsecurity.html)
- [Supabase RLS](https://supabase.com/docs/guides/database/postgres/row-level-security)
- [Supabase security checklist](https://supabase.com/docs/guides/security/production-checklist)
- [Redis security](https://redis.io/docs/latest/management/security/)
