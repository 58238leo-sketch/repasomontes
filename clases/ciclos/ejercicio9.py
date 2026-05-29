class RepetidorPalabra:
    def __init__(self, palabra):
        self.palabra = palabra
        self.repeticiones = 10

    def leer_datos(self):
        self.palabra = input("Ingresa una palabra: ")

    def imprimir_repeticiones(self):
        # Ciclo para repetir la palabra la cantidad de veces guardada
        for i in range(self.repeticiones):
            print(self.palabra)