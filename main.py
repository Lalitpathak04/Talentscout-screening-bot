import streamlit as st
import random
import time
from utils import extract_text
from llm import generate_response


st.title("TALENT SCOUT!")
with st.chat_message("assistant"):
    st.markdown(
        "Greetings! I asses your skills, please upload your resume!"
    )
    
uploaded_file = st.file_uploader("Upload your resume here", type=["pdf", "docx"])
if uploaded_file is not None:
    st.markdown("Thank you for uploading your resume!")
    resume_info = extract_text(uploaded_file)
    



if "messages" not in st.session_state:
    st.session_state.messages = []


for messages in st.session_state.messages:
    with st.chat_message(messages["role"]):
        st.markdown(messages["content"])


if prompt := st.chat_input("What is your question?"):
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})
    



    response = generate_response(f"USER: {prompt + resume_info + str(st.session_state.messages)}")
    print(response)
    with st.chat_message("assistant"):
        st.write(response)
    st.session_state.messages.append({"role": "assistant", "content": response})
