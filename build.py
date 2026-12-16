"""Arma la presentación de la defensa.

Base: la presentación de la predefensa (src/head.html, src/slides/*.html, src/tail.html)
con los estilos añadidos en src/extra.css.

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

head = (SRC / "head.html").read_text(encoding="utf-8")
head = head.replace("__EXTRA__", (SRC / "extra.css").read_text(encoding="utf-8"))
slides = "".join(p.read_text(encoding="utf-8") for p in sorted((SRC / "slides").glob("*.html")))
tail = (SRC / "tail.html").read_text(encoding="utf-8")
page = head + slides + tail

# Comprobaciones: enlaces internos y suma de tiempos
titles = re.findall(r'<section class="slide[^"]*" data-title="([^"]*)"', slides)
times = re.findall(r'class="notes" data-time="([^"]*)"', slides)
assert len(titles) == len(times), (len(titles), len(times))
def resolve(m: re.Match) -> str:
    title = m.group(1)
    assert title in titles, f"data-go a una diapositiva inexistente: {title}"
    return f'data-go="{titles.index(title) + 1}"'


slides = re.sub(r'data-go="@([^"]+)"', resolve, slides)
assert 'data-go="@' not in slides
page = head + slides + tail
total = 0
for t in times:
    m = re.match(r"(\d+):(\d\d)$", t)
    total += int(m.group(1)) * 60 + int(m.group(2)) if m else 0
for i, (ti, tm) in enumerate(zip(titles, times), 1):
    print(f"{i:2d}  {tm:>5}  {ti}")
print(f"Diapositivas: {len(titles)} · tiempo planificado {total // 60}:{total % 60:02d}")

(ROOT / "dev.html").write_text(page, encoding="utf-8")

cache: dict[str, str] = {}


def inline(match: re.Match) -> str:
    rel = match.group(0)
    if rel not in cache:
        path = ROOT / rel
        mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
        cache[rel] = f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode("ascii")
    return cache[rel]


standalone = re.sub(r"assets/(?:img|old)/[A-Za-z0-9_\-.]+", inline, page)
(ROOT / "Presentacion_Defensa.html").write_text(standalone, encoding="utf-8")
size = (ROOT / "Presentacion_Defensa.html").stat().st_size
print(f"Presentacion_Defensa.html: {size / 1e6:.1f} MB · {len(cache)} imágenes incrustadas")
