import requests
from PySide6 import QtWidgets
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from PySide6.QtGui import QIcon


class TelaFuncionarios(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.load_ui()
        self.setWindowTitle("Gerenciar Funcionários")
        self.setWindowIcon(QIcon("UI/Imagens/Icon.webp"))

        self.list = self.findChild(QtWidgets.QListWidget, "lista_funcionarios")
        self.btn_add = self.findChild(QtWidgets.QPushButton, "btn_add")
        self.btn_delete = self.findChild(QtWidgets.QPushButton, "btn_delete")

        self.input_nome = self.findChild(QtWidgets.QLineEdit, "input_nome")
        self.input_cpf = self.findChild(QtWidgets.QLineEdit, "input_cpf")
        self.input_email = self.findChild(QtWidgets.QLineEdit, "input_email")
        self.input_cargo = self.findChild(QtWidgets.QLineEdit, "input_cargo")
        self.input_salario = self.findChild(QtWidgets.QLineEdit, "input_salario")

        self.btn_add.clicked.connect(self.cadastrarFuncionario)
        self.btn_delete.clicked.connect(self.deletarFuncionario)
        self.list.itemSelectionChanged.connect(self.carregarDados)

        self.atualizarLista()

    def load_ui(self):
        loader = QUiLoader()
        file = QFile("UI/ui/TelaFuncionarios.ui")
        file.open(QFile.ReadOnly)
        loader.load(file, self)
        file.close()

    def atualizarLista(self):
        self.list.clear()

        try:
            res = requests.get("http://localhost:8080/concessionaria/funcionarios")
            funcionarios = res.json()
        except:
            QtWidgets.QMessageBox.critical(self, "Erro", "Falha ao carregar funcionários.")
            return

        for i, f in enumerate(funcionarios, start=1):
            texto = f"{i} - {f['nome']}"
            item = QtWidgets.QListWidgetItem(texto)
            item.setData(32, f["id"])
            self.list.addItem(item)

    def carregarDados(self):
        item = self.list.currentItem()
        if not item:
            return

        funcionario_id = item.data(32)

        res = requests.get(f"http://localhost:8080/concessionaria/funcionarios/{funcionario_id}")

        if res.status_code != 200:
            QtWidgets.QMessageBox.warning(self, "Erro", "Não foi possível carregar os dados do funcionário.")
            return

        f = res.json()

        self.input_nome.setText(f["nome"])
        self.input_cpf.setText(f["cpf"])
        self.input_email.setText(f["email"])
        self.input_cargo.setText(f["cargo"])
        self.input_salario.setText(str(f["salario"]))

    def cadastrarFuncionario(self):
        # Validações básicas
        if not self.input_nome.text().strip():
            QtWidgets.QMessageBox.warning(self, "Aviso", "O nome é obrigatório.")
            return

        cpf_formatado = self.formatar_cpf(self.input_cpf.text())
        if not cpf_formatado:
            QtWidgets.QMessageBox.warning(self, "Aviso", "CPF inválido.")
            return

        try:
            salario = float(self.input_salario.text())
        except:
            QtWidgets.QMessageBox.warning(self, "Aviso", "Salário inválido.")
            return

        data = {
            "nome": self.input_nome.text(),
            "cpf": cpf_formatado,
            "email": self.input_email.text(),
            "cargo": self.input_cargo.text(),
            "salario": salario,
        }

        res = requests.post("http://localhost:8080/concessionaria/funcionarios", json=data)

        if res.status_code in (200, 201):
            QtWidgets.QMessageBox.information(self, "Sucesso", "Funcionário cadastrado!")
            self.atualizarLista()
        else:
            mensagem = self.extrair_mensagem_erro(res)
            QtWidgets.QMessageBox.critical(self, "Erro ao cadastrar", mensagem)

    def deletarFuncionario(self):
        item = self.list.currentItem()
        if not item:
            QtWidgets.QMessageBox.warning(self, "Aviso", "Selecione um funcionário.")
            return

        funcionario_id = item.data(32)

        confirm = QtWidgets.QMessageBox.question(
            self,
            "Confirmar",
            f"Tem certeza que deseja excluir o funcionário {funcionario_id}?",
            QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No
        )

        if confirm == QtWidgets.QMessageBox.No:
            return

        res = requests.delete(f"http://localhost:8080/concessionaria/funcionarios/{funcionario_id}")

        if res.status_code in (200, 204):
            QtWidgets.QMessageBox.information(self, "Sucesso", "Funcionário deletado!")
            self.atualizarLista()
        else:
            mensagem = self.extrair_mensagem_erro(res)
            QtWidgets.QMessageBox.critical(self, "Erro ao deletar", mensagem)

    def formatar_cpf(self, cpf):
        numeros = "".join(filter(str.isdigit, cpf))
        if len(numeros) != 11:
            return None
        return f"{numeros[0:3]}.{numeros[3:6]}.{numeros[6:9]}-{numeros[9:11]}"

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
