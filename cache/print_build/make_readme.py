# -*- coding: utf-8 -*-
import json
from pathlib import Path
BASE = Path("/Users/dddsx259/work/My Study Notes")
info = json.load(open(BASE / "cache/print_build/packinfo.json", encoding="utf-8"))
docs = info["docs"]; total = info["total"]
TAGS = ["① 反查", "② 冲刺", "③ T/F", "④ 辨析", "⑤ 卷1", "⑥ 卷2", "⑦ 卷3", "⑧ 卷4"]
USES = ["每题开头 30 秒: 题干英文词 → `卷N §n`", "进场前最后 30 分钟", "Q1 的 T/F 句式与正确说法", "概念题卡住时查易混"]
def title(f):
    t = f.split(" ", 1)[1].rsplit(".md", 1)[0]
    return t
speed = "\n".join(
    f'| {docs[i]["file"][:2]} | {title(docs[i]["file"])} | {docs[i]["pages"]} | p. {docs[i]["start"]}–{docs[i]["end"]} | {TAGS[i]} | {USES[i]} |'
    for i in range(4))
books = "\n".join(
    f'| {docs[i]["file"][:2]} | {title(docs[i]["file"])} | {docs[i]["pages"]} | p. {docs[i]["start"]}–{docs[i]["end"]} | {TAGS[i]} |'
    for i in range(4, 8))
qend = docs[3]["end"]; bstart = docs[4]["start"]
readme = f"""# COMP3230 明天考场打印包 (2026-12-09)

> 生成: 2026-12-07 (第 4 版: 讲义段落改列表 + 首页详细目录 + 速查区提前 + 连续页码) | 源: `final-review/` + `Final/03` `Final/04`
> 用途: 12-09 开卷考试带进考场的全部打印材料; **速查区在前, 教材区在后**.
> 生成方式: Markdown → HTML (MathJax 公式) → A4 PDF (Chrome for Testing); 合并版每页页脚是连续页码 `n / N`.

---

## 1. 结构 (速查区 → 教材区)

### 速查区 (考场先翻这里)

| 编号 | 文件 | 页数 | 合并页码 | 标签 | 什么时候用 |
|---|---|---|---|---|---|
{speed}

### 教材区 (按 § 号翻)

| 编号 | 文件 | 页数 | 合并页码 | 标签 |
|---|---|---|---|---|
{books}
| — | **00 全部合并 (双面打印用)** | **{total}** | p. 1–{total} | 一次打印用 |

## 2. 首页详细目录 (p. 1–{info['toc_pages']})

- 合并版**前 {info['toc_pages']} 页是详细目录**: 8 份文档 + 每一章 + 每一个 § 的页码 ({info['entries']} 条), 按「速查区 / 教材区」分组.
- 页码 = **全书连续页码**, 与每页页脚 `n / N` 完全一致 (例如目录写 `§40 … p. 95`, 翻到页脚 95 / {total} 就是).
- PDF 还带**书签** (侧栏大纲), 电子阅读时可直接跳「卷3 → §40」.
- 单独打印某一册时, 该册页脚是本册 `n / N`; **按目录页码翻请打印合并版**.

## 3. 打印参数

- 纸张 **A4**, 缩放 **100%** (不要「适合页面」).
- **双面打印**, 翻页边选 **长边** (左右翻); 合并版 {total} 页 = {(total + 1)//2} 张纸.
- 黑白即可; 表格浅灰底纹不影响阅读.
- 页眉: 文档名; 页脚: 连续页码. 打印后无需手写页码.

## 4. 装订与标签 (8 个)

| 标签 | 包含 | 说明 |
|---|---|---|
| ① | 01 反查 | 考场第一个翻的 |
| ② | 02 冲刺 | 进场前看 |
| ③ | 03 T/F | 订在 01/02 后 |
| ④ | 04 辨析 | 订在速查区最后 |
| ⑤–⑧ | 05–08 卷1–卷4 | 每册一个标签, 写「卷号 + 起始 §」(如「卷3 · §30 起」) |

- 速查区四份可订成一册 (标签 ①–④); 教材区四册各贴一个 (⑤–⑧).
- 标签贴每册**首页右边缘**.
- 考场顺序: 先 01 定位 `卷N §n` → 翻对应卷 → 进场前看 02.

## 5. 重新生成 (正文改动后)

```bash
cd "/Users/dddsx259/work/My Study Notes"
# 1) 从 final-review 同步 8 份 md 到 print/ (文件名前缀 01–08, 见上表)
# 2) 构建 + 渲染 + 目录 + 合并 + 盖章
cd "cache/print_build"
PYTHONPATH="$PWD/pylibs_md" python3 build_html.py
PYTHONPATH="$PWD/pylibs"    python3 render.py
PYTHONPATH="$PWD/pylibs"    python3 toc_build.py
```

- 工具链在 `cache/print_build/`: `chrome/` (Chrome for Testing arm64) + `pylibs/` (playwright, pymupdf) + `pylibs_md/` (markdown-it-py) + `tex-svg.js` (MathJax 本地).
- `toc_build.py` 会: 渲染目录 → 合并 → 把每页页脚改成连续页码 → 写 PDF 书签.

## 6. 校验记录

- 合并版 **{total} 页** (目录 {info['toc_pages']} + 正文 {total - info['toc_pages']}); 目录 {info['entries']} 条, 0 条缺页码.
- 每页有页眉/页脚; 页脚连续 `n / {total}`; 无空白页.
- 公式为矢量 SVG; 02 长表跨页自动重复表头.
"""
out = BASE / "HKU COMP3230 Principles of operating systems/print/00 打印清单与装订.md"
out.write_text(readme, encoding="utf-8")
print("README written", out)
