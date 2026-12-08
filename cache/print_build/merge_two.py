# -*- coding: utf-8 -*-
import json, os
import pymupdf
from pypdf import PdfWriter

PDF = "HKU COMP3230 Principles of operating systems/print/pdf"
F1 = os.path.join(PDF, "05 卷1 进程、系统调用与调度.pdf")
F2 = os.path.join(PDF, "06 卷2 线程、原子性与死锁.pdf")
OUT = os.path.join(PDF, "卷1+卷2 合订 (打印用).pdf")
info = json.load(open("cache/print_build/packinfo.json", encoding="utf-8"))
docs = [d for d in info["docs"] if d["file"].startswith(("05", "06"))]

w = PdfWriter()
w.append(F1); w.append(F2)
tmp = "cache/print_build/two_raw.pdf"; w.write(tmp)

# build outline from the full pack (remap page numbers to the 2-doc file)
pack = pymupdf.open(os.path.join(PDF, "00 全部合并 (双面打印用).pdf"))
outline = []
for lvl, title, page in pack.get_toc():
    for i, d in enumerate(docs):
        if d["start"] <= page <= d["end"]:
            local = page - d["start"] + (0 if i == 0 else docs[0]["pages"])
            outline.append([lvl, title.replace("05 卷1", "卷1").replace("06 卷2", "卷2"), local + 1])
            break

doc = pymupdf.open(tmp)
N = doc.page_count
for i, page in enumerate(doc):
    r = page.rect
    page.draw_rect(pymupdf.Rect(0, r.height - 40, r.width, r.height), color=None, fill=(1, 1, 1), overlay=True)
    text = f"{i + 1} / {N}"
    tw = pymupdf.get_text_length(text, fontname="helv", fontsize=8)
    page.insert_text((r.width / 2 - tw / 2, r.height - 18), text, fontname="helv", fontsize=8,
                     color=(0.32, 0.32, 0.32), overlay=True)
doc.set_toc(outline)
doc.save(OUT, garbage=3, deflate=True)
doc.close()
print("saved", OUT, "pages", N, "bookmarks", len(outline))
