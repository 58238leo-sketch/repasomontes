class InversorFrase:
    def __init__(self, frase):
        self.frase = frase
        self.frase_invertida = ""

    def leer_datos(self):
        self.frase = input("Introduce una frase: ")

    def invertir(self):
        # Utiliza el slicing [::-1] para invertir la cadena y guardarla en el objeto
        self.frase_invertida = self.frase[::-1]

    def imprimir_resultado(self):
        print(f"\nFrase original:  {self.frase}")
        print(f"Frase invertida: {self.frase_invertida}")