---
name: vepc-whatsapp
description: Envía mensajes, audios, PDFs y videos por WhatsApp Web en nombre de Arturo Arellano (VEPC) a contactos que lo pidieron - entrega del reto, recordatorios de clases en vivo, seguimiento de alumnos, mensajes a grupos. Úsala cuando pidan "manda esto por WhatsApp", "avisa al grupo", "recuérdales la clase" o "envíale el PDF".
---

# WhatsApp VEPC (WhatsApp Web con Claude in Chrome)

## Preparación

- Arturo abre web.whatsapp.com en Chrome y escanea el código QR con su teléfono. Claude no hace esto.
- La extensión Claude in Chrome debe tener permiso para web.whatsapp.com.
- Recomendado: usar **WhatsApp Business** (gratis). Da etiquetas, respuestas rápidas, catálogo y mensaje de bienvenida automático.

## Reglas

1. **Solo a quien lo pidió:** personas que escribieron, comentaron la palabra clave, se inscribieron o son alumnos. Nada de listas compradas ni mensajes en frío.
2. **Aprobación antes de enviar:** muestra a Arturo el destinatario, el texto completo y el archivo, y espera un "sí".
3. Para avisos a muchos alumnos usa **listas de difusión** o una **comunidad o canal**, no 100 chats uno por uno. La difusión solo llega a quien guardó el número de Arturo, y eso es lo correcto.
4. Ritmo humano: unos 20 chats individuales por hora como máximo, con pausas. Si WhatsApp muestra un aviso, detente.
5. Registra cada envío en `contactos.csv` (fecha, nombre, número, qué se envió).

## Enviar un mensaje

1. Busca el chat en el buscador de la izquierda por nombre o número.
2. Abre el chat y escribe el mensaje. Usa Mayús+Enter para saltos de línea dentro del mensaje.
3. Toma una captura y muéstrala a Arturo. Si la aprueba, presiona Enviar.

## Enviar un archivo (PDF, video, imagen)

1. En el chat, haz clic en el botón **+** (adjuntar) y elige **Documento**, o **Fotos y videos** para que se vea como video.
2. Si se abre el selector de archivos del sistema operativo, la extensión no puede controlarlo. Usa la herramienta de subir archivo de Claude in Chrome sobre el `input type="file"` de la página. Para eso:
   - con `javascript_tool`, identifica el input que WhatsApp crea al hacer clic en Documento;
   - con `file_upload`, entrega el archivo a ese input.
3. Agrega un pie al archivo si hace falta y envía tras la aprobación.

## Plantillas (voz de Arturo, cortas)

**Entrega del regalo:**

> ¡Hola, [nombre]! Soy Arturo. Gracias por comentar CAMBIO 🙌
> Aquí tienes el Reto 5 días sin estrés: [enlace]
> Empieza hoy, son 5 minutos. Mañana te pregunto cómo te fue.

**Seguimiento del día 2:**

> [nombre], ¿cómo te sentiste después del día 1? Cuéntame con una palabra. Hoy vamos con la respiración que cambia tu estado en 30 segundos.

**Invitación a la clase en vivo (grupo pequeño):**

> [nombre], este jueves a las 8 p.m. (CDMX) hago una clase en vivo con solo 8 lugares. Vamos a trabajar tu caso en directo. ¿Te aparto un lugar?

**Recordatorio:**

> ¡Hoy es la clase! 8 p.m. CDMX. Aquí el enlace: [enlace]. Llega 5 minutos antes, con agua y un lugar donde puedas ponerte de pie.
