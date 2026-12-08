# Lec12 改进分页 (improve paging) — 考场手册

- **来源**: `Lec/Lec12 improve paging/Lec12 improve paging.pdf` (24 页; p.6 控制流, p.7 相联查找例, p.9 替换, p.13 页目录, p.15 32 位两级, p.16–21 IA-32e 逐级, p.22–23 倒排)
- **对齐 OSTEP**: Ch.19 *Paging: Faster Translations (TLBs)* (治慢); Ch.20 *Paging: Smaller Tables* (治大)
- **对应真题**: 2023 Q4(a)(b) (15 分: 页表项 (page table entry, PTE) 32 位含 8 位控制 → 页 64 KiB, 切分 4+14+14+16, 快表 (translation lookaside buffer, TLB) 项 64 位); 2021 Q4(a)–(e) (17 分: 52 位 VA / 40 位 PA, 4 种页大小, 单级页表页数, 级数, 80 ns / 5 ns); 2021 Q1(4) (用 TLB miss 次数当定时器)
- **一句话**: 线性页表在**时间**上每次访存多读一次 PTE、在**空间**上每进程 4 MiB; TLB 用**硬件缓存**治时间, **多级页表 (multi-level page table)** 与 **倒排页表 (inverted page table)** 用分级 / 反序索引治空间 — 两者都落在同一本账上: 页大小 $2^d$ 与项宽 $e$ 的对账.

---

## 0. 一页速览

### 0.1 概念链

虚拟地址 (VA) 切成虚拟页号 (VPN) 与页内偏移 (offset) → 内存管理单元 (MMU) 拿 VPN **并行比对 TLB 所有项** → 命中: 拼 $\mathrm{PA}=\text{PFN}\ll d \mid \text{offset}$ 取数据 → 未命中: **页表遍历 (page walk)**, 逐级读 PDE … PTE → 填 TLB → **重试同一条指令** → 页表太大 → 切成页大小的页表页 + **页目录 (page directory)** → 页目录也太大 → 再分级 (IA-32e 四级) → 仍与 VA 位数绑死 → **倒排页表** 改按**物理帧号 (PFN)** 索引.

### 0.2 必背清单

1. TLB 在 **MMU 内**, 是**缓存**; 页表才是权威 (source of truth), 缓存与权威不一致就要显式 invalidate.
2. 命中: 物理访存 **1** 次; 未命中: **$L+1$** 次 ($L$ 级页表); 无 TLB 的线性页表是 **2** 次.
3. TLB miss **重执行同一条指令** (指令未完成); **系统调用**返回**下一条**.
4. 两个 valid 位别混: TLB valid = 「这项里有翻译吗」; PTE valid = 「这页分配给进程了吗」.
5. 同一 VPN 在不同进程映射不同 PFN → 切换进程必须 **flush** 或给项加 **ASID**.
6. TLB 只有 **32 / 64 / 128** 项, 靠**局部性**撑命中率; 替换常用 **LRU**, 但循环访问 $n+1$ 页而 TLB 仅 $n$ 项时 LRU **全 miss** (random 反而好).
7. 多级页表省的是**整页未用的子树**, 不是「每项变小」; 全部 PTE 有效时它反而**多**一页页目录.
8. 每级索引位数 $k=\log_2(\text{页大小}/e)$; 级数 $L=\lceil \text{VPN}/k\rceil$, **余数放最高级**.
9. PTE 宽度 = **帧号位 + 控制位**, 再**向上取到 2 的幂字节**; 帧号位 $=$ PA 位 $-$ offset 位.
10. 倒排页表**按 PFN 索引**, 项数 $\approx$ 物理帧数, 与 VA 位数、进程数无关; 查找靠**哈希 + 链**.
11. 页加大 → 页表按**反比**变小, 代价是**内部碎片**与**装入更慢**.
12. TLB 命中率是第一指标: 设 $t_T=1$, $t_M=100$ ns, $h$ 从 $0.99$ 掉到 $0.9$, 四级页表的 AMAT 就从 105 ns 变 141 ns.

### 0.3 公式 / 数值 / 口径

$$
d=\log_2(\text{页大小}),\quad \text{VPN}=n-d,\quad \text{PFN}=m-d,
$$

$$
k=\log_2\!\frac{2^{d}}{e},\quad L=\left\lceil\frac{\text{VPN}}{k}\right\rceil,\quad
\text{线性页表大小}=2^{\text{VPN}}\cdot e,
$$

$$
W_{\text{TLB}}=\text{VPN}+\text{PFN}+c\ (+\text{ASID}),\qquad
\mathrm{AMAT}=t_T+t_M+(1-h)\,L\,t_M .
$$

**位数题总模板 (七步; 2023 Q4 与 2021 Q4 通用)**

