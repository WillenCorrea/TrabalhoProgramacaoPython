import re
from flask_restful import Resource, abort
from flask_apispec import marshal_with, use_kwargs
from flask_apispec.views import MethodResource
from marshmallow import Schema, fields, ValidationError, validates
from sqlalchemy.exc import OperationalError, IntegrityError
from sqlalchemy.orm.exc import UnmappedInstanceError
import src.services.FuncionarioService as FuncionarioService

class FuncionarioResponseSchema(Schema):
    id = fields.Int()
    nome = fields.Str()
    cpf = fields.Str()
    email = fields.Str()
    cargo = fields.Str()
    salario = fields.Float()

class FuncionarioCreateSchema(Schema):
    nome = fields.Str(required=True)
    cpf = fields.Str(required=True)
    email = fields.Str()
    cargo = fields.Str(required=True)
    salario = fields.Float(required=True)

    @validates("nome")
    def validate_nome(self, value):
        if not value.strip():
            raise ValidationError("Nome do funcionário não pode ser vazio.")

    @validates("cpf")
    def validate_cpf(self, value):
        if not re.match(r"^\d{11}$", value):
            raise ValidationError("CPF deve conter 11 dígitos numéricos.")

    @validates("email")
    def validate_email(self, value):
        email_regex = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        if value and not re.match(email_regex, value):
            raise ValidationError("Email inválido.")

    @validates("cargo")
    def validate_cargo(self, value):
        if not value.strip():
            raise ValidationError("Cargo do funcionário não pode ser vazio.")

    @validates("salario")
    def validate_salario(self, value):
        if value is None or value < 0:
            raise ValidationError("Salário deve ser um número não negativo.")

class FuncionarioUpdateSchema(Schema):
    nome = fields.Str()
    cpf = fields.Str()
    email = fields.Str()
    cargo = fields.Str()
    salario = fields.Float()

    @validates("cpf")
    def validate_cpf(self, value):
        if value and not re.match(r"^\d{11}$", value):
            raise ValidationError("CPF deve conter 11 dígitos numéricos.")

    @validates("email")
    def validate_email(self, value):
        email_regex = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        if value and not re.match(email_regex, value):
            raise ValidationError("Email inválido.")

    @validates("salario")
    def validate_salario(self, value):
        if value is not None and value < 0:
            raise ValidationError("Salário deve ser um número não negativo.")

class FuncionarioItem(MethodResource, Resource):

    @marshal_with(FuncionarioResponseSchema)
    def get(self, funcionario_id):
        try:
            return FuncionarioService.obter_funcionario_por_id(funcionario_id)
        except ValidationError as ve:
            abort(404, message=str(ve))
        except OperationalError:
            abort(500, message="Erro ao conectar ao banco de dados.")

    @use_kwargs(FuncionarioUpdateSchema)
    @marshal_with(FuncionarioResponseSchema)
    def put(self, funcionario_id, **kwargs):
        try:
            funcionario = FuncionarioService.atualizar_funcionario(funcionario_id, **kwargs)
            return funcionario
        except ValidationError as ve:
            abort(400, message=str(ve))
        except IntegrityError:
            abort(400, message="Já existe um funcionário com este CPF.")
        except OperationalError:
            abort(500, message="Erro ao conectar ao banco de dados.")

    def delete(self, funcionario_id):
        try:
            FuncionarioService.deletar_funcionario(funcionario_id)
            return {}, 204
        except ValidationError as ve:
            abort(404, message=str(ve))
        except UnmappedInstanceError:
            abort(400, message="Funcionário já foi removido.")
        except OperationalError:
            abort(500, message="Erro ao conectar ao banco de dados.")

class FuncionarioList(MethodResource, Resource):

    @marshal_with(FuncionarioResponseSchema(many=True))
    def get(self):
        try:
            return FuncionarioService.listar_funcionarios()
        except OperationalError:
            abort(500, message="Erro ao conectar ao banco de dados.")

    @use_kwargs(FuncionarioCreateSchema)
    @marshal_with(FuncionarioResponseSchema)
    def post(self, **kwargs):
        try:
            funcionario = FuncionarioService.adicionar_funcionario(**kwargs)
            return funcionario, 201
        except ValidationError as ve:
            abort(400, message=str(ve))
        except IntegrityError:
            abort(400, message="Já existe um funcionário com este CPF.")
        except OperationalError:
            abort(500, message="Erro ao conectar ao banco de dados.")
