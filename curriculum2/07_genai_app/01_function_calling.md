
-----

Welcome to a really exciting topic: **Function Calling**.

If you've ever wondered how you can get a smart AI like a chatbot to *do things* in the real world—like fetching live data, sending an email, or booking a ticket—you're in the right place. This is where the magic happens, and trust me, it's easier to understand than you might think\!

Let's dive in and see how we can give our AI some real-world superpowers.

### So, What's "Function Calling"?

Imagine you have a super-smart personal assistant. You can ask them anything, and they can talk to you. But what if you wanted them to do more than just talk? What if you wanted them to order you a pizza?

Your assistant can't bake a pizza themselves. They need to *call* the pizza place, tell them what you want (the "arguments," like "large pepperoni"), and then wait for the delivery.

**GenAI Function Calling is exactly like that\!**

Our Large Language Model (LLM) is the smart assistant. It's brilliant at understanding what you want from plain English. But it lives inside a computer and can't check the weather or browse the internet on its own.

To get it to do these things, we give it a "phonebook" of special tools (our Python functions). When you ask a question like, "What's the weather in London?", the AI looks through its phonebook, finds the right tool (`get_weather`), and says, "Aha\! I need to call this function with the city set to 'London'."

Our Python code then makes that call, gets the weather, and hands the information back to the AI, which then presents it to you in a friendly, conversational way.

In short: **You talk to the AI, the AI talks to your code, your code does a task, and the AI reports back to you.** Simple, right?

### Let's Look at Our Code: The Three Musketeers

Our project has three Python files that work together like a well-oiled machine. Don't worry if it looks a bit complex at first; we'll break it down piece by piece.

#### 1\. `weather_api.py`: The Specialist

Think of this file as our "weather expert." Its one and only job is to get weather data.

```python
# weather_api.py

import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")

def get_weather(city_name, *other_det):
    # It calls the real-world WeatherAPI service
    response = requests.get(f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={city_name}&aqi=no")
    if response.status_code == 200:
        data = response.json()
        weather_info = {
            "city": data["location"]["name"],
            "temperature": data["current"]["temp_c"],
            "feels_like": data["current"]["feelslike_c"],
            "humidity": data["current"]["humidity"]
        }
        # ... (logic to return specific details)
        return weather_info
    else:
        return {"error": f"City '{city_name}' not found or API error."}
```

This file contains the `get_weather` function. It takes a city name, connects to an external weather service using a secret `API_KEY`, and returns the data. It's a straightforward Python function and doesn't have any AI in it. It's our specialist tool.

#### 2\. `api_call.py`: The Communicator

This file is our "phone line" to the AI's brain. Its job is to take our messages, send them to the AI, and bring back the response.

```python
# api_call.py

from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENROUTER_API_KEY")

# This sets up the connection to the AI model
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

# This function sends the message and tools to the AI
def call_api(messages, tools=None):
    completion = client.chat.completions.create(
        model="openai/gpt-3.5-turbo-0613", # We're using a specific GPT model
        tools=tools,
        messages=messages,
        max_tokens=3000  #if you are facing the limited token issue you can add this limit too!!
    )
    return completion
```

The key player here is `call_api`. It handles all the technical details of talking to the LLM. We can send it a conversation history (`messages`) and, crucially, the list of `tools` (our function phonebook) that the AI is allowed to use.

#### 3\. `main.py`: The Mastermind

This is the heart of our operation. It’s where everything comes together. It manages the conversation, tells the AI about our tools, and decides what to do with the AI's response.

Let's break down the most important part: the `tools` definition.

```python
# main.py

# ahaaaa first import the api call function!
# and the get weather too
import json
import time

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the weather of the city ",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "Name of the city"},
                    # other parameters
                },
                "required": ["city"]
            }
        }
    }
]


if __name__ == "__main__":
  message = input("You: ")
  input_list = [{"role": "user", "content": message}]
  result = call_api(input_list, tools)

import time, json

for choice in result.choices:
    tool_calls = choice.message.tool_calls
    if tool_calls:
        for tool_call in tool_calls:
            args = json.loads(tool_call.function.arguments)

            tool_result = {"Details": get_weather(args["city"])}

            input_list.append({
            "role": "function",
            "name": tool_call.function.name,
            "content": json.dumps(tool_result)
        })


        final_output = call_api(input_list)
        print("Manjulika: ", final_output.choices[0].message.content) # or you can give any name to your model I prefer her!!

    else:
        print("Manjulika:", choice.message.content)

```

