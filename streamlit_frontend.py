# import streamlit as st

# with st.chat_message('user'):
#     st.write('Hi')

# with st.chat_message('assistant'):
#         st.write('how can i help you?')

# user_input=st.chat_input('Type here')
# if user_input:
#       with st.chat_message


#  same rersply as user-----------------------------------------


# user_input=st.chat_input('type here')
# if user_input:
#     with st.chat_message('user'):
#         st.text(user_input)
#     with st.chat_message('assistant'):
#         st.text(user_input)    


# ---------------------------------------

# from langgraph_backend import chatbot
# from langchain_core.messages import HumanMessage
# #  st.session_state -> dict 
# if 'message_history' not in st.session_state:
#     st.session_state['message_history'] = []
# # message_history =[]
# for message in st.session_state['message_history']:
#     with st.chat_message(message['role']):
#         st.text(message['content'])

# # {'role':'user' ,'content':'hi}
# # {'role':'assistant','content' :'hi=ello'}

# user_input=st.chat_input('type here')
# if user_input:
#     #  first add the message to history
#     st.session_state['message_history'].append({'role':'user', 'content':user_input})
#     with st.chat_message('user'):
#         st.text(user_input)
#     response=chatbot.invoke({'message':[HumanMessage(content=user_input)]})
#     Ai_message=response['message'][-1].content
#     st.session_state['message_history'].append({'role':'assistant', 'content':Ai_message})    
#     with st.chat_message('assistant'):
#         st.text(Ai_message)    



import streamlit as st
import uuid

from langgraph_backend import chatbot
from langchain_core.messages import HumanMessage

# ---------------------------------
# Initialize Session State
# ---------------------------------

if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []

if 'thread_id' not in st.session_state:
    st.session_state['thread_id'] = str(uuid.uuid4())

# ---------------------------------
# LangGraph Configuration
# ---------------------------------

config = {
    'configurable': {
        'thread_id': st.session_state['thread_id']
    }
}

# ---------------------------------
# Display Previous Messages
# ---------------------------------

for message in st.session_state['message_history']:

    with st.chat_message(message['role']):
        st.write(message['content'])

# ---------------------------------
# Chat Input
# ---------------------------------

user_input = st.chat_input('Type here...')

if user_input:

    # Display user message
    with st.chat_message('user'):
        st.write(user_input)

    # Store user message
    st.session_state['message_history'].append({
        'role': 'user',
        'content': user_input
    })

    # Invoke LangGraph chatbot
    response = chatbot.invoke(
        {
            'message': [
                HumanMessage(content=user_input)
            ]
        },
        config=config
    )

    # Extract AI response
    ai_message = response['message'][-1].content

    # Display AI response
    with st.chat_message('assistant'):
        st.write(ai_message)

    # Store AI response
    st.session_state['message_history'].append({
        'role': 'assistant',
        'content': ai_message
    })
