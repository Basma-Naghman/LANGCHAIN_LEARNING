from dotenv import load_dotenv
import os
from langchain_core.prompts import ChatPromptTemplate
#dynamic multiple messages
chat_prompt = ChatPromptTemplate([
    ('system','You are helpful {domain} Assistant'),
    ('human','Explain the term {topic}')
])

prompt = chat_prompt.invoke({'domain':'AI','topic':'Machine learning'})
print(prompt)