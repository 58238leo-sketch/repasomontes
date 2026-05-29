class CalculadoraIMC:
    def __init__(self, peso, estatura):
        self.peso = peso
        self.estatura = estatura
        self.imc = 0.0
        self.nivel = ""

    def leer_datos(self):
        self.peso = float(input("¿Cuál es tu peso en kg? (ej. 75.5): "))
        self.estatura = float(input("¿Cuál es tu estatura en metros? (ej. 1.75): "))

    def calcular_imc(self):
        self.imc = self.peso / (self.estatura ** 2)
        
        # Determina el nivel de peso según el resultado obtenido
        if self.imc < 18.5:
            self.nivel = "Bajo peso"
        elif 18.5 <= self.imc <= 24.9:
            self.nivel = "Normal"
        elif 25.0 <= self.imc <= 29.9:
            self.nivel = "Sobrepeso"
        else:
            self.nivel = "Obesidad"

    def imprimir_resultado(self):
        print(f"\nTu índice de masa corporal es {self.imc:.2f}")
        print(f"Nivel de peso: {self.nivel}")