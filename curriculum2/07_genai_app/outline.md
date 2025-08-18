## OpenAI API 
Getting started with OpenAI
- Create OpenAI account and get OpenAI keys. [maybe through openRouter]
- Text Generation 
- Structured Output 

Tools 

- Function Calling 
- MCP 
- Web Search 
- File Search 

Production 
- State management 
- webhooks 

Agents 

## Vector Database
- How does vector database work and why do we need vector database
- What is Embedding model and What are the different Embedding models (Open source : CLIP, Paid : openai ada-002) 
- How to store and retrieve Embedding from vector database (Open source vector db - Chromdb)
- Build a semantic search engine over pdf using Embedding models and Chromdb


## Langchain 
- What is langchain and getting started with langchain
- Core concepts 
  - Prompt Templates and chat models 
  - Output parser and structured output 
- Chains in Langchain 
- Prompt writing/Prompt Engineering (What are the different prompt techniques)  
- Memory 
- Tools and Agents 
- Document Handling   
  - Document Loaders 
  - Text splitters and Why text Splitters 
  - Embeddings and Vector Stores 
  - RAG (with document loaders, text splitters, embeddings and Vector Stores)
- Integrating tools and agents 

## Langsmith and Langgraph 
Langgraph

- Why Langgraph and getting started with Langgraph
- Core concepts 
  - Nodes and Edges
  - States vs States updates 
  - Persistent and replay
- Building Blocks 
  - Defining Nodes and message passing and state handling
  - Branching logic
- Memory 
  - Short term and Long term memory 
  - Adding memory to graph 
  - State Persistent and checkpointers 
- Human in Loop 
- Agents with Langgraph 
  - Tool calling workflows 
  - structured output and tool selection 
  - multiagents (Supervisor node and agent selection) 

Langsmith

- What is Langsmith and why ?
- Getting Started 
  - Setting up Langsmith account
  - Connecting Langchain projects to langsmith 
  - Overview of langgraph dashboard and workflow 
  - tracing a small langchain app
- Tracing and Debugging LLM Application 
  - How tracing works in langsmith 
  - Debugging chains, agents and RAG Pipelines'
  - visualizing inputs, outputs and intermediate steps 
  - identifying errors 
- Evaluation
  - Built in evaluation feature 
  - Human in Loop Evaluation 
  - creating and running evaluation datasets 
- Testing and Experimentation 
  - Comparing LLM versions and prompt variants 
  - Running structured experiments
  - Tracking cost performance tradeoffs

## Deepeval for langchain ecosystem 
Deepeval

- Why Deepeval and LLM Testing 
- Getting started with deepeval 
- Core Evaluation metrics 
  - Accuracy, relevance, coherence metrics 
  - Hallucination detection 
  - Faithfulness Evaluation
  - customizing metrics in deepeval
- Building tests 
  - Designing test cases for different LLM apps (chatbots, RAG, summarization, agents)
  - Ground truth vs heuristic vs model-based evaluation
  - Creating reusable evaluation datasets
  - Automating test runs
- Using Deepeval with Langchain 




