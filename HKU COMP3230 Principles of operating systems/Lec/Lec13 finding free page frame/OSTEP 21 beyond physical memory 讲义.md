# OSTEP Ch.21 — Beyond Physical Memory: Mechanisms: 超越物理内存的机制

- **来源**: `Lec/Lec13 finding free page frame/OSTEP 21 beyond physical memory.pdf` (11 页; 原书 `vm-beyondphys.pdf`)
- **课程**: COMP3230B Principles of Operating Systems (HKU); 对应 `Lec/Lec13 finding free page frame/Lec13 finding free page frame.pdf` (页框分配) 与 `Lec/Lec12 improve paging/Lec12 improve paging.pdf` 末尾的缺页流程
- **原书**: OSTEP (Operating Systems: Three Easy Pieces) Ch.21, §21.1–§21.7
- **在线**: http://pages.cs.wisc.edu/~remzi/OSTEP/vm-beyondphys.pdf
- **本章 Figure**: 21.1–21.3 (共 3 张; 全部逐步讲解, 不写「见 Figure」)
- **本章教材代码**: **本章无教材 `.c` 示例**. 正文的可执行片段是 **Figure 21.2 的硬件缺页控制流** 与 **Figure 21.3 的 OS 缺页处理控制流**; 二者均**全文入库并逐行加注**. 章末 Homework 提到的 `mem.c` / `vmstat` 是测量工具, 书中未附源码.
- **本章公式**: swap 容量上界, 缺页磁盘 I/O 计数, 水位阈值, 聚簇节省的定位开销, 缺页延迟与 AMAT 的数量级.
- **术语**: 虚拟页号 (virtual page number, VPN); 物理帧号 (physical frame number, PFN); 页表项 (page-table entry, PTE); 转换后备缓冲器 (translation lookaside buffer, TLB); 交换空间 (swap space); 存在位 (present bit); 缺页 (page fault).

> 一句话: 让「所有进程的地址空间总和 > 物理内存」仍然成立 — 在磁盘上留一块 **交换空间 (swap space)**, 在 PTE 里加一位 **存在位 (present bit)**, 访问不在内存的页时触发 **缺页 (page fault)**, 由 **缺页处理程序 (page-fault handler)** 把页从磁盘搬进来; 内存满时先按 **页替换策略 (page-replacement policy)** 换出一页. 整个过程对进程**透明 (transparent)**. 术语首次出现标英文.

---

## 0. 一页速览

| 节 | 主题 | 必须记住的点 |
|---|---|---|
| 开篇 | Crux | 用更大更慢的设备**透明地**提供大地址空间的假象 |
| §21.1 | 交换空间 (swap space) | 按**页大小**为单位读写; 容量决定同时可容纳的页数; 代码页可从二进制重读, 不必占 swap |
| §21.2 | 存在位 (present bit) | `present=1` 在内存; `present=0` 在磁盘; TLB miss 后查 PTE 才知 |
| §21.3 | 缺页 (page fault) | 磁盘地址可**借用 PTE 的 PFN 字段**; 处理期间进程 **blocked**; 完成后**重执行同一条指令** |
| §21.4 | 内存满了怎么办 | **页替换策略 (page-replacement policy)**; 换错页 → 慢 10,000–100,000 倍 |
| §21.5 | 缺页控制流 | Fig 21.2 硬件 4 分支; Fig 21.3 软件 7 步 |
| §21.6 | 何时真正替换 | **高水位 (HW) / 低水位 (LW)** + 后台 **swap daemon**; **聚簇 (clustering)** |
| §21.7 | 总结 | 全过程对进程**透明**; 一次访存最坏要多次磁盘操作 |

---

## 1. 为什么需要「超出物理内存」 (PDF p.1–2)

此前所有章节都隐含两个假设:

1. **每个进程的整个地址空间都装得进物理内存**;
2. **所有运行进程的地址空间同时装得进物理内存**.

本章把这两个假设都放松: 要支持**多个并发的巨大地址空间**.

为此需要在**存储层次 (memory hierarchy)** 中再加一级: 比内存**容量更大**, 因而**更慢**的设备, 用来暂存当前「不太被需要」的那部分地址空间. 现代系统里这一级通常是**硬盘 (hard disk drive, HDD)**, 也可以是**闪存固态盘 (flash-based SSD)**.

> **CRUX: HOW TO GO BEYOND PHYSICAL MEMORY (如何超越物理内存)**
> How can the OS make use of a larger, slower device to transparently provide the illusion of a large virtual address space?
> (OS 如何利用一个更大更慢的设备, **透明地**提供「大虚拟地址空间」的假象?)

### 1.1 为什么要支持单个进程的大地址空间

答案是**方便 (convenience)**: 程序员不必操心内存够不够, 自然地 `malloc` 即可. 反例是早期系统的**覆盖 (memory overlay)** 技术: 程序员必须手工把代码/数据段在内存与磁盘之间搬进搬出 — 调用函数前先安排代码在内存里, 访问数据前先安排数据在内存里, 极其麻烦 [D97].

### 1.2 为什么要支持多个进程

因为**多道程序设计 (multiprogramming)** 要在机器上同时跑多个程序以提高利用率, 而早期机器显然装不下所有进程的所有页. 多道程序设计 + 易用性 ⇒ 必须支持「用比物理内存更多的内存」. 所有现代虚拟内存系统都这么做.

> **ASIDE: STORAGE TECHNOLOGIES (存储技术)** — 慢设备不必是硬盘, 也可以是 Flash SSD (后续 I/O 设备章节再讲). 现在只需假设: 有一个容量大, 相对慢的设备, 可按页读写. 交换空间使 OS 能为**多个**并发进程提供大虚拟内存的假象.

---

## 2. §21.1 交换空间 (Swap Space) (PDF p.2–3)

