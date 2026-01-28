from langchain_groq import ChatGroq
from dotenv import load_dotenv
import streamlit as st 
import os
load_dotenv()

st.header("Research tool")

user_input = st.text_input("Enter your research query:")
if st.button("Submit"):
    if user_input:
        chat = ChatGroq(
            model = "meta-llama/llama-4-scout-17b-16e-instruct",
            groq_api_key = os.getenv("GROQ_API_KEY")
        )
        response = chat.invoke(user_input)
        st.write(response)
    else:
        st.write("Please enter a query.")  