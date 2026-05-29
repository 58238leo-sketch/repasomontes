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

    def imprimir_resultado(self):
        if self.es_primo:
            print(f"El número {self.numero} sí es primo.")
        else:
            print(f"El número {self.numero} no es primo.")