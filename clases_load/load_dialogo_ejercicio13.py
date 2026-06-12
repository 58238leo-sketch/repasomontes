from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.ciclos.ejercicio13 import Inversion

class Dialogoejercicio13(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/ejercicio13.ui", self)

        self.btn_calcular.clicked.connect(self.calcularInversion)

    def calcularInversion(self):
        capital_inicial = float(self.txt_invertir.text())
        tasa_interes = float(self.txt_anual.text())
        años = int(self.txt_anios.text())

        inversion = Inversion(capital_inicial, tasa_interes, años)
        
        resultado_texto = inversion.generar_reporte_inversion()

        self.lbl_resultado.setText(resultado_texto)