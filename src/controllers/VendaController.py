import re

from flask_restful import Resource, abort
from flask_apispec import marshal_with, use_kwargs
from flask_apispec.views import MethodResource
from marshmallow import Schema, fields, ValidationError
import src.services.VendaService as VendaService

class VendaResponseSchema(Schema):
    id = fields.Int()
    cliente_id = fields.Int()
    funcionario_id = fields.Int()
    carro_id = fields.Int()
    cliente_nome = fields.Method("get_cliente_nome")
    carro_nome = fields.Method("get_carro_nome")
    data = fields.Date()
    valor_total = fields.Float()

    def get_cliente_nome(self, obj):
        return obj.cliente.nome if obj.cliente else None

    def get_carro_nome(self, obj):
        return f"{obj.carro.marca} {obj.carro.modelo}" if obj.carro else None


class VendaRequestSchema(Schema):
    cliente_id = fields.Int(required=True)
    funcionario_id = fields.Int(required=True)
    carro_id = fields.Int(required=True)
    data = fields.Date(required=True)
    valor_total = fields.Float(required=True)

class VendaItem(MethodResource, Resource):

    @marshal_with(VendaResponseSchema)
    def get(self, venda_id):
        try:
            return VendaService.obter_venda_por_id(venda_id)
        except ValidationError as e:
            abort(404, message=str(e))

    def delete(self, venda_id):
        try:
            VendaService.cancelar_venda(venda_id)
            return '', 204
        except ValidationError as e:
            abort(404, message=str(e))


class VendaList(MethodResource, Resource):

    @marshal_with(VendaResponseSchema(many=True))
    def get(self):
        return VendaService.listar_vendas()

    @use_kwargs(VendaRequestSchema)
    @marshal_with(VendaResponseSchema)
    def post(self, **kwargs):
        try:
            return VendaService.criar_venda(**kwargs)
        except ValidationError as e:
            abort(400, message=str(e))