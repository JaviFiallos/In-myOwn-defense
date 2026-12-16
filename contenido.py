"""Actualiza contenido_completo_presentaci_n_defensa.md con la presentación actual.

El contenido visible de cada diapositiva se mantiene a mano en el .md (se busca por el título).
Este script ordena y numera las secciones como en src/slides, quita las diapositivas que ya no
existen y regenera las notas del presentador desde el HTML, para que nunca queden desfasadas.
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MD = ROOT / "contenido_completo_presentaci_n_defensa.md"


def clean(x: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", x))).strip()


text = MD.read_text(encoding="utf-8")
head, *parts = re.split(r"^## Diapositiva \d+: ", text, flags=re.M)
visible = {}
for part in parts:
    title, body = part.split("\n", 1)
    body = re.split(r"^\*\*Notas del presentador", body, flags=re.M)[0]
    visible[title.strip()] = body.strip("\n").rstrip("-\n ").rstrip()

out = [head.rstrip() + "\n"]
missing = []
for i, p in enumerate(sorted((ROOT / "src" / "slides").glob("*.html")), 1):
    s = p.read_text(encoding="utf-8")
    title = html.unescape(re.search(r'data-title="([^"]*)"', s).group(1))
    if title not in visible:
        missing.append(title)
        continue
    n = re.search(r'<div class="notes"(?: data-time="([^"]*)")?>(.*?)</div>\s*</section>', s, re.S)
    t, body = n.group(1), n.group(2)
    paras = [clean(x) for x in re.findall(r"<p>(.*?)</p>", body, re.S)]
    bullets = [clean(x) for x in re.findall(r"<li>(.*?)</li>", body, re.S)]
    notes = "\n".join([f"> {x}" for x in paras] + [f"> * {x}" for x in bullets])
    label = f"**Notas del presentador ({t}):**" if t and re.match(r"\d+:\d\d$", t) else "**Notas del presentador:**"
    out.append(f"## Diapositiva {i}: {title}\n{visible[title]}\n\n{label}\n{notes}\n\n---\n")

if missing:
    sys.exit("Faltan en el .md (añada su contenido visible): " + ", ".join(missing))
MD.write_text("\n".join(out).rstrip("-\n ") + "\n", encoding="utf-8")
print(f"{MD.name}: {len(out) - 1} diapositivas")
