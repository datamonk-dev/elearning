
# Getting Started with LangSmith

In the last lesson, you learned **what LangSmith is** and **why it’s essential** for tracing and debugging your LangChain applications.

Now it’s time to **get hands-on**.
By the end of this lesson, you’ll be able to:
- Set up and configure your LangSmith environment
- Connect a LangChain project to LangSmith
- Explore the LangGraph dashboard
- Trace a small LangChain app powered by **OpenRouter**

---

### Step 1: Setting Up Your LangSmith Account

If you haven’t yet:

1. Visit **[smith.langchain.com](https://smith.langchain.com)**
2. Sign in with GitHub or Google
3. (Optional) Create or join an **organization** if you’ll collaborate with others
4. Go to **Settings → API Keys → Create New Key**
5. Copy your key somewhere safe — you’ll need it soon 

> Treat your LangSmith API key like a password — never post it publicly.

---

### Step 2: Configure Environment Variables

OpenRouter is already set up, so let’s just add LangSmith to your environment.

Create a file named `.env` in your project folder:

```bash
OPENROUTER_API_KEY=your_openrouter_key
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your_langsmith_key
LANGCHAIN_PROJECT=my-first-langsmith-project
```

Then load it in Python:

```python
from dotenv import load_dotenv
load_dotenv()
```

>  `LANGCHAIN_TRACING_V2=true` enables the LangSmith tracing system.
>  `LANGCHAIN_PROJECT` helps you organize traces from a specific app.

---

### Step 3: Install Dependencies and Initialize

Inside your virtual environment:

```bash
pip install langchain langchain-openai python-dotenv
```

Then, create a new file `trace_example.py` and add this code 

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.schema.output_parser import StrOutputParser
from langchain.schema.runnable import RunnableSequence

# Load environment variables
load_dotenv()

# Initialize OpenRouter model
model = ChatOpenAI(
    model="gpt-4o-mini",                    # You can pick any available OpenRouter model
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    temperature=0
)

# Define a simple prompt
prompt = PromptTemplate.from_template("Explain {topic} in simple terms.")

# Parse model output to plain text
output_parser = StrOutputParser()

# Create the chain: Prompt → Model → OutputParser
chain = RunnableSequence(prompt | model | output_parser)

# Run the chain
result = chain.invoke({"topic": "quantum computing"})
print(" Model Output:\n", result)
```

When you run this file:

```bash
python trace_example.py
```

Congrats — you’ve just logged your first **LangSmith trace**!
All the inputs, outputs, and model calls are now visible on your LangSmith dashboard.

---

### Step 4: Explore the LangGraph Dashboard

Head back to **smith.langchain.com** → open your project → click on your new run.

You’ll see:

| Section              | What It Shows                                     |
| -------------------- | ------------------------------------------------- |
| **Runs**             | Each execution of your chain or agent             |
| **LangGraph**        | Visual graph of your prompt → model → output flow |
| **Inputs / Outputs** | Raw text passed into and returned from each step  |
| **Metadata**         | Latency, token counts, costs (if applicable)      |

> 🔍 Click any node to view details like the full prompt text and model response.

This visualization helps you trace how your app “thinks” — step by step.

---

### Step 5: Trace a Slightly Bigger Example

Let’s chain a small preprocessing step with the model so you can see multiple nodes in the graph:

```python
from langchain_core.runnables import RunnableLambda, RunnableSequence

# Custom function to clean text
def normalize_text(text):
    return text.strip().lower()

cleaner = RunnableLambda(normalize_text)

# Re-use our previous model, prompt, and parser
prompt = PromptTemplate.from_template("Summarize this text clearly:\n\n{input}")
chain = RunnableSequence(cleaner | prompt | model | output_parser)

result = chain.invoke({"input": "  LangSmith helps debug LLM applications easily.  "})
print(" Summarized Output:\n", result)
```

Now your **LangGraph view** will display multiple connected steps:

1. `RunnableLambda` → text cleaning
2. `PromptTemplate` → message construction
3. `ChatOpenAI` → OpenRouter model call
4. `StrOutputParser` → formatted output

Each node is clickable and fully inspectable.

---

### Step 6: Understand Your Traces at a Glance

Inside LangGraph, notice:

* **Inputs/Outputs** for each step
* **Execution time** (helps spot bottlenecks)
* **Error logs**, if any
* **Nested sub-runs** if your chain calls another chain

These traces make debugging effortless — no more guessing which step went wrong.

---

### Real-World Applications

| Scenario            | Why Tracing Helps                              |
| ------------------- | ---------------------------------------------- |
| **RAG Pipelines**   | Verify retrieved documents and model responses |
| **Agent Workflows** | See every tool call and decision step          |
| **Prompt Tuning**   | Compare different prompt versions and results  |
| **Team Debugging**  | Share trace URLs for faster collaboration      |

---