| 步 | 求什么 | 算式 | 口径 / 坑 |
|---|---|---|---|
| ① | offset 位数 $d$ | $d=\log_2(\text{页大小})$ | 只由页大小定, 与 VA / PTE 无关 |
| ② | PTE 宽度 $e$ | $e=\text{帧号位}+c$, 帧号位 $=m-d$, 再取到 $2^{i}$ 字节 | 忘加控制位是最常见失分 |
| ③ | VPN 位数 | $\text{VPN}=n-d$ | 用 **VA** 位减, 不是 PA 位 |
| ④ | 每级索引位数 $k$ | $k=\log_2(2^{d}/e)$ | 不是 $\log_2(2^{d})$ |
| ⑤ | 级数 $L$ | $L=\lceil \text{VPN}/k\rceil$; 最高级 $=\text{VPN}-(L-1)k$ | 上取整; 余数放**最高**级 |
| ⑥ | 页表大小 | 项数 $\times e$; 折成页数再 $\times 2^{d}$ | 多级按**分配的页数**算, 不是 PTE 字节总和 |
| ⑦ | TLB 项宽度 | $\text{VPN}+\text{PFN}+c$ | 全相联用整 VPN; 组相联扣掉 $\log_2$(组数) |

- **反向题** (2023 Q4 形态): 给 PTE 总宽 $w$ + 控制位 $c$ + PA 位 $m$ → 帧号位 $=w-c$ → $d=m-(w-c)$ → 页大小 $2^{d}$ → 再走 ③④⑤.
- **自检**: $\sum$ 各级索引 $+d=n$; 每级表 $\le$ 一页; 线性页表大小与物理内存**无关**.
- 单位: 1 KiB $=2^{10}$, 1 MiB $=2^{20}$, 1 GiB $=2^{30}$; 位数差 1 就是翻倍, 答案常差一个数量级.

### 0.4 3 秒判断题

| 看到 | 就答 |
|---|---|
| 「TLB 命中时还读页表吗」 | 不读; PFN 直接来自 TLB |
| 「TLB miss 之后执行哪条」 | **同一条** (该指令未完成) |
| 「无 TLB, 单级页表, 一次访存几次内存」 | **2** 次 (读 PTE + 取数据) |
| 「四级页表 TLB miss 几次内存」 | **5** 次 ($4+1$) |
| 「PTE 32 位含 8 位控制, PA 40 位」 | 帧号 24 → offset 16 → 页 **64 KiB** |
| 「32 位 VA + 64 KiB 页 + 4 B 项」 | VPN 16, $k=14$, 至少 **2** 级 |
| 「单级页表要 8 TiB, 谁的锅」 | VPN 40 位 $\times$ 8 B 项; 与内存条大小无关 |
| 「多级一定省内存吗」 | 不一定; 稀疏才省, 全有效多一页 |
| 「页目录项里有什么」 | **valid 位 + 小页表所在帧的 PFN** |
| 「倒排表项数由什么定」 | **物理帧数**, 与 VA 位数、进程数无关 |
| 「切进程不 flush 又不带 ASID」 | **跨进程误命中**, 读写到别人的页 |
| 「TLB 项只存 PFN 行吗」 | 不行, 还要 **VPN 标签**与**控制位** |
| 「大页的代价」 | 内部碎片 + 单页装入更慢 |
| 「TLB 命中就能访问吗」 | 还要过**保护位**, 否则 protection fault |

---

## 1. 术语表 (中英)

| 中文 | English (缩写) | 一句话定义 | 易混 / 注意 |
|---|---|---|---|
| 快表 / 翻译后备缓冲器 | translation lookaside buffer (TLB) | MMU 内缓存最近用过的 VPN→PFN 映射 | 是**缓存**, 页表才是权威 |
| TLB 项 | TLB entry | tag/VPN + PFN + 控制位 (valid/保护/dirty/ASID) | 命中后仍需查保护位 |
| 标签 | tag | 参与比对的那部分 VPN | 全相联 = 整个 VPN; 组相联 = VPN $-\log_2 s$ |
| 全相联 | fully associative | 任一项可放任意槽, 与所有项**并行**比较 | 比较器 $\Theta(n)$, 无组冲突 |
| 组相联 | set-associative | 用 VPN 低位选组, 组内 $w$ 路并行比 | 省 tag 位, 有**组冲突** |
| 地址空间标识 | address space identifier (ASID) | 标记该项属于哪个进程 | 有 ASID 就不必切换时 flush |
| 冲刷 / 失效 | flush / invalidate | 把所有 TLB 项 valid 置 0 | 切换后必有一批冷 miss |
| TLB 命中 | TLB hit | VPN 匹配且 valid、ASID 均对 | 物理访存只剩取数据 1 次 |
| TLB 失效 | TLB miss | 无匹配项, 需查页表 | **不等于缺页**: 页仍在内存 |
| 页表遍历 | page walk | 沿各级索引逐级读表直到 PTE | $L$ 级多 $L$ 次访存 |
| 页表项 | page table entry (PTE) | 帧号 + 控制位 | 宽度决定每级索引位数 |
| 页目录 | page directory | 指向各小页表的表 | 本身也是**一页** |
| 页目录项 | page directory entry (PDE) | valid 位 + 小页表所在帧的 PFN | valid=0 ⇒ 整段无有效页 |
| 多级页表 | multi-level page table | 把线性页表切成页大小的页表页, 分级索引 | 省的是**未用子树** |
| 页表页 | page table page | 恰好一页大小的那张小页表 | 每一级各占一帧 |
| 页表基址寄存器 | page table base register (PTBR) | 存顶层表物理地址 (x86 为 CR3) | 切换进程时必须重装 |
| 页目录基址寄存器 | page directory base register (PDBR) | 两级方案里存页目录起点 | 与 PTBR 同义 |
| 倒排页表 | inverted page table | 按 **PFN** 索引, 每物理帧一项 | 哈希 + 链; 共享页难表示 |
| 大页 / 超级页 | large page / superpage | 比常规更大的页 (2 MiB / 1 GiB) | 页表变小, 碎片变大 |
| 局部性 | locality | 时间局部性 + 空间局部性 | 小 TLB 高命中的根据 |
| 平均访存时间 | average memory access time (AMAT) | 按命中率加权的期望访存时间 | $t_T+t_M+(1-h)L\,t_M$ |
| 有效访问时间 | effective access time (EAT) | AMAT 的另一种叫法 | 题目写 EAT 用同一式 |
| 页表项宽度 | PTE width | 帧号位 + 控制位, 取到 2 的幂字节 | 2023 Q4(a) 的入口 |
| 保护位 | protection bits | R / W / X 权限 | 命中路径也要检查 |
| 一致性 | TLB coherence | 改 PTE 后旧 TLB 项须失效 | 用 `invlpg` 或整表 flush |
| 接线项 | wired translations | 永久驻留 TLB 的项, 给 handler 用 | 防无限 miss 链 |

