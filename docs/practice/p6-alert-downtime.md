# P6: Alert windows → downtime per service

**Goal:** turn a pile of Alertmanager alerts into "payments was degraded for 35 minutes in that hour". This means
merging overlapping alerts so two alerts firing at the same time aren't counted twice. It's the raw material for SLO reports
and post-incident timelines.
**Do after:** LeetCode week 7 (intervals, especially 56 Merge Intervals) · **Time:** ~4 hrs
**Files:** `practice/p6_downtime/downtime.py`, `practice/p6_downtime/test_downtime.py`

## Input

A JSON list of alerts in the shape the Alertmanager API (`/api/v2/alerts`) returns, trimmed:

```json
{"labels": {"alertname": "HighErrorRate", "service": "payments"},
 "startsAt": "2026-11-30T10:00:00Z", "endsAt": "2026-11-30T10:20:00Z"}
```

`endsAt` of `"0001-01-01T00:00:00Z"` means **still firing**.

CLI: `downtime.py alerts.json --since 2026-11-30T10:00:00Z --until 2026-11-30T11:00:00Z`

## Requirements

1. Group alerts by `labels.service`. If the label is missing, use the service `"unknown"`.
2. **Clip** each window to the report window `[since, until)`. A still-firing alert ends at `until`. Windows entirely
   outside the report window are ignored.
3. **Merge** overlapping **or touching** windows per service (10:10–10:20 and 10:20–10:25 → one incident, 10:10–10:25).
4. Per service, report the total downtime, the number of incidents (merged windows), and availability =
   `1 - downtime / (until - since)`, as a percentage with 2 decimals.
5. Sort by downtime (high→low), then service name.
6. Skip an alert with `endsAt < startsAt`, with a warning logged. Don't crash.
7. All datetimes are **timezone-aware UTC**. Accept offsets like `+05:30` in the input and convert them.

## Suggested interface

```python
Interval = tuple[datetime, datetime]


def merge(intervals: list[Interval]) -> list[Interval]: ...
def clip(interval: Interval, since: datetime, until: datetime) -> Interval | None: ...
def downtime_by_service(
    alerts: list[dict], since: datetime, until: datetime
) -> dict[str, list[Interval]]: ...
def main(argv: list[str] | None = None) -> int: ...
```

Keep `merge` pure and generic. It's the LeetCode 56 part and should have its own tests.

## Example

`alerts.json`:

```json
[
  {"labels": {"alertname": "HighErrorRate",   "service": "payments"}, "startsAt": "2026-11-30T10:00:00Z", "endsAt": "2026-11-30T10:20:00Z"},
  {"labels": {"alertname": "HighLatency",     "service": "payments"}, "startsAt": "2026-11-30T10:15:00Z", "endsAt": "2026-11-30T10:30:00Z"},
  {"labels": {"alertname": "PodCrashLooping", "service": "payments"}, "startsAt": "2026-11-30T10:45:00Z", "endsAt": "2026-11-30T10:50:00Z"},
  {"labels": {"alertname": "HighErrorRate",   "service": "orders"},   "startsAt": "2026-11-30T09:50:00Z", "endsAt": "2026-11-30T10:05:00Z"},
  {"labels": {"alertname": "HighLatency",     "service": "orders"},   "startsAt": "2026-11-30T10:55:00Z", "endsAt": "0001-01-01T00:00:00Z"},
  {"labels": {"alertname": "HighLatency",     "service": "search"},   "startsAt": "2026-11-30T10:10:00Z", "endsAt": "2026-11-30T10:20:00Z"},
  {"labels": {"alertname": "HighErrorRate",   "service": "search"},   "startsAt": "2026-11-30T10:20:00Z", "endsAt": "2026-11-30T10:25:00Z"}
]
```

Expected output for `--since 2026-11-30T10:00:00Z --until 2026-11-30T11:00:00Z`:

```
SERVICE   DOWNTIME  INCIDENTS  AVAILABILITY
payments  35m       2          41.67%
search    15m       1          75.00%
orders    10m       2          83.33%
```

Working it out:
- **payments:** 10:00–10:20 and 10:15–10:30 merge into 10:00–10:30 (30m), plus 10:45–10:50 (5m) = 35m in 2 incidents
- **search:** 10:10–10:20 and 10:20–10:25 *touch*, so they merge into 15m in 1 incident
- **orders:** 09:50–10:05 is clipped to 10:00–10:05 (5m), and the still-firing alert from 10:55 is clipped to 11:00 (5m) = 10m in 2 incidents

## Test checklist

- [ ] `merge`: empty, single, overlapping, touching, nested (one inside another), unsorted input
- [ ] `clip`: inside, partly before, partly after, fully outside → `None`
- [ ] A still-firing alert ends at `until`
- [ ] The full example → exactly the table above
- [ ] A `+05:30` timestamp is converted correctly
- [ ] `endsAt < startsAt` is skipped and logged (`caplog`)
- [ ] A missing `service` label → `"unknown"`

## Concepts

- Sort by start, then merge (O(n log n)), and why sorting is needed
- `datetime.fromisoformat`, `timezone.utc`, `.astimezone()`, `timedelta` arithmetic
- Half-open intervals `[start, end)` and why they make "touching" well defined

## Interview follow-ups

- "Do all alerts mean downtime?" (severity: should only `critical` count? This is where SLOs beat alert-based uptime.)
- "How would you get these alerts for last month?" (Alertmanager doesn't keep history: use the `ALERTS` metric in
  Prometheus, or log webhook payloads)

## Stretch

- `--severity critical` to filter on `labels.severity`
- Print the merged incident timeline per service (`10:00–10:30`, `10:45–10:50`)

## Done when

- [ ] Tests pass, lint is clean
- [ ] You can explain why the total isn't simply the sum of the alert durations

## Notes / what I learned
