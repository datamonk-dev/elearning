# Multi-Tool AI Chatbot Challenge

###  What Are We Building?

Imagine you have one smart assistant that can:
- **Search the internet** when you ask factual questions
- **Solve math problems** when you need calculations
- **Run Python code** when you want to execute programs
- **Chat normally** when you just want to talk

Your job is to build this multi-talented chatbot using LangGraph!

---

### Project Objective

**Build an AI personal assistant** that can:
1. Understand what the user is asking
2. **Decide which tool to use** (search, calculator, or code executor)
3. Use that tool to get the answer
4. Give a helpful response back to the user

Think of it like a smart receptionist who knows when to:
- Look something up online 
- Use a calculator 
- Write and run code 
- Just answer from their own knowledge 

---

###  Required Tools (Minimum 3)(You can Your Own)

## 1. **TavilySearch** 
- **Purpose**: Search the web for factual information
- **When to use**: User asks "Who is...", "What is...", "When did...", etc.
- **Example**: "Who is the CEO of Tesla?"

## 2. **Calculator** 
- **Purpose**: Solve mathematical expressions
- **When to use**: User needs arithmetic, percentages, or calculations
- **Example**: "What is 23 * 7 + 15?"

## 3. **Python REPL** 
- **Purpose**: Execute Python code snippets
- **When to use**: User wants to run code or do complex programming tasks
- **Example**: "Run this code: print(5**3)"

---

### Technical Requirements

#### Part 1: Setup the Core Components

#### 1.1 Choose Your AI Brain
```python
# Use any LLM (Large Language Model)
# Examples:
- ChatOpenAI (via OpenRouter)
- Anthropic Claude
- Google Gemini
```

#### 1.2 Create the Tools
```python
# You need to create/import these three tools:
1. TavilySearch(max_results=2)
2. Calculator (or similar math tool)
3. PythonREPL (code execution tool)
```

#### 1.3 Connect Tools to AI
```python
# Tell the AI which tools it has access to
llm_with_tools = llm.bind_tools(tools)
```

---

### Part 2: Build the Graph Structure

#### 2.1 Define the State (Memory)
Your chatbot needs memory to remember the conversation:

```python
class State(TypedDict):
    messages: Annotated[list, add_messages]
```

**What it stores**:
- All user messages
- All AI responses
- All tool calls and results

#### 2.2 Create the Graph Nodes

**Node 1: Chatbot (The Brain)**
- Receives user input
- Decides: "Do I need a tool, or can I answer directly?"
- Generates responses

**Node 2: Tools (The Hands)**
- Executes whatever tool the AI requested
- Returns results back to the brain

#### 2.3 Set Up the Routing Logic

Create a **router function** that decides:
```
Does the AI want to use a tool?
├─ YES → Send to tools node
└─ NO  → End and show response
```

#### 2.4 Connect Everything

```
START 
  ↓
CHATBOT (Think)
  ↓
Need a tool?
├─ YES → TOOLS → Back to CHATBOT (with results) → END
└─ NO  → END
```

---

### Part 3: User Interaction

#### 3.1 Chat Loop
Create an infinite loop where:
1. User types a message
2. Chatbot processes it
3. Chatbot shows response
4. Loop continues until user types "quit" or "exit"

#### 3.2 Maintain Conversation Context
The chatbot should remember previous messages in the conversation, so it can have context-aware discussions.

---

##  Example Scenarios

### Scenario 1: Web Search Needed
```
User: "Who is the CEO of OpenAI?"

Behind the scenes:
1. Chatbot: "I don't know this from memory, I'll search"
2. Calls TavilySearch("CEO of OpenAI")
3. Gets result: "Sam Altman"
4. Chatbot: "Sam Altman is the CEO of OpenAI."

Output: Sam Altman is the CEO of OpenAI.
```

### Scenario 2: Math Calculation
```
User: "Calculate 23 * 7"

Behind the scenes:
1. Chatbot: "This is a math problem, I'll use calculator"
2. Calls Calculator("23 * 7")
3. Gets result: 161
4. Chatbot: "The answer is 161"

Output: The answer is 161
```

### Scenario 3: Code Execution
```
User: "Run this code: print(5**3)"

Behind the scenes:
1. Chatbot: "User wants to execute Python code"
2. Calls PythonREPL("print(5**3)")
3. Code runs, output: 125
4. Chatbot: "The code executed and printed: 125"

Output: The code executed and printed: 125
```

### Scenario 4: Normal Conversation
```
User: "Hello, how are you?"

Behind the scenes:
1. Chatbot: "This is casual chat, no tools needed"
2. Generates response from its own knowledge
3. No tool calls made

Output: Hello! I'm doing well, thank you for asking! How can I help you today?
```
### Submission Guidelines

#### GitHub Submission

  * **Your Task:** Take the screenshots of the chats of the three question(Your Choice).
  * **Project Upload:** Push the **entire project directory** and **screenshots** to your GitHub repository.
  * **README File (Optional but Recommended):** Add a short `README.md` explaining what your bot does and how to run it.

#### Screenshot Submission

  * If your bot runs successfully → upload the **screenshot of conversation logs** with your GitHub repo link.
  * If you face issues or errors → upload a **screenshot of the error logs** in the image upload section instead.
---