### 2.1 定义与基本约定

**定义 (交换空间, swap space)**: 磁盘上预留的一块区域, 用于在内存与磁盘之间**来回搬运页**. 页从内存**换出 (swap out)** 到它, 从它**换入 (swap in)** 到内存.

- OS 以**页大小的单位**读写交换空间; 为此必须记住「某一页在磁盘上的地址」.
- 交换空间大小很重要: 它最终决定**一个系统在某一时刻最多能有多少页处于「在用」状态**.
- 本章为简化, 先假设交换空间非常大.

**实现要点 (拓展)**: OS 通常用一张**交换槽位图 / 空闲链表 (swap slot free list)** 管理 swap 块. 换出时分配一个槽位, 把槽号写进 PTE; 换入后, 该槽位可以回收 (若页是匿名页且已被读回内存). 若页是**文件页 (file-backed page)**, 且未被修改, 根本不需要 swap 槽位 — 换出时直接丢弃, 以后从文件系统重读.

### 2.2 Figure 21.1: Physical Memory and Swap Space (物理内存与交换空间)

Figure 21.1 是一个 **4 页物理内存 + 8 块交换空间** 的玩具例子. 三个进程 (Proc 0/1/2) 共享物理内存, 各自只有**部分**有效页在内存, 其余在磁盘 swap 区; 第四个进程 (Proc 3) **全部页都已换出**, 因此当前显然没在运行; 还剩 1 块 swap 空闲.

**物理内存**:

| 物理帧 (PFN) | 内容 |
|---|---|
| PFN 0 | Proc 0 [VPN 0] |
| PFN 1 | Proc 1 [VPN 2] |
| PFN 2 | Proc 1 [VPN 3] |
| PFN 3 | Proc 2 [VPN 0] |

**交换空间**:

| 交换块 | 内容 |
|---|---|
| Block 0 | Proc 0 [VPN 1] |
| Block 1 | Proc 0 [VPN 2] |
| Block 2 | **[Free]** |
| Block 3 | Proc 1 [VPN 0] |
| Block 4 | Proc 1 [VPN 1] |
| Block 5 | Proc 3 [VPN 0] |
| Block 6 | Proc 2 [VPN 1] |
| Block 7 | Proc 3 [VPN 1] |

**逐步读图**:

1. 物理内存只有 4 个帧, 被 Proc 0/1/2 瓜分, **每个进程只驻留了一部分页** — 例如 Proc 0 只有 VPN 0 在内存, VPN 1/2 在 swap 的 Block 0/1.
2. 同一进程的页在内存里**不必连续**; 也不按 VPN 顺序驻留 — 这正是分页 (paging) 的灵活性.
3. **Proc 3 一页都不在内存** (Block 5/7), 它此刻不可能在 CPU 上跑; 要跑必须先发生缺页把页换入.
4. 交换空间还剩 1 块 (Block 2) 空闲. 若这唯一空闲块也被用掉, 想再换入一个页就必须先腾出一块 swap 槽, 或者拒绝该请求.

### 2.3 交换空间的容量上界

**命题 21.1 (交换空间的容量上界) (自拟)** — *swap-capacity bound*
**假设**: 系统有 $F$ 个物理页帧 (physical frame), 交换空间有 $S$ 块, 每块可存一个页; 不考虑文件系统里的代码页与未修改的文件页 (即所有不在内存的页都在 swap).
**结论**: 系统在任一时刻最多能支持 $F+S$ 个「已分配且有效」的页同时存在 (跨全部进程); 超过这个数就必然有页无处安放, 换入失败.
**证明**: 每个有效的虚拟页在任何时刻要么驻留于某个物理帧, 要么存放在某个 swap 块中 (这就是本章的模型: 无第三种位置). 两个集合互不相交 (同一页不能既在内存又在 swap), 且大小分别不超过 $F$ 与 $S$, 因此总页数 $\le F+S$. 取等时每个帧与每个 swap 块都恰好占用一个页, 此时再访问一个不在内存的页就必须先换出另一页. $\blacksquare$

> **Final 型推论**: 如果一道题给出「内存 4 帧, swap 8 块」并问「最多能有多少页在用」, 答案是 **12**, 不是 4. 但「**同时驻留内存**的页数」永远是 $\le F = 4$.

### 2.4 swap 之外的换页来源: 文件系统里的二进制

交换空间**不是**磁盘上唯一的换页来源. 运行一个程序 (如 `ls`, 或自己编译的 `main`) 时, 它的**代码页 (code page)** 原本就在**文件系统**里的可执行文件上; 程序运行时被载入内存 (早期一次性全载, 现代按需一页一页载).

这些页被换出时**不需要写回 swap**: OS 直接**复用**该物理帧, 因为以后还能从文件系统里的二进制**重新换入** (这份数据本来就在磁盘上, 而且只读). 只有被修改过的**匿名页 (anonymous page)** 或脏的数据页才必须写回 swap / 磁盘.

- **匿名页 (anonymous page)**: 不对应任何磁盘文件, 由 `malloc` / 栈产生的页; 换出必须写 swap.
- **文件页 (file-backed page)**: 对应某个磁盘文件的页; 若未被修改 (clean), 换出时**直接丢弃**, 无需写盘.

这个区分直接决定缺页与换出的 I/O 计数, 也是 Ch.22 **脏位 (dirty bit)** 优化的基础.

**容量例 (自拟)**: 若 4 个帧, 8 个 swap 块, 且所有页都是匿名页, 则最多 12 个有效页. 若其中有 3 个只读代码页可以从二进制重读, 则 swap 只需管剩下的匿名页, 同样 8 块 swap 可支持更多总页数. 所以「swap 大小 = 可支持虚拟内存上限」是**错的**.

---

## 3. §21.2 存在位 (The Present Bit) (PDF p.3–4)

