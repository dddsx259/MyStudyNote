# Part08 文件与文件系统 题解思路

> 生成: final-review skill | 课程: COMP3230 | 单元: Part08 (Lec14) | 源: `final-review/Part08 文件与文件系统 知识点.md`; `final-review/PP02 2023-12-13 Final 中文解析.md` §7; `final-review/PP01 2021-12-15 Final 中文解析.md` §6; `assignment/PS03 problem set 3 解答.md` §3; `题集/题集13 files directories.md`
> 最后更新: 2026-12-07
> 覆盖: 技巧 / 题型 A1–A6 (每个配一道完整例题) + 证明 P1–P2; 附录 A 逐题索引 (PS03 Q3, 2021 Q6, 2023 Q7, 题集13 P1–P10 与练习 1–11); 附录 B 技巧覆盖表

**编号约定**: `A{k}` = 一个可迁移技巧 / 题型条目, 每条 = 识别信号 + 做法 + **恰好一道完整例题** + 变体; `P{k}` = 证明 archetype. `D{n}` / `T{n}` 一律指 `Part08 文件与文件系统 知识点.md` 的同号条目 (本文不重述定义, 只做「怎么下笔」). 同一技巧只详写一次, 同型题全部进 `变体`.

## 0. 使用方法

- 先扫 `A{k}` 的「识别信号」, 确认这题属于哪一族; 再照「做法」的固定顺序下笔; 最后用「变体」确认自己认得出换了皮的同型题.
- 本 Part 的题只有三件事要算: **结构占几块 / 一次操作碰几个盘上块 / 这些块在不在内存**. 所有 6 个 A 都是这三件事的组合, 差别只在「问的是空间还是 I/O」.
- 计算题一律**先写口径再代数**: 单位用二进制 (KiB/GiB/TiB $=2^{10/30/40}$)、容量算块数不扣元数据、`L` 不含根含目标、同块修改合并. 口径写对, 即使算错也拿步骤分.
- 简答 / 判断题先给结论, 再给理由, 最后补一句边界 (如「若 FAT 常驻内存则差距缩小」).
- **与知识点互查**: A1 ↔ D17/D21 + T7/T8; A2 ↔ D21 + T9; A3 ↔ D12/D13 + T11/T12; A4 ↔ D16/D18 + T1/T2/T13; A5 ↔ D10 + T3/T6; A6 ↔ D25/D26 + T14/T15; P1 ↔ D25 + T14; P2 ↔ T7.

### 0.1 四条口径 (每题下笔前先写)

1. **单位用二进制**: $1$ KiB $=2^{10}$, $1$ GiB $=2^{30}$, $1$ TiB $=2^{40}$ B; 4 KiB $=2^{12}$ B. 「1 TiB $=10^{12}$ B」是错的 (那是 1 TB), 一错后面全错.
2. **容量算块数不扣元数据**: $N=S/B$ (2023 卷口径). 若要扣, 必须解不动点 $T=D+\text{meta}(D)$ 并**显式声明**.
3. **$L$ = 路径分量数**: 不含根 `/`, 含目标文件. 目标尚不存在时最后一次「目标 inode」读不到 ⇒ $2L$.
4. **I/O 计数**: 写 = 改了哪几个**盘上块** (同块合并); 读 = 碰了几个**不在内存**的块; 数据块默认**不擦不读**.
5. **简答先结论后理由**, 再补一句前提 (clean start / FAT 是否常驻 / 是否 fast symlink).

### 0.2 常数速查

| 量 | 值 | 出现场合 |
|---|---|---|
| $2^{24}$ | $16\,777\,216$ | 64 GiB / 4 KiB 的块数 |
| $2^{14}$ | $16\,384$ | 该卷 FAT 块数 (32 位项) |
| $2^{9}$ | $512$ | 该卷 bitmap 块数 |
| $2^{28}$ | $268\,435\,456$ | 1 TiB / 4 KiB 的块数 |
| $32\,768=8\times4096$ | — | 一个 4 KiB 位图块覆盖的块数 |
| $1024=4096/4$ | — | 一个 FAT 块 / 间接块放的指针数 |
| $1\,074\,791\,436$ | $12+1024+1024^2+1024^3$ | 12 直接 + 三级间接的最大块数 |
| $201$ | $2\times100+1$ | $L=100$ 的 `open` 读次数 |

## 1. 技巧与题型 (每个技巧一道完整例题)

本 Part 的题只有三类: **空间** (结构占几块)、**I/O** (一次操作碰几个盘上块)、**比较/判据** (谁快、保证什么). A1–A2 是空间与 I/O 的算术核心, A3–A5 是「路径 + 索引 + 缓存」的组合题, A6 是纯文字判据. 每题的「**口径**」永远先写在解答第一行.

### A1. FAT 与 bitmap 的块数 (sizing the FAT and the block bitmap)

- **识别信号**: 题面给「卷容量 + 块大小 + 表项宽度 (32 位 / 4 B)」, 问「分配表 / 位图占多少个磁盘块」; 或反过来给「表占多少块」问容量上限. 关键词: *tabular allocation*, *block allocation table*, *data block bitmap*, *how many disk blocks*.
- **技巧要点**: 一切从 $N=S/B$ 出发. FAT **每数据块一项** (末块存 EOC, 不是每文件一项) ⇒ 表字节 $=Ne$; bitmap **每块 1 位** ⇒ 位数 $=N$. 两者都要「字节 → 块」再**上取整**. 收尾用 $8e:1$ 互查.
- **做法**:
  1. **统一单位到 2 的幂**: $1$ KiB $=2^{10}$, $1$ GiB $=2^{30}$, $1$ TiB $=2^{40}$; 4 KiB $=2^{12}$ B.
  2. **算块数**: $N=S/B$.
  3. **FAT**: 项数 $=N$ ⇒ 字节 $Ne$ ⇒ 块数 $\left\lceil \dfrac{Ne}{B}\right\rceil$; 若题给**位宽** $w$ (bit) 则 $\left\lceil \dfrac{Nw}{8B}\right\rceil$.
  4. **bitmap**: 位 $=N$ ⇒ 字节 $\lceil N/8\rceil$ ⇒ 块 $\left\lceil \dfrac{N}{8B}\right\rceil$.
  5. **互查**: FAT 块 : bitmap 块 $=8e:1$ ($e$ 为项字节数); 32 位项 ⇒ **32 : 1**.
  6. **若问 inode 表**: 用 inode 数 $M_I$ 而不是 $N$: $\lceil M_I s/B\rceil$, 且 inode 位图位数 $=M_I$.
- **完整例题** (`2023 Final Q7(a)(b)`; 英文题面按 PP02 §7.1 的中文翻译回译, 数字与条件与卷面一致):

  - **题目** (原文): *Consider a 64 GiB USB flash drive that uses a tabular allocation scheme (i.e. a FAT) to manage its storage space. Assume that the disk block size is 4 KiB and that each entry of the block allocation table holds a 32-bit disk block pointer. [Note: $1\text{ KiB}=2^{10}$ bytes, $1\text{ GiB}=2^{30}$ bytes.]*
    *(a) (6 marks) How many disk blocks are needed to store the block allocation table?*
    *(b) (4 marks) Suppose the file system uses a data block bitmap to manage free space. How many disk blocks are needed to store this bitmap?*
  - **中文翻译**: 一个 **64 GiB** 的 U 盘用**表格分配 (即 FAT)** 管理空间; 磁盘块 **4 KiB**; 分配表每项是一个 **32 位**块指针. (a) 存放该分配表要多少磁盘块? (b) 若用**数据块位图**管理空闲空间, 该位图要多少磁盘块?
  - **解析**:
    **第 0 步 (两小问共用)**: 容量 $=64\times 2^{30}=2^{36}$ B, 块 $=4$ KiB $=2^{12}$ B,
    $$N=\frac{2^{36}}{2^{12}}=2^{24}=16\,777\,216\ \text{块}.$$
    口径: 题面只给「容量 ÷ 块大小」, **不扣**元数据自身占的块 (2023 卷口径).

    **(a) FAT 占块数**

    | 步骤 | 量 | 计算 | 结果 |
    |---|---|---|---|
    | 1 | 表项数 | FAT 每**数据块**一项 | $N=2^{24}$ 项 |
    | 2 | 表字节数 | $N\times e=2^{24}\times4$ | $2^{26}$ B $=64$ MiB |
    | 3 | 表占块数 | $2^{26}/2^{12}$ | $2^{14}$ |
    | 4 | 十进制 | $2^{14}$ | **16 384 块** |

    $$\text{FAT size}=N e=2^{24}\cdot 2^{2}=2^{26}\ \text{B}=64\ \text{MiB}\;\Longrightarrow\;\frac{2^{26}}{2^{12}}=2^{14}=\boxed{16\,384\ \text{块}}$$

    **(b) bitmap 占块数**

    | 步骤 | 量 | 计算 | 结果 |
    |---|---|---|---|
    | 1 | 位数 | 每块 1 位 | $2^{24}$ 位 |
    | 2 | 字节数 | $2^{24}/8$ | $2^{21}$ B $=2$ MiB |
    | 3 | 块数 | $2^{21}/2^{12}$ | $2^{9}$ |
    | 4 | 十进制 | $2^{9}$ | **512 块** |

    $$\text{bitmap size}=\frac{2^{24}}{8}=2^{21}\ \text{B}=2\ \text{MiB}\;\Longrightarrow\;\frac{2^{21}}{2^{12}}=2^{9}=\boxed{512\ \text{块}}$$

    **互查**: $\dfrac{16\,384}{512}=32=8\times4=8e$ ✓ — 同一个 $N$ 下 FAT 是 bitmap 的 $8e$ 倍, 因为一项 32 位而一格 1 位. 两问都是**整除**, 上取整不改变结果 (要写一句「恰好整块, 否则不足一块按一块计」).

  - **为什么用这个技巧**: 两问只差「每块几项 / 每块几位」这一步, 其余全是**同一个 $N$**. 先把 $N$ 写成 2 的幂再做除法, 既不会算错数量级, 又能顺手用 $32:1$ 自查 — 这是本类题唯一的失分点集中处.
