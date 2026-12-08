#!/usr/bin/env python3
"""Strict checks for the CCST5037 Assignment 2 deliverables.

Usage:  python3 scripts/validate.py --strict
Exit code 0 = all checks pass; 1 = at least one failure.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

try:
    import fitz  # PyMuPDF
except ImportError:  # pragma: no cover
    import pymupdf as fitz  # type: ignore

from PIL import Image, ImageStat

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"
DATA = json.loads((ROOT / "scripts" / "items.json").read_text(encoding="utf-8"))
ITEMS = DATA["items"]
STU = DATA["student"]
PDF = ROOT / "Assignment02-Dai Yuxuan-3036292116.pdf"
NORM = lambda s: re.sub(r"\s+", "", s)  # noqa: E731


class Checker:
    def __init__(self) -> None:
        self.failures: list[str] = []
        self.notes: list[str] = []

    def check(self, cond: bool, msg: str) -> None:
        if not cond:
            self.failures.append(msg)

    def note(self, msg: str) -> None:
        self.notes.append(msg)


def check_items(c: Checker) -> None:
    c.check(len(ITEMS) == 10, f"expected 10 items, got {len(ITEMS)}")
    ids = [it["id"] for it in ITEMS]
    c.check(ids == list(range(1, 11)), f"item ids not 1..10: {ids}")
    c.check(len({it["url"] for it in ITEMS}) == 10, "duplicate URLs")
    clos = set()
    for it in ITEMS:
        d = it["date"]
        c.check(d >= "2026-09-19", f"item {it['id']} date {d} before 2026-09-19")
        c.check(it["language"] in {"EN", "ZH"}, f"item {it['id']} bad language")
        c.check(bool(it["clos"]), f"item {it['id']} has no CLO")
        clos.update(it["clos"])
        text_path = BUILD / "text" / f"{it['id']:02d}.txt"
        c.check(text_path.exists(), f"missing text for item {it['id']}")
        if not text_path.exists():
            continue
        text = text_path.read_text(encoding="utf-8")
        c.check(len(text) >= 250, f"item {it['id']} text too short ({len(text)})")
        c.check(bool(re.search(r"數學|数学|maths?\b|mathematic", text, re.I)),
                f"item {it['id']} no explicit maths keyword")
        c.check(it["quote"] in text, f"item {it['id']} quote not found verbatim")
        if it["language"] == "ZH":
            c.check(bool(it.get("translation_en")), f"item {it['id']} missing English translation")
            c.check(bool(it.get("quote_translation")), f"item {it['id']} missing quote translation")
        words = len(it["paragraph_en"].split())
        c.check(150 <= words <= 260, f"item {it['id']} paragraph {words} words")
        labels = set(re.findall(r"Course Learning Outcome (\d)", it["paragraph_en"]))
        c.check(bool(labels), f"item {it['id']} paragraph names no CLO")
        c.check(not re.search(r"\[(?:TITLE|DATE|QUOTE|SOURCE|INSERT)", it["paragraph_en"]),
                f"item {it['id']} still has placeholders")
    c.check(clos == {"CLO1", "CLO2", "CLO3", "CLO4"}, f"CLO coverage incomplete: {sorted(clos)}")


def check_shots(c: Checker) -> None:
    for it in ITEMS:
        p = BUILD / "shots" / f"{it['id']:02d}_page1.png"
        c.check(p.exists(), f"missing screenshot {p.name}")
        if not p.exists():
            continue
        im = Image.open(p).convert("L")
        st = ImageStat.Stat(im)
        c.check(im.width >= 1400, f"{p.name} width {im.width} < 1400")
        c.check(p.stat().st_size > 100_000, f"{p.name} file too small")
        c.check(st.stddev[0] > 12, f"{p.name} looks blank (stddev {st.stddev[0]:.1f})")


def check_pdf(c: Checker, strict: bool) -> None:
    c.check(PDF.exists(), f"missing PDF {PDF.name}")
    if not PDF.exists():
        return
    size_kb = PDF.stat().st_size / 1024
    c.check(size_kb < 20_000, f"PDF too large: {size_kb:.0f} KB")
    doc = fitz.open(PDF)
    c.check(15 <= doc.page_count <= 45, f"PDF pages {doc.page_count} outside 15..45")
    raw_full = "".join(p.get_text() for p in doc)
    full = NORM(raw_full)
    for it in ITEMS:
        c.check(f"Item {it['id']}" in raw_full, f"PDF missing heading Item {it['id']}")
        c.check(NORM(it["quote"]) in full, f"PDF missing quote for item {it['id']}")
        text = (BUILD / "text" / f"{it['id']:02d}.txt").read_text(encoding="utf-8")
        text = re.sub(r"^Technology\s+", "", text)
        norm = NORM(text)
        for name, probe in (("start", norm[:60]), ("middle", norm[len(norm)//2:len(norm)//2+60]),
                            ("end", norm[-60:])):
            c.check(probe in full, f"PDF missing {name} of item {it['id']} full text")
    for key in (STU["name"].split(" (")[0], STU["uid"], "Toby 01"):
        c.check(key in raw_full, f"PDF cover missing {key}")
    c.check(sum(1 for p in doc if p.get_image_info()) >= 10, "PDF has fewer than 10 first-page images")
    c.check(len(doc.get_toc()) >= 12, f"PDF bookmarks {len(doc.get_toc())} < 12")
    # non-footer text must stay inside the right margin
    bad = 0
    for p in doc:
        for b in p.get_text("blocks"):
            if b[4].startswith("CCST5037 Assignment 2 -"):
                continue
            if b[2] > 552:
                bad += 1
    c.check(bad == 0, f"{bad} text blocks cross the right margin")
    if strict:
        c.check(all((ROOT / m).exists() for m in
                    ["Assignment02 mathematical articles 题目理解.md",
                     "Assignment02 mathematical articles 解答.md"]),
                "missing companion markdown")
    c.note(f"PDF: {doc.page_count} pages, {size_kb:.0f} KB, {len(doc.get_toc())} bookmarks")
    doc.close()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", action="store_true")
    args = ap.parse_args()
    c = Checker()
    check_items(c)
    check_shots(c)
    check_pdf(c, args.strict)
    for n in c.notes:
        print("NOTE", n)
    if c.failures:
        print(f"\n{len(c.failures)} FAILURE(S):")
        for f in c.failures:
            print(" -", f)
        return 1
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
