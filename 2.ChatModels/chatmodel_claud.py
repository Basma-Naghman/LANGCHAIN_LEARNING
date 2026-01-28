from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()

chat_anthropic = ChatAnthropic(model='claude-sonnet-4-5')
result = chat_anthropic.invoke("what is capital of pakistan")

print(result)