- **变体**:
  - `2023 Q7` 换容量: $1$ TiB $\Rightarrow N=2^{28}$, FAT $=2^{30}$ B $=1$ GiB $=262\,144$ 块, bitmap $=32$ MiB $=8\,192$ 块 ($32:1$ 仍成立).
  - `2023 Q7` 换容量: $32$ GiB $\Rightarrow N=2^{23}$, FAT $=8\,192$ 块, bitmap $=256$ 块.
  - `题集13 练习 5(a)`: $16$ GiB / 4 KiB / 4 B $\Rightarrow N=2^{22}$, FAT $=4\,096$ 块, bitmap $=128$ 块.
  - `题集13 练习 4`: 同一题在 1 TiB 下再算一遍, 并追问「FAT 是否可行」(表 $1$ GiB, 必须常驻内存才高效).
  - `题集13 P8`: 改问「FAT 项至少几位」$\Rightarrow \lceil\log_2(N+s)\rceil$; FAT12 只能寻址 $2^{12}$ 块 ⇒ 4 KiB 簇时上限 $16$ MiB.
  - `题集13 P6/P7`: 要求**写出上取整的证明** (见 P2 与本条例题第 4 步).
  - `PS03 Q3(a)(c)(d)`: 换成 inode 表与两张位图 — 数值用 $D$ 而不用 $N$ (见 A4 变体).
  - 题给位宽而非字节: 用 $\lceil Nw/(8B)\rceil$, 例 $w=12$ 时 FAT12 的 $N=2^{24}$ 根本寻址不了 (块号溢出).
- **变体速查** (同一套公式, 换数字):

  | 卷容量 / 块大小 | $N=S/B$ | FAT 块 (32 位项) | bitmap 块 | 互查 |
  |---|---|---|---|---|
  | 16 GiB / 4 KiB | $2^{22}$ | $4\,096$ | $128$ | $32:1$ |
  | 32 GiB / 4 KiB | $2^{23}$ | $8\,192$ | $256$ | $32:1$ |
  | 64 GiB / 4 KiB | $2^{24}$ | $16\,384$ | $512$ | $32:1$ |
  | 1 TiB / 4 KiB | $2^{28}$ | $262\,144$ | $8\,192$ | $32:1$ |
  | 16 GiB / 1 KiB | $2^{24}$ | $65\,536$ | $2\,048$ | $32:1$ |

  注意第 5 行: 容量与块大小同比缩小 4 倍 ⇒ $N$ 仍是 $2^{24}$, 但表项数与块数不变而块更小 ⇒ FAT **块数**变大 4 倍 ($2^{26}/2^{10}=2^{16}$). 做题先算 $N$, 再决定「除以哪个 $B$」.

- **变体速查 2** (`PS03 Q3` 的六问一条链, 1 TiB / 4 KiB / 256 B inode / 一块一 inode):

  | 小问 | 式子 | 结果 |
  |---|---|---|
  | (a) 总块数 | $2^{40}/2^{12}$ | $T=2^{28}=268\,435\,456$ |
  | (b) inode 表 | $\lceil D\cdot 256/4096\rceil=D/16$ | $D/16$ 块 |
  | (c) inode bitmap | $D$ 位 $/(8\times4096)$ | $D/32\,768$ 块 |
  | (d) data bitmap | 数据块数 $=D$ ⇒ 同上 | $D/32\,768$ 块 |
  | (e) 元数据合计 | $D/16+2D/32\,768$ | $1025D/16\,384$ 块 |
  | (f) 占比 | $D=T$ 或自洽解 | $6.26\%$ 或 $5.89\%$ |

  (b)–(d) 全部用 **$D$** 而不是 $T$: 位图的位数由「被描述的对象个数」决定 (inode 位图数 inode, 数据位图数数据块), 两者只在「一块一 inode」的题设下恰好相等.

- **易错**: ① FAT 块数**下取整** (必须 $\lceil\cdot\rceil$); ② bitmap 忘除 8 (位 → 字节); ③ 把 FAT 算成「每文件一项」⇒ 与卷大小脱钩; ④ 先把元数据块从 $N$ 里扣掉 (2023 口径**不扣**; 要扣须解不动点并声明); ⑤ 把 64 GiB 当 $64\times10^{9}$ B; ⑥ 用 $N$ 去算 inode 位图 (应用 $M_I$); ⑦ 算出 $16\,384$ 却答「$64$ MiB 块」这类单位混搭.
- **评分点** (`2023 Q7`): (a) 6 分 = $N=2^{24}$ (2) + 表大小 $2^{26}$ B (2) + 16 384 块 (2); (b) 4 分 = 位/字节换算 (2) + 512 块 (2).
- **卷面写法 (英文)**: *A tabular allocation scheme keeps one entry per data block, so the table holds $N=S/B$ entries of $e$ bytes each, i.e. $\lceil Ne/B\rceil$ blocks. A bitmap needs one bit per block, i.e. $\lceil N/(8B)\rceil$ blocks — exactly $8e$ times smaller, which is 32 times for 32-bit entries.*
- **关联**: Part08 知识点 §1 D17 (位图)、D21 (FAT); §2 T7 (空间代价)、T8 (覆盖能力); §3 必背表第 1–4 行.

### A2. 删除 / 修改块的磁盘 I/O 次数 (I/O count for deleting or updating a block)

- **识别信号**: 「删掉文件的第 $k$ 块 / 改某一块的指针, 几次磁盘读、几次写」; 题面必给两个前提: **哪些元数据已在内存**、**更新后是否推回磁盘**. 关键词: *removes the 99th block*, *how many disk I/Os (reads and writes)*.
- **技巧要点**: **写次数 = 改了哪几个「盘上块」** (同一块内多处修改合并成 1 次); **读次数 = 碰了几个「不在内存」的块**. 数据块默认**不擦不读** — 「从文件里摘掉」是纯元数据操作.
- **做法**:
  1. 列出**必须改的结构**: FAT 两项 (前驱的 next、被删项标 FREE) / 位图一位 / FCB 长度; 若是索引分配则是 inode (或间接块) 里的一项.
  2. **判断同块**: 用「每块装几项」$K=\lfloor B/e\rfloor$ 算 $\lfloor i/K\rfloor$, 相同即同块 ⇒ 合并 1 写.
  3. **判断在内存**: 在内存 ⇒ 该结构的**读**记 0, 但**写**仍要落盘.
  4. **数据块**: 只摘链不擦除 ⇒ 0 读 0 写 (题目要求擦除才 +1 写).
  5. **画表**: 步骤 | 改什么 | 落在哪个盘上块 | 在内存? | 读 | 写; 最后一行求和.
  6. **校验**: 写次数应等于表里**不同盘上块**的个数.
- **完整例题** (`2023 Final Q7(c)`):

  - **题目** (原文): *(c) (5 marks) Consider a program that has opened a file containing 200 data blocks. Assume that the block allocation table, the data block bitmap and the file control block (FCB) of the file have all been loaded into memory. How many disk I/Os (reads and writes) are generated when the system removes the 99th block from this file? Assume that the system pushes the updated metadata to disk after updating it.*
  - **中文翻译**: 程序打开了一个含 **200 个数据块**的文件. 分配表 (FAT)、数据块位图与该文件的 **FCB 均已装入内存**. 系统从该文件**删除第 99 个块**时产生多少次磁盘 I/O (读与写)? 假定更新元数据后把更新推送到磁盘.
  - **解析**:
    **口径 (先写)**: 元数据在内存 ⇒ 读 = 0; 「推送到磁盘」⇒ 每个被改的**盘上块**写 1 次; 同一块内多处修改**合并**; 数据块内容不必擦除.

    | 步骤 | 改什么 | 落在哪个盘上块 | 在内存? | 读 | 写 |
    |---|---|---|---|---|---|
    | 1 | FAT: 第 98 项 next 由 99 改 100; 第 99 项标 FREE | FAT block $\lfloor 98/1024\rfloor=\lfloor 99/1024\rfloor=0$ | 是 | 0 | **1** |
    | 2 | 数据块位图: 第 99 位清 0 | bitmap block $\lfloor 99/32\,768\rfloor=0$ | 是 | 0 | **1** |
    | 3 | FCB: 文件长度 $200\to199$ (块数同步) | FCB 所在块 | 是 | 0 | **1** |
    | 4 | 数据块本身: 只摘链 | 不碰 | — | 0 | 0 |
    | 合计 | | **3 个不同盘上块** | | **0** | **3** |

    **逐步理由**: (1) FAT 每块放 $4096/4=1024$ 项, 第 98 与第 99 项都 $<1024$, 同属 FAT 块 0, 因此**两处修改只算 1 次写** —— 这是本题唯一的「陷阱」; 且**必须两处都改**: 只改前驱会留下悬空链, 只清第 99 项会泄漏块. (2) 一个位图块管 $8\times4096=32\,768$ 块, 第 99 位在 bitmap 块 0 ⇒ 1 写. (3) FCB 在内存, 改完必须落盘 ⇒ 1 写. (4) 摘块不等擦除 ⇒ 数据块 0 读 0 写.

    $$\boxed{3\ \text{次磁盘写},\ 0\ \text{次读 (合计 3 次 I/O)}}$$

  - **为什么用这个技巧**: 判分单位是「盘上块」而不是「字段」也不是「结构」. 把所有修改先落到「哪个块」这一列, 同块自动合并, 跨块自动分开, 元数据在不在内存只需看「读」这一列 — 表一画, 三种变体 (同块 / 跨块 / 不在内存) 都能机械地得出.
