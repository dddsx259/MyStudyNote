#!/usr/bin/env python3
"""Build the submission PDF for CCST5037 Assignment 2.

Layout: A4, cover -> 10 item blocks -> sources table.
Each item: heading, source/date/URL, first-page screenshot (if captured),
full text, English translation (Chinese items), English note, exact quote.

Usage:
  python3 scripts/build_pdf.py [--allow-missing-shots]

Missing screenshots produce a labelled placeholder box so a draft PDF can be
produced before the browser capture step.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import fitz
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"
DATA = json.loads((ROOT / "scripts" / "items.json").read_text(encoding="utf-8"))
ITEMS = DATA["items"]
STU = DATA["student"]

PAGE_W, PAGE_H = 595, 842
MARGIN_L, MARGIN_R, MARGIN_T, MARGIN_B = 48, 48, 52, 58
CONTENT_W = PAGE_W - MARGIN_L - MARGIN_R

CJK_RE = re.compile(r"[\u3400-\u9fff]")
JUNK_RE = [
    re.compile(r"（[^）]{0,12}(?:提供|圖片|图片|製圖|制图|資料圖片|马会网页|馬會網頁)）"),
    re.compile(r"（[^）]{0,6}資料[^）]{0,6}）"),
    re.compile(r"▼+"),
    re.compile(r"答案在下方[^。！？]*[。！？]?"),
    re.compile(r"^Technology\s+"),
    re.compile(r"ShareSave|Add as preferred on Google|prevnext|prev next"),
]


# --------------------------------------------------------------------------- #
# text helpers
# --------------------------------------------------------------------------- #
def is_cjk(s: str) -> bool:
    return bool(CJK_RE.search(s))


def clean_text(s: str) -> str:
    for pat in JUNK_RE:
        s = pat.sub(" ", s)
    return re.sub(r"\s+", " ", s).strip()


def to_paragraphs(s: str, lang: str, group: int = 2) -> list[str]:
    """Split a long body into readable paragraphs (grouped sentences)."""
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
        if len(sents) and sum(1 for _ in re.finditer(r"[。！？]|[.!?]$", buf)) >= group:
            paras.append(buf)
            buf = ""
    if buf:
        paras.append(buf)
    return paras or [s]


def wrap_line(text: str, font: fitz.Font, size: float, width: float) -> list[str]:
    # PyMuPDF's Font.text_length can under-estimate the width actually used by
    # insert_text for CJK fonts (~3%); wrap at 95% so nothing crosses the margin.
    limit = width * 0.95
    lines, cur = [], ""
    for ch in text:
        cand = cur + ch
        if font.text_length(cand, fontsize=size) <= limit:
            cur = cand
            continue
        idx = cur.rfind(" ")
        if idx > 0 and ord(ch) < 128:
            lines.append(cur[:idx])
            cur = cur[idx + 1:] + ch
        else:
            lines.append(cur)
            cur = ch
    if cur:
        lines.append(cur)
    return lines or [""]


# --------------------------------------------------------------------------- #
# PDF writer
# --------------------------------------------------------------------------- #
class Writer:
    def __init__(self, doc: fitz.Document):
        self.doc = doc
        self.fonts = {
            "regular": fitz.Font("china-t"),
            "latin": fitz.Font("helv"),
            "bold": fitz.Font("hebo"),
        }
        self.pdf_font = {"regular": "china-t", "latin": "helv", "bold": "hebo"}
        self.scratch = fitz.open()
        self.page = None
        self.y = MARGIN_T
        self.page_no = 0
        self.new_page()

    def _footer(self) -> None:
        text = f"CCST5037 Assignment 2 - {STU['name']} ({STU['uid']}) - page {self.page_no}"
        self.page.insert_text(
            (MARGIN_L, PAGE_H - 30), text, fontname="helv", fontsize=7.5, color=(0.45, 0.45, 0.45)
        )

    def new_page(self) -> None:
        self.page = self.doc.new_page(width=PAGE_W, height=PAGE_H)
        self.page_no += 1
        self.y = MARGIN_T
        self._footer()

    def ensure(self, height: float) -> None:
        if self.y + height > PAGE_H - MARGIN_B:
            self.new_page()

    # -- line layout ---------------------------------------------------------
    def lines_for(self, text: str, width: float, size: float, lh: float,
                  font_key: str) -> list[str]:
        """Lay the text out in a scratch textbox and return the actual lines."""
        page = self.scratch.new_page(width=max(width + 2, 10), height=4000)
        page.insert_textbox(
            fitz.Rect(0, 0, width, 4000), text, fontname=self.pdf_font[font_key],
            fontsize=size, lineheight=lh, align=0, color=(0, 0, 0),
        )
        lines: list[str] = []
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                t = "".join(span["text"] for span in line["spans"]).rstrip()
                if t:
                    lines.append(t)
        self.scratch.delete_page(-1)
        return lines

    def para(
        self,
        text: str,
        size: float = 10.5,
        leading: float | None = None,
        font: str | None = None,
        color: tuple[float, float, float] = (0, 0, 0),
        space_after: float = 5,
        width: float | None = None,
    ) -> None:
        if not text:
            return
        font_key = font or ("regular" if is_cjk(text) else "latin")
        leading = leading or size * 1.45
        width = width or CONTENT_W
        for line in self.lines_for(text, width, size, leading / size, font_key):
            if self.y + leading > PAGE_H - MARGIN_B:
                self.new_page()
            self.page.insert_text(
                (MARGIN_L, self.y + size), line, fontname=self.pdf_font[font_key],
                fontsize=size, color=color,
            )
            self.y += leading
        self.y += space_after

    def heading(self, text: str, size: float = 15, rule: bool = True, space_after: float = 8) -> None:
        font_key = "regular" if is_cjk(text) else "bold"
        for line in self.lines_for(text, PAGE_W - MARGIN_L - MARGIN_R, size, 1.25, font_key):
            if self.y + size * 1.4 > PAGE_H - MARGIN_B:
                self.new_page()
            self.page.insert_text((MARGIN_L, self.y + size), line,
                                  fontname=self.pdf_font[font_key], fontsize=size)
            self.y += size * 1.35
        self.y += 2
        if rule:
            self.page.draw_line(
                (MARGIN_L, self.y), (PAGE_W - MARGIN_R, self.y), color=(0.75, 0.75, 0.75), width=0.6
            )
        self.y += space_after

    def label(self, text: str) -> None:
        self.ensure(14)
        self.page.insert_text((MARGIN_L, self.y + 8.5), text, fontname="hebo", fontsize=8.5,
                              color=(0.25, 0.25, 0.45))
        self.y += 13

# --------------------------------------------------------------------------- #
# images
# --------------------------------------------------------------------------- #
def shot_path(n: int) -> Path:
    return BUILD / "shots" / f"{n:02d}_page1.png"


def compressed_jpg(n: int) -> Path:
    src = shot_path(n)
    dst = BUILD / "shots" / f"{n:02d}_page1.jpg"
    if not src.exists():
        return dst
    if dst.exists() and dst.stat().st_mtime >= src.stat().st_mtime:
        return dst
    im = Image.open(src).convert("RGB")
    im.thumbnail((1600, 4200))
    im.save(dst, "JPEG", quality=82, optimize=True)
    return dst


def place_shot(writer: Writer, n: int, allow_missing: bool) -> None:
    jpg = compressed_jpg(n)
    if not jpg.exists():
        if not allow_missing:
            raise SystemExit(f"missing screenshot for item {n}: {shot_path(n)}")
        writer.ensure(140)
        rect = fitz.Rect(MARGIN_L, writer.y, PAGE_W - MARGIN_R, writer.y + 120)
        writer.page.draw_rect(rect, color=(0.8, 0.4, 0.4), width=1.2, dashes="[3 3] 0")
        writer.page.insert_text((rect.x0 + 10, rect.y0 + 22), "First-page screenshot pending",
                                fontname="hebo", fontsize=10, color=(0.7, 0.2, 0.2))
        writer.page.insert_text((rect.x0 + 10, rect.y0 + 40), "run scripts/shot_items.py, then rebuild",
                                fontname="helv", fontsize=8.5, color=(0.5, 0.5, 0.5))
        writer.y = rect.y1 + 6
        return
    w, h = PAGE_W - MARGIN_L - MARGIN_R, None
    im = Image.open(jpg)
    h = w * im.height / im.width
    max_h = min(430, PAGE_H - MARGIN_B - writer.y - 26)
    if h > max_h:
        h = max_h
        w = h * im.width / im.height
    writer.ensure(h + 18)
    x0 = MARGIN_L + (CONTENT_W - w) / 2
    rect = fitz.Rect(x0, writer.y, x0 + w, writer.y + h)
    writer.page.insert_image(rect, filename=str(jpg))
    writer.page.draw_rect(rect, color=(0.8, 0.8, 0.8), width=0.5)
    writer.y = rect.y1 + 6


# --------------------------------------------------------------------------- #
# document
# --------------------------------------------------------------------------- #
def cover(writer: Writer) -> None:
    writer.y += 24
    writer.heading(STU["assignment"], size=20, rule=False, space_after=2)
    writer.para(STU["course"], size=12.5, color=(0.2, 0.2, 0.2), space_after=18)

    rows = [
        ("Name", STU["name"]),
        ("UID", STU["uid"]),
        ("Tutorial group", STU["tutorial"]),
        ("Prepared", STU["generated"]),
        ("Due", STU["due"]),
        ("Submission", "Single PDF via Moodle"),
    ]
    for k, v in rows:
        writer.page.insert_text((MARGIN_L, writer.y + 11), f"{k}:", fontname="hebo", fontsize=10)
        writer.page.insert_text((MARGIN_L + 110, writer.y + 11), v, fontname="helv", fontsize=10)
        writer.y += 17

    writer.y += 12
    writer.para(
        "This portfolio contains ten clippings from the general-public mass media, "
        "each published on or after 19 September 2026. Every item names mathematics explicitly; "
        "none comes from a specialist science outlet, an expert-authored platform, or a personal blog. "
        "Four clippings are in English and six in Chinese; the Chinese items carry an English "
        "description and a translation of the quoted passage.",
        size=10.5, space_after=12,
    )

    writer.label("CONTENTS")
    for it in ITEMS:
        short = it["outlet"].split(" (")[0]
        line = f"{it['id']:>2}. {short}  -  {it['date']}  -  {it['language']}  -  {', '.join(it['clos'])}"
        writer.page.insert_text(
            (MARGIN_L, writer.y + 10), line,
            fontname="china-t" if is_cjk(line) else "helv", fontsize=9.5,
        )
        writer.y += 15

    writer.y += 8
    writer.label("COURSE LEARNING OUTCOMES COVERED")
    clo_rows = [
        ("CLO1", "beauty, utility and the \"Way\" of mathematics"),
        ("CLO2", "mathematics as a work of human culture"),
        ("CLO3", "interplay with other areas of human culture"),
        ("CLO4", "role of mathematics in the development of civilization"),
    ]
    for code, desc in clo_rows:
        ids = ", ".join(str(it["id"]) for it in ITEMS if code in it["clos"])
        writer.page.insert_text((MARGIN_L, writer.y + 10), f"{code}", fontname="hebo", fontsize=9)
        writer.page.insert_text((MARGIN_L + 45, writer.y + 10), f"{desc}  (items {ids})",
                                fontname="helv", fontsize=9)
        writer.y += 14

    writer.y += 10
    writer.para(
        "Access note: every article was publicly readable at the time of capture; the full text is "
        "reproduced below each first-page image, so no paywall blocks the grader. Screenshots were "
        "taken on 26 November 2026 and the corresponding URLs are printed with each item.",
        size=9, color=(0.35, 0.35, 0.35),
    )


def item_block(writer: Writer, it: dict, allow_missing: bool) -> None:
    writer.new_page()
    writer.heading(f"Item {it['id']}", size=11, rule=False, space_after=2)
    writer.heading(it["title"], size=14, rule=True, space_after=8)

    meta = [
        ("Source", it["outlet"]),
        ("Date", it["date"]),
        ("Language", "English" if it["language"] == "EN" else "Chinese (English translation provided)"),
        ("URL", it["url"]),
    ]
    for k, v in meta:
        writer.ensure(14)
        writer.page.insert_text((MARGIN_L, writer.y + 9), f"{k}:", fontname="hebo", fontsize=9)
        # URL may wrap
        x = MARGIN_L + 58
        fkey = "regular" if is_cjk(v) else "latin"
        f = writer.fonts[fkey]
        for line in wrap_line(v, f, 9, PAGE_W - MARGIN_R - x)[:4]:
            writer.page.insert_text((x, writer.y + 9), line,
                                    fontname=writer.pdf_font[fkey], fontsize=9)
            writer.y += 12
        if k != "URL":
            writer.y += 12
    writer.y += 6

    place_shot(writer, it["id"], allow_missing)
    writer.para(f"Picture of the first page (captured {STU['generated']}).", size=8,
                color=(0.45, 0.45, 0.45), space_after=10)

    writer.label("FULL TEXT")
    text = clean_text((BUILD / "text" / f"{it['id']:02d}.txt").read_text(encoding="utf-8"))
    for para in to_paragraphs(text, it["language"]):
        writer.para(para, size=10, leading=14.5, space_after=5)

    if it.get("translation_en"):
        writer.y += 2
        writer.label("ENGLISH DESCRIPTION / TRANSLATION")
        writer.para(it["translation_en"], size=10, leading=14.5, space_after=8)

    writer.y += 2
    writer.label("NOTE: HOW THIS CLIPPING RELATES TO MATHEMATICS")
    writer.para(it["paragraph_en"], size=10.5, leading=15.5, space_after=8)

    writer.label("QUOTE FROM THE ARTICLE")
    writer.para(f"\u201c{it['quote']}\u201d", size=10, leading=15, space_after=2)
    if it.get("quote_translation"):
        writer.para(f"Translation: \u201c{it['quote_translation']}\u201d", size=9.5, leading=14,
                    color=(0.3, 0.3, 0.3), space_after=6)


def sources_page(writer: Writer) -> None:
    writer.new_page()
    writer.heading("Sources at a glance", size=15)
    writer.para("All URLs were accessed on 26 November 2026. Chinese titles are given as published.",
                size=9, color=(0.35, 0.35, 0.35), space_after=10)
    writer.page.insert_text((MARGIN_L, writer.y + 9), "#", fontname="hebo", fontsize=8.5); 
    writer.page.insert_text((MARGIN_L + 22, writer.y + 9), "Source", fontname="hebo", fontsize=8.5)
    writer.page.insert_text((MARGIN_L + 120, writer.y + 9), "Date", fontname="hebo", fontsize=8.5)
    writer.page.insert_text((MARGIN_L + 190, writer.y + 9), "Language", fontname="hebo", fontsize=8.5)
    writer.y += 14
    for it in ITEMS:
        writer.ensure(36)
        writer.page.insert_text((MARGIN_L, writer.y + 9), str(it["id"]), fontname="helv", fontsize=8.5)
        writer.page.insert_text((MARGIN_L + 22, writer.y + 9), it["outlet"],
                                fontname="china-t" if is_cjk(it["outlet"]) else "helv", fontsize=8.5)
        writer.page.insert_text((MARGIN_L + 120, writer.y + 9), it["date"], fontname="helv", fontsize=8.5)
        writer.page.insert_text((MARGIN_L + 190, writer.y + 9), it["language"], fontname="helv", fontsize=8.5)
        writer.y += 12
        f = writer.fonts["latin"]
        for line in wrap_line(it["url"], f, 7.5, CONTENT_W - 22)[:3]:
            writer.page.insert_text((MARGIN_L + 22, writer.y + 7), line, fontname="helv", fontsize=7.5,
                                    color=(0.35, 0.35, 0.5))
            writer.y += 10
        writer.y += 6


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--allow-missing-shots", action="store_true")
    ap.add_argument("--out", default=str(ROOT / f"Assignment02-{STU['name'].split(' (')[0]} - {STU['uid']}.pdf"))
    args = ap.parse_args()

    out = ROOT / "Assignment02-Dai Yuxuan-3036292116.pdf"
    doc = fitz.open()
    doc.set_metadata({
        "title": "CCST5037 Assignment 2 - Mathematical Articles",
        "author": f"{STU['name']} ({STU['uid']})",
        "subject": STU["course"],
        "creator": "scripts/build_pdf.py",
    })
    writer = Writer(doc)
    cover(writer)

    toc = [[1, "Cover", 1]]
    for it in ITEMS:
        item_block(writer, it, args.allow_missing_shots)
        toc.append([1, f"Item {it['id']}: {it['title'][:60]}", writer.page_no])
    sources_page(writer)
    toc.append([1, "Sources at a glance", writer.page_no])
    doc.set_toc(toc)
    doc.save(out, garbage=4, deflate=True)
    doc.close()
    print(f"wrote {out} ({out.stat().st_size/1024:.0f} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
