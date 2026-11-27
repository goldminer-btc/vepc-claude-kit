<p align="center"><img src="skills/vepc-marca/assets/logo-vepc.jpg" width="160" alt="Logo VEPC"></p>

# Kit VEPC para Claude

Habilidades (*skills*) para que Claude trabaje como el equipo de contenido de **Arturo Arellano, Vive el Poder del Cambio**:

- escribe copies;
- crea videos verticales e imágenes con la identidad VEPC;
- maneja las redes y WhatsApp desde el navegador, siempre con aprobación de Arturo;
- arma la estrategia semanal y el Reto 5 días sin estrés.

| Skill | Qué hace |
|---|---|
| `vepc-inicio` | Configura todo la primera vez y explica qué pedir |
| `vepc-marca` | Voz, colores, logo y reglas de Arturo (base de todas) |
| `vepc-copy` | Ganchos, guiones, pies de foto, carruseles, correos, anuncios |
| `vepc-video` | Reels/TikTok 9:16 "Haz esto conmigo", cortes de lives, subtítulos |
| `vepc-imagenes` | Carruseles, frases, portadas y flyers con el diseño oficial VEPC |
| `vepc-chatgpt-imagen` | Genera imágenes en ChatGPT por el navegador, subiendo el logo y las referencias |
| `vepc-navegador` | Conecta Claude in Chrome con Claude Code y controla el navegador |
| `vepc-redes` | Publicar, programar, comentarios y métricas con Claude in Chrome |
| `vepc-whatsapp` | Mensajes y archivos por WhatsApp Web a quien lo pidió |
| `vepc-estrategia` | Embudo, plan semanal y revisión de resultados |
| `vepc-reto` | El Reto 5 días sin estrés (regalo de "Comenta CAMBIO") |

## Instalar

**Todo de una vez** (kit VEPC + 102 skills extra de video, copy, anuncios, documentos y tendencias, ver [SKILLS-EXTRA.md](SKILLS-EXTRA.md)), pega esto en Claude Code:

```
Instala todo el kit VEPC: en Windows ejecuta irm https://raw.githubusercontent.com/goldminer-btc/vepc-claude-kit/main/instalar-todo.ps1 | iex (en Mac: curl -fsSL https://raw.githubusercontent.com/goldminer-btc/vepc-claude-kit/main/instalar-todo.sh | bash). Instala Node.js, Python y ffmpeg si faltan, pidiéndome permiso. Luego usa la skill vepc-inicio.
```

O solo el kit VEPC, por uno de estos caminos:

### A. Pídeselo a Claude (Claude Code, en la app de escritorio o la terminal)

Pega este mensaje:

```
Instala el kit VEPC: clona https://github.com/goldminer-btc/vepc-claude-kit y copia cada carpeta de skills/ a ~/.claude/skills/. Después usa la skill vepc-inicio para configurar todo.
```

### B. Como plugin de Claude Code

```
/plugin marketplace add goldminer-btc/vepc-claude-kit
/plugin install vepc@vepc-claude-kit
```

### C. Con un comando

- **Windows (PowerShell):**

  ```
  irm https://raw.githubusercontent.com/goldminer-btc/vepc-claude-kit/main/instalar.ps1 | iex
  ```

- **Mac/Linux:**

  ```
  curl -fsSL https://raw.githubusercontent.com/goldminer-btc/vepc-claude-kit/main/instalar.sh | bash
  ```

## Requisitos

- Claude Pro o Max, con Claude Code: la pestaña Code de la app de escritorio o la terminal.
- Python 3.10 o superior y ffmpeg. La skill `vepc-inicio` los revisa y los instala.
- Node.js, para instalar las skills extra.
- Para controlar el navegador (redes, WhatsApp, ChatGPT), la extensión [Claude in Chrome](https://claude.ai/chrome) conectada a Claude Code (`claude --chrome` o `/chrome`), con las sesiones abiertas por Arturo.

## Seguridad

- Claude nunca escribe contraseñas.
- Claude nunca publica ni envía nada sin aprobación.
- Claude solo envía mensajes a personas que lo pidieron.

---

Hecho por Crystal Labs para Arturo Arellano. La fuente Montserrat (SIL Open Font License) se descarga de Google Fonts al primer uso.
