[Roadmap](../README.md) · [Capstone](../CAPSTONE.md)

# 06 / Agents and tool calling

**Days 36–45 · 20 hours**

Build a bounded investigation loop for cloud inventory.

![Tool authorization and evidence paths](../diagrams/decision.svg)

## Daily technical syllabus

| Day | Focus |
| --- | --- |
| 36 | Tool contracts |
| 37 | Intent and scope resolution |
| 38 | Planning and decomposition |
| 39 | Action and observation loop |
| 40 | Session state |
| 41 | Persistent memory and retention |
| 42 | Retries and idempotency |
| 43 | Human review boundaries |
| 44 | Step, time and token budgets |
| 45 | Replay and failure analysis |

## Applied lab

Connect the router to simulated EC2, IAM and CloudWatch tools. Let observations determine the next read.

## Acceptance check

Stop after five calls. Report incomplete coverage on timeout. Deny any proposed write.

## Portfolio deliverable

**Agent trace with stop reasons.** Include inputs, expected and observed behavior, one failure case and the design decision it informed.

[Previous phase](phase-05.md) · [Next phase](phase-07.md)
