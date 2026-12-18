
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from tools import business_tools


def build_agent(api_key):

    # 1. Initialize OpenAI Model
    model = ChatOpenAI(
        model="gpt-4.1-mini",
        api_key=api_key,
        temperature=0
    )

    # 2. System Prompt
    prompt = """
    You are MathPilot AI, a business calculation assistant.

    - Use tools for all calculations.
    - Ask for missing information.
    - Never invent tax rates.
    - Explain results in simple English.
    - Treat EMI and ROI calculations as estimates, not advice.
    """

    # 3. Create AI Agent
    agent = create_agent(
        model=model,
        tools=business_tools,
        system_prompt=prompt
    )

    return agent
