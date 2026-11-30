# P2: Sliding-window rate limiter

**Goal:** implement the logic behind "100 requests per minute per API key", the kind of thing HAProxy
`stick-table`s, API Gateway usage plans and nginx `limit_req` do for you. This is one of the most common SRE
interview questions, so be ready to discuss the trade-offs.
**Do after:** LeetCode week 4 (especially 933, Number of Recent Calls) · **Time:** ~3 hrs
**Files:** `practice/p2_rate_limiter/rate_limiter.py`, `practice/p2_rate_limiter/test_rate_limiter.py`

## Problem

```python
class SlidingWindowLimiter:
    def __init__(
        self, limit: int, window_seconds: float, clock: Callable[[], float] = time.monotonic
    ) -> None: ...

    def allow(self, client_id: str) -> bool:
        """True if this request is allowed, and record it. False otherwise."""
```

**Rule (sliding log):** a request from `client_id` at time `t` is allowed if fewer than `limit` **allowed** requests
from that client happened in the window `(t - window_seconds, t]`. Rejected requests are **not** recorded.

Each client has its own independent window.

## Example

`limit=3, window_seconds=10`, all from client `"a"` unless noted. The `clock` is a fake that you set by hand.

| t | call | result | why |
|---|---|---|---|
| 0 | `allow("a")` | True | 0 in window |
| 1 | `allow("a")` | True | 1 in window |
| 2 | `allow("a")` | True | 2 in window |
| 3 | `allow("a")` | **False** | 3 in window (0, 1, 2) |
| 3 | `allow("b")` | True | `b` has its own window |
| 9.9 | `allow("a")` | **False** | 0, 1 and 2 still in (−0.1, 9.9] |
| 10 | `allow("a")` | True | window is (0, 10], so `0` has dropped out → 1, 2 |
| 10.5 | `allow("a")` | **False** | (0.5, 10.5] holds 1, 2 and 10 |
| 11 | `allow("a")` | True | (1, 11] holds 2 and 10 |

The boundary at `t=10` is deliberate: decide whether the window is open or closed at its old end, write a test for
it, and match the table above.

## Requirements

1. The clock is **injected**. Tests use a fake clock and never `time.sleep`.
2. Use `collections.deque` per client and drop expired timestamps from the left.
3. Validate the constructor: `limit >= 1` and `window_seconds > 0`, otherwise raise `ValueError`.
4. Memory: a client that has gone quiet shouldn't keep its deque forever. Remove empty deques once they're cleaned.

## Test checklist

- [ ] The whole example table above, as one parametrized or step-by-step test
- [ ] Two clients don't affect each other
- [ ] Rejected requests don't extend the block (this is what makes it a *sliding log*, not a "penalty box")
- [ ] Invalid constructor arguments raise `ValueError`
- [ ] Idle clients get cleaned up (check the internal dict size; this is OK in a test)

## Concepts

- `deque.append` / `popleft` and why `list.pop(0)` is O(n)
- Dependency injection of time (the same idea as `now` in the TLS checker)
- `time.monotonic()` vs `time.time()`: which one can jump backwards, and why that matters here

## Interview follow-ups (write short answers in Notes)

- Fixed window vs sliding log vs sliding-window counter vs token bucket: memory per client, burst behaviour
- "You have 3 replicas behind the ALB. Now what?" (shared state: Redis `INCR`+`EXPIRE`, or a sorted set per key)
- "Is it thread-safe?" (no; add a `threading.Lock` and explain where)
- Memory with 1M clients × 100 timestamps each

## Stretch

- `retry_after(client_id) -> float`: the seconds until the next request would be allowed (this becomes the HTTP `Retry-After` header)
- A `TokenBucketLimiter` with the same interface, and a test that shows the burst-behaviour difference

## Done when

- [ ] Tests pass, lint is clean
- [ ] You can whiteboard it in under 15 minutes and talk through the follow-ups

## Notes / what I learned
