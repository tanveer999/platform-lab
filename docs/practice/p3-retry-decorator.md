# P3: `@retry` decorator with exponential backoff and jitter

**Goal:** write the retry wrapper every ops script ends up needing (flaky health checks, rate-limited APIs, a
database that's still starting), and learn decorators properly.
**Do after:** LeetCode week 4 · **Time:** ~3 hrs
**Files:** `practice/p3_retry/retry.py`, `practice/p3_retry/test_retry.py`

## Problem

```python
def retry(
    max_attempts: int = 5,
    base_delay: float = 0.5,
    max_delay: float = 30.0,
    exceptions: tuple[type[BaseException], ...] = (Exception,),
    sleep: Callable[[float], None] = time.sleep,
    rng: Callable[[], float] = random.random,
) -> Callable[[F], F]: ...


@retry(max_attempts=3, exceptions=(ConnectionError,))
def check_health(url: str) -> int: ...
```

**Behaviour:**

1. Call the function. If it returns, return its value.
2. If it raises one of `exceptions` and attempts remain, sleep, then try again.
3. The delay before attempt `n+1` (after failure number `n`, starting at 1) uses **full jitter**:
   `delay = rng() * min(max_delay, base_delay * 2 ** (n - 1))`
4. After `max_attempts` failures, **re-raise the last exception** (don't swallow it or wrap it in a new type).
5. An exception **not** in `exceptions` propagates immediately, with no retry and no sleep.
6. Log each retry at `WARNING`: the function name, the attempt number, the exception and the delay.
7. The decorated function keeps its `__name__` and docstring (`functools.wraps`).

## Example

With `rng = lambda: 1.0` (this removes the randomness so delays are predictable) and a function that always raises `ConnectionError`:

| Settings | `sleep` is called with | Then |
|---|---|---|
| `max_attempts=5, base_delay=0.5, max_delay=30` | `0.5, 1.0, 2.0, 4.0` | raises `ConnectionError` (5 calls, 4 sleeps) |
| `max_attempts=6, base_delay=1, max_delay=5` | `1, 2, 4, 5, 5` | the cap kicks in |
| `max_attempts=1` | (never) | raises right away after 1 call |

With `rng = lambda: 0.25` and the first row's settings, the sleeps are `0.125, 0.25, 0.5, 1.0`.

A function that fails twice and then returns `"ok"` (with `max_attempts=5`) → returns `"ok"` after 3 calls and 2 sleeps.

## Test checklist

Use a fake `sleep` that appends to a list, and a flaky function built with a counter or `iter([...])`.

- [ ] Succeeds on the first try → no sleeps
- [ ] Succeeds on the 3rd try → returns the value, and records exactly 2 sleeps
- [ ] Always fails → raises the **original** exception type after `max_attempts` calls
- [ ] Delay sequence and cap, with `rng=lambda: 1.0`
- [ ] Jitter is applied, with `rng=lambda: 0.25`
- [ ] A non-listed exception (`ValueError`) propagates after 1 call with 0 sleeps
- [ ] `__name__` is preserved
- [ ] A warning is logged per retry (`caplog`)
- [ ] `max_attempts < 1` → `ValueError` when the decorator is created

## Concepts

- Decorators with arguments: three layers of functions (`retry(...)` → `decorator(func)` → `wrapper(*args, **kwargs)`)
- `functools.wraps`, `*args, **kwargs`
- Why add jitter at all? (the thundering herd: 500 pods all retrying at exactly 1s, 2s, 4s…)
- Full jitter vs equal jitter vs decorrelated jitter (the AWS Architecture Blog post "Exponential Backoff And Jitter")

## Don't use this for boto3

botocore already retries with backoff. For AWS calls, configure that instead of wrapping them:
`Config(retries={"max_attempts": 10, "mode": "adaptive"})`. That's what Exercise 2 asks for. Wrapping boto3 in
`@retry` as well would **multiply** the retries (5 × 10 = 50 attempts). Write one line in Notes explaining this.

## Interview follow-ups

- "Which errors should you *not* retry?" (4xx other than 429, non-idempotent POSTs, auth failures)
- "What about an overall deadline instead of a number of attempts?"
- "How do retries make an outage worse?" (retry storms; circuit breakers; retry budgets)

## Stretch

- A `deadline: float | None` total time budget (using an injected clock)
- `retry_if: Callable[[result], bool]` to retry on a bad *result* (e.g. HTTP 503) as well as on exceptions

## Done when

- [ ] Tests pass, lint is clean, and the tests take < 1 s in total (proof that nothing really sleeps)
- [ ] You can write the three-layer decorator from memory

## Notes / what I learned
