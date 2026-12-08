#!/usr/bin/env python3
"""Fill Items 2-10 into the user's formatted docx (Dai Yuxuan 3036292116.docx).

Keeps Item 1 and its screenshot untouched; removes the template placeholder;
appends 9 items in the same Title/Subtitle/Heading 2/Normal format.
No screenshots are added (the user handles them).
"""

from pathlib import Path

from docx import Document
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "Dai Yuxuan 3036292116.docx"
OUT = ROOT / "Dai Yuxuan 3036292116 (10 items).docx"

ITEMS = [
    {
        "n": 2,
        "source": "NPR, 2026-10-21",
        "url": "https://www.npr.org/2026/10/21/nx-s1-5995392/ai-is-shaking-up-the-field-of-mathematics-but-what-comes-next",
        "brief": None,
        "note": "This NPR report shows mathematicians checking AI proofs, illustrating CLO2 (mathematics as a work of human culture) through shared standards of verification.",
    },
    {
        "n": 3,
        "source": "BBC News, 2026-10-20",
        "url": "https://www.bbc.com/news/articles/cwj34rxmdz52o",
        "brief": None,
        "note": "This BBC report shows GCSE Maths exam policy shaping mathematics education, illustrating CLO2 and CLO3 (interplay between mathematics and other areas of human culture).",
    },
    {
        "n": 4,
        "source": "CBC News, 2026-10-03",
        "url": "https://www.cbc.ca/news/canada/sliding-math-scores-9.7366473",
        "brief": None,
        "note": "This CBC report shows Canada debating how to teach mathematics, illustrating CLO2 and CLO4.",
    },
    {
        "n": 5,
        "source": "Ming Pao, 2026-11-06",
        "url": "https://news.mingpao.com/pns/%E6%95%99%E8%82%B2/article/20261106/s00011/1793902710478",
        "brief": "Hong Kong's 2026 TSA results show the Primary Three mathematics pass rate falling to 84.7 per cent, a 23-year low, with principals linking the decline to reduced drilling, cashless payment habits and STEAM-style assessment.",
        "note": "This Ming Pao report shows Hong Kong debating students' mathematical competence, illustrating CLO2 and CLO4.",
    },
    {
        "n": 6,
        "source": "Ming Pao, 2026-11-03",
        "url": "https://news.mingpao.com/pns/%E6%B8%AF%E8%81%9E/article/20261103/s00002/1793639812708",
        "brief": "Fields Medalist Wang Hong visits the Chinese University of Hong Kong to receive the Qiushi Award and explains her proof of the three-dimensional Kakeya conjecture with handwritten slides.",
        "note": "This Ming Pao report shows a Fields Medalist explaining her work to students, illustrating CLO2 and CLO3.",
    },
    {
        "n": 7,
        "source": "HK01, 2026-11-11",
        "url": "https://www.hk01.com/%E5%B0%88%E4%B8%8A%E6%95%99%E8%82%B2/60409452",
        "brief": "The 2026 Shaw Prize in Mathematical Sciences goes to Emmanuel Candès and Camillo De Lellis for applying deep mathematical analysis to information theory, statistics and fluid dynamics.",
        "note": "This HK01 report shows the Shaw Prize honouring applied mathematical analysis, illustrating CLO1 and CLO2.",
    },
    {
        "n": 8,
        "source": "HK01, 2026-11-07",
        "url": "https://www.hk01.com/%E7%86%B1%E7%88%86%E8%A9%B1%E9%A1%8C/60407756",
        "brief": "A Hong Kong woman matched all six Mark Six numbers but, because they were split across two entries, won only HK$80; the article explains the probabilities behind the near miss.",
        "note": "This HK01 story uses lottery odds to explain probability, illustrating CLO1 and CLO3.",
    },
    {
        "n": 9,
        "source": "BBC News, 2026-10-28",
        "url": "https://www.bbc.com/news/articles/c6gelgxjwzdzo",
        "brief": None,
        "note": "This BBC report on a priority dispute between mathematicians shows how AI claims are straining the field's standards of credit and verification, illustrating CLO2 and CLO4.",
    },
    {
        "n": 10,
        "source": "CBC News, 2026-09-28",
        "url": "https://www.cbc.ca/news/canada/new-brunswick/math-skills-decline-9.7358080",
        "brief": None,
        "note": "This CBC report on declining basic math skills in New Brunswick shows mathematics as a public and economic concern, illustrating CLO2 and CLO4.",
    },
]


def add_bold_label(doc, label: str, value: str, note: bool = False):
    p = doc.add_paragraph()
    r = p.add_run(label)
    r.bold = True
    r = p.add_run(":  " if note else ": ")
    r = p.add_run(value)
    return p


ITEM1_NOTE = ("This BBC News report shows AI's contribution to mathematics and links a famous problem "
              "to how mathematical knowledge is verified today, illustrating CLO1 (beauty, utility and "
              "the 'Way' of mathematics) and CLO4 (mathematics in the development of civilization).")


def main() -> None:
    doc = Document(SRC)

    # Remove the template placeholder ("Item " ... end) but keep Item 1 + image.
    start = None
    for i, p in enumerate(doc.paragraphs):
        if p.text.strip() == "Item":
            start = i
            break
    if start is None:
        raise SystemExit("placeholder 'Item ' not found")
    # Item 1: name the CLOs and annotate their first occurrence.
    for p in doc.paragraphs:
        if p.text.startswith("Note:"):
            runs = p.runs
            if len(runs) >= 3:
                runs[2].text = ITEM1_NOTE
            break
    for p in doc.paragraphs[start:]:
        p._element.getparent().remove(p._element)

    for item in ITEMS:
        doc.add_heading(f"Item {item['n']}", level=2)
        add_bold_label(doc, "Source and date", item["source"])
        add_bold_label(doc, "URL", item["url"])
        if item["brief"]:
            add_bold_label(doc, "Brief translation of news content", item["brief"])
        add_bold_label(doc, "Note", item["note"], note=True)

    doc.save(OUT)
    print(f"wrote {OUT} ({OUT.stat().st_size/1024:.0f} KB)")


if __name__ == "__main__":
    main()
