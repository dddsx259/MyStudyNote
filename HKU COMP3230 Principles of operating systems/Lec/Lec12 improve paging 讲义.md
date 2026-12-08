# Mechanism – Paging: TLB & Hierarchical Tables: 加速与缩小页表

- **来源**: `Lec/Lec12 improve paging.pdf` (24 页)
- **课程**: COMP3230B Principles of Operating Systems
- **学习成果**: ILO 2b
- **必读**: OSTEP Ch.19 TLBs; Ch.20 Smaller Tables
- **对齐阅读讲义**: `OSTEP 19 tlbs 讲义.md`; `OSTEP 20 smaller tables 讲义.md`

> 承接 Lec11: 线性页表导致「每次访存约两次内存访问」且页表巨大. 本讲用 **快表 (Translation Lookaside Buffer, TLB)** 加速翻译, 用 **多级页表 (multi-level / hierarchical page tables)** 与 **倒排页表 (inverted page table)** 降低页表内存. **2023 Final Q4** 核心: 由 PTE 位数推页大小, 切分 VPN, 算 TLB 项宽. 术语首次标英文.

---

## 0. 一页速览

| 主题 | 要点 |
|---|---|
| TLB | MMU 内高速缓存 VPN→PFN; hit 则一次数据访存; miss 再查页表 |
| 局部性 | 时间局部性 + 空间局部性 → 小 TLB 仍有效 |
| Context switch | flush TLB, 或用 ASID 共享不刷 |
| 换项 | TLB 满时常用 LRU 类替换 |
| 多级页表 | 切成页大小的页表页; 无效整页不分配; 目录指出位置 |
| 时间-空间权衡 | TLB miss 时多级需多次额外访存 |
| x86 两级 / IA-32e 四级 | $10{+}10{+}12$ 或 $9{+}9{+}9{+}9{+}12$ |
| 倒排页表 | 按 PFN 索引; 哈希加速 VPN 查找 |

---

## 1. TLB: 让翻译更快 (p.5–9)

### 1.1 动机与局部性

**翻译后备缓冲器 / 快表 (Translation Lookaside Buffer, TLB)**: MMU 中的高速缓存, 存放最近/常用的 VPN→PFN 映射.

即使 TLB 较小仍常有好性能, 因为:

- **时间局部性 (temporal locality)**: 刚访问的项很快再访问
- **空间局部性 (spatial locality)**: 访问地址 $x$ 后, 附近地址也常被访问 (同页内多次 hit)

### 1.2 硬件管理 TLB 的流程 (p.6)

1. 访问某 VA → MMU 取 VPN
2. **查 TLB**
   - **TLB hit**: 直接得 PFN → 拼 offset → **一次**物理访存取数据
   - **TLB miss**: 访问进程页表得 PFN → 更新 TLB → 再访数据 (**额外**内存访问)

Final 相关: **TLB miss 后通常重执行同一条指令** (缺翻译时该指令未完成), 与「syscall 后执行下一条」不同.

### 1.3 相联存储器 (p.7)

TLB 是 **按内容寻址的相联存储器 (content-addressed associative memory)**: 用目标 VPN 作 key, 与所有项的 VPN 字段 **并行比较**. 命中则取出对应 PFN. 任意映射可放在 TLB 任意槽位 (全相联; 实际也可组相联).

### 1.4 多进程与替换 (p.8–9)

映射只对当前进程有意义:

| 方案 | 做法 |
|---|---|
| 不共享 | context switch 时 **flush / invalidate** 整个 TLB → 新进程刚切入会有一批 miss |
| 共享 | TLB 项加 **地址空间标识 (Address Space Identifier, ASID)**; MMU 只认当前进程的项, 可不整表清空 |

TLB 典型容量: 32 / 64 / 128 项 — 做大很贵.

Miss 且满时需替换: 常用 **最近最少使用 (least-recently-used, LRU)** 类策略 (细节见页替换章节).

---

## 2. 缩小页表占用 (p.10–11)

线性页表回顾: 32-bit, 4 KiB 页, PTE 4B → $2^{20}\times 4 = 4$ MiB / 进程.

单纯加大页 (如 16 KiB): VPN 位数减少 → 页表变小 (例: $2^{18}\times 4=1$ MiB), 但:

- **内部碎片** 风险升高
- 缺页时装入更久

更好目标: 不是压缩「逻辑页表概念大小」, 而是 **少为无效 PTE 分配物理内存**. 许多 VA 区域根本未用.

**Crux**: 能否只把页表的一部分放进物理内存?

---

## 3. 多级页表 (p.12–14)

### 3.1 想法

把整张线性页表切成多个 **页大小的页表页 (page-sized units)**. 若某一页表页内 PTE 全无效 → **不分配**该页帧. 各小页表可 **不连续** 存放.

