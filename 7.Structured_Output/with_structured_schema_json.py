from langchain_groq import ChatGroq
from dotenv import load_dotenv
import json

load_dotenv()

# 1. Initialize Model
model = ChatGroq(model="gemma2-9b-it")

# 2. Define JSON Schema (Pure Dictionary - No Pydantic!)
review_schema = {
    "title": "ReviewAnalysis",  # Optional but good practice
    "description": "Schema for analyzing product/service reviews",
    "type": "object",
    "properties": {
        "key_themes": {
            "type": "array",
            "items": {"type": "string"},
            "description": "List of all key themes discussed in the review."
        },
        "summary": {
            "type": "string",
            "description": "A brief, crisp summary of the review."
        },
        "sentiment": {
            "type": "string",
            "enum": ["positive", "negative", "neutral"],  # Strict values!
            "description": "Sentiment of the review."
        },
        "pros": {
            "type": "array",
            "items": {"type": "string"},
            "description": "List of pros mentioned."
        },
        "cons": {
            "type": "array",
            "items": {"type": "string"},
            "description": "List of cons mentioned."
        },
        "reviewer_name": {
            "type": "string",
            "description": "Name of the reviewer, if mentioned."
        }
    },
    "required": ["key_themes", "summary", "sentiment"]  # Pros, cons, name are optional
}

# 3. CRITICAL: Pass schema with method="json_schema"
# This forces the LLM to strictly follow the JSON schema structure
structured_model = model.with_structured_output(
    review_schema, 
    method="json_schema"  # <--- This tells LangChain to use raw JSON Schema mode
)

# 4. Invoke with your text
text = """
The product arrived on time. Battery life is amazing, but the camera quality is below average. 
Overall, I'm happy with it. - Signed, Rajesh
"""

result = structured_model.invoke(text)

# 5. Print in proper JSON format
print(json.dumps(result, indent=2))