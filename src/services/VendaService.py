import src.repositories.VendaRepository as VendaRepository
import src.services.EstoqueService as EstoqueService
from marshmallow import ValidationError
from datetime import datetime


def criar_venda(cliente_id, funcionario_id, carro_id, data, valor_total):

    estoque = EstoqueService.obter_estoque_por_carro(carro_id)
    if not estoque or estoque.quantidade <= 0:
        raise ValidationError("Não há estoque disponível para este carro.")

    if isinstance(data, str):
        data = datetime.strptime(data, "%Y-%m-%d")

    venda = VendaRepository.criar_venda(
        cliente_id,
        funcionario_id,
        carro_id,
        data,
        valor_total
    )

    EstoqueService.atualizar_quantidade(estoque.id, estoque.quantidade - 1)

    return venda


def obter_venda_por_id(venda_id):
    venda = VendaRepository.obter_venda_por_id(venda_id)
    if not venda:
        raise ValidationError(f"Venda {venda_id} não encontrada.")
    return venda


def listar_vendas():
    return VendaRepository.listar_vendas()


def cancelar_venda(venda_id):
    venda = VendaRepository.obter_venda_por_id(venda_id)
    if not venda:
        raise ValidationError("Venda não encontrada.")

    estoque = EstoqueService.obter_estoque_por_carro(venda.carro_id)
    if estoque:
        EstoqueService.atualizar_quantidade(estoque.id, estoque.quantidade + 1)

    VendaRepository.deletar_venda(venda_id)
    return True
