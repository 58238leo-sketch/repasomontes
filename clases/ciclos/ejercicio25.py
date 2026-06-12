class InversorFrase:
    def __init__(self, frase):
        self.frase = frase

    def obtener_frase_invertida(self):
        # Invierte la cadena usando slicing [::-1]
        frase_invertida = self.frase[::-1]
        
        # Construye el bloque de texto para la interfaz
        resultado = f"Frase original:  {self.frase}\n"
        resultado += f"Frase invertida: {frase_invertida}"
        
        return resultado