- **变体**:
  - **跨 FAT 块**: 删第 1024 块时 $\lfloor1023/1024\rfloor=0\ne\lfloor1024/1024\rfloor=1$ ⇒ FAT 2 写 ⇒ **4 写 0 读**.
  - **元数据不在内存**: 先读 FAT 块与位图块 ⇒ **2 读 + 3 写 = 5 次访问** (`题集13 练习 6`).
  - **链式分配**: next 存在数据块头部, 必须先读第 98 块才知道 next ⇒ **1 读 + 3 写** (`题集13 练习 7`).
  - **索引分配**: 改 inode 直接指针 + 位图 (+ 长度) ⇒ **2 写 0 读**; 指针在间接块则 **3 写**.
  - **删首块**: 还要改 FCB 的首块指针, 但仍在同一个 FCB 块内 ⇒ 仍是 **3 写**.
  - **要求擦除数据**: +1 写 ⇒ **4 写**.
  - **改而不是删** (把第 99 块指向别处): 不产生空闲块 ⇒ 不碰位图 ⇒ FAT 1 写 + FCB 0 写 ⇒ **1 写**.
  - **写新块** (不是删): 回到 T5 的 5 次 I/O (位图 R/W + inode R/W + 数据 W) — 见 A5 的 create 变体.
- **变体速查** (同上, 只列答案, 供手算自测; 理由见上面各条):

  | 情形 | 读 | 写 | 说明 |
  |---|---|---|---|
  | 基线: FAT/位图/FCB 在内存, 两项同块 | 0 | **3** | 2023 Q7(c) |
  | 两项跨 FAT 块 | 0 | **4** | 多一个 FAT 块写 |
  | 元数据不在内存 | **2** | 3 | 读 FAT 块 + 位图块 |
  | 链式分配 (next 在数据块里) | **1** | 3 | 先读第 98 块才知道 next |
  | 索引分配 (直接指针) | 0 | **2** | inode 指针 + 位图 |
  | 要求擦除数据块 | 0 | **4** | 多 1 写 |
  | 改指针而不删块 | 0 | **1** | 不动位图, 长度不变 |

- **易错**: ① 只数「改了 2 个 FAT 项」得 2 写, 不判同块; ② 忘了 FCB; ③ 把数据块擦除/读取算进去; ④ 在内存就不写 (在内存只省**读**, 不省**写**); ⑤ 说「FAT 是 3 写而 inode 式不是」—— 元数据全在内存时两者都是 3 写, 次数只取决于**改了哪些盘上块**; ⑥ 忘了位图块覆盖 $32\,768$ 块这件事, 误以为块 99 要读一个大位图.
- **评分点** (`2023 Q7(c)`): 5 分 = 0 读 (1) + FAT 同块合并 1 写 (2) + 位图 1 写 (1) + FCB 1 写 (1).
- **卷面写法 (英文)**: *Removing an interior block changes three on-disk blocks: the FAT block holding the predecessor and the freed entry (one write, since both entries fall in the same FAT block), the bitmap block (one write), and the FCB (one write). All metadata is already in memory, so there are no reads: three writes, zero reads.*
- **关联**: §1 D21 (FAT)、D17 (位图)、D16 (FCB/inode); §2 T9 (删中间块)、T5 (分配型写); §3 必背表「删中间块」行.

### A3. 硬链接 vs 符号链接的块访问次数 (block accesses: hard link vs symbolic link)

- **识别信号**: 「同一路径, 一处是符号链接、一处是硬链接, 分别打开并读第 $k$ 个数据块, 各几次块访问 / I/O」. 题面必给: 初始只有 superblock 在内存、每个目录 inode 独占一块、**读过的块进缓存**. 关键词: *dangling*, *re-resolve*, *cold start*, *3rd data block*.
- **技巧要点**: 逐段计费, 每层目录 = **2 次** (inode + 数据). 硬链接 = 一遍走到底 + 目标 inode + 数据块; 符号链接 = 走到链接 + **链接自身 inode** + **链接数据块 (目标路径串)** + **从根重解析目标路径** + 目标 inode + 数据块. 已缓存的分量记 0.
- **做法**:
  1. 把路径切成段, 数**目录层数** $d$ (含根, 不含最后的文件名); 每层 2 次 ⇒ $2d$.
  2. **硬链接**: $2d+1$ (目标 inode) $+1$ (数据块, 若 $k<12$ 走直接指针).
  3. **符号链接**: $2d+1$ (链接 inode) $+1$ (链接数据块) $+2K$ (重解析 $K$ 个未缓存分量) $+1$ (目标 inode) $+1$ (数据块); 其中根已缓存故重解析的根记 0.
  4. 判断第 $k$ 块是否需要间接块 (见 A4): $k<12$ 只多 1 次.
  5. 报**两个总数 + 差额**, 并写出差额的三项分解.
- **完整例题** (`2021 Final Q6(a)(i)(ii)`; 英文题面按 PP01 §6.1 的中文翻译回译):

  - **题目** (原文): *(a) (7 marks) Consider a file system that organises files in its inodes using a multi-level indexing scheme. This question compares symbolic links with hard links. To simplify the analysis, assume that the inode of each directory is stored in a different disk block, and that initially only the superblock of the file system has been loaded into memory. Assume also that the file system caches recently accessed data blocks and metadata in the system memory.*
    *(i) (4 marks) Suppose `/home/c3230/bin/monitor` is a symbolic link to `/usr/bin/monitor`. How many disk block accesses are needed to open the file through `/home/c3230/bin/monitor` and read its 3rd data block? Explain.*
    *(ii) (3 marks) Suppose `/home/c3230/bin/monitor` is a hard link to `/usr/bin/monitor`. How many disk block accesses are needed to open the file through `/home/c3230/bin/monitor` and read its 3rd data block? Explain.*
  - **中文翻译**: (a) inode 用**多级索引**. 每个目录的 inode 各占不同磁盘块; 初始只有 **superblock** 在内存; 系统**缓存**最近访问的数据块与元数据. (i) `/home/c3230/bin/monitor` 是指向 `/usr/bin/monitor` 的**符号链接**, 通过它打开该文件并读**第 3 个数据块**, 要几次磁盘块访问? (ii) 若它是**硬链接**, 同样操作要几次?
  - **解析**:
    **口径 (先写)**: 每个目录 = inode 1 块 + 数据 1 块; 路径 `/home/c3230/bin/monitor` 有 4 个分量 ⇒ 目录层为 `/`、`/home`、`/home/c3230`、`/home/c3230/bin` 共 **4 层** ⇒ 8 次; 第 3 个数据块 = 逻辑块 2, 走**直接指针**, 不需要间接块; 读过的块进缓存, 第二次经过 `/` 记 0.

    **(i) 符号链接**

    | 步 | 动作 | 块数 | 累计 |
    |---|---|---|---|
    | 1 | 读 `/` 的 inode | 1 | 1 |
    | 2 | 读 `/` 的数据块, 找到 `home` | 1 | 2 |
    | 3–4 | `/home` 的 inode + 数据, 找到 `c3230` | 2 | 4 |
    | 5–6 | `/home/c3230` 的 inode + 数据, 找到 `bin` | 2 | 6 |
    | 7–8 | `/home/c3230/bin` 的 inode + 数据, 看到 `monitor` 是符号链接 | 2 | 8 |
    | 9 | 读**链接自身**的 inode (类型 `l`) | 1 | 9 |
    | 10 | 读**链接的数据块**, 内容是路径串 `/usr/bin/monitor` | 1 | 10 |
    | 11 | 从 `/` 重解析: 根 inode + 数据已缓存 | 0 | 10 |
    | 12–13 | `/usr` 的 inode + 数据, 找到 `bin` | 2 | 12 |
    | 14–15 | `/usr/bin` 的 inode + 数据, 找到 `monitor` | 2 | 14 |
    | 16 | 读**目标文件** `/usr/bin/monitor` 的 inode | 1 | 15 |
    | 17 | 读第 3 个数据块 (直接指针, inode 已在内存) | 1 | 16 |

    $$\text{total}=8+1+1+0+2+2+1+1=\boxed{16\ \text{次磁盘块访问}}$$
    结构: **8** (走到 `bin`) + **2** (链接自身 inode + 目标串) + **5** (重解析 `/usr/bin/monitor`: 2+2+1) + **1** (数据块).

    **(ii) 硬链接**

    | 步 | 动作 | 块数 | 累计 |
    |---|---|---|---|
    | 1–8 | 与 (i) 完全相同的 4 层遍历 | 8 | 8 |
    | 9 | 读 `monitor` 这个**目录项所指的 inode** — 硬链接下**就是**目标文件的 inode | 1 | 9 |
    | 10 | 读第 3 个数据块 (直接指针) | 1 | 10 |

    $$\text{total}=8+1+1=\boxed{10\ \text{次磁盘块访问}}$$

    **差额**: $16-10=6$ = 链接自身 inode (1) + 链接数据块 (1) + 重解析 `/usr` 与 `/usr/bin` (4). 本质: 硬链接的目录项里**直接是 inode 号**, 路径只解析一次; 符号链接的目录项指向**另一个文件**, 其内容是路径名, 必须「读串 + 从根再走一遍」.

  - **为什么用这个技巧**: 这类题的分数几乎全在**结构分解**而不在加法. 只要按「目录层 ×2 / 链接两件套 / 重解析 / 目标 inode / 数据块」五段列清, 再逐个判断「是否缓存」「是否走间接块」, 无论题面把路径换多深、把第 $k$ 块换到哪一层, 都能套同一张表.
