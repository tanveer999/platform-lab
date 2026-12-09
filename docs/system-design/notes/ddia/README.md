# DDIA chapter notes

*Designing Data-Intensive Applications* (Kleppmann), 1st-edition chapter numbers.
One file per chapter, written **after** reading, in your own words. When to read each chapter: [timeline](../../../timeline.md).

## Chapters

Create the file when you start the chapter, then turn its name in the table into a link.

| Ch | Title | Depth | File | Feeds prerequisite | Done |
|---|---|---|---|---|---|
| 1 | Reliable, Scalable, and Maintainable Applications | Read | [`ch01-reliability-scalability.md`](ch01-reliability-scalability.md) | (framing for all designs) | ☐ |
| 2 | Data Models and Query Languages | Skim | `ch02-data-models.md` | SQL vs NoSQL | ☐ |
| 3 | Storage and Retrieval | Read | `ch03-storage-retrieval.md` | Indexes, caching | ☐ |
| 4 | Encoding and Evolution | Skim | `ch04-encoding.md` | | ☐ |
| 5 | Replication | Read | `ch05-replication.md` | Replication | ☐ |
| 6 | Partitioning | Read | `ch06-partitioning.md` | Partitioning / sharding | ☐ |
| 7 | Transactions | Read | `ch07-transactions.md` | Transactions and isolation | ☐ |
| 8 | The Trouble with Distributed Systems | Read | `ch08-distributed-trouble.md` | Timeouts, retries | ☐ |
| 9 | Consistency and Consensus | Read | `ch09-consistency-consensus.md` | CAP / PACELC | ☐ |
| 10 | Batch Processing | Skim | `ch10-batch.md` | | ☐ |
| 11 | Stream Processing | Skim | `ch11-stream.md` | Queues vs streams | ☐ |
| 12 | The Future of Data Systems | Skim | `ch12-future.md` | | ☐ |

Tick **Done** when you can explain the chapter's key ideas without notes, the same rule as the prerequisites.
Skimmed chapters only need the first two sections of the template.

## Template for each chapter file

```markdown
# DDIA ch N: <title>

## Key ideas (3–5 bullets, my own words)
-

## Terms I can now define
- **term**: one-line definition

## Where I've seen this at work / in AWS
- e.g. RDS read replica lag = async replication (ch 5)

## How it changes a design decision
- "Because of X, in a design I would choose Y over Z."

## Still unclear
-
```
