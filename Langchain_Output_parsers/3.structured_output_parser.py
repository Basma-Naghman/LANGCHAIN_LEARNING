#from langchain_groq import ChatGroq
from unittest import result
from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StructuredOutputParser, ResponseSchema
from langchain_groq import ChatGroq

load_dotenv()
model  = ChatGroq(
            model = "meta-llama/llama-4-scout-17b-16e-instruct",
            groq_api_key = os.getenv("GROQ_API_KEY")
)


schema = [
    ResponseSchema(name='Fact_1',description='fact_1 about the topic'),
    ResponseSchema(name='Fact_2',description='fact_2 about the topic'),
    ResponseSchema(name='Fact_3',description='fact_3 about the topic'),
]

parser = StructuredOutputParser.from_response_schemas(schema)
template = PromptTemplate(
    template="provide 3 interesting facts about tha topic:{topic} \n {format_instructions}",
    input_variables=["topic"],
    partial_variables={"format_instructions":parser.get_format_instructions()}
    
)

chain = template | model | parser
result = chain.invoke({"topic":"space exploration"})
print(result)