- **变体**:
  - **fast symlink 口径**: 若目标串 $\le 60$ B 内联在 inode 里 (`ls -l` 显示 `Blocks: 0`), 第 10 步为 0 ⇒ 符号链接 **15**, 差额 5. **两种口径都要在答卷里声明假设**.
  - **root 未缓存**: 重解析时根 inode + 数据各 1 ⇒ 符号链接 18; **硬链接不变** (它不重解析).
  - **读第 0 块 / 第 11 块**: 仍在直接指针区, 数据块仍只 1 次; 读第 12 块起要加一级间接块 (见 A4).
  - **链接指向目录**: 符号链接可以, 硬链接不行; 但计费表不变 (仍要重解析).
  - `题集13 练习 8`: `ln a b` 后删 `a` ⇒ `b` 仍可读 ($rc$ 2→1); `ln -s a c` 后删 `a` ⇒ `c` 悬空 (`ENOENT`, 但 `lstat` 成功) — 存活判定见知识点 T11.
  - `2021 Q1(8)` 判断题: 硬链接不能把目录链成文件; `read` 命中缓存不阻塞; fd 只是下标; 符号链接不增加目标 `nlink` — 全部是 A3 的「本质是存号还是存名」一句话的不同问法.
- **计费清单** (把这张表抄进答卷, 数字自然浮出):

  | 计费段 | 硬链接 | 符号链接 |
  |---|---|---|
  | 4 层目录 (inode + 数据) | 8 | 8 |
  | 链接自身 inode | — (就是目标 inode) | 1 |
  | 链接数据块 (目标路径串) | — | 1 (fast symlink 记 0) |
  | 从根重解析 `/usr/bin` | — | 4 (root 已缓存) |
  | 目标文件 inode | 1 | 1 |
  | 第 3 个数据块 (直接指针) | 1 | 1 |
  | **合计** | **10** | **16** (fast symlink 则 15) |

- **易错**: ① 忘读**根 inode** (只说「只有 superblock 在内存」却从根数据块起算); ② 符号链接少算「重解析」这一趟; ③ 重解析时又把根算 2 次 (已缓存); ④ 硬链接也算「读链接再解析」(硬链接没有目标串); ⑤ 第 3 块误加间接块; ⑥ 把 `16` 写成 `8+1+1+2+2+1` 却漏了数据块; ⑦ 只报差额不报两个总数.
- **评分点** (`2021 Q6(a)`): (i) 4 分 = 8 次目录遍历 (1) + 链接自身两件套 (1) + 重解析 (1) + 数据块 (1); (ii) 3 分 = 遍历 (1) + 目标 inode (1) + 结论/差额 (1).
- **卷面写法 (英文)**: *A hard link stores the inode number itself, so one traversal of the four directories plus the target inode and the data block gives 10 accesses. A symbolic link is a separate file whose data is the target path, so it adds its own inode and data block plus a second traversal from the root of `/usr/bin`, giving 16 (15 if the target string is stored inline).*
- **关联**: §1 D12 (硬链接)、D13 (符号链接)、D6 (OFT/fd); §2 T11 (存活判定)、T12 (额外解析 I/O)、T2 (读第 $n$ 块); §3 必背表「硬链接 / 符号链接 I/O」与「硬 vs 符号链接」两行.

### A4. inode 多级索引: 容量与访问代价 (multi-level index: capacity and access cost)

- **识别信号**: 「inode 有 12 个直接指针 + 一/二/三级间接; 块 4 KiB, 指针 4 B」, 问「最大文件多大」「最多多少块」「读第 $n$ 块几次 I/O」; 或给 inode 大小问 inode 表块数/容量. 关键词: *multi-level indexing*, *direct / single indirect / double indirect / triple indirect*, *maximum file size*.
- **技巧要点**: 先算每块指针数 $P=B/e$, 再按「直接 $D$ / 一级 $P$ / 二级 $P^2$ / 三级 $P^3$」四段覆盖, 容量相加乘 $B$; 访问代价只看「第 $n$ 块落在第几段」⇒ 1/2/3/4 次读. **间接块是元数据**, 问「占多少块」要另加.
- **做法**:
  1. $P=B/e$ (4 KiB / 4 B ⇒ 1024).
  2. 写四段的上界: 直接 $[0, D-1]$; 一级 $[D, D+P-1]$; 二级 $[D+P, D+P+P^2-1]$; 三级 $[D+P+P^2, D+P+P^2+P^3-1]$.
  3. 容量 $N_{\max}=D+P+P^2+P^3$, 字节数乘 $B$; 拆成 48 KiB / 4 MiB / 4 GiB / 4 TiB 便于检查.
  4. 访问第 $n$ 块: 落在第几段 ⇒ 读次数 = 段号 + 1 (inode 已在内存); inode 不在内存再 +1.
  5. 问「文件占多少块」: 数据块数 + 间接块数 $1+(1+P)+(1+P+P^2)$ 按需累加.
- **完整例题** (`(自拟)`; 数值与 `Lec14 命题 16.1/16.2`、`OSTEP 40 命题 40.2` 同口径):

  - **题目** (原文): *An inode uses 12 direct pointers, one single-indirect pointer, one double-indirect pointer and one triple-indirect pointer. The block size is 4 KiB and each disk pointer is 4 bytes. (a) What is the maximum file size in blocks and in bytes? (b) How many disk reads are needed to read logical block 5, 100, 2000 and 2 000 000, assuming the inode is already in memory? (c) If a file fills exactly the direct plus single-indirect range, how many blocks does it occupy in total?*
  - **中文翻译**: inode 用 12 个直接指针 + 1 个一级 + 1 个二级 + 1 个三级间接指针; 块 4 KiB, 指针 4 B. (a) 最大文件是多少块、多少字节? (b) 假定 inode 已在内存, 读逻辑块 5、100、2000、2 000 000 各要几次磁盘读? (c) 若文件恰好填满「直接 + 一级间接」范围, 它总共占多少块?
  - **解析**:
    **(a) 容量**

    $$P=\frac{B}{e}=\frac{4096}{4}=1024,\qquad N_{\max}=D+P+P^{2}+P^{3}=12+1024+1024^{2}+1024^{3}.$$

    | 层级 | 指针/块数 | 覆盖数据块 | 覆盖字节 |
    |---|---|---|---|
    | 12 个直接 | 12 | 12 | 48 KiB |
    | 一级间接 | 1 块 × 1024 | 1024 | 4 MiB |
    | 二级间接 | $1024^{2}$ | 1 048 576 | 4 GiB |
    | 三级间接 | $1024^{3}$ | 1 073 741 824 | 4 TiB |
    | 合计 | | $1\,074\,791\,436$ | $4\,402\,345\,721\,856$ B |

    $$\boxed{N_{\max}=1\,074\,791\,436\ \text{块},\qquad \text{size}_{\max}\approx4.004\ \text{TiB}}$$
    单位核算: $4$ TiB $+4$ GiB $+4$ MiB $+48$ KiB, 除以 $2^{40}$ 得 $4.0039\ldots$ TiB. 若**没有**三级间接, 上限只有 $1\,049\,612$ 块 $\approx4.004$ GiB — 「差一级差 1000 倍」.

    **(b) 读第 $n$ 块**

    先写四段的累加界:
    $$0\ldots11\ (12\ \text{块});\quad 12\ldots1035\ (1024);\quad 1036\ldots1\,049\,611\ (1024^2);\quad 1\,049\,612\ldots1\,074\,791\,435\ (1024^3).$$

    | $n$ | 落在哪段 | 需要的间接块 | 磁盘读 |
    |---|---|---|---|
    | 5 | 直接 (第 6 个指针) | 无 | $\boxed{1}$ (只读数据块) |
    | 100 | 一级 ($12\le100\le1035$) | 1 个一级间接块 | $\boxed{2}$ |
    | 2000 | 二级 ($1036\le2000\le1\,049\,611$) | 2 层 | $\boxed{3}$ |
    | 2 000 000 | 三级 (超过 $1\,049\,611$) | 3 层 | $\boxed{4}$ |

    理由: 每经过一层间接要读**一个**间接块, 最后读数据块本身 ⇒ 读次数 = 层数 + 1. 4 次是**与 $n$ 无关的常数上界** — 这正是 A4 与 2021 Q6(b) 的连接点.

    **(c) 实际占用块数**

    填满「直接 + 一级」= $12+1024=1036$ 个数据块, 外加 **1 个一级间接块** (它是元数据, 不属于文件数据):
    $$\boxed{1036\ \text{数据块}+1\ \text{间接块}=1037\ \text{块}}$$
    若填满到二级, 还要再加 $1+(1+1024)=1026$ 个间接块 (1 个二级顶层 + 1 个一级 + 1024 个二级下层).

  - **为什么用这个技巧**: 多级索引的所有题都是「$P$ + 四段」的算术. 四段界一旦写出, 容量题、访问题、占块题三者共用同一张表; 而「与 $n$ 无关的常数上界」这一句正是后面 tabular vs multi-level 比较的论据.
