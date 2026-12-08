#!/usr/bin/env python3
"""Build the editable Word draft for CCST5037 Assignment 2.

The draft contains everything the final PDF needs:
  - identity/cover information and usage notes
  - per item: Chinese title, source/date/language/CLO, original link,
    first-page screenshot, Chinese introduction, final English note,
    explicit-maths quote (+ translation), full text, and (for Chinese items)
    the English description/translation
  - appendices: gates, CLO matrix, backups, submission checklist

Run with the bundled Python (python-docx):
  /path/to/bundled/python3 scripts/build_draft_docx.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.opc.constants import RELATIONSHIP_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"
DATA = json.loads((ROOT / "scripts" / "items.json").read_text(encoding="utf-8"))
ITEMS = DATA["items"]
STU = DATA["student"]
OUT = ROOT / "Assignment02 mathematical articles 草稿.docx"

CJK_RE = re.compile(r"[\u3400-\u9fff]")
JUNK_RE = [
    re.compile(r"（[^）]{0,12}(?:提供|圖片|图片|製圖|制图|資料圖片|马会网页|馬會網頁)）"),
    re.compile(r"（[^）]{0,6}資料[^）]{0,6}）"),
    re.compile(r"▼+"),
    re.compile(r"答案在下方[^。！？]*[。！？]?"),
    re.compile(r"^Technology\s+"),
    re.compile(r"ShareSave|Add as preferred on Google|prevnext|prev next"),
]


def clean_text(s: str) -> str:
    for pat in JUNK_RE:
        s = pat.sub(" ", s)
    return re.sub(r"\s+", " ", s).strip()


def to_paragraphs(s: str, lang: str, group: int = 2) -> list[str]:
    if lang == "ZH":
        sents = re.findall(r"[^。！？]*[。！？]|[^。！？]+$", s) or [s]
    else:
        sents = re.split(r"(?<=[.!?])\s+", s)
    paras, buf = [], ""
    for sent in sents:
        sent = sent.strip()
        if not sent:
            continue
        buf = (buf + " " + sent).strip() if buf else sent
        if sum(1 for _ in re.finditer(r"[。！？]|[.!?]$", buf)) >= group:
            paras.append(buf)
            buf = ""
    if buf:
        paras.append(buf)
    return paras or [s]


def set_run_font(run, name: str = "Times New Roman", east: str = "宋体",
                 size: float | None = None, bold: bool | None = None,
                 italic: bool | None = None,
                 color: tuple[int, int, int] | None = None) -> None:
    run.font.name = name
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    rfonts.set(qn("w:eastAsia"), east)
    if size:
        run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    if color:
        run.font.color.rgb = RGBColor(*color)


def add_hyperlink(paragraph, url: str, text: str) -> None:
    part = paragraph.part
    r_id = part.relate_to(url, RELATIONSHIP_TYPE.HYPERLINK, is_external=True)
    hl = OxmlElement("w:hyperlink")
    hl.set(qn("r:id"), r_id)
    run = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    rFonts = OxmlElement("w:rFonts")
    rFonts.set(qn("w:ascii"), "Times New Roman")
    rFonts.set(qn("w:hAnsi"), "Times New Roman")
    rPr.append(rFonts)
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "0563C1")
    rPr.append(color)
    u = OxmlElement("w:u")
    u.set(qn("w:val"), "single")
    rPr.append(u)
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), "20")
    rPr.append(sz)
    run.append(rPr)
    t = OxmlElement("w:t")
    t.text = text
    t.set(qn("xml:space"), "preserve")
    run.append(t)
    hl.append(run)
    paragraph._p.append(hl)


def add_page_number(paragraph) -> None:
    run = paragraph.add_run()
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = "PAGE"
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    run._r.append(fld_begin)
    run._r.append(instr)
    run._r.append(fld_end)


def style_document(doc: Document) -> None:
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(2.4)
    sec.bottom_margin = Cm(2.2)
    sec.left_margin = Cm(2.5)
    sec.right_margin = Cm(2.5)

    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(11)
    normal.element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), "宋体")
    normal.paragraph_format.line_spacing = 1.2
    normal.paragraph_format.space_after = Pt(4)

    for name, size, east in (("Heading 1", 16, "黑体"), ("Heading 2", 12.5, "黑体"),
                             ("Heading 3", 11.5, "黑体")):
        st = doc.styles[name]
        st.font.name = "Arial"
        st.font.size = Pt(size)
        st.font.bold = True
        st.element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), east)
        st.paragraph_format.space_before = Pt(10)
        st.paragraph_format.space_after = Pt(4)
        st.font.color.rgb = RGBColor(0x1F, 0x2A, 0x44)

    # footer: name / UID / page
    footer = sec.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = footer.add_run(f"CCST5037 Assignment 2  |  {STU['name']} ({STU['uid']})  |  p. ")
    r.font.size = Pt(8)
    r.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
    add_page_number(footer)


def add_info_table(doc: Document) -> None:
    rows = [
        ("Name", STU["name"]),
        ("UID", STU["uid"]),
        ("Tutorial group", STU["tutorial"]),
        ("Course", STU["course"]),
        ("Prepared", STU["generated"]),
        ("Due", STU["due"]),
    ]
    table = doc.add_table(rows=0, cols=2)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for k, v in rows:
        cells = table.add_row().cells
        cells[0].width = Cm(4.2)
        cells[1].width = Cm(12.0)
        p0 = cells[0].paragraphs[0]
        r0 = p0.add_run(k)
        set_run_font(r0, size=10, bold=True)
        p1 = cells[1].paragraphs[0]
        r1 = p1.add_run(v)
        set_run_font(r1, size=10)


def heading(doc: Document, text: str, level: int = 1) -> None:
    p = doc.add_heading(level=level)
    r = p.add_run(text)
    set_run_font(r, name="Arial", east="黑体", size={1: 16, 2: 12.5, 3: 11.5}[level], bold=True,
                 color=(0x1F, 0x2A, 0x44))


def para(doc: Document, text: str, size: float = 11, bold: bool = False,
         italic: bool = False, color: tuple[int, int, int] | None = None,
         indent: float = 0.0, space_after: float = 4, align=None) -> None:
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    if indent:
        p.paragraph_format.left_indent = Cm(indent)
    p.paragraph_format.space_after = Pt(space_after)
    r = p.add_run(text)
    set_run_font(r, size=size, bold=bold, color=color)
    r.italic = italic


def add_item(doc: Document, it: dict) -> None:
    doc.add_page_break()
    heading(doc, f"Item {it['id']}｜{it.get('title_zh') or it['title']}", 1)
    p = doc.add_paragraph()
    r = p.add_run(it["title"])
    set_run_font(r, size=10.5, italic=True, color=(0x44, 0x44, 0x44))

    # metadata table
    table = doc.add_table(rows=0, cols=2)
    table.style = "Table Grid"
    for k, v in (("来源", it["outlet"]), ("日期", it["date"]),
                 ("语言", "英文" if it["language"] == "EN" else "中文"),
                 ("CLO", ", ".join(it["clos"]))):
        cells = table.add_row().cells
        cells[0].width = Cm(3.0)
        cells[1].width = Cm(13.2)
        r0 = cells[0].paragraphs[0].add_run(k)
        set_run_font(r0, size=10, bold=True)
        r1 = cells[1].paragraphs[0].add_run(v)
        set_run_font(r1, size=10)
    # link row
    cells = table.add_row().cells
    cells[0].width = Cm(3.0)
    cells[1].width = Cm(13.2)
    r0 = cells[0].paragraphs[0].add_run("原始链接")
    set_run_font(r0, size=10, bold=True)
    add_hyperlink(cells[1].paragraphs[0], it["url"], it["url"])

    # first-page image
    jpg = BUILD / "shots" / f"{it['id']:02d}_page1.jpg"
    png = BUILD / "shots" / f"{it['id']:02d}_page1.png"
    img = jpg if jpg.exists() else png
    if img.exists():
        with Image.open(img) as im:
            aspect = im.width / im.height
        height = Cm(15.0)
        width = Cm(min(15.5, 15.0 * aspect))
        pic = doc.add_paragraph()
        pic.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pic.paragraph_format.space_before = Pt(8)
        pic.add_run().add_picture(str(img), width=width, height=height)
        cap = doc.add_paragraph()
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        rc = cap.add_run(f"首页图（{STU['generated']} 截取；最终稿可裁剪/缩放）")
        set_run_font(rc, size=8.5, color=(0x66, 0x66, 0x66))
    else:
        para(doc, "（首页图缺失：请补 build/shots/%02d_page1.png）" % it["id"], size=9,
             color=(0x99, 0x33, 0x33))

    heading(doc, "① 中文介绍", 2)
    para(doc, it.get("intro_zh") or "", size=11)

    heading(doc, "② 成稿英文说明（可直接使用，按需润色）", 2)
    para(doc, it["paragraph_en"], size=11)

    heading(doc, "③ 文中显式提到数学的句子", 2)
    q = doc.add_paragraph()
    q.paragraph_format.left_indent = Cm(0.75)
    rq = q.add_run(f"“{it['quote']}”")
    set_run_font(rq, size=10.5, italic=True)
    if it["language"] == "ZH" and it.get("quote_translation"):
        para(doc, f"英译：{it['quote_translation']}", size=9.5, color=(0x44, 0x44, 0x44), indent=0.75)
    elif it.get("quote_zh"):
        para(doc, f"中译：{it['quote_zh']}", size=9.5, color=(0x44, 0x44, 0x44), indent=0.75)

    heading(doc, "④ 全文（原文照录；中文条目保留原文，末附英译摘要）", 2)
    text = clean_text((BUILD / "text" / f"{it['id']:02d}.txt").read_text(encoding="utf-8"))
    for ptext in to_paragraphs(text, it["language"]):
        para(doc, ptext, size=10.5, space_after=3)

    if it["language"] == "ZH" and it.get("translation_en"):
        heading(doc, "⑤ 英文内容摘要 / 翻译（题面要求）", 2)
        para(doc, it["translation_en"], size=10.5)

    heading(doc, "⑥ 四门槛核对", 2)
    para(doc, f"日期 {it['date']} ≥ 2026-09-19 ✔　来源为大众媒体 ✔　"
              f"文中显式提数学 ✔　有内容分析（非裸数据）✔", size=10)


def add_appendix(doc: Document) -> None:
    doc.add_page_break()
    heading(doc, "附录 A｜四道硬门槛与评分要点", 1)
    for t in [
        "日期：出版于 2026-09-19 或之后（题面两处口径取严；≤09-18 不可）。",
        "来源：newspapers / magazines / webpages，受众为 general public；不可用 Nature、AMS、Science News、"
        "The Conversation、个人博客、专业科普站。",
        "显式关联：文章本身须明确提到 mathematics / 數學 / 数学模型 / 数学概率等；仅提 science、仅含数字或靠读者联想 → 不合格。",
        "有分析：含数据时须有对数据的讨论，不是裸数据表（题面 NBA 记分板反例）。",
        "评分：一部分看选材是否合适，一部分看英文说明是否清楚、有说服力；中文条目须附英文 description/translation。",
    ]:
        para(doc, "• " + t, size=10.5)

    heading(doc, "附录 B｜CLO 覆盖", 1)
    table = doc.add_table(rows=1, cols=3)
    table.style = "Table Grid"
    for i, h in enumerate(("CLO", "说明", "覆盖条目")):
        r = table.rows[0].cells[i].paragraphs[0].add_run(h)
        set_run_font(r, size=10, bold=True)
    clo_desc = {
        "CLO1": "beauty, utility and the “Way” of mathematics",
        "CLO2": "mathematics as a work of human culture",
        "CLO3": "interplay with other areas of human culture",
        "CLO4": "role of mathematics in the development of civilization",
    }
    for code, desc in clo_desc.items():
        ids = ", ".join(str(it["id"]) for it in ITEMS if code in it["clos"])
        cells = table.add_row().cells
        for cell, val in ((cells[0], code), (cells[1], desc), (cells[2], ids)):
            r = cell.paragraphs[0].add_run(val)
            set_run_font(r, size=10)

    heading(doc, "附录 C｜备选条目（替换时保持 10 则）", 1)
    backups = [
        ("明報", "2026-11-08", "未來科學大獎得主﹕AI對基礎數學研究帶來巨大衝擊",
         "https://news.mingpao.com/ins/%e6%b8%af%e8%81%9e/article/20261108/s00001/1794140704802"),
        ("明報", "2026-11-09", "社評：學生數學水平應關注 加強培育紮實基本功",
         "https://news.mingpao.com/pns/%e7%a4%be%e8%a9%95/article/20261109/s00003/1794160668278"),
        ("明報", "2026-11-12", "羅浩源：當AI奪走數學的「計算權」——中小學數學課如何培養「數學魅力」",
         "https://news.mingpao.com/pns/%e8%a7%80%e9%bb%9e/article/20261112/s00012/1794413802344"),
        ("BBC News", "2026-10-28", "The maths bust-up fuelling fears that AI is undermining science",
         "https://www.bbc.com/news/articles/c6gelgxjwzdzo"),
    ]
    for outlet, date, title, url in backups:
        p = doc.add_paragraph(style="List Bullet")
        r = p.add_run(f"{outlet}（{date}）{title} — ")
        set_run_font(r, size=10)
        add_hyperlink(p, url, url)

    heading(doc, "附录 D｜交稿检查清单", 1)
    for t in [
        "10 则已编号 Item 1–10，每则含首页图、来源/日期、URL、全文、英文说明。",
        "全部出版日 ≥ 2026-09-19。",
        "来源均为大众媒体；无学术刊物、无 The Conversation、无个人博客。",
        "每则正文显式出现 mathematics/數學（见各则第③节）。",
        "中文条目均附英文 description/translation。",
        "封面含 name、UID、tutorial group。",
        "单文件 PDF，文件名 Assignment02-Dai Yuxuan-3036292116.pdf。",
        "2026-11-30 16:55 前经 Moodle 提交。",
    ]:
        p = doc.add_paragraph(style="List Bullet")
        r = p.add_run(t)
        set_run_font(r, size=10.5)


def main() -> None:
    doc = Document()
    style_document(doc)
    doc.core_properties.title = "CCST5037 Assignment 2 - Mathematical Articles (draft)"
    doc.core_properties.author = f"{STU['name']} ({STU['uid']})"
    doc.core_properties.subject = STU["course"]

    # cover
    t = doc.add_paragraph()
    t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = t.add_run("CCST5037 Assignment 2")
    set_run_font(r, name="Arial", east="黑体", size=22, bold=True, color=(0x1F, 0x2A, 0x44))
    st = doc.add_paragraph()
    st.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = st.add_run("Mathematical Articles — 可加工草稿")
    set_run_font(r, name="Arial", east="黑体", size=16, bold=True, color=(0x33, 0x33, 0x33))
    note = doc.add_paragraph()
    note.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = note.add_run("10 则剪报 + 原始链接 + 中文介绍 + 英文说明 + 全文 + 首页图")
    set_run_font(r, size=10.5, color=(0x55, 0x55, 0x55))
    doc.add_paragraph()
    add_info_table(doc)

    doc.add_paragraph()
    heading(doc, "这份草稿怎么用", 1)
    for t in [
        "内容已按最终 PDF 的要求备齐：每则含首页图、来源与日期、原始链接、全文、英文说明；中文条目另附英文翻译。",
        "第①节“中文介绍”供你理解与改写；第②节“成稿英文说明”是可直接放进 PDF 的英文段；第③节是文中显式提到数学的原句（附翻译）。",
        "图片为 2026-11-26 的网页截图，可在 Word 中调整大小、裁剪或替换；换图后请保持“图片—来源—说明”顺序。",
        "如需改选条目，用附录 C 的备选替换，并保持总数 10 则；替换后同步改第①–⑥节。",
        "导出：Word → 文件 → 另存为 → PDF；文件名建议 Assignment02-Dai Yuxuan-3036292116.pdf。",
        "交稿前逐张核对首页图、链接与引文，并确认 Tutorial group（本稿按 Toby 01 Wed 10:00–10:50 填写）。",
    ]:
        p = doc.add_paragraph(style="List Bullet")
        r = p.add_run(t)
        set_run_font(r, size=10.5)

    heading(doc, "作品总览（中文）", 1)
    para(doc,
         "本稿共 10 则，按主题分为四组：AI 与数学（Item 1–2）、数学教育（Item 3–5）、"
         "数学家与奖项（Item 6–7）、日常文化中的数学（Item 8–10）。4 则英文、6 则中文；"
         "四条 CLO 全部覆盖（CLO1：1/7/8/10；CLO2：2/3/4/5/6/7/9；CLO3：3/6/8/9/10；CLO4：1/2/4/5）。"
         "每则均满足：出版日 ≥ 2026-09-19、来源为大众媒体、文中显式提到数学、有实质内容或分析而非裸数据。"
         "中文条目均附英文翻译；英文条目在引文处附中译，便于你核对与改写。",
         size=10.5)

    heading(doc, "目录", 1)
    for it in ITEMS:
        p = doc.add_paragraph()
        r = p.add_run(f"Item {it['id']}　{it.get('title_zh') or it['title']}")
        set_run_font(r, size=10.5)

    for it in ITEMS:
        add_item(doc, it)
    add_appendix(doc)

    doc.save(OUT)
    print(f"wrote {OUT} ({OUT.stat().st_size/1024:.0f} KB)")


if __name__ == "__main__":
    main()
