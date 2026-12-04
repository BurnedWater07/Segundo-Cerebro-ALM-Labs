# Matriz de isolamento de dados (exemplo sintético)

Use somente banco local ou homologação explicitamente autorizado. Adapte ao contrato de acesso do projeto; não copie políticas genéricas para produção. Crie fixtures A e B e identidades distintas, sem dados reais. Registre as roles efetivas, grants e políticas associadas. Execute os casos com os mesmos privilégios do runtime, nunca somente como owner.

| Identidade | Objeto/ação | Resultado esperado de exemplo |
| --- | --- | --- |
| Anônimo | Ler registro privado de A | Negação sem dado |
| A | Ler registro próprio permitido | Somente campos permitidos |
| A | Ler registro de B | Negação ou conjunto vazio conforme contrato |
| A | Criar registro para B | Negação, nenhuma linha criada |
| A | Alterar tenant de registro próprio para B | Negação, estado original preservado |
| A | Atualizar/excluir objeto de B | Negação ou zero linhas, sem mudança |
| B | Ler registro próprio | Permitido quando previsto |
| A | RPC/view/Storage/Realtime de B | Nenhum dado não autorizado |
| Serviço | Operação explicitamente atribuída | Permitida apenas no escopo previsto |
| Admin | Operação administrativa prevista | Permitida e registrada; não usar como único teste |

Verifique SELECT/INSERT/UPDATE/DELETE, USING/WITH CHECK, funções/views e privilégios reais. Quando houver APIs, compare acesso direto autorizado e chamada pelo backend. A negação deve impedir efeitos colaterais; retornar 200 com zero linhas pode ser correto para RLS, desde que o contrato e o estado o confirmem. Registre casos não aplicáveis. Não faça dump de produção. Para pgTAP ou Supabase CLI, confirme versão, configuração e alvo antes de rodar qualquer teste autorizado.
