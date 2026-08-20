from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableSequence


load_dotenv()

prompt = PromptTemplate(
    template='generate a tweet about {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='generate a linkedin post about {topic}',
    input_variables=['topic']
)

model = ChatGroq()

parser = StrOutputParser()

parallel_chain= RunnableParallel({
    'tweet': RunnableSequence(prompt, model, parser),
    'linkedin': RunnableSequence(prompt2, model, parser)
    
})
result = parallel_chain.invoke({'topic':'AI'})
print(result)