#!/usr/bin/env python3
"""Capture first-page (and full-page) screenshots for the 10 clippings.

Uses Playwright's headless Chromium with the local proxy. Saves:
  build/shots/NN_page1.png   viewport capture starting at the article headline
  build/shots/NN_full.png    full-page capture (capped)

Run with the project venv:
  PLAYWRIGHT_BROWSERS_PATH=0 .venv/bin/python scripts/shot_items.py
"""

from __future__ import annotations

import json
import os
import re
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"
PROXY = os.environ.get("HTTPS_PROXY") or os.environ.get("HTTP_PROXY") or "http://127.0.0.1:7897"
DATA = json.loads((ROOT / "scripts" / "items.json").read_text(encoding="utf-8"))
META_PATH = BUILD / "meta.json"
META = {m["id"]: m for m in json.loads(META_PATH.read_text(encoding="utf-8"))} if META_PATH.exists() else {}

UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

REMOVE_JS = """
() => {
  const kill = [
    '#articlelogin', '.articlelogin', '[id*=cookie]', '[class*=cookie]',
    '[class*=consent]', '[class*=paywall]', '[class*=subscribe-popup]',
    '[class*=app-download]', '[class*=download-app]', '[id*=popup]',
    '[class*=overlay]', '[class*=modal]'
  ];
  kill.forEach(sel => document.querySelectorAll(sel).forEach(el => {
    const cs = getComputedStyle(el);
    if (cs.position === 'fixed' || cs.position === 'sticky') el.remove();
  }));
  // remove fixed elements that cover a large share of the viewport
  document.querySelectorAll('body > *').forEach(el => {
    const cs = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    if ((cs.position === 'fixed' || cs.position === 'sticky') &&
        r.width * r.height > 0.35 * innerWidth * innerHeight) el.remove();
  });
}
"""


def main() -> int:
    (BUILD / "shots").mkdir(parents=True, exist_ok=True)
    ok, manual = [], []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(
            headless=True,
            proxy={"server": PROXY},
            args=["--disable-blink-features=AutomationControlled", "--hide-scrollbars",
                  "--disable-http2"],
        )
        context = browser.new_context(
            viewport={"width": 1440, "height": 1800},
            device_scale_factor=2,
            user_agent=UA,
            locale="zh-HK",
            timezone_id="Asia/Hong_Kong",
        )
        for item in DATA["items"]:
            n = item["id"]
            meta = META.get(n, {})
            url = meta.get("url") or item["url"]
            page = context.new_page()
            try:
                try:
                    page.goto(url, wait_until="commit", timeout=60000)
                    page.wait_for_load_state("domcontentloaded", timeout=45000)
                except Exception:
                    if n == 4:
                        raw = (BUILD / "raw" / "04.html").read_text(encoding="utf-8")
                        raw = raw.replace("<head>", '<head><base href="https://www.cbc.ca/">', 1)
                        page.set_content(raw, wait_until="load")
                        page.wait_for_timeout(2500)
                    else:
                        raise
                page.wait_for_timeout(3000)
                page.evaluate(REMOVE_JS)
                page.wait_for_timeout(400)
                # align the capture at the article headline
                page.evaluate(
                    "() => { const h = document.querySelector('h1');"
                    " if (h) { const y = h.getBoundingClientRect().top + window.scrollY;"
                    " window.scrollTo(0, Math.max(0, y - 110)); } else window.scrollTo(0,0); }"
                )
                page.wait_for_timeout(800)
                h1_top = page.evaluate(
                    "() => { const h = document.querySelector('h1');"
                    " return h ? h.getBoundingClientRect().top : null; }"
                )
                print(f"[{n}] h1_top={h1_top}")
                title = page.title()
                text = page.evaluate("() => document.body.innerText.slice(0, 4000)")
                if re.search(r"just a moment|access denied|attention required|captcha", title + text, re.I):
                    raise RuntimeError("bot/captcha page")
                page.screenshot(path=str(BUILD / "shots" / f"{n:02d}_page1.png"))
                # full page, capped to avoid gigantic images
                height = page.evaluate("() => Math.min(document.body.scrollHeight, 14000)")
                page.screenshot(
                    path=str(BUILD / "shots" / f"{n:02d}_full.png"),
                    clip={"x": 0, "y": 0, "width": 1440, "height": height},
                )
                ok.append(n)
                print(f"[{n}] captured: {title[:70]}")
            except Exception as exc:  # noqa: BLE001
                manual.append((n, repr(exc)))
                print(f"[{n}] MANUAL NEEDED: {exc!r}")
            finally:
                page.close()
        context.close()
        browser.close()
    print(f"\ncaptured {len(ok)}/10; manual: {[n for n, _ in manual]}")
    return 0 if not manual else 2


if __name__ == "__main__":
    raise SystemExit(main())
