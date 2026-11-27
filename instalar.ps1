# Instala las skills VEPC en Claude Code (Windows). Uso: irm https://raw.githubusercontent.com/goldminer-btc/vepc-claude-kit/main/instalar.ps1 | iex
$dest = Join-Path $HOME ".claude\skills"; $tmp = Join-Path $env:TEMP "vepc-claude-kit"
if (Test-Path $tmp) { Remove-Item $tmp -Recurse -Force }
git clone --depth 1 https://github.com/goldminer-btc/vepc-claude-kit $tmp
New-Item -ItemType Directory -Force $dest | Out-Null
Get-ChildItem (Join-Path $tmp "skills") -Directory | ForEach-Object { Copy-Item $_.FullName (Join-Path $dest $_.Name) -Recurse -Force; Write-Host "OK  $($_.Name)" }
Write-Host "Listo. Abre Claude y escribe: Usa la skill vepc-inicio para configurar todo."
