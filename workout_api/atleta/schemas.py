from pydantic import BaseModel, Field
from typing import Optional

class AtletaCreate(BaseModel):
    nome: str = Field(..., example="João Silva")
    cpf: str = Field(..., example="123.456.789-00")
    centro_treinamento: Optional[str] = Field(None, example="CrossFit Central")
    categoria: Optional[str] = Field(None, example="Elite")

class AtletaRead(BaseModel):
    id: int
    nome: str
    cpf: str
    centro_treinamento: Optional[str]
    categoria: Optional[str]

    class Config:
        orm_mode = True

# Resposta curta para GET all (apenas os campos solicitados)
class AtletaShort(BaseModel):
    nome: str
    centro_treinamento: Optional[str]
    categoria: Optional[str]

    class Config:
        orm_mode = True
