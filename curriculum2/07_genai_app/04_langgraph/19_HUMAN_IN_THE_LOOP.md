# Human-in-the-Loop Controls in LangGraph

###  What is Human-in-the-Loop?

Human-in-the-loop (HITL) is a design pattern where AI agents can pause execution and request human input before continuing. This is crucial because:

- **Reliability**: AI agents can make mistakes and may need human verification
- **Safety**: Critical actions should require human approval
- **Quality**: Complex decisions benefit from human judgment
 
### Key Concepts

### The `interrupt()` Function

The `interrupt()` function is similar to Python's `input()` but for asynchronous workflows:

```python
from langgraph.types import interrupt

# Pauses execution and waits for human input
human_response = interrupt({"query": "What should I do?"})
```

### The `Command` Object

To resume execution, you provide a `Command` with the human's response:

```python
from langgraph.types import Command

# Resume with human input
command = Command(resume={"data": "Human's response here"})
```

### Persistence Layer

The graph must use a **checkpointer** to save state when interrupted:

```python
from langgraph.checkpoint.memory import InMemorySaver

memory = InMemorySaver()
graph = graph_builder.compile(checkpointer=memory)
```

---

##  Complete Implementation

### Step 1: Setup Your Chat Model

```python
import os
from langchain.chat_models import init_chat_model(you can open router also)

# Choose your provider
os.environ["ANTHROPIC_API_KEY"] = "your-api-key"
llm = init_chat_model("anthropic:claude-3-5-sonnet-latest")
```

### Step 2: Define Your State

```python
from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages

class State(TypedDict):
    messages: Annotated[list, add_messages]
```

**What's happening here?**
- `State` defines what data flows through your graph
- `messages` holds the conversation history
- `add_messages` is a reducer that appends new messages

### Step 3: Create the Human Assistance Tool

```python
from langchain_core.tools import tool
from langgraph.types import interrupt

@tool
def human_assistance(query: str) -> str:
    """Request assistance from a human."""
    # This pauses execution and waits for human input
    human_response = interrupt({"query": query})
    
    # Extract the actual response data
    return human_response["data"]
```

**Why this matters:**
- When the AI calls this tool, execution **stops**
- The graph state is saved via the checkpointer
- Execution can resume later with human input

### Step 4: Build the Graph

```python
from langgraph.graph import StateGraph, START
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_tavily import TavilySearch

# Initialize tools
search_tool = TavilySearch(max_results=2)
tools = [search_tool, human_assistance]

# Bind tools to the language model
llm_with_tools = llm.bind_tools(tools)

# Create the chatbot node
def chatbot(state: State):
    message = llm_with_tools.invoke(state["messages"])
    
    # Prevent parallel tool calls when using interrupts
    assert len(message.tool_calls) <= 1
    
    return {"messages": [message]}

# Build the graph
graph_builder = StateGraph(State)
graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("tools", ToolNode(tools=tools))

# Define edges
graph_builder.add_conditional_edges("chatbot", tools_condition)
graph_builder.add_edge("tools", "chatbot")
graph_builder.add_edge(START, "chatbot")
```

**Graph flow explained:**
1. Start → Chatbot node
2. Chatbot decides if tools are needed
3. If yes → Tools node → Back to Chatbot
4. If no → End conversation

### Step 5: Compile with Persistence

```python
from langgraph.checkpoint.memory import InMemorySaver

memory = InMemorySaver()
graph = graph_builder.compile(checkpointer=memory)
```

---

### Using the Human-in-the-Loop System

## Triggering an Interrupt

```python
user_input = "I need expert guidance for building an AI agent."
config = {"configurable": {"thread_id": "1"}}

# Start execution
events = graph.stream(
    {"messages": [{"role": "user", "content": user_input}]},
    config,
    stream_mode="values"
)

for event in events:
    if "messages" in event:
        event["messages"][-1].pretty_print()
```

**What happens:**
- AI processes the request
- AI calls `human_assistance` tool
- Execution **pauses** at the tools node
- State is saved

### Checking the State

```python
snapshot = graph.get_state(config)
print(snapshot.next)  # Output: ('tools',)
```

This confirms the graph is waiting at the tools node.

### Resuming Execution

```python
from langgraph.types import Command

# Provide the human's response
human_response = (
    "Check out LangGraph! It's much more reliable and extensible "
    "than simple autonomous agents."
)

# Create resume command
command = Command(resume={"data": human_response})

# Resume execution
events = graph.stream(command, config, stream_mode="values")

for event in events:
    if "messages" in event:
        event["messages"][-1].pretty_print()
```

**What happens:**
- State is loaded from checkpoint
- Human response is provided to the tool
- Tool returns the response
- Chatbot processes it and generates final answer

---

##  Key Design Decisions

### Why Disable Parallel Tool Calls?

```python
assert len(message.tool_calls) <= 1
```

When using interrupts, parallel tool execution could cause issues:
- Multiple pauses would be confusing
- Tool calls might be repeated when resuming
- State management becomes complex

### Why Use a Checkpointer?

Without persistence:
- State is lost when execution pauses
- Can't resume after server restart
- Limited to in-memory operations

With persistence:
- Can pause indefinitely
- Survives server restarts (with proper DB)
- Enables complex multi-step workflows

---

##  Practical Use Cases

1. **Approval Workflows**: Get human approval before executing critical actions
2. **Expert Consultation**: Request specialized knowledge the AI doesn't have
3. **Clarification**: Ask for clarification when user intent is ambiguous
4. **Safety Checks**: Ensure sensitive operations are reviewed by humans
5. **Data Validation**: Confirm AI-processed data is correct before proceeding

---

## 🔍 Debugging Tips

**Check if graph is interrupted:**
```python
snapshot = graph.get_state(config)
if snapshot.next:
    print(f"Waiting at: {snapshot.next}")
```

**Inspect the interrupt data:**
```python
if snapshot.tasks:
    for task in snapshot.tasks:
        print(task.interrupts)
```

**View conversation history:**
```python
for message in snapshot.values["messages"]:
    print(f"{message.type}: {message.content}")
```

---
