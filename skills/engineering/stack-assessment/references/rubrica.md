# Matriz de avaliação v1.0 (proposta ALMI Labs)

## Pesos e controles

Cada categoria tem quatro controles com peso igual dentro dela. Avaliar os controles pelo risco, escala e necessidade reais do produto, sem penalizar uma arquitetura simples por não usar uma tecnologia. O conjunto totaliza 100 pontos de peso.

| ID / categoria | Peso | Quatro controles a avaliar |
| --- | ---: | --- |
| SEC / Segurança e privacidade | 16 | SEC1 autenticação/autorização e isolamento; SEC2 validação de entradas e proteções web/API; SEC3 segredos, dependências e exposição; SEC4 minimização de dados, retenção e logs seguros. |
| DAT / Banco de dados e persistência | 12 | DAT1 modelo, constraints e integridade; DAT2 migrações versionadas/compatibilidade; DAT3 consultas, índices, pool e volume; DAT4 backup, restauração e recuperação de dados. |
| PERF / Performance e otimização | 10 | PERF1 tamanho/carregamento e renderização quando houver UI; PERF2 latência/throughput de API ou jobs; PERF3 cache, rede, trabalho repetido e orçamento de recursos; PERF4 medição reproduzível e regressões. |
| ARC / Arquitetura e escalabilidade | 10 | ARC1 responsabilidade e limites dos módulos; ARC2 contratos e dependências, complexidade/acoplamento; ARC3 capacidade, concorrência e gargalos previstos; ARC4 adequação estrutural e evolução incremental. |
| UX / Experiência e acessibilidade | 8 | UX1 fluxos/tarefas e navegação; UX2 feedback e estados de carregamento/vazio/erro/sucesso; UX3 teclado, foco, contraste e tecnologias assistivas; UX4 responsividade e validação de uso real. |
| UI / Design visual | 6 | UI1 hierarquia, espaçamento, tipografia; UI2 identidade e consistência de tokens/componentes; UI3 legibilidade, contraste visual e qualidade de layout; UI4 acabamento, estados e motion coerentes. |
| QA / Qualidade e testes | 10 | QA1 cobertura de fluxos críticos e falhas; QA2 testes unitários/integração/E2E proporcionais; QA3 lint/tipos/build e verificações de regressão; QA4 ambiente sintético, reprodutibilidade e evidência de resultados. |
| OPS / Infraestrutura e DevOps | 8 | OPS1 build/deploy, versões fixadas e CI; OPS2 separação de ambientes, isolamento e configurações; OPS3 recursos/rede/containers proporcionais; OPS4 rollback de release e automação segura. |
| REL / Confiabilidade e observabilidade | 6 | REL1 logs estruturados sem segredos e correlação; REL2 métricas, objetivos e alertas acionáveis; REL3 tratamento de falhas, timeout, retry e degradação; REL4 recuperação de serviços e resposta a incidentes. |
| INT / APIs, integrações e automação | 5 | INT1 contratos e versionamento; INT2 idempotência, duplicidade e ordenação; INT3 webhooks, filas, limites e erros; INT4 rastreabilidade e dependências externas. |
| MAI / Manutenibilidade e documentação | 5 | MAI1 clareza e coesão do código; MAI2 setup e comandos reproduzíveis; MAI3 contexto, ADRs, regras e handoff; MAI4 processos de revisão, suporte e atualização. |
| FIT / Adequação e sustentabilidade | 4 | FIT1 compatibilidade com requisitos e habilidades da equipe; FIT2 custo total e recursos no cenário previsto; FIT3 ciclo de vida, suporte, licenças e dependência de fornecedores; FIT4 portabilidade, plano de evolução e custo de troca. |

## Escala por controle

| Nota interna | Condição |
| ---: | --- |
| 0 | Controle necessário comprovadamente ausente ou falho; impacto material identificado. |
| 1 | Controle existe, mas apresenta fragilidade grave ou insuficiência recorrente demonstrada. |
| 2 | Parcial; atende parte do risco com lacuna importante evidenciada. |
| 3 | Adequado ao escopo atual, com implementação verificável e sem lacuna material na cobertura analisada. |
| 4 | Robusto e proporcional ao risco, com validação pertinente observada ou artefato confiável do mesmo escopo/revisão. |
| U | Desconhecido: acesso, fonte, medição ou evidência insuficiente. Não atribuir número. |
| N/A | Controle comprovadamente fora do escopo funcional; justificar. Não penalizar nem premiar. |

