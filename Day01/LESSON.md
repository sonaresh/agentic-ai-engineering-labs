# Day 1 · Agentic AI engineering fundamentals

[Course roadmap](../README.md) · [Quick lab guide](README.md) · [Python source](day01_agent.py)

**Two-hour lesson** · 30 minutes on AI concepts, 25 on agent design, 45 in Python and 20 on review.

Imagine asking an assistant, “Which EBS volumes have encryption disabled?” To answer correctly, it must understand the question, retrieve the right inventory and calculate the result. Which of those tasks should a language model handle?

By the end of this lesson you should be able to explain how a language model generates text, trace an agent's decisions, separate model output from verified evidence and test a controller against ambiguous requests.

## 1. From rules to learning

Artificial intelligence (AI) covers systems that perform tasks such as perception, reasoning, planning and language understanding. Some systems use explicit rules. Others learn from examples. Many combine both.

Consider a login alert.

```python
failed_attempts = 15
if failed_attempts > 10:
    print("Review login activity")
```

The threshold is easy to audit. Ten failures produce no alert. Eleven do. A learned model could also consider the device, time and location. It might flag an unusual session after three attempts. An analyst still needs evidence to decide whether the session was malicious.

| Concept | What it does | Cloud example |
| --- | --- | --- |
| AI | Solves tasks involving reasoning or perception | Plan an incident investigation |
| Machine learning (ML) | Learns patterns from data | Estimate incident priority |
| Deep learning | Uses multilayer neural networks | Learn representations of log messages |
| Generative AI | Produces new content | Draft an incident summary |
| Large language model (LLM) | Models sequences of language tokens | Interpret an operator's question |
| Agentic system | Chooses actions and adapts to results | Decide which metric to inspect next |

Deep learning is a branch of ML. Generative AI describes a capability. An agent is a system design that can combine a model, ordinary code and external tools.

## 2. Three ways to learn

| Approach | Training signal | Example | Common techniques |
| --- | --- | --- | --- |
| Supervised | Known outcomes | Predict severity from previously reviewed incidents | Logistic regression, random forests |
| Unsupervised | Structure in unlabeled examples | Group accounts with similar API activity | K-means, DBSCAN |
| Reinforcement | Rewards from interactions over time | Learn a scaling strategy in a simulator | Policy learning, Q-learning |

**Supervised learning.** Each training row has features and a label. For example, a row might contain 35 login failures, an unfamiliar device and the label “review required.” Test on later incidents the model never saw during training. Including the analyst's final decision in the input would give away the answer.

**Unsupervised learning.** An account that suddenly calls a new region may be unusual because of a planned migration. Anomaly scores help prioritize review. They cannot establish intent.

**Reinforcement learning.** A controller takes an action, observes the next state and receives a reward. In a simulation, saving money might earn 10 points while an outage costs 100. A poorly designed reward can encourage the wrong behavior. A deployed LLM agent can use a pretrained model without training it during each investigation.

## 3. Deep learning and neural networks

A neuron combines input values, adds a bias and applies an activation function.

$$y = f(w_1x_1 + w_2x_2 + b)$$

If the inputs are 2 and 3, the weights are 0.5 and 2, and the bias is −1, the weighted sum is 6. A ReLU activation returns the larger of zero and the sum, so the output is 6. This value is an intermediate feature, not a probability.

During training, a loss function measures error. Backpropagation computes how each parameter affects that loss. An optimizer updates the parameters. Stacking layers lets later layers combine features learned earlier.

| Architecture | Typical application |
| --- | --- |
| Feedforward network | Predict a value from a fixed set of features |
| Convolutional network | Recognize local patterns in images |
| Recurrent network or LSTM | Process sequential observations |
| Autoencoder | Compress and reconstruct inputs |
| Transformer | Use attention to relate tokens across a sequence |

## 4. Generative AI and evidence

A model can draft Terraform, explain a policy or summarize logs you provide. If you ask for the number of unencrypted volumes in an account it cannot access, a credible response must acknowledge the missing inventory. A precise count without supporting data is a warning sign.

**Exercise.** Compare “How do I count unencrypted volumes?” with “How many are in this account right now?” The first asks for a method. The second requires current evidence, a defined account and region, and a successful query.

## 5. How an LLM generates text

```mermaid
flowchart TD
    A["Prompt"] --> B["Tokenize and embed"]
    B --> C["Transformer layers"]
    C --> D["Next-token probabilities"]
    D --> E["Select a token"]
    E --> F{"Stop condition met?"}
    F -->|No| G["Append token to context"]
    G --> C
    F -->|Yes| H["Return output"]
```

A **token** can be a word, part of a word or punctuation. An **embedding** represents a token as a vector. Positional information helps the model distinguish order. **Self-attention** lets each position combine information from relevant positions. In a causal language model, each position can attend to itself and earlier tokens.

