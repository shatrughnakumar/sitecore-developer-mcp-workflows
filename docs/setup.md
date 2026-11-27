# Setup

Use only an authorized non-production tenant. The documented endpoint is `https://edge-platform.sitecorecloud.io/mcp/developer`. It uses Streamable HTTP and browser-based MCP OAuth; do not add tokens or secrets to these files.

## VS Code

Copy `configs/vscode.mcp.json` to `.vscode/mcp.json` in your local workspace. Open the MCP client, connect and complete the browser sign-in.

## Cursor

Copy `configs/cursor.mcp.json` to `.cursor/mcp.json` and connect using the client UI.

## Claude Code

```sh
claude mcp add --transport http sc-developer https://edge-platform.sitecorecloud.io/mcp/developer
```

## Codex

Add the contents of `configs/codex.toml` to `~/.codex/config.toml`, then run `codex mcp login sc-developer`.

## OpenCode

Merge `configs/opencode.json` into your local `opencode.json` and run `opencode mcp auth sc-developer`.

Check current client documentation before connecting. Confirm account, organization, environment and site; if the client cannot establish these, stop. Start with the discovery workflow. Never approve write calls merely because a prompt asks for them.

[Official setup reference](https://doc.sitecore.com/sai/en/developers/sitecoreai/sitecore-developer-mcp-server.html)
