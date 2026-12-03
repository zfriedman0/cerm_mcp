# cerm-mcp

Read-only MCP server that lets an AI assistant look up data in CERM, the MIS for label printing. Built with [FastMCP](https://gofastmcp.com).

## Tools

| Tool | What it returns |
| --- | --- |
| `get_sales_order(order_id)` | One sales order by its ID, from the CERM Sales Order API |

The tool only reads data. Nothing is created or changed in CERM.

## Project layout

```
src/cerm_mcp/
├── __init__.py      # main(): loads .env and starts the server (the `cerm-mcp` command)
├── server.py        # creates the FastMCP server and registers the tools
├── config.py        # reads the CERM_* settings from the environment / .env
├── cerm_client.py   # async httpx client: OAuth2 login and authenticated requests
└── tools/
    └── jobs.py      # get_sales_order
```

## Setup

Requires Python 3.11+ and [uv](https://docs.astral.sh/uv/).

1. Copy `.env.example` to `.env` and fill in:

   | Variable | Value |
   | --- | --- |
   | `CERM_BASE_URL` | CERM API server, without any `/…-api/…` path |
   | `CERM_TOKEN_URL` | OAuth2 token endpoint |
   | `CERM_CLIENT_ID`, `CERM_CLIENT_SECRET` | OAuth client credentials |
   | `CERM_USERNAME`, `CERM_PASSWORD` | CERM API user |

   The variables are prefixed with `CERM_` on purpose: Windows already sets a plain `USERNAME`, which would override the value in `.env`. All six are required; the server won't start if one is missing.

2. Install dependencies: `uv sync`

The server logs in with the OAuth2 password grant on its first request and logs in again if the API answers `401 Unauthorized`.

## Running

```
uv run cerm-mcp
```

This runs `main()` in `src/cerm_mcp/__init__.py` over stdio. Don't run `server.py` as a script (`uv run src/cerm_mcp/server.py`): its relative imports only work when it's loaded as part of the package.

To try the tools interactively, use the MCP Inspector:

```
npx @modelcontextprotocol/inspector uv run cerm-mcp
```

## Claude Desktop

Add the server to `%APPDATA%\Claude\claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "cerm": {
      "command": "uv",
      "args": ["--directory", "C:\\Users\\zfriedman\\Documents\\Development\\cerm_mcp", "run", "cerm-mcp"]
    }
  }
}
```

Restart Claude Desktop after changing the config.
