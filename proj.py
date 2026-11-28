import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash",
    temperature=1.5,
    google_api_key=os.getenv("GOOGLE_API_KEY"),
)
st.header('Resarch Tool')
user_input =st.text_input('Enter your Prompt')
if st.button('Summarize'):
    result=llm.invoke(user_input)
    st.write(result.content)