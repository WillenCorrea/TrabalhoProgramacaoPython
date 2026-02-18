import re

from flask_restful import Resource, abort, request
from flask_apispec import marshal_with, use_kwargs
from flask_apispec.views import MethodResource
from marshmallow import Schema, fields, ValidationError, validates
from sqlalchemy.exc import OperationalError, IntegrityError
import src.services.ClienteService as ClienteService


class ClienteResponseSchema(Schema):
    id = fields.Int()
    nome = fields.Str()
    cpf = fields.Str()
    email = fields.Str(allow_none=True)
    telefone = fields.Str(allow_none=True)


class ClienteRequestSchema(Schema):
    nome = fields.Str(required=True)
    cpf = fields.Str(required=True)
    email = fields.Str(allow_none=True)
    telefone = fields.Str(allow_none=True)

    @validates("nome")
    def validate_nome(self, value):
        if not value.strip():
            raise ValidationError("Nome do cliente não pode ser vazio.")

    @validates("cpf")
    def validate_cpf(self, value):
        """
        Aceita:
        - Somente dígitos: 99999999999
        - Formatado: 999.999.999-99
        """

        cpf_digits = re.sub(r"\D", "", value)

        if len(cpf_digits) != 11:
            raise ValidationError("CPF deve conter 11 dígitos.")

    @validates("email")
    def validate_email(self, value):
        if not value:
            return  # email é opcional

        email_regex = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        if not re.match(email_regex, value):
            raise ValidationError("Email inválido.")

    @validates("telefone")
    def validate_telefone(self, value):
        if not value:
            return  # telefone é opcional

        """
        Aceita:
        - (11) 99999-9999
        - 11999999999
        - 11 99999 9999
        """

        somente_numeros = re.sub(r"\D", "", value)

        if len(somente_numeros) not in (10, 11):
            raise ValidationError(
                "Telefone deve ter 10 ou 11 dígitos (ex: (11) 99999-9999)."
            )

class ClienteItem(MethodResource, Resource):

    @marshal_with(ClienteResponseSchema)
    def get(self, cliente_id):
        try:
            cliente = ClienteService.obter_cliente_por_id(cliente_id)
            return cliente
        except ValidationError as ve:
            abort(404, message=str(ve))
        except OperationalError:
            abort(500, message="Erro ao conectar ao banco de dados.")

    @use_kwargs(ClienteRequestSchema)
    @marshal_with(ClienteResponseSchema)
    def put(self, cliente_id, **kwargs):
        try:
            cliente = ClienteService.atualizar_cliente(cliente_id, **kwargs)
            return cliente
        except ValidationError as ve:
            abort(400, message=str(ve))
        except OperationalError:
            abort(500, message="Erro ao conectar ao banco de dados.")

    def delete(self, cliente_id):
        try:
            ClienteService.deletar_cliente(cliente_id)
            return "", 204   # 204 NÃO DEVE TER BODY
        except ValidationError as ve:
            abort(404, message=str(ve))
        except OperationalError:
            abort(500, message="Erro ao conectar ao banco de dados.")

class ClienteList(MethodResource, Resource):

    @marshal_with(ClienteResponseSchema(many=True))
    def get(self):
        try:
            return ClienteService.listar_clientes()
        except OperationalError:
            abort(500, message="Erro ao conectar ao banco de dados.")

    @use_kwargs(ClienteRequestSchema)
    @marshal_with(ClienteResponseSchema)
    def post(self, **kwargs):
        try:
            cliente = ClienteService.adicionar_cliente(**kwargs)
            return cliente, 201
        except ValidationError as ve:
            abort(400, message=str(ve))
        except IntegrityError:
            abort(400, message="Cliente com este CPF já existe.")
        except OperationalError:
            abort(500, message="Erro ao conectar ao banco de dados.")
