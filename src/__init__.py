from flask import Flask
from flask_restful import Api
from src.routes.endpoints import initialize_endpoints
from src.entities.Base import db


def create_app() -> Flask:
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://admin@localhost:5432/concessionaria'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)

    api = Api(app, prefix="/concessionaria")
    initialize_endpoints(api)

    return app
