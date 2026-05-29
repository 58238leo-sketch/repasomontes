class AsignadorGrupo:
    def __init__(self, nombre, sexo):
        self.nombre = nombre
        self.sexo = sexo
        self.grupo = ""

    def leer_datos(self):
        self.nombre = input("¿Cómo te llamas? ")
        self.sexo = input("¿Cuál es tu sexo? (M para mujer, H para hombre): ")

    def determinar_grupo(self):
        nombre_mayuscula = self.nombre.upper()
        sexo_mayuscula = self.sexo.upper()

        if (sexo_mayuscula == "M" and nombre_mayuscula < "M") or (sexo_mayuscula == "H" and nombre_mayuscula > "N"):
            self.grupo = "A"
        else:
            self.grupo = "B"

    def imprimir_resultado(self):
        print(f"\nHola {self.nombre}, tu grupo correspondiente es el: {self.grupo}")