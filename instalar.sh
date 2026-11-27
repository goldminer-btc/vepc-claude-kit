#!/usr/bin/env bash
# Instala las skills VEPC en Claude Code (Mac/Linux). Uso: curl -fsSL https://raw.githubusercontent.com/goldminer-btc/vepc-claude-kit/main/instalar.sh | bash
set -e; DEST="$HOME/.claude/skills"; TMP="$(mktemp -d)"
git clone --depth 1 https://github.com/goldminer-btc/vepc-claude-kit "$TMP/kit"
mkdir -p "$DEST"; for d in "$TMP"/kit/skills/*/; do cp -R "$d" "$DEST/"; echo "OK  $(basename "$d")"; done
echo "Listo. Abre Claude y escribe: Usa la skill vepc-inicio para configurar todo."