---

## 2. 机制详解

### 2.1 TLB 与局部性: 为什么 32 项就够

- **要解决的问题 (Crux)**: 分页正确但每次访存要**两次物理访问** (先读 PTE 再取数据), 慢一倍; 怎样把翻译成本压回接近 1 次?
- **机制**: 在 MMU 内放一张小而快的**全相联**表, 缓存最近的翻译. 同一页内所有地址共享**同一个 VPN**, 所以一页只 miss 一次、后面全命中.
- **数值**: 若工作集 $k$ 个页各被访问 $m$ 次, miss 只发生在每页首次, 命中率 $=(m-1)/m=1-1/m$; $m=100$ 时 99%.
- **代价**: 硬件面积 (每项一个并行比较器); 一致性维护 (改 PTE 后要 invalidate).
- **边界**: 工作集页数超过 TLB 项数时命中率崩塌, 循环 $n+1$ 页 / $n$ 项即 0 命中. 此时加大页 (一页覆盖更多地址) 比加大 TLB 便宜.

### 2.2 TLB 控制流: 命中 / miss / 填表 / 重试

- **要解决的问题 (Crux)**: 一次访存既要知道「数据在哪」又要「取数据」, 怎样才不至于每次都读两遍内存?
- **机制**: 把翻译结果缓存进 MMU, 命中就跳过读 PTE 这一步; 未命中才走页表.

```text
VA -> 取 VPN
      |
      +-- TLB 命中 --> 查保护位 --> PA = (PFN << d) | offset --> 取数据   (1 次访存)
      |
      +-- TLB 未命中 --> 页表遍历 L 级 --> 得 PFN --> 填 TLB --> 重试同一条指令
                                                              (L+1 次访存)
```

1. **切分**: offset $=d$ 位, VPN $=n-d$ 位.
2. **并行比对**: 目标 VPN 与**所有项**的 tag 同时比较 (全相联), 命中项输出 PFN.
3. **命中后仍要过权限**: 保护位不许可 → protection fault, 不是拿到 PFN 就能读.
4. **miss**: 硬件 (x86 走 CR3 指向的多级表) 或软件 (MIPS: 抛 `TLB_MISS`, 由 OS handler 填) 完成**页表遍历**, 填 TLB, 然后**重执行同一条指令**.
5. **为何必须重试**: 该 load/store 从未完成, 目标寄存器/内存还没被写; 跳到下一条等于丢一次访存. 对照 **系统调用**: `syscall` 本身已执行完, 返回**下一条**.

| 情形 | 页表读 | 取数据 | 合计物理访存 |
|---|---|---|---|
| TLB 命中 | 0 | 1 | **1** |
| TLB miss, $L$ 级页表 | $L$ | 1 | **$L+1$** |
| 无 TLB, 线性页表 ($L=1$) | 1 | 1 | **2** |

- **失效模式**: OS 改了 PTE (换出/收紧权限) 却没失效对应 TLB 项 → 翻译继续用旧值 (TLB coherence 问题).
- **边界**: 软件管理 TLB 时, handler 自己的取指也可能 miss → 把 handler 放在**物理地址不经翻译**的区域, 或用 **wired** 项钉住.

### 2.3 ASID 与进程切换时的 TLB 处理

- **要解决的问题 (Crux)**: TLB 里的翻译只对**当前进程**有意义; 切换后新进程的同一 VPN 可能**误命中**旧进程的项, 于是读写到别人的物理页.
- **两条路**:

