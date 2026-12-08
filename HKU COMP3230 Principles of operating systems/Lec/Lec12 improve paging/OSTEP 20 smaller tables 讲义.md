# OSTEP Ch.20 — Paging: Smaller Tables: 更小的页表

- **来源**: `Lec/Lec12 improve paging/OSTEP 20 smaller tables.pdf` (15 页; 原书 `vm-smalltables.pdf`)
- **课程**: COMP3230B Principles of Operating Systems (HKU); 对应 `Lec/Lec12 improve paging/Lec12 improve paging.pdf` 后半 (多级页表, PTE 位宽, TLB)
- **原书**: OSTEP (Operating Systems: Three Easy Pieces) Ch.20, §20.1–§20.6
- **在线**: http://pages.cs.wisc.edu/~remzi/OSTEP/vm-smalltables.pdf
- **本章 Figure**: 20.1–20.6 (共 6 张; 每张都逐步讲解, 不写「见 Figure」)
- **本章教材代码**: **本章无教材 `.c` 示例**. 正文的可执行片段是 **Figure 20.6 的多级页表翻译控制流伪代码** 与 **§20.2 的混合方案地址计算式**; 二者均**全文入库并逐行加注**. 书中没有可直接编译的 C 程序, 章末 Homework 只给 `paging-multilevel-translate.py` 模拟器, 未附源码.
- **本章公式**: 线性页表大小, 页大小与 PTE 数, 两级/多级索引位宽, PTE 地址, 物理地址拼接, TLB 项宽度 — 全部给出推导与数值例.
- **术语**: 虚拟页号 (virtual page number, VPN); 页内偏移 (offset); 物理帧号 (physical frame number, PFN); 页表项 (page-table entry, PTE); 页目录项 (page directory entry, PDE); 页表基址寄存器 (page table base register, PTBR); 页目录基址寄存器 (page directory base register, PDBR); 转换后备缓冲器 (translation lookaside buffer, TLB).

> 一句话: 线性页表 (linear page table) 是「按 VPN 直接索引的大数组」, 一个 32 位进程就要 4 MB; 三种缩小办法是 **更大页 (bigger pages)** (省表但内部碎片大), **分页 + 分段混合 (hybrid paging and segmentation)** (按段建表, 但重新引入外部碎片), 以及 **多级页表 (multi-level page table)** (把页表本身分页, 无效部分不分配, 代价是 TLB miss 时多级访存). 最后还有 **倒排页表 (inverted page table)** 和 **把页表换到磁盘 (swapping page tables to disk)**. 2023 Final Q4 的核心训练章.

---

## 0. 一页速览

| 节 | 主题 | 关键结论 / 数字 |
|---|---|---|
| 开篇 | 为什么页表太大 | 32 位 VA + 4 KB 页 + 4 B PTE → 每进程 $2^{20}$ 项 = **4 MB**; 100 进程 = 400 MB |
| §20.1 | 更大的页 | 16 KB 页 → VPN 18 位, 表变 **1 MB** (缩小 4 倍); 代价是**内部碎片 (internal fragmentation)** |
| §20.2 | 分页 + 分段 | 每个逻辑段一张页表; 32 位 VA 切成 `2 位段号 + 18 位 VPN + 12 位 offset`; 段界寄存器限制表长; 重新引入**外部碎片 (external fragmentation)** |
| §20.3 | 多级页表 | 页表分页; **页目录 (page directory)** 记录哪些页表页有效; 只为用到的地址空间分配; TLB miss 多一次访存 |
| 详细例 | 16 KB 空间 / 64 B 页 | `4 位 PD index + 4 位 PT index + 6 位 offset`; `0x3F80 → 0x0DC0` |
| 更多级 | 30 位空间 / 512 B 页 | 每页 128 个 PTE → 7 位索引; VPN 21 位 → **3 级** (`7+7+7`) |
| §20.4 | 倒排页表 | 每个**物理页**一项, 记录 `(pid, VPN)`; 用哈希查找; PowerPC |
| §20.5 | 页表换到磁盘 | 页表放在内核虚拟内存, 内存紧张时可换出; VAX/VMS |
| §20.6 | 总结 | 时间换空间; 结构选择取决于内存约束与 TLB 代价 |

---

## 1. 问题: 线性页表为什么太大 (PDF p.1)

**设定**: 32 位虚拟地址空间 (virtual address space), 页大小 4 KB ($2^{12}$ B), 每个页表项 (page-table entry, PTE) 4 B.

**第一步: 算 VPN 与 offset 的位数**:

$$
\text{offset bits}=\log_2(4\,\mathrm{KiB})=\log_2(2^{12})=12,\qquad
\text{VPN bits}=32-12=20 .
$$

**第二步: 算页表项数**:

$$
\#\mathrm{PTE}=2^{\text{VPN bits}}=2^{20}=1{,}048{,}576 .
$$

**第三步: 算页表大小**:

$$
\text{page table size}=\#\mathrm{PTE}\times \text{PTE size}
=2^{20}\times 4\,\mathrm{B}=4\,\mathrm{MiB}.
$$

**第四步: 乘上进程数**. 系统通常**每个进程一张页表**; 100 个活跃进程就要

$$
100\times 4\,\mathrm{MiB}=400\,\mathrm{MiB}
$$

**仅仅用于页表**. 这还没算进程真正要用的数据. 而且 64 位地址空间下, 线性表会大到不可能实现.

> **CRUX: HOW TO MAKE PAGE TABLES SMALLER? (如何让页表更小?)**
> Simple array-based page tables (usually called linear page tables) are too big, taking up far too much memory on typical systems. How can we make page tables smaller? What are the key ideas? What inefficiencies arise as a result of these new data structures?
> (简单的数组式页表 — 通常称**线性页表** — 太大, 在典型系统上占掉太多内存. 怎样把页表变小? 关键思路是什么? 这些新数据结构又带来哪些低效?)

**病根**: 线性页表为**整个虚拟地址空间**的每个 VPN 都留一个表项, 哪怕该页从未被使用. 一个只用了代码段, 一小块堆和栈的进程, 中间大片地址是空的, 却仍要为之保留 PTE. 这叫**稀疏 (sparse)** 地址空间, 线性表对稀疏非常浪费.

**解决方向**:
1. 让每个 PTE 覆盖更大的区域 → **更大的页**.
2. 只为**实际使用的段**建表 → **分页 + 分段混合**.
3. 把页表本身**分页**, 无效的页表页根本不分配 → **多级页表**.
4. 不为虚拟页建表, 而为**物理页**建表 → **倒排页表**.
5. 页表太大装不下 → **把页表换到磁盘**.

