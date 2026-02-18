import requests
from PySide6 import QtWidgets
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from PySide6.QtGui import QIcon


class TelaEstoque(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.load_ui()
        self.setWindowTitle("Gerenciar Estoque")
        self.setWindowIcon(QIcon("UI/Imagens/Icon.webp"))

        self.list = self.findChild(QtWidgets.QListWidget, "lista_estoque")
        self.btn_add = self.findChild(QtWidgets.QPushButton, "btn_add_carro")
        self.btn_delete = self.findChild(QtWidgets.QPushButton, "btn_delete_carro")

        self.input_marca = self.findChild(QtWidgets.QLineEdit, "input_marca")
        self.input_modelo = self.findChild(QtWidgets.QLineEdit, "input_modelo")
        self.input_ano = self.findChild(QtWidgets.QLineEdit, "input_ano")
        self.input_preco = self.findChild(QtWidgets.QLineEdit, "input_preco")
        self.input_qtd = self.findChild(QtWidgets.QLineEdit, "input_qtd")

        self.btn_add.clicked.connect(self.adicionarCarro)
        self.btn_delete.clicked.connect(self.deletarCarro)
        self.list.itemSelectionChanged.connect(self.carregarDados)

        self.atualizarLista()

    def load_ui(self):
        loader = QUiLoader()
        file = QFile("UI/ui/TelaEstoque.ui")
        file.open(QFile.ReadOnly)
        loader.load(file, self)
        file.close()

    def atualizarLista(self):
        self.list.clear()

        try:
            carros = requests.get("http://localhost:8080/concessionaria/carros").json()
            estoques = requests.get("http://localhost:8080/concessionaria/estoques").json()
        except:
            QtWidgets.QMessageBox.critical(self, "Erro", "Não foi possível carregar dados do backend.")
            return

        estoque_map = {e["carro_id"]: e["quantidade"] for e in estoques}

        for i, c in enumerate(carros, start=1):
            qtd = estoque_map.get(c["id"], 0)
            texto = f"{i} - {c['marca']} {c['modelo']} ({qtd} unidades)"

            item = QtWidgets.QListWidgetItem(texto)
            item.setData(32, c["id"])
            self.list.addItem(item)

    def carregarDados(self):
        item = self.list.currentItem()
        if not item:
            return

        carro_id = item.data(32)

        res_carro = requests.get(f"http://localhost:8080/concessionaria/carros/{carro_id}")

        if res_carro.status_code != 200:
            QtWidgets.QMessageBox.warning(self, "Erro", "Falha ao carregar o carro.")
            return

        car = res_carro.json()

        self.input_marca.setText(car["marca"])
        self.input_modelo.setText(car["modelo"])
        self.input_ano.setText(str(car["ano"]))
        self.input_preco.setText(str(car["preco"]))

        res_estoque = requests.get("http://localhost:8080/concessionaria/estoques").json()
        qtd_map = {e["carro_id"]: e["quantidade"] for e in res_estoque}

        quantidade = qtd_map.get(int(carro_id), 0)
        self.input_qtd.setText(str(quantidade))

    def adicionarCarro(self):
        try:
            ano = int(self.input_ano.text())
            preco = float(self.input_preco.text())
            qtd = int(self.input_qtd.text())
        except:
            QtWidgets.QMessageBox.warning(self, "Aviso", "Ano, preço e quantidade devem ser números.")
            return

        if not self.input_marca.text() or not self.input_modelo.text():
            QtWidgets.QMessageBox.warning(self, "Aviso", "Preencha todos os campos.")
            return

        carro = {
            "marca": self.input_marca.text(),
            "modelo": self.input_modelo.text(),
            "ano": ano,
            "preco": preco
        }

        res = requests.post("http://localhost:8080/concessionaria/carros", json=carro)

        if res.status_code not in (200, 201):
            mensagem = self.extrair_mensagem_erro(res)
            QtWidgets.QMessageBox.critical(self, "Erro ao cadastrar", mensagem)
            return

        try:
            response = res.json()
        except:
            QtWidgets.QMessageBox.critical(self, "Erro", "O backend não retornou ID do carro.")
            return

        estoque = {
            "carro_id": response["id"],
            "quantidade": qtd
        }

        res2 = requests.post("http://localhost:8080/concessionaria/estoques", json=estoque)

        if res2.status_code not in (200, 201, 204):
            mensagem = self.extrair_mensagem_erro(res2)
            QtWidgets.QMessageBox.critical(self, "Erro ao criar estoque", mensagem)
            return

        QtWidgets.QMessageBox.information(self, "Sucesso", "Carro e estoque cadastrados!")

        self.atualizarLista()

    def deletarCarro(self):
        item = self.list.currentItem()
        if not item:
            QtWidgets.QMessageBox.warning(self, "Aviso", "Selecione um carro para deletar.")
            return

        carro_id = item.data(32)

        confirm = QtWidgets.QMessageBox.question(
            self,
            "Confirmar",
            f"Excluir carro {carro_id}?",
            QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No
        )
        if confirm == QtWidgets.QMessageBox.No:
            return

        res = requests.delete(f"http://localhost:8080/concessionaria/carros/{carro_id}")

        if res.status_code in (200, 204):
            QtWidgets.QMessageBox.information(self, "Sucesso", "Carro deletado!")
            self.atualizarLista()
        else:
            mensagem = self.extrair_mensagem_erro(res)
            QtWidgets.QMessageBox.critical(self, "Erro ao deletar", mensagem)

    def extrair_mensagem_erro(self, res):
        try:
            data = res.json()
            if isinstance(data, dict):
                for key in ("error", "message", "detail", "descricao"):
                    if key in data:
                        return data[key]
            return str(data)
        except:
            import re
            texto = re.sub(r"<[^>]*>", "", res.text).strip()
            return texto or "Erro desconhecido."
