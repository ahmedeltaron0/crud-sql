# pyrefly: ignore [missing-import]
from fastapi import FastAPI

from app.db.database import Base, database
from app.models.item_model import Item
from app.routers.item_router import router


Base.metadata.create_all(bind=database.engine)


app = FastAPI()


app.include_router(router)