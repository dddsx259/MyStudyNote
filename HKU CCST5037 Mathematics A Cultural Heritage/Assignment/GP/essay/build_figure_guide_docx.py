"""Build the figure-advice Word document from 插图建议.md."""

import re
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

BASE = Path(__file__).resolve().parent
SRC = BASE / "插图建议.md"
OUT = BASE / "插图建议.docx"

BODY_LATIN = "Times New Roman"
BODY_CJK = "Songti SC"
HEAD_LATIN = "Calibri"
HEAD_CJK = "PingFang SC"
MONO = "Menlo"

ACCENT = RGBColor(0x1F, 0x3A, 0x5F)
MUTED = RGBColor(0x44, 0x44, 0x44)


# ---------- helpers ----------

def set_run_fonts(run, latin, cjk):
    run.font.name = latin
    rpr = run._element.get_or_add_rPr()
    fonts = rpr.find(qn("w:rFonts"))
    if fonts is None:
        fonts = OxmlElement("w:rFonts")
        rpr.append(fonts)
    fonts.set(qn("w:ascii"), latin)
    fonts.set(qn("w:hAnsi"), latin)
    fonts.set(qn("w:eastAsia"), cjk)
    fonts.set(qn("w:cs"), latin)


def shade(paragraph_or_cell, hex_fill):
    el = paragraph_or_cell._element.get_or_add_pPr() if hasattr(paragraph_or_cell, "paragraph_format") else paragraph_or_cell._element.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_fill)
    el.append(shd)


def left_bar(paragraph, color="1F3A5F", size=18):
    ppr = paragraph._element.get_or_add_pPr()
    borders = OxmlElement("w:pBdr")
    left = OxmlElement("w:left")
    left.set(qn("w:val"), "single")
    left.set(qn("w:sz"), str(size))
    left.set(qn("w:space"), "8")
    left.set(qn("w:color"), color)
    borders.append(left)
    ppr.append(borders)


def keep_with_next(paragraph):
    ppr = paragraph._element.get_or_add_pPr()
    el = OxmlElement("w:keepNext")
    ppr.append(el)


MATH_MAP = {
    r"\frac": None,
    r"\qquad": "    ",
    r"\pi": "π",
    r"\sqrt": "√",
    r"\sum": "Σ",
    r"\infty": "∞",
    r"\cdot": "·",
    r"\perp": "⟂",
    r"\varepsilon": "ε",
    r"\leq": "≤",
    r"\geq": "≥",
    r"\times": "×",
}


def detex(text):
    text = re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r"\1/\2", text)
    text = re.sub(r"\\text\{([^{}]*)\}", r"\1", text)
    text = re.sub(r"\\sqrt\{?([^{}\s]+)\}?", r"√\1", text)
    for k, v in MATH_MAP.items():
        if v is not None:
            text = text.replace(k, v)
    return text.replace("\\", "")


SCRIPT_RE = re.compile(r"(\^\{[^}]*\}|\^\(?[A-Za-z0-9]+\)?|_\{[^}]*\}|_[A-Za-z0-9])")


def add_inline(paragraph, text, size=10.5, bold=False, italic=False,
               latin=BODY_LATIN, cjk=BODY_CJK, color=None):
    """Parse **bold**, `code`, and ^super/_sub inline markers."""
    pattern = re.compile(r"(\*\*.+?\*\*|`[^`]+`)")
    for chunk in pattern.split(text):
        if not chunk:
            continue
        if chunk.startswith("**") and chunk.endswith("**"):
            run = paragraph.add_run(chunk[2:-2])
            run.bold = True
            set_run_fonts(run, latin, cjk)
            run.font.size = Pt(size)
            if italic:
                run.italic = True
            if color is not None:
                run.font.color.rgb = color
        elif chunk.startswith("`") and chunk.endswith("`"):
            run = paragraph.add_run(chunk[1:-1])
            set_run_fonts(run, MONO, cjk)
            run.font.size = Pt(size - 1)
            run.font.color.rgb = RGBColor(0x8B, 0x2E, 0x2E)
        else:
            for part in SCRIPT_RE.split(chunk):
                if not part:
                    continue
                sup = sub = False
                body = part
                if part.startswith("^"):
                    sup = True
                    body = part[1:]
                elif part.startswith("_"):
                    sub = True
                    body = part[1:]
                body = body.replace("{", "").replace("}", "")
                run = paragraph.add_run(body)
                set_run_fonts(run, latin, cjk)
                run.font.size = Pt(size)
                if sup:
                    run.font.superscript = True
                if sub:
                    run.font.subscript = True
                if bold:
                    run.bold = True
                if italic:
                    run.italic = True
                if color is not None:
                    run.font.color.rgb = color


