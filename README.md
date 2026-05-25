<div align="center">

# 🧠 MindSpace AI Agent

### An intelligent mental wellness companion powered by AI

*Built with Python · FastAPI · Streamlit · LangChain*

---

![MindSpace Chatbot Diagram](diagram_chatbot.png)

</div>

---

## 📖 Overview

**MindSpace** is an AI-powered mental wellness assistant that combines the power of large language models, intelligent agent workflows, and real-time tools to create a supportive conversational experience. It understands user queries, responds naturally and empathetically, and can trigger helpful actions like emergency assistance or expert support routing.

---

## ✨ Features

| Feature | Description |
|---|---|
| 💬 **Conversational AI** | Natural, empathetic mental health focused dialogue |
| 🤖 **AI Agent Workflow** | Tool-calling agent built with LangChain / LangGraph |
| ⚡ **FastAPI Backend** | High-performance async REST API |
| 🎨 **Streamlit Frontend** | Clean, calming chat interface |
| 🔧 **Modular Tools** | Pluggable tool system for external services |
| 🧠 **Multi-LLM Support** | Works with OpenAI, Groq, and Ollama |
| 📍 **Extensible** | Easy to add new tools, workflows, and integrations |

---

## 📂 Project Structure

```
MIND_SPACE_AI_AGENT/
│
├── back-end/
│   ├── ai_agent.py          # Core AI agent logic & LLM interaction
│   ├── config.py            # Configuration & environment variables
│   ├── main.py              # FastAPI entry point & API routes
│   └── tools.py             # Agent tools, helpers & service integrations
│
├── frontend.py              # Streamlit chat interface
├── main.py                  # Application runner
├── requirements.txt         # Project dependencies
├── pyproject.toml           # Alternative dependency config
├── .env                     # Environment variables (not committed)
├── .gitignore
└── README.md
```

---

## ⚙️ Tech Stack

- **Runtime** — Python 3.10+
- **Backend** — FastAPI + Uvicorn
- **Frontend** — Streamlit
- **AI / LLM** — OpenAI, Groq, Ollama
- **Agent Framework** — LangChain, LangGraph
- **HTTP Client** — Requests, HTTPX
- **Config** — python-dotenv

---

## 🚀 Getting Started

### 1️⃣ Clone the Repository

```bash
git clone <your-repository-url>
cd MIND_SPACE_AI_AGENT
```

### 2️⃣ Create a Virtual Environment

**Windows**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**Mac / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

Or if using `pyproject.toml`:
```bash
pip install .
```

### 4️⃣ Set Up Environment Variables

Create a `.env` file in the root directory:

```env
# LLM Provider Keys (add whichever you use)
OPENAI_API_KEY=your_openai_key_here
GROQ_API_KEY=your_groq_key_here

# Optional: Ollama runs locally, no key needed
# OLLAMA_BASE_URL=http://localhost:11434
```

---

## ▶️ Running the Project

### Start the FastAPI Backend

```bash
cd back-end
uvicorn main:app --reload
```

Backend will be available at: `http://127.0.0.1:8000`

> API docs auto-generated at: `http://127.0.0.1:8000/docs`

### Start the Streamlit Frontend

Open a **new terminal** and run:

```bash
streamlit run frontend.py
```

Frontend will open at: `http://localhost:8501`

---

## 🧠 How It Works

```
User (Streamlit UI)
       │
       ▼
  FastAPI Backend  ──►  AI Agent (LangChain)
                              │
                    ┌─────────┼─────────┐
                    ▼         ▼         ▼
                  LLM      Tools    Workflows
            (GPT/Groq/  (Emergency/ (LangGraph
             Ollama)     Expert...)   chains)
                    └─────────┼─────────┘
                              │
                       Final Response
                              │
                       Back to User
```

1. User types a message in the Streamlit chat interface
2. Request is forwarded to the FastAPI backend via REST API
3. The AI agent processes the query using the configured LLM
4. If needed, the agent calls tools (emergency services, expert routing, etc.)
5. The final response is returned and displayed in the chat

---

## 🔧 Module Reference

### `ai_agent.py`
- Agent workflow orchestration
- Prompt template management
- LLM interaction & response parsing
- Tool invocation logic

### `tools.py`
- External service integrations
- Custom action implementations
- Helper utilities
- Emergency & support routing

### `config.py`
- API key management
- Environment variable loading
- Model configuration
- App-wide settings

---

## 🌱 Roadmap

- [ ] 🎙️ Voice interaction support
- [ ] 👨‍⚕️ Therapist recommendation system
- [ ] 🚨 Emergency calling integration
- [ ] 🧠 Memory-enabled conversations
- [ ] 🤖 Multi-agent workflow
- [ ] 🔐 User authentication system
- [ ] 📜 Persistent conversation history
- [ ] 📊 Mood tracking & analytics

---

## 📸 UI Preview

> *Screenshots and demo GIFs coming soon.*

---

## 🤝 Contributing

Contributions, ideas, and improvements are always welcome!

```bash
# 1. Fork the repository
# 2. Create your feature branch
git checkout -b feature/your-feature-name

# 3. Commit your changes
git commit -m "Add: your feature description"

# 4. Push and open a Pull Request
git push origin feature/your-feature-name
```

---

## 📜 License

This project is built for **educational and development purposes**.

---

<div align="center">

## 👨‍💻 Author

**Paras Patel**

*Built with curiosity, late-night debugging, and lots of coffee ☕*

---

*If this project helped you, consider giving it a ⭐ on GitHub!*

</div>