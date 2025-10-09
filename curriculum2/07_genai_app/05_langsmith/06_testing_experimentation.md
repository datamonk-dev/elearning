# Testing and Experimentation in LangSmith

## Objective

In this lesson, you’ll learn how to use **LangSmith** to test and experiment with your LLM apps.

We’ll cover:

- Comparing **LLM versions** and **prompt variants**  
- Running **structured experiments**  
- Tracking **cost-performance tradeoffs**

---

### Why Testing and Experimentation Matter

When you build an AI app, small changes — like switching a model or rewording a prompt — can **drastically affect performance**.  
LangSmith helps you **measure, compare, and improve** these changes scientifically.

Instead of guessing, you’ll **experiment** and **visualize results**.

---

### Example Project Setup

Let’s create a small example that:
- Runs two prompt versions on two different models
- Logs results to **LangSmith**
- Helps us compare accuracy, latency, and cost

---

#### Step 1: Prerequisites

Make sure you’ve installed:

```bash
pip install langchain langchain_openai python-dotenv

and created a `.env` file with:

```bash
OPENROUTER_API_KEY=your_openrouter_key
LANGCHAIN_API_KEY=your_langsmith_key
LANGCHAIN_PROJECT=testing-and-experimentation
LANGCHAIN_TRACING_V2=true
```

---

#### Step 2: Import Libraries

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.smith import RunEvalConfig, run_on_dataset
```

**Explanation:**

* `os` and `dotenv` → Load environment variables from `.env` file.
* `ChatOpenAI` → To call models (via OpenRouter).
* `PromptTemplate` → To define reusable prompts.
* `RunEvalConfig` and `run_on_dataset` → Special LangSmith functions for running and comparing experiments.

---

#### Step 3: Load Environment Variables

```python
load_dotenv()
```

This line loads your `.env` file into the Python environment — so you don’t have to hardcode your API keys.

---

#### Step 4: Define Prompt Variants

```python
prompt_v1 = PromptTemplate.from_template("Explain {topic} in one simple paragraph.")
prompt_v2 = PromptTemplate.from_template("Teach me about {topic} as if I’m 10 years old.")
```

**Explanation:**

* Here we’re testing **two prompt styles**.
* `prompt_v1` → concise and professional.
* `prompt_v2` → more friendly and simplified.

---

#### Step 5: Define Model Variants

```python
model_1 = ChatOpenAI(
    model="gpt-4o-mini",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    temperature=0.3
)

model_2 = ChatOpenAI(
    model="mistralai/mixtral-8x7b",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    temperature=0.3
)
```

**Explanation:**

* We define two models from OpenRouter.
* Both use the same base URL (`openrouter.ai/api/v1`).
* Later we’ll compare their **output quality**, **response speed**, and **cost**.

---

#### Step 6: Run a Simple Comparison

```python
topics = ["quantum computing", "machine learning", "LangSmith"]

for topic in topics:
    print(f"\n🔹 Topic: {topic}")
    
    v1_result = model_1.invoke(prompt_v1.format(topic=topic))
    v2_result = model_2.invoke(prompt_v2.format(topic=topic))

    print("GPT-4o-mini:", v1_result.content[:150], "...")
    print("Mixtral:", v2_result.content[:150], "...")
```

**Explanation:**

* Loop over a few topics.
* Each iteration:

  * Fills the prompt with the topic.
  * Sends it to both models.
  * Prints the first part of their answers.

You can see **how different prompts and models behave**.

---

#### Step 7: Add LangSmith Evaluation (Optional but Powerful)

LangSmith lets you **log these runs** and **evaluate them** automatically.

Here’s how:

```python
eval_config = RunEvalConfig(
    evaluators=["qa", "criteria"],
    criteria={"helpfulness": "Is the response clear and useful?"}
)

run_on_dataset(
    client=None,  # uses default LangSmith API connection
    dataset_name="testing-experiment-dataset",
    llm_or_chain_factory=lambda: model_1,
    evaluation=eval_config
)
```

**Explanation:**

* `RunEvalConfig` defines how we want to evaluate — either using built-in QA or custom criteria.
* `run_on_dataset` takes a dataset (like sample questions) and runs your model on them automatically.
* LangSmith visualizes results for each sample in your dashboard.

---

#### Step 8: Track Cost and Latency in LangGraph

Once you’ve run the experiments:

1. Go to [LangSmith Dashboard](https://smith.langchain.com)
2. Open your project → **testing-and-experimentation**
3. Explore:

   * **Prompt comparisons**
   * **Model performance**
   * **Cost per run**
   * **Latency statistics**

---

## What You’ll Learn

- How to **compare multiple prompts** and models
- How to **automate evaluation** using LangSmith
- How to **view and analyze metrics** (cost, speed, clarity)
- How to **improve prompts systematically**

---

## Key Takeaways

| Concept                       | Description                                               |
| ----------------------------- | --------------------------------------------------------- |
| **Prompt Variants**           | Try different wording styles to see which performs better |
| **Model Versions**            | Compare newer vs. older models using OpenRouter           |
| **LangSmith Evaluation**      | Automates testing with scoring and metrics                |
| **Experimentation Dashboard** | Visualizes prompt and model performance                   |
| **Cost-Performance Tradeoff** | Understand which setup gives the best value               |

---

### Example Observation:

> Mixtral was cheaper but produced longer answers.
> GPT-4o-mini was faster and more concise.
> Prompt 2 performed better for simpler topics.

---

## Conclusion

LangSmith isn’t just for tracing — it’s also your **AI lab** for running structured, repeatable, and visual experiments.
This helps you **improve models faster** and make **data-driven prompt decisions**.


### Submission Guidelines

#### GitHub Submission

* **Your Task:** Create your own experiment where you:

    1. Compare **two models** (any OpenRouter models)
    2. Use **two prompt styles**
    3. Log results to **LangSmith**
    4. Analyze results in the dashboard

#### Submission:

* `experiment.py` file
* Screenshot of LangSmith dashboard showing comparison
* Short note (2–3 lines) about what you observed
* If you face issues or errors → upload a **screenshot of the error logs** in the image upload section instead.