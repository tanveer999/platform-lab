# System design track

**Goal:** take a vague prompt ("design X for 10M users across two regions") and, in 45 minutes, produce a design with clear trade-offs that you can defend, as an SRE / Platform Engineer would: failure modes, capacity, observability, rollout and cost, not only boxes and arrows.
**Time:** ~2 hrs/week, alongside the phases. **Dates:** [timeline](../timeline.md)
**Output:** 12 one-page design docs in `designs/`, written by you, each critiqued and revised

Same rule as the rest of this repo: **you write the design first.** Claude critiques it as an interviewer and doesn't draft it for you.

---

## Why this matters

- Coding rounds get you through screening. **The design round decides your level** (senior vs staff).
- SRE / platform design rounds differ from the classic "design Twitter" round. Expect *"design a logging pipeline for 300 services"*, *"make this API survive a region failure"*, *"design the CI/CD platform for 100 teams"*, and follow-ups like *"what pages you at 3 am?"* and *"how do you roll this out?"*.
- You already do architecture at work (infra from scratch, multi-region DR, Karpenter/KEDA right-sizing). This track fills three gaps:
  - **breadth:** systems you haven't built
  - **explaining trade-offs out loud**
  - **starting from a blank page under time pressure**

---

## Prerequisites

Don't study this whole list up front. At ~2 hrs/week, months 1–3 give you about 24 hours, so spend them only on real gaps:

1. **Sort first (30 min).** Mark every item below as:
   - ✅ use it at work: just practise explaining it out loud for 5 min
   - 🟡 know it but can't explain it
   - 🔴 new to me
   Study only the 🟡 and 🔴 items.
2. **Don't study the same thing twice.** Most of the **Data** section is covered by DDIA during the reading schedule (chapters noted next to each item), so learn it there.
3. **Learn each topic just before the exercise that uses it.** The [timeline](../timeline.md) sets the order.

Tick an item only when you can explain it to someone else without notes.
Write up what you study as one file per topic in [`notes/`](notes/README.md).

### Networking
- [ ] 🟡 DNS resolution step by step: recursive vs authoritative, TTLs, why DNS failover is slow · [note](notes/dns.md)
- [ ] 🟡 TCP vs UDP, the 3-way handshake, what a TLS handshake adds and why connection reuse matters
- [ ] 🟡 HTTP/1.1 vs HTTP/2 vs gRPC, keep-alive, idempotent methods
- [ ] 🟡 L4 vs L7 load balancing (NLB vs ALB; HAProxy in TCP vs HTTP mode), health checks, connection draining · [note](notes/load-balancing.md)
- [ ] 🟡 CDN basics: caching at the edge, cache keys, TTLs · [note](notes/cdn.md)

### Data (mostly through DDIA)
- [ ] 🟡 SQL vs NoSQL: when each fits (Postgres vs MongoDB vs DynamoDB vs Redis) · _DDIA ch 2_ · [note](notes/sql-vs-nosql.md)
- [ ] 🟡 Indexes: why they make reads fast and writes slower · _DDIA ch 3_ · [note](notes/indexes.md)
- [ ] 🟡 Caching: cache-aside, write-through, TTL vs invalidation, thundering herd · _with DDIA ch 3_ · [note](notes/caching.md)
- [ ] 🟡 Replication: leader/follower, sync vs async, replication lag (what your RDS replicas and Mongo replica set actually do) · _DDIA ch 5_
- [ ] 🟡 Partitioning / sharding: by key, by hash, hot partitions · _DDIA ch 6_
- [ ] 🟡 Transactions and isolation levels, at the "what can go wrong" level · _DDIA ch 7_

### Distributed-systems basics
- [ ] 🟡 Timeouts, retries with backoff + jitter, circuit breakers, back-pressure
- [ ] 🟡 Queues vs streams (SQS vs Kafka/Kinesis), at-least-once delivery, **idempotency** · _used in design 2_
- [ ] 🟡 Consistent hashing, at the "why it exists" level
- [ ] 🟡 CAP in plain words, and why "pick 2" is misleading (PACELC) · _depth in DDIA ch 9_

### Back-of-the-envelope estimation
Notes, worked examples and drills: [notes/estimation.md](notes/estimation.md)

- [x] 1 day ≈ 86,400 s ≈ 10⁵ s, so **1M requests/day ≈ 12 req/s on average**. Peak is usually 2–10× the average.
- [x] Rough latency orders:
  - memory access ~100 ns
  - SSD random read ~0.1 ms
  - round trip within an AZ/region < 1–2 ms
  - cross-continent round trip ~100–150 ms
