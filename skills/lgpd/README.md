# LGPD e engenharia de privacidade (19 skills)

**Estado:** adaptações aprovadas para inclusão; revisão jurídica e homologação operacional pendentes. Fonte upstream MIT, veja [ORIGEM.md](ORIGEM.md) e [LICENSE](LICENSE). Nenhuma skill instalada, nenhuma operação de tratamento executada. Consulte [BASELINE.md](BASELINE.md) antes de selecionar. Use `lgpd-audit` para auditoria ampla ou triagem e uma especialista para tarefa delimitada; não carregar todas de uma vez.

| Skill | Finalidade | Roteamento e dependências |
| --- | --- | --- |
| [lgpd-audit](lgpd-audit/SKILL.md) | Auditoria LGPD e orquestracao | Maestro; todos os demais somente sob demanda. |
| [lgpd-data-mapping](lgpd-data-mapping/SKILL.md) | Mapeamento de dados pessoais | Precede base legal, ROPA, RIPD, retenção e fornecedores. |
| [lgpd-legal-basis](lgpd-legal-basis/SKILL.md) | Bases legais e legítimo interesse | Depende de data-mapping; alimenta consentimento, ROPA, RIPD, retenção e aviso. |
| [lgpd-dpo-encarregado](lgpd-dpo-encarregado/SKILL.md) | Encarregado e canal de privacidade | Antes de ROPA, DSAR e política. |
| [lgpd-ropa](lgpd-ropa/SKILL.md) | Registro de operações (ROPA) | Apos data-mapping, legal-basis e DPO; fornecedores/retenção quando aplicáveis. |
| [lgpd-ripd](lgpd-ripd/SKILL.md) | Relatório de impacto (RIPD) | Data-mapping, legal-basis, ROPA se disponivel; threat-modeling como complemento. |
| [lgpd-consent-schema](lgpd-consent-schema/SKILL.md) | Registro e revogação de consentimento | Legal-basis antes; DSAR, retenção e ECA Digital conforme caso. |
| [lgpd-dsar](lgpd-dsar/SKILL.md) | Direitos dos titulares (DSAR) | Mapa, DPO, retenção, consentimento e api-security. |
| [lgpd-privacy-policy](lgpd-privacy-policy/SKILL.md) | Política e aviso de privacidade | Apos mapa, bases, DPO, ROPA e retenção; fornecedores/transferências quando houver. |
| [lgpd-incident-response](lgpd-incident-response/SKILL.md) | Incidentes com dados pessoais | incident-response técnico; DPO, ROPA, fornecedores, retenção e legacy-retrofit conforme necessidade. |
| [lgpd-vendor-audit](lgpd-vendor-audit/SKILL.md) | Avaliação de fornecedores | Data-mapping, DPA e international-transfer. |
| [lgpd-dpa](lgpd-dpa/SKILL.md) | Contratos e acordos de tratamento (DPA) | Vendor-audit, international-transfer, retention-erasure. |
| [lgpd-international-transfer](lgpd-international-transfer/SKILL.md) | Transferências internacionais | Data-mapping + vendor-audit, DPA, política. |
| [lgpd-audit-logging](lgpd-audit-logging/SKILL.md) | Trilhas de auditoria de privacidade | blue-team-monitoring, database-security, retention-erasure. |
| [lgpd-encryption-keys](lgpd-encryption-keys/SKILL.md) | Criptografia e gestao de chaves | secrets-management, database-security, incident-response. |
| [lgpd-anonymization](lgpd-anonymization/SKILL.md) | Anonimização e pseudonimização | Data-mapping, RIPD, retention-erasure. |
| [lgpd-retention-erasure](lgpd-retention-erasure/SKILL.md) | Retenção e eliminação de dados | Legal-basis, DSAR, database-security, vendor-audit. |
| [lgpd-eca-digital-minors](lgpd-eca-digital-minors/SKILL.md) | ECA Digital e menores | Data-mapping, legal-basis, RIPD, consent-schema, privacy-policy. |
| [lgpd-legacy-retrofit](lgpd-legacy-retrofit/SKILL.md) | Adequação de sistemas legados | Audit pipeline B/C; stack-assessment para maturidade global. |

## Conexão com as demais categorias

- `security/lgpd-compliance`: entrada leve para privacidade; encaminha para está categoria sem duplicar procedimento. `incident-response` técnico coordena contenção e recuperação; `lgpd-incident-response` cobre registro e decisão de comunicação.
- `engineering/stack-assessment`: usa evidência de privacidade como insumo de avaliação; nunca declara certificacao LGPD pela media.
- `documentation/multiagent-template`: use fila oficial e papéis do projeto; não crie um segundo backlog em `.lgpd/`.
- Consulte `skills/README.md` e os indices especializados da revisão realmente disponivel. Todos os nomes acima são de seleção contextual, sem concessao de permissao.
