class EvaluadorPrimo:
    def __init__(self, numero):
        self.numero = numero
        self.es_primo = True

    def leer_datos(self):
        self.numero = int(input("Introduce un número entero: "))

    def verificar_primo(self):
        if self.numero <= 1:
            self.es_primo = False
        else:
            self.es_primo = True
            for i in range(2, self.numero):
                if self.numero % i == 0:
                    self.es_primo = False
                    break

    