# Architecture and boundaries

```mermaid
flowchart TD
 A[Developer requirement] --> B[AI coding agent]
 B --> C[Developer MCP discovery]
 C --> D[Proposed change plan]
 D --> E{Human approval of exact changes}
 E -->|No| F[Stop or revise]
 E -->|Yes| G[Authorized scoped MCP write]
 G --> H[Read back and compare]
 H --> I[Human review before separate publication]
```

The client connects to the Sitecore-hosted MCP server. The agent interprets requirements; the server exposes development capabilities. The human owns the change decision. OAuth establishes identity, not approval of a particular change.

Component definitions and content types are not equivalent to React implementation. Frontend rendering, accessibility testing, deployment and publication remain separate engineering concerns. The local validator is a teaching example, not a proxy, MCP server or enforced remote security boundary.
