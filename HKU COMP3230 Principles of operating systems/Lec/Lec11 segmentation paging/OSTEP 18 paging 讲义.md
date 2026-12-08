# OSTEP Ch.18 — Paging: Introduction: 分页导论

- **来源**: `Lec/Lec11 segmentation paging/OSTEP 18 paging.pdf` (15 页; 原书 `vm-paging.pdf`)
- **课程**: COMP3230B Principles of Operating Systems (HKU); 对应 `Lec/Lec11 segmentation paging/Lec11 segmentation paging.pdf` 后半 (p.19–p.31)
- **原书**: OSTEP Ch.18, §18.1–§18.6
- **在线**: http://pages.cs.wisc.edu/~remzi/OSTEP/vm-paging.pdf
- **本章 Figure**: 18.1–18.7 (共 7 张, 全部讲解)
- **本章教材代码**: `array.c` 的 3 行 C 片段 + 编译命令 (§18.5), 反汇编得到的 4 条 x86 指令 (§18.5), 以及 **Fig 18.6 的翻译算法 (原文 19 行)** — 全部入库并逐行加注; 另补一个可编译的 `paging_translate.c`, 用它把书里的 VA 21 → PA 117 与 §18.5 的访存轨迹都算出来.
- **前置**: Ch.16 (分段) 与 Ch.17 (空闲空间管理); 本章是 **Final Q4 (PTE 位数 → 页大小 / 级数 / VPN 切分)** 的直接基础

> 一句话: **分页 (paging)** 把虚拟地址空间切成等大的 **页 (page)**, 把物理内存切成等大的 **页框 (page frame)**; 任意虚页可以放进任意空闲页框, 于是**没有外部碎片**. 翻译靠**页表 (page table)**: $\text{PA} = (\text{PFN} \ll \text{shift}) \mid \text{offset}$. 代价有两个: 页表**太大** (32 位 4 KB 页 ⇒ 每进程 4 MB), 每次访存**多读一次页表** (慢一倍以上). 这两个代价分别由 Ch.19 (TLB) 与 Ch.20 (多级页表/倒排页表) 来解决.

---

## 0. 一页速览

| 节 | 页码 | 主题 | 关键点 |
|---|---|---|---|
| 开篇 | p.1 | 两种切法 | 变长 (分段) 会碎片化; 等长 (分页) 不会 |
| §18.1 | p.1–5 | 例子与总览 | 64 B 地址空间 / 4 页 / 8 帧; 页表 VP0→PF3, VP1→PF7, VP2→PF5, VP3→PF2; VA 21 → PA 117 |
| §18.2 | p.5–6 | 页表放哪 | 32 位 + 4 KB 页 ⇒ $2^{20}$ 项 $\times 4\,\mathrm{B} = 4$ MB/进程; 放**物理内存** |
| §18.3 | p.6–7 | 页表里有什么 | 线性页表 = 数组; V / prot / present / dirty / reference; Fig 18.5 x86 PTE |
| §18.4 | p.8–9 | 也太慢 | PTBR; `VPN=(VA&VPN_MASK)>>SHIFT`; `PA=(PFN<<SHIFT)|offset`; 每次访存多一次读 |
| §18.5 | p.9–12 | 访存轨迹 | `array.c`; 4 条指令; 64 KB AS + 1 KB 页; 每轮 **10 次**访存 |
| §18.6 | p.12 | 小结 | 无外部碎片, 灵活; 但慢且费内存 |

---

## 1. 开篇: 两种切法 (p.1)

人们常说, OS 解决空间管理问题时只有**两条路**:

1. **切成变长的块** — 就像虚拟内存里的**分段 (segmentation)**;
2. **切成等长的块** — 这就是**分页 (paging)**.

路 1 有**内在困难**: 把一个空间分成不同大小的块后, 空间本身会**碎片化**, 于是分配越来越难 (Ch.17 全章都在讲这个).

所以值得考虑路 2: **把空间切成固定大小的块**. 在虚拟内存里这想法叫 **paging**, 可追到早期重要系统 **Atlas** [KE+62, L78].

**做法**:

- 不再把地址空间分成若干**变长的逻辑段** (code / heap / stack), 而是分成**等大的单元**, 每个叫一**页 (page)**;
- 相应地, 把物理内存看成**等大槽位的数组**, 每个槽叫一**页框 (page frame)**;
- **每个页框可以装一个虚拟内存页**.

> **CRUX: HOW TO VIRTUALIZE MEMORY WITH PAGES (如何用页虚拟化内存)**
> How can we virtualize memory with pages, so as to avoid the problems of segmentation? What are the basic techniques? How do we make those techniques work well, with minimal space and time overheads?

---

## 2. §18.1 一个简单例子与总览 (p.1–5)

### 2.1 Figure 18.1: 64 字节的地址空间

书里用一个**极小**的例子: 地址空间共 **64 字节**, 分成 **4 个 16 字节的页** (虚拟页 0, 1, 2, 3).

```
虚拟地址:  64  +------------------+
           48  |   (page 3)       |
           32  |   (page 2)       |
           16  |   (page 1)       |
            0  | page 0 of the AS |
               +------------------+
```

- 真实地址空间当然大得多: 常见 **32 位 = 4 GB**, 甚至 **64 位**; 书里用小例子是为了好算.
- **64 位有多大**: 若把 32 位地址空间想成一个**网球场**, 64 位地址空间大约有**整个欧洲**那么大.

### 2.2 Figure 18.2: 64 字节地址空间放进 128 字节物理内存

物理内存也是**等大槽位**: 这里 **8 个页框** $\times 16\,\mathrm{B} = 128\,\mathrm{B}$. 图里的放置:

| 物理帧 | 内容 |
|---|---|
| frame 0 | 保留给 **OS** |
| frame 1 | 空闲 (unused) |
| frame 2 | **page 3** of AS |
| frame 3 | **page 0** of AS |
| frame 4 | 空闲 (unused) |
| frame 5 | **page 2** of AS |
| frame 6 | 空闲 (unused) |
| frame 7 | **page 1** of AS |

