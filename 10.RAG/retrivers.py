#1. Basic VectorStoreRetriever (Default)

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
vector_store = Chroma.from_documents(documents, embeddings)

# ⭐ Vector store ko retriever mein convert karo
retriever = vector_store.as_retriever(
    search_type="similarity",  # "similarity" (default) ya "mmr"
    search_kwargs={"k": 4}     # Top 4 documents return karo
)

# Use karo
results = retriever.invoke("What is RAG?")
for doc in results:
    print(doc.page_content)










#2. MultiQueryRetriever (Query Expansion)

from langchain.retrievers import MultiQueryRetriever
from langchain_openai import ChatOpenAI

base_retriever = vector_store.as_retriever(search_kwargs={"k": 3})

# LLM use karke multiple query variations generate karo
multi_retriever = MultiQueryRetriever.from_llm(
    retriever=base_retriever,
    llm=ChatOpenAI(model="gpt-3.5-turbo")
)

# Query: "How to use transformers?"
# LLM generate karega: ["transformers usage", "how to implement transformers", "transformers tutorial"]
# Har query pe search, sab results combine
results = multi_retriever.invoke("How to use transformers?")
Kaam kaise karta hai? User query ko LLM bhejo, LLM multiple variations generate kare, har variation se documents retrieve karo, saare results combine karo.










#3. ContextualCompressionRetriever (Compression + Filtering)

from langchain.retrievers import ContextualCompressionRetriever
from langchain.retrievers.document_compressors import LLMChainExtractor

base_retriever = vector_store.as_retriever(search_kwargs={"k": 10})

# LLM use karke sirf relevant parts extract karo
compressor = LLMChainExtractor.from_llm(ChatOpenAI())
compression_retriever = ContextualCompressionRetriever(
    base_compressor=compressor,
    base_retriever=base_retriever
)

# Pehle 10 docs aayenge, phir compressor sirf relevant parts nikaalega
results = compression_retriever.invoke("Explain attention mechanism")
Kaam: Base retriever se documents aaye, fir compressor unme se sirf query-se-relevant parts extract karta hai.









#4. EnsembleRetriever (Hybrid Search)

from langchain.retrievers import EnsembleRetriever

# Keyword-based retriever (BM25)
keyword_retriever = BM25Retriever.from_documents(documents)

# Semantic retriever (Vector store)
semantic_retriever = vector_store.as_retriever(search_kwargs={"k": 3})

# Dono ko combine karo
ensemble_retriever = EnsembleRetriever(
    retrievers=[keyword_retriever, semantic_retriever],
    weights=[0.4, 0.6]  # Semantic ko zyada weight
)

results = ensemble_retriever.invoke("machine learning python")








#5. ParentDocumentRetriever

from langchain.retrievers import ParentDocumentRetriever

# Chhote chunks (search ke liye) + bade parent documents (return ke liye)
retriever = ParentDocumentRetriever(
    vectorstore=vectorstore,      # Chhote chunks ke embeddings store
    docstore=InMemoryStore(),      # Full parent documents store
    child_splitter=child_splitter, # Chhote chunks mein todna
    parent_splitter=parent_splitter # Parent documents mein todna
)

# Search chhote chunks pe, return pura parent document
results = retriever.invoke("query")  # Full parent documents aayenge
Kaam: Chhote chunks pe search karo (accuracy ke liye), lekin LLM ko pura context-rich parent document do.