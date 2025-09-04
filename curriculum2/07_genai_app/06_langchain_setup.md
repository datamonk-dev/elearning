
-----

Welcome to your first hands-on lesson where we'll move from theory to practice. In our last chat, we talked about how Large Language Models (LLMs) are like brilliant but isolated brains. **LangChain** is the toolkit that lets us connect these brains to the outside world—to data, tools, and other systems.

Today, you're going to build your very first, simple AI application. We'll cover:

  * Installing LangChain and a few other key tools.
  * Setting up a secure way to use an API key with OpenRouter.
  * Writing a Python script to ask an AI model a question.
  * Saving the AI's answer in a simple database.

Don't worry if some of these terms are new. We'll walk through it all, one step at a time. Let's get building\!

-----

### Environment Setup: Getting Your Workshop Ready\!

Every great project starts with setting up your workspace. Think of this as gathering your tools and materials before you start building.

#### Install the Necessary Packages

First, we need to install a few Python libraries. Open your terminal or command prompt and run this command:

```bash
pip install langchain langchain-openai python-dotenv
```

Let's quickly break down what you're installing:

  * `langchain`: This is the core library, our main toolkit.
  * `langchain-openai`: This package helps LangChain communicate with services that use the OpenAI API format, including our chosen gateway, **OpenRouter**.
  * `python-dotenv`: A handy utility to manage secret keys safely.

We'll also need a way to store our data. For this, we'll use Python's built-in `sqlite3`, so no extra installation is needed\!

#### Configure Your API Key

To use a powerful model, we need an API key. Think of it as a secret password that proves to the AI service that it's you. We'll use **OpenRouter**, which is like a universal remote for many different AI models.

 **Get Your Key** & **Store It Safely** : If you are at this lesson it means you have already done this part.

-----

### 1\. Your First LangChain Program: Let's Write Some Code\!

Alright, your workshop is ready. Now, let's build something\! We'll write a Python script that asks an AI for a fun fact.

#### (a) Import Your Tools

Create a new Python file (e.g., `first_app.py`). The first thing we do in any script is import the tools we need.

```python
import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage
```

  * `init_chat_model`: A super convenient function from LangChain to set up our connection to the AI model.
  * `HumanMessage`: This is how we format our prompt to the AI, as if a human is speaking.

#### (b) Initialize the LLM (The "Brain")

Next, we need to load our API key and tell LangChain which AI model we want to use. We'll use `gpt-4o-mini` via OpenRouter, a great model that is fast and free on their platform.

```python
# This is the "brain" of our application
# We're telling it to use the "openai" provider as a wrapper for OpenRouter
model = init_chat_model(
    "openai/gpt-4o-mini",
    model_provider="openai",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)
```

Here, `init_chat_model` is setting up the connection. We're pointing it to OpenRouter's URL and securely giving it our API key. You now have a `model` object in your code that is a direct line to a powerful AI\!

#### (c) Make a Simple Call (Let's Ask a Question\!)

Now for the fun part\! Let's ask our model a question and see what it says.

```python
# Create a message with our question
messages = [
    HumanMessage(content="Give me one fun fact about space.")
]

# Send the message to the model and get the response
response = model.invoke(messages)

# Print the content of the response
print("AI Response:")
print(response.content)
```

Run this script from your terminal (`python first_app.py`), and you should see a fun space fact printed out\!

Congratulations\! You've just built your first LangChain application. You successfully sent a prompt to an LLM and got a response back. This simple pattern is the foundation for almost everything we'll do from here.

-----

### 2\. Storing the Response: Don't Forget What You've Learned\!

Getting a response is great, but what if you want to save it? Storing AI generations is incredibly useful for keeping a history, analyzing outputs, or even training other models later on.

#### Option 1: Store in SQLite3 (The Digital Notebook )

SQLite is a simple, file-based database that comes with Python. It's perfect for beginners. Let's save our space fact.

Add this code to the end of your `first_app.py` script:

```python
import sqlite3

# --- (Your previous code for imports and model call) ---

# Let's save the prompt and response
prompt_text = "Give me one fun fact about space."
response_text = response.content

# Connect to (or create) a database file
conn = sqlite3.connect('ai_log.db')
cursor = conn.cursor()

# Create a table to store our logs (if it doesn't already exist)
cursor.execute('''
CREATE TABLE IF NOT EXISTS interactions (
    id INTEGER PRIMARY KEY,
    prompt TEXT NOT NULL,
    response TEXT NOT NULL
)
''')

# Insert our new interaction
cursor.execute("INSERT INTO interactions (prompt, response) VALUES (?, ?)", (prompt_text, response_text))

# Save the changes and close the connection
conn.commit()
conn.close()

print("\n Successfully saved the interaction to the database!")
```

Now, when you run your script, it will not only print the fact but also save it in a file called `ai_log.db`. You've just created a permanent record of your AI's output\!

### Quick Mention: ChromaDB (The Smart Filing Cabinet)

This part will be the project

-----

### 3\. Wrap-Up & What's Next?

Amazing work today\! Take a moment to appreciate what you've accomplished. You have:

  * **Installed LangChain** and its key dependencies.
  * **Connected to a powerful LLM** (`gpt-4o-mini`) via OpenRouter, using a secure API key setup.
  * **Made your first successful call** to an LLM.
  * **Stored the AI's response** in a reliable SQLite database.

You've built a complete, albeit simple, end-to-end AI application. This foundation is where it all begins. In our next lessons, we'll build on this by exploring **Chains** (to link multiple AI calls together), **Memory** (to give our AI a sense of history), and **RAG** (to let our AI read documents and answer questions about them).