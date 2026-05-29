import math

class DistribucionNormal:
    def __init__(self, x, mu, sigma):
        self.x = x
        self.mu = mu
        self.sigma = sigma
        self.fx = 0.0

    def leer_datos(self):
        self.x = float(input("Ingresa x: "))
        self.mu = float(input("Ingresa μ: "))
        self.sigma = float(input("Ingresa σ: "))

    def calcular_fx(self):
        # Fórmula corregida de la distribución normal
        self.fx = (1 / math.sqrt(2 * math.pi * self.sigma)) * math.exp(
            (1/2) * ((self.x - self.mu) / self.sigma) ** 2
        )

    def imprimir_fx(self):
        print(f"fx = {self.fx}")