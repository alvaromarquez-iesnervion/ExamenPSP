from multiprocessing import Process, Lock
from ejercicio1.proceso1 import generar_temperaturas
from ejercicio1.proceso2 import registrar_maxima
from ejercicio1.proceso3 import registrar_minima

def main():
    DIAS = 31

    # --- FASE 1: Generar ficheros de temperaturas ---
    # Lanzamos 31 procesos simultáneos, uno por cada día de diciembre.
    # Proceso 1 solo necesita el día como parámetro; no hay fichero compartido,
    # así que no necesita Lock (cada proceso escribe en su propio fichero).
    procesos_gen = []
    for dia in range(1, DIAS + 1):
        p = Process(target=generar_temperaturas, args=(dia,))
        procesos_gen.append(p)
        p.start()

    # Esperamos a que todos los ficheros se hayan generado antes de leerlos
    for p in procesos_gen:
        p.join()

    print(f"Fase 1 completada: {DIAS} ficheros de temperaturas generados.")

    # --- FASE 2: Extraer máximas y mínimas ---
    # Se necesita un Lock para maximas.txt y otro para minimas.txt,
    # ya que 31 procesos de cada tipo escribirán en el mismo fichero.
    lock_max = Lock()
    lock_min = Lock()

    procesos_analisis = []
    for dia in range(1, DIAS + 1):
        # Proceso 2: registra la máxima del día
        p_max = Process(target=registrar_maxima, args=(dia, lock_max))
        # Proceso 3: registra la mínima del día
        p_min = Process(target=registrar_minima, args=(dia, lock_min))
        procesos_analisis.append(p_max)
        procesos_analisis.append(p_min)
        p_max.start()
        p_min.start()

    # Esperamos a que todos terminen
    for p in procesos_analisis:
        p.join()

    print("Fase 2 completada: maximas.txt y minimas.txt generados.")

if __name__ == "__main__":
    main()
