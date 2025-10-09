# LangSmith Hands-On Project: The "AI FAQ Assistant"

**Project Goal:** Move from simple chains to a functional **Retrieval-Augmented Generation (RAG) pipeline** and trace its entire life cycle using LangSmith. This project proves you can manage and debug a data-aware LLM application in a production-like environment.

### Core Objectives:

1.  Set up **Production Environment Variables** for LangSmith.
2.  Implement a fundamental **LangChain RAG pipeline**.
3.  Utilize **OpenRouter** as the flexible LLM backend.
4.  Verify full **LangSmith Tracing** is functional.
5.  Debug and visualize the application's data flow in the **LangSmith Trace View**.

-----

## Project Overview: Building a Data-Aware App

**The Problem Solved:** The LLM's knowledge is limited to its training data. A RAG system provides real-time, domain-specific context. Our **FAQ Assistant** will use a local knowledge base to answer questions, and LangSmith will allow us to audit the context it uses.

**The Production Flow (What We are Building):**

$$\text{User Question} \xrightarrow{\text{Retriever}} \text{Relevant Context} \xrightarrow{\text{LLM (OpenRouter)}} \text{Final Answer} \xrightarrow{\text{LangSmith}} \text{Trace \& Audit}$$

-----

## Step 1: Initializing Your Project Environment 

As a professional, your first step is always to isolate dependencies and secure your keys.

1.  **Create and Navigate:**

    ```bash
    mkdir langsmith_faq_assistant && cd langsmith_faq_assistant
    ```

2.  **Install Dependencies:** We need the core LangChain tools, the vector store (`faiss-cpu`), and the environment loader.

    ```bash
    pip install langchain langchain-openai openai faiss-cpu python-dotenv
    ```

3.  **Secure Environment Variables:** Create your `.env` file. These are the *credentials* and *instrumentation switches* for your production workflow.

    ```bash
    OPENROUTER_API_KEY=your_openrouter_key
    LANGCHAIN_API_KEY=your_langsmith_key
    # This names the project on your LangSmith dashboard
    LANGCHAIN_PROJECT=faq-assistant 
    # This is the "on switch" for automatic tracing
    LANGCHAIN_TRACING_V2=true 
    ```

-----

## Step 2: Establish the Knowledge Base (Corpus) 

We need a small body of domain-specific text for the RAG system to work against.

Create a file named `faq_data.txt`:

```
LangSmith is a platform by LangChain for tracing, debugging, and testing LLM applications in production.
It helps developers visualize inputs, outputs, and intermediate steps to find performance bottlenecks.
LangGraph is a visualization tool within the LangSmith dashboard to see the execution flow of complex chains.
OpenRouter lets you access many LLM models (like GPT-4o, Claude 3) via a unified, simple API endpoint.
Tracing is essential to find and fix logic or prompt errors quickly by seeing the flow of data.
```

-----

## Step 3: Writing the RAG Application Code 

Now, we integrate the components: the data loader, the vector store, the LLM, and the RAG chain.

Create a file `app.py`:

