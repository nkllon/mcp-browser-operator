from __future__ import annotations

import os
import sys
from dataclasses import asdict

from mcp_browser_operator.adapters.mock import MockBrowserAdapter
from mcp_browser_operator.engine import PolicyEngine
from mcp_browser_operator.models import ActionRequest
from mcp_browser_operator.policy import load_policy


def _engine() -> PolicyEngine:
    policy_path = os.getenv("MCP_BROWSER_OPERATOR_POLICY")
    policy = load_policy(policy_path)
    return PolicyEngine(policy=policy, adapter=MockBrowserAdapter())


def main() -> None:
    try:
        from mcp.server.fastmcp import FastMCP
    except Exception as exc:  # pragma: no cover
        print("mcp package is required to run server. Install with: pip install '.[mcp]'", file=sys.stderr)
        print(f"Import error: {exc}", file=sys.stderr)
        raise SystemExit(1)

    engine = _engine()
    app = FastMCP("mcp-browser-operator")

    @app.tool()
    def browser_read(url: str, selector: str = "body", dry_run: bool | None = None) -> dict:
        req = ActionRequest(action="read", url=url, selector=selector, dry_run=dry_run)
        return asdict(engine.execute(req))

    @app.tool()
    def browser_stage(
        url: str,
        selector: str,
        text: str,
        dry_run: bool | None = None,
    ) -> dict:
        req = ActionRequest(action="stage", url=url, selector=selector, text=text, dry_run=dry_run)
        return asdict(engine.execute(req))

    @app.tool()
    def browser_submit(
        url: str,
        selector: str,
        confirm_token: str,
        dry_run: bool | None = False,
    ) -> dict:
        req = ActionRequest(
            action="submit",
            url=url,
            selector=selector,
            confirm_token=confirm_token,
            dry_run=dry_run,
        )
        return asdict(engine.execute(req))

    app.run()


if __name__ == "__main__":
    main()
