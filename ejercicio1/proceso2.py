import os

def registrar_maxima(dia: int, lock) -> None:
    """
    Lee las temperaturas de un fichero de día y escribe la máxima en maximas.txt.
    
    Parámetros:
    - dia: número del día para construir el nombre del fichero.
    - lock: Lock compartido para evitar escrituras concurrentes en maximas.txt,
      ya que 31 procesos escribirán sobre el mismo fichero simultáneamente.
    """
    nombre_fichero = f"{dia:02d}-12.txt"
    ruta_entrada = os.path.join(os.path.dirname(__file__), nombre_fichero)
    ruta_salida = os.path.join(os.path.dirname(__file__), "maximas.txt")

    # Leemos todas las temperaturas del fichero del día
    with open(ruta_entrada, "r") as f:
        temperaturas = [float(linea.strip()) for linea in f.readlines()]

    maxima = max(temperaturas)
    fecha = f"{dia:02d}-12"

    # Usamos lock para garantizar escritura atómica en el fichero compartido
    with lock:
        with open(ruta_salida, "a") as f:
            f.write(f"{fecha}:{maxima}\n")
