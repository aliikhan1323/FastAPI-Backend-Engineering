from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
import os

# Define where to store the vector data
PERSIST_DIRECTORY = "data/chroma_db"

# Week 4 Topic: Embeddings
def get_embedding_model():
    # This downloads a small, fast model to run on your CPU
    return HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

# Week 4 Topic: Vector Search
def save_to_vector_store(chunks):
    """
    Takes text chunks and saves them into ChromaDB.
    """
    embeddings = get_embedding_model()
    
    vector_db = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=PERSIST_DIRECTORY
    )
    return vector_db

def query_vector_store(query: str):
    """
    Searches the vector database for relevant text chunks.
    """
    embeddings = get_embedding_model()
    vector_db = Chroma(persist_directory=PERSIST_DIRECTORY, embedding_function=embeddings)
    
    # Week 4 Topic: Retrieval Quality
    results = vector_db.similarity_search(query, k=3)
    return results