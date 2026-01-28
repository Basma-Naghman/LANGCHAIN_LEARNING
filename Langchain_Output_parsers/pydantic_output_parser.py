from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel , Field

load_dotenv()
model  = ChatGroq(
            model = "meta-llama/llama-4-scout-17b-16e-instruct",
            groq_api_key = os.getenv("GROQ_API_KEY")
)

class Person(BaseModel):
    name:str = Field(description="name of the person")
    age:int = Field(gt=18,description="Age of the person")
    city:str = Field(description="name of city , person belong to")
    
    
parser = PydanticOutputParser(pydantic_object=Person)

template = PromptTemplate(
    template= "Provide a person name , age and city of friction {place} person /n {format_instructions}",
    input_variables=["place"],
    partial_variables={"format_instructions":parser.get_format_instructions()}
)    

chain = template | model| parser
result = chain.invoke({'place':"USA"})
print(result)