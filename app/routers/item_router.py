# pyrefly: ignore [missing-import]
from fastapi import APIRouter, Depends, HTTPException
# pyrefly: ignore [missing-import]
from sqlalchemy.orm import Session

from app.db.database import database
from app.schemas.item_schema import (
    ItemCreate,
    ItemUpdate,
    ItemResponse,
)
from app.services.item_service import ItemService


router = APIRouter(
    prefix="/items",
    tags=["Items"],
)


@router.post("/", response_model=ItemResponse)
def create_item(
    item: ItemCreate,
    db: Session = Depends(database.get_db),
):

    service = ItemService(db)

    return service.create_item(item.model_dump())


@router.get("/", response_model=list[ItemResponse])
def get_items(
    db: Session = Depends(database.get_db),
):

    service = ItemService(db)

    return service.get_items()


@router.get("/{item_id}", response_model=ItemResponse)
def get_item(
    item_id: str,
    db: Session = Depends(database.get_db),
):

    service = ItemService(db)

    item = service.get_item_by_id(item_id)

    if not item:
        raise HTTPException(
            status_code=404,
            detail="Item not found",
        )

    return item


@router.put("/{item_id}", response_model=ItemResponse)
def update_item(
    item_id: str,
    item: ItemUpdate,
    db: Session = Depends(database.get_db),
):

    service = ItemService(db)

    item_data = item.model_dump(exclude_unset=True)

    updated_item = service.update_item(
        item_id,
        item_data,
    )

    if not updated_item:
        raise HTTPException(
            status_code=404,
            detail="Item not found",
        )

    return updated_item


@router.delete("/{item_id}")
def delete_item(
    item_id: str,
    db: Session = Depends(database.get_db),
):

    service = ItemService(db)

    deleted_item = service.delete_item(item_id)

    if not deleted_item:
        raise HTTPException(
            status_code=404,
            detail="Item not found",
        )

    return {
        "message": "Item deleted successfully"
    }