- **变体**:
  - `2021 Q6(b)(i)` **随机访问**: 多级索引胜 — inode + 至多 3 个间接块 + 数据块 $=\le4$ 次 (含 inode 则 5), **与 $k$ 无关**; tabular 冷启动时必须从首块沿链走, 最坏 $k$ 次依赖的表块读, 且依赖读无法预读.
  - `2021 Q6(b)(ii)` **顺序访问**: tabular 略胜 — 表项连续, 一块表给 1024 个后继且可预读; 多级索引每到层边界要读一个**散布在数据区**的间接块. 前提是 clean start; 若 FAT 常驻内存, 随机访问差距大幅缩小.
  - `PS03 Q3(b)`: inode 表块数 $=\lceil M_I s/B\rceil$ — $s=256$ B, 4 KiB 块 ⇒ 每块 16 个 ⇒ $D/16$ 块 (用 inode 数, 不用 $N$).
  - `PS03 Q3(a)`: 1 TiB / 4 KiB ⇒ $T=2^{28}$ 块 (A1 的 $N$ 步).
  - 换指针大小: $e=8$ B ⇒ $P=512$, $N_{\max}=12+512+512^2+512^3\approx1.34\times10^{8}$ 块 $\approx512$ GiB (少 8 倍).
  - `PS03 Q3(c)(d)`: 位图块数用 $D$ (inode 数 / 数据块数) 而非 $T$; 「一块一 inode」时才与 $D/32\,768$ 相等.
  - 问「某个间接块能否被多个文件共享」: 不能 (每个间接块只属于一个 inode), 故交叉引用即损坏 (见 A6).
- **参数速查** (同一公式, 换 $B$ / $e$ / 是否装三级):

  | $B$ / $e$ | $P$ | $N_{\max}$ | $\text{size}_{\max}$ |
  |---|---|---|---|
  | 4 KiB / 4 B (12 直接 + 3 级) | 1024 | $1\,074\,791\,436$ | $\approx4.004$ TiB |
  | 4 KiB / 4 B, **无三级** | 1024 | $1\,049\,612$ | $\approx4.004$ GiB |
  | 4 KiB / 8 B | 512 | $134\,480\,396$ | $\approx513$ GiB |
  | 1 KiB / 4 B | 256 | $16\,843\,020$ | $\approx16.06$ GiB |

  读法: 指针变宽一倍 ⇒ $P$ 减半 ⇒ 容量约掉到 $1/8$ (二级、三级各掉 4 倍); 块变小 4 倍 ⇒ 三级容量掉 $4^4=256$ 倍.

- **易错**: ① $P$ 算成 $B$ 而不是 $B/e$; ② 段界写成 $12, 1036, 1\,048\,576$ 而不是累加值 $1035, 1\,049\,611$; ③ 把间接块算进文件数据大小 (问占块要另加); ④ 以为读第 $n$ 块的次数随 $n$ 线性增长 (那是链式 / 冷 FAT); ⑤ 三级间接漏掉 ⇒ 容量少 $1024^3$ 块; ⑥ inode 不在内存时忘记 +1.
- **卷面写法 (英文)**: *With $P=B/e$ pointers per block, the inode covers $D+P+P^2+P^3$ blocks, i.e. about 4 TiB for 4 KiB blocks. Reading block $n$ costs $1$ read if it is direct and one extra read per indirect level: at most 4, independent of $n$ — which is exactly why multi-level indexing wins random access against a cold FAT.*
- **关联**: §1 D18 (多级索引)、D16 (inode 表)、D22 (extent 对照); §2 T1 (容量)、T2 (访问代价)、T13 (tabular 对比); §3 必背表「多级索引容量」「读第 $n$ 块」两行.

### A5. 路径解析与冷缓存 `open` 的 $2L+1$ (path resolution and cold-cache open)

- **识别信号**: 「打开 `/a/b/c/file`, 只有 superblock 在内存, 要几次磁盘读」; 「相对路径省几次查找」; 「创建该文件要几次 I/O」. 关键词: *cold cache*, *open*, *path name resolution*, *how many reads*.
- **技巧要点**: 每层目录**两件套** (inode + 数据); 根也要读; 最后只读**目标 inode** 不读它的数据 ⇒ $\boxed{2L+1}$, $L$ = 分量数 (**不含根, 含目标文件**). 目标尚不存在 ⇒ $2L$; 再套 create 的 6 次 ⇒ 全价 $2L+6$. 缓存后重复打开 ≈ 0.
- **做法**:
  1. 把路径开头 `/` 剥掉, 数剩下的段数 = $L$ (`/home/c3230a/overview.txt` ⇒ `home`、`c3230a`、`overview.txt` ⇒ $L=3$).
  2. 写 $2L+1$; 逐层列表 (根 inode、根数据、下一层 inode、下一层数据 …、目标 inode).
  3. 若目标**不存在** (create 的遍历阶段) ⇒ 最后那次「目标 inode」不存在 ⇒ $2L$; create 全价 $=2L+6$.
  4. 若题说「已缓存」⇒ 对缓存过的目录记 0; 只说「打开过同一目录」也可主张 0, 但要写出理由.
  5. 大目录一个块装不下时, 该层要**多读若干数据块**, 应显式加并说明.
  6. 相对路径: 以工作目录为起点, 只需数「相对路径的分量数」, 前面已解析的层不再计.
- **完整例题** (`Lec14 B p.16` 的 slides 例):

  - **题目** (原文, slides 的设定): *Opening the existing file `/home/c3230a/overview.txt`, without touching its contents. Assume the file system is already mounted, so only the superblock is in memory and everything else is on disk. Each `open` needs at least 2 reads per level of the directory hierarchy (one for the directory's inode and at least one for the directory's data); the target file itself needs only its inode.*
  - **中文翻译**: 打开已存在的文件 `/home/c3230a/overview.txt`, 不碰文件内容; 文件系统已挂载, 只有 superblock 在内存; 每一层目录至少 2 次读 (目录 inode + 目录数据); 目标文件只需读 inode. 求磁盘读次数.
  - **解析**:
    先数 $L$: `home`、`c3230a`、`overview.txt` ⇒ $L=3$ (根 `/` **不计**入 $L$).

    | 步 | 读什么 | 目的 | 次数 | 累计 |
    |---|---|---|---|---|
    | 1 | `/` 的 inode | 拿到根目录的数据块指针 | 1 | 1 |
    | 2 | `/` 的数据块 | 找到 `home` 及其 inode 号 | 1 | 2 |
    | 3 | `home` 的 inode | 拿到 `home` 的数据块指针 | 1 | 3 |
    | 4 | `home` 的数据块 | 找到 `c3230a` 及其 inode 号 | 1 | 4 |
    | 5 | `c3230a` 的 inode | 拿到其数据块指针 | 1 | 5 |
    | 6 | `c3230a` 的数据块 | 找到 `overview.txt` 及其 inode 号 | 1 | 6 |
    | 7 | `overview.txt` 的 inode | 权限检查、分配 fd | 1 | 7 |
    | — | 目标文件的数据块 | **不读** (题设「不碰内容」) | 0 | 7 |

    $$2L+1=2\times3+1=\boxed{7\ \text{次磁盘读}}$$
    验证结构: 根 2 + 中间每层 2 ($L-1=2$ 层 ⇒ 4) + 目标 inode 1 = 7.

  - **为什么用这个技巧**: 这个公式把「路径深度」与「I/O」直接挂钩, 是文件系统里最稳定的一个线性式. 只要 $L$ 数对、口径 (缓存 / 目标是否存在) 说清, 换路径、换缓存假设、换 create 都能一次推完; 而它同时解释了**为什么需要 dentry/inode 缓存**: 深路径 $L=100$ 就是 201 次读.
- **变体**:
  - `题集13 练习 10`: `/home/c3230a/src/ws5.cc`, 绝对路径 4 次**目录表查找**; 以 `/home` 为工作目录时只用 3 次 (相对路径 `c3230a/src/ws5.cc`) — 查找次数与 I/O 次数是两个量, 题问哪个答哪个.
  - **深路径**: $L=100$ ⇒ $2\times100+1=201$ 次读 ⇒ 缓存的意义.
  - **目标待创建**: 遍历阶段 $2L$, 加 create 的 6 次 ⇒ $2L+6$; `/foo/bar` ($L=2$) ⇒ $4+6=10$, 再写 3 块 (每块 5 次) ⇒ **25 次**.
  - **已缓存**: 同一目录内再打开一个文件, 目录的 inode 与数据都在缓存 ⇒ 只剩目标 inode 1 次; 重复打开同一文件 ≈ **0 次**.
  - **大目录**: 某层目录数据占 $m$ 块 ⇒ 该层 2 次变 $1+m$ 次; 线性扫描时比较次数 $O(L\cdot m)$.
  - **create 全价**: 6 = inode 位图 R/W + 新 inode W + 目录数据 W + 目录 inode R/W (见知识点 T6).