有了磁盘空间, 还要在系统更高层加机制. 本章假设**硬件管理的 TLB (hardware-managed TLB)**.

### 3.1 复习一次访存的既有路径

1. 运行中的进程产生虚拟地址 (取指令或读写数据).
2. 硬件抽取 **VPN (virtual page number)**, 查 **TLB (translation lookaside buffer)**.
3. **TLB 命中 (hit)** → 直接得物理地址并取数据 (最常见, 最快, 无额外内存访问).
4. **TLB 未命中 (miss)** → 硬件用**页表基址寄存器 (page table base register, PTBR)** 定位页表, 以 VPN 为索引取 **PTE (page table entry)**.
5. 若页**有效且存在**, 取 **PFN (physical frame number)** 填入 TLB, **重试指令 (retry the instruction)**, 这次命中.

### 3.2 增加 present 位

要支持换页, 必须再加一个信息: **存在位 (present bit)**.

- **定义**: 每个 PTE 中的一位. `present = 1` ⇒ 该页在物理内存中, 按上面第 5 步正常继续; `present = 0` ⇒ 该页**不在内存**, 而在磁盘某处.
- 硬件 (软件管理 TLB 时则是 OS) 就是靠这一位判断「内存里有没有」.

### 3.3 PTE 的典型字段

| 字段 | 作用 | `present=0` 时 |
|---|---|---|
| `valid` | 该虚拟页是否有合法映射 | 对合法但被换出的页, valid 仍为 1; `valid=0` 是非法访问 |
| `present` | 该页当前是否在内存 | 0 |
| `PFN` | 物理帧号 | **被复用**为磁盘地址 (swap 槽号 / 文件块号) |
| `prot` | 读/写/执行权限 | 仍有效 |
| `dirty` | 是否被写过 | 可能保留 |
| `reference` | 是否被访问过 | 可能保留 |

**关键点**: `present=0` 时, PTE 里的 **PFN 字段不是 PFN**, 而是**磁盘地址**. 这是「一个字段两种解释」的经典设计; 硬件只在 `present=1` 时把它当 PFN, OS 在 `present=0` 时把它当磁盘地址.

### 3.4 valid 与 present 的区别 (必考)

| 组合 | 含义 | 处理 |
|---|---|---|
| `valid=1, present=1` | 合法且驻留内存 | 正常翻译 |
| `valid=1, present=0` | 合法但被换出 | **缺页 (page fault)**, OS 换入后重试 |
| `valid=0` | 从未映射 / 非法 | **段错误 (segmentation fault)**, 通常终止进程 |
| `valid=1, present=1` 但权限不符 | 合法但访问方式不允许 | **保护错误 (protection fault)** |

**记忆**: `valid` 回答「这页属不属于我」; `present` 回答「这页现在在不在内存」. 两者正交.

### 3.5 ASIDE: 换页术语 (swapping terminology)

术语在不同机器/OS 上不统一:

- **缺页 (page fault)** 广义上指「查页表时产生的**任何** fault」: 包括本章的**页不在内存 (page-not-present)**, 有时也包括**非法访存**.
- 讽刺的是, 访问一个**合法**映射 (页确实属于该进程的虚拟地址空间) 但当前不在内存的页, 也叫 fault — 更该叫 **page miss**.
- 人们说「程序在 page faulting」, 意思通常是: 它访问的虚拟地址空间部分已被 OS 换到磁盘.
- 之所以叫 fault, 是因为机制相同: 硬件遇到自己不会处理的事 → **抛异常 (raise exception)** → 把控制权交给 OS; 这与进程做非法操作时完全一样.

**定义 (page fault)**: 访问一个不在物理内存中的页, 称为**缺页 (page fault)**.

**定义 (page-fault handler)**: 缺页发生后 OS 中被调用, 负责**服务 (service)** 这次缺页的那段代码, 称**缺页处理程序 (page-fault handler)**.

---

## 4. §21.3 缺页 (The Page Fault) (PDF p.4–5)

TLB 有两类系统: **硬件管理 (hardware-managed)** 与 **软件管理 (software-managed)**. 但**只要页不在内存, 都是 OS 负责处理**: 运行 OS 的 **缺页处理程序**.

- **几乎所有系统都用软件处理缺页**; 即便是硬件管理 TLB 的系统, 硬件也**信任 OS** 来做这件重要的事.

### 4.1 OS 怎么知道去哪找这一页

**答案**: 页表本身就是天然的存放处 — OS 可以**借用 PTE 里原本放 PFN 的那几位**来存**磁盘地址**. OS 收到缺页后, 在 PTE 里找到磁盘地址, 向磁盘发出读请求把页取入内存.

### 4.2 完整处理流程 (本书版本)

1. 定位 PTE, 发现 `present = 0`.
2. 找一个空闲物理帧; 若没有, 先按替换策略**换出一页** (见 §5).
3. 从 PTE 的 (被借用的) 字段取出**磁盘地址** (swap 块号 / 文件块号), 发起磁盘 I/O 读该页到刚拿到的帧.
4. 磁盘 I/O 完成, 页已写入该帧.
5. 更新页表: 置 `present = 1`, 把 **PFN** 写成刚取入页的内存位置; 若页来自 swap, 可顺手回收 swap 槽位.
6. **重试指令 (retry the instruction)**.
7. 这次重试可能又产生 **TLB miss** (因为 TLB 里还没这条翻译) → 被服务, 把翻译装入 TLB; **再重试一次**才 TLB 命中, 于是取到数据/指令.

> 优化: 也可以在**服务缺页时顺手把翻译填进 TLB**, 省掉第 7 步的那次 miss. 但很多系统仍让重试自然产生一次 TLB miss, 逻辑更简单.

### 4.3 数值例: 从虚拟地址到物理地址 (自拟)

