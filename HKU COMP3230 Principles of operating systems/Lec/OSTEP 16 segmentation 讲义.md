# OSTEP Ch.16 Segmentation: 阅读讲义

- **来源**: `Lec/OSTEP 16 segmentation.pdf` (12 页; `vm-segmentation.pdf`)
- **课程**: COMP3230B; 对应 `Lec/Lec11 segmentation paging.pdf`
- **原书**: OSTEP Ch.16
- **在线**: http://pages.cs.wisc.edu/~remzi/OSTEP/vm-segmentation.pdf

> 用 **分段 (segmentation)** 解决 base/bounds 下「栈与堆之间大片空洞仍占物理内存」的问题. 对齐 Lec11 前半. 术语首次标英文.

---

## 0. 一页速览

| 节 | 要点 |
|---|---|
| 动机 | 只为实际使用的段分配物理内存 |
| 机制 | 每段一对 base/bounds (或段寄存器) |
| 翻译 | 由 VA 高位判段; offset + base → PA; 可支持负向生长栈 |
| 问题 | 外部碎片; 变长分配 |

---

## 1. Motivation

Fig 16.1: 地址空间中间大块 free. 若整段用一对 base/bounds 装入, 空洞也占物理内存 → **内部浪费**.

**分段**: 把地址空间拆成段 (code / heap / stack 等), **每段单独映射**到物理内存 (Fig 16.2).

---

## 2. Hardware: Segment Registers

每段: `base` + `size`/`limit`. 例 (书 Fig 16.3): 为 code/heap/stack 分别设寄存器值.

翻译:

1. 判定 VA 属于哪一段 (显式段寄存器, 或 VA 高位作段号)
2. $\text{offset} = \text{VA} - \text{seg\_start}$ (或掩码取低位)
3. 若 offset 越界 → segmentation fault
4. $\text{PA} = \text{base} + \text{offset}$

### 栈负向生长

栈向低地址增长时, 硬件可用 **负向偏移** 或专门的 grow 方向支持 (书 Fig 16.4). Lec11 的 **G (grow) 位** 同一思想.

### 位运算例 (书)

若用高 2 位选段: `SEG_MASK = 0x3000`, `SEG_SHIFT = 12`, `OFFSET_MASK = 0xFFF`. 取出段号与 offset 后查该段 base.

---

## 3. Protection and Sharing

段上可加 R/W/X. 只读 code 段可在进程间 **共享同一物理帧** (如 `fork` 后共享代码), 节省内存.

---

## 4. OS Issues: Free-Space Management

段大小不同 → 分配变长物理块 → **外部碎片**. 细节策略见 Ch.17. 紧凑昂贵; 合并有帮助但不彻底.

---

## 5. Summary 与课件对齐

| OSTEP | Lec11 |
|---|---|
| 多对 base/bounds | 同 |
| 段号在 VA 高位 | p.7–8 段表例子 |
| 外部碎片 | p.11–12 |
| 下一章分页 | Lec11 后半 / Ch.18 |

**本章无完整 `.c` 示例**; 以地址翻译数值例与段寄存器表为主. Homework 用分段仿真器手算 PA.
