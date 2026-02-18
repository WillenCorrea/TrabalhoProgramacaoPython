from src.entities.Base import db
from src.entities.Carro import Carro
from sqlalchemy.exc import IntegrityError

def adicionar_carro(marca, modelo, ano, preco):
    novo_carro = Carro(marca=marca, modelo=modelo, ano=ano, preco=preco)
    db.session.add(novo_carro)

    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        raise IntegrityError("Carro já cadastrado.", params=None, orig=None)

    return novo_carro

def obter_carro_por_id(carro_id: int):
    return Carro.query.get(carro_id)

def listar_carros():
    return Carro.query.all()

def atualizar_preco(carro_id: int, novo_preco: str) -> Carro:
    carro = obter_carro_por_id(carro_id)
    if carro:
        carro.preco = novo_preco
        db.session.commit()
    return carro
        
def deletar_carro(carro_id: int):
    carro = obter_carro_por_id(carro_id)
    if carro:
        db.session.delete(carro)
        db.session.commit()
        return True
    return False