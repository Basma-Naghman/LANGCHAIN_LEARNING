from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableSequence , RunnableParallel ,RunnablePassthrough , RunnableLambda
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv() 
model = ChatGroq(
            model = "meta-llama/llama-4-scout-17b-16e-instruct",
            groq_api_key = os.getenv("GROQ_API_KEY")
        )


prompt1 = PromptTemplate(
    template= "Write a joke about {topic}",
    input_variables=["topic"]
)
parser = StrOutputParser()

joke_chain = RunnableSequence(prompt1 , model, parser)
parallel_chain = RunnableParallel({
    "joke":RunnablePassthrough(),
    "joke_word_count":RunnableLambda(lambda x:f"tha joke has {len(x.split())} words")
    })

finally_chain = RunnableSequence(joke_chain , parallel_chain)
result = finally_chain.invoke({"topic":"Mirror"})
print(result)