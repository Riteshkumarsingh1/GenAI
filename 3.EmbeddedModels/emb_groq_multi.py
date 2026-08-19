from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv
load_dotenv()
embeddings=HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
documents = [
    "India is a country in Asia.",
    "Delhi is the capital of India.",
    "Cricket is a popular sport in India."
]

vectors = embeddings.embed_documents(documents)

print(vectors)
