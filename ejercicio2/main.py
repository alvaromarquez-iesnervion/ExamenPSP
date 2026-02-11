from multiprocessing import Process, Pipe
from ejercicio2.proceso1 import filtrar_por_departamento
from ejercicio2.proceso2 import filtrar_por_salario
from ejercicio2.proceso3 import escribir_empleados

def main():
    # Pedimos datos al usuario
    departamento = input("Introduce el nombre del departamento: ")
    salario_minimo = int(input("Introduce el salario mínimo: "))

    # Creamos dos Pipes para conectar los 3 procesos en cadena (pipeline).
    # Pipe es el medio más apropiado porque la comunicación es unidireccional
    # y punto a punto: P1 → P2 → P3.
    # Cada Pipe devuelve dos extremos: [0] para recibir, [1] para enviar.
    conn_p1_recv, conn_p1_send = Pipe()  # Pipe entre P1 y P2
    conn_p2_recv, conn_p2_send = Pipe()  # Pipe entre P2 y P3

    # El orden de lanzamiento importa: P3 primero (consumidor final),
    # luego P2 (intermediario), y por último P1 (productor).
    # Así evitamos que el Pipe se llene y se bloquee un proceso
    # antes de que el receptor esté listo.
    p3 = Process(target=escribir_empleados, args=(conn_p2_recv,))
    p2 = Process(target=filtrar_por_salario, args=(salario_minimo, conn_p1_recv, conn_p2_send))
    p1 = Process(target=filtrar_por_departamento, args=(departamento, conn_p1_send))

    p3.start()
    p2.start()
    p1.start()

    # Cerramos en el main los extremos que ya se han pasado a los procesos hijos.
    # Si no los cerramos, el Pipe no detectará el EOF correctamente.
    conn_p1_send.close()
    conn_p1_recv.close()
    conn_p2_send.close()
    conn_p2_recv.close()

    # Esperamos a que todos los procesos terminen
    p1.join()
    p2.join()
    p3.join()

    print("Proceso completado. Revisa el fichero empleados.txt.")

if __name__ == "__main__":
    main()
