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

> **Bandwidth = QPS × bytes per request (or response)**

Do ingress and egress separately; reads usually dominate egress.

**Example:** 300 req/s × 50 KB response = 15 MB/s → × 8 = **120 Mbps**. One NIC handles that easily.

- **Bytes vs bits:** storage is in bytes (B), network links are rated in bits (b). Multiply by 8.
- Bandwidth drives **cost**: internet egress and cross-AZ traffic are billed. Worth mentioning.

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
- Mixing up bits and bytes
- False precision (347.2 req/s adds nothing)
- Not stating assumptions

---

## Practice drills

5-minute timer, paper only. For each: average QPS, peak QPS, storage per year (with replication), bandwidth. Write the assumptions down.

1. 10M daily active users, 20 API calls each per day, 2 KB response
2. 5 TB/day of logs, 30 days hot, 1 year archived: hot storage, and ingest in MB/s
3. 50M notifications/day: average and peak sends/s
4. 20M active Prometheus series, scraped every 15 s, ~1.5 bytes per sample after compression, kept 13 months

Then sanity-check one real system: estimate a metric you can look up (ALB request count, log ingest, series count) and compare. Within 2–3× is good.