**设定**: 32 位 VA, 4 KB 页, PTE 4 B, `PTBR = 0x10000000`; 访问 `VA = 0x00403ABC`; 该页 `present=0`, PTE 中磁盘地址为 swap 块 `0x2A7`; 当前有空闲帧 `PFN = 0x1F`.

**第一步: 切分 VA**:

$$
\text{VPN}=0x00403ABC\gg12=0x00403=1027,\qquad
\text{offset}=0x00403ABC\ \&\ 0xFFF=0xABC.
$$

**第二步: 算 PTE 地址**:

$$
\mathrm{PTEAddr}=0x10000000+(1027\times4)
=0x10000000+0x100C
=0x1000100C.
$$

**第三步: 读 PTE**. `present=0`, 磁盘地址 `0x2A7`; 发起磁盘读, 把 swap 块 `0x2A7` 读进帧 `0x1F`.

**第四步: 更新 PTE**. `present=1`, `PFN=0x1F`, 清掉旧的磁盘地址 (或保留作其它用途).

**第五步: 重试指令**. TLB miss → 读 PTE → `present=1` → 填 TLB (`VPN=0x403 → PFN=0x1F`) → 再重试.

**第六步: 拼物理地址**:

$$
\mathrm{PA}=(\texttt{0x1F}\times2^{12})+\texttt{0xABC}
=\texttt{0x1F000}+\texttt{0xABC}
=\texttt{0x1FABC}.
$$

**检查**: `0x1FABC` 的页内偏移是 `0xABC`, 与 VA 的 offset 一致; 页帧号是 `0x1F`, 与 PTE 一致. 正确.

### 4.4 进程状态: 为什么 I/O 期间要阻塞

磁盘读很慢, 缺页处理程序不能占着 CPU 空等. 因此:

1. 缺页进程从 **running (运行)** 变为 **blocked (阻塞)**, 让出 CPU.
2. 调度器从 ready 队列选另一个进程运行.
3. 磁盘读完发**中断 (interrupt)**, 中断处理程序把原进程置为 **ready (就绪)**.
4. 原进程以后被调度, 从「重试指令」继续.

**命题 21.2 (I/O 与计算重叠) (自拟)** — *I/O overlap under multiprogramming*
**假设**: 缺页处理需要一次慢速磁盘读, 期间出错进程 blocked; 系统中有其他 ready 进程; 系统支持上下文切换.
**结论**: 一次缺页的服务时间可以与另一个进程的计算时间重叠, 因此多道程序系统的硬件利用率**不低于**「串行等待 I/O」的情形.
**证明思路**: 出错进程让出 CPU 后, 调度器从 ready 队列选出另一进程运行; 磁盘控制器与 CPU 并行工作. 磁盘读完成时发中断, 处理程序把原进程置为 ready. 于是磁盘的等待时间被其他进程的计算填充. $\blacksquare$

### 4.5 ASIDE: 为什么硬件不处理缺页

硬件设计者向来不信任 OS (TLB 就是例子), 为何这里信任? 两个理由:

1. **性能**: 缺页要访问磁盘, 磁盘本身极慢; 即使 OS 花很多指令处理, 相对磁盘延迟也是可忽略的附加开销.
2. **简单性**: 硬件要自己处理, 就必须懂 swap 空间, 如何向磁盘发 I/O 等大量细节, 而它现在并不懂.

**结论**: 缺页走软件路径, 是性能与复杂度的双重理性选择.

---

## 5. §21.4 内存满了怎么办 (What If Memory Is Full?) (PDF p.5–6)

上面的流程隐含假设: **内存里有充足空闲帧**可以放即将换入的页. 现实常常不是.

**对策**: 在换入新页之前, 先**换出一个或多个页**腾出空间.

**定义 (页替换策略, page-replacement policy)**: 挑选「踢出 (kick out) / 替换 (replace)」哪个页的算法/策略, 称**页替换策略**.

**代价有多大?** 换错页会把程序性能从「内存速度」打到「磁盘速度」: 书中的说法是程序可能慢 **10,000 到 100,000 倍**. 所以这个策略值得仔细研究 — 那正是下一章 (Ch.22) 的内容. 本章只需知道: 这种策略**存在**, 并且建立在本文描述的机制之上.

**替换策略与机制的分工**:

- **机制 (mechanism)**: present 位, 缺页处理, 换入/换出, TLB 填表 — 本章.
- **策略 (policy)**: 选哪个页换出 — 下一章.

---

## 6. §21.5 缺页控制流 (Page Fault Control Flow) (PDF p.6–7)

现在可以完整回答「程序从内存取一个数据, 到底发生了什么?」 — 见 Fig 21.2 (硬件做什么) 与 Fig 21.3 (OS 做什么).

### 6.1 Figure 21.2: Page-Fault Control Flow Algorithm (Hardware)

**教材伪代码全文** (按原图重排; 补花括号/合并排版, 分支顺序不变; 行号为本文编号; 注释为中文解析):

```c
// Fig 21.2: Page-Fault Control Flow Algorithm (Hardware)
 1  VPN = (VirtualAddress & VPN_MASK) >> SHIFT;            // 抽出 VPN
 2  (Success, TlbEntry) = TLB_Lookup(VPN);                 // 查 TLB
 3  if (Success == True) {              // ===== TLB Hit =====
 4      if (CanAccess(TlbEntry.ProtectBits) == True) {     // 检查权限
 5          Offset = VirtualAddress & OFFSET_MASK;         // 页内偏移
 6          PhysAddr = (TlbEntry.PFN << SHIFT) | Offset;   // 拼物理地址
 7          Register = AccessMemory(PhysAddr);             // 取数据, 完成
 8      } else {
 9          RaiseException(PROTECTION_FAULT);               // 保护错误
10      }
11  } else {                              // ===== TLB Miss =====
12      PTEAddr = PTBR + (VPN * sizeof(PTE));               // 页表基址 + 偏移
13      PTE = AccessMemory(PTEAddr);                        // 读 PTE (内存访问)
14      if (PTE.Valid == False) {                           // 非法页
15          RaiseException(SEGMENTATION_FAULT);             // 段错误
16      } else {
17          if (CanAccess(PTE.ProtectBits) == False) {      // 权限不符
18              RaiseException(PROTECTION_FAULT);
19          } else if (PTE.Present == True) {               // 在内存
20              // assuming hardware-managed TLB
21              TLB_Insert(VPN, PTE.PFN, PTE.ProtectBits);  // 填 TLB
22              RetryInstruction();                         // 重试同一条指令
23          } else if (PTE.Present == False) {              // 不在内存
24              RaiseException(PAGE_FAULT);                 // 抛缺页给 OS
25          }
26      }
27  }
```

