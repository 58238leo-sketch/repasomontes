class ContadorAños:
    def __init__(self, edad):
        self.edad = edad

    def leer_datos(self):
        self.edad = int(input("¿Cuántos años tienes? "))

    def imprimir_años(self):
        print("\nLos años que has cumplido son:")
        # Ciclo que recorre desde 1 hasta la edad ingresada
        for i in range(1, self.edad + 1):
            print(f"Año {i}")