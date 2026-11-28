# DiabloZIP 1.01

> Comprime todos los archivos `.hsv` y `.sv` de una carpeta con la máxima compresión posible (Zstandard nivel 22) y guárdalos en una carpeta con fecha y hora.

![Python](https://img.shields.io/badge/Python-3.14%2B-blue?logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?logo=windows&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![Compression](https://img.shields.io/badge/Compression-Zstandard%20L22-orange)

---

## Descripción

**DiabloZIP** es una herramienta ligera que busca automáticamente todos los archivos con extensión `.hsv` o `.sv` en la carpeta donde se ejecuta y los empaqueta en un único archivo `.tar.zst` usando **Zstandard en su nivel máximo de compresión (22)**.

El resultado se guarda en una carpeta llamada `DiabloZIP Saves` con un nombre que incluye la fecha y hora exacta de la compresión, para que nunca sobrescribas backups anteriores.

---

## Características

- 🔍 **Búsqueda automática** de archivos `.hsv` y `.sv` (sin distinguir mayúsculas/minúsculas).
- 🗜️ **Compresión máxima** con Zstandard nivel 22.
- 📦 **Empaquetado en tar** antes de comprimir (un solo archivo de salida).
- 📅 **Nombre con fecha y hora** para evitar sobrescrituras.
- 📁 **Carpeta de salida dedicada** (`DiabloZIP Saves`).
- 🖥️ **Compatible con `.exe`** generado con PyInstaller / auto-py-to-exe.
- 🛡️ **Manejo de errores** para que puedas leer cualquier fallo antes de que se cierre la ventana.
