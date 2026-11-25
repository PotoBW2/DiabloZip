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


if __name__ == "__main__":
    comprimir_archivos()
    import msvcrt

    print("\nPulsa cualquier tecla para salir...", end="", flush=True)
    try:
        import msvcrt

        msvcrt.getch()
    except ImportError:
        input()  # fallback para Linux/macOS
