from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os

load_dotenv()
prompt = PromptTemplate(
    template="Explain the term {term} in simple words.",
    input_variables=["term"]
)
model = ChatGroq(
            model = "meta-llama/llama-4-scout-17b-16e-instruct",
            groq_api_key = os.getenv("GROQ_API_KEY")
        )

parser = StrOutputParser()
chain = prompt | model | parser
result = chain.invoke({'term':"AI"})
print(result)

chain.get_graph().print_ascii()