
***

### **Course Module: Your First Local AI Project**

**Lesson: Building a Local Financial Advisor with LangChain and Gemma**

Hello and welcome! I’m so excited for you to build your very first local AI application. Today, we're going to create a "Financial Advisor" app that runs entirely on your own computer. Think of it as your private, offline assistant that can answer questions about companies based on data we provide.

---

### **1. Project Introduction: What Are We Building?**

Imagine you have a personal financial analyst who has only read one document: a list of companies. You can ask this analyst questions, and it will give you answers based *only* on that document. That’s exactly what we’re building today!

This project is a **RAG (Retrieval-Augmented Generation)** application. It’s a fancy term for a simple idea:
1.  **Retrieval:** We first *retrieve* (or find) the most relevant information from a knowledge base.
2.  **Augmented Generation:** Then, we feed that information to a Large Language Model (LLM) to help it *generate* a smart, context-aware answer.

Our app will use a CSV file of stock data (`stocks.csv`) as its knowledge base to answer your investment questions.

#### **Why We Chose the Gemma 3 (1B) Model**

For this project, we'll be using Google's **Gemma 3 (1B)** model. You might have heard of huge models like GPT-4, but Gemma is special because it's lightweight and designed to run on everyday computers.

*   **Small Size:** The model file is less than 1GB, making it easy to download.
*   **Runs Locally:** It doesn't need a powerful (and expensive) GPU in the cloud. It all happens on your machine, which is great for privacy and learning.
*   **Perfect for Teaching:** It strikes a wonderful balance between being powerful enough to be useful and small enough to be manageable.

This is the perfect way to get hands-on experience without needing a supercomputer!

---

### **2. Setup & Downloads: Gathering Our Tools**

First things first, let's get our digital workshop set up. We need to install a few Python libraries and download the Gemma model.

#### **Step 1: Install Dependencies**

Open your terminal or command prompt and run this command. It will install all the necessary tools for our project.

```bash
pip install langchain langchain_community chromadb llama-cpp-python pandas
```
> You have already installed "sentence-transformers", so make sure you are in the correct environment.

#### **Step 2: Download the Gemma Model**

Next, we need the brain of our operation: the Gemma model file. We'll be using a special format called `.gguf`.

*   **What's a GGUF file?** Think of it as a compressed, highly optimized file format designed to make large models run efficiently on regular CPUs. It's what makes running Gemma on your laptop possible!

