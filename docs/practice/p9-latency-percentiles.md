# P9: Latency percentiles from a JMeter run

**Goal:** compute p50/p95/p99 per endpoint from a JMeter results file, and use it as a **CI gate** for load tests.
Then do it again for a stream of values, which is how Prometheus histograms work.
**Do after:** LeetCode week 7 (heaps) · **Time:** ~5 hrs (two parts)
**Files:** `practice/p9_percentiles/percentiles.py`, `practice/p9_percentiles/test_percentiles.py`

## Part A: exact percentiles from a `.jtl` file

### Input

A JMeter `.jtl` results file in CSV format, with a header row. Real files have about 17 columns. Read them **by header name**
with `csv.DictReader`, so you only need these:

| Column | Meaning |
|---|---|
| `timeStamp` | request start, epoch milliseconds |
| `elapsed` | response time in ms |
| `label` | sampler name, e.g. `GET /pay` |
| `responseCode` | `200`, `504`, … |
| `success` | `true` / `false` |

### Percentile definition: use nearest-rank

For `n` sorted values, `pXX` = the value at 1-based rank `ceil(XX / 100 * n)`.
(Several definitions exist: JMeter, numpy and Prometheus each differ a little. Pick this one so tests are
exact, and write in Notes how the others differ.)

### Requirements

1. Per label: count, error % (`success == "false"`), p50, p95, p99 and mean of `elapsed` (all samples, errors included).
2. Sort the rows by label.
3. `--p95-slo MS`: exit `1` if **any** label's p95 is above `MS`, else `0`. Exit `2` on a missing file or missing columns.
4. Don't use `numpy` or `statistics.quantiles`. Write the percentile function yourself.

### Example

`results.jtl`:

```csv
timeStamp,elapsed,label,responseCode,success
1764496800000,120,GET /pay,200,true
1764496800100,85,GET /pay,200,true
1764496800200,95,GET /pay,200,true
1764496800300,110,GET /pay,200,true
1764496800400,300,GET /pay,200,true
1764496800500,90,GET /pay,200,true
1764496800600,100,GET /pay,200,true
1764496800700,105,GET /pay,200,true
1764496800800,1500,GET /pay,504,false
1764496800900,98,GET /pay,200,true
1764496801000,200,POST /pay,201,true
1764496801100,220,POST /pay,201,true
1764496801200,210,POST /pay,201,true
1764496801300,800,POST /pay,201,true
```

Expected output with `--p95-slo 1000` (exit code `1`, because `GET /pay` p95 = 1500 > 1000):

```
LABEL      COUNT  ERR%   P50  P95   P99   MEAN
GET /pay   10     10.0%  100  1500  1500  260.3
POST /pay  4      0.0%   210  800   800   357.5

SLO breach: GET /pay p95 1500ms > 1000ms
```

Working out `GET /pay`: sorted = `85 90 95 98 100 105 110 120 300 1500`, n = 10.
p50 → rank ceil(5.0) = 5 → **100**. p95 → rank ceil(9.5) = 10 → **1500**. Mean = 2603 / 10 = **260.3**.
Note how one slow request barely moves the median but more than doubles the mean, which is why you alert on percentiles.

## Part B: streaming percentiles

```python
class StreamingPercentiles:
    def add(self, value_ms: float) -> None: ...
    def percentile(self, p: float) -> float | None: ...  # None when empty
```

1. **Exact version:** keep a sorted list with `bisect.insort`. The results must match Part A for the same input.
2. **Bounded-memory version (`HistogramPercentiles`):** fixed buckets
   `[50, 100, 250, 500, 1000, 2500, 5000, inf]`. Keep only a count per bucket. `percentile(p)` returns the **upper
   bound** of the bucket that contains the nearest-rank value. For `GET /pay` above: p50 → **100**,
   p95 → **2500**.
3. Write down in Notes: memory used per version for 10M samples, and how the bucket choice affects accuracy. This is
   exactly the trade-off behind Prometheus `histogram_quantile()` and choosing `buckets` in client libraries.

## Test checklist

- [ ] The percentile function on n = 1, n = 10 (the example), n = 4, and with duplicate values
- [ ] Empty input → `None` (or no row), and no crash
- [ ] Error % and mean on the example
- [ ] Extra columns in the CSV are ignored; a missing `elapsed` column → exit `2`
- [ ] `--p95-slo` exit codes 0 / 1
- [ ] Streaming exact version == Part A on the same data
- [ ] Histogram version: p50 = 100, p95 = 2500 on `GET /pay`

## Concepts

- `csv.DictReader`, `math.ceil`, `bisect.insort`
- Percentile definitions (nearest-rank vs linear interpolation)
- Why averages hide tail latency, and why you can't average percentiles across pods (but you *can* add histograms)

## Interview follow-ups

- "p99 is fine but users complain. What could be wrong?" (per-endpoint vs global, the coordinated-omission
  problem in load tests)
- "How would you get p99 across 50 pods?" (sum the histogram buckets, then compute the quantile)

## Stretch

- An `ALL` row across every label
- Per-minute p95 over `timeStamp`, to spot the moment latency degraded during a ramp-up

## Done when

- [ ] Tests pass, lint is clean
- [ ] Ran it on a real JMeter result from your right-sizing work
- [ ] You can explain why p95 from a histogram is an upper-bound estimate

## Notes / what I learned
