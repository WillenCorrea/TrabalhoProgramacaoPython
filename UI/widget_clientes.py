import requests
from PySide6 import QtWidgets
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from PySide6.QtGui import QIcon
import os
import re


class TelaClientes(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.load_ui()
        self.setWindowTitle("Gerenciar Clientes")
        self.setWindowIcon(QIcon("UI/Imagens/Icon.webp"))

        self.list = self.findChild(QtWidgets.QListWidget, "lista_clientes")
        self.btn_add = self.findChild(QtWidgets.QPushButton, "btn_add")
        self.btn_delete = self.findChild(QtWidgets.QPushButton, "btn_delete")

        self.input_nome = self.findChild(QtWidgets.QLineEdit, "input_nome")
        self.input_cpf = self.findChild(QtWidgets.QLineEdit, "input_cpf")
        self.input_email = self.findChild(QtWidgets.QLineEdit, "input_email")
        self.input_telefone = self.findChild(QtWidgets.QLineEdit, "input_telefone")

        self.btn_add.clicked.connect(self.cadastrarCliente)
        self.btn_delete.clicked.connect(self.deletarCliente)
        self.list.itemSelectionChanged.connect(self.carregarDados)

        self.atualizarLista()

    def load_ui(self):
        loader = QUiLoader()

        base = os.path.dirname(os.path.abspath(__file__))
        ui_path = os.path.join(base, "ui", "TelaClientes.ui")

        file = QFile(ui_path)
        file.open(QFile.ReadOnly)
        loader.load(file, self)
        file.close()

    def atualizarLista(self):
        try:
            res = requests.get("http://localhost:8080/concessionaria/clientes")
            clientes = res.json()
        except:
            QtWidgets.QMessageBox.critical(self, "Erro", "Falha ao carregar clientes.")
            return

        self.list.clear()

        for i, cli in enumerate(clientes, start=1):

            texto = f"{i} - {cli['nome']}"
            item = QtWidgets.QListWidgetItem(texto)

            item.setData(32, cli["id"])
            self.list.addItem(item)

    def carregarDados(self):
        item = self.list.currentItem()
        if not item:
            return

        cliente_id = item.data(32)

        try:
            res = requests.get(f"http://localhost:8080/concessionaria/clientes/{cliente_id}")
            data = res.json()
        except:
            QtWidgets.QMessageBox.critical(self, "Erro", "Falha ao carregar dados do cliente.")
            return

        self.input_nome.setText(data.get("nome", ""))
        self.input_cpf.setText(data.get("cpf", ""))
        self.input_email.setText(data.get("email") or "")
        self.input_telefone.setText(data.get("telefone") or "")

    def cadastrarCliente(self):

        if not self.input_nome.text().strip():
            QtWidgets.QMessageBox.warning(self, "Inválido", "Nome é obrigatório.")
            return

        cpf_formatado = self.formatar_cpf(self.input_cpf.text())
        telefone_formatado = self.formatar_telefone(self.input_telefone.text())

        if not cpf_formatado:
            QtWidgets.QMessageBox.warning(self, "CPF inválido", "Informe um CPF válido com 11 dígitos.")
            return

        if self.input_telefone.text().strip() and not telefone_formatado:
            QtWidgets.QMessageBox.warning(self, "Telefone inválido", "Telefone deve ter 10 ou 11 dígitos.")
            return

        data = {
            "nome": self.input_nome.text(),
            "cpf": cpf_formatado,
            "email": self.input_email.text(),
            "telefone": telefone_formatado or ""
        }

        try:
            res = requests.post("http://localhost:8080/concessionaria/clientes", json=data)
        except:
            QtWidgets.QMessageBox.critical(self, "Erro", "Não foi possível conectar ao servidor.")
            return

        if res.status_code in (200, 201, 204):
            QtWidgets.QMessageBox.information(self, "Sucesso", "Cliente cadastrado!")
            self.atualizarLista()
        else:
            mensagem = self.extrair_mensagem_erro(res)
            QtWidgets.QMessageBox.critical(self, "Erro ao cadastrar", mensagem)

    def deletarCliente(self):
        item = self.list.currentItem()
        if not item:
            QtWidgets.QMessageBox.warning(self, "Aviso", "Selecione um cliente para deletar.")
            return

        cliente_id = item.data(32)

        try:
            res = requests.delete(f"http://localhost:8080/concessionaria/clientes/{cliente_id}")
        except:
            QtWidgets.QMessageBox.critical(self, "Erro", "Não foi possível conectar ao servidor.")
            return

        if res.status_code in (200, 204):
            QtWidgets.QMessageBox.information(self, "Sucesso", "Cliente deletado!")
            self.atualizarLista()
        else:
            mensagem = self.extrair_mensagem_erro(res)
            QtWidgets.QMessageBox.critical(self, "Erro ao deletar", mensagem)

    def formatar_cpf(self, cpf):
        numeros = "".join(filter(str.isdigit, cpf))
        if len(numeros) != 11:
            return None
        return f"{numeros[0:3]}.{numeros[3:6]}.{numeros[6:9]}-{numeros[9:11]}"

    def formatar_telefone(self, telefone):
        numeros = "".join(filter(str.isdigit, telefone))
        if len(numeros) not in (10, 11):
            return None

        ddd = numeros[:2]

        if len(numeros) == 11:
            return f"({ddd}) {numeros[2:7]}-{numeros[7:]}"
        else:
            return f"({ddd}) {numeros[2:6]}-{numeros[6:]}"

    def extrair_mensagem_erro(self, res):
        try:
            data = res.json()
            if isinstance(data, dict):
                for key in ("error", "message", "detail", "descricao"):
                    if key in data:
                        return data[key]
            return str(data)

        except:
            texto = res.text.strip()
            texto = re.sub(r"<[^>]*>", "", texto).strip()
            return texto or "Erro desconhecido."