**逐条读出**:

- 4 个虚页被放到**互不相邻**的帧里: $0\to3,\ 1\to7,\ 2\to5,\ 3\to2$;
- page frame 1, 4, 6 **当前空闲**;
- OS 自己也占物理内存 (frame 0).

**分页相对前几种方案的好处**:

1. **灵活性 (flexibility)**: 系统能**有效支持地址空间抽象**, 不管进程**怎么用**这个空间 — 我们**不再假设**堆与栈往哪个方向长, 怎么用. 这就是"完全泛化的稀疏地址空间".
2. **空闲管理简单**: OS 要把这 64 字节地址空间放进来, 只需**找到 4 个空闲页** — 例如维护一张所有空闲页的**空闲链表 (free list)**, 从头上取下前 4 个即可. 不需要考虑"单块够不够大" (对比 Ch.17 的外部碎片).

### 2.3 页表 (page table)

为了记录**每个虚页被放到物理内存的哪里**, OS 通常为**每个进程**维护一个数据结构: **页表 (page table)**.

> **定义 (页表, page table)**: 存放地址翻译的**每进程 (per-process)** 数据结构; 主要作用是**为地址空间的每个虚页保存翻译**, 让我们知道每个页在物理内存的哪里.

本例如下 4 项:

$$
\text{VP}_0 \to \text{PF}_3,\quad \text{VP}_1 \to \text{PF}_7,\quad \text{VP}_2 \to \text{PF}_5,\quad \text{VP}_3 \to \text{PF}_2.
$$

> **重要**: 页表是**每进程**的. 若换一个进程运行, OS 必须为它管理**另一张**页表 — 它的虚页显然映射到不同物理页 (除非发生共享). 本章讨论的结构**都是**每进程的; 唯一的例外是后面会提到的**倒排页表 (inverted page table)**.

### 2.4 地址翻译: VA $=21$ → PA $=117$

设进程执行:

```asm
movl 21, %eax
```

我们只关心这次**显式数据 load** (从地址 21 读进 `eax`), **忽略**之前必然发生的取指.

**第一步: 算地址需要几位.** 地址空间 64 字节 ⇒ $2^6 = 64$ ⇒ VA **6 位**:

$$
\underbrace{\text{Va}_5\ \text{Va}_4\ \text{Va}_3\ \text{Va}_2\ \text{Va}_1\ \text{Va}_0}_{6\ \text{bits}}
$$

**第二步: 切 VPN 与 offset.** 页大小 **16 字节** ⇒ 页内偏移 **4 位** ($2^4=16$); 剩下的高位是 **VPN**:

$$
\underbrace{\text{Va}_5\ \text{Va}_4}_{\text{VPN (2 bits)}}\ \underbrace{\text{Va}_3\ \text{Va}_2\ \text{Va}_1\ \text{Va}_0}_{\text{offset (4 bits)}}
$$

- VPN 2 位 ⇒ 可选 **4 个页**, 正好对应 64 B / 16 B $=4$;
- offset 4 位 ⇒ 页内 16 个字节.

**第三步: 把 21 写成二进制并切开.**

$$
21_{10} = 16 + 4 + 1 = \texttt{010101}_2.
$$

$$
\underbrace{\texttt{01}}_{\text{VPN}=1}\ \underbrace{\texttt{0101}}_{\text{offset}=5}.
$$

**第四步: 查页表.** VPN $=1$ ⇒ 查表得 **PFN (physical frame number)** $=7 = \texttt{111}_2$.

> **术语**: PFN 也叫 **physical page number (PPN)**. 本章统一用 PFN.

**第五步: 拼接物理地址.**

$$
\text{PA} = \underbrace{\texttt{111}}_{\text{PFN}=7}\ \underbrace{\texttt{0101}}_{\text{offset}=5} = \texttt{1110101}_2 = 117_{10}.
$$

**关键点**: **offset 保持不变** — 因为它只说明"要页内第几个字节", 与页被放到哪个帧无关. 这正对应 Fig 18.3 的图:

```
Virtual Address          Physical Address
  01 | 0101      ==>      111 | 0101
  VPN  offset             PFN  offset
```

**验算**: PA 117 落在 frame $7 = 7\times 16 = 112$ 起始的帧里, 帧内偏移 $117-112 = 5$ ✓, 与 offset 一致.

### 2.5 例子的四个基本问题

有了这个总览, 可以问 (并回答):

1. 页表**存在哪**?
2. 页表**典型内容**是什么, 有多大?
3. 分页会不会让系统**太慢**?

下面三节依次回答.

---

## 3. §18.2 页表存在哪里 (p.5–6)

### 3.1 页表可以非常大

**页表比之前的段表或 base/bounds 对要大得多**. 书里的算术 (必背):

设 **32 位**地址空间, 页大小 **4 KB**:

$$
\text{offset bits} = \log_2 4096 = 12,\qquad \text{VPN bits} = 32 - 12 = 20.
$$

- 20 位 VPN ⇒ 有 $2^{20}$ 个翻译要管 — 约 **一百万** 个;
- 若每个 **页表项 (page table entry, PTE)** 用 **4 字节** (放物理翻译 + 一些有用信息), 则

$$
2^{20}\times 4\,\mathrm{B} = 4\,\mathrm{MiB}\quad\text{(每进程一张页表!)}.
$$

- 若有 **100 个进程**, 光地址翻译就要 **400 MB** 内存.

即便在今天几个 GB 内存的机器上, 拿一大块内存**只放翻译**也显得疯狂. 至于 **64 位**地址空间下的线性页表有多大 — 书里说"太骇人, 可能会把你吓跑", 不算了.

> **一句话记法**: 页表大小 $=2^{\text{VPN 位数}}\times \text{PTE 宽度}$. 32 位 + 4 KB 页 + 4 B PTE ⇒ $2^{20}\times 4\,\mathrm{B}=4\,\mathrm{MB}$.

### 3.2 因此页表放内存里