# ---------- document scaffolding ----------

doc = Document()
section = doc.sections[0]
section.page_height = Cm(29.7)
section.page_width = Cm(21.0)
section.top_margin = Cm(2.2)
section.bottom_margin = Cm(2.2)
section.left_margin = Cm(2.4)
section.right_margin = Cm(2.4)

styles = doc.styles
normal = styles["Normal"]
normal.font.name = BODY_LATIN
normal.font.size = Pt(10.5)
normal.element.rPr.rFonts.set(qn("w:eastAsia"), BODY_CJK)
normal.paragraph_format.space_after = Pt(6)
normal.paragraph_format.line_spacing = 1.28

for name, size, color in (("Heading 1", 18, ACCENT), ("Heading 2", 13.5, ACCENT),
                          ("Heading 3", 11.5, ACCENT)):
    st = styles[name]
    st.font.name = HEAD_LATIN
    st.font.size = Pt(size)
    st.font.bold = True
    st.font.color.rgb = color
    st.element.rPr.rFonts.set(qn("w:eastAsia"), HEAD_CJK)
    st.paragraph_format.space_before = Pt(14 if name != "Heading 3" else 10)
    st.paragraph_format.space_after = Pt(6)
    st.paragraph_format.keep_with_next = True


def add_rule():
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(8)
    ppr = p._element.get_or_add_pPr()
    borders = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "C9D4E2")
    borders.append(bottom)
    ppr.append(borders)


def add_code_block(lines):
    ascii_only = all(ord(ch) < 128 for line in lines for ch in line)
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.left_indent = Cm(0.6)
    pf.right_indent = Cm(0.2)
    pf.space_before = Pt(8)
    pf.space_after = Pt(10)
    pf.line_spacing = 1.0
    keep_with_next(p)
    shade(p, "F4F6F9")
    left_bar(p, "B7C6DA", 12)
    for i, line in enumerate(lines):
        text = line if ascii_only else line.strip()
        if i:
            p.add_run().add_break()
        run = p.add_run(text)
        if ascii_only:
            set_run_fonts(run, MONO, MONO)
            run.font.size = Pt(8.5)
        else:
            set_run_fonts(run, BODY_LATIN, BODY_CJK)
            run.font.size = Pt(9.5)
        run.font.color.rgb = RGBColor(0x1A, 0x1A, 0x1A)


def add_quote(text):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.left_indent = Cm(0.7)
    pf.right_indent = Cm(0.4)
    pf.space_before = Pt(6)
    pf.space_after = Pt(10)
    left_bar(p, "1F3A5F", 18)
    add_inline(p, text, size=10, italic=True, color=MUTED)


