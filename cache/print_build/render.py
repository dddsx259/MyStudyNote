# -*- coding: utf-8 -*-
"""Render built HTML files to PDF with Chrome (Playwright) — A4, footer page numbers."""
import json, os, sys
from playwright.sync_api import sync_playwright

BUILD = "/Users/dddsx259/work/My Study Notes/cache/print_build"
OUT = "/Users/dddsx259/work/My Study Notes/HKU COMP3230 Principles of operating systems/print/pdf"
CHROME = os.path.join(BUILD, "chrome", "chrome-mac-arm64", "Google Chrome for Testing.app", "Contents", "MacOS", "Google Chrome for Testing")

os.makedirs(OUT, exist_ok=True)
jobs = json.load(open(os.path.join(BUILD, "html", "jobs.json"), encoding="utf-8"))

FOOTER = """<div style="width:100%;font-size:8px;color:#555;font-family:-apple-system,'PingFang SC',sans-serif;text-align:center;margin:0 12mm;">
<span class="pageNumber"></span> / <span class="totalPages"></span></div>"""
HEADER = """<div style="width:100%;font-size:7.5px;color:#777;font-family:-apple-system,'PingFang SC',sans-serif;text-align:center;margin:0 12mm;">
__TITLE__</div>"""

with sync_playwright() as p:
    browser = p.chromium.launch(
        executable_path=CHROME,
        headless=True,
        args=["--no-sandbox", "--disable-gpu", "--font-render-hinting=none"],
    )
    page = browser.new_page()
    for i, j in enumerate(jobs, 1):
        page.goto("file://" + j["html"], wait_until="load", timeout=120000)
        page.wait_for_function("window.__MATH_READY__ === true", timeout=120000)
        page.emulate_media(media="print")
        pdf_path = os.path.join(OUT, os.path.splitext(os.path.basename(j["html"]))[0] + ".pdf")
        page.pdf(
            path=pdf_path,
            format="A4",
            print_background=True,
            display_header_footer=True,
            header_template=HEADER.replace("__TITLE__", j["title"].replace("&", "&amp;").replace("<", "&lt;")),
            footer_template=FOOTER,
            margin={"top": "14mm", "bottom": "15mm", "left": "11mm", "right": "11mm"},
            prefer_css_page_size=False,
        )
        print(f"[{i}/{len(jobs)}] {os.path.basename(pdf_path)}")
    browser.close()
print("DONE")
