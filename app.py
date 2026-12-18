
import os
import streamlit as st
from dotenv import load_dotenv
from agent import build_agent

# 1. Page Setup
st.set_page_config(page_title="MathPilot AI", page_icon="🧮")

st.title("MathPilot AI")
st.caption("Intelligent Business Calculation Agent")

# 2. Load API Key
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["OPENAI_API_KEY"]
    except (FileNotFoundError, KeyError):
        st.error("OpenAI API key is missing")
        st.stop()

if not api_key:
    st.error("OpenAI API key is empty")
    st.stop()

# 3. Create Agent
agent = build_agent(api_key)

# 4. Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

# 5. Sidebar
st.sidebar.title("Business Tools")

st.sidebar.write("""
- Calculator
- GST
- Discount
- Profit Margin
- EMI
- ROI
- Invoice
- Break-even
""")

if st.sidebar.button("New Chat"):
    st.session_state.messages = []
    st.rerun()

# 6. Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# 7. User Input
question = st.chat_input("Ask a business calculation...")

if question:

    st.chat_message("user").write(question)

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    # 8. Generate AI Response
    with st.chat_message("assistant"):
        try:
            with st.spinner("Calculating..."):

                result = agent.invoke({
                    "messages": st.session_state.messages
                })

                answer = result["messages"][-1].content

            st.write(answer)

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception:
            st.session_state.messages.pop()
            st.error("Calculation failed. Check your API key or model access.")
