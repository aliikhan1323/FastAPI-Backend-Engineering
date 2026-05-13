from sqlmodel import create_engine, SQLModel

sqlite_url = 'sqlite:///data/database.db'
engine = create_engine(sqlite_url)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)
