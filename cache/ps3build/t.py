import fitz, os
FONTDIR="/Users/dddsx259/miniconda3/lib/python3.13/site-packages/matplotlib/mpl-data/fonts/ttf"
html = """
<html><head><style>
@font-face {font-family: body; src: url(STIXGeneral.ttf);}
@font-face {font-family: body; src: url(STIXGeneralBol.ttf); font-weight: bold;}
@font-face {font-family: mono; src: url(DejaVuSansMono.ttf);}
body {font-family: body; font-size: 10.5pt; line-height: 1.45; color:#111;}
h1 {font-size: 15pt; margin: 0 0 6pt 0;}
h2 {font-size: 12pt; margin: 14pt 0 4pt 0;}
h3 {font-size: 10.5pt; font-weight:bold; margin: 9pt 0 2pt 0;}
p {margin: 0 0 5pt 0;}
.eq {margin: 6pt 0 6pt 18pt;}
.small {font-size: 9pt; color:#444;}
code {font-family: mono; font-size: 9pt;}
</style></head><body>
<h1>COMP3230 Problem Set #3</h1>
<p class="small">Dai Yuxuan 3036292116</p>
<h2>Question 1 – Paging and TLB</h2>
<h3>(a)</h3>
<p>The matrix occupies 2,048 × 2,048 × 4 = 16,777,216 bytes = 16 MiB, so it spans 16,777,216 ÷ 4,096 = <b>4,096 pages</b>.</p>
<div class="eq">M<sub>row</sub> ≈ 2(1,023) + 1,024 = 3,070 &nbsp;&nbsp; (≈ 0.04 %)</div>
<div class="eq">hit rate = 1 − 2,099,198 / 8,384,512 ≈ 0.7496 ≈ <b>75 %</b></div>
<p>Symbols test: ≈ ≤ ≥ × ÷ → ⇒ ⌈D/16⌉ − ≠ ∈ ≪ · ₀ ² ³</p>
</body></html>
"""
arch = fitz.Archive(FONTDIR)
story = fitz.Story(html=html, archive=arch)
w, h = fitz.paper_size("a4")
writer = fitz.DocumentWriter("t.pdf")
mediabox = fitz.Rect(0,0,w,h)
more = 1
while more:
    dev = writer.begin_page(mediabox)
    more, _ = story.place(fitz.Rect(56,56,w-56,h-56))
    story.draw(dev)
    writer.end_page()
writer.close()
d = fitz.open("t.pdf")
print("pages", d.page_count)
pix = d[0].get_pixmap(dpi=110, clip=fitz.Rect(0,0,w,400))
pix.save("t.png")
