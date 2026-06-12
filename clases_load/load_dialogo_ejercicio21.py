from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.ciclos.ejercicio21 import DivisionEntera

class Dialogoejercicio21(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/ejercicio21.ui", self)

        self.btn_calcular.clicked.connect(self.calcularDivisionEntera)

    def calcularDivisionEntera(self):
        dividendo = int(self.txt_dividendo.text())
        divisor = int(self.txt_divisor.text())

        division_entera = DivisionEntera(dividendo, divisor)
        
        resultado_texto = division_entera.generar_reporte_division()

        self.lbl_resultado.setText(resultado_texto)