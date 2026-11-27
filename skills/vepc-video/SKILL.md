---
name: vepc-video
description: Crea videos verticales 9:16 (Reels, TikTok, Shorts) con la identidad VEPC de Arturo Arellano - formato "Haz esto conmigo", frases, respiración guiada, clips reales de Arturo con subtítulos palabra por palabra, música y cierre con logo. También corta y subtitula videos largos de Arturo. Úsala cuando pidan "hazme un video", "un reel", "edita este video", "corta este live" o "subtitula".
---

# Videos VEPC

Lee `vepc-marca` primero. Hay tres caminos, del más rápido al más pulido.

## Requisitos (una vez)

- Python 3.10 o superior, y `pip install pillow numpy edge-tts`.
- ffmpeg en el PATH:
  - Windows: `winget install Gyan.FFmpeg`
  - Mac: `brew install ffmpeg`
- La fuente Montserrat se descarga sola la primera vez.

## Camino 1: generador VEPC (recomendado para el día a día)

`scripts/video_vepc.py` convierte un guion JSON en un MP4 de 1080x1920 con:

- fondo azul y espirales oro/plata animadas;
- subtítulos palabra por palabra, con las palabras clave en oro;
- voz;
- música y efectos propios, sin licencias de terceros;
- volumen normalizado a −14 LUFS, listo para redes.

Pasos:

1. Escribe el guion con `vepc-copy`, en la tabla de Dolor, Cambio y Acción.
2. Crea el JSON en la carpeta del proyecto. El modelo completo está en `ejemplos/haz-esto-conmigo.json`.
3. Revisa primero, rápido: `python <ruta-skill>/scripts/video_vepc.py guion.json --prueba`. Genera `*_prueba.jpg` con un cuadro por escena. Míralo y corrige textos que se salgan.
4. Genera el video: `python <ruta-skill>/scripts/video_vepc.py guion.json`. Tarda de 2 a 4 minutos por cada minuto de video.
5. Muestra el resultado a Arturo antes de publicar.

### Escenas disponibles

| tipo | campos | qué hace |
|---|---|---|
| `titulo` | `lineas` [[texto, "oro"/"blanco"/"plata"]], `sub`, `voz` | gancho grande con animación pop |
| `frase` | `texto`, `sub`, `voz`, `impacto` (destello + golpe), `energia` 0–1 | texto grande centrado |
| `respira` | `inhala`, `sosten`, `suelta` (opcionales) | círculo de respiración 4-2-4 guiado |
| `clip` | `archivo`, `inicio`, `fin` (segundos), `nombre`, `cargo`, `texto` | video real a pantalla completa con su audio |
| `cierre` | `marca`, `antes`, `cta`, `sub`, `voz` | logo + botón dorado de llamado |

Campos comunes:

- `duracion`: duración mínima de la escena.
- `pausa`: silencio después de la voz, 0.35 por defecto.
- `audio`: ruta a un MP3 o WAV **grabado por Arturo**. Reemplaza la voz sintética, y los subtítulos se reparten sobre ese audio.

Campos del guion:

- `voz`: voz sintética.
  - `es-MX-JorgeNeural` es la de defecto, masculina.
  - Otras: `es-MX-DaliaNeural`, `es-ES-AlvaroNeural`, `es-CO-GonzaloNeural`.
- `velocidad`: por ejemplo `+6%`.
- `palabras_oro`: palabras que se pintan en oro en los subtítulos.
- `salida`: nombre del MP4.

**La mejor versión siempre lleva la voz real de Arturo.** La voz sintética sirve solo para probar. Pídele que grabe cada línea en notas de voz (una por escena) y pon cada archivo en el campo `audio`.

Para usar clips reales, prefiere material limpio, sin marcas de agua (como OpusClip) ni subtítulos quemados.

## Camino 2: cortes de lives y clases (repurposing)

Para convertir un live o una clase larga en 5 a 10 cortes:

1. Transcribe con marcas de tiempo:
   - `pip install faster-whisper`
   - `python -c "from faster_whisper import WhisperModel; ..."`. Usa el modelo `small` y `language='es'`, y guarda los segmentos en JSON.
2. Busca momentos de 20 a 60 s con: una técnica completa, una frase fuerte, una historia con giro o una respuesta a una pregunta del público.
3. Propón la lista a Arturo, con tiempo de inicio y fin, gancho y por qué funciona.
4. Para cada corte aprobado, usa una escena `clip` en el generador con una escena `titulo` de gancho antes y un `cierre` después.
   - Atajo con ffmpeg para recortar a 9:16: `ffmpeg -ss INICIO -to FIN -i largo.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" corte.mp4`

## Camino 3: animación avanzada (opcional)

Para piezas especiales (lanzamientos, anuncios), instala HyperFrames: `npx skills add heygen-com/hyperframes --all`. Luego pide "haz un video con HyperFrames usando la marca VEPC" y aplica los colores y la fuente de `vepc-marca`.

Si Arturo tiene cuenta en un generador de video con IA (Higgsfield, Runway, Kling, Veo), úsalo solo para fondos o escenas de apoyo. La cara y la voz deben ser las suyas reales. Nunca generes un Arturo falso.

## Serie sugerida "Haz esto conmigo" (un video diario)

| Día | Tema | Técnica |
|---|---|---|
| Lunes | ansiedad / estrés | respiración 4-2-4 + "¡Cambio!" |
| Martes | enojo | sacudir el cuerpo + "¿Qué haría el amor?" |
| Miércoles | el ex / rupturas | cambio de enfoque, viejo ser vs nuevo ser |
| Jueves | dinero / miedo | postura de poder + saltos |
| Viernes | pareja (La Fórmula para el Amor) | ver lo que el otro tiene, no lo que le falta |
| Sábado | clip real de clase o live | corte del Camino 2 |
| Domingo | reflexión + invitación a la clase en vivo | cierre con CTA a WhatsApp |

## Antes de entregar

- Revisa la hoja de prueba: nada cortado, textos legibles, logo correcto.
- Comprueba la duración con `ffprobe -v error -show_entries format=duration -of csv=p=0 video.mp4`.
- Entrega el MP4 junto con el pie de foto (de `vepc-copy`) y la portada (de `vepc-imagenes`, formato `historia`).
