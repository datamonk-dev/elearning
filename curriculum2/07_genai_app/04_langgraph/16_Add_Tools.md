# Building a Smart Chatbot with Web Search Using LangGraph

## What Are We Building?

Imagine you're building a chatbot that can answer questions. But what if someone asks about something the AI doesn't know? That's where **tools** come in! We're going to teach our chatbot to use a web search tool when it needs more information.

---

## The Big Picture

Think of it like this:
- **Student asks a question** → **Teacher thinks** → **Teacher either answers OR searches Google first** → **Teacher gives final answer**

Our chatbot works the same way!

---

## Step-by-Step Breakdown

### Step 1: Install the Search Tool

First, we need to give our chatbot access to the internet through Tavily Search:

```bash
pip install -U langchain-tavily
```

**What's Tavily?** It's like Google Search, but designed for AI assistants.

---

### Step 2: Set Up Your API Key

Get your API key from Tavily's website and set it up:

```python
import os
os.environ["TAVILY_API_KEY"] = "your-key-here"
```

**Why?** This is like a password that lets you use the search tool.

---

### Step 3: Create the Search Tool

```python
from langchain_tavily import TavilySearch

tool = TavilySearch(max_results=2)
tools = [tool]
```

**What does this do?** 
- Creates a search tool that will return the top 2 results
- Puts it in a list (you can add more tools later!)

---

### Step 4: Connect Your AI Model

```python
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="openai/gpt-3.5-turbo",
    temperature=0,
    openai_api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

# Tell the AI about the tools it can use
llm_with_tools = llm.bind_tools(tools)
```

**What's happening?**
- We're creating an AI brain (LLM)
- `bind_tools()` is like giving the AI a phone book - it now knows it can call the search tool when needed

---

### Step 5: Create the State (Memory)

```python
from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages

class State(TypedDict):
    messages: Annotated[list, add_messages]
```

**Think of State as:** A notebook where we write down the entire conversation. Every message (yours and the bot's) gets saved here.

---

### Step 6: Build the Graph (Brain Flow)

#### What's a Graph?
A graph is like a flowchart showing how the chatbot thinks:

```
START → Chatbot → Does it need tools? 
                    ↓ Yes          ↓ No
                  Tools         END
                    ↓
                  Chatbot (with results)
                    ↓
                  END
```

#### Code It:

```python
from langgraph.graph import StateGraph, START, END

graph_builder = StateGraph(State)
```

---

### Step 7: Create the Chatbot Node

```python
def chatbot(state: State):
    return {"messages": [llm_with_tools.invoke(state["messages"])]}

graph_builder.add_node("chatbot", chatbot)
```

**What's a Node?** Think of it as a workstation. The chatbot node is where the AI thinks and decides what to do.

---

### Step 8: Create the Tools Node

Instead of writing it from scratch, we use a prebuilt one:

```python
from langgraph.prebuilt import ToolNode

tool_node = ToolNode(tools=tools)
graph_builder.add_node("tools", tool_node)
```

**What does this node do?**
- Takes the AI's request (like "search for X")
- Runs the search
- Returns the results

---

### Step 9: Create the Routing Logic (Decision Maker)

```python
def route_tools(state: State):
    """Decide: Should we use tools or finish?"""
    messages = state["messages"]
    last_message = messages[-1]
    
    # Check if AI wants to use a tool
    if hasattr(last_message, "tool_calls") and last_message.tool_calls:
        return "tools"
    return END

graph_builder.add_conditional_edges("chatbot", route_tools)
```

**What's happening?**
- After the chatbot thinks, we check: "Did it ask to use a tool?"
- If YES → Go to tools node
- If NO → We're done!

---

### Step 10: Connect Everything

```python
# Start at chatbot
graph_builder.add_edge(START, "chatbot")

# After using tools, go back to chatbot to form final answer
graph_builder.add_edge("tools", "chatbot")

# Compile the graph (make it ready to use)
graph = graph_builder.compile()
```

**The Flow:**
1. User asks question → chatbot
2. Chatbot decides: "I need to search" → tools
3. Tools give results → back to chatbot
4. Chatbot forms answer → END

---

### Step 11: Chat with Your Bot

```python
while True:
    user_input = input("You: ")
    if user_input.lower() in ["quit", "exit"]:
        print("Goodbye!")
        break
    
    response = graph.invoke({
        "messages": [{"role": "user", "content": user_input}]
    })
    
    # Get the final answer
    last_message = response["messages"][-1]
    print(f"Bot: {last_message.content}")
```

---

## How It All Works Together

### Example Conversation:

**You:** "What's the weather in Paris today?"

**Behind the scenes:**
1. Message goes to chatbot node
2. Chatbot thinks: "I don't know current weather, I need to search"
3. Chatbot creates a tool_call: `search("weather Paris today")`
4. Router sees tool_call → sends to tools node
5. Tools node runs Tavily search → gets weather info
6. Results go back to chatbot node
7. Chatbot reads results → forms nice answer: "It's 20°C and sunny in Paris"
8. Router sees no more tool_calls → END
9. You see: "Bot: It's 20°C and sunny in Paris"

---

### Final Output
```
from langgraph.prebuilt import ToolNode
from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from dotenv import load_dotenv
from langchain_tavily import TavilySearch
from langchain_openai import ChatOpenAI
import os

load_dotenv()

class State(TypedDict):
    messages: Annotated[list, add_messages]

# Initialize LLM
llm = ChatOpenAI(
    model="openai/gpt-3.5-turbo",
    temperature=0,
    openai_api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

# Initialize tools
tool = TavilySearch(max_results=2)
tools = [tool]
llm_with_tools = llm.bind_tools(tools)

# Define chatbot node - just invoke LLM, don't manually handle tools
def chatbot(state: State):
    return {"messages": [llm_with_tools.invoke(state["messages"])]}

# Define routing logic
def route_tools(state: State):
    """Route to tools if the last message has tool calls, otherwise end."""
    messages = state["messages"]
    last_message = messages[-1]
    
    # Check if there are tool calls
    if hasattr(last_message, "tool_calls") and last_message.tool_calls:
        return "tools"
    return END

# Build graph
graph_builder = StateGraph(State)
graph_builder.add_node("chatbot", chatbot)

# Create tool node
tool_node = ToolNode(tools=tools)
graph_builder.add_node("tools", tool_node)

# Add edges
graph_builder.add_edge(START, "chatbot")
graph_builder.add_conditional_edges("chatbot", route_tools)
graph_builder.add_edge("tools", "chatbot")  # After tools, go back to chatbot

# Compile graph
graph = graph_builder.compile()

# Main loop
print("Chatbot started. Type 'quit' or 'exit' to stop.")
while True:
    user_input = input("You: ")
    if user_input.lower() in ["quit", "exit"]:
        print("Goodbye!")
        break
    
    # Invoke graph
    response = graph.invoke({"messages": [{"role": "user", "content": user_input}]})
    
    # Get the last message (AI's final response)
    last_message = response["messages"][-1]
    print(f"Bot: {last_message.content}")
```