因为页表**太大**, 我们**不**在 MMU 里放**专门的片上硬件**来存当前进程的页表 (对比分段: 每段一对寄存器就够了).

**做法**: 把每个进程的页表**存在内存的某个地方**. 本章先假设页表住在 **OS 管理的物理内存**里.

> **后续会修正**: 后面会看到 OS 自己大部分内存也可以被虚拟化, 于是页表可以放在 **OS 虚拟内存**里, 甚至被**换出到磁盘 (swapped to disk)**. 现在提这个只会让人糊涂, 先忽略.

Fig 18.4 画的就是"页表在 OS 内存里"的样子:

```
物理内存 (128 B):
  frame 7: page 1 of AS
  frame 6: (unused)
  frame 5: page 2 of AS
  frame 4: (unused)
  frame 3: page 0 of AS
  frame 2: page 3 of AS
  frame 1: (unused)
  frame 0: page table:  3  7  5  2
```

**注意** Fig 18.4 比 Fig 18.2 多标了 `(unused)` 与页表本身: 页表占了 frame 0 的一部分, 而 frame 0 画在"OS 保留区"里. 表项顺序 $3,7,5,2$ 就是 VPN 0..3 的 PFN.

### 3.3 页表项宽度反推 (Final Q4 的基本功)

**命题 18.1 (线性页表大小的公式)**
**假设**: 虚拟地址 $V$ 位, 页大小 $2^{P}$ 字节, 每个 PTE 宽 $E$ 字节, 线性 (数组) 页表.
**结论**: $\text{offset}=P$ 位, $\text{VPN}=V-P$ 位, PTE 个数 $=2^{V-P}$, 页表大小

$$
S = 2^{V-P}\times E \ \text{字节}.
$$

**证明**: 页内偏移要能区分 $2^{P}$ 个字节, 故占 $P$ 位; 其余 $V-P$ 位区分页, 每页一项, 故 $2^{V-P}$ 项; 每项 $E$ 字节, 全表 $S=2^{V-P}E$. 代入 $V=32,P=12,E=4$: $2^{20}\times4 = 4\,\mathrm{MiB}$ ✓. $\blacksquare$

**推论 (页表能否塞进一页)**: 若要求整张页表**恰占一个页**, 需 $S\le 2^{P}$, 即

$$
2^{V-P}E \le 2^{P}\ \Longleftrightarrow\ 2P \ge V + \log_2 E.
$$

**例**: $V=32$, $E=4$ ($\log_2 4=2$) ⇒ $2P\ge 34$ ⇒ $P\ge 17$ ⇒ 页至少 **128 KB**. 这就是为什么"单级页表塞一页"在 32 位下要用**超大页** — 也解释了 Ch.20 为什么要**多级**.

| 参数 | 页大小 | VPN 位 | PTE 数 | 页表大小 (E=4 B) |
|---|---|---|---|---|
| 32 位 | 4 KB | 20 | $2^{20}$ | **4 MiB** |
| 32 位 | 16 KB | 18 | $2^{18}$ | 1 MiB |
| 32 位 | 1 MB | 12 | $2^{12}$ | 16 KiB |
| 32 位 | 4 KB, E=8 B | 20 | $2^{20}$ | 8 MiB |
| 64 位 | 4 KB | 52 | $2^{52}$ | $2^{54}\,\mathrm{B}$ (不可行) |

> **表里最重要的两行**: 页变大 ⇒ 页表变小 (但内部碎片变大); PTE 变宽 ⇒ 页表变大. 64 位那行说明**线性页表在 64 位下彻底不可行**, 必须换结构.

---

## 4. §18.3 页表里到底有什么 (p.6–7)

### 4.1 线性页表

**页表**只是一个把虚地址 (其实是 VPN) 映射到物理地址 (其实是 PFN) 的数据结构, 所以**任何**数据结构都能用.

**定义 (线性页表, linear page table)**: 最简单的形式 — **就是一个数组**. OS 用 **VPN 作下标**, 取出该下标的 **页表项 (PTE)**, 从中得到想要的 **PFN**.

本章先假设线性结构; 后面章节会用更复杂的数据结构解决分页的问题.

### 4.2 PTE 里的位

每个 PTE 里有很多**位**值得理解:

| 位 | 名称 | 作用 | 触发后果 |
|---|---|---|---|
| **有效位** | valid bit | 这个翻译**是否有效**. 进程刚启动时, 代码与堆在一端, 栈在另一端, 中间未用部分**全标 invalid** | 访问 invalid 页 ⇒ **trap 到 OS**, OS 通常**终止**进程 |
| **保护位** | protection bits | 该页能否**读 / 写 / 执行** | 以不允许的方式访问 ⇒ trap 到 OS |
| **存在位** | present bit | 该页在**物理内存**还是在**磁盘**上 (是否被换出) | 不在内存 ⇒ 需要换入 (Ch.21) |
| **脏位** | dirty bit | 该页被带入内存后**是否被修改过** | 换出时可省一次写回 |
| **引用位** | reference bit (accessed bit) | 该页**是否被访问过** | 页替换时判断"哪些页热门" |

**有效位为什么关键**: 它使**稀疏地址空间 (sparse address space)** 变得可支持 — 只要把地址空间里**未用的页全标 invalid**, 就**不必为它们分配物理帧**, 于是省下大量内存. 这就是 §18.1 说"灵活性"的具体含义.

### 4.3 Figure 18.5: 一个真实的 x86 PTE

Fig 18.5 是 x86 架构的 PTE 位域 [I09]:

| 位 | 字段 | 含义 |
|---|---|---|
| 0 | **P** (present) | 页在不在内存 (也兼作 valid, 见下) |
| 1 | **R/W** | 是否允许写 |
| 2 | **U/S** | user / supervisor: 用户态能否访问 |
| 3 | **PWT** | page write-through, 硬件缓存策略 |
| 4 | **PCD** | page cache disable, 缓存策略 |
| 5 | **A** (accessed) | 是否被访问过 (引用位) |
| 6 | **D** (dirty) | 是否被写过 |
| 7 | **PAT** | page attribute table, 缓存属性 |
| 8 | **G** (global) | 全局页 (切换地址空间时不必刷新) |
| 9–11 | (未用) | — |
| 12–31 | **PFN** | 物理帧号 |

