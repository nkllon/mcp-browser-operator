from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4


@dataclass
class Receipt:
    receipt_id: str
    timestamp_utc: str
    action: str
    url: str
    dry_run: bool
    status: str
    reason: str


class ReceiptWriter:
    def __init__(self, output_dir: str):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def write(self, action: str, url: str, dry_run: bool, status: str, reason: str) -> dict:
        receipt = Receipt(
            receipt_id=str(uuid4()),
            timestamp_utc=datetime.now(timezone.utc).isoformat(),
            action=action,
            url=url,
            dry_run=dry_run,
            status=status,
            reason=reason,
        )
        path = self.output_dir / f"{receipt.receipt_id}.json"
        path.write_text(json.dumps(asdict(receipt), indent=2) + "\n", encoding="utf-8")
        return asdict(receipt)
