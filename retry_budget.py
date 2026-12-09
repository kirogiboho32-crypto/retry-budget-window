"""Sliding-window retry budget to prevent cascading retry storms."""
from __future__ import annotations

import time
from collections import deque


class RetryBudget:
    def __init__(self, max_retry_ratio: float = 0.2, window_sec: float = 60.0, min_floor: int = 3) -> None:
        self.max_retry_ratio = max_retry_ratio
        self.window_sec = window_sec
        self.min_floor = min_floor
        self._requests: deque[float] = deque()
        self._retries: deque[float] = deque()

    def _prune(self, now: float) -> None:
        cutoff = now - self.window_sec
        while self._requests and self._requests[0] < cutoff:
            self._requests.popleft()
        while self._retries and self._retries[0] < cutoff:
            self._retries.popleft()

    def record_request(self) -> None:
        now = time.monotonic()
        self._prune(now)
        self._requests.append(now)

    def can_retry(self) -> bool:
        now = time.monotonic()
        self._prune(now)
        allowed = max(self.min_floor, int(len(self._requests) * self.max_retry_ratio))
        if len(self._retries) < allowed:
            self._retries.append(now)
            return True
        return False
