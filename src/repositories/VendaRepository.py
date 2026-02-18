from src.entities.Venda import Venda
from src.entities.Base import db

def criar_venda(cliente_id, funcionario_id, carro_id, data, valor_total):
    nova = Venda(
        cliente_id=cliente_id,
        funcionario_id=funcionario_id,
        carro_id=carro_id,
        data=data,
        valor_total=valor_total
    )

    db.session.add(nova)
    db.session.commit()
    db.session.refresh(nova)
    return nova


def obter_venda_por_id(venda_id):
    return Venda.query.get(venda_id)


def listar_vendas():
    return Venda.query.all()


def deletar_venda(venda_id):
    venda = Venda.query.get(venda_id)
    if not venda:
        return False

    db.session.delete(venda)
    db.session.commit()
    return True
