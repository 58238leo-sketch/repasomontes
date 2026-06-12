class Inversion:
    def __init__(self, cantidad, interes_anual, anios):
        self.cantidad = cantidad
        self.interes_anual = interes_anual
        self.anios = anios

    def generar_reporte_inversion(self):
        interes_decimal = self.interes_anual / 100
        texto_progreso = "--- Progreso de la inversión año por año ---\n"
        
        # Ciclo que calcula el capital obtenido en cada año
        for año in range(1, self.anios + 1):
            capital_obtenido = self.cantidad * (1 + interes_decimal) ** año
            texto_progreso += f"Año {año}: ${capital_obtenido:.2f}\n"
            
        return texto_progreso