| 方案 | 做法 | 优点 | 代价 |
|---|---|---|---|
| **flush / invalidate** | 切换时把所有项 valid 置 0 (改 PTBR 时硬件自动做, 或特权指令显式做) | 简单, 无需额外字段 | 新进程冷启动必有一批 miss; 频繁切换时代价高 |
| **ASID** | 每项加 **地址空间标识**, 只认 ASID = 当前进程的项 | 切换不刷, 跨进程保留 | 多几位; ASID 位数有限, 复用前要先失效 |

- **步骤 (ASID)**: 上下文切换时 OS 把某特权寄存器设成新进程的 ASID; MMU 比对时要求 `tag 相同 && valid && ASID 匹配`.
- **数值**: ASID 8 位 ⇒ 同时区分 256 个地址空间; 进程数超过 $2^{a}-1$ 必须复用 ASID, 复用前 flush 旧项, 否则误命中重现.
- **边界**: **共享页** (两个进程不同 VPN 指向同一物理页) 若标 `global` (G=1) 则忽略 ASID, 一次翻译两进程共用.

### 2.4 TLB 替换

- **要解决的问题 (Crux)**: TLB 满时装入新项, **踢哪一项**才能让 miss 率最低?
- **机制**: 典型 **LRU** (换最久未用的项), 也有 random 或近似 LRU (clock).
- **与页替换同构**: 都是「容量 $C$ + 引用串 + 缺项淘汰」, 所以 FIFO/LRU/OPT 的结论可搬用; 差别是 TLB 容量极小且 miss 只花一次访存, 故实现上更愿用**近似 LRU**.
- **失效模式**: 循环访问 $n+1$ 个页而 TLB 只有 $n$ 项时, LRU 每次都把「下一轮马上要用」的那页踢掉 → **0 命中**; random 无此病态.
- **边界**: 关键项应 **wired** 钉住 (handler 的代码/数据), 否则 handler 自己 miss 会递归.

### 2.5 多级页表: 动机与逐级翻译

- **要解决的问题 (Crux)**: 线性页表按 VPN 直接下标, 必须为 $2^{\text{VPN}}$ 个槽各留位置, 即使绝大多数无效; 能否**只把用到的部分放进物理内存**?
- **动机算式**: 32 位 VA + 4 KiB 页 + 4 B 项 ⇒ $2^{20}\times4=4$ MiB/进程, 且要求**连续** 4 MiB. 真正用到的可能只有几个页表页.
- **三个动作**: ①把线性页表切成**页大小的页表页**; ②整页 PTE 全无效就**不分配**该页; ③于是各页表页可放在**不连续**的帧里.
- **定位办法**: 用**页目录 (page directory)**, 每项 PDE = **valid 位 + 小页表所在帧的 PFN**.
- **逐级翻译步骤**:
  1. VA $=[\,i_1\,|\,i_2\,|\dots|\,d\,]$, 从**高位**开始用;
  2. PTBR → 顶层表, 用 $i_1$ 读出 PDE → 得下一级表所在帧的 PFN;
  3. 逐级重复, 任一级 valid=0 → **fault** (该整段未分配);
  4. 最后一级读出 PTE → 数据页 PFN; $\mathrm{PA}=(\text{PFN}\ll d)\mid \text{offset}$.
- **等价性**: 第 $i_1$ 组小页表就是原线性表中 VPN 高 $|i_1|$ 位等于 $i_1$ 的那 $2^{|i_2|}$ 项, 所以逐级查到的是**同一个** PTE.
- **代价**: TLB 命中时不变; **miss 时每多一级多一次访存** ($L$ 级 ⇒ $L+1$ 次).
- **失效 / 边界**: 全部 PTE 有效时, 多级反而**多**一页页目录 (省内存的前提是**稀疏**); 每级索引位数必须 $\le k=d-\log_2 e$, 超了该级就不止一页.

### 2.6 完整手算例 1: 32 位两级 (10 + 10 + 12)

| 步骤 | 算式 | 结果 |
|---|---|---|
| 1 | 页大小 $2^{12}$ | offset $d=12$ |
| 2 | 线性 PTE 数 $2^{32}/2^{12}$ | $2^{20}$ |
| 3 | 每帧可放项 $2^{12}/4$ | $2^{10}=1024$ |
| 4 | 小页表个数 $2^{20}/2^{10}$ | $2^{10}=1024$ |
| 5 | 页目录项数 = 小页表个数 | $2^{10}=1024$ |
| 6 | 页目录大小 $1024\times4$ B | 恰 $4$ KiB 一页 |
| 7 | 切分 | $10+10+12=32$ ✓ |

```text
31            22 21            12 11                0
+---------------+----------------+-------------------+
| dir index 10  | table index 10 |    offset 12      |
+---------------+----------------+-------------------+
```

**地址算例**: VA `0x0040_1ABC`, PDE 给出页表页 PFN $=0x5$, PTE 给出数据页 PFN $=0x9F$.

