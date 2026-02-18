from src.entities.Base import db
from src.entities.Funcionario import Funcionario

def adicionar_funcionario(nome: str, cpf: str, email: str = None, cargo: str = None, salario: float = None) -> Funcionario:
    novo_funcionario = Funcionario(nome=nome, cpf=cpf, email=email, cargo=cargo, salario=salario)
    db.session.add(novo_funcionario)
    db.session.commit()
    return novo_funcionario

def obter_funcionario_por_id(funcionario_id: int):
    return Funcionario.query.get(funcionario_id)

def listar_funcionarios():
    return Funcionario.query.all()

def atualizar_funcionario(funcionario_id: int, nome: str = None, cpf: str = None, email:str = None, cargo: str = None, salario: float = None) -> Funcionario:
    funcionario = obter_funcionario_por_id(funcionario_id)
    if funcionario:
        if nome:
            funcionario.nome = nome
        if cpf:
            funcionario.cpf = cpf
        if email:
            funcionario.email = email
        if cargo:
            funcionario.cargo = cargo
        if salario is not None:
            funcionario.salario = salario
        db.session.commit()
    return funcionario

def deletar_funcionario(funcionario_id: int):
    funcionario = obter_funcionario_por_id(funcionario_id)
    if funcionario:
        db.session.delete(funcionario)
        db.session.commit()
        return True
    return False
