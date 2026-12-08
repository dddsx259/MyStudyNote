# -*- coding: utf-8 -*-
"""Build detailed TOC pages, merge docs, stamp continuous page numbers and outlines."""
import html, json, os, re
import pymupdf
from pypdf import PdfWriter
from playwright.sync_api import sync_playwright

BUILD = "/Users/dddsx259/work/My Study Notes/cache/print_build"
SRC = "/Users/dddsx259/work/My Study Notes/HKU COMP3230 Principles of operating systems/print"
PDFDIR = os.path.join(SRC, "pdf")
CHROME = os.path.join(BUILD, "chrome", "chrome-mac-arm64", "Google Chrome for Testing.app", "Contents", "MacOS", "Google Chrome for Testing")
MERGED = os.path.join(PDFDIR, "00 全部合并 (双面打印用).pdf")
TAGS = ["反查", "冲刺", "T-F", "辨析", "卷1", "卷2", "卷3", "卷4"]
VOLLIKE = ("05", "06", "07", "08")
SKIP_H2 = re.compile(r"^(这一卷在主线上的位置|本卷地图|时间预算)")

def read_docs():
    names = sorted([f for f in os.listdir(SRC) if f.endswith(".md") and "打印清单" not in f])
    docs = []
    for f in names:
        md = open(os.path.join(SRC, f), encoding="utf-8").read()
        title = next((l[2:].strip() for l in md.splitlines() if l.startswith("# ")), f)
        pdf = os.path.join(PDFDIR, os.path.splitext(f)[0] + ".pdf")
        docs.append({"f": f, "title": title, "pdf": pdf, "pages": pymupdf.open(pdf).page_count})
    return docs

def clean_display(s):
    s = re.sub(r"`([^`]*)`", r"\1", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)
    s = s.replace("$", "")
    return re.sub(r"\s+", " ", s).strip()

def clean_match(s):
    s = re.sub(r"\$[^$]*\$", "", s)
    s = clean_display(s)
    return re.sub(r"\s+", "", s)

def headings(md, docno):
    out = []; infence = False
    for line in md.splitlines():
        if line.startswith("```"):
            infence = not infence; continue
        if infence: continue
        m = re.match(r"^(#{2,3}) (.+)$", line)
        if not m: continue
        level = 2 if len(m.group(1)) == 2 else 3
        txt = m.group(2).strip()
        if docno in VOLLIKE:
            if level == 2 and SKIP_H2.match(txt): continue
        else:
            if level == 3: continue
        out.append((level, txt))
    return out

def page_texts(pdf):
    d = pymupdf.open(pdf)
    return [re.sub(r"\s+", "", p.get_text()) for p in d]

def locate(doc, hs):
    texts = page_texts(doc["pdf"]); cur = 0; res = []
    for level, raw in hs:
        m = clean_match(raw); found = None
        if m:
            for i in range(cur, len(texts)):
                if m in texts[i]: found = i; break
            if found is None and len(m) > 24:
                m2 = m[:24]
                for i in range(cur, len(texts)):
                    if m2 in texts[i]: found = i; break
        if found is not None:
            cur = found; res.append((level, clean_display(raw), found + 1))
        else:
            res.append((level, clean_display(raw), None))
    return res

def build_entries(docs):
    entries = []
    for di, d in enumerate(docs):
        md = open(os.path.join(SRC, d["f"]), encoding="utf-8").read()
        docno = d["f"][:2]
        entries.append({"kind": "doc", "di": di, "text": f'{docno} {d["title"]}', "tag": TAGS[di], "local": 1})
        for level, txt, local in locate(d, headings(md, docno)):
            entries.append({"kind": f"h{level}", "di": di, "text": txt, "local": local})
    return entries

CSS = r"""
@page { size: A4; }
body { font-family: "PingFang SC","Songti SC","Times New Roman",serif; color:#111; margin:0; }
h1 { font-size: 16pt; margin: 0 0 6pt; padding-bottom:5pt; border-bottom:1.2pt solid #333; }
.meta { font-size: 8.8pt; color:#333; margin: 2pt 0; }
.how { font-size: 8.8pt; background:#f4f4f4; border-left:3pt solid #777; padding:4pt 7pt; margin:7pt 0 8pt; line-height:1.5; }
table { width:100%; border-collapse: collapse; }
td { padding: 1.4pt 3pt; vertical-align: top; font-size: 8.9pt; line-height: 1.34; }
td.pg { width: 54pt; text-align: right; white-space: nowrap; color:#333; font-size: 8.6pt; }
td.ttl { border-bottom: 0.45pt dotted #c9c9c9; }
tr.doc td { background:#e8e8e8; font-weight:600; padding-top:4pt; padding-bottom:3pt; border-top:0.9pt solid #777; }
.lv2 { padding-left: 10pt; }
.lv3 { padding-left: 27pt; font-size: 8.6pt; color:#222; }
.tag { font-weight:400; color:#555; font-size:8.2pt; margin-left:4pt; }
"""

