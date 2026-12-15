# System design notes

Concept notes for the [prerequisites](../README.md#prerequisites): one file per topic, in your own words,
with worked examples and drills. Designs go in [`../designs/`](../designs/); DDIA chapter notes go in
[`ddia/`](ddia/README.md), one file per chapter.

## Conventions

- **One topic per file**, named in kebab-case after the topic: `dns.md`, `caching.md`, `retries-backoff.md`.
- Add a row to the index below when you create a file, under the same section as in the prerequisites.
- Suggested shape: *what it is → why it matters → how it works → worked example → common mistakes → drills*.
- No dates here: schedule lives in the [timeline](../../timeline.md).

## Index

### Networking
| Note | Covers |
|---|---|
| [http-redirects.md](http-redirects.md) | 3xx codes, `Location`, 301 vs 302, caching, CDN effect, URL shortener decision |
| [dns.md](dns.md) | DNS resolution, TTLs, failover (stub) |
| [cdn.md](cdn.md) | Edge caching, cache keys, TTLs, caching redirects (stub) |
| [load-balancing.md](load-balancing.md) | L4 vs L7, health checks, connection draining (stub) |

### Data
| Note | Covers |
|---|---|
| [sql-vs-nosql.md](sql-vs-nosql.md) | When SQL, key-value or document stores fit (stub) |
| [indexes.md](indexes.md) | Why indexes speed reads and slow writes (stub) |
| [caching.md](caching.md) | Cache-aside, write-through, TTL, thundering herd (stub) |
| [key-generation.md](key-generation.md) | Base62, counter vs hash vs pre-generated keys, collisions (stub) |

### Distributed-systems basics
| Note | Covers |
|---|---|
| _none yet_ | |

### Back-of-the-envelope estimation
| Note | Covers |
|---|---|
| [estimation.md](estimation.md) | QPS, peak, units, storage, bandwidth, latency numbers, server count formula, drills |
