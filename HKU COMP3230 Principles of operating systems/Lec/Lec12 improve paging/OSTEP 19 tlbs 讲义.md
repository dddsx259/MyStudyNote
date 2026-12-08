# OSTEP Ch.19 — Paging: Faster Translations (TLBs): 加速翻译

- **来源**: `Lec/Lec12 improve paging/OSTEP 19 tlbs.pdf` (16 页; 原书 `vm-tlbs.pdf`)
- **课程**: COMP3230B Principles of Operating Systems (HKU); 对应 `Lec/Lec12 improve paging/Lec12 improve paging.pdf` p.2–p.9 (TLB 定义 / 控制流 / 相联查找 / TLB 项 / 上下文切换 / 替换)
- **原书**: OSTEP Ch.19, §19.1–§19.8 + Homework (Measurement)
- **在线**: http://pages.cs.wisc.edu/~remzi/OSTEP/vm-tlbs.pdf
- **本章 Figure**: 19.1–19.5 (共 5 张, 全部讲解)
- **本章教材代码**: **Fig 19.1 (TLB 控制流, 硬件管理, 19 行)** 与 **Fig 19.3 (OS 处理 miss, 11 行)** — 原文入库并逐行加注; 另有 Homework 里用来**测量 TLB 大小**的循环 (3 行) 与 `tlb.c` 的设计. 本章**没有**完整的独立 `.c` 程序 (书里都是硬件伪代码), 因此补写 `tlb_sim.c` 把 Fig 19.1 落到可运行代码, 并复现 §19.2 的 70% 命中率.
- **前置**: Ch.18 (分页与页表). **下游**: Ch.20 (多级页表), Ch.22 (页替换)

> 一句话: **TLB (translation lookaside buffer)** 是 MMU 里的**地址翻译缓存 (address-translation cache)**, 缓存 **VPN→PFN** 的翻译. **命中 (hit)** 时翻译几乎免费, 只做一次数据访存; **未命中 (miss)** 时要走页表 (软件管理时还要 **trap 进 OS**), 然后把翻译填进 TLB 并 **重执行同一条指令**. 多进程共存靠 **ASID** 区分, 容量不足靠**替换策略** (LRU / random). **Final 常考**: miss 后是**重做本条指令**, 不是跳过.

---

## 0. 一页速览

| 节 | 页码 | 主题 | 关键点 |
|---|---|---|---|
| 开篇 | p.1 | 动机与 Crux | 每次访存都要读翻译 ⇒ 慢得不可接受; TLB = 翻译缓存 |
| §19.1 | p.2–3 | 基本算法 | Fig 19.1 控制流: hit 走 4–9 行, miss 走 11–19 行, 末尾 **RetryInstruction** |
| §19.2 | p.3–5 | 数组例子 | 10 个 int / 16 B 页 ⇒ miss,hit,hit,miss,hit,hit,hit,miss,hit,hit ⇒ **70%** |
| §19.3 | p.6–8 | 谁处理 miss | 硬件管理 (x86, CR3) vs 软件管理 (MIPS/SPARC, Fig 19.3); 返回地址不同 |
| §19.4 | p.8 | TLB 内容 | 32/64/128 项, **全相联**; 项 = VPN + PFN + valid + prot (+ASID +dirty) |
| §19.5 | p.9–10 | 上下文切换 | 同一 VPN 10 在不同进程映不同帧 ⇒ **flush** 或 **ASID** |
| §19.6 | p.11 | 替换策略 | LRU / random; $n+1$ 页 vs $n$ 项的 LRU 病态 |
| §19.7 | p.11–12 | 真实 TLB | MIPS R4000: 19 位 VPN, 24 位 PFN, 8 位 ASID, G/C/D/V |
| §19.8 | p.12–13 | 小结 | **TLB coverage**; 大页; physically-indexed cache 的瓶颈 |

---

## 1. 开篇: 分页正确但太慢 (p.1)

用分页做虚拟内存会带来**很高的性能开销**:

- 把地址空间切成**小的等长单元 (页)** ⇒ 需要**大量映射信息**;
- 这些映射信息一般存在**物理内存**里;
- 于是**每次**程序产生虚拟地址, 逻辑上都要**多查一次内存**;
- **每条**指令的取指, 显式 load, store 之前都要去内存拿翻译 — **慢到不可接受**.

> **CRUX: HOW TO SPEED UP ADDRESS TRANSLATION (如何加速地址翻译)**
> How can we speed up address translation, and generally avoid the extra memory reference that paging seems to require? What hardware support is required? What OS involvement is needed?

**想让东西变快, OS 通常需要帮助; 而帮助常常来自 OS 的老朋友: 硬件.**

为了加速翻译, 我们加入一个东西 — 出于历史原因 [CP78] 叫 **翻译后备缓冲器 (translation-lookaside buffer, TLB)** [CG68, C95].

> **定义 (TLB, translation-lookaside buffer)**: 芯片 **MMU (memory-management unit)** 的一部分; 本质是**常用虚拟→物理地址翻译的硬件缓存 (hardware cache)**. 所以更好的名字是 **地址翻译缓存 (address-translation cache)**.

**工作方式**: 每次虚拟内存引用, 硬件**先查 TLB** 看想要的翻译在不在里面; 在的话**快速**完成翻译, **不必**去查页表 (页表里有**全部**翻译).

**为什么重要**: 因为 TLB 的性能影响太大, 可以说 **TLB 让虚拟内存真正可行** [C95] — 没有它, 分页的开销会大到无法接受.

---

## 2. §19.1 TLB 基本算法 (p.2–3)

### 2.1 教材代码: Figure 19.1 (原文 19 行 + 逐行注)

Fig 19.1 是硬件如何处理虚拟地址翻译的草图, 假设**线性页表** (页表是数组) 与**硬件管理的 TLB** (硬件负责大部分页表访问).

```c
1  VPN = (VirtualAddress & VPN_MASK) >> SHIFT;
2  (Success, TlbEntry) = TLB_Lookup(VPN);
3  if (Success == True) {              // TLB Hit
4      if (CanAccess(TlbEntry.ProtectBits) == True) {
5          Offset   = VirtualAddress & OFFSET_MASK;
6          PhysAddr = (TlbEntry.PFN << SHIFT) | Offset;
7          Register = AccessMemory(PhysAddr);
8      } else
9          RaiseException(PROTECTION_FAULT);
10 } else {                            // TLB Miss
11     PTEAddr = PTBR + (VPN * sizeof(PTE));
12     PTE = AccessMemory(PTEAddr);
13     if (PTE.Valid == False)
14         RaiseException(SEGMENTATION_FAULT);
15     else if (CanAccess(PTE.ProtectBits) == False)
16         RaiseException(PROTECTION_FAULT);
17     else {
18         TLB_Insert(VPN, PTE.PFN, PTE.ProtectBits);
19         RetryInstruction();
20     }
21 }
```

