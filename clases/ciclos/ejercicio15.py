class DeletreadorInverso:
    def __init__(self, palabra):
        self.palabra = palabra

    def leer_datos(self):
        self.palabra = input("Introduce una palabra: ")

    def imprimir_al_reves(self):
        print("\nLas letras de la palabra al revés son:")
        # Ciclo que va desde el último índice hasta el 0 (de atrás hacia adelante)
        for i in range(len(self.palabra) - 1, -1, -1):
            print(self.palabra[i])