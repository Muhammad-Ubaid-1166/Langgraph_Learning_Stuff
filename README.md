# LangGraph AI Chatbots & Workflows

A collection of LangGraph-based AI workflows, chatbots, and experiments, including RAG (Retrieval-Augmented Generation), Human-in-the-Loop (HITL) patterns, and Multi-Agent systems.

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- Virtual environment (recommended)

### Installation
1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### 🔑 Environment Setup
This project uses environment variables for API keys.
1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```
2. Fill in your API keys in the `.env` file:
   - `OPENAI_API_KEY`: Your OpenAI API Key
   - `GOOGLE_API_KEY`: Your Google Gemini API Key
   - `SAMBANOVA_API_KEY`: Your SambaNova API Key (if using AICC base URL)
   - `OPENROUTER_API_KEY`: Your OpenRouter API Key
   - `ALPHA_VANTAGE_API_KEY`: For stock price tools

## 📂 Project Structure
- `Chatbots/`: Streamlit frontends and backends for various chatbot implementations.
- `MCP_STUFF/`: Model Context Protocol (MCP) server and endpoint examples.
- `*.ipynb`: Educational notebooks covering specific LangGraph concepts (BMI calc, Prompt Chaining, RAG, HITL, etc.).
- `chatbot_with_hitl.py`: A CLI-based chatbot demonstrating Human-in-the-Loop for tool approvals.

## 🛠️ Usage
To run the HITL chatbot:
```bash
python chatbot_with_hitl.py
```

To run Streamlit apps:
```bash
streamlit run Chatbots/streamlit_frontend.py
```

## 🛡️ Security
Hardcoded API keys have been removed and migrated to `.env`. Never commit your `.env` file to version control.
