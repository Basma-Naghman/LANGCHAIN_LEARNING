from langchain_core.messages import SystemMessage , HumanMessage,AIMessage
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

load_dotenv()
model = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model = "openai/gpt-oss-120b"
)

messages = [
    SystemMessage(content="You are a helpful assistant."),
    HumanMessage(content="Tell me about Langchain"),
    
]

result = model.invoke(messages)

messages.append(AIMessage(content= result.content))

print(messages)
