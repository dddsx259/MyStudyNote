# Mechanisms: Segmentation & Paging — 分段 (segmentation) 与分页 (paging)

- **来源**: `Lec/Lec11 segmentation paging/Lec11 segmentation paging.pdf` (**34 页**, 逐页覆盖; 含 p.1 标题页与 p.32–34 的三组课堂练习, 以及「为什么分页要左移 PFN」的问答)
- **内容 (p.2 目录)**: 分段 (地址翻译 / 保护与共享 / 外部碎片 / 空闲区管理: best-fit, worst-fit, first-fit, next-fit) → 分页 (虚页与页框 / 用页表做地址翻译)
- **课程**: COMP3230B Principles of Operating Systems
- **学习成果 (p.3)**: ILO 2b - describe the principles and techniques used by OS in effectively virtualizing memory resources; ILO 3 [Performance] - analyze and evaluate the algorithms of the core functions of the OS and explain the major performance issues
- **必读 (p.4)**: OSTEP Ch.16 Segmentation; Ch.17 §17.1 与 §17.3 Free-Space Management; Ch.18 Paging: Introduction
- **位置**: `Lec/Lec11 segmentation paging/Lec11 segmentation paging 讲义.md`; 对齐阅读 `OSTEP 16 segmentation 讲义.md`, `OSTEP 17 free space management 讲义.md`, `OSTEP 18 paging 讲义.md` (同夹)
- **承接 / 引出**: 承接 Lec10 的「一个进程一整块连续放置 + 各进程同大小」; 本讲先放松为**变长段** (分段), 再彻底改为**等大块** (分页); Lec12 接着解决分页的两个后遗症 (两次访存 + 页表过大)

> 两条主线:
> **分段 (segmentation)** 把地址空间按用途切成**变长**的段, 每段一对 base/bounds → 大幅减少内部碎片, 但引入**外部碎片 (external fragmentation)** 与空闲区管理问题;
> **分页 (paging)** 把虚存与物理内存都切成**等大**的页/页框 → 从根上消灭外部碎片, 代价是**页表**与**每次访存多读一次内存**.
> 页码指源 PDF 页脚页码; 专有名词在本文内首次出现时写 `中文 (English)`.

---

## 0. 一页速览

| 主题 | 页码 | 要点 |
|---|---|---|
| 段 (segment) | p.5 | 一段**连续**虚拟地址, 服务**特定用途** (text/data/heap/stack) |
| 硬件支持 | p.6 | MMU 需**多对** base-and-bounds; $\mathrm{PA}=\text{segment\_base}+\text{offset}$; 越界 → **段错误 (segmentation fault)** |
| 定段 | p.7 | VA 高位 = **段号 (segment id)**, 低位 = **段内偏移 (offset)** |
| 16 位实例 | p.8 | `0xA1C6` 高 4 位段号 $=10$, offset $=454$; 最多 16 段, 每段最大 4 KiB |
| 段表项 (segment table entry) | p.9–10 | base, bounds + **G** (生长方向) + **R/W/E** (保护) + **V** (有效) |
| 段共享 | p.9 | 靠保护位把**同一物理段**映到不同进程的**不同段号** |
| 外部碎片 (external fragmentation) | p.11–12 | 变长空洞; 总量够而单块不够 |
| 对策 | p.13 | **合并 (coalescing)** 与**紧凑 (compaction)**; 后者极贵 |
| 空闲链表 (free list) | p.14 | OS 维护空闲块表; Crux: 既快又少碎片 |
| 四种策略 | p.15–18 | best-fit / worst-fit / first-fit / next-fit; 都不能消灭外部碎片 |
| 分页 (paging) | p.19–20 | 虚页 (virtual page) 与页框 (page frame) 等大; 无外部碎片; 简化空闲管理 |
| 页表 (page table) | p.21–24 | VPN 下标查 PFN; $\mathrm{PA}=\text{PFN}\times 2^{d}+\text{offset}$ |
| 页表项 (PTE) | p.25–26 | PFN + V / P / D / R(ref) + 保护位 |
| 代价 | p.27–29 | 32 位下页表 $2^{20}\times4\,\mathrm{B}=4$ MiB; 每次访存**两次**物理访问 |
| 练习 | p.32–34 | 8 项分段判断; 3 项分页判断; 为何左移 PFN |

---

## 1. 分段: 定义与动机 (p.5)

### 1.1 定义

