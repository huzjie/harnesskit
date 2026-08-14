# 网络重试与限流

```python
from harnesskit.net import retry, async_retry, RateLimiter

@retry(times=4, backoff=2.0)
def call():
    ...

rl = RateLimiter(rate=10, burst=20)
if rl.acquire():
    ...
```
