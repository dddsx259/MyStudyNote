#!/usr/bin/env python3
"""Reorder items: Chinese-language media first (Ming Pao, HK01), then English
media (BBC, NPR, CBC), keeping each source's items adjacent.

Also re-applies the one-sentence notes so that each CLO is expanded only at its
first occurrence in the new order. Screenshots move with their item blocks.
"""

from pathlib import Path

from docx import Document
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parent.parent
TARGET = ROOT / "Dai Yuxuan 3036292116 (10 items).docx"

# old item number -> new position (1-based)
NEW_ORDER = [5, 6, 7, 8, 1, 3, 9, 2, 4, 10]

NOTES = {
    1: "This Ming Pao report shows Hong Kong debating students' mathematical competence, illustrating CLO2 (mathematics as a work of human culture) and CLO4 (mathematics in the development of civilization).",
    2: "This Ming Pao report shows a Fields Medalist explaining her work to students, illustrating CLO2 and CLO3 (interplay between mathematics and other areas of human culture).",
    3: "This HK01 report shows the Shaw Prize honouring applied mathematical analysis, illustrating CLO1 (beauty, utility and the 'Way' of mathematics) and CLO2.",
    4: "This HK01 story uses lottery odds to explain probability, illustrating CLO1 and CLO3.",
    5: "This BBC News report shows AI's contribution to mathematics and links a famous problem to how mathematical knowledge is verified today, illustrating CLO1 and CLO4.",
    6: "This BBC report shows GCSE Maths exam policy shaping mathematics education, illustrating CLO2 and CLO3.",
    7: "This BBC report on a priority dispute between mathematicians shows how AI claims are straining the field's standards of credit and verification, illustrating CLO2 and CLO4.",
    8: "This NPR report shows mathematicians checking AI proofs, illustrating CLO2.",
    9: "This CBC report shows Canada debating how to teach mathematics, illustrating CLO2 and CLO4.",
    10: "This CBC report on declining basic math skills in New Brunswick shows mathematics as a public and economic concern, illustrating CLO2 and CLO4.",
}


def text_of(el):
    return "".join(n.text or "" for n in el.iter(qn("w:t")))


def is_heading(el):
    return el.tag == qn("w:p") and text_of(el).strip().startswith("Item ")


def set_note(p, sentence):
    runs = p.runs
    if len(runs) < 2:
        p.add_run(sentence)
        return
    runs[1].text = ":  " + sentence
    for r in runs[2:]:
        if r._r.findall(".//" + qn("w:drawing")):
            continue
        r._r.getparent().remove(r._r)


def main():
    doc = Document(TARGET)
    body = doc.element.body
    children = list(body.iterchildren())
    sect = body.find(qn("w:sectPr"))

    starts = [i for i, el in enumerate(children) if is_heading(el)]
    blocks = {}
    for k, start in enumerate(starts):
        end = starts[k + 1] if k + 1 < len(starts) else len(children)
        els = []
        for el in children[start:end]:
            if el is sect:
                continue
            # drop blank spacer paragraphs (no text, no image)
            if el.tag == qn("w:p") and not text_of(el).strip() and not el.findall(".//" + qn("w:drawing")):
                continue
            els.append(el)
        num = int(text_of(children[start]).strip().split()[-1])
        blocks[num] = els

    if sorted(blocks) != list(range(1, 11)):
        raise SystemExit(f"unexpected blocks: {sorted(blocks)}")

    for els in blocks.values():
        for el in els:
            body.remove(el)

    for new_pos, old_num in enumerate(NEW_ORDER, start=1):
        for el in blocks[old_num]:
            sect.addprevious(el)
        # renumber the heading element of this block
        for el in blocks[old_num]:
            if is_heading(el):
                p = el
                runs = p.findall(qn("w:r"))
                if runs:
                    for r in runs[1:]:
                        p.remove(r)
                    t = runs[0].find(qn("w:t"))
                    if t is not None:
                        t.text = f"Item {new_pos}"
                break

    # notes in the new order
    paras = doc.paragraphs
    for new_pos in range(1, 11):
        start = next(i for i, p in enumerate(paras) if p.text.strip() == f"Item {new_pos}")
        end = next((i for i in range(start + 1, len(paras)) if paras[i].style.name == "Heading 2"), len(paras))
        note_p = next(p for p in paras[start:end] if p.text.startswith("Note:"))
        set_note(note_p, NOTES[new_pos])

    doc.save(TARGET)
    print("reordered and notes updated")


if __name__ == "__main__":
    main()
