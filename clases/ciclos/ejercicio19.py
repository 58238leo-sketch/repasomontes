class Saludo:
    def __init__(self, nombre):
        self.nombre = nombre

    def leer_datos(self):
        self.nombre = input("Por favor, introduce tu nombre: ")

    def imprimir_saludo(self):
        print(f"¡Hola {self.nombre}!")