**段 (segment)**: 进程地址空间中一段**特定长度的连续虚拟地址** (a block of contiguous virtual addresses of a particular length within a process's address space), 服务于某个**特定用途** (for a specific purpose/usage).

典型四段: **text / data / heap / stack** (对照 Lec10 §1).

### 1.2 两个动作

1. **把各段放到物理内存的不同部分** (place each segment of a process in different parts of physical memory).
2. **只给正在使用的段分配物理内存** (only allocate physical memory to memory segments that are in use) → 减少**内部碎片 (internal fragmentation)**, 避免浪费.

### 1.3 哪些假设被放松

slides 明确写: *Assumption 2 (in Lecture 8 slide #14) is no longer valid and Assumption 3 is not relevant anymore.* 对照本课程 Lec10 的三条假设:

| 假设 | 内容 | 分段后 |
|---|---|---|
| 1 | 地址空间相对小 | 仍保留 |
| 2 | 地址空间必须**连续**放置 | **不再成立**: 一个进程的各段分散在物理内存各处 |
| 3 | 各进程地址空间**同大小** | **不再相关**: 每段长度任意, 各段还不同 |

**为什么「只给在用的段分配」能省内存?** 因为栈与堆之间通常有一大段**永远不会被访问**的空隙. 在 Lec10 的单一 base/bounds 下, 这段空隙被夹在连续区间内, 必然占住物理内存 (命题 17.2); 分段把它变成「段之间的空隙」, 物理上不分配.

### 1.4 命题 1.1 (分段相对单 base/bounds 的节省上界) — 自拟

- **假设**: 进程地址空间总长 $S$ (从 VA 0 到栈顶), 其中真正在用的段总长 $U=\sum_i \ell_i$, 空隙总长 $G=S-U$.
- **结论**: 分段最多能省下 $G$ 字节物理内存; 单 base/bounds 下这 $G$ 字节**必然**被占用.
- **证明**: 单 base/bounds 的像是长度 $S$ 的连续区间 (Lec10 命题 13.1), 其中 $G$ 字节对应空隙, 进程永不访问, 但物理帧已占 → 浪费 $G$. 分段把每个段单独映射为长度 $\ell_i$ 的区间, 共 $U$ 字节; 段与段之间的物理空隙不属于本进程, 可给别人 → 只占 $U$. 二者相差 $S-U=G$. $\blacksquare$
- **数值例**: $S=16$ KiB, 四个段共 $U=6$ KiB → 省 10 KiB; 若有 6 个这样的进程, 总共省 60 KiB, 这足以多装好几个进程.

---

## 2. 硬件支持: 多对 base-and-bounds (p.6)

### 2.1 需要什么

> To support segmentation, MMU needs to know how to translate **multiple logical segments** within a process's address space: **multiple base-and-bounds register pairs**, each pair for the address translation of **one** logical segment.

即: 段数若为 $k$, 就要 $k$ 对寄存器 (实际实现常是**段表 (segment table)** 放在内存里 + MMU 内少量缓存).

### 2.2 slides 的三个公式

设当前访问的虚拟地址 $v'$ 落在某段内, 该段起始虚拟地址 $\text{start}$, 段表项给出 $\text{segment\_base}$ (该段的**起始物理地址**) 与 $\text{segment\_bounds}$ (该段的**长度上界**):

$$
\text{offset}=v'-\text{start}
$$

$$
\text{physical address}=\text{segment\_base}+\text{offset}
$$

$$
\text{if } \text{offset}>\text{segment\_bounds}\ \text{then generate \textbf{segmentation fault}}
$$

### 2.3 命题 2.1 (不越界时 PA 必落在该段内) — 自拟

- **假设**: 该段在物理内存中占 $[\text{segment\_base},\ \text{segment\_base}+\text{segment\_bounds}]$; 已通过越界检查, 即 $0\le\text{offset}\le\text{segment\_bounds}$.
- **结论**: $\mathrm{PA}=\text{segment\_base}+\text{offset}$ 仍落在该段的物理区间内, 不会写到别段.
- **证明**: 由 $\text{offset}\ge0$ 得 $\mathrm{PA}\ge\text{segment\_base}$; 由 $\text{offset}\le\text{segment\_bounds}$ 得 $\mathrm{PA}\le\text{segment\_base}+\text{segment\_bounds}$. 两式合起来正是该区间. $\blacksquare$
- **注**: 这条「平凡」命题是**保护 (protection)** 的全部依据. 它要求检查必须由**硬件**在每次访存时做 (软件太慢, 见 Lec10 命题 8.1). 另外注意 slides 用 `>` 而非 `>=`: 若 bounds 按「末地址」解释则 `offset = bounds` 合法; 若按「长度」解释则应为 `>=`. 本课程做题时以题目给的区间约定为准, 并写下约定 (见 Lec10 §14.4).

### 2.4 命题 2.2 (三公式的一致性) — 自拟

- **假设**: 段的虚拟区间是 $[\text{start},\ \text{start}+\text{segment\_bounds}]$, 物理区间是 $[\text{segment\_base},\ \text{segment\_base}+\text{segment\_bounds}]$, 定义 $f(v')=\text{segment\_base}+(v'-\text{start})$.
- **结论**: $f$ 把段的虚拟区间**保序双射**到物理区间; 且 $f$ 等价于「先减 start 再加 base」的仿射映射.
- **证明**: $f$ 是复合: 先平移 $-\text{start}$ (把段起点移到 0), 再平移 $+\text{segment\_base}$. 两个平移都是双射且保序, 复合仍是; 端点代入: $f(\text{start})=\text{segment\_base}$, $f(\text{start}+\text{segment\_bounds})=\text{segment\_base}+\text{segment\_bounds}$, 由保序性中间值都在区间内. $\blacksquare$
- **用处**: 这说明「offset 由 VA 减 start 得到」与「PA 由 base 加 offset 得到」不是两条独立规则, 而是同一个仿射映射的两次平移; 也解释了为什么 $v'$ 必须**属于该段** — 若 $v'<\text{start}$, offset 为负, 加法会落到段外.

---

## 3. 操作性问题: 一条 VA 属于哪个段 (p.7)

### 3.1 问题与观察

- **问题**: 给定虚拟地址 $v'$, 它属于哪个段? 只有知道段号, 才知道该查哪一对 base-and-bounds.
- **观察**: 每个 $v'$ **只属于一个段** (段是地址空间的一个划分). 能否用 VA 自身的信息判断?
- **做法**: 把 $v'$ 切成两部分:
  - **高若干位 = 段号 (segment id)** — 决定是哪个段;
  - **其余低位 = 偏移 (offset)** — 相对该段基址的位置.

### 3.2 命题 3.1 ($k$ 位段号的结构上限) — 自拟

- **假设**: VA 共 $n$ 位, 其中高 $k$ 位作段号, 低 $n-k$ 位作段内偏移.
- **结论**: 一个进程最多 $2^{k}$ 个段; 每段最大 $2^{n-k}$ 字节; 全空间仍恰好 $2^{n}$ 字节.
- **证明**: 段号字段有 $k$ 位, 取值 $0,1,\dots,2^{k}-1$, 共 $2^{k}$ 种 → 最多 $2^{k}$ 个段. 偏移字段有 $n-k$ 位, 覆盖 $0$ 到 $2^{n-k}-1$, 即最大寻址 $2^{n-k}$ 字节 → 段长上限 $2^{n-k}$. 又 $2^{k}\cdot2^{n-k}=2^{n}$, 与 $n$ 位 VA 的总空间一致, 说明这种切法**不浪费也不超出**. $\blacksquare$

### 3.3 命题 3.2 (高位作段号时, offset 恰为低位) — 自拟, 必会

- **假设**: 段号 $s$ 放在高 $k$ 位; 该段起始虚拟地址 $\text{start}=s\cdot2^{n-k}$ (即每段预留 $2^{n-k}$ 的槽位).
- **结论**: 对任意 $v'=s\cdot2^{n-k}+x$ ($0\le x<2^{n-k}$), 有 $\text{offset}=v'-\text{start}=x$, 即**低 $n-k$ 位**.
- **证明**: 直接代入: $v'-\text{start}=(s\cdot2^{n-k}+x)-s\cdot2^{n-k}=x$. 而 $x$ 正是 $v'$ 除以 $2^{n-k}$ 的余数, 在二进制下就是低 $n-k$ 位. $\blacksquare$
- **推论 (反向)**: 段号 $s=\lfloor v'/2^{n-k}\rfloor=v'\gg(n-k)$ — 右移即得段号, 掩码即得 offset. 这两个式子在做题时比「读二进制图」更稳, 尤其是在十六进制下.
- **注**: 该结论依赖「每段在 VA 中占固定槽位」这一约定; 若段长可变且段起点不按 $2^{n-k}$ 对齐, 就必须显式存 start, offset 不能用简单掩码得到.

---

## 4. 地址翻译实例: 16 位 VA `0xA1C6` (p.8)

**题面**: 16 位虚拟地址 `0xA1C6`, 系统用**高 4 位**选段.

### 4.1 第一步: 写成二进制并切分

```text
bit    15 14 13 12 | 11 10  9  8  7  6  5  4  3  2  1  0
       1  0  1  0  |  0  0  0  1  1  1  0  0  0  1  1  0
       └─ 段号 s ─┘   └──────────── offset ─────────────┘
```

- 十六进制 `0xA1C6` 的每一位对应 4 个二进制位: `A=1010`, `1=0001`, `C=1100`, `6=0110`;
- 高 4 位恰是第一个十六进制位 `A` → 段号 $s=1010_2=10_{10}$;
- 低 12 位是剩下三位 `1C6` → offset $=\texttt{0x1C6}=1\cdot256+12\cdot16+6=454$.

### 4.2 第二步: 结构上限核对

- 段数最多 $2^{4}=16$ 个;
- 每段最大 $2^{12}=4096$ 字节 (与命题 3.1 一致);
- 总空间 $2^{4}\times2^{12}=2^{16}$ 字节 $=64$ KiB, 与 16 位 VA 相符.

### 4.3 第三步: 查段表并算 PA

设该进程段表第 10 项给出 `base = 0x3C00` ($15360$), `bounds = 0x0800` ($2048$). 于是:

1. 用段号 $10$ 作**下标**查**段表 (segment table)** (图中 "decimal number" 轴上的 10);
2. 取出该项的 base 与 bounds;
3. 检查 $454\le2048$ ✓;
4. $\mathrm{PA}=\texttt{0x3C00}+\texttt{0x1C6}=\texttt{0x3DC6}=15\,814$.

```text
VA 0xA1C6 --> [s=10][offset=454]
                 |         |
                 v         |
           段表第 10 项   |
        base=0x3C00        |
        bounds=0x0800      |
                 |         |
                 +--> 加法 <+
                        |
                        v
                 PA = 0x3DC6
```

### 4.4 位运算核对

```text
VA        = 1010 0001 1100 0110
offset    = VA & 0x0FFF = 0001 1100 0110 = 0x1C6 = 454
s         = VA >> 12    = 0000 0000 0000 1010 = 10
base      = 0x3C00      = 0011 1100 0000 0000
base+off  = 0011 1101 1100 0110 = 0x3DC6 ✓
```

- **注**: 这里 base 的低 12 位未必为 0, 所以不保证「相加 = 拼接」. 本例 `0x3C00` 的低 12 位全是 0, 才恰好等于把 `0x1C6` 填进低位; 一般情形必须做完整加法 (可能进位). 这一点与分页的 PFN 左移形成对照, 见 §12.5 与 p.34 的练习.

### 4.5 段表放在哪

> Each process has a segment table (may or may not be stored in MMU) that contains the address translation information of all segments in the process.

- 段表是**每进程一张**; 可以放在 MMU 内 (快但只能有少量项), 也可以放在内存里 (慢但能放很多段);
- 若放内存, CPU 还要有「**段表基址**」寄存器; 段表项地址 $=$ 段表基址 $+$ 段号 $\times$ 项宽 (p.32 练习 H).

---

## 5. 段表项的字段 (p.9–10)

### 5.1 布局

```text
base | bounds | G | R | W | E | V
```

| 字段 | 含义 |
|---|---|
| **base** | 该段的**起始物理地址** |
| **bounds** | 该段的**长度上界** |
| **G** (grow bit) | **生长方向 (grow direction)**: 段往哪个方向长; 例: **heap 向上, stack 向下** |
| **R / W / E** | **保护位 (protection bits)**: 能否**读 (Read) / 写 (Write) / 执行 (Execute)** 该段内的代码 |
| **V** (valid bit) | **有效位**: 段**未被使用**时应为 false; 访问这样的内存会产生**异常 (exception)** |

### 5.2 保护

> If process tries to write to a read-only segment, CPU would raise an exception to alert OS to deal with the offense.

- 例: `text` 段通常 `R=1, W=0, E=1` (可读可执行不可写) → 代码段自修改会被拒;
- `stack` 段通常 `R=1, W=1, E=0` (可读写不可执行) → 防止栈上注入的代码被执行, 即 **NX / W^X** 的雏形.

### 5.3 命题 5.1 (保护位检查的充分性) — 自拟

- **假设**: 硬件在每次访存时, 先按 $(R,W,E)$ 与访问类型比对, 不匹配则不产生物理访问而发异常; 用户态不能改段表.
- **结论**: 进程**不能**写只读段, 也**不能**在不可执行段上取指.
- **证明**: 设访问类型为 $t$ (读/写/取指), 目标段权限为 $p$. 若 $t$ 不被 $p$ 允许, 硬件拒绝这次访存, 转而 trap, 于是没有字节被改/被取; 若允许, 访问的是本段自己的字节, 不违反保护. 由于段表只能由内核改, 用户态无法把 $W$ 从 0 改成 1. 故结论成立. $\blacksquare$
- **注**: 保护位与 bounds 解决的是两件不同的事 — bounds 管「**范围**」, 保护位管「**操作类型**」; 二者都必须有.

### 5.4 段共享

> By appropriate setting of protection bits, OS maps the **same physical segment** into **different logical segments** of different process address spaces.

- 例: `fork()` 之后父子共享代码段 (文本段只读, 可安全共享);
- **两个进程的段号无需相同** — 进程 A 的段 2 与进程 B 的段 5 可以指向同一个物理段. 这一点直接决定 p.32 练习 F 的答案.

### 5.5 命题 5.2 (共享不要求段号一致) — 自拟

- **假设**: 进程 A 的段表第 $i$ 项与进程 B 的段表第 $j$ 项的 base 指向同一物理段, 权限均为 $R=1,W=0,E=1$.
- **结论**: 两个进程都能执行该段代码, 且都不能改写它; 段号 $i\ne j$ 不影响正确性.
- **证明**: 各进程用自己的段表翻译, 只要 base 相同, 同一段内 offset 就映射到同一物理字节; 段号只是**该进程内部的下标**, 没有全局含义. 又 $W=0$ 使双方都写不进去, 共享只读代码不会互相干扰. 故 $i\ne j$ 完全可行. $\blacksquare$

### 5.6 G 与 V 的细节 (p.10)

- **G (grow bit)**: 该段往哪个方向增长; **堆向上, 栈向下**是标准例子. 没有 G 位, OS 在「段要长大」时就不知道该抬高 base 还是压低 base, 也不知道新的 bounds 该覆盖哪一侧.
- **V (valid bit)**: 段未被使用时置 false; 访问这种内存 → **异常**. 它让 OS 能区分「段存在但访问越界」与「段根本不存在」两种错误, 前者可能是 bug, 后者可能是进程尚未初始化该区.
- **命题 (G 位决定增长时的 base/bounds 更新方向)** — 自拟: 若段向上长, 增大时必须**保持 base 不变**, 把末尾往后延伸 (可能换更大的物理块); 若向下长, 必须**保持段末不变**, 把 base 前移. 证明: 段内已有数据的相对偏移必须不变, 故只能向生长方向扩展; 若反方向移动, 已有内容的位置会改变, 需要整体搬迁. $\blacksquare$

---

## 6. 外部碎片 (external fragmentation) (p.11–12)

### 6.1 来源 (slides 的因果链)

- 问题起于**给不同大小的段分配内存** (allocating memory to segments of different sizes);
- OS 要去找物理内存里**合适的空间 (块)** 分给新段, 或让已有段**长大**;
- 进程有多个段; 进程终止时, 它所有段占的物理内存被释放;
- 运行期间: 大量进程**到达 → 用满物理内存 → 终止 → 释放**, 反复发生;
- 于是**空闲槽 (free slots) 出现在物理内存各处, 且随时间变化**;
- 结论: 物理内存很快**充满小空洞 (little holes of free space)**, 每个都**装不下**一个段; **但这些空洞的总和可能足够**容纳若干段.

```text
物理内存 (时间 t)
+------+-----+--------+----+------+-----+-------+
| OS   | A   | 空洞 3K| B  | 空洞 2K| C  | 空洞 4K|  D
+------+-----+--------+----+------+-----+-------+
空闲总量 9K, 但单个最大 4K: 请求 6K 的段仍然放不下
```

### 6.2 定义

**外部碎片 (external fragmentation)**: 空闲空间**总量**够, 但被切成许多**不连续**的小块, 因而无法满足请求. 浪费发生在「已分配块**之间**」 (外部), 而不是块内部.

- 与**内部碎片**对照: 内部碎片是「给多了, 用不完」; 外部碎片是「总量够, 拼不起来」.

### 6.3 命题 6.1 (任何变长分配策略都无法消灭外部碎片) — 自拟

- **假设**: 物理内存按**请求大小**切成变长块分配; 请求大小与释放顺序都**不受 OS 控制**; 不允许移动已分配的块 (no relocation).
- **结论**: 不存在一种「只看空闲链表就决定切哪块」的策略能保证永不出现外部碎片.
- **证明** (构造反例): 取总空闲 $S$ 与请求 $r$, 使 $S\ge r$. 构造布局: 若干个大小各为 $r-1$ 的段交替分配与释放, 于是每两个已分配段之间留下 $<r$ 的空洞; 保留至少 $\lceil S/(r-1)\rceil$ 个这样的空洞, 使其总和 $\ge r$. 此时**每一块**空闲都 $<r$. 任何策略只能**选择**切哪一块, 而选块不改变块的**大小分布**, 故无法产生 $\ge r$ 的连续区; 又不允许紧凑, 布局被冻结. 因此碎片必然残留. $\blacksquare$
- **注**: 这就是 p.18 与 p.30 的结论「**no matter how smart the allocation policies, external fragmentation still exists**」. 真正的解法是 §10 的**等大块**.

### 6.4 数值例

物理内存 64 KiB, 内核 8 KiB, 已分配段: A 12 KiB, B 7 KiB, C 9 KiB, 其余为空闲空洞 $3+2+4=9$ KiB. 现在请求 6 KiB:

- 总空闲 $9\ge6$ → 看起来够;
- 但最大空洞 4 KiB $<6$ → **放不下** → 这就是外部碎片;
- 若做 compaction 把 A/B/C 挤到一起, 可得到一块 9 KiB 连续空闲 → 放得下, 但要搬动 $12+7+9=28$ KiB 数据.

---

## 7. 对抗外部碎片的两种手段 (p.13)

### 7.1 合并 (coalescing)

- OS 维护一张**空闲内存块表 (list of free memory blocks)**;
- 当进程释放一个段时, OS 查看**相邻块是否也空闲** (地址连续);
- 若是, 把相邻空闲块**合并成一个大块**.

### 7.2 紧凑 (compaction)

- 把所有**已占用**区域搬到内存的一端, 在另一端形成**一整块连续空闲**;
- 代价**很大 (significant overhead)**:
  - 搬迁期间进程必须被**挂起 (suspended)**;
  - 恢复前必须**改它们的段寄存器值** (change their segment register values);
  - 涉及**大量内存拷贝 (extensive memory copy)**.

### 7.3 命题 7.1 (合并只能缓解, 不能消除) — 自拟

- **假设**: 只做 coalescing (允许合并相邻空闲块), 不做 relocation.
- **结论**: 仍可能存在「空闲总和 $\ge r$ 但无单块 $\ge r$」的布局.
- **证明**: 合并的适用前提是两块**地址相邻**. 若两个空闲块之间**夹着一个已分配的块**, 它们无法合并; 于是每个空闲块各自 $<r$ 而总和 $\ge r$. 在不搬迁的前提下该布局无法改变, 碎片仍在. $\blacksquare$
- **推论**: 只有**紧凑 (搬迁)** 或**改用等大块**才能从根上解决. 前者开销大, 后者就是分页.

### 7.4 命题 7.2 (紧凑的代价上界与最坏情形) — 自拟

- **假设**: 已占用字节数为 $U$, 内存带宽 $B_c$ 字节/秒; 紧凑时把所有已占用块向一端挤成连续区间, 期间相关进程全部暂停.
- **结论**: (i) 单趟紧凑中每个字节**至多**搬一次, 故搬运量 $\le U$, 耗时 $\le U/B_c$; (ii) 存在需要搬满 $U$ 字节的布局 (例如空闲区全在低地址端, 而向低端紧凑, 则所有已分配块都要下移), 故最坏耗时 $=U/B_c$; (iii) 若原布局已连续, 搬运量为 0 — 所以只能给**上界**, 给不出统一的正下界.
- **证明**:
  - (i) 单趟搬迁按最终顺序各就各位, 一个字节不会被搬两次; 总共 $U$ 字节, 故搬运量 $\le U$.
  - (ii) 构造: 空闲区在 $[0,h)$, 已分配块连续排在 $[h,h+U)$; 若向低端紧凑, 每个已分配字节的最终地址比原地址小 $h$, 全部要动, 搬运量恰 $U$.
  - (iii) 已连续时终态与初态相同, 所有字节位置不变, 搬运量 0.
  - 暂停的必要性: 搬迁中若某进程继续访存, 它可能读到「已搬走一半」的旧地址或新地址, 得到不一致的数据. $\blacksquare$
- **注**: 结论要写成「最坏 $U/B_c$」而不是「至少 $U/B_c$」; 但实践中碎片严重时接近最坏, 且无论搬多少都必须暂停所有相关进程 — 这两点合起来才说明真实系统为何几乎不做整体紧凑, 而用分页 + 页替换 (Lec13) 回避.

---

## 8. 管理空闲空间: free-list (p.14)

- OS 要给每个段分配物理内存, 因此必须知道**空闲内存在哪**;
- 直观做法: **空闲链表 (free list)** — 含**所有**空闲块的引用;
- OS 只需**搜索这个链表**, 找到合适的空闲块分给新请求;
- **核心问题 (The Crux)**: *What strategy can be used that is both **fast** and **minimizes** external fragmentation?*

### 8.1 不变量 (自拟)

- **陈述**: 空闲链表中各块两两不交, 且它们的并集恰是「未被任何段占用」的物理字节.
- **证明思路**: 若两块相交, 同一字节会被分给两个段 (覆盖); 若某空闲字节不在链表中, 它永远不会被分配 (泄漏); 若链表含已占用字节, 会被重复分配. 故三条性质都必须成立, 分配与释放操作都要保持它. $\blacksquare$

---

## 9. 四种分配策略 (p.15–18)

四个策略共用同一个随机例子:

$$
\text{Freelist}\rightarrow[16\,\mathrm{KB}]\rightarrow[5\,\mathrm{KB}]\rightarrow[30\,\mathrm{KB}]\rightarrow[14\,\mathrm{KB}],
\qquad \text{新请求: 段大小 }13\,\mathrm{KB}.
$$

### 9.1 最佳适配 (best-fit) (p.15)

- 做法: 搜索空闲链表, 把段放进**能装下它的最小可能的块** (the smallest possible memory block in which it will fit).
- 逐步: 候选是 $16,30,14$; 其中 $\ge13$ 的是 $16,30,14$; 最小是 $14$ → 用掉 13, 剩 $14-13=1$:
  $$
  \text{Freelist}\rightarrow[16]\rightarrow[5]\rightarrow[30]\rightarrow[1].
  $$
- 评价: 「just fit」意在**减少浪费**; 但仍留下少量未用空间; **长期**看也会堆出**大量不可用的小空闲区**; **性能开销相当大** (需要对最佳块做**穷尽搜索 (exhaustive search)**).

### 9.2 最差适配 (worst-fit) (p.16)

- 做法: 把段放进**能装下它的最大可用块** (the largest available memory block in which it will fit).
- 逐步: 最大块是 $30$ → 用掉 13, 剩 $17$:
  $$
  \text{Freelist}\rightarrow[16]\rightarrow[5]\rightarrow[17]\rightarrow[14].
  $$
- 评价: 留下的是「大」洞, 使**后续段更可能放得进**; 但**性能开销相当大** (需要**全表搜索**).

### 9.3 首次适配 (first-fit) (p.17)

- 做法: 把段放进空闲链表中**从表头开始第一个**装得下它的块.
- 逐步: 表头 16 装得下 13 → 剩 $3$:
  $$
  \text{Freelist}\rightarrow[3]\rightarrow[5]\rightarrow[30]\rightarrow[14].
  $$
- 评价: **简单, 执行时间开销低** (找到就走); 缺点是可能在**链表前部**堆出许多小洞.

### 9.4 下次适配 (next-fit) (p.18)

- 做法: 类似 first-fit, 但**从上次搜索停止的位置**继续找 (searches the free list at the point where the last search was stopped at).
- 逐步 (设上次停在 16 与 5 之间): 跳过 16, 5 装不下 13, 下一个 30 装得下 → 剩 $17$:
  $$
  \text{Freelist}\rightarrow[16]\rightarrow[5]\rightarrow[17]\rightarrow[14].
  $$
- 边界情形: 若上次恰好停在表头之前, 则仍先命中 16, 退化为 first-fit; 结果取决于「指针停在何处」— 这正是 next-fit 的定义性特征.
- 评价: 把搜索起点**轮转**开, 避免 first-fit 总在前部切碎; 代价是不再「总是优先用靠前的空洞」.

### 9.5 命题 9.1 (四种策略的切块结果) — 自拟

- **假设**: 上述 freelist $[16,5,30,14]$ (KB), 请求 $13$ KB; best-fit 取「最小可装下块」, worst-fit 取「最大可装下块」, first-fit 取「表头起第一个可装下块」, next-fit 的指针停在 16 之后.
- **结论**: 剩余空闲量分别为 best $=1$, worst $=17$, first $=3$, next $=17$ (KB); 每种都等于所选块大小减 $13$.
- **证明**: best 选 $\min\{b\ge13\}=\min\{16,30,14\}=14$; worst 选 $\max\{b\ge13\}=30$; first 从左扫, 第一个 $\ge13$ 的是 16; next 从 16 之后扫, 跳过 $5$ 后第一个 $\ge13$ 的是 30. 每块被切掉 13, 余 $b-13$: $14-13=1$, $30-13=17$, $16-13=3$, $30-13=17$. 被选中的块必须 $\ge13$ 才放得下, 故余量非负. $\blacksquare$

### 9.6 命题 9.2 (搜索代价) — 自拟

- **假设**: 空闲链表长 $n$, 每次分配从头扫描.
- **结论**: worst-fit 与 best-fit 必须扫完整个链表 ($\Theta(n)$); first-fit 最坏 $\Theta(n)$, 平均常远小于 $n$; next-fit 最坏 $O(n)$, 但长期平均更均匀.
- **证明**: worst/best 要比较**所有**满足 $b\ge r$ 的块才能确定最大/最小, 少看一块就可能错过更优解, 故最坏 $\Theta(n)$; 比较本身 $O(1)$, 总代价 $\Theta(n)$. first-fit 一旦命中即停, 最坏 (无合适块或最后一个才合适) 仍需扫完, 故最坏 $\Theta(n)$; 平均取决于放置分布. next-fit 从指针起绕一圈, 最坏仍 $O(n)$. $\blacksquare$

### 9.7 slides 的经验结论 (p.18 底部, 必背)

> Somewhat surprisingly, **best fit results in more wasted memory than first fit and next fit** because it tends to fill up memory with **tiny, useless holes**. **First fit generates larger holes on the average.**

**为什么 best-fit 长期更差 (证明思路)**:

1. best-fit 每次选**恰好够用**的块, 切完剩下的余量**总是最小** (例中 1 KB);
2. 这些余块 $<$ 典型请求大小, **再也装不下任何段**, 等价于永久损失 (还不能被合并, 因为两侧常是已分配段);
3. first-fit 往往切在大块上, 余量较大, 仍可能被后续小请求用掉;
4. 因此 best-fit **制造小洞的速度最快**, 小洞占比上升 → 有效可用内存下降.

这不是严格定理 (依赖请求大小分布), 但符合 slides 的经验判断与 OSTEP 的实测.

### 9.8 一组自拟对照题 (手算)

freelist $[10,4,20,8]$ (KB), 请求 $9$ KB:

| 策略 | 选中块 | 剩余 | 新链表 |
|---|---|---|---|
| best-fit | 10 | 1 | $[1,4,20,8]$ |
| worst-fit | 20 | 11 | $[10,4,11,8]$ |
| first-fit | 10 | 1 | $[1,4,20,8]$ |
| next-fit (指针停在 4 后) | 20 | 11 | $[10,4,11,8]$ |

- **注意**: best-fit 与 first-fit 本例结果相同, 因为表头恰是最小可装下块; 若 freelist 改成 $[20,10,4,8]$, 则 best 选 10 (剩 1), first 选 20 (剩 11) — 差异立刻出现.

---

## 10. 固定大小块: 分页 (p.19–20)

### 10.1 唯一的真解 (p.19)

> The **only real solution** to combat external fragmentation is to **avoid the problem altogether** — by **never allocating physical memory in variable-size blocks**.

**分页 (paging)**:

- 进程的**整个地址空间被切成固定大小的块**, 称为 **(虚拟) 页 ((virtual) page)**;
- **物理内存也被切成与虚页同大小的块**, 称为 **页框 / 帧 (page frame, 简称 frame)**.

### 10.2 优点 (p.20)

> Simply, **because all pages/frames are of the same size**.

1. **完全避免外部碎片** — 每块等大, 不存在「洞太小装不下」;
2. **任意进程的任意虚页可以放进任意空闲页框** (any virtual page of any process can be placed in any free page frame);
3. 这**也简化了空闲空间管理** — 只需维护「哪些帧空闲」, 例如空闲帧链表或**位图 (bitmap)**.

### 10.3 命题 10.1 (等大分配消除外部碎片但保留内部碎片) — 自拟

- **假设**: 物理内存被划成大小均为 $2^{d}$ 字节的帧, 虚页同样大小, 虚页到帧是任意映射.
- **结论**: (i) 不出现外部碎片; (ii) 仍可能出现内部碎片, 最坏每页浪费 $2^{d}-1$ 字节.
- **证明**:
  - (i) 外部碎片要求「空闲总量够但无单块够大」. 所有块 (帧) 等大, 只要还有 1 个空闲帧就一定能装下 1 个虚页; 若没有足够空闲帧, 那是**容量不足**, 不是「碎片」. 故外部碎片不存在.
  - (ii) 对象的最后一页通常用不满; 取对象大小 $\equiv1\pmod{2^{d}}$, 则最后一页浪费 $2^{d}-1$ 字节, 达到上界. $\blacksquare$
- **推论 (平均浪费)**: 若对象大小在 $[0,2^{d})$ 上近似均匀, 最后一页的**期望**浪费约 $2^{d}/2$ (半页). 页越大, 内部碎片越严重 — 这是选择页大小时必须折中的原因.

### 10.4 命题 10.2 (分页下 VA→PA 是「块置换」而非仿射) — 自拟

- **假设**: 虚页大小 $2^{d}$, 虚页 $p$ 被映射到帧 $p'$, 页内偏移 $\text{off}\in[0,2^{d})$.
- **结论**: $\mathrm{PA}=p'\cdot2^{d}+\text{off}$; 映射整体**不是**形如 $v\mapsto v+b$ 的仿射函数 (除非所有 $p$ 都满足 $p'=p+c$).
- **证明**: 由帧的等大与编号得 PA 表达式 (见 §12.5). 若映射是仿射 $v\mapsto v+b$, 则任意两地址之差必须保持: $\mathrm{PA}(v_2)-\mathrm{PA}(v_1)=v_2-v_1$. 取同页内 $v_1=\text{base}_p+0$, $v_2=\text{base}_{p+1}+0$ (相邻两页的页首, 相差 $2^{d}$), 则仿射要求 $\mathrm{PA}$ 之差也是 $2^{d}$; 而分页给出 $(p'_{p+1}-p'_p)\cdot2^{d}$. 当 $p'_{p+1}\ne p'_p+1$ (例如 $p'_p=7$, $p'_{p+1}=2$) 时之差为 $-5\cdot2^{d}\ne2^{d}$, 仿射性被破坏; 同页内的差值仍保持, 但整体映射不再是单个平移. $\blacksquare$
- **意义**: 正因映射不再是仿射, 「栈堆之间的空洞」可以通过「不分配对应虚页」来省掉物理内存 — 这正是分段想要而分页顺手得到的效果 (按页粒度).

---

## 11. 页表与规模计算 (p.21)

### 11.1 定义

**页表 (page table)**, 又称 **页映射表 (page map table)**:

- **每个进程有自己的一张**;
- 它包含该进程**每个虚页**的地址翻译信息 (每虚页一项);
- 项称为 **页表项 (page table entry, PTE)**.

### 11.2 slides 的计算 (必须会做)

- 32 位 x86 处理器, 进程地址空间大小
  $$
  2^{32}\ \mathrm{bytes}=4\,294\,967\,296\ \mathrm{bytes}=4\ \mathrm{GiB};
  $$
- 虚页 (及页框) 默认大小
  $$
  2^{12}\ \mathrm{bytes}=4096\ \mathrm{bytes}=4\ \mathrm{KiB};
  $$
- 一个 32 位地址空间有多少虚页?
  $$
  \frac{2^{32}}{2^{12}}=2^{20}\ \text{个虚页};
  $$
- 于是页表要为 32 位进程存 **$2^{20}=1\,048\,576$** 个翻译项.

### 11.3 命题 11.1 (页表项数与页表大小) — 自拟

- **假设**: 虚拟地址 $n$ 位, 页大小 $2^{d}$ 字节, 每 PTE 占 $e$ 字节; 采用**线性 (单级) 页表**, 每虚页一项.
- **结论**:
  $$
  \text{虚页数}=\text{PTE 数}=2^{\,n-d},\qquad
  \text{线性页表大小}=e\cdot2^{\,n-d}\ \text{字节}.
  $$
- **证明**: 页大小 $2^{d}$ 意味着页内偏移占 $d$ 位 (可寻址 $2^{d}$ 个字节地址), 剩下 $n-d$ 位标识**是哪一个虚页**, 故虚页数 $2^{n-d}$. 线性页表按 VPN 直接下标, 一项对一页, 故 PTE 数相同. 每项 $e$ 字节, 总字节数 $e\cdot2^{n-d}$. $\blacksquare$
- **代入**: $n=32$, $d=12$, $e=4$ → PTE 数 $2^{20}$, 大小 $4\cdot2^{20}=2^{22}=4$ MiB (与 p.27 的选择题一致).

### 11.4 命题 11.2 (PTE 数只由 VA 与页大小决定) — 自拟

- **假设**: 线性页表, 虚拟地址 $n$ 位, 页 $2^{d}$; 物理内存大小可任意.
- **结论**: PTE 数 $=2^{n-d}$, **与物理内存大小无关**; 物理内存只决定 PFN 字段的**位宽**.
- **证明**: 页表的每个下标是一个 VPN 取值, 而 VPN 取值集合由 VA 与页大小唯一确定, 共 $2^{n-d}$ 个; 物理帧有多少个只影响「$p'$ 能取哪些值」, 不影响「表里要有多少行」. $\blacksquare$
- **易错**: 常见错误是「物理内存越大, 页表越大」. 正确的是「**虚拟地址空间**越大 (或页越小), 页表越大」.

---

## 12. 用页表做地址翻译 (p.22–24)

### 12.1 拆 VA (p.22)

给定虚拟地址 $v$, 要查进程页表 — 先要找出它落在哪个虚页:

- **高 (最左) $p$ 位 = 虚拟页号 (virtual page number, VPN)** — 决定是哪个虚页;
- **低位 $d$ 位 = 页内偏移 (offset)** — 相对页/帧起始地址的位置.

于是:

$$
\text{虚页数}=2^{p},\qquad \text{页大小}=2^{d}\ \mathrm{bytes},\qquad p+d=n.
$$

### 12.2 命题 12.1 (拆分的唯一性与位运算形式) — 自拟

- **假设**: $n$ 位虚拟地址, 页大小恰为 $2^{d}$ 字节 (页边界按 $2^{d}$ 对齐).
- **结论**: 取低 $d$ 位为 offset, 高 $p=n-d$ 位为 VPN, 则「同一个虚页的地址」恰好是「VPN 相同」的地址; 且
  $$
  \mathrm{VPN}=v\gg d,\qquad \text{offset}=v\ \&\ (2^{d}-1).
  $$
- **证明**: 把 $v$ 写成 $v=\mathrm{VPN}\cdot2^{d}+\text{offset}$, $0\le\text{offset}<2^{d}$ — 这正是 $v$ 除以 $2^{d}$ 的**商与余数分解**, 且分解唯一. 商相同 $\iff$ $v$ 落在同一个对齐区间 $[k2^{d},(k+1)2^{d})$ 内 $\iff$ 同一个虚页; 余数即页内偏移. 二进制下除以 $2^{d}$ 取商是**右移 $d$ 位**, 取余是**与 $2^{d}-1$ 做按位与**, 故两式成立. $\blacksquare$

### 12.3 16 位实例: 页大小 1024 B (p.23), 逐步算

**题面**: 16 位寻址, 页大小 $1024=2^{10}$ 字节.

**第 1 步 — 定位数**: $d=10$, $n=16$ → $p=16-10=6$.

**第 2 步 — 数页数**: $2^{16-10}=2^{6}=64$ 页. 若物理地址也是 16 位, 则 PFN 占 $16-10=6$ 位, 恰好可编号 64 个帧; 注意 PFN 位宽由**物理地址位数**决定, 不是由虚页数决定 (命题 13.2).

**第 3 步 — 写二进制并切分** `0xA1C6`:

```text
bit    15 14 13 12 11 10 | 9  8  7  6  5  4  3  2  1  0
       1  0  1  0  0  0  | 0  1  1  1  0  0  0  1  1  0
       └── VPN p = 6 位 ─┘ └────── offset d = 10 位 ─────┘
```

**第 4 步 — 读值**:

- $p=101000_2=32+8=40_{10}$;
- $d=01\,1100\,0110_2=\texttt{0x1C6}=454_{10}$.

**第 5 步 — 验算**:

$$
40\times1024+454=40\,960+454=41\,414=\texttt{0xA1C6}. \quad\checkmark
$$

**第 6 步 — 位运算复核**:

```text
VA >> 10 = 0xA1C6 >> 10 = 0b101000 = 40        (VPN)
VA & 0x3FF = 0xA1C6 & 0x03FF = 0x1C6 = 454     (offset)
```

(注意掩码是 $2^{10}-1=\texttt{0x3FF}$, 不是 `0xFFF`; 位数一变, 掩码跟着变.)

### 12.4 查表得 PFN, 拼出物理地址 (p.24), 逐步算

步骤 (slides 的四步):

1. 用 $p$ 作**页表下标** (use $p$ as an index to page table) — 图中 `40` 就是下标;
2. 读出该 PTE 里的 **页框号 (page frame number, PFN)**, 记作 $p'$;
3. 把 $p'$ **左移 $d$ 位** (图中 "shift left 10 bits"), 再加 offset;
4. 得到物理地址.

$$
\boxed{\ \text{physical address}=p'\times2^{d}+d\ }
$$

(本节例子 $d=10$, 故 $p'\times2^{10}+d$; 注意后一个 $d$ 指 offset, 符号与位数 $d$ 重名, 做题时写清楚.)

**完整算例**: 设页表第 40 项给出 $p'=9$.

```text
p'      = 9        = 0000 0000 1001   (6 位有效: 001001)
p' << 10= 9*1024   = 0x2400 = 0010 0100 0000 0000
offset  = 454      = 0x01C6 = 0000 0001 1100 0110
PA      = 0x2400 + 0x01C6 = 0x25C6 = 9670
```

**拼接视角**: $p'=9$ 的 6 位 `001001` 与 10 位 offset `0111000110` 首尾相接:

```text
001001 | 0111 0001 10  --> 0010 0101 1100 0110 = 0x25C6
```

与加法结果一致 — 因为 $p'$ 占高 6 位, offset 占低 10 位, 位段不重叠.

**反向题**: 已知 $\mathrm{PA}=\texttt{0x2DC6}$, 页大小 1024, 求 PFN 与页内偏移:

- offset $=\mathrm{PA}\ \&\ \texttt{0x3FF}=\texttt{0x1C6}=454$;
- PFN $=\mathrm{PA}\gg10=\texttt{0x2DC6}\gg10=11$ ($\because 11\times1024=11\,264\le11\,718<12\,288$);
- 再在页表中**反查**哪一项的 PFN 等于 11, 才能得到 VPN. 注意反向不能直接得 VPN — 页表是 VPN→PFN 的单向表, 反查需要扫描 (这也是倒排页表的动机之一, 见 Lec12 §15).

### 12.5 命题 12.2 (为何 PFN 要左移再相加) — 自拟

- **假设**: 帧大小 $2^{d}$ 字节, 帧号 $p'$ 从 0 开始编号; 页内偏移 $\text{off}\in[0,2^{d})$.
- **结论**: 帧 $p'$ 的**起始物理地址** $=p'\cdot2^{d}$; 偏移 $\text{off}$ 处的物理地址 $=p'\cdot2^{d}+\text{off}$. 即「PFN 与 offset 拼接」等价于「PFN 左移 $d$ 位后加 offset」.
- **证明**: 帧从 0 编号且等大, 第 $p'$ 帧覆盖 $[p'\cdot2^{d},(p'+1)\cdot2^{d})$, 故起始地址为 $p'\cdot2^{d}$ (乘 $2^{d}$ 即左移 $d$ 位). 页内偏移是**相对帧起始**的字节数, 加上即得绝对地址. 又 $0\le\text{off}<2^{d}$, 其二进制宽度不超过 $d$ 位, 与 $p'$ 的位段**不重叠**, 所以「左移再相加」与「两段拼接」给出同一个数. $\blacksquare$
- **与分段的区别 (p.34 会再问)**: 段表存**完整物理地址** (base), 所以直接加 offset; 页表存**帧号 (相对编号)**, 所以必须先乘 $2^{d}$.

### 12.6 命题 12.3 (拼接的合法性条件) — 自拟

- **假设**: 要把 $p'$ 与 off 直接拼接成一个 $m$ 位物理地址.
- **结论**: 合法当且仅当 $p'$ 的位宽 $\le m-d$ 且 $\text{off}<2^{d}$; 否则高位会溢出或与 offset 位段重叠.
- **证明**: 拼接要求两段位宽之和恰为 $m$, 且不重叠. 若 $p'$ 需要超过 $m-d$ 位, 物理地址装不下这么大的帧号 (超出了物理内存); 若 $\text{off}\ge2^{d}$, 它自己就占了第 $d$ 位以上, 与 $p'$ 重叠. 两个条件都满足时, 拼接结果的低 $d$ 位是 off, 高 $m-d$ 位是 $p'$, 无歧义. $\blacksquare$
- **做题用**: 已知物理地址 $m$ 位, 页 $2^{d}$ → PFN 位宽 $=m-d$; 若题目给的 PTE 中 PFN 字段比它宽, 说明该设计支持更大物理内存.

---

## 13. 页表项 PTE 的位 (p.25–26)

### 13.1 布局

```text
| Page Frame Number (PFN) | R | D | P | R | W | E | V |
                            ^   ^   ^   ^^^^^^^^^  ^
                            |   |   |   保护位   有效位
                            |   |   存在位
                            |   脏位
                            引用位
```

| 位 | 名称 | 含义 |
|---|---|---|
| **PFN** | 页框号 | 该虚页所在的物理帧号 |
| **V** | **有效位 (valid bit)** | 该 PTE 是否含**有效的翻译信息**; 该虚页未被使用则 V = false; **访问无效页会产生异常** |
| **P** | **存在位 (present bit)** | 该虚页**在物理内存里还是在磁盘上**; 若 P = false, PFN 里存的值**可能不正确, 或不是有效页框** |
| **D** | **脏位 (dirty bit)** | 该虚页**被装入内存以来是否被修改过**; 在**页替换 (page replacement, 内存 → 磁盘)** 时有用 |
| **R** (ref) | **引用 / 访问 / 使用位 (reference / accessed / use bit)** | 该虚页**最近是否被访问过**; 页替换策略**选牺牲页**时的重要依据 |
| **R/W/E** | **保护位 (protection bits)** | 读 / 写 / 执行权限 |

### 13.2 命题 13.1 (V 与 P 是两个不同的问题) — 自拟

- **假设**: PTE 同时有 V 位与 P 位.
- **结论**: V 回答「这个虚页**存在吗** (是否被分配 / 是否越出进程地址空间)」; P 回答「它**现在在内存里吗**」. 两者不可合并: 存在但不在内存 (被换出到 swap) 的页必须 V = 1 且 P = 0.
- **证明思路**: 若只用 V, 则「未分配」与「已换出」两种情形被迫用同一个位值表示, 而它们的处理完全不同 — 前者应报**非法访问 (非法页)**, 后者应触发**缺页 (page fault)** 并从磁盘调入 (见 Lec13). 因此必须两个位分别编码. 反过来, V=1 而 P=0 时 PFN 字段不可信 (slides p.25 明说), 因为该字段可能已被复用去存**磁盘地址**. $\blacksquare$
- **易错**: **V $\ne$ P**. 考试常把 `valid` 与 `present` 混成一个位问.

### 13.3 命题 13.2 (PFN 字段位宽) — 自拟

- **假设**: 物理地址 $m$ 位, 页大小 $2^{d}$, PTE 中除 PFN 外有 $c$ 个控制位.
- **结论**: PFN 字段需 $m-d$ 位; PTE 总宽至少 $m-d+c$ 位.
- **证明**: 物理地址 $=$ PFN $\times2^{d}+$ offset, 故 PFN 最多 $2^{m-d}$ 个取值 (物理帧数 $\le2^{m-d}$), 需 $m-d$ 位. 加上 $c$ 个控制位, 总宽 $\ge m-d+c$. $\blacksquare$
- **反向用**: 若题目给「PTE 总宽 $w$ 位, $c$ 位控制, 物理地址 $m$ 位」, 则 PFN 位宽 $=w-c$, 于是 offset 位宽 $=m-(w-c)$, 页大小 $=2^{m-(w-c)}$. 完整的位运算例子见 Lec12 附录.

---

## 14. 页表存在哪里? 为什么慢? (p.27–28)

### 14.1 页表很大 (p.27)

- 页表相当大: **项数 = 进程地址空间的虚页数**;
- 并且必须**连续存放 (store contiguously) 在内存里**;
- 32 位 + 4 KiB 页, 设每 PTE 占 **4 字节** — 一张页表要多少内存?

**选择题 (就地解答)**:

| 选项 | 值 | 判定 |
|---|---|---|
| A | 512 KB | 少 $8$ 倍 |
| B | 1 MB | 少 $4$ 倍 |
| C | 2 MB | 少 $2$ 倍 |
| D | **4 MB** | **正确** |

计算:

$$
\frac{2^{32}}{2^{12}}=2^{20}\ \text{个 PTE},\qquad 2^{20}\times4\ \mathrm{B}=2^{22}\ \mathrm{B}=4\ \mathrm{MiB}.
$$

- 每个进程一张 → 系统里进程很多 → 内存压力极大;
- 因此页表**必须放在物理内存里** — 而物理内存访问**相对慢**.

### 14.2 MMU 怎么找到页表 (p.28)

- MMU 需要知道**当前运行进程**的页表在哪;
- CPU 用一个**页表基址寄存器 (page-table base register)** 指向该页表的**起始物理地址**;
- **每次上下文切换 (context switch) 时 OS 必须重装这个寄存器** (reload this register), 换到下一个进程的页表.

**命题 (重装的必要性)** — 自拟: 若切换后不重装, 新进程的 VPN 会去查旧进程的页表, 得到错误的 PFN (读到别人数据) 或误判 valid (把合法页判成非法). 证明: 翻译结果完全由「寄存器内容 + 该表内容」决定, 页表是**每进程**的; 保持旧寄存器值等于让新进程使用旧页表, 于是映射关系错乱, 且破坏隔离. $\blacksquare$

### 14.3 翻译一次 VA 的动作序列, 与「两次访存」 (p.28)

1. MMU 经**页表基址寄存器**访问**在物理内存中的页表**;
2. 按 VPN **读 PTE**, 完成翻译;
3. 再从物理内存**取该 VA 想要的数据**.

于是:

$$
\text{每次内存引用 (memory reference)}\Rightarrow\textbf{两次物理内存访问}.
$$

### 14.4 命题 14.1 (线性页表下一次访存 = 2 次物理访问) — 自拟

- **假设**: 页表**线性且完整**地放在物理内存; MMU 内**没有**页表缓存 (无 TLB); 页表基址寄存器只有一张表的起点; 一次数据访存 = 取 1 个字.
- **结论**: 完成一次逻辑上的数据访存, 物理内存被访问 **2 次**: 1 次读 PTE + 1 次读数据; 若为**写**且 D 位需硬件置位, 还可能多一次写回 PTE.
- **证明**: 要访问物理地址必须先知道 PFN, 而 PFN 只存在于 PTE 中; 取 PTE 只能通过访问物理内存 (页表就在物理内存里) — 第 1 次. 得到 PA 后再取数据 — 第 2 次. 两步的地址在**拿到 PTE 之前**无法合并 (第 2 次的地址依赖第 1 次的结果), 因此不能用一次内存访问完成; 又两步都必须是真实内存事务, 下界为 2, 该上界由上述两步给出, 故恰为 2 (忽略 D 位写回与缓存). $\blacksquare$
- **推论 (性能)**: 若一次内存访问耗时 $t$, 则无缓存时有效访存时间约 $2t$ — 分页把「地址空间变大」的代价直接转成**访存变慢**. 这与 p.33 练习 2 的 B 选项 (「用页表翻译地址能让程序跑得更快」) 正好相反: **分页本身是变慢的机制**, 它换来的是容量, 隔离与无外部碎片.

---

## 15. The Crux (p.29)

> **How to make paging faster and page table smaller?**
> (1) 每次内存访问导致**两次物理内存访问**;
> (2) 页表必须**连续**存放在物理内存.

两条痛点分别对应后面的两件武器 (Lec12):

| 痛点 | 武器 | 机制 | 代价 |
|---|---|---|---|
| 两次访存太慢 | **快表 (translation lookaside buffer, TLB)** | MMU 内缓存 VPN→PFN; 命中则免去读 PTE | 硬件贵, 项数少, 切换要处理 |
| 页表太大且必须连续 | **多级页表 (multi-level page table)** | 切页 + 只为用到的部分分配 | TLB miss 时多几次访存 |
| 同上 | **倒排页表 (inverted page table)** | 按 PFN 索引, 全系统一张 | 查找要哈希 |

---

## 16. 小结 (p.30–31)

### 16.1 分段侧 (p.30)

- 分段**更好地利用物理内存**: 只给**在用**的段分配物理内存;
- 支持分段, MMU 要含**更多 base-and-bounds 寄存器对** (甚至一张**段表**) 来做翻译与保护;
- 在物理内存里分配**变长**段会导致**外部碎片**, 造成内存浪费;
- **无论分配策略多聪明, 外部碎片仍然存在** (命题 6.1).

### 16.2 分页侧 (p.31)

- 把内存划成**固定大小**块 → **避免外部碎片**并**简化空闲空间管理**;
- 翻译一个虚地址, MMU:
  1. 从 VA 里**抽出 VPN**;
  2. **访问物理内存中的进程页表**取得 **PFN**;
  3. 把 **PFN 与 offset 拼接**成物理地址;
  4. 从物理内存**取数据**.

### 16.3 两讲之间的逻辑链 (自拟)

```text
Lec10: 一个 base/bounds  -> 只能一个连续区间 -> 栈堆空洞浪费
Lec11 前: 多对 base/bounds (分段) -> 空洞可省 -> 但变长 -> 外部碎片
Lec11 后: 等大块 (分页) -> 无外部碎片 -> 但页表大 + 两次访存
Lec12: TLB 治慢, 多级/倒排治大
```

---

## 17. 课堂练习 (p.32–34) — 按 slides 顺序就地讲解

### Exercise 1 (p.32): 关于分段, 下列哪些说法为真?

- **题目**: Which of the following statements about segmentation is/are true? (多选)
  - A. A process is divided into four segments (text, data, heap and stack) per process
  - B. A process is divided into one segment per thread
  - C. A process's segment must consist of contiguous physical memory
  - D. All segments of the process are of equal size
  - E. All segments of the process must be placed adjacent to one another in physical memory
  - F. Shared code in a segmentation scheme must have the same segment number for each process
  - G. Segmentation does not have the fragmentation problems
  - H. In a system that uses segmentation scheme, the sum of the segment map table's base address and the segment number determines the location of the segment's map table entry
- **答案: A, C, H 为真; B, D, E, F, G 为假.**

**逐项理由**:

- **A 真** (按本课约定): 典型进程就是 **text / data / heap / stack** 四段 (p.5 的 e.g.). 严格说段数**不限于**四 (可更多, 某段也可为空, 如无 `malloc` 时 heap 长度为 0), 但在本课语境下这句话被视为对.
- **B 假**: 段是**地址空间**的划分, 与**线程 (thread)** 无关. 同一进程的多个线程**共享同一套段**; 段按**用途**切, 不按执行流切.
- **C 真**: 每个段在物理内存里必须是**一段连续**区域 — 这正是需要 base/bounds 与会产生外部碎片的原因. 段内地址由 base+offset 算出, offset 连续 → 物理地址连续.
- **D 假**: 段是**变长**的 (text 可能几 MB, data 可能几 KB). 段长上限是 $2^{n-k}$, 实际长度任意. 「等大小」是**页 (page)** 的特征, 不是段的.
- **E 假**: 分段的目的**就是把各段放到物理内存的不同位置** (p.5: place each segment of a process in different parts of physical memory). 若必须相邻, 就不需要多个 base 了.
- **F 假**: p.9 明说 OS 通过设置保护位, 把**同一物理段映射到不同进程的不同逻辑段** — 故共享代码的段号在进程间**可以不同** (命题 5.2).
- **G 假**: 分段**有**外部碎片 (p.11–13): 变长分配 → 小洞; 还可能有内部碎片 (段尾未用满). slides: no matter how smart the policy, external fragmentation still exists.
- **H 真**: 段表项地址 $=$ **段表基址 $+$ 段号 $\times$ 项宽**; 用段号作下标即可定位该项. (slides 的表述把项宽略去; 若项宽 $>1$ 字节, 严格写法要乘项宽.)

**所用定理**: 命题 3.1 (段号位数决定段数/段长); 命题 5.2 (共享不要求段号一致); §7.3 (外部碎片仍在).

### Exercise 2 (p.33 左上): 关于分页, 下列哪些说法为假?

- **题目**: Which of the following statements about paging is/are false?
  - A. A process's page table typically is kept in physical memory.
  - B. Using page table to translate address can cause the computer system to run programs faster.
  - C. If a process contains $n$ pages in its address space, then the page table contains entries successively for page 0, page 1, page 2, …, page $n-1$.
- **答案: 只有 B 为假.**

**逐项理由**:

- **A 真**: 页表通常保存在**物理内存**中 (p.27: must keep in physical memory), 由**页表基址寄存器**指向起点 (p.28).
- **B 假**: 页表翻译**增加**一次物理内存访问 (命题 14.1), 因而**变慢**, 不会让程序跑得更快. 分页带来的是**更大的地址空间, 隔离, 无外部碎片** — 是「用速度换容量与简洁」. (TLB 命中时才接近「不额外开销」, 那是 Lec12 的机制, 不是页表本身.)
- **C 真**: 线性页表**按 VPN 连续下标**: 虚页 0 的 PTE 在表首项, 虚页 $n-1$ 的在第 $n$ 项. 「successively」正是「按页号顺序, 一项挨一项」— 这也是「VPN $\times$ 项宽 $+$ 基址」能直接定位的原因.

**所用定理**: 命题 11.1 (PTE 数 $=2^{n-d}$); 命题 14.1 (两次访存).

### Exercise 3 (p.33 右侧): 分页方案有碎片问题吗?

- **题目**: Does the paging scheme suffer from fragmentation problem?
  - A. Yes, it has external fragmentation problem
  - B. Yes, it has internal fragmentation problem
  - C. Yes, it has both internal and external fragmentation problems
  - D. No, it does not have the fragmentation problems
- **答案: B (有内部碎片)**.

**理由**: 帧等大 → 不存在「洞太小」的外部碎片 (命题 10.1(i)); 但对象的最后一页通常用不满, 页内剩余被占住却装不下别的东西 → **内部碎片** (命题 10.1(ii)), 最坏每页浪费 $2^{d}-1$ 字节, 平均约半页.

**易错**: 容易选 D 「分页没有碎片问题」— 错. 分页只消灭**外部**碎片; 内部碎片是它**固有**的代价 (页越大越严重, 这也是 page size 要折中的原因).

### Exercise 4 (p.34): 为什么分页要把 PFN 左移?

- **题目**: For paging, unlike segmentation that just adds the offset to the physical base to get the physical address, **why we have to shift the page frame number to the left before adding the offset?**

**slides 给出的对照答案**:

- **分段**: 一个段的 base 是它在物理内存中的**完整物理地址** (full physical address); 因为段可以被放在物理内存的**任意位置** (any location), 所以 base 直接就是「起点」.
- **分页**: 页表**并不保存该页的物理地址**, 它保存的只是**页框号 (PFN)** — 也就是「以帧为单位」的**相对地址** (the relative address of the frame in the physical memory in unit of frame).
- slides 的具体数: 帧大小 $2^{10}$ 字节. 设查表返回 $p'=3$, 表示该虚页在 **3 号页框**. 要得到 3 号帧的**起始物理地址**, 就要算
  $$
  3\times2^{10}.
  $$
  图中 0,1,2,3,4 号帧每格 $2^{10}$ 字节, 3 号帧起点自然在 $3\times2^{10}$ 处.

**完整解答 (把上面的话写成一条链)**:

1. 段表项存 base = **绝对物理地址**, 所以 $\mathrm{PA}=\text{base}+\text{offset}$;
2. 页表项存 PFN = **帧编号**, 帧 $p'$ 的起点是 $p'\times2^{d}$ (命题 12.2);
3. 所以 $\mathrm{PA}=p'\times2^{d}+\text{offset}$; 乘 $2^{d}$ 在二进制下是**左移 $d$ 位**, 于是「PFN 左移再相加」= 「PFN 位段与 offset 位段拼接」;
4. **反例说明必要性**: 若照搬分段公式 $\mathrm{PA}=p'+\text{offset}$, 当 $p'=3$, $\text{offset}=2000$ (帧 $1024$ B) 时会得到 $2003$ — 这只落在 **1 号帧**内 ($1024\le2003<2048$), 与「3 号帧」毫无关系, **完全错误**; 正确值是 $3\times1024+2000=5072$, 位于 4 号帧 ($4096..5119$) 内. 两个结果相差 $5072-2003=3069$ 字节, 恰等于 $p'\cdot2^{d}-p'=3\times1024-3$ — 少乘了 $2^{d}$ 却多减了 $p'$.

**所用定理**: 命题 12.2 (帧号与物理地址的换算).

---

## 18. 综合计算练习 (自拟, 全部手算)

### 18.1 分段: 8 位 VA, 高 3 位段号

**题**: 8 位 VA `0xB4`, 高 3 位作段号, 段表项给出第 5 段 base $=\texttt{0x40}$, bounds $=\texttt{0x1F}$. 求段号, offset, 是否越界, PA.

**解**:

1. `0xB4` $=1011\,0100$;
2. 高 3 位 `101` $=5$; 低 5 位 `1\,0100` $=20$;
3. 段号 $5$, offset $20$;
4. $20\le31$ → 不越界;
5. $\mathrm{PA}=\texttt{0x40}+20=\texttt{0x40}+\texttt{0x14}=\texttt{0x54}=84$.

**核对**: $2^{3}=8$ 段, 每段最大 $2^{5}=32$ 字节, 共 256 字节 $=2^{8}$ ✓.

### 18.2 分页: 32 位, 4 KiB 页, 两次访存

**题**: 32 位 VA `0x0040_1ABC`, 页 4 KiB. 求 VPN 与 offset; 若 PTE 给出 PFN $=\texttt{0x9F}$, 求 PA; 并说明一次 load 需要几次物理访存.

**解**:

1. $d=12$, 掩码 $2^{12}-1=\texttt{0xFFF}$;
2. offset $=\texttt{0x1ABC}\ \&\ \texttt{0xFFF}=\texttt{0xABC}=2748$;
3. VPN $=\texttt{0x0040\_1ABC}\gg12=\texttt{0x00401}=1025$;
4. $\mathrm{PA}=(\texttt{0x9F}\ll12)\ |\ \texttt{0xABC}=\texttt{0x9F000}+\texttt{0xABC}=\texttt{0x9FABC}$;
5. 若 TLB 未命中: 读 PTE 1 次 + 读数据 1 次 = **2 次**物理访存 (命题 14.1); 若 TLB 命中则 1 次 (Lec12).

### 18.3 页表大小: 改页大小

**题**: 32 位 VA, PTE 4 B. 页 4 KiB 时页表多大? 页 16 KiB 时多大? 各有哪些代价?

**解**:

1. 页 4 KiB: PTE 数 $2^{32-12}=2^{20}$; 大小 $2^{20}\times4=4$ MiB;
2. 页 16 KiB: $d=14$, PTE 数 $2^{18}$; 大小 $2^{18}\times4=1$ MiB;
3. 代价: 页变大 → 内部碎片上界从 $4$ KiB$-1$ 升到 $16$ KiB$-1$; 换入一页的时间也变成 4 倍; 此外「一页装多少 PTE」随之改变 ($2^{14}/4=4096$ 项), 影响多级页表的切分 (Lec12).

### 18.4 freelist 四策略

**题**: freelist $[20,10,4,8]$ (KB), 请求 9 KB. 求四种策略的选块与剩余.

**解**:

| 策略 | 扫描过程 | 选中 | 剩余 | 新链表 |
|---|---|---|---|---|
| best-fit | 20,10,4,8 中 $\ge9$ 的最小者 | 10 | 1 | $[20,1,4,8]$ |
| worst-fit | 全部比较, 最大者 | 20 | 11 | $[11,10,4,8]$ |
| first-fit | 表头起第一个 $\ge9$ | 20 | 11 | $[11,10,4,8]$ |
| next-fit (指针在 10 后) | 从 4 起: 4 不行, 8 不行, 绕回 20 | 20 | 11 | $[11,10,4,8]$ |

**观察**: 本例 best-fit 留下的 1 KB 正是「useless hole」; first/worst/next 都留 11 KB, 后续更可能装下 9 KB 的请求. 这就是 p.18 经验结论的手算版.

### 18.5 判断题 (说明理由)

| 陈述 | 判定 | 理由 |
|---|---|---|
| 分段后进程的地址空间仍必须物理连续 | 假 | 段与段可分散 (p.5) |
| 分页后进程的虚拟地址空间必须连续 | 真 | VA 空间仍是 $[0,2^{n})$ 的连续编号, 只是映射到不连续帧 |
| 页表项数随物理内存增大而增大 | 假 | 只由 VA 位数与页大小决定 (命题 11.2) |
| 分页可以完全消除碎片 | 假 | 只消除外部碎片; 内部碎片仍在 (命题 10.1) |
| 段表项与页表项都存物理地址 | 假 | 段表存绝对 base; 页表存相对 PFN |
| TLB 命中时页表内容不影响翻译结果 | 假 | 若 PTE 被修改却未失效 TLB 项, 会用到旧映射 |

---

## 19. 附录: 位数题的入口与 Lec12 的接口

已知页大小 $2^{d}$ 与 VA 位数 $n$:

$$
\text{VPN 位数}=n-d,\qquad \text{页表项数}=2^{\,n-d},\qquad \text{线性页表大小}=e\cdot2^{\,n-d}.
$$

若反过来给「PTE 总宽度 $w$ 位 $+$ 控制位 $c$ 位 $+$ 物理地址 $m$ 位」:

$$
\text{PFN 位宽}=w-c,\qquad \text{offset 位宽}=m-(w-c),\qquad \text{页大小}=2^{\,m-(w-c)}.
$$

**例 (2023 Final Q4 风格)**: PTE 共 32 位, 其中 8 位控制, 物理地址 40 位 → PFN 占 $32-8=24$ 位 → offset $=40-24=16$ 位 → 页大小 $=2^{16}=64$ KiB.

接下来两问在 Lec12 完成:

- **每级索引位数** $=\log_2(\text{页大小}/\text{PTE 字节数})$ (因为一级索引表要「恰好一页」);
- **级数** $=\lceil \text{VPN 位数}/(\text{每级索引位数})\rceil$ 的下界, 实际切分还要让顶层恰好一页.

本讲的结论只到「线性页表太大太慢」; 怎么修, 见 `Lec/Lec12 improve paging/Lec12 improve paging 讲义.md`.

---

## 20. 常见错误

1. **段是变长, 页是等长**: 段无「同大小」性质 (Exercise 1 D 错).
2. **段内必须物理连续, 段与段之间不必相邻**: Exercise 1 C 对, E 错.
3. **共享代码不要求段号相同**: 靠保护位 + 不同逻辑段号映射同一物理段 (命题 5.2).
4. **分段有外部碎片 (也可能有内部碎片); 分页无外部碎片, 但有内部碎片**: Exercise 3 选 B.
5. **分页不会让程序更快**: 页表翻译多一次访存 (Exercise 2 B 是唯一的假).
6. **`offset > bounds` 与 `>=` 的选择**: 取决于 bounds 是「长度」还是「末地址」; 做题先写约定, 再判边界.
7. **VPN 是高位, offset 是低位**: $\mathrm{VA}=\mathrm{VPN}\times\text{页大小}+\text{offset}$; 反过来用右移/掩码求, 掩码是 $2^{d}-1$ 而不是随手写的 `0xFFF`.
8. **PFN 要乘 $2^{d}$, base 不要**: 段表存绝对地址, 页表存帧号 (Exercise 4).
9. **线性页表必须连续**, 所以 $2^{20}$ 项占 4 MiB **连续**内存 — 这是多级页表要解决的 (Lec12).
10. **页表基址寄存器在 context switch 时必须重装**, 否则新进程会用别人的页表.
11. **V (valid) 与 P (present) 不是一回事** (命题 13.1).
12. **页表项数 = 虚页数, 与物理帧数无关** (命题 11.2); 物理内存只影响 PFN 位宽.
13. **「分页地址 = PFN 与 offset 拼接」只在位段不重叠时成立** (命题 12.3); 一般情形写加法.
14. **best-fit 不等于最优**: 长期它制造最多小洞 (p.18 经验结论 + §9.7 的四步理由).

---

## 21. 自检清单

- [ ] 能写出分段的三个公式, 并解释 $v'-\text{start}$ 与 $\text{base}+\text{offset}$ 为什么是同一个仿射映射的两次平移 (命题 2.2).
- [ ] 能对 `0xA1C6` 在「高 4 位段号」与「10 位 offset 分页」两种设定下分别算段号/offset 与 VPN/offset, 并交叉验算回原值.
- [ ] 能说明 $k$ 位段号 ⇒ 段数 $\le2^{k}$, 段长 $\le2^{n-k}$ (命题 3.1), 以及高位切分时 offset 就是低位 (命题 3.2).
- [ ] 能列出段表项的全部字段 (base, bounds, G, R/W/E, V) 并说明每位的用途; 能解释 G 位为何决定扩展方向.
- [ ] 能构造外部碎片的例子 (总量够, 单块不够), 并证明任何变长策略都不能消灭它 (命题 6.1).
- [ ] 能区分 coalescing 与 compaction, 并说出 compaction 的三项开销 (暂停, 拷贝, 改段寄存器).
- [ ] 能手算四种分配策略在给定 freelist 上的结果, 并解释 best-fit 长期更差的原因.
- [ ] 能证明等大块消除外部碎片但保留内部碎片 (命题 10.1), 并给出最坏/平均浪费.
- [ ] 能由 $n$, $d$, $e$ 算 PTE 数与页表大小 (命题 11.1), 并说明它与物理内存无关 (命题 11.2).
- [ ] 能做完整的分页翻译: 切 VA → 查表得 PFN → 左移拼接 → 得 PA; 也能反向从 PA 拆出 PFN 与 offset.
- [ ] 能说明为何 PFN 要左移 (Exercise 4), 并给出照搬分段公式的反例.
- [ ] 能解释 V 与 P 的区别 (命题 13.1), 以及 D 位与 R(ref) 位在页替换中的作用.
- [ ] 能背出 32 位 + 4 KiB + 4 B PTE ⇒ 4 MiB 页表的推导, 并说出「必须连续」与「两次访存」两个痛点 (p.29).
- [ ] 能独立完成 Exercise 1–3 的逐项判断, 且理由能引用本讲的命题编号.
