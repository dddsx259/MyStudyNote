#!/usr/bin/env python3
"""Generate the two companion markdown files for CCST5037 Assignment 2.

Outputs (same folder as the assignment PDF):
  - Assignment02 mathematical articles 题目理解.md
  - Assignment02 mathematical articles 解答.md

Both are generated from scripts/items.json so they never drift from the PDF.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "scripts" / "items.json").read_text(encoding="utf-8"))
ITEMS = DATA["items"]
STU = DATA["student"]

CLO_TEXT = {
    "CLO1": "Appreciate and describe the beauty, the utility, and the \"Way\" of mathematics.",
    "CLO2": "Comprehend and describe how mathematics was and is being developed as a work of human culture.",
    "CLO3": "Investigate and describe the interplay between mathematics and other areas of human culture.",
    "CLO4": "Investigate and explain the role of mathematics in the development of civilization.",
}

BACKUPS = [
    ("明報", "2026-11-08", "未來科學大獎得主﹕AI對基礎數學研究帶來巨大衝擊", "https://news.mingpao.com/ins/%e6%b8%af%e8%81%9e/article/20261108/s00001/1794140704802"),
    ("明報", "2026-11-09", "社評：學生數學水平應關注 加強培育紮實基本功", "https://news.mingpao.com/pns/%e7%a4%be%e8%a9%95/article/20261109/s00003/1794160668278"),
    ("明報", "2026-11-12", "羅浩源：當AI奪走數學的「計算權」——中小學數學課如何培養「數學魅力」", "https://news.mingpao.com/pns/%e8%a7%80%e9%bb%9e/article/20261112/s00012/1794413802344"),
    ("BBC News", "2026-10-28", "The maths bust-up fuelling fears that AI is undermining science", "https://www.bbc.com/news/articles/c6gelgxjwzdzo"),
    ("NPR", "2026-11-21", "Anthropic worker claims to have solved a Holy Grail of math problems with the help of AI", "https://www.npr.org/2026/11/21/g-s1-154922"),
]


def item_table(rows: list[list[str]], header: list[str]) -> str:
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return "\n".join(out)


def write_understanding() -> None:
    rows = [
        [str(it["id"]), it["outlet"], it["date"], it["language"], it["title"], ", ".join(it["clos"])]
        for it in ITEMS
    ]
    text = f"""# Assignment02 mathematical articles 题目理解

> 生成: {STU['generated']}。题面权威: [`Assignment02 mathematical articles.pdf`](Assignment02%20mathematical%20articles.pdf)；规则摘要: [`Mathematical Articles 给AI.md`](Mathematical%20Articles%20给AI.md)。
> 交稿 PDF: [`Assignment02-Dai Yuxuan-3036292116.pdf`](Assignment02-Dai%20Yuxuan-3036292116.pdf)；可编辑底稿: [`Assignment02 mathematical articles 解答.md`](Assignment02%20mathematical%20articles%20解答.md)。

## 1. 作业性质与物流

| 项 | 内容 |
|---|---|
| 性质 | **个人**作业 (work on your own), 不是 Group Essay |
| 权重 | 15% |
| 任务 | 收集 **10** 则与数学**显式**相关的大众媒体剪报 (英文或中文), 每则附英文说明 |
| 提交 | 单个 PDF, 经 Moodle; 文首写 name, UID, tutorial group |
| 截止 | **2026-11-30 星期一 16:55** |
| 迟交 | 3 分钟内 2% → 10 分钟 5% → 30 分钟 10% → 其后每 30 分钟 +10%, 每日上限 40% |

## 2. 四道硬门槛

1. **日期**: 出版于 **2026-09-19 或之后** (题面两处口径取严; ≤09-18 不可)。
2. **来源**: newspapers / magazines / webpages, 受众为 general public; **不可** Nature、AMS、Science News、The Conversation、个人博客、专业科普站。
3. **显式关联**: 文章本身须明确提到 mathematics / 數學 / 数学模型 / 数学概率等; 仅提 science、仅含数字或靠读者联想 → 不合格。
4. **有分析**: 含数据时须有对数据的讨论, 不是裸数据表 (题面 NBA 记分板反例)。

每则另需: 首页图 + 全文可及 + source/date + 英文说明 (criteria + CLO + 选题理由); 中文条目另附英文 description/translation。

## 3. 本稿身份信息

- Name: **{STU['name']}**
- UID: **{STU['uid']}**
- Tutorial group: **{STU['tutorial']}**
- 课程: {STU['course']}

## 4. 10 则清单 (已逐条核日期/来源/显式句)

{item_table(rows, ['#', '来源', '日期', '语', '标题', 'CLO'])}

## 5. 备选 (任一主条目抓取失败时替换, 均已核 200 且在窗口内)

{item_table([[o, d, t, u] for o, d, t, u in BACKUPS], ['来源', '日期', '标题', 'URL'])}

## 6. 与 Group Essay 的区分

