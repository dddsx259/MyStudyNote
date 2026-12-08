# Mechanisms: Segmentation & Paging: 分段与分页

- **来源**: `Lec/Lec11 segmentation paging.pdf` (30 页)
- **课程**: COMP3230B Principles of Operating Systems
- **学习成果**: ILO 2b; ILO 3 (算法与性能)
- **必读**: OSTEP Ch.16 Segmentation; Ch.17 §17.1 & §17.3 Free-Space Management; Ch.18 Paging
- **对齐阅读讲义**: `OSTEP 16 segmentation 讲义.md`; `OSTEP 17 free space management 讲义.md`; `OSTEP 18 paging 讲义.md`

> 承接 Lec10: 放松「整块连续同大小」假设. **分段 (segmentation)** 按用途切段, 减内部碎片但引入 **外部碎片 (external fragmentation)** 与空闲区管理策略. **分页 (paging)** 用等大 **虚页 (virtual page)** / **页框 (page frame)** 消除外部碎片. 术语首次标英文.

---

## 0. 一页速览

| 主题 | 要点 |
|---|---|
| 段 | 连续 VA 块 (text/data/heap/stack); 各段可放不同物理位置 |
| 翻译 | offset = VA − segment_start; PA = base + offset; offset>bounds → segfault |
| 段表项 | base, bounds, G/R/W/E/V 等 |
| 外部碎片 | 变长空洞; 合并 (coalescing) / 紧凑 (compaction) |
| 分配策略 | best / worst / first / next fit |
| 分页 | 固定大小; VPN + offset; 页表; PTE 位; 每次访存约两次物理访问 |

---

## 1. 分段 (p.5–10)

### 1.1 定义与动机

**段 (segment)**: 进程地址空间中一段连续虚拟地址, 有特定用途 (如 text / data / heap / stack).

OS 可把各段放到物理内存不同位置; **只给正在用的段分配物理内存** → 减少内部碎片. Lec10 的假设 2 (必须整块连续) 不再成立; 假设 3 (同大小) 也不再相关.

### 1.2 硬件: 多对 base/bounds

MMU 需能翻译多个逻辑段 → **多对 base-and-bounds** (或段表).

对虚拟地址 $v'$:

$$
\text{offset} = v' - \text{(该段起始虚拟地址)}
$$

$$
\text{physical address} = \text{segment\_base} + \text{offset}
$$

若 $\text{offset} > \text{segment\_bounds}$ → **段错误 (segmentation fault)**.

### 1.3 如何判定属于哪一段? (p.7–8)

把 VA 分成两部分:

- **高位**: **段号 (segment id)**
- **低位**: **段内偏移 (offset)**

例 (16-bit VA `0xA1C6`, 高 4 位选段):

- 段数最多 $2^{4}=16$
- 每段最大 $2^{12}=4096$ bytes
- 查 **段表 (segment table)** 得该段 base/bounds, 再算 PA = base + offset

每进程一份段表 (可在 MMU 或内存中).

### 1.4 段表项字段 (p.9–10)

典型字段:

| 字段 | 含义 |
|---|---|
| base / bounds | 物理起点与长度上界 |
| R / W / E | 读 / 写 / 执行保护位 |
| G | **生长方向 (grow direction)**: 如堆向上、栈向下 |
| V | **有效位 (valid)**: 段未使用则 false; 访问无效段 → 异常 |

**共享**: 如 `fork()` 共享代码 — 不同进程的逻辑段映射到同一物理段, 配合只读保护位.

写只读段 → CPU 异常 → OS 处理.

---

## 2. 外部碎片与对策 (p.11–12)

**外部碎片 (external fragmentation)**: 变长段分配/释放后, 物理内存出现许多小空洞; 单个空洞装不下新段, 但空洞之和可能够大.

### 2.1 合并 (coalescing)

维护空闲块列表; 释放段时若与相邻空闲块地址连续 → 合成更大空闲块.

### 2.2 紧凑 (compaction)

把所有占用区搬到一端, 另一端形成一大块空闲. 开销大: 需暂停进程, 大量拷贝, 并更新段寄存器/段表.

---

## 3. 空闲空间管理策略 (p.13–17)

**空闲链表 (free list)**: 指向物理内存中各空闲块. Crux: 何种策略又快又少碎片?

设 freelist: `[16KB] → [5KB] → [30KB] → [14KB]`, 请求 13KB.

