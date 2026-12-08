# -*- coding: utf-8 -*-
import glob, json, os
from pypdf import PdfReader, PdfWriter

OUT = "/Users/dddsx259/work/My Study Notes/HKU COMP3230 Principles of operating systems/print/pdf"
jobs = json.load(open("/Users/dddsx259/work/My Study Notes/cache/print_build/html/jobs.json", encoding="utf-8"))
pdfs = []
for j in jobs:
    name = os.path.splitext(os.path.basename(j["html"]))[0]
    p = os.path.join(OUT, name + ".pdf")
    pdfs.append((j["title"], p))

w = PdfWriter()
info = []
for title, p in pdfs:
    r = PdfReader(p)
    start = len(w.pages)
    w.append(p)
    w.add_outline_item(title, start)
    info.append((title, len(r.pages), os.path.basename(p)))
merged = os.path.join(OUT, "00 全部合并 (双面打印用).pdf")
w.write(merged)
json.dump(info, open("/Users/dddsx259/work/My Study Notes/cache/print_build/pdfinfo.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("merged", merged, "pages", sum(x[1] for x in info))
for t, n, f in info: print(f"  {n:>3}p  {t}")
