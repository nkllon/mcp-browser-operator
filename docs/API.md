# API (MCP Tools)

## `browser_read`

Inputs:

- `url` (string)
- `selector` (string, default: `body`)
- `dry_run` (bool, optional)

Output:

- status, reason, content preview, receipt

## `browser_stage`

Inputs:

- `url` (string)
- `selector` (string)
- `text` (string)
- `dry_run` (bool, optional)

Output:

- status, reason, staged text, receipt

## `browser_submit`

Inputs:

- `url` (string)
- `selector` (string)
- `confirm_token` (string)
- `dry_run` (bool, required false for execution)

Output:

- status, reason, submit result, receipt
