from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
load_dotenv()


prompt1 = PromptTemplate(
    template='generatate a report on {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='generate  5 line summary on given text \n{text}', 
    input_variables=['text']
)

model = ChatGroq()

parser = StrOutputParser()

chain = prompt1|model|parser|prompt2|model|parser

result=chain.invoke({'topic':'cricket'})
print(result)