---

## 2. §20.1 简单解法: 更大的页 (PDF p.1–2)

### 2.1 16 KB 页的算术

仍用 32 位地址空间, 但页大小改为 16 KB ($2^{14}$ B):

$$
\text{offset bits}=14,\qquad \text{VPN bits}=32-14=18,
$$
$$
\#\mathrm{PTE}=2^{18}=262{,}144,\qquad
\text{page table size}=2^{18}\times 4\,\mathrm{B}=1\,\mathrm{MiB}.
$$

页大小从 4 KB 变 16 KB (×4), VPN 位数从 20 变 18 (少 2 位), 表项数变为原来的 $1/4$, 页表也正好变为 $1/4$. 这个比例不是巧合:

**命题 20.1 (页表大小与页大小的反比关系) (自拟)** — *page-table size scales inversely with page size*
**假设**: 虚拟地址位数 $V$ 固定; 页大小 $P=2^p$; PTE 大小 $E$ 固定; 采用线性页表, 且为全部 VPN 都分配 PTE.
**结论**:
$$
\#\mathrm{PTE}=2^{V-p},\qquad S_{\mathrm{PT}}=2^{V-p}\cdot E=\frac{2^V E}{P}.
$$
因此 $P$ 变为 $k$ 倍时, 页表大小变为 $1/k$.
**证明**: 页内偏移占 $p=\log_2 P$ 位, 剩下 $V-p$ 位是 VPN; VPN 的每一种取值对应一个 PTE, 故表项数为 $2^{V-p}$. 每项 $E$ 字节, 乘起来即 $S_{\mathrm{PT}}$. 把 $P=2^p$ 代入得 $S_{\mathrm{PT}}=2^V E/P$, 对 $P$ 的反比关系立得. $\blacksquare$

### 2.2 代价: 内部碎片

大页的致命问题是**内部碎片 (internal fragmentation)**: 浪费发生在**分配单元内部**. 进程申请一页却只用几个字节, 整页仍被占住; 页越大, 平均浪费越大. 于是大多数系统在常见情况下仍用较小的页: x86 用 4 KB, SPARCv9 用 8 KB.

### 2.3 ASIDE: 多种页大小 (multiple page sizes)

许多体系结构 (MIPS, SPARC, x86-64) **同时支持多种页大小**: 通常用小的 4 KB / 8 KB 页, 但应用可以请求一个**大页 (superpage / large page)**, 例如 4 MB, 用于放一个频繁使用的大数据结构. 这样只占**一个 TLB 项**, 显著降低 TLB 压力.

**注意**: 多页大小的**主要目的不是省页表空间**, 而是**降低 TLB 压力**, 让程序访问更大的地址范围而不至于频繁 TLB miss. 代价是 OS 的虚拟内存管理显著复杂 [N+02], 所以有些系统干脆给应用一个「直接请求大页」的接口.

> **结论**: 更大页能按比例缩小页表, 但内部碎片使其不能作为通用解法; 且多页大小的真正动机通常是 TLB, 不是页表大小.

---

## 3. §20.2 混合方案: 分页 + 分段 (PDF p.2–5)

### 3.1 先看清线性表浪费在哪

书用一个小例子: **16 KB 地址空间**, **1 KB 页**. 于是

$$
\text{offset}=10\text{ 位},\qquad \text{VPN}=14-10=4\text{ 位},\qquad \#\mathrm{PTE}=2^4=16.
$$

16 个 PTE, 若每项 4 B, 整张表只有 64 B. 但 Figure 20.2 显示: 真正有效的只有 4 项 — code 的 VPN 0, heap 的 VPN 4, stack 的 VPN 14 与 15 — 其余 12 项全部 `valid=0`. 在 16 KB 的小空间里浪费已经如此明显, 32 位空间的浪费只会更可怕.

**Figure 20.2 的完整内容** (16 KB 地址空间, 1 KB 页):

| VPN | valid | prot | PFN | present | dirty | 含义 |
|---|---|---|---|---|---|---|
| 0 | 1 | r-x | 10 | 1 | 0 | 代码页 |
| 1 | 0 | — | — | — | — | 未使用 |
| 2 | 0 | — | — | — | — | 未使用 |
| 3 | 0 | — | — | — | — | 未使用 |
| 4 | 1 | rw- | 23 | 1 | 1 | 堆页 |
| 5 | 0 | — | — | — | — | 未使用 |
| 6 | 0 | — | — | — | — | 未使用 |
| 7 | 0 | — | — | — | — | 未使用 |
| 8 | 0 | — | — | — | — | 未使用 |
| 9 | 0 | — | — | — | — | 未使用 |
| 10 | 0 | — | — | — | — | 未使用 |
| 11 | 0 | — | — | — | — | 未使用 |
| 12 | 0 | — | — | — | — | 未使用 |
| 13 | 0 | — | — | — | — | 未使用 |
| 14 | 1 | rw- | 28 | 1 | 1 | 栈页 |
| 15 | 1 | rw- | 4 | 1 | 1 | 栈页 |

**Figure 20.1** 是同一地址空间的示意: 虚拟地址空间 0–15 共 16 个 1 KB 页, code 在 VPN 0, heap 在 VPN 4, stack 在 VPN 14–15; 物理内存有 32 个帧 (0–31), 映射关系就是上表的 PFN. 中间大片 `(free)` 在页表里仍要占 12 个无效 PTE — 这就是浪费.

### 3.2 混合思路

**核心想法**: 不要为**整个地址空间**建一张页表, 而是为**每个逻辑段 (logical segment)** 建一张页表. 例子里就是 code, heap, stack 三张表.

在纯分段 (segmentation) 里, 每个段有一对 **基址 / 界限寄存器 (base / bounds register)**: base 指出段在物理内存的起点, bounds 指出段大小. 在混合方案里:

- **base** 不再指向段本身, 而是存放**该段页表的物理起始地址**;
- **bounds** 不再表示段字节数, 而是表示**该段页表的项数** (即最大有效页号 + 1, 越界阈值);
- 每个进程因此有**多张页表**, 上下文切换 (context switch) 时必须切换这些 base/bounds 寄存器.

### 3.3 32 位地址的切分

**设定**: 32 位虚拟地址, 4 KB 页, 地址空间分成 4 个段; 本例子只用 3 个: code, heap, stack.

