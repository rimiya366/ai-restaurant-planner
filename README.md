# 🍽️ GourmetStudio AI: Open-Source Restaurant Planner

A sleek, dark-themed AI orchestration dashboard that automatically designs restaurant brand identities and curated signature menus based on user-selected cuisines. 

This project runs **100% locally** on your machine—ensuring complete privacy, zero API costs, and no dependency on third-party cloud services like OpenAI.

---

## ✨ Features
* **Dynamic Concept Generation:** Type in any cuisine (e.g., Arabic, Italian, Japanese, Fusion Mexican) to immediately spin up a restaurant concept.
* **Modern Luxury UI/UX:** Built with Streamlit and styled with custom glassmorphic layout CSS overrides for a premium, dark-mode dashboard experience.
* **Modern LangChain Architecture:** Uses modern **LangChain Expression Language (LCEL)** pipes to sequentially chain prompts together.
* **Completely Free & Local:** Powered by the open-source **Qwen 2.5 (1.5B)** model via **Ollama**.

---

## 🛠️ Tech Stack
* **Frontend UI:** Streamlit (Python)
* **LLM Orchestration:** LangChain Core & LangChain Ollama
* **Local Inference Engine:** Ollama
* **Foundation Model:** Qwen 2.5 (1.5B Parameters)

---

## 🚀 Getting Started

### Prerequisites
1. Install **Python 3.9+** on your machine.
2. Download and install **Ollama** from [ollama.com](https://ollama.com).

### Step 1: Download & Run the Local Model
Open your terminal or command prompt and start the local model service:
```bash
ollama run qwen2.5:1.5b
```

### Step 2: Install Required Dependencies
Run the following command in a new terminal window to download the required open-source Python packages:
```bash
pip install streamlit langchain-ollama langchain-core
```
Step 3: Run the Application

Execute the Streamlit server to open your brand-new local interface:
```bash

streamlit run app.py
