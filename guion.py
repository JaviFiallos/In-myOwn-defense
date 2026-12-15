"""Genera Guion_Defensa.md a partir de las notas del orador de cada diapositiva."""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
out = ["# Guion de la defensa", "",
       "Generado desde las notas del orador (`python3 guion.py`). Lo que se dice va en párrafos; las viñetas son apoyo para preguntas y no se leen.", ""]
total = words_total = 0
rows = []
for p in sorted((ROOT / "src" / "slides").glob("*.html")):
    s = p.read_text(encoding="utf-8")
    title = re.search(r'data-title="([^"]*)"', s).group(1)
    n = re.search(r'<div class="notes" data-time="([^"]*)">(.*?)</div>\s*</section>', s, re.S)
    t, body = n.group(1), n.group(2)
    paras = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", x))).strip() for x in re.findall(r"<p>(.*?)</p>", body, re.S)]
    bullets = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", x))).strip() for x in re.findall(r"<li>(.*?)</li>", body, re.S)]
    w = sum(len(re.sub(r"\[[^\]]*\]", "", x).split()) for x in paras)
    m = re.match(r"(\d+):(\d\d)$", t); sec = int(m.group(1)) * 60 + int(m.group(2)) if m else 0
    total += sec; words_total += w
    rows.append((len(rows) + 1, title, t, w, sec))
    out += [f"## {len(rows)}. {title} · ⏱ {t} · acumulado {total // 60}:{total % 60:02d}", ""] + [x + "\n" for x in paras]
    if bullets:
        out += ["> " + "\n> ".join("- " + b for b in bullets), ""]
out[3:3] = [f"**Tiempo planificado: {total // 60}:{total % 60:02d}** · {words_total} palabras habladas (≈ {words_total / (total / 60):.0f} palabras por minuto). Límite de la rúbrica: 20:00.", ""]
(ROOT / "Guion_Defensa.md").write_text("\n".join(out), encoding="utf-8")
for i, ti, t, w, sec in rows:
    rate = w / (sec / 60) if sec else 0
    print(f"{i:2d} {t:>5} {w:4d} pal {rate:4.0f} ppm {'  << rápido' if rate > 150 else ''} {ti}")
print(total, words_total)
