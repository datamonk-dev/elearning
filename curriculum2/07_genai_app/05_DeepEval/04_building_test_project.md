# Testing Chatbots with DeepEval

## Overview
Learn how to transform your simple chatbot into a testable system using DeepEval to measure quality and accuracy.

---

### Part 1: Your Original Chatbot

Your chatbot is straightforward:
1. Takes user input
2. Sends it to the LLM via LangChain
3. Returns an answer

```python
chain = prompt | llm | output_parser
result = chain.invoke({'question': user_input})
```
```
from openai import OpenAI
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os
from dotenv import load_dotenv
load_dotenv()
OPENROUTER_API_KEY=os.getenv("OPENROUTER_API_KEY")

prompt=ChatPromptTemplate.from_messages(
        [
            ("system","you are a helpful assitant just try to answer user query"),
            ("user","question:{question}")
            ]
        )
llm = ChatOpenAI(
    model="openai/gpt-4o-mini",
    openai_api_key=OPENROUTER_API_KEY,
    openai_api_base="https://openrouter.ai/api/v1"
)

output_parser=StrOutputParser()
chain=prompt|llm|output_parser
print("enter exit for quit")
while True:
    user_input=input("you..")
    if user_input=="exit":
        break
    else:
        result=chain.invoke({'question':user_input})
    print(result)
```

**Problem:** How do you know if the answers are good? 🤔

---

### Part 2: What is DeepEval?

DeepEval is a testing framework that checks:
- ✅ Is the answer relevant?
- ✅ Is it faithful to the context?
- ✅ Is it hallucinating (making things up)?

---

### Part 3: The Transformation - Step by Step

## Step 1: Keep Your Chatbot Chain
Nothing changes here! Same prompt, LLM, and chain.

```python
chain = prompt | llm | output_parser
answer = chain.invoke({"question": user_question})
```

## Step 2: Create an LLMTestCase
This is where the magic happens! You package everything into a test case.

```python
test_case = LLMTestCase(
    input=user_question,              # What user asked
    actual_output=answer,              # What chatbot answered
    expected_output="Narendra Modi",   # What you expected
    context=context,                   # Background info
    retrieval_context=retrieval_context # Retrieved documents
)
```

**Think of it as a report card:**
- **Input:** The question
- **Actual Output:** What your chatbot said
- **Expected Output:** The ideal answer
- **Context:** Information the chatbot should use
- **Retrieval Context:** Documents fetched (for RAG systems)

### Step 3: Define Quality Metrics
These are your grading criteria:

```python
metrics = [
    AnswerRelevancyMetric(threshold=0.7),  # Is answer relevant?
    FaithfulnessMetric(threshold=0.7),     # Does it stick to facts?
    HallucinationMetric(threshold=0.5),    # Is it making things up?
]
```

**Thresholds:** Minimum score to pass (0.7 = 70%)

## Step 4: Run the Evaluation

```python
results = evaluate([test_case], metrics=metrics)
```

DeepEval automatically:
1. Checks each metric
2. Scores your chatbot
3. Shows pass/fail results

---

### Part 4: Key Differences

| Original Chatbot | With DeepEval Testing |
|-----------------|----------------------|
| Just returns answer | Returns answer + quality scores |
| No quality check | Measures relevancy, faithfulness, hallucination |
| Manual verification | Automated testing |
| Good for chatting | Good for production apps |

---

### Part 5: Important Environment Setup

```python
os.environ["OPENAI_API_KEY"] = OPENROUTER_API_KEY
os.environ["OPENAI_BASE_URL"] = "https://openrouter.ai/api/v1"
```

**Why?** DeepEval needs to call the LLM to evaluate responses. It uses the same API credentials.

---

### Part 6: Understanding Context vs Retrieval Context

## Context
Background information the answer should be based on.
```python
context = ["The current Prime Minister of India is Narendra Modi, serving since 2014."]
```

### Retrieval Context
Documents your RAG system retrieved (can be multiple).
```python
retrieval_context = [
    "The current Prime Minister of India is Narendra Modi, serving since 2014.",
    "The current Chief Minister of Rajasthan is Bhajanlal Sharma"
]
```

---

### Quick Example Flow

```
User asks: "Who is PM of India?"
           ↓
Chatbot answers: "Narendra Modi is the current Prime Minister of India since 2014."
           ↓
Create LLMTestCase with question, answer, expected output, context
           ↓
Run 3 metrics (Relevancy, Faithfulness, Hallucination)
           ↓
Get scores: ✅ Relevancy: 0.95 | ✅ Faithfulness: 0.88 | ✅ Hallucination: 0.12
           ↓
All passed! 🎉
```

---


---

## Summary

**Before:** Chatbot → Answer → Hope it's good 🤞

**After:** Chatbot → Answer → Test with metrics → Know it's good ✅

The transformation is simple: wrap your chatbot output in `LLMTestCase` and let DeepEval grade it automatically!
### Goal
## Problem Statement

Develop a simple chatbot evaluation system that measures the quality of a language model’s responses using automated metrics.

The system should:

Accept a user’s question as input.

Generate a response using an LLM (via OpenRouter API).

Evaluate the generated response using DeepEval metrics — Answer Relevancy, Faithfulness, and Hallucination.

Compare the chatbot’s actual response with an expected output and provided context.

Display detailed metric scores and evaluation results.
### Submission Guidelines

#### GitHub Submission

  * **Your Task:** Take the screenshots of the answers which comes after running the program.
  * **Project Upload:** Push the **entire project directory** and **screenshots** to your GitHub repository.
  * **README File (Optional but Recommended):** Add a short `README.md` explaining what your bot does and how to run it.

#### Screenshot Submission

  * If your bot runs successfully → upload the **screenshot of conversation logs** with your GitHub repo link.
  * If you face issues or errors → upload a **screenshot of the error logs** in the image upload section instead.
