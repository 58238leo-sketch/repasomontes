class Division:
    def __init__(self, dividendo, divisor):
        self.dividendo = dividendo
        self.divisor = divisor
        self.resultado = 0.0

    def leer_datos(self):
        self.dividendo = float(input("Introduce el dividendo (el número que vas a dividir): "))
        self.divisor = float(input("Introduce el divisor (el número entre el que vas a dividir): "))

    def calcular_division(self):
        if self.divisor == 0:
            self.resultado = None  # No se puede calcular si es cero
        else:
            self.resultado = self.dividendo / self.divisor
