from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate

load_dotenv()
model  = ChatGroq(
            model = "meta-llama/llama-4-scout-17b-16e-instruct",
            groq_api_key = os.getenv("GROQ_API_KEY")
        )


template1 = PromptTemplate(
    template="Explain the following topic:{topic}",
    input_variables=["topic"]
    
)

template2 = PromptTemplate(
    template="summary of given topic:{text}",
    input_variables=["text"]
)

prompt1 = template1.invoke({"topic":"LLM's"})
result1 = model.invoke(prompt1)

prompts2 = template2.invoke({"text":result1.content})
result2 = model.invoke(prompts2)
print("Urdu Translation",result1.content)
print("English Translation",result2.content)
