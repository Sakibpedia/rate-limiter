# rate-limiter

Three dependency-free rate limiters with injectable clocks: `TokenBucket`, `SlidingWindow` and `FixedWindow`.

```python
from rate_limiter import TokenBucket

bucket = TokenBucket(rate=10, capacity=20)  # 10 requests/s, burst of 20
if bucket.allow():
    handle_request()
```

All limiters accept a `clock` callable, so tests never sleep and can simulate time exactly.

```bash
python -m rate_limiter bucket --rate 2 --capacity 2 --requests 5
python -m rate_limiter sliding --limit 2 --window 10 --requests 5
python -m rate_limiter fixed --limit 1 --window 5 --requests 5
```

`python -m unittest discover -s tests` — 5 tests, no dependencies. MIT licensed.
