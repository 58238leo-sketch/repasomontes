from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.ciclos.ejercicio9 import RepetidorPalabra

class Dialogoejercicio9(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/ejercicio9.ui", self)

        # Conectar el botón con la función
        self.btn_calcular.clicked.connect(self.repetirPalabra)
    
    def repetirPalabra(self):
        palabra_usuario = self.txt_palabra.text()
        repetidor = RepetidorPalabra(palabra_usuario)
        resultado_final = repetidor.generar_repeticiones()
        self.lbl_resultado.setText(resultado_final)