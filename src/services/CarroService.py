import src.repositories.CarroRepository as CarroRepository
from src.entities.Carro import Carro
from marshmallow import ValidationError
from sqlalchemy.exc import IntegrityError

def adicionar_carro(marca:str, modelo:str, ano:int, preco:float):
    if(marca is None or marca == '' or modelo is None or modelo == ''):
        raise ValidationError(
                "Marca e modelo são campos obrigatórios."
            )
    if(ano is None or ano <= 0):
        raise ValidationError(
                "Ano deve ser um número positivo."
            )
    if(preco is None or preco < 0):
        raise ValidationError(
                "Preço deve ser um número não negativo."
            )
    
    try:
        return CarroRepository.adicionar_carro(marca, modelo, ano, preco)
    except IntegrityError:
        raise ValidationError("Carro já existe no sistema.")

def obter_carro_por_id(carro_id):
    carro = CarroRepository.obter_carro_por_id(carro_id)
    if not carro:
        raise ValidationError(f"Carro com ID {carro_id} não encontrado.")
    return carro

def listar_carros():
    return CarroRepository.listar_carros()

def atualizar_preco(carro_id, novo_preco):
    carro = CarroRepository.obter_carro_por_id(carro_id)
    if not carro:
        raise ValidationError(f"Carro com ID {carro_id} não encontrado.")
    if(novo_preco is None or novo_preco < 0):
        raise ValidationError(
                "Preço deve ser um número não negativo."
            )
    return CarroRepository.atualizar_preco(carro_id, novo_preco)

def deletar_carro(carro_id):
    carro = CarroRepository.obter_carro_por_id(carro_id)
    if not carro:
        raise ValidationError(f"Carro com ID {carro_id} não encontrado.")
    return CarroRepository.deletar_carro(carro_id)