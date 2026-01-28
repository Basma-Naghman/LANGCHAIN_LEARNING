from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableSequence , RunnableParallel ,RunnablePassthrough , RunnableLambda ,  RunnableBranch
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv() 
model = ChatGroq(
            model = "meta-llama/llama-4-scout-17b-16e-instruct",
            groq_api_key = os.getenv("GROQ_API_KEY")
        )

parser = StrOutputParser()
prompt1 = PromptTemplate(
    template = "write detail report on {topic}",
    input_variables=["topic"]
)

prompt2 = PromptTemplate(
    template="summarize the following text \n {text}",
    input_variables=["text"]
)

report_chain = RunnableSequence(prompt1,model,parser)
brach_chain = RunnableBranch(
    (lambda x:len(x.split()) > 50 , RunnableSequence(prompt2,model,parser)),
    RunnablePassthrough()
)

final_chain = RunnableSequence(report_chain,brach_chain)
result = final_chain.invoke({"topic":"Russian invasion of Ukraine"})
print(result)