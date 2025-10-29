# Evaluation in LangSmith

## Objective

In this lesson, you’ll learn how to **evaluate LLM applications** in LangSmith using both **automated tools** and **human feedback**.

🔹 Built-in evaluation features  
🔹 Human-in-the-Loop (HITL) evaluation  
🔹 Creating and running evaluation datasets  

---

### Why Evaluation Matters

When you build an LLM-powered app, you need to know **how good your responses are** — not just that the code runs.

Evaluation helps you:
- Detect poor or inconsistent outputs  
- Measure **accuracy**, **clarity**, or **helpfulness**  
- Compare different prompt or model versions objectively  

LangSmith makes this process **automatic, visual, and repeatable**.

---

### Step 1: Setup and Imports

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.smith import RunEvalConfig, run_on_dataset
```

**Explanation:**

* `ChatOpenAI` → connects to OpenRouter models.
* `RunEvalConfig` → defines what kind of evaluation you want (built-in or custom).
* `run_on_dataset` → runs your evaluation tests automatically and logs them to LangSmith.

---

### Step 2: Environment Setup

```python
load_dotenv()
```

and in your `.env` file:

```bash
OPENROUTER_API_KEY=your_openrouter_key
LANGCHAIN_API_KEY=your_langsmith_key
LANGCHAIN_PROJECT=evaluation-demo
LANGCHAIN_TRACING_V2=true
```

This connects your runs to LangSmith and ensures your experiments are traced properly.

---

### Step 3: Create a Model to Evaluate

```python
llm = ChatOpenAI(
    model="gpt-4o-mini",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    temperature=0
)
```

This defines a model using **OpenRouter**.
You can switch to any other model (like Mixtral, Claude, or Gemini) for comparison later.

---

### Step 4: Create an Evaluation Dataset

LangSmith allows you to **create datasets** that contain example inputs and expected outputs.
You can do this:

1. In the **LangSmith UI** → “Datasets” → “Create new dataset”
2. Or via Python code:

```python
from langchain.smith import Client
client = Client()

dataset = client.create_dataset(
    dataset_name="evaluation-dataset",
    description="Small dataset for evaluating LLM explanations."
)

client.create_examples(
    inputs=[{"topic": "quantum computing"}, {"topic": "machine learning"}],
    outputs=[{"expected": "A simple explanation about quantum computing."},
             {"expected": "A simple explanation about machine learning."}],
    dataset_id=dataset.id
)
```

**Explanation:**

* You create a **dataset** that has inputs (questions or topics)
  and expected outputs (ideal answers).
* LangSmith uses this to **compare model outputs vs. ground truth**.

---

### Step 5: Define Built-in Evaluation Configuration

LangSmith provides **built-in evaluators** such as:

* `"qa"` → checks if answers match expected outputs
* `"criteria"` → uses specific quality measures you define

Example:

```python
eval_config = RunEvalConfig(
    evaluators=["qa", "criteria"],
    criteria={
        "helpfulness": "Is the answer clear and helpful?",
        "conciseness": "Is it short but complete?"
    }
)
```

**Explanation:**

* `qa` automatically measures similarity to your expected answer.
* `criteria` adds your **custom qualitative checks** (like helpfulness).

---

### Step 6: Run the Evaluation

```python
run_on_dataset(
    client=None,  # uses your default LangSmith connection
    dataset_name="evaluation-dataset",
    llm_or_chain_factory=lambda: llm,
    evaluation=eval_config,
)
```

**Explanation:**

* `run_on_dataset` automatically:

  * Takes each example in your dataset
  * Runs it through your LLM or chain
  * Compares output with expected answer
  * Logs metrics to LangSmith

After running this, open your **LangSmith Dashboard → Datasets → evaluation-dataset**
You’ll see performance scores for each example.

---

### Step 7: Human-in-the-Loop (HITL) Evaluation

Automated scores are useful — but sometimes **humans know best**.

You can use **Human-in-the-Loop (HITL)** evaluation for subjective checks:

* Which answer sounds more natural?
* Which is more polite or creative?

In LangSmith:

1. Go to **Evaluations → Add Evaluation → Human**
2. Choose dataset or model runs
3. Assign evaluators (yourself, teammates, or testers)
4. Label outputs manually (like / or score 1–5)

**Benefits:**

* Adds **qualitative human judgment**
* Helps tune prompts for real-world preferences
* Used for **A/B testing** between models or prompt versions

---

### Step 8: View Results in LangSmith Dashboard

Head to:
[https://smith.langchain.com](https://smith.langchain.com)

Under your project (`evaluation-demo`):

* Click **Evaluations**
* Select **evaluation-dataset**
* Explore:

  * Built-in QA scores
  * Criteria scores (helpfulness, conciseness)
  * Human evaluations (if added)
  * Compare performance between different model versions

---

## Example Output Summary

| Metric      | GPT-4o-mini | Mixtral | Notes                                 |
| ----------- | ----------- | ------- | ------------------------------------- |
| Helpfulness | 9/10        | 8/10    | GPT-4o-mini gave simpler examples     |
| Conciseness | 8/10        | 7/10    | Mixtral gave longer answers           |
| QA Match    | 0.92        | 0.88    | GPT-4o-mini closer to expected output |

---

## Submission Guidelines

#### GitHub Submission

* **Your Task:** Create your own **evaluation dataset** with at least 3 examples and:

    1. Run built-in QA evaluation
    2. Add one custom “criteria” check
    3. Perform at least one **human evaluation** in the dashboard

#### Submission

* Python script (`evaluation_demo.py`)
* Screenshot of your dataset and evaluation results
* Short note summarizing which model performed better and why

---

