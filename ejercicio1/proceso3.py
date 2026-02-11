import os

def registrar_minima(dia: int, lock) -> None:
    """
    Lee las temperaturas de un fichero de día y escribe la mínima en minimas.txt.
    
    Parámetros:
    - dia: número del día para construir el nombre del fichero.
    - lock: Lock compartido para evitar escrituras concurrentes en minimas.txt.
    """
    nombre_fichero = f"{dia:02d}-12.txt"
    ruta_entrada = os.path.join(os.path.dirname(__file__), nombre_fichero)
    ruta_salida = os.path.join(os.path.dirname(__file__), "minimas.txt")

    with open(ruta_entrada, "r") as f:
        temperaturas = [float(linea.strip()) for linea in f.readlines()]

    minima = min(temperaturas)
    fecha = f"{dia:02d}-12"

    # Lock necesario: múltiples procesos escriben en el mismo fichero
    with lock:
        with open(ruta_salida, "a") as f:
            f.write(f"{fecha}:{minima}\n")
