# -*- coding: utf-8 -*-
"""Compare a volume before/after reformatting: headings, coverage lines, numbers, length."""
import re, sys, collections, os

def load(p): return open(p, encoding="utf-8").read()

def stats(t):
    heads = [l.strip() for l in t.splitlines() if l.startswith("## ") or l.startswith("### ")]
    cov = [l.strip() for l in t.splitlines() if l.startswith("> 源:")]
    body = re.sub(r"(?m)^\s*\d+\.\s", "", t)   # ignore ordered-list markers
    nums = collections.Counter(re.findall(r"\d+", body))
    han = len(re.findall(r"[\u4e00-\u9fff]", t))
    labels = {k: len(re.findall(r"\*\*" + k + r"\*\*", t)) for k in ["承接", "矛盾", "机制", "算一遍", "取舍", "考场落点", "下一节"]}
    secs = len([l for l in t.splitlines() if l.startswith("### §")])
    return heads, cov, nums, han, labels, secs

def main(old, new):
    ho, co, no, ho_han, lo, so = stats(load(old))
    hn, cn, nn, hn_han, ln, sn = stats(load(new))
    ok = True
    if ho != hn:
        ok = False
        print("HEADINGS DIFF")
        for a, b in zip(ho, hn):
            if a != b: print("  old:", a, "\n  new:", b)
        if len(ho) != len(hn): print("  count", len(ho), "->", len(hn))
    if co != cn:
        ok = False
        print("COVERAGE DIFF")
        for a, b in zip(co, cn):
            if a != b: print("  old:", a, "\n  new:", b)
        if len(co) != len(cn): print("  count", len(co), "->", len(cn))
    if no != nn:
        ok = False
        missing = no - nn; extra = nn - no
        print("NUMBER TOKENS DIFF; missing(top):", list(missing.items())[:15])
        print("              extra(top):", list(extra.items())[:15])
    if lo != ln:
        ok = False
        print("BEAT LABEL COUNTS DIFF:", lo, "->", ln)
    if so != sn:
        ok = False
        print("SECTION COUNT DIFF:", so, "->", sn)
    ratio = hn_han / ho_han if ho_han else 0
    print(f"han chars {ho_han} -> {hn_han} (ratio {ratio:.3f}); sections {sn}; headings {len(hn)}; coverage lines {len(cn)}")
    if ratio < 0.97:
        ok = False
        print("WARNING: content shrank >3%")
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
