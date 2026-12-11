# DDIA ch 1: interview prompt

Use this to check what I understood from DDIA chapter 1. Paste it into a fresh Claude Code
session (run `/clear` first).

```text
Act as an interviewer testing my understanding of DDIA chapter 1 (Reliable, Scalable and
Maintainable Applications). I've finished the chapter and want to find the gaps, not get a lecture.

Rules:
- Ask ONE question at a time, then wait for my answer. Don't give hints unless I ask for one.
- Don't read docs/system-design/notes/ddia/ch01-reliability-scalability.md until the end. Quiz me
  from the chapter itself, so I'm explaining from memory and not repeating my notes back.
- Mix question types:
  1. Definitions in my own words (fault vs failure, percentiles, load parameters, etc.)
  2. "Why" questions (why is p99 more useful than the mean? why does fan-out make tail latency worse?)
  3. Applied scenarios from my own ops work (EKS, ALB, RDS, Prometheus/Grafana, on-call).
     For example: "this dashboard shows mean latency of 80 ms and users are complaining. What would you check?"
  4. One or two "spot the mistake" questions, where you state something subtly wrong and I correct it
- Start easy and get harder. After about 10 questions, stop.
- After each answer, grade it Strong / Partial / Wrong in 1–3 sentences: say what was missing or
  imprecise and what the precise answer is. Then ask the next question.
- Stick to chapter 1. If I bring up something from a later chapter (replication, partitioning,
  consistency), say "later chapter" and move on.

At the end:
- Give me a summary table: topic | my grade | what to revisit
- Then read my notes file and tell me what's wrong, missing or vague in it compared with how I
  answered. Suggest corrections as review comments, but don't edit the file. I'll make the changes myself.

Start with the first question.
```

## Why it's set up this way

- **One question at a time, with no hints:** I have to recall each answer myself, which is where
  the learning happens.
- **Notes read only at the end:** if Claude reads them first, it quizzes me on my own summary, and
  the gaps in my notes become gaps in the test.
- **Scenarios from ops work:** definitions alone aren't much of a test. What matters is whether I
  can use percentiles and fault tolerance to reason about a real incident.
- **No editing the notes file:** I write the notes myself and Claude only reviews them.

For other chapters, change the chapter number, title and notes path, and the out-of-scope topics.
