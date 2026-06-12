from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.ciclos.ejercicio16 import ContadorLetras

class Dialogoejercicio16(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/ejercicio16.ui", self)

        self.btn_calcular.clicked.connect(self.contarLetras)

    def contarLetras(self):
        palabra_usuario = self.txt_palabra.text()
        letra_buscar = self.txt_letra.text()

        contador = ContadorLetras(palabra_usuario, letra_buscar)        
        cantidad = contador.contar_frecuencia()
        self.lbl_resultado.setText(f"La letra '{letra_buscar}' aparece {cantidad} veces en la frase.")