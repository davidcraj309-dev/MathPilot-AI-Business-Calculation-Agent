import os
import streamlit as st
from dotenv import load_dotenv
from agent import build_agent

load_dotenv()
st.set_page_config(page_title='MathPilot AI', page_icon='🧮')
st.title('MathPilot AI')
st.caption('Intelligent Business Calculation Agent | OpenAI + LangGraph')

api_key = os.getenv('OPENAI_API_KEY')
if not api_key:
    try:
        api_key = st.secrets.get('OPENAI_API_KEY')
    except FileNotFoundError:
        api_key = None
if not api_key:
    st.error('Add OPENAI_API_KEY to your .env file or Streamlit Secrets.')
    st.stop()

if 'messages' not in st.session_state:
    st.session_state.messages = []

st.sidebar.header('Business Tools')
st.sidebar.write('GST · Discount · Profit Margin · EMI · ROI · Invoice · Break-even · Calculator')
if st.sidebar.button('New Chat'):
    st.session_state.messages = []
    st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message['role']):
        st.write(message['content'])
        if message.get('tools'):
            st.caption('Tools used: ' + ', '.join(message['tools']))

question = st.chat_input('Example: Calculate 18% GST on ₹5,000')
if question:
    with st.chat_message('user'):
        st.write(question)
    with st.chat_message('assistant'):
        try:
            with st.spinner('Calculating...'):
                agent = build_agent(api_key)
                messages = [{'role': m['role'], 'content': m['content']} for m in st.session_state.messages]
                messages.append({'role': 'user', 'content': question})
                result = agent.invoke({'messages': messages}, config={'recursion_limit': 20})
                answer = result['messages'][-1].content
                if isinstance(answer, list):
                    answer = '\n'.join(p.get('text', '') for p in answer if isinstance(p, dict))
                used = [m.name for m in result['messages'] if m.type == 'tool' and m.name]
            st.write(answer)
            if used:
                st.caption('Tools used: ' + ', '.join(used))
            st.session_state.messages.append({'role': 'user', 'content': question})
            st.session_state.messages.append({'role': 'assistant', 'content': answer, 'tools': used})
        except Exception:
            st.error('Calculation failed. Check your API key, model access and internet connection, then try again.')
