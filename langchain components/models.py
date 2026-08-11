from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
model = ChatOpenAI (model='gpt-4', temprature =0)
result = model.invoke("Hello!")
print(result.context)