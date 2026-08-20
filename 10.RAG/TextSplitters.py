#1. Basic CharacterTextSplitter


from langchain_text_splitters import CharacterTextSplitter

splitter = CharacterTextSplitter(
    separator="\n\n",      # Double newline par split
    chunk_size=1000,       # 1000 characters per chunk
    chunk_overlap=200,     # 200 characters overlap
    length_function=len    # Character count
)

chunks = splitter.split_text(long_text)
# ya document list ke liye:
docs = splitter.split_documents(documents)




#2. RecursiveCharacterTextSplitter (Most Recommended)
    
from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
    separators=["\n\n", "\n", " ", ""],  # Default: paragraphs → lines → spaces → chars
    length_function=len
)

chunks = splitter.split_documents(documents)








#3. TokenTextSplitter (LLM Context Window Ke Hisaab Se)

from langchain_text_splitters import TokenTextSplitter

splitter = TokenTextSplitter(
    chunk_size=500,        # 500 tokens per chunk
    chunk_overlap=50,
    encoding_name="cl100k_base"  # OpenAI's tokenizer
)

chunks = splitter.split_text(text)








#4. CodeSplitter (Programming Language-Specific)

from langchain_text_splitters import RecursiveCharacterTextSplitter

# Python code ke liye
python_splitter = RecursiveCharacterTextSplitter.from_language(
    language="python",     # "java", "js", "go", "cpp", etc.
    chunk_size=2000,
    chunk_overlap=200
)

chunks = python_splitter.split_text(python_code)