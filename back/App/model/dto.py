from App.model.models import ItemBase
from typing import Optional,List
from App.model.enums import DiaSemana 


class ItemPublic(ItemBase): #saida
    id :int

class ItemCreate(ItemBase):
    name:str
    frequencia_dias: Optional[int] = None
    frequencia_diaSemana: Optional[List[DiaSemana]] = None
    secao: Optional[str] 
    
class ItemUpdate(ItemBase):
    name: Optional[str] = None
    frequencia_dias: Optional[int] = None
    frequencia_diaSemana: Optional[List[DiaSemana]] = None  # permite atualizar dias da semana
    secao: Optional[str] = None
