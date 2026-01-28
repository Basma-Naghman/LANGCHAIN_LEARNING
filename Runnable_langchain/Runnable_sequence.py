from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableSequence
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv() 
prompt1 = PromptTemplate(
    template= "Write a joke about {topic}",
    input_variables=["topic"]
)

model = ChatGroq(
            model = "meta-llama/llama-4-scout-17b-16e-instruct",
            groq_api_key = os.getenv("GROQ_API_KEY")
        )
parser = StrOutputParser()

prompt2 = PromptTemplate(
    template="explain the joke in detail {text}",
    input_variables=['text']
)

chain = RunnableSequence(prompt1,model,parser,prompt2,model,parser)
result = chain.invoke({"topic":"AI"})
print(result)