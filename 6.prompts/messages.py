from langchain_core.messages import SystemMessage , HumanMessage, AIMessage
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq()

messages =[
    SystemMessage(content='you are genious assistant'),
    HumanMessage(content='tell me about  langchain')
]

result = model.invoke(messages)

messages.append(AIMessage(coontent=result.content))

print(messages)