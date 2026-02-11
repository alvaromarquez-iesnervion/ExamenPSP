import os

def filtrar_por_departamento(departamento: str, conn_envio) -> None:
    """
    Lee salarios.txt y envía al Proceso 2 las líneas del departamento indicado,
    eliminando el campo de departamento de cada línea.
    
    Parámetros:
    - departamento: nombre del departamento a filtrar.
    - conn_envio: extremo de escritura del Pipe hacia el Proceso 2.
    
    Se usa Pipe porque la comunicación es punto a punto (P1 → P2),
    que es el medio más eficiente y apropiado para una cadena lineal de procesos.
    """
    ruta = os.path.join(os.path.dirname(__file__), "salarios.txt")

    with open(ruta, "r") as f:
        for linea in f:
            linea = linea.strip()
            if not linea:
                continue
            # Formato: Nombre;Apellido;Salario;Departamento
            partes = linea.split(";")
            nombre, apellido, salario, dept = partes

            if dept == departamento:
                # Enviamos la línea SIN el departamento
                conn_envio.send(f"{nombre};{apellido};{salario}")

    # Enviamos señal de fin para que P2 sepa que no hay más datos
    conn_envio.send(None)
    conn_envio.close()