> 说明: 原书排版把条件与语句拆成多行, 上面按语义合并为一行并补上花括号; 分支顺序与逻辑完全一致.

**逐行解释**:

| 行 | 代码 | 含义 / 分支 |
|---|---|---|
| 1 | `VPN = (VirtualAddress & VPN_MASK) >> SHIFT` | 从虚拟地址抽出 VPN |
| 2 | `(Success, TlbEntry) = TLB_Lookup(VPN)` | 查 TLB |
| 3 | `if (Success == True) // TLB Hit` | **分支 A: TLB 命中** |
| 4 | `if (CanAccess(TlbEntry.ProtectBits) == True)` | 检查保护位 (读/写/执行权限) |
| 5 | `Offset = VirtualAddress & OFFSET_MASK` | 取页内偏移 |
| 6 | `PhysAddr = (TlbEntry.PFN << SHIFT) \| Offset` | 拼出物理地址 |
| 7 | `Register = AccessMemory(PhysAddr)` | 取数据 → 完成 |
| 8–9 | `else RaiseException(PROTECTION_FAULT)` | 权限不符 → **保护错误 (protection fault)** |
| 11 | `else // TLB Miss` | **分支 B: TLB 未命中**, 开始查页表 |
| 12 | `PTEAddr = PTBR + (VPN * sizeof(PTE))` | 用页表基址 + 偏移算 PTE 地址 |
| 13 | `PTE = AccessMemory(PTEAddr)` | 读 PTE (这次是内存访问, 不是磁盘) |
| 14–15 | `if (PTE.Valid == False) RaiseException(SEGMENTATION_FAULT)` | **分支 B1: 非法页** → 段错误 (通常是程序 bug) |
| 17–18 | `if (CanAccess(PTE.ProtectBits) == False) RaiseException(PROTECTION_FAULT)` | **分支 B2: 合法但不许这样访问** |
| 19–22 | `else if (PTE.Present == True) { TLB_Insert(...); RetryInstruction(); }` | **分支 B3: 有效 + 在内存** → 填 TLB, **重试同一条指令** |
| 23–24 | `else if (PTE.Present == False) RaiseException(PAGE_FAULT)` | **分支 B4: 有效 + 不在内存** → 抛缺页交给 OS |

> **Final 高频点**: B3 与 B4 最后都是 **retry the instruction**, 不是「跳到下一条指令」. 因为这条指令**尚未完成** (没取到数据/没执行完), 处理完必须重做.

**命题 21.3 (TLB miss 的三种结局) (自拟)** — *three cases at a TLB miss*
**假设**: 使用 Fig 21.2 的硬件翻译流程; PTE 带 valid 位与 present 位.
**结论**: TLB miss 之后落且仅落于三类互斥结局之一: (i) `valid=1, present=1` → 读 PTE, 填 TLB, **重试同一条**指令成功 (仅多一次内存读 PTE); (ii) `valid=1, present=0` → **缺页 (page fault)**, 由 OS 换入; (iii) `valid=0` → **段错误 (segmentation fault)**, OS 通常终止进程. 另有一个正交的第四类: 保护位不符 → **保护错误 (protection fault)**.
**证明**: 由 Fig 21.2 的分支结构 (行 14/17/19/23) 穷举: 进入 TLB miss 分支后, 首先按 `Valid` 二分为 B1 与其余; 其余按 `CanAccess` 二分为 B2 与其余; 其余再按 `Present` 二分为 B3 与 B4. 四个条件互斥且覆盖全部取值, 故结论成立. $\blacksquare$

### 6.2 Figure 21.3: Page-Fault Control Flow Algorithm (Software)

**教材伪代码全文** (按原图重排; 补花括号/合并排版, 分支顺序不变; 行号为本文编号; 注释为中文解析):

```c
// Fig 21.3: Page-Fault Control Flow Algorithm (Software)
1  PFN = FindFreePhysicalPage();       // 找空闲物理帧
2  if (PFN == -1) {                    // no free page found
3      PFN = EvictPage();              // replacement algorithm: 跑替换算法
4  }
5  DiskRead(PTE.DiskAddr, PFN);        // sleep (wait for I/O): 读磁盘, 进程阻塞
6  PTE.present = True;                 // update page table: 置存在位
7  PTE.PFN = PFN;                      // (present/translation): 写入帧号
8  RetryInstruction();                 // retry instruction: 重试同一条指令
```

**逐行解释**:

| 行 | 代码 | 含义 |
|---|---|---|
| 1 | `PFN = FindFreePhysicalPage()` | 找一个空闲物理帧 |
| 2–4 | `if (PFN == -1) PFN = EvictPage()` | 没有空闲帧 → 跑**替换算法**踢掉一页, 得到它的帧 |
| 5 | `DiskRead(PTE.DiskAddr, PFN)` | 按 PTE 中的磁盘地址把页读进 PFN; **进程 sleep 等 I/O** |
| 6 | `PTE.present = True` | 更新页表: 置存在位 |
| 7 | `PTE.PFN = PFN` | 更新页表: 写入帧号 (覆盖原来的磁盘地址) |
| 8 | `RetryInstruction()` | 重试指令 (之后还会经历一次 TLB miss → 命中) |

