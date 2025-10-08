# Tracing and Debugging LLM Applications with LangSmith

So far, you’ve learned what **LangSmith** is, set up your account, and traced your first LangChain app using **OpenRouter**.

In this lesson. you’ll be able to:

* Understand **how tracing works** in LangSmith
* Debug **chains, agents, and RAG pipelines**
* Visualize **inputs, outputs, and intermediate steps**
* Identify and fix **errors effectively**

---

## Step 1: How Tracing Works in LangSmith

When you run a LangChain pipeline with tracing enabled:

```bash
export LANGCHAIN_TRACING_V2=true
export LANGCHAIN_API_KEY=<your_langsmith_key>
export LANGCHAIN_PROJECT=my-langsmith-tracing-project
```

LangSmith automatically logs:

1. **All inputs**: the prompts or data you feed into the chain
2. **Intermediate steps**: outputs of each sub-chain, agent, or tool call
3. **Final output**: what the model ultimately returns
4. **Metadata**: latency, tokens, model used, and execution errors

> Think of it like a **step-by-step X-ray** of your app.
> Each chain execution becomes a **run**, which you can inspect in the **LangGraph dashboard**.

---

## Step 2: Debugging Chains, Agents, and RAG Pipelines

### 2.1 Debugging a Simple Chain

```python
from langchain.schema.runnable import RunnableSequence
from langchain.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain.schema.output_parser import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv()

model = ChatOpenAI(
    model="gpt-4o-mini",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    temperature=0
)

prompt = PromptTemplate.from_template("Summarize this text: {text}")
output_parser = StrOutputParser()

chain = RunnableSequence(prompt | model | output_parser)

result = chain.invoke({"text": "LangSmith helps debug LLM apps easily."})
print("Chain Output:", result)
```

* LangSmith logs every step of this chain
* You can inspect the **input**, **prompt formatting**, **model response**, and **parsed output**
* If something looks wrong (like missing information), you immediately know which step caused it

---

### 2.2 Debugging Agents

Agents make decisions dynamically — choosing which tool to call next.
LangSmith traces **every action**:

```python
from langchain.agents import initialize_agent, Tool
from langchain_openai import ChatOpenAI

# Example tool
def add_numbers(a: int, b: int) -> int:
    return a + b

tools = [Tool(name="Adder", func=add_numbers, description="Adds two numbers")]

agent = initialize_agent(
    tools=tools,
    llm=model,
    agent="zero-shot-react-description",
    verbose=True
)

agent.run("What is 23 + 42?")
```

LangSmith captures:

* Which tool the agent chose
* Input to the tool
* Output of the tool
* Reasoning behind each action

> If the agent makes a wrong choice, you’ll see exactly why and which step failed.

---

### 2.3 Debugging RAG Pipelines

For **Retrieval-Augmented Generation (RAG)** pipelines:

```python
from langchain.chains import RetrievalQA
from langchain.vectorstores import FAISS
from langchain.text_splitter import CharacterTextSplitter

# Example corpus
documents = ["LangSmith captures chains and agents in detail.", "OpenRouter can power any LLM model."]

# Split docs for retrieval
splitter = CharacterTextSplitter(chunk_size=50)
chunks = splitter.split_documents(documents)

# Create FAISS vector store
db = FAISS.from_texts([doc.page_content for doc in chunks], embeddings=None)  # replace embeddings with your embedding model

qa_chain = RetrievalQA.from_chain_type(
    llm=model,
    retriever=db.as_retriever()
)

result = qa_chain.run("How does LangSmith help with debugging?")
print(result)
```

LangSmith logs:

* Query input
* Retrieved documents
* Model’s reasoning for combining the info
* Final answer

> This helps identify **retriever mistakes** or **model misinterpretations**.

---

## Step 3: Visualizing Inputs, Outputs, and Intermediate Steps

Open the **LangGraph dashboard** for any run. You’ll see:

1. **Nodes**: Each chain, agent step, or tool call
2. **Edges**: Data flow between nodes
3. **Metadata**: Tokens used, latency, model, execution status

Click any node to inspect:

* Full input text
* Prompt formatting
* Raw model output
* Parsed output (if applicable)

> Visualization helps you quickly spot errors or unexpected behavior without adding extra debug prints.

---

## Step 4: Identifying and Fixing Errors

LangSmith makes debugging easier:

| Error Type             | How LangSmith Helps                           |
| ---------------------- | --------------------------------------------- |
| Missing data           | Check intermediate outputs in LangGraph nodes |
| Wrong tool selection   | Inspect agent reasoning steps                 |
| Model hallucination    | Compare retrieved docs vs final answer        |
| Performance bottleneck | Check latency and token usage metadata        |

**Example:**
If a chain returns incomplete text, you can see in LangGraph:

* The exact prompt sent to the model
* Model’s raw response
* How `StrOutputParser` processed it

Then adjust your prompt, parser, or chain configuration accordingly. 

---

## Real-World Applications

* **Multi-step agents**: Observe reasoning and tool calls
* **RAG pipelines**: Ensure the retriever is fetching relevant data
* **Debugging production apps**: Quickly locate failures without guesswork
* **Team collaboration**: Share traces for joint debugging

---

## Pro Tips

* Use descriptive project names for easy trace filtering
* Inspect **every node** in LangGraph when debugging agents
* Compare multiple runs to spot patterns in errors
* Start small: debug single chains before tracing larger pipelines
* Keep your API keys safe, especially when running shared pipelines

---