- 页内偏移 12 位;
- 用**最高 2 位**做段号 (segment number, SN): `00` = 未使用, `01` = code, `10` = heap, `11` = stack;
- 剩下 $32-2-12=18$ 位做**段内 VPN**.

位布局:

```text
31 30 | 29 ........................ 12 | 11 ........ 0
  SN  |            VPN (18 位)        |  Offset (12 位)
 2 位 |                                |
```

**注意**: 这里的 VPN 是**段内页号**, 每个段都从 0 开始编号. 所以 code 的 VPN 0 和 heap 的 VPN 0 是**不同**的页, 分别由各自页表翻译.

### 3.4 地址计算 (教材 §20.2 的公式, 全文入库)

```c
// OSTEP §20.2: hybrid paging + segmentation 的地址计算 (教材原文伪代码)
SN  = (VirtualAddress & SEG_MASK) >> SN_SHIFT;       // 取最高 2 位: 段号
VPN = (VirtualAddress & VPN_MASK) >> VPN_SHIFT;      // 取中间 18 位: 段内页号
AddressOfPTE = Base[SN] + (VPN * sizeof(PTE));       // 段页表基址 + 页号 * 表项大小
```

**逐行解释**:

| 行 | 代码 | 含义 |
|---|---|---|
| 1 | `SN = (VirtualAddress & SEG_MASK) >> SN_SHIFT` | 用掩码取出最高 2 位, 右移到位; `SEG_MASK = 0xC0000000`, `SN_SHIFT = 30` |
| 2 | `VPN = (VirtualAddress & VPN_MASK) >> VPN_SHIFT` | 取出中间 18 位; `VPN_MASK = 0x3FFFF000`, `VPN_SHIFT = 12` |
| 3 | `AddressOfPTE = Base[SN] + (VPN * sizeof(PTE))` | 用**该段**的页表基址, 加上页内索引乘表项大小 |

这段与线性页表的查表公式几乎一样, **唯一区别**是用 `Base[SN]` 代替了单一的页表基址寄存器 (page table base register, PTBR).

**硬件在 TLB miss 时的完整动作**:

1. 取 SN, 选中对应的 base/bounds 对.
2. 若 `VPN >= Bounds[SN]`, 说明访问越出该段 → 抛异常, 通常终止进程.
3. 否则算 `AddressOfPTE = Base[SN] + VPN * sizeof(PTE)`, 读 PTE.
4. 若 PTE 无效 → 异常; 若有效 → 取 PFN, 与 offset 拼成物理地址.
5. 填 TLB, 重试指令.

**界限例**: 若 code 段只用了前 3 页 (页号 0, 1, 2), 则 code 的页表只分配 3 项, `Bounds[code] = 3`; 任何 `VPN >= 3` 的 code 访问都越界. 访问 heap 的 VPN 5 不会去看 code 的表, 而是看 heap 的 base/bounds — 这正是「按段隔离」的好处.

### 3.5 省了多少, 又付出了什么

**省的**: 段之间的巨大空洞不再需要无效 PTE. 线性表要为全部 $2^{20}$ 个 VPN 留项; 混合方案只为每段**实际页数**留项. 若 code 3 页, heap 1 页, stack 2 页, 三张表共 6 项; 每项 4 B 时只有 24 B, 相对 4 MB 是数量级的节省.

**代价 1: 仍然依赖分段**. 分段假设地址空间有「代码 / 堆 / 栈」这种规整用法. 如果一个段**很大但很稀疏** (例如一个巨大的稀疏堆), 该段的页表仍会很大, 浪费又回来了.

**代价 2: 外部碎片 (external fragmentation)**. 大多数内存按**页大小**管理, 但页表现在可以是**任意大小** (PTE 的整数倍, 如 12 B, 24 B). 在物理内存里给这种「不整齐」的对象找空间更麻烦, 于是重新引入外部碎片.

**代价 3: 上下文切换更贵**. 每个进程有多组 base/bounds, 切换时要保存/恢复多张页表的位置.

**比较**:

| 方案 | 表项数 | 空洞处理 | 主要问题 |
|---|---|---|---|
| 线性页表 | 全部 VPN | 空洞也要无效 PTE | 表太大 |
| 混合 (分段 + 分页) | 每段实际页数 | 段间空洞不占表 | 段内稀疏仍浪费; 外部碎片 |
| 多级页表 | 只为有效区域分配页表页 | 任意稀疏都能省 | TLB miss 多级访存; 复杂 |

---

## 4. §20.3 多级页表 (PDF p.5–7)

### 4.1 基本思想

多级页表不依赖分段, 而是直接攻击「无效表项占内存」:

1. 把线性页表**切成页大小的单元** (page-sized units);
2. 如果**整整一页 PTE** 全部无效, 就**根本不分配**这一页;
3. 用一个新结构 **页目录 (page directory)** 记录「某一页页表是否有效, 有效时在哪」.

页目录本身是一个数组, 每个元素叫 **页目录项 (page directory entry, PDE)**. 在简单的两级表里, 页目录**每页页表对应一项**.

**Figure 20.3**: 左边是线性页表, 虽然中间大片无效, 仍占 4 个页表页 (PFN 201–204); 右边是多级表, 页目录 (PFN 200) 只有第 1 项和第 4 项有效, 分别指向 PFN 201 和 PFN 204; 中间两页页表**没有分配**. 直观理解: 多级表让线性页表的某些部分「消失」, 把帧还给别的用途.

### 4.2 PDE 的 valid 位语义 (容易考错)

PDE 也有 `valid` 位与 `PFN`. 但它的 `valid` 含义与 PTE **不同**:

- **PTE.valid = 1**: 这个**虚拟页**有合法映射.
- **PDE.valid = 1**: 这个 PDE 指向的**那一页页表**中, **至少有一个 PTE** 的 `valid = 1`. 换句话说, 该页表页里至少有一个合法页.
- **PDE.valid = 0**: 整页页表都没有合法 PTE; 此时 PDE 的其余字段**未定义 (undefined)**, 硬件不应去读它指向的页.

**为什么这样定义**: 页目录只需要回答「这一页页表值不值得分配」. 只要有一个合法 PTE, 这一页就必须存在; 一个都没有, 整页可以不存在.

### 4.3 优点

1. **按使用量分配**: 多级表只按「实际用到的地址空间」分配页表页, 因此紧凑, 天然支持稀疏地址空间.
2. **每块都装进一页**: 精心构造时, 页目录和每个页表页都恰好是一页, 便于内存管理; OS 需要扩表时, 直接拿一个空闲页即可.
3. **不需要连续物理内存**: 线性表必须**整块连续**; 4 MB 的连续空闲内存在大表时很难找. 多级表通过页目录的间接层, 把各页页表页放到**任意**物理位置.