**读法**: 低位是**控制位**, 高位是**帧号**; 因为页大小 4 KB, PFN 从第 12 位开始正好 (低 12 位是页内偏移, 不必存).

> **ASIDE: WHY NO VALID BIT? (为什么没有单独的 valid 位)**
> 你会注意到 Intel 这个例子里**没有**分开的 valid 与 present 位, 只有一个 **P**. 若 $P=1$, 表示该页**既 present 又 valid**; 若 $P=0$, 表示该页**可能不在内存** (但 valid), 也**可能根本无效**. 访问 $P=0$ 的页会 **trap 到 OS**; OS 必须用自己维护的**额外结构**来判断: 这页是 valid 的 (于是也许该换回来), 还是**非法** (于是程序在非法访存).
> 这种"**少做一点, 让 OS 去补**"的克制在硬件里很常见: 硬件只提供**最小**的特性集, OS 在上面建完整服务.

**命题 18.2 (valid 位是稀疏地址空间可行的充要机制)**
**假设**: 地址空间 $V$ 位, 页大小 $2^{P}$, 进程实际用 $u$ 个页 (远小于 $2^{V-P}$).
**结论**: 若不设 valid 位而必须为每个 VPN 配一个**可访问的物理帧**, 物理帧需求是 $2^{V-P}$; 有了 valid 位, 需求降到 $u$; 省下的比例是 $1-u/2^{V-P}$.
**证明**: 无 valid 位时, 任何 VPN 都可能被访问, OS 只能全部准备好 ⇒ 需要 $2^{V-P}$ 个帧. 有 valid 位时, 未用的页标 invalid, 访问即 trap, 于是**不必**为其分配帧 ⇒ 只需 $u$ 个. 代入 $V=32,P=12,u=10^3$: 无 valid 需 $2^{20}\approx 10^6$ 帧, 有 valid 只需 $10^3$ 帧, 省 $99.9\%$. $\blacksquare$

---

## 5. §18.4 分页也太慢 (p.8–9)

页表在内存里, 我们已经知道它**可能太大**. 结果它还可能**让系统变慢**.

还是那条指令:

```asm
movl 21, %eax
```

仍只看对地址 21 的显式引用, 并假设**硬件**替我们做翻译. 要取到数据, 系统必须:

1. 把虚拟地址 21 翻译成正确的物理地址 117;
2. **但在取数据之前**, 系统必须**先从进程页表里取出对应的 PTE**, 才能完成翻译;
3. 然后才从物理内存 117 取数据.

**于是每次访存都要先多读一次内存**: 读 PTE 一次, 读数据一次.

### 5.1 硬件需要知道页表在哪

**假设 (本章)**: 有一个 **页表基址寄存器 (page-table base register, PTBR)** 保存当前进程页表的**物理起始地址**. 要找目标 PTE, 硬件做:

$$
\text{VPN} = (\text{VirtualAddress}\ \&\ \text{VPN\_MASK}) \gg \text{SHIFT},
$$

$$
\text{PTEAddr} = \text{PTBR} + \text{VPN}\times\text{sizeof(PTE)}.
$$

**本例取值**: `VPN_MASK = 0x30` (二进制 `110000`, 正好挑出 VPN 两位), `SHIFT = 4` (offset 4 位).

**验证**: VA $=21=\texttt{010101}$; 掩码后得 $\texttt{010000}$; 右移 4 位得 $\texttt{01}=1$, 正是 VPN 1 ✓.

### 5.2 再用 PFN 拼物理地址

取到 PTE 后, 硬件**提取 PFN**, 再与 VA 的 offset **拼接**:

$$
\text{offset} = \text{VirtualAddress}\ \&\ \text{OFFSET\_MASK},
$$

$$
\text{PhysAddr} = (\text{PFN} \ll \text{SHIFT}) \mid \text{offset}.
$$

> **注意这是"拼接"而不是"加法"** (对比分段): PFN 左移 SHIFT 位后, 低位空出 SHIFT 位全 0, 再或上 offset, 等于把 PFN 与 offset 首尾相连. 书里 Fig 18.3 画的正是这个拼接.

### 5.3 教材代码: Figure 18.6 的翻译算法 (原文 + 逐行注)

对**每一次**内存引用 (不管取指还是显式 load/store), 分页的协议如下 (原书 Fig 18.6, 19 行):

```c
// Extract the VPN from the virtual address
VPN = (VirtualAddress & VPN_MASK) >> SHIFT;

// Form the address of the page-table entry (PTE)
PTEAddr = PTBR + (VPN * sizeof(PTE));

// Fetch the PTE
PTE = AccessMemory(PTEAddr);

// Check if process can access the page
if (PTE.Valid == False)
    RaiseException(SEGMENTATION_FAULT);
else if (CanAccess(PTE.ProtectBits) == False)
    RaiseException(PROTECTION_FAULT);
else
    // Access OK: form physical address and fetch it
    offset = VirtualAddress & OFFSET_MASK;
    PhysAddr = (PTE.PFN << PFN_SHIFT) | offset;
    Register = AccessMemory(PhysAddr);
```

**逐行解读**:

| 行 | 代码 | 含义 | 本例 |
|---|---|---|---|
| 2 | `VPN = (VA & VPN_MASK) >> SHIFT` | 取 VPN | `0x30`, 右移 4 |
| 5 | `PTEAddr = PTBR + VPN * sizeof(PTE)` | 页表是**数组**, 第 VPN 项的地址 | `1024 + 1*4 = 1028` |
| 8 | `PTE = AccessMemory(PTEAddr)` | **多出来的那次访存** — 读页表 | 读 4 字节 |
| 11 | `if (PTE.Valid == False) RaiseException(SEGMENTATION_FAULT)` | 无效页 ⇒ 段错误 (OS 可能杀进程) | — |
| 13 | `else if (CanAccess(PTE.ProtectBits) == False) RaiseException(PROTECTION_FAULT)` | 保护位不符 ⇒ 保护错误 | — |
| 17 | `offset = VA & OFFSET_MASK` | offset **不翻译** | `0xF` |
| 18 | `PhysAddr = (PTE.PFN << PFN_SHIFT) | offset` | PFN 左移后**或**上 offset | `(7<<4)|5 = 117` |
| 19 | `Register = AccessMemory(PhysAddr)` | 真正的数据访存 | 读 1 个 int |

