from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage

import os

load_dotenv()

# Create Groq LLM
llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model="openai/gpt-oss-120b",
    temperature=0.5,
    max_tokens=100
)

result = llm.invoke([HumanMessage(content="what is Pakistan national bird?")])
print(result.content)