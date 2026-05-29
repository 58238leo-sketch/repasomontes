import math

class SerieMatematica:
    def __init__(self, n):
        self.n = n
        self.serie = 0.0

    def leer_datos(self):
        self.n = int(input("Ingresa el valor de n: "))

    def calcular_serie(self):
        # Reiniciamos la serie en 0 por si se corre el método más de una vez
        self.serie = 0.0
        for i in range(1, self.n + 1):
            self.serie += 1 / math.sqrt((2 * i + 1) ** 2)

    def imprimir_resultado(self):
        print("Resultado de la serie =", round(self.serie, 9))