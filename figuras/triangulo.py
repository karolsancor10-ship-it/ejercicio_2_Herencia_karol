import math
from figuras.figura import Figura

class Triangulo(Figura):
    def __init__(self):
        super().__init__()
        self.base = 0
        self.altura = 0
        self.areaT = 0
        
    def leer_datos_Triangulo(self):
        self.base = int(input("Base: "))
        self.altura = int(input("Altura: "))
        
    def calcular_area_Triangulo(self):
        self.areaT = (self.base * self.altura)/2
        
    def mostrar_resultados_Triangulo(self):
        print(self.nombre)
        print(self.color)
        print("Base: ",self.base)
        print("Altura: ",self.altura)
        print("El área fue de: ",self.areaT)