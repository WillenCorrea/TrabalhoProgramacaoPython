from flask_restful import Resource
from src.entities.Venda import Venda
from src.entities.Base import db
from sqlalchemy import extract, func

class RelatorioVendasPorMes(Resource):
    def get(self):
        resultados = (
            db.session.query(
                extract('year', Venda.data).label('ano'),
                extract('month', Venda.data).label('mes'),
                func.count(Venda.id).label('total_vendas')
            )
            .group_by('ano', 'mes')
            .order_by('ano', 'mes')
            .all()
        )

        resposta = [
            {
                "mes": f"{int(r.ano)}-{int(r.mes):02d}",
                "total_vendas": r.total_vendas
            }
            for r in resultados
        ]

        return resposta, 200
