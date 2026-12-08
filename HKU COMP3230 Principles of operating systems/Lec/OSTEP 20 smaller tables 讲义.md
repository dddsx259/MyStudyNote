# OSTEP Ch.20 Paging: Smaller Tables: 阅读讲义

- **来源**: `Lec/OSTEP 20 smaller tables.pdf` (15 页; `vm-smalltables.pdf`)
- **课程**: COMP3230B; 对应 `Lec/Lec12` 后半
- **原书**: OSTEP Ch.20
- **在线**: http://pages.cs.wisc.edu/~remzi/OSTEP/vm-smalltables.pdf

> 缩小页表占用: 更大页, **多级页表 (multi-level page tables)**, 以及其他思路. **2023 Final Q4** 核心训练章. 术语首次标英文.

---

## 0. 一页速览

| 思路 | 要点 |
|---|---|
| 更大页 | 页表项变少; 内部碎片↑ |
| 多级页表 | 切页存放; 无效区间不分配; PDE 指向页表页 |
| 代价 | TLB miss 路径多次访存 |
| 倒排等 | 书亦提其他; Lec12 有 inverted PTE |

---

## 1. Why Too Big?

线性页表随 VPN 位数指数涨. 稀疏地址空间浪费大量无效 PTE 所占帧.

---

## 2. Simple Solution: Bigger Pages

页变大 → VPN 位数↓ → PTE 数↓. 代价: 内部碎片, 更大的 I/O 装页. Lec12 p.10 同.

---

## 3. Multi-level Page Tables

书 Fig 20.3: 左线性, 右多级. 只为「含有效 PTE」的页表页分配物理帧.

### 两级翻译

VA 拆成: `page directory index | page table index | offset`.

1. 用 PDBR + 目录索引读 **PDE**
2. 若 PDE valid, 用其 PFN + 页表索引读 **PTE**
3. 用 PTE 的 PFN + offset 访问数据

书 Fig 20.4–20.5 用小地址空间数值演示: 仅部分 VPN 有效时, 目录里大量 invalid, 对应页表页不占内存.

### 时间-空间权衡

省内存, miss 时多一次 (或多次) 间接. TLB hit 则仍快.

---

## 4. Final 风格数值例 (对齐书 + Lec12)

**书中数量级例** (理解用): 某 VA `0x3F80` 对应 VPN 254 等; 经多级得到 PFN 后与 offset 拼接成 PA (如文中 `0x0DC0` 一类计算). 考试时按题目给的页大小与 PTE 宽度逐步算.

**Lec12 / x86 两级** (务必会手算):

- 4 KiB 页 → offset 12
- PTE 4B → 每页 $2^{10}$ 项 → 每级 index 10 位
- $10+10+12=32$

**IA-32e 四级** (Lec12): PTE 8B → 每级 9 位 index; $9\times4+12=48$.

**证明思路 (为何刚好四级)**: 见 `Lec12 improve paging 讲义.md` §5: $\lceil 36/9\rceil=4$.

---

## 5. Other Techniques (书)

- 分段+分页混合等历史方案
- Inverted page table (Lec12 p.22–23): 按 PFN 建表 + 哈希查 VPN

---

## 6. 教材代码

**本章无教材 `.c` 示例**; 全是地址切分与目录/页表内容的数值推理. Homework 多级页表仿真器强烈建议做 — 直接服务 Final Q4.

---

## 7. Summary

多级页表用「页表也分页 + 无效不分配」换空间; 用 TLB 掩盖常见路径延迟. 做题核心: **offset 位数 ← 页大小; 每级 index 位数 ← 页大小/PTE大小; 级数 ← VPN 位数如何切完**.
