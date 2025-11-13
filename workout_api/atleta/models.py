from sqlalchemy import Column, Integer, String
from ..database import Base

class Atleta(Base):
    __tablename__ = "athletes"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    cpf = Column(String, unique=True, nullable=False, index=True)
    centro_treinamento = Column(String, nullable=True)
    categoria = Column(String, nullable=True)
