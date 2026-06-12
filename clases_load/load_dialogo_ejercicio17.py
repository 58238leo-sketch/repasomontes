from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.condicionales.ejercicio17 import Division

class Dialogoejercicio17(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/ejercicio17.ui", self)

        # Conectar el botón con una función
        self.btn_calcular.clicked.connect(self.calcularDivision)
    
    def calcularDivision(self):
        dividendo = float(self.txt_dividendo.text())
        divisor = float(self.txt_divisor.text())

        division = Division(dividendo, divisor)
        division.calcular_division()
        if division.resultado is None:
            self.lbl_resultado.setText("¡Error! No se puede dividir entre cero.")
        else:
            self.lbl_resultado.setText(f"El resultado de dividir {dividendo} entre {divisor} es: {division.resultado}")
