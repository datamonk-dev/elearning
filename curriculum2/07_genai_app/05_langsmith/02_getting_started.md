### Getting Started with LangSmith: From Local Code to Production Traces 

In the last lesson, you learned **what LangSmith is** and **why it’s essential** for tracing and debugging your LangChain applications. It’s the DevOps platform for LLMs.

Now it’s time to **get hands-on** and connect a real-world application.

By the end of this lesson, you'll be able to:
- Set up and configure your LangSmith environment and API keys.
- **Instrument** a LangChain project for automatic tracing.
- Explore the LangSmith trace view and dashboard.
- Trace a small LangChain application powered by **OpenRouter**.

---

### Step 1: Setting Up Your LangSmith Account 

If you haven't yet, you need to establish your account and get your authentication key.

1.  Visit **[smith.langchain.com](https://smith.langchain.com)**
2.  Sign in with GitHub or Google.
3.  (Optional but recommended for teams) Create or join an **Organization** if you'll collaborate with colleagues.
4.  Navigate to **Settings → API Keys → Create New Key**.
5.  **Copy your key somewhere secure** — you'll need it immediately.

> ⚠️ **Security Note:** Treat your LangSmith API key like a critical credential. Never commit it to public repositories or expose it in client-side code.

---

### Step 2: Configure Environment Variables (Instrumentation) 

This is the crucial step for **instrumentation**—telling your code where and how to send its execution data. LangChain makes this seamless through environment variables.

Create a file named `.env` in your project's root directory:

```bash
OPENROUTER_API_KEY=your_openrouter_key
# The magic switch: Enables V2 of the tracing system
LANGCHAIN_TRACING_V2=true 
# Your specific API key for authentication
LANGCHAIN_API_KEY=your_langsmith_key
# The logical container for your traces (useful for organizing multiple apps)
LANGCHAIN_PROJECT=my-first-langsmith-project 
````

Then, ensure you load it in your Python script:

```python
from dotenv import load_dotenv
load_dotenv()
```

> **Expert Insight:** Setting `LANGCHAIN_TRACING_V2=true` activates the automatic instrumentation baked into LangChain's core. This is what allows LangSmith to natively understand and track every component (LLM, Chain, Tool) without you adding manual logging calls.

-----

### Step 3: Install Dependencies and Log Your First Trace 

Inside your virtual environment, install the necessary libraries:

```bash
pip install langchain langchain-openai python-dotenv
```

Now, create a new file `trace_example.py` and add this simple RAG-like chain:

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
# (We use OpenRouter here for flexibility, but this works with OpenAI, Anthropic, etc.)
model = ChatOpenAI(
    model="gpt-4o-mini",                    
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="[https://openrouter.ai/api/v1](https://openrouter.ai/api/v1)",
    temperature=0
)

# Define a simple prompt
prompt = PromptTemplate.from_template("Explain {topic} in simple terms.")

# Parse model output to plain text
output_parser = StrOutputParser()

# Create the standard LangChain chain
chain = RunnableSequence(prompt | model | output_parser)

# Run the chain
result = chain.invoke({"topic": "quantum computing"})
print(" Model Output:\n", result)
```

When you execute the file:

```bash
python trace_example.py
```

**Congrats — you've just logged your first LangSmith trace\!** The inputs, outputs, and the raw model call are all automatically captured and sent to your dashboard.

-----

### Step 4: Explore the LangSmith Trace View 

Head back to **smith.langchain.com** and navigate to your **`my-first-langsmith-project`**. Click on the latest run.

You will see the **Trace View**, the heart of the platform:

| Section              | What It Shows (The Developer's Value)                               |
| :------------------- | :------------------------------------------------------------------ |
| **Trace** | The nested, hierarchical flow of your chain (the "steps").          |
| **Graph View** | A **visual flow chart** of your `Prompt` → `LLM` → `Parser` process. |
| **Inputs / Outputs** | The raw data passed into and returned from *each individual step*.    |
| **Metadata** | **Latency** (bottlenecks), **token counts**, and estimated **cost**.  |

> **Pro-Tip:** Click on the **`ChatOpenAI`** node. You can view the *exact final prompt* sent to the LLM (post-templating) and the raw, unparsed JSON response from the API. This eliminates all guesswork when debugging prompt failures.

This visualization helps you trace exactly how your application "thinks" — step by step.

-----

### Step 5: Trace a Slightly Bigger Example (Multi-Step Flow) 

Let's introduce a custom preprocessing step. In a real RAG application, this might be a function that cleans the retrieved context or formats user input.

```python
from langchain_core.runnables import RunnableLambda, RunnableSequence

# Custom function to clean text (a simple preprocessing step)
def normalize_text(text):
    # Developers often use this to remove leading/trailing whitespace and ensure lower-case consistency.
    return text.strip().lower()

cleaner = RunnableLambda(normalize_text)

# Re-use our previous model, prompt, and parser
prompt = PromptTemplate.from_template("Summarize this text clearly:\n\n{input}")

# The new, longer chain: Preprocessor → Prompt → Model → OutputParser
chain = RunnableSequence(cleaner | prompt | model | output_parser)

result = chain.invoke({"input": "  LangSmith helps debug LLM applications easily.  "})
print(" Summarized Output:\n", result)
```

Now, when you check the LangSmith **Graph View**, you will see four distinct, connected steps:

1.  **`RunnableLambda`** → text cleaning
2.  **`PromptTemplate`** → message construction
3.  **`ChatOpenAI`** → OpenRouter model call
4.  **`StrOutputParser`** → formatted output

Each node is now a fully inspectable run, showing the transition of data between components. This is the power of true **observability**.

-----

### Step 6: Understand Your Traces at a Glance 

By inspecting the details of this multi-step trace, notice these critical elements:

  * **Inputs/Outputs** for each step: Confirming the `cleaner` step actually modified the input.
  * **Execution Time:** See which part of the chain is the performance bottleneck.
  * **Error Logs:** If the model call failed, the error would be isolated *to that specific node*, not masked by a generic chain error.
  * **Nested Sub-runs:** If this chain called a second, sub-chain, you'd see it neatly tucked inside, making complex architectures manageable.

-----

### Real-World Applications: Where LangSmith Shines 

| Scenario            | Why Tracing Helps (The Production Value)                                       |
| :------------------ | :----------------------------------------------------------------------------- |
| **RAG Pipelines** | **Critical:** Verify *exactly* which documents were retrieved and their scores *before* the LLM sees them. |
| **Agent Workflows** | See every **Thought/Action/Observation** loop, eliminating Agent decision opacity. |
| **Prompt Tuning** | Quantifiably compare different prompt versions against a dataset (future lesson\!). |
| **Team Debugging** | Share trace URLs directly—no more "send me your logs" or "it works on my machine." |

