class VentaPanAñejo:
    def __init__(self, barras_no_dia):
        self.PRECIO_HABITUAL = 3.49
        self.DESCUENTO_PORCENTAJE = 0.60
        self.barras_no_dia = barras_no_dia
        self.precio_con_descuento = 0.0
        self.coste_final_total = 0.0

    def leer_datos(self):
        self.barras_no_dia = int(input("Introduce el número de barras vendidas que no son del día: "))

    def calcular_costes(self):
        # Realiza las operaciones matemáticas del descuento y el total
        self.precio_con_descuento = self.PRECIO_HABITUAL * (1 - self.DESCUENTO_PORCENTAJE)
        self.coste_final_total = self.barras_no_dia * self.precio_con_descuento

    def imprimir_desglose(self):
        print("\n--- Desglose de la venta ---")
        print(f"Precio habitual de una barra de pan: {self.PRECIO_HABITUAL}€")
        print(f"Descuento por no ser fresca (60%):    {self.DESCUENTO_PORCENTAJE * 100:.0f}%")
        print(f"Precio especial por barra:            {self.precio_con_descuento:.2f}€")
        print(f"--------------------------------------------")
        print(f"Coste final total a pagar:            {self.coste_final_total:.2f}€")