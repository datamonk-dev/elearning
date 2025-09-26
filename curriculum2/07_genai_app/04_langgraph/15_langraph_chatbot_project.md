### Complete LangGraph Chatbot Tutorial - Step by Step Guide

##  Learning Objectives
By the end of this tutorial, you will:
- Understand what LangGraph is and how it works
- Build a functional chatbot from scratch
- Learn key concepts like State, Nodes, and Edges
- Understand the flow of data in a LangGraph application

---



---

# 🔧 Step 1: Install Required Packages

```bash
pip install -U langgraph langsmith
```

**What these packages do:**
- `langgraph`: The main library for building stateful AI applications
- `langsmith`: A monitoring and debugging tool for LangGraph projects

> **💡 Pro Tip:** Sign up for LangSmith to debug and monitor your chatbot's performance!

---

## 🏗️ Step 2: Understanding Core Concepts

### What is a StateGraph?
A `StateGraph` is like a blueprint that defines:
- **What information** your chatbot remembers (State)
- **What actions** it can take (Nodes)
- **How it moves** between actions (Edges)

Think of it as a flowchart that your chatbot follows!

**Key Benefits:**
- **Memory persistence** - Your bot remembers conversation context across multiple interactions
- **Complex workflows** - Handle multi-step processes like booking appointments or troubleshooting
- **Dynamic routing** - Intelligently decide which action to take next based on user input and current state

---

## 📊 Step 3: Create the State Schema

```python
from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages

class State(TypedDict):
    # Messages have the type "list". The `add_messages` function
    # in the annotation defines how this state key should be updated
    messages: Annotated[list, add_messages]
```

**Line-by-line explanation:**

1. **`from typing import Annotated`** - Imports type hints for better code documentation
2. **`from typing_extensions import TypedDict`** - Imports TypedDict for defining structured dictionaries
3. **`from langgraph.graph import StateGraph, START, END`** - Imports core LangGraph components
4. **`from langgraph.graph.message import add_messages`** - Imports a special function for handling messages

5. **`class State(TypedDict):`** - Creates a schema that defines what data our chatbot will track
6. **`messages: Annotated[list, add_messages]`** - Defines a messages list with special behavior:
   - `list` = stores conversation history
   - `add_messages` = appends new messages instead of replacing them

### Why use `add_messages`?
Without it: New message replaces old ones ❌
With it: New message gets added to conversation history ✅

---

## 🏗️ Step 4: Initialize the Graph Builder

```python
graph_builder = StateGraph(State)
```

**What this does:**
- Creates a graph builder using our State schema
- This builder will help us add nodes and edges step by step

---

## 🤖 Step 5: Set Up the Language Model

Choose your preferred LLM provider:

### For Anthropic (Claude) 
Imp Note:(understand this and use free model of openrouter and huggingface):
```python
pip install -U "langchain[anthropic]"

import os
from langchain.chat_models import init_chat_model

os.environ["ANTHROPIC_API_KEY"] = "your-api-key-here" 
llm = init_chat_model("anthropic:claude-3-5-sonnet-latest")
```

### For OpenAI (GPT):
Imp Note:(understand this and use free model of openrouter and huggingface):
```python
pip install -U "langchain[openai]"

import os
from langchain.chat_models import init_chat_model

os.environ["OPENAI_API_KEY"] = "sk-your-api-key-here"
llm = init_chat_model("openai:gpt-4")
```

**What this does:**
- Sets up your API key as an environment variable
- Initializes a chat model that can generate responses

---

## 🎯 Step 6: Create the Chatbot Node

```python
def chatbot(state: State):
    return {"messages": [llm.invoke(state["messages"])]}
```

**Breaking it down:**
1. **`def chatbot(state: State):`** - Defines a function that takes the current state
2. **`llm.invoke(state["messages"])`** - Sends conversation history to the LLM
3. **`return {"messages": [...]}`** - Returns the LLM's response in the required format

**The flow:**
1. Function receives current conversation history
2. Sends history to LLM for response
3. Returns LLM's response wrapped in correct format
4. `add_messages` automatically appends it to conversation history

---

## 🔗 Step 7: Add Node to Graph

```python
graph_builder.add_node("chatbot", chatbot)
```

**Parameters explained:**
- `"chatbot"` - Unique name for this node (like a label)
- `chatbot` - The function to execute when this node runs

---

## 🚀 Step 8: Define Graph Flow

### Set Entry Point:
```python
graph_builder.add_edge(START, "chatbot")
```
**Meaning:** "When the graph starts, go to the chatbot node"

### Set Exit Point:
```python
graph_builder.add_edge("chatbot", END)
```
**Meaning:** "After the chatbot responds, end the conversation turn"

**Visual Flow:**
```
START → chatbot → END
```

---

## ⚙️ Step 9: Compile the Graph

```python
graph = graph_builder.compile()
```

**What compilation does:**
- Validates your graph structure
- Optimizes the execution flow
- Creates a runnable graph object
- Checks for errors before runtime

---

## 👀 Step 10: Visualize Your Graph (Optional)

```python
from IPython.display import Image, display

try:
    display(Image(graph.get_graph().draw_mermaid_png()))
except Exception:
    # This requires some extra dependencies and is optional
    pass
```

**What this does:**
- Creates a visual diagram of your chatbot's flow
- Helps you understand the structure
- Great for debugging complex graphs

---

## 🏃‍♂️ Step 11: Run the Chatbot

```python
def stream_graph_updates(user_input: str):
    for event in graph.stream({"messages": [{"role": "user", "content": user_input}]}):
        for value in event.values():
            print("Assistant:", value["messages"][-1].content)

while True:
    try:
        user_input = input("User: ")
        if user_input.lower() in ["quit", "exit", "q"]:
            print("Goodbye!")
            break
        stream_graph_updates(user_input)
    except:
        # Fallback for environments where input() doesn't work
        user_input = "What do you know about LangGraph?"
        print("User: " + user_input)
        stream_graph_updates(user_input)
        break
```

**Function breakdown:**

### `stream_graph_updates(user_input: str):`
1. **`graph.stream(...)`** - Runs the graph with user input
2. **`{"messages": [{"role": "user", "content": user_input}]}`** - Formats user input as a message
3. **`for event in ...`** - Processes each step of the graph execution
4. **`value["messages"][-1].content`** - Gets the latest message content

### Main Loop:
1. **`user_input = input("User: ")`** - Gets user input
2. **Exit condition check** - Allows user to quit
3. **`stream_graph_updates(user_input)`** - Processes the input through the graph


---

### Problem Statement
```
Now You Have to put everything together into a clean, structured, fully working chatbot file using LangGraph.
``` 
### Submission Guidelines

#### GitHub Submission

  * **Your Task:** Take the screenshots of the chats of the three question(Your Choice).
  * **Project Upload:** Push the **entire project directory** and **screenshots** to your GitHub repository.
  * **README File (Optional but Recommended):** Add a short `README.md` explaining what your bot does and how to run it.

#### Screenshot Submission

  * If your bot runs successfully → upload the **screenshot of conversation logs** with your GitHub repo link.
  * If you face issues or errors → upload a **screenshot of the error logs** in the image upload section instead.

