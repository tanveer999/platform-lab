# Timeline

**The one place for "when".** Every date and deadline lives here. The other docs say *what* to do (briefs,
problem lists, trackers) and link back to this file.

**Start:** Mon 30 Nov 2026 (week 1) · **End:** Dec 2027 (month 13)

The plan has two parts:
1. **Months 1–4 (30 Nov 2026 → 11 Apr 2027), week by week: a ~15 hrs/week sprint.** The parts of Phase 1 that
   matter most, the ⭐ LeetCode fast track, a small Argo CD demo, 6 designs, and 🎓 **CKA in the week of 1 Mar 2027**.
2. **Months 5–13, month by month, ~10 hrs/week:** what months 1–4 left out (the rest of Phase 1 and the practice
   set, DDIA), then Phases 2–5.

Exercise 5 Parts B and C (GitLab CI template, Jenkinsfile) are done **at work** and aren't counted here.

> **This week → Week 3 (14 – 20 Dec):** Exercise 1 (TLS checker: `main()` with `argparse`, output, exit codes,
> logging) · LeetCode: week 3 ⭐ problems (two pointers + sliding window), plus due re-solves ·
> System design: Design 1 prerequisites (sort ✅/🟡/🔴, study the 🟡/🔴 rows).
> _Update this line every Monday._

---

## Months 1–4: week by week

Rough split of the study hours: build ~3–4 h · LeetCode ~3 h (one problem on weekdays) · system design ~2.5 h
(the week before a design: its prerequisites; design week: the 45-minute draft, critique and revision) · CKA ~3 h from week 5 · Linux/networking drills ~1.5 h in weeks 9–15 (from the LeetCode slot once the ⭐ track is done). **LeetCode is the 33-problem ⭐ fast track**
from week 3; the other problems in [leetcode-log.md](leetcode-log.md) are optional.

