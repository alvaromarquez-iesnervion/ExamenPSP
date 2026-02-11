import os

def escribir_empleados(conn_recepcion) -> None:
    """
    Recibe líneas filtradas del Proceso 2 y las escribe en empleados.txt
    con el formato: Apellido Nombre, Salario
    
    Parámetros:
    - conn_recepcion: extremo de lectura del Pipe desde el Proceso 2.
      Es el único parámetro necesario; la ruta del fichero de salida
      es fija y conocida por el enunciado.
    """
    ruta = os.path.join(os.path.dirname(__file__), "empleados.txt")

    with open(ruta, "w") as f:
        while True:
            linea = conn_recepcion.recv()

            # None indica que no hay más datos
            if linea is None:
                break

            # Formato recibido: Nombre;Apellido;Salario
            partes = linea.split(";")
            nombre, apellido, salario = partes

            # Formato de salida: Apellido Nombre, Salario
            f.write(f"{apellido} {nombre}, {salario}\n")

    conn_recepcion.close()
