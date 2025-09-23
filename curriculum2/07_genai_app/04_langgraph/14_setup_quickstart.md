# Installing & Quickstarting with LangGraph

let’s **install LangGraph** and try a **Quickstart example** together.

---

### 1. Installation 

First things first: let’s install LangGraph.

```bash pip
pip install --pre -U langgraph
```

Since LangGraph usually works **on top of LangChain**, we’ll also install LangChain:

```bash pip
pip install --pre -U langchain
```

---

## 2. Quickstart (Graph API)

Let’s build a **mini-agent** that knows how to add, multiply, and divide.

---

###  Step 0: Define Tools & Model

```python
from langchain_core.tools import tool
from dotenv import load_dotenv
load_dotenv()

import os
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="openai/gpt-4o-mini",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    temperature=0,
)

# Define tools
@tool
def multiply(a: int, b: int) -> int:
    return a * b

@tool
def add(a: int, b: int) -> int:
    return a + b

@tool
def divide(a: int, b: int) -> float:
    return a / b

tools = [add, multiply, divide]
tools_by_name = {tool.name: tool for tool in tools}
llm_with_tools = llm.bind_tools(tools)
```

---

###  Step 1: Define State

```python
from langchain_core.messages import AnyMessage
from typing_extensions import TypedDict, Annotated
import operator

class MessagesState(TypedDict):
    messages: Annotated[list[AnyMessage], operator.add]
    llm_calls: int
```

---

###  Step 2: Model Node

```python
from langchain_core.messages import SystemMessage

def llm_call(state: dict):
    return {
        "messages": [
            llm_with_tools.invoke(
                [SystemMessage(content="You are a helpful assistant for arithmetic.")] + state["messages"]
            )
        ],
        "llm_calls": state.get("llm_calls", 0) + 1
    }
```

---

###  Step 3: Tool Node

```python
from langchain_core.messages import ToolMessage

def tool_node(state: dict):
    result = []
    for tool_call in state["messages"][-1].tool_calls:
        tool = tools_by_name[tool_call["name"]]
        observation = tool.invoke(tool_call["args"])
        result.append(ToolMessage(content=observation, tool_call_id=tool_call["id"]))
    return {"messages": result}
```

---

###  Step 4: Control Flow (When to Stop?)

```python
from typing import Literal
from langgraph.graph import StateGraph, START, END

def should_continue(state: MessagesState) -> Literal["tool_node", END]:
    last_message = state["messages"][-1]
    return "tool_node" if last_message.tool_calls else END
```

---

###  Step 5: Build the Agent

```python
agent_builder = StateGraph(MessagesState)
agent_builder.add_node("llm_call", llm_call)
agent_builder.add_node("tool_node", tool_node)

agent_builder.add_edge(START, "llm_call")
agent_builder.add_conditional_edges("llm_call", should_continue, ["tool_node", END])
agent_builder.add_edge("tool_node", "llm_call")

agent = agent_builder.compile()
```

---

###  Step 6: Run the Agent

```python
from langchain_core.messages import HumanMessage

messages = [HumanMessage(content="Multiply 3 and 4.")]
messages = agent.invoke({"messages": messages})

for m in messages["messages"]:
    m.pretty_print()
```

You should see the LLM first decide to call the tool, then the tool return the result, and finally the assistant respond.

---

### B. Using the **Functional API** (task-style)

Now let’s try the Pythonic way:

```python
from langgraph.func import entrypoint, task
from langgraph.graph import add_messages
from langchain_core.messages import HumanMessage, SystemMessage, BaseMessage, ToolCall

# Step 1: LLM Task
@task
def call_llm(messages: list[BaseMessage]):
    return llm_with_tools.invoke(
        [SystemMessage(content="You are a math assistant.")] + messages
    )

# Step 2: Tool Task
@task
def call_tool(tool_call: ToolCall):
    tool = tools_by_name[tool_call["name"]]
    return tool.invoke(tool_call)

# Step 3: Agent Entry
@entrypoint()
def agent(messages: list[BaseMessage]):
    llm_response = call_llm(messages).result()
    while llm_response.tool_calls:
        tool_results = [call_tool(tc).result() for tc in llm_response.tool_calls]
        messages = add_messages(messages, [llm_response, *tool_results])
        llm_response = call_llm(messages).result()
    return add_messages(messages, llm_response)

# Run
messages = [HumanMessage(content="Multiply 6 and 7.")]
for chunk in agent.stream(messages, stream_mode="updates"):
    print(chunk)
```

Output: `42` (handled by tool call inside the agent).

---

## 3. Why This Matters 

* With **LangChain** you can build a smart assistant.
* With **LangGraph** you can make that assistant part of a **system with memory, branches, retries, and multiple agents**.

This Quickstart is the **hello world** of LangGraph — a graph that decides when to use a tool.