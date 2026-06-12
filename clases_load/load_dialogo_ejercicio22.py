from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.ciclos.ejercicio22 import CuentaAhorros

class Dialogoejercicio22(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/ejercicio22.ui", self)

        # Conectar el botón con la función de calcular
        self.btn_calcular.clicked.connect(self.calcularAhorros)

    def calcularAhorros(self):
        balance_deposito = float(self.txt_cantidad.text())
        cuenta = CuentaAhorros(balance_deposito)
        resultado_texto = cuenta.generar_reporte_ahorros()
        self.lbl_resultado.setText(resultado_texto)


