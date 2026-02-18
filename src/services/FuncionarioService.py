import src.repositories.FuncionarioRepository as FuncionarioRepository
from src.entities.Funcionario import Funcionario
from marshmallow import ValidationError

def adicionar_funcionario(nome: str, cpf: str, email: str = None, cargo: str = None, salario: float = None):
    if not nome or nome.strip() == "":
        raise ValidationError("Nome é um campo obrigatório.")
    if not cpf or cpf.strip() == "":
        raise ValidationError("CPF é um campo obrigatório.")
    if not cargo or cargo.strip() == "":
        raise ValidationError("Cargo é um campo obrigatório.")
    if salario is None or salario < 0:
        raise ValidationError("Salário deve ser um número não negativo.")
    
    return FuncionarioRepository.adicionar_funcionario(nome, cpf, email, cargo, salario)

def obter_funcionario_por_id(funcionario_id: int):
    funcionario = FuncionarioRepository.obter_funcionario_por_id(funcionario_id)
    if not funcionario:
        raise ValidationError(f"Funcionário com ID {funcionario_id} não encontrado.")
    
    return funcionario

def atualizar_funcionario(funcionario_id: int, nome: str = None, cpf: str = None, email:str = None, cargo: str = None, salario: float = None):
    funcionario = FuncionarioRepository.obter_funcionario_por_id(funcionario_id)
    if not funcionario:
        raise ValidationError(f"Funcionário com ID {funcionario_id} não encontrado.")
    if nome is not None and nome.strip() == "":
        raise ValidationError("Nome não pode ser vazio.")
    if cpf is not None and cpf.strip() == "":
        raise ValidationError("CPF não pode ser vazio.")
    if cargo is not None and cargo.strip() == "":
        raise ValidationError("Cargo não pode ser vazio.")
    if salario is not None and salario < 0:
        raise ValidationError("Salário deve ser um número não negativo.")
    
    return FuncionarioRepository.atualizar_funcionario(funcionario_id, nome, cpf, email, cargo, salario)

def deletar_funcionario(funcionario_id: int):
    funcionario = FuncionarioRepository.obter_funcionario_por_id(funcionario_id)
    if not funcionario:
        raise ValidationError(f"Funcionário com ID {funcionario_id} não encontrado.")
    
    return FuncionarioRepository.deletar_funcionario(funcionario_id)

def listar_funcionarios():
    return FuncionarioRepository.listar_funcionarios()
