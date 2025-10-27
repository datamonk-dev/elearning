# Reusable Datasets in DeepEval

### What is a Reusable Dataset?

A **reusable dataset** in DeepEval is a structured collection of test cases that can be loaded from external files (JSON or CSV) and used repeatedly across multiple evaluation runs. Instead of hardcoding test cases in your Python scripts, you store them in data files that can be:

- Shared across teams
- Version controlled
- Modified without changing code
- Used for continuous testing
- Standardized for benchmarking

## Key Advantages

## 1. **Separation of Concerns**
- Test data is separate from evaluation logic
- Non-technical team members can update test cases
- Easier to maintain and update

## 2. **Reusability**
- Same dataset can be used across different projects
- Run evaluations multiple times with the same data
- Compare results over time as your model improves

## 3. **Scalability**
- Easily add or remove test cases
- Handle hundreds or thousands of test cases efficiently
- No need to redeploy code for data changes

## 4. **Version Control**
- Track changes to test cases over time
- Roll back to previous versions if needed
- Collaborate using Git or other VCS

## 5. **Standardization**
- Create industry-standard benchmarks
- Ensure consistent evaluation criteria
- Share datasets across organizations

---

## Code Walkthrough

## Block 1: Import Dependencies

```python
import os
import json
import csv
from dotenv import load_dotenv
from deepeval import evaluate
from deepeval.test_case import LLMTestCase
from deepeval.metrics import (
    AnswerRelevancyMetric,
    FaithfulnessMetric,
    HallucinationMetric,
)
```

**Purpose:** Imports all necessary libraries for:
- File operations (`os`, `json`, `csv`)
- Environment variable management (`dotenv`)
- DeepEval evaluation framework
- Test case creation
- Evaluation metrics

---

## Block 2: API Configuration

```python
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv("OPENROUTER_API_KEY")
os.environ["OPENAI_BASE_URL"] = "https://openrouter.ai/api/v1"
```

**Purpose:** 
- Loads environment variables from `.env` file
- Configures OpenRouter as the LLM provider (instead of direct OpenAI)
- Sets the API key and base URL for model access

**Why OpenRouter?** 
OpenRouter provides access to multiple LLM models through a single API, offering flexibility in model selection.

---

## Block 3: Dataset Path Configuration

```python
DATASET_PATH = "my_evaluation_dataset.json"  # or .csv
```

**Purpose:** 
- Defines the path to your dataset file
- Supports both JSON and CSV formats
- Makes it easy to switch between different datasets

---

## Block 4: Universal Dataset Loader Function

```python
def load_dataset(file_path: str):
    """Universal loader for JSON or CSV test cases."""
    if file_path.endswith(".json"):
        with open(file_path, "r") as f:
            data = json.load(f)
    elif file_path.endswith(".csv"):
        with open(file_path, "r") as f:
            reader = csv.DictReader(f)
            data = list(reader)
    else:
        raise ValueError("Unsupported file type. Use .json or .csv")
```

**Purpose:** 
- Detects file type (JSON or CSV)
- Loads data accordingly
- Provides error handling for unsupported formats

**How it works:**
1. Checks file extension
2. Opens file in read mode
3. Parses JSON or CSV into Python dictionaries
4. Returns raw data for processing

---

## Block 5: Test Case Conversion

```python
    test_cases = []
    for item in data:
        test_cases.append(
            LLMTestCase(
                input=item["input"],
                actual_output=item["actual_output"],
                expected_output=item["expected_output"],
                context=item.get("context", []),
                retrieval_context=item.get("retrieval_context", []),
            )
        )
    return test_cases
```

**Purpose:** 
- Converts raw data into `LLMTestCase` objects
- Each test case contains:
  - `input`: The question or prompt
  - `actual_output`: The LLM's response
  - `expected_output`: The desired/correct response
  - `context`: Additional context (optional)
  - `retrieval_context`: Retrieved documents for RAG systems (optional)

**Note:** Uses `.get()` for optional fields to prevent errors if they're missing.

---

## Block 6: Load and Display Dataset

```python
dataset = load_dataset(DATASET_PATH)
print(f"Loaded {len(dataset)} test cases from {DATASET_PATH}\n")
```

**Purpose:** 
- Executes the loader function
- Creates a list of test cases
- Confirms successful loading with a count

---

## Block 7: Define Evaluation Metrics

```python
answer_relevance = AnswerRelevancyMetric(threshold=0.7, model="gpt-4o-mini")
faithfulness = FaithfulnessMetric(threshold=0.7, model="gpt-4o-mini")
hallucination = HallucinationMetric(threshold=0.5, model="gpt-4o-mini")
```

**Purpose:** Initializes three evaluation metrics:

1. **AnswerRelevancyMetric (0.7 threshold)**
   - Measures if the answer addresses the question
   - Score ≥ 0.7 means the answer is relevant

2. **FaithfulnessMetric (0.7 threshold)**
   - Checks if the answer is grounded in provided context
   - Prevents making up information beyond the context

3. **HallucinationMetric (0.5 threshold)**
   - Detects if the model fabricated information
   - Lower threshold (0.5) is more lenient

**Note:** All metrics use `gpt-4o-mini` as the judge model to evaluate responses.

---

## Block 8: Run Evaluation

```python
print(" Running Evaluation...\n")
results = evaluate(dataset, metrics=[answer_relevance, faithfulness, hallucination])
print("\n Evaluation Complete!\n")
```

**Purpose:** 
- Executes evaluation on all test cases
- Applies all three metrics to each test case
- Returns comprehensive results with scores and feedback
- Provides visual feedback during execution

---

### Dataset Format Examples

## JSON Format

```json
[
  {
    "input": "What is the capital of France?",
    "actual_output": "The capital of France is Paris.",
    "expected_output": "Paris",
    "context": ["France is a country in Europe with Paris as its capital."],
    "retrieval_context": ["Paris is the capital and most populous city of France."]
  }
]
```

## CSV Format

```csv
input,actual_output,expected_output,context,retrieval_context
"What is the capital of France?","The capital of France is Paris.","Paris","France is a country in Europe.","Paris is the capital of France."
```

---

## Best Practices

1. **Organize test cases by category** (e.g., factual, reasoning, creative)
2. **Include diverse examples** to cover edge cases
3. **Version your datasets** alongside your code
4. **Document expected behavior** in the expected_output field
5. **Regularly update** as your model evolves
6. **Use meaningful file names** (e.g., `qa_medical_v1.json`)

---

### Common Use Cases

- **Regression testing:** Ensure model updates don't break existing functionality
- **A/B testing:** Compare different models on the same dataset
- **Continuous integration:** Automate evaluation in CI/CD pipelines
- **Benchmarking:** Compare your model against industry standards
- **Quality assurance:** Regular checks before production deployment

---

### Summary

Reusable datasets transform LLM evaluation from ad-hoc testing to systematic, repeatable quality assurance. By storing test cases externally, you gain flexibility, maintainability, and the ability to scale your evaluation process efficiently.

### Goal
combine all this block and  make  functional code.
### Submission Guidelines

#### GitHub Submission

  * **Your Task:** Take the screenshots of the answers which comes after running the program.
  * **Project Upload:** Push the **entire project directory** and **screenshots** to your GitHub repository.
  * **README File (Optional but Recommended):** Add a short `README.md` explaining what your bot does and how to run it.

#### Screenshot Submission

  * If your bot runs successfully → upload the **screenshot of conversation logs** with your GitHub repo link.
  * If you face issues or errors → upload a **screenshot of the error logs** in the image upload section instead.
