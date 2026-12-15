from typing import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

from .schemas import BaseSchema
from config import API_ROOT

DB_PATH = API_ROOT / "db.sqlite3"
engine = create_engine(rf"sqlite:///{DB_PATH}")

LocalSession = sessionmaker(
    engine,
    autoflush=True,
    expire_on_commit=False
)

def get_session() -> Generator[Session]:
    with LocalSession() as session:
        yield session

def create_db_from_meta() -> None:
    BaseSchema.metadata.create_all(engine)