### 4.4 代价

1. **TLB miss 更贵**: 两级表在 TLB miss 时要**两次内存读** (先读 PDE, 再读 PTE), 线性表只要一次. TLB 命中时二者一样快. 这是典型的**时间-空间权衡 (time-space trade-off)**.
2. **复杂度更高**: 无论硬件还是 OS 处理 TLB miss, 多级查表都更复杂. 系统设计者要警惕无谓复杂度, 但为了省内存, 这里值得.

> **TIP: UNDERSTAND TIME-SPACE TRADE-OFFS (理解时空权衡)** — 想让数据结构访问更快, 通常要付空间代价; 反过来, 想省空间, 通常要付访问时间. 多级页表选了后者.

> **TIP: BE WARY OF COMPLEXITY (警惕复杂度)** — 好的系统构建者实现「能完成任务的最简系统」. 多级页表增加了查表复杂度, 但换来宝贵的内存节省, 这是**有明确收益**的复杂度; 不要为 premature optimization 引入难以理解, 维护, 调试的结构.

---

## 5. 详细的两级例子 (PDF p.7–10)

这是本章最值得手算的例子, 也是 Final 计算题的模板.

### 5.1 参数与位宽

**设定**: 16 KB 地址空间, 64 B 页, PTE 4 B.

$$
\text{VA bits}=14,\quad \text{offset}=\log_2 64=6,\quad \text{VPN}=14-6=8.
$$

**线性页表**: $2^8=256$ 个 PTE, 每个 4 B:

$$
S_{\mathrm{PT}}=256\times 4=1024\,\mathrm{B}=1\,\mathrm{KiB}.
$$

因为页是 64 B, 这 1 KB 页表可以切成

$$
\frac{1024}{64}=16\text{ 页},
$$

每页放

$$
\frac{64}{4}=16\text{ 个 PTE}.
$$

**页目录**: 每页页表对应一个 PDE, 共 16 个 PDE. 若 PDE 也是 4 B, 页目录大小 $16\times4=64\,\mathrm{B}$, **恰好一页**.

**索引位数**:

$$
\#\mathrm{PDE}=16\Rightarrow \text{PD index}=4\text{ 位},\qquad
\#\mathrm{PTE/page}=16\Rightarrow \text{PT index}=4\text{ 位}.
$$

**位布局**:

```text
13 12 11 10 | 9 8 7 6 | 5 4 3 2 1 0
 PD Index   | PT Index |   Offset
   4 位     |   4 位   |    6 位
```

等价地, 对 8 位 VPN:

```text
VPN[7:4] = PD Index     VPN[3:0] = PT Index     Offset[5:0]
```

### 5.2 两个地址公式

$$
\mathrm{PDEAddr}=\mathrm{PDBR}+(\mathrm{PDIndex}\times \mathrm{sizeof(PDE)}),
$$

$$
\mathrm{PTEAddr}=(\mathrm{PDE.PFN}\times 2^{\mathrm{SHIFT}})+(\mathrm{PTIndex}\times \mathrm{sizeof(PTE)}),
$$

其中 $\mathrm{SHIFT}=6$ 是页内偏移位数 (即页大小 $2^6$). **关键点**: 从 PDE 拿到的 PFN 是**页帧号**, 不是字节地址, 必须先左移 `SHIFT` 位, 变成该页表页的**物理基址**, 才能加页内偏移.

### 5.3 Figure 20.4: 16 KB 空间里放了什么

| VPN 范围 | 用途 | 是否有效 |
|---|---|---|
| 0–1 | code | 有效 |
| 2–3 | 空闲 | 无效 |
| 4–5 | heap | 有效 |
| 6–253 | 大片空闲 | 无效 |
| 254–255 | stack | 有效 |

**线性表视角**: 256 个 PTE 全在, 其中 250 个无效 (6 个有效: VPN 0, 1, 4, 5, 254, 255). **多级视角**: 只有 VPN 0–15 所在的第 1 页页表, 和 VPN 240–255 所在的最后 1 页页表需要分配; 中间 14 页页表全部不分配.

### 5.4 Figure 20.5: 页目录与两页页表的内容

**页目录 (位于 PFN 200; 若 offset 为 6 位, 则 PDBR = $200\times2^{6}=12800=\texttt{0x3200}$; 表中 PDE 的 PFN 是页表页号)**:

| PDE index | valid | PFN | 指向的页表页 |
|---|---|---|---|
| 0 | 1 | 100 | VPN 0–15 的页表 |
| 1 | 0 | — | 未分配 |
| 2 | 0 | — | 未分配 |
| … | 0 | — | 未分配 |
| 14 | 0 | — | 未分配 |
| 15 | 1 | 101 | VPN 240–255 的页表 |

**页表页 @ PFN 100** (index 0–15 对应 VPN 0–15):

| PT index | VPN | valid | prot | PFN |
|---|---|---|---|---|
| 0 | 0 | 1 | r-x | 10 |
| 1 | 1 | 1 | r-x | 23 |
| 2 | 2 | 0 | — | — |
| 3 | 3 | 0 | — | — |
| 4 | 4 | 1 | rw- | 80 |
| 5 | 5 | 1 | rw- | 59 |
| 6–15 | 6–15 | 0 | — | — |

**页表页 @ PFN 101** (index 0–15 对应 VPN 240–255; 本图只画最后两项):

| PT index | VPN | valid | prot | PFN |
|---|---|---|---|---|
| 14 | 254 | 1 | rw- | 55 |
| 15 | 255 | 1 | rw- | 45 |

其余 index 在本页中为无效 (图里未全部画出).

### 5.5 逐步翻译 `0x3F80`

**第一步: 写成 14 位二进制**.

`0x3F80` = `0011 1111 1000 0000`; 取低 14 位:

```text
11 1111 1000 0000
```

**第二步: 切分**:

```text
VPN = 11 1111 10 = 1111 1110 = 254
Offset = 00 0000 = 0
PD Index = 1111 = 15
PT Index = 1110 = 14
```

**第三步: 查页目录**. 用 `PD Index = 15` 选最后一个 PDE. 它 `valid=1`, `PFN=101`, 指向 PFN 101 那一页页表.

**第四步: 查页表**. 在 PFN 101 的页表页里, 用 `PT Index = 14` 选第 15 个 PTE (从 0 数). 它 `valid=1`, `PFN=55`, 即 VPN 254 映射到物理页 55.

