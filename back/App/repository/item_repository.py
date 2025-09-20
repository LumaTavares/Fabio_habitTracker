from sqlmodel import Session, select
from typing import List, Optional
from App.model.dto import ItemCreate, ItemUpdate
from App.model.models import Item, DiaSemanaTable, ItemDiaSemana

class ItemRepository:
    def __init__(self,session:Session):
        self.session = session

    def list(self, offset: int = 0, limit: int = 100) -> List[Item]:
        return list(self.session.exec(select(Item).offset(offset).limit(limit)).all())
    
    def get(self, item_id: int) -> Optional[Item]:
        return self.session.get(Item, item_id)
    
    def get_by_name(self, name: str) -> Optional[Item]:
        return self.session.exec(select(Item).where(Item.name == name)).first()
    
    def create(self, payload: ItemCreate) -> Item:
        item = Item(
            name=payload.name,
            secao=payload.secao,
            frequencia_dias=payload.frequencia_dias
        )
        self.session.add(item)
        self.session.commit()
        self.session.refresh(item)

        if payload.frequencia_diaSemana:
            for dia_enum in payload.frequencia_diaSemana:
                # Busca o dia no banco ou cria se não existir
                dia = self.session.exec(
                    select(DiaSemanaTable).where(DiaSemanaTable.name == dia_enum)
                ).first()
                if not dia:
                    dia = DiaSemanaTable(name=dia_enum)
                    self.session.add(dia)
                    self.session.commit()
                    self.session.refresh(dia)

                # Cria a associação muitos-para-muitos
                association = ItemDiaSemana(item_id=item.id, dia_id=dia.id)
                self.session.add(association)

            self.session.commit()

        return item
    

    def delete(self, item: Item) -> None:
        self.session.delete(item)
        self.session.commit()
    
    def update(self, item: Item, data: ItemUpdate) -> Item:
        update_data = data.model_dump(exclude_unset=True)

        
        for key, value in update_data.items():
            if key != "frequencia_diaSemana":
                setattr(item, key, value)
        self.session.add(item)
        self.session.commit()
        self.session.refresh(item)

        
        if "frequencia_diaSemana" in update_data and update_data["frequencia_diaSemana"] is not None:
            new_dias = set(update_data["frequencia_diaSemana"])

            # Obtém dias atuais do item
            current_dias = set(
                assoc.dia_id for assoc in self.session.exec(
                    select(ItemDiaSemana).where(ItemDiaSemana.item_id == item.id)
                )
            )

            # dias a adicionar
            for dia_enum in new_dias:
                # busca ou cria o dia
                dia = self.session.exec(
                    select(DiaSemanaTable).where(DiaSemanaTable.name == dia_enum)
                ).first()
                if not dia:
                    dia = DiaSemanaTable(name=dia_enum)
                    self.session.add(dia)
                    self.session.commit()
                    self.session.refresh(dia)

                # só adiciona se ainda não estiver associado
                if dia.id not in current_dias:
                    assoc = ItemDiaSemana(item_id=item.id, dia_id=dia.id)
                    self.session.add(assoc)

            # dias a remover
            for dia_id in current_dias:
                dia_obj = self.session.get(ItemDiaSemana, (item.id, dia_id))
                if dia_obj and DiaSemanaTable(dia_id).name not in new_dias:
                    self.session.delete(dia_obj)

            self.session.commit()

        return item