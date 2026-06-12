from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.condicionales.ejercicio20 import CalculadoraIMC

class Dialogoejercicio20(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/ejercicio20.ui", self)

        # Conectar el botón con una función
        self.btn_calcular.clicked.connect(self.calcularIMC)
    
    def calcularIMC(self):
        peso = float(self.txt_peso.text())
        altura = float(self.txt_estatura.text())

        calculadora = CalculadoraIMC(peso, altura)
        calculadora.calcular_imc()
        self.lbl_resultado.setText(f"Tu índice de masa corporal es {calculadora.imc:.2f}\nNivel de peso: {calculadora.nivel}")