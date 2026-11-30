# Exercise 3: Bash without AI

**Goal:** write Bash you fully understand and that fails safely.
**Time:** ~1 week
**Files:** `scripts/*.sh`

## Task: `scripts/eks-node-report.sh`

A script that prints, for the current kube context:
- nodes grouped by instance type and capacity type (on-demand / spot), using Karpenter labels
- pods not `Running`/`Succeeded`, grouped by namespace
- nodes with `MemoryPressure` / `DiskPressure`

## Rules

- [ ] Start with `#!/usr/bin/env bash` and `set -euo pipefail`. Learn what each flag does and when `pipefail` matters.
- [ ] A `usage()` function, plus `-h` and `--context <name>` flags (use `getopts`, or a `while/case` loop for long flags)
- [ ] Check dependencies up front (`command -v kubectl jq`) and give a clear error if one is missing
- [ ] `trap` cleanup for temp files (`mktemp`)
- [ ] Quote every variable. Use `local` inside functions.
- [ ] `make shellcheck` passes with **zero** warnings and no `# shellcheck disable` lines

## Concepts

- Exit codes and `$?`, `||` / `&&`, why `set -e` doesn't fire inside `if` conditions
- `"$@"` vs `$*`, arrays, `${var:-default}`
- `jq` filters: `select`, `group_by`, `map`

## Notes / what I learned
