from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

load_dotenv()

embedding = HuggingFaceEmbeddings(model ="sentence-transformers/all-MiniLM-L6-v2" , dimentions=300)

documents =[
    "my self rk."
    "my pet name is dk."
    "my school name is hws."
    "mine burder is nk."
]
query = 'tell me about rk '
doc_embeddings = embedding.embed_documents(documents)
query_embedding = embedding.embed_query(query)

scores=cosine_similarity([query_embedding], doc_embeddings)[0]

print(sorted(list(enumerate(scores)), key=lambda x:x[1])[-1])