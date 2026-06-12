from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.ciclos.ejercicio15 import DeletreadorInverso

class Dialogoejercicio15(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/ejercicio15.ui", self)

        self.btn_calcular.clicked.connect(self.deletrearAlReves)

    def deletrearAlReves(self):
        palabra_usuario = self.txt_palabra.text()

        deletreador = DeletreadorInverso(palabra_usuario)
        
        resultado_texto = ""
        for i in range(len(deletreador.palabra) - 1, -1, -1):
            resultado_texto += deletreador.palabra[i] + "\n"

        self.lbl_resultado.setText(f"Las letras de la palabra al revés son:\n{resultado_texto}")


