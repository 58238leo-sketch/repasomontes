from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.ciclos.ejercicio8 import TablasCompletas

class Dialogoejercicio8(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/ejercicio8.ui", self)

        
        self.btn_calcular.clicked.connect(self.mostrarTablas)
    
    def mostrarTablas(self):
        proceso = TablasCompletas()
        
        resultado_completo = proceso.generar_todas_las_tablas()
        
        self.lbl_resultado.setText(resultado_completo)