**逐步解说**: OS 先要一个物理帧; 没有就等替换算法踢页; 拿到帧后发 I/O 从 swap 读页; I/O 完成后更新页表 (present + PFN); 最后重试指令. 重试会先 TLB miss, 再重试才 TLB 命中, 硬件于是取到目标数据.

> 与 §21.6 的衔接: 若用了后台换页线程, **第 3 行不直接替换**, 而是「通知后台线程缺空闲页 → 自己睡眠 → 线程腾出页后唤醒它 → 它再继续第 5 行」.

### 6.3 手算例题: 一次缺页要几次磁盘 I/O

**设定**: 4 个物理帧, 全部已占用; TLB 初始为空; 页表常驻内存; swap 空间充足. 当前驻留页为 $a,b,c,d$, 其中 $a$ clean, $b$ 为脏 (dirty). 访问序列: $a \to e \to f$, 其中 $e,f$ 均 `present=0`, 分别在 swap 块 6, 7; **假设 $e$ 在访问 $f$ 之前被写过, 因此换出 $e$ 时它是 dirty**.

| 访问 | 步骤 | 磁盘 I/O 次数 |
|---|---|---|
| $a$ | TLB miss → 读 PTE (内存) → `present=1` → 填 TLB → 重试命中 | **0** |
| $e$ | TLB miss → `present=0` → 缺页 → 无空闲帧 → 选牺牲页 $a$ (clean, 直接丢弃) → `DiskRead(块 6)` → 更新 PTE → 重试 | **1 读** |
| $f$ | 缺页 → 无空闲帧 → 牺牲页 $e$; 若 $e$ 已被写过 (dirty) → 先写回 swap 再读块 7 | **1 写 + 1 读 = 2** |
| 合计 | | **3** |

**命题 21.4 (缺页的 I/O 计数) (自拟)** — *I/O cost of a page fault*
**假设**: 按 Fig 21.3 流程; 页不在内存; 需换出时牺牲页可能 clean 或 dirty; 忽略 TLB 与页表自身的内存访问 (它们不是磁盘 I/O).
**结论**: 服务一次缺页**恰好 1 次磁盘读** (换入该页); 若内存已满且牺牲页为 **dirty**, 再加 **1 次磁盘写** (换出). 因此单次缺页的磁盘 I/O 数为 $1$ 或 $2$; 牺牲页 clean 时为 1.
**证明**: 由 Fig 21.3 的指令序列, 唯一的磁盘读是第 5 行 `DiskRead`, 必然执行一次 (页必须从磁盘取来). 唯一的磁盘写来自第 3 行 `EvictPage()`: 仅当 `FindFreePhysicalPage()` 返回 $-1$ (内存满) 且被选中的页 dirty 时, 才必须把它写回才能复用该帧; clean 页 (含未修改的文件页) 无需写. 故 I/O 数 $\in \{1,2\}$. $\blacksquare$

> **对比 TLB miss**: TLB miss (present=1) 只需**多一次内存读 PTE**, 0 次磁盘 I/O; 缺页才是磁盘级事件; 段错误 (`valid=0`) 根本不换页, 直接终止进程. 这三者常一起考.

---

## 7. §21.6 替换真正发生的时机 (When Replacements Really Occur) (PDF p.7–8)

上面的描述假设: OS 等到内存**完全装满**才替换. 这不现实 — OS 会**主动保留一小部分空闲内存**, 原因很多 (应对突发分配, 允许原子分配, 后台 I/O 等).

### 7.1 高水位 / 低水位 (high watermark / low watermark)

**定义**: 多数 OS 用两个阈值决定何时开始换出:

- **低水位 (low watermark, LW)**: 当可用页数**少于 LW** 时, 负责释放内存的**后台线程 (background thread)** 被唤醒.
- **高水位 (high watermark, HW)**: 该线程持续换出页, 直到可用页数达到 **HW**, 然后**睡眠**.

这个后台线程常称 **swap daemon** 或 **page daemon** (守护线程).

**逐步流程**:

1. 系统监视空闲页数.
2. 空闲页数 $<$ LW → 唤醒 swap daemon.
3. daemon 选页换出 (可能写脏页 / 丢弃 clean 页), 直到空闲页数 $=$ HW.
4. daemon 睡眠; 系统继续运行.
5. 若空闲页又降到 LW 以下, 重复 2–4.

**数值例 (自拟)**: 系统 1000 个帧, $LW=50$, $HW=100$. 当前空闲 49 页 → 唤醒 daemon; daemon 换出 51 页, 空闲达到 100 → 睡眠. 若某个进程突然申请 60 页, 空闲掉到 40 → 再次唤醒 daemon. 若 $HW \le LW$, daemon 刚睡下就可能被唤醒, 形成**抖动 (thrashing)**, 所以设计上要求 $LW < HW$. 这是约定, 不是可证定理.

### 7.2 批量替换带来的优化: 聚簇 (clustering)

一次做**多个**替换, 可以顺手做性能优化: 很多系统会把一批页**聚簇 (cluster)** 后一次性写到 swap 分区, 从而提高磁盘效率 [LL82].

**定义 (clustering / grouping of writes)**: 把多个待写页收集到一起, 用**一次较大的写**发到磁盘.

