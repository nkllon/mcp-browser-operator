from __future__ import annotations

from abc import ABC, abstractmethod


class BrowserAdapter(ABC):
    @abstractmethod
    def read(self, url: str, selector: str) -> dict:
        raise NotImplementedError

    @abstractmethod
    def stage(self, url: str, selector: str, text: str) -> dict:
        raise NotImplementedError

    @abstractmethod
    def submit(self, url: str, selector: str) -> dict:
        raise NotImplementedError