**第五步: 拼物理地址**.

$$
\mathrm{PA}=(\mathrm{PTE.PFN}\times 2^{6})+\mathrm{Offset}
=(55\times 2^{6})+0=55\times64=3520=\texttt{0x0DC0}.
$$

**验算**: $55=32+16+4+2+1$ = 二进制 `110111`; 左移 6 位得 `110111 000000` = `0x0DC0`. 正确.

### 5.6 同一张表上的其它翻译 (自测)

| 虚拟地址 | VPN | PD index | PT index | PTE 结果 | 物理地址 |
|---|---|---|---|---|---|
| `0x0000` | 0 | 0 | 0 | PFN 10 | $10\times64=\texttt{0x280}$ |
| `0x0040` | 1 | 0 | 1 | PFN 23 | $23\times64=\texttt{0x5C0}$ |
| `0x0080` | 2 | 0 | 2 | `valid=0` | **段错误 (segmentation fault)** |
| `0x3F80` | 254 | 15 | 14 | PFN 55 | $\texttt{0x0DC0}$ |
| `0x3FC0` | 255 | 15 | 15 | PFN 45 | $45\times64=\texttt{0xB40}$ |

**注意**: `0x0080` 的 VPN 2 在页目录里是**有效**的 (因为 PDE 0 指向的页表页里还有 VPN 0/1/4/5 等有效项), 但具体到 VPN 2 的 PTE 是无效的. 这正好说明 **PDE.valid 与 PTE.valid 不是一回事**.

### 5.7 空间账

| 结构 | 线性页表 | 两级页表 |
|---|---|---|
| 页目录 | 无 | 1 页 (64 B) |
| 页表页 | 16 页 (1024 B) | 2 页 (128 B) |
| 合计 | 16 页 | **3 页** (192 B) |
| 节省 | — | 13 页 (81.25%) |

在 32 位 / 64 位空间里, 这种节省会被放大很多个数量级.

---

## 6. 多于两级 (PDF p.11–12)

### 6.1 为什么两级不够

**设定**: 30 位虚拟地址, **512 B** 页, PTE 4 B.

$$
\text{offset}=\log_2 512=9,\qquad \text{VPN}=30-9=21.
$$

每页能放的 PTE 数:

$$
\frac{512}{4}=128=2^7,
$$

所以页表索引需要 **7 位**.

**若只做两级**: 剩下给页目录的是 $21-7=14$ 位, 页目录有 $2^{14}=16{,}384$ 项; 每项 4 B:

$$
16{,}384\times4=65{,}536\,\mathrm{B}=64\,\mathrm{KiB}.
$$

但一页只有 512 B, 64 KB 的页目录要占

$$
\frac{64\,\mathrm{KiB}}{512\,\mathrm{B}}=128
$$

页. 「每一块都装进一页」的目标破产.

### 6.2 三级切分

把 21 位 VPN 平均切成三段, 每段 7 位:

```text
29 23 | 22 16 | 15 9 | 8 0
PD0   | PD1   | PT   | Offset
7 位  | 7 位  | 7 位 | 9 位
```

- **PD Index 0** (最高 7 位) 查**顶层页目录**;
- 顶层 PDE 给出**第二层页目录**的 PFN;
- **PD Index 1** (中间 7 位) 查第二层页目录, 得到**页表页**的 PFN;
- **PT Index** (低 7 位) 查页表, 得到数据页 PFN;
- 加 9 位 offset 得物理地址.

**每级结构都能装进一页**:

$$
128\text{ 项}\times4\,\mathrm{B}=512\,\mathrm{B}=\text{一页}.
$$

**代价**: TLB miss 时要做 **3 次页表内存读** (顶层 PDE, 第二层 PDE, PTE), 再加 1 次数据读, 共 4 次内存访问; 两级时是 3 次. 级数越深, miss 越贵.

### 6.3 级数的通式

**命题 20.2 (多级页表级数公式) (自拟)** — *number of levels in a multi-level page table*
**假设**: 虚拟地址 $V$ 位; 页大小 $P=2^p$; PTE 大小 $E=2^e$; 每一级索引都从一个**整页**中取, 即每级索引位数 $b=\log_2(P/E)=p-e$; 忽略顶级可能不用满的情况.
**结论**:
$$
\text{VPN bits}=V-p,\qquad
L=\left\lceil \frac{V-p}{b}\right\rceil
=\left\lceil \frac{V-p}{\log_2(P/E)}\right\rceil .
$$
**证明**: 每级页表页能放 $P/E$ 个表项, 因此一级索引最多区分 $P/E=2^b$ 个下一级对象, 即每级消耗 $b$ 位 VPN. 要把 $V-p$ 位 VPN 全部索引完, 至少需要 $\lceil (V-p)/b\rceil$ 级; 取这个级数即可让每级都不超过一页. $\blacksquare$

**注意**: 当 $(V-p)$ 不能被 $b$ 整除时, **最高级**只用剩下的较少位数. 例如 $V=32$, $P=1\,\mathrm{KiB}$ ($p=10$), $E=4\,\mathrm{B}$ ($e=2$), 则 $b=8$, VPN $=22$, $L=\lceil22/8\rceil=3$, 切分为 `6 + 8 + 8` (最高级 6 位, 下面两级各 8 位).

### 6.4 几种真实/典型切分

| 体系 | VA 位 | 页大小 | PTE 大小 | offset | VPN | 每页 PTE 数 | 索引位 | 级数 | 切分 |
|---|---|---|---|---|---|---|---|---|---|
| 经典 x86 两级 | 32 | 4 KB | 4 B | 12 | 20 | $2^{10}$ | 10 | 2 | `10 + 10 + 12` |
| x86 PAE | 32 | 4 KB | 8 B | 12 | 20 | $2^9$ | 9 | 3 | `2 + 9 + 9 + 12` |
| IA-32e (x86-64) 四级 | 48 | 4 KB | 8 B | 12 | 36 | $2^9$ | 9 | 4 | `9 + 9 + 9 + 9 + 12` |
| 书中三级例 | 30 | 512 B | 4 B | 9 | 21 | $2^7$ | 7 | 3 | `7 + 7 + 7 + 9` |
| 本章 16 KB 两级例 | 14 | 64 B | 4 B | 6 | 8 | $2^4$ | 4 | 2 | `4 + 4 + 6` |

