import requests
from PySide6 import QtWidgets
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from PySide6.QtGui import QIcon
from datetime import datetime

class TelaVendas(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.load_ui()
        self.setWindowTitle("Gerenciar Vendas")
        self.setWindowIcon(QIcon("UI/Imagens/Icon.webp"))

        self.list = self.findChild(QtWidgets.QListWidget, "lista_vendas")
        self.btn_add = self.findChild(QtWidgets.QPushButton, "btn_add")
        self.btn_cancel = self.findChild(QtWidgets.QPushButton, "btn_cancel")

        self.combo_cliente = self.findChild(QtWidgets.QComboBox, "combo_cliente")
        self.combo_funcionario = self.findChild(QtWidgets.QComboBox, "combo_funcionario")
        self.combo_carro = self.findChild(QtWidgets.QComboBox, "combo_carro")

        self.input_data = self.findChild(QtWidgets.QLineEdit, "input_data")
        self.input_valor = self.findChild(QtWidgets.QLineEdit, "input_valor")

        self.btn_add.clicked.connect(self.adicionarVenda)
        self.btn_cancel.clicked.connect(self.cancelarVenda)
        self.combo_carro.currentIndexChanged.connect(self.atualizarValorCarro)
        self.list.itemSelectionChanged.connect(self.carregarDados)

        self.carregarCombos()

    def load_ui(self):
        loader = QUiLoader()
        file = QFile("UI/ui/TelaVendas.ui")
        file.open(QFile.ReadOnly)
        loader.load(file, self)
        file.close()

    def refresh(self):
        self.carregarCombos()
        self.atualizarLista()

    def atualizarListaComDados(self, vendas):
        self.list.clear()

        for i, v in enumerate(vendas, start=1):
            cliente = v.get("cliente_nome", v.get("cliente_id"))
            carro = v.get("carro_nome", v.get("carro_id"))

            texto = f"{i} - {cliente} comprou {carro}"
            item = QtWidgets.QListWidgetItem(texto)
            item.setData(32, v["id"])
            self.list.addItem(item)

    def carregarCombos(self):
        try:
            dados = requests.get(
                "http://localhost:8080/concessionaria/vendas/dados-vendas"
            ).json()
        except:
            QtWidgets.QMessageBox.critical(self, "Erro", "Falha ao carregar dados iniciais.")
            return

        clientes = dados["clientes"]
        funcionarios = dados["funcionarios"]
        carros = dados["carros"]
        estoques = dados["estoques"]

        estoque_map = {e["carro_id"]: e["quantidade"] for e in estoques}

        self.combo_cliente.clear()
        for c in clientes:
            self.combo_cliente.addItem(c["nome"], {"id": c["id"]})

        self.combo_funcionario.clear()
        for f in funcionarios:
            self.combo_funcionario.addItem(f["nome"], {"id": f["id"]})

        self.combo_carro.clear()
        for car in carros:
            texto = f"{car['marca']} {car['modelo']}"
            data = {
                "id": car["id"],
                "preco": car["preco"],
                "qtd": estoque_map.get(car["id"], 0)
            }
            self.combo_carro.addItem(texto, data)

        self.atualizarValorCarro()
        self.atualizarListaComDados(dados["vendas"])

    def carregarDados(self):
        item = self.list.currentItem()
        if not item:
            return

        venda_id = item.data(32)
        res = requests.get(f"http://localhost:8080/concessionaria/vendas/{venda_id}")

        if res.status_code != 200:
            QtWidgets.QMessageBox.warning(self, "Erro", "Falha ao carregar a venda.")
            return

        venda = res.json()

        for i in range(self.combo_cliente.count()):
            if self.combo_cliente.itemData(i)["id"] == venda["cliente_id"]:
                self.combo_cliente.setCurrentIndex(i)
                break

        for i in range(self.combo_funcionario.count()):
            if self.combo_funcionario.itemData(i)["id"] == venda["funcionario_id"]:
                self.combo_funcionario.setCurrentIndex(i)
                break

        for i in range(self.combo_carro.count()):
            if self.combo_carro.itemData(i)["id"] == venda["carro_id"]:
                self.combo_carro.setCurrentIndex(i)
                break

        self.input_data.setText(str(venda["data"]))
        self.input_valor.setText(str(venda["valor_total"]))

    def atualizarValorCarro(self):
        data = self.combo_carro.currentData()
        if not data:
            self.input_valor.setText("")
            self.btn_add.setEnabled(False)
            return

        preco = data.get("preco", 0)
        qtd = data.get("qtd", 0)

        self.input_valor.setText(str(preco))

        if qtd <= 0:
            self.btn_add.setEnabled(False)
            self.btn_add.setToolTip("Sem estoque disponível.")
        else:
            self.btn_add.setEnabled(True)
            self.btn_add.setToolTip("")

    def adicionarVenda(self):
        carro_data = self.combo_carro.currentData()
        data_texto = self.input_data.text().strip()
        data_formatada = self.converter_data(data_texto)

        if not data_formatada:
            QtWidgets.QMessageBox.warning(self, "Data inválida", 
                "Formato inválido. Use YYYY-MM-DD.")
            return

        if not carro_data or carro_data.get("qtd", 0) <= 0:
            QtWidgets.QMessageBox.warning(self, "Sem estoque", "Este carro não possui estoque disponível.")
            return

        payload = {
            "cliente_id": self.combo_cliente.currentData()["id"],
            "funcionario_id": self.combo_funcionario.currentData()["id"],
            "carro_id": carro_data["id"],
            "valor_total": float(self.input_valor.text()),
            "data": data_formatada
        }

        res = requests.post("http://localhost:8080/concessionaria/vendas", json=payload)

        if res.status_code in (200, 201):
            QtWidgets.QMessageBox.information(self, "Sucesso", "Venda registrada!")
            self.refresh()
        else:
            QtWidgets.QMessageBox.critical(self, "Erro", self.extrair_mensagem_erro(res))

    def cancelarVenda(self):
        item = self.list.currentItem()
        if not item:
            QtWidgets.QMessageBox.warning(self, "Aviso", "Selecione uma venda.")
            return

        venda_id = item.data(32)
        if QtWidgets.QMessageBox.question(self, "Confirmar", f"Cancelar venda {venda_id}?") == QtWidgets.QMessageBox.No:
            return

        res = requests.delete(f"http://localhost:8080/concessionaria/vendas/{venda_id}")

        if res.status_code in (200, 204):
            QtWidgets.QMessageBox.information(self, "Sucesso", "Venda cancelada!")
            self.refresh()
        else:
            QtWidgets.QMessageBox.critical(self, "Erro", self.extrair_mensagem_erro(res))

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

    from datetime import datetime

    def converter_data(self, data_texto):
        data_texto = data_texto.strip()

        if data_texto.isdigit() and len(data_texto) == 8:
            try:
                return datetime.strptime(data_texto, "%d%m%Y").strftime("%Y-%m-%d")
            except ValueError:
                return None

        formatos = [
            "%d/%m/%Y",
            "%d-%m-%Y",
            "%Y-%m-%d",
        ]

        for f in formatos:
            try:
                return datetime.strptime(data_texto, f).strftime("%Y-%m-%d")
            except ValueError:
                pass

        return None

