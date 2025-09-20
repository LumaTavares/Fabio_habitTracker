from fastapi import HTTPException, status
from typing import List
from sqlmodel import Session
from App.model.models import Item
from App.model.dto import ItemCreate, ItemUpdate, ItemPublic
from App.repository.item_repository import ItemRepository

class ItemService:
    def __init__(self, session: Session):
        self.repo = ItemRepository(session)

    def create(self, payload: ItemCreate) -> ItemPublic:
        # Verifica se já existe um hábito com o mesmo nome
        if self.repo.get_by_name(payload.name):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Item name already exists"
            )

        # Cria o item usando o repositório (já trata dias da semana, se houver)
        item = self.repo.create(payload)

        # Retorna como schema público
        return ItemPublic.model_validate(item)

    def list(self, offset: int = 0, limit: int = 100) -> List[ItemPublic]:
        items = self.repo.list(offset, limit)
        return [ItemPublic.model_validate(i) for i in items]

    def get(self, item_id: int) -> ItemPublic:
        item = self.repo.get(item_id)
        if not item:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
        return ItemPublic.model_validate(item)

    def update(self, item_id: int, payload: ItemUpdate) -> ItemPublic:
        item = self.repo.get(item_id)
        if not item:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")

        # Atualiza o item usando o repositório (incluindo dias da semana)
        item = self.repo.update(item, payload)
        return ItemPublic.model_validate(item)

    def delete(self, item_id: int) -> None:
        item = self.repo.get(item_id)
        if not item:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
        self.repo.delete(item)
