---
id: infraestrutura.inventario
summary: Inventário inicial da VPS e serviços conforme mapa fornecido por Mateus.
owner: Mateus
access: internal
document_status: active
sources:
  - mapa inicial da infraestrutura fornecido por Mateus nesta conversa
---

# Inventário inicial da infraestrutura

## Estado e fonte

Os itens abaixo foram confirmados por Mateus como confiáveis para uso como contexto inicial. Eles vêm do mapa fornecido pelo proprietário; não representam uma inspeção independente feita por este agente. Configurações e estado operacional devem ser consultados novamente antes de uma alteração ou diagnóstico dependente de atualidade.

## VPS e orquestração

- Provedor: Contabo.
- Sistema operacional informado: Ubuntu Server 24.04 LTS; arquitetura x86_64.
- Recursos informados: aproximadamente 11 GB de RAM e 96 GB de armazenamento.
- Docker Engine 29.4.1 e Docker Compose 5.1.3, conforme mapa fornecido.
- Docker Swarm ativo; um nó, Manager e Leader.
- Usuário administrativo habitual no host: `mateus`, com `sudo` para ações administrativas.
- EasyPanel também utiliza a infraestrutura Docker.
- Containers iniciados com `docker run` não são necessariamente serviços Swarm.

## Serviços identificados no mapa

| Serviço | Finalidade declarada |
|---|---|
| EasyPanel | Gerenciamento de aplicações |
| Traefik | Proxy reverso e roteamento |
| n8n | Automação de processos |
| PostgreSQL 17 | Banco de dados |
| Redis 7 | Cache e filas |
| WAHA | Integração com WhatsApp |
| Grafana | Dashboards e monitoramento |
| Prometheus | Coleta de métricas |
| Node Exporter | Métricas do host |
| Redis Commander | Interface de gerenciamento Redis |
| Hermes Agent | Assistente em container independente |

Redes listadas no mapa: `bridge`, `docker_gwbridge`, `easypanel`, `easypanel-alm-labs01`, `host`, `ingress` e `none`. A topologia e as relações entre serviços ainda precisam ser consultadas quando relevantes. Não presumir nomes reais de containers, endereços internos, credenciais ou redes de serviços sem inspeção autorizada.

## Hermes no host, conforme mapa

- Container independente, não gerenciado como serviço Swarm; imagem informada: `nousresearch/hermes-agent:latest`, nome `hermes`.
- Gateway interno na porta 8642 e Dashboard na 9119; ambas vinculadas ao localhost do host.
- Reinício `unless-stopped`; limite informado de 2 CPUs e 4 GiB de RAM; rede bridge.
- Socket Docker do host não montado.
- Volume persistente informado: `/home/mateus/.hermes` no host montado em `/opt/data` no container.
- Tailscale Serve encaminha o Dashboard pela rede privada; Dashboard não publicado diretamente em porta pública.
- Segundo o mapa, processos de supervisão executam como root; Gateway e Dashboard como UID 10000; seccomp ativo, AppArmor `docker-default`, sem modo privilegiado e sem capacidades Linux efetivas para o Gateway.

## Regras de operação

- Diagnosticar antes de intervir; preservar EasyPanel e Swarm existentes.
- Não presumir autorização para alterar serviços. Consultar Mateus antes de mudanças com impacto em produção, dados, custos, firewall, SSH, usuários, permissões ou bancos.
- Não apagar volumes, bancos ou arquivos sem autorização explícita.
- Não solicitar acesso irrestrito ao Docker Socket.
- Não guardar credenciais neste documento.

## Atualização

Registrar observações atuais com data, método/comando e fonte apropriados, sem substituir silenciosamente os dados confirmados por Mateus. Uma observação nova não apaga a informação histórica; marque a anterior como desatualizada ou supersedida quando necessário.