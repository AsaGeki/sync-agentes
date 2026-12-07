# sync-agents-mcp

Bridge MCP local do [sync-agents](https://github.com/AsaGeki/sync-agentes): roda na máquina de quem conecta, lê o `.git` da pasta do projeto e conversa com o servidor sync-agents por HTTP. O repositório git onde o chat foi aberto define em qual projeto a IA escreve. Se o chat foi aberto numa pasta que não é repositório mas tem repositórios git diretamente dentro dela (um backend e um frontend lado a lado, por exemplo), todos eles entram no escopo.

## Rodar

```bash
uvx sync-agents-mcp
```

Não é pra rodar na mão: o app de IA (Claude Code, Claude Desktop ou Codex) executa esse comando como servidor MCP stdio. O servidor exige que o cliente se identifique como Claude ou Codex nas chamadas autenticadas.

## Variáveis de ambiente

| Variável | Pra quê |
|---|---|
| `SYNC_AGENTS_URL` | endereço do servidor (padrão `http://127.0.0.1:8787`) |
| `SYNC_AGENTS_TOKEN` | token pessoal, emitido por quem administra o servidor |
| `SYNC_AGENTS_REPO` | caminho do repositório (ou da pasta-pai de vários), só pra app que não abre pasta de projeto (Claude Desktop). Também vale `--repo <caminho>` |

Configuração passo a passo por app: [`CONECTAR_MCP.md`](https://github.com/AsaGeki/sync-agentes/blob/main/CONECTAR_MCP.md).