> **记忆口诀**: **offset 看页大小; 每级 index 看「一页能放几个 PTE」; 级数看 VPN 要切几刀**. 这三步能覆盖绝大多数考题.

---

## 7. §20.4 倒排页表 (PDF p.13)

前面所有方案都是「每个虚拟页一项」. **倒排页表 (inverted page table)** 反过来: **每个物理页一项**.

- 系统只有**一张**倒排表, 不是每进程一张;
- 表项记录: **哪个进程**在使用这个物理页, 以及该进程的**哪个虚拟页**映射到这里;
- 表项数 = **物理帧数**, 与虚拟地址空间大小、进程数无关.

**查找**: 给定 `(pid, VPN)`, 要在这张表里找对应项. 线性扫描太贵, 所以通常在表上建**哈希表 (hash table)** 加速. PowerPC 是采用这种结构的例子 [JM98].

**规模例** (自拟): 4 GB 物理内存, 4 KB 页 → $2^{20}$ 个物理页; 每项若 8 B, 倒排表约 8 MB, **与进程数无关**. 对比: 100 个 32 位进程的线性表共 400 MB.

**优点**:

- 表大小只随**物理内存**增长, 不随虚拟空间/进程数增长;
- 天然没有「为不存在的虚拟页留空项」的浪费.

**缺点**:

- 按 `(pid, VPN)` 查找不是数组索引, 需要搜索/哈希, **TLB miss 更贵**;
- 哈希冲突要处理;
- **共享页 (shared page)** 麻烦: 一个物理页若被多个进程映射, 倒排表的一项只能记录一个 `(pid, VPN)`, 需要额外机制;
- 换出/换入时, 表项与物理页绑定, 管理更复杂.

**比较**:

| 结构 | 表项数 | 查找方式 | 稀疏支持 | 主要代价 |
|---|---|---|---|---|
| 线性页表 | 每进程 $2^{\mathrm{VPN}}$ | 数组索引, $O(1)$ | 差 | 内存大 |
| 多级页表 | 按有效区域分配 | 多级数组索引, $O(L)$ | 好 | TLB miss 多级访存 |
| 倒排页表 | 物理帧数 | 哈希/搜索 | 与虚拟空间无关 | 查找贵; 共享难 |

**书中的大道理**: 页表**只是数据结构**. 你可以把它做小/做大, 做慢/做快; 多级与倒排只是众多可能中的两个例子.

---

## 8. §20.5 把页表换到磁盘 (PDF p.13)

到此为止都假设页表**常驻内核物理内存**. 即使用了各种缩小技巧, 页表仍可能大到装不下.

**做法**: 一些系统把页表放在**内核虚拟内存 (kernel virtual memory)** 中, 于是内存紧张时可以把**页表页本身**换出到磁盘. 这样页表也能参与分页, 不必全部常驻. 书里把这个话题留到 VAX/VMS 案例一章细讲.

**要注意的连锁反应** (拓展, 帮助理解):

- 页表页也需要 PTE 来描述, 也要有 `present` 位;
- 一次地址翻译可能先触发「页表页不在内存」的缺页, 把这个页表页换入, 再继续翻译;
- 实现上要么把关键页表结构**钉住 (pin)** 在内存, 要么用软件遍历并在缺页时小心处理递归, 否则会陷入「处理缺页时又缺页」的困境.

**结论**: 页表不是必须常驻; 但它一旦可分页, 地址翻译的失败路径就更复杂. 本章只需记住这个方向, 细节在 VAX/VMS 案例.

---

## 9. Figure 20.6: 多级页表翻译控制流 (PDF p.12)

这是本章唯一的完整控制流. 下面**全文录入**并逐行加注; 它假设**硬件管理 TLB (hardware-managed TLB)**, 每次访存都走这段逻辑.

```c
// Figure 20.6: Multi-level Page Table Control Flow
// 按教材原图重排: 补上花括号与分号以便阅读; 分支顺序不变, 行号为本文编号.
 1  VPN = (VirtualAddress & VPN_MASK) >> SHIFT;              // 从 VA 抽出 VPN
 2  (Success, TlbEntry) = TLB_Lookup(VPN);                   // 查 TLB
 3  if (Success == True) {                   // ---------- TLB Hit ----------
 4      if (CanAccess(TlbEntry.ProtectBits) == True) {       // 权限检查
 5          Offset = VirtualAddress & OFFSET_MASK;           // 取页内偏移
 6          PhysAddr = (TlbEntry.PFN << SHIFT) | Offset;     // 拼物理地址
 7          Register = AccessMemory(PhysAddr);               // 取数据, 完成
 8      } else {
 9          RaiseException(PROTECTION_FAULT);                 // 权限不符
10      }
11  } else {                                  // ---------- TLB Miss ----------
12      // first, get page directory entry
13      PDIndex = (VPN & PD_MASK) >> PD_SHIFT;               // VPN 高位 = 页目录索引
14      PDEAddr = PDBR + (PDIndex * sizeof(PDE));            // PDE 的物理地址
15      PDE = AccessMemory(PDEAddr);                         // 读 PDE (第 1 次访存)
16      if (PDE.Valid == False) {
17          RaiseException(SEGMENTATION_FAULT);              // 整页页表无效
18      } else {
19          // PDE is valid: now fetch PTE from page table
20          PTIndex = (VPN & PT_MASK) >> PT_SHIFT;           // VPN 低位 = 页表索引
21          PTEAddr = (PDE.PFN << SHIFT) + (PTIndex * sizeof(PTE)); // 页表页基址 + 偏移
22          PTE = AccessMemory(PTEAddr);                     // 读 PTE (第 2 次访存)
23          if (PTE.Valid == False) {
24              RaiseException(SEGMENTATION_FAULT);          // 该虚拟页非法
25          } else if (CanAccess(PTE.ProtectBits) == False) {
26              RaiseException(PROTECTION_FAULT);            // 合法但无权限
27          } else {
28              TLB_Insert(VPN, PTE.PFN, PTE.ProtectBits);   // 填 TLB
29              RetryInstruction();                          // 重试同一条指令
30          }
31      }
32  }
```

> 说明: 原书排版把 `PDIndex`/`PDEAddr` 等拆成多行, 上面按语义合并为一行, 行号仍对应原图顺序; 分支结构与原图完全一致.

### 9.1 分支表

