# pyrefly: ignore [missing-import]
from sqlalchemy.orm import Session

from app.models.item_model import Item


class ItemRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, item_data: dict):
        item = Item(**item_data)

        self.db.add(item)
        self.db.commit()
        self.db.refresh(item)

        return item

    def get_all(self):
        return self.db.query(Item).all()

    def get_by_id(self, item_id: str):
        return self.db.query(Item).filter(Item.id == item_id).first()

    def update(self, item_id: str, item_data: dict):
        item = self.get_by_id(item_id)

        if not item:
            return None

        for key, value in item_data.items():
            setattr(item, key, value)

        self.db.commit()
        self.db.refresh(item)

        return item

    def delete(self, item_id: str):
        item = self.get_by_id(item_id)

        if not item:
            return None

        self.db.delete(item)
        self.db.commit()

        return item