
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
import streamlit as st

load_dotenv()

# Initialize Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7,
    api_key=os.getenv("GROQ_API_KEY")
)

st.title("Research Tool")

user_input = st.text_input("Enter your Prompt")

if st.button("Summarize"):

    if user_input.strip():

        with st.spinner("Generating response..."):
            try:
                result = llm.invoke(user_input)
                st.write(result.content)

            except Exception as e:
                st.error(f"Error: {e}")

    else:
        st.warning("Please enter a prompt.")
