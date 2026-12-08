#!/usr/bin/env python3
"""Revise the user-edited (10 items) docx while preserving their screenshots.

Changes:
  - Items 9/10 -> two English news items (BBC 2026-10-28; CBC 2026-09-28)
  - Notes rewritten to one sentence; each CLO is expanded only at its first mention
  - Item 1 names CLO1/CLO4
  - URL text cleaned of the ' - goog_rewarded' suffix
No images are added or removed.
"""

from pathlib import Path
import shutil

from docx import Document
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parent.parent
TARGET = ROOT / "Dai Yuxuan 3036292116 (10 items).docx"
BACKUP = ROOT / "build" / "dai_yuxuan_10items_backup.docx"

NOTES = {
    1: "This BBC News report shows AI's contribution to mathematics and links a famous problem to how mathematical knowledge is verified today, illustrating CLO1 (beauty, utility and the 'Way' of mathematics) and CLO4 (mathematics in the development of civilization).",
    2: "This NPR report shows mathematicians checking AI proofs, illustrating CLO2 (mathematics as a work of human culture) through shared standards of verification.",
    3: "This BBC report shows GCSE Maths exam policy shaping mathematics education, illustrating CLO2 and CLO3 (interplay between mathematics and other areas of human culture).",
    4: "This CBC report shows Canada debating how to teach mathematics, illustrating CLO2 and CLO4.",
    5: "This Ming Pao report shows Hong Kong debating students' mathematical competence, illustrating CLO2 and CLO4.",
    6: "This Ming Pao report shows a Fields Medalist explaining her work to students, illustrating CLO2 and CLO3.",
    7: "This HK01 report shows the Shaw Prize honouring applied mathematical analysis, illustrating CLO1 and CLO2.",
    8: "This HK01 story uses lottery odds to explain probability, illustrating CLO1 and CLO3.",
    9: "This BBC report on a priority dispute between mathematicians shows how AI claims are straining the field's standards of credit and verification, illustrating CLO2 and CLO4.",
    10: "This CBC report on declining basic math skills in New Brunswick shows mathematics as a public and economic concern, illustrating CLO2 and CLO4.",
}

NEW = {
    9: ("BBC News, 2026-10-28", "https://www.bbc.com/news/articles/c6gelgxjwzdzo"),
    10: ("CBC News, 2026-09-28", "https://www.cbc.ca/news/canada/new-brunswick/math-skills-decline-9.7358080"),
}


def text_runs_only(p):
    return [r for r in p.runs if not r._r.findall(".//" + qn("w:drawing"))]


def set_label_value(p: Document, label: str, value: str, note_spacing: bool = False):
    """Rebuild 'Label: value' keeping the bold label run."""
    runs = p.runs
    # remove all runs except the bold label (first run)
    for r in runs[1:]:
        if r._r.findall(".//" + qn("w:drawing")):
            continue
        r._r.getparent().remove(r._r)
    p.add_run(":  " if note_spacing else ": ")
    p.add_run(value)


def find_block(paras, n):
    start = next(i for i, p in enumerate(paras) if p.text.strip() == f"Item {n}")
    end = next((i for i in range(start + 1, len(paras)) if paras[i].style.name == "Heading 2"), len(paras))
    return paras[start:end]


def main():
    if not BACKUP.exists():
        BACKUP.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(TARGET, BACKUP)
    doc = Document(TARGET)
    paras = doc.paragraphs

    for n in range(1, 11):
        block = find_block(paras, n)
        # note
        note_p = next(p for p in block if p.text.startswith("Note:"))
        set_label_value(note_p, "Note", NOTES[n], note_spacing=True)

        # URL cleanup
        url_p = next(p for p in block if p.text.startswith("URL:"))
        raw = url_p.text.split("URL:", 1)[1].strip()
        raw = __import__("re").sub(r"\s*-\s*goog_rewarded\s*$", "", raw, flags=__import__("re").I)
        if n in NEW:
            raw = NEW[n][1]
        set_label_value(url_p, "URL", raw)

        if n in NEW:
            src_p = next(p for p in block if p.text.startswith("Source and date:"))
            set_label_value(src_p, "Source and date", NEW[n][0])
            for p in block:
                if p.text.startswith("Brief translation of news content:"):
                    p._element.getparent().remove(p._element)
                    break

    doc.save(TARGET)
    print("saved", TARGET)


if __name__ == "__main__":
    main()
