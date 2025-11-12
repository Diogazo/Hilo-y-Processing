import multiprocessing
import time
import os


def procesar_imagen_pool(nombre_imagen):
    """Función que será ejecutada por el Pool, devolviendo el resultado."""

    print(f"Procesando {nombre_imagen} en proceso {os.getpid()}")

    # Simular trabajo intensivo
    tiempo_procesamiento = len(nombre_imagen) * 0.2
    time.sleep(tiempo_procesamiento)

    # Resultado del procesamiento (simulado)
    tamaño_resultante = len(nombre_imagen) * 100

    print(f"{nombre_imagen} procesada. Tamaño: {tamaño_resultante}KB")

    # El Pool recoge el valor de retorno como resultado del proceso
    return tamaño_resultante


def main():
    imagenes = ["foto_familia.jpg", "selfie.png", "paisaje.tiff",
                "documento.pdf", "captura_pantalla.png", "memes.jpg"]

    # Obtenemos el número de CPUs para usarlo en el Pool
    num_cpus = multiprocessing.cpu_count()
    print(
        f"Iniciando procesamiento distribuido con Pool en {num_cpus} CPUs...")
    inicio = time.time()

    # Uso de Pool para gestión automática y eficiente de procesos
    # 'with' se asegura de cerrar el pool al terminar (pool.close() y pool.join())
    with multiprocessing.Pool(processes=num_cpus) as pool:
        # pool.map aplica la función 'procesar_imagen_pool' a cada elemento de 'imagenes'
        # 'map' bloquea la ejecución hasta que TODOS los procesos terminen
        # y devuelve una lista con los resultados en el orden original.
        resultados_kb = pool.map(procesar_imagen_pool, imagenes)

    tiempo_total = time.time() - inicio

    print("\nRESUMEN FINAL (POOL):")
    print("=" * 30)
    # La cantidad de resultados es la cantidad de imágenes procesadas
    print(f"Imágenes procesadas: {len(resultados_kb)}")

    tiempo_secuencial_estimado = sum(len(img) for img in imagenes) * 0.2
    print(f"Tiempo total (Paralelo): {tiempo_total:.2f} segundos")
    print(
        f"Tiempo secuencial estimado: {tiempo_secuencial_estimado:.2f} segundos")

    print("\nResultados individuales:")
    # 'zip' nos permite juntar la lista de imágenes con la lista de resultados
    for imagen, resultado in zip(imagenes, resultados_kb):
        print(f" 🖼️ {imagen}: {resultado}KB")


if __name__ == '__main__':
    main()
