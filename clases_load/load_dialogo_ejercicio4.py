from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.condicionales.ejercicio4 import Circunferencia

class Dialogoejercicio4(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/ejercicio4.ui", self)

        # Conectar el botón con una función
        self.btn_calcular.clicked.connect(self.calcularPosicion)
    
    def calcularPosicion(self):
        xc = float(self.txt_xcentro.text())
        yc = float(self.txt_ycentro.text())
        radio = float(self.txt_radio.text())
        x = float(self.txt_xpunto.text())
        y = float(self.txt_ypunto.text())

        circunferencia = Circunferencia(xc, yc, radio, x, y)
        circunferencia.calcular_posicion()
        if circunferencia.distancia < circunferencia.radio:
            self.lbl_resultado.setText("El punto está DENTRO de la circunferencia")
        elif circunferencia.distancia > circunferencia.radio:
            self.lbl_resultado.setText("El punto está FUERA de la circunferencia")
        else:
            self.lbl_resultado.setText("El punto está SOBRE la circunferencia")