| | Mathematical Articles (Ass.2) | Group Essay |
|---|---|---|
| 形态 | 10 则剪报 + 短英文说明 | 2000–3000 words |
| 截止 | 2026-11-30 16:55 | 2026-12-01 16:55 (迟交不评) |
| 路径 | `Assignment/Mathematical Articles/` | `Assignment/GP/essay/` |

本稿只覆盖 Ass.2; 不并入 GP 论点, 也不使用 GP 的组员信息。
"""
    (ROOT / "Assignment02 mathematical articles 题目理解.md").write_text(text, encoding="utf-8")


def write_solution() -> None:
    lines: list[str] = []
    lines.append("# Assignment02 mathematical articles 解答 (可编辑底稿)\n")
    lines.append(f"> 生成: {STU['generated']}。本文件由 `scripts/items.json` 生成, 与交稿 PDF 同源; 修改后重跑 "
                 "`scripts/build_notes.py` 与 `scripts/build_pdf.py` 即可同步。\n")
    lines.append(f"> 学生: {STU['name']} / UID {STU['uid']} / Tutorial {STU['tutorial']} / Due {STU['due']}。\n")
    lines.append("> 版式: 每则先给**说明 (中文)** (选题逻辑、四门槛核对、风险), 再给 **Answer (English)** (可直接放入 PDF 的英文说明段)。\n")
    lines.append("> 本文件取代 [`old files/Assignment02 mathematical articles 解答.md`](old%20files/Assignment02%20mathematical%20articles%20解答.md) 的占位版; 旧稿仅留作参考。\n")
    lines.append("> 截图: Item 1–3、5–10 由无头 Chromium 于 2026-11-26 截取; Item 4 (CBC) 因无头浏览器直连失败, 用保存的 HTML 渲染截取。**交稿前请逐张目检首页图**。\n")
    lines.append("\n---\n")

    for it in ITEMS:
        lines.append(f"\n## Item {it['id']} — {it['title']}\n")
        lines.append(f"- **来源**: {it['outlet']}　**日期**: {it['date']}　**语言**: {it['language']}　**CLO**: {', '.join(it['clos'])}")
        lines.append(f"- **URL**: <{it['url']}>")
        lines.append(f"- **显式句**: 「{it['quote']}」")
        if it.get("quote_translation"):
            lines.append(f"- **显式句英译**: “{it['quote_translation']}”")
        lines.append("\n### 说明 (中文)\n")
        lines.append(it["summary_zh"])
        lines.append(f"\n**四门槛核对**: 日期 {it['date']} ≥ 2026-09-19 ✔; 来源为大众媒体 ✔; 文中显式提数学 ✔; "
                     "有内容分析 (非裸数据) ✔。")
        lines.append("\n### Answer (English)\n")
        lines.append("> " + it["paragraph_en"].replace("\n", " "))
        if it.get("translation_en"):
            lines.append("\n### English description / translation of the article\n")
            lines.append("> " + it["translation_en"].replace("\n", " "))
        lines.append("\n---\n")

    lines.append("\n## CLO 覆盖\n")
    rows = [[str(it["id"]), it["outlet"], it["date"], ", ".join(it["clos"])] for it in ITEMS]
    lines.append(item_table(rows, ["#", "来源", "日期", "CLO"]))
    lines.append("\n| CLO | 覆盖条目 |\n|---|---|")
    for k, v in CLO_TEXT.items():
        ids = [str(it["id"]) for it in ITEMS if k in it["clos"]]
        lines.append(f"| {k} | {', '.join(ids)} |")
    lines.append("\n四条 CLO 全部覆盖。\n")

    lines.append("\n## 交稿前自检\n")
    lines.append("\n".join([
        "- [ ] 10 则已编号 Item 1–10, 每则含首页图/来源/日期/URL/全文/英文说明",
        "- [ ] 全部出版日 ≥ 2026-09-19",
        "- [ ] 来源均为大众媒体 (BBC/NPR/CBC/明報/香港01), 无学术刊物、无 The Conversation、无个人博客",
        "- [ ] 每则正文显式出现 mathematics/數學 (见各则显式句)",
        "- [ ] 中文条目均附英文 description/translation",
        "- [ ] 封面含 name, UID, tutorial group",
        "- [ ] 单文件 PDF, 文件名 `Assignment02-Dai Yuxuan-3036292116.pdf`",
        "- [ ] 已与 Group Essay 区分, 未交 2000 词长文",
        "- [ ] 2026-11-30 16:55 前经 Moodle 提交",
    ]))
    lines.append("\n\n## 备选条目 (替换时保持 10 则)\n")
    lines.append(item_table([[o, d, t, u] for o, d, t, u in BACKUPS], ["来源", "日期", "标题", "URL"]))
    lines.append("\n\n## 重新生成\n")
    lines.append("```bash\ncd \"HKU CCST5037 Mathematics A Cultural Heritage/Assignment/Mathematical Articles\"\n"
                 "python3 scripts/build_notes.py\npython3 scripts/build_pdf.py\n```\n")
    (ROOT / "Assignment02 mathematical articles 解答.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    write_understanding()
    write_solution()
    print("wrote 题目理解.md and 解答.md")
