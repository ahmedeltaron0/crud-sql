# pyrefly: ignore [missing-import]
from sqlalchemy import create_engine
# pyrefly: ignore [missing-import]
from sqlalchemy.orm import declarative_base, sessionmaker

from app.core.config import settings


Base = declarative_base()


class Database:
    def __init__(self):

        self.engine = create_engine(settings.DATABASE_URL)

        self.SessionLocal = sessionmaker(
            autocommit=False,
            autoflush=False,
            bind=self.engine,
        )

    def get_db(self):

        db = self.SessionLocal()

        try:
            yield db

        finally:
            db.close()


database = Database()