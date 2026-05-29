class FiltradorImpares:
    def __init__(self, numero):
        self.numero = numero
        self.impares = []
        self.resultado = ""

    def leer_datos(self):
        self.numero = int(input("Introduce un número entero positivo: "))

    def calcular_impares(self):
        # Reiniciamos la lista por si se ejecuta el método más de una vez
        self.impares = []
        
        # Filtramos los números impares hasta llegar al número ingresado
        for i in range(1, self.numero + 1):
            if i % 2 != 0:
                self.impares.append(str(i))
        
        # Unimos la lista con comas
        self.resultado = ", ".join(self.impares)

    def imprimir_resultado(self):
        print(self.resultado)