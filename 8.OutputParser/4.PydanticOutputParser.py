from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task = "text-generation"
)

model = ChatHuggingFace(llm=llm)

class Person(BaseModel):
    name: str = Field(description='name of the person')
    age: int = Field(gt=18 , description = 'age of the person')
    city: str = Field(description ='name of the city person belongs to')
    
parser = PydanticOutputParser(pydantic_object=Person)

template = PromptTemplate(
    template = 'generate the name , age and city of a fictional {place} person \n {format_instruction}',
    input_variables=[],
    partial_variables={'format_instruction':parser.get_format_instructions()}

)    

# prompt = template.invoke({'place':'indian'})
# result = model.invoke(prompt)
# final_result= parser.parse(result.content)
# print(final_result)

# or chain it

chain = template |model|parser
result = model.invoke({'place':'indian'})
print(chain)