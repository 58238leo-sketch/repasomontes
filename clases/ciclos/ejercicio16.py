class ContadorLetras:
    def __init__(self, frase, letra_buscada):
        self.frase = frase
        self.letra_buscada = letra_buscada
        self.contador = 0

    def contar_frecuencia(self):
        self.contador = 0
        
        # Ciclo que evalúa cada carácter de la frase
        for letra in self.frase:
            if letra == self.letra_buscada:
                self.contador += 1
                
        # ¡IMPORTANTE! Retornamos el valor para que el load lo reciba
        return self.contador