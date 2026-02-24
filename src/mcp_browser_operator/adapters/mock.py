from __future__ import annotations

from mcp_browser_operator.adapters.base import BrowserAdapter


class MockBrowserAdapter(BrowserAdapter):
    def read(self, url: str, selector: str) -> dict:
        return {
            "url": url,
            "selector": selector,
            "content": "mock-content",
        }

    def stage(self, url: str, selector: str, text: str) -> dict:
        return {
            "url": url,
            "selector": selector,
            "staged_text": text,
        }

    def submit(self, url: str, selector: str) -> dict:
        return {
            "url": url,
            "selector": selector,
            "submitted": True,
        }
