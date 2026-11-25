import os
import zipfile
from datetime import datetime


def comprimir_archivos():
    # Carpeta donde está el script
    carpeta_actual = os.path.dirname(os.path.abspath(__file__))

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
    ruta_zip = os.path.join(ruta_carpeta_salida, f"{nombre_zip}.zip")

    # Crear el ZIP con máxima compresión
    # ZIP_DEFLATED con compresslevel=9 = máxima compresión disponible
    with zipfile.ZipFile(
            ruta_zip,
            mode='w',
            compression=zipfile.ZIP_DEFLATED,
            compresslevel=9  # Máximo nivel de compresión (0-9)
    ) as zipf:
        for archivo in archivos_a_comprimir:
            ruta_completa = os.path.join(carpeta_actual, archivo)
            # arcname guarda solo el nombre del archivo (sin ruta)
            zipf.write(ruta_completa, arcname=archivo)
            print(f"  ✓ Comprimido: {archivo}")

    # Mostrar resultado
    tamano_zip = os.path.getsize(ruta_zip) / 1024  # en KB
    print(f"\n✅ Compresión completada")
    print(f"📁 Carpeta de salida: {nombre_carpeta_salida}")
    print(f"📦 Archivo ZIP: {ruta_zip}")
    print(f"📊 Tamaño del ZIP: {tamano_zip:.2f} KB")
    print(f"🗂️  Archivos comprimidos: {len(archivos_a_comprimir)}")


if __name__ == "__main__":
    comprimir_archivos()