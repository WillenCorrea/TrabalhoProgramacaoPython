from src.entities.Base import db
from src.entities.Estoque import Estoque

def adicionar_estoque(carro_id: int, quantidade: int):
    novo_estoque = Estoque(carro_id=carro_id, quantidade=quantidade)
    db.session.add(novo_estoque)
    db.session.commit()
    return novo_estoque

def obter_estoque_por_id(estoque_id: int):
    return Estoque.query.get(estoque_id)

def listar_estoques():
    return Estoque.query.all()

def atualizar_quantidade(estoque_id: int, nova_quantidade: int) -> Estoque:
    estoque = obter_estoque_por_id(estoque_id)
    if estoque:
        estoque.quantidade = nova_quantidade
        db.session.commit()
    return estoque

def deletar_estoque(estoque_id: int):
    estoque = obter_estoque_por_id(estoque_id)
    if estoque:
        db.session.delete(estoque)
        db.session.commit()
        return True
    return False

def obter_por_carro_id(carro_id):
    return Estoque.query.filter_by(carro_id=carro_id).first()