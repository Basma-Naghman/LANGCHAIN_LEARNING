from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel , RunnableBranch , RunnableLambda
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel , Field
from typing import Literal 
import os

load_dotenv()

model1 = ChatGroq(
            model = "meta-llama/llama-4-scout-17b-16e-instruct",
            groq_api_key = os.getenv("GROQ_API_KEY")
        )

parser = StrOutputParser()

class feedback(BaseModel):
    sentiment:Literal["positive","negative"] = Field(description="sentiment of the feedback"),



parser2 = PydanticOutputParser(pydantic_object=feedback)
    
    
    
    
    
prompt = PromptTemplate(
    template="Classify sentiment of following text as positive , negative /n {feedback} /n {format_instructions}",
    input_variables=["feedback"],
    partial_variables={"format_instructions":parser2.get_format_instructions()}
    
) 

classifier_chain = prompt | model1| parser2

prompt2 = PromptTemplate(
    template="write response to this positive feedback \n {feedback}",
    input_variables=["feedback"]
)
prompt3 = PromptTemplate(
    template="write response to this negative feedback \n {feedback}",
    input_variables=["feedback"]
)

Branch_chain = RunnableBranch(
    (lambda x: x.sentiment == "positive", prompt2 | model1 | parser),
    (lambda x: x.sentiment == "negative", prompt3 | model1 | parser),
    RunnableLambda(lambda x: "no valid sentiment found")
)

chain = classifier_chain | Branch_chain
print(chain.invoke({"feedback":"This is bad product"}))

chain.get_graph().print_ascii()