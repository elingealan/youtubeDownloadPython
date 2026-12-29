YouTube → MP3
Una aplicación sencilla para descargar música de YouTube en formato MP3 con una ventana fácil de usar.

No necesitas saber programar para usarla. Solo sigue los pasos de este archivo con calma.

¿Qué hace este programa?
Abres una ventana
Pegas el enlace de un video de YouTube
Presionas un botón (o la tecla Enter)
El programa descarga el audio y lo convierte a MP3
El archivo queda guardado en tu carpeta de Música
Requisitos previos
Antes de empezar necesitas tener instalado:

Python → el lenguaje en el que está hecho el programa
ffmpeg → una herramienta que convierte el audio a MP3
yt-dlp → la herramienta que descarga de YouTube
No te preocupes, a continuación te explico cómo instalar todo de forma sencilla.

Paso 1: Descargar este proyecto
Opción A – Desde GitHub (recomendado)
Entra a la página del proyecto en GitHub
Haz clic en el botón verde que dice Code
Haz clic en Download ZIP
Descomprime el archivo ZIP en cualquier carpeta (por ejemplo en Documentos)
Entra a la carpeta descomprimida. Deberías ver estos archivos:
youtube_to_mp3.py
requirements.txt
README.md (este archivo)
Opción B – Si ya tienes la carpeta del proyecto
Simplemente abre la carpeta donde está el archivo youtube_to_mp3.py y continúa con el siguiente paso.

Paso 2: Abrir la Terminal
La Terminal es una ventana negra (o blanca) donde escribes comandos.

En Linux: busca “Terminal” en el menú de aplicaciones y ábrela
En Windows: busca “Símbolo del sistema” o “PowerShell”
En macOS: busca “Terminal”
Importante: Una vez abierta la Terminal, tienes que “entrar” a la carpeta del proyecto.

Ejemplo (si la carpeta está en Documentos):

cd ~/Documents/youtube_to_mp3
(Cambia la ruta según donde hayas guardado la carpeta)

Paso 3: Instalar Python (si no lo tienes)
En Linux (Ubuntu, Linux Lite, Debian, etc.)
Escribe estos comandos uno por uno y presiona Enter después de cada uno:

sudo apt update
sudo apt install python3
Te pedirá la contraseña. Escríbela (no se ve mientras escribes) y presiona Enter.

En Windows
Ve a esta página: https://www.python.org/downloads/
Descarga la versión más reciente
Al instalar, marca la casilla que dice “Add Python to PATH”
Termina la instalación normal
En macOS
brew install python3
(Si no tienes brew, primero instálalo desde https://brew.sh)

Paso 4: Instalar las dependencias del programa
4.1 Instalar yt-dlp
Estando dentro de la carpeta del proyecto en la Terminal, escribe:

pip install -r requirements.txt
Si te da error, prueba con:

pip3 install -r requirements.txt
o también:

python3 -m pip install -r requirements.txt
Esto instalará la herramienta necesaria para descargar de YouTube.

4.2 Instalar tkinter (solo en Linux)
La ventana del programa necesita una librería llamada tkinter. En muchas versiones de Linux no viene instalada por defecto.

Ejecuta este comando:

sudo apt install python3-tk
4.3 Instalar ffmpeg (muy importante)
Sin ffmpeg el programa no puede convertir el audio a MP3. Es obligatorio.

En Ubuntu / Linux Lite / Debian:

sudo apt install ffmpeg
En Fedora:

sudo dnf install ffmpeg
En Arch Linux:

sudo pacman -S ffmpeg
En Windows:

Ve a: https://ffmpeg.org/download.html
Descarga la versión para Windows
Descomprime el archivo
Agrega la carpeta bin al PATH del sistema
(si no sabes cómo, busca en YouTube: “cómo agregar ffmpeg al PATH Windows”)
En macOS:

brew install ffmpeg
Paso 5: Ejecutar el programa
Estando dentro de la carpeta del proyecto en la Terminal, escribe:

python3 youtube_to_mp3.py
Si todo está bien instalado, se abrirá una ventana con:

Un campo para pegar la URL de YouTube
Un botón para cambiar la carpeta donde se guardarán las canciones
Una barra de progreso
Un botón grande verde que dice Descargar MP3
Cómo usar el programa
Copia el enlace de cualquier video de YouTube
(ejemplo: https://www.youtube.com/watch?v=35yOaefk_Go)
Pégalo en el campo de texto de la ventana
(Opcional) Haz clic en Cambiar carpeta si quieres guardar la canción en otro lugar
Haz clic en el botón Descargar MP3
o simplemente presiona la tecla Enter
Espera a que termine. Verás el porcentaje de descarga en la barra de progreso
Cuando termine:
El campo de la URL se limpiará solo
Aparecerá un mensaje diciendo que la descarga se completó
El archivo MP3 estará en tu carpeta de Música
Por defecto las canciones se guardan en:

~/Music
(que es la carpeta “Música” de tu usuario)

Solución de problemas comunes
Error: No module named 'tkinter'
Solución:

sudo apt install python3-tk
Error: No module named 'yt_dlp'
Solución:

pip install yt-dlp
Error relacionado con ffmpeg o “ffprobe”
Significa que no tienes ffmpeg instalado o no está bien configurado.
Vuelve al Paso 4.3 e instálalo.

La ventana no se abre
Asegúrate de estar dentro de la carpeta correcta
Usa exactamente el comando: python3 youtube_to_mp3.py
No uses solo python (en algunos sistemas no funciona)
El programa se cierra solo o da error al descargar
Revisa que la URL sea correcta y sea de un video individual (no de una lista de reproducción)
Asegúrate de tener conexión a internet
Actualiza yt-dlp con este comando:
pip install -U yt-dlp
Me pide contraseña con sudo
Es normal. Escribe la contraseña de tu usuario (no se ve mientras escribes) y presiona Enter.

Archivos del proyecto
Archivo	Para qué sirve
youtube_to_mp3.py	El programa principal (es el que ejecutas)
requirements.txt	Lista de librerías que necesita el programa
README.md	Este archivo de instrucciones
Notas importantes
El programa solo descarga el audio, no el video.
No descarga listas de reproducción completas, solo el video individual.
Necesitas conexión a internet.
La calidad del audio es de 320 kbps (alta calidad).
Puedes descargar tantos videos como quieras, uno por uno.
Licencia
Este proyecto es de código abierto. Puedes usarlo, modificarlo y compartirlo libremente.