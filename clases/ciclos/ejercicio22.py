class CuentaAhorros:
    def __init__(self, balance_inicial):
        self.balance_inicial = balance_inicial
        self.INTERES = 0.04
        self.año_1 = 0.0
        self.año_2 = 0.0
        self.año_3 = 0.0

    def leer_datos(self):
        self.balance_inicial = float(input("Introduce la cantidad de dinero depositada en la cuenta: "))

    def calcular_balances(self):
        # Calcula el progreso compuesto año por año utilizando las propiedades del objeto
        self.año_1 = self.balance_inicial * (1 + self.INTERES)
        self.año_2 = self.año_1 * (1 + self.INTERES)
        self.año_3 = self.año_2 * (1 + self.INTERES)

    def imprimir_reporte(self):
        print(f"\n--- Balance de tu cuenta de ahorros ---")
        print(f"Cantidad de ahorros tras el primer año:  ${self.año_1:.2f}")
        print(f"Cantidad de ahorros tras el segundo año: ${self.año_2:.2f}")
        print(f"Cantidad de ahorros tras el tercer año:  ${self.año_3:.2f}")