def toc_html(entries, starts, total, docs):
    qend = starts[3] + docs[3]["pages"] - 1
    rows = []
    for e in entries:
        if e["kind"] == "doc":
            s = starts[e["di"]]
            rows.append(f'<tr class="doc"><td class="pg">p. {s}–{e["end"]}</td><td class="ttl">'
                        f'{html.escape(e["text"])} <span class="tag">[{e["tag"]}]</span></td></tr>')
        else:
            pg = "—" if e["local"] is None else f'p. {starts[e["di"]] + e["local"] - 1}'
            cls = "lv2" if e["kind"] == "h2" else "lv3"
            rows.append(f'<tr><td class="pg">{pg}</td><td class="ttl {cls}">{html.escape(e["text"])}</td></tr>')
    return f"""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<title>COMP3230 考场打印包 目录</title><style>{CSS}</style></head><body>
<h1>COMP3230 2026 Final 考场打印包 · 详细目录</h1>
<div class="meta">考试: 2026-12-09 (三) 09:30–12:30, 3 h, open-book, 7 题 100 分 | 全 {total} 页 | 页码 = 全书连续页码, 与每页页脚 n / N 一致</div>
<div class="how"><b>怎么用</b>: ① 速查区 (p. {starts[0]}–{qend}) 在最前 —— 先翻「01 反查总表」按题干英文词找 <b>卷N §n</b>, 再用「02 冲刺」过最后 30 分钟; ② 教材区 (p. {starts[4]}–{total}) 是 4 卷正文, 按 § 号翻; ③ 页码看本目录或页脚; ④ 装订: 速查区四份订一起 (①反查 ②冲刺 ③T/F ④辨析), 教材区 4 册各贴一个标签 (⑤–⑧).</div>
<table>{''.join(rows)}</table>
</body></html>"""

def render_html(html_path, pdf_path):
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME, headless=True, args=["--no-sandbox", "--disable-gpu"])
        pg = b.new_page()
        pg.goto(__import__("pathlib").Path(html_path).as_uri(), wait_until="load", timeout=120000)
        pg.emulate_media(media="print")
        pg.pdf(path=pdf_path, format="A4", print_background=True, display_header_footer=False,
               margin={"top": "13mm", "bottom": "14mm", "left": "12mm", "right": "12mm"})
        b.close()

def main():
    docs = read_docs()
    entries = build_entries(docs)
    T = 3
    for _ in range(4):
        starts = []; p = T + 1
        for d in docs:
            starts.append(p); p += d["pages"]
        total = p - 1
        for e in entries:
            if e["kind"] == "doc":
                e["end"] = starts[e["di"]] + docs[e["di"]]["pages"] - 1
        hpath = os.path.join(BUILD, "toc.html"); tpdf = os.path.join(BUILD, "toc.pdf")
        open(hpath, "w", encoding="utf-8").write(toc_html(entries, starts, total, docs))
        render_html(hpath, tpdf)
        T2 = pymupdf.open(tpdf).page_count
        print("TOC pages", T2, "total", starts[-1] + docs[-1]["pages"] - 1)
        if T2 == T: break
        T = T2
    w = PdfWriter(); w.append(tpdf)
    for d in docs: w.append(d["pdf"])
    tmp = os.path.join(BUILD, "merged_raw.pdf"); w.write(tmp)
    doc = pymupdf.open(tmp); N = doc.page_count
    for i, page in enumerate(doc):
        r = page.rect
        page.draw_rect(pymupdf.Rect(0, r.height - 40, r.width, r.height), color=None, fill=(1, 1, 1), overlay=True)
        text = f"{i + 1} / {N}"
        tw = pymupdf.get_text_length(text, fontname="helv", fontsize=8)
        page.insert_text((r.width / 2 - tw / 2, r.height - 18), text, fontname="helv", fontsize=8,
                         color=(0.32, 0.32, 0.32), overlay=True)
    outline = []
    for e in entries:
        if e["kind"] == "doc":
            outline.append([1, f'{e["text"]} [{e["tag"]}]', starts[e["di"]]])
        elif e["local"] is not None:
            outline.append([2, e["text"], starts[e["di"]] + e["local"] - 1])
    doc.set_toc(outline)
    doc.save(MERGED, garbage=3, deflate=True); doc.close()
    json.dump({"total": N, "toc_pages": T, "entries": len(entries), "docs": [{"file": d["f"], "start": starts[i], "end": starts[i] + d["pages"] - 1, "pages": d["pages"]} for i, d in enumerate(docs)]},
              open(os.path.join(BUILD, "packinfo.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("merged", N, "pages; toc", T, "; entries", len(entries),
          "; missing", sum(1 for e in entries if e["kind"] != "doc" and e.get("local") is None))

if __name__ == "__main__":
    main()
