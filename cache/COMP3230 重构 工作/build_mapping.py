#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Parse 卷1-卷4, build D/T -> § mapping, verify 354 coverage, emit tables."""
import glob
import json
import os
import re
import sys

FR = "/Users/dddsx259/work/My Study Notes/HKU COMP3230 Principles of operating systems/final-review"
OUT = "/Users/dddsx259/work/My Study Notes/cache/COMP3230 重构 工作"

COUNT = {
    "P01": (35, 15), "P02": (24, 28), "P03": (23, 18), "P04": (25, 18),
    "P05": (26, 16), "P06": (27, 16), "P07": (26, 16), "P08": (26, 15),
}

sec_re = re.compile(r"^###\s+§(\d+)\s+(.+?)\s*$")
cov_re = re.compile(r"P(0[1-8])\s+([DT])(\d+)(?:\s*[–\-]\s*(?:[DT])?(\d+))?")
src_re = re.compile(r"^>\s*源[:：]\s*(.*)$")

def main():
    vols = sorted(glob.glob(os.path.join(FR, "卷[1-4]*.md")))
    if not vols:
        print("NO VOLUMES"); sys.exit(1)
    sections = []   # (vol, sec, title, src, cov_text, line_no)
    for v in vols:
        vname = os.path.basename(v)
        lines = open(v, encoding="utf-8").read().splitlines()
        cur = None
        for i, ln in enumerate(lines, 1):
            m = sec_re.match(ln)
            if m:
                cur = {"vol": vname, "sec": int(m.group(1)), "title": m.group(2), "line": i, "src": "", "cov": ""}
                sections.append(cur)
                continue
            if cur is None:
                continue
            ms = src_re.match(ln)
            if ms:
                cur["src"] = ms.group(1)
                cm = re.search(r"覆盖[:：]\s*(.*)$", ms.group(1))
                if cm:
                    cur["cov"] = cm.group(1)
    # build mapping
    mapping = {}
    dup = []
    unknown = []
    for s in sections:
        for m in cov_re.finditer(s["cov"]):
            part = "P" + m.group(1)
            kind = m.group(2)
            a = int(m.group(3))
            b = int(m.group(4)) if m.group(4) else a
            if b < a or b - a > 40:
                unknown.append((s["vol"], s["sec"], m.group(0)))
                continue
            for n in range(a, b + 1):
                key = (part, kind, n)
                if key in mapping:
                    dup.append((key, mapping[key], s["sec"]))
                else:
                    mapping[key] = s["sec"]
    # verify
    missing = []
    for part, (nd, nt) in COUNT.items():
        for kind, cnt in (("D", nd), ("T", nt)):
            for n in range(1, cnt + 1):
                if (part, kind, n) not in mapping:
                    missing.append((part, kind, n))
    print(f"volumes={len(vols)} sections={len(sections)} mapped={len(mapping)} dup={len(dup)} missing={len(missing)}")
    if dup:
        print("DUP:", dup[:10])
    if missing:
        print("MISSING:", missing[:40])
    if unknown:
        print("UNPARSED:", unknown[:10])
    # sec continuity
    secs = [s["sec"] for s in sections]
    expect = list(range(1, len(secs) + 1))
    if secs != expect:
        print("SEC NON-CONTIGUOUS:", [ (i+1,x) for i,x in enumerate(secs) if x != i+1 ][:10])
    # emit
    data = {
        "sections": sections,
        "map": {f"{p}-{k}{n}": v for (p, k, n), v in sorted(mapping.items())},
        "dup": dup, "missing": missing,
    }
    json.dump(data, open(os.path.join(OUT, "mapping.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # 00 index table
    rows = ["| § | 标题 | 卷 | 源 |", "|---|---|---|---|"]
    for s in sections:
        rows.append(f"| §{s['sec']} | {s['title']} | {s['vol'][:2]} | {s['src'].split('|')[0].replace('> 源:','').strip()[:60]} |")
    open(os.path.join(OUT, "sec_index.md"), "w", encoding="utf-8").write("\n".join(rows) + "\n")
    # per-volume counts
    from collections import Counter
    c = Counter((s["vol"], p, k) for s in sections for m in cov_re.finditer(s["cov"])
                for p in ["P"+m.group(1)] for k in [m.group(2)]
                for n in [int(m.group(3))] for _ in [0])
    print("done -> mapping.json / sec_index.md")

if __name__ == "__main__":
    main()
