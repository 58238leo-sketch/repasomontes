from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.ciclos.ejercicio23 import VentaPanAñejo

class Dialogoejercicio23(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/ejercicio23.ui", self)

        # Conectar el botón para realizar el cálculo del desglose
        self.btn_calcular.clicked.connect(self.calcularVentaPan)

    def calcularVentaPan(self):
        # 1. Obtener el número de barras de pan ingresadas por el usuario
        cantidad_barras = int(self.txt_barras.text())

        # 2. Instanciar la clase pasándole la cantidad
        venta = VentaPanAñejo(cantidad_barras)
        
        # 3. Llamar al método adaptado que calcula todo y devuelve el desglose
        resultado_texto = sale_desglose = venta.generar_desglose_venta()

        # 4. Imprimir el desglose en el componente de tu interfaz
        self.lbl_resultado.setText(resultado_texto)