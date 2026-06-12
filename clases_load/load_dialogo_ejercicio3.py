from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.basicos.ejercicio3 import DistribucionNormal

class Dialogoejercicio3(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/ejercicio3.ui", self)

        # Conectar el botón con una función
        self.btn_calcular.clicked.connect(self.calcularDistribucion)
    
    def calcularDistribucion(self):
        x = float(self.txt_x.text())
        mu = float(self.txt_1.text())
        sigma = float(self.txt_2.text())

        distribucion = DistribucionNormal(x, mu, sigma)
        distribucion.calcular_fx()
        self.lbl_resultado.setText(f'fx = {distribucion.fx}')