- **$L$ 与读次数速查**:

  | $L$ | 路径例 | `open` $=2L+1$ | create 全价 $=2L+6$ |
  |---|---|---|---|
  | 1 | `/etc` | 3 | 8 |
  | 2 | `/foo/bar` | 5 | 10 |
  | 3 | `/home/c3230a/overview.txt` | 7 | 12 |
  | 4 | `/home/c3230/bin/monitor` | 9 | 14 |
  | 100 | `/1/2/.../100/file` | 201 | 206 |

- **易错**: ① $L$ 把根算进去 (根已在公式的 2 次里); ② 把目标文件的数据块也读 (open 不读内容); ③ create 仍用 $2L+1$ (多算一次目标 inode); ④ 把「目录表查找次数」当成「磁盘 I/O 次数」; ⑤ 缓存后仍按 $2L+1$ 算; ⑥ 说「只有 superblock 在内存」却不算根 inode.
- **卷面写法 (英文)**: *Every directory level costs two reads — its inode and its data block — and the target contributes only its inode, so a cold-cache open of a path with $L$ components costs $2L+1$ reads; a file that does not exist yet costs $2L$, and creating it costs $2L+6$.*
- **关联**: §1 D10 (路径解析)、D11 (相对路径)、D4 (`open` 流程); §2 T3 ($2L+1$)、T6 (create 6 次); §3 必背表「`open` 读次数」「`create`」两行.

### A6. 日志与一致性的判据 (journaling and consistency: what is guaranteed)

- **识别信号**: 简答 / 判断: 「日志先写哪」「崩溃后重放谁」「fsck 能修什么」「只记 metadata 会留下什么」「有日志还要 fsck 吗」. 关键词: *write-ahead*, *committed*, *completed*, *replay*, *fsck*, *consistency*.
- **技巧要点**: 三种机制分工固定 — **备份**管丢失、**fsck** 管结构、**日志**管原子性 (恢复快). 日志的顺序是**先 log (committed) 再最终位置 (completed)**, 恢复只重放 **committed 且未 completed**. 只记 metadata ⇒ 结构对、**内容可能是旧数据或垃圾**; fsck 只按 inode 指针重建结构, **救不回被覆盖的内容**.
- **做法**:
  1. 先判题目问的是**原子性** (日志)、**结构一致性** (fsck) 还是**内容丢失** (备份) — 三者不可互相替代.
  2. 问日志: 写「事务 + 序列号 → 先写 log → commit → 写最终位置 → completed」五步; 恢复 = 扫日志 + 按序重放 committed 且未 completed 的事务; 补一句「重放幂等」.
  3. 问 fsck: 四步 (superblock → inode 状态 → 重建**块**位图 → 重建 **inode** 位图); 能修结构 / 计数 / 悬空项 / cross-link, 不能修内容.
  4. 问「只记 metadata」: 结构一致但数据块可能是旧的或未初始化 ⇒ 需要 full data journaling 或先落数据 (ordered mode).
  5. 收尾给一句代价: 每次更新多一份日志写; fsck 与卷大小成正比.
- **完整例题** (`(自拟)` 情景简答, 口径同 `Lec14 B p.22–23` 与 `命题 22.1`):

  - **题目** (原文): *A file system uses **metadata-only journaling** in ordered mode. A process creates a new file and writes one data block into it; while the file system is updating its metadata, the machine loses power. (i) Can the on-disk state end up with a directory entry visible but its inode uninitialised? (ii) What may the content of the new file be after reboot? (iii) What can `fsck` repair, and what can it not? (iv) What should be changed if the file content must also be consistent?*
  - **中文翻译**: 某文件系统用 **metadata-only 日志 (ordered mode)**. 进程新建一个文件并写入 1 个数据块; 元数据更新过程中掉电. (i) 会不会出现「目录项可见但 inode 未初始化」? (ii) 重启后该文件内容可能是什么? (iii) `fsck` 能修什么、不能修什么? (iv) 若要求文件内容也一致, 应改什么?
  - **解析**:

    | 小问 | 结论 | 理由 |
    |---|---|---|
    | (i) | **不会** | 所有**元数据**更新 (inode、inode 位图、数据位图、目录数据、目录 inode) 作为一个事务先进 log 并 mark committed; 崩溃后重放该事务 ⇒ 元数据要么全生效要么全不生效, 不存在「目录项在、inode 未初始化」的中间态 |
    | (ii) | **可能是旧数据 / 未初始化块内容 (垃圾)** | ordered mode 只保证「数据块**先于**对应元数据落盘」与元数据原子; 它**不保证**数据块内容被日志保护 — 掉电早于数据落盘时, 元数据已指向该块, 但块里是旧的或从未写过的内容 |
    | (iii) | 能修: 位图/计数与 inode 的不一致、悬空目录项、cross-link; **不能**修: 已被覆盖的数据块内容, 也无法判断 cross-link 哪一方是用户想要的 | fsck 以「inode 的指针是事实」重建两张位图 (第 3、4 步), 但内容不在盘上就无从恢复 |
    | (iv) | 改 **full data journaling** (把数据块也写进日志), 或写后 `fsync()` 再改元数据, 加 checksum | 这样「数据 + 元数据」在同一事务里原子生效; 代价是写放大 (每次更新多写一份数据) |

    一句话总结: **日志给的是原子性, ordered mode 给的是「元数据一致 + 数据先落」, fsck 给的是结构兜底, 三者都不等于「内容不丢」.**

  - **为什么用这个技巧**: 一致性题几乎不给数字, 分数全在**边界表述**. 用「三机制分工 + 五步顺序 + 能/不能两列」这套模板, 任何问法都能找到落点; 而 (ii) 的「旧数据/垃圾」与 (iii) 的「不修内容」是历年最容易漏的两句.
- **变体**:
  - 判断题: 「日志能防止磁盘坏块」→ **错** (只保证原子性); 「committed 就等于已写到最终位置」→ **错** (那是 completed); 「fsck 能恢复被覆盖的数据」→ **错**; 「有日志就不需要 fsck」→ **错** (日志只覆盖已提交事务, 结构损坏仍可能要 fsck).
  - 问「日志的代价」: 每次更新多一份日志写 (更新 $m$ 块 ⇒ 多约 $m$ 块 + commit 记录); 换来恢复只扫日志而不是全盘 fsck.
  - 问「重放为什么只挑 committed 且未 completed」: committed 保证日志完整; completed 的事务已生效, 重放虽幂等但没必要; 未 committed 的事务重放会引入「本不该生效」的更新.
  - `题集13 练习 6` 的「元数据不在内存」与 A2 的读计数是同一口径的另一面.
  - 问「`rename` 为何常被说成原子的」: 只改目录项 (不搬数据), 且可用日志把一个目录块的修改做成事务 (见知识点 D3/T14).
- **三机制速查**:

  | 机制 | 解决什么 | 代价 | 恢复速度 |
  |---|---|---|---|
  | 备份 (backup) | 内容丢失 / 人为误删 | 周期性, 占空间 | 慢 (要回拷) |
  | fsck | 结构不一致 (位图 / 计数 / 目录项) | 全盘扫描 | 慢 ($\propto$ 卷大小) |
  | 日志 (WAL) | 崩溃时的**原子性** | 每次更新多写日志 | 快 (只扫日志) |

- **易错**: ① 把 committed 与 completed 混为一谈; ② 说日志「保证数据不丢」(它只保证原子性; 丢不丢看是否已落盘); ③ 说 ordered mode 保证内容正确 (它只保证**元数据**一致 + 数据先于元数据); ④ 把 fsck 当备份; ⑤ 把日志写在数据之后 (顺序反了性质就破坏); ⑥ 忘了「只记 metadata」是两种模式之一, 答题要两种都给并说取舍.
- **卷面写法 (英文)**: *Journaling gives atomicity, not durability: all updates of a transaction go to the log before their final locations, the transaction is committed once it is in the log, and recovery replays only the committed-but-not-completed ones. Metadata-only journaling therefore leaves the structure consistent while the data blocks may still hold stale content, which `fsck` cannot restore either.*
- **关联**: §1 D25 (日志)、D26 (fsck); §2 T14 (WAL 正确性)、T15 (fsck 边界); P1 给出完整证明.

## 2. 证明 archetypes

### P1. 日志 (WAL) 崩溃恢复的正确性 (correctness of write-ahead logging)

