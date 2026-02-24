from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class ActionRequest:
    action: str
    url: str
    selector: str = "body"
    text: str | None = None
    dry_run: bool | None = None
    confirm_token: str | None = None
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class ActionResult:
    status: str
    reason: str
    data: dict[str, Any]
    receipt: dict[str, Any]
