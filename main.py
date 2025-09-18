# main.py
from clases.areas import Areas

def menu():
    print("\n=== Cálculo de Áreas ===")
    print("1) Triángulo")
    print("2) Rectángulo")
    print("3) Círculo (se agregará en la rama feature/circulo)")
    print("0) Salir")
    return input("Elige una opción: ")

def main():
    a = Areas()
    while True:
        op = menu()
        if op == "1":
            b, h = a.leer_triangulo()
            area = a.area_triangulo(b, h)
            a.mostrar_triangulo(area)
        elif op == "2":
            b, h = a.leer_rectangulo()
            area = a.area_rectangulo(b, h)
            a.mostrar_rectangulo(area)
        elif op == "3":
            print("Funcionalidad pendiente (rama feature/circulo).")
        elif op == "0":
            print("¡Hasta luego!")
            break
        else:
            print("Opción inválida")

if __name__ == "__main__":
    main()
