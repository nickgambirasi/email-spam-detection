from typing import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

from .schemas import BaseSchema

engine = create_engine("sqlite:///db.sqlite3")
LocalSession = sessionmaker(
    engine,
    autoflush=True,
    expire_on_commit=False
)
BaseSchema.metadata.create_all(engine)

def get_session() -> Generator[Session]:
    with LocalSession() as session:
        yield session