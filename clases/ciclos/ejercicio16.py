class ContadorLetras:
    def __init__(self, frase, letra_buscada):
        self.frase = frase
        self.letra_buscada = letra_buscada
        self.contador = 0

    def leer_datos(self):
        self.frase = input("Introduce una frase: ")
        self.letra_buscada = input("Introduce una letra: ")

    def contar_frecuencia(self):
        # Reiniciamos el contador por si se vuelve a correr el método
        self.contador = 0
        
        # Ciclo que evalúa cada carácter de la frase
        for letra in self.frase:
            if letra == self.letra_buscada:
                self.contador += 1

    def imprimir_resultado(self):
        print(f"\nLa letra '{self.letra_buscada}' aparece {self.contador} veces en la frase.")