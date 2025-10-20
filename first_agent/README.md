# 🚀 AI Agent with OpenRouter Integration

This project demonstrates how to build and run a simple **AI Agent** using the `agents` framework with **OpenRouter** as the LLM provider.
It connects to external models (e.g., **xAI Grok**, **OpenAI GPT**, etc.) via the OpenRouter API and executes agentic workflows.

---

## 📖 Features

✅ **OpenRouter API Integration** – Uses `OPENROUTER_API_KEY` to connect with OpenRouter’s large model hub.
✅ **Pluggable Model Selection** – Swap between models like `x-ai/grok-4-fast:free` or OpenAI’s GPT models easily.
✅ **Agentic Workflow** – Uses the `agents` library to create and run an autonomous agent.
✅ **Environment-based Configuration** – All sensitive keys and URLs are stored in a `.env` file.
✅ **Extendable** – Can be expanded to add tools (e.g., web search, database queries, APIs).

---

## 🛠️ Tech Stack

- **Python 3.11+**
- [agents](https://pypi.org/project/agents/) – Agentic AI orchestration framework
- [OpenRouter](https://openrouter.ai) – Universal API for multiple LLMs
- [dotenv](https://pypi.org/project/python-dotenv/) – Secure environment variable management

---

## 📂 Project Structure

```
first_agent/
│
├── main.py             # Entry point for the agent
├── .env                # Environment variables (not committed to Git)
├── requirements.txt    # Project dependencies
└── README.md           # Documentation
```

---

## ⚙️ Installation & Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/yourusername/first_agent.git
   cd first_agent
   ```

2. **Create a virtual environment**

   ```bash
   python -m venv .venv
   source .venv/bin/activate   # For Linux/Mac
   .venv\Scripts\activate      # For Windows
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   Create a `.env` file in the project root:

   ```env
   OPENROUTER_API_KEY=your_openrouter_api_key_here
   OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
   ```

---

## ▶️ Running the Agent

To run the agent, simply execute:

```bash
uv run main.py
```

or

```bash
python main.py
```

---

## 🔄 Switching Models

You can easily change the model by replacing the string inside `model=`.
For example:

```python
model="openai/gpt-4o-mini"
model="google/gemini-1.5-pro"
model="anthropic/claude-3-opus"
```

Check available models on 👉 [OpenRouter Models](https://openrouter.ai/models).

---

## 🚀 Future Improvements

- Add **tool integration** (web search, file I/O, APIs).
- Implement **multi-agent orchestration**.
- Add a **web interface** using Streamlit or FastAPI.

---

🔥 With this setup, you now have a fully working **AI Agent with OpenRouter** that can be extended into more advanced agentic systems.
