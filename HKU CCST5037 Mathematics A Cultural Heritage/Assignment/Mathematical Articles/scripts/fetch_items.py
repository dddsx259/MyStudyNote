#!/usr/bin/env python3
"""Fetch the 10 clippings for CCST5037 Assignment 2.

Saves raw HTML + plain text under build/, and writes build/meta.json with
title / outlet / date / body length / explicit-maths sentences.

Network: uses HTTP(S)_PROXY if set, otherwise 127.0.0.1:7897.
Requires: lxml (use the DSH bundled Python if the system Python lacks lxml).
"""

from __future__ import annotations

import gzip
import html as ihtml
import json
import os
import re
import sys
import time
import urllib.request
from pathlib import Path

from lxml import html as lxml_html

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"
PROXY = os.environ.get("HTTPS_PROXY") or os.environ.get("HTTP_PROXY") or "http://127.0.0.1:7897"
UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

ITEMS = [
    (1, "BBC News", "EN", "https://www.bbc.com/news/articles/c6pqr2g7w059o",
     '//main[@id="bbc-main"]//article'),
    (2, "NPR", "EN", "https://www.npr.org/2026/10/21/nx-s1-5995392/ai-is-shaking-up-the-field-of-mathematics-but-what-comes-next",
     '//article'),
    (3, "BBC News", "EN", "https://www.bbc.com/news/articles/cwj34rxmdz52o",
     '//main[@id="bbc-main"]//article'),
    (4, "CBC News", "EN", "https://www.cbc.ca/news/canada/sliding-math-scores-9.7366473",
     '//div[contains(@class,"story")]'),
    (5, "明報", "ZH", "https://news.mingpao.com/pns/%e6%95%99%e8%82%b2/article/20261106/s00011/1793902710478",
     '//div[@id="blockcontent"]'),
    (6, "明報", "ZH", "https://news.mingpao.com/pns/%e6%b8%af%e8%81%9e/article/20261103/s00002/1793639812708",
     '//div[@id="blockcontent"]'),
    (7, "香港01", "ZH", "https://www.hk01.com/%E5%B0%88%E4%B8%8A%E6%95%99%E8%82%B2/60409452",
     '//article[@id="article-content-section"]'),
    (8, "香港01", "ZH", "https://www.hk01.com/%E7%86%B1%E7%88%86%E8%A9%B1%E9%A1%8C/60407756",
     '//article[@id="article-content-section"]'),
    (9, "明報", "ZH", "https://news.mingpao.com/pns/%e5%89%af%e5%88%8a/article/20261115/s00005/1794671473797",
     '//div[@id="blockcontent"]'),
    (10, "香港01", "ZH", "https://www.hk01.com/%E7%86%B1%E7%88%86%E8%A9%B1%E9%A1%8C/60412458",
     '//article[@id="article-content-section"]'),
]

MATH_RE = re.compile(r"數學|数学|maths?\b|mathematic", re.I)


def make_opener() -> urllib.request.OpenerDirector:
    opener = urllib.request.build_opener(
        urllib.request.ProxyHandler({"http": PROXY, "https": PROXY})
    )
    opener.addheaders = [
        ("User-Agent", UA),
        ("Accept", "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"),
        ("Accept-Language", "zh-HK,zh;q=0.9,en;q=0.8"),
        ("Accept-Encoding", "gzip"),
    ]
    return opener


def fetch(opener, url: str) -> tuple[str, str]:
    resp = opener.open(url, timeout=40)
    raw = resp.read()
    if resp.headers.get("Content-Encoding") == "gzip":
        raw = gzip.decompress(raw)
    return raw.decode("utf-8", "replace"), resp.geturl()


def pick_title(doc, raw: str) -> str:
    for expr in ('//meta[@property="og:title"]/@content', "//h1", "//title"):
        vals = doc.xpath(expr)
        if vals:
            val = vals[0] if isinstance(vals[0], str) else vals[0].text_content()
            val = ihtml.unescape(" ".join(val.split())).strip()
            if val:
                return val
    return ""



