from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.ciclos.ejercicio11 import FiltradorImpares

class Dialogoejercicio11(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/ejercicio11.ui", self)

        self.btn_calcular.clicked.connect(self.filtrarImpares)

    def filtrarImpares(self):
        numero_usuario = int(self.txt_numero.text())

        filtrador = FiltradorImpares(numero_usuario)
        
        resultado_texto = filtrador.calcular_impares()

        self.lbl_resultado.setText(f"Números impares: {resultado_texto}")