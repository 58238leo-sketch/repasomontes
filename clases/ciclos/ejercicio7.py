class TablaMultiplicar:
    def __init__(self, numero):
        self.numero = numero

    def leer_datos(self):
        self.numero = int(input("Ingresa un número: "))

    def imprimir_tabla(self):
        # El ciclo y las impresiones se ejecutan directamente aquí
        for i in range(1, 11):
            resultado = self.numero * i
            print(self.numero, "x", i, "=", resultado)