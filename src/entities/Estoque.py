from sqlalchemy import Column, Integer, String, Float, ForeignKey, Date
from sqlalchemy.orm import relationship
from src.entities.Base import Base

class Estoque(Base):
    __tablename__ = "estoque"

    id = Column(Integer, primary_key=True)
    carro_id = Column(Integer, ForeignKey("carro.id"))
    quantidade = Column(Integer, nullable=False, default=0)
    
    carro = relationship("Carro", back_populates="estoque")
