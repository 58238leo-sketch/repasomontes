class DivisionEntera:
    def __init__(self, n, m):
        self.n = n
        self.m = m

    def generar_reporte_division(self):
        # Valida que no se divida entre cero antes de hacer matemática
        if self.m == 0:
            return "¡Error! No se puede dividir entre cero."
            
        # Si el divisor es válido, calcula cociente (//) y resto (%)
        cociente = self.n // self.m
        resto = self.n % self.m
        
        # Regresa el bloque de texto con el resultado formateado
        return f"La división de {self.n} entre {self.m} da un cociente {cociente} y un resto {resto}."