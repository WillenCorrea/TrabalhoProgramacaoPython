from src.entities.Base import db
from src.entities.Cliente import Cliente

def adicionar_cliente(nome: str,cpf: str, email: str=None, telefone: str=None) -> Cliente:
    novo_cliente = Cliente(nome=nome,cpf=cpf, email=email, telefone=telefone)
    db.session.add(novo_cliente)
    db.session.commit()
    return novo_cliente

def obter_cliente_por_id(cliente_id: int):
    return Cliente.query.get(cliente_id)

def listar_clientes(): 
    return Cliente.query.all()

def atualizar_cliente(cliente_id: int, nome: str = None, email: str = None, telefone: str = None) -> Cliente:
    cliente = obter_cliente_por_id(cliente_id)
    if cliente:
        if nome:
            cliente.nome = nome
        if email:
            cliente.email = email
        if telefone:
            cliente.telefone = telefone
        db.session.commit()
    return cliente

def deletar_cliente(cliente_id: int) -> None:
    cliente = obter_cliente_por_id(cliente_id)
    if cliente:
        db.session.delete(cliente)
        db.session.commit()

def buscar_por_cpf(cpf):
    return Cliente.query.filter_by(cpf=cpf).first()
