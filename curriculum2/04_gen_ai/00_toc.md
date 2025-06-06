## Topics 
- No code Gen AI tools
  - Chat based tools: Chatgpt, Claude, perplexity, grok.ai, MS copilot, gemini
  - Coding Assistant: Github copilot, claude
  - AI Coding editor: Cursor.dev
  - Image generation: midjourney, Meta AI 
  - Chat with your documents: Notebook LLM

- Prompt engineering 
  - define the role 
  - give examples 
  - Be descriptive 
  - Use Structure: Few shot, zero shot, chain of thought, system prompts
 
- Into to LLMs 
  - transformers, attentions, tokenization 

- Open-source models
  - hugging face
  - gguf
  - Text models: LLammA, Mistral, Gemma, Deepseek, Qwen, Phi-2
  - Vision models: Stable diffusion
  - Speech models: whisper
  - model sizes and architecture types

- How to run these models locally 
  - Ollama
  - LM Studio
  - llamma.cpp and 
  - Nvidia and cuda 
  - Quantization 

- (Project) Building a local Gen AI Application e.g. QnA chatbot, summarizer

- Data Collection and Processing
  - Collecting High quality domain data 
  - Data processing: Pre-processing, De-duplication
  - Converting to Alpaca, Sharegpt and JSONL format
  - Intro to Tokenizers
  - Changing data distribution: Sampling, Augmentation 
  - Evaluation 

- Finetuning a vendor model like (openai's chatgpt)

- Finetuning with LoRA
  - Why LoRA? Introduction to parameter-efficient fine-tuning
  - Tools: QLoRA, PEFT, Hugging Face transformers, trl 
  - Model requirements: base model + adapters
  - Hardware optimizations (bitsandbytes, gradient checkpointing)

- (Project) Fine-tune a 7B LLM on your own dataset with QLoRA using 8-bit

- Evaluation and inference 
  - Evaluating LLMs (BLEU, ROUGE, perplexity)
  - Human-in-the-loop evaluation (simple UI)
  - Quantizing fine-tuned models
  - Running fine-tuned models with llama.cpp or Ollama

- (Projects) Evaluate performance of your LoRA-tuned model vs base

- (Capstone Project)
  - Build a Local Domain-Specific LLM Assistant. Choose a domain: finance, legal, healthcare, code, etc.
  - Collect/curate 500–1,000 high-quality examples
  - Fine-tune using LoRA
  - Build a Gradio app to demo the assistant


- Advanced topics 
  - Retrieval Augmented Generation (RAG)
  - Embedding and Vector databases (ChromaDB, FAISS)
  - Multi-modal models (miniGPT, CLIP)
  - Model distillation and pruning 

