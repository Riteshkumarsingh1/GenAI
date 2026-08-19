from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task = "text-generation"
)

model = ChatHuggingFace(llm=llm)

# 1st prompt -> detailed report
template1= PromptTemplate(
    template='write delailed report on {topic}',
    input_variables=['topic']
)



# 2nd prompt -> summary
template2= PromptTemplate(
    template='write five line summary on following text /n {text}',
    input_variables=['text']
)

parser = StrOutputParser()

chain = template1 | model | parser | template2 | model | parser #chain creation 

result =chain.invoke({'topic': 'Black Hole'})

print(result.content)