需要知道:

1. 某页表页是否有效?
2. 有效页表页的物理位置?

### 3.2 页目录 (page directory)

**页目录表 (page directory table)**:

- 每个目录项 (PDE) 对应一个小页表
- 含 **valid 位** + 该小页表所在 **PFN**
- 若线性页表切成 $n$ 个小页表, 目录有 $n$ 项

### 3.3 性能代价 (时间-空间权衡)

- **TLB hit**: 与以前相同 (仍一次数据访存)
- **TLB miss** (两级): 需 **两次额外** 内存访问 — 先读目录找小页表, 再读 PTE — 然后才访问数据

每加一级目录, miss 路径多一次间接访存.

---

## 4. 例子: 32-bit 两级页表 (p.15)

设定 (经典 x86 风格):

- 页大小 $2^{12}=4$ KiB → offset **12 bits**
- 线性 PTE 数 $2^{32}/2^{12}=2^{20}$
- 每 PTE 4B → 每帧可存 $2^{12}/4=2^{10}$ 个 PTE
- 小页表个数 $2^{20}/2^{10}=2^{10}$ → 目录 $2^{10}$ 个 PDE
- **页目录基址寄存器 (Page Directory Base Register, PDBR)** 指向目录

VA 切分:

$$
\underbrace{10\ \text{bits}}_{\text{page directory index}}\;
\underbrace{10\ \text{bits}}_{\text{page table index}}\;
\underbrace{12\ \text{bits}}_{\text{offset}}
$$

**推导要点 (Final Q4 同类)**:

1. 由页大小得 offset 位数 $d=\log_2(\text{page size})$
2. 由每帧字节数 / PTE 大小得每级索引位数 (常使「一级表正好一页」)
3. 剩余 VPN 位按级切开

---

## 5. 更多级: IA-32e / 48-bit VA (p.16–21)

设定:

- 可寻址 **48-bit** 进程虚拟地址空间
- 每表项 **8 bytes** (物理地址更宽)
- 仍用 4 KiB 页 → offset = 12 bits
- VPN = $48-12=36$ bits → $2^{36}$ 个虚页

每帧可存 PTE 数: $2^{12}/2^{3}=2^{9}=512$.

逐级抬升 (课件推导):

| 步骤 | 计算 | 结果 |
|---|---|---|
| 叶级小页表数 | $2^{36}/2^{9}=2^{27}$ | 需 $2^{27}$ 个「目录」项才能索引全部叶表 |
| 存这些 PDE 要多少页 | $2^{27}/2^{9}=2^{18}$ | 目录本身也太大 → 再加一级 |
| 再上一级 | $2^{18}/2^{9}=2^{9}$ | 顶层 $2^{9}$ 项, **刚好一页** |

最终 VA 切分 (4 级页表 + offset):

$$
9 + 9 + 9 + 9 + 12 = 48
$$

顶层目录的物理地址存在 PDBR.

**证明思路 (级数下界)**: 若每级一页最多 $2^{k}$ 项 ($k=9$ 当 PTE=8B, 页=4KiB), 要覆盖 $2^{v}$ 个 VPN ($v=36$), 需要级数 $L$ 满足 $L\cdot k \ge v$, 即 $L \ge \lceil v/k\rceil=4$. 与课件一致.

---

## 6. 倒排页表 (p.22–23)

64-bit 下即使多级, 每进程页表仍可能很重; 且物理内存通常 ≪ 虚拟空间.

**倒排页表 (inverted page table)**:

- 「倒排」相对传统: 传统按 **VPN** 索引; 倒排按 **PFN** 索引
- 表项数 ≈ **物理页框数** (全局一张或按设计共享), 而非每进程 $2^{\text{VPN bits}}$ 项

查找问题: 给定 VPN, 如何在按 PFN 排的表里找映射?

- 用 **哈希 (hash)** 把 VPN 映到候选槽
- **冲突**: 多 VPN 同哈希 → 链表串联
- 例: IBM PowerPC; Intel IA-64 (Itanium)

---

## 7. 小结 (p.24)

- 小而快的 TLB 缓存翻译 → 大幅提升分页性能
- 页表切页 + 只为有效部分分配物理页 → 显著省内存
- 多级代价: 每多一级, TLB miss 路径多一次内存间接

---

## 附录: Final Q4 速算模板

已知: 物理地址位数 / PTE 中 PFN 位数 / 控制位 → 推页大小; 再由 VA 位数切 VPN; 若多级且每级一页, 用「页大小 / PTE 大小」得每级 index 位数.

**TLB 项宽度 (概念)**: 至少含 VPN (或 tag) + PFN + 控制位 (valid, ASID, 保护等). 具体位数按题目给定字段相加.
