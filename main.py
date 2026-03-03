from figuras.figura import Figura
from figuras.circulo import Circulo
from figuras.triangulo import Triangulo

def main():
    
    print("**************")
    cir = Circulo()
    cir.leer_datos_Figura()
    cir.mostrar_resultados_Figura()

    cir.leer_datos_Circulo()
    cir.calcular_area_Circulo()
    cir.mostrar_resultados_Circulo()
    
    print("**************")

    
    tri = Triangulo()
    tri.leer_datos_Figura()
    tri.mostrar_resultados_Figura()

    tri.leer_datos_Triangulo()
    tri.calcular_area_Triangulo()
    tri.mostrar_resultados_Triangulo()
    
if __name__ == "__main__":
    main()
    