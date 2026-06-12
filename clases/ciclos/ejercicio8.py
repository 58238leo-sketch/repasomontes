class TablasCompletas:
    def __init__(self):
        pass  # No necesitamos recibir parámetros para este ejercicio

    def generar_todas_las_tablas(self):
        texto_final = ""
        
        # Ciclo externo: va del 1 al 10 (las tablas)
        for tabla in range(1, 11):
            texto_final += f"--- TABLA DEL {tabla} ---\n"
            
            # Ciclo interno: va del 1 al 10 (los multiplicadores de cada tabla)
            for i in range(1, 11):
                texto_final += f"{tabla} x {i} = {tabla * i}\n"
            
            texto_final += "\n" # Espacio en blanco entre tabla y tabla
            
        return texto_final