| Wk | Dates | Build (exercise / demo) | LeetCode / SRE practice | System design | CKA (~3 h) | Check |
|---|---|---|---|---|---|---|
| 1 | 30 Nov – 6 Dec | [Ex 1 TLS checker](phase-1/01-tls-checker.md) ✅ `classify()` | Arrays and hashing I ✅ | Sort the [prerequisites](system-design/README.md#prerequisites) + estimation ✅ | | |
| 2 | 7 – 13 Dec | Ex 1 ✅ `fetch_not_after()`, `check_host()` | Arrays and hashing II + strings ✅ | DDIA ch 1 ✅ | | |
| 3 | 14 – 20 Dec | Ex 1: `main()`, output, exit codes, logging | ⭐ two pointers + sliding window (4) | Design 1 [prerequisites](system-design/designs/README.md#prerequisites-per-design) | | |
| 4 | 21 – 27 Dec | Ex 1: JSON output, coverage ≥ 80%, console script → **Ex 1 done** | ⭐ stack and queue (4) | **Design 1: URL shortener** | | **A** |
| 5 | 28 Dec – 3 Jan | [Ex 5 Part A: GitHub Actions](phase-1/05-ci-as-code.md) (lint → test → Docker build + Trivy, pinned actions) → **Ex 5 A done** | ⭐ binary search + linked lists (4) | Design 2 [prerequisites](system-design/designs/README.md#prerequisites-per-design) (~2 h) | Start the course · K8s troubleshooting scenarios out loud (CrashLoopBackOff, Pending, DNS, OOMKilled, NotReady) | |
| 6 | 4 – 10 Jan | [Ex 2 ELB 5xx investigator](phase-1/02-elb-5xx-investigator.md), slim: pure "decide" functions (ranking, peak detection) + tests | ⭐ trees (2) | **Design 2: job queue / notifications** · Design 3 [prerequisites](system-design/designs/README.md#prerequisites-per-design) (~1.5 h) | Course | |
| 7 | 11 – 17 Jan | Argo CD demo on `kind`: app-of-apps, Helm + Kustomize, dev → prod promotion | ⭐ heaps + intervals (3) | **Design 3: distributed rate limiter** | Course | |
| 8 | 18 – 24 Jan | Argo CD demo: External Secrets (with a local secret backend) + README with a diagram | ⭐ graphs (4) · mock 1 (coding) | Design 8 [prerequisites](system-design/designs/README.md#prerequisites-per-design) | Course | **B** |
| 9 | 25 – 31 Jan | Catch-up for weeks 5–8 · [Linux drill](practice/linux-networking-drills.md) D1: processes, signals | ⭐ design + SRE-style parsing (4) · mock 2 (system design) | **Design 8: multi-region payments API** (your DR project) | Course: finish | |
| 10 | 1 – 7 Feb | [Linux drill](practice/linux-networking-drills.md) D2: memory, OOM | ⭐ prefix sums + DP (2) → **33 / 33** · re-solve every 🔁 · [P1 ALB log analyser](practice/p1-alb-log-analyser.md) | Design 9 [prerequisites](system-design/designs/README.md#prerequisites-per-design) | Practice tests | |
| 11 | 8 – 14 Feb | [Ex 3 Bash](phase-1/03-bash.md) | 3 timed problems (weak topics) · [P2 rate limiter](practice/p2-rate-limiter.md) · [Linux drill](practice/linux-networking-drills.md) D3: CPU, load | — | Practice tests: redo the wrong/slow tasks | |
| 12 | 15 – 21 Feb | Ex 3 (finish) → **Ex 3 done** | 3 timed problems · [Linux drill](practice/linux-networking-drills.md) D4: disk, files | **Design 9: metrics / SLO platform** (SLOs, error budgets, burn-rate alerts) · Design 10 [prerequisites](system-design/designs/README.md#prerequisites-per-design) (~1.5 h) | Mock exam 1 + review | **C** |
| 13 | 22 – 28 Feb | — | 2–3 timed problems · [Linux drill](practice/linux-networking-drills.md) D5: tracing a process | **Design 10: CI/CD + developer platform** | Mock exams 2–3 (~6 h) | Exam go/no-go ↓ |
| 14 | 1 – 7 Mar | — | 3 timed problems · mock 3 (full loop: coding + design) · [Linux drill](practice/linux-networking-drills.md) D6: reachability | — | 🎓 **CKA exam** | **D** |
| 15 | 8 – 14 Mar | **Blog #1:** zero-downtime EKS upgrade runbook | 3 timed problems · [Linux drill](practice/linux-networking-drills.md) D7: DNS, TLS, packets | — | | |
| 16–19 | 15 Mar – 11 Apr | Buffer: anything that slipped. If there's time: [Ex 4 Git drills](phase-1/04-git.md), [P3 `@retry`](practice/p3-retry-decorator.md) | 3 timed problems a week · redo the drill prompts cold | Light: re-read designs 1–3 and 8–10 | | **E** |

Also in month 1, at work: draw one product's infrastructure end to end and mark every single point of failure.

**Checkpoints:**

| | Date | Check | If it's not working |
|---|---|---|---|
| **A** | Sun 27 Dec | Ex 1 merged; ⭐ 14 / 33; easy problems in < 20 min | Ex 1 takes week 5 too; Ex 5 Part A moves to week 9 (catch-up) |
| **B** | Sun 24 Jan | Ex 1, Ex 5 A and slim Ex 2 merged; Argo CD demo runs; ⭐ 27 / 33; designs 1–3 done | Cut the demo to app-of-apps only; External Secrets moves to month 5 |
| **C** | Sun 21 Feb | ⭐ 33 / 33 and every 🔁 re-solved under time (easy 20 min, medium 35 min); Ex 3 merged; 5 designs; CKA mock exam 1 taken | Ex 3 not merged → finish it in week 15; designs and CKA come first |
| — | Sun 28 Feb | CKA mock exams passing comfortably? | No → reschedule the exam by 1–2 weeks (check the booking's reschedule deadline) and repeat week 13 |
| **D** | Sun 7 Mar | 🎓 CKA passed; 6 designs; 3 mocks | Not passed → retake within the next 2–3 weeks (buffer weeks) |
| **E** | Sun 11 Apr | Everything above done; any drill prompt ("the site is slow", "host A can't reach host B") to a likely cause in 10 min, out loud; easy LeetCode reliably and some mediums without AI; you can explain every line in the repo | Carry what's left into month 5 |

Rules that keep it moving: in system design, **skip the reading, never the exercise**. In LeetCode, follow the
25-minute rule in [leetcode-log.md](leetcode-log.md). Weeks 4–5 are Christmas and New Year; week 9 is the
catch-up week for anything lost then.

---

## Months 5–13: month by month (~10 hrs/week)

| Month | ≈ When | Phase focus | Deliverables and certs | System design (~2 h/wk) | Reading |
|---|---|---|---|---|---|
| 5 | Apr 2027 | Phase 1, the rest: Ex 2 in full (CloudWatch, Logs Insights, IAM), Ex 4 Git drills · Ansible refresh: a playbook for a real task, roles, idempotency | SRE practice [P3](practice/p3-retry-decorator.md) + [P4](practice/p4-restarting-pods.md); LeetCode maintenance: 2 problems/week | Design 4: global traffic for an API | DDIA ch 2–3 |
| 6 | May 2027 | Phase 2: Argo CD ApplicationSets, Pod Identity, K8s internals; move one work product onto Argo CD | SRE practice [P5](practice/p5-startup-order.md) + [P6](practice/p6-alert-downtime.md) | Design 5: network for 20 accounts | DDIA ch 5–6 |
| 7 | Jun 2027 | Phase 3: AKS, Entra ID, Terraform `azurerm` | SRE practice [P7](practice/p7-tail-follow.md) + [P8](practice/p8-helm-values-diff.md) | Design 6: multi-account landing zone | DDIA ch 7–8 |
| 8 | Jul 2027 | Phase 3: same app on EKS and AKS from one GitOps repo | At work: DR design doc → game day → postmortem with measured RTO/RPO; SRE practice [P9](practice/p9-latency-percentiles.md) | Design 7: central logging pipeline | DDIA ch 9 + skims; Google SRE Book starts |
| 9 | Aug 2027 | Phase 3 wrap-up → Phase 4: OpenTelemetry | 🎓 **AZ-104** | Revise design 8 with the game-day results | SRE Book + Workbook (SLOs) |
| 10 | Sep 2027 | Phase 4: SLOs, supply chain (Cosign, SBOM, Kyverno) | Compliance reading; **blog #2:** multi-region DR on EKS | Revise design 9 with the Phase 4 SLO work | *System Design Interview* (Xu) |
| 11 | Oct 2027 | Phase 4 wrap-up → Phase 5: golden paths, Terraform modules | Golden path: new service → CI → Argo CD → dashboards → alerts | Design 11: LLM inference platform | Xu / ByteByteGo |
| 12 | Nov 2027 | Phase 5: AI infra (GPU nodes, vLLM, KEDA) | Cost per request reported | Design 12: 4 timed design mocks | — |
| 13 | Dec 2027 | Phase 5 wrap-up | 🎓 professional cert (choice TBD); incident-triage helper (MCP); **blog #3:** autoscaling LLM inference | — | — |

Every month: one AWS Builders' Library article.
Phase details: [README roadmap](../README.md#roadmap) · design prompts: [system-design/README.md](system-design/README.md#monthly-exercises).

**Checkpoints:**
- [ ] Month 5: Phase 1 complete (all five exercises)
- [ ] Month 8: DDIA finished (core chapters read, rest skimmed); you can explain replication and partitioning trade-offs without notes; SRE practice P1–P9 all done
- [ ] Month 9: AZ-104 passed; the DR design doc and postmortem written up
- [ ] Month 12: 12 designs done; a cold prompt becomes a defensible design in 45 min
- [ ] Month 13: all five phases done

---

**Where to record progress:** problems →
[leetcode-log.md](leetcode-log.md) · designs → [system-design/README.md](system-design/README.md#tracker) ·
exercises → [README](../README.md#phase-1-exercises).
