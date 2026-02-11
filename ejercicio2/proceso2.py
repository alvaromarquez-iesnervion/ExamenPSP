def filtrar_por_salario(salario_minimo: int, conn_recepcion, conn_envio) -> None:
    """
    Recibe líneas del Proceso 1 y reenvía al Proceso 3 solo aquellas
    cuyo salario sea >= al salario mínimo indicado.
    
    Parámetros:
    - salario_minimo: umbral mínimo de salario para filtrar.
    - conn_recepcion: extremo de lectura del Pipe desde el Proceso 1.
    - conn_envio: extremo de escritura del Pipe hacia el Proceso 3.
    
    Las líneas se reenvían tal cual se reciben (sin modificar).
    """
    while True:
        linea = conn_recepcion.recv()

        # None es la señal de fin enviada por P1
        if linea is None:
            break

        # Formato recibido: Nombre;Apellido;Salario
        partes = linea.split(";")
        salario = int(partes[2])

        if salario >= salario_minimo:
            conn_envio.send(linea)

    # Propagamos la señal de fin al Proceso 3
    conn_envio.send(None)
    conn_recepcion.close()
    conn_envio.close()
