# Langfuse with LangChain – Observability for AI Apps

**Lesson: Making Your RAG App Observable with Langfuse**

Now that you know how to build AI apps with LangChain, let’s learn how to **peek inside the black box**.
We’ll use **Langfuse** to see what’s happening inside our Retrieval-Augmented Generation (RAG) app — the prompts, responses, embeddings, and latency.

Think of it like adding a **flight recorder** to your AI project. Instead of guessing why your model gave a weird answer, you’ll have logs, traces, and dashboards to debug it easily.

---

### **1. Project Introduction: What Are We Building?**

Imagine you’ve already built a personal **Financial Advisor** app with LangChain. It reads a CSV file of companies and answers questions about them.

Now — we’re going to **make it observable**. That means:

* Tracking **inputs and outputs** of the model.
* Seeing **which documents** the retriever used.
* Measuring **latency and token usage**.
* Getting a **dashboard in Langfuse** to visualize everything.

This is like upgrading your AI from a “mystery box” into a **transparent, debuggable system**.

---

### **2. Setup & Installation**

Let’s prepare the workshop. You’ll need:

#### **Step 1: Install dependencies**

```bash
pip install langchain langchain_community chromadb llama-cpp-python pandas langfuse
```

#### **Step 2: Add environment variables**

Make sure you have `.env` file in your project folder:

```bash
LANGFUSE_PUBLIC_KEY=your_public_key
LANGFUSE_SECRET_KEY=your_secret_key
LANGFUSE_HOST=https://cloud.langfuse.com
```

> You can find your keys in your Langfuse dashboard under *Project Settings → API Keys*.

---

### **3. Loading the Local LLM (Gemma)**

We’ll use the **Gemma-3-1B** `.gguf` model, just like before.
This ensures students **reuse what they already know** from the LangChain course.

```python
from langchain_community.llms import LlamaCpp

llm = LlamaCpp(
    model_path="gemma-3-1b-it-IQ4_NL.gguf",
    n_ctx=2048,
    max_tokens=512,
    seed=42,
    verbose=False
)
print("Gemma model loaded successfully!")
```

---

### **4. Preparing the Data (stocks.csv)**

Same as before — we’ll turn the CSV into text snippets.
This ensures students see **continuity** with their LangChain project.

```python
import pandas as pd

def ingest_stocks_csv_to_text(csv_path="stocks.csv"):
    stock_data = pd.read_csv(csv_path)
    texts = []
    for _, row in stock_data.iterrows():
        doc_text = f"Company: {row['company']}\nBusiness: {row['description']}"
        texts.append(doc_text)
    print(f"Loaded {len(texts)} company descriptions.")
    return texts
```

---

### **5. Embeddings & Vector Database**

We’ll embed with `gte-small` and store in Chroma.

```python
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

embedding_model = HuggingFaceEmbeddings(model_name="thenlper/gte-small")

db = Chroma.from_texts(
    texts=ingest_stocks_csv_to_text(),
    embedding=embedding_model
)
print("Vector database created and stored successfully!")
```

---

### **6. Defining the Prompt & RAG Chain**

We guide the LLM with a **prompt template** and connect retrieval + generation.

```python
from langchain.prompts import PromptTemplate
from langchain.chains import RetrievalQA

template = """
Use the following company information to answer the user's question.
If you don't know the answer, just say that you don't know.

Context: {context}

Question: {question}

Answer:
"""
prompt = PromptTemplate.from_template(template)

rag_chain = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=db.as_retriever(),
    chain_type_kwargs={"prompt": prompt}
)

print("RAG chain created!")
```

---

### **7. Integrating Langfuse: Observability Superpowers**

Here’s where the magic happens 

```python
from langfuse import Langfuse, get_client
from langfuse.langchain import CallbackHandler
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

Langfuse()
langfuse = get_client()
handler = CallbackHandler()
```

Now every chain call can be logged to Langfuse by adding `callbacks=[handler]`.

---

### **8. Interactive Q\&A Loop with Observability**

```python
while True:
    question = input("\nAsk a question about a company's business:\n> ")
    if question.lower() == "exit":
        break

    result = rag_chain.invoke(
        {"query": question},
        config={"callbacks": [handler]}
    )

    print("\nAnswer:")
    print(result["result"])

langfuse.flush()
```

Run your app and open [Langfuse Dashboard](https://cloud.langfuse.com).
You’ll see traces, inputs, outputs, and performance data! 

---

### **9. Wrap-Up & Next Steps**

You’ve just:
- Made your RAG app observable with Langfuse
- Learned how to log prompts, responses, and retriever outputs
- Gained a dashboard to debug and improve your AI

**Where to Go from Here:**

* Try adding **custom metadata** (e.g., which CSV row was retrieved).
* Experiment with **different prompts** and see traces in Langfuse.
* Explore **cost + latency tracking** for real-world deployments.

---

### **Submission Guidelines**

1. **GitHub Submission:**
    - Push your project (including `.py` files + `.env.example`) to GitHub.
    - Share screenshots of Langfuse traces showing your RAG chain execution.

2. **Screenshot Submission:**
    - If you face issues or errors → upload a **screenshot of the error logs** in the image upload section instead.
