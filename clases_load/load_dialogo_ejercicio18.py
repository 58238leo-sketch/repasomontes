from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.condicionales.ejercicio18 import AsignadorGrupo

class Dialogoejercicio18(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/ejercicio18.ui", self)

        # Conectar el botón con una función
        self.btn_calcular.clicked.connect(self.asignarGrupo)
    
    def asignarGrupo(self):
        nombre = self.txt_nombre.text()
        sexo = self.txt_sexo.text()

        asignador = AsignadorGrupo(nombre, sexo)
        asignador.determinar_grupo()
        self.lbl_resultado.setText(f"Hola {nombre}, tu grupo correspondiente es el: {asignador.grupo}")


