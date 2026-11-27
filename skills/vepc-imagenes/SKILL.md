---
name: vepc-imagenes
description: Crea carruseles, posts, frases, portadas, historias y flyers con el diseño oficial VEPC de Arturo Arellano (azul marino, amarillo #E9CA00, Poppins, logo, contador, "Desliza →"). Úsala cuando pidan "un carrusel", "una imagen", "una frase", "una portada", "un flyer" o "una historia".
---

# Imágenes VEPC

Lee `vepc-marca` y mira `vepc-marca/assets/referencias/`: ese es el estilo que hay que respetar.

Hay dos caminos:

| Camino | Cuándo | Ventaja |
|---|---|---|
| **1. Generador de láminas** (este) | carruseles, listas, frases, cierres con botón | texto exacto, sin errores, gratis, igual al estilo oficial |
| **2. ChatGPT por el navegador** (`vepc-chatgpt-imagen`) | escenas creativas, miniaturas, fotos de Arturo compuestas, flyers vistosos | más creatividad visual |

Combinación recomendada: la portada o el fondo con ChatGPT, y las láminas de texto con el generador.

## Camino 1: generador de láminas

1. Escribe el contenido con `vepc-copy`: 5 a 10 láminas, una idea por lámina.
2. Crea el JSON a partir de `ejemplos/carrusel.json`. Lo que va entre `*asteriscos*` sale en **amarillo**: úsalo en 1 o 2 palabras por título, como el material oficial.
3. Ejecuta `python <ruta-skill>/scripts/tarjetas_vepc.py carrusel.json`. Los PNG salen numerados en la carpeta `carpeta`.
4. Abre y revisa cada PNG: que no se corte texto y que no haya más de 6 líneas de cuerpo. Si hace falta, divide la lámina.

Formatos (`formato`):

- `cuadrado`: 1080x1080, el de los carruseles VEPC y el valor por defecto;
- `vertical`: 1080x1350;
- `historia`: 1080x1920, para Stories, portadas de Reels y flyers.

| tipo | campos | uso |
|---|---|---|
| `portada` | `titulo`, `sub`, `logo_grande` (true/false) | gancho de la lámina 1 |
| `lista` | `titulo`, `items` (3–5), `remate` | dolores o beneficios con ✓ amarillo |
| `texto` | `titulo`, `cuerpo` | una idea explicada |
| `tarjetas` | `titulo`, `cuerpo`, `items` (3 textos cortos) | 3 pilares o 3 pasos |
| `cintas` | `titulo`, `cuerpo` | la ruta de las 7 cintas |
| `cita` | `titulo`, `cita`, `autor` | frase de Arturo |
| `foto` | `imagen` (ruta a foto real), `titulo`, `cuerpo` | presentación de Arturo |
| `cierre` | `titulo`, `cuerpo`, `boton` | llamado final con logo y la web |

Campos generales:

- `web`: la dirección que va al pie del cierre.
- `marca_portada`: si es `true`, muestra "VIVE EL PODER DEL CAMBIO" junto al logo en la primera lámina.

### Recetas

- **Carrusel de valor (7 láminas):** `portada` → `lista` (dolores) → `texto` → `tarjetas` (técnicas) → `cintas` → `cita` → `cierre` "COMENTA CAMBIO".
- **Frase del día:** una sola lámina `cita` en `cuadrado`, con `titulo` vacío.
- **Flyer de clase en vivo:** formato `historia`. Una `portada` con fecha y hora en el `sub`, una `lista` con lo que aprenderán y un `cierre` con el botón "RESERVA TU LUGAR".

## Fotos de Arturo

- Usa siempre fotos reales que Arturo te dé. Guárdalas en la carpeta `fotos/` del proyecto.
- Nunca generes ni alteres su cara con IA.
- Para quitar el fondo: `pip install rembg` y luego `rembg i foto.jpg foto_sin_fondo.png`.

## Antes de entregar

Muestra las imágenes a Arturo. Para publicar, usa `vepc-redes`.
