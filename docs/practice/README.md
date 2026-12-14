# SRE practical set

These are the small, ops-flavoured coding problems that SRE / platform interviews ask instead of (or as well as)
LeetCode. Each one reuses a pattern from a LeetCode week, so do it **after** that week. Each one is also built
around a tool you already run in production, so it doubles as an interview story.

**Rules:** the same as everything else in this repo. Write it yourself, write the tests yourself, and ask
Claude for hints and review only.

## Order

| Order | # | Exercise | After LeetCode week | New Python you'll learn |
|---|---|---|---|---|
| 1 | P1 | [ALB access-log analyser](p1-alb-log-analyser.md) | 2 (hashing) | `Counter`, `defaultdict`, `shlex`, `datetime` parsing |
| 2 | P4 | [Restarting-pods report](p4-restarting-pods.md) | 2 (hashing) | `json`, nested dicts, `sorted(key=...)` |
| 3 | P2 | [Sliding-window rate limiter](p2-rate-limiter.md) | 4 (stack and queue) | a class, a `deque` per key, an injectable clock |
| 4 | P3 | [`@retry` decorator](p3-retry-decorator.md) | 4 | decorators, `functools.wraps`, an injectable `sleep` |
| 5 | P8 | [Helm values diff](p8-helm-values-diff.md) | 6 (trees) | recursion, `yaml.safe_load` |
| 6 | P6 | [Alert windows → downtime](p6-alert-downtime.md) | 7 (intervals) | merging intervals, aware `datetime` |
| 7 | P9 | [Latency percentiles from JMeter](p9-latency-percentiles.md) | 7 (heaps) | `csv.DictReader`, percentile definitions, histograms |
| 8 | P5 | [Service startup order](p5-startup-order.md) | 8 (graphs) | Kahn's algorithm, cycle detection |
| 9 | P7 | [`tail -f` with a regex filter](p7-tail-follow.md) | any | generators, `re`, file offsets |

Also here: [Linux and networking troubleshooting drills](linux-networking-drills.md) (D1–D7, ~1.5 h each),
for the "this host is slow" interview round.

Budget about **3–5 hours each**. Which calendar week each one falls in: [timeline](../timeline.md).

## Layout and conventions

```
practice/
  p1_alb_logs/
    alb_logs.py          # your code
    test_alb_logs.py     # your tests
    sample.log           # small inputs you create for tests (optional)
```

- Use one folder per exercise and **no `__init__.py`**. pytest puts the test file's folder on `sys.path`, so
  `from alb_logs import parse_line` works.
- Give each test file a unique name (`test_alb_logs.py`, not `test_main.py`), because pytest needs unique
  basenames when there's no `__init__.py`.
- `make test` runs these too (`practice` is in `testpaths`). Run a single exercise with
  `pytest practice/p1_alb_logs`.
- The function signatures in each brief are **suggestions**. Change them if you have a reason, and write the reason in the brief's Notes.
- **Tests never sleep, hit the network, or need a cluster.** Inject the clock, `sleep` and inputs (this is the
  main design skill these exercises teach).
- A CLI is optional unless the brief asks for one. Where it does, follow the TLS checker's conventions: results to
  stdout, logs to stderr, and meaningful exit codes.
