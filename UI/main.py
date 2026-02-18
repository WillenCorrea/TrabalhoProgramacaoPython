import sys
from PySide6 import QtWidgets
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from PySide6.QtGui import QPixmap
from PySide6.QtGui import QIcon

from widget_clientes import TelaClientes
from widget_funcionarios import TelaFuncionarios
from widget_estoque import TelaEstoque
from widget_vendas import TelaVendas
from widget_relatorios import TelaRelatorios


class MainMenu(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.load_ui()
        self.setWindowTitle("Sistema de Concessionária")
        self.setWindowIcon(QIcon("UI/Imagens/Icon.webp"))

        # Botões
        self.btn_clientes = self.findChild(QtWidgets.QPushButton, "btn_clientes")
        self.btn_clientes.clicked.connect(self.abrirClientes)

        self.btn_funcionarios = self.findChild(QtWidgets.QPushButton, "btn_funcionarios")
        self.btn_funcionarios.clicked.connect(self.abrirFuncionarios)

        self.btn_estoque = self.findChild(QtWidgets.QPushButton, "btn_estoque")
        self.btn_estoque.clicked.connect(self.abrirEstoque)

        self.btn_vendas = self.findChild(QtWidgets.QPushButton, "btn_vendas")
        self.btn_vendas.clicked.connect(self.abrirVendas)

        self.btn_relatorios = self.findChild(QtWidgets.QPushButton, "btn_relatorios")
        self.btn_relatorios.clicked.connect(self.abrirRelatorios)

        self.img_principal = self.findChild(QtWidgets.QLabel, "img_principal")
        self.img_principal.setPixmap(QPixmap("UI/Imagens/Logo.png"))
        self.img_principal.setScaledContents(True)

    def load_ui(self):
        loader = QUiLoader()
        file = QFile("UI/ui/MainMenu.ui")
        file.open(QFile.ReadOnly)
        loader.load(file, self)
        file.close()

    def abrirClientes(self):
        self.t = TelaClientes()
        self.t.show()

    def abrirFuncionarios(self):
        self.t = TelaFuncionarios()
        self.t.show()

    def abrirEstoque(self):
        self.t = TelaEstoque()
        self.t.show()

    def abrirVendas(self):
        self.t = TelaVendas()
        self.t.show()

    def abrirRelatorios(self):
        self.t = TelaRelatorios()
        self.t.show()

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    w = MainMenu()
    w.show()
    sys.exit(app.exec())