- [x] Storage maths: writes/day × bytes per write × retention days (storage comes from writes, not every request). Then add replication (×3) and indexes.
- [x] You can estimate QPS, storage and bandwidth for any prompt in under 5 minutes

**Resources:** "High Performance Browser Networking" (free online, chapters on TCP, TLS and HTTP); the AWS Builders' Library articles on *timeouts, retries and backoff with jitter* and *avoiding insurmountable queue backlogs*.

---

## Prerequisites per design

What to know before each design's draft lives next to the designs: [designs/README.md](designs/README.md#prerequisites-per-design).

---

## The 45-minute framework (use it in every exercise)

| Min | Step | What "good" looks like |
|---|---|---|
| 0–5 | **Requirements** | Functional (what it does) + non-functional (scale, latency, availability target, RTO/RPO, compliance, budget). Write down your assumptions. |
| 5–10 | **Estimates** | QPS (average and peak), storage, bandwidth. Numbers drive the design. |
| 10–20 | **High-level design** | APIs, main components, data flow. Start simple and get something working end to end. |
| 20–35 | **Deep dive** | 1–2 hardest parts: data model, scaling the bottleneck, consistency choice. Name trade-offs ("X over Y because…, cost: …"). |
| 35–42 | **SRE lens** (your advantage) | Failure modes and blast radius, SLOs + what alerts, capacity/autoscaling, deploy and rollback, cost. |
| 42–45 | **Wrap up** | What you'd do next with more time, and what breaks first at 10× scale. |

**Habits that score well:** draw the failure path as well as the happy path; say numbers out loud; ask "what's the availability target?" before choosing multi-region; prefer boring, managed technology unless the requirements force otherwise.

---

## Monthly exercises

One design a month (dates in the [timeline](../timeline.md)): write it in `designs/NN-<name>.md` using [`design-doc-template.md`](design-doc-template.md), timeboxed to **45 minutes for the first draft**. Then get a critique, revise, and log it below.
The topics follow the learning plan's system-design track and the phase you're in that month.

| # | Exercise | Prompt (constraints to design for) | Topic focus | Ties to |
|---|---|---|---|---|
| 1 | **URL shortener** (warm-up classic) | 100M new URLs/month, 10:1 read:write, p99 redirect < 50 ms, links never expire | Data stores, key generation, caching | DDIA ch 1–2 |
| 2 | **Job queue / notification service** | 50M notifications/day across email/SMS/push, retries, no duplicates sent, per-user rate limits | Queues, at-least-once delivery, idempotency, DLQs | SQS/SNS at work |
| 3 | **Distributed rate limiter** | API gateway for 200 services, 1M req/s peak, limits per API key, limiter latency < 2 ms, fails open or closed (choose and justify) | Algorithms (token bucket vs sliding window), Redis, consistency | Practice P2 |
| 4 | **Global traffic for an API** | Users in India + EU; route to the nearest healthy region; regional failure detected and shifted in < 2 min | DNS vs anycast (Global Accelerator), health checks, TTLs | Your Global Accelerator work |
| 5 | **Network for 20 AWS accounts** (+ Azure equivalent) | Hub-spoke, shared egress, on-prem VPN, no overlapping CIDRs, inspection of east-west traffic | VPC/TGW design, IP planning, VNet hub-spoke | Phase 3 (Azure) |
| 6 | **Multi-account landing zone** | 4 products × 3 environments, central logging and security, guardrails that devs can't bypass, AWS and Azure versions | Organizations/SCPs, Control Tower, Azure Management Groups/Policy | Phase 3 |
| 7 | **Central logging pipeline** | 300 services on EKS, 5 TB/day, 30 days searchable, 1 year archived, no log loss during OpenSearch/Loki outages | Fluent Bit → buffer (Kafka/Kinesis) → store; back-pressure; cost tiers | Your Fluent Bit work, Phase 4 |
| 8 | **Multi-region payments API** | RTO 15 min, RPO ≈ 1 min, EU data residency, DORA-compliant resilience testing | Active-passive vs active-active, data replication, failover runbook | **Your DR project**: strongest interview story |
| 9 | **Metrics, SLOs and alerting platform** | 50 clusters, 20M active series, 13 months retention, SLO burn-rate alerts | Prometheus at scale (Thanos/Mimir), cardinality, SLO maths | Phase 4 |
| 10 | **CI/CD + internal developer platform** | 100 microservices, 40 teams, new service to production in < 1 day, safe rollouts | Golden paths, GitOps (Argo CD), progressive delivery, Backstage | Phases 2 and 5 |
| 11 | **LLM inference platform** | 3 open models, 200 req/s peak, p95 time-to-first-token < 1 s, GPU cost tracked per team | GPU capacity, batching (vLLM), KEDA autoscaling, cost per request | Phase 5 |
| 12 | **Mock interviews** | 4 timed mocks: 2 classic (distributed key-value store / cache, chat or news feed) + 2 SRE (re-do any of designs 7–11 cold) | Speed, structure, communication | Interviews |

