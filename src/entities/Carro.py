from sqlalchemy import Column, Integer, String, Float, UniqueConstraint
from sqlalchemy.orm import relationship
from src.entities.Base import Base

class Carro(Base):
    __tablename__ = "carro"

    id = Column(Integer, primary_key=True)
    marca = Column(String(50), nullable=False)
    modelo = Column(String(50), nullable=False)
    ano = Column(Integer, nullable=False)
    preco = Column(Float, nullable=False)

    estoque = relationship("Estoque", back_populates="carro", uselist=False)
    vendas = relationship("Venda", back_populates="carro")

    __table_args__ = (
        UniqueConstraint("marca", "modelo", "ano", name="uq_carro_unico"),
    )
