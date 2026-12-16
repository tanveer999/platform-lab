# Timeline

**The one place for "when".** Every date and deadline lives here. The other docs say *what* to do (briefs,
problem lists, trackers) and link back to this file.

**Start:** Mon 30 Nov 2026 (week 1) · **End:** Dec 2027 (month 13)

The plan has two parts:
1. **Months 1–4 (30 Nov 2026 → 11 Apr 2027), week by week: a ~15 hrs/week sprint.** Weeks 3–7 (14 Dec – 17 Jan)
   are a **revision month**: re-learn every tool already on the CV until it can be explained and used without AI,
   draw the architecture of the systems run at work, and keep LeetCode going. From week 8: the parts of Phase 1
   that matter most, the ⭐ LeetCode fast track, a small Argo CD demo, designs 1–3 and 8–10, and 🎓 **CKA in the
   week of 1 Mar 2027** (date to be confirmed at checkpoint **R**, Sun 17 Jan).
2. **Months 5–13, month by month, ~10 hrs/week:** what months 1–4 left out (the rest of Phase 1 and the practice
   set, DDIA), then Phases 2–5.

Exercise 5 Parts B and C (GitLab CI template, Jenkinsfile) are done **at work** and aren't counted here.

> **This week → Week 3 (14 – 20 Dec), revision month starts Wed 16 Dec:** rate yourself 🔴/🟡/🟢 on every tool
> on the CV · Docker revision · draw one work product's architecture end to end from memory (private notes, not
> this repo) · LeetCode: re-solve 15 (🔁), then 167, 11, 3, plus overdue re-solves.
> _Update this line every Monday._

---

## Months 1–4: week by week

**Weeks 3–7 (revision month).** Weekdays: 1 LeetCode problem (~45 min) + one tool topic (~45 min). Saturday: a
hands-on lab + an architecture session (in the system design slot). Sunday: LeetCode re-solves + an AI quiz on the
week's tools (AI as examiner only) + weekly review. Each tool topic goes through four passes: **recall** on paper
(no AI, no docs) → **check** against the official docs → **do** it in a lab → **explain** it out loud. Architecture
sessions are about real systems at work, so the drawings stay in private notes, never in this repo. LeetCode
covers **every** problem in log weeks 3–6, not only ⭐.

**From week 8.** Rough split of the study hours: build ~3–4 h · LeetCode ~3 h (one problem on weekdays) · system
design ~2.5 h (the week before a design: its prerequisites; design week: the 45-minute draft, critique and
revision) · CKA ~3 h · Linux/networking drills ~1.5 h in weeks 9–15. **LeetCode is the 33-problem ⭐ fast track**;
the other problems in [leetcode-log.md](leetcode-log.md) are optional.