- offset $=$ 低 12 位 $=\texttt{0xABC}$;
- PTE index $=(\texttt{0x401ABC}\gg12)\ \&\ \texttt{0x3FF}=1$;
- PDE index $=\texttt{0x401ABC}\gg22=1$ (因 $2^{22}=\texttt{0x400000}\le$ VA $<2^{23}$);
- 查表: PDBR$+1\times4$ → PDE#1; 页表页起点 $\texttt{0x5}\ll12=\texttt{0x5000}$, $+1\times4$ → `0x5004` 读出 PFN $=0x9F$;
- $\mathrm{PA}=(\texttt{0x9F}\ll12)\mid\texttt{0xABC}=\texttt{0x9F000}+\texttt{0xABC}=\texttt{0x9FABC}$;
- 访存: miss 时 3 次 (PDE, PTE, 数据) $=L+1$; 命中 1 次.
- **代价**: 页目录本身固定多占一页 ($4$ KiB), 且 miss 路径比线性表多一次访存; 好处是各页表页可**离散**存放, 不要求 4 MiB 连续.
- **边界**: 每级索引位数 $\le 10$ (即每级表恰一页); 若题目给 64 KiB 页或 8 B 项, 这 10 位要重算, 切分随之改变.

### 2.7 完整手算例 2: IA-32e 的 9 / 9 / 9 / 9 / 12

- **设定**: 48 位 VA, 页仍 4 KiB, 项 8 B (物理地址更宽).
- **位数**: offset 12 → VPN $48-12=36$; 每页项数 $2^{12}/2^{3}=2^{9}=512$ ⇒ $k=9$; 级数 $\lceil36/9\rceil=4$.
- **slides 的逐级推导**:

| 级 | 内容 | 算术 |
|---|---|---|
| 第 1 级 (最底层页表) | 覆盖 $2^{36}$ 个虚页, 每页 $2^{9}$ 项 | 需 $2^{36}/2^{9}=2^{27}$ 个页表页 |
| 第 2 级 (页目录) | 装 $2^{27}$ 个 PDE, 每页 $2^{9}$ 个 | 需 $2^{27}/2^{9}=2^{18}$ 页 ⇒ 再加一层 |
| 第 3 级 | 装 $2^{18}$ 项 | 需 $2^{18}/2^{9}=2^{9}=512$ 页 ⇒ 再加顶层 |
| 第 4 级 (顶层) | $2^{9}=512$ 项 $\times8$ B | 恰 $4$ KiB 一页, 起点存 PDBR |

- **切分**: $9+9+9+9+12=48$, 每级 512 项 $\times$ 8 B = 4 KiB, **每级恰好一页**.
- **对照**: 若硬用线性页表, $2^{36}\times8$ B $=2^{39}$ B $=512$ GiB/进程 — 不可行, 这就是分级的理由.
- **边界**: 级数只由 $\lceil v/k\rceil$ 定, **顶层不必填满**; 若 VPN 是 34 位, 仍是 4 级, 只是顶层用 7 位. 另注: slides 的 Level 1–4 编号有歧义, 答题时按「先顶层、后底层、最后 offset」的顺序写; 题目若指定名称, 以题目为准.

### 2.8 倒排页表 (inverted page table)

- **要解决的问题 (Crux)**: 64 位 VA 下即使多级也很大, 而且**每进程一张**; 但物理内存远小于虚拟空间, 为什么不按**物理帧**建表?
- **机制**: 每**物理帧**一项, 项里存 `(VPN, ASID, 控制位)`; 全系统一张. 项数 $=M/2^{d}$.
- **数值**: $M=4$ GiB, 4 KiB 页 ⇒ $2^{20}$ 帧; 每项 8 B ⇒ **8 MiB 全系统**, 与进程数、VA 位数都无关.
- **查找**: 不能线性扫 $2^{20}$ 项, 用**哈希**把 VPN 映到桶, 桶内**链**表逐个比 `vpn` 与 `valid`; 未找到 ⇒ miss (可能缺页). 实例: IBM PowerPC, Intel IA-64.
- **代价**: ①**共享页难表示** (一行只记一个 VPN, 两个进程共享同一帧就放不下); ②哈希 + 链比数组下标慢, 更依赖 TLB; ③换出时反而强项 (天然 PFN→VPN).
- **边界**: 项数随物理内存增长, 加内存就要加表; 这与多级页表「随 VA 增长」正好相反.

### 2.9 AMAT / 有效访问时间

$$
\mathrm{AMAT}=t_T+t_M+(1-h)\,L\,t_M
$$

- **推导**: 命中 $t_T+t_M$; miss $t_T+L\,t_M+t_M$; 加权后交叉项合并即得上式.
- **核对极端值**: $h=1$ ⇒ $t_T+t_M$ (只剩一次访存); $h=0$ ⇒ $t_T+(L+1)t_M$, 与 §2.2 的表一致.
- **数值 A** ($t_T=1$, $t_M=100$ ns): $h=0.99$ 时 $L=1$ → 102 ns, $L=4$ → 105 ns; 无 TLB 的线性表要 200 ns. $h=0.9$ 时 $L=4$ → 141 ns.
- **数值 B (2021 Q4 口径)**: $t_M=80$ ns, $t_T=5$ ns, $L=4$ ⇒ 命中 $5+80=85$ ns; miss $5+4\times80+80=405$ ns.
- **结论**: **命中率比级数重要**; 级数只是把 miss 的惩罚放大 $L$ 倍.
- **失效 / 边界**: 若 $h$ 由工作集决定且工作集 $>$ TLB 项数, 上式第二项迅速吃掉全部收益; 此时要么加大页 (一页覆盖更多地址), 要么减少级数. $h=0$ 时 AMAT 退化为 $t_T+(L+1)t_M$, 与 §2.2 的表一致, 可用来验算.

