from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.basicos.ejercicio2 import Distancia

class Dialogoejercicio2(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/ejercicio2.ui", self)

        # Conectar el botón con una función
        self.btn_calcular.clicked.connect(self.calcularDistancia)
    
    def calcularDistancia(self):
        x1 = int(self.txt_x1.text())
        y1 = int(self.txt_y1.text())
        x2 = int(self.txt_x2.text())
        y2 = int(self.txt_y2.text())

        distancia = Distancia(x1, y1, x2, y2)
        distancia.calcular_distancia()
        self.lbl_resultado.setText(f'La distancia es: {distancia.distancia}')
        


