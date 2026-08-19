from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain.output_parsers import StructuredOutputParser, ResponseSchema
load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task = "text-generation"
)

model = ChatHuggingFace(llm=llm)
schema = [
    ResponseSchema(name ='fact_1', description =' fact_1 about the topic'),
    ResponseSchema(name ='fact_2', description =' fact_2 about the topic'),
    ResponseSchema(name ='fact_3', description =' fact_3 about the topic'),
    ResponseSchema(name ='fact_4', description =' fact_4 about the topic'),
]

parser = StructuredOutputParser.from_response_schemas(schema)

template =PromptTemplate(
    template ='give 3 facts about {topic} \n {format_instruction}',
    input_variables=['topic'],
    partial_variables={'format_instruction':parser.get_format_instruction()}
    
)

# prompt = template.invoke({'topic':'black hole'})
# result= model.invoke(prompt)
# final_result =  parser.parse(result.content)
# print (final_result)


# or via chain

chain = template |model|parser
result = chain.invoke({'topic':'black hole'})
print(result)