**命题 21.5 (聚簇提升磁盘效率) (自拟)** — *clustering reduces seek and rotational overhead*
**假设**: 磁盘的每次 I/O 有固定的**寻道 (seek)** 与**旋转延迟 (rotational latency)** 开销; 一次大传输的传输时间正比于字节数; 待写页在 swap 上可放在相邻块.
**结论**: 把 $k$ 个页合并为一次写, 其总时间约为 $1$ 次定位开销 $+\ k$ 页传输时间, 明显小于 $k$ 次独立写的 $k$ 次定位开销.
**证明**: 单次写时间 $= T_{\text{seek}} + T_{\text{rot}} + T_{\text{transfer}}(1)$. $k$ 次独立写 $\approx k(T_{\text{seek}}+T_{\text{rot}}) + k\,T_{\text{transfer}}(1)$. 聚簇后 $\approx (T_{\text{seek}}+T_{\text{rot}}) + k\,T_{\text{transfer}}(1)$. 两者相差 $(k-1)(T_{\text{seek}}+T_{\text{rot}})$, 当定位开销远大于传输一页的时间时收益显著. $\blacksquare$

**数值例 (自拟)**: 寻道 5 ms, 旋转 4 ms, 传输一页 0.1 ms. 8 页独立写: $8\times(5+4+0.1)=72.8$ ms; 聚簇写: $5+4+8\times0.1=9.8$ ms, 约 **7.4 倍** 加速.

### 7.3 与后台线程配合的控制流修改

配合后台换页线程, Fig 21.3 要小改:

- 不再**直接**替换页;
- 改为: 检查是否有空闲页 → 没有就**通知后台换页线程**「需要空闲页」→ 自己**睡眠**;
- 后台线程腾出一些页后,**唤醒**原线程 → 原线程再执行第 5 行 (换入所需页) 并继续工作.

> **TIP: DO WORK IN THE BACKGROUND (在后台做事)** — 有活要干时, 放到后台往往更高效, 还能**批量合并**操作. OS 常这么做: 例如许多系统把**文件写**先缓冲在内存, 之后再真正写盘. 好处: (1) 磁盘效率更高 (一次收到很多写, 可更好调度); (2) 写延迟对应用更低 (应用以为写很快完成); (3) 可能**根本不用写** (文件随后被删除); (4) 更好利用空闲时间 [G+95].

---

## 8. 端到端走查与性能数量级 (全章综合)

### 8.1 一次访存的所有可能结局

| 事件 | 硬件动作 | OS 动作 | 磁盘 I/O | 进程状态 |
|---|---|---|---|---|
| TLB 命中 | 直接拼 PA 取数 | 无 | 0 | running |
| TLB miss, `present=1` | 读 PTE, 填 TLB, 重试 | 无 | 0 | running |
| TLB miss, `present=0`, 有空闲帧 | 抛缺页 | 分配帧, 读磁盘, 更新 PTE, 重试 | 1 读 | running → blocked → ready |
| TLB miss, `present=0`, 无空闲帧, 牺牲页 clean | 抛缺页 | 换出 clean, 读磁盘, 更新 PTE, 重试 | 1 读 | 同上 |
| TLB miss, `present=0`, 无空闲帧, 牺牲页 dirty | 抛缺页 | 写回脏页, 读磁盘, 更新 PTE, 重试 | 1 写 + 1 读 | 同上 |
| `valid=0` | 抛异常 | 终止进程 (通常) | 0 | running → terminated |
| 权限不符 | 抛异常 | 保护错误, 终止或 SIGSEGV | 0 | running → terminated |

### 8.2 缺页为什么「慢得可怕」

**数量级** (书中的典型值):

- 内存访问: 约 $100\,\mathrm{ns}$;
- 磁盘访问: 约 $10\,\mathrm{ms}=10^7\,\mathrm{ns}$.

一次缺页的代价至少是磁盘读的一次, 即约 $10^7$ ns, 是内存访问的 **$10^5$ 倍**. 若算上写回脏页, 还要再加一次磁盘写. 所以:

- 缺页**不频繁**时, 虚拟内存工作得很好 (大多数访问是 TLB 命中);
- 缺页**频繁**时, 系统会被磁盘拖到「磁盘速度」, 即 **抖动 (thrashing)** 的前兆.

**与 AMAT 的联系** (Ch.22): 若缺页率 $P_{Miss}=0.001$, 内存 $100\,\mathrm{ns}$, 磁盘 $10\,\mathrm{ms}$:

$$
\mathrm{AMAT}=100\,\mathrm{ns}+0.001\times10^7\,\mathrm{ns}
=100\,\mathrm{ns}+10{,}000\,\mathrm{ns}
=10.1\,\mu\mathrm{s},
$$

已经比纯内存访问慢约 **100 倍**. 这就是为什么哪怕极低的缺页率也不能忽视.

### 8.3 一个完整故事

进程 P 访问 `0x00403ABC`:

1. TLB 没有 `VPN=0x403` → TLB miss.
2. 硬件读 PTE, 发现 `present=0` → 抛缺页.
3. OS 发现没有空闲帧 → 按替换策略选一个 clean 页, 直接丢弃.
4. OS 把 swap 块 `0x2A7` 读进这个帧; P 阻塞, 其他进程运行.
5. 磁盘中断; OS 把 PTE 的 `present` 置 1, `PFN` 写成新帧号; P 变 ready.
6. P 被调度, 重试指令; TLB miss → 读 PTE → 填 TLB; 再重试.
7. TLB 命中, 拼出 `PA=0x1FABC`, 取到数据; 指令完成.

**对 P 来说**, 它只是执行了一条普通的 load; 它**看不到**页被换出, 磁盘 I/O, 上下文切换. 这就是「透明」的含义.

---

## 9. §21.7 总结

本章引入「访问比物理内存更多的内存」:

1. 需要更复杂的页表结构: 增加 **存在位 (present bit)** 之类的信息, 说明页在不在内存.
2. 不在内存时, OS 的**缺页处理程序**运行, 安排把所需页从磁盘搬到内存.
3. 可能需要先**替换**一些内存中的页 (Ch.22 的主题) 才能腾出空间.

