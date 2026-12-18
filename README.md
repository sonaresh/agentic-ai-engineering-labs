# Agentic AI Engineering Labs

**[Read the complete Day 1 lesson](Day01/LESSON.md)**

A 90-day learning project exploring how AI agents investigate cloud operations and security questions. The first lab uses simulated AWS data so anyone with Python can reproduce the findings.

## Start here

Run this command from the repository root with Python 3.10 or later.

```powershell
python Day01/day01_agent.py
```

Enter `Find all unencrypted EBS volumes`. You should see two volumes totaling 700 GiB. No AWS account, API key or package installation is needed.

[Day 1 lab guide](Day01/README.md) · [Python source](Day01/day01_agent.py)

## Roadmap

Only Day 1 is included so far. The remaining labs are planned.

| Days | Focus | Goal |
| --- | --- | --- |
| 1–12 | AI fundamentals and Python | Build a local assistant |
| 13–25 | LLMs, prompts and embeddings | Search technical documents by meaning |
| 26–35 | Retrieval-augmented generation | Answer questions with citations |
| 36–55 | Tool calling and LangGraph | Investigate incidents with a stateful agent |
| 56–69 | MCP and multi-agent workflows | Coordinate specialized tools and agents |
| 70–83 | Amazon Bedrock, AgentCore and evaluation | Measure reliability and enforce access controls |
| 84–90 | Capstone | Build a cloud security investigation assistant |

## Design question

Which decisions benefit from a model? Day 1 establishes a baseline. Python can calculate storage exactly, but a keyword check misses common paraphrases. Future labs will test whether a model can choose the correct tool while Python continues to calculate and verify the result.

## Contributing a lab

Use a numbered folder such as `Day02`. Include a README with the goal, run command, expected output and one failure case. Use synthetic examples and keep credentials, customer data and live logs out of Git.
