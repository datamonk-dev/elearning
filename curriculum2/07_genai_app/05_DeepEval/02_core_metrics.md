

---

## Project A: Answer Relevancy Metric

**Goal:** Check if the chatbot answers the user's question correctly.

### Code Example

```python
import os
from dotenv import load_dotenv
from deepeval import evaluate
from deepeval.test_case import LLMTestCase
from deepeval.metrics import AnswerRelevancyMetric

# 1️⃣ Load OpenRouter API key
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv("OPENROUTER_API_KEY")
os.environ["OPENAI_BASE_URL"] = "https://openrouter.ai/api/v1"

# 2️⃣ Define test case
test_case = LLMTestCase(
    input="What is the capital of France?",
    actual_output="Paris is the capital of France.",
    expected_output="Paris"
)

# 3️⃣ Define metric
metric = AnswerRelevancyMetric(threshold=0.7, model="gpt-4o-mini")

# 4️⃣ Run evaluation
evaluate([test_case], metrics=[metric])
```

### Explanation

- Evaluates whether the model's answer is relevant to the question
- A score ≥ 0.7 passes the test
- Uses OpenRouter with gpt-4o-mini for scoring

---

## Project B: Hallucination Detection Metric

**Goal:** Detect if the chatbot invents facts that are not present in the context.

### Code Example

```python
import os
from dotenv import load_dotenv
from deepeval import evaluate
from deepeval.test_case import LLMTestCase
from deepeval.metrics import HallucinationMetric

# 1️⃣ Load OpenRouter
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv("OPENROUTER_API_KEY")
os.environ["OPENAI_BASE_URL"] = "https://openrouter.ai/api/v1"

# 2️⃣ Define test case with context
test_case = LLMTestCase(
    input="Who wrote 'Hamlet'?",
    actual_output="Hamlet was written by Shakespeare.",
    context=["William Shakespeare wrote Hamlet, Macbeth, and Othello."]
)

# 3️⃣ Define metric
metric = HallucinationMetric(threshold=0.5, model="gpt-4o-mini")

# 4️⃣ Run evaluation
evaluate([test_case], metrics=[metric])
```

### Explanation

- Checks if the output invents false information
- A score of 0 indicates no hallucination
- The test passes if the threshold ≥ score

---

## Project C: Faithfulness Metric

**Goal:** Check if the output is factually consistent with the provided retrieval context.

### Code Example

```python
import os
from dotenv import load_dotenv
from deepeval import evaluate
from deepeval.test_case import LLMTestCase
from deepeval.metrics import FaithfulnessMetric

# 1️⃣ Load OpenRouter
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv("OPENROUTER_API_KEY")
os.environ["OPENAI_BASE_URL"] = "https://openrouter.ai/api/v1"

# 2️⃣ Define test case
test_case = LLMTestCase(
    input="What time does the library open?",
    actual_output="The library opens at 8 AM on weekdays.",
    retrieval_context=["The library opens at 8 AM from Monday to Friday."]
)

# 3️⃣ Define metric
metric = FaithfulnessMetric(threshold=0.7, model="gpt-4o-mini")

# 4️⃣ Run evaluation
evaluate([test_case], metrics=[metric])
```

### Explanation

- Compares the model output to the retrieval context
- A score ≥ 0.7 indicates the output is factually correct
- Ensures the response aligns with the provided information





## Summary

✅ These four projects cover the following key metrics:

- **Answer Relevancy / Accuracy**
- **Hallucination Detection**
- **Faithfulness**


Each file can be run separately and independently. All examples use OpenRouter (gpt-4o-mini) for scoring LLM outputs.

### Getting Started

1. Install required packages:
   ```bash
   pip install deepeval python-dotenv
   ```

2. Set up your `.env` file:
   ```
   OPENROUTER_API_KEY=your_api_key_here
   ```

3. Run each project file to test different metrics!