---

## 3. 考点与辨析

### 3.1 考点清单

| 考点 | 题型 | 概率 | 答题落点 |
|---|---|---|---|
| 由 PTE 宽度反推页大小 / 切分 | 计算大题 (2023 Q4a) | **高** | 七步模板 ②①③④⑤, 余数放最高级 |
| TLB 项宽度 | 计算 (2023 Q4b) | **高** | VPN + PFN + 控制位 (+ASID) |
| 单级页表占几页 / 多大 | 计算 (2021 Q4a,b) | **高** | $2^{\text{VPN}}\times e$, 再 $\div 2^{d}$ |
| 多级级数与逐级切分 | 计算 (2021 Q4c) | **高** | $k=\log_2(2^{d}/e)$, $L=\lceil \text{VPN}/k\rceil$ |
| 一次访存的物理访问次数 / 时间 | 计算 (2021 Q4d,e) | **高** | $L+1$ 次; 有 TLB 时 $t_T+t_M$ |
| TLB miss 后执行哪条指令 | 选择/判断 | **高** | 同一条 (对比 syscall 下一条) |
| 切进程的 TLB 处理 | 简答 | 中高 | flush 或 ASID, 各自代价 |
| 多级为什么省内存 | 论证 | 中高 | 省**未用子树**; 全有效反而多一页 |
| 大页 vs 多级 vs 倒排 | 比较 | 中 | 三种「缩小页表」思路的代价 |
| TLB miss 次数当定时器 | 判断 (2021 Q1(4)) | 中 | **不成立**, 见 §3.2 第 7 条 |
| 倒排页表索引与项数 | 简答 | 中 | 按 PFN; 项数 = 帧数 |

### 3.2 讲内辨析

1. **TLB miss vs 缺页 (page fault)**: 都由 MMU 触发、都**重试同一条指令**; 但 TLB miss 时页**在内存**, 只需补页表项 (一次或 $L$ 次访存); 缺页时页**不在内存**, 要**磁盘 I/O** (毫秒级). 把 TLB miss 说成「要读磁盘」是硬错.
2. **多级页表省的是「未用子树」, 不是「每项变小」**: 每级 PTE 还是那么宽 (帧号 + 控制位), 变化的是**寻址方式** — 整页 PTE 全无效就不分配. 所以全部 PTE 有效时它反而**多一页页目录**; 省内存的条件是地址空间**稀疏**.
3. **大页 vs 多级页表 (两种缩小页表思路)**: 大页把**分母**做大 ($2^{d}\uparrow$ ⇒ 项数 $2^{n-d}\downarrow$, 与页大小成反比), 代价是**内部碎片**与**装入更慢**; 多级把**索引分级**, 只为用到的部分付账, 代价是 **miss 时多几次访存**. 两者不冲突, 真实系统同时用 (大页 + 四级).
4. **倒排页表 vs 多级页表**: 倒排**按 PFN 索引**, 项数 = 物理帧数, 与 VA 位数、进程数**解耦**, 但共享页难表示、查找要哈希; 多级**仍按 VPN 索引**, 项数随 VA 增长, 但共享页天然 (各进程自己的 PTE 指向同一帧)、查找是纯下标.
5. **TLB 标签用 VPN vs 用物理地址**: TLB 的**输入**是 VPN, 所以标签必须是 VPN (全相联用整个 VPN, 组相联用 VPN 去掉组索引位). 物理地址要到**翻译之后**才存在, 若缓存按物理地址索引 (PIPT), 必须**先查 TLB 再查 cache** (串行); 若 cache 按虚拟地址索引 (VIPT), 两者可并行, 但要处理同一物理页多个虚拟地址的**同义 (synonym)** 问题. 考试只问 TLB 时, 答案就是 VPN.
6. **页表在内存 vs TLB 在 MMU**: 页表是**权威数据结构**, 在物理内存里 (本身也占帧, 也可能被换出); TLB 是 MMU 里的**硬件缓存**, 掉电/切换即失. 因此「改页表」不等于「改 TLB」, 必须显式 invalidate.
7. **TLB miss 计数 vs 硬件定时器 (2021 Q1(4))**: 用「累计 $k$ 次 TLB miss 就中断」代替定时器**不成立**. 理由: TLB miss 的**频率由程序访存模式决定, 与流逝时间无关** — 一个紧循环即使跑很久也可能一次 miss 都没有 (数据全在 TLB 里), 于是 OS **永远拿不回 CPU**, 抢占与保护失效; 反之随机访存的进程会触发中断风暴. 定时器必须是**独立于被调度者行为**的时钟源.
8. **全相联 vs 组相联**: 全相联无组冲突、命中率最高, 但比较器 $\Theta(n)$; 组相联只比 $w$ 路, 省面积也省 tag 位, 代价是同组活跃页超过 $w$ 会互相踢出. 考试若给「64 项 4 路」, 记得 tag 要扣 4 位组索引.

