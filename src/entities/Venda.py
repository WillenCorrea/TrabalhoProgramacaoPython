from sqlalchemy import Column, Integer, String, Float, ForeignKey, Date
from sqlalchemy.orm import relationship
from src.entities.Base import Base

class Venda(Base):
    __tablename__ = "vendas"

    id = Column(Integer, primary_key=True)
    data = Column(Date, nullable=False)
    valor_total = Column(Float, nullable=False)

    cliente_id = Column(Integer, ForeignKey("cliente.id"))
    funcionario_id = Column(Integer, ForeignKey("funcionario.id"))
    carro_id = Column(Integer, ForeignKey("carro.id"))

    cliente = relationship("Cliente", back_populates="vendas")
    funcionario = relationship("Funcionario", back_populates="vendas")
    carro = relationship("Carro", back_populates="vendas")