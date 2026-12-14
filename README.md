# platform-lab

A hands-on lab where I build the skills of a Senior SRE / Platform Engineer: production-style tools, pipelines, GitOps, observability and AI infrastructure on Kubernetes (AWS EKS and Azure AKS).

**Rule:** I write the code myself first. AI (Claude Code) is used only as a reviewer and tutor. Nothing gets merged that I can't explain line by line.

---

## Roadmap

**What to do this week, and every date and checkpoint: [docs/timeline.md](docs/timeline.md).**

| Phase | Focus | Status |
|---|---|---|
| 1 | Python and Bash tooling, advanced Git, CI/CD as code | 🟡 In progress |
| 2 | GitOps (Argo CD), Kubernetes internals, CKA | ⬜ |
| 3 | Azure: AKS, Entra ID, Terraform `azurerm`, AZ-104 | ⬜ |
| 4 | OpenTelemetry, SLOs, supply-chain security, DR game day | ⬜ |
| 5 | Golden paths, AI inference on Kubernetes (vLLM + KEDA) | ⬜ |

**Parallel track:** [System design](docs/system-design/README.md): 12 design docs, ~2 hrs/week (0 / 12).

## Phase 1 exercises

| # | Exercise | Brief | Done |
|---|---|---|---|
| 1 | TLS certificate expiry checker (Python CLI + tests) | [docs/phase-1/01-tls-checker.md](docs/phase-1/01-tls-checker.md) | ⬜ |
| 2 | ELB 5xx investigator (Python + boto3 + tests) | [docs/phase-1/02-elb-5xx-investigator.md](docs/phase-1/02-elb-5xx-investigator.md) | ⬜ |
| 3 | Bash: a strict, shellcheck-clean ops script | [docs/phase-1/03-bash.md](docs/phase-1/03-bash.md) | ⬜ |
| 4 | Git: rebase, cherry-pick, bisect, reflog drills | [docs/phase-1/04-git.md](docs/phase-1/04-git.md) | ⬜ |
| 5 | CI as code: GitHub Actions + GitLab CI template | [docs/phase-1/05-ci-as-code.md](docs/phase-1/05-ci-as-code.md) | ⬜ |
| 6 | LeetCode: 66 problems + SRE practical set | [docs/leetcode-log.md](docs/leetcode-log.md) | 0 / 66 |

## Layout

```
src/platform_lab/   Python tools (one module per tool)
tests/              pytest tests
scripts/            Bash scripts
ci/                 Reusable CI templates (GitLab)
.github/workflows/  GitHub Actions (you create this in exercise 5)
docs/               Exercise briefs and learning notes
```

## Local setup

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e '.[dev]'
make lint test
```

Trying out and debugging code (IPython autoreload, `pdb`, pytest): [docs/debugging-python.md](docs/debugging-python.md).