**Classic problems worth reading about (not writing up):** unique ID generator, key-value store, chat system, news feed, web crawler. Read them in *System Design Interview* (Alex Xu) or on ByteByteGo, so a classic prompt in an interview isn't a surprise.

---

## Reading schedule

Order and dates are in the [timeline](../timeline.md).

| Read | Why |
|---|---|
| ***Designing Data-Intensive Applications*** (Kleppmann), 1st-edition chapter numbers. **Read properly (core for SRE interviews):** 1 Reliability/scalability, 3 Storage, 5 Replication, 6 Partitioning, 7 Transactions, 8 Trouble with distributed systems, 9 Consistency and consensus. **Skim (~1 hr each):** 2 Data models, 4 Encoding, 10–11 Batch and stream, 12 Future. | The theory behind every design choice |
| **Google SRE Book** (free, sre.google): Embracing Risk, SLOs, Monitoring Distributed Systems, Managing Incidents, Postmortem Culture, Handling Overload, Addressing Cascading Failures. **SRE Workbook**: Implementing SLOs, Alerting on SLOs. | The SRE lens: what interviewers probe in the last 10 minutes |
| **AWS Builders' Library** articles (one per month) + the **AWS Well-Architected Framework** pillars | Real-world patterns; Well-Architected gives a checklist for wrap-ups |
| ***System Design Interview*** (Alex Xu) vol. 1 and/or ByteByteGo | Interview format and classic problems |

Write DDIA notes per chapter in [`notes/ddia/`](notes/ddia/README.md) (one file per chapter, in your own words). Notes on other reading go in [`notes/`](notes/README.md).

---

## How to use Claude (critic, not author)

After your 45-minute draft:
- ✅ *"Critique `designs/03-rate-limiter.md` as a staff-level SRE interviewer. List the 5 weakest points, most serious first. Don't rewrite it."*
- ✅ *"Interview me on this design: ask one follow-up question at a time, e.g. what happens when Redis is down."*
- ✅ *"I chose a token bucket over a sliding-window log. Argue for the other side."*
- ❌ *"Design a rate limiter for me."*

Then **revise the doc yourself** and add a "Revision notes" section listing what changed and why.

---

## At work (counts as practice)

- [ ] Write an ADR for every real decision (template in `~/skill-development/adr/0000-template.md`)
- [ ] Draw one product's infrastructure end to end and **mark every single point of failure**
- [ ] Write the DR project design doc, run the game day, and publish the postmortem with RTO/RPO measured

---

## Tracker

| # | Exercise | Draft (≤ 45 min) | Critiqued | Revised | Time taken | Weakest area found |
|---|---|---|---|---|---|---|
| 1 | URL shortener | ☐ | ☐ | ☐ | | |
| 2 | Job queue / notifications | ☐ | ☐ | ☐ | | |
| 3 | Distributed rate limiter | ☐ | ☐ | ☐ | | |
| 4 | Global traffic for an API | ☐ | ☐ | ☐ | | |
| 5 | Network for 20 accounts | ☐ | ☐ | ☐ | | |
| 6 | Multi-account landing zone | ☐ | ☐ | ☐ | | |
| 7 | Central logging pipeline | ☐ | ☐ | ☐ | | |
| 8 | Multi-region payments API | ☐ | ☐ | ☐ | | |
| 9 | Metrics / SLO platform | ☐ | ☐ | ☐ | | |
| 10 | CI/CD + developer platform | ☐ | ☐ | ☐ | | |
| 11 | LLM inference platform | ☐ | ☐ | ☐ | | |
| 12 | Mock 1 ☐ · Mock 2 ☐ · Mock 3 ☐ · Mock 4 ☐ | | | | | |

**Prerequisites done:** ☐ Networking · ☐ Data · ☐ Distributed basics · ✅ Estimation

## Milestones

Checkpoints with dates are in the [timeline](../timeline.md).
