from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.ciclos.ejercicio10 import ContadorAnos

class Dialogoejercicio10(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/ejercicio10.ui", self)

        self.btn_calcular.clicked.connect(self.contarAnos)

    def contarAnos(self):
        años = int(self.txt_edad.text())
        
        contador = ContadorAnos(años)
        
        resultado = contador.contar_años()
        
        self.lbl_resultado.setText(resultado)