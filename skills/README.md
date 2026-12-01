# Skills

Esta pasta guarda procedimentos reutilizáveis, não conhecimento específico de um cliente ou projeto. Ainda não há skills da ALMI Labs consolidadas nesta base.

## Formato

Use uma pasta por skill com `SKILL.md`, `name` e uma descrição clara de quando utilizá-la. O procedimento deve indicar objetivo, pré-requisitos, entradas, passos, validação e falhas conhecidas. Acrescente `scripts/`, `references/` ou `assets/` somente quando forem necessários.

Mantenha um procedimento-base portável. Separe adaptações de plataforma em arquivos de referência apenas quando houver diferenças reais. Endereços de ambientes, parâmetros de clientes e credenciais devem ser entradas consultadas em fonte autorizada, nunca valores genéricos gravados na skill.

A descoberta e instalação variam entre agentes; consulte `integracoes/` antes de pressupor que uma skill aqui será carregada automaticamente.