**代价**: 每次内存引用都要**额外一次内存引用**去取翻译. **工作量大**: 额外的内存引用很贵, 本例下很可能让进程**慢 2 倍以上**.

**由此得到两个必须解决的问题**:

1. **太慢** — 每次访存先读页表 ⇒ Ch.19 用 **TLB** 缓存翻译;
2. **太占内存** — 线性页表 4 MB/进程 ⇒ Ch.20 用**多级页表 / 倒序页表**.

> 书里说: 不做仔细设计的话, 页表会让系统**又慢又费内存**. 看着是虚拟内存的好方案, 但**这两个关键问题得先克服**.

### 5.4 补齐成可编译程序 `paging_translate.c`

书里 Fig 18.6 是**硬件伪代码**. 下面按书里的参数把它补成完整程序: 先复现 §18.1 的 VA 21 → PA 117, 再算 §18.5 的访存轨迹.

```c
// paging_translate.c -- OSTEP Ch.18 Fig 18.6 的翻译算法, 补全为可编译程序
#include <stdint.h>
#include <stdio.h>

// ---- 场景 A: §18.1 的 64 字节地址空间, 16 字节页 ----
#define A_VA_BITS   6
#define A_SHIFT     4                          // 16 B 页 => offset 4 位
#define A_VPN_MASK  0x30u                      // 高 2 位 (0b110000)
#define A_OFF_MASK  0xFu                       // 低 4 位
static const uint32_t A_PT[4] = { 3, 7, 5, 2 };  // 页表: VP0->3, VP1->7, VP2->5, VP3->2

// ---- 场景 B: §18.5 的 64 KB 地址空间, 1 KB 页 ----
#define B_SHIFT     10                         // 1 KB 页 => offset 10 位
#define B_VPN_MASK  0xFC00u                    // 64 KB => 16 位 VA, 高 6 位是 VPN
#define B_OFF_MASK  0x3FFu
#define B_PTBR      1024u                      // 页表放在物理地址 1024
#define B_PTE_SIZE  4u

// 场景 B 需要的翻译: 用一张"只填有映射的项"的小表模拟线性页表
typedef struct { uint32_t vpn, pfn; } map_t;
static const map_t B_MAP[] = {
    {  1, 4 },  // 代码页: VPN 1 -> PFN 4
    { 39, 7 },  // 数组第 1 页
    { 40, 8 },  // 数组第 2 页
    { 41, 9 },  // 数组第 3 页
    { 42, 10 },  // 数组第 4 页
};

// Fig 18.6 的翻译: 返回物理地址; 找不到映射就返回 -1 (对应 Valid == False)
static int64_t translate_b(uint32_t va, uint32_t *pte_addr_out) {
    uint32_t vpn    = (va & B_VPN_MASK) >> B_SHIFT;          // 第 2 行
    uint32_t pte_addr = B_PTBR + vpn * B_PTE_SIZE;           // 第 5 行
    if (pte_addr_out) *pte_addr_out = pte_addr;              // 记录"多出来的访存"
    for (unsigned i = 0; i < sizeof(B_MAP) / sizeof(B_MAP[0]); i++)
        if (B_MAP[i].vpn == vpn) {                           // 相当于读到有效 PTE
            uint32_t offset = va & B_OFF_MASK;                // 第 17 行
            return (int64_t)((B_MAP[i].pfn << B_SHIFT) | offset);  // 第 18 行
        }
    return -1;                                               // 第 11 行: 无映射
}

int main(void) {
    // ---------- 场景 A: VA 21 ----------
    uint32_t va = 21;
    uint32_t vpn = (va & A_VPN_MASK) >> A_SHIFT;      // 1
    uint32_t off = va & A_OFF_MASK;                   // 5
    uint32_t pa  = (A_PT[vpn] << A_SHIFT) | off;      // (7<<4)|5 = 117
    printf("A: VA=%u vpn=%u off=%u PFN=%u PA=%u\n", va, vpn, off, A_PT[vpn], pa);

    // ---------- 场景 B: 第 1 轮循环的 10 次访存 ----------
    // 取指: 1024, 1028, 1032, 1036 (都在 VPN 1); 数据: 40000 + 4*i
    printf("B: 每轮循环 10 次访存 (5 次读页表 + 4 次取指 + 1 次数据)\n");
    for (int i = 0; i < 2; i++) {                     // 只打印前两轮
        uint32_t ins[4] = { 1024, 1028, 1032, 1036 };
        for (int k = 0; k < 4; k++) {
            uint32_t pte;
            int64_t p = translate_b(ins[k], &pte);
            printf("  iter %d fetch  VA=%5u  PTE@%4u  PA=%5lld\n",
                   i, ins[k], pte, (long long)p);
        }
        uint32_t dva = 40000u + 4u * (uint32_t)i;
        uint32_t pte;
        int64_t p = translate_b(dva, &pte);
        printf("  iter %d store  VA=%5u  PTE@%4u  PA=%5lld\n",
               i, dva, pte, (long long)p);
    }
    return 0;
}
```

**运行输出**:

