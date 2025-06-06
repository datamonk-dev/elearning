## Topics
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


