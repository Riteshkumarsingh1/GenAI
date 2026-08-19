from langchain_groq import ChatGroq
from dotenv import load_dotenv
import streamlit as st
load_dotenv()
model = ChatGroq(model="mixtral-8x7b-32768")
st.header('research tool')

user_input= st.text_input('enter your prompt.')


if st.button('Summarize'):
    if user_input:  # Safety check to avoid empty prompts
        result = model.invoke(user_input)
        st.write(result.content)
    else:
        st.warning("Please enter some text first.")