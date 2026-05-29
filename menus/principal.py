from menus.basicos import Basicos
from menus.condicionales import Condicionales
from menus.ciclos import Ciclos

class Principal(object):
    def __init__(self):
        self.opcion = 0

    def mostrar_menu_principal(self):
        print("------- MENU PRINCIPAL -------")
        print("1. Básicos")
        print("2. Condicionales")
        print("3. Ciclos")
        #Pendiente de agregar opciones para cada tema
        print("5. Salir")

    def leer_ejecutar_opcion(self):
        self.opcion = int(input("Seleccione una opción: "))
        match self.opcion:
            case 1:
                basicos = Basicos()
                basicos.ejecutar()
            case 2:
                ciclos = Condicionales()
                ciclos.ejecutar()
            case 3:
                ciclos = Ciclos()
                ciclos.ejecutar()

    def ejecutar(self):
        while self.opcion != 5:
            self.mostrar_menu_principal()
            self.leer_ejecutar_opcion()
    