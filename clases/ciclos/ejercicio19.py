class Saludo:
    def __init__(self, nombre):
        self.nombre = nombre

    def generar_saludo(self):
        # Retornamos el saludo directamente para la interfaz
        return f"¡Hola {self.nombre}!"