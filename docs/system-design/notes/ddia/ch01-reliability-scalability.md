# DDIA ch 1: Reliable, Scalable, and Maintainable Applications

## Key ideas (3–5 bullets, my own words)
-

## Terms I can now define
- **Reliability**: The system should work with expected performance even when there are faults (software, hardware or human).

- **Scalability**: As the system grows (in data volume, traffic volume, complexity), there should be reasonable ways of dealing with that growth

- **Maintainability**: Over time, many different people will work on the system (engineering and operations, both maintaining current behavior and adapting the system to new use cases), and they should all be able to work on it productively.  

- **Faults**: Things that can go wrong. A fault is usually defined as one component of the system deviating from its spec

- **Failure**:  is when the system as a whole stops providing the required service to the user

- **Fault tolerant or resilient**: Systems that anticipate the faults and can cope with them

- **Response time**: What the client sees, from sending the request to getting the full response.
  Includes network time both ways, queueing delay and service time.

- **Latency**: The time a request spends waiting (latent) and not being worked on: in the network
  or in a queue before a worker picks it up. In everyday use ("p99 latency") people often mean
  response time.

- **Service time**: The time the server spends actually processing the request.
  `response time = network (req) + queueing delay + service time + network (resp)`

- **Queueing delay**: Time spent waiting in a backlog (LB queue, full thread pool, accept queue)
  before processing starts. Server-side metrics don't see it, so measure response time on the
  client side. Head-of-line blocking: a few slow requests hold up the fast ones behind them.

- **Percentiles**: Sort response times; pXX is the value XX% of requests are faster than.
  p50 (median) = typical user; p95/p99/p99.9 = the slow ones. Better than the mean, which says
  nothing about how many users saw a given delay and is skewed by outliers.

- **Tail latency**: The high percentiles (p99, p99.9), i.e. the slowest requests. Matters because
  the slowest requests are often from the most valuable users (most data), and SLOs are written as
  percentiles ("p99 < 300 ms").

- **Tail latency amplification**: When one request fans out to n backends in parallel, it is as
  slow as the slowest call. So even if each backend is slow only rarely (1% of the time, its
  p99), the more backends a request calls, the more likely it hits at least one slow one. Rare
  slowness per backend becomes common slowness per user request.

  | Backends called (n) | Chance the user request is slow |
  |---|---|
  | 1 | 1% |
  | 10 | ~10% |
  | 100 | ~63% |

  Why (n = 100):
  1. One backend is fast 99% of the time: P(fast) = 0.99.
  2. The user request is fast only if all 100 calls are fast. Multiply (assuming the backends are
     independent): 0.99¹⁰⁰ ≈ 0.366.
  3. So the request is slow whenever at least one call is slow: 1 − 0.366 ≈ 0.634 → ~63%.

  Not 100% (1% × 100), because adding double counts requests that hit several slow backends at
  once. Adding only works for small n (1% × 10 ≈ 10%).

  Caveat: real slowness is often correlated (GC pause, noisy neighbour, shared DB), which changes
  the numbers, but fan-out still makes the tail matter more.

- **Aggregating percentiles**: Never average percentiles across pods or time windows. Add up the
  histograms first, then take the percentile
  (`histogram_quantile(0.99, sum by (le) (rate(..._bucket[5m])))`).

- **SLO (service level objective)**: An internal target for a service's performance or
  availability, written with percentiles, e.g. "p50 < 200 ms, p99 < 1 s, available 99.9%".
  Missing it means the team has work to do.

- **SLA (service level agreement)**: A contract with customers that states the expected service
  level and what happens if it is not met (e.g. refunds or service credits, like AWS SLAs).
  The SLO is usually stricter than the SLA so problems show up before the contract is broken.

  _SLIs, error budgets and burn-rate alerts are covered later (SRE Book + Workbook, Phase 4; see
  timeline)._

## Where I've seen this at work / in AWS
- e.g. RDS read replica lag = async replication (ch 5)

## How it changes a design decision
- "Because of X, in a design I would choose Y over Z."

## Still unclear
-