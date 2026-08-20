#1. Chroma (Local, Persistent - Most Common for Learning)


from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader

# Load aur split karo (pehle 2 videos ka kaam)
loader = TextLoader("my_data.txt")
docs = loader.load()
splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
chunks = splitter.split_documents(docs)

# Embedding model initialize karo
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

# Vector store create karo (ye automatically embeddings generate karega)
vector_store = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="./chroma_db"  # Persistent storage - restart ke baad bhi data rahega
)

# Similarity search
query = "What is RAG?"
results = vector_store.similarity_search(query, k=3)  # Top 3 similar chunks

for doc in results:
    print(doc.page_content)
    print(doc.metadata)  # Source info bhi milega!











#2. FAISS (Fast, In-Memory)


from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings

embeddings = OpenAIEmbeddings()

# Directly from documents
vector_store = FAISS.from_documents(chunks, embeddings)

# Save to disk for later use
vector_store.save_local("faiss_index")

# Load kar lo
loaded_store = FAISS.load_local("faiss_index", embeddings, allow_dangerous_deserialization=True)

# Search karo
results = loaded_store.similarity_search("Your query here", k=3)











#3. Pinecone (Cloud, Production)

import os
from langchain_pinecone import PineconeVectorStore
from langchain_openai import OpenAIEmbeddings

os.environ["PINECONE_API_KEY"] = "your-api-key"

embeddings = OpenAIEmbeddings()

vector_store = PineconeVectorStore(
    index_name="my-index",
    embedding=embeddings
)

# Add documents
vector_store.add_documents(chunks)

# Search
results = vector_store.similarity_search("query", k=3)


































from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document

# ------------------------------------------
# 0. EMBEDDING MODEL (Free, No API Key)
# ------------------------------------------
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Persistent directory (Data save rahegi)
persist_dir = "./my_crud_vector_db"

# ------------------------------------------
# 1. CREATE (C) - Vector Store Banana
# ------------------------------------------
print("🟢 STEP 1: CREATE - Adding initial documents...")

initial_docs = [
    Document(
        page_content="Machine Learning is a subset of Artificial Intelligence.",
        metadata={"topic": "AI", "difficulty": "Beginner"}
    ),
    Document(
        page_content="Python is a high-level programming language.",
        metadata={"topic": "Coding", "difficulty": "Beginner"}
    ),
    Document(
        page_content="Transformers architecture revolutionized Natural Language Processing.",
        metadata={"topic": "AI", "difficulty": "Advanced"}
    )
]

# IDs manually set karo taaki update/delete easy ho
ids = ["doc_ml", "doc_python", "doc_transformers"]

# Vector store create karo
vector_store = Chroma.from_documents(
    documents=initial_docs,
    embedding=embeddings,
    ids=ids,
    persist_directory=persist_dir
)

print("✅ Vector Store created successfully!\n")

# ------------------------------------------
# 2. READ (R) - Similarity Search (Retrieve)
# ------------------------------------------
print("🔵 STEP 2: READ - Searching for 'AI concepts'...")
results = vector_store.similarity_search("AI concepts", k=3)

for i, doc in enumerate(results):
    print(f"  Result {i+1}: {doc.page_content} (ID: {doc.metadata.get('id', 'N/A')})")

print("\n" + "-" * 50 + "\n")

# ------------------------------------------
# 3. UPDATE (U) - Document Update karna
# ------------------------------------------
print("🟡 STEP 3: UPDATE - Updating 'doc_ml' document...")

updated_doc = Document(
    page_content="Machine Learning (ML) and Deep Learning (DL) are core subsets of Artificial Intelligence, used in Generative AI.",
    metadata={"topic": "AI", "difficulty": "Intermediate"}  # Metadata bhi change kiya
)

# Update by ID
vector_store.update_document(
    document_id="doc_ml",
    document=updated_doc
)

print("✅ Document 'doc_ml' updated successfully!\n")

# ------------------------------------------
# 4. CREATE (C) - Naya Document Add karna (Append)
# ------------------------------------------
print("🟢 STEP 4: CREATE (Append) - Adding a new document...")

new_doc = Document(
    page_content="LangChain is a framework for building applications with LLMs.",
    metadata={"topic": "GenAI", "difficulty": "Intermediate"}
)

# Add karte waqt naya ID do
vector_store.add_documents(
    documents=[new_doc],
    ids=["doc_langchain"]
)

print("✅ New document 'doc_langchain' added successfully!\n")

# ------------------------------------------
# 5. DELETE (D) - Document Hatao
# ------------------------------------------
print("🔴 STEP 5: DELETE - Removing 'doc_transformers'...")

vector_store.delete(ids=["doc_transformers"])

print("✅ Document 'doc_transformers' deleted successfully!\n")

# ------------------------------------------
# 6. VERIFY - Final Check (Read again)
# ------------------------------------------
print("🟣 FINAL VERIFICATION: Searching for 'AI and frameworks'...")
final_results = vector_store.similarity_search("AI and frameworks", k=4)

for i, doc in enumerate(final_results):
    # Note: Chroma metadata mein ID nahi aati by default, isliye alag se print kar rahe hain
    print(f"  Result {i+1}: {doc.page_content[:80]}... (Metadata: {doc.metadata})")

print("\n🎯 CRUD operations completed successfully!")