- **陈述**: 设 (i) 每个事务在写最终位置之前, 其全部更新已写入日志并标记 **committed**; (ii) 重放**幂等** (同一更新做多次与做一次等价); (iii) 恢复只重放 **committed 但未 completed** 的事务. 则崩溃后按日志重放, 文件系统的最终状态等于「**所有 committed 事务都完整生效**」的状态, 未 committed 的事务**不会生效**.
- **证明思路**:
  1. 设崩溃时刻为 $t$, 取任一事务 $T$, 按它在 $t$ 前是否 committed 分成两类.
  2. **已 committed**: 由 WAL 顺序, 「写 log」先于「写最终位置」且先于 commit 记录 ⇒ $T$ 的全部更新都已在盘上日志里; 恢复扫描必然看到它; 它 committed 且 (可能) 未 completed ⇒ 属于重放集合 ⇒ 被完整重放 ⇒ 生效.
  3. **重放幂等** ⇒ 即使某事务在崩溃前已部分写到最终位置, 重放也不会让结果变成「生效两次」的样子 (物理日志写的是**新的确切内容**, 重复写同一内容等价).
  4. **未 committed**: 日志里可能只有部分更新 (甚至一条也没有), 恢复**跳过**它 ⇒ 它不会生效; 它在最终位置可能留下的部分写, 因为对应的元数据未被日志确认, 由后续重放 / 结构检查归位 (取决于实现).
  5. 两类合起来: 生效集合 = committed 集合, 且每个 committed 事务完整生效 ⇒ 最终状态 = committed 集合的完整效果.
  6. **顺序不可省**: 若反过来先写最终位置再写日志, 崩溃时日志里没有那半个事务, 步骤 2 的前提不成立, 性质立即破坏 — 这就是「write-**ahead**」二字的全部内容.
- **关键步骤** (答卷要出现的三句): ① WAL 顺序给出「committed ⇒ 更新全在日志里」这个**不变式**; ② 重放集合的选取规则 = committed $\wedge$ $\neg$completed; ③ 幂等保证重复重放不改结果.
- **考法**: 「先写日志还是先写数据」「committed 与 completed 的区别」「崩溃后重放哪些事务」「如果把日志改到数据之后会怎样」; 也可能以判断题或「日志能否替代 fsck/备份」形式出现. 答题模板: 五步顺序 + 不变式 + 重放规则 + 一句反例.
- **常见追问**: ① 「能不能只重放 completed 的?」不能 — completed 已生效, 而 committed 未 completed 的才需要补; ② 「重放会不会写坏已生效的?」不会, 物理日志写的是**新内容**且幂等; ③ 「崩溃发生在写 log 的中途呢?」该事务没有 commit 记录 ⇒ 不属于 committed ⇒ 跳过, 日志尾部可丢弃.
- **来源**: `Lec14 B p.22–23`; `Lec14 命题 22.1`; 知识点 §1 D25, §2 T14.

### P2. FAT 与 bitmap 的空间比 $8e:1$ (32 位项 ⇒ 32:1)

- **陈述**: 设卷有 $N$ 个数据块, 块大小 $B$ 字节; FAT 每数据块一项、每项 $e$ 字节; 位图每对象 1 位. 则同一 $N$ 下
  $$\frac{\text{FAT 字节}}{\text{bitmap 字节}}=8e,\qquad\text{即}\qquad \text{FAT}:\text{bitmap}=8e:1;$$
  特别地 $e=4$ (32 位项) 时为 $32:1$, 且该比值**与容量 $N$、块大小 $B$ 都无关**.
- **证明思路**:
  1. FAT 是「块号 → 下一块号」的数组, 每个数据块恰好一项 (末块存 EOC) ⇒ 项数 $=N$, 字节数 $=Ne$.
  2. 位图一位记一个数据块 ⇒ 位数 $=N$, 字节数 $=N/8$.
  3. 相除: $\dfrac{Ne}{N/8}=8e$; $N$ 被约掉 ⇒ 比值只由「一项几位 vs 一格几位」决定.
  4. 折算成**块数**时两份都要除以 $B$ 并上取整: $\left\lceil \dfrac{Ne}{B}\right\rceil$ 与 $\left\lceil \dfrac{N}{8B}\right\rceil$. 因为 $Ne/B = 8e\cdot N/(8B)$, 两者只差一个上取整 ⇒ 块数比也是 $8e:1$, **除非**有一方恰好不是整块 (此时比例会被上取整轻微扰动, 例如 $N$ 很小或 $e$ 不是整数倍).
  5. 代入: $e=4$ ⇒ $8e=32$; 数值校验 $64$ GiB 卷: $16\,384=32\times512$ ✓; $1$ TiB 卷: $262\,144=32\times8\,192$ ✓ — 换容量比值不变, 正说明 $N$ 被约掉.
- **关键步骤**: ① FAT 项数 $=N$ (**每数据块一项**, 不是每文件一项); ② 位图位数 $=N$ (**每数据块一位**); ③ 一个是「$e$ 字节」一个是「$1/8$ 字节」⇒ 比值 $8e$; ④ 上取整的扰动要提一句.
- **考法**: 「为什么 FAT 比 bitmap 大 32 倍」「用 16 位 FAT 项呢」「给定卷与项宽, 两者各占多少块, 用比值互查」「FAT 占容量百分比是多少」($\frac{Ne}{NB}=\frac{e}{B}$, 4 KiB 块 / 4 B 项 ⇒ $1/1024\approx0.098\%$; bitmap $\frac{1}{8B}\approx0.0031\%$). 也可反推: 已知两者块数比 $\Rightarrow$ 反求 $e$.
- **常见追问**: ① 「16 位项呢?」$8e=16$ ⇒ $16:1$; ② 「块大小变大了比值变吗?」不变, $N$ 与 $B$ 都约掉 (只有上取整会带来 ±1 块的扰动); ③ 「占容量百分比呢?」FAT $=e/B$, bitmap $=1/(8B)$ — 4 KiB 块 / 4 B 项时分别 $0.098\%$ 与 $0.0031\%$.
- **来源**: `Lec14 命题 15.2` 与 `§24.3` (FAT : bitmap 比值); `OSTEP 40 §9.1` 的「开销比例」; 知识点 §2 T7, §3 必背表第 4 行.

## 3. 30 秒决策表

| 题面信号 | 先试 | 完整例题 | 备注 |
|---|---|---|---|
| 给容量 + 块大小, 问 FAT / bitmap 占多少块 | A1 | `2023 Q7(a)(b)` | 先算 $N=S/B$, 收尾用 $32:1$ 互查 |
| 给表占多少块, 问卷容量上限 / 项宽 | A1 + P2 | `2023 Q7(a)(b)` 变体 | FAT12/16/32 的簇数上限 |
| 「删第 $k$ 块 / 改第 $k$ 块, 几次 I/O」 | A2 | `2023 Q7(c)` | 数**盘上块**; 同块合并; 在内存只省读 |
| 「写新块几次 I/O」 | A5 变体 | `Lec14 B p.16` 例 | 5 = 位图 R/W + inode R/W + 数据 W |
| 「创建文件几次 I/O」 | A5 变体 | `/foo/bar` = 10 | $2L+6$; 目录要扩展时再加 |
| 「符号链接 vs 硬链接, 打开 + 读第 $k$ 块」 | A3 | `2021 Q6(a)` | 16 vs 10; fast symlink 口径 15 |
| 「硬链接删掉原名还能用吗 / 何时真删」 | A3 变体 | `题集13 练习 8` | $rc$ 归零才释放; 打开中的 fd 也算引用 |
| 「最大文件多大 / 读第 $n$ 块几次」 | A4 | (自拟) 12 直接 + 1/2/3 级 | $P=B/e$; 四段界 11/1035/1 049 611 |
| 「tabular vs 多级索引, 随机/顺序谁快」 | A4 变体 | `2021 Q6(b)` | 随机看「与 $k$ 无关」; 顺序看「连续可预读」 |
| 「打开路径几次读 / $L$ 怎么数」 | A5 | `Lec14 B p.16` 例 | $2L+1$; 不含根含目标 |
| 「相对路径省几次查找」 | A5 变体 | `题集13 练习 10` | 查找次数 ≠ I/O 次数 |
| 「inode 表 / 两个 bitmap 各几块, 占比多少」 | A1 + A4 | `PS03 Q3` | 用 $D$ 不用 $T$; 占比写口径 |
| 「日志先写哪 / 重放谁 / fsck 修什么」 | A6 | (自拟) 情景简答 | 三机制分工 + 五步顺序 |
| 「块大小变大/变小, 表变大还是变小」 | A1 | `2023 Q7(a)(b)` 变体 | 先算 $N$, 再除哪个 $B$ 要看清 |
| 「给表大小, 反求卷容量 / 项宽」 | A1 + P2 | `题集13 练习 4/5` | 用 $8e:1$ 与「一块管 $8B$ 个对象」反推 |
| 「证明日志恢复正确 / 证明 32:1」 | P1 / P2 | — | 不变式 + 重放集合 + 幂等 |

### 3.1 交卷前 60 秒检查

- [ ] 单位是否全程用 $2^{10}/2^{30}/2^{40}$? 有没有把 64 GiB 当 $64\times10^{9}$?
- [ ] 块数 $N$ 是否单独写了一行? 后面的 FAT / bitmap / 间接块是否都从它出发?
- [ ] FAT / bitmap 的「字节 → 块」都上取整了吗? 有没有写「不足一块按一块计」?
- [ ] 收尾用 $8e:1$ 互查了吗 (32 位项 ⇒ $32:1$)?
- [ ] I/O 题: 写次数是否等于「不同盘上块」的个数? 读次数是否只数了不在内存的块?
- [ ] I/O 题: 数据块有没有被误算成读/写? FCB 有没有漏?
- [ ] 链接题: 根 inode 读了吗? 重解析从根开始了吗? 第三次经过 `/` 有没有重复计?
- [ ] 多级索引: 段界是累加值 (11/1035/1 049 611) 还是起点值? 间接块有没有算进数据?
- [ ] 简答题: 有没有英文句式 (至少一句)? 有没有补前提 (clean start / fast symlink / 是否常驻)?
- [ ] 数值答案是否带单位 (块 / MiB / 次 / %)? 百分比有没有乘 100?

