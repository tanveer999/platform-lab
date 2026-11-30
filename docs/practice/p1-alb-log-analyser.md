# P1: ALB access-log analyser

**Goal:** given an AWS Application Load Balancer access log, answer the first questions you'd ask in a 5xx
incident: who is calling, what status codes came back, did the **ALB** or the **target** generate the 5xx, and when
did they peak.
**Do after:** LeetCode week 2 · **Time:** ~4 hrs
**Files:** `practice/p1_alb_logs/alb_logs.py`, `practice/p1_alb_logs/test_alb_logs.py`

This is the log-based version of Exercise 2 (which uses CloudWatch metrics), so the two cross-check each other.

## Input format

One request per line, space-separated, with some fields in double quotes (the request line and the user agent contain
spaces). The fields you need, by position (0-based):

| Pos | Field | Example | Notes |
|---|---|---|---|
| 1 | `time` | `2026-11-30T10:42:01.123456Z` | UTC, ISO 8601 |
| 3 | `client:port` | `10.0.1.5:51234` | |
| 4 | `target:port` | `10.0.2.10:8080` | `-` if no target was chosen |
| 8 | `elb_status_code` | `502` | what the client saw |
| 9 | `target_status_code` | `500` | `-` if the target never sent a response |
| 12 | `"request"` | `"GET https://api.example.com:443/pay HTTP/1.1"` | quoted |
| 16 | `target_group_arn` | `arn:aws:...:targetgroup/tg-payments/aaa` | `-` if no target group |

Real lines have about 30 fields. The example below is **cut off after field 17** (`trace_id`) to keep it readable, and
your parser must work with either length.

**Key rule:** a 5xx is **ELB-generated** when `elb_status_code` is 5xx and `target_status_code` is `-`. It is
**target-generated** when `target_status_code` itself is 5xx.

## Requirements

1. `parse_line(line) -> AlbEntry | None`: return `None` for lines that don't parse. Never raise.
2. `summarise(entries, top_n=10) -> Summary` with:
   - parsed / skipped line counts
   - top N client IPs (without the port), by count; break ties by IP string ascending
   - counts per `elb_status_code`
   - 5xx split: ELB-generated vs target-generated
   - per minute (UTC, e.g. `10:42`): total requests, 5xx count, 5xx rate %
   - target-generated 5xx per **target group name** (`tg-payments` from the ARN)
3. CLI: `python alb_logs.py access.log [--top 10]`, which prints the text report below. It also reads **gzip** files
   if the filename ends in `.gz` (real ALB logs are `.log.gz` in S3), using `gzip.open`.

## Suggested interface

```python
@dataclass
class AlbEntry:
    time: datetime  # timezone-aware, UTC
    client_ip: str
    elb_status: int
    target_status: int | None  # None when the field is "-"
    target_group: str | None  # "tg-payments", or None


def parse_line(line: str) -> AlbEntry | None: ...
def summarise(entries: Iterable[AlbEntry], top_n: int = 10) -> Summary: ...
def main(argv: list[str] | None = None) -> int: ...
```

## Example

Input (`sample.log`, 6 lines; the long lines wrap):

```
https 2026-11-30T10:42:01.123456Z app/prod-alb/abc123 10.0.1.5:51234 10.0.2.10:8080 0.001 0.045 0.000 200 200 312 1520 "GET https://api.example.com:443/pay HTTP/1.1" "curl/8.5.0" ECDHE-RSA-AES128-GCM-SHA256 TLSv1.2 arn:aws:elasticloadbalancing:eu-north-1:111122223333:targetgroup/tg-payments/aaa "Root=1-1"
https 2026-11-30T10:42:15.000000Z app/prod-alb/abc123 10.0.1.5:51240 - -1 -1 -1 503 - 290 334 "GET https://api.example.com:443/pay HTTP/1.1" "curl/8.5.0" ECDHE-RSA-AES128-GCM-SHA256 TLSv1.2 - "Root=1-2"
https 2026-11-30T10:42:30.500000Z app/prod-alb/abc123 10.0.1.7:40001 10.0.2.11:8080 0.001 0.120 0.000 500 500 300 210 "POST https://api.example.com:443/pay HTTP/1.1" "python-requests/2.32" ECDHE-RSA-AES128-GCM-SHA256 TLSv1.2 arn:aws:elasticloadbalancing:eu-north-1:111122223333:targetgroup/tg-payments/aaa "Root=1-3"
https 2026-11-30T10:43:05.000000Z app/prod-alb/abc123 10.0.1.5:51300 10.0.2.10:8080 0.001 -1 -1 504 - 300 0 "GET https://api.example.com:443/pay HTTP/1.1" "curl/8.5.0" ECDHE-RSA-AES128-GCM-SHA256 TLSv1.2 arn:aws:elasticloadbalancing:eu-north-1:111122223333:targetgroup/tg-payments/aaa "Root=1-4"
https 2026-11-30T10:43:40.000000Z app/prod-alb/abc123 10.0.1.9:33333 10.0.3.20:8080 0.001 0.030 0.000 200 200 280 900 "GET https://api.example.com:443/orders HTTP/1.1" "curl/8.5.0" ECDHE-RSA-AES128-GCM-SHA256 TLSv1.2 arn:aws:elasticloadbalancing:eu-north-1:111122223333:targetgroup/tg-orders/bbb "Root=1-5"
this is not an alb log line
```

Expected output:

```
lines: 5 parsed, 1 skipped

top clients:
  10.0.1.5  3
  10.0.1.7  1
  10.0.1.9  1

status codes:
  200  2
  500  1
  503  1
  504  1

5xx: 3 total, 2 ELB-generated, 1 target-generated

per minute (UTC):
  10:42  requests=3  5xx=2  rate=66.7%
  10:43  requests=2  5xx=1  rate=50.0%

target 5xx by target group:
  tg-payments  1
```

Note that the 504 counts as **ELB-generated** even though a target was chosen: the target timed out and never answered.

## Edge cases

- Lines with the wrong number of fields, an unparseable time, or a non-numeric status → skipped, not a crash
- An empty file → a report of zeros, and no division by zero in the rate
- An IPv6 client (`[2001:db8::1]:443`)? Decide whether to support it, and test that decision.
- Large files: iterate line by line and don't `read()` the whole file. Be ready to explain why.

## Test checklist

- [ ] `parse_line` on a 200, an ELB 503 (`-` target), a target 500, and a 504 with `-` target status
- [ ] `parse_line` returns `None` for garbage and for a truncated line
- [ ] Top-N ordering, including a tie
- [ ] The ELB vs target split on the example above
- [ ] Per-minute buckets cross a minute boundary correctly
- [ ] An empty input doesn't raise
- [ ] The CLI reads a `.gz` file (write one in `tmp_path` with `gzip.open(..., "wt")`)

## Concepts

- `shlex.split` (and why `str.split` breaks on the quoted fields)
- `collections.Counter.most_common`, `defaultdict`
- `datetime.fromisoformat` with a `Z` suffix (Python 3.11+), and truncating to the minute with `.replace(second=0, microsecond=0)`
- Generators for streaming a big file

## Interview follow-ups

- "The logs are 40 GB across 2,000 files in S3. What changes?" (stream from S3, parallelise per file, or use Athena)
- "How would you find the slowest target?" (fields 5–7: the processing times)

## Stretch

- `--format nginx` to parse the nginx combined log format as well: one interface, two parsers
- `--since/--until` filtering

## Done when

- [ ] `pytest practice/p1_alb_logs` passes and `make lint` is clean
- [ ] Ran it on a real (sanitised) ALB log from work
- [ ] You can explain every line

## Notes / what I learned
