
# Sitecore Developer MCP Workflow Examples

![Sitecore](https://img.shields.io/badge/Sitecore-Developer%20MCP-EB1F1F)
![Status](https://img.shields.io/badge/Developer%20MCP-Beta-orange)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Community](https://img.shields.io/badge/Sitecore-Community-purple)

A practical, open-source learning resource for exploring AI-assisted development workflows using Sitecore Developer MCP.

This repository brings together reusable prompts, architectural guidance, content modeling patterns, component development workflows, and responsible AI governance practices.

Developer MCP was released in beta on November 13, 2026.

> This is an independent community contribution, not an official Sitecore product.

## Why This Repository?

As AI becomes part of everyday software development, developers need structured approaches to integrating AI capabilities into their engineering workflows.

The objective of this repository is to help Sitecore developers and architects explore Developer MCP while maintaining architectural consistency, developer oversight, security, and engineering quality.

## Key Features

- Site and component discovery workflows
- AI-assisted content modeling
- Component development recipes
- Reusable developer prompts
- MCP client configuration examples
- Human approval and governance patterns
- Offline workflow validation
- Automated unit tests
- GitHub Actions integration

## Architecture Overview

```mermaid
flowchart TD
    A[Sitecore Developer] --> B[AI Coding Agent]
    B --> C[MCP Client]
    C --> D[Sitecore Developer MCP]
    D --> E[Site Discovery]
    D --> F[Component Discovery]
    D --> G[Content Modeling]
    E --> H[Proposed Change Plan]
    F --> H
    G --> H
    H --> I[Human Review and Approval]
    I --> J[Authorized Execution]
    J --> K[Verification]
```

The diagram represents a conceptual development workflow rather than an official Sitecore architecture.

## Workflow Library

| Workflow | Description |
|---|---|
| Site Discovery | Understand the target site and environment |
| Component Discovery | Explore existing component definitions |
| Content Modeling | Plan reusable content structures |
| Hero Banner | Explore component definition workflows |
| CTA Card | Explore reusable content models |
| Component Update | Plan controlled component changes |
| Content Creation | Explore safe content creation |

[Explore all workflow examples](workflows/README.md)

## Getting Started

| Resource | Description |
|---|---|
| [Setup Guide](docs/setup.md) | MCP client configuration and authentication |
| [Architecture](docs/architecture.md) | Discovery, review and execution |
| [Governance](docs/governance.md) | Human approval and security controls |
| [Workflow Library](workflows/README.md) | Practical developer prompts |
| [Offline Examples](examples/README.md) | Sample change plans and validation |

## Quick Start - Offline Validation

### Prerequisites

- Python 3.10 or later
- Git
- No external Python packages required
- No Sitecore tenant or credentials required

### Clone the Repository

```bash
git clone https://github.com/shatrughnakumar/sitecore-developer-mcp-workflows.git

cd sitecore-developer-mcp-workflows
```

### Validate a Sample Workflow

```bash
python validate_plan.py examples/hero-plan.json
```

### Run Unit Tests

```bash
python -m unittest discover -s tests -v
```

The validator checks a local illustrative change plan. It does not validate the MCP protocol or Sitecore schemas, authenticate with Sitecore, or execute remote changes.

Passing validation does not authorize a change.

## Live Exploration

When exploring Developer MCP in a connected environment:

1. Use a dedicated non-production environment.
2. Authenticate using an authorized account.
3. Confirm the target site and environment.
4. Begin with discovery operations.
5. Review proposed changes.
6. Obtain human approval before execution.
7. Verify the affected definitions afterward.

Publishing and frontend implementation are separate activities and are not demonstrated in this repository.

## Engineering and Governance Principles

- Human approval before write operations
- Least-privilege access
- Environment isolation
- Architectural consistency
- Reusable content models
- Validation before execution
- Responsible AI adoption

## Who Should Use This Repository?

- Sitecore Developers
- Sitecore Solution Architects
- Technical Architects
- Technical Leads
- AI-assisted Engineering Teams
- Sitecore Community Members

## Status and Limitations

Documentation and client configurations are based on official Developer MCP documentation reviewed on November 27, 2026.

- Developer MCP is currently in beta.
- Recipes are proposed workflows, not recorded live executions.
- Offline examples use fictional data.
- Exact tool names and schemas must be discovered from the connected server.
- No live Sitecore tenant was used to validate these examples.
- Beta capabilities may change.

## Related Article

[Sitecore Developer MCP: Bringing AI into Development Workflows](https://www.shatrughnakumar.com/2026/11/sitecore-developer-mcp-bringing-ai-into.html)

## Official References

- [Sitecore Developer MCP Documentation](https://doc.sitecore.com/sai/en/developers/sitecoreai/sitecore-developer-mcp-server.html)
- [Developer MCP Beta Announcement](https://doc.sitecore.com/changelog/sitecoreai/13112026/sitecore-developer-mcp-server-released-in-beta)

## Contributing

Community feedback, suggestions, corrections, and additional workflow examples are welcome.

Please read the [Contribution Guidelines](CONTRIBUTING.md) before submitting a pull request.

## Author

**Shatrughna Kumar**

Technical Architect | Sitecore | Digital Experience Platforms | AI-assisted Engineering

- [Technical Blog](https://www.shatrughnakumar.com/)
- [GitHub](https://github.com/shatrughnakumar)
- [X](https://x.com/shatrughnakr)

## License

This repository is licensed under the MIT License.

The license applies to original repository material, not Sitecore products or trademarks.

---

Built for the Sitecore developer community.
