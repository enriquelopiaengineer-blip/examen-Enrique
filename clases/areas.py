# clases/areas.py
import numpy as np

class Areas:
    # --- TRIÁNGULO ---
    def leer_triangulo(self):
        base = float(input("Base del triángulo: "))
        altura = float(input("Altura del triángulo: "))
        return base, altura

    def area_triangulo(self, base: float, altura: float) -> float:
        return np.float64((base * altura) / 2.0)

    def mostrar_triangulo(self, area: float):
        print(f"Área del triángulo: {area}")

    # --- RECTÁNGULO ---
    def leer_rectangulo(self):
        base = float(input("Base del rectángulo: "))
        altura = float(input("Altura del rectángulo: "))
        return base, altura

    def area_rectangulo(self, base: float, altura: float) -> float:
        return np.float64(base * altura)

    def mostrar_rectangulo(self, area: float):
        print(f"Área del rectángulo: {area}")

    # --- CÍRCULO (para la rama feature/circulo) ---
    def leer_circulo(self):
        radio = float(input("Radio del círculo: "))
        return radio

    def area_circulo(self, radio: float) -> float:
        return np.float64(np.pi * (radio ** 2))

    def mostrar_circulo(self, area: float):
        print(f"Área del círculo: {area}")
