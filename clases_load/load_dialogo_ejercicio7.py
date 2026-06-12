from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.ciclos.ejercicio7 import TablaMultiplicar


class Dialogoejercicio7(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/ejercicio7.ui", self)

        # Conectar el botón con una función
        self.btn_calcular.clicked.connect(self.calcularTabla)
    
    def calcularTabla(self):
        # 1. Obtener el número que el usuario escribió en la ventanita
        numero = int(self.txt_numero.text())
        
        # 2. Instanciar tu clase lógica pasándole ese número
        tabla = TablaMultiplicar(numero)
        
        # 3. Pedirle a la clase las líneas calculadas
        lineas_tabla = tabla.obtener_resultados_lista()
        
        # 4. Unir todas las líneas con un salto de línea (\n) para mostrarlas en el label
        resultado = "\n".join(lineas_tabla)
        
        # 5. Mostrarlo en la interfaz
        self.lbl_resultado.setText(resultado)