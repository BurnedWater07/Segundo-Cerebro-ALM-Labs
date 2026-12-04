---
name: skill-promotion
description: >-
  Preparar, revisar e publicar mudanças de skills aprovadas na biblioteca oficial da ALMI Labs. Use para congelar snapshot, apresentar diff, registrar aprovação humana, revalidar revisão cruzada, preparar PR e merge autorizado ou recuperação; falhar fechado quando faltar autorização, acesso ou revisão.
---

# Promoção de skills

Consultar governança vigente e `AGENTS.md`. A autorização para escrita local não implica push, PR ou merge. Operação de publicação exige identidade autorizada, revisão exata e escopo. Usar [aprovação](references/aprovacao.md); para verificação mecânica do snapshot, consultar [verificador](references/verificador.md). Não executar scripts importados.

1. Preparar uma revisão Git isolada com um commit de candidato filho direto da base revisada; commit de consolidação local não inclui outros trabalhos. Conferir status limpo, arquivos não rastreados, licenças, validações, dados sensíveis, diferenças de modo e referências. Mostrar diff integral e lista de paths. Scripts, regras, acesso, configuração e publicação em repositório público exigem análise específica; nenhum dado privado no Git. Preservar importadas e mudanças alheias.
2. Registrar pareceres de Hermes e Codex em revisão inicial. Entregar ID, base, commit, tree, lista de caminhos, testes e operação solicitada (PR somente ou PR+merge). Receber decisão humana por canal autenticado; nenhuma aprovação presumida, genérica, antiga ou produzida pelo agente. Estado local/Kanban e relatório não são prova de identidade. Seleção parcial ou ajustes produzem nova revisão e nova aprovação.
3. Após feedback, executar segunda revisão independente no mesmo snapshot. Se houver mudança material, apresentar diff atualizado e parar aguardando nova aprovação. Se ambos confirmarem e o conteúdo for idêntico ao aprovado, encaminhar ao publicador separado. Validar autorização mantida, validade, destino e identidade. Um gate técnico verificará conteúdo, não substituirá autenticação.
4. Publicador com credencial isolada (não acessível aos agentes de aprendizagem/revisão) verifica por leitura `origin/main` e PRs antes de qualquer mutação. Se base avançou, ocorrer conflito, assinatura/permissão faltar ou checks exigidos falharem, não forçar: preservar snapshot e reaprovar após revisão. Usar o verificador local em workspace confiável com manifesto aprovado pelo operador, se homologado. Publicar só branch do commit autorizado, abrir PR, confirmar head SHA e checks, e fazer merge somente se essa operação estiver na aprovação. Não usar push direto à main, force-push, bypass de proteção ou deploy. Sem publicador homologado, fornecer instruções ao responsável e encerrar em bloqueado.
5. Verificar PR/merge e revisão remota por consulta, registrar URL/SHA e verificar conteúdo esperado. Só então sincronizar checkout operacional com revisão aprovada, sem sobrescrever a worktree experimental. Reverter por novo PR autorizado, nunca apagar histórico. Informar publicação efetiva vs commit local vs bloqueio.

Controle não pode ser modificado pelo ciclo que autoriza sua própria publicação. Atualizações desta skill, helper, cron, permissões, credenciais ou mecanismos de aprovação precisam de revisão/implantação separadas pelo responsável.
