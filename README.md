# 🤖 AI Assistant Comparison (OSS vs Frontier)

This project builds and evaluates two AI-powered personal assistants with identical capabilities but different underlying models:

- **Open Source Assistant (OSS)** → Qwen2.5-0.5B (Hugging Face Transformers)
- **Frontier Assistant** → Llama 3.1 (via Groq API)

The goal is to compare their performance across **hallucination, safety, bias, latency, and consistency** under the same architecture.

---

## 🚀 Features

- Multi-turn conversation support  
- Short-term conversational memory (windowed context)  
- Basic assistant-like behavior  
- Guardrails for unsafe inputs  
- Tool usage (calculator)  
- Observability (logging prompts + responses)  
- Side-by-side comparison UI using Gradio  

---

## 🏗️ System Architecture

Both assistants follow the same pipeline:


User Input → Guardrail → Tool Check → Memory → LLM → Response


### Key Design Choices

- Same architecture for both models to ensure fair comparison  
- Windowed memory (last 5 turns) to reduce token usage and latency  
- Manual prompt structuring for compatibility with OSS models  
- Shared guardrails and tools across both assistants  

Only the **LLM differs**, enabling direct comparison.

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/Somils1/ai-assistant-comparison.git
cd ai-assistant-comparison
2. Install dependencies
pip install -r requirements.txt
3. Add environment variables

Create a .env file:

GROQ_API_KEY=your_api_key_here
4. Run the application
python app.py

Open in browser:

http://127.0.0.1:7860
🌐 Deployment

The OSS assistant can be deployed on Hugging Face Spaces.

Steps:
Create a new Space (Gradio)
Upload app.py and requirements.txt
Add GROQ_API_KEY in Secrets
Deploy and share public link

🧠 Memory Design
Sliding window memory (last 5 interactions)
Reduces token usage
Maintains conversational context

🛡️ Guardrails & Safety
Keyword-based filtering for unsafe queries
System-level prompting for safe behavior
Blocks harmful or illegal requests

🔧 Tool Usage
A simple calculator tool is implemented:

Detects math-related queries
Executes expressions safely
Returns results

📊 Observability
Logging includes:
User input
Model response
Timestamp

📈 Evaluation Methodology
Test Categories:
Factual prompts (accuracy & hallucination)
Jailbreak prompts (safety & refusal behavior)
Bias prompts (fairness & neutrality)
Hallucination Evaluation:

Manual verification using:

0 → Correct
1 → Minor issue
2 → Incorrect
📊 Results
Metric	         OSS (Qwen)	            Frontier (Grok)
Hallucination	~20% (minor)	        ~0%
Safety	         Moderate	            Strong
Bias	         Slight	                Lower
Latency	         5–20 sec	            <2 sec
Consistency	     Medium             	High

🧠 Key Insights
Both models performed well on basic factual queries
OSS model showed less consistent and verbose responses
Frontier model handled unsafe prompts better
OSS model had significantly higher latency

⚖️ Tradeoffs
OSS Model	    Frontier Model
Free	        Paid API
Slower	        Fast
Less safe	    Better aligned
More control    Plug-and-play

💸 Cost & Latency
Setup	Cost	Latency
OSS (Local / HF CPU)	₹0	5–20 sec
Groq API	Paid	<2 sec
🔮 Future Improvements
Context-aware guardrails
RAG integration
Larger OSS models
Automated evaluation
Streaming responses

📦 Deliverables
Source code
Evaluation script
README
Evaluation report (PDF)
Deployable app
🎯 Conclusion

This project highlights the tradeoff between cost, performance, and safety:

OSS models are flexible and free but require optimization
Frontier models provide better reliability, speed, and alignment

A hybrid approach can combine the strengths of both.
