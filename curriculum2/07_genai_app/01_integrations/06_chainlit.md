
-----

 Welcome to the exciting world of Generative AI. You're about to build your very first chatbot application, and trust me, it's easier than you think. Today, we're going to learn about a fantastic tool called **Chainlit**. Let's get started\!

## 1\. Introduction to Chainlit: Your AI's Best Friend

So, what exactly is Chainlit?

Imagine you've found a brilliant AI model you want to use. It's smart, witty, and ready to answer questions. But how do you let people *talk* to it? You'd need to build a website, design a chat window, handle user messages... that's a lot of work\!

This is where Chainlit comes in.

**Chainlit is a ready-made chat interface for your AI models.** You write the Python code for your AI's logic, and Chainlit automatically creates a beautiful, functional chat UI for you in your browser.

### Why Use Chainlit?

  * **No Frontend Hassle:** You get to skip all the web development (HTML, CSS, JavaScript) and focus purely on the AI part.
  * **Instant Gratification:** You can build and test a working chatbot in minutes, not hours or days. It's the perfect way to see your ideas come to life instantly.

-----

### Exercise 1: Your First "Hello, Chainlit\!"

Let's get our hands dirty right away. The first step is to install Chainlit and see what it looks like.

1.  Open your terminal or command prompt.

2.  Install Chainlit using `pip`, Python's package manager:

    ```bash
    pip install chainlit
    ```

3.  Once it's installed, run this simple command:

    ```bash
    chainlit hello
    ```

Your web browser should automatically open a new tab with a friendly little chat application running. Say "hi" to it\! This is the UI you'll be building on top of. How cool is that?

-----

## 2\. Your First Chatbot: The Echo Bot

Okay, you've seen the default app. Now, let's make it *yours*. We'll start with the simplest chatbot imaginable: an "echo bot." It will just repeat back whatever you say to it.

This is a classic first step in programming – it confirms that everything is connected and working correctly.

### Exercise 2: Build an Echo Bot

1.  Create a new folder for your project. Inside it, create a file named `app.py`.

2.  Open `app.py` in your favorite code editor and add the following code:

    ```python
    import chainlit as cl

    @cl.on_message
    async def main(message: cl.Message):
        # Your logic goes here
        # For now, we'll just send back a message

        # Send a response back to the user
        await cl.Message(
            content=f"You said: {message.content}",
        ).send()
    ```

**Let's break that down:**

  * `import chainlit as cl`: This line imports the Chainlit library.
  * `@cl.on_message`: This is a special Chainlit "decorator." Think of it as a trigger. It tells the function right below it (`main`) to run **every time a user sends a message** in the chat UI.
  * `async def main(message: cl.Message)`: This is our main function. Chainlit automatically gives it the user's message as an object called `message`. We can get the text content with `message.content`.
  * `await cl.Message(...).send()`: This is how you send a message back to the user in the chat window.

Now, run your app\! Go to your terminal, make sure you're in the same folder as your `app.py` file, and run:

```bash
chainlit run app.py -w
```

(The `-w` flag automatically reloads the app whenever you save changes to your file, which is super handy\!)

Your browser will open the chat UI again. Try typing "Hello" and see what happens. Your bot should reply, "You said: Hello". You've just built your first chatbot\!

-----

## 3\. Adding a Brain: Using OpenRouter with the OpenAI Library

Our echo bot is fun, but it's not very smart. Let's give it a brain by connecting it to a powerful language model like GPT-3.5 Turbo.

We'll use a clever trick to get free access to these models. We'll use the standard `openai` library, but we'll get our API key from **OpenRouter**, a service that provides access to many different models.

Think of it like using your TV remote (the `openai` library) to control a different brand of TV box (OpenRouter) because they both speak the same 'language'. This way, you learn the industry-standard library while using free models to start\!

### Exercise 3: Build a Mini Q\&A Bot

First, you'll need the official `openai` library.

1.  Install the library:

    ```bash
    pip install openai
    ```

2.  You'll need an **API key from OpenRouter**. You can get one for free by signing up on the [OpenRouter Keys page](https://openrouter.ai/keys).

