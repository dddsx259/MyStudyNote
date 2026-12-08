import re
import sys
import fitz

SRC = "/Users/dddsx259/work/My Study Notes/HKU COMP3230 Principles of operating systems/assignment/PS03-Dai Yuxuan-3036292116.md"
OUT = "/Users/dddsx259/work/My Study Notes/HKU COMP3230 Principles of operating systems/assignment/PS03-Dai Yuxuan-3036292116.pdf"
BREAK_BEFORE = {"Question 2"}
FONTDIR = "/Users/dddsx259/miniconda3/lib/python3.13/site-packages/matplotlib/mpl-data/fonts/ttf"

text = open(SRC, encoding="utf-8").read().replace("\u00a0", " ")


def inline(s: str) -> str:
    s = (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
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
        label = lines[0][4:]
        brk = '<div style="page-break-before: always"></div>' if label in BREAK_BEFORE else ""
        body.append(brk + f"<h3>{inline(label)}</h3>")
    elif lines[0].startswith("## "):
        label = lines[0][3:]
        brk = '<div style="page-break-before: always"></div>' if label in BREAK_BEFORE else ""
        body.append(brk + f"<h2>{inline(label)}</h2>")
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

html = """<html><head><meta charset="utf-8"><style>
@font-face {font-family: body; src: url(STIXGeneral.ttf);}
@font-face {font-family: body; src: url(STIXGeneralBol.ttf); font-weight: bold;}
@font-face {font-family: body; src: url(STIXGeneralItalic.ttf); font-style: italic;}
@font-face {font-family: body; src: url(STIXGeneralBolIta.ttf); font-weight: bold; font-style: italic;}
@font-face {font-family: mono; src: url(DejaVuSansMono.ttf);}
body {font-family: body; font-size: 10.4pt; line-height: 1.45; color: #111111;}
h1 {font-size: 16pt; margin: 0 0 3pt 0;}
h2 {font-size: 12.2pt; margin: 14pt 0 5pt 0; padding-bottom: 2pt; border-bottom: 0.6pt solid #999999;}
h3 {font-size: 10.5pt; margin: 10pt 0 3pt 0; color: #111111;}
p {margin: 0 0 5pt 0; text-align: left; orphans: 3; widows: 3;}
sup {font-size: 62%;}
.nw {white-space: nowrap;}
li {margin: 0 0 3pt 0;}
ol, ul {margin: 0 0 6pt 0; padding-left: 20pt;}
code {font-family: mono; font-size: 9pt;}
</style></head><body>
""" + "\n".join(body) + "</body></html>"

open(SRC.replace(".md", ".build.html"), "w", encoding="utf-8").write(html)

story = fitz.Story(html=html, archive=fitz.Archive(FONTDIR))
w, h = fitz.paper_size("a4")
writer = fitz.DocumentWriter(OUT)
mb = fitz.Rect(0, 0, w, h)
more = 1
while more:
    dev = writer.begin_page(mb)
    more, _ = story.place(fitz.Rect(56, 52, w - 56, h - 58))
    story.draw(dev)
    writer.end_page()
writer.close()

doc = fitz.open(OUT)
n = doc.page_count
for i, page in enumerate(doc):
    label = f"{i + 1} / {n}"
    tw = fitz.get_text_length(label, fontname="helv", fontsize=8)
    page.insert_text((w / 2 - tw / 2, h - 34), label, fontname="helv", fontsize=8, color=(0.45, 0.45, 0.45))
doc.set_metadata({"title": "COMP3230 Problem Set #3 — Dai Yuxuan 3036292116",
                  "author": "Dai Yuxuan", "subject": "COMP3230 Problem Set 3"})
doc.saveIncr()
print("pages:", n)
