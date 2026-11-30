# P5: Service startup order (or the cycle that prevents one)

**Goal:** given which services depend on which, print a valid startup order, or the exact dependency cycle
that makes one impossible. It's the same problem as Terraform's resource graph, Helm/Argo CD sync waves, systemd
`After=`, and multi-region DR runbooks ("what do we bring up first in region 2?").
**Do after:** LeetCode week 8 (207 and 210 Course Schedule) · **Time:** ~4 hrs
**Files:** `practice/p5_startup_order/startup_order.py`, `practice/p5_startup_order/test_startup_order.py`

## Input

A YAML (or JSON) mapping of **service → list of services it depends on** (dependencies start first):

```yaml
api-gateway: [auth, payments, orders]
payments: [postgres, redis, auth]
orders: [postgres, kafka]
auth: [postgres]
postgres: []
redis: []
kafka: [zookeeper]
```

A service that's only mentioned as a dependency (`zookeeper`) is a valid service with no dependencies.

## Requirements

1. `startup_order(deps) -> list[str]` using **Kahn's algorithm**. When several services are ready at the same time, take
   them **alphabetically** (use a heap), so the output is deterministic and testable.
2. `waves(deps) -> list[list[str]]`: group services into waves that can start **in parallel**. Each wave contains
   every service whose dependencies are all in earlier waves; each wave is sorted alphabetically.
3. On a cycle, raise `CycleError` carrying the cycle as a path. Rotate it to start at the **alphabetically smallest**
   service in the cycle, and repeat that service at the end.
4. CLI: `startup_order.py services.yaml [--waves]`. Exit `0` on success, `2` on a cycle (printed to stderr), and `2` on
   bad input.

## Example 1: the input above

`startup_order`:

```
postgres, auth, redis, payments, zookeeper, kafka, orders, api-gateway
```

(Trace it: ready = {postgres, redis, zookeeper} → take `postgres` → `auth` becomes ready → take `auth` (a < r) →
take `redis` → `payments` becomes ready → take `payments` (p < z) → `zookeeper` → `kafka` → `orders` → `api-gateway`.)

`waves`:

```
wave 1: postgres, redis, zookeeper
wave 2: auth, kafka
wave 3: orders, payments
wave 4: api-gateway
```

## Example 2: a cycle

Change `postgres: []` to `postgres: [vault]` and add `vault: [auth]` (YAML doesn't allow the same key twice):

```yaml
postgres: [vault]
vault: [auth]
```

Expected (stderr, exit `2`):

```
dependency cycle: auth -> postgres -> vault -> auth
```

(`A -> B` means "A depends on B". `auth` is the alphabetically smallest service in the cycle, so the path starts there.)

## Hints you'll want later (not now)

Kahn's algorithm tells you *that* there's a cycle (some services never reach in-degree 0), but not *which* cycle.
Finding the path needs one more step on the remaining services. Think DFS with a "currently on the stack" set.

## Test checklist

- [ ] Example 1 → that exact order, and those exact waves
- [ ] Example 2 → `CycleError` with that exact path
- [ ] A self-dependency (`a: [a]`) → cycle `a -> a`
- [ ] A service that appears only as a dependency
- [ ] An empty input → `[]`
- [ ] Two independent groups (a disconnected graph)
- [ ] The order is valid for every edge: write a helper that checks `index(dep) < index(service)` and run it on several inputs

## Concepts

- Adjacency list + in-degree count, `heapq` for a deterministic choice, `collections.deque` for plain BFS
- Custom exception classes that carry data (`class CycleError(Exception)` with a `.cycle` attribute)
- O(V + E)

## Interview follow-ups

- "Terraform says `Error: Cycle`. How does it find it?" (the same idea)
- "Startup order vs shutdown order?" (the reverse)
- "One service is optional: if it fails to start, its dependents should still try. How does the model change?"

## Stretch

- Print the waves as a Mermaid `graph TD` so it renders in a GitLab/GitHub Markdown file
- Read the dependencies from real `docker-compose.yml` `depends_on` entries

## Done when

- [ ] Tests pass, lint is clean
- [ ] You can write Kahn's algorithm from memory in under 15 minutes

## Notes / what I learned
