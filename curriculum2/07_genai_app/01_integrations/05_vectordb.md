
-----

# Lesson: Vector Database \~ Build a Semantic Stock Recommendation System with ChromaDB + Sentence Transformers

### Overview

Have you ever wanted to ask your computer something like *“Show me pharma companies I can invest in”* and instantly get relevant companies back? That’s exactly what we’ll build today: a **semantic stock recommendation system**.

Instead of relying only on keyword search (which might miss results), we’ll use **embeddings** and a **vector database** ([**ChromaDB**](https://docs.trychroma.com/)) to understand meaning. This makes our system much smarter — it can recommend companies based on the *idea* in your query, not just exact words.

By the end of this lesson, you’ll have a working Python app that takes a natural-language query (like *“tech companies in India”*) and returns the **top 3 most relevant stocks**.

-----

### Learning Objectives

By the end of this project, you’ll be able to:

  * Understand what **vector databases** are and why they’re useful.
  * Explain what **embeddings** are and how they work in Generative AI.
  * Use the [**Sentence Transformers**](https://www.sbert.net/) library to create embeddings.
  * Store, upsert, and query vectors in [**ChromaDB**](https://docs.trychroma.com/).
  * Build a semantic recommender that accepts natural-language queries.
  * Understand **similarity search** (cosine similarity, dot product, etc.).
  * Spot and fix common issues when working with embeddings and ChromaDB.

-----

### Prerequisites & Setup

Before we dive in, let’s get your environment ready:

```bash
# Recommended: Python 3.9+
python3 -m venv venv
source venv/bin/activate   # (Linux/Mac)
venv\Scripts\activate      # (Windows)

# Install dependencies
pip install pandas chromadb
```

## Install CPU-only PyTorch

> Since we’ll be using Sentence Transformers (covered later), its installation can include CUDA components, which are large and time-consuming to download (over 1 GB). By installing the CPU-only version of PyTorch, you ensure that Sentence Transformers will run without CUDA and avoid those extra downloads.

From the [PyTorch site](https://pytorch.org/get-started/locally/), if you select **Compute Platform: CPU**, the install command is:

```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

> \*\*Important:-\*\*This makes sure you don’t pull in CUDA dependencies.

-----

### Install Sentence Transformers

After PyTorch is installed (CPU version), you can simply run:

```bash
pip install sentence-transformers
```

This will install the [Sentence Transformers](https://www.sbert.net/) library and use the CPU build of PyTorch.

-----

### Step 1 — Dataset

We’ll start with a small stock dataset (`stocks.csv`). Here’s a sample snippet:

Download the dataset from here - [stocks.csv](https://github.com/aryansamaria/dataset/blob/main/stocks.csv)

Let’s load and preview it:

```python
import pandas as pd

stocks_data = pd.read_csv("stocks.csv")
print("Display first 5 stocks")
print(stocks_data.head())
```

This shows us the structure: `symbol`, `company`, `description`, and `sector`.

-----

### Step 2 — Embeddings (The Secret Sauce)

Okay, let’s pause for a second. Imagine you’re looking at a giant pile of company descriptions — thousands of lines of text. Honestly? That can feel like a **headache**. Searching through all of that manually (or with simple keyword search) is messy and frustrating.

This is where **embeddings come to the rescue** — and trust me, embeddings are pure love in the AI world.

So what’s the magic?

  * We take our text (like *“Leading pharmaceutical company”*) and feed it into an **embedding model**.
  * The model runs it through clever algorithms (historically, things like [**Word2Vec**](https://en.wikipedia.org/wiki/Word2vec), [**GloVe**](https://nlp.stanford.edu/projects/glove/), or newer models like [**Sentence Transformers**](https://www.sbert.net/)).
  * These algorithms convert text into **vectors**: basically lists of numbers (floats, sometimes binary).

Think of it like creating a **map of meaning**:

  * Words and sentences with similar meaning end up *close together*.
  * Dissimilar ones are stored farther apart.

Example:

  * *“tone”* and *“tune”* → their vectors will be close (small difference).
  * *“tone”* and *“airplane”* → their vectors will be far apart (big difference).

Now here’s the thrilling part: when a user asks a question like *“Suggest me pharma companies to invest in”*, that question itself is **also converted into an embedding**.

  * The database doesn’t just look for matching words.
  * Instead, it compares the **question vector** with all the **company vectors**.
  * The closest matches (smallest difference in numbers) become the answers.

So in simple terms: embeddings let your system understand **meaning**, not just words. That’s why this project feels so magical\! ✨

-----

### Step 3 — Create Embeddings with Sentence Transformers

We’ll use the **all-MiniLM-L6-v2** model. It’s small, fast, and great for beginners.

```python
from sentence_transformers import SentenceTransformer

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")
print("Embedding dimension:", embedding_model.get_sentence_embedding_dimension())
```

This tells you the “size” of each vector (e.g., 384 numbers long).

-----

### Step 4 — Setting up ChromaDB

[**ChromaDB**](https://docs.trychroma.com/) is our **vector database**. Think of it like a smart filing cabinet that stores embeddings and can quickly tell you which are closest.

> \*\*Advise:-\*\*Setup the chromaDB in seperate file to keep the files segregated.

```python
import chromadb
from chromadb.utils import embedding_functions

CHROMADB_PATH = "data/vectorstore"
COLLECTION_NAME = "nse_companies"

# Use the same model for ChromaDB’s embedding function
transformer_ef = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

chroma_client = chromadb.PersistentClient(path=CHROMADB_PATH)

collection = chroma_client.create_collection(
    name=COLLECTION_NAME,
    embedding_function=transformer_ef
)
```

-----

If you encounter this error after running the program, remove the data created during the previous execution.

```python
 chromadb.errors.InternalError: Collection [nse_companies] already exists
```

### Step 5 — Preprocessing & Upserting Data

We’ll prepare our data into three parts:

  * **Documents**: The text to embed (company + description).
  * **IDs**: Stock symbols (unique keys).
  * **Metadata**: Extra info like sector.

<!-- end list -->

```python
documents, ids, metadatas = [], [], []

for _, row in stocks_data.iterrows():
    doc_text = f"Company: {row['company']}\nBusiness: {row['description']}"
    documents.append(doc_text)
    ids.append(row['symbol'])
    metadatas.append({
        "symbol": row["symbol"],
        "company": row["company"],
        "description": row["description"][:20],  # short snippet
        "sector": row["sector"]
    })

collection.upsert(
    ids=ids,
    documents=documents,
    metadatas=metadatas
)
```

“Upsert” means **update if exists, insert if not**. Handy for refreshing data.

-----

### Step 6 — Querying & Recommendations

Now the fun part\! Let’s ask:
*"Suggest me pharma companies to invest in."*

```python
query = input("Tell me your query: ")

results = collection.query(
    query_texts=[query],
    n_results=3
)

for rank, company_id in enumerate(results["ids"][0], start=1):
    print(f"{rank}: {results['metadatas'][0][rank-1]['company']}")
```

-----

### How Similarity Search Works

  * **Cosine Similarity** measures the *angle* between two vectors.
  * If angle = 0° → perfect match.
  * Example:
      * Vector A = (1, 1), Vector B = (2, 2) → cosine similarity = 1 (identical meaning).
      * Vector A = (1, 0), Vector B = (0, 1) → cosine similarity = 0 (totally unrelated).

That’s why “pharma” and “healthcare” are close in embedding space.

-----

### Example Run

```text
Tell me what industry you want to invest in:
Insert Company-> pharma companies

1: Sun Pharma
2: Dr. Reddy’s
3: Cipla
```

-----

## Troubleshooting & Pitfalls

  * **Error: mismatch in embedding size** → Make sure both ChromaDB and your code use the same model (`all-MiniLM-L6-v2`).
  * **Persistence path error** → Ensure `data/vectorstore` directory exists.
  * **Memory issues** → Batch embeddings (e.g., 100 rows at a time).

-----

## Extensions & Next Steps

  * Add **metadata filtering** (e.g., only “Technology” companies).
  * Try other vector DBs ([Pinecone](https://www.pinecone.io/), [Weaviate](https://weaviate.io/), [FAISS](https://faiss.ai/)).
  * Connect to an **LLM** and build RAG (Retrieval Augmented Generation).

-----

## Mini Exercises

1.  Modify the dataset to include at least 2 new companies. Re-run the query and see if results change.
2.  Change `n_results=3` to `n_results=5` and observe the difference.
3.  Add `"market_cap"` as extra metadata and print it with results.

-----

## Resources

  * [ChromaDB Docs](https://docs.trychroma.com/)
  * [Sentence Transformers](https://www.sbert.net/)
  * [Vector Databases Explained](https://www.pinecone.io/learn/vector-database/)

-----

# Submission Guidelines

### GitHub Submission

  * **Your Task:** Take the screenshots of the logs in the terminal.
  * **Project Upload:** Push the **entire project directory** and **screenshots** to your GitHub repository.
  * **README File (Optional but Recommended):** Add a short `README.md` explaining what your bot does and how to run it.

### Screenshot Submission

  * If your bot runs successfully → upload the **screenshot of conversation logs** with your GitHub repo link.
  * If you face issues or errors → upload a **screenshot of the error logs** in the image upload section instead.

-----