For the prompt “The volume is”, imagine the next token has a 55% chance of being “ encrypted”, 30% of being “ available” and 15% for all other possibilities. These invented probabilities describe text continuation. They say nothing about the actual volume.

| Term | Practical meaning |
| --- | --- |
| Parameters | Learned values, including weights and biases |
| Context window | Token budget available to the model for a request and its continuation |
| Temperature | Adjusts how concentrated the sampling distribution is |
| Hallucination | A plausible claim that is unsupported or incorrect |
| Pretraining | Learn broad capabilities by updating weights on a large dataset |
| Fine-tuning | Adapt a pretrained model by updating weights or adapters |
| Inference | Use the trained model to generate an output |

Running a downloaded model in Ollama is inference. Adding an inventory to the prompt changes the context for that request. It does not retrain the model.

## 6. From chatbot to agent

A chatbot can suggest investigation steps. An agent can choose which authorized step to take next based on what it observes.

```mermaid
flowchart TD
    A["Goal and scope"] --> B["Choose next step"]
    B --> C{"Enough evidence?"}
    C -->|Yes| D["Report evidence and uncertainty"]
    C -->|No| E{"Within permissions and budget?"}
    E -->|No| F["Stop and explain the gap"]
    E -->|Yes| G["Execute validated tool"]
    G --> H["Record observation"]
    H --> B
```

**Incident walkthrough.** A production application is slow. The following observations are fictional.

| Observation | Next decision |
| --- | --- |
| Load balancer response time is 4.5 seconds | Compare application and database metrics over the same interval |
| EC2 CPU is 38% and database CPU is 96% | Inspect database waits and connection utilization |
| Connections are 98% utilized | Compare pool settings, slow queries and historical baselines |
| A release occurred 25 minutes earlier | Check whether latency began after the release and which services changed |

Connection saturation is a hypothesis. A timeline alone cannot prove that the deployment caused it. A useful report lists the evidence, alternative explanations and the next check.

## 7. Eight components of an agent

| Component | Responsibility | Example |
| --- | --- | --- |
| Model | Interpret intent and propose an action | Select an inventory tool |
| Instructions | Define objectives and reporting expectations | State missing evidence explicitly |
| Tools | Perform bounded operations | List volumes in one region |
| Memory and state | Track observations and progress | Record regions already queried |
| Planning | Choose the next useful step | Retry a transient failure within limits |
| Orchestration | Execute the workflow | Stop after five tool calls |
| Guardrails | Enforce constraints independently of model output | Reject out-of-scope accounts |
| Observability | Make behavior reviewable | Record tool name, outcome and duration |

In an enterprise application, authenticate the caller before starting the workflow. Check every tool request against the caller's scope. Treat retrieved logs and documents as data. Keep write operations behind separate permissions and approval controls.

## 8. Trace a tool call

For “Find unencrypted EBS volumes in us-east-1,” a model might propose this application-defined request.

```json
{
  "name": "list_ebs_volumes",
  "arguments": {"region": "us-east-1", "encrypted": false}
}
```

The controller checks the tool name, argument types, account and permitted regions. A real AWS adapter would query the authorized account, collect every page and return the fields needed for the report. The local exercise uses fictional records instead.

| Tool outcome | Correct reporting behavior |
| --- | --- |
| Complete response with two matches | Report both IDs and the measured total |
| Complete response with no matches | Report zero within the queried scope |
| Access denied | State that the inventory could not be checked |
| A later page fails | Label the result incomplete and identify missing coverage |

An empty result and an unavailable result have different meanings. Never turn a failed query into an all-clear report.

## 9. Choosing between automation and agents

Use ordinary code for fixed schedules, exact arithmetic and policy checks. Use a model where language or uncertain evidence affects the next decision. Combine them when an operator asks a question in natural language and expects a reproducible number.

For this lab, a future model could interpret “disks with encryption disabled.” Python should still filter records and sum storage. That separation makes the result independently testable.

## 10. Hands-on lab

Use Python 3.10 or later. The [complete script](day01_agent.py) runs locally with the standard library. No credentials, AWS account, Ollama installation or paid API are needed.

Open PowerShell at the repository root.

```powershell
python --version
python .\Day01\day01_agent.py
```

Enter `Find all unencrypted EBS volumes` at the prompt.

```text
AWS SECURITY REPORT
Unencrypted volumes: 2
vol-002 | 200 GiB
vol-003 | 500 GiB
Total affected storage: 700 GiB
```

### Read the implementation

