from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage , HumanMessage ,AIMessage
from dotenv import load_dotenv
import os 

load_dotenv()

model = ChatGroq(groq_api_key=os.getenv("GROQ_API_KEY"),
        model = "openai/gpt-oss-120b")
chat_history = [SystemMessage(content="You are a helpful assistant")]

while True:
    user_input = input("You: ")
    chat_history.append(HumanMessage(content=user_input))
    if user_input == "exit":
        break
    result = model.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content))
    print("AI: ",result.content)
    
print("chat_history : ",chat_history)    