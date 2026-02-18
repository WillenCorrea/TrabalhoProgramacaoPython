import re

from flask_restful import Resource
from flask_apispec import marshal_with
from flask_apispec.views import MethodResource
from marshmallow import Schema, fields

import src.services.ClienteService as ClienteService
import src.services.FuncionarioService as FuncionarioService
import src.services.CarroService as CarroService
import src.services.EstoqueService as EstoqueService
import src.services.VendaService as VendaService

class ClienteSchema(Schema):
    id = fields.Int()
    nome = fields.Str()
    cpf = fields.Str()
    email = fields.Str()
    telefone = fields.Str()


class FuncionarioSchema(Schema):
    id = fields.Int()
    nome = fields.Str()


class CarroSchema(Schema):
    id = fields.Int()
    marca = fields.Str()
    modelo = fields.Str()
    ano = fields.Int()
    preco = fields.Float()

class EstoqueSchema(Schema):
    id = fields.Int()
    carro_id = fields.Int()
    quantidade = fields.Int()


class VendaResponseSchema(Schema):
    id = fields.Int()
    cliente_id = fields.Int()
    funcionario_id = fields.Int()
    carro_id = fields.Int()
    data = fields.Date()
    valor_total = fields.Float()

    cliente_nome = fields.Method("get_cliente_nome")
    carro_nome = fields.Method("get_carro_nome")

    def get_cliente_nome(self, obj):
        return obj.cliente.nome if obj.cliente else None

    def get_carro_nome(self, obj):
        return f"{obj.carro.marca} {obj.carro.modelo}" if obj.carro else None


class DadosVendasResponseSchema(Schema):
    clientes = fields.Nested(ClienteSchema, many=True)
    funcionarios = fields.Nested(FuncionarioSchema, many=True)
    carros = fields.Nested(CarroSchema, many=True)
    estoques = fields.Nested(EstoqueSchema, many=True)
    vendas = fields.Nested(VendaResponseSchema, many=True)

class DadosIniciais:
    def __init__(self, clientes, funcionarios, carros, estoques, vendas):
        self.clientes = clientes
        self.funcionarios = funcionarios
        self.carros = carros
        self.estoques = estoques
        self.vendas = vendas

class DadosIniciaisVendas(MethodResource, Resource):

    @marshal_with(DadosVendasResponseSchema)
    def get(self):

        return DadosIniciais(
            clientes=ClienteService.listar_clientes(),
            funcionarios=FuncionarioService.listar_funcionarios(),
            carros=CarroService.listar_carros(),
            estoques=EstoqueService.listar_estoques(),
            vendas=VendaService.listar_vendas()
        )