> **行号说明**: 书中把 `else` / 大括号单独占行, 用 **19 行**编号; 上面为便于阅读把大括号并到同一行, 于是编号到 21. **逻辑与书中完全一致**, 只是排版不同.

**逐段解读**:

| 段 | 行 | 做什么 | 关键点 |
|---|---|---|---|
| 取 VPN | 1 | `(VA & VPN_MASK) >> SHIFT` | 与 Ch.18 完全相同 |
| 查 TLB | 2 | `TLB_Lookup(VPN)` | **硬件并行比较所有项** (§19.4) |
| **命中路径** | 3–9 | 检查保护位 → 拼 PA → **直接访存** | 只有**一次**数据访存, 比 Ch.18 少一次读页表 |
| **未命中路径** | 10–20 | 查页表 → 校验 → **填 TLB** → **重执行** | 代价是**额外一次内存引用** (第 12 行) |
| 失败 | 9, 14, 16 | 保护错 / 段错 | 抛异常给 OS |

**最关键的一行是最后一行**: `RetryInstruction()`.

> **为什么是"重执行"而不是"继续"**: miss 发生时, 这条指令**还没有完成** (它要的数据还没取到). 所以填好 TLB 后必须**从这条指令重新开始**; 这一次翻译命中, 访存顺利. 这就是 **Final 反复考的那一点**: TLB miss 之后重做**同一条**指令.

### 2.2 为什么 TLB 值得存在

TLB 和所有缓存一样, 建立在**常见情形下翻译就在缓存里** (命中) 的前提上:

- **命中**: 几乎没有额外开销 — TLB 就在处理核旁边, 设计得很快;
- **未命中**: 要付分页的**高昂代价** — 访问页表, 多出一次 (甚至多次) 内存引用;
- 若 miss **频繁**, 程序会**明显变慢** — 内存访问相对多数 CPU 指令很贵, 而 TLB miss 会**增加**内存访问.

所以我们希望**尽量少 miss**, 手段就是**利用局部性** (见 §19.2).

**命题 19.1 (TLB 命中/未命中的访存次数)**
**假设**: 线性页表; 一次 TLB 查找本身不访问内存 (在片上); 忽略指令取指, 只看一次数据访存.
**结论**: 命中时内存访问 **1 次** (取数据); 未命中时 **2 次** (1 次读 PTE + 1 次取数据), 并且在软件管理 TLB 时**还要加一次 trap 的上下文开销**.
**证明**: 命中路径只执行 `AccessMemory(PhysAddr)` 一次. 未命中路径先 `AccessMemory(PTEAddr)` 再在重执行时 `AccessMemory(PhysAddr)`, 共两次 — 与 Ch.18 每次访存两次的情形相同. $\blacksquare$

**推论**: 若命中率 $h$, 单次访存平均内存访问次数 $=1+(1-h)$, 即

$$
\text{平均访存次数} = 1 + (1-h).
$$

代入 §19.2 的 $h=70\%$: 平均 $1.3$ 次; 若 $h=99\%$: 平均 $1.01$ 次 — 这就是 TLB 的威力.

---

## 3. §19.2 例: 访问一个数组 (p.3–5)

### 3.1 设定

- 内存里有个 **10 个 4 字节 int** 的数组, 起始虚拟地址 **100**;
- **8 位**虚拟地址空间, 页大小 **16 字节**;
- 于是 VA 拆成 **4 位 VPN** (共 16 个虚页) 与 **4 位 offset** (每页 16 字节).

**Figure 19.2**: 数组铺在 16 个 16 字节页上.

| 元素 | 虚拟地址 | VPN | offset |
|---|---|---|---|
| `a[0]` | 100 | **06** | 04 |
| `a[1]` | 104 | 06 | 08 |
| `a[2]` | 108 | 06 | 12 |
| `a[3]` | 112 | **07** | 00 |
| `a[4]` | 116 | 07 | 04 |
| `a[5]` | 120 | 07 | 08 |
| `a[6]` | 124 | 07 | 12 |
| `a[7]` | 128 | **08** | 00 |
| `a[8]` | 132 | 08 | 04 |
| `a[9]` | 136 | 08 | 08 |

**读图要点**:

- `a[0]` 从 `(VPN=06, offset=04)` 开始 — 页 6 里只装得下**三个** int (`a[0..2]`, 占 offset 4..15);
- 数组延续到**下一页** `VPN=07`, 装 `a[3..6]` (offset 0..15);
- 最后三个 `a[7..9]` 在 `VPN=08`.

**验证**: $a[3]$ 的 VA $=112 = 7\times16+0$ ⇒ VPN 7, offset 0 ✓; $a[7]=128=8\times16$ ⇒ VPN 8 ✓.

### 3.2 循环与访存序列

```c
// 原书 §19.2 的循环 (C 写法)
int i, sum = 0;
for (i = 0; i < 10; i++) {
    sum += a[i];
}
```

**书里的简化**: 假装这个循环**只**产生对数组的访存 (忽略 `i`, `sum` 与指令本身的访存). 于是 10 次访问数组, 每次都看 TLB.

**逐次结果**:

| # | 元素 | VPN | TLB | 原因 |
|---|---|---|---|---|
| 1 | `a[0]` | 06 | **miss** | 第一次访问该页, 翻译不在 TLB |
| 2 | `a[1]` | 06 | hit | 与 `a[0]` 同页, 翻译已在 TLB |
| 3 | `a[2]` | 06 | hit | 同页 |
| 4 | `a[3]` | 07 | **miss** | 换页了 |
| 5 | `a[4]` | 07 | hit | 同页 |
| 6 | `a[5]` | 07 | hit | 同页 |
| 7 | `a[6]` | 07 | hit | 同页 |
| 8 | `a[7]` | 08 | **miss** | 再换页 |
| 9 | `a[8]` | 08 | hit | 同页 |
| 10 | `a[9]` | 08 | hit | 同页 |

**序列**: `miss, hit, hit, miss, hit, hit, hit, miss, hit, hit`.

