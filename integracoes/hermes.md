---
id: integracoes.hermes
summary: Comportamento documentado e estado de verificação da integração Hermes.
owner: Mateus
access: internal
document_status: draft
sources:
  - documentação oficial Hermes consultada em 2026-11-06
  - inspeção somente de leitura do ambiente desta sessão
---

# Integração com Hermes

## Confirmado na documentação oficial consultada

- O carregamento de contexto de projeto depende do diretório de trabalho e da navegação do agente; não presumir que um arquivo na raiz de uma base distante seja carregado em toda sessão.
- Skills podem ser carregadas de diretórios externos configurados em `skills.external_dirs`; a configuração de diretório de criação de skills é distinta.
- Perfis Hermes mantêm estado/memória separados. Não compartilhar o mesmo `HERMES_HOME` entre processos de agente simultâneos.

Fontes oficiais consultadas:
- https://hermes-agent.nousresearch.com/docs/user-guide/features/context-files/
- https://hermes-agent.nousresearch.com/docs/user-guide/features/skills/
- https://hermes-agent.nousresearch.com/docs/user-guide/features/memory/

## Observado nesta sessão

- `hermes --version` informou Hermes Agent v0.22.7, build 2026.9.24, método Docker.
- O ambiente de ferramenta não tinha o socket Docker do host montado; portanto, não foi possível inspecionar o daemon ou serviços do host.
- A configuração efetiva de `skills.external_dirs` e a forma como uma sessão iniciada fora da base descobre este repositório ainda não foram verificadas.

## Procedimento de verificação antes de integrar

1. Conferir a versão do Hermes e a documentação correspondente.
2. Verificar somente as chaves de configuração relevantes, sem exibir segredos.
3. Testar numa sessão limpa com CWD dentro e fora do repositório.
4. Confirmar se `AGENTS.md` é carregado, quais skills aparecem e se os agentes conseguem gravar na pasta canônica.
5. Verificar isolamento de memória por perfil e ausência de cópias locais divergentes.
6. Registrar resultados, versão, método e data; não tratar documentação como prova da configuração instalada.