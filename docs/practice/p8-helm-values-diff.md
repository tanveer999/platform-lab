# P8: Helm values diff

**Goal:** answer "what's actually different between staging and prod?" for two Helm `values.yaml` files: a
nested, key-path diff, not a line diff.
**Do after:** LeetCode week 6 (trees, especially 100 Same Tree) · **Time:** ~4 hrs
**Files:** `practice/p8_values_diff/values_diff.py`, `practice/p8_values_diff/test_values_diff.py`
**Needs:** `pyyaml` (in the dev extras; run `pip install -e '.[dev]'` again if it's missing)

## Problem

```python
@dataclass(frozen=True)
class Change:
    kind: str  # "added" | "removed" | "changed"
    path: str  # "resources.requests.cpu", "env[0].value"
    old: Any = None
    new: Any = None


def diff(old: Any, new: Any, path: str = "") -> list[Change]: ...
def main(argv: list[str] | None = None) -> int: ...  # values_diff.py OLD.yaml NEW.yaml
```

**Rules:**

1. Two dicts → recurse into keys that are in both, and report keys only in `old` as `removed` and keys only in
   `new` as `added`. Report the whole sub-tree **once** at its top key; don't expand it.
2. Two lists → compare by index (`env[0]`, `env[1]`, …). Extra items are `added` or `removed`.
3. Anything else (or a type change, e.g. a dict became a string, or `1` became `"1"`) → `changed` if not equal.
4. Path format: dict keys joined with `.`, list indexes as `[i]`. The root has no leading dot.
5. Output is sorted by path, using the line format: `~ path: old -> new`, `+ path: new`, `- path: old`, with values shown via `repr()`.
6. Exit code like `diff`: `0` the same, `1` different, `2` error (missing file, invalid YAML).

## Example

`values-staging.yaml` (old):

```yaml
replicaCount: 2
image:
  repository: payments-api
  tag: "1.4.0"
resources:
  requests:
    cpu: 250m
    memory: 256Mi
env:
  - name: LOG_LEVEL
    value: debug
ingress:
  enabled: false
```

`values-prod.yaml` (new):

```yaml
replicaCount: 4
image:
  repository: payments-api
  tag: "1.3.2"
resources:
  requests:
    cpu: 500m
    memory: 256Mi
  limits:
    memory: 512Mi
env:
  - name: LOG_LEVEL
    value: info
podDisruptionBudget:
  minAvailable: 2
```

Expected output (exit code `1`):

```
~ env[0].value: 'debug' -> 'info'
~ image.tag: '1.4.0' -> '1.3.2'
- ingress: {'enabled': False}
+ podDisruptionBudget: {'minAvailable': 2}
~ replicaCount: 2 -> 4
+ resources.limits: {'memory': '512Mi'}
~ resources.requests.cpu: '250m' -> '500m'
```

`image.repository` and `resources.requests.memory` are unchanged, so they don't appear.

## Edge cases

- Identical files → no output, exit `0`
- An empty file (`yaml.safe_load` returns `None`) vs `{}`: decide how to handle it, and test it
- A key whose value is `null` vs a missing key: these are different (`changed` vs `added`/`removed`)
- **The YAML 1.1 trap:** `enabled: no` loads as `False`, and `version: 1.10` loads as the float `1.1`. Add a test that shows
  it, and a line in Notes. (This bites real Helm charts.)
- Keys containing dots (`nginx.ingress.kubernetes.io/rewrite-target` under `annotations`): just make sure they don't
  crash. Making the path unambiguous is a stretch goal.

## Test checklist

- [ ] The example above → exactly those 7 changes, in that order
- [ ] Nested 3+ levels deep
- [ ] Lists of different lengths
- [ ] Type change (dict → scalar, `1` → `"1"`)
- [ ] `None` value vs missing key
- [ ] Identical inputs → `[]`
- [ ] CLI exit codes 0 / 1 / 2 using files in `tmp_path`

## Concepts

- Recursion over nested `dict`/`list` (each call handles one level and builds `path` as it goes down)
- `isinstance` checks and their order (careful: `bool` is a subclass of `int`)
- `yaml.safe_load` vs `yaml.load` (why `safe_`?)

## Interview follow-ups

- "Lists of objects like `env` should match by `name`, not by index. How?" (the stretch goal below)
- "How does this compare to `helm diff` / `kubectl diff`?"

## Stretch

- `--match-key name` to compare lists of dicts by a key instead of by index (`env[LOG_LEVEL].value`)
- `--output json`
- Diff the **rendered** manifests (`helm template ... | split on ---`) instead of the values

## Done when

- [ ] Tests pass, lint is clean
- [ ] Ran it on two real environment values files from work
- [ ] You can explain the recursion without notes

## Notes / what I learned
