from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableSequence , RunnableParallel ,RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv() 
model = ChatGroq(
            model = "meta-llama/llama-4-scout-17b-16e-instruct",
            groq_api_key = os.getenv("GROQ_API_KEY")
        )

passthrough = RunnablePassthrough()

prompt1 = PromptTemplate(
    template= "Write a joke about {topic}",
    input_variables=["topic"]
)

parser = StrOutputParser()

prompt2 = PromptTemplate(
    template="explain the joke in detail {text}",
    input_variables=['text']
)

joke_chain = RunnableSequence(prompt1 , model, parser)
parallel_chain = RunnableParallel({
    'joke':RunnablePassthrough(),
    'expalanation':RunnableSequence(prompt2,model,parser)
})

finally_chain = RunnableSequence(joke_chain , parallel_chain)
result = finally_chain.invoke({"topic":"Politicians"})
print(result)