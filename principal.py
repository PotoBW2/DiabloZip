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
    ruta_zip = os.path.join(ruta_carpeta_salida, f"{nombre_zip}.extencion")

    # # Crear el ZIP con máxima compresión
    # # ZIP_DEFLATED con compresslevel=9 = máxima compresión disponible
    # extencion = ".zip"
    # with zipfile.ZipFile(
    #         ruta_zip.replace('.extencion', extencion),
    #         mode='w',
    #         compression=zipfile.ZIP_DEFLATED,
    #         compresslevel=9  # Máximo nivel de compresión (0-9)
    # ) as zipf:
    #     for archivo in archivos_a_comprimir:
    #         ruta_completa = os.path.join(carpeta_actual, archivo)
    #         # arcname guarda solo el nombre del archivo (sin ruta)
    #         zipf.write(ruta_completa, arcname=archivo)
    #         print(f"  ✓ Comprimido: {archivo}")

    # import py7zr
    # extencion = ".7z"
    # with py7zr.SevenZipFile(ruta_zip.replace('.extencion', extencion), 'w') as z:
    #     for archivo in archivos_a_comprimir:
    #         z.write(os.path.join(carpeta_actual, archivo), archivo)
    #         print(f"  ✓ Comprimido: {archivo}")

    # import tarfile
    # extencion = '.tar.xz'
    # ruta_comprimido = ruta_zip.replace('.extencion', extencion)
    # with tarfile.open(ruta_comprimido, 'w:xz', preset=9) as tar:
    #     for archivo in archivos_a_comprimir:
    #         ruta_archivo = os.path.join(carpeta_actual, archivo)
    #         tar.add(ruta_archivo, arcname=archivo)
    #         print(f"  ✓ Comprimido: {archivo}")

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

    # import tarfile
    # extencion = '.tar.bz2'
    # ruta_comprimido = ruta_zip.replace('.extencion', extencion)
    # with tarfile.open(ruta_comprimido, 'w:bz2', compresslevel=9) as z:
    #     for archivo in archivos_a_comprimir:
    #         ruta_archivo = os.path.join(carpeta_actual, archivo)
    #         z.add(ruta_archivo, arcname=archivo)
    #         print(f"  ✓ Comprimido: {archivo}")

    # import tarfile
    # extencion = '.tar.gz'
    # ruta_comprimido = ruta_zip.replace('.extencion', extencion)
    # with tarfile.open(ruta_comprimido, 'w:gz', compresslevel=9) as z:
    #     for archivo in archivos_a_comprimir:
    #         ruta_archivo = os.path.join(carpeta_actual, archivo)
    #         z.add(ruta_archivo, arcname=archivo)
    #         print(f"  ✓ Comprimido: {archivo}")

    # Mostrar resultado
    tamano_zip = os.path.getsize(ruta_zip.replace('.extencion', extencion)) / 1024  # en KB
    print(f"\n✅ Compresión completada")
    print(f"📁 Carpeta de salida: {nombre_carpeta_salida}")
    print(f"📦 Archivo ZIP: {ruta_zip.replace('.extencion', extencion)}")
    print(f"📊 Tamaño del ZIP: {tamano_zip:.2f} KB")
    print(f"🗂️  Archivos comprimidos: {len(archivos_a_comprimir)}")


if __name__ == "__main__":
    comprimir_archivos()