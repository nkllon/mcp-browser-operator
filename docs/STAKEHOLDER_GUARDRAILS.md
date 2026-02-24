# Stakeholder Guardrails Matrix

This matrix keeps controls legible across security, engineering, operations, and human factors.

## CISO perspective (risk and assurance)

- Enforce policy allowlists and confirmation gates.
- Require audit receipts for every decision path (allow/block).
- Route high-risk actions and failures into SIEM workflows.

## CTO perspective (architecture and scalability)

- Keep browser adapter boundary clean so backends are swappable.
- Keep policy model versioned and testable.
- Preserve protocol stability (`read`, `stage`, `submit`) across integrations.

## IT Ops perspective (operability and support)

- Provide deterministic preflight checks before live usage.
- Emit actionable error reasons (not generic failures).
- Support rollback by toggling policy to deny submit globally.

## Counselor Troi perspective (human-in-the-loop and intent)

- Treat operator intent as first-class data, not implied context.
- Require explicit consent before irreversible actions.
- Default toward safe behavior when confidence or state is ambiguous.
- Keep interaction traces human-readable for post-incident understanding.
