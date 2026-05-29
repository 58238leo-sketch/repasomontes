class TablasMultiplicarCompletas:
    def __init__(self):
        
        self.rango_tablas = range(1, 11)

    def leer_datos(self):
       
        print("Generando las tablas de multiplicar automáticamente...\n")

    def imprimir_tablas(self):
        
        for numero in self.rango_tablas:
            print("Tabla del", numero)
            
            for i in range(1, 11):
                resultado = numero * i
                print(numero, "x", i, "=", resultado)
                
            print()