from fastapi import APIRouter
from services.ItemService import ItemService
from models.index import Item

router = APIRouter(prefix="/users", tags=["Users"])
item_service = ItemService()

@router.post("/")
def create_item(item: Item):
    return item_service.create_item(item)

@router.get("/")
def get_items():
    return item_service.get_items()

@router.get("/{item_id}")
def get_item(item_id: int):
    return item_service.get_item(item_id)

@router.put("/{item_id}")
def update_item(item_id: int, item: Item):
    return item_service.update_item(item_id, item)

@router.delete("/{item_id}")
def delete_item(item_id: int):
    return item_service.delete_item(item_id)
