

-----

Welcome to a really exciting lesson where we'll bridge the gap between your AI model and the real-time, ever-changing world of finance. Today, you're going to build a smart assistant that can give you up-to-the-minute financial information.

-----

### Introduction: The AI with a Library Card

Imagine your AI model is like an incredibly smart person who has read every book in a giant library... but the library locked its doors in 2023. They can tell you anything about history, science, or literature up to that point, but they have no idea what happened yesterday.

This is how a **normal API call** works. It uses the model's vast pre-trained knowledge, which is amazing for many tasks, but it has a "knowledge cutoff" date.

Now, what if we gave that smart person a library card and a super-fast internet connection? They could look up anything happening *right now*. That’s exactly what an **API call with Web Search** does\! It allows the model to browse the live internet to find the most current information before giving you an answer.

**Let's see a quick example:**

  * **Normal Call:** "What is the current stock price of Apple?"
      * **AI's Likely Answer:** "As of my last update in early 2023, Apple's stock price was around $150..." (Helpful, but outdated\!)
  * **Web Search Call:** "What is the current stock price of Apple?"
      * **AI's Answer:** "The current stock price of Apple is $215.30 as of this afternoon." (Accurate and real-time\!)

For topics like finance, where numbers change every second, this difference is a game-changer.

-----

### Why Web Search is a Must-Have for Finance

In the world of finance, old news is no news. Using outdated information to make financial decisions is like trying to navigate a new city with a map from the 1980s—you're going to get lost\!

This is where web search becomes your AI's superpower. Here are a few things your finance assistant can do with it:

  * **Real-Time Stock & Crypto Prices:** Fetch the latest prices of stocks like TSLA, cryptocurrencies like BTC, or commodities like gold.
  * **Market News Summaries:** Ask questions like, "What's the latest news affecting the Indian stock market today?" and get a summary of today's headlines.
  * **Economic Indicator Updates:** Instantly retrieve the latest numbers for inflation, GDP growth, or unemployment rates as they are announced.
  * **Company Financial Reports:** Find and summarize the key takeaways from a company's latest quarterly earnings report just by asking.

Without web search, your AI is stuck in the past, making it unreliable for any serious financial application. With web search, it becomes a powerful, real-time analysis tool.

-----

### Project Idea: Let's Build Your Finance Assistant\!

Okay, time to roll up our sleeves\! We're going to build a simple Python-based Finance Assistant.

**Your assistant's mission, should you choose to accept it:**

1.  **Answer Real-Time Finance Questions:** You'll be able to ask it for the current exchange rate between USD and INR and get today's exact number.
2.  **Summarize Breaking News:** You can ask it to "Give me the top 3 headlines about electric vehicle stocks today," and it will fetch and summarize them for you.
3.  **Demonstrate the Difference:** The core of our project will be to compare the answers from a normal API call and a web search call, so you can see the difference firsthand\!

This project is fantastic because it's both educational (you'll understand the *why*) and practical (you'll build something that *actually works*).

-----

### Implementation Steps: Bringing Your Assistant to Life

Don't worry if this looks like a lot at first—we'll walk through it step by step. It's easier than it seems\!

#### **Step 1: Setting Up Your Environment**

That you have already done in previous modules.

#### **Step 2: Writing the Code**

Now for the fun part\! Below is the complete code. here are the two program one is normal API model call and another is web search test by yourself by asking the today's date!!

```python
  from openai import OpenAI
  from dotenv import load_dotenv
  import os

  load_dotenv()
  api_key = os.getenv("OPENROUTER_API_KEY")
  client = OpenAI(
      base_url="https://openrouter.ai/api/v1",
      api_key=api_key,
  )

  def call_api(user_input):
      messages = [
          {"role": "user", "content": user_input}
      ]

      completion = client.chat.completions.create(
          extra_headers={
              "HTTP-Referer": "https://yoursite.com",
              "X-Title": "Your App Name",
          },
          model="openai/o1-mini",
          messages=messages,
          max_tokens=5000,
      )
      return completion.choices[0].message.content

  def call_web_search(ques):
    completion = client.chat.completions.create(
        model="openai/o4-mini",
        web_search_options={}, # this line does the wonders

        messages=[
            {
                "role": "user",
                "content": ques,
            }
        ],
        max_tokens=5000,
    )

    return completion.choices[0].message.content

  if __name__ == "__main__":
      ques = input("How can I assist you today?\n")

      result_of_normal_call = call_api(ques)
      print("Output of normal call")
      print(result_of_normal_call)

      result_of_web_search = call_web_search(ques)
      print("Output of web search call")
      print(result_of_web_search)

```

**Code Breakdown:**

  * We now have two functions: `call_api()` and `call_web_search()`.
  * The only difference is the magic line `web_search_options={},` in the second function. That's all it takes to give your AI access to the internet\!
  * In the main part of the script (`if __name__ == "__main__":`), tyou can ask the *same question* to both functions and print their answers side-by-side. This is how we'll see the power of web search in action.

-----

### Showcase: The Moment of Truth\!

Let's run our new script with a few questions and see what happens.

#### **Scenario 1: India's Inflation Rate**

  * **Question:** "What is India's latest reported inflation rate?"

      * Normal API Output:**

        > "As of my last update in early 2023, India's retail inflation rate was fluctuating around 6-7%. For the most current data, you would need to consult a recent report from the National Statistical Office (NSO) or the Reserve Bank of India."

      * ** Web Search API Output:**

        > "As of the latest official release (for May 2024), India’s headline consumer-price index (CPI) inflation was 4.7%     year-on-year."

    **Result:** The normal call gives a vague, outdated answer and tells you to look elsewhere. The web search call gives you the **exact, up-to-date number**. Winner\!

#### **Scenario 2: Crude Oil Price**

  * **Question:** "What is the price of crude oil today?"

      * ** Normal API Output:**

        > "I cannot provide real-time prices. In early 2023, the price of Brent crude oil was approximately $80-$85 per barrel. Prices are highly volatile and you should check a live financial news source."

      * ** Web Search API Output:**

        > "As of today, August 25, 2025, the price for Brent crude oil is approximately $82.50 per barrel."

    **Result:** Again, one is a history lesson, the other is actionable, real-time information.

-----

### Conclusion: Know Your Tools

 You've built a simple but powerful finance assistant and learned one of the most important lessons in practical AI development.

Here’s the key takeaway:

  * **Normal API Call = Static Knowledge:** Perfect for creative writing, explaining historical events, summarizing concepts, or general knowledge questions. It’s the **encyclopedia**.
  * **Web Search API Call = Dynamic, Real-Time Knowledge:** Essential for anything that changes, like news, stock prices, weather, or recent events. It’s the **live news feed**.

In finance, **accuracy + recency are everything**. By enabling web search, you've transformed your AI from a knowledgeable historian into a savvy, up-to-the-minute market analyst.

Keep experimenting with this code. Try asking it different questions and see how it performs. This is a huge step in your journey to becoming an AI developer\!

#### **Deeper Learning Resources:**

  * To learn more about the API parameters, check out the [OpenAI API Docs](https://platform.openai.com/docs/guides/tools-web-search?api-mode=chat).
  * For details on models and tools available, see the [OpenRouter Documentation](https://openrouter.ai/docs).