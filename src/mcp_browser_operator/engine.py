from __future__ import annotations

import os

from mcp_browser_operator.adapters.base import BrowserAdapter
from mcp_browser_operator.models import ActionRequest, ActionResult
from mcp_browser_operator.policy import Policy
from mcp_browser_operator.receipts import ReceiptWriter


class PolicyEngine:
    def __init__(self, policy: Policy, adapter: BrowserAdapter):
        self.policy = policy
        self.adapter = adapter
        self.receipts = ReceiptWriter(policy.receipt_dir)

    def execute(self, req: ActionRequest) -> ActionResult:
        if not self.policy.is_action_allowed(req.action):
            return self._blocked(req, False, "action_not_allowed")

        if not self.policy.is_origin_allowed(req.url):
            return self._blocked(req, False, "origin_not_allowlisted")

        dry_run = self.policy.default_dry_run if req.dry_run is None else req.dry_run

        if req.action == "submit" and self.policy.require_human_confirm_for_submit:
            expected = os.getenv(self.policy.submit_token_env_var, "")
            if not req.confirm_token or req.confirm_token != expected:
                return self._blocked(req, dry_run, "invalid_or_missing_confirm_token")

        if req.action == "submit" and dry_run:
            return self._blocked(req, dry_run, "submit_blocked_in_dry_run")

        if dry_run:
            receipt = self.receipts.write(req.action, req.url, dry_run, "ok", "dry_run")
            return ActionResult(
                status="ok",
                reason="dry_run",
                data={"preview": True, "action": req.action},
                receipt=receipt,
            )

        if req.action == "read":
            data = self.adapter.read(req.url, req.selector)
        elif req.action == "stage":
            data = self.adapter.stage(req.url, req.selector, req.text or "")
        elif req.action == "submit":
            data = self.adapter.submit(req.url, req.selector)
        else:
            return self._blocked(req, dry_run, "unknown_action")

        receipt = self.receipts.write(req.action, req.url, dry_run, "ok", "executed")
        return ActionResult(status="ok", reason="executed", data=data, receipt=receipt)

    def _blocked(self, req: ActionRequest, dry_run: bool, reason: str) -> ActionResult:
        receipt = self.receipts.write(req.action, req.url, dry_run, "blocked", reason)
        return ActionResult(status="blocked", reason=reason, data={}, receipt=receipt)
