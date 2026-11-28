import os
from datetime import datetime
import sys


def obtener_carpeta_ejecutable():
    """Devuelve la carpeta donde está el .exe (si es empaquetado) o el .py (si es script)."""
    if getattr(sys, 'frozen', False):
        # Estamos dentro de un ejecutable creado con PyInstaller
        return os.path.dirname(sys.executable)
    else:
        # Estamos ejecutando el script .py directamente
        return os.path.dirname(os.path.abspath(__file__))


def comprimir_archivos():
    # Carpeta donde está el script
    carpeta_actual = obtener_carpeta_ejecutable()

    # Buscar archivos con extensión .hsv o .sv (sin distinguir mayúsculas)
    extensiones = ('.hsv', '.sv')
    archivos_a_comprimir = [
        f for f in os.listdir(carpeta_actual)
        if os.path.isfile(os.path.join(carpeta_actual, f))
           and f.lower().endswith(extensiones)
    ]

    if not archivos_a_comprimir:
        print("⚠️  No se encontraron archivos .hsv o .sv en la carpeta.")
        return

    # Nombre de la carpeta de salida con fecha y hora actual
    fecha_hora = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    nombre_zip = f"diablo_{fecha_hora}"
    nombre_carpeta_salida = "DiabloZIP Saves"
    ruta_carpeta_salida = os.path.join(carpeta_actual, nombre_carpeta_salida)

    # Crear la carpeta de salida
    os.makedirs(ruta_carpeta_salida, exist_ok=True)

    # Ruta del archivo ZIP
    ruta_zip = os.path.join(ruta_carpeta_salida, f"{nombre_zip}.extencion")

    import tarfile
    import zstandard as zstd
    extencion = ".tar.zst"
    ruta_comprimido = ruta_zip.replace('.extencion', extencion)
    with open(ruta_comprimido, 'wb') as archivo_salida:
        compressor = zstd.ZstdCompressor(level=22)
        with compressor.stream_writer(archivo_salida) as z:
            with tarfile.open(fileobj=z, mode='w|') as tar:
                for archivo in archivos_a_comprimir:
                    ruta_archivo = os.path.join(carpeta_actual, archivo)
                    tar.add(ruta_archivo, arcname=archivo)
                    print(f"  ✓ Comprimido: {archivo}")

    # Mostrar resultado
    tamano_zip = os.path.getsize(ruta_zip.replace('.extencion', extencion)) / 1024  # en KB
    print(f"\n✅ Compresión completada")
    print(f"📁 Carpeta de salida: {nombre_carpeta_salida}")
    print(f"📦 Archivo ZIP: {ruta_zip.replace('.extencion', extencion)}")
    print(f"📊 Tamaño del ZIP: {tamano_zip:.2f} KB")
    print(f"🗂️  Archivos comprimidos: {len(archivos_a_comprimir)}")


import glob


def limpiar_backups_antiguos():
    limite_bytes = 1 * 1024 ** 3
    carpeta_actual = obtener_carpeta_ejecutable()
    nombre_carpeta_salida = "DiabloZIP Saves"
    carpeta_salida = os.path.join(carpeta_actual, nombre_carpeta_salida)

    if not os.path.isdir(carpeta_salida):
        return

    archivos = glob.glob(os.path.join(carpeta_salida, "*.tar.zst"))

    if len(archivos) <= 1:
        return

    # Ordenar por fecha de modificación (más viejo primero)
    archivos.sort(key=lambda f: os.path.getmtime(f))

    # Calcular tamaño total actual
    def tamano_total():
        return sum(os.path.getsize(f) for f in glob.glob(os.path.join(carpeta_salida, "*.tar.zst")))

    total = tamano_total()

    if total <= limite_bytes:
        return  # No hace falta limpiar

    print(f"\n🧹 Carpeta de backups supera 1 GB ({total / 1024 ** 3:.2f} GB). Limpiando...")

    # Borrar del más viejo al más nuevo, dejando siempre al menos 1
    while total > limite_bytes and len(archivos) > 1:
        archivo_viejo = archivos.pop(0)  # el más antiguo
        try:
            tamano_archivo = os.path.getsize(archivo_viejo)
            os.remove(archivo_viejo)
            total -= tamano_archivo
            print(f"  🗑️  Eliminado: {os.path.basename(archivo_viejo)}")
        except OSError as e:
            print(f"  ⚠️  No se pudo borrar {archivo_viejo}: {e}")
            break

    print(f"✅ Tamaño final de la carpeta: {total / 1024 ** 2:.2f} MB")


if __name__ == "__main__":
    comprimir_archivos()
    limpiar_backups_antiguos()

    import msvcrt

    print("\nPulsa cualquier tecla para salir...", end="", flush=True)
    try:
        import msvcrt

        msvcrt.getch()
    except ImportError:
        input()  # fallback para Linux/macOS
