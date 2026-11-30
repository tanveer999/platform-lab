# NN: <System name>

_Date: YYYY-MM-DD · First draft time: __ min · Status: Draft | Critiqued | Revised_

Keep the first draft to **one page** (plus a diagram). Write notes, not essays.

## 1. Requirements
**Functional:**
- 

**Non-functional:** scale, latency (p99), availability target, RTO/RPO, data residency / compliance, budget
- 

**Out of scope:**
- 

**Assumptions:**
- 

## 2. Estimates
| | Average | Peak |
|---|---|---|
| Requests/s (read / write) | | |
| Storage (per day / total with retention + replication) | | |
| Bandwidth | | |

## 3. API / interfaces
```
```

## 4. High-level design
<!-- Diagram: Mermaid (renders on GitHub) or a linked image. Show the failure path, not only the happy path. -->
```mermaid
flowchart LR
  client --> lb[Load balancer] --> svc[Service] --> db[(Database)]
```

Data flow in 3–5 steps:
1. 

## 5. Deep dive
The 1–2 hardest parts: data model, the scaling bottleneck, the consistency choice.

### Key decisions and trade-offs
| Decision | Chose | Over | Because | Cost / what we give up |
|---|---|---|---|---|
| | | | | |

## 6. SRE lens
- **Failure modes and blast radius:** what fails, what users see, how it recovers
- **SLOs and alerts:** SLIs, targets, which alert pages someone
- **Capacity and scaling:** what scales, on which signal, what breaks first at 10×
- **Deploy and rollback:** how changes ship safely
- **Cost:** the big cost drivers and one way to cut them

## 7. Next steps / open questions
- 

---

## Revision notes (after critique)
| Critique point | What I changed | Why |
|---|---|---|
| | | |
