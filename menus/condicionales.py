from clases.condicionales.ejercicio4 import Circunferencia
from clases.condicionales.ejercicio14 import EvaluadorPrimo
from clases.condicionales.ejercicio17 import Division
from clases.condicionales.ejercicio18 import AsignadorGrupo
from clases.condicionales.ejercicio20 import CalculadoraIMC
from clases.condicionales.ejercicio24 import Taquilla


class Condicionales(object):
    def __init__(self):
        self.opcion = 0

    def menu_condicionales(self):
        print("----- MENU CONDICIONALES -----")
        print("Ejercicios de condicionales")
        print("1. Circuferencia")
        print("2. Numero primo")
        print("3. Division ")
        print("4. Grupo AyB ")
        print("5. Calculador IMC")
        print("6. Taquilla")
        print("7. Volver al menu principal")

    def leer_ejecutar_opcion(self):
            self.opcion = int(input("Seleccione una opción: "))
            match self.opcion:
                case 1:
                    figura_circulo = Circunferencia(0.0, 0.0, 0.0, 0.0, 0.0)
                    figura_circulo.leer_datos()
                    figura_circulo.calcular_posicion()
                    figura_circulo.imprimir_resultado()
                case 2:
                    evaluador = EvaluadorPrimo(0)
                    evaluador.leer_datos()
                    evaluador.verificar_primo()
                    evaluador.imprimir_resultado()
                case 3:
                    operacion = Division(0.0, 0.0)
                    operacion.leer_datos()
                    operacion.calcular_division()
                    operacion.imprimir_resultado()
                case 4:
                    sistema_grupos = AsignadorGrupo("", "")
                    sistema_grupos.leer_datos()
                    sistema_grupos.determinar_grupo()
                    sistema_grupos.imprimir_resultado()
                case 5:
                    paciente = CalculadoraIMC(0.0, 0.0)
                    paciente.leer_datos()
                    paciente.calcular_imc()
                    paciente.imprimir_resultado()
                case 6:
                    cliente = Taquilla(0)
                    cliente.leer_datos()
                    cliente.calcular_precio()
                    cliente.imprimir_ticket()
                case 7:
                    pass

    def ejecutar(self):
            while self.opcion != 7:
                self.menu_condicionales()
                self.leer_ejecutar_opcion()