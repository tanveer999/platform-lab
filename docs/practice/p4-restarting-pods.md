# P4: Restarting-pods report

**Goal:** from `kubectl get pods -A -o json`, list the pods that keep restarting, why they restart, and whether
they run on **Karpenter spot** nodes (spot interruptions are a common hidden cause of restarts).
**Do after:** LeetCode week 2 · **Time:** ~3 hrs
**Files:** `practice/p4_restarts/restarts.py`, `practice/p4_restarts/test_restarts.py`

## Input

- `pods.json`: the output of `kubectl get pods -A -o json`
- `nodes.json` (optional): the output of `kubectl get nodes -o json`

The tool reads **files** (or `-` for stdin), so tests never need a cluster:
`kubectl get pods -A -o json | python restarts.py - --nodes nodes.json`

The fields you need:

| Where | Field |
|---|---|
| pod | `metadata.namespace`, `metadata.name`, `spec.nodeName` |
| each container | `status.containerStatuses[].restartCount` |
| last crash reason | `status.containerStatuses[].lastState.terminated.reason` (e.g. `OOMKilled`, `Error`) |
| node | `metadata.name`, `metadata.labels["karpenter.sh/capacity-type"]` (`spot` / `on-demand`) |

## Requirements

1. A pod's restart count is the **sum** over its containers. Report pods with restarts **strictly greater than**
   `--min-restarts N` (default 5).
2. The last reason comes from the container with the **most** restarts. Use `-` if there's no terminated state.
3. Capacity type comes from `nodes.json`. Use `-` when `nodes.json` isn't given, the pod has no node yet, or the
   label is missing.
4. Sort by namespace (A→Z), then restarts (high→low), then pod name.
5. Exit code: `0` if no pods are over the threshold, `1` if any are (so it works in a cron/CI check), and `2` on bad input
   (invalid JSON, file not found).

## Suggested interface

```python
@dataclass
class RestartingPod:
    namespace: str
    name: str
    restarts: int
    last_reason: str
    node: str | None
    capacity_type: str


def node_capacity_types(nodes_doc: dict) -> dict[str, str]: ...
def find_restarting(
    pods_doc: dict, capacity: dict[str, str], min_restarts: int
) -> list[RestartingPod]: ...
def main(argv: list[str] | None = None) -> int: ...
```

## Example

`pods.json` (trimmed to the fields that matter):

```json
{"items": [
  {"metadata": {"namespace": "payments", "name": "payments-api-7d9f-abcde"},
   "spec": {"nodeName": "ip-10-0-2-10"},
   "status": {"containerStatuses": [
     {"name": "app", "restartCount": 12, "lastState": {"terminated": {"reason": "OOMKilled"}}},
     {"name": "envoy", "restartCount": 0, "lastState": {}}]}},
  {"metadata": {"namespace": "orders", "name": "orders-api-5c-xyz"},
   "spec": {"nodeName": "ip-10-0-2-11"},
   "status": {"containerStatuses": [
     {"name": "app", "restartCount": 3, "lastState": {"terminated": {"reason": "Error"}}}]}},
  {"metadata": {"namespace": "logging", "name": "fluent-bit-qwe"},
   "spec": {"nodeName": "ip-10-0-2-11"},
   "status": {"containerStatuses": [
     {"name": "fluent-bit", "restartCount": 7, "lastState": {"terminated": {"reason": "Error"}}}]}},
  {"metadata": {"namespace": "payments", "name": "payments-worker-pending"},
   "spec": {},
   "status": {"phase": "Pending"}}
]}
```

`nodes.json` (trimmed):

```json
{"items": [
  {"metadata": {"name": "ip-10-0-2-10", "labels": {"karpenter.sh/capacity-type": "spot"}}},
  {"metadata": {"name": "ip-10-0-2-11", "labels": {"karpenter.sh/capacity-type": "on-demand"}}}
]}
```

Expected output with `--min-restarts 5` (exit code `1`):

```
NAMESPACE  POD                      RESTARTS  LAST REASON  NODE          CAPACITY
logging    fluent-bit-qwe           7         Error        ip-10-0-2-11  on-demand
payments   payments-api-7d9f-abcde  12        OOMKilled    ip-10-0-2-10  spot

2 pods over 5 restarts in 2 namespaces
```

`orders-api` (3 restarts) is under the threshold. The pending pod has no `containerStatuses` and no `nodeName`, and
it must not crash the tool.

## Edge cases

- Missing keys at any level (`status` without `containerStatuses`, `lastState: {}`): use `.get()` with
  defaults rather than `try/except KeyError` everywhere
- Init containers (`initContainerStatuses`): decide whether they count, and say so in Notes
- An empty `items` list → no output rows, exit `0`

## Test checklist

- [ ] The sum across containers, and the "reason from the container with most restarts" rule
- [ ] The threshold is strict (`> N`, so exactly N isn't reported)
- [ ] A pending pod with no statuses and no node
- [ ] Capacity type with and without `nodes.json`
- [ ] Sort order across 2 namespaces
- [ ] Exit codes 0 / 1 / 2 (invalid JSON via `tmp_path`)
- [ ] Reading from stdin (`monkeypatch.setattr("sys.stdin", io.StringIO(...))`)

## Concepts

- `json.load`, safe navigation of nested dicts, `dict.get(key, default)`
- `sorted(rows, key=lambda r: (r.namespace, -r.restarts, r.name))`
- Fixed-width output with f-string alignment (`f"{name:<24}"`), or computing column widths

## Interview follow-ups

- "How would you do this with only `kubectl` and `jq`?" (try it, and compare it with your Python)
- "How would you turn this into an alert instead of a report?" (`kube_pod_container_status_restarts_total` +
  `increase()` in Prometheus)

## Stretch

- `--output json`
- Call the Kubernetes API directly with the `kubernetes` Python client, keeping the file mode for tests

## Done when

- [ ] Tests pass, lint is clean
- [ ] Ran it against a real cluster at work
- [ ] You can explain every line

## Notes / what I learned
