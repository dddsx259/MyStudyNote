import re
import itertools
import fitz

SRC = "/Users/dddsx259/work/My Study Notes/HKU COMP3230 Principles of operating systems/assignment/PS03-Dai Yuxuan-3036292116.md"
FONTDIR = "/Users/dddsx259/miniconda3/lib/python3.13/site-packages/matplotlib/mpl-data/fonts/ttf"
CAND = "/Users/dddsx259/work/My Study Notes/cache/ps3build/cand.pdf"

text = open(SRC, encoding="utf-8").read().replace("\u00a0", " ")


def inline(s: str) -> str:
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<i>\1</i>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    s = re.sub(r"([A-Za-z0-9]+)\^(\d+)", r"\1<sup>\2</sup>", s)
    s = re.sub(r"A\[([ij])\]\[([ij])\]", r'<span class="nw">A[\1][\2]</span>', s)
    return s


blocks = [b.strip() for b in re.split(r"\n\s*\n", text) if b.strip()]
body = []
for b in blocks:
    lines = [l.rstrip() for l in b.split("\n")]
    if lines[0].startswith("### "):
        body.append(f"<h3>{inline(lines[0][4:])}</h3>")
    elif lines[0].startswith("## "):
        body.append(f"<h2>{inline(lines[0][3:])}</h2>")
    elif lines[0].startswith("# "):
        body.append(f"<h1>{inline(lines[0][2:])}</h1>")
    elif re.match(r"^\d+\.\s", lines[0]):
        items = [re.sub(r"^\d+\.\s+", "", l) for l in lines]
        body.append("<ol>" + "".join(f"<li>{inline(i)}</li>" for i in items) + "</ol>")
    elif lines[0].startswith("- "):
        items = [l[2:] for l in lines]
        body.append("<ul>" + "".join(f"<li>{inline(i)}</li>" for i in items) + "</ul>")
    else:
        body.append("<p>" + inline(" ".join(lines)) + "</p>")

TEMPLATE = """<html><head><meta charset="utf-8"><style>
@font-face {{font-family: body; src: url(STIXGeneral.ttf);}}
@font-face {{font-family: body; src: url(STIXGeneralBol.ttf); font-weight: bold;}}
@font-face {{font-family: body; src: url(STIXGeneralItalic.ttf); font-style: italic;}}
@font-face {{font-family: body; src: url(STIXGeneralBolIta.ttf); font-weight: bold; font-style: italic;}}
@font-face {{font-family: mono; src: url(DejaVuSansMono.ttf);}}
body {{font-family: body; font-size: {fs}pt; line-height: {lh}; color: #111111;}}
h1 {{font-size: 16pt; margin: 0 0 3pt 0;}}
h2 {{font-size: 12.2pt; margin: {h2m}pt 0 5pt 0; padding-bottom: 2pt; border-bottom: 0.6pt solid #999999;}}
h3 {{font-size: {fs}hpt; margin: {h3m}pt 0 3pt 0;}}
p {{margin: 0 0 {pm}pt 0; text-align: left;}}
li {{margin: 0 0 3pt 0;}}
ol, ul {{margin: 0 0 6pt 0; padding-left: 20pt;}}
code {{font-family: mono; font-size: 9pt;}}
sup {{font-size: 62%;}}
.nw {{white-space: nowrap;}}
</style></head><body>
"""

def build(html, path):
    doc = fitz.open()
    story = fitz.Story(html=html, archive=fitz.Archive(FONTDIR))
    w, h = fitz.paper_size("a4")
    writer = fitz.DocumentWriter(path)
    mb = fitz.Rect(0, 0, w, h)
    more = 1
    while more:
        dev = writer.begin_page(mb)
        more, _ = story.place(fitz.Rect(56, 52, w - 56, h - 58))
        story.draw(dev)
        writer.end_page()
    writer.close()

def first_lines(path):
    d = fitz.open(path)
    out = []
    for p in d:
        t = p.get_text().strip().split("\n")
        out.append((len(t[0]) if t else 0, t[0] if t else ""))
    return out

best = None
for fs, lh, h2m, h3m, pm in itertools.product(
        [10.2, 10.3, 10.4, 10.5, 10.6, 10.7],
        [1.42, 1.45, 1.48, 1.50],
        [14, 16, 18],
        [9, 10, 11],
        [5, 6]):
    css = dict(fs=fs, lh=lh, h2m=h2m, h3m=h3m, pm=pm)
    html = TEMPLATE.format(**css) + "\n".join(body) + "</body></html>"
    try:
        build(html, CAND)
    except Exception:
        continue
    fl = first_lines(CAND)
    n = len(fl)
    if n != 4:
        continue
    penalty = sum(25 if c < 25 else 0 for c, _ in fl[1:])
    d = fitz.open(CAND)
    last_fill = d[-1].get_text("blocks")
    bottom = max((b[3] for b in last_fill), default=0)
    penalty += 0 if bottom > 300 else 30
    score = (penalty, abs(bottom - 700))
    if best is None or score < best[0]:
        best = (score, css, fl, bottom)

print(best)
