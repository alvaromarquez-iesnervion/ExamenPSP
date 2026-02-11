import random
import os

def generar_temperaturas(dia: int) -> None:
    """
    Genera 24 temperaturas aleatorias (0.00 - 20.00) y las escribe en un fichero.
    
    Parámetro: solo el día (int), ya que el mes (diciembre=12) es constante
    y conocido por el enunciado. Se minimiza así el número de parámetros.
    """
    # Formato del nombre: DD-MM.txt (diciembre = 12)
    nombre_fichero = f"{dia:02d}-12.txt"
    ruta = os.path.join(os.path.dirname(__file__), nombre_fichero)

    # Generamos 24 temperaturas con 2 decimales en el rango [0.00, 20.00]
    temperaturas = [round(random.uniform(0, 20), 2) for _ in range(24)]

    with open(ruta, "w") as f:
        for temp in temperaturas:
            f.write(f"{temp}\n")