This is the "user manual" we give to the AI for our `get_weather` tool. It’s written in a structured way (JSON schema) that the AI can understand perfectly.

  * `"name": "get_weather"`: "Here’s the name of the tool you can use."
  * `"description": "Get the weather of the city"`: "This is what the tool does. Use it if someone asks about the weather."
  * `"parameters"`: "This tool needs some information to work."
  * `"properties"`: "Here are the specific pieces of information you can provide."
      * `"city": {"type": "string", ...}`: "You need a 'city', and it must be text (a string)."
  * `"required": ["city"]`: "The 'city' is absolutely mandatory for this tool to work\!"

This manual is **the most critical part** of function calling. A clear and accurate description helps the AI make the right decision.

### Trace a User's Request, Step-by-Step

Okay, let's put it all together. Imagine you run the program and type: "**What's the weather in New York?**"

1.  **You Ask:** `main.py` takes your input: `"What's the weather in New York?"`.

2.  **The First AI Call:** `main.py` calls `call_api` from `api_call.py`. It sends two things to the LLM:

      * **The message**: `"What's the weather in New York?"`
      * **The tools**: The detailed "user manual" for `get_weather`.

3.  **The AI Thinks:** The LLM receives this. It reads your message and understands you're asking about weather. It then looks at the tools manual it was given.

      * "Hmm, the user wants weather. I have a tool called `get_weather` that says it can 'Get the weather of the city'. This looks like a perfect match\!"
      * "The tool's manual says it requires a `city` parameter. From the user's message, the city is clearly 'New York'."
      * Instead of replying with a sentence, the AI replies with a special instruction: "**Call the `get_weather` function with the argument `city` set to `'New York'`**."

4.  **Back to Our Code:** `main.py` receives this instruction. It sees that the AI wants to call a function.

      * It looks at the function name the AI sent back: `get_weather`.
      * It parses the arguments the AI provided: `{"city": "New York"}`.

5.  **Executing the Tool:** Now, `main.py` calls the *actual* Python `get_weather` function from `weather_api.py`, passing "New York" as the city.

6.  **Getting Real-World Data:** `weather_api.py` does its job. It connects to the WeatherAPI service, fetches the data for New York, and returns a Python dictionary like: `{'city': 'New York', 'temperature': 18, ...}`.

7.  **The Second AI Call:** We're not done yet\! The function result needs to be translated into a human-friendly sentence. So, `main.py` calls the AI *again*. This time, it sends the *entire conversation history*, including:

      * Your original question.
      * The AI's decision to call the tool.
      * The result from the tool: `{'city': 'New York', 'temperature': 18, ...}`.

8.  **The AI Summarizes:** The LLM now has all the context. It sees your question and the data it got from the function call. Its job is now simple: summarize the result in a nice, conversational way. It generates a final response like: **"The current temperature in New York is 18°C."**

9.  **The Final Answer:** `main.py` receives this final text response and prints it to your screen.

And there you have it\! From a simple question to a real-world API call and back to a friendly answer. This might seem like a lot of steps, but it happens in just a couple of seconds. This two-step "call-and-respond" process is what makes function calling so powerful and flexible.

### Why Is This So Cool?

  * **Makes AI Actionable:** Your AI is no longer just a conversationalist; it's a doer\! It can interact with the world.
  * **Infinite Possibilities:** You can create functions for anything: searching a database, sending emails, controlling smart home devices, or even making online purchases.
  * **Natural Language is the New UI:** Users don't need to fill out forms or click buttons. They can just say what they want in plain English, and your application can figure out the rest.

Don't worry if this feels a bit tricky at first. The best way to learn is to play with it. Try changing the tool description or adding a new parameter and see how the AI reacts. This is your first step toward building truly intelligent and interactive applications.

Happy coding\!

-----

**For Deeper Learning:**

  * **OpenAI's official documentation on Function Calling:** [OpenAI API Reference](https://platform.openai.com/docs/guides/function-calling)
  * **OpenRouter:** Explore other models that support function calling at [OpenRouter.ai](https://openrouter.ai/)