**命中率 (hit rate)**: 命中次数除以总访问次数:

$$
h = \frac{7}{10} = 70\%.
$$

> **这个数字为什么值得惊讶**: 这是程序**第一次**访问这个数组, 之前 TLB 里没有它的任何翻译; 但因为**空间局部性 (spatial locality)** — 数组元素在空间上**紧密地挤在页里** — 每个页只有**第一次**访问会 miss.

### 3.3 页大小的影响

书里特别点出**页大小**在这里的作用:

- 若页大小是现在的**两倍** (32 字节而非 16), 数组访问会**更少 miss**;
- 因为一个页能装更多元素 ⇒ 跨页次数更少;
- 真实页大小通常是 **4 KB**, 于是这类**稠密, 按数组顺序**的访问 TLB 表现极好: **每页只 miss 一次**.

**算一下 32 字节页的情形**: VA 100 落在页 $3$ (96..127), `a[0..6]` 全在页 3; `a[7..9]` 在页 $4$ (128..159). 于是只有 **2 次 miss**, $h = 8/10 = 80\%$.

### 3.4 时间局部性: 再跑一遍

若这个循环刚结束, 程序**很快又访问**同一个数组, 且 TLB 足够大能存下所需翻译, 我们会看到更好的结果:

```
hit, hit, hit, hit, hit, hit, hit, hit, hit, hit
```

**命中率**: $100\%$. 原因是 **时间局部性 (temporal locality)** — **在时间上很快再次引用**同一批内存.

> **结论**: 像任何缓存一样, TLB 同时依赖**空间局部性**与**时间局部性**, 而这两者是**程序的性质**. 若程序有这种局部性 (很多程序都有), TLB 命中率就会很高.

### 3.5 教材 TIP: 尽量用缓存

> **TIP: USE CACHING WHEN POSSIBLE (能用缓存就用缓存)**
> 缓存是计算机系统里**最基本**的性能技术之一, 一次又一次被用来让"**常见情形快**" [HP06].
> 硬件缓存的思想是**利用指令与数据引用中的局部性**, 局部性分两种:
> - **时间局部性 (temporal locality)**: 最近访问过的指令或数据, **很可能很快再次被访问**. 想循环变量或循环里的指令 — 它们在时间上被反复访问.
> - **空间局部性 (spatial locality)**: 若程序访问了地址 $x$, 它很可能很快访问 $x$ **附近**的内存. 想流式扫过一个数组 — 访问一个元素, 接着访问下一个.
> 当然这些性质取决于程序的**具体行为**, 所以它们**不是铁律**, 只是**经验法则**.
> **为什么不把缓存做大到装下所有数据**: 想要**快**缓存就必须**小** — 光速等物理约束会进来. **任何大缓存按定义就是慢的**, 于是失去意义. 所以我们只能接受"又小又快"的缓存, 剩下的问题是**如何最好地用它**.

---

## 4. §19.3 谁来处理 TLB miss (p.6–8)

必须回答一个问题: **TLB miss 由谁处理?** 两个答案: **硬件** 或 **软件 (OS)**.

### 4.1 硬件管理的 TLB

**历史**: 早年硬件是**复杂指令集 (CISC, complex-instruction set computer)**, 造硬件的人**不太信任** OS 那些人. 于是 TLB miss **完全由硬件处理**.

**硬件需要知道**:

- 页表在内存的**哪里** (通过**页表基址寄存器 PTBR**, Fig 19.1 第 11 行);
- 页表的**确切格式**.

**硬件做的事**: 在 miss 时**走页表 (walk the page table)**, 找到正确的 PTE, 取出翻译, 更新 TLB, **重试指令**.

**例子**: **Intel x86** 就是硬件管理 TLB 的"老"架构, 用**固定的多级页表**, 当前页表由 **CR3 寄存器**指向 [I09].

### 4.2 软件管理的 TLB: Figure 19.3 (原文)

**更现代的架构** (例如 **MIPS R10k** [H93], Sun 的 **SPARC v9** [WG00], 都是 **RISC**) 使用**软件管理的 TLB**: miss 时硬件只**抛异常**, 剩下的交给 OS.

```c
1  VPN = (VirtualAddress & VPN_MASK) >> SHIFT;
2  (Success, TlbEntry) = TLB_Lookup(VPN);
3  if (Success == True) {              // TLB Hit
4      if (CanAccess(TlbEntry.ProtectBits) == True) {
5          Offset   = VirtualAddress & OFFSET_MASK;
6          PhysAddr = (TlbEntry.PFN << SHIFT) | Offset;
7          Register = AccessMemory(PhysAddr);
8      } else
9          RaiseException(PROTECTION_FAULT);
10 } else                             // TLB Miss
11     RaiseException(TLB_MISS);
```

**对比 Fig 19.1**: 命中路径**一字不差**; miss 路径**从 9 行缩成 1 行** — 硬件只抛 `TLB_MISS`, 页表怎么走, TLB 怎么填, 全由 OS 的 **trap handler** 决定.

**OS 的 trap handler 做的事**:

1. 在**页表**里查出翻译 (OS 可以用**任何**数据结构 — 这是软件管理的最大优势);
2. 用**特权指令 (privileged instructions)** 更新 TLB;
3. 从 trap 返回;
4. 硬件**重试指令** ⇒ 这次命中.

### 4.3 两个必须注意的细节

#### 细节 1: 返回地址不同 — 重执行 vs 下一条

> **return-from-trap 的语义在这里和系统调用不同**:
> - **系统调用**: 从 trap 返回后应**从陷入指令的下一条**继续 — 就像函数调用返回后执行 `call` 之后那条;
> - **TLB miss**: 返回后必须**从引发 trap 的那条指令**继续 — 因为这条指令还没完成.
>
> 所以,**取决于 trap 或异常是怎么引起的, 硬件必须保存不同的 PC**, 以便正确恢复.

**这就是 Final 选择题/判断题的常客**: "TLB miss 之后执行下一条指令" — **错**; 是**重执行同一条**.

#### 细节 2: 不能陷入无限 TLB miss 链

OS 在处理 TLB miss 时, **自己也要取指, 读数据**, 这些访存**也可能 TLB miss**. 若 handler 的代码/数据本身没被映射, 就可能**无限递归**.

**常见解法**:

1. 把 TLB miss handler 放在**物理内存**里 — 那里**不经地址翻译** (unmapped), 于是不会 miss;
2. 在 TLB 里**保留若干项**给**永久有效**的翻译 (**wired translations**, 接线翻译), 用其中一些放 handler 代码; 这些项**永远命中**.

### 4.4 软件管理的两个优势

1. **灵活性 (flexibility)**: OS 可以用**任何它想用的数据结构**实现页表, **不必改硬件**;
2. **简单性 (simplicity)**: 硬件在 miss 时几乎不做事 — 只抛异常. 对比 Fig 19.1 的 11–19 行与 Fig 19.3 的第 11 行.

> **ASIDE: RISC VS. CISC**
> 1980 年代计算机体系结构界打了一场大仗. 一边是 **CISC** (Complex Instruction Set Computing), 一边是 **RISC** (Reduced Instruction Set Computing) [PS81]. RISC 阵营由 Berkeley 的 David Patterson 与 Stanford 的 John Hennessy 领头 (他们也是著名教材的作者 [HP06]), 后来 John Cocke 因最早的 RISC 工作获图灵奖 [CM00].
> **CISC** 指令多, 每条相对强大 (例如"字符串拷贝": 两个指针加一个长度, 把字节从源搬到目的). CISC 的想法是: 指令应是**高层原语**, 让汇编更好用, 代码更紧凑.
> **RISC** 正相反. 关键观察是: **指令集其实是编译器的目标**, 编译器真正想要的只是**几个简单原语**来生成高性能代码. 于是 RISC 主张: 把硬件里能砍的都砍掉 (特别是微码), 让剩下的**简单, 统一, 快**.
> 早期 RISC 芯片影响巨大, 明显更快 [BC91]; 很多论文, 几家公司 (MIPS, Sun). 但随时间推移, Intel 等 CISC 厂商把许多 RISC 技术吸收进处理器核心 (例如在前端加流水级, 把复杂指令拆成微指令再按 RISC 方式处理). 这些创新加上晶体管变多, 让 CISC 保持竞争力. 最终**争论平息**, 今天两类处理器都能跑得很快.

> **ASIDE: TLB VALID BIT ≠ PAGE TABLE VALID BIT (别把两个 valid 位搞混)**
> 一个常见错误是把 **TLB 里的 valid 位**与**页表里的 valid 位**混为一谈.
> - **页表 PTE 的 valid 位**: 该页**没有被进程分配**, 正确运行的程序**不该**访问它. 访问这样的页, 通常的响应是 **trap 到 OS**, OS 的反应是**杀掉进程**.
> - **TLB 的 valid 位**: 只表示**这一项里有没有有效翻译**. 系统刚启动时, 每项通常都是 **invalid**, 因为还没缓存任何翻译; 一旦开启虚拟内存, 程序开始访问, TLB 被慢慢填满, 有效项就多起来.
> TLB 的 valid 位在**上下文切换**时特别有用 (见 §19.5): 把所有项设为 invalid, 系统就能保证**即将运行的进程不会误用上一个进程的翻译**.

---

## 5. §19.4 TLB 里有什么 (p.8)

**典型规模**: **32, 64, 或 128 项**; 通常是 **全相联 (fully associative)**.

> **定义 (全相联, fully associative)**: 任一翻译可以放在 TLB 的**任何位置**; 硬件会**并行搜索整个 TLB** 找想要的翻译.

**一个 TLB 项的样子**:

```
+--------+--------+------------+
|  VPN   |  PFN   | other bits |
+--------+--------+------------+
```

**为什么 VPN 与 PFN 都要存**: 因为翻译可能落在**任何**位置 (全相联), 硬件必须**同时**看 VPN (匹配用) 与 PFN (结果用).

**"other bits" 里常见的东西**:

| 字段 | 作用 |
|---|---|
| **valid** | 该项是否有有效翻译 |
| **protection bits** | 该页怎么被访问 (代码页 R+X, 堆页 R+W) |
| **ASID** (address-space identifier) | 属于哪个地址空间 (见 §19.5) |
| **dirty** | 该页是否被写过 |
| (其他) | global, coherence, page mask 等 (见 §19.7) |

**命题 19.2 (TLB 项宽度的算法)**
**假设**: 虚拟地址 $V$ 位, 页大小 $2^{P}$, 物理地址 $M$ 位, 另有 $b$ 位控制信息 (valid/prot/dirty/global 等) 加 $a$ 位 ASID.
**结论**: 项宽

$$
W = (V-P) + (M-P) + a + b\ \text{位}.
$$

**证明**: VPN 位数 $=V-P$; PFN 位数 $=M-P$ (物理帧个数 $=2^{M-P}$); 加上 ASID 与控制位. **例**: $V=32$, 4 KB 页 ($P=12$), $M=36$, ASID 8 位, 控制位 6 位 ⇒ $W=20+24+8+6=58$ 位. 若 TLB 有 64 项, 总存储 $=64\times58=3712$ 位 $\approx 464$ 字节 — 这也解释了**为什么 TLB 只能很小**. $\blacksquare$

> **考点**: 这类题一定先算 **VPN 位数** 与 **PFN 位数**, 别漏 ASID 与控制位.

---

## 6. §19.5 TLB 与上下文切换 (p.9–10)

TLB 带来了**新问题**: 切换进程 (= 切换地址空间) 时怎么办?

**根本原因**: TLB 里的虚拟→物理翻译**只对当前运行的进程有效**, 对别的进程**没有意义**. 所以切换时硬件或 OS (或两者) 必须保证**即将运行的进程不会用到上一个进程的翻译**.

### 6.1 问题示例

- 进程 **P1** 运行时, 它以为 TLB 里缓存的都是**它的**翻译 (来自 P1 的页表);
- 设 **P1 的第 10 个虚页**映射到物理帧 **100**;
- 另有一个进程 **P2**, OS 很快要切过去; 设 **P2 的第 10 个虚页**映射到物理帧 **170**;
- 若两个进程的项**同时在** TLB 里, TLB 内容会是:

| VPN | PFN | valid | prot |
|---|---|---|---|
| 10 | 100 | 1 | rwx |
| — | — | 0 | — |
| 10 | 170 | 1 | rwx |
| — | — | 0 | — |

**问题一目了然**: VPN 10 究竟翻译成 PFN 100 (P1) 还是 170 (P2)? **硬件无法区分**哪个项属于哪个进程.