**必须记住的惊人事实**: 这些动作全部**对进程透明 (transparent)**. 从进程角度看, 它只是在访问自己私有的, 连续的虚拟内存; 背后, 页被放在物理内存中**任意 (非连续)** 的位置, 有时甚至**根本不在内存**, 需要从磁盘取.

常见情况下访存很快; 但某些情况下服务一次访存需要**多次磁盘操作** — 一条最简单的指令, 最坏可能耗时**数毫秒** (磁盘级).

---

## 10. 与 COMP3230 考点的对应 / 易错点

### 10.1 考点对应

| 考点 | 本章对应内容 | 答题要点 |
|---|---|---|
| 区分 TLB miss / page fault / segmentation fault | Fig 21.2 四个分支 | miss: 只读 PTE; fault: 换页 + 重试; segfault: `valid=0`, 终止 |
| 「处理完重做哪条指令」 | Fig 21.2 行 22 / Fig 21.3 行 8 | **重做同一条** (指令未完成) |
| 缺页的磁盘 I/O 数 | 命题 21.4 + §6.3 | 1 读; 牺牲页 dirty 再加 1 写 |
| swap 容量与「最多多少页」 | 命题 21.1 + Fig 21.1 | $F+S$; 驻留内存仍 $\le F$ |
| 谁处理缺页 | §21.3 + aside | **OS 软件**处理, 硬件只抛异常 |
| 高低水位 | §21.6 | 低于 LW 唤醒 daemon, 换到 HW 停 |
| 聚簇 | §21.6 | 一次大写省定位开销 |
| 缺页延迟数量级 | §8.2 | 磁盘约 $10^7$ ns, 内存约 $10^2$ ns |

### 10.2 易错点

1. **把 TLB miss 当缺页**. 前者 `present=1`, 只需再读一次页表; 后者才动磁盘.
2. **以为缺页处理完「执行下一条指令」**. 实际是 **retry 同一条**.
3. **以为 `present=0` 的 PTE 里 PFN 字段无意义**. 实际上它被**复用**来存 swap 磁盘地址.
4. **以为所有换出都要写磁盘**. **clean 的文件页**可以直接丢弃, 之后从文件系统重读.
5. **以为 swap 大小 = 可支持的虚拟内存上限**. 代码页/文件页不占 swap, 所以真实可映射量更大.
6. **以为 `valid=0` 也会触发缺页**. 不会; 这是非法访问, 直接段错误.
7. **忽略 `present` 与 `valid` 的组合**. 只有 `valid=1, present=0` 才是缺页.
8. **把缺页 I/O 数固定成 2**. 只有牺牲页 dirty 才是 2; clean 是 1; 有空闲帧且无换出也是 1.
9. **把高低水位当成可证定理**. 它是设计约定; $LW<HW$ 才不震荡.
10. **把聚簇当成「减少传输量」**. 它减少的是**定位次数**, 传输字节数不变.

### 10.3 自测

1. 4 帧内存 + 6 块 swap, 所有页都是匿名页, 最多多少页同时有效? (答: 10)
2. 一次 page fault 一定产生几次磁盘读? 什么情况下还要写? (答: 1 读; 牺牲页 dirty 时 +1 写)
3. `valid=1, present=1` 但 `CanAccess` 为假, 硬件抛什么? (答: protection fault)
4. 为什么硬件不愿意自己处理缺页? (答: 磁盘慢 → 软件开销可忽略; 且需懂 swap/发 I/O, 太复杂)
5. 高低水位的作用? 若 $HW \le LW$ 会怎样? (答: 控制后台换页线程启停; 会反复震荡)
6. `present=0` 时 PTE 的 PFN 字段存什么? (答: 磁盘地址 / swap 槽号)
7. 缺页后 TLB 里没有新翻译, 为什么要重试两次? (答: 第一次重试产生 TLB miss, 填 TLB; 第二次才命中)
8. 1000 帧, $LW=50$, $HW=120$, 当前空闲 40: daemon 要换出多少页? (答: $120-40=80$)

---

## 11. 术语对照

| 中文 | English | 含义 |
|---|---|---|
| 交换空间 | swap space | 磁盘上用于换入换出的区域 |
| 换出 / 换入 | swap out / swap in | 页在内存与 swap 之间移动 |
| 存在位 | present bit | 页是否在物理内存 |
| 有效位 | valid bit | 映射是否合法 |
| 缺页 | page fault | 访问不在内存的合法页 |
| 缺页处理程序 | page-fault handler | OS 中服务缺页的代码 |
| 页替换策略 | page-replacement policy | 选哪个页换出 |
| 牺牲页 | victim page | 被选中换出的页 |
| 脏页 / 干净页 | dirty page / clean page | 是否被修改过 |
| 匿名页 | anonymous page | 不对应文件的页 (堆/栈) |
| 文件页 | file-backed page | 对应磁盘文件的页 |
| 覆盖 | memory overlay | 早期手工换入换出技术 |
| 多道程序设计 | multiprogramming | 同时运行多个程序 |
| 低水位 / 高水位 | low watermark / high watermark | 后台换页线程的启停阈值 |
| 交换守护线程 | swap daemon / page daemon | 后台释放内存的线程 |
| 聚簇 | clustering | 把多个写合并成一次大写 |
| 阻塞 / 就绪 | blocked / ready | 进程等待 I/O / 可被调度 |
| 重试指令 | retry the instruction | 处理完缺页后重做同一条指令 |
| 页表基址寄存器 | page table base register (PTBR) | 指向当前页表 |
| 转换后备缓冲器 | translation lookaside buffer (TLB) | 缓存 VPN → PFN |
| 透明 | transparent | 进程察觉不到底层换页 |
| 抖动 | thrashing | 系统不断换页, 几乎无有效进展 |
