from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage,AIMessage
from dotenv import load_dotenv

load_dotenv()
model = ChatGroq(model="gemma2-9b-it")  # <--- Yeh Google ka model hai, kabhi nahi hat-ta
chat_history =[]
SystemMessage(content='you are helpful Ai')
while True:
    user_input =input('you: ')
    chat_history.append(HumanMessage(content='user_input'))
    if user_input =='exit':
        break
    result =    model.invoke(chat_history)
    chat_history.append(AIMessage(content='result.content'))
    print("AI:" , result.content)
    
    
print(chat_history)