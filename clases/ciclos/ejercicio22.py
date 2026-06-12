class CuentaAhorros:
    def __init__(self, balance_inicial):
        self.balance_inicial = balance_inicial
        self.INTERES = 0.04

    def generar_reporte_ahorros(self):
        # 1. Calcular el progreso compuesto año por año
        año_1 = self.balance_inicial * (1 + self.INTERES)
        año_2 = año_1 * (1 + self.INTERES)
        año_3 = año_2 * (1 + self.INTERES)

        # 2. Construir el reporte de texto
        reporte = "--- Balance de tu cuenta de ahorros ---\n"
        reporte += f"Cantidad de ahorros tras el primer año:  ${año_1:.2f}\n"
        reporte += f"Cantidad de ahorros tras el segundo año: ${año_2:.2f}\n"
        reporte += f"Cantidad de ahorros tras el tercer año:  ${año_3:.2f}"
        
        return reporte