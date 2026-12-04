---
name: stack-assessment
description: >-
  Avaliar a stack e a maturidade técnica de um projeto existente ou de uma arquitetura proposta, com notas de 0 a 10 por categoria, média ponderada, cobertura de evidências, lacunas e recomendações priorizadas. Usar para diagnóstico técnico, revisão de stack, arquitetura, performance, segurança, banco, design, UX, manutenção e prontidão de entrega; não substituir uma revisão pontual de diff ou uma auditoria especializada.
---

# Avaliação de stack e maturidade técnica

## Contrato de trabalho

Entregar um diagnóstico reproduzível, não uma lista de tecnologias favoritas. Avaliar adequação ao produto, qualidade da implementação observada e capacidade de operação. Separar stack declarada, resolvida no repositório e efetivamente implantada. A stack conhecida da ALMI Labs serve de referência, não de exigência.

Na raiz do Segundo Cérebro, consultar `AGENTS.md`, `governanca/regras.md`, `projetos/README.md`, `desenvolvimento/ambiente.md`, `infraestrutura/inventario.md` e `skills/README.md` conforme pertinência. Ler o README da especialidade antes de selecionar skills auxiliares. Tratar documentação como contexto, não como prova de configuração atual nem permissão.

## Procedimento

1. Delimitar projeto, objetivo, tipo (site, SaaS, app interno, API, automação ou biblioteca), maturidade (planejamento, MVP, staging, produção), público, criticidade, volume, dados, restrições de custo, repositório, revisão e ambiente autorizados. Se houver apenas arquitetura proposta, separar parecer de adequação de nota de implementação; não atribuir execução a uma intenção. Completar com evidências do projeto antes de perguntar. Registrar desconhecidos sem adivinhar.
2. Inventariar a stack por camada com fonte, versão declarada/resolvida/implantada, função, dependências e lacunas. Ler `AGENTS.md`, README, contexto, arquitetura, banco, decisões, manifests, lockfiles, configurações de build, CI, rotas, migrações, testes, estilos e artefatos existentes. Não coletar valores de `.env`, segredos ou dados reais. Priorizar os fluxos críticos e declarar amostragem.
3. Fixar a matriz e os pesos antes de pontuar. Ler [rubrica.md](references/rubrica.md) integralmente. Justificar qualquer adaptação por escopo; manter a matriz padrão como referência em comparações. Usar as quatro verificações de cada categoria ou marcar justificadamente as que não se aplicam. Não confundir desconhecido com não aplicável.
4. Avaliar evidências: começar por leitura estática; usar medições/testes já disponíveis com data e escopo; se autorizados, executar apenas ferramentas locais homologadas e comandos do projeto previamente inspecionados em ambiente isolado. Para cada controle, registrar estado, nota quando cabível, referência arquivo/linha ou artefato de teste e evidência faltante. Diferenciar fato, hipótese e sugestão. Usar [roteamento.md](references/roteamento.md) quando precisar de uma revisão especializada. Não executar scripts importados, instalar ferramentas, chamar APIs externas, varrer alvos, testar carga em produção ou acessar banco real por efeito da consulta.
5. Calcular nota de cada categoria, média ponderada e cobertura conforme a rubrica; registrar média simples como indicador secundário. Conservar precisão interna, exibir uma casa decimal e mostrar pesos e denominadores. Classificar separadamente os bloqueios e a suficiência de evidências. Se a cobertura for insuficiente, rotular a nota como parcial; se não houver nenhum controle avaliado, não calcular nota. Não esconder risco crítico sob média alta.
6. Para cada tecnologia relevante, escolher manter, otimizar, atualizar, substituir, remover ou investigar; justificar benefício esperado, alternativas (incluindo manter o atual), custo, compatibilidade, dependências, dados, risco de migração e validação. Versões novas, moda, número de serviços ou quantidade de testes não são critérios isolados de qualidade. Sem dado de suporte/CVE verificado, marcar consulta pendente.
7. Converter achados em plano priorizado, com impacto, urgência, esforço relativo (P/M/G), dependências, responsável sugerido e aceite verificável. Agrupar causas em vez de repetir o mesmo achado em várias categorias. Distinguir correção, otimização e lacuna de evidência. Entregar com [relatorio.md](references/relatorio.md).
8. Se o projeto usar o MultiAgent Project Template, propor fichas no formato de `tasks/TASK_TEMPLATE.md` ou no card Hermes, de acordo com a fila oficial, sem duplicar estado. Fixar a revisão avaliada para futura reavaliação. Não abrir cards, alterar arquivos do projeto, executar correções ou publicar sem autorização específica.

## Critério de conclusão

Entregar inventário verificável, 12 categorias contabilizadas (avaliadas, desconhecidas ou N/A justificadas), notas rastreáveis, médias e cobertura corretas, bloqueios, decisão por tecnologia relevante, lacunas, plano e próximos passos. Informar revisão/ambiente, limites de acesso, comandos realmente executados, o que não foi testado e skills consultadas. Se não houver repositório ou evidência, entregar somente avaliação preliminar e plano de coleta. A nota mede o escopo observado; não é certificação de segurança, compliance, desempenho ou autorização de release.
