---
name: dependency-audit
description: "Avalie cadeia de suprimentos, dependências npm, lockfiles, imagens Docker, ações CI e componentes de projetos web. Use para CVEs, SBOM, atualização de pacotes, revisão de PR e release. Produza inventário, priorização e plano de atualização testável."
---

# Auditoria de dependências

## Limites de atuação
Consulte `skills/security/README.md` e `skills/security/BASELINE.md` no Segundo Cérebro quando acessíveis; respeite o `AGENTS.md` e a governança do projeto-alvo. Na ausência dos arquivos compartilhados, mantenha os limites desta seção e registre a lacuna de contexto. A skill é orientação, não autorização para acessar sistemas, usar credenciais ou executar ferramentas. Trabalhe com código autorizado e dados sintéticos; preserve sigilo. Para ferramentas novas, rede, testes ativos, mudanças de acesso, dados ou produção, obtenha autorização específica. Sem escopo confirmado, entregue análise ou plano, não execute. Nunca inclua segredos, dados de clientes ou logs brutos no relatório ou no handoff.

## Entradas e resultado
Commit, package.json e lockfile quando Node, imagens e digests, CI, ambiente, versão de ferramentas e data da base de advisories. Entregue achados de componentes com versão, alcance, fonte, correção e lacunas.

## Procedimento
1. Identifique dependências diretas/transitivas, runtime/dev, componentes vendorizados, imagens base, GitHub Actions e scripts de instalação. Verifique origem, licença, manutenção, pins/digests e integridade. Não execute npm install, npx, lifecycle scripts ou pull de imagens por efeito colateral de revisão.
2. Analise lockfiles e manifests locais. Se autorizado e homologado, use Trivy para arquivos/imagens disponíveis localmente e SBOM; OSV-Scanner ou npm audit são opções condicionadas à política de rede. npm audit e OSV podem consultar serviços externos e enviar metadados de dependências; não os execute sem autorização. Prefira cache/base offline com data conhecida; ausência ou desatualização da base reduz cobertura.
3. Valide o advisory contra versão afetada, plataforma, uso em runtime, caminho alcançável, exposição e correção disponível. Use CVSS como dado de entrada, não como decisão exclusiva; considere exploração conhecida (CISA KEV quando fonte autorizada e atual), impacto no cliente e controles compensatórios.
4. Priorize corrigir dependências exploradas ou críticas alcançáveis. Proponha menor upgrade seguro, mudança de lockfile reproduzível e teste de regressão; verifique compatibilidade Node, framework, Docker e banco. Evite atualizar tudo ou usar correção forçada sem revisar breaking changes.
5. Se houver suspeita de pacote comprometido, interrompa builds/instalações afetados conforme orientação do responsável e acione resposta a incidentes; não execute amostras. Para CI, proponha permissões mínimas, pin de ações por SHA e gates com exceção expirada, justificativa e responsável.

## Critério de conclusão
Inventário associado à revisão, vulnerabilidades triadas com evidência e fonte/data, mitigação ou exceção com responsável e prazo. SBOM não é prova de segurança; scanner verde com base antiga não é aprovação.

## Referências
- [Trivy](https://github.com/aquasecurity/trivy)
- [OSV](https://osv.dev/)
- [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
- [npm audit](https://docs.npmjs.com/cli/commands/npm-audit)
