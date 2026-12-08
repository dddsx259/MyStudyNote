# OSTEP Ch.18 Paging: Introduction: 阅读讲义

- **来源**: `Lec/OSTEP 18 paging.pdf` (15 页; `vm-paging.pdf`)
- **课程**: COMP3230B; 对应 `Lec/Lec11` 后半
- **原书**: OSTEP Ch.18
- **在线**: http://pages.cs.wisc.edu/~remzi/OSTEP/vm-paging.pdf

> **分页 (paging)**: 等大虚页与页框, 用 **页表 (page table)** 翻译. 对齐 Lec11 PTE / 双倍访存问题. 术语首次标英文.

---

## 0. 一页速览

| 节 | 要点 |
|---|---|
| 动机 | 避开变长分配的外部碎片 |
| 翻译 | VPN + offset; PTE 给 PFN; PA = (PFN << shift) \| offset |
| PTE | valid 等控制位; x86 PTE 示例 |
| 代价 | 页表大; 每次访存先读页表 |

---

## 1. Crux 与想法

把虚拟与物理内存都切成等大块: **页 (page)** / **页框 (page frame)**. 任意页可入任意空闲帧 → **无外部碎片**; 空闲管理变简单.

书 Fig 18.1–18.2: 极小地址空间 (如 64B, 16B 页) 映入更大物理内存的示意.

---

## 2. Address Translation

$$
\text{VPN} = (\text{VirtAddr} \& \text{VPN\_MASK}) \gg \text{SHIFT}
$$

$$
\text{offset} = \text{VirtAddr} \& \text{OFFSET\_MASK}
$$

查页表: `PFN = page_table[VPN]` (若 valid).

$$
\text{PhysAddr} = (\text{PFN} \ll \text{SHIFT}) \mid \text{offset}
$$

书例: 小地址空间中 `VPN_MASK = 0x30` 等 — 具体掩码随页大小与地址宽度变化. Lec11 16-bit / 1KiB 页例同构.

---

## 3. Page Table Entry

线性页表: VPN 作索引. PTE 至少含:

- **PFN**
- **valid** (无效 → fault)
- 常有 protection / present / dirty / reference 等 (Lec11 表)

书 Fig 18.5: **x86 PTE** 位域示意 (P/R/W 等). Final 可能给位宽让你反推页大小.

---

## 4. Where Is the Page Table?

页表本身在 **物理内存** (内核管理). **页表基址寄存器** 指向当前进程页表; 切换进程时更换.

代价:

1. 访存前先读 PTE → **额外内存访问**
2. 32-bit 4KiB 页, PTE 4B → 约 **4MiB/进程** 线性表

→ 引出 Ch.19 TLB 与 Ch.20 多级表.

---

## 5. 教材中的指令例 (数组清零片段)

书用循环清数组说明「指令地址与数据地址都要翻译」:

```asm
1024 movl $0x0,(%edi,%eax,4)   ; 向 &edi[eax] 写 0
; ... eax 递增 ...
1032 cmpl $0x03e8,%eax         ; 与 1000 (0x3e8) 比较
```

| 点 | 含义 |
|---|---|
| `$0x0` | 立即数 0 |
| `(%edi,%eax,4)` | 数据 VA; 每次迭代可能同页或跨页 |
| `0x03e8` | 十进制 1000 |

**本章无完整用户态 `.c` 程序**; 以翻译公式与 PTE 布局为主. Homework 分页仿真器对手算 VPN/PFN 极有用 (Final Q4 前置).

---

## 6. Summary

分页消除外部碎片并简化空闲管理; 代价是大页表与翻译时的额外访存. 下一章用 TLB 藏翻译结果.
