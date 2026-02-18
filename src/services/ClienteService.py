import src.repositories.ClienteRepository as ClienteRepository
from src.entities.Cliente import Cliente
from marshmallow import ValidationError

def adicionar_cliente(nome: str, cpf: str, email: str, telefone: str):

    if not nome or nome.strip() == "":
        raise ValidationError("Nome é um campo obrigatório.")

    if not cpf or cpf.strip() == "":
        raise ValidationError("CPF é um campo obrigatório.")

    existente = ClienteRepository.buscar_por_cpf(cpf)
    if existente:
        raise ValidationError("CPF já cadastrado.")

    return ClienteRepository.adicionar_cliente(nome, cpf, email, telefone)

def obter_cliente_por_id(cliente_id):
    cliente = ClienteRepository.obter_cliente_por_id(cliente_id)
    if not cliente:
        raise ValidationError(f"Cliente com ID {cliente_id} não encontrado.")
    return cliente

def listar_clientes():
    return ClienteRepository.listar_clientes()

def atualizar_cliente(cliente_id, nome=None, email=None, telefone=None):
    cliente = ClienteRepository.obter_cliente_por_id(cliente_id)
    if not cliente:
        raise ValidationError(f"Cliente com ID {cliente_id} não encontrado.")
    if nome is not None and nome.strip() == "":
        raise ValidationError("Nome não pode ser vazio.")
    
    return ClienteRepository.atualizar_cliente(cliente_id, nome, email, telefone)

def deletar_cliente(cliente_id):
    cliente = ClienteRepository.obter_cliente_por_id(cliente_id)
    if not cliente:
        raise ValidationError(f"Cliente com ID {cliente_id} não encontrado.")
    return ClienteRepository.deletar_cliente(cliente_id)