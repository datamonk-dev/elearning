
-----

Welcome to one of the most practical and powerful skills in the world of Generative AI: text classification. It might sound a bit technical, but trust me, it's like teaching a computer to sort and label information, and you're about to learn how to do it.

Don't worry if some of these concepts are new. We'll walk through it step-by-step, and you'll see how intuitive it can be. Let's get started\!

### 1\. Introduction: Teaching AI to Sort and Label Text

So, what is **text tagging or classification**?

Imagine you have a giant pile of mail. You'd probably sort it into different bins: "Bills," "Personal Letters," "Junk Mail." That's exactly what text classification is\! We're teaching an AI model to read a piece of text and "tag" it with a specific label.

This is incredibly useful in the real world:

  * **Sentiment Analysis:** Is a customer review on your website **positive**, **negative**, or **neutral**? This helps businesses quickly understand customer feedback.
  * **Language Detection:** Is a support ticket written in **English**, **Spanish**, or **Japanese**? This helps route the ticket to the correct support team.
  * **Content Moderation:** Is a user's comment **aggressive** or **toxic**? This can help keep online communities safe by flagging harmful content.

In this guide, we'll build a simple tool that can look at a sentence and tell us the sentiment, language, and aggressiveness all at once\!

-----

### 2\. Setup: Getting Your Tools Ready

Every great project starts with setting up your workshop. For us, this means installing a couple of essential Python libraries and getting an API key.

First, you'll need to install **LangChain**, which is a fantastic framework that makes it easier to build applications with Large Language Models (LLMs).

```bash
pip install langchain
pip install -U langchain-core"
```

Next, you need an **API key**. Think of an API key as a secret password that lets your code talk to a powerful AI model hosted by a company like Google or OpenRouter.

For this example, we're using **OpenRouter**, which you already have with you in your .env.

-----

### 3\. Initialize Model: Waking Up the AI Brain

Now that we have our keys, let's write some code to connect to the AI model.

First, we use a helper library called `dotenv` to load our secret key from the `.env` file. Then, we initialize the chat model using LangChain.

```python
import os
from langchain.chat_models import init_chat_model

# Loads the variables from your .env file here

# Here, we connect to the model!
model = init_chat_model("openai/gpt-4o-mini",
                        model_provider="openai",
                        base_url="https://openrouter.ai/api/v1",
                        api_key = # here will come your api_key that is stored in .env)
```

Think of this step as plugging in the power cord and turning on the computer. We're telling LangChain which model we want to use (`gpt-4o-mini`), where to find it (at OpenRouter's URL), and giving it the key to get access.

-----

### 4\. Define Tagging Prompt: Giving Clear Instructions

The most important part of working with an LLM is giving it clear instructions. This is called **prompting**. For our classification task, we'll create a simple template.

An analogy here is creating a fill-in-the-blanks worksheet. The instructions are always the same, but the text you want to analyze changes.

```python
from langchain_core.prompts import ChatPromptTemplate

tagging_prompt = ChatPromptTemplate.from_template(
    """
Extract the desired information from the following passage.

Only extract the properties mentioned in the 'Classification' function.

Passage:
{input}
"""
)
```

See that `{input}` part? That's our placeholder. We'll put the text we want to analyze there. We're telling the model exactly what to do: "Extract information from the passage and *only* give me the properties I'm about to define."

-----

### 5\. Define Schema with Pydantic: Creating a Blueprint for the Output

This is where the real magic begins\!

If you just ask an LLM a question, it might answer in a full sentence, a list, or some other format. This can be messy and unpredictable for a computer program to understand.

We need the output to be perfectly structured **every single time**. To do this, we'll create a "blueprint" for the output using a library called **[Pydantic](https://docs.pydantic.dev/latest/)**.

Think of Pydantic as creating a cookie-cutter. You define the exact shape you want, and the LLM will be forced to produce output that fits that shape perfectly.

```python
from pydantic import BaseModel, Field

class Classification(BaseModel):
    sentiment: str = Field(description="The sentiment of the text")
    aggressiveness: int = Field(
        description="How aggressive the text is on a scale from 1 to 10"
    )
    language: str = Field(description="The language the text is written in")
```

Here's what we're doing:

  * We've defined a blueprint called `Classification`.
  * It **must** have a `sentiment` that is text (`str`).
  * It **must** have an `aggressiveness` level that is a whole number (`int`).
  * It **must** have a `language` that is text (`str`).

The `description` part is a super helpful tip for the LLM\! It clarifies exactly what kind of information should go into each slot of our blueprint.

-----

## 6\. Structured Output with LLM: Attaching the Blueprint

Now we combine our model and our Pydantic blueprint. This tells LangChain, "Hey, whenever you use this model, I want you to force the output into my `Classification` shape."

It’s like attaching our cookie-cutter directly to the AI's output nozzle.

```python
# Create a new version of the LLM that is "structured"
structured_llm = model.with_structured_output(Classification)
```

That one line of code is incredibly powerful. It ensures we get clean, predictable, and usable data every time. This will make your life as a developer so much easier\!

-----

## 7\. Example Run: Putting It All Together\!

Alright, it's time to see our creation in action. Let's give it a sentence and see what it does.

```python
if __name__ == "__main__":
    # 1. Our sample text
    inp = "Hey good to to see you! how are you today?"

    # 2. We fill in our prompt template with the input
    prompt = tagging_prompt.invoke({"input": inp})

    # 3. We send the prompt to our structured LLM
    response = structured_llm.invoke(prompt)

    # 4. We print the beautiful, structured result!
    print(response)
```

When you run this code, you'll get a clean, structured output that looks something like this:

```
sentiment='Positive' aggressiveness=1 language='English'
```

Look at that\! It's not just a random string of text. It's a perfect Python object that matches our `Classification` blueprint. You can now easily access each piece of information in your code, like `response.sentiment` or `response.aggressiveness`.

You've just successfully instructed an AI to analyze text and return the data in a perfectly structured format. That's a huge step\! Keep experimenting with different input sentences and see how it responds.
