from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.basicos.ejercicio1 import Recta


class Dialogoejercicio1(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/ejercicio1.ui", self)

        # Conectar el botón con una función
        self.btn_calcular.clicked.connect(self.calcularRecta)
    
    def calcularRecta(self):
        x1 = int(self.txt_x1.text())
        y1 = int(self.txt_y1.text())
        x2 = int(self.txt_x2.text())
        y2 = int(self.txt_y2.text())

        recta = Recta(x1, y1, x2, y2)
        recta.calcular_pendiente()
        self.lbl_resultado.setText(f'La pendiente es: {recta.pendiente}')

    