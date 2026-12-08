#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""COMP3230 final-review 引用迁移 (第 2 组): P04/P05/P06 题解思路.md
旧 D/T 编号 -> 新卷 §n。
用法: python3 migrate_group2.py [--apply]
"""
import re
import sys
from pathlib import Path

ROOT = Path("/Users/dddsx259/work/My Study Notes")
FR = ROOT / "HKU COMP3230 Principles of operating systems/final-review"
MAPPING = ROOT / "cache/COMP3230 重构 工作/mapping.md"

# ---------- 解析 mapping.md ----------
maps = {}
cur = None
for line in MAPPING.read_text(encoding="utf-8").splitlines():
    if line.startswith("## P"):
        cur = line[3:].strip()
        maps[cur] = {}
    elif cur and "→" in line:
        for m in re.finditer(r"([DT]\d{1,2})\s*→\s*(§\d+)", line):
            maps[cur][m.group(1)] = m.group(2)

for part in ("P04", "P05", "P06"):
    assert part in maps and len(maps[part]) > 20, (part, len(maps.get(part, {})))

VOL2 = "[卷2 线程、原子性与死锁](<卷2 线程、原子性与死锁.md>)"
VOL3 = "[卷3 地址空间、分页与虚拟内存](<卷3 地址空间、分页与虚拟内存.md>)"

# ---------- 每个文件的定点替换 (literal, 带期望次数) ----------
FILES = [
    dict(
        part="P04",
        path=FR / "Part04 死锁与并发缺陷 题解思路.md",
        step1=[
            (
                "源: `final-review/Part04 死锁与并发缺陷 知识点.md`、",
                "源: 知识点已并入 " + VOL2 + "、",
                1,
            ),
            (
                "D/T 编号沿用 [Part04 知识点](<Part04 死锁与并发缺陷 知识点.md>)",
                "知识点已并入 " + VOL2 + "; 旧 D/T 编号已映射到 §n, 见卷末覆盖表",
                1,
            ),
            (
                "`§1 Dx` (定义) 与 `§2 Tx` (定理) **一律指** [Part04 知识点](<Part04 死锁与并发缺陷 知识点.md>) 的节号",
                "`§n` **一律指** 知识点卷 (已并入 " + VOL2 + ") 的全局节号",
                1,
            ),
            (
                "[Part04 知识点](<Part04 死锁与并发缺陷 知识点.md>) §4 均取",
                VOL2 + " 亦取",
                1,
            ),
            (
                "锁 / CV 原语见 `Part03 §1 Dx`.",
                "锁 / CV 原语见 " + VOL2 + " (§19–§21).",
                1,
            ),
            (
                "[Part04 知识点](<Part04 死锁与并发缺陷 知识点.md>)",
                VOL2,
                2,  # 剩余 L456 / L476
            ),
        ],
        # 裸 T 编号: P04 里 T1/T2/T3 是线程名, 只有 T>=8 才是知识点
        bare_filter=lambda letter, num: letter == "D" or (letter == "T" and num >= 8),
    ),
    dict(
        part="P05",
        path=FR / "Part05 地址空间、分段与空闲管理 题解思路.md",
        step1=[
            (
                "`final-review/Part05 地址空间、分段与空闲管理 知识点.md`",
                "知识点已并入 " + VOL3,
                1,
            ),
            (
                "知识点编号沿用 `Part05 地址空间、分段与空闲管理 知识点.md` 的 D1–D26 / T1–T16",
                "知识点已并入 " + VOL3 + " (§30–§35); 旧 D/T 编号已映射到 §n, 见卷末覆盖表",
                1,
            ),
            (
                "完整陈述在 `Part05 地址空间、分段与空闲管理 知识点.md` (D1–D26 / T1–T16)",
                "完整陈述在 " + VOL3 + " (§30–§35, 即原 D1–D26 / T1–T16)",
                1,
            ),
        ],
        bare_filter=lambda letter, num: True,
    ),
    dict(
        part="P06",
        path=FR / "Part06 分页、TLB 与多级页表 题解思路.md",
        step1=[
            (
                "`final-review/Part06 分页、TLB 与多级页表 知识点.md`",
                "知识点已并入 " + VOL3,
                1,
            ),
            (
                "D/T 编号沿用 `Part06 分页、TLB 与多级页表 知识点.md`",
                "知识点已并入 " + VOL3 + " (§36–§41); 旧 D/T 编号已映射到 §n, 见卷末覆盖表",
                1,
            ),
            ("关联 D/T", "关联 §n", 1),
            ("(与知识点文档一致)", "(与卷3 一致)", 1),
            ("$T12$", "§39", 1),  # 数学环境里的旧编号, 先去定界符
            ("Part06 知识点 ", "卷3 ", 8),
        ],
        bare_filter=lambda letter, num: True,
    ),
]

R_PREFIX = re.compile(r"§(\d+)\s?([DT])(\d{1,2})")
R_BARE = re.compile(r"(?<![A-Za-z0-9_])([DT])(\d{1,2})(?![0-9A-Za-z_])")


def run(apply: bool):
    total_report = []
    for cfg in FILES:
        part, path = cfg["part"], cfg["path"]
        pmap = maps[part]
        lines = path.read_text(encoding="utf-8").split("\n")

        # ---- step1: 定点替换 ----
        step1_n = 0
        for old, new, expect in cfg["step1"]:
            blob = "\n".join(lines)
            got = blob.count(old)
            if got != expect:
                raise SystemExit(f"[{part}] step1 count mismatch: {old!r}: {got} != {expect}")
            lines = blob.replace(old, new).split("\n")
            step1_n += got

        # ---- step2: §x Dn / §x Tn ----
        def repl_prefix(m):
            key = m.group(2) + m.group(3)
            if key not in pmap:
                raise SystemExit(f"[{part}] unmapped {key!r}")
            return pmap[key]

        step2_n = 0
        for i, ln in enumerate(lines):
            new_ln, k = R_PREFIX.subn(repl_prefix, ln)
            if k:
                step2_n += k
                lines[i] = new_ln

        # ---- step3: 裸 Dn / Tn ----
        step3_n = 0
        skipped = []
        for i, ln in enumerate(lines):
            def repl_bare(m, ln=ln, i=i):
                nonlocal step3_n
                letter, num = m.group(1), int(m.group(2))
                if not cfg["bare_filter"](letter, num):
                    skipped.append((i + 1, m.group(0), ln.strip()[:80]))
                    return m.group(0)
                key = letter + str(num)
                if key not in pmap:
                    raise SystemExit(f"[{part}] unmapped bare {key!r} at line {i+1}")
                step3_n += 1
                return pmap[key]

            lines[i] = R_BARE.sub(repl_bare, ln)

        out = "\n".join(lines)
        total_report.append((part, path.name, step1_n, step2_n, step3_n, skipped))

        if apply:
            path.write_text(out, encoding="utf-8")

    for part, name, a, b, c, skipped in total_report:
        print(f"{part} {name}: step1(头/链接)={a}, step2(§前缀)={b}, step3(裸编号)={c}, 合计={a+b+c}")
        for ln, tok, ctx in skipped:
            print(f"   [保留] L{ln} {tok}: {ctx}")
    print("APPLIED" if apply else "DRY-RUN (加 --apply 落盘)")


if __name__ == "__main__":
    run(apply="--apply" in sys.argv)
