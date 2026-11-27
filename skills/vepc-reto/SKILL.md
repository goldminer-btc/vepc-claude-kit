---
name: vepc-reto
description: Crea y opera el "Reto 5 días sin estrés" de Arturo Arellano (VEPC), el regalo gratuito que recibe quien comenta CAMBIO. Incluye guiones de cada día, mensajes de WhatsApp, PDF de bienvenida, video de cada día y la invitación final a la Cinta Blanca o a una clase en vivo. Úsala cuando pidan "arma el reto", "el regalo", "lead magnet" o "qué le mando a quien comenta".
---

# Reto 5 días sin estrés

Es el puente entre el contenido gratis y la compra. Cada día dura de 5 a 7 minutos, tiene una técnica y una pequeña victoria. Lee `vepc-marca` para la voz y las reglas: es una herramienta de bienestar, no un tratamiento.

## Estructura

| Día | Nombre | Técnica | Victoria |
|---|---|---|---|
| 1 | Rompe el patrón | Sacudir el cuerpo + "¡Cambio!" ×3 | "Puedo cambiar cómo me siento" |
| 2 | Respira tu estado | Respiración 4-2-4, 3 rondas | Bajar el estrés a voluntad |
| 3 | Tu cara le habla a tu cerebro | Sonrisa + cejas + postura de poder | Subir la energía en 30 s |
| 4 | El poder del enfoque | Cambiar la pregunta: de "¿por qué a mí?" a "¿qué haría el amor?" | Salir de la reacción |
| 5 | Tu nuevo ser | Ancla de estado: gesto + palabra + recuerdo | Llevar el cambio a la vida diaria |

**Cierre del día 5:**

> Esto fue solo el inicio. La Cinta Blanca es el siguiente paso.

- Enlace a la Cinta Blanca.
- O invitación a una clase en vivo de 8 lugares.

## Qué producir

1. **5 videos cortos** (60 a 90 s), uno por día, con `vepc-video`. Lo ideal es que Arturo grabe a cámara y el generador ponga intro, subtítulos y cierre.
2. **5 mensajes de WhatsApp** (de `vepc-whatsapp`). Cada uno lleva saludo con nombre, enlace al video del día, una pregunta para responder y la cita del día.
3. **PDF de bienvenida** de 2 o 3 páginas con identidad VEPC:
   - qué es el reto;
   - calendario;
   - las 5 técnicas en una tabla;
   - foto real de Arturo.

   Créalo en HTML con los colores y la fuente de `vepc-marca` y conviértelo a PDF. Por ejemplo, abre el HTML en Chrome y usa Imprimir → Guardar como PDF, o usa una librería de Python.
4. **Página o enlace de entrega.** Los 5 videos pueden ir como no listados en YouTube, en una lista de difusión de WhatsApp o en el sitio viveelpoderdelcambio. La opción más simple es la lista de difusión con un mensaje por día.
5. **Seguimiento:** registra en `contactos.csv` en qué día va cada persona y quién respondió. Quien responde más de dos días es un lead caliente: avísale a Arturo para una conversación personal.

## Antes de lanzar

- Arturo aprueba los 5 guiones y graba los videos.
- Haz una prueba completa enviándote el reto a ti mismo: los mensajes, los enlaces y el PDF.
- Luego activa el llamado "Comenta CAMBIO" en los videos (ver `vepc-redes`).