```
A: VA=21 vpn=1 off=5 PFN=7 PA=117
B: 每轮循环 10 次访存 (5 次读页表 + 4 次取指 + 1 次数据)
  iter 0 fetch  VA= 1024  PTE@1028  PA= 4096
  iter 0 fetch  VA= 1028  PTE@1028  PA= 4100
  iter 0 fetch  VA= 1032  PTE@1028  PA= 4104
  iter 0 fetch  VA= 1036  PTE@1028  PA= 4108
  iter 0 store  VA=40000  PTE@1180  PA= 7232
  iter 1 fetch  VA= 1024  PTE@1028  PA= 4096
  iter 1 fetch  VA= 1028  PTE@1028  PA= 4100
  iter 1 fetch  VA= 1032  PTE@1028  PA= 4104
  iter 1 fetch  VA= 1036  PTE@1028  PA= 4108
  iter 1 store  VA=40004  PTE@1180  PA= 7236
```

**与书对照**:

| 书中 | 程序 | 说明 |
|---|---|---|
| VA 21 → PA 117 | `PA=117` | VPN 1 → PFN 7, offset 5 |
| 代码页 VPN 1 → PFN 4 | `PA=4096` | $4\times1024$ |
| 数组起点 PA 7232 | `PA=7232` | VPN 39, offset 64: $7\times1024+64$ |
| 页表项地址 $1024+39\times4$ | `PTE@1180` | 页表项地址 = PTBR + VPN$\times$4 |
| 每轮 10 次访存 | 4 取指 + 4 PTE + 1 数据 + 1 PTE | 共 10 |

**入口 / 返回值 / 考点对应**:

| 项 | 内容 |
|---|---|
| 入口 | `translate_b(va, &pte_addr)`: VA + 输出 PTE 地址 |
| 返回 | 物理地址; `-1` 表示无有效映射 (Valid == False) |
| 与 crux 对应 | "如何用页虚拟化内存" — 每次访存都要**多读一次页表** |
| 与 Final Q4 对应 | VPN/offset 切分, PTE 地址, PFN 左移拼接 — 全是本函数里的三行 |
| 易错 | PTE 地址是 `PTBR + VPN * sizeof(PTE)`, **不是** `PTBR + VPN` |

---

## 6. §18.5 一次访存轨迹 (p.9–12)

### 6.1 教材程序: `array.c` (原文)

书里用一段简单 C 代码把"分页要多少访存"具体化:

```c
// array.c (原书 §18.5): 把一个 1000 个 int 的数组清零
int array[1000];
...
for (i = 0; i < 1000; i++)
    array[i] = 0;
```

编译与运行的命令 (原文):

```
prompt> gcc -o array array.c -Wall -O
prompt> ./array
```

### 6.2 反汇编: 循环体四条指令 (原文)

要知道这段代码**实际**做哪些访存, 得**反汇编** (Linux 用 `objdump`, Mac 用 `otool`), 看循环用什么指令. 书里得到的汇编是:

```asm
1024 movl $0x0,(%edi,%eax,4)     # 写 0; 立即数写作 $0x0
1028 incl %eax                   # i++
1032 cmpl $0x03e8,%eax           # 与 1000 比较; 立即数写作 $0x03e8
1036 jne  1024                   # 不等则跳回循环头
```

**逐条解读**:

| 地址 | 指令 | 含义 |
|---|---|---|
| `1024` | `movl $0x0,(%edi,%eax,4)` | 把 0 (`$0x0`) 写进地址 `%edi + %eax*4`. `%edi` 是**数组基址**, `%eax` 是**下标 i**; 乘 4 是因为 `int` 占 4 字节 |
| `1028` | `incl %eax` | `i++` |
| `1032` | `cmpl $0x03e8,%eax` | 与十进制 1000 (立即数 `$0x03e8`) 比较 |
| `1036` | `jne 1024` | 不相等就跳回循环开头 |

> **书里的简化**: 假设每条指令 4 字节 (实际 x86 指令是**变长**的). 有了这个假设, 四条指令正好落在 `1024, 1028, 1032, 1036`.

### 6.3 书里假设的虚拟/物理布局

要知道访存落在哪, 必须假设代码与数组在**虚拟内存**里的位置, 以及页表的**内容与位置**:

| 假设项 | 取值 |
|---|---|
| 虚拟地址空间 | **64 KB** |
| 页大小 | **1 KB** |
| 页表结构 | 线性 (数组) |
| 页表位置 | 物理地址 **1 KB = 1024** |
| 代码页 | VA 1024 在 VPN **1** 上; VPN 1 → PFN **4** |
| 数组位置 | VA **40000**–**44000** (不含末字节) |
| 数组占的页 | VPN **39, 40, 41, 42** |
| 数组的映射 | 39→7, 40→8, 41→9, 42→10 |

**算一下数组为什么是 VPN 39..42**:

- 页大小 1 KB $\Rightarrow$ VPN $=\lfloor \text{VA}/1024 \rfloor$;
- $\lfloor 40000/1024 \rfloor = 39$ (因 $39\times1024 = 39936$, $40\times1024=40960$);
- 数组 4000 字节: $40000 \ldots 43999$, 跨 $39936..44031$ 四个页 ⇒ VPN 39, 40, 41, 42 ✓.

**代码为什么在 VPN 1**: $1024/1024 = 1$; 四条指令 1024..1039 全在 VPN 1 内 (1 KB 页 = 1024 字节, VPN 1 覆盖 1024..2047) ✓.

### 6.4 Figure 18.7: 每轮 10 次访存

程序跑起来后:

- **每次取指**产生**两次**内存引用: 一次读页表 (找指令所在物理帧), 一次取指令本身;
- **`mov` 的显式访存**再加两次: 一次读页表翻译数组地址, 一次访问数组.

书里的统计: **每轮循环 10 次访存** =

$$
\underbrace{4}_{\text{取指}}+\underbrace{1}_{\text{显式写数据}}+\underbrace{5}_{\text{页表访问}} = 10.
$$

**Fig 18.7 的三层图** (y 轴是访存类型, x 轴是访存序号):

| 层 | 内容 | 地址 |
|---|---|---|
| 最上 (浅灰) | **页表访问** (只有物理地址) | 1028 (VPN 1 的 PTE), 1180 (VPN 39 的 PTE) |
| 中间 (深灰) | **数组访问** | VA 40000.. / PA 7232.. |
| 最下 (黑) | **指令访问** | VA 1024, 1028, 1032, 1036 / PA 4096, 4100, 4104, 4108 |

