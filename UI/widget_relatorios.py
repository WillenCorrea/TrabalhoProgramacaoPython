import requests
import matplotlib.pyplot as plt
from collections import defaultdict
from PySide6 import QtWidgets
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from PySide6.QtGui import QIcon

class TelaRelatorios(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.load_ui()
        self.setWindowTitle("Relatórios de Vendas")
        self.setWindowIcon(QIcon("UI/Imagens/Icon.webp"))

        self.btn_gerar = self.findChild(QtWidgets.QPushButton, "btn_gerar")
        self.btn_gerar.clicked.connect(self.gerarGrafico)

    def load_ui(self):
        loader = QUiLoader()
        file = QFile("UI/ui/TelaRelatorios.ui")
        file.open(QFile.ReadOnly)
        loader.load(file, self)
        file.close()

    def gerarGrafico(self):
        vendas = requests.get("http://localhost:8080/concessionaria/vendas").json()

        soma_por_mes = defaultdict(float)

        for v in vendas:
            mes = v["data"][:7]   # YYYY-MM
            soma_por_mes[mes] += v["valor_total"]

        meses = sorted(soma_por_mes.keys())
        valores = [soma_por_mes[m] for m in meses]

        plt.bar(meses, valores)
        plt.xticks(rotation=45)
        plt.title("Total de Vendas por Mês")
        plt.xlabel("Mês")
        plt.ylabel("Faturamento (R$)")
        plt.tight_layout()
        plt.show()