> **CRUX: HOW TO MANAGE TLB CONTENTS ON A CONTEXT SWITCH (切换时如何管理 TLB 内容)**
> When context-switching between processes, the translations in the TLB for the last process are not meaningful to the about-to-be-run process. What should the hardware or OS do in order to solve this problem?

### 6.2 方案 1: 切换时冲刷 (flush)

**做法**: 上下文切换时**简单地把 TLB 清空**, 让下一个进程从"空 TLB"开始.

- 软件管理的系统: 用一条**显式 (且特权)** 的硬件指令;
- 硬件管理的系统: 在**页表基址寄存器 (PTBR) 被改变**时自动冲刷 — 反正 OS 在上下文切换时**本来就得改 PTBR**;
- 两种情形下, flush 的实质都是**把所有 valid 位设为 0**.

**优点**: 能工作 — 进程**永远不会**在 TLB 里撞到错误的翻译.

**代价**: **每次**进程运行都要重新承受一批 TLB miss (碰它的代码页与数据页). 若 OS **频繁**切换进程, 这个代价可能**很高**.

### 6.3 方案 2: ASID (地址空间标识符)

**做法**: 硬件在 TLB 项里加一个 **地址空间标识符 (address-space identifier, ASID)** 字段.

> 可以把 **ASID** 想成 **PID (process identifier)**, 但通常**位数更少** (例如 ASID 8 位, PID 32 位).

加上 ASID 后, 上例的 TLB 变成:

| VPN | PFN | valid | prot | ASID |
|---|---|---|---|---|
| 10 | 100 | 1 | rwx | **1** |
| — | — | 0 | — | — |
| 10 | 170 | 1 | rwx | **2** |
| — | — | 0 | — | — |

**结论**: 有了 ASID, **只要看 ASID 字段**就能区分本来一模一样的翻译, 于是 TLB 可以**同时容纳不同进程的翻译**而不混乱.

**硬件还需要知道"当前是谁在跑"**: 所以 OS 在上下文切换时, 必须把某个**特权寄存器**设成当前进程的 ASID.

### 6.4 共享页的情形

还有一个"两项非常像"的情形: **两个不同进程的两个不同 VPN 指向同一个物理页**:

| VPN | PFN | valid | prot | ASID |
|---|---|---|---|---|
| 10 | 101 | 1 | r-x | 1 |
| — | — | 0 | — | — |
| 50 | 101 | 1 | r-x | 2 |
| — | — | 0 | — | — |

**含义**: 进程 1 与进程 2 **共享物理页 101**; P1 把这一页映射到自己的**第 10 页**, P2 映射到**第 50 页**.

**为什么这样有用**: **代码页共享** (二进制或共享库) 能**减少**使用的物理页数, 从而**降低内存开销**. 注意这里 `prot` 是 **r-x** (只读可执行) — 正是 Ch.16 §16.4 的保护位思路在页级上的体现.

**命题 19.3 (ASID 让 flush 变得不必要)**
**假设**: 每个 TLB 项带 ASID; 当前进程的 ASID 存在特权寄存器; 硬件匹配时要求 `VPN 相等 且 ASID == 当前 ASID`; 两个进程的翻译互不相同.
**结论**: 切换进程后**不需要** flush TLB, 因为旧进程的项**匹配不上**新 ASID, 只会 miss 而不会误命中; 代价是 ASID 位宽有限.
**证明**: 匹配条件是合取, 旧项 ASID $\ne$ 新 ASID ⇒ 匹配失败 ⇒ 走 miss 路径重查页表, 结果正确. 所以正确性成立. 但 ASID 只有 $a$ 位 ⇒ 最多区分 $2^{a}$ 个地址空间; 若有更多进程轮流运行, OS 必须**回收/reuse** ASID (例如重新 flush), 否则会误命中. 例: 8 位 ASID 只能同时区分 **256** 个地址空间. $\blacksquare$

> **MIPS 那道思考题**: 若同时运行的进程超过 $256=2^8$ 个, OS 该做什么? 答: 复用 ASID 并**对那些被复用的地址空间做 flush** (或整表 flush), 否则旧项会被误认作新进程的翻译.

---

## 7. §19.6 替换策略 (p.11)

和任何缓存一样, TLB 也要考虑**替换 (replacement)**: 装新项时必须**换掉**旧项, **换哪一个**?

> **CRUX: HOW TO DESIGN TLB REPLACEMENT POLICY (如何设计 TLB 替换策略)**
> Which TLB entry should be replaced when we add a new TLB entry? The goal, of course, being to minimize the miss rate (or increase hit rate) and thus improve performance.

我们在讲**页换出到磁盘**时会详细研究这些策略; 这里只点出两种典型做法:

| 策略 | 做法 | 理由 / 问题 |
|---|---|---|
| **LRU** (least-recently-used) | 换掉**最久未被使用**的项 | 利用引用流的**局部性**: 很久没用的项, 大概也该被换掉 |
| **random** | **随机**换掉一项 | 简单, 且能**避开某些病态行为** |

**LRU 的病态例子 (书里明说)**: 程序在 $n+1$ 个页上**循环**访问, 而 TLB 只有 $n$ 项.

- 每次访问的页, 恰好是"上一轮刚被换出去"的那一页;
- 于是 **LRU 每次都 miss** (命中率 0);
- 而 **random 反而好得多** — 它不会**系统性地**把即将用到的项换掉.

**命题 19.4 (循环访问 $n+1$ 页 / $n$ 项 LRU ⇒ 全 miss)**
**假设**: TLB 有 $n$ 项, 初始装页 $0..n-1$; 程序按 $0,1,\dots,n$ 循环访问 $n+1$ 个页; LRU 按"最久未用"替换.
**结论**: 每次访问都 miss, 命中率 $0$; 稳态下每次 miss 都换掉"下一次即将用到"的那一页.
**证明 (归纳)**: 访问页 $n$ 时, 最久未用的是页 0 (它下一次在 $n+1$ 步之后才用到), 于是换出 0 装入 $n$. 下一次访问页 0 ⇒ miss, 此时最久未用的是页 1 ⇒ 换出 1 装入 0. 依次类推, 每次访问都命中不了, 且被换出的总是"下一轮要用的页". 于是 LRU 的"合理"假设 (久未用 ⇒ 不再需要) 在这里**恰好全错**. $\blacksquare$

---

## 8. §19.7 一个真实的 TLB 项: MIPS R4000 (p.11–12)

最后看一眼**真实**的 TLB. 例子来自 **MIPS R4000** [H93], 一个使用**软件管理 TLB** 的现代系统; Fig 19.4 是**简化**后的项.

