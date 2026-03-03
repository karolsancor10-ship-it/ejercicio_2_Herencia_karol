import math
from figuras.figura import Figura

class Circulo(Figura):
    def __init__(self):
        super().__init__()
        self.radio = 0
        self.areaC = 0
        
    def leer_datos_Circulo(self):
        self.radio = int(input("Radio: "))
        
    def calcular_area_Circulo(self):
        self.areaC = (math.pi) * (self.radio)**2
        
    def mostrar_resultados_Circulo(self):
        print(self.nombre)
        print(self.color)
        print("Radio: ",self.radio)
        print("El área fue de : ",self.areaC)
