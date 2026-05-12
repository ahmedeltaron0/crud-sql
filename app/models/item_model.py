# pyrefly: ignore [missing-import]
from sqlalchemy import Column, DateTime, Float, Integer, String, text

from datetime import datetime

from app.db.database import Base

class Item(Base):

    __tablename__ = "items"

    id = Column(

        String,

        primary_key=True,

        server_default=text("gen_random_uuid()"),

    )

    name = Column(String, nullable=False)

    description = Column(String, nullable=True)

    price = Column(Float, nullable=False)

    quantity = Column(Integer, nullable=False)

    created_at = Column(DateTime, default=datetime.now)

    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)