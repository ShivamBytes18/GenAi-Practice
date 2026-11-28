import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash",
    temperature=1.5,
    google_api_key=os.getenv("GOOGLE_API_KEY"),
)

result = llm.invoke("Suggest me 5 Indian names")

print(result.content[0]["text"])