import re
from flask_restful import Resource, abort
from flask_apispec import marshal_with, use_kwargs
from flask_apispec.views import MethodResource
from marshmallow import Schema, fields, ValidationError, validates
from sqlalchemy.exc import OperationalError, IntegrityError
from sqlalchemy.orm.exc import UnmappedInstanceError
import src.services.EstoqueService as EstoqueService

class EstoqueResponseSchema(Schema):
    id = fields.Int()
    carro_id = fields.Int()
    quantidade = fields.Int()

class EstoqueCreateSchema(Schema):
    carro_id = fields.Int(required=True)
    quantidade = fields.Int(required=True)

    @validates("carro_id")
    def validate_carro_id(self, value):
        if value is None or value <= 0:
            raise ValidationError("ID do carro deve ser um número positivo.")

    @validates("quantidade")
    def validate_quantidade(self, value):
        if value is None or value < 0:
            raise ValidationError("Quantidade deve ser um número não negativo.")

class EstoqueUpdateSchema(Schema):
    quantidade = fields.Int(required=True)

    @validates("quantidade")
    def validate_quantidade(self, value):
        if value is None or value < 0:
            raise ValidationError("Quantidade deve ser um número não negativo.")

class EstoqueItem(MethodResource, Resource):

    @marshal_with(EstoqueResponseSchema)
    def get(self, estoque_id):
        try:
            return EstoqueService.obter_estoque_por_id(estoque_id)
        except ValidationError as ve:
            abort(404, message=str(ve))
        except OperationalError:
            abort(500, message="Erro ao conectar ao banco de dados.")

    @use_kwargs(EstoqueUpdateSchema)
    @marshal_with(EstoqueResponseSchema)
    def put(self, estoque_id, quantidade):
        try:
            estoque = EstoqueService.atualizar_quantidade(estoque_id, quantidade)
            return estoque
        except ValidationError as ve:
            abort(400, message=str(ve))
        except OperationalError:
            abort(500, message="Erro ao conectar ao banco de dados.")

    def delete(self, estoque_id):
        try:
            EstoqueService.deletar_estoque(estoque_id)
            return {}, 204
        except ValidationError as ve:
            abort(404, message=str(ve))
        except UnmappedInstanceError:
            abort(400, message="Estoque já foi removido.")
        except OperationalError:
            abort(500, message="Erro ao conectar ao banco de dados.")

class EstoqueList(MethodResource, Resource):

    @marshal_with(EstoqueResponseSchema(many=True))
    def get(self):
        try:
            return EstoqueService.listar_estoques()
        except OperationalError:
            abort(500, message="Erro ao conectar ao banco de dados.")

    @use_kwargs(EstoqueCreateSchema)
    @marshal_with(EstoqueResponseSchema)
    def post(self, carro_id, quantidade):
        try:
            estoque = EstoqueService.adicionar_estoque(carro_id, quantidade)
            return estoque, 201
        except ValidationError as ve:
            abort(400, message=str(ve))
        except IntegrityError:
            abort(400, message="Já existe um estoque para este carro.")
        except OperationalError:
            abort(500, message="Erro ao conectar ao banco de dados.")