def add_math(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(8)
    run = p.add_run(detex(text))
    set_run_fonts(run, BODY_LATIN, BODY_CJK)
    run.font.size = Pt(11)
    run.italic = False


def add_table(rows):
    header, body = rows[0], rows[1:]
    widths = {2: [3.0, 12.4], 3: [2.5, 8.0, 4.9], 4: [2.0, 4.4, 6.4, 2.6]}.get(
        len(header), None)
    table = doc.add_table(rows=1, cols=len(header))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    hdr = table.rows[0]
    for i, cell_text in enumerate(header):
        cell = hdr.cells[i]
        cell.text = ""
        para = cell.paragraphs[0]
        para.paragraph_format.space_after = Pt(2)
        para.paragraph_format.space_before = Pt(2)
        add_inline(para, cell_text, size=9.5, bold=True)
        shade(cell, "E8EEF6")
    for row in body:
        cells = table.add_row().cells
        for i, cell_text in enumerate(row):
            cells[i].text = ""
            para = cells[i].paragraphs[0]
            para.paragraph_format.space_after = Pt(2)
            para.paragraph_format.space_before = Pt(2)
            add_inline(para, cell_text, size=9.5)
    if widths and len(widths) == len(header):
        for i, w in enumerate(widths):
            table.columns[i].width = Cm(w)
        for row in table.rows:
            for i, cell in enumerate(row.cells):
                cell.width = Cm(widths[i])
        mar = OxmlElement("w:tblCellMar")
        for side, twips in (("top", 20), ("left", 60), ("bottom", 20), ("right", 60)):
            el = OxmlElement(f"w:{side}")
            el.set(qn("w:w"), str(twips))
            el.set(qn("w:type"), "dxa")
            mar.append(el)
        table._tbl.tblPr.append(mar)
        tbl_w = table._tbl.tblPr.find(qn("w:tblW"))
        if tbl_w is not None:
            tbl_w.set(qn("w:type"), "dxa")
            tbl_w.set(qn("w:w"), str(int(sum(widths) * 567)))
    for row in table.rows:
        row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
    # repeat header row when a table breaks across pages
    trpr = table.rows[0]._tr.get_or_add_trPr()
    trpr.append(OxmlElement("w:tblHeader"))
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


# ---------- parse markdown ----------

lines = SRC.read_text().splitlines()
i = 0
first_h1 = True

while i < len(lines):
    line = lines[i]
    stripped = line.strip()

    if not stripped:
        i += 1
        continue

    if stripped.startswith("```"):
        i += 1
        block = []
        while i < len(lines) and not lines[i].strip().startswith("```"):
            block.append(lines[i].rstrip())
            i += 1
        i += 1
        add_code_block(block)
        continue

    if stripped.startswith("\\[") or stripped.startswith("$$"):
        block = [stripped]
        i += 1
        while i < len(lines) and "\\]" not in block[-1] and "$$" not in block[-1][2:]:
            block.append(lines[i].strip())
            i += 1
        text = " ".join(block).replace("\\[", "").replace("\\]", "").replace("$$", "")
        add_math(text)
        continue

    if stripped == "---":
        add_rule()
        i += 1
        continue

    if stripped.startswith("# "):
        p = doc.add_heading(level=1)
        add_inline(p, stripped[2:], size=18, bold=True, latin=HEAD_LATIN, cjk=HEAD_CJK)
        if first_h1:
            sub = doc.add_paragraph()
            sub.paragraph_format.space_after = Pt(4)
            add_inline(sub, "CCST5037 Mathematics — A Cultural Heritage · Group Essay",
                       size=10, color=MUTED)
            first_h1 = False
        i += 1
        continue

    if stripped.startswith("## "):
        p = doc.add_heading(level=2)
        add_inline(p, stripped[3:], size=13.5, bold=True, latin=HEAD_LATIN, cjk=HEAD_CJK)
        i += 1
        continue

    if stripped.startswith("### "):
        p = doc.add_heading(level=3)
        add_inline(p, stripped[4:], size=11.5, bold=True, latin=HEAD_LATIN, cjk=HEAD_CJK)
        i += 1
        continue

    if stripped.startswith("|") and i + 1 < len(lines) and set(lines[i + 1].replace("|", "").replace(" ", "")) <= set("-:"):
        rows = []
        while i < len(lines) and lines[i].strip().startswith("|"):
            raw = lines[i].strip().replace("\\|", "\x00")
            cells = [c.strip().replace("\x00", "|")
                     for c in raw.strip("|").split("|")]
            if not set("".join(cells)) <= set("-: "):
                rows.append(cells)
            i += 1
        add_table(rows)
        continue

    if stripped.startswith("> "):
        parts = []
        while i < len(lines) and lines[i].strip().startswith("> "):
            parts.append(lines[i].strip()[2:])
            i += 1
        add_quote(" ".join(parts))
        continue

    if re.match(r"^- \[ \] ", stripped):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.5)
        p.paragraph_format.first_line_indent = Cm(-0.5)
        p.paragraph_format.space_after = Pt(3)
        run = p.add_run("☐  ")
        set_run_fonts(run, BODY_LATIN, BODY_CJK)
        run.font.size = Pt(10.5)
        add_inline(p, re.sub(r"^- \[ \] ", "", stripped))
        i += 1
        continue

    if stripped.startswith("- "):
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.left_indent = Cm(0.85)
        add_inline(p, stripped[2:])
        i += 1
        continue

    if re.match(r"^\d+\.\s", stripped):
        p = doc.add_paragraph(style="List Number")
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.left_indent = Cm(0.85)
        add_inline(p, re.sub(r"^\d+\.\s", "", stripped))
        i += 1
        continue

    p = doc.add_paragraph()
    add_inline(p, stripped)
    i += 1

# page number in the footer
footer_par = section.footer.paragraphs[0]
footer_par.alignment = WD_ALIGN_PARAGRAPH.CENTER
fld_begin = OxmlElement("w:fldChar")
fld_begin.set(qn("w:fldCharType"), "begin")
instr = OxmlElement("w:instrText")
instr.set(qn("xml:space"), "preserve")
instr.text = " PAGE "
fld_end = OxmlElement("w:fldChar")
fld_end.set(qn("w:fldCharType"), "end")
run = footer_par.add_run()
set_run_fonts(run, BODY_LATIN, BODY_CJK)
run.font.size = Pt(9)
run.font.color.rgb = MUTED
run._r.append(fld_begin)
run._r.append(instr)
run._r.append(fld_end)

doc.save(OUT)
print("saved", OUT)