**第一轮的 10 次访存 (逐步)**:

| # | 类型 | 虚拟地址 | 页表项地址 | 物理地址 |
|---|---|---|---|---|
| 1 | 读 PTE (VPN 1) | — | 1024+1×4 = **1028** | 1028 |
| 2 | 取指 `movl` | 1024 | — | 4096 |
| 3 | 读 PTE (VPN 1) | — | 1028 | 1028 |
| 4 | 取指 `incl` | 1028 | — | 4100 |
| 5 | 读 PTE (VPN 1) | — | 1028 | 1028 |
| 6 | 取指 `cmpl` | 1032 | — | 4104 |
| 7 | 读 PTE (VPN 1) | — | 1028 | 1028 |
| 8 | 取指 `jne` | 1036 | — | 4108 |
| 9 | 读 PTE (VPN 39) | — | 1024+39×4 = **1180** | 1180 |
| 10 | 写数组 | 40000 | — | 7232 |

**验算 PA**:

- 指令: VPN 1 → PFN 4 ⇒ 基址 $4\times1024 = 4096$; offset $=1024-1024=0$ ⇒ PA 4096 ✓; 1028 的 offset 4 ⇒ 4100 ✓;
- 数组: VPN 39 → PFN 7 ⇒ 基址 7168; offset $=40000-39936=64$ ⇒ PA $7168+64=7232$ ✓.

**后面几轮会变什么** (书里让你自己想):

- **取指与页表地址完全不变** (代码页与 PTE 一直被访问);
- **数组地址每轮 +4**; VPN 39 用完后 (第 257 次 $i=256$: $40000+1024 = 41024$, VPN 40), 页表地址跳到 $1024+40\times4=1184$, 数组 PA 跳到 $8\times1024 + \ldots$;
- 也就是说: **每跨一个页, 就要换一个 PTE**, 于是 4 个数组页 ⇒ 4 次"新 PTE"访问.

> **这只是一个几行的 C 程序**, 你已经能感到理解真实程序访存行为的复杂度. 书里安慰说: 别担心, **它还会更糟** — 接下来要引入的机制只会让这台已经很复杂的机器更复杂.

**命题 18.3 (分页的最坏/常见访存放大)**
**假设**: 线性页表; 每次访存都**不缓存**翻译 (无 TLB); 一条指令至少一次取指, 且可带一次数据访存.
**结论**: 每次访存的实际内存访问次数为 2 (1 次读 PTE + 1 次真正访问); 于是访存时间**至少翻倍**, 程序整体最多可能慢到 2 倍以上.
**证明**: Fig 18.6 的 8 行 `AccessMemory(PTEAddr)` 与 19 行 `AccessMemory(PhysAddr)` 是两次独立访存, 二者串联 (必须等 PTE 回来才能形成 PA), 故延迟相加. 若内存延迟为 $t$, 单次访存从 $t$ 变成 $2t$. 加上取指也要翻译, 每轮 10 次访存里有 5 次纯粹是页表开销 (50%). $\blacksquare$

---

## 7. §18.6 小结 (p.12)

我们把**分页**作为虚拟化内存的方案介绍完了.

**优点**:

1. **不产生外部碎片** — 分页按设计把内存切成**等大**单元;
2. **灵活** — 支持虚拟地址空间的**稀疏使用** (valid 位标掉未用页);
3. **空闲管理简单** — 只要找空闲帧, 不必找"够大的连续块".

**代价** (若不仔细实现):

1. **更慢** — 每次访存多读一次页表, 大量额外内存访问;
2. **更费内存** — 内存里塞满页表而不是有用的应用数据.

所以必须再想点办法, 造出**不仅能用, 而且好用**的分页系统. 接下来两章给答案:

| 章 | 解决什么 | 手段 |
|---|---|---|
| **Ch.19** | 太慢 | **TLB (translation lookaside buffer)** — 把常用翻译缓存进 MMU |
| **Ch.20** | 页表太大 | **多级页表 (multi-level page table)**, **倒排页表 (inverted page table)**, 更大页 |

---

## 8. 与 Lec11 slides 的对齐 (p.19–p.31)

| OSTEP Ch.18 | Lec11 slides | 讲义位置 |
|---|---|---|
| 页与页框等大 | p.19–20 | §1, §2.2 |
| 页表: VPN 下标 → PFN | p.21 | §2.3, §4.1 |
| $\text{PA}=\text{PFN}\times 2^{d}+\text{offset}$ | p.22–24 | §2.4, §5.2 |
| PTE: PFN + V/P/D/R + 保护位 | p.25–26 | §4.2 |
| 32 位页表 4 MB | p.27 | §3.1 |
| 每次访存两次物理访问 | p.28–29 | §5.3, 命题 18.3 |
| "为何左移 PFN" 的练习 | p.29, p.34 | §5.2 的注 + 下面 §8.1 |

### 8.1 为什么是「左移 PFN 再或 offset」而不是「PFN + offset」

slides p.34 专门问过这个. 答:

- **PFN 是"第几个页框"**, 不是字节地址. 要变成字节地址必须乘页大小 $2^{\text{shift}}$, 即**左移**;
- offset 是**页内**偏移, 只占低 shift 位, 左移后低位全 0, **或**上去等价于拼接;
- 若写成 $\text{PFN} + \text{offset}$, 得到的是 $7+5=12$ 这种**没有意义**的数.
- **对照分段**: 分段的 base 是**字节地址**且不必页对齐, 所以必须用**加法**, 可能进位; 分页的 PFN 是**帧号**, 用**拼接**.

### 8.2 一个 16 位 / 1 KiB 页的算例 (与 slides 同构)

**设定**: 16 位 VA, 1 KiB ($2^{10}$) 页, 故 offset **10 位**, VPN **6 位**; PTE 4 字节; 页表从物理地址 0 开始.

