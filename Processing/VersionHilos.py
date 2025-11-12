import threading
import time
import os
import concurrent.futures


def procesar_imagen_hilo(nombre_imagen):
    """
    Función que será ejecutada por un HILO.
    Nota: os.getpid() será EL MISMO para todos los hilos.
    """

    # Obtenemos el ID del hilo actual
    thread_id = threading.current_thread().ident
    # Obtenemos el ID del proceso (será el mismo para todos)
    process_id = os.getpid()

    print(
        f"Procesando {nombre_imagen} en HILO {thread_id} (Proceso {process_id})")

    # Simular trabajo intensivo (I/O bound)
    tiempo_procesamiento = len(nombre_imagen) * 0.2

    # time.sleep() es una operación I/O bound.
    # Libera el GIL, permitiendo que otros hilos se ejecuten.
    time.sleep(tiempo_procesamiento)

    tamaño_resultante = len(nombre_imagen) * 100

    print(f"{nombre_imagen} procesada. Tamaño: {tamaño_resultante}KB")

    # El Executor recoge el valor de retorno
    return tamaño_resultante


def main():
    imagenes = ["foto_familia.jpg", "selfie.png", "paisaje.tiff",
                "documento.pdf", "captura_pantalla.png", "memes.jpg"]

    # Para tareas I/O, podemos usar más hilos que CPUs.
    # Usaremos un hilo por cada imagen.
    num_threads = len(imagenes)

    print(
        f"Iniciando procesamiento con {num_threads} HILOS (ThreadPoolExecutor)...")
    inicio = time.time()

    # Usamos ThreadPoolExecutor
    with concurrent.futures.ThreadPoolExecutor(max_workers=num_threads) as executor:
        # executor.map funciona igual que pool.map
        # Asigna cada 'imagen' a 'procesar_imagen_hilo' en un hilo
        resultados_kb = list(executor.map(procesar_imagen_hilo, imagenes))

    tiempo_total = time.time() - inicio

    print("\nRESUMEN FINAL (HILOS):")
    print("=" * 30)
    print(f"Imágenes procesadas: {len(resultados_kb)}")

    tiempo_secuencial_estimado = sum(len(img) for img in imagenes) * 0.2
    print(f"Tiempo total (Paralelo con Hilos): {tiempo_total:.2f} segundos")
    print(
        f"Tiempo secuencial estimado: {tiempo_secuencial_estimado:.2f} segundos")

    print("\nResultados individuales:")
    for imagen, resultado in zip(imagenes, resultados_kb):
        print(f" 🖼️ {imagen}: {resultado}KB")


if __name__ == '__main__':
    main()