```python
import os
from dotenv import load_dotenv
from langchain.text_splitter import CharacterTextSplitter
from langchain.vectorstores import FAISS
from langchain.docstore.document import Document
from langchain_openai import ChatOpenAI
from langchain.chains import RetrievalQA
from langchain.embeddings import FakeEmbeddings # We use FakeEmbeddings for this simple demo to avoid extra API keys!

# Step 1: Load environment (Crucial for LangSmith tracing!)
load_dotenv()

# Step 2: Load and Prepare Documents
print("Loading knowledge base...")
with open("faq_data.txt", "r") as f:
    data = f.read()

docs = [Document(page_content=data)]

# Step 3: Split and create retriever (The RAG Core)
# Split the text into manageable chunks.
splitter = CharacterTextSplitter(chunk_size=100, chunk_overlap=20, separator="\n")
texts = splitter.split_documents(docs)

# Create a local vector store (FAISS) and a simple retriever
# NOTE: In production, you would replace FakeEmbeddings() with a real model like OpenAIEmbeddings()
vectorstore = FAISS.from_documents(texts, FakeEmbeddings())
retriever = vectorstore.as_retriever(search_kwargs={"k": 1}) # Tell the retriever to only return the top 1 document

print("Vector store initialized.")

# Step 4: Connect to OpenRouter (Our LLM Endpoint)
llm = ChatOpenAI(
    model="gpt-4o-mini",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    temperature=0 # Setting temperature to 0 for consistent, factual answers
)

# Step 5: Build the RetrievalQA Chain
# The "stuff" chain type simply "stuffs" all retrieved documents into the prompt.
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=retriever,
    chain_type="stuff",
)

# Step 6: Execute the Application
query = input("Ask a question about LangSmith or OpenRouter: ")
print("\nRunning RAG pipeline...")

# The .run() call automatically sends the trace to LangSmith!
response = qa_chain.run(query)

print("\n\n=== Final Answer ===")
print(response)
print("===================\n")
```

-----

## Step 4: Run the Project and Generate Traces 

Execute your file and test it with a relevant question.

```bash
python app.py
```

**Example Interaction:**

```
Ask a question about LangSmith or OpenRouter: What is LangSmith used for?

Running RAG pipeline...

=== Final Answer ===
LangSmith is used for tracing, debugging, and testing LLM applications in production.
===================
```

-----

## Step 5: Visualize and Debug in the LangSmith Dashboard 

This is the most critical part of the project. Your job is to audit the application's performance.

1.  Go to the LangSmith dashboard: **[https://smith.langchain.com/](https://smith.langchain.com/)**

2.  Select your project: **`faq-assistant`**

3.  Open the latest **Run** corresponding to your query.

4.  **Audit the Components:**

      * **Chain Node:** The overall execution time and status.
      * **Retrieval Run Node:** **CRITICAL\!** Click this to verify the `FakeEmbeddings` retriever actually fetched the single most relevant document. If the document is wrong, the final answer will be wrong.
      * **LLM Node (ChatOpenAI):** See the final prompt structure—it includes your original question *and* the retrieved document. Check the **Metadata** for the token count and latency.

> **Expert Takeaway:** You've just performed a **RAG audit**. If the answer was bad, you could trace it back. If the **Retrieval Run** node fetched irrelevant text, you know to fix your retriever (Step 3). If the retriever was perfect but the LLM still failed, you know to fix your **prompt template** (the LLM node).

-----

## Deliverables and Evaluation 

### What Students Should Submit

Students should compile a short report (or a well-documented GitHub repository) containing the following:

| Item | Description |
| :--- | :--- |
| **`app.py`** | The complete, working Python RAG code. |
| **Terminal Output** | A screenshot showing the terminal output of a successful run. |
| **LangSmith Screenshot 1** | A screenshot of the **LangSmith Trace View** for a run, showing the nested structure of the `RetrievalQA` chain. |
| **LangSmith Screenshot 2** | A screenshot showing the details of the **Retrieval Run Node** (confirming the correct document was retrieved). |
| **Reflection Note (Bonus)** | A short note explaining how LangSmith tracing confirms the RAG system **is actually using the knowledge base** and is not just guessing. |

### Evaluation Criteria

| Criteria | Description | Points |
| :--- | :--- | :--- |
| **Proper Tracing Setup** | `LANGCHAIN_TRACING_V2=true` and `LANGCHAIN_PROJECT` are set correctly. | 20 |
| **Working RAG Pipeline** | Code successfully reads data, creates a retriever, and answers the question. | 30 |
| **Correct Use of OpenRouter** | `base_url` is correctly configured to use OpenRouter. | 20 |
| **Visualization & Debugging Evidence** | Screenshots clearly show the **Retrieval Run** and the nested chain structure in LangSmith. | 20 |
| **Reflection/Bonus Task** | The note explaining the RAG audit (tracing the retriever). | 10 |
| **Total** | | **100 Points** |