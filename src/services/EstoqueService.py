import src.repositories.EstoqueRepository as EstoqueRepository
from src.entities.Estoque import Estoque
from marshmallow import ValidationError
from sqlalchemy.exc import IntegrityError


def adicionar_estoque(carro_id: int, quantidade: int):
    if carro_id is None or carro_id <= 0:
        raise ValidationError("ID do carro deve ser um número positivo.")
    if quantidade is None or quantidade < 0:
        raise ValidationError("Quantidade deve ser um número não negativo.")

    return EstoqueRepository.adicionar_estoque(carro_id, quantidade)


def obter_estoque_por_id(estoque_id: int):
    estoque = EstoqueRepository.obter_estoque_por_id(estoque_id)
    if not estoque:
        raise ValidationError(f"Estoque com ID {estoque_id} não encontrado.")
    return estoque


def listar_estoques():
    return EstoqueRepository.listar_estoques()


def atualizar_quantidade(estoque_id: int, nova_quantidade: int):
    if nova_quantidade is None or nova_quantidade < 0:
        raise ValidationError("Quantidade deve ser um número não negativo.")

    estoque = EstoqueRepository.obter_estoque_por_id(estoque_id)
    if not estoque:
        raise ValidationError(f"Estoque com ID {estoque_id} não encontrado.")

    return EstoqueRepository.atualizar_quantidade(estoque_id, nova_quantidade)


def deletar_estoque(estoque_id: int):
    estoque = EstoqueRepository.obter_estoque_por_id(estoque_id)
    if not estoque:
        raise ValidationError(f"Estoque com ID {estoque_id} não encontrado.")
    return EstoqueRepository.deletar_estoque(estoque_id)



def obter_estoque_por_carro(carro_id: int):
    return EstoqueRepository.obter_por_carro_id(carro_id)


def diminuir_estoque(carro_id: int):
    estoque = EstoqueRepository.obter_por_carro_id(carro_id)
    if not estoque:
        raise ValidationError("Este carro não possui estoque cadastrado.")
    if estoque.quantidade <= 0:
        raise ValidationError("Estoque insuficiente.")

    return EstoqueRepository.atualizar_quantidade(estoque.id, estoque.quantidade - 1)


def aumentar_estoque(carro_id: int):
    estoque = EstoqueRepository.obter_por_carro_id(carro_id)
    if not estoque:
        raise ValidationError("Este carro não possui estoque cadastrado.")

    return EstoqueRepository.atualizar_quantidade(estoque.id, estoque.quantidade + 1)