### 8.1 位数推导

| 参数 | 取值 | 推导 |
|---|---|---|
| 虚拟地址 | 32 位 | 通常应有 20 位 VPN + 12 位 offset |
| 页大小 | 4 KB | offset 12 位 |
| **VPN 位数** | **19 位** | 用户地址只来自**地址空间的一半** (另一半留给内核) ⇒ 少 1 位 |
| **PFN 位数** | **24 位** | ⇒ 最多 $2^{24}$ 个 4 KB 页 $=2^{24}\times2^{12}=2^{36}=64\,\mathrm{GB}$ 物理内存 |
| **ASID** | **8 位** | ⇒ 同时区分 256 个地址空间 |

**验算**: $2^{24}$ 个页 $\times 4\,\mathrm{KB} = 2^{24}\times 2^{12} = 2^{36}\,\mathrm{B} = 64\,\mathrm{GB}$ ✓. 这正说明 **PFN 位数决定最大物理内存**.

### 8.2 其他字段

| 字段 | 含义 |
|---|---|
| **G** (global) | 该页**全局共享**于所有进程; **若 G=1, ASID 被忽略** |
| **ASID** | 8 位, 区分地址空间 |
| **C** (coherence) | **3 位**, 决定硬件如何缓存该页 (超出本书范围) |
| **D** (dirty) | 该页被写过时置位 |
| **V** (valid) | 该项里有没有有效翻译 |
| **page mask** | (图中未画) 支持**多种页大小** |

### 8.3 规模与特权指令

- MIPS TLB 通常有 **32 或 64 项**, 其中**大多数**给用户进程用;
- **少数几项留给 OS**: 一个 **wired 寄存器 (wired register)** 可由 OS 设置, 告诉硬件**有多少槽位保留给 OS**; OS 用这些**保留映射**放它在关键时刻要访问的代码与数据 (例如 TLB miss handler 里) — **那种时候 miss 会很麻烦**;
- 因为是**软件管理**, 必须有**更新 TLB 的指令**. MIPS 提供四条:

| 指令 | 作用 |
|---|---|
| **TLBP** | **probe** TLB, 看某个翻译在不在里面 |
| **TLBR** | **read** 一个 TLB 项的内容进寄存器 |
| **TLBWI** | 替换**指定**的 TLB 项 |
| **TLBWR** | 替换**随机**一项 |

**这些指令必须是特权的**: 想象用户进程若能改 TLB 内容会怎样 — **几乎什么都能干**, 包括**接管机器**, 运行自己的恶意 "OS", 甚至让太阳消失.

---

## 9. §19.8 小结 (p.12–13)

我们已经看到硬件如何帮我们**加速地址翻译**:

- 在片上提供一块**小而专用**的 **TLB** 作为翻译缓存;
- 大多数内存引用**不必**去主存读页表;
- 于是在常见情形下, 程序的性能**几乎和内存没被虚拟化一样** — 这是 OS 的极佳成就, 也是现代系统能用分页的**必要条件**.

但 TLB **并不让所有程序都舒服**:

- 若程序在**短时间内**访问的页数**超过 TLB 能装的页数**, 就会产生大量 miss, 跑得明显更慢;
- 这个现象叫 **超过 TLB 覆盖 (exceeding the TLB coverage)**;
- 对某些程序这是**大问题**. 一个解法 (Ch.20 会讲) 是支持**更大的页**: 把关键数据结构放进被**大页**映射的区域, 就能**提高 TLB 的有效覆盖**;
- **大页**常被 **DBMS (database management system)** 利用 — 它们有些数据结构**又大又随机访问**.

最后一个值得提的 TLB 问题: **TLB 访问很容易成为 CPU 流水线的瓶颈**, 特别是在 **物理索引缓存 (physically-indexed cache)** 下. 这种缓存里, **地址翻译必须先完成**才能访问缓存, 于是慢下来不少.

因为这个问题, 人们研究了各种**用虚拟地址访问缓存**的巧妙办法, 从而在缓存命中时**省掉昂贵的翻译步骤**. 这种 **虚拟索引缓存 (virtually-indexed cache)** 解决了部分性能问题, 但也给硬件设计**引入了新问题**. 详见 Wiggins 的综述 [W03].

**命题 19.5 (TLB 覆盖 = 项数 × 页大小)**
**假设**: TLB 有 $E$ 项, 页大小 $2^{P}$ 字节, 全是有效映射.
**结论**: 一次能"免翻译"覆盖的地址空间范围

$$
C = E\times 2^{P}\ \text{字节}.
$$

若工作集大于 $C$, 就进入"超过 TLB 覆盖"的状态, miss 率会急剧上升.
**证明**: 每项覆盖一个页, $E$ 项最多同时缓存 $E$ 个页的翻译, 总字节数 $E\times2^{P}$. 例: $E=64$, $P=12$ ⇒ $C=64\times4\,\mathrm{KB}=256\,\mathrm{KB}$; 换成 2 MB 大页 ⇒ $C=128\,\mathrm{MB}$ — **大页把覆盖放大了 512 倍**. 这就是 DBMS 偏爱大页的算术原因. $\blacksquare$

---

## 10. 程序 `tlb_sim.c`: Fig 19.1 的可运行版

书里 Fig 19.1/19.3 是硬件伪代码. 下面把它实现成一个**小仿真器**: 4 项全相联 TLB, 跑 §19.2 的 10 次数组访问, 打印每次 hit/miss 与最终命中率; 再用 32 字节页跑一遍, 验证"页变大 ⇒ miss 变少".

