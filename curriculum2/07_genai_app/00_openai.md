

---

# Getting Started with the OpenAI API

Welcome! You’re about to take your very first steps into building with Generative AI using the OpenAI API. Don’t worry—if this feels like a lot, we’ll go slowly and break it down piece by piece. By the end, you’ll know how to:

* Set up your OpenAI account and get your **API key**
* Generate your first text output from the AI
* Understand **models**, **temperature**, and why they matter
* See the difference between **normal vs streaming responses**
* Work with **structured output** to make the AI return data in neat formats

Let’s begin.

---

## Step 1: Create Your OpenAI Account & API Key

Before your code can talk to OpenRouter's servers, it needs an **API key**. Think of it like a Wi-Fi password—without it, you can’t connect.

1. Go to **[OpenRouter](https://openrouter.ai/)** and sign up.
2. In the search bar search for model named openai/gpt-4o, and then head to **API Keys**.
3. Click **Create new API Key**.
4. Copy and save it somewhere safe (don’t share it publicly—treat it like your ATM PIN ).

 As openai is not free we are using **[OpenRouter](https://openrouter.ai/)**, which acts as a gateway to OpenAI and other models. It’s a nice option if you want flexibility or cheaper pricing.

---

## Step 2: Your First Text Generation

Setup the environment

```bash
pip install virtualenv
```

Now create a virtual environment

```bash
virtualenv venv
```

Activate the environment

```bash
source venv/bin/activate
```

Now install Openai

```bash
pip install openai
```

Here’s a simple Python script to generate text using OpenRouter:

```python
from openai import OpenAI

# Step 1: Initialize the client with OpenRouter base URL + your key
client = OpenAI(
  base_url="https://openrouter.ai/api/v1",
  api_key="<OPENROUTER_API_KEY>", # it will be good if you use .env for all your secrets
)

# Step 2: Send a request
completion = client.chat.completions.create(
  extra_headers={
    "HTTP-Referer": "<YOUR_SITE_URL>",  # Optional (helps rankings)
    "X-Title": "<YOUR_SITE_NAME>",      # Optional (helps rankings)
  },
  model="openai/gpt-4o",
  messages=[
    {"role": "user", "content": "Write a short, friendly poem about coding."}
  ]
)

# Step 3: Print the output
print(completion.choices[0].message.content)
```

### Explaining the code:

* `client = OpenAI(...)`: Connects your program to OpenRouter.
* `base_url="https://openrouter.ai/api/v1"`: Tells the client to use OpenRouter’s servers.
* `api_key="..."`: Your personal key to authenticate requests.
* `model="openai/gpt-4o"`: You choose **which AI brain** to use.
* `messages=[...]`: The conversation—you play the role of “user,” the AI replies as “assistant.”
* `print(...)`: Shows the AI’s answer.

---

## Understanding Models

When you see names like `gpt-3.5`, `gpt-4.1`, or `gpt-4.1-mini`, here’s what they mean:

* **GPT-3.5** → Smaller, faster, cheaper. Great for quick tasks.
* **GPT-4.1** → More powerful, better reasoning, but heavier.
* **GPT-4.1-mini** → A lightweight version of GPT-4.1. Fast, cheap, and still pretty smart.

Think of it like phones: a **flagship model** (GPT-4.1) vs. a **budget-friendly model** (GPT-4.1-mini). Both can make calls, but one has a better camera, more features, and costs more.

---

## Step 3: The Temperature Setting

When generating text, you can also control the **creativity** of the AI using the `temperature` parameter.

* **Low temperature (0–0.3)** → The AI is very predictable and factual.
* **High temperature (0.7–1.0)** → The AI gets more creative, fun, and sometimes surprising.

### Example:

```python
completion = client.chat.completions.create(
  model="openai/gpt-4o",
  messages=[{"role": "user", "content": "Suggest a tagline for a coffee shop"}],
  temperature=0.2
)
print(completion.choices[0].message.content)
```

☕ With `temperature=0.2`:

> *“Fresh coffee, fresh start.”*

```python
completion = client.chat.completions.create(
  model="openai/gpt-4o",
  messages=[{"role": "user", "content": "Suggest a tagline for a coffee shop"}],
  temperature=0.9
)
print(completion.choices[0].message.content)
```

☕ With `temperature=0.9`:

> *“Awaken your inner superhero—one cup at a time!”*

 Temperature = creativity dial.

---

## Step 4: Normal vs Streaming Responses

By default, when you make a request, the AI waits until the **whole response is ready**, then sends it back.

But sometimes you want the text **as it’s being typed**—like ChatGPT does. That’s where **streaming** comes in.

### Normal (non-streaming)

* You ask a question → wait  → get the whole answer at once.

### Streaming

* You ask a question → words start appearing immediately, one by one.
* Feels faster and more natural.

### Example in Code:

```python
with client.responses.stream(
    model="openai/gpt-4o-mini"",
    input="Write a story about a robot learning to cook pasta."
) as stream:
    for event in stream:
        if event.type == "response.output_text.delta":
            print(event.delta, end="", flush=True)
    final_response = stream.get_final_response()
```

Here’s what happens:

* `client.responses.stream(...)`: Tells OpenAI you want streaming.
* `for event in stream`: You receive the text chunk by chunk.
* `event.delta`: Each new piece of text.

Result: You see the story “typed out” in real time.

---

## Step 5: Structured Output

Sometimes, you don’t just want text—you want the AI to **give you data in a clear format**. That’s where **structured output** (like JSON) comes in.

Example:

```python
completion = client.chat.completions.create(
  model="openai/gpt-4o",
  messages=[{"role": "user", "content": "Hi, I'm Sam, 25 years old, and I love Python!"}],
  response_format={
    "type": "json_schema",
    "json_schema": {
      "name": "UserInfo",
      "schema": {
        "type": "object",
        "properties": {
          "name": {"type": "string"},
          "age": {"type": "integer"},
          "favorite_language": {"type": "string"}
        },
        "required": ["name", "age", "favorite_language"]
      }
    }
  }
)

print(completion.choices[0].message.content)
```

Expected output:

```json
{
  "name": "Sam",
  "age": 25,
  "favorite_language": "Python"
}
```

> You can aslo use ```max_tokens=1024``` so that you can control the size fo your output at a time.

 Why is this useful?

* For a **resume parser**, you can reliably get fields like `skills`, `experience`, `education`.
* For a **chatbot**, you can store `name`, `email`, `issue` in a neat database.

Compare this to plain text—it’s neat, structured, and ready for your program to use.

---

## Real-World Applications

* **Chatbots**: Stream responses for a more natural, “typing” feel.
* **Data Extraction**: Structured outputs to fill forms or databases automatically.
* **Creative Writing**: Use higher temperature for more playful ideas.
* **Technical Writing**: Keep temperature low for consistent answers.

---

## Pro Tips for Beginners

* Start with small, fun prompts: *“Tell me a joke about JavaScript bugs.”*
* Experiment with temperature to see the difference.
* Try comparing **normal vs streaming** outputs in your own app.
* Practice structured outputs—they’re a game-changer in real-world projects.
* Keep your API key safe (never push it to GitHub!).

---

## Further Resources

* [OpenAI API Docs](https://platform.openai.com/docs/)
* [OpenRouter Docs](https://openrouter.ai/docs)
* [Beginner’s Guide to APIs](https://www.geeksforgeeks.org/software-testing/what-is-an-api/)

---

 **Remember:** You don’t have to master everything in one go. Start with simple text generation, then slowly add streaming and structured output as you grow comfortable. Each experiment builds your skills—and soon you’ll be building your own GenAI apps!

---