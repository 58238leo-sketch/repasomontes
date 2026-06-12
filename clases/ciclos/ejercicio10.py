class ContadorAnos:
    def __init__(self, edad):
        self.edad = edad

    def contar_años(self):
        texto_final = "Los años que has cumplido son:\n"
        
        # Ciclo que recorre desde 1 hasta la edad ingresada
        for i in range(1, self.edad + 1):
            texto_final += f"Año {i}\n"
            
        return texto_final