```c
// tlb_sim.c -- OSTEP Ch.19 Fig 19.1 的 TLB 控制流 + §19.2 的数组轨迹
#include <stdio.h>
#include <string.h>

#define TLB_ENTRIES 4
#define NUM_ACCESS  10

// 一个 TLB 项: 书里"VPN | PFN | other bits"的最小版本
typedef struct {
    unsigned vpn, pfn;
    int      valid;      // TLB 的 valid 位 (不是页表的 valid 位!)
    int      prot;       // 例: 1=可读, 2=可写
    unsigned stamp;      // LRU 用的时间戳 (越大越新)
} tlb_entry;

static tlb_entry tlb[TLB_ENTRIES];
static unsigned  clock_tick;     // 全局时间戳, 每次访问 +1

// 模拟"页表": 只为两套页大小各准备若干映射 (VPN 6,7,8 给 16 B 页; 3,4 给 32 B 页)
static int page_table_lookup(unsigned vpn, unsigned *pfn) {
    static const unsigned map_vpn[] = { 3, 4, 6, 7, 8 };
    static const unsigned map_pfn[] = { 2, 7, 2, 5, 9 };
    for (unsigned i = 0; i < sizeof(map_vpn) / sizeof(map_vpn[0]); i++)
        if (map_vpn[i] == vpn) { *pfn = map_pfn[i]; return 1; }   // PTE.Valid == True
    return 0;                                                    // PTE.Valid == False
}

// 图 19.1 的翻译主流程, 返回 1 = hit, 0 = miss (miss 时已填好 TLB)
static int translate(unsigned va, unsigned shift, unsigned *pa) {
    clock_tick++;
    unsigned vpn = va >> shift;                     // 第 1 行: 取 VPN
    unsigned off = va & ((1u << shift) - 1);        // 第 5 行: 取 offset

    for (int i = 0; i < TLB_ENTRIES; i++) {         // 第 2 行: TLB_Lookup
        if (tlb[i].valid && tlb[i].vpn == vpn) {    // 命中
            tlb[i].stamp = clock_tick;              // 更新 LRU 时间戳
            *pa = (tlb[i].pfn << shift) | off;      // 第 6 行: 拼物理地址
            return 1;
        }
    }
    // 未命中: 走页表 (相当于第 11-12 行)
    unsigned pfn;
    if (!page_table_lookup(vpn, &pfn)) return -1;   // 第 13 行: SEGMENTATION_FAULT
    // 选一项替换: 优先空项; 没有空项就换 LRU (时间戳最小)
    int victim = -1;
    for (int i = 0; i < TLB_ENTRIES; i++)
        if (!tlb[i].valid) { victim = i; break; }
    if (victim < 0) {
        victim = 0;
        for (int i = 1; i < TLB_ENTRIES; i++)
            if (tlb[i].stamp < tlb[victim].stamp) victim = i;
    }
    tlb[victim].vpn = vpn; tlb[victim].pfn = pfn;   // 第 18 行: TLB_Insert
    tlb[victim].valid = 1; tlb[victim].prot = 1 | 2;
    tlb[victim].stamp = clock_tick;
    *pa = (pfn << shift) | off;                     // 重执行时的翻译 (第 19 行)
    return 0;
}

// 跑 §19.2 的数组: 10 个 4 字节 int, 从 base 开始
static void run(unsigned shift, unsigned base, const char *title) {
    memset(tlb, 0, sizeof(tlb));                    // 清空 TLB (相当于 flush)
    clock_tick = 0;
    int hits = 0;
    printf("=== %s: page = %u B, offset = %u bits ===\n",
           title, 1u << shift, shift);
    for (int i = 0; i < NUM_ACCESS; i++) {
        unsigned va = base + 4u * (unsigned)i;
        unsigned pa = 0;
        int hit = translate(va, shift, &pa);
        hits += (hit == 1);
        printf("a[%d] VA=%4u VPN=%02u off=%02u  PA=%4u  %s\n",
               i, va, va >> shift, va & ((1u << shift) - 1), pa,
               hit == 1 ? "hit" : "MISS");
    }
    printf("hit rate = %d/%d = %.0f%%\n\n", hits, NUM_ACCESS,
           100.0 * hits / NUM_ACCESS);
}

int main(void) {
    run(4, 100, "16-byte pages (book Fig 19.2)");   // VPN 6,7,8
    run(5, 100, "32-byte pages (double page size)"); // VPN 3,4
    return 0;
}
```

**运行输出**:

```
=== 16-byte pages (book Fig 19.2): page = 16 B, offset = 4 bits ===
a[0] VA= 100 VPN=06 off=04  PA=  36  MISS
a[1] VA= 104 VPN=06 off=08  PA=  40  hit
a[2] VA= 108 VPN=06 off=12  PA=  44  hit
a[3] VA= 112 VPN=07 off=00  PA=  80  MISS
a[4] VA= 116 VPN=07 off=04  PA=  84  hit
a[5] VA= 120 VPN=07 off=08  PA=  88  hit
a[6] VA= 124 VPN=07 off=12  PA=  92  hit
a[7] VA= 128 VPN=08 off=00  PA= 144  MISS
a[8] VA= 132 VPN=08 off=04  PA= 148  hit
a[9] VA= 136 VPN=08 off=08  PA= 152  hit
hit rate = 7/10 = 70%

=== 32-byte pages (double page size): page = 32 B, offset = 5 bits ===
a[0] VA= 100 VPN=03 off=04  PA=  68  MISS
a[1] VA= 104 VPN=03 off=08  PA=  72  hit
a[2] VA= 108 VPN=03 off=12  PA=  76  hit
a[3] VA= 112 VPN=03 off=16  PA=  80  hit
a[4] VA= 116 VPN=03 off=20  PA=  84  hit
a[5] VA= 120 VPN=03 off=24  PA=  88  hit
a[6] VA= 124 VPN=03 off=28  PA=  92  hit
a[7] VA= 128 VPN=04 off=00  PA= 224  MISS
a[8] VA= 132 VPN=04 off=04  PA= 228  hit
a[9] VA= 136 VPN=04 off=08  PA= 232  hit
hit rate = 8/10 = 80%
```

**与书对照**:

| 书中 | 程序 | 说明 |
|---|---|---|
| `miss, hit, hit, miss, hit, hit, hit, miss, hit, hit` | 同上 | 每页第一次访问 miss |
| 命中率 70% | `7/10 = 70%` | 与书一致 |
| 页变大 ⇒ miss 更少 | 32 B 页 ⇒ 80% | 2 次 miss |
| 再跑一遍 ⇒ 全 hit | (清 TLB 后不会) | 时间局部性需要**不清 TLB** |

**入口 / 返回值 / 考点对应**:

| 项 | 内容 |
|---|---|
| 入口 | `translate(va, shift, &pa)`: 虚拟地址 + offset 位数 + 输出物理地址 |
| 返回 | `1` hit; `0` miss (且已填 TLB); `-1` 无效页 (对应 `SEGMENTATION_FAULT`) |
| 与 crux 对应 | TLB 如何把"两次访存"在常见路径降成"一次" |
| 与 Final 对应 | **TLB miss 要重执行同一条指令**; 命中率/页大小的关系 |
| 易错 | TLB 的 valid 位 ≠ 页表的 valid 位; 两者在这里都出现了 (`tlb[i].valid` 与 `page_table_lookup` 失败) |