| 策略 | 做法 | 分配后示例 | 特点 |
|---|---|---|---|
| **Best-fit** | 选能放下的**最小**块 | 用 14KB → 剩 1KB | 穷尽搜索; 长期易留下许多无用小洞 |
| **Worst-fit** | 选**最大**块 | 用 30KB → 剩 17KB | 穷尽搜索; 留下较大洞, 利于后续 |
| **First-fit** | 从链表头起第一个能放下的 | 用 16KB → 剩 3KB | 快; 易在链表前部堆小洞 |
| **Next-fit** | 从**上次停止处**继续找 | (例中可切到 30KB → 剩 17KB) | 类似 first-fit, 分散搜索起点 |

课件注 (p.17): 长期来看 best-fit 往往比 first/next 浪费更多 (堆满细小无用洞); first-fit 平均留下更大洞.

**证明思路 (为何变长分配难消外部碎片)**: 任意策略只决定「选哪块切」, 不改变「请求大小任意 + 释放顺序任意」→ 仍可构造出「总和够但无一洞够大」的布局. 故策略减轻但不消灭外部碎片.

---

## 4. 分页: 固定大小块 (p.18–19)

**真正消除外部碎片的办法**: 永不按变长块分配物理内存.

**分页 (paging)**:

- 进程地址空间切成等大 **虚页 (virtual page)**
- 物理内存切成同大小 **页框 / 帧 (page frame / frame)**

优点:

- 无外部碎片 (块等大)
- 任意虚页可放任意空闲帧
- 空闲管理简化 (常只需空闲帧集合/位图)

---

## 5. 页表与地址翻译 (p.20–23)

### 5.1 规模计算 (32-bit, 4 KiB 页)

- 地址空间 $2^{32}$ bytes = 4 GiB
- 页大小 $2^{12}=4$ KiB
- 虚页数 $2^{32}/2^{12}=2^{20}=1048576$
- 每进程页表需约 $2^{20}$ 个翻译项

### 5.2 VPN 与 offset

虚拟地址 $v$ 拆成:

- 高 $p$ 位: **虚拟页号 (Virtual Page Number, VPN)**
- 低 $d$ 位: **页内偏移 (offset)**

虚页数 $=2^{p}$, 页大小 $=2^{d}$ bytes.

例: 16-bit 寻址, 页 1024=$2^{10}$ bytes → VPN 占 $16-10=6$ 位 → $2^{6}=64$ 页. VA 的二进制高 6 位为 VPN, 低 10 位为 offset.

### 5.3 翻译步骤

1. 用 VPN 索引该进程 **页表 (page table / page map table)**
2. 得到 **页框号 (Page Frame Number, PFN / p')**
3. $\text{PA} = (p' \ll d) + \text{offset}$ (或拼接 PFN 与 offset)

---

## 6. 页表项 PTE (p.24–25)

**页表项 (Page Table Entry, PTE)** 典型位:

| 位 | 含义 |
|---|---|
| PFN | 物理页框号 |
| V (valid) | 该项是否含有效翻译; 未用虚页为 false → 访问异常 |
| P (present) | 页是否在物理内存 (否则可能在磁盘; PFN 可能无效) |
| D (dirty) | 装入后是否被修改 |
| R (reference / accessed) | 是否最近被访问 → 页替换策略常用 |
| R/W/E | 保护位 |

---

## 7. 页表存在哪? 为何慢? (p.26–28)

- 线性页表大: 32-bit / 4KiB / 每 PTE 4B → 约 **4 MiB / 进程**, 且需连续存放
- 每进程一份; 系统多进程 → 内存压力大
- **页表基址寄存器 (page-table base register)**: 指向当前进程页表物理起点; context switch 时 OS 重装

每次 VA 翻译:

1. 经基址寄存器访问内存中的页表, 读 PTE
2. 再用 PA 访问数据

→ **每次内存引用约两次物理内存访问**.

**The Crux (p.28)**: 如何让分页更快、页表更小? → Lec12: **TLB** 与 **多级页表**.

---

## 8. 小结 (p.29–30)

- 分段: 只用到的段占物理内存; 需多对 base/bounds 或段表; 变长 → 外部碎片
- 再聪明的分配策略也无法彻底消灭外部碎片
- 分页: 等大块消外部碎片; VPN→PFN 查页表再拼 offset; 代价是大页表与双倍访存

---

## 附录: Final 风格位数题入口

已知页大小 $2^{d}$, VA 位数 $n$: VPN 位数 $= n-d$, 页表项数 $=2^{n-d}$. 若每 PTE $b$ 字节, 线性页表大小 $= b\cdot 2^{n-d}$. (Lec12 / 2023 Final Q4 会继续从 PTE 宽度反推 $d$ 与级数.)
