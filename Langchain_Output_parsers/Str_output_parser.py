from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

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
    template="2 line of summary of given topic:{text}",
    input_variables=["text"]
)

parser = StrOutputParser()
chain = template1 | model | parser | template2 | model| parser
result = chain.invoke({"topic":"AI Students"})
print(result)