# Integração Hermes: descoberta e escrita local

Ler apenas na configuração ou diagnóstico. A documentação consultada em 04/12/2026 descreve recursos atuais; a instalação da VPS não foi inspecionada. Conferir `hermes --version`, `hermes skills --help`, `hermes cron create --help`, `hermes kanban --help` e opções reais do perfil. Não imprimir config completa, `.env`, auth.json ou valores de tokens. Comandos são orientações para operador, não instalação automática.

## Separação de worktrees

Reutilizar o clone existente. Manter uma árvore oficial sincronizada com revisão publicada e uma worktree local de aprendizagem (por exemplo, branch `hermes/skill-evolution`). No perfil de aprendizagem, `skills.create_dir` pode apontar para o `skills/` dessa worktree se suportado. O Codex lê a revisão congelada de cada reunião, não o diretório vivo. Durante revisão/publicação, não editar o snapshot. Preferir perfil dedicado ou desligar escrita de fundo ao revisar. Uma worktree isola arquivos, não credenciais, rede ou regras de sandbox.

Exemplo de fragmento de configuração (não aplicar por substituição do arquivo):

```yaml
skills:
  create_dir: /CAMINHO/WORKTREE-EXPERIMENTAL/skills
  guard_agent_created: true
  write_approval: true
curator:
  enabled: false
  consolidate: false
  prune_builtins: false
```

Começar com aprovação de escrita nativa ligada durante o piloto; patches e commits locais autorizados no worktree podem usar o fluxo experimental designado. Depois de testar proteção real dos diretórios e escopo da ferramenta, propor `write_approval: false` apenas para perfil isolado com escrita limitada à área experimental. Esta chave é global ao perfil e não restringe exclusivamente `create_dir`. Não liberar a escrita da instalação nativa nem de configuração por consequência. `create_dir` é indexado; não repetir o mesmo path em `external_dirs`. Se a versão exigir `external_dirs`, configurar consulta somente no caminho designado e testar. No perfil operacional, preferir biblioteca oficial somente leitura; o perfil experimental pode consumir suas propostas com identificação de não aprovadas. Usar paths explícitos até colisões e ativação manual estarem homologadas.

Documentação oficial: https://hermes-agent.nousresearch.com/docs/user-guide/features/skills e https://hermes-agent.nousresearch.com/docs/user-guide/features/curator .
