# Architecture

```mermaid
flowchart LR
  C[Client/Agent] --> P[Policy Engine]
  P -->|allow| A[Browser Adapter]
  P -->|block| R[Receipt Writer]
  A --> R
```

## Components

- `Policy`: allowlist and action constraints.
- `Engine`: policy enforcement and dispatch.
- `Adapter`: browser backend integration boundary.
- `ReceiptWriter`: deterministic audit artifacts.
- `MCP Server`: exposes constrained tool surface.

## Execution flow

1. Receive action request.
2. Validate action and origin against policy.
3. Compute effective dry-run mode.
4. Enforce submit confirmation gate.
5. Dispatch to adapter or block.
6. Emit receipt for every request.
