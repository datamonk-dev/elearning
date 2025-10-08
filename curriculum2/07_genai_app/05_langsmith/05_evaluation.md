# Evaluation in LangSmith

### (Built-in Evaluation, Human-in-the-Loop, and Datasets)

You’ve built and traced LLM applications with LangSmith — now it’s time to **evaluate** them.

Just like you test your code to see if it works correctly, **evaluation** in LangSmith helps you **measure the quality** of your AI’s responses.

By the end of this lesson, you’ll know how to:

* Use **LangSmith’s built-in evaluation features**
* Perform **Human-in-the-Loop (HITL)** reviews
* Create and run **evaluation datasets** to test your LLM apps automatically

---

## Step 1: Why Evaluation Matters

Imagine you built an LLM app that answers questions about company policies.
You want to know:

* Are the answers **accurate**?
* Are they **clear** and **on-topic**?
* Do they **follow your style guidelines**?

That’s where LangSmith’s **evaluation tools** come in.
They help you **quantify** how well your app is performing — using both **AI evaluators** and **human feedback**.

---

## Step 2: Understanding the Evaluation Flow

When you evaluate an app in LangSmith, the process looks like this:

```
Your LLM App → Predictions → LangSmith Evaluator → Score or Feedback
```

There are **two types of evaluators**:

1. **Automatic Evaluators** (AI-based)
2. **Human Evaluators** (you or your team)

Let’s break each down.

---

## Step 3: Built-In (Automatic) Evaluation

LangSmith comes with **built-in evaluators** that can automatically compare your app’s outputs against **reference answers** or **desired behavior**.

Here’s the basic idea:

| Evaluator Type           | What It Checks                                               | Example                                           |
| ------------------------ | ------------------------------------------------------------ | ------------------------------------------------- |
| **Exact Match**          | Whether the model output exactly matches the expected answer | Useful for factual Q&A                            |
| **LLM-based Evaluation** | Uses another LLM to “grade” the response                     | Checks clarity, helpfulness, tone, etc.           |
| **Embedding Similarity** | Measures how *semantically similar* two responses are        | Great when exact words differ but meaning is same |

---

### Example: Using Built-in Evaluation with OpenRouter

Let’s say you built a small question-answering app.
You want to check how often it gets the right answer.

```python
import os
from dotenv import load_dotenv
from langsmith import Client

load_dotenv()

# Initialize LangSmith client
client = Client(api_key=os.getenv("LANGCHAIN_API_KEY"))

# Example predictions and ground truths
examples = [
    {
        "input": "What is LangSmith?",
        "expected_output": "LangSmith is a platform for tracing and debugging LLM apps.",
        "predicted_output": "LangSmith helps developers trace and debug large language model applications."
    },
    {
        "input": "What is OpenRouter?",
        "expected_output": "OpenRouter is a unified API that provides access to multiple AI models.",
        "predicted_output": "OpenRouter lets users access models like GPT or Claude through a single API."
    }
]

# Evaluate using LLM-based similarity
results = client.evaluate(
    examples=examples,
    evaluators=["criteria:semantic_similarity"]
)

for r in results:
    print(r)
```

Here’s what happens:

- Each `input` is sent to your app
- LangSmith compares the `predicted_output` vs `expected_output`
- It uses **semantic similarity** (via an LLM) to score each response

You’ll get scores like:

```
Example 1 → Similarity: 0.93
Example 2 → Similarity: 0.88
```

> These scores help you **quantify accuracy** — without manually reading every result.

---

## Step 4: Human-in-the-Loop (HITL) Evaluation

Sometimes, **AI evaluation isn’t enough**.
You might need humans to review outputs for:

* Tone (too formal/informal)
* Ethical issues or bias
* Factual correctness in sensitive topics

LangSmith supports **Human-in-the-Loop evaluation**, where you or your teammates can:

1. Open the LangSmith dashboard
2. View model inputs and outputs
3. Manually assign ratings or comments

---

### Example HITL Flow

1. Run your app on a batch of test prompts (e.g., 100 questions).

2. Go to your **LangSmith project dashboard** → “Runs.”

3. Click on any run → “Evaluate.”

4. Choose a **Human Evaluator** template like:

   * Correct / Incorrect
   * Helpful / Unhelpful
   * Rate 1–5 for clarity

5. You can assign evaluators (teammates) and track their progress.

> HITL is especially powerful when you need **qualitative judgments** — things AI scoring can’t yet do well.

---

## Step 5: Creating and Running Evaluation Datasets

Let’s say you want to test your FAQ app on 10 common questions every time you update it.
You can create a **LangSmith dataset** for that.

### Create a Dataset (in code)

```python
from langsmith import Client

client = Client()

dataset = client.create_dataset("FAQ Test Set")

examples = [
    ("What is LangSmith?", "LangSmith is a platform for tracing and debugging LLM applications."),
    ("What does OpenRouter do?", "OpenRouter gives access to various AI models via one API."),
    ("What can LangGraph show you?", "It shows the execution flow of chains and agents visually."),
]

for input_text, expected_output in examples:
    client.create_example(
        inputs={"question": input_text},
        outputs={"answer": expected_output},
        dataset_id=dataset.id
    )

print("Dataset created successfully!")
```

---

### Run the Evaluation on a Model (Using OpenRouter)

Once your dataset exists, you can evaluate any model or chain:

```python
from langsmith.evaluation import evaluate
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate

llm = ChatOpenAI(
    model="gpt-4o-mini",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

prompt = PromptTemplate.from_template("Answer the question: {question}")

def predict(example):
    return llm.invoke(prompt.format(question=example.inputs["question"])).content

evaluate(
    client=client,
    dataset_name="FAQ Test Set",
    evaluation_name="FAQ Model Evaluation",
    predict_fn=predict,
    evaluators=["criteria:semantic_similarity"]
)
```

- LangSmith runs your app on all dataset examples
- Compares model responses vs ground truth
- Stores scores and metrics in the dashboard

Now you can view overall performance trends — e.g., “Average similarity = 0.91”.

---

## Step 6: Viewing and Understanding Evaluation Results

In your LangSmith dashboard:

* Go to **Projects → Evaluations**
* Open your evaluation run
* You’ll see:

  * **Input questions**
  * **Predicted vs expected outputs**
  * **Evaluator scores**
  * **Error logs (if any)**

> This gives you a full “report card” for your model’s performance.

---

## Step 7: Combine Human and Automatic Evaluation

Best practice in real-world AI apps:

* Use **automatic evaluation** for quick feedback (hundreds of test cases)
* Use **HITL evaluation** for quality assurance on key cases

This hybrid approach ensures:
- Accuracy
- Consistency
- Human oversight

---

## Summary

| Concept                    | Description                                        |
| -------------------------- | -------------------------------------------------- |
| **Built-in Evaluation**    | Automatic scoring using LLMs or metrics            |
| **Human-in-the-Loop**      | Manual review and rating by humans                 |
| **Datasets**               | Collections of examples for consistent testing     |
| **OpenRouter + LangSmith** | Perfect combo for low-cost evaluation with tracing |

---

## Mini Assignment

**Goal:**
Evaluate your FAQ Assistant (from the last project) on 5–10 sample questions.

**Tasks:**

1. Create a dataset named `FAQ Eval Set`
2. Add example question-answer pairs
3. Write an `evaluate.py` script (like above)
4. Run automatic evaluation
5. Take a screenshot of the LangSmith results dashboard

**Bonus:** Add Human-in-the-Loop scoring for 3 examples.

---