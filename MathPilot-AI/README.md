# MathPilot AI — Intelligent Business Calculation Agent

A beginner-friendly GenAI portfolio prototype that uses OpenAI tool calling to solve business calculations through a Streamlit chat interface.

## Features

- Arithmetic, GST, discounts, profit margin, EMI, ROI, invoice and break-even calculations.
- Conversation history and visible tool names.
- Python functions perform calculations; the LLM interprets questions and explains results.

## Architecture

```mermaid
flowchart LR
    A[Streamlit Chat] --> B[OpenAI Agent]
    B --> C[LangGraph Tool Execution]
    C --> D[Python Business Tools]
    D --> B
    B --> A
```

## Setup (Python 3.11 recommended)

```bash
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and replace the placeholder with your OpenAI API key. Never commit the key.

```bash
streamlit run app.py
```

For Streamlit Cloud, set `OPENAI_API_KEY = "your_key"` in app Secrets. The model is `gpt-4.1-mini`; change it in `agent.py` if your account requires a different tool-capable model. API usage may incur charges.

## Example questions

- Calculate 18% GST on ₹5,000.
- Apply a 20% discount to ₹5,000.
- Calculate profit margin for cost ₹600 and revenue ₹1,000.
- Calculate EMI for ₹100,000 at 10% annual interest over 12 months.
- How many units to break even with fixed costs ₹10,000, selling price ₹500 and variable cost ₹300?

## Tests

```bash
python -m unittest test_tools.py
```

## Limitations

This is a portfolio prototype, not accounting or financial advice. GST rates are supplied by the user; calculations exclude jurisdiction-specific rules, fees and other adjustments. Float arithmetic is used for simplicity rather than accounting-grade decimal arithmetic. LLM output can be incorrect; verify important results. Conversation history is session-local. No live deployment is included.