def clean_text(n: int, text: str, title: str) -> str:
    """Trim page furniture (navigation, share bars, related links)."""
    t = " ".join(text.split())
    junk = [
        r"ShareSave(?:Add as preferred on Google)?",
        r"Add as preferred on Google",
        r"\d+ (?:days?|hours?|minutes?) ago",
        r"Technology reporterReuters",
        r"Education and arts correspondent, BBC News NI",
        r"BBC News NI",
        r"prevnext",
        r"prev next",
        r"Sponsor Message",
        r"Toggle more options",
        r"Download Embed",
        r"Listen · \d+:\d+",
        r"在Google 追蹤《香港01》",
    ]
    for pat in junk:
        t = re.sub(pat, " ", t)

    def cut_after(marker: str) -> None:
        nonlocal t
        i = t.find(marker)
        if i >= 0:
            t = t[i + len(marker):]

    def cut_before(marker: str) -> None:
        nonlocal t
        i = t.find(marker)
        if i >= 0:
            t = t[:i]

    if n in (5, 6, 9):  # 明報
        cut_after("發布日期")
        # drop the date itself (e.g. 2026年11月6日星期五)
        t = re.sub(r"^\s*\d{4}年\d{1,2}月\d{1,2}日星期[一二三四五六日]\s*", "", t)
        for marker in ("相關字詞", "日報新聞-相關報道", "上 / 下一篇新聞"):
            cut_before(marker)
    elif n in (7, 8, 10):  # 香港01
        cut_before("邵逸夫獎｜中國陳竺") if n == 7 else None
        if n == 8:
            cut_before("六合彩投注攻略｜")
        if n == 10:
            cut_before("【小學IQ題】")
        t = t.replace("2026年度邵逸夫獎得主獎項得主獲獎原因", " ")
    elif n == 4:  # CBC
        cut_after("teaching math")
        for marker in ("About CBC Accessibility", "©2026 CBC/Radio-Canada", "More Stories"):
            cut_before(marker)
    elif n == 2:  # NPR transcript
        cut_before("NPR cannot guarantee transcripts")
    elif n in (1, 3):  # BBC
        t = re.sub(r"^.*?(?=In a year of AI solving maths problems|Cara is hoping)", "", t)
    return " ".join(t.split())


def main() -> int:
    (BUILD / "raw").mkdir(parents=True, exist_ok=True)
    (BUILD / "text").mkdir(parents=True, exist_ok=True)
    opener = make_opener()
    meta = []
    for n, outlet, lang, url, selector in ITEMS:
        raw = final_url = None
        last_exc = None
        for attempt in range(3):
            try:
                raw, final_url = fetch(opener, url)
                break
            except Exception as exc:  # noqa: BLE001
                last_exc = exc
                time.sleep(2 * (attempt + 1))
        if raw is None:
            print(f"[{n}] FETCH FAILED: {last_exc!r}")
            meta.append({"id": n, "outlet": outlet, "url": url, "ok": False, "error": repr(last_exc)})
            continue
        doc = lxml_html.fromstring(raw)
        for bad in doc.xpath("//script|//style|//noscript|//iframe"):
            bad.drop_tree()
        els = doc.xpath(selector)
        if els:
            body = " ".join(els[0].text_content().split())
            used = selector
        else:
            body = " ".join(doc.text_content().split())
            used = "FULLPAGE"
        title = pick_title(doc, raw)
        pub = re.search(r'datePublished["\':\s]+([^"\'<>,]+)', raw)
        visible = re.search(r"(?:发布|發布)日期\s*[：:]\s*([0-9]{4}年[0-9]{1,2}月[0-9]{1,2}日)", raw)
        visible2 = re.search(r"(?:出版|发布|發布)\s*[：:]\s*([0-9]{4}-[0-9]{1,2}-[0-9]{1,2})", raw)
        quotes = re.findall(
            r"[^。.!?！？]{0,90}(?:數學|数学|maths?\b|mathematic)[^。.!?！？]{0,90}[。.!?！？]",
            body, re.I,
        )
        record = {
            "id": n,
            "outlet": outlet,
            "language": lang,
            "url": final_url,
            "requested_url": url,
            "ok": len(body) >= 600,
            "used_selector": used,
            "title": title,
            "date_published": pub.group(1) if pub else None,
            "date_visible": (visible.group(1) if visible else (visible2.group(1) if visible2 else None)),
            "chars": len(body),
            "math_hits": len(MATH_RE.findall(body)),
            "quote_candidates": [q.strip() for q in quotes[:4]],
        }
        body = clean_text(n, body, title)
        record["chars"] = len(body)
        record["math_hits"] = len(MATH_RE.findall(body))
        quotes = re.findall(
            r"[^。.!?！？]{0,90}(?:數學|数学|maths?\b|mathematic)[^。.!?！？]{0,90}[。.!?！？]",
            body, re.I,
        )
        record["quote_candidates"] = [q.strip() for q in quotes[:4]]
        (BUILD / "raw" / f"{n:02d}.html").write_text(raw, encoding="utf-8")
        (BUILD / "text" / f"{n:02d}.txt").write_text(body + "\n", encoding="utf-8")
        meta.append(record)
        print(f"[{n}] ok={record['ok']} chars={record['chars']:6d} math={record['math_hits']:3d} "
              f"pub={record['date_published']} vis={record['date_visible']} | {title[:58]}")
    (BUILD / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    bad = [m for m in meta if not m.get("ok")]
    print(f"\n{len(meta) - len(bad)}/10 fetched OK")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
