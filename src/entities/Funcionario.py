from sqlalchemy import Column, Integer, String, Float, ForeignKey, Date
from sqlalchemy.orm import relationship
from src.entities.Base import Base

class Funcionario(Base):
    __tablename__ = "funcionario"

    id = Column(Integer, primary_key=True)
    nome = Column(String(100), nullable=False)
    cpf = Column(String(14), unique=True, nullable=False)
    email = Column(String(100))
    cargo = Column(String(50), nullable=False)
    salario = Column(Float, nullable=False)

    vendas = relationship("Venda", back_populates="funcionario")
