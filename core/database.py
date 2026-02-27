import os 
from typing import Generator
from dotenv import load_dotenv

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session


load_dotenv(override=True)

URI = os.getenv("DB_URI")

engine = create_engine(URI, pool_pre_ping=True,)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

def get_connection() -> Session:
    return SessionLocal()

def get_db() -> Generator[Session, None, None]:
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close() 
