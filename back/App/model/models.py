from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
from typing import List
from App.model.enums import DiaSemana 

# Modelo base do Item (Hábito)
class ItemBase(SQLModel):
    name: str = Field(index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    frequencia_dias: int | None = Field(default=None, index=True)
    secao: str | None = Field(default=None, index=True)

# Tabela associativa (muitos-para-muitos)
class ItemDiaSemana(SQLModel, table=True):
    __tablename__ = "itemdiasemana"
    item_id: int = Field(foreign_key="item.id", primary_key=True)
    dia_id: int = Field(foreign_key="diasemana_table.id", primary_key=True)

# Tabela de Dias da Semana
class DiaSemanaTable(SQLModel, table=True):
    __tablename__ = "diasemana_table"
    id: int | None = Field(default=None, primary_key=True)
    name: DiaSemana
    itens: List["Item"] = Relationship(
        back_populates="dias", link_model=ItemDiaSemana
    ) #List[tipovar] = Relationship (algo,tabela associativa)

# Tabela de Item (Hábito)
class Item(ItemBase, table=True):
    __tablename__ = "item"
    id: int | None = Field(default=None, primary_key=True)
    dias: List[DiaSemanaTable] = Relationship(
        back_populates="itens", link_model=ItemDiaSemana
    )

