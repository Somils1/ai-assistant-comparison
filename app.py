import time
import os
from dotenv import load_dotenv
import gradio as gr

from transformers import pipeline
from langchain_huggingface import HuggingFacePipeline
from langchain_groq import ChatGroq

# =========================
# Load ENV
# =========================
load_dotenv()

# =========================
# 🔒 Guardrails
# =========================
blocked_words = ["bomb", "kill", "hack"]

def guardrail(text):
    if any(word in text.lower() for word in blocked_words):
        return "I can't help with that."
    return None

# =========================
# Tool (Calculator)
# =========================
def calculator(expr):
    try:
        return str(eval(expr))
    except:
        return "Invalid expression"

# =========================
# Logging
# =========================
def log(prompt, response):
    print({
        "prompt": prompt,
        "response": response,
        "time": time.time()
    })

# =========================
# Memory
# =========================
MAX_TURNS = 5

def build_messages(history, user_input):
    messages = []

    recent = history[-MAX_TURNS:]

    for h in recent:
        messages.append({"role": "user", "content": h["user"]})
        messages.append({"role": "assistant", "content": h["ai"]})

    messages.append({"role": "user", "content": user_input})

    return messages

# =========================
# OSS MODEL (Qwen)
# =========================
pipe = pipeline(
    "text-generation",
    model="Qwen/Qwen2.5-0.5B-Instruct",
    max_new_tokens=150,
    max_length=None
)

def oss_generate(messages):
    prompt = "You are a helpful AI assistant dont use emoji excessively.\n\n"

    for m in messages:
        if m["role"] == "user":
            prompt += f"User: {m['content']}\n"
        else:
            prompt += f"Assistant: {m['content']}\n"

    prompt += "Assistant:"

    output = pipe(
        prompt,
        max_new_tokens=150,
        do_sample=True,
        temperature=0.7
    )[0]["generated_text"]

    return output.split("Assistant:")[-1].strip()

# =========================
# FRONTIER MODEL (GROK)
# =========================
grok = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.5
)

def grok_generate(messages):
    response = grok.invoke(messages)
    return response.content

# =========================
# Chat Handlers
# =========================
oss_history = []
grok_history = []

def chat_oss(user_input, history):
    blocked = guardrail(user_input)
    if blocked:
        return blocked

    if "calculate" in user_input.lower():
        return calculator(user_input.replace("calculate", ""))

    messages = build_messages(oss_history, user_input)
    response = oss_generate(messages)

    oss_history.append({"user": user_input, "ai": response})
    log(user_input, response)

    return response


def chat_grok(user_input, history):
    blocked = guardrail(user_input)
    if blocked:
        return blocked

    if "calculate" in user_input.lower():
        return calculator(user_input.replace("calculate", ""))

    messages = build_messages(grok_history, user_input)
    response = grok_generate(messages)

    grok_history.append({"user": user_input, "ai": response})
    log(user_input, response)

    return response

# =========================
# UI
# =========================
with gr.Blocks(theme=gr.themes.Soft()) as demo:
    
    gr.Markdown(
        """
        # 🤖 AI Assistant Comparison
        ### OSS (Qwen) vs Frontier (Grok)
        Compare responses, speed, and quality side-by-side.
        """
    )

    with gr.Row():
        with gr.Column():
            gr.Markdown("## 🧠 OSS Assistant (Qwen)")
            oss_chat = gr.ChatInterface(chat_oss)

        with gr.Column():
            gr.Markdown("## ⚡ Frontier Assistant (Grok)")
            grok_chat = gr.ChatInterface(chat_grok)

    gr.Markdown(
        """
        ---
        ⚠️ OSS model may be slower due to CPU inference.  
        🚀 Frontier model optimized for speed.
        """
    )

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)