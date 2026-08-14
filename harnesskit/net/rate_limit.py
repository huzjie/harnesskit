"""Token-bucket rate limiter."""
from __future__ import annotations

import threading
import time


class RateLimiter:
    def __init__(self, rate: float = 10.0, burst: int = 20):
        self.rate = rate
        self.burst = burst
        self.tokens = float(burst)
        self._lock = threading.Lock()
        self._last = time.monotonic()

    def acquire(self, n: int = 1) -> bool:
        with self._lock:
            now = time.monotonic()
            self.tokens = min(self.burst, self.tokens + (now - self._last) * self.rate)
            self._last = now
            if self.tokens >= n:
                self.tokens -= n
                return True
            return False

    def wait(self, n: int = 1) -> None:
        while not self.acquire(n):
            time.sleep(1.0 / self.rate)
