class VentaPanAñejo:
    def __init__(self, barras_no_dia):
        self.PRECIO_HABITUAL = 3.49
        self.DESCUENTO_PORCENTAJE = 0.60
        self.barras_no_dia = barras_no_dia

    def generar_desglose_venta(self):
        # 1. Realizar las operaciones matemáticas
        precio_con_descuento = self.PRECIO_HABITUAL * (1 - self.DESCUENTO_PORCENTAJE)
        coste_final_total = self.barras_no_dia * precio_con_descuento

        # 2. Construir el reporte para la interfaz
        desglose = "--- Desglose de la venta ---\n"
        desglose += f"Barras vendidas (no del día): {self.barras_no_dia}\n"
        desglose += f"Precio habitual de una barra: {self.PRECIO_HABITUAL}€\n"
        desglose += f"Descuento por no ser fresca (60%): {self.DESCUENTO_PORCENTAJE * 100:.0f}%\n"
        desglose += f"Precio especial por barra: {precio_con_descuento:.2f}€\n"
        desglose += "--------------------------------------------\n"
        desglose += f"Coste final total a pagar: {coste_final_total:.2f}€"
        
        return desglose