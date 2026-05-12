# pyrefly: ignore [missing-import]
from sqlalchemy.orm import Session

from app.repositories.item_repository import ItemRepository


class ItemService:
    def __init__(self, db: Session):
        self.repository = ItemRepository(db)

    def create_item(self, item_data: dict):
        return self.repository.create(item_data)

    def get_items(self):
        return self.repository.get_all()

    def get_item_by_id(self, item_id: str):
        return self.repository.get_by_id(item_id)

    def update_item(self, item_id: str, item_data: dict):
        return self.repository.update(item_id, item_data)

    def delete_item(self, item_id: str):
        return self.repository.delete(item_id)