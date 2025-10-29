# Integrating Langfuse with MCP Servers

You’ve already learned how MCP connects AI models to real-world tools. Now, we’ll level up by adding **Langfuse**, a powerful tool for **observability, debugging, and analytics**.

Think of it this way:

* MCP gives your AI **hands and tools**.
* Langfuse gives you **eyes and a dashboard** to see what’s happening behind the scenes.

---

### What is Langfuse?

**What it means**
Langfuse is like **Google Analytics or a black box recorder** for your AI applications. It tracks every request, tool call, input, and output so you can see exactly what your AI is doing.

**Why it matters**
Without Langfuse, your MCP server is a “black box.” If something goes wrong, you’re stuck guessing. With Langfuse, you get:

* Detailed logs of every MCP tool call.
* Insights into how users interact with your AI.
* Easy debugging and monitoring in real time.

**Hands-On**

1. Go to [Langfuse Cloud](https://cloud.langfuse.com/) and sign up.
2. Create a project and copy your **Public Key, Secret Key, and Host URL**.
3. Save them — we’ll use them in a `.env` file soon.

---

### Why Integrate Langfuse with MCP?

**The Problem**
Your MCP server runs fine, but you can’t answer questions like:

* Which tools are used most?
* What inputs/outputs are being passed?
* Did the AI fail somewhere?

**The Solution: Langfuse + MCP**
By adding Langfuse to your MCP server, you get **full observability**:

* Every `add_todo`, `list_todos`, `update_todo_status`, and `delete_todo` call is tracked.
* Errors are automatically logged.
* You get an **analytics dashboard** for your AI’s activity.

**Analogy**
Think of Langfuse as a **security camera system** inside your AI toolbox. You don’t just hand the AI tools — you also watch how it uses them.

**Hands-On Challenge**
Write down 3 questions you’d love to answer about your AI’s behavior (e.g., “Which tool is used most?”). Later, check if Langfuse helps you answer them.

---

### Setting Up Langfuse

**Step 1: Install Dependencies**
Inside your MCP project, run:

```bash
uv add langfuse python-dotenv
```

**Step 2: Add Environment Variables**
Create a `.env` file in your project root:

```ini
LANGFUSE_SECRET_KEY=your_secret_key
LANGFUSE_PUBLIC_KEY=your_public_key
LANGFUSE_HOST=https://cloud.langfuse.com
```

**Step 3: Initialize Langfuse in Python**

```python
from dotenv import load_dotenv
from langfuse import get_client
import atexit

# Load environment variables
load_dotenv()
langfuse = get_client()

# Ensure events flush before exit
atexit.register(langfuse.shutdown)
```

Now your MCP server is connected to Langfuse!

**Hands-On Challenge**
Purposely misspell your `.env` key (e.g., `LANGFUSE_SECREY_KEY`). See what error shows up, then fix it. This builds debugging muscle.

---

### Wrapping MCP Tools with Langfuse

We’ll use a **decorator** to track every tool call automatically.

```python
from langfuse import observe

def langfuse_track(tool_name):
    """Wrap MCP tools with Langfuse tracking."""
    def decorator(func):
        return observe(name=tool_name)(func)
    return decorator
```

Now apply it to each MCP tool:

```python
@mcp.tool()
@langfuse_track("add_todo")
async def add_todo(title: str, description: Optional[str] = None):
    ...
```

Repeat for `list_todos`, `update_todo_status`, and `delete_todo`.

**Hands-On Challenge**
Add a **new MCP tool** called `clear_all_todos()` and wrap it with Langfuse tracking.

---

### Running and Testing

**Step 1: Run MCP Server**

```bash
uv run main.py
```

**Step 2: Connect in LM Studio**

* Open `mcp.json`.
* Add your server config.
* Restart LM Studio and enable your MCP server.

**Step 3: Test Commands**
Try:

* `"Add a to-do for finishing my Langfuse course."`
* `"List my todos."`

Check Langfuse Cloud → Dashboard → Events. You’ll see every call logged!

**Hands-On Challenge**
Run 5–10 commands in LM Studio. Then, open Langfuse and answer:

* Which tool was used most?
* What inputs/outputs did you see?

---

### Debugging and Troubleshooting

**Common Issues**

* `ModuleNotFoundError: langfuse` → You forgot to `uv add langfuse`.
* `Invalid API Key` → Check `.env` spelling.
* MCP server not showing in LM Studio → Wrong path in `mcp.json`.

**Pro Tip**
Enable logs in LM Studio → right sidebar → “Show Logs.”

**Hands-On Challenge**
Purposely break your `update_todo_status` tool (e.g., wrong SQL). Run it, then check how Langfuse logs the error.

---

### Experiment and Extend 

Now that you’ve got MCP + Langfuse working, try these ideas:

* Add **priority levels** to your todos.
* Wrap an **external API** (e.g., weather API) and log usage.
* Compare usage patterns when different people test your server.

**Final Challenge**
Build a **new MCP tool** (your choice: weather, notes, calculator, etc.), integrate Langfuse tracking, and share screenshots of:

1. Your LM Studio conversation.
2. The Langfuse dashboard showing tracked calls.

---
 
## Wrap-Up

Congrats! You’ve learned how to:

* Set up Langfuse and connect it to MCP.
* Track every MCP tool call.
* Debug and monitor your AI in real-time.

This is a **huge leap**: now you don’t just give your AI tools — you also watch, learn, and improve based on how they’re used.

---

## Further Learning

* [Langfuse Docs](https://langfuse.com/docs)
* [Model Context Protocol](https://modelcontextprotocol.io)
* [LM Studio](https://lmstudio.ai)
* [SQLite Docs](https://sqlite.org/docs.html)


### Submission Guidelines
1. **GitHub Submission:**
    - Update your existing project directory with the new main.py and .env files.
    - Push the updated project to your GitHub repository.
    - Take a screenshot of a conversation in LM Studio where you use at least two of your todos tools (e.g., add_todo and list_todos).
    - Take a screenshot of the corresponding trace in your Langfuse dashboard.
    - Upload both screenshots to the provided section and include the link to your GitHub repository.

2. **Screenshot Submission:**
    - If you face issues or errors → upload a **screenshot of the error logs** in the image upload section instead.

