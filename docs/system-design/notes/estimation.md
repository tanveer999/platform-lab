# Back-of-the-envelope estimation: the basics

Rough maths, done in your head or on paper, that answers **"how big is this system?"** before you design it.
Checklist and where it fits: [README → Back-of-the-envelope estimation](../README.md#back-of-the-envelope-estimation).

---

## Why it matters

The numbers decide the design:
- 50 req/s fits on one small server. 500,000 req/s needs sharding, caching and many nodes.
- 10 GB fits in RAM on one Redis node. 50 TB needs a distributed store.

The goal is the **order of magnitude** (10 vs 1,000 vs 1,000,000), not precision.
Being off by 2× is fine. Being off by 100× gives you the wrong design.

---

## 1. Per day → per second (QPS)

**1 day = 24 × 60 × 60 = 86,400 s ≈ 10⁵ s.** Rounding up to 10⁵ makes the answer about 15% low on QPS, which is close enough.

> **QPS ≈ requests per day ÷ 100,000**

- Handy fact: **1M/day ≈ 10 req/s** (12 with 86,400). So 50M/day ≈ 500 req/s.
- Example: 30M requests/day → 30,000,000 ÷ 100,000 = **300 req/s average**.
- Other periods: **1 month ≈ 2.5 × 10⁶ s**, **1 year ≈ 3 × 10⁷ s**.
- From users: **QPS ≈ daily active users × actions per user ÷ 10⁵**.

### Average vs peak
Systems must survive the **peak**, not the average.

> **Peak QPS ≈ average × 2 to 10**

- 2–3× for steady internal / B2B traffic; 5–10× for spiky consumer traffic.
- Say the choice out loud: *"peak is 3× average, so 900 req/s."*

### Read:write ratio
Split QPS by the ratio the prompt gives (e.g. 10:1). Reads can be cached and replicated; writes are harder to scale, so size them separately.

---

## 2. Units and powers of ten

| Name | Bytes | Power |
|---|---|---|
| KB | thousand | 10³ |
| MB | million | 10⁶ |
| GB | billion | 10⁹ |
| TB | trillion | 10¹² |
| PB | quadrillion | 10¹⁵ |

- Powers of two: 2¹⁰ ≈ thousand, 2²⁰ ≈ million, 2³⁰ ≈ billion, 2⁴⁰ ≈ trillion. **Treat 1,024 as 1,000.**
- **Trick:** multiply the leading numbers, add the exponents.
  20 million × 5 KB = (2 × 10⁷) × (5 × 10³) = 10 × 10¹⁰ = 10¹¹ B = **100 GB**

### Sizes worth remembering

| Thing | Rough size |
|---|---|
| ASCII character | 1 B |
| UUID | 16 B (36 as text) |
| Timestamp / int64 | 8 B |
| Small JSON record or DB row | 0.5–1 KB |
| Photo | 200 KB – 2 MB |
| 1 min of compressed video | 10–50 MB |

---

## 3. Storage

> **Storage = items per day × size per item × days kept × overheads**

**Storage comes from writes, not responses.** Reads only send existing data out (that's bandwidth).
Only writes add data to disk:

> **Writes/day = requests/day × write share**, e.g. 9:1 read:write → writes are 1/10 of requests

Then **size per write** is its own assumption (what one write saves, e.g. a ~1 KB row). The response
size doesn't tell you this.

Overheads that are easy to forget:
- **Replication ×3**: most databases keep three copies (e.g. a 3-member replica set).
- **Indexes and metadata**: +20–50%.
- **Headroom**: don't plan to run disks at 100%.

**Example:** chat app, 100M messages/day, ~200 B each, kept 5 years.
- Per day: 10⁸ × 200 B = 2 × 10¹⁰ B = **20 GB/day**
- Per year: 20 GB × ~400 ≈ **8 TB/year**
- 5 years ≈ 40 TB; + indexes (~30–50%) ≈ **50–60 TB per copy**
- × 3 replication ≈ **150–180 TB total** across the cluster (this is what you pay for)

> Whether one copy fits on one node, and what to do if it doesn't (tiering, partitioning), is covered
> later: DDIA ch 1, 3, 5 and 6 (see [timeline](../../timeline.md)).

---

## 4. Bandwidth

How many bytes per second cross the network. Storage is data at rest; bandwidth is data moving.

> **Bandwidth = QPS × bytes per request (or response)**

**Example:** 300 req/s × 50 KB response = 15 MB/s → × 8 = **120 Mbps**. One NIC handles that easily.

### Egress vs ingress

| Direction | What travels | Size to use |
|---|---|---|
| **Egress** (out, to users) | responses | response size |
| **Ingress** (in, from users) | requests: headers, plus the body for writes | request size |

- Most apps serve far more than they receive, so **egress usually dominates**. Exception: upload-heavy
  services (media, files), where ingress is the big number.
- **Storage comes from writes; bandwidth comes from every request and response.**

### Average vs peak

| Use | Number | Why |
|---|---|---|
| **Sizing** links, LBs, NICs | **peak** | the network must not saturate at the busiest moment |
| **Cost** (billed per GB) | **average** → total per day/month | you pay for total volume, not the busiest second |

### Bytes vs bits

- Storage uses **bytes (B)**; network links are rated in **bits (b)**. **× 8** to go from bytes to bits.
- Write units carefully: **MB/s** (megabytes) vs **Mbps** (megabits). Mixing them up is an 8× error.
- **1 Gbps ≈ 125 MB/s.**

### Per second ↔ per day ↔ per month

The same 10⁵ trick as QPS, in both directions:

- **Per second → per day** (for cost): 4 MB/s × 10⁵ s = 4 × 10¹¹ B = **400 GB/day** → × 30 ≈ **12 TB/month**.
- **Per day → per second** (prompt gives a daily volume): 1 TB/day ÷ 10⁵ s = 10¹² ÷ 10⁵ = 10⁷ B/s = **10 MB/s**.
- Rule of thumb: **1 MB/s sustained ≈ 100 GB/day ≈ 3 TB/month.**

### Draw a conclusion

- **Does it fit?** Compare peak with the link: 96 Mbps is ~1% of a 10 Gbps link, so not a concern.
  Bandwidth drives the design only at video, file or log scale (hundreds of MB/s and up).
- **What does it cost?** Internet egress and cross-AZ traffic are billed per GB; a large monthly egress
  number is a reason to mention a CDN. Cost in depth is covered later, in the designs (see timeline).

Example answer: *"Egress: 2,000 × 2 KB = 4 MB/s average, × 3 → 12 MB/s peak ≈ 96 Mbps. Ingress is under a
third of that. ~400 GB/day, ~12 TB/month of egress: tiny for the network, but worth a CDN for the cost."*

---

## 5. Latency numbers

| Operation | Rough time | Note |
|---|---|---|
| Read from RAM | ~100 ns | |
| SSD random read | ~100 µs (0.1 ms) | ~1,000× slower than RAM |
| Round trip within an AZ / region | ~0.5–2 ms | |
| Read 1 MB sequentially from SSD | ~1 ms | |
| HDD seek | ~10 ms | |
| Round trip across continents (e.g. India ↔ EU) | ~100–150 ms | speed-of-light limit |

What it tells you:
- **RAM > disk > network.** That's why caches (Redis/ElastiCache) exist.
- **Cross-region calls are expensive.** Five sequential India → EU calls ≈ 0.5 s of pure network, so keep a request inside one region.

---

## 6. Servers

> **Servers ≈ peak QPS ÷ QPS one server can handle**, rounded up.

> Sizing in more depth (measuring per-server capacity, headroom, surviving failures) is covered later: DDIA ch 1
> and the design exercises from design 1 onward (see [timeline](../../timeline.md)).

---

## How to present an estimate

1. **State assumptions out loud**: "10M daily users, 20 requests each."
2. **Round aggressively**: 86,400 → 10⁵, 365 → 400.
3. **Show each step**: per day → per second → peak.
4. **Draw a conclusion**: "~2k req/s peak, so a few app servers behind an ALB; the database is the bottleneck."
   An estimate that doesn't change a design decision was wasted time.

## Common mistakes

- Sizing for average instead of peak
- Forgetting replication ×3 in storage
- Counting every request (or every response) as stored data, instead of only the writes
- Skipping the per-day line: per year is much easier to get wrong without it
- Mixing up bits and bytes (MB/s vs Mbps)
- Sizing bandwidth from average, or costing it from peak (size from peak, cost from average)
- False precision (347.2 req/s adds nothing)
- Not stating assumptions
- Giving only the average for a rate (ingest, QPS) when the system must be sized for the peak
- Not saying whether a storage figure is one copy or the total, or before or after compression
- Using a peak multiple (2–10×) for batched or scheduled traffic (campaigns, cron jobs, daily digests)
- Jumping straight to storage and skipping the per-second rate and bandwidth
- Not saying whether a byte rate is compressed on disk or uncompressed over the network

---

## Practice drills

5-minute timer, paper only. For each: average QPS, peak QPS, storage per year (with replication), bandwidth. Write the assumptions down.

1. 10M daily active users, 20 API calls each per day, 2 KB response
2. 5 TB/day of logs, 30 days hot, 1 year archived: hot storage, and ingest in MB/s
3. 50M notifications/day: average and peak sends/s
4. 20M active Prometheus series, scraped every 15 s, ~1.5 bytes per sample after compression, kept 13 months

### Drill 1 worked answer

Assumptions: peak 3× average (consumer app, one main time zone), 9:1 read:write, 1 KB per write,
+50% for indexes, 3 copies.

| | Working | Answer |
|---|---|---|
| Requests/day | 10⁷ users × 20 | 2 × 10⁸ |
| Average QPS | 2 × 10⁸ ÷ 10⁵ | 2,000 req/s |
| Peak QPS | 2,000 × 3 | 6,000 req/s |
| Writes/day | 2 × 10⁸ × 1/10 | 2 × 10⁷ |
| Storage per day | 2 × 10⁷ × 10³ B = 2 × 10¹⁰ B | 20 GB |
| Storage per year | 20 GB × 400 | 8 TB |
| Per copy | 8 TB × 1.5 | 12 TB |
| Total | 12 TB × 3 | 36 TB |
| Egress, average | 2,000 req/s × 2 KB = 4 MB/s → × 8 | 32 Mbps |
| Egress, peak | 6,000 req/s × 2 KB = 12 MB/s → × 8 | 96 Mbps |

First attempt stored every request at the 2 KB response size: 720 TB, **20× too high**
(10× from storing reads, 2× from using the response size). Storage comes from writes; bandwidth comes
from responses.

### Drill 2 worked answer

Assumptions: 5 TB/day is what lands on disk (after compression), 1 replica in the hot store, +20% headroom
for spikes, peak ingest 3× average, archive in S3 (durability included, no extra copies), the 1 year
includes the 30 hot days.

| | Working | Answer |
|---|---|---|
| Hot, per copy | 5 TB × 30 = 150 TB → × 1.2 | 180 TB |
| Hot, total | 180 TB × 2 | 360 TB |
| Ingest, average | 5 × 10¹² B ÷ 10⁵ s = 5 × 10⁷ B/s → × 8 | 50 MB/s (400 Mbps) |
| Ingest, peak | 50 MB/s × 3 | 150 MB/s |
| Archive | 5 TB × 400 | ~2 PB/year |

First attempt got the numbers right but left out: replicas in the hot store, compression, the steps for
ingest, peak ingest, and the archive. Archive is ~13× the hot tier, which is why it goes to cheaper
storage. How to tier and buffer it is design 7 (see timeline).

### Drill 3 worked answer

Assumptions: organic notifications (order updates, replies) peak at 3× average; campaigns are batched,
e.g. 10M of the 50M sent within 10 minutes.

| | Working | Answer |
|---|---|---|
| Average | 5 × 10⁷ ÷ 10⁵ | 500/s |
| Organic peak | 500 × 3 | ~1,500/s |
| Campaign burst | 10⁷ ÷ 600 s | ~17k/s (~33× average) |

First attempt stopped at 3× (1,500/s), more than 10× too low for campaign traffic. A peak factor only
fits traffic that follows a daily curve; for scheduled or batched traffic, work the peak out from the
burst: **items in the burst ÷ seconds in the burst**. Handling the burst is design 2 (see timeline).

### Drill 4 worked answer

Assumptions: fixed 15 s scrape interval, 1.5 B per sample after compression, 13 months ≈ 400 days,
×2 for backup snapshots (or an HA pair scraping the same targets).

| | Working | Answer |
|---|---|---|
| Samples/s | 2 × 10⁷ series ÷ 15 s | ~1.3M/s, flat |
| Write rate (to disk) | 1.3 × 10⁶ × 1.5 B | ~2 MB/s |
| Samples/day | 2 × 10⁷ × 4/min × 60 × 24 ≈ 2 × 10⁷ × 6,000 | ~1.2 × 10¹¹ |
| Storage per day | 1.2 × 10¹¹ × 1.5 B | ~180 GB |
| 13 months, per copy | 180 GB × 400 | ~72 TB |
| Total | 72 TB × 2 | ~144 TB |

Cross-check: 180 GB/day ÷ 10⁵ s ≈ 1.8 MB/s, matching the write rate. No peak: scrapes run on a fixed
interval, so the rate is flat; in metrics systems "peak" means a jump in series count (design 9, see
timeline). First attempt skipped samples/s and bytes/s, and didn't say the 2 MB/s is compressed, to disk.

Then sanity-check one real system: estimate a metric you can look up (ALB request count, log ingest, series count) and compare. Within 2–3× is good.

---

## Keep in mind (lessons from my drills)

1. **Write assumptions first**, in one line: peak factor, read:write ratio, size per write, retention.
2. **Explain the peak factor.** "3× because users are mostly in one time zone", not just "3×".
3. **Storage comes from writes only.** Reads don't add data. I stored every request and got 10× too much.
4. **Size per write is its own guess.** Don't reuse the response size: a 2 KB response isn't a 2 KB row.
5. **Never skip the per-day line.** Going straight to per year, I got 2 TB instead of 8 TB.
6. **One line per step**, with exponents: per day → per year → per copy → total. Bare answers can't be checked.
7. **Say "per copy", not "per node".** Each replica holds the full data.
8. **Label bandwidth**: average or peak, and Mbps (bits) vs MB/s (bytes). 96 Mbps alone is ambiguous.
9. **Pick round ratios.** 9:1 makes writes exactly 1/10, which keeps the maths easy.
10. **Sanity-check the result.** If it looks huge, ask which assumption is inflating it.
11. **Rates have an average and a peak.** Give both for ingest and QPS: incidents spike logs exactly when they matter.
12. **Say what a storage number means**: one copy or total, before or after compression.
13. **Answer every part of the prompt.** I skipped the archive until asked.
14. **Ask how the traffic arrives.** Spread over the day → peak multiple. Batched → items in the burst ÷ seconds
    in the burst. My 3× guess for notifications was over 10× too low for a campaign.
15. **Fixed-rate traffic has no peak.** Scrapes, heartbeats and cron ticks are flat; what grows is the count
    of things (series, hosts), so estimate that instead.
16. **Cross-check with a second route.** Per-second × 10⁵ should match per-day; if not, one line is wrong.
17. **Say where a byte rate is measured**: to disk (compressed) or over the network (raw).
