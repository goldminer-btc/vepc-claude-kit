---
name: vepc-inicio
description: Configura el kit VEPC por primera vez en la computadora de Arturo Arellano - revisa e instala Python, ffmpeg y las librerías, prepara la carpeta de trabajo, prueba el generador de video y de imágenes, y explica qué puede pedirle a Claude. Úsala cuando digan "instala el kit", "configura todo", "empecemos" o "qué puedes hacer por mí".
---

# Inicio del kit VEPC

Ejecuta estos pasos en orden y reporta a Arturo en lenguaje simple, sin tecnicismos.

## 1. Revisar herramientas

- Python: `python --version`. Debe ser 3.10 o superior.
  - Si falta en Windows: `winget install Python.Python.3.12`.
  - Si falta en Mac: `brew install python`.
- ffmpeg: `ffmpeg -version`.
  - Si falta en Windows: `winget install Gyan.FFmpeg`. Luego hay que abrir una terminal nueva.
  - Si falta en Mac: `brew install ffmpeg`.
- Librerías: `python -m pip install --upgrade pillow numpy edge-tts`.

Pide permiso antes de instalar programas.

## 1b. Skills extra (video, anuncios, documentos, tendencias)

Pregunta a Arturo si quiere instalar las 102 skills públicas recomendadas. La lista está en `SKILLS-EXTRA.md` del repositorio: HyperFrames, Remotion, edición automática, copy, anuncios de Meta y TikTok, PDF, tendencias y más.

Si dice que sí:

- Windows: `irm https://raw.githubusercontent.com/goldminer-btc/vepc-claude-kit/main/instalar-todo.ps1 | iex`
- Mac: `curl -fsSL https://raw.githubusercontent.com/goldminer-btc/vepc-claude-kit/main/instalar-todo.sh | bash`

Necesita Node.js (`node --version`). Si falta: `winget install OpenJS.NodeJS.LTS` en Windows o `brew install node` en Mac.

Al terminar, Claude Code debe reiniciarse para ver las skills nuevas.

## 2. Carpeta de trabajo

Crea `Documentos/VEPC-Contenido/` con estas subcarpetas:

- `videos/`
- `imagenes/`
- `fotos/`: aquí Arturo pone fotos y videos suyos.
- `planes/`
- `informes/`

Crea también `contactos.csv` con estos encabezados:

```
fecha,red,nombre,usuario_o_numero,envio
```

## 3. Prueba rápida

1. Copia `ejemplos/carrusel.json` de la skill `vepc-imagenes` a `imagenes/` y ejecuta el generador de láminas. Muestra la primera imagen.
2. Copia `ejemplos/haz-esto-conmigo.json` de la skill `vepc-video` a `videos/` y ejecuta el generador con `--prueba`. Muestra la hoja de cuadros.
3. Si Arturo quiere, genera el video completo, de 2 a 4 minutos.

## 4. Navegador

Sigue la skill `vepc-navegador` para conectar Claude in Chrome con Claude Code, y haz la prueba de abrir una página.

Después, Arturo inicia sesión en:

- Meta Business Suite;
- TikTok;
- YouTube;
- WhatsApp Web;
- ChatGPT.

Claude no escribe contraseñas y siempre pide aprobación antes de publicar o enviar.

## 5. Qué puede pedir (dile esto a Arturo)

- "Arma mi plan de contenido de esta semana."
- "Hazme un video de 'Haz esto conmigo' sobre el enojo."
- "Convierte este live en 5 cortes para Reels."
- "Hazme un carrusel sobre cómo soltar a un ex."
- "Entra a ChatGPT y genera una portada con mi logo para el video de mañana."
- "Escribe 5 ganchos para un video de ansiedad."
- "Programa los posts de la semana en Instagram y Facebook."
- "Revisa los comentarios y mándales el reto a quienes escribieron CAMBIO."
- "Avisa al grupo de alumnos de la clase del jueves."
- "¿Cómo les fue a mis videos esta semana?"
- "Arma el Reto 5 días sin estrés."
