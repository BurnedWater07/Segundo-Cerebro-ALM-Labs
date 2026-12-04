# Verificação determinística do snapshot (opcional no piloto)

O script autoral `scripts/verify_release.py` compara um manifesto mantido pelo operador com objetos Git locais e a lista exata de arquivos alterados. Não lê token, não usa rede, não executa hooks de escrita, não autentica o aprovador, não faz push/merge. Instalar cópia revisada em caminho não gravável pelos agentes; executar apenas em repositório confiável, no ambiente do publicador. Nenhum arquivo do manifesto no Git corporativo.

Manifesto ilustrativo (substituir todos os valores por dados reais verificados pelo operador; hashes devem ser completos):

```json
{
  "repository_full_name": "BurnedWater07/Segundo-Cerebro-ALM-Labs",
  "round_id": "SC-2026-001",
  "base": "<40 hex>",
  "head": "<40 hex>",
  "tree": "<40 hex>",
  "paths": ["skills/design/exemplo/SKILL.md"],
  "operation": "pr-and-merge"
}
```

```bash
python3 /CAMINHO/CONFIAVEL/verify_release.py --repo /CAMINHO/REPO \
  --approval /CAMINHO/PRIVADO/manifesto.json \
  --current-base SHA_BASE_REMOTA_VERIFICADA
```

Verificar via canal confiável identidade, operação, validade, repo/remoto correto e SHA remoto atual antes da chamada. O argumento `--current-base` é dado do publicador, não consulta online. O script exige commit de pai único igual à base, HEAD no commit candidato e checkout limpo, árvore idêntica, lista não vazia de paths exatos sob `skills/`, sem symlinks/gitlinks/modos executáveis novos ou alterados, sem substituição de objetos (`GIT_NO_REPLACE_OBJECTS=1`). Alterações em governança, integração, controle de publicação e outros paths ficam fora deste gate de rotina e exigem processo separado. Um resultado positivo é somente checagem mecânica. O manifesto pode ser falsificado se agentes tiverem escrita nele: filesystem e aprovação autenticada são pré-requisitos, não fornecidos pelo script.

O gate de rotina aceita README de catálogo quando no manifesto exato, mas o operador deve distinguir atualização de índice de alteração de política. A verificação não entende semântica nem detecta todos os segredos; revisão humana e validação cruzada continuam obrigatórias. Não aceitar repositórios/configurações Git controlados por conteúdo não confiável.
