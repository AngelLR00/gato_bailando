# 🐱 Detector de Manos con Gatito Bailando

Un divertido proyecto que usa tu cámara para detectar tus manos y mostrar un gatito bailando cuando las detecta.

## 📋 Requisitos

- Python 3.8 o superior
- Cámara web
- Windows, macOS o Linux

## 🚀 Instalación

### Paso 1: Verificar que tienes Python instalado

Abre una terminal o símbolo del sistema y escribe:

```bash
python --version
```

o

```bash
python3 --version
```

Deberías ver algo como "Python 3.8" o superior.

### Paso 2: Instalar las dependencias

En la misma carpeta donde descargaste los archivos, ejecuta:

```bash
pip install -r requirements.txt
```

o si estás en Mac/Linux:

```bash
pip3 install -r requirements.txt
```

**Nota:** La instalación puede tomar unos minutos, especialmente MediaPipe.

## 📁 Archivos necesarios

Asegúrate de tener estos archivos en la misma carpeta:

1. `hand_detector_cat.py` - El código principal
2. `dancing_cat.mp4` - El video del gatito (¡ya está incluido!)
3. `requirements.txt` - Las dependencias

## ▶️ Cómo usar

1. Ejecuta el programa:

   ```bash
   python hand_detector_cat.py
   ```

   o en Mac/Linux:

   ```bash
   python3 hand_detector_cat.py
   ```

2. Se abrirá una ventana mostrando tu cámara.

3. **¡Muestra tus manos!** 👋
   - Cuando el programa detecte tus manos, aparecerá una ventana con el gatito bailando
   - Cuando escondas tus manos, el gatito desaparecerá

4. Para salir, presiona la tecla **'q'** (de "quit")

## 🎮 Características

- ✅ Detección en tiempo real de hasta 2 manos
- ✅ El video del gatito se reproduce en loop infinito
- ✅ Efecto espejo en la cámara (más natural)
- ✅ Indicadores visuales de detección
- ✅ El gatito aparece/desaparece automáticamente

## 🔧 Solución de problemas

### La cámara no se abre

- Verifica que no esté siendo usada por otra aplicación
- Intenta cerrar Zoom, Skype, u otras apps de video

### Error de instalación de MediaPipe

Si tienes problemas instalando MediaPipe en Windows, intenta:

```bash
pip install mediapipe --user
```

### El programa va lento

- Cierra otras aplicaciones que usen la cámara o CPU
- MediaPipe necesita cierta potencia de procesamiento

### No detecta mis manos

- Asegúrate de tener buena iluminación
- Pon tus manos frente a la cámara
- Mueve las manos más cerca de la cámara

## 🎨 Personalización

¿Quieres cambiar el video del gatito por otro? Simplemente:

1. Reemplaza `dancing_cat.mp4` con tu propio video
2. Asegúrate de que el nuevo video tenga el mismo nombre
3. ¡O cambia el nombre en la línea 18 del código!

```python
cat_video_path = "dancing_cat.mp4"  # Cambia esto por tu video
```

## 📝 Código destacado

- **OpenCV**: Para captura de cámara y visualización
- **MediaPipe**: Para detección de manos con IA de Google
- **NumPy**: Para procesamiento de imágenes

## 🐱 ¡Disfruta tu gatito bailando!

## 🛠 Solución de Errores Comunes (IMPORTANTE)

Si al ejecutar el programa recibes el error: 
`AttributeError: module 'mediapipe' has no attribute 'solutions'`

Sigue estos pasos que nos funcionaron a nosotros:

1. **Versión de Python:** Evita usar Python 3.14 (experimental). Recomendamos **Python 3.12**.
2. **Conflicto de Nombres:** Asegúrate de NO tener ningún archivo llamado `mediapipe.py` en tu carpeta.
3. **Instalación Limpia:** Si el error persiste, limpia el caché de pip e instala la versión específica:
   ```bash
   pip uninstall mediapipe
   pip install mediapipe==0.10.14 --no-cache-dir

   ### 3. Un toque extra para tu repositorio
Como ahora el gatito aparece centrado y más grande, podrías añadir este comentario en el código de tu función `show_cat_video` para que la gente sepa que está optimizado para pantallas Full HD:

```python
# Optimizado para resolución estándar de 15" (1920x1080)
ancho_ventana = 800
alto_ventana = 600

## 🛠 Solución de Problemas (Windows)

Si recibes el error `AttributeError: module 'mediapipe' has no attribute 'solutions'`:

1. Asegúrate de estar usando **Python 3.12** (versiones más recientes como 3.14 pueden ser inestables con MediaPipe).
2. Limpia la instalación anterior:
   ```bash
   py -3.12 -m pip uninstall mediapipe
   py -3.12 -m pip install mediapipe==0.10.14 --no-cache-dir
   
