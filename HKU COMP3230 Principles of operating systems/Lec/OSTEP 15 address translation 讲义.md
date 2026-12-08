# OSTEP Ch.15 Mechanism: Address Translation: 阅读讲义

- **来源**: `Lec/OSTEP 15 address translation.pdf` (15 页; `vm-mechanism.pdf`)
- **课程**: COMP3230B; 对应 `Lec/Lec10 process address space.pdf`
- **原书**: OSTEP Ch.15
- **在线**: http://pages.cs.wisc.edu/~remzi/OSTEP/vm-mechanism.pdf

> 内存侧的 **有限直接执行 (limited direct execution)**: 用硬件 **动态重定位 (dynamic relocation)** / **base and bounds** 做高效翻译与保护. 教材汇编片段全部入库. 术语首次标英文.

---

## 0. 一页速览

| 节 | 要点 |
|---|---|
| Crux | 如何高效且灵活地虚拟化内存, 并保持控制? |
| §15.1–15.2 | 假设地址空间较小且连续; 例: 重定位后的物理布局 |
| §15.3 | PA = VA + base; 越界检查 bounds |
| §15.4–15.5 | 硬件寄存器 + OS 管理 free list / 切换时保存 base·bounds |
| 与 CPU 章联系 | trap table 含非法访存 handler; timer 触发切换 |

---

## 1. Crux 与策略

虚拟化 CPU 时用 LDE: 多数时候让程序直接跑, 在 syscall / timer 等点介入. 虚拟化内存同样要 **效率 + 控制 + 灵活性**:

- 效率 → 硬件翻译 (先是几只寄存器, 后是 TLB/页表)
- 控制 → 应用不能访问非己内存
- 灵活 → 程序可按习惯使用地址空间

**THE CRUX**: How to efficiently and flexibly virtualize memory?

---

## 2. Assumptions (§15.1)

与 Lec10 对齐的简化假设 (后续章节放松):

1. 地址空间必须放在物理内存中
2. 地址空间小于物理内存
3. 每个地址空间大小相同 (便于叙述)

---

## 3. Example (§15.2)

书 Fig 15.1: 进程逻辑地址空间. Fig 15.2: 该进程被重定位到物理内存某偏移处. 程序仍用 VA 编址; 硬件把每次访存改写到正确 PA.

### 教材代码序列 (Fig 15.1 附近)

对内存中变量做 `+3` 的汇编直觉:

```asm
128: movl 0x0(%ebx), %eax   ; 从 ebx 指向的地址 load 到 eax
132: addl $0x03, %eax       ; eax += 3
135: movl %eax, 0x0(%ebx)   ; store 回原地址
```

等价写法:

```asm
movl 0x0(%ebx), %eax
addl $0x03, %eax
movl %eax, 0x0(%ebx)
```

| 项 | 说明 |
|---|---|
| `%ebx` | 指向某数据的基址 (虚拟地址语义) |
| `0x0(%ebx)` | 该地址处的内存操作数 |
| 硬件角色 | 每次 load/store 的 VA 经 base 加偏移变成 PA 再访问 |

若该进程 `base = 32KB`, 且 `%ebx` 中 VA 为 0, 则实际访问 PA = 32KB.

---

## 4. Dynamic Relocation (§15.3)

**动态重定位 / base-and-bounds**:

$$
\text{PA} = \text{VA} + \text{base}
$$

访问前: 若 $\text{VA} \ge \text{bounds}$ (或超出 limit) → 异常.

书中给一组翻译结果示例 (base/bounds 取定后): 合法 VA 加上 base; 非法 VA 不生成访问.

**证明思路 (隔离)**: 用户态不能改 base/bounds; 所有访存经 MMU 检查. 故进程无法构造指向他人分区的合法 PA.

---

## 5. Hardware Support (§15.4)

硬件需求摘要 (书 Fig 15.3):

- base / bounds 寄存器 (特权可写)
- 加法器做 VA+base
- 比较器做越界检查
- 越界 → trap

---

## 6. Operating System Issues (§15.5)

OS 责任 (书 Fig 15.4–15.6, 与 Lec10 p.20–23 同构):

**Boot**:

- 初始化 trap table (syscall / timer / **illegal memory access** / illegal instruction)
- 启动 timer
- 初始化进程表与 free list

**Runtime**:

- 创建进程: 分配物理分区, 填 PCB, 设 base/bounds, return-from-trap
- Context switch: **保存/恢复 base 与 bounds** (每 CPU 通常一对)
- 非法访存 trap: 常终止进程并回收内存

---

## 7. Summary

Base-and-bounds 是最简 VM 机制: 快、能保护, 但强制连续分配 → 内部碎片与「栈堆之间大洞」问题 → Ch.16 分段.

**本章无独立完整 `.c` 用户程序**; 核心是汇编访存序列 + 硬件/OS 责任表. Homework 用重定位仿真器 (`relocation.py` 一类) 手算 VA 合法性 — 对 Final 「越界 → trap」选择题有用.