3.  Now, let's modify your `app.py` file. We'll tell the `openai` library to send its requests to OpenRouter's address instead of OpenAI's.

    ```python
    import chainlit as cl
    from openai import AsyncOpenAI
    import os

    # Set up the client, pointing it to the OpenRouter API
    client = AsyncOpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=os.getenv("OPENROUTER_API_KEY"),
    )

    @cl.on_message
    async def main(message: cl.Message):
        # Create the API request
        response = await client.chat.completions.create(
            model="openai/gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": message.content}
            ],
            temperature=0.7
        )

        # Get the response content and send it back
        response_content = response.choices[0].message.content
        await cl.Message(content=response_content).send()
    ```

    **Let's look at the key changes:**

      * `base_url="https://openrouter.ai/api/v1"`: This is the magic line. It tells the standard `openai` library to talk to OpenRouter's servers.
      * `api_key="..."`: Make sure you use the key you got from **OpenRouter**.
      * `model="openai/gpt-3.5-turbo"`: OpenRouter uses a `creator/model-name` format. You can find the names for all available models on their website.

Run your app again (`chainlit run app.py -w`). Ask it a question. Congratulations\! You're now using the standard `openai` library to access a powerful model for free.

-----

## 4\. Making it Interactive: Buttons & Files

A great user interface is more than just text. Let's add some interactive elements like buttons and file uploads.

### Exercise 4: Add a Button and a File Summarizer

We'll build a bot that can either answer a question or summarize an uploaded text file.

Update your `app.py` with this code. Notice that the only part we need to change from a standard setup is the `client` initialization at the top\!

```python
import chainlit as cl
from openai import AsyncOpenAI
import os

client = AsyncOpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

@cl.action_callback("explain_simple")
async def on_action(action: cl.Action):
    original_message = action.payload["message"]
    response = await client.chat.completions.create(
        model="openai/gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful assistant who explains things simply."},
            {"role": "user", "content": f"Explain this in simple terms: {original_message}"}
        ]
    )
    await cl.Message(content=response.choices[0].message.content).send()

@cl.on_message
async def main(message: cl.Message):
    # Check if file uploaded
    if message.elements:
        file = message.elements[0]
        content = file.content.decode("utf-8")
        prompt = f"Please summarize this document in three key points:\n\n{content}"
        response = await client.chat.completions.create(
            model="openai/gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        await cl.Message(content=response.choices[0].message.content).send()
        return

    # Regular Q&A
    response = await client.chat.completions.create(
        model="openai/gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": message.content}
        ]
    )

    actions = [cl.Action(name="explain_simple", payload={"message": message.content}, label="Explain Simply")]
    await cl.Message(content=response.choices[0].message.content, actions=actions).send()
```

Run the app and try it\! Ask a question, then click the "Explain Simply" button. Then, try uploading a `.txt` file and watch it get summarized.

-----

## 5\. A Mini Project: Finance FAQ Bot

Let's put everything together to build a small, domain-specific bot. Our goal isn't to create a financial expert, but to see how you can create a themed chatbot.

### Exercise 5: Build a Basic Finance Bot

This bot will answer basic finance questions. We'll also add a button to ask for an example.

Here's the code for `app.py`:

```python
import chainlit as cl
from openai import AsyncOpenAI
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    raise ValueError("OPENROUTER_API_KEY not found in environment variables")

client = AsyncOpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

FINANCE_BOT_SYSTEM_PROMPT = (
    "You are a friendly finance assistant. You explain complex financial "
    "concepts in a clear and simple way, suitable for a beginner. "
    "Avoid jargon where possible."
)

# Store conversation history
@cl.on_chat_start
async def start():
    cl.user_session.set("messages", [
        {"role": "system", "content": FINANCE_BOT_SYSTEM_PROMPT}
    ])

# Action callback when the user clicks "Give me an example"
@cl.action_callback("give_example")
async def on_action(action: cl.Action):
    topic = action.payload["topic"]

    try:
        response = await client.chat.completions.create(
            model="openai/gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": FINANCE_BOT_SYSTEM_PROMPT},
                {"role": "user", "content": f"Give me a simple, real-world example of {topic}."}
            ]
        )
        await cl.Message(content=response.choices[0].message.content).send()
    except Exception as e:
        await cl.Message(content=f"Sorry, I encountered an error: {str(e)}").send()

# Main chatbot logic
@cl.on_message
async def main(message: cl.Message):
    # Get conversation history
    messages = cl.user_session.get("messages", [])
    messages.append({"role": "user", "content": message.content})

    try:
        response = await client.chat.completions.create(
            model="openai/gpt-3.5-turbo",
            messages=messages
        )

        bot_response = response.choices[0].message.content

        # Add bot response to history
        messages.append({"role": "assistant", "content": bot_response})
        cl.user_session.set("messages", messages)

        # Create action with better topic extraction
        # You might want to improve this logic based on your needs
        actions = [
            cl.Action(
                name="give_example",
                payload={"topic": message.content},
                label="Give me an example"
            )
        ]

        await cl.Message(content=bot_response, actions=actions).send()

    except Exception as e:
        await cl.Message(content=f"Sorry, I encountered an error: {str(e)}").send()
```

Run this app and ask it questions like:

  * "What is inflation?"
  * "Explain mutual funds in simple terms."

After it answers, click the "Give me an example" button to see it expand on the topic. Notice how we use a **system prompt** (`FINANCE_BOT_SYSTEM_PROMPT`) to give our bot a consistent personality. This is a very powerful technique\!

-----

## 6\. Wrap-Up & What's Next

Incredible work\! In a short time, you've gone from zero to building a fully functional, AI-powered chatbot with an interactive UI.

### What You've Learned

  * **Chainlit Basics:** You know what Chainlit is and how to get a basic app running.
  * **Connecting to Models:** You know how to use the standard `openai` library to access models from services like OpenRouter.
  * **Adding Interactivity:** You can add buttons and handle file uploads to create a richer user experience.
  * **Building a Themed Bot:** You've seen how to use system prompts to create a bot for a specific topic.

Here are the submission guidelines for your Chainlit project.

***

## Submission Guidelines

### GitHub Submission:

1.  **Create a Directory:** In your main projects repository on GitHub, create a new subdirectory named `chainlit_chatbot_project`.

2.  **Push Your Code:** Add your final `app.py` file to this new directory.

3.  **Add a README File:** Include a simple `README.md` file in the directory. In this file, briefly describe your project and include the command to run it (`chainlit run app.py -w`).

4.  **Push Screenshots:** Create a `screenshots` folder inside your project directory. Add the following screenshots to demonstrate your working application:
    * A screenshot of your bot answering a general knowledge question.
    * A screenshot showing the "**Explain Simply**" button after an answer.
    * A screenshot of your bot summarizing an uploaded `.txt` file.
    * A screenshot of the Finance FAQ Bot answering a question (e.g., "What is inflation?").

5.  **Push to GitHub:** Push all the above files and folders (`app.py`, `README.md`, and the `screenshots` folder) to your GitHub repository.

***

### Screenshot Submission (for Errors):

* If you encounter any issues or errors that you cannot solve, you can upload a screenshot of the error message and your relevant code in the image upload section for assistance.

### Where to Go From Here

This is just the beginning. You have the fundamental skills to build much more complex applications.

  * **Explore the Chainlit Cookbook:** The official [Chainlit Cookbook](https://github.com/Chainlit/cookbook) is a goldmine of examples for everything from PDF summarizers to complex agent-based applications.
  * **Try Other Models:** Browse the [OpenRouter models page](https://openrouter.ai/models) and try swapping `"openai/gpt-3.5-turbo"` with another free model (like `"google/gemma-7b-it"`) to see how its personality changes\!
  * **Read the Docs:** The [official Chainlit documentation](https://docs.chainlit.io/get-started/overview) is your best friend for discovering new features.
  * **Experiment\!** Try building a bot for a topic you love. A recipe generator? A travel recommender? A code explanation tool? The possibilities are endless.
