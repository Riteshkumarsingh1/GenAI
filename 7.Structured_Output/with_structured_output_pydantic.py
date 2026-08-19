from langchain_groq import ChatGroq
from dotenv import load_dotenv
from pydantic import BaseModel, Field
load_dotenv()

model = ChatGroq()

# schema
class review(BaseModel) :
    
    key_themes : list[str] = Field(description='write down all the key themes discussed in the review in a list.')
    summary : str = Field(description='a brief summary of review')
    sentiment: Literal["pos","neg"] = Field(description='return sentimment of the review , either negative , positive or neutral')
    pros: Optional[list[str]]= Field(default=None , description="write all about pros in list")
    cons: Optional[list[str]]=Field(default=None , description='write down all cons in the list')
    
    name: Optional[str] = Field(default= None , description='write the name of the reviewer.')
structured_model = model.with_structured_output(review)

result = structured_model.invoke(""" Structured output transforms the natural language capabilities of LLMs into predictable, parseable formats that can be reliably integrated into software systems.  """)

print0(result.name)