Uma nota 3 de inspeção estática não comprova comportamento em produção. Se o controle exige teste dinâmico para qualquer conclusão e não há evidência, marcar U. Se uma falha é demonstrável estaticamente, pontuá-la sem explorar o alvo. Documentação declarativa sozinha não demonstra implementação; para projeto só planejado avaliar proposta em parecer separado.

## Cálculo

Para categoria i, w_i = peso padrão (ou perfil declarado); a_i = número de controles aplicáveis (incluindo U); k_i = controles com nota numérica. Para a_i > 0:

- Cobertura c_i = k_i / a_i. Se k_i = 0, nota N/D.
- Nota S_i = 2,5 x soma das notas internas / k_i, quando k_i > 0.
- Peso observado e_i = w_i x c_i. Categoria inteiramente N/A fica fora dos denominadores.
- Média ponderada observada M = soma(e_i x S_i) / soma(e_i). Ignorar categorias sem nota; se soma(e_i) = 0, informar N/D.
- Cobertura ponderada C = 100 x soma(e_i) / soma(w_i das categorias aplicáveis). Se nenhuma for aplicável, informar N/D.
- Média simples secundária = soma(S_i) / quantidade de categorias com nota.

Calcular com valores não arredondados; mostrar uma casa decimal. N/A redistribui o peso dentro de sua categoria; se toda a categoria for N/A, retira seu peso da base. U não vale zero nem recebe nota por dedução; reduz cobertura. Divulgar pesos, controles U/N/A e cobertura para evitar que resultados parciais pareçam melhores. Em caso de mudança de escopo, comparar somente controles comuns ou recalcular ambas as avaliações com os mesmos pesos; não alegar evolução por mudança de denominador.

## Interpretação e bloqueios independentes

| Faixa de M (sem arredondar) | Desempenho observado |
| --- | --- |
| 0 a < 4 | Crítico |
| 4 a < 6 | Frágil |
| 6 a < 8 | Em evolução |
| 8 a < 9 | Bom |
| 9 a 10 | Robusto no escopo avaliado |

- Suficiência: C >= 85% e todos os controles relevantes a bloqueios avaliados. Caso contrário, resultado parcial. Não chamar nenhuma faixa de certificado ou aprovado para produção. Se materialmente faltarem evidências de runtime, informar mesmo com C >= 85%.
- Bloqueado para recomendação de release: falha crítica confirmada (ex.: acesso indevido a dados de outro tenant, segredo privilegiado exposto, perda irreversível de dados em migração, falha de fluxo essencial ou requisito obrigatório não cumprido). Registrar P0 e razão; manter M para acompanhamento. Não investigar com exploração não autorizada.
- Pendente: controles críticos aplicáveis desconhecidos, validação essencial ausente ou escopo não delimitado. Identificar evidência necessária. Distinguir risco potencial de falha confirmada.
- Sem bloqueio identificado: apenas no escopo observado, nunca autoriza deploy. Registrar ressalvas e decisão humana.

Prioridades: P0 bloqueio confirmado; P1 risco alto ou requisito essencial; P2 melhoria relevante; P3 refinamento. Para lacunas U, priorizar a coleta conforme risco. Uma mesma causa pode afetar mais de um controle, mas registrar um achado primário e referências cruzadas para não multiplicar tarefas.

## Exemplos sintéticos de cálculo

1. Todos os controles avaliados: SEC, PERF, QA e REL com S=5 (peso total 42); demais S=7,5 (peso total 58). M=(42x5+58x7,5)/100=6,45; C=100%; média simples=6,666...; exibir 6,5/10 e 6,7/10 (arredondamento decimal usual, meio para cima). Se SEC1 confirmar falha P0, parecer bloqueado apesar da média.
2. Mesmo cenário, só um dos quatro controles PERF avaliados com nota interna 2: S_PERF=5, c_PERF=0,25, e_PERF=2,5. M=(645-37,5)/92,5=6,567...; C=92,5%. Explicar que a aparente subida vem de menor cobertura, não de melhoria. Se algum controle crítico estiver U, o parecer continua parcial.
3. API sem interface: UI inteiramente N/A; UX de usuário final pode ser N/A se não houver interface/fluxo aplicável; experiência de integração fica em INT. Retirar os pesos das categorias totalmente N/A. Uma UI existente mas inacessível para inspeção é U, não N/A.
