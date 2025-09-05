
---

# Project Module: Build Your Finance Assistant Bot

---

### Introduction: Your AI as a Financial Sidekick

You’ve already learned some pretty cool skills:

* How to **talk to AI models using the API** (that was your first step).
* How to give the AI **tools** so it can actually *do things* (function calling).
* How to give it **real-time awareness** with **web search**.

Now, let’s bring all of that together into a single project: building your very own **Finance Assistant Bot**.

Think of this bot like a helpful financial buddy who can:

* Tell you today’s **stock and crypto prices**.
* Share the **latest currency exchange rates**.
* Summarize **breaking market news**.

In other words, it’s like a junior analyst who never sleeps, always ready with up-to-date answers.

---

### How We’ll Organize This Project

A good project is like a tidy kitchen: everything has its place. To avoid a messy “all-in-one” file, we’ll split the bot into four neat parts:

1. **`api_call.py` – The Telephone Line**

   * This is how your bot “calls” the AI model.
   * It’s just like dialing a friend: you send a message, and the model replies.

2. **`web_search.py` – The Internet Connector**

   * This is your bot’s “Google search skill.”
   * Anytime it needs fresh info, it asks this file to go look it up online.

3. **`finance_tools.py` – The Toolbox**

   * Here we’ll define special tools the bot can use.
   * Examples:

     * `get_stock_price` (find today’s stock/crypto value)
     * `get_exchange_rate` (look up currency conversion)
     * `get_company_news` (summarize breaking headlines)
   * Fun fact: all these tools actually rely on `web_search.py` under the hood.

4. **`main.py` – The Mastermind**

   * This is where the conversation happens.
   * It’s like the bot’s brain: listens to you, decides which tool to use, collects results, and gives you a polished answer.

---

### The Workflow (Step by Step)

Let’s walk through what happens when you ask your bot a question.

1. **You ask:**

   > “What’s the current price of Bitcoin?”

2. **The AI thinks:**

   * “Hmm, this sounds like a job for the `get_stock_price` tool.”

3. **The tool springs into action:**

   * `get_stock_price` calls `web_search.py`.
   * `web_search.py` performs a live search online.
   * It finds the answer: *“Bitcoin is \$1,10,583 right now.”*

4. **The AI responds back to you:**

   * “As of this afternoon, Bitcoin is trading at around \$1,09,500 per coin.”

See the magic? The AI doesn’t just guess—it actually *checks live data* before talking back to you.

---

### What You’ll Learn From This Project

By the time you’re done, you’ll understand:

* How to **connect AI models to tools** (so they can do real work).
* How to **add web search superpowers** for real-time info.
* How to **organize your code** into modules (so things stay clean and scalable).
* How real-world finance apps (like stock trackers or news bots) actually work.

---

### Your Tasks

Here’s your project checklist:

1. **Set up the four files** (`api_call.py`, `web_search.py`, `finance_tools.py`, `main.py`).
2. **Write the web search logic** in `web_search.py`.
3. **Define the tools** in `finance_tools.py` that use web search internally.
4. **Bring it all together** in `main.py` so the bot can answer finance questions.
5. **Test your bot** by asking:

   * “What is Tesla’s stock price today?”
   * “Give me the top 3 news headlines about Indian stock markets.”
   * “What’s the USD to INR exchange rate right now?”

Don’t worry if the answers aren’t always perfect—what matters is that you now understand the *how*.

---

### Wrapping Up

You’ve just built your first AI-powered **Finance Assistant Bot**.

Here’s the key takeaway:

* **Function calling** makes your AI actionable.
* **Web search** makes it current.
* **Modular design** makes it manageable.

This is exactly how developers build AI assistants in the real world—piece by piece, tool by tool.

---

**Deeper Learning Resources:**

* [OpenAI API Docs](https://platform.openai.com/docs/)
* [OpenRouter Documentation](https://openrouter.ai/docs)
* [Beginner’s Guide to APIs](https://www.geeksforgeeks.org/software-testing/what-is-an-api/)

---

# Submission Guidelines

### GitHub Submission

* **Your Task:** Build a **Finance Assistant Bot** that can answer real-time financial questions using function calling + web search.
* **Conversation Log Screenshot:** Run your bot, ask it at least **3 different finance-related questions** (e.g., stock price, exchange rate, market news), and **include a screenshot of the terminal logs** showing the full conversation.
* **Project Upload:** Push the **entire project directory** (all four files: `api_call.py`, `web_search.py`, `finance_tools.py`, `main.py`) to your GitHub repository.
* **README File (Optional but Recommended):** Add a short `README.md` explaining what your bot does and how to run it.

### Screenshot Submission

* If your bot runs successfully → upload the **screenshot of conversation logs** with your GitHub repo link.
* If you face issues or errors → upload a **screenshot of the error logs** in the image upload section instead.

---
