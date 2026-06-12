class CuentaAtras:
    def __init__(self, numero):
        self.numero = numero

    def generar_cuenta(self):
        lista_numeros = []
        
        # Ciclo que va hacia atrás desde 'numero' hasta 0
        for i in range(self.numero, -1, -1):
            lista_numeros.append(str(i))
        
        # Regresa los números unidos por comas
        return ", ".join(lista_numeros)