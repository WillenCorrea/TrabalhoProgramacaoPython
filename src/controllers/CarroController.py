import re
from flask_restful import Resource, abort
from flask_apispec import marshal_with, use_kwargs
from flask_apispec.views import MethodResource
from marshmallow import Schema, fields, ValidationError, validates
from sqlalchemy.exc import OperationalError, IntegrityError
import src.services.CarroService as CarroService


class CarroResponseSchema(Schema):
    id = fields.Int()
    modelo = fields.Str()
    marca = fields.Str()
    ano = fields.Int()
    preco = fields.Float()


class CarroCreateSchema(Schema):
    modelo = fields.Str(required=True)
    marca = fields.Str(required=True)
    ano = fields.Int(required=True)
    preco = fields.Float(required=True)


class CarroUpdateSchema(Schema):
    modelo = fields.Str()
    marca = fields.Str()
    ano = fields.Int()
    preco = fields.Float()

    @validates('modelo')
    def validate_modelo(self, value):
        if value is not None and not value.strip():
            raise ValidationError("Modelo do carro não pode ser vazio.")

    @validates('marca')
    def validate_marca(self, value):
        if value is not None and not value.strip():
            raise ValidationError("Marca do carro não pode ser vazia.")

    @validates('ano')
    def validate_ano(self, value):
        if value is not None and value <= 0:
            raise ValidationError("Ano do carro deve ser positivo.")

    @validates('preco')
    def validate_preco(self, value):
        if value is not None and value < 0:
            raise ValidationError("Preço do carro deve ser não negativo.")


class CarroItem(MethodResource, Resource):
    @marshal_with(CarroResponseSchema)
    def get(self, carro_id):
        try:
            return CarroService.obter_carro_por_id(carro_id)
        except ValidationError as ve:
            abort(404, message=str(ve))
        except OperationalError:
            abort(500, message="Erro ao conectar ao banco de dados.")

    @use_kwargs(CarroUpdateSchema)
    @marshal_with(CarroResponseSchema)
    def put(self, carro_id, **kwargs):
        try:
            carro = CarroService.atualizar_carro(carro_id, **kwargs)
            return carro
        except ValidationError as ve:
            abort(400, message=str(ve))
        except IntegrityError:
            abort(400, message="Este carro já foi cadastrado.")
        except OperationalError:
            abort(500, message="Erro ao conectar ao banco de dados.")

    def delete(self, carro_id):
        try:
            CarroService.deletar_carro(carro_id)
            return "", 204
        except ValidationError as ve:
            abort(404, message=str(ve))
        except OperationalError:
            abort(500, message="Erro ao conectar ao banco de dados.")


class CarroList(MethodResource, Resource):
    @marshal_with(CarroResponseSchema(many=True))
    def get(self):
        try:
            return CarroService.listar_carros()
        except OperationalError:
            abort(500, message="Erro ao conectar ao banco de dados.")

    @use_kwargs(CarroCreateSchema)
    @marshal_with(CarroResponseSchema)
    def post(self, **kwargs):
        try:
            carro = CarroService.adicionar_carro(**kwargs)
            return carro, 201
        except ValidationError as ve:
            abort(400, message=str(ve))
        except IntegrityError:
            abort(400, message="Este carro já foi cadastrado.")
        except OperationalError:
            abort(500, message="Erro ao conectar ao banco de dados.")