### 3.3 常见错误

1. **拼物理地址时忘了左移**: $\mathrm{PA}=\text{PFN}\times2^{d}+\text{offset}$; 直接拿 offset 与 PFN 相加 (位段重叠) 就错. 正确写法是 `(PFN << d) | offset`.
2. **算 PTE 宽度忘加控制位**: 题面「每项 32 位, 其中 8 位控制」时帧号只有 $32-8=24$ 位; 反过来若只给帧号位就忘了取到 2 的幂字节 (38 位 → **8 B**, 不是 5 B).
3. **级数只除不加**: $\lceil \text{VPN}/k\rceil$, 32/14 是 **3** 级不是 2 级; 且**余数放最高级** (4+14+14+16), 放最低级就错.
4. **TLB 项漏控制位 / 漏 ASID**: 只写 VPN + PFN; 题面给了 present/dirty/权限就都要加, 给了 ASID 再加.
5. **以为 TLB 命中就一定能访问**: 命中后还要查**保护位**, 不许可就 protection fault; 命中只解决「地址怎么翻译」, 不解决「准不准访问」.
6. **算多级页表空间只数最底层**: 每一级目录**也各占一页** (IA-32e 四级 = 4 个 4 KiB 帧起步); 两级方案里页目录那一页不能漏.
7. **用 VA 位数去减 offset 得 PFN**: PFN 位宽 $=m-d$ (物理地址位), VPN 位宽 $=n-d$; 两者混用会把页大小算成天文数字.
8. **把 PTE 总宽当帧号宽**: 先减控制位再算 $d=m-(w-c)$; 别拿 $w$ 直接减 $d$.
9. **认为多级页表无条件省内存**: 全有效时多一页; 要先说「稀疏」.
10. **改 PTE 不失效 TLB**: 旧映射继续生效, 页表作为权威被架空 (换出页后仍能读写, 属严重 bug).
11. **切进程只改 PTBR 不 flush 又无 ASID**: 跨进程误命中, 隔离被破坏.
12. **无 TLB 时按 $L$ 次算访存**: 是 $L+1$ 次 (最后那次取数据); 2021 Q4(d) 的 80 ns 若只乘 4 得 320 ns 就漏了取数据.
13. **把 TLB 的 valid 与 PTE 的 valid 混为一谈**: 前者「这项有翻译吗」, 后者「这页分配给进程了吗」; 后者为 0 通常要杀进程.
14. **页表大小与物理内存挂钩**: 线性页表大小只由 VA 位数、页大小、项宽决定.

---

## 4. 真题接口

### 4.1 映射表

| 年份 / 题 | 问什么 | 本手册 |
|---|---|---|
| 2023 Q4(a) | PTE 32 位含 8 位控制, PA 40 位 → 页大小、级数、切分 | §4.2 例 A(1), §0.3 ②①③④⑤ |
| 2023 Q4(b) | TLB 项宽度 (全相联) | §4.2 例 A(2), §2.2, ⑦ |
| 2021 Q4(a) | 4 KiB 页, 单级页表占几页 | §4.2 例 B(1), ⑥ |
| 2021 Q4(b) | 1 GiB 页, 单级页表占几页 | §4.2 例 B(2), §2.5 |
| 2021 Q4(c) | 256 KiB 页, 多级级数与切分 | §4.2 例 B(3), ④⑤ |
| 2021 Q4(d) | 无 TLB 四级, 每次 80 ns | §4.2 例 B(4), §2.2 表 |
| 2021 Q4(e) | 有 TLB, 取翻译 5 ns | §4.2 例 B(5), §2.9 |
| 2021 Q1(4) | 用 TLB miss 次数当定时器可行否 | §3.2 第 7 条 (答: 不可行) |
| 2023 Q1 型 | TLB miss 后执行哪条指令 | §2.2 第 5 点 |
| 讲义 §10 / Final 常客 | 切进程 flush vs ASID | §2.3 |

### 4.2 3 分钟答题模板

**作答顺序 (照抄这六行, 再代数)**

```text
(1) d = log2(page size)
(2) e = (m - d) + c   ->  round up to power-of-2 BYTES
(3) VPN = n - d
(4) k = log2(2^d / e);  L = ceil(VPN / k);  top = VPN - (L-1)*k
(5) linear table = 2^VPN * e;  multi-level = (allocated pages) * 2^d
(6) TLB entry = VPN + PFN + c  (+ASID)
```

**例 A: 2023 Q4 (15 分) — 现场算**

*题*: 48 位 VA, 32 位 PTE (其中 8 位控制), PA 40 位, 项按 4 B 存放, 每级索引表恰占一页.

