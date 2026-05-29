class Inversion:
    def __init__(self, cantidad, interes_anual, anios):
        self.cantidad = cantidad
        self.interes_anual = interes_anual
        self.anios = anios
        self.interes_decimal = 0.0

    def leer_datos(self):
        self.cantidad = float(input("¿Cantidad a invertir? "))
        self.interes_anual = float(input("¿Interés anual (en %)? "))
        self.anios = int(input("¿Número de años? "))

    def calcular_interes(self):
        # Convierte el porcentaje de interés a su representación decimal
        self.interes_decimal = self.interes_anual / 100

    def imprimir_progreso(self):
        print("\n--- Progreso de la inversión año por año ---")
        # Ciclo que calcula y muestra el capital obtenido en cada año
        for año in range(1, self.anios + 1):
            capital_obtenido = self.cantidad * (1 + self.interes_decimal) ** año
            print(f"Año {año}: ${capital_obtenido:.2f}")