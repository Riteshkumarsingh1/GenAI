# Text Loaders

from langchain_community.document_loaders import TextLoader

loader = TextLoader("my_file.txt")
documents = loader.load()  # List[Document]

print(documents[0].page_content)
print(documents[0].metadata)







# PyPDFLoader

from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("report.pdf")
pages = loader.load()  # Har page ek Document

for page in pages:
    print(f"Page {page.metadata['page']}: {page.page_content[:100]}...")
    
    
    
    # PDFPlumberLoader    -> PDFs with tables/columns
    # UnstructuredPDFLoader -> Scanned/Images PDFs
    # PyNewPdfLoader -> need layout and image data
    
    
    


    
# CSVLoader
from langchain_community.document_loaders import CSVLoader

loader = CSVLoader("data.csv")
docs = loader.load()






# DirectoryLoader

from langchain_community.document_loaders import DirectoryLoader
from langchain_community.document_loaders import TextLoader

loader = DirectoryLoader(
    "./my_documents/",
    glob="**/*.txt",           # Sirf .txt files
    loader_cls=TextLoader,
    recursive=True             # Sub-folders bhi
)
docs = loader.load()







# many more loaders like

# 1. WebBaseLoader   -> used for static website for extraction of text content from web pages (URLs)