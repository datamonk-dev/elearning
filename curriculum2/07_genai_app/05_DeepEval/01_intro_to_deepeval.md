###  1. What is DeepEval?

DeepEval is an open-source LLM evaluation framework that helps you test and benchmark your LLM applications — like chatbots, RAG pipelines, summarization systems, and agents.

It's like unit testing for AI, but with semantic understanding — it doesn't just compare text; it measures meaning, faithfulness, coherence, relevance, etc.

##  2. Why DeepEval and LLM Testing?

When you build with LangChain, your app often:

- Calls multiple models/tools
- Generates long or creative answers
- Integrates retrieval (RAG), memory, or agents

###  The problem:
- You can't rely on exact string matching for correctness
- You need semantic metrics (is it relevant? faithful? factual? coherent?)

###  DeepEval provides:

- Automated quality checks for LLM outputs
- Custom metrics to match your use case
- Continuous evaluation to track changes over time 
# 3. Getting Started with DeepEval

## Installation

```bash
pip install deepeval
```
# 🧠 DeepEval — Core Evaluation Metrics Guide

DeepEval is an open-source evaluation framework for LLMs that helps you **automatically test model outputs** for **accuracy**, **relevance**, **faithfulness**, **coherence**, and **hallucination detection**.  
It can also be extended with **custom metrics** to measure tone, politeness, or domain-specific behavior.

---

## 🧩 Basic Structure

The core process in DeepEval involves:

1. Creating a **test case**
2. Defining one or more **metrics**
3. Running the test using `assert_test()`

### 🧾 Example

```python
from deepeval import assert_test
from deepeval.test_case import LLMTestCase
from deepeval.metrics import AnswerRelevancyMetric

# Create test case with input, actual_output, and an optional expected_output
test_case = LLMTestCase(
    input="What is the capital of France?",
    actual_output="Paris is the capital of France.",
    expected_output="Paris"
)

# Define a metric with a passing threshold
metric = AnswerRelevancyMetric(threshold=0.7)

# Run the test against the defined metric(s)
assert_test(test_case, [metric])
```
### Core Evaluation Metrics

DeepEval provides multiple built-in metrics, categorized by their purpose and use case.

1. ## Accuracy & Relevance Metrics
Answer Relevancy Metric

Measures if the LLM’s response directly answers the user’s question
```
from deepeval.metrics import AnswerRelevancyMetric

metric = AnswerRelevancyMetric(
    threshold=0.7,
    model="gpt-4"  # LLM used for evaluation (you can use cheaper models)
)
```
## Contextual Relevancy Metric

Evaluates whether the retrieved context (in RAG systems) is relevant to the user query
```
from deepeval.metrics import ContextualRelevancyMetric

metric = ContextualRelevancyMetric(threshold=0.7)
```
2. ## Coherence Metric

Evaluates the logical flow and internal consistency of the response.
Useful for long-form text or conversational coherence.
```
from deepeval.metrics import CoherenceMetric

metric = CoherenceMetric(threshold=0.7)
```
3. ## Hallucination Detection

Detects when the LLM invents facts that are not in the provided context.
Requires the context field in the test case.
```
from deepeval.metrics import HallucinationMetric
from deepeval.test_case import LLMTestCase

# Context is required for hallucination and faithfulness metrics
test_case = LLMTestCase(
    input="What did the document say?",
    actual_output="The document mentions XYZ",
    context=["Actual document content here"]
)

metric = HallucinationMetric(threshold=0.5)
assert_test(test_case, [metric])
```
4. ## Faithfulness Evaluation

Measures whether the output is factually consistent with the provided context.
It is the inverse of the hallucination metric.
```
from deepeval.metrics import FaithfulnessMetric
from deepeval.test_case import LLMTestCase

test_case = LLMTestCase(
    input="Summarize the document.",
    actual_output="The document states that Python is faster than C.",
    context=["The document discusses Python as an easy-to-learn language, not faster than C."]
)

metric = FaithfulnessMetric(
    threshold=0.7,
    model="gpt-4"
)

assert_test(test_case, [metric])
```

5. ## Customizing Metrics

You can build custom metrics by extending the BaseMetric class.
This allows you to evaluate model outputs on any criteria you define — tone, politeness, style, or domain-specific accuracy.
```
Example: Custom Tone Metric
from deepeval.metrics import BaseMetric
from deepeval.test_case import LLMTestCase

class CustomToneMetric(BaseMetric):
    # Constructor to set the threshold
    def __init__(self, threshold: float = 0.5):
        self.threshold = threshold
        
    # Main logic for calculating the score
    def measure(self, test_case: LLMTestCase):
        # Example: Check for polite tone keywords
        polite_keywords = ["please", "thank you", "kindly"]
        text = test_case.actual_output.lower()
        self.score = 1.0 if any(word in text for word in polite_keywords) else 0.0
        
        # Determine success based on threshold
        self.success = self.score >= self.threshold
        return self.score
    
    # Required method to report success
    def is_successful(self):
        return self.success
    
    # Required property to name the metric
    @property
    def __name__(self):
        return "Custom Tone Metric"

# Example Usage
test_case = LLMTestCase(
    input="How can I reset my password?",
    actual_output="Please go to your settings and reset it. Thank you!"
)

metric = CustomToneMetric(threshold=0.6)
assert_test(test_case, [metric])
```

If the model response contains polite language (e.g., “please”, “thank you”), the test passes.

