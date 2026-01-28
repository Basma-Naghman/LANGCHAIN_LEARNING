from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser

load_dotenv()
model  = ChatGroq(
            model = "meta-llama/llama-4-scout-17b-16e-instruct",
            groq_api_key = os.getenv("GROQ_API_KEY")
)
parser = JsonOutputParser()
template1 = PromptTemplate(
    template="list 5 keys {topic} /n {format_instruction}",
    input_variables=[{"topic"}],
    partial_variables={"format_instruction":parser.get_format_instructions()}
)

chain = template1 | model | parser
result = chain.invoke({"topic":"Technology"})
print(result)