import shutil
import os

def mover_archivos():
    # Pedir rutas al usuario
    ruta_origen = input("Introduce la ruta de la carpeta de origen: ").strip()
    ruta_destino = input("Introduce la ruta de la carpeta de destino: ").strip()

    # Verificar si la ruta de origen existe
    if not os.path.exists(ruta_origen):
        print(f"Error: La ruta de origen '{ruta_origen}' no existe.")
        return

    # Si la ruta de destino no existe, la creamos
    if not os.path.exists(ruta_destino):
        os.makedirs(ruta_destino)
        print(f"Carpeta de destino creada: {ruta_destino}")

    # Listar archivos en la carpeta de origen
    archivos = os.listdir(ruta_origen)
    
    contador = 0
    for nombre_archivo in archivos:
        # Construir la ruta completa del archivo
        ruta_completa_origen = os.path.join(ruta_origen, nombre_archivo)
        ruta_completa_destino = os.path.join(ruta_destino, nombre_archivo)

        # Verificar que sea un archivo y no una subcarpeta
        if os.path.isfile(ruta_completa_origen):
            try:
                shutil.move(ruta_completa_origen, ruta_completa_destino)
                print(f"Movido: {nombre_archivo}")
                contador += 1
            except Exception as e:
                print(f"No se pudo mover {nombre_archivo}. Error: {e}")

    print(f"\nProceso finalizado. Se movieron {contador} archivos.")

if __name__ == "__main__":
    mover_archivos()
