class FiltradorImpares:
    def __init__(self, numero):
        self.numero = numero

    def calcular_impares(self):
        impares = []
        
        # Filtramos los números impares desde 1 hasta el número ingresado
        for i in range(1, self.numero + 1):
            if i % 2 != 0:
                impares.append(str(i))
        
        # Unimos la lista con comas y la regresamos
        return ", ".join(impares)