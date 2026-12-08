# -*- coding: utf-8 -*-
import html, os, re, sys, json
from markdown_it import MarkdownIt

SRC = "/Users/dddsx259/work/My Study Notes/HKU COMP3230 Principles of operating systems/print"
OUT = "/Users/dddsx259/work/My Study Notes/cache/print_build/html"
os.makedirs(OUT, exist_ok=True)

md = MarkdownIt("commonmark", {"html": False, "linkify": False, "typographer": False})
md.enable("table")
md.enable("strikethrough")

store = {}
def tok(kind, text):
    key = f"\u0001{kind}{len(store)}\u0001"
    store[key] = (kind, text)
    return key

def protect(text):
    # fenced code
    def f(m):
        lang = m.group(1) or ""
        return tok("pre", (lang, m.group(2)))
    text = re.sub(r"```([^\n`]*)\n(.*?)```", f, text, flags=re.S)
    # inline code
    def ic(m):
        return tok("code", m.group(1))
    text = re.sub(r"`([^`\n]+)`", ic, text)
    # display math $$...$$
    def dm(m):
        return tok("dmath", m.group(1))
    text = re.sub(r"\$\$(.+?)\$\$", dm, text, flags=re.S)
    # inline math $...$ (same line, no $ inside)
    def im(m):
        return tok("imath", m.group(1))
    text = re.sub(r"\$([^$\n]+?)\$", im, text)
    return text

def esc_math(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def restore(text):
    def rep(m):
        key = m.group(0)
        if key not in store:
            return key
        kind, val = store[key]
        if kind == "pre":
            lang, body = val
            cls = f' class="language-{html.escape(lang)}"' if lang else ""
            return f"<pre><code{cls}>{html.escape(body)}</code></pre>"
        if kind == "code":
            return f"<code>{html.escape(val)}</code>"
        if kind == "dmath":
            return f'<div class="math-display">\\[{esc_math(val)}\\]</div>'
        if kind == "imath":
            return f'<span class="math-inline">\\({esc_math(val)}\\)</span>'
        return key
    # tokens contain \x01
    return re.sub(r"\u0001[^\u0001]*\u0001", rep, text)

CSS = r"""
@page { size: A4; }
html { -webkit-print-color-adjust: exact; }
body { font-family: "PingFang SC","Songti SC","Times New Roman",serif; font-size: 10.4pt; line-height: 1.55; color:#111; margin:0; }
h1 { font-size: 17pt; line-height:1.3; margin: 0 0 12pt; padding-bottom: 6pt; border-bottom: 1.2pt solid #333; }
h2 { font-size: 13.5pt; line-height:1.35; margin: 15pt 0 7pt; padding: 3pt 0 3pt 6pt; border-left: 4pt solid #444; background:#f3f3f3; break-after: avoid; }
h3 { font-size: 11.4pt; margin: 11pt 0 4pt; color:#111; break-after: avoid; }
h4 { font-size: 10.6pt; margin: 8pt 0 3pt; break-after: avoid; }
p { margin: 2.6pt 0; text-align: left; orphans: 2; widows: 2; }
ul, ol { margin: 2.6pt 0 2.6pt 0; padding-left: 1.35em; }
li { margin: 1.2pt 0; }
li > ul, li > ol { margin: 1pt 0; }
table { width: 100%; border-collapse: collapse; margin: 5pt 0; font-size: 8.5pt; line-height: 1.34; }
th, td { border: 0.5pt solid #8a8a8a; padding: 2.2pt 2.8pt; vertical-align: top; text-align: left; }
th { background: #e9e9e9; font-weight: 600; }
tr { break-inside: avoid; }
thead { display: table-header-group; }
td, th { word-break: break-word; overflow-wrap: anywhere; }
pre { background:#f6f6f6; border:0.5pt solid #d0d0d0; padding: 4pt 5pt; font-size: 8.1pt; line-height:1.34; white-space: pre-wrap; word-break: break-word; break-inside: avoid; margin: 4pt 0; }
code { font-family: "SF Mono","Menlo",monospace; font-size: 8.7pt; background:#f2f2f2; padding: 0 1.2pt; border-radius: 1pt; }
pre code { background: none; padding: 0; font-size: 8.1pt; }
blockquote { margin: 4pt 0; padding: 2.5pt 7pt; border-left: 2.5pt solid #b5b5b5; background:#fafafa; color:#2b2b2b; }
blockquote p { margin: 1.2pt 0; }
hr { border: none; border-top: 0.5pt solid #c8c8c8; margin: 7pt 0; }
a { color: #143d7a; text-decoration: none; }
.math-display { text-align: center; margin: 4pt 0; }
.math-inline { white-space: nowrap; }
strong { font-weight: 600; }
"""

def build(path):
    raw = open(path, encoding="utf-8").read()
    title = ""
    for line in raw.splitlines():
        if line.startswith("# "):
            title = line[2:].strip(); break
    body = restore(md.render(protect(raw)))
    page = f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><title>{html.escape(title)}</title>
<style>{CSS}</style>
<script>
window.MathJax = {{
  tex: {{ inlineMath: [['\\\\(','\\\\)']], displayMath: [['\\\\[','\\\\]']], processEscapes: true }},
  svg: {{ fontCache: 'local' }},
  options: {{ enableMenu: false }},
  startup: {{ pageReady: () => MathJax.startup.defaultPageReady().then(() => {{ window.__MATH_READY__ = true; }}) }}
}};
</script>
<script src="tex-svg.js"></script>
</head><body>
{body}
</body></html>"""
    name = os.path.splitext(os.path.basename(path))[0]
    out = os.path.join(OUT, name + ".html")
    open(out, "w", encoding="utf-8").write(page)
    return {"html": out, "title": re.sub(r"^0?[0-9]+ ", "", title)}

def main():
    files = sorted([os.path.join(SRC, f) for f in os.listdir(SRC) if f.endswith(".md") and "打印清单" not in f])
    jobs = [build(f) for f in files]
    json.dump(jobs, open(os.path.join(OUT, "jobs.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for j in jobs:
        print("built", os.path.basename(j["html"]), "|", j["title"])

if __name__ == "__main__":
    main()
