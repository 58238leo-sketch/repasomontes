from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.ciclos.ejercicio5 import SerieMatematica

class Dialogoejercicio5(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/ejercicio5.ui", self)

        # Conectar el botón con una función
        self.btn_calcular.clicked.connect(self.calcularSerie)
    
    def calcularSerie(self):
        n = int(self.txt_n.text())
        serie = SerieMatematica(n)
        serie.calcular_serie()
        self.lbl_resultado.setText(f"Resultado de la serie = {round(serie.serie, 9)}")