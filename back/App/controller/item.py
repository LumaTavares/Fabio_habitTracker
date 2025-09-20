from fastapi import APIRouter, Query, Depends
from typing import List, Annotated
from App.util.database import SessionDep
from App.model.dto import ItemCreate, ItemUpdate, ItemPublic
from App.service.item_service import ItemService

router = APIRouter(prefix="/itens", tags=["Itens"])

def get_itens_service(session: SessionDep) -> ItemService:
    return ItemService(session)

ServiceDep = Annotated[ItemService, Depends(get_itens_service)]

@router.post("/", response_model=ItemPublic, status_code=201)
def create_item(item: ItemCreate, service: ServiceDep):
    return service.create(item)

@router.get("/", response_model=List[ItemPublic])
def read_item(
    service: ServiceDep,
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100,
):
    return service.list(offset, limit)

@router.get("/{item_id}", response_model=ItemPublic)
def read_item(item_id: int, service: ServiceDep):
    return service.get(item_id)

@router.patch("/{hero_id}", response_model=ItemPublic)
def update_hero(item_id: int, item: ItemUpdate, service: ServiceDep):
    return service.update(item_id, item)

@router.delete("/{item_id}", status_code=204)
def delete_hero(item_id: int, service: ServiceDep):
    service.delete(item_id)
    return None