**问**: VA $= \texttt{0x2C48}$ 的 PTE 地址与含义?

1. $\texttt{0x2C48} = \texttt{0010 1100 0100 1000}_2$;
2. offset $=$ 低 10 位 $=\texttt{00 0100 1000}_2 = \texttt{0x48} = 72$;
3. VPN $=\texttt{001011}_2 = 11$;
4. PTE 地址 $=0 + 11\times4 = 44$;
5. 若 PTE 给的 PFN $=5$, 则 PA $=(5\ll10)\mid72 = 5120+72 = 5192$.

**核对**: $5192 = 5\times1024 + 72$ ✓, 落在 frame 5 的第 72 字节.

---

## 9. 易错点与自测

### 9.1 易错点

1. **offset 位数算错**. offset 位数 $=\log_2(\text{页大小})$, 与 VA 宽度**无关**; 4 KB 页永远是 12 位, 1 KB 页永远是 10 位.
2. **把 offset 也翻译了**. offset 在翻译中**原样保留**, 它只说明页内第几字节.
3. **PTE 地址写成 `PTBR + VPN`**. 必须是 `PTBR + VPN * sizeof(PTE)`.
4. **把 PA 写成 `PFN + offset`**. 是 `(PFN << shift) | offset`.
5. **以为页表在 MMU 里**. 页表**在内存**; MMU 里只有 **PTBR** 与 (后面的) TLB.
6. **以为页表是全局一张**. 是**每进程一张** (倒排页表是例外).
7. **以为 valid 与 present 一定分开**. x86 只有一个 **P** 位, 语义由 OS 补足.
8. **以为分页没有内部碎片**. 最后一页常常填不满 ⇒ **内部碎片**; 分页消灭的是**外部**碎片.
9. **忽略"取指也要翻译"**. 每轮循环 10 次访存里有 5 次是页表, 不是 1 次.
10. **64 位下仍用线性页表算**. $2^{52}$ 项根本不可行, 必须多级.

### 9.2 自测

1. 64 B 地址空间, 16 B 页, VA 37 的 VPN 与 offset? 若 VPN 2 → PFN 5, PA? (答: VPN 2, offset 5; PA 85)
2. 32 位, 4 KB 页, PTE 4 B, 线性页表多大? 100 进程? (答: 4 MiB; 400 MiB)
3. 同上, 若 PTE 8 B 呢? (答: 8 MiB)
4. 要让 32 位系统的线性页表**恰占一页** (PTE 4 B), 页至少多大? (答: 128 KB)
5. 4 KB 页, PTE 4 B, 页表在 PA 8192, VPN 3 的 PTE 在哪个物理地址? (答: $8192+12=8204$)
6. 上题 PTE 里 PFN $=9$, VA 的 offset $=0x123$, PA? (答: $9\times4096+0x123 = 36864+291 = 37155$)
7. 为什么每轮循环是 10 次访存而不是 5 次? (答: 4 次取指 + 1 次数据, 每次都要先读 PTE ⇒ 5+5)
8. 分页为什么没有外部碎片? 代价是什么? (答: 块等大; 代价是内部碎片 + 页表内存 + 翻译变慢)
9. x86 PTE 的 P 位为 0 时, 硬件知道是"不在内存"还是"非法"吗? (答: 不知道, 要 OS 查额外结构)
10. 若 VA 64 位, 页 4 KB, PTE 8 B, 线性页表多大? 这说明什么? (答: $2^{52}\times8=2^{55}$ B; 线性页表不可行)

### 9.3 位宽题模板 (Final Q4)

给一组参数, 按这个顺序推:

1. **offset 位数** $=\log_2(\text{页大小})$;
2. **VPN 位数** $=$ VA 位数 $-$ offset 位数;
3. **PTE 个数** $=2^{\text{VPN 位数}}$;
4. **页表大小** $=$ PTE 个数 $\times$ PTE 宽度;
5. 若要多级: 每级索引位数 $k$ 满足 $2^{k}\times\text{PTE 宽度}\le\text{页大小}$;
6. **级数** $=\lceil \text{VPN 位数}/k\rceil$;
7. **PA 位数** $=$ offset 位数 $+$ PFN 位数.

---

## 10. 术语对照

| 中文 | English | 含义 |
|---|---|---|
| 分页 | paging | 把地址空间与物理内存都切成等大单元 |
| 页 | page (virtual page) | 虚拟地址空间的等大单元 |
| 页框 | page frame | 物理内存的等大槽位, 装一个页 |
| 页号 | virtual page number (VPN) | VA 高位, 用作页表下标 |
| 页内偏移 | offset | VA 低位, 页内第几字节, 翻译时不变 |
| 帧号 | page frame number (PFN / PPN) | 物理帧编号 |
| 页表 | page table | 每进程的 VPN→PFN 映射结构 |
| 页表项 | page table entry (PTE) | 一项: PFN + 控制位 |
| 线性页表 | linear page table | 用数组实现的页表, VPN 作下标 |
| 页表基址寄存器 | page-table base register (PTBR) | 指向当前进程页表的物理地址 |
| 有效位 | valid bit | 该翻译是否有效; 支持稀疏地址空间 |
| 保护位 | protection bits | 该页可否读/写/执行 |
| 存在位 | present bit | 页在内存还是在磁盘 |
| 脏位 | dirty bit | 页被带入后是否被修改 |
| 引用位 | reference bit (accessed bit) | 页是否被访问过 |
| 地址翻译 | address translation | VA → PA 的过程 |
| 稀疏地址空间 | sparse address space | 大部分虚拟页未使用 |
| 内部碎片 | internal fragmentation | 最后一个页填不满的浪费 |
| 外部碎片 | external fragmentation | 空闲块太小无法满足请求 (分页没有) |
| 页表项宽度 | PTE width | 一项多少字节, 决定页表大小 |
| 访存放大 | memory-reference amplification | 每次访存变成两次 (页表 + 数据) |
| 倒排页表 | inverted page table | 以物理帧为索引的页表 (Ch.20) |
