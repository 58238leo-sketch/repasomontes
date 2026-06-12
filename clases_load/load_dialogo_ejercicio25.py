from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.ciclos.ejercicio25 import InversorFrase

class Dialogoejercicio25(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/ejercicio25.ui", self)

        self.btn_calcular.clicked.connect(self.invertirTexto)

    def invertirTexto(self):
        frase_usuario = self.txt_frase.text()
        inversor = InversorFrase(frase_usuario)       
        resultado_texto = inversor.obtener_frase_invertida()
        self.lbl_resultado.setText(resultado_texto)