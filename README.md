# Sitecore Developer MCP Workflow Examples

An independent community learning resource for AI-assisted SitecoreAI development. Developer MCP was released in beta on November 13, 2026. This repository is not an official Sitecore product.

## Start here

- [Setup](docs/setup.md): configure an MCP client and authenticate.
- [Architecture](docs/architecture.md): understand the discovery, review and execution loop.
- [Governance](docs/governance.md): apply human approval and scope controls.
- [Workflow library](workflows/README.md): seven practical prompt recipes.
- [Offline example](examples/README.md): inspect a fictional change plan and run local tests.

## Quick start (offline)

Requires Python 3.10+; no packages, credentials or Sitecore tenant required.

```sh
python validate_plan.py examples/hero-plan.json
python -m unittest discover -s tests -v
```

The validator checks a local illustrative plan, not the MCP protocol or Sitecore schemas. It does not send requests, authenticate or make remote changes. Passing validation is not authorization to execute a change.

## Live exploration

Use a dedicated non-production environment and an authorized account. See the setup guide, confirm the target site and environment, and begin with discovery only. Review every proposed write before allowing execution. Re-read the affected definitions afterward. Publishing and frontend implementation are separate activities and are not demonstrated here.

## Status and limitations

Documentation and client configuration are based on the official Developer MCP documentation reviewed November 27, 2026. The recipes are proposed workflows, not recorded live executions. The offline fixture is fictional; exact tool names and field schemas must be discovered from the connected server. Beta capabilities may change. No live tenant was used to test these examples.

## References

- [Official Developer MCP documentation](https://doc.sitecore.com/sai/en/developers/sitecoreai/sitecore-developer-mcp-server.html)
- [Beta announcement](https://doc.sitecore.com/changelog/sitecoreai/13112026/sitecore-developer-mcp-server-released-in-beta)
- [Companion article](https://www.shatrughnakumar.com/2026/11/sitecore-developer-mcp-bringing-ai-into.html)

Contributions and corrections are welcome. MIT license applies to original repository material, not Sitecore products or trademarks.