| 条件 | 结果 | 访存次数 (不含数据) |
|---|---|---|
| TLB 命中且权限通过 | 直接拼物理地址取数 | 0 |
| TLB 命中但权限不符 | `PROTECTION_FAULT` | 0 |
| TLB miss, `PDE.Valid=0` | `SEGMENTATION_FAULT` | 1 (读 PDE) |
| TLB miss, `PDE.Valid=1`, `PTE.Valid=0` | `SEGMENTATION_FAULT` | 2 (PDE + PTE) |
| TLB miss, `PTE.Valid=1`, 权限不符 | `PROTECTION_FAULT` | 2 |
| TLB miss, `PTE.Valid=1`, 权限通过 | 填 TLB, **重试同一条指令** | 2 + 数据 1 |

### 9.2 为什么必须 `RetryInstruction()`

TLB miss 发生在**地址翻译阶段**, 此时指令**还没完成** (操作数没取到, 或取指没完成). 所以填好 TLB 后必须**重新执行同一条指令**, 而不是跳到下一条. 这与 syscall, 除零等「指令已经执行/已经发生」的事件不同. 2023 Final Q1 直接考这一点.

### 9.3 访存次数通式

**命题 20.3 (多级页表 TLB miss 的访存次数) (自拟)** — *memory references per TLB miss*
**假设**: 纯硬件页表遍历; 每级页表都常驻内存; 忽略 cache; TLB 未命中; 页表有 $L$ 级.
**结论**: 完成一次数据访问需要
$$
L\text{ 次页表读} + 1\text{ 次数据读} = L+1
$$
次内存访问; 若只看「页表部分」, 是 $L$ 次. 线性页表 (可视为 $L=1$) 是 1 次页表读.
**证明**: 每一级页表都要读一个表项才能得到下一级页表的基址; 最后一级读到 PTE, 得到数据页的 PFN; 然后用 PFN + offset 读数据. 逐级计数得 $L$ 次, 加数据 1 次. $\blacksquare$

---

## 10. 位宽与容量计算通法 (全章总结)

### 10.1 六步算法

给定「虚拟地址位数 $V$, 页大小 $P$, PTE 大小 $E$, 级数 $L$ (或要求自己推)」:

1. **offset 位数**: $p=\log_2 P$.
2. **VPN 位数**: $v=V-p$.
3. **每页 PTE 数**: $n=P/E$; **每级索引位数**: $b=\log_2 n$.
4. **线性页表大小**: $S_{\text{linear}}=2^v\times E$.
5. **级数**: $L=\lceil v/b\rceil$; 从高位到低位切分 $v$, 每段最多 $b$ 位, 最高段可能不足 $b$ 位.
6. **多级表实际占用**: 统计**分配了多少页页表页** (含页目录), 乘以页大小 $P$; 不要误算成「PTE 总字节数」.

### 10.2 快速对照表

| 参数 | 计算式 | 例 (32 位 / 4 KB / 4 B) |
|---|---|---|
| offset | $\log_2 P$ | 12 |
| VPN | $V-\log_2 P$ | 20 |
| 每页 PTE 数 | $P/E$ | 1024 |
| 每级索引位 | $\log_2(P/E)$ | 10 |
| 线性表项数 | $2^{V-p}$ | $2^{20}$ |
| 线性表大小 | $2^{V-p}E$ | 4 MB |
| 级数 | $\lceil (V-p)/b\rceil$ | 2 |
| TLB miss 页表读 | $L$ | 2 |
| PTE 宽度 | PFN 位 + 控制位 | 20 + 若干 |
| TLB 项宽度 | VPN 位 + PFN 位 + 控制位 | 20 + 20 + 若干 |

### 10.3 TLB 项宽度 (Final Q4 常考)

**定义 (TLB 项)**: TLB 是**页表项缓存**, 每个 TLB 项至少存:

- **标签 (tag)**: 通常就是 **VPN** (或 VPN 的一部分), 用于判断是否命中;
- **PFN**: 命中后直接拼物理地址;
- **控制位**: valid, protection, dirty, reference, 有时还有 **ASID (address space identifier)**.

**宽度公式**:

$$
\text{TLB entry bits}
=\text{VPN bits}+\text{PFN bits}+\text{control bits}\ (+\text{ASID bits, 若按题意}).
$$

**例 (自拟)**: 32 位 VA, 4 KB 页, 32 位物理地址, 控制位共 4 位 (valid + 2 位保护 + dirty):

$$
\text{VPN}=20,\quad \text{PFN}=32-12=20,\quad
\text{项宽}=20+20+4=44\text{ 位}.
$$

若再带 8 位 ASID, 则 $44+8=52$ 位. 实际 TLB 可能只存 VPN 的部分位 (因为高位可由其它结构推断), 但考试按题目要求算.

### 10.4 一个「反过来」的题 (自拟)

**题**: 32 位 VA, 页大小 1 KB, PTE 4 B, 问两级是否够? 若不够, 三级如何切?

**解**:

$$
\text{offset}=10,\quad \text{VPN}=22,\quad
\frac{1024}{4}=256=2^8\Rightarrow b=8.
$$

两级最多覆盖 $2b=16$ 位 VPN, 不够; 三级 $L=\lceil22/8\rceil=3$. 从高位切: 最高级 $22-2\times8=6$ 位, 下面两级各 8 位:

```text
31 26 | 25 18 | 17 10 | 9 0
PD0   | PD1   | PT    | Offset
6 位  | 8 位  | 8 位  | 10 位
```

**验算**: $6+8+8+10=32$. 每级页表页 $256\times4=1024$ B, 恰好一页; 顶层页目录 $2^6\times4=256$ B, 也在一页内.

---

## 11. 与 COMP3230 考点的对应 / 易错点

### 11.1 2023 Final Q4 的对应

| 考点 | 本章位置 | 答题要点 |
|---|---|---|
| 由 PTE 位数推页大小 / 级数 | §10.1–10.2 | 先 offset, 再 VPN, 再每级 index, 最后 $\lceil v/b\rceil$ |
| VPN 如何切分 | §5.1, §6.2 | 从**高位**往低位切; 最高级可能不足 $b$ 位 |
| TLB 项宽度 | §10.3 | VPN + PFN + 控制位 (+ASID) |
| 页表大小 | §2.1, §5.7 | $2^{\mathrm{VPN}}\times E$; 多级按**分配页数** $\times P$ |
| 多级翻译 | §5.5, §9 | PDE → PTE → PFN + offset; 每次 TLB miss 多 $L$ 次访存 |
| 混合方案 | §3 | 段号切高位; base 指向段页表; bounds 限制表长 |

### 11.2 易错点

