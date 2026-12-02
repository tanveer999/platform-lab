# Timeline

**The one place for "when".** Every date and deadline lives here. The other docs say *what* to do (briefs,
problem lists, trackers) and link back to this file.

**Start:** Mon 30 Nov 2026 (week 1) · **End:** Dec 2027 (month 13; Phase 1 has an extra month)
**Weekly budget:** ~10 hrs: ~8 on the phases (of which ~4 is LeetCode / SRE practice) + ~2 on system design.
Exercise 5 Parts B and C (GitLab CI template, Jenkinsfile) are done **at work** and aren't counted here.

> **This week → Week 1 (30 Nov – 6 Dec):** Exercise 1 (TLS checker: `classify()` + its test) · LeetCode: arrays and hashing I ·
> System design: sort the prerequisite checklist + estimation.
> _Update this line every Monday._

---

## Months 1–4: week by week (Phase 1)

| Wk | Dates | Phase 1 exercise (~4 h) | LeetCode / SRE practice (~4 h) | System design (~2 h) | Checkpoint |
|---|---|---|---|---|---|
| 1 | 30 Nov – 6 Dec | [Ex 1 TLS checker](phase-1/01-tls-checker.md) | LC: arrays and hashing I | Sort the [prerequisites](system-design/README.md#prerequisites) (✅/🟡/🔴) + estimation | |
| 2 | 7 – 13 Dec | Ex 1 | LC: arrays and hashing II + strings | DDIA ch 1 | |
| 3 | 14 – 20 Dec | Ex 1 | LC: two pointers + sliding window | Networking gaps | |
| 4 | 21 – 27 Dec | Ex 1 (finish) | LC: stack and queue | **Design 1: URL shortener** | LC: 20 problems, easy < 20 min |
| 5 | 28 Dec – 3 Jan | [Ex 2 ELB 5xx investigator](phase-1/02-elb-5xx-investigator.md) | LC: binary search + linked lists | DDIA ch 2 | |
| 6 | 4 – 10 Jan | Ex 2 | LC: trees | Builders' Library: retries/backoff + queue backlogs | |
| 7 | 11 – 17 Jan | Ex 2 | LC: heaps + intervals | DDIA ch 3 + caching | |
| 8 | 18 – 24 Jan | Ex 2 | LC: graphs | **Design 2: job queue / notifications** | LC: 45 problems, pattern within 5 min |
| 9 | 25 – 31 Jan | Ex 2 | LC: design + SRE-style parsing | DDIA ch 5 | |
| 10 | 1 – 7 Feb | Ex 2 (finish) | LC: prefix sums + DP | Consistent hashing + CAP/PACELC | |
| 11 | 8 – 14 Feb | [Ex 3 Bash](phase-1/03-bash.md) | LC review: re-solve ⭐ + 🔁 under a timer, mocks 1–2 | **Design 3: distributed rate limiter** | |
| 12 | 15 – 21 Feb | Ex 3 (finish) | LC review: mocks 3–4, 2 HackerRank timed sets | Catch-up, or re-do the weakest design cold | LeetCode checkpoint ↓ |
| 13 | 22 – 28 Feb | [Ex 4 Git drills](phase-1/04-git.md) | [P1 ALB log analyser](practice/p1-alb-log-analyser.md) | DDIA ch 6 | |
| 14 | 1 – 7 Mar | Ex 4 (finish) | [P4 restarting pods](practice/p4-restarting-pods.md) | DDIA ch 6 | |
| 15 | 8 – 14 Mar | [Ex 5 Part A: GitHub Actions](phase-1/05-ci-as-code.md) | [P2 rate limiter](practice/p2-rate-limiter.md) | **Design 4: global traffic for an API** | |
| 16 | 15 – 21 Mar | Ex 5 Part A (finish) | [P3 `@retry`](practice/p3-retry-decorator.md) | Builders' Library article | |
| 17 | 22 – 28 Mar | Buffer: finish anything that slipped | [P8 Helm values diff](practice/p8-helm-values-diff.md) | Revise design 4 | Phase 1 checkpoint ↓ |

Also in month 1, at work: draw one product's infrastructure end to end and mark every single point of failure.

**Week 12 checkpoint (21 Feb 2027), LeetCode and system design:**
- [ ] All ⭐ problems re-solved under time (easy 20 min, medium 35 min); 4 mock interviews done
- [ ] Prerequisites sorted and every 🟡/🔴 item needed so far ticked; 3 designs done; estimates in < 5 min

**Week 17 checkpoint (28 Mar 2027), Phase 1 done:**
- [ ] Exercises 1–4 and 5 Part A merged through PRs, `make all` green in CI
- [ ] LeetCode easy problems reliably and some mediums without AI
- [ ] You can explain every line in the repo

Rules that keep it moving: in system design, **skip the reading, never the exercise**. In LeetCode, follow the
25-minute rule in [leetcode-log.md](leetcode-log.md). Weeks 4–5 are Christmas and New Year; if they're lost,
use week 17's buffer rather than squeezing other weeks.

---

## Months 5–13: month by month

| Month | ≈ When | Phase focus | Deliverables and certs | System design (~2 h/wk) | Reading |
|---|---|---|---|---|---|
| 5 | Apr 2027 | Phase 2: Argo CD (app-of-apps, ApplicationSets), External Secrets, Pod Identity | SRE practice [P6](practice/p6-alert-downtime.md) + [P9](practice/p9-latency-percentiles.md) (~2 h/wk, from phase time) | Design 5: network for 20 accounts | DDIA ch 7 |
| 6 | May 2027 | Phase 2: K8s internals; move one work product onto Argo CD | 🎓 **CKA**; **blog #1:** zero-downtime EKS upgrade runbook; SRE practice [P5](practice/p5-startup-order.md) + [P7](practice/p7-tail-follow.md) | Design 6: multi-account landing zone | DDIA ch 8 |
| 7 | Jun 2027 | Phase 3: AKS, Entra ID, Terraform `azurerm` | LeetCode maintenance starts: 2 problems/week | Design 7: central logging pipeline | DDIA ch 9 + skims; Google SRE Book starts |
| 8 | Jul 2027 | Phase 3: same app on EKS and AKS from one GitOps repo | At work: DR design doc → game day → postmortem with measured RTO/RPO | Design 8: multi-region payments API | SRE Book + Workbook (SLOs) |
| 9 | Aug 2027 | Phase 3 wrap-up → Phase 4: OpenTelemetry | 🎓 **AZ-104** | Design 9: metrics / SLO platform | SRE Book |
| 10 | Sep 2027 | Phase 4: SLOs, supply chain (Trivy, Cosign, SBOM, Kyverno) | Compliance reading; **blog #2:** multi-region DR on EKS | Design 10: CI/CD + developer platform | *System Design Interview* (Xu) |
| 11 | Oct 2027 | Phase 4 wrap-up → Phase 5: golden paths, Terraform modules | Golden path: new service → CI → Argo CD → dashboards → alerts | Design 11: LLM inference platform | Xu / ByteByteGo |
| 12 | Nov 2027 | Phase 5: AI infra (GPU nodes, vLLM, KEDA) | Cost per request reported | 4 timed design mocks | — |
| 13 | Dec 2027 | Phase 5 wrap-up | 🎓 professional cert (choice TBD); incident-triage helper (MCP); **blog #3:** autoscaling LLM inference | — | — |

The system design track keeps its own monthly pace and isn't shifted, so it finishes in month 12.
Every month: one AWS Builders' Library article.
Phase details: [README roadmap](../README.md#roadmap) · design prompts: [system-design/README.md](system-design/README.md#monthly-exercises).

**Checkpoints:**
- [ ] Month 6: CKA passed; SRE practice P1–P9 all done
- [ ] Month 7: DDIA finished (core chapters read, rest skimmed); you can explain replication and partitioning trade-offs without notes
- [ ] Month 9: AZ-104 passed; the DR design doc and postmortem are your go-to interview story
- [ ] Month 12: 4 design mocks done; a cold prompt becomes a defensible design in 45 min
- [ ] Month 13: all five phases done

---

**Where to record progress:** sessions → [learning-log.md](learning-log.md) · problems →
[leetcode-log.md](leetcode-log.md) · designs → [system-design/README.md](system-design/README.md#tracker) ·
exercises → [README](../README.md#phase-1-exercises).