* Download the model from here [gemma-3-1b](https://www.google.com/search?q=https://huggingface.co/google/gemma-3-1b-it-gguf/blob/main/gemma-3-1b-it-IQ4_NL.gguf)

*(**Note:** This file is about 750MB, so it might take a few minutes depending on your internet connection.)*

Once the download is complete, you should have a file named `gemma-3-1b-it-IQ4_NL.gguf` in your project folder.

---

### **3. Loading the Local LLM (Gemma)**

Now for the fun part! Let's wake up our AI brain. We'll use the `LlamaCpp` library, which is specifically designed to run these `.gguf` models.

> `LlamaCpp` was created by a clever developer who didn’t want to deal with heavy libraries just to run a model. So, they built LlamaCpp — a lightweight way to run LLMs directly in C++ amazing right!!

Create a new Python file (e.g., `app.py`):

```python
from langchain_community.llms import LlamaCpp

# Point to the model file you downloaded
model_path = "write the model file name here"

# Load the LLM
llm = LlamaCpp(
    model_path=model_path,
    n_ctx=2048,          # Context window size
    max_tokens=512,      # Max tokens to generate
    seed=42,             # For reproducible results, means ask one question 10 time answer will be somewhat similar.
    verbose=False        # Set to True to see model details
)

print("Gemma model loaded successfully!")
```

Let’s quickly break down those parameters:
*   `model_path`: This simply tells LangChain where to find our downloaded Gemma file.
*   `n_ctx` (Context Size): This is the model's "short-term memory." It defines how much text (your query + retrieved data) it can consider at once. 2048 tokens is a good starting point.
*   `max_tokens`: This limits how long the generated answer can be.
*   `seed`: This make sure that you should get the same result for the same question.


This is a huge milestone! You've just loaded a powerful language model that's ready for your commands.

---

### **4. Preparing the Data (stocks.csv)**

LLMs don't understand tables, rows, and columns directly. They understand *text*. So, our next job is to take our `stocks.csv` data and convert it into a format the LLM can read.

> You probably already have the stocks.csv file from a previous lesson. If not… well, maybe staying focused this time wouldn’t be such a bad idea.

Now, let's use the `pandas` library to read this file and convert each row into a clean text snippet.

```python
import pandas as pd

def ingest_stocks_csv_to_text(csv_path="stocks.csv"):
    stock_data = pd.read_csv(csv_path)
    texts = []
    for _, row in stock_data.iterrows():
        # Combine company and business info into one string
        doc_text = f"Company: {row['Company']}\nBusiness: {row['Business']}"
        texts.append(doc_text)
    print(f" Loaded {len(texts)} company descriptions.")
    return texts

# Here run the function to get our texts and store it in variable.
```

Great! We now have our financial data ready as a list of plain text descriptions.

---

### **5. Generating Embeddings: The GPS for Your Data**

This next step is where the magic really begins. We need a way to search our `stock_texts` for the most relevant company to answer a user's question. We do this using **embeddings**.

We'll use a popular open-source model called `gte-small` to create these embeddings do you remember about embeddings if not then whose fault is this?

```python
from langchain_community.embeddings import HuggingFaceEmbeddings

# Load the model that will create our embeddings
embedding_model = HuggingFaceEmbeddings(
    model_name='thenlper/gte-small'
)

print(" Embedding model loaded successfully!")
```

Now we have a tool that can turn any text into a meaningful set of numbers.

---

### **6. Storing in ChromaDB: A Smart Filing Cabinet**

Now that we can create embeddings, we need a place to store them and search through them efficiently. That's where a **vector database** like ChromaDB comes in.

**Analogy: A Smart Search Engine**
ChromaDB is like a specialized search engine for your embeddings. It takes all the "GPS coordinates" of our company descriptions, organizes them, and makes it incredibly fast to find the ones closest to a new query.

Let's add our company descriptions and their embeddings to a new ChromaDB database.

```python
from langchain_community.vectorstores import Chroma

# Create the vector database from our text documents
db = Chroma.from_texts(
    texts= # here will come the stock text that you had stored in a variable.
    embedding= # here will come the model which will do the embedding.
)

print(" Vector database created and data stored successfully!")
```

Just like that, our knowledge base is now fully indexed and searchable!

---

### **7. Creating the RAG Pipeline: Tying It All Together**

It's time to connect everything: the user's question, our smart search engine (ChromaDB), and our AI brain (Gemma). We will use LangChain's `RetrievalQA` chain to handle this process automatically.

First, let's create a simple prompt template. This tells the Gemma model exactly how it should use the information we find.

```python
from langchain.prompts import PromptTemplate

# This template guides the LLM on how to answer
template = """
Use the following company information to answer the user's question.
If you don't know the answer, just say that you don't know.

Context: {context}

Question: {question}

Answer:
"""

prompt = PromptTemplate.from_template(template)
```
*   `{context}`: LangChain will automatically fill this with the relevant company info found by ChromaDB.
*   `{question}`: LangChain will put the user's question here.

Now, let's build the final chain!

```python
from langchain.chains import RetrievalQA

# Create the final RAG chain
rag_chain = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=db.as_retriever(), # Use our ChromaDB as the retriever
    chain_type_kwargs={"prompt": prompt}
)

print("3RAG chain created and ready to answer questions!")
```
And that's it! Our entire RAG pipeline is now complete.

---

### **8. Testing the App: Chat with Your Advisor!**

Let's put our financial advisor to the test. Add this final piece of code to create a simple interactive loop.

```python
while True:
    question = input("\nAsk a question about a company's business:\n> ")
    if question.lower() == 'exit':
        break

    # Get the answer from our RAG chain
    result = rag_chain.invoke({"query": question})

    print("\nAnswer:")
    print(result["result"])
```

Run your Python script (`python app.py`). You can now ask questions like:
*   "Which company should I invest in?"
*   "Which companies are making a loss?"
*   "Tell me about HDFC's status."

You'll notice that the answers are grounded in the `stocks.csv` file. The model isn't just making things up; it's using the data you provided.

---

### **9. Wrap-Up & Next Steps**

Congratulations! You have successfully built a complete, end-to-end RAG application that runs entirely on your local machine.

**What You Learned Today:**
*   How to load and run a local LLM like Gemma.
*   The concept of RAG (Retrieval-Augmented Generation).
*   How to convert structured data (CSV) into text for an LLM.
*   What embeddings are and how to create them.
*   How to use a vector database (ChromaDB) to store and search for information.
*   How to tie everything together into a powerful Q&A chain with LangChain.

**Where to Go from Here:**
*   **Expand the Dataset:** Try adding more companies or different types of data to your CSV file.
*   **Experiment with Prompts:** Modify the prompt template to ask the model to perform different tasks, like summarizing a company's business in one sentence.
*   **Try Other Models:** Explore other `.gguf` models available on [Hugging Face](https://huggingface.co/models?search=gguf).

### Submission Guidelines

#### GitHub Submission

  * **Your Task:** Take the screenshots of the chats of the three question given above.
  * **Project Upload:** Push the **entire project directory** and **screenshots** to your GitHub repository.
  * **README File (Optional but Recommended):** Add a short `README.md` explaining what your bot does and how to run it.

#### Screenshot Submission

  * If your bot runs successfully → upload the **screenshot of conversation logs** with your GitHub repo link.
  * If you face issues or errors → upload a **screenshot of the error logs** in the image upload section instead.

-----