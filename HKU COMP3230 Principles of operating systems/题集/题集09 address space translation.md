# 题集 — Address Space & Translation

> 对齐: `Lec/Lec10 process address space/Lec10 process address space 讲义.md`; OSTEP Ch.13, Ch.15.

---

## 课件证明

### P1. Base-and-bounds 提供隔离

- **陈述**: 在用户不能改 base/bounds 的前提下, 进程无法访问自身分区外的物理内存.
- **证明 (思路)**: 每次访存硬件先检查 VA 是否在 bounds 内; 合法则 PA=VA+base 落在 [base, base+bounds); 越界只产生 trap, 不产生对外分区的 load/store.
- **来源**: 讲义 §5.4

### P2. Context switch 必须切换 base/bounds

- **陈述**: 每 CPU 通常只有一对 base/bounds 时, 切换进程必须保存/恢复这对寄存器.
- **证明**: 否则新进程仍用旧 base → VA 映到他人物理分区, 隔离失败.
- **来源**: 讲义 §7, §9

---

## 练习题

### 1. 越界路径

- **题目**: 进程 VA 超出 bounds, 谁先发现? OS 如何得知?
- **思路**: MMU 硬件检查失败 → exception/trap → 非法访存 handler. 不是「返回垃圾数据」.
- **来源**: 讲义 §5.4; 2023 Final Q1 风格

### 2. 翻译手算

- **题目**: base=32 KiB, bounds=16 KiB. VA=4 KiB 与 VA=20 KiB 各如何?
- **答案**: 4 KiB 合法, PA=36 KiB; 20 KiB 越界 → trap.
- **来源**: 讲义附录

---

## 考场手册

- [Final/Lec10 process address space 考场手册](<../Final/Lec10 process address space 考场手册.md>)
