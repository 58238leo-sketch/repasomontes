from clases.ciclos.ejercicio5 import SerieMatematica
from clases.ciclos.ejercicio6 import SerieExponencial
from clases.ciclos.ejercicio7 import TablaMultiplicar
from clases.ciclos.ejercicio8 import TablasMultiplicarCompletas
from clases.ciclos.ejercicio9 import RepetidorPalabra
from clases.ciclos.ejercicio10 import ContadorAños
from clases.ciclos.ejercicio11 import FiltradorImpares
from clases.ciclos.ejercicio12 import CuentaAtras
from clases.ciclos.ejercicio13 import Inversion
from clases.ciclos.ejercicio15 import DeletreadorInverso
from clases.ciclos.ejercicio16 import ContadorLetras
from clases.ciclos.ejercicio19 import Saludo
from clases.ciclos.ejercicio21 import DivisionEntera
from clases.ciclos.ejercicio22 import CuentaAhorros
from clases.ciclos.ejercicio23 import VentaPanAñejo
from clases.ciclos.ejercicio25 import InversorFrase

class Ciclos(object):
    def __init__(self):
        self.opcion = 0

    def menu_condicionales(self):
        print("----- MENU DE CICLO -----")
        print("1. Serie de numeros")
        print("2. Serie exponencial")
        print("3. Tabla de multiplicar")
        print("4. Tablas de multiplicar completas")
        print("5. Repetidor de palabras")
        print("6. Contador de años")
        print("7. Filtrador de números impares")
        print("8. Cuenta atrás")
        print("9. Inversión con interés compuesto")
        print("10. Deletreador inverso")
        print("11. Contador de letras")
        print("12. Saludo personalizado")
        print("13. División entera")
        print("14. Cuenta de ahorros")
        print("15. Venta de pan añejo")
        print("16. Inversor de frase")
        print()
        print("17. Volver al menu principal")

    def leer_ejecutar_opcion(self):
            self.opcion = int(input("Seleccione una opción: "))
            match self.opcion:
                case 1:
                    operacion_serie = SerieMatematica(0)
                    operacion_serie.leer_datos()
                    operacion_serie.calcular_serie()
                    operacion_serie.imprimir_resultado()
                case 2:
                    operacion_exp = SerieExponencial(0)
                    operacion_exp.leer_datos()
                    operacion_exp.calcular_serie()
                    operacion_exp.imprimir_resultado()
                case 3:
                    tabla = TablaMultiplicar(0)
                    tabla.leer_datos()
                    tabla.imprimir_tabla()
                case 4:
                    controlador_tablas = TablasMultiplicarCompletas()
                    controlador_tablas.leer_datos()
                    controlador_tablas.imprimir_tablas()
                case 5:
                    procesador = RepetidorPalabra("")
                    procesador.leer_datos()
                    procesador.imprimir_repeticiones()
                case 6:
                    contador = ContadorAños(0)
                    contador.leer_datos()
                    contador.imprimir_años()
                case 7:
                    procesador = FiltradorImpares(0)
                    procesador.leer_datos()
                    procesador.calcular_impares()
                    procesador.imprimir_resultado()
                case 8:
                    contador = CuentaAtras(0)
                    contador.leer_datos()
                    contador.generar_cuenta()
                    contador.imprimir_resultado()
                case 9:
                    mi_inversion = Inversion(0.0, 0.0, 0)
                    mi_inversion.leer_datos()
                    mi_inversion.calcular_interes()
                    mi_inversion.imprimir_progreso()
                case 10:
                    procesador = DeletreadorInverso("")
                    procesador.leer_datos()
                    procesador.imprimir_al_reves()
                case 11:
                    analizador = ContadorLetras("", "")
                    analizador.leer_datos()
                    analizador.contar_frecuencia()
                    analizador.imprimir_resultado()
                case 12:
                    bienvenida = Saludo("")
                    bienvenida.leer_datos()
                    bienvenida.imprimir_saludo()
                case 13:
                    operacion = DivisionEntera(0, 0)
                    operacion.leer_datos()
                    operacion.calcular_division()
                    operacion.imprimir_resultado()
                case 14:
                    mi_cuenta = CuentaAhorros(0.0)
                    mi_cuenta.leer_datos()
                    mi_cuenta.calcular_balances()
                    mi_cuenta.imprimir_reporte()
                case 15:
                    venta = VentaPanAñejo(0)
                    venta.leer_datos()
                    venta.calcular_costes()
                    venta.imprimir_desglose()
                case 16:
                    procesador = InversorFrase("")
                    procesador.leer_datos()
                    procesador.invertir()
                    procesador.imprimir_resultado()

    def ejecutar(self):
            while self.opcion != 17:
                self.menu_condicionales()
                self.leer_ejecutar_opcion()