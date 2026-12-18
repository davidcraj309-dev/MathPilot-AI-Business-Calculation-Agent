
# MathPilot AI — Intelligent Business Calculation Agent

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://mathpilot-ai-business-calculation-agent-8qc7ryqk8ls7newncysjvn.streamlit.app/)

## Live Application

https://mathpilot-ai-business-calculation-agent-8qc7ryqk8ls7newncysjvn.streamlit.app/

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-412991?logo=openai&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C)
![LangGraph](https://img.shields.io/badge/LangGraph-Agentic%20AI-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)

## Project Overview

MathPilot AI is an intelligent business calculation agent that uses OpenAI, LangChain, LangGraph and Python tools to solve real-world business calculations through a conversational Streamlit interface.

The LLM understands user questions, selects appropriate calculation tools and explains the results in simple English.

## Features

- Intelligent AI tool calling
- Natural language business calculations
- Eight business calculation tools
- Conversational memory
- Automated mathematical calculations
- Input validation and error handling
- Unit testing
- Interactive Streamlit chat interface

## Business Calculation Tools

| Tool | Business Application |
|---|---|
| Calculator | Basic arithmetic operations |
| GST | Tax and billing calculations |
| Discount | Retail pricing |
| Profit Margin | Business profitability |
| EMI | Loan repayment estimation |
| ROI | Return on investment |
| Invoice | Product billing |
| Break-even | Business planning |

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend and mathematical calculations |
| OpenAI GPT-4.1 Mini | Large language model |
| LangChain | LLM integration and tool calling |
| LangGraph | Agent execution workflow |
| Streamlit | Interactive web application |
| Unittest | Automated testing |
| Python-dotenv | Environment variable management |

## System Architecture

```mermaid
flowchart TD
    A[User Question] --> B[Streamlit Interface]
    B --> C[OpenAI Agent]
    C --> D[LangGraph Tool Execution]
    D --> E[Python Business Tools]
    E --> C
    C --> F[AI Generated Response]
    F --> B
```

## Project Structure

```text
MathPilot-AI/
│
├── .streamlit/
│   └── config.toml
├── tests/
│   └── test_tools.py
├── app.py
├── agent.py
├── tools.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/davidcraj309-dev/MathPilot-AI-Business-Calculation-Agent.git
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

Python 3.11 is recommended.

### 3. Configure OpenAI API Key

Create a `.env` file:

```env
OPENAI_API_KEY=your_api_key_here
```

Never commit your actual API key to GitHub.

### 4. Run the Application

```bash
streamlit run app.py
```

## Example Questions

| Question | Expected Result |
|---|---|
| Calculate 18% GST on ₹5,000 | ₹5,900 |
| Apply a 20% discount on ₹5,000 | ₹4,000 |
| Calculate profit margin for ₹600 cost and ₹1,000 revenue | 40% |
| Calculate ROI for ₹10,000 invested and ₹15,000 final value | 50% |
| Calculate invoice for 5 products costing ₹100 with 18% GST | ₹590 |
| Calculate break-even for ₹10,000 fixed cost, ₹500 selling price and ₹300 variable cost | 50 units |

## Unit Testing

Run all business calculation tests:

```bash
python -m unittest discover -s tests -v
```

Unit tests validate calculation accuracy and basic error handling without requiring OpenAI API calls.

## Streamlit Cloud Deployment

The application is configured for Streamlit Cloud deployment.

Add the OpenAI API key in Streamlit Secrets:

```toml
OPENAI_API_KEY = "your_api_key_here"
```

## Key Learning Outcomes

- Generative AI application development
- Agentic AI workflows
- LLM tool calling
- Prompt engineering
- Conversational memory
- Business process automation
- Python unit testing
- API integration and security
- Cloud deployment

## Limitations

- This application is a portfolio prototype, not financial or accounting advice.
- GST rates must be provided by the user.
- EMI and ROI calculations are estimates.
- Floating-point arithmetic is used for simplicity.
- Important financial calculations should be independently verified.
- Conversation history is session-local.
- OpenAI API usage may incur charges.

## Future Enhancements

- PDF invoice generation
- Excel and CSV integration
- Financial document analysis
- Voice-based calculation assistant
- Calculation history database
- Multi-agent business assistant

## Author

**David Raj**

Aspiring Generative AI Developer

GitHub: https://github.com/davidcraj309-dev

---

**MathPilot AI — Smart Calculations. Intelligent Decisions.**
