class DivisionEntera:
    def __init__(self, n, m):
        self.n = n
        self.m = m
        self.c = 0
        self.r = 0

    def leer_datos(self):
        self.n = int(input("Introduce el dividendo (n): "))
        self.m = int(input("Introduce el divisor (m): "))

    def calcular_division(self):
        # Valida que no se divida entre cero antes de calcular
        if self.m != 0:
            self.c = self.n // self.m
            self.r = self.n % self.m
        else:
            self.c = None
            self.r = None

    def imprimir_resultado(self):
        if self.c is None:
            print("\n¡Error! No se puede dividir entre cero.")
        else:
            print(f"\nLa división de {self.n} entre {self.m} da un cociente {self.c} y un resto {self.r}.")