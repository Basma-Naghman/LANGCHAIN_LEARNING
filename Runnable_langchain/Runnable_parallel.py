from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableSequence , RunnableParallel
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv() 
prompt1 = PromptTemplate(
    template="Create a tweet on {topic}",
    input_variables=["topic"]
)

prompt2 = PromptTemplate(
    template="create a linkedin post on {topic}",
    input_variables=["topic"]
)

model = ChatGroq(
            model = "meta-llama/llama-4-scout-17b-16e-instruct",
            groq_api_key = os.getenv("GROQ_API_KEY")
        )

parser = StrOutputParser()
chain = RunnableParallel({
    'tweet':RunnableSequence(prompt1,model,parser),
    'linkdin_post':RunnableSequence(prompt2,model,parser)
})

result = chain.invoke({"topic":"langchain with groq"})
print(result)