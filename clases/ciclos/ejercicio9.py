class RepetidorPalabra:
    def __init__(self, palabra):
        self.palabra = palabra
        self.repeticiones = 10

    def generar_repeticiones(self):
        texto_acumulado = ""
        # En lugar de print(), guardamos las palabras en una variable
        for i in range(self.repeticiones):
            texto_acumulado += f"{self.palabra}\n"
            
        return texto_acumulado