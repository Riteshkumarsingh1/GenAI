from langchain_groq import ChatGroq
from dotenv import load_dotenv
from typing import TypedDict, Annotated

load_dotenv()

model = ChatGroq()

# schema
class review(TypedDict) :
    summary:Annotated[str,"A brief summary of the review."]
    sentiment:Annotated[str,"return sentiments of the review. Either negative , positive or neutral."]
    
structured_model = model.with_structured_output(review)

result = structured_model.invoke(""" Structured output transforms the natural language capabilities of LLMs into predictable, parseable formats that can be reliably integrated into software systems.  """)

print(type(result))