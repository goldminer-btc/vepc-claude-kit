---
name: vepc-redes
description: Maneja las redes sociales de Arturo Arellano desde el navegador con Claude in Chrome - publicar o programar Reels, carruseles y posts en Instagram, Facebook, TikTok, YouTube y LinkedIn; responder comentarios y mensajes; enviar el enlace a quien comenta la palabra clave; revisar métricas. Úsala cuando pidan "publica esto", "programa la semana", "responde los comentarios", "revisa mis mensajes" o "cómo van mis redes".
---

# Redes sociales VEPC (control del navegador)

Claude maneja las redes **dentro del Chrome de Arturo**, con sus sesiones ya abiertas, usando la extensión **Claude in Chrome**. Claude nunca escribe ni pide contraseñas: Arturo inicia sesión él mismo en cada red.

## Preparación (una vez)

1. Instalar la extensión Claude in Chrome (claude.ai/chrome) y conectarla a esta cuenta de Claude.
2. Arturo inicia sesión en Chrome en:
   - Meta Business Suite (business.facebook.com), que maneja Instagram y Facebook juntos;
   - TikTok Studio (tiktok.com/tiktokstudio);
   - YouTube Studio (studio.youtube.com);
   - LinkedIn.
3. Arturo da permiso a la extensión para esos sitios cuando se lo pida.

## Regla de oro: nada sale sin aprobación

Antes de **publicar, programar, enviar un mensaje, responder un comentario o borrar algo**, muestra a Arturo exactamente qué va a salir y espera un "sí":

- el archivo;
- el texto completo;
- la red;
- la fecha y la hora.

Una aprobación vale para lo que se mostró, no para todo lo que venga después. Si Arturo aprueba un lote ("programa estos 7 posts"), muéstrale la tabla completa del lote antes.

## Publicar o programar

**Instagram + Facebook** (recomendado: Meta Business Suite → Planificador):

1. Abre una pestaña nueva en business.facebook.com y ve a Crear publicación o Crear reel.
2. Sube el archivo. Para subir archivos del computador usa la herramienta de subir archivo de la extensión. Si no hay campo visible, haz clic en "Agregar foto/video".
3. Pega el pie de foto (de `vepc-copy`) y marca Instagram y Facebook.
4. Elige "Programar" con la fecha y hora aprobadas. Horarios que suelen funcionar en México: 7:00–8:00, 13:00–14:00 y 20:00–21:00.
5. Toma una captura de la confirmación y repórtala.

**TikTok:** en TikTok Studio, Subir video. Agrega descripción con 3 a 5 hashtags, portada y programación. TikTok permite programar hasta 10 días antes.

**YouTube Shorts:** en YouTube Studio, Crear y luego Subir. Agrega título (40 caracteres o menos, con el gancho) y descripción con el enlace. Programa o publica.

**LinkedIn:** un post de texto con reflexión profesional (liderazgo emocional, estrés laboral) y video o carrusel en PDF.

## Comentarios y la palabra clave (embudo)

El llamado de los videos es "Comenta CAMBIO". El flujo:

1. Revisa los comentarios nuevos de los últimos posts. En Meta Business Suite están en la Bandeja de entrada → Comentarios.
2. Haz una lista para Arturo:
   - quién comentó la palabra clave;
   - preguntas;
   - comentarios negativos;
   - casos delicados (ver `vepc-marca`, regla 2).
3. Con su aprobación:
   - responde en público con "¡Te lo envío por mensaje, [nombre]!";
   - envía por mensaje directo el enlace del regalo (el Reto, ver `vepc-reto`);
   - envía solo a quien comentó, porque esa persona lo pidió.
4. Registra cada envío en `contactos.csv` (fecha, red, nombre, usuario, qué se envió) para no repetir.

**Para automatizar a escala:** Meta permite respuestas automáticas oficiales por palabra clave (Business Suite → Automatizaciones, o herramientas como ManyChat). Configúralo con Arturo en lugar de enviar cientos de mensajes a mano desde el navegador.

## Límites para no perder las cuentas

- Máximo unos 20 a 30 mensajes directos por hora desde el navegador, con pausas naturales.
- Nunca envíes mensajes a personas que no escribieron, comentaron o pidieron algo. Nada de mensajes en frío masivos.
- No sigas ni dejes de seguir cuentas en masa. No compres seguidores ni uses bots de interacción.
- Si una red muestra un aviso de actividad inusual o un CAPTCHA, detente y avisa a Arturo. Claude no resuelve CAPTCHAs.

## Métricas (cada lunes)

En Meta Business Suite → Estadísticas, TikTok Studio → Analíticas y YouTube Studio → Estadísticas, junta para los últimos 7 días:

- alcance y visualizaciones por pieza;
- retención (porcentaje visto) y guardados y compartidos;
- comentarios con la palabra clave, que equivalen a leads;
- seguidores nuevos.

Entrega una tabla con las 3 mejores y las 3 peores piezas. Explica por qué crees que funcionaron (gancho, tema, duración) y qué repetir la próxima semana. Guarda el informe en `informes/AAAA-MM-DD.md`.
