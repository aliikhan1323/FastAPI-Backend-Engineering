from fastapi import FastAPI, Depends
from sqlmodel import Session, select
from app.database import engine, create_db_and_tables
from app.models import Hero, Team
from contextlib import asynccontextmanager

# Add these two imports at the top
from app.ai.loader import process_pdf
from app.ai.vector_store import save_to_vector_store, query_vector_store

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(title='SuperHero API', lifespan=lifespan)

def get_session():
    with Session(engine) as session:
        yield session

@app.get('/')
def read_root():
    return {'message': 'Hero API is live!'}

# --- RAG ENDPOINTS ---

@app.post('/ingest-pdf/')
async def ingest_pdf(file_path: str):
    chunks = process_pdf(file_path)
    save_to_vector_store(chunks)
    return {'message': f'Successfully ingested {len(chunks)} chunks'}

@app.get('/ask/')
async def ask_question(question: str):
    relevant_docs = query_vector_store(question)
    return {'results': [doc.page_content for doc in relevant_docs]}