
class Figura(object):
    def __init__(self):
        self.nombre = ""
        self.color = ""
        
    def leer_datos_Figura(self):
        self.nombre = input("Nombre Figura: ")
        self.color = input("Color Figura: ")
        
    def mostrar_resultados_Figura(self):
        print(self.nombre, self.color)