# This project will:

* Be simple enough for beginners to complete
* Use **OpenRouter** for all model calls
* Integrate **LangSmith tracing**
* Demonstrate **chains**, **RAG**, and **debugging** concepts
* Produce something visually traceable in the **LangGraph dashboard**

---

# LangSmith Hands-On Project: “AI FAQ Assistant”

### Objective

Build a **mini FAQ assistant** that answers questions about a small document collection — and trace the entire pipeline using **LangSmith**.

Students will:

1. Set up environment variables for LangSmith tracing
2. Create a **LangChain pipeline** (prompt + model + retriever)
3. Use **OpenRouter** (instead of OpenAI)
4. Enable **LangSmith tracing**
5. Visualize and debug the app in **LangGraph**

---

## Project Overview

**Goal:**
Create a small Retrieval-Augmented Generation (RAG) app that answers questions about a provided text file (like `faq_data.txt`).

**Flow:**

```
User Question → Retriever → LLM (via OpenRouter) → Answer → LangSmith Trace
```

---

## Step 1: Setup

Create a folder:

```bash
mkdir langsmith_faq_assistant && cd langsmith_faq_assistant
```

Install dependencies:

```bash
pip install langchain langchain_openai openai faiss-cpu python-dotenv
```

Create a `.env` file:

```bash
OPENROUTER_API_KEY=your_openrouter_key
LANGCHAIN_API_KEY=your_langsmith_key
LANGCHAIN_PROJECT=faq-assistant
LANGCHAIN_TRACING_V2=true
```

---

## Step 2: Add a Small Knowledge Base

Create a file named `faq_data.txt`:

```
LangSmith is a platform by LangChain for tracing and debugging LLM applications.
It helps developers visualize inputs, outputs, and intermediate steps.
LangGraph is a dashboard to see chain execution flow.
OpenRouter lets you access models like GPT-4o via a unified API.
Tracing is useful to find and fix logic or prompt errors quickly.
```

---

## Step 3: Write Your Code

Create a file `app.py`:

```python
import os
from dotenv import load_dotenv
from langchain.text_splitter import CharacterTextSplitter
from langchain.vectorstores import FAISS
from langchain.docstore.document import Document
from langchain_openai import ChatOpenAI
from langchain.chains import RetrievalQA
from langchain.embeddings import FakeEmbeddings  # placeholder for demo

# Step 1: Load environment
load_dotenv()

# Step 2: Load documents
with open("faq_data.txt", "r") as f:
    data = f.read()

docs = [Document(page_content=data)]

# Step 3: Split and create retriever (simulate embeddings)
splitter = CharacterTextSplitter(chunk_size=100, chunk_overlap=20)
texts = splitter.split_documents(docs)
vectorstore = FAISS.from_documents(texts, FakeEmbeddings())
retriever = vectorstore.as_retriever()

# Step 4: Connect to OpenRouter
llm = ChatOpenAI(
    model="gpt-4o-mini",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    temperature=0
)

# Step 5: Build the RAG chain
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=retriever,
    chain_type="stuff",
)

# Step 6: Ask a question
query = input("Ask a question about LangSmith or OpenRouter: ")
response = qa_chain.run(query)

print("\nAnswer:", response)
```

---

## Step 4: Run the Project

```bash
python app.py
```

Example input:

```
Ask a question about LangSmith or OpenRouter: What is LangSmith used for?
```

Output:

```
Answer: LangSmith is used for tracing and debugging LLM-based applications.
```

---

## Step 5: Visualize in LangSmith Dashboard

1. Go to [https://smith.langchain.com/](https://smith.langchain.com/)
2. Select your project → **faq-assistant**
3. Open your latest **Run**
4. Explore:

   * The **prompt** sent to GPT
   * The **retrieved documents**
   * The **model response**
   * The **latency and token usage**

> This visualization helps students understand exactly **how data flows through the chain** and how to debug if results are wrong.

---

## Bonus Tasks (for extra credit)

- **Task 1:** Add a `PromptTemplate` to control how the model formats answers
- **Task 2:** Try a different model (`mistralai/mixtral-8x7b` or `anthropic/claude-3.5-sonnet`) via OpenRouter
- **Task 3:** Force a bug (like wrong retriever) and show how LangSmith helps find the problem
- **Task 4:** Add logging for tokens or response time

---

## What Students Should Submit

Students should submit a short report (or GitHub repo) with:

| Item         | Description                                                    |
| ------------ | -------------------------------------------------------------- |
|   `app.py`   | The working LangChain + OpenRouter code                        |
|   Screenshot | LangGraph run showing tracing                                  |
|   Screenshot | Example query and output in terminal                           |
|   Optional   | A note explaining one bug they found and fixed using LangSmith |

---

## Evaluation Criteria

| Criteria                                 | Points         |
| ---------------------------------------- | -------------- |
| Proper LangSmith tracing setup           | 20             |
| Working RAG pipeline                     | 30             |
| Correct use of OpenRouter                | 20             |
| Clear visualization & debugging evidence | 20             |
| Creativity / Bonus tasks                 | 10             |
| **Total**                                | **100 Points** |
