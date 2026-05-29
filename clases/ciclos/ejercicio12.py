class CuentaAtras:
    def __init__(self, numero):
        self.numero = numero
        self.lista_numeros = []
        self.resultado = ""

    def leer_datos(self):
        self.numero = int(input("Introduce un número entero positivo: "))

    def generar_cuenta(self):
        self.lista_numeros = []
        # Ciclo que va hacia atrás desde 'numero' hasta 0
        for i in range(self.numero, -1, -1):
            self.lista_numeros.append(str(i))
        
        # Une los números con comas y los guarda en el atributo resultado
        self.resultado = ", ".join(self.lista_numeros)

    def imprimir_resultado(self):
        print(self.resultado)