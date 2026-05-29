from clases.basicos.ejercicio1 import Recta
from clases.basicos.ejercicio2 import Coordenadas
from clases.basicos.ejercicio3 import DistribucionNormal

class Basicos(object):
    def __init__(self):
        self.opcion = 0

    def mostrar_menu_basicos(self):
        print("----- MENU BASICOS ------")
        print("1. Pendiente de una recta")
        print("2. Distancia entre dos puntos")
        print("3. Calcular funcion")
        print("4. Volver al menu principal")

    def leer_ejecutar_opcion(self):
        self.opcion = int(input("Seleccione una opción: "))
        match self.opcion:
            case 1:
                figura = Recta(0, 0, 0, 0)
                figura.leer_datos()
                figura.calcular_pendiente()
                figura.imprimir_pendiente()

            case 2:
                figurq = Coordenadas(0, 0, 0, 0)
                figurq.leer_datos()
                figurq.calcular_distancia()
                figurq.imprimir_distancia()
            case 3:
                objeto_normal = DistribucionNormal(0, 0, 0)
                objeto_normal.leer_datos()
                objeto_normal.calcular_fx()
                objeto_normal.imprimir_fx()
            case 4:
                pass

    def ejecutar(self):
        while self.opcion != 4:
            self.mostrar_menu_basicos()
            self.leer_ejecutar_opcion()

    