class TablaMultiplicar:
    def __init__(self, numero):
        self.numero = numero

    def obtener_resultados_lista(self):
        # Esta función genera las líneas de la tabla y las devuelve en una lista
        lineas = []
        for i in range(1, 11):
            lineas.append(f"{self.numero} x {i} = {self.numero * i}")
        return lineas