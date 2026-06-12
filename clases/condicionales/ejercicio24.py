class Taquilla:
    def __init__(self, edad):
        self.edad = edad
        self.precio = 0

    def leer_datos(self):
        self.edad = int(input("Por favor, introduce la edad del cliente: "))

    def calcular_precio(self):
        if self.edad < 4:
            self.precio = 0
        elif 4 <= self.edad <= 18:
            self.precio = 5
        else:
            self.precio = 10

    