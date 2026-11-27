---
name: vepc-chatgpt-imagen
description: Genera imágenes en ChatGPT desde el navegador de Arturo Arellano, subiendo el logo VEPC y las referencias de diseño para que respete la identidad (azul marino, amarillo, Poppins) - portadas, posts, flyers, fondos, escenas, miniaturas de YouTube. Úsala cuando pidan "hazlo en ChatGPT", "genera una imagen con IA", "una imagen más creativa" o "una portada con mi foto".
---

# Imágenes con ChatGPT (por el navegador)

Usa la cuenta de ChatGPT de Arturo (Plus o superior para generar imágenes sin límite estricto). Claude la controla con Claude in Chrome (ver `vepc-navegador`). Lee `vepc-marca` antes de escribir el prompt.

## Archivos de referencia (en la skill `vepc-marca`)

- `assets/logo-vepc.jpg`: el logo. Súbelo **siempre**.
- `assets/referencias/01-portada.jpg`, `02-lista.jpg`, `06-cintas.jpg`, `10-cierre.jpg`: el estilo oficial de los carruseles. Sube 1 o 2 según la pieza.
- Fotos reales de Arturo, si la pieza lleva su cara. Están en la carpeta `fotos/` del proyecto y se suben tal cual.

## Pasos

1. Abre una pestaña nueva en **chatgpt.com**. Si no hay sesión, pide a Arturo que entre.
2. Empieza un **chat nuevo**, para que no se mezcle con conversaciones anteriores.
3. **Sube las referencias:**
   - haz clic en el botón **+** o en el clip, junto al cuadro de mensaje;
   - entrega los archivos con la herramienta de subir archivo de la extensión al `input type="file"` de la página (búscalo con `find` o `read_page`);
   - espera a que aparezcan las miniaturas.
4. **Pega el prompt** (plantilla abajo) y envía.
5. Espera la imagen: tarda de 30 segundos a 2 minutos. Toma una captura cada 20 a 30 segundos hasta que termine.
6. **Revisa** con una captura ampliada:
   - que el texto esté bien escrito en español, con acentos y ñ;
   - que el logo no esté deformado;
   - que los colores sean los de la marca.

   Si algo falla, pide la corrección en el mismo chat ("corrige la palabra X", "usa exactamente el logo adjunto, sin redibujarlo"). Máximo 3 intentos; después muestra a Arturo lo que hay.
7. **Descarga:** abre la imagen y usa el botón de descarga. Queda en Descargas; muévela a `imagenes/` del proyecto con un nombre claro (`AAAA-MM-DD-tema.png`).
8. Si el texto no salió perfecto, genera la imagen **sin texto** y pon el texto con el generador de `vepc-imagenes`, que es exacto.

## Plantilla de prompt

```
Crea una imagen [cuadrada 1:1 / vertical 4:5 / vertical 9:16] para Instagram de "Vive el Poder del Cambio" (VEPC), del maestro en PNL Arturo Arellano.

ESTILO: copia el estilo de las imágenes de referencia adjuntas: fondo azul marino #233262 con degradado suave a #18244A, círculos finos decorativos, tipografía Poppins Bold blanca con palabras clave en amarillo #E9CA00, mucho espacio libre, diseño limpio y premium.
LOGO: usa EXACTAMENTE el logo adjunto (espiral oro y plata), pequeño arriba a la izquierda. No lo redibujes ni cambies sus colores.
TEXTO (escríbelo exacto, en español, con acentos):
- Título: "[título]" — resalta en amarillo: "[palabras]"
- Subtítulo: "[subtítulo]"
[- Botón amarillo: "[texto del botón]"]
ELEMENTO VISUAL: [describe: una escena simbólica / la foto adjunta de Arturo dentro de un círculo con aro amarillo / íconos simples]
No agregues texto extra, marcas de agua ni otros logos.
```

## Ideas que salen mejor con IA que con plantilla

- **Miniatura de YouTube** (16:9): foto real de Arturo con expresión intensa, título de 3 a 4 palabras en amarillo y una escena de fondo relacionada con el tema.
- **Escenas simbólicas:** una persona saliendo de una tormenta azul hacia una luz dorada (ansiedad); dos manos y cintas doradas entrelazadas (La Fórmula para el Amor); una escalera de cintas de colores hacia la luz (ruta de cintas).
- **Flyer de evento** con fecha, hora y foto de Arturo.

## Reglas

- **No generar la cara de Arturo con IA.** Si la pieza lleva a Arturo, sube su foto real y pide que se use sin cambiar sus rasgos. Si ChatGPT altera la cara, descarta esa imagen.
- No imitar marcas ni personas reales (Tony Robbins, etc.) en las imágenes.
- Nada se publica sin aprobación de Arturo (ver `vepc-redes`).