1. 帧号位 $=32-8=24$;
2. $d=40-24=16$ ⇒ 页大小 $2^{16}=64$ KiB;
3. VPN $=48-16=32$;
4. 每页项数 $2^{16}/4=2^{14}$ ⇒ $k=14$;
5. $L=\lceil32/14\rceil=3$; 顶层 $=32-2\times14=4$;
6. 切分 **4 | 14 | 14 | 16** ($=48$ ✓); 底层两级各 $2^{14}$ 项 $\times4$ B $=64$ KiB $=$ 一页 ✓, 顶层 4 项 $\times4$ B $=16$ B $\le$ 一页 ✓;
7. 若硬用单级: $2^{32}\times4$ B $=16$ GiB/进程 (答题时用来佐证「必须分级」).

*题 (b)*: 全相联 TLB, 一项至少几位?

$$
\underbrace{32}_{\text{VPN 标签}}+\underbrace{24}_{\text{PFN}}+\underbrace{8}_{\text{控制位}}=64\ \text{位}
$$

- 一句话理由: 没有控制位, 命中后仍不知道能不能访问、要不要写回, 所以控制位必须随翻译一起缓存; 题面没给 ASID 就不计.

**例 B: 2021 Q4 (17 分) — 现场算**

*题*: 52 位 VA, 40 位 PA, 页大小可选 4 KiB / 32 KiB / 256 KiB / 1 GiB; 每项 = 帧号 + 10 位控制; 项宽取 2 的幂字节.

1. **(a) 4 KiB 页**: $d=12$, 帧号 $=28$, 项 $=38$ 位 → $\lceil38/8\rceil=5$ 字节 → 取 **8 B**; VPN $=40$; 单级表 $=2^{40}\times8$ B $=2^{43}$ B $=8$ TiB; 折成 4 KiB 页: $2^{43}/2^{12}=2^{31}$ 页 $\approx2.15\times10^{9}$ 页.
2. **(b) 1 GiB 页**: $d=30$, 帧号 $=10$, 项 $=20$ 位 → 3 字节 → 取 **4 B**; VPN $=22$; 表 $=2^{22}\times4$ B $=16$ MiB $<1$ GiB, 即 $2^{24}/2^{30}=1/64$ 页 — **不到一页** (若题目要求整数页数, 写「占 **1 页**」; 16 MiB 装得进一个 1 GiB 页).
3. **(c) 256 KiB 页, 多级**: $d=18$, 帧号 $=22$, 项 $=32$ 位 $=4$ B; 每页项数 $2^{18}/2^{2}=2^{16}$ ⇒ $k=16$; VPN $=52-18=34$; $L=\lceil34/16\rceil=3$; 顶层 $=34-2\times16=2$; 切分 **2 | 16 | 16 | 18**.
4. **(d) 无 TLB, 四级, 80 ns**: $L+1=5$ 次访存 ⇒ $5\times80=400$ ns.
5. **(e) 有 TLB, 翻译 5 ns**: 命中 $5+80=85$ ns; miss $5+4\times80+80=405$ ns. 若题目要期望值, 写 $\mathrm{AMAT}=5+80+(1-h)\times4\times80$ 并注明 $h$ 未知.

> **两个例子的对比 (一句话结论)**: 页大小从 $2^{12}$ 增到 $2^{30}$, 页表从 8 TiB 掉到 16 MiB — 页表大小与页大小**成反比** ($2^{n-d}e$); 但 1 GiB 页的内部碎片也线性增长, 所以真实系统用**多级 + 大页混搭**.

### 4.3 英文答题句式

1. *On a TLB hit, the MMU finds a matching tag (and ASID) by comparing the VPN against all entries in parallel, forms the physical address as `PFN << offset_bits | offset`, and needs only **one** memory access to fetch the data.*
2. *On a TLB miss the MMU walks the page table level by level — reading a PDE at each level and finally the PTE — then fills the TLB and **re-executes the same instruction**, because that instruction never completed; this costs $L+1$ memory accesses for an $L$-level table.*
3. *With a 32-bit VPN and 14 bits per level we need $\lceil 32/14\rceil = 3$ levels; the remainder $32-2\times14=4$ bits goes to the **top** level, giving the split 4 | 14 | 14 | 16.*
4. *A TLB entry must hold the **VPN tag**, the **PFN**, and the **control bits** (valid, protection, dirty, and optionally an ASID); here $32+24+8=64$ bits.*
5. *With hit rate $h$, TLB lookup time $t_T$, memory access time $t_M$ and $L$ levels, $\mathrm{AMAT}=t_T+t_M+(1-h)\,L\,t_M$; for $t_T=5$ ns, $t_M=80$ ns, $L=4$ a hit costs 85 ns and a miss 405 ns.*
6. *Multi-level paging saves memory because an entire page-table page whose PTEs are all invalid is **never allocated**; the saving comes from unused subtrees, not from narrower entries — if every PTE were valid it would need one extra page for the top-level directory.*
7. *Because each level's table must fit in exactly one page, the number of index bits per level is $k=\log_2(\text{page size}/\text{entry size})$; using more than $k$ bits would make that level span more than one page.*
8. *On a context switch, either flush the TLB or tag each entry with an ASID; without either, an entry left by the previous process could be hit by the new one and translate to a page it does not own.*
9. *An inverted page table is indexed by the physical frame number, so its size is about (physical memory / page size) entries and is independent of the virtual address width and the number of processes; lookups require hashing with collision chaining.*
