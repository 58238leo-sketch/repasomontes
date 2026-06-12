from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.condicionales.ejercicio14 import EvaluadorPrimo


class Dialogoejercicio14(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/ejercicio14.ui", self)

        # Conectar el botón con una función
        self.btn_calcular.clicked.connect(self.verificarPrimo)
    
    def verificarPrimo(self):
        numero = int(self.txt_n.text())
        evaluador = EvaluadorPrimo(numero)
        evaluador.verificar_primo()
        if evaluador.es_primo:
            self.lbl_resultado.setText(f"El número {numero} es PRIMO")
        else:
            self.lbl_resultado.setText(f"El número {numero} NO es PRIMO")