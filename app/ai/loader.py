from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Week 4: Document Loaders & Chunking Strategies
def process_pdf(file_path: str):
    """
    Loads a PDF and splits it into manageable chunks.
    This prevents the LLM from getting 'lost in the middle' (Failure Mode).
    """
    loader = PyPDFLoader(file_path)
    pages = loader.load()
    
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,    # Size of each piece of text
        chunk_overlap=50,  # Keeps context between chunks
        separators=["\n\n", "\n", " ", ""]
    )
    
    chunks = text_splitter.split_documents(pages)
    return chunks