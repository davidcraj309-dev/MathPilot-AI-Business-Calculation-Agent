from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from tools import business_tools


def build_agent(api_key):
    model = ChatOpenAI(model='gpt-4.1-mini', api_key=api_key, temperature=0)
    return create_agent(
        model=model,
        tools=business_tools,
        system_prompt='You are MathPilot AI, a business calculation assistant. Use tools for all calculations. Ask for missing inputs. Never invent tax rates. Explain results briefly. Treat loan and investment calculations as estimates, not advice.'
    )