| Wk | Dates | Build (exercise / demo) / revision | LeetCode / SRE practice | System design / architecture | CKA (~3 h) | Check |
|---|---|---|---|---|---|---|
| 1 | 30 Nov – 6 Dec | [Ex 1 TLS checker](phase-1/01-tls-checker.md) ✅ `classify()` | Arrays and hashing I ✅ | Sort the [prerequisites](system-design/README.md#prerequisites) + estimation ✅ | | |
| 2 | 7 – 13 Dec | Ex 1 ✅ `fetch_not_after()`, `check_host()` | Arrays and hashing II + strings ✅ | DDIA ch 1 ✅ | | |
| 3 | 14 – 20 Dec | 🔁 **Revision starts (Wed 16 Dec):** self-rate every tool on the CV · Docker (layers, multi-stage builds, namespaces/cgroups, compose networking) | Week 3: re-solve 15, then 167, 11, 3 · overdue re-solves | **Architecture A0:** one work product end to end from memory; mark every box you can't explain | | |
| 4 | 21 – 27 Dec | 🔁 Kubernetes internals, workloads (rollouts, probes, QoS, PDBs, graceful shutdown), Service networking, VPC CNI, EKS upgrade steps, Helm, Karpenter, KEDA + HPA · lab on `kind`: break and fix CrashLoopBackOff, Pending, ImagePullBackOff, failing probes, wrong Service selector | Stack and queue (all 7) | **A1:** the EKS platform and the scaling chain (KEDA → HPA → Pending → Karpenter) | Counts as K8s depth: troubleshooting scenarios out loud | |
| 5 | 28 Dec – 3 Jan | 🔁 🎆 lighter week: networking basics (DNS, TCP, TLS, CIDR, L4 vs L7), VPC (routing, NAT, SG vs NACL, endpoints, TGW), HAProxy, Apache, Global Accelerator + DR (RTO/RPO), Linux troubleshooting commands | ⭐ binary search + linked lists (4) | **A2:** the request path, user → DNS → edge → load balancers → pod | | |
| 6 | 4 – 10 Jan | 🔁 RDS, Redis, MongoDB replica sets, SQS/SNS, Lambda + API Gateway, IAM, Secrets Manager + KMS, Terraform (state, modules, lifecycle, import), Ansible (one playbook written by hand) · lab: `terraform apply` + `destroy` a VPC with a database | Week 5 rest (3) + trees (all 6) | **A3:** data stores + multi-region DR, failover walked step by step | | |
| 7 | 11 – 17 Jan | 🔁 Prometheus (PromQL, rules, cardinality), Alertmanager, Grafana, Gatus, Fluent Bit, SLO vocabulary, GitLab CI, Jenkinsfile structure, Git, load testing + right-sizing · mock: tools deep-dive · mock: architecture walk-through | Timed re-solve of every ⭐ in weeks 1–6 · mock coding round | **A4:** delivery (MR → CI → registry → cluster) + operations (metrics, logs, alerts, paging) | | **R** |
| 8 | 18 – 24 Jan | Ex 1: `main()`, output, exit codes, logging | ⭐ heaps + intervals (3) | Design 1 [prerequisites](system-design/designs/README.md#prerequisites-per-design) (finish) + **Design 1: URL shortener** | Start the course | |
| 9 | 25 – 31 Jan | Ex 1: JSON output, coverage ≥ 80%, console script → **Ex 1 done** · [Linux drill](practice/linux-networking-drills.md) D1: processes, signals | ⭐ graphs (4) · mock 1 (coding) | Design 2 [prerequisites](system-design/designs/README.md#prerequisites-per-design) | Course | **A** |
| 10 | 1 – 7 Feb | [Ex 5 Part A: GitHub Actions](phase-1/05-ci-as-code.md) (lint → test → Docker build + Trivy, pinned actions) → **Ex 5 A done** · [Linux drill](practice/linux-networking-drills.md) D2: memory, OOM | ⭐ design + SRE-style parsing (4) | **Design 2: job queue / notifications** | Course: finish | |
| 11 | 8 – 14 Feb | Argo CD demo on `kind`: app-of-apps, Helm + Kustomize, dev → prod promotion · [Linux drill](practice/linux-networking-drills.md) D3: CPU, load | ⭐ prefix sums + DP (2) → **33 / 33** · re-solve every 🔁 · [P1 ALB log analyser](practice/p1-alb-log-analyser.md) | Design 3 [prerequisites](system-design/designs/README.md#prerequisites-per-design) | Practice tests | |
| 12 | 15 – 21 Feb | Argo CD demo: External Secrets (with a local secret backend) + README with a diagram · [Linux drill](practice/linux-networking-drills.md) D4: disk, files | 3 timed problems (weak topics) · [P2 rate limiter](practice/p2-rate-limiter.md) | **Design 3: distributed rate limiter** | Mock exam 1 + review | **B** |
| 13 | 22 – 28 Feb | — | 2–3 timed problems · mock 2 (system design) · [Linux drill](practice/linux-networking-drills.md) D5: tracing a process | **Design 8: multi-region payments API**, built on the week 6 DR session (generic, no employer details) | Mock exams 2–3 (~6 h) | Exam go/no-go ↓ |
| 14 | 1 – 7 Mar | — | 3 timed problems · mock 3 (full loop: coding + design) · [Linux drill](practice/linux-networking-drills.md) D6: reachability | — | 🎓 **CKA exam** | **C** |
| 15 | 8 – 14 Mar | [Ex 2 ELB 5xx investigator](phase-1/02-elb-5xx-investigator.md), slim: pure "decide" functions (ranking, peak detection) + tests | 3 timed problems · [Linux drill](practice/linux-networking-drills.md) D7: DNS, TLS, packets | Design 9 [prerequisites](system-design/designs/README.md#prerequisites-per-design) | | |
| 16 | 15 – 21 Mar | [Ex 3 Bash](phase-1/03-bash.md) | 3 timed problems | **Design 9: metrics / SLO platform** (SLOs, error budgets, burn-rate alerts) · Design 10 [prerequisites](system-design/designs/README.md#prerequisites-per-design) (~1.5 h) | | |
| 17 | 22 – 28 Mar | Ex 3 (finish) → **Ex 3 done** | 3 timed problems | **Design 10: CI/CD + developer platform** | | **D** |
| 18–19 | 29 Mar – 11 Apr | **Blog #1:** zero-downtime EKS upgrade runbook · buffer: anything that slipped. If there's time: [Ex 4 Git drills](phase-1/04-git.md), [P3 `@retry`](practice/p3-retry-decorator.md) | 3 timed problems a week · redo the drill prompts cold | Light: re-read designs 1–3 and 8–10 | | **E** |

**Checkpoints:**

| | Date | Check | If it's not working |
|---|---|---|---|
| **R** | Sun 17 Jan | Every tool on the CV rated 🟢 or 🟡 (none 🔴); architecture A1–A4 drawn from memory with every "what if it fails?" answered; both revision mocks done; LeetCode weeks 3–6 done (~38 / 66) and every ⭐ so far re-solved under time. **Decide:** keep CKA in the week of 1 Mar, or move it to late March | A tool still 🔴 → drop it from the CV or call it "basic". CKA moved → weeks 12–14 CKA slots go to Ex 2 slim and design 9, and the exam takes the week 18–19 buffer |
| **A** | Sun 31 Jan | Ex 1 merged; ⭐ 27 / 33; design 1 done; easy problems in < 20 min | Ex 1 takes week 10 too; Ex 5 Part A moves to week 15 (Ex 2 slim moves to the buffer) |
| **B** | Sun 21 Feb | Ex 1 and Ex 5 A merged; Argo CD demo runs; ⭐ 33 / 33 and every 🔁 re-solved under time (easy 20 min, medium 35 min); designs 1–3 done; CKA mock exam 1 taken | Cut the demo to app-of-apps only; External Secrets moves to month 5 |
| — | Sun 28 Feb | CKA mock exams passing comfortably? | No → reschedule the exam by 1–2 weeks (check the booking's reschedule deadline) and repeat week 13 |
| **C** | Sun 7 Mar | 🎓 CKA passed; designs 1–3 and 8 done; 3 mocks | Not passed → retake within the next 2–3 weeks (weeks 18–19 buffer) |
| **D** | Sun 28 Mar | Ex 2 slim and Ex 3 merged; designs 9–10 done | Ex 3 not merged → finish it in weeks 18–19 |
| **E** | Sun 11 Apr | Everything above done; any drill prompt ("the site is slow", "host A can't reach host B") to a likely cause in 10 min, out loud; easy LeetCode reliably and some mediums without AI; you can explain every line in the repo | Carry what's left into month 5 |

Rules that keep it moving: in system design, **skip the reading, never the exercise**. In LeetCode, follow the
25-minute rule in [leetcode-log.md](leetcode-log.md). Week 5 is New Year, so its revision load is lighter; weeks
18–19 are the buffer for anything that slips.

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
