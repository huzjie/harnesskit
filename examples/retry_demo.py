"""Retry a flaky function with exponential backoff."""
from harnesskit.net import retry, RateLimiter

@retry(times=4, backoff=0.1)
def flaky():
    import random
    if random.random() < 0.6:
        raise RuntimeError("flaky")
    return "ok"

print(flaky())

rl = RateLimiter(rate=5, burst=10)
print("allow:", rl.acquire())
