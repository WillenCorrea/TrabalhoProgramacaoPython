from src.controllers.CarroController import CarroItem, CarroList
from src.controllers.FuncionarioController import FuncionarioItem, FuncionarioList
from src.controllers.EstoqueController import EstoqueItem, EstoqueList
from src.controllers.VendaController import VendaItem, VendaList
from src.controllers.ClienteController import ClienteItem, ClienteList
from src.controllers.RelatorioController import RelatorioVendasPorMes
from src.controllers.VendaControllerExtendido import DadosIniciaisVendas

def initialize_endpoints(api):
    api.add_resource(CarroList, '/carros')
    api.add_resource(CarroItem, '/carros/<int:carro_id>')
    
    api.add_resource(FuncionarioList, '/funcionarios')
    api.add_resource(FuncionarioItem, '/funcionarios/<int:funcionario_id>')
    
    api.add_resource(EstoqueList, '/estoques')
    api.add_resource(EstoqueItem, '/estoques/<int:estoque_id>')
    
    api.add_resource(VendaList, '/vendas')
    api.add_resource(VendaItem, '/vendas/<int:venda_id>')
    
    api.add_resource(ClienteList, '/clientes')
    api.add_resource(ClienteItem, '/clientes/<int:cliente_id>')

    api.add_resource(RelatorioVendasPorMes, '/relatorios/vendas-mensal')

    api.add_resource(DadosIniciaisVendas, '/vendas/dados-vendas')

