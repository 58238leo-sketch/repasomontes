from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.condicionales.ejercicio24 import Taquilla


class Dialogoejercicio24(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/ejercicio24.ui", self)

        # Conectar el botón con una función
        self.btn_calcular.clicked.connect(self.calcularPrecio)
    
    def calcularPrecio(self):
        edad = int(self.txt_edad.text())

        taquilla = Taquilla(edad)
        taquilla.calcular_precio()
        if taquilla.precio == 0:
            self.lbl_resultado.setText(f"El cliente tiene {edad} años.\n¡La entrada es completamente gratis!")
        else:
            self.lbl_resultado.setText(f"El cliente tiene {edad} años.\nEl precio de la entrada es de: {taquilla.precio}€")