```python
"""Local, keyword-based simulation using fictional EBS volumes."""


def get_volumes():
    return [
        {"id": "vol-001", "encrypted": True, "size": 100},
        {"id": "vol-002", "encrypted": False, "size": 200},
        {"id": "vol-003", "encrypted": False, "size": 500},
        {"id": "vol-004", "encrypted": True, "size": 150},
    ]


def find_unencrypted_volumes(inventory):
    return [volume for volume in inventory if not volume["encrypted"]]


def generate_report(findings):
    print("AWS SECURITY REPORT")
    print(f"Unencrypted volumes: {len(findings)}")
    for volume in findings:
        print(f"{volume['id']} | {volume['size']} GiB")
    total = sum(volume["size"] for volume in findings)
    print(f"Total affected storage: {total} GiB")


def run_agent(request):
    if "unencrypted" in request.lower():
        generate_report(find_unencrypted_volumes(get_volumes()))
    else:
        print("Unsupported request")


if __name__ == "__main__":
    run_agent(input("Ask your AWS agent: "))
```

| Function | What to inspect |
| --- | --- |
| get_volumes | Returns four fictional dictionaries. Each record has an ID, encryption flag and size in GiB. |
| find_unencrypted_volumes | Keeps records whose Boolean encryption flag is false. |
| generate_report | Counts the matches and sums only their sizes. |
| run_agent | Converts the request to lowercase and checks for one keyword. |
| Entry point | Reads a question only when the file is executed directly. |

The controller follows a fixed path. It has no LLM, adaptive planning or retry loop. This makes it a baseline for measuring later improvements.

### Run three tests

Restart the script for each request.

| Request | Actual behavior | Interpretation |
| --- | --- | --- |
| Find all unencrypted EBS volumes | Two matches, 700 GiB | Correct for this dataset |
| Which EBS disks have encryption disabled? | Unsupported request | False negative because the keyword is missing |
| Show unencrypted S3 buckets | Returns EBS volumes | False positive because resource type is ignored |

The third result is particularly important. The arithmetic is accurate but answers the wrong question.

## 11. Interview practice

**1. How do generative and agentic AI differ?** Generative models produce content. An agent can use generated decisions to choose tools and adapt to their results.

**2. Is an LLM an agent?** A language model can supply decisions. The surrounding application manages execution, observations and stopping conditions.

**3. How does an LLM access AWS?** The application validates a proposed tool call and runs it using scoped credentials. The model receives the relevant result.

**4. Does building an agent require model training?** A pretrained model can select tools from their descriptions and the current context.

**5. What is a hallucination?** A plausible but unsupported or incorrect output, such as an invented inventory count.

**6. How does retrieval-augmented generation (RAG) relate to agents?** RAG supplies retrieved evidence for generation. An agent can decide when to retrieve information and whether further evidence is needed.

**7. How would you limit operational risk?** Give tools narrow permissions, validate arguments, cap execution, record outcomes and require approval for consequential changes.

## 12. Knowledge check

Answer before opening the key. Aim for 10 out of 12.

1. How are AI, ML and deep learning related?
2. What distinguishes the three learning approaches?
3. What does a neural network layer do?
4. What do weights and biases control?
5. What does attention contribute to a Transformer?
6. Why can a word take several tokens?
7. What changes during training that usually stays fixed during inference?
8. Why is an invented AWS inventory count a hallucination?
9. Name the eight agent components in this lesson.
10. Who executes an AWS API call?
11. Why does the Day 1 script fail on a paraphrase?
12. Why should authorization happen outside the model?

<details>
<summary>Check your answers</summary>

1. AI is the broad field. ML learns patterns from data. Deep learning uses multilayer neural networks within ML.
2. Supervised learning uses labels, unsupervised learning finds structure, and reinforcement learning uses rewards over time.
3. A layer transforms input features into another representation.
4. Weights scale inputs and biases shift the weighted sum.
5. Attention combines information from relevant positions in context.
6. A tokenizer can split a word into smaller vocabulary units.
7. Learned parameters.
8. The model lacks evidence for the claimed observation.
9. Model, instructions, tools, memory and state, planning, orchestration, guardrails and observability.
10. The authorized application tool executes the request.
11. The controller checks for one literal keyword.
12. A model can propose invalid actions. Independent checks enforce the caller's permissions even if the model makes a mistake.

</details>

## 13. Practical assignment

Add three operations while preserving the original query. Then fix the S3 false positive. Test each case independently.

| Test | Expected result |
| --- | --- |
| List encrypted EBS volumes | vol-001 and vol-004 |
| Find volumes strictly larger than 150 GiB | vol-002 and vol-003 |
| Calculate total storage | 950 GiB |
| List unencrypted EBS volumes | vol-002 and vol-003, totaling 700 GiB |
| Show unencrypted S3 buckets | Unsupported request |

**Hint.** The word `encrypted` is also part of `unencrypted`. Compare whole words and validate the resource type before choosing an operation. Check that a volume of exactly 150 GiB is excluded from the strict size filter.

**Day 2 preview.** Explore tokenization, attention and local inference with Ollama. Keep these test cases so you can measure whether a model improves request handling.
