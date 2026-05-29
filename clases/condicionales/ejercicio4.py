import math

class Circunferencia:
    def __init__(self, radio, xc, yc, x, y):
        self.radio = radio
        self.xc = xc
        self.yc = yc
        self.x = x
        self.y = y
        self.distancia = 0.0

    def leer_datos(self):
        self.radio = float(input("Ingresa el radio: "))
        self.xc = float(input("Ingresa la coordenada x del centro: "))
        self.yc = float(input("Ingresa la coordenada y del centro: "))
        self.x = float(input("Ingresa la coordenada x del punto: "))
        self.y = float(input("Ingresa la coordenada y del punto: "))

    def calcular_posicion(self):
        # Calcula la distancia entre el centro y el punto
        self.distancia = math.sqrt((self.x - self.xc)**2 + (self.y - self.yc)**2)

    def imprimir_resultado(self):
        if self.distancia < self.radio:
            print("El punto está DENTRO de la circunferencia")
        elif self.distancia > self.radio:
            print("El punto está FUERA de la circunferencia")
        else:
            print("El punto está SOBRE la circunferencia")