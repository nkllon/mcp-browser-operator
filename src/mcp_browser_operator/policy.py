from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import urlparse

import yaml


@dataclass
class Policy:
    allowed_origins: list[str] = field(default_factory=lambda: ["localhost"])
    allow_actions: list[str] = field(default_factory=lambda: ["read", "stage", "submit"])
    default_dry_run: bool = True
    require_human_confirm_for_submit: bool = True
    submit_token_env_var: str = "MCP_BROWSER_OPERATOR_CONFIRM_TOKEN"
    receipt_dir: str = "./receipts"

    def is_action_allowed(self, action: str) -> bool:
        return action in self.allow_actions

    def is_origin_allowed(self, url: str) -> bool:
        host = (urlparse(url).hostname or "").lower().strip()
        if not host:
            return False
        for origin in self.allowed_origins:
            origin = origin.lower().strip()
            if host == origin or host.endswith(f".{origin}"):
                return True
        return False



def load_policy(path: str | Path | None) -> Policy:
    if not path:
        return Policy()

    cfg_path = Path(path)
    raw = yaml.safe_load(cfg_path.read_text(encoding="utf-8")) or {}
    return Policy(
        allowed_origins=list(raw.get("allowed_origins", ["localhost"])),
        allow_actions=list(raw.get("allow_actions", ["read", "stage", "submit"])),
        default_dry_run=bool(raw.get("default_dry_run", True)),
        require_human_confirm_for_submit=bool(raw.get("require_human_confirm_for_submit", True)),
        submit_token_env_var=str(raw.get("submit_token_env_var", "MCP_BROWSER_OPERATOR_CONFIRM_TOKEN")),
        receipt_dir=str(raw.get("receipt_dir", "./receipts")),
    )
