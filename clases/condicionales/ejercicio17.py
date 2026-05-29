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

    def imprimir_resultado(self):
        if self.resultado is None:
            print("¡Error! No se puede dividir entre cero.")
        else:
            print(f"\nEl resultado de dividir {self.dividendo} entre {self.divisor} es: {self.resultado}")