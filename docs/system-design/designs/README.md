# Designs

Your design docs, one file per exercise: `NN-<name>.md`, for example `01-url-shortener.md`.

- Start each one by copying [`../design-doc-template.md`](../design-doc-template.md).
- Prompts and constraints: [monthly exercises](../README.md#monthly-exercises). Dates: [timeline](../../timeline.md).
- **You write the first draft** (45 minutes, timeboxed). Then get a critique, revise it yourself, add
  "Revision notes", and tick the [tracker](../README.md#tracker).

## Prerequisites per design

What to know **before** each design's 45-minute draft. Most items point back to the [prerequisites list](../README.md#prerequisites); items marked
**new** are specific to that design. Study only your 🟡/🔴 items, in the week before the design.
**You're ready when** you can answer the questions without notes. The design itself is where you apply them,
so don't look up how others solved it.

A design's list is filled in before that design comes up in the [timeline](../../timeline.md).

### Design 1: URL shortener

**Background: what you're designing.** A service that maps a short key to a long URL. Write path: give it a
long URL, get back `sho.rt/aZ3k9`. Read path: open the short link and get an HTTP 3xx redirect with a
`Location` header; the client makes the second request, so the shortener never proxies the content.

- **Why people use one:** short links fit SMS, print and QR codes; every click passes through the service, so
  it can count clicks (analytics); the target can be edited or disabled after the link is shared; custom
  domains give branding and hide messy tracking query strings.
- **Where it's used:** marketing email/SMS/social, print and QR codes, internal "go links" (`go/wiki`),
  link-in-bio pages, notifications that need compact links.
- **When it fits:** you want control or measurement over a link after handing it out. It's a poor fit when the
  link must work with no dependency on your service: if the shortener goes away, every link it issued breaks.
- **Why it's a classic question:** it is read-heavy (10:1), latency-sensitive (p99 < 50 ms) and permanent
  (links never expire, so storage only grows). Those pull against each other.
- **Pin down first:** functional (create, redirect, custom alias, expiry, stats, delete), non-functional
  (availability, latency, durability, scale) and what's out of scope (accounts, full analytics dashboard).
- **Risks to keep in mind:** abuse (phishing/malware hidden behind short links, so takedown matters), hot keys
  (one viral link), and dependency risk.
- **Questions for the design itself:** how long must the key be? Can two long URLs share a key, or one long URL
  have several? Can links be guessed or enumerated? How do two servers avoid issuing the same key?

| Concept | Why this design needs it | You're ready when you can answer | Where |
|---|---|---|---|
| Estimation | 100M writes/month, 10:1 read:write: everything else is sized from this | Average and peak QPS for reads and writes? Storage after 5 years if links never expire? | ✅ [notes/estimation.md](../notes/estimation.md) |
| HTTP redirects (**new**) | The redirect *is* the product, and the status code changes caching and analytics | What's the difference between 301 and 302 for browsers and caches? Which would you pick, and what do you lose? | [notes/http-redirects.md](../notes/http-redirects.md); MDN "Redirections in HTTP" |
| DNS + TTLs | Every short link starts with a DNS lookup of the short domain | What happens between typing the short URL and the first byte of the redirect? | [notes/dns.md](../notes/dns.md) |
| ID / short-key generation (**new**) | The core deep dive: keys must be unique, short and not trivially guessable | How many keys do 7 characters of base62 give? Counter vs hash vs pre-generated keys: what does each cost? What is a collision, and how would you detect one? | [notes/key-generation.md](../notes/key-generation.md); base62 encoding; "unique ID generator" in the classic problems in the [track README](../README.md#monthly-exercises) |
| SQL vs NoSQL (key-value) | The access pattern is almost only "get the long URL by key" | Why does a key-value lookup fit here? What would make you pick Postgres instead? | [notes/sql-vs-nosql.md](../notes/sql-vs-nosql.md) · _DDIA ch 2_ |
| Indexes | Lookup by short key must be fast, and so must "does this long URL already exist?" | Which columns need an index, and what does each index cost on writes? | [notes/indexes.md](../notes/indexes.md) · _DDIA ch 3_ |
| Caching | 10:1 reads and p99 < 50 ms means most redirects should never reach the database | Cache-aside vs write-through for this case? What TTL, and what happens on a cache miss storm for a viral link? | [notes/caching.md](../notes/caching.md) |
| CDN / edge | A redirect can be served close to the user | Can a CDN cache a redirect? What stops working (analytics, deleting a link) if it does? | [notes/cdn.md](../notes/cdn.md) |
| Load balancing | Stateless redirect servers behind a balancer | L4 or L7 here, and why? What does the health check test? | [notes/load-balancing.md](../notes/load-balancing.md) |

**Not needed yet:** replication and sharding depth (_DDIA ch 5–6_), consistent hashing. Mention them in the
"what breaks at 10×" wrap-up only; they're studied properly later (see timeline).

### Design 2: Job queue / notification service

Prompt: 50M notifications/day across email/SMS/push, retries, no duplicates sent, per-user rate limits.

| Concept | Why this design needs it | You're ready when you can answer | Where |
|---|---|---|---|
| Estimation | 50M/day sounds big; the peak (a marketing blast) is what you size for | Average and peak notifications/s? Queue depth if one provider is down for 30 min? | ✅ [notes/estimation.md](../notes/estimation.md) |
| Queues vs streams | The backbone: decouple "something happened" from "send it" | SQS vs Kafka/Kinesis: what does each give you (ordering, replay, consumers)? Which fits here, and why? | Distributed basics: queues vs streams |
| Fan-out (**new**) | One event can become email + SMS + push | How does SNS → SQS fan-out work? Why one queue per channel instead of one shared queue? | Your SNS/SQS work |
| At-least-once delivery | Queues redeliver, so "no duplicates sent" is a real problem | Why can a message be delivered twice even when nothing fails? What is the visibility timeout for? | Distributed basics: queues vs streams |
| Idempotency | The usual answer to "no duplicates sent" | What is an idempotency key? Where would you store "already sent", and for how long? What still goes wrong if the provider times out after sending? | Distributed basics: idempotency |
| Retries, backoff + jitter | Email/SMS/push providers fail and throttle | Why add jitter? Which failures should you never retry? | Distributed basics: timeouts and retries; Builders' Library: *Timeouts, retries and backoff with jitter* |
| Dead-letter queues (**new**) | Some messages will never succeed | When does a message go to the DLQ? Who looks at it, and how do you redrive it? | SQS docs: dead-letter queues |
| Queue backlogs | A slow provider must not delay everyone else's notifications | What happens to latency when the queue builds up? How do you stop one slow channel or one noisy tenant from blocking the rest? | Builders' Library: *Avoiding insurmountable queue backlogs* |
| Rate limiting, basic (**new**) | "Per-user rate limits": don't send one user 50 SMS in a minute | What does "N per user per hour" need to store? What do you do with a message over the limit: drop, delay or merge? | Algorithm depth is in design 3 below |
| Back-pressure | Providers have their own send limits | How do consumers slow down when a provider returns 429? What metric would you autoscale consumers on? (KEDA on queue depth) | Distributed basics: back-pressure; your KEDA work |

**Not needed yet:** exactly-once in Kafka, stream processing, ordering guarantees in depth (_DDIA ch 11, skim
later_). Say "at-least-once + idempotent consumer" and move on.

### Design 3: Distributed rate limiter

Prompt: API gateway for 200 services, 1M req/s peak, limits per API key, limiter latency < 2 ms, fails open or
closed (choose and justify). Builds on design 2's basic rate limiting; study only what's new here.

| Concept | Why this design needs it | You're ready when you can answer | Where |
|---|---|---|---|
| Rate-limiting algorithms (**new**) | The core deep dive | Fixed window, sliding window log, sliding window counter, token bucket: what does each store, how does it handle bursts, and where is it wrong at window edges? | *System Design Interview* (Xu) vol. 1, rate limiter chapter (read the algorithms section only) |
| Redis as a shared counter (**new**) | 200 services, many gateway nodes: counters must be shared | Why is "GET then SET" a race? How do `INCR` + `EXPIRE` or a Lua script fix it? Why is Redis's single-threaded command execution useful here? | Redis docs: `INCR` (the rate-limiter pattern), `EVAL` |
| Latency budget | < 2 ms means at most one fast network hop per request | Same-AZ round trip vs Redis call vs local memory: which fit in 2 ms? When would you count locally and sync to Redis in batches, and what accuracy do you lose? | Estimation: latency orders |
| Fail open vs fail closed (**new**) | The prompt makes you choose | If Redis is down, what does each choice risk? Which would you pick for a public API vs a login endpoint? | Your own reasoning; write the trade-off |
| Where to enforce | Gateway, sidecar or inside each service | What are the pros and cons of each? Where does an API key get identified? | Networking: L4 vs L7 (an L7 decision) |
| HTTP 429 + headers (**new**) | Clients need to know when to retry | What do `429`, `Retry-After` and the `RateLimit-*` headers tell a client? How does this tie back to backoff in design 2? | MDN: 429, `Retry-After` |
| Sharding the counters | 1M req/s may be too much for one Redis node | What is the key, and how do you spread keys over nodes? What is a hot key here? | Distributed basics: consistent hashing ("why it exists" level) |
| Replication lag | A Redis replica can lose recent counts on failover | What happens to limits during a failover? Is slightly wrong acceptable for a rate limiter? | Data: replication (concept only; depth in DDIA ch 5) |

**Not needed yet:** global (multi-region) rate limiting and CRDT counters. Mention them as "what breaks at 10×".
