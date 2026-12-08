# 题集 — TLB & Multi-level Page Tables

> 对齐: `Lec/Lec12 improve paging/Lec12 improve paging 讲义.md`; OSTEP Ch.19–20. 贴近 2023 Final Q4.

---

## 课件证明

### P1. 多级页表级数下界 (IA-32e 风格)

- **陈述**: 页=4 KiB, PTE=8B, VPN=36 bit 时, 若每级一页最多 $2^9$ 项, 则至少 4 级.
- **证明**: 每级提供至多 9 bit 索引; 覆盖 36 bit 需 $\lceil 36/9\rceil=4$ 级. 顶层 $2^9$ 项恰一页.
- **来源**: 讲义 §5

### P2. TLB hit 时多级不增加数据路径访存

- **陈述**: TLB hit 时翻译不访问页目录/页表, 仅一次数据访存.
- **证明**: PFN 直接来自 TLB; 多级结构只在 miss 填 TLB 时被遍历.
- **来源**: 讲义 §3.3

---

## 练习题

### 1. 两级切分

- **题目**: 32-bit, 4 KiB 页, PTE 4B. VA 如何切?
- **答案**: 10 bit PDE index + 10 bit PTE index + 12 bit offset.
- **来源**: 讲义 §4; Final Q4 风格

### 2. TLB miss 与指令

- **题目**: 取指时 TLB miss, 处理完后执行哪条指令?
- **答案**: **同一条** (通常需重试该指令的地址翻译).
- **来源**: 讲义 §1.2; 2023 Final Q1

### 3. Tut04 lost signal (附)

- **题目**: child 先 signal、parent 后 `cond_wait`, 且无共享完成标志, 会怎样? 换 semaphore 呢?
- **答案**: CV 可能丢信号而永久等; semaphore 先 post 把计数抬高, 后 wait 直接通过.
- **来源**: Tut04

---

## 考场手册

- [Final/Lec12 improve paging 考场手册](<../Final/Lec12 improve paging 考场手册.md>)
