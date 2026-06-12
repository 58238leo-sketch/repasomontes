from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.ciclos.ejercicio19 import Saludo

class Dialogoejercicio19(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/ejercicio19.ui", self)

        self.btn_calcular.clicked.connect(self.saludar)

    def saludar(self):
        nombre_usuario = self.txt_nombre.text()
        saludo = Saludo(nombre_usuario) 
        mensaje_saludo = saludo.generar_saludo()        
        self.lbl_resultado.setText(mensaje_saludo)