1. **把 offset 位数算错**: offset 只由**页大小**决定, 与 VA 位数, PTE 大小无关. 4 KB → 12 位; 64 B → 6 位; 512 B → 9 位.
2. **把 PTE 大小当成页大小**: 每页 PTE 数是 $P/E$, 不是 $P$. 4 KB 页 / 4 B PTE = 1024 项; 4 KB 页 / 8 B PTE = 512 项.
3. **级数忘了向上取整**: $v=22$, $b=8$ 时是 3 级, 不是 2.75 级; 最高级只切 6 位.
4. **索引顺序反了**: 页目录索引取 VPN 的**高位**, 页表索引取**低位**, offset 最后. 不要把 PD 和 PT 对调.
5. **PDE.valid 当成 PTE.valid**: PDE 有效只表示「它指向的页表页里至少有一个有效 PTE」; 具体 VPN 仍可能无效 (`0x0080` 的例子).
6. **多级表大小按 PTE 总字节算**: 物理上按**页**分配, 所以是「页表页数 $\times$ 页大小」; 在 64 B 页的玩具例里恰好等于 PTE 字节数, 但在 4 KB 页里不是.
7. **忘记 PDE 也要占一页**: 两级表至少 1 页页目录 + $k$ 页页表; 计算节省时不能只数页表页.
8. **TLB 项只算 PFN**: 还要有 VPN 标签和控制位; 题目给 ASID 时再加.
9. **大页一定更好**: 大页省页表, 但内部碎片增大; 多页大小的主要动机常是 TLB 压力.
10. **倒排表按虚拟页数算**: 倒排表项数 = **物理帧数**, 不随进程数或 VA 大小增长.

### 11.3 自测

1. 32 位 VA, 8 KB 页, 4 B PTE: offset, VPN, 线性表大小? (答: 13, 19, $2^{19}\times4=2$ MB)
2. 同上改成两级, 每级索引几位? (答: $8192/4=2048=2^{11}$, 即单级索引最多 11 位; VPN 19 位, 两级足够. 常见切法是 `8 + 11`: 顶层页目录 8 位 (1 KB), 二级页表 11 位 (8 KB, 恰好一页); 若坚持顶层也满页, 可切 `11 + 8`, 但二级页表只用 1 KB. 考试按题目给的「每级页表页大小」约定选切法.)
3. 16 KB VA, 64 B 页, PTE 4 B: 两级索引各几位? (答: offset 6, VPN 8, 每页 16 项 → 4 + 4)
4. `0x3F80` 的 PD/PT index 与 PA? (答: 15 / 14 / `0x0DC0`)
5. 30 位 VA, 512 B 页, 4 B PTE: 几级? 怎么切? (答: 3 级, `7+7+7+9`)
6. 4 GB 内存, 4 KB 页, 倒排表至少多少项? (答: $2^{20}$ 项)
7. 32 位 VA, 4 KB 页, 32 位 PA, 控制位 4 位: TLB 项至少几位? (答: $20+20+4=44$)

---

## 12. 小结

- 线性页表的问题不是「翻译慢」, 而是**占内存**: 32 位进程 4 MB, 100 进程 400 MB.
- **更大页**按比例缩小页表, 但内部碎片使其只能作为辅助手段; 多页大小主要是为了 TLB.
- **分页 + 分段混合**按段建表, 用 base/bounds 限制每段表长, 能消除段间空洞; 但依赖分段的用法假设, 且页表大小不整齐会带来外部碎片.
- **多级页表**把页表本身分页, 用**页目录**跟踪有效页表页; 只为用到的区域分配, 支持稀疏地址空间; 代价是 TLB miss 时多级访存与实现复杂度.
- **两级翻译**: `PD index | PT index | offset`; PDE 给页表页 PFN, PTE 给数据页 PFN; 物理地址 = `(PFN << offset_bits) | offset`.
- **级数**: $L=\lceil (V-p)/\log_2(P/E)\rceil$; 每级索引从 VPN 高位往低位切, 最高级可能不足.
- **倒排页表**按物理页建表, 规模与物理内存成正比, 查找靠哈希, 共享与 TLB miss 更麻烦.
- **页表可以换到磁盘**, 但这会让地址翻译的失败路径更复杂.
- 一切的核心是**时间-空间权衡**: 表越小越省内存, 但 TLB miss 越贵; 表越大 TLB miss 越快, 但越占内存.

---

## 13. 术语对照

| 中文 | English | 含义 |
|---|---|---|
| 线性页表 | linear page table | 按 VPN 直接索引的 PTE 数组 |
| 页表项 | page-table entry (PTE) | 记录 VPN → PFN 与控制位 |
| 虚拟页号 | virtual page number (VPN) | 虚拟地址去掉 offset 后的部分 |
| 物理帧号 | physical frame number (PFN) | 物理页在内存中的编号 |
| 页目录 | page directory | 多级页表中记录页表页位置的结构 |
| 页目录项 | page directory entry (PDE) | 页目录中的一项 |
| 多级页表 | multi-level page table | 把页表分成多级、按需分配 |
| 页表页 | page-table page | 页表本身被分页后的一页 |
| 内部碎片 | internal fragmentation | 分配单元内部的浪费 |
| 外部碎片 | external fragmentation | 分配单元之间不整齐造成的浪费 |
| 混合方案 | hybrid approach | 分页与分段结合 |
| 段号 | segment number (SN) | 虚拟地址中标识逻辑段的位 |
| 基址 / 界限寄存器 | base / bounds register | 段页表起点与项数 (越界阈值) |
| 倒排页表 | inverted page table | 每个物理页一项的页表 |
| 页表基址寄存器 | page table base register (PTBR) | 指向当前进程页表 |
| 页目录基址寄存器 | page directory base register (PDBR) | 指向当前进程页目录 |
| 转换后备缓冲器 | translation lookaside buffer (TLB) | 缓存 VPN → PFN 的硬件 |
| 页遍历 | page walk | TLB miss 后逐级查页表 |
| 地址空间 | address space | 进程可见的虚拟地址范围 |
| 上下文切换 | context switch | 切换进程时更换页表等状态 |
| 保护位 | protection bits | 读/写/执行权限 |
| 有效位 | valid bit | 该映射是否存在 |
| 存在位 | present bit | 该页是否在物理内存 |
| 脏位 | dirty bit | 该页是否被写过 |
| 引用位 | reference bit | 该页是否被访问过 |
| 大页 | large page / superpage | 比常规页更大的页 |
| 时间-空间权衡 | time-space trade-off | 省空间通常要多花时间 |
