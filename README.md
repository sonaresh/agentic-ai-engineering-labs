# Agentic AI Engineering Roadmap

**90 days · 12 phases · 180 planned hours**  
Platform engineering / Cloud infrastructure / Cloud security

Build an assistant that investigates a failed Kubernetes rollout, checks related cloud findings and drafts an evidence-backed change request. Start with four simulated EBS volumes. Finish by defending the design, permissions and operating cost in an architecture review.

[Day 1 complete lesson](Day01/LESSON.md) · [Lab guide](Day01/README.md) · [Python source](Day01/day01_agent.py) · [Capstone brief](CAPSTONE.md)

## Complete technical syllabus

Select any phase for its daily plan, lab, acceptance check and portfolio deliverable. Day 1 includes runnable code. Days 2–90 are a planned curriculum.

| Phase | Days | Technical syllabus | Portfolio evidence |
| --- | --- | --- | --- |
| 01 | 1–5 | [AI foundations](syllabus/phase-01.md) | Intent test matrix |
| 02 | 6–12 | [Python for AI engineering](syllabus/phase-02.md) | Inventory API and automated tests |
| 03 | 13–19 | [LLMs and structured outputs](syllabus/phase-03.md) | Versioned prompt and routing scorecard |
| 04 | 20–25 | [Embeddings and vector search](syllabus/phase-04.md) | Search benchmark and index design |
| 05 | 26–35 | [Retrieval-augmented generation](syllabus/phase-05.md) | Cited answers and retrieval evaluation |
| 06 | 36–45 | [Agents and tool calling](syllabus/phase-06.md) | Agent trace with stop reasons |
| 07 | 46–55 | [LangChain and LangGraph](syllabus/phase-07.md) | Incident graph and replay test |
| 08 | 56–62 | [Model Context Protocol](syllabus/phase-08.md) | MCP server contract and test client |
| 09 | 63–69 | [Multi-agent systems](syllabus/phase-09.md) | Architecture decision record |
| 10 | 70–76 | [Amazon Bedrock and AgentCore](syllabus/phase-10.md) | Deployment plan and permissions matrix |
| 11 | 77–83 | [Security, evaluation and observability](syllabus/phase-11.md) | CI evaluation report and trace sample |
| 12 | 84–90 | [Enterprise capstone](syllabus/phase-12.md) | Recorded demo, architecture review and scorecard |

## How the project develops

![Course progression](diagrams/progress.svg)

Use each two-hour session for 25 minutes of concepts, 75 minutes of implementation and 20 minutes of testing and notes.

| Review | What you should be ready to demonstrate |
| --- | --- |
| Day 30 | Retrieve an EKS runbook and explain why it ranked above another document. |
| Day 60 | Resume an investigation and call a local MCP tool with a validated request. |
| Day 90 | Defend a scoped agent design using failure tests, evidence coverage, response time and cost. |

## Target architecture

![Cloud investigation assistant](diagrams/platform.svg)

The model proposes an operation. Application code checks identity and scope, then executes a permitted read. Python calculates totals. A separate change process handles approved remediation.

## Start locally

Run from the repository root with Python 3.10 or later.

```powershell
python Day01/day01_agent.py
```

Enter `Find all unencrypted EBS volumes`. Expect two matches totaling 700 GiB. Day 1 needs no cloud account or API key.

Use fictional fixtures in public commits. Keep credentials, customer details, internal hostnames and live logs outside the repository.
