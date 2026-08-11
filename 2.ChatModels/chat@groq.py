from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()
model = ChatGroq(model='openai/gpt-oss-120b' , temperature =0)

result=model.invoke("suggest me 5 indian male names")
print (result.content)

# from langchain_groq import ChatGroq
# from dotenv import load_dotenv

# print("Program started")

# load_dotenv()

# model = ChatGroq(model="openai/gpt-oss-120b")

# print("Calling model...")

# result = model.invoke("What is the capital of India?")

# print("Model response:")
# print(result.content)

# print("Program finished")