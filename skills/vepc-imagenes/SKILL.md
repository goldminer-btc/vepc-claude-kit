---
name: vepc-imagenes
description: Crea imágenes con la identidad VEPC de Arturo Arellano - carruseles de Instagram/Facebook, frases, portadas de Reels, historias, flyers de clases en vivo, y prompts para generadores de imágenes con IA. Úsala cuando pidan "un carrusel", "una imagen", "una frase", "una portada", "un flyer" o "una historia".
---

# Imágenes VEPC

Lee `vepc-marca` primero.

## Camino 1: generador de láminas (sin costo, sin cuentas)

`scripts/tarjetas_vepc.py` convierte un JSON en PNG listos para subir, con fondo azul, espirales oro y plata, Montserrat, firma y numeración.

1. Escribe el contenido con `vepc-copy`.
2. Crea el JSON a partir del modelo `ejemplos/carrusel.json`.
3. Ejecuta `python <ruta-skill>/scripts/tarjetas_vepc.py carrusel.json`. Los PNG quedan en la carpeta indicada en `carpeta`.
4. Abre cada PNG y revísalo: que no se corte texto y que haya buen contraste. Si una lámina tiene mucho texto, divídela en dos.

Opciones del JSON:

- `formato`:
  - `carrusel`: 1080x1350;
  - `historia`: 1080x1920, para portadas de Reels, Stories y flyers verticales;
  - `cuadrado`: 1080x1080.
- `firma`: el texto al pie de cada lámina.
- `palabras_oro`: palabras que se destacan en oro.

| tipo de lámina | campos |
|---|---|
| `portada` | `etiqueta` (opcional), `titulo`, `sub` |
| `texto` | `titulo`, `cuerpo` (acepta `\n`) |
| `lista` | `titulo`, `items` [3 a 4 puntos cortos] |
| `cita` | `cita`, `autor` |
| `cierre` | `titulo`, `cta`, `sub`; lleva el logo |

### Ideas de uso

- **Frase del día:** una sola lámina `cita` en formato `cuadrado` o `historia`.
- **Flyer de clase en vivo:** formato `historia` con estas láminas:
  - `portada`, con fecha y hora en `sub`;
  - `lista`, con lo que aprenderán;
  - `cierre`, con CTA "ESCRÍBEME CLASE".
- **Portada de Reel:** `portada` en formato `historia`, con 4 a 6 palabras grandes como título.

## Camino 2: imágenes con IA (opcional, requiere cuenta)

Si Arturo tiene un generador de imágenes (ChatGPT/DALL·E, Midjourney, Higgsfield, Ideogram, etc.), úsalo para fondos o escenas simbólicas. El texto se pone después con el Camino 1, porque los generadores escriben mal en español.

Plantilla de prompt (en inglés, que da mejores resultados):

> Cinematic vertical background, deep royal blue (#0A3ED6 to #020A34) radial gradient, flowing gold and silver metallic ribbons spiraling like a vortex, soft golden particles, sense of transformation and energy, empty center for text, no text, no people, premium, 9:16

Variaciones por tema:

- **ansiedad:** "a calm golden light breaking through stormy blue clouds";
- **amor:** "two golden ribbons intertwining gently";
- **energía:** "explosive golden burst from the center".

## Fotos de Arturo

- Usa siempre fotos reales de Arturo que él te dé. Guárdalas en una carpeta `fotos/` del proyecto.
- Nunca generes la cara de Arturo con IA ni alteres sus rasgos.
- Para recortar el fondo de una foto puedes usar `pip install rembg` y luego `rembg i foto.jpg foto_sin_fondo.png`. Después compón con PIL sobre el fondo VEPC.

## Antes de entregar

Muestra las imágenes a Arturo. Para publicar, usa `vepc-redes`.