## 附录 A: 源题索引

| 来源 | 题号 | 主题 | archetype | 备注 |
|---|---|---|---|---|
| 2023 Final | Q7(a) | 64 GiB / 4 KiB / 32 位项: FAT 块数 $=16\,384$ | A1 | 完整例题 |
| 2023 Final | Q7(b) | 同上: 数据位图块数 $=512$ | A1 | 完整例题 (同题) |
| 2023 Final | Q7(c) | 200 块删第 99 块: 3 写 0 读 | A2 | 完整例题 |
| 2021 Final | Q6(a)(i) | 符号链接打开 + 读第 3 块 $=16$ | A3 | 完整例题 |
| 2021 Final | Q6(a)(ii) | 硬链接同操作 $=10$ | A3 | 完整例题 (同题) |
| 2021 Final | Q6(b)(i) | 随机访问: 多级索引胜 | A4 变体 | 论证要点见 A4 变体第 1 条 |
| 2021 Final | Q6(b)(ii) | 顺序访问: tabular 胜 | A4 变体 | 论证要点见 A4 变体第 2 条 |
| 2021 Final | Q1(8) | 链接 / read / fd / 目录 四判断 | A3 变体 + A6 变体 | 判断题口径 |
| PS03 | Q3(a) | 1 TiB / 4 KiB ⇒ $T=2^{28}$ | A1 (第 2 步) | 块数换算 |
| PS03 | Q3(b) | inode 表 $=\lceil D/16\rceil$ 块 | A4 变体 | 用 $D$ 不用 $T$ |
| PS03 | Q3(c) | inode bitmap $=D/32\,768$ 块 | A1 变体 | 位数 $=D$ |
| PS03 | Q3(d) | data bitmap $=D/32\,768$ 块 | A1 变体 | 「一块一 inode」时才与 (c) 相等 |
| PS03 | Q3(e) | 元数据 $=1025D/16\,384$ 块 | A1 变体 | 三部分相加, 通分到 $/32\,768$ |
| PS03 | Q3(f) | $D=T$ ⇒ $6.26\%$; 自洽 ⇒ $5.89\%$ | A1 变体 | 必须声明口径 |
| 题集13 | P1 | 逻辑块号 → 柱面/磁头/扇区 | 背景 | 磁盘几何, 见 Lec14 讲义 §3; 本文不设 A |
| 题集13 | P2 | 平均旋转延迟 $=30/R$ | 背景 | 同上 §4; 只作一句话背景 |
| 题集13 | P3 | 解析绝对路径需 $L$ 次表查找 | A5 变体 | 查找次数 $\ne$ I/O 次数 |
| 题集13 | P4 | 引用计数归零才真删 | A3 变体 | 与 `2021 Q1(8)` 同族 |
| 题集13 | P5 | 删原文件: 硬链接活、符号链接悬空 | A3 变体 | 存活判定 |
| 题集13 | P6 | FAT 块数上取整的证明 | A1 + P2 | 完整证明见 P2 与 A1 第 4 步 |
| 题集13 | P7 | 位图块数 $\lceil N/(8B)\rceil$ 的证明 | A1 + P2 | 同上 |
| 题集13 | P8 | FAT 项至少几位; FAT12 容量上限 | A1 变体 | $\lceil\log_2(N+s)\rceil$ |
| 题集13 | P9 | 删 FAT 中间块 = 3 写 0 读 | A2 | 与 2023 Q7(c) 同题 |
| 题集13 | P10 | SSD 改写一页的写放大 $\approx P$ | 背景 | 见 Lec14 讲义 §6; 本文只作一句背景 |
| 题集13 | 练习 1 | 64 GiB FAT 块数 | A1 | 与 2023 Q7(a) 同型 |
| 题集13 | 练习 2 | 64 GiB bitmap 块数 | A1 | 与 2023 Q7(b) 同型 |
| 题集13 | 练习 3 | 删中间块的 I/O (原题) | A2 | 完整例题的原始出处 |
| 题集13 | 练习 4 | 1 TiB 重算 + FAT 可行性 | A1 变体 | $262\,144$ / $8\,192$ |
| 题集13 | 练习 5 | 16 GiB 小卷 + FAT12 上限 | A1 变体 | $4\,096$ / $128$; 上限 16 MiB |
| 题集13 | 练习 6 | 元数据不在内存 ⇒ 2 读 3 写 | A2 变体 | 读 = 不在内存的块 |
| 题集13 | 练习 7 | FAT / 链式 / 索引 的删块对照 | A2 变体 | 0/3, 1/3–4, 0/2–3 |
| 题集13 | 练习 8 | `ln` / `ln -s` 后删原名; `stat` 读数 | A3 变体 | `Size: 14`, `Blocks: 0` |
| 题集13 | 练习 9 | HDD 访问时间 (7200 vs 15000 RPM) | 背景 | $\approx12.19$ / $10.02$ ms; 非本章考点 |
| 题集13 | 练习 10 | 路径查找次数 4 vs 3; `.` 与 `..` | A5 变体 | 查找次数口径 |
| 题集13 | 练习 11 | SSD 写放大算一算 | 背景 | 非本章考点 |
| Lec14 slides | B p.12 | FAT 表跟链 (首块 2 → $[2,5,20,23,19]$) | A1 邻接 | 读表练习, 见知识点 D21 |
| Lec14 slides | B p.13 | bitmap 数值例 ($x=2^{18}$ ⇒ 32 KiB) | A1 变体 | 覆盖能力 |
| Lec14 slides | B p.16 | `/home/c3230a/overview.txt` ⇒ 7 次读 | A5 | 完整例题 |
| OSTEP 40 | §40.3 | inode 32 → 块 2 / 扇区 40 | A4 邻接 | inode 号 → 地址 |
| OSTEP 40 | §40.6 | write 5 次 / create 6 次 / `/foo/bar` 10 次 | A5 变体 | 分配型写与创建 |

> 说明: 标 `背景` 的 5 行 (`题集13` P1/P2/P10、练习 9、练习 11) 属磁盘几何与 SSD 写放大, 在 Part08 只作一句话背景 (知识点 D1 末句), 不设 A 编号, 避免与 Part07/Part05 的 I/O 代价条目重复; 若考卷在文件系统题里夹问「块大小取舍」, 用 A1 第 1 步 + 知识点 D1 性质答即可.

## 附录 B: 技巧覆盖表

| 技巧 | A / P 编号 | 完整例题 | 变体数 | 状态 |
|---|---|---|---|---|
| FAT / bitmap 块数换算 | A1 | `2023 Q7(a)(b)` | 8 条 + 2 张速查表 | covered |
| 删 / 改块的 I/O 计数 | A2 | `2023 Q7(c)` | 7 | covered |
| 硬链接 vs 符号链接的块访问 | A3 | `2021 Q6(a)(i)(ii)` | 6 | covered |
| 多级索引容量与访问代价 | A4 | (自拟) 12 直接 + 1/2/3 级 | 7 | covered |
| 路径解析与冷缓存 `open` | A5 | `Lec14 B p.16` 例 | 6 | covered |
| 日志与一致性判据 | A6 | (自拟) ordered mode 情景 | 5 | covered |
| WAL 恢复正确性 (证明) | P1 | — | 0 | covered |
| FAT : bitmap $=8e:1$ (证明) | P2 | — | 0 | covered |

**覆盖自检**: 8 个 archetype 全部有完整例题或完整证明; 源题 40 行全部登记, 其中 `背景` 5 项已注明理由; `2021 Q6(b)` 与 `PS03 Q3` 以变体形式覆盖 (同一技巧只详写一次), 其论证要点在 A4 变体第 1–2 条内自足.

## 附录 C: 与知识点 D/T 的交叉表

| 本文条目 | 知识点定义 | 知识点定理 | 一句话连接 |
|---|---|---|---|
| A1 | D17 位图, D21 FAT | T7 空间代价, T8 覆盖能力 | 「表大小 ∝ 卷块数」的两条公式 |
| A2 | D21 FAT, D17 位图, D16 inode | T9 删中间块, T5 分配型写 | 写 = 改了几个盘上块 |
| A3 | D12 硬链接, D13 符号链接, D6 OFT | T11 存活判定, T12 额外 I/O | 存 inode 号 vs 存路径名 |
| A4 | D18 多级索引, D16 inode 表 | T1 容量, T2 访问代价, T13 tabular 对比 | $P=B/e$ + 四段界 |
| A5 | D10 路径解析, D11 相对路径, D4 open | T3 $2L+1$, T6 create 6 | 每层两件套 |
| A6 | D25 日志, D26 fsck | T14 WAL 正确性, T15 fsck 边界 | 三机制分工 |
| P1 | D25 | T14 | 不变式 + 重放集合 + 幂等 |
| P2 | D17, D21 | T7 | 项宽 $e$ 与 1 位之比 $8e$ |
