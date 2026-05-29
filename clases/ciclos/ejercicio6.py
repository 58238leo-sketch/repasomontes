import math

class SerieExponencial:
    def __init__(self, n):
        self.n = n
        self.serie = 0.0

    def leer_datos(self):
        self.n = int(input("Ingresa el valor de n: "))

    def calcular_serie(self):
        self.serie = 0.0
        # Realiza la sumatoria de la serie
        for k in range(1, self.n + 1):
            self.serie += (1 / math.e) ** k
        
        # Multiplica el resultado final por 1/3
        self.serie = (1/3) * self.serie

    def imprimir_resultado(self):
        print("Resultado de la serie =", round(self.serie, 8))