# Security Model

## Threat model focus

- Accidental or unauthorized browser actions
- Prompt or UI-induced action escalation
- Silent submissions without operator confirmation

## Required controls

1. `dry_run` defaults to enabled.
2. URL/domain allowlist is mandatory.
3. `submit` requires a human confirmation token.
4. Action receipts are immutable append-only artifacts.
5. Policy is externalized and auditable.
6. Control-plane changes (policy updates) should require review and approval.

## Submit control

`submit` is blocked unless all are true:

- action is allowed by policy
- target origin is allowlisted
- dry-run is explicitly disabled
- confirmation token matches `submit_token_env_var`

## Operational guidance

- Never store confirmation tokens in source control.
- Rotate tokens frequently in automation contexts.
- Keep receipt logs for incident review and replay.
- Enforce least privilege between operators (stage) and approvers (submit).
- Forward high-risk events to enterprise monitoring/SIEM.
