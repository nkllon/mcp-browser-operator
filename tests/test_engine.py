from __future__ import annotations

import os
from pathlib import Path

from mcp_browser_operator.adapters.mock import MockBrowserAdapter
from mcp_browser_operator.engine import PolicyEngine
from mcp_browser_operator.models import ActionRequest
from mcp_browser_operator.policy import Policy



def test_blocks_unallowlisted_origin(tmp_path: Path) -> None:
    policy = Policy(allowed_origins=["example.com"], receipt_dir=str(tmp_path))
    engine = PolicyEngine(policy=policy, adapter=MockBrowserAdapter())

    result = engine.execute(ActionRequest(action="read", url="https://linkedin.com/feed"))
    assert result.status == "blocked"
    assert result.reason == "origin_not_allowlisted"



def test_submit_requires_confirm_token(tmp_path: Path, monkeypatch) -> None:
    monkeypatch.setenv("MCP_BROWSER_OPERATOR_CONFIRM_TOKEN", "secret")

    policy = Policy(
        allowed_origins=["linkedin.com"],
        default_dry_run=False,
        require_human_confirm_for_submit=True,
        receipt_dir=str(tmp_path),
    )
    engine = PolicyEngine(policy=policy, adapter=MockBrowserAdapter())

    blocked = engine.execute(
        ActionRequest(action="submit", url="https://linkedin.com/feed", selector="button.comment")
    )
    assert blocked.status == "blocked"
    assert blocked.reason == "invalid_or_missing_confirm_token"

    ok = engine.execute(
        ActionRequest(
            action="submit",
            url="https://linkedin.com/feed",
            selector="button.comment",
            confirm_token="secret",
            dry_run=False,
        )
    )
    assert ok.status == "ok"
    assert ok.reason == "executed"
    assert ok.data["submitted"] is True



def test_stage_dry_run_by_default(tmp_path: Path) -> None:
    policy = Policy(allowed_origins=["linkedin.com"], default_dry_run=True, receipt_dir=str(tmp_path))
    engine = PolicyEngine(policy=policy, adapter=MockBrowserAdapter())

    result = engine.execute(
        ActionRequest(
            action="stage",
            url="https://linkedin.com/feed",
            selector="div[contenteditable='true']",
            text="hello",
        )
    )
    assert result.status == "ok"
    assert result.reason == "dry_run"
