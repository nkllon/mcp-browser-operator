# CISO Controls and Governance

This project is intentionally constrained to reduce operational and legal risk.

## Control objectives

1. Prevent unauthorized browser-side effects.
2. Guarantee human accountability for all submit actions.
3. Provide evidentiary audit trails for every action request.
4. Minimize sensitive data exposure in logs and receipts.

## Required controls (baseline)

1. `dry_run` must default to enabled.
2. `submit` must require explicit confirmation token.
3. URL/domain allowlist must be enforced before adapter execution.
4. Action receipts must be written for allow and deny outcomes.
5. Secrets/tokens must be sourced from environment or a secret manager only.

## Recommended enterprise controls

1. RBAC around who may execute `submit` tools.
2. Time-bound confirmation token rotation and expiration policy.
3. Separate duties:
   - operator can stage
   - approver can authorize submit
4. Immutable receipt archival with tamper-evident storage.
5. Change control on policy files (review + approval required).
6. Incident playbook for unintended browser actions, including token revoke and policy lockdown.

## Logging and data handling

1. Do not log raw credential material.
2. Redact sensitive form values in staged/submit receipts.
3. Apply retention TTL to local receipt caches.
4. Export security events to SIEM in production deployments.

## Risk acceptance boundary

Any deployment that disables confirmation gates or broadens allowlists to wildcard internet
targets should be treated as high risk and requires explicit written sign-off.