---

## 11. 与 Lec12 slides 的对齐 (p.2–p.9)

| OSTEP Ch.19 | Lec12 slides | 讲义位置 |
|---|---|---|
| TLB = 翻译缓存, 在 MMU 内 | p.4–5 | §1 |
| 局部性 (空间/时间) | p.5 | §3.2–3.4, §3.5 |
| 控制流 hit/miss | p.6 | §2.1 |
| miss 后重执行同一条 | p.6 | §2.1, §4.3 |
| 相联查找 / 位运算 | p.7 | §5 (项宽), §10 (程序) |
| TLB 项含 ASID | p.8 | §5, §6.3 |
| 上下文切换: flush 或 ASID | p.8 | §6.2, §6.3 |
| TLB 替换 | p.9 | §7 |
| (进入 Ch.20) 大页 / 多级 | p.10– | 下一章 |

**与课件的一处补充**: slides p.7 给出"给 offset 位数, 用掩码取 VPN"的位运算例子; 本章 §5 的**项宽公式**与 §8 的 **MIPS 位数推导**是它的定量版, 两者配合就能做 Final Q4 的 TLB 部分.

---

## 12. 易错点与自测

### 12.1 易错点

1. **以为 TLB miss 之后跳过本条指令**. 必须**重执行同一条**; 系统调用才是返回下一条.
2. **把 TLB valid 位和 PTE valid 位搞混**. TLB valid = "这格有没有缓存翻译"; PTE valid = "这个页进程有没有分配".
3. **以为 TLB 命中就不用访存**. 命中只是**省掉读页表**, 数据仍要访存一次.
4. **以为 TLB 项只存 PFN**. 全相联下必须**同时存 VPN**, 否则无从匹配.
5. **上下文切换只换 PTBR 不 flush**. 没有 ASID 时必须 flush, 否则误命中.
6. **以为 ASID 能无限区分进程**. 8 位只能 256 个; 超过要复用 + flush.
7. **以为 TLB 越大越好**. 大而慢就失去意义; 而且 LRU 在 $n+1$ 页循环下照样 0 命中.
8. **算 TLB 项宽漏掉 ASID/控制位**. 公式是 VPN + PFN + ASID + 控制位.
9. **以为大页只增加内部碎片**. 它还能**成倍放大 TLB 覆盖** (DBMS 用它).
10. **以为软件管理 TLB 就一定慢**. 它换来**数据结构自由**与**硬件简单**.

### 12.2 自测

1. TLB 命中一次访存要几次内存访问? miss 呢? (答: 1 次; 2 次)
2. §19.2 的轨迹是? 命中率? (答: `miss,hit,hit,miss,hit,hit,hit,miss,hit,hit`; 70%)
3. 32 字节页时命中率? (答: 80%, 2 次 miss)
4. 为什么 TLB miss 要从同一条指令重执行? (答: 该指令尚未完成, 数据没取到)
5. 软件管理 TLB 时, 硬件在 miss 时做什么? (答: 只抛 `TLB_MISS` 异常, 跳到 OS trap handler)
6. 硬件管理 TLB 时, 页表位置由哪个寄存器给? (答: x86 的 CR3 / 一般的 PTBR)
7. 上下文切换时 flush 的代价是什么? ASID 怎么避免? (答: 冷启动一批 miss; ASID 让旧项匹配不上新进程)
8. TLB 32 项, 4 KB 页, 覆盖多大? 换成 2 MB 页? (答: 128 KB; 64 MB)
9. 32 位 VA, 4 KB 页, 36 位 PA, 8 位 ASID, 6 位控制, TLB 项多宽? (答: 20+24+8+6 = 58 位)
10. MIPS R4000 为什么只有 19 位 VPN? (答: 用户地址只占地址空间一半, 内核占另一半)
11. LRU 在 $n+1$ 页循环, $n$ 项 TLB 下命中率? (答: 0)
12. 为什么 DBMS 喜欢大页? (答: 又大又随机访问, 大页提高 TLB 覆盖)

---

## 13. 术语对照

| 中文 | English | 含义 |
|---|---|---|
| 翻译后备缓冲器 | translation-lookaside buffer (TLB) | MMU 内的地址翻译缓存 |
| 地址翻译缓存 | address-translation cache | TLB 的更准确名字 |
| 内存管理单元 | memory-management unit (MMU) | 做翻译与保护的硬件 |
| 全相联 | fully associative | 翻译可放任意项, 并行搜索 |
| 命中 / 未命中 | hit / miss | 翻译在/不在 TLB |
| 命中率 | hit rate | 命中次数 / 总访问次数 |
| 重执行指令 | retry instruction | miss 处理完后从头再执行该指令 |
| 硬件管理 TLB | hardware-managed TLB | 硬件走页表并填 TLB (x86) |
| 软件管理 TLB | software-managed TLB | 硬件抛异常, OS 填 TLB (MIPS/SPARC) |
| 页表基址寄存器 | page-table base register (PTBR) | 指向当前页表 |
| CR3 | control register 3 | x86 中指向当前页表的寄存器 |
| 地址空间标识符 | address-space identifier (ASID) | 区分 TLB 项属于哪个地址空间 |
| 冲刷 | flush | 把 TLB 所有 valid 位置 0 |
| 接线翻译 | wired translation | 永久有效, 常驻 TLB 的项 |
| 替换策略 | replacement policy | TLB 满时换哪一项 |
| 最近最少使用 | least-recently-used (LRU) | 换掉最久未用的项 |
| 随机替换 | random replacement | 随机换一项 |
| 空间局部性 | spatial locality | 访问 $x$ 后很快访问 $x$ 附近 |
| 时间局部性 | temporal locality | 最近访问过的很快再被访问 |
| TLB 覆盖 | TLB coverage | 项数 $\times$ 页大小, 可免翻译的范围 |
| 大页 | large page / superpage | 更大页大小, 放大覆盖 |
| 物理索引缓存 | physically-indexed cache | 必须先翻译再访问的缓存 |
| 虚拟索引缓存 | virtually-indexed cache | 用虚拟地址直接访问缓存 |
| 全局位 | global bit (G) | 置位则忽略 ASID |
| 特权指令 | privileged instruction | 只能内核态执行的指令 (TLBP/TLBR/TLBWI/TLBWR) |
