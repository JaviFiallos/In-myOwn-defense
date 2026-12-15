"""Arma la presentación de la defensa.

Genera dos archivos:
  dev.html                    referencia las imágenes en assets/ (para editar y revisar)
  Presentacion_Defensa.html   un solo archivo con todo incrustado (el que se lleva a la defensa)

Uso: python3 build.py
"""
import base64
import mimetypes
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"

css = (SRC / "deck.css").read_text(encoding="utf-8")
slides = (SRC / "slides.html").read_text(encoding="utf-8")
js = (SRC / "deck.js").read_text(encoding="utf-8")

page = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Defensa · Sistema centralizado con agente conversacional · Bellidental</title>
<style>
{css}
</style>
</head>
<body>
<div id="deck">
{slides}
</div>
<div id="zoom"><img alt=""></div>
<div id="menu"></div>
<div id="notesbox"></div>
<div id="black" style="position:fixed;inset:0;background:#000;z-index:60;display:none"></div>
<script>
{js}
</script>
</body>
</html>
"""

(ROOT / "dev.html").write_text(page, encoding="utf-8")

cache: dict[str, str] = {}


def inline(match: re.Match) -> str:
    rel = match.group(0)
    if rel not in cache:
        path = ROOT / rel
        mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
        cache[rel] = f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode("ascii")
    return cache[rel]


standalone = re.sub(r"assets/img/[A-Za-z0-9_\-.]+", inline, page)
out = ROOT / "Presentacion_Defensa.html"
out.write_text(standalone, encoding="utf-8")
print(f"{out.name}: {out.stat().st_size / 1_048_576:.1f} MB · {len(cache)} imágenes incrustadas")
