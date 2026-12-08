# Lec14 文件与目录 (files and directories) — 考场手册

- **来源**: `Lec/Lec14 files and directories/Lec14 files and directories.pdf` (**22 页**, 下称 **A**: 存储设备 → 文件/目录抽象 → 目录树与链接); 同夹 `Lec14 file system implementation.pdf` (**24 页**, 下称 **B**: 盘上元数据 → inode/分配方式 → 空闲管理 → 缓存 → 保护与崩溃一致性); 页码均指 PDF 页脚
- **对齐 OSTEP**: Ch.39 *Interlude: Files and Directories* (API 与语义: fd/OFT、硬链接、符号链接、目录); Ch.40 *File System Implementation* (vsfs 的盘上结构与 I/O 计数: $2L+1$、5、6)
- **对应真题**: 2023 Q7 (15 分: FAT **16384** 块 / bitmap **512** 块 / 删中间块 **3 写 0 读**); 2021 Q1(8) (链接 / read / fd / 目录 四判断); 2021 Q6(a)(i)(ii) (符号链接 vs 硬链接的块访问次数) 与 Q6(b)(i)(ii) (tabular vs multi-level indexing); PS3 Q3 (1 TiB inode 文件系统的元数据占比)
- **一句话**: 文件系统把「一维逻辑块数组」包成**名字空间 (name space)** 与**块空间 (block space)** 两套坐标 — **目录**是「名字 → 低级标识」的表, **inode** 是「文件 → 数据块」的表, **bitmap / FAT** 是「块 → 空闲?」的表; 考场只算三件事: **结构占几块 / 一次操作碰几个元数据块 / 这些块在不在内存**.

---

## 0. 一页速览

### 0.1 概念链

**块设备 (block device)** 的一维逻辑块数组 → 文件 = **字节数组 + 低级标识 (low-level id)** → 目录 = 「名字 → 低级标识」的映射表 (目录**也是文件**) → 目录树 + 工作目录 + **硬链接 / 符号链接** → 盘上四结构 **superblock / inode bitmap / data bitmap / inode table** → inode 的 **12 直接 + 1/2/3 级间接** (或**链式 / FAT / 索引**三种分配) → 每次 `open`/`read`/`write` 折算成「**几次磁盘 I/O**」 → 多块更新不原子 → **日志 (journaling)** 先写 log 再写最终位置兜底.

### 0.2 必背清单

1. **逻辑块 (logical block) 是最小传输单位** (常用 4 KiB); **扇区 (sector)** 是物理单位 (传统 512 B, 现代 4 KiB). 块号 ↔ (柱面, 磁头, 扇区) 三元组.
2. HDD 访问时间 $T_{\text{access}}=T_{\text{seek}}+T_{\text{rot}}+T_{\text{transfer}}$; **平均旋转延迟 = 半圈** $=30/R$ 秒 (7200 RPM → 4.17 ms; 15000 RPM → 2 ms, 正是 slides 的 "roughly 2 ms").
3. SSD: **读写以页 (4/8 KiB), 擦除以块 (128 页)**; 原地改一页要「读整块 + 擦块 + 写回整块」→ **写放大 $\approx P=128$**; 擦写寿命约 $10^5$ 次 → **FTL** 做**磨损均衡 (wear leveling)** 与垃圾回收.
4. **目录就是文件**: 内容是「名字 → 低级标识」的映射; `.` 与 `..` 是普通目录项; 目录的 `nlink` = 2 + 子目录数; 但**你永远不能直接 `write` 目录**.
5. 打开文件 = **路径遍历**; 冷缓存 `open` $=2L+1$ 次读 (每层目录 inode + 数据, 末尾再读目标 inode); 有缓存后**重复打开几乎 0 次 I/O**.
6. **硬链接** = 指向**同一 inode** 的另一个目录项, 靠**引用计数 (reference count)** 决定何时真删; **符号链接** = 内容是**目标路径名**的**另一个文件**, 会**悬空 (dangling)**.
7. 硬链接**不能**指向目录、**不能**跨分区; 符号链接两者皆可; 符号链接的 `size` = **路径名长度** (不是目标大小), 其权限位恒为 `lrwxrwxrwx` 且被忽略.
8. inode: **12 直接 + 1 一级 + 1 二级 + 1 三级**; $P=B/e=1024$; 最大 $12+1024+1024^2+1024^3=1\,074\,791\,436$ 块 $\approx 4.004$ TiB.
9. 读逻辑块 $n$: 直接 **1** 次、一级 **2**、二级 **3**、三级 **4**; 链式 $n+1$ 次; FAT 表在内存时 **1** 次.
10. **分配型 write = 5 次 I/O** (位图 R/W + inode R/W + 数据 W); **create = 6 次** (正文口径, 脚注 7 次); `/foo/bar` 建好并写 3 块 $=10+15=25$ 次.
11. 删 FAT 文件中间块 (元数据已在内存) $=$ **3 写 0 读** (FAT 块 + bitmap 块 + FCB); 跨 FAT 块则 4 写.
12. 日志 = **write-ahead**: 先把事务的更新写进 log 并标 **committed**, 再写最终位置并标 **completed**; 恢复只**重放 committed 但未 completed** 的事务.

### 0.3 公式 / 数值 / 口径

$$
N=\frac{S}{B},\qquad
\text{FAT 块数}=\left\lceil\frac{Ne}{B}\right\rceil,\qquad
\text{bitmap 块数}=\left\lceil\frac{N}{8B}\right\rceil,\qquad
\frac{\text{FAT 块数}}{\text{bitmap 块数}}=8e
$$

$$
N_{\max}=D+P+P^{2}+P^{3},\qquad P=\frac{B}{e},\qquad
\#\text{read}(\texttt{open})=2L+1,\qquad
\#\text{I/O}(\text{allocating write})=5,\qquad \#\text{I/O}(\text{create})=6
$$

- $N=S/B$ — 来源「块设备 = 一维定长块数组」 (A p.5). 2023 Q7: $S=64$ GiB $=2^{36}$, $B=2^{12}$ → $N=2^{24}=16\,777\,216$.
- **FAT 块数** $\lceil Ne/B\rceil$ — FAT **每数据块一项** (末块存 EOC, 不是每文件一项), 每项 $e$ 字节, 表按块分配故上取整 (B p.12; OSTEP 40 §9.1). 2023: $Ne=2^{24}\times4=2^{26}$ B $=64$ MiB → $2^{26}/2^{12}=2^{14}=\mathbf{16\,384}$.
- **bitmap 块数** $\lceil N/(8B)\rceil$ — 每块 1 位, 8 位 1 字节, 每块 $B$ 字节 (B p.13). 2023: $2^{24}$ 位 $=2^{21}$ B $=2$ MiB → $2^{21}/2^{12}=2^{9}=\mathbf{512}$.
- **$8e:1$** — 同一 $N$ 下 FAT 占 $Ne$ 字节、bitmap 占 $N/8$ 字节, 比值 $8e$; $e=4$ (32 位) → **32:1**; 校验 $16\,384=32\times512$ ✓. 这是「位宽 vs 1 位」的必然结果, 与容量无关.
- **$N_{\max}$** — 每级间接块装 $P=B/e$ 个指针, 逐级覆盖 $P,P^2,P^3$ 块 (B p.9–10; OSTEP 40 §40.3). $B=4$ KiB, $e=4$ → $P=1024$, $D=12$: $48\text{ KiB}+4\text{ MiB}+4\text{ GiB}+4\text{ TiB}$; 不装三级时上限「只有」 $\approx4.004$ GiB.
- **$2L+1$** — 每层目录各算「读 inode + 读数据」2 次, 末尾再读 1 次目标 inode; 目标不存在 (create) 时减 1 (OSTEP 40 §40.6; B p.16). $L=3$ (路径 `/home/c3230a/overview.txt`: 分量 `home`,`c3230a`,`overview.txt`, **不含根**) → $2\times3+1=$ **7** 次.
- **5 / 6** — 分配型 write: 读位图、写位图、读 inode、写 inode、写数据块; create: 读 inode 位图、写 inode 位图、写新 inode、写目录数据、读目录 inode、写目录 inode (OSTEP 40 §40.6 命题 40.5/40.6).
- **PS3 Q3 口径** — 1 TiB $=2^{40}$ B, 4 KiB 块 → $T=2^{28}$ 块; 若「一块配一 inode」, 元数据 $=\frac{D}{16}+\frac{D}{32768}+\frac{D}{32768}=\frac{1025D}{16\,384}$ 块; 取 $D=T$ 得 $16\,793\,600$ 块 $=64.06$ GiB $=6.26\%$ (inode 表独占 $1/16=6.25\%$). 对照: 同容量 FAT 只要 $2^{18}=262\,144$ 块 ($1/1024\approx0.098\%$) — **每块一个 inode 比 FAT 贵 64 倍**.
- 单位: $1$ KiB $=2^{10}$, $1$ GiB $=2^{30}$, $1$ TiB $=2^{40}$ (不是 $10^{12}$); 磁盘寻址按 512 B 扇区, 故字节地址还要再除以 512 得扇区号.

### 0.4 3 秒判断题

| 看到 | 就答 |
|---|---|
| 「I/O 的最小单位」 | **逻辑块** (4 KiB); 扇区是物理单位 |
| 「平均旋转延迟」 | **半圈** $30/R$ 秒, 不是一圈 |
| 「SSD 的擦除单位」 | **块** (128 页), 不是页 |
| 「目录里存了什么」 | 名字 → 低级标识; 属性在 **inode** 里 |
| 「删了一个硬链接」 | 只**减引用计数**, 归零才释放 |
| 「符号链接的 size」 | **目标路径名长度**; `Blocks: 0` 表示内联 |
| 「硬链接能指目录 / 跨分区吗」 | **都不能**; 符号链接都能 |
| 「冷缓存 open 几次读」 | $2L+1$ |
| 「读文件要查 bitmap 吗」 | **不要**; 只有**分配**才碰位图 |
| 「写一个新块几次 I/O」 | **5**; create 是 **6** |
| 「删 FAT 中间块」 | **3 写 0 读**; 跨 FAT 块则 4 写 |
| 「日志先写哪」 | 先写 **log**, 再写最终位置 (WAL) |
| 「崩溃后重放谁」 | **committed 但未 completed** 的事务 |

---

## 1. 术语表 (中英)

| 中文 | English (缩写) | 一句话定义 | 易混 / 注意 |
|---|---|---|---|
| 文件 | file | 有名字的持久**字节线性数组**, 带一个低级标识 | 系统视角一定有 inode 号, 不只是「磁盘上的字节」 |
| 目录 | directory | 内容为「名字 → 低级标识」映射表的**文件** | 也是文件 (有 inode 与数据块); 但禁止直接 `write` |
| 目录项 | directory entry (dirent) | 目录里一条 `(名字, 低级标识)` 记录 | vsfs 布局为 `inum/reclen/strlen/name`; `inum=0` 是空槽 |
| 低级标识 | low-level id / i-number | 文件系统内唯一标识文件的数字 | Unix = inode 号; Windows = file reference number |
| 索引节点 | inode (index node) | 每文件一份的元数据 + 块指针 | **不含名字**; 名字在目录项里; 可有多个名字 |
| 文件控制块 | file control block (FCB) | 元数据载体的通称 | Unix 的 FCB 就是 inode, NTFS 叫 file record |
| 硬链接 | hard link | 指向**同一 inode** 的**另一个目录项** | 不复制数据; 不能指目录/跨分区 |
| 符号链接 | symbolic link (symlink, soft link) | 内容是**目标路径名**的**另一个文件** (类型 `l`) | 会**悬空**; size = 路径长度 |
| 引用计数 | reference count (link count, nlink) | 有多少目录项指向该 inode | `unlink` 只减 1; 归零才释放; 打开的文件句柄也算一份引用 |
| 悬空引用 | dangling reference | 符号链接的目标路径已不存在 | 报 `ENOENT`; 硬链接不会悬空 |
| 超级块 | superblock | 整个文件系统的参数: inode/块总数、各结构位置、魔数 | 通常在**块 0**; 挂载时**先读它** |
| 超级块副本 | redundant superblock | 分布多处的 superblock 备份 | 防块 0 损坏 (ext2 按块组备份) |
| inode 表 | inode table | 盘上 inode 的**数组** | **inode 号就是它的下标**; 表满则无法建文件 |
| inode 位图 | inode bitmap | 每 **inode** 一位, 标空闲/占用 | 位数 = inode 数 |
| 数据块位图 | data block bitmap | 每**数据块**一位 | 位数 = 数据块数; 别与 inode 位图混 |
| 位图 | bitmap | 用 bit 标记对象状态的数组 | vsfs 口径 **0 = 空闲, 1 = 已用** |
| 直接指针 | direct pointer | inode 里直接指向数据块的指针 (典型 12 个) | 覆盖 $12\times4$ KiB $=48$ KiB |
| 间接指针 | indirect pointer | 指向「装满指针的块」的指针 (一/二/三级) | 间接块是**元数据**, 不计入文件数据大小 |
| 间接块 | indirect block | 存放指针的数据块 | 读大文件时每层多一次 I/O |
| 多级索引 | multi-level index | 直接 + 单/双/三级间接组成的**不平衡树** | 为「大多数文件很小」优化 |
| 文件分配表 | file allocation table (FAT) | 全卷一张「块号 → 下一块」的表 | **每块一项**; FAT 没有真正 inode, 硬链接难做 |
| 簇 | cluster | FAT 的分配单位 (= 块) | 簇越大表越小, 但内部碎片越大 |
| 链式分配 | linked allocation | 每个数据块末尾存「下一块」指针 | 读第 $n$ 块要 $n+1$ 次块读 |
| 区段 | extent | 一个指针 + 一个长度 (块数) 的连续区间 | ext4/XFS 用; 比逐块指针紧凑 |
| 空闲链表 | free linked-list | 每个空闲块内存下一个空闲块号 | 每次分配**至少 1 次读** |
| 空闲块列表 | free block-list | 一块存 $n-1$ 个空闲块号 + 1 个 next 指针 | 一次读拿到 $n-1$ 个; 易不连续 |
| 预分配 | pre-allocation | 一次预留 8 块连续空间 (ext2/3) | 提升顺序性, 代价是浪费 |
| 打开文件表 | open file table (OFT) | **系统级**表, 记 inode / 偏移 / 模式 / refcnt | 每进程 fd 表指向它; `fork` 只增引用计数 |
| 文件描述符 | file descriptor (fd) | 进程 fd 表的**下标** (小整数) | **不是结构体**, 只是索引 |
| 访问控制表 | access control list (ACL) | 逐用户/逐组的权限列表 | 与 mode 位并存; ACL 决定「能否打开」 |
| 挂载 | mount | 把某文件系统接到目录树的某点 | 挂载时读 superblock 得到全部参数 |
| 一致性检查 | fsck / chkdsk | 扫 inode 重建空闲位图、修计数 | 修不了已被覆盖的**内容** |
| 日志 | journaling (write-ahead logging, WAL) | 先写 log 再写最终位置的事务机制 | **committed ≠ completed** |
| 缓存 | cache | 用内存留住读过的块 | 读 I/O **可完全消失** |
| 缓冲 | buffering | 延迟写、攒批再落盘 (5–30 s) | 写**不会消失**, 掉电会丢 |
| 硬盘 | hard disk drive (HDD) | 磁介质块设备 | platter / surface / track / sector / cylinder |
| 寻道时间 | seek time | 磁头移到目标磁道 (0.5–2 ms) | 只有**换柱面**才付 |
| 旋转延迟 | rotational latency | 目标扇区转到磁头下方 (≈2 ms) | 平均**半圈** |
| 传输时间 | transfer time | 读写整块并传输数据 | 与块数近似线性 |
| 固态硬盘 | solid-state drive (SSD) | NAND 闪存的块设备 | 页读写 / 块擦除 |
| 闪存翻译层 | flash translation layer (FTL) | 逻辑块 → 物理页/块的映射层 | 做磨损均衡与垃圾回收; 异地写 |
| 磨损均衡 | wear leveling | 把擦写均匀摊到全盘块上 | 单块寿命约 $10^5$ 次 |
| 写放大 | write amplification | 实际写入量 / 请求写入量 | 原地改一页 $\approx P$ 倍 (128) |

---

## 2. 机制详解

### 2.1 HDD 几何与三类延迟

- **要解决的问题 (Crux)**: 一个「块号」怎样变成物理位置, 而一次访问又贵在哪?
- **机制与步骤**: 块设备只暴露 **0 到 $N-1$ 的逻辑块** (A p.5), 驱动把块号翻成三维: 设每柱面 $H$ 磁头、每磁道 $S$ 扇区, 则 $\text{cyl}=\lfloor b/(HS)\rfloor$, $\text{head}=\lfloor (b\bmod HS)/S\rfloor$, $\text{sector}=b\bmod S$ (C-H-S 序). 层次是 **盘片 (platter) → 盘面 (surface) → 磁道 (track) → 扇区 (sector)**, **柱面 (cylinder)** 是不同盘面上同半径磁道的竖切集合. 访问 = **寻道 + 旋转 + 传输**: $T=T_{\text{seek}}+T_{\text{rot}}+T_{\text{transfer}}$ (A p.6–8).

| 指标 | 定义 | 典型值 |
|---|---|---|
| 寻道时间 (seek time) | 磁头移到目标磁道 | 平均 0.5–2 ms |
| 旋转延迟 (rotational latency) | 等目标扇区转到磁头下 | 约 2 ms (= 半圈) |
| 传输时间 (transfer time) | 读完/写完并传走 | 与数据量/接口有关 |

- **代价与失效模式**: 随机读 $k$ 块要付 $k$ 次 (seek + rot); 顺序读只付一次, 这就是**碎片整理** (把相关数据放到连续扇区) 与**磁盘调度** (重排请求顺序) 的全部理由. 平均旋转延迟按**半圈**算: $\mathbb{E}[T_{\text{rot}}]=\frac{1}{2}\cdot\frac{60}{R}=\frac{30}{R}$ 秒 — 7200 RPM → 8.33 ms/圈 → **4.17 ms**; 15000 RPM → **2 ms**.
- **边界**: 柱面置换只换**磁头** (电子动作, 几乎免费), 换柱面才付 seek; 所以按柱面组织数据能省寻道. SSD 无机械部件, 这三项延迟**都不适用** — 对 SSD 做传统碎片整理无益且有害 (白耗擦写寿命).

### 2.2 SSD 与 FTL

- **要解决的问题 (Crux)**: 闪存**只能按页写、按块擦**, 且每块擦写次数有限; 怎样在「不许页内重写」的介质上提供块接口?
- **机制与步骤**: 单元 (cell) → **页 (page)** (4/8 KiB, 读写单位) → **块 (block)** (常见 128 页) → **平面 (plane)**; **块是擦除的最小单位** (A p.10–11). **FTL** 把逻辑块映射到物理页, 写入时**异地写 (out-of-place)** 到新页、把旧页标无效, 后台**垃圾回收**搬有效页再擦块; **磨损均衡**把擦写摊到全盘.
- **代价与失效模式**: 原地改一页的**最坏**代价 $\approx P\,T_r+T_e+P\,T_w$, 写放大 $\approx P$; 数值 $P=128$, $T_r=50\,\mu$s, $T_e=2$ ms, $T_w=200\,\mu$s → $6.4+2+25.6\approx34$ ms, 而写一页只要 0.2 ms — **慢 170 倍**. 失效模式: 写放大过高会同时吃掉带宽与寿命.
- **边界**: FTL 的「异地写 + 延迟回收」把这次合并**推迟**了, 但总工作量不变 (只是摊薄); 因此 SSD 上仍应**按块/页对齐**、减少随机小写.

### 2.3 文件抽象与系统调用

- **要解决的问题 (Crux)**: 应用只应看到「名字 + 字节流」, 不该看到盘面/磁道; 那么「打开、读、写、创建、删除」各要动哪些盘上结构?
- **机制与步骤**: 文件 = **字节线性数组 + 低级标识** (A p.13); 操作集为 **open / close / create / delete / write / read** (A p.15), 其中 `write` 从**当前文件指针**起改, `read` 只推进指针. 打开时: 路径遍历 → 权限检查 → 在**打开文件表 (OFT)** 建表项 → 返回**文件描述符 (fd)**; 三层结构是「**每进程 fd 表 → 系统级 OFT → inode**」(OSTEP 39 §39.4). 每次访问还要再看 OFT 表项里的**能力 (capability)**.
- **代价与失效模式**: 冷缓存 `open` $=2L+1$ 次读; 分配型 `write` 5 次; `create` 6 次; 读 3 个块还要为每块更新 `atime` → $3\times3=9$ 次 (OSTEP 40 §40.6). 失效: 只读打开后仍尝试写 → 被拒 (即使 inode 权限允许写).
- **边界**: **读不碰分配结构** — inode 已指向该块, 无需再查位图; 只有**需要分配**时才碰位图. `close` 通常**无磁盘 I/O**; `rename` 只改目录项, **不搬数据** (与文件大小无关, 命题 9.1).

### 2.4 目录与路径解析

- **要解决的问题 (Crux)**: 人类用字符串名字, 系统用 inode 号; 两者怎样对上, 又要付几次 I/O?
- **机制与步骤**: 目录的内容是**符号表**: `名字 → 低级标识` (A p.17); 每个目录至少有 `.` (自己) 与 `..` (父) 两项; 目录树从根 `/` 起, **绝对路径 = 工作目录 + 相对路径** (A p.18–19); 解析就是从根开始, 逐段「读该目录 inode → 读该目录数据 → 找到下一段的号」. 目录的 `nlink` = 2 + 子目录数.
- **代价与失效模式**: 冷缓存 `open` $=2L+1$ (命题 19.1); 路径深 ($L$ 大) 或目录大 ($m$ 项, 线性扫描) 都变慢. 失效: 深路径 `/1/2/.../100/file` 的 $L=100$ → **201 次读**.
- **边界**: 目录**是**文件 (有 inode、数据块、可能还有间接块), 但**禁止应用直接 `write`** — 否则可伪造「名字 → 任意 inode 号」绕过权限; 只能经 `mkdir`/`link`/`unlink`/`rename` 间接改. `rmdir` 要求目录为空 (只含 `.` 与 `..`), 否则 `ENOTEMPTY`; `rm -rf` 是用户态递归.

### 2.5 硬链接 vs 符号链接

- **要解决的问题 (Crux)**: 让「另一个位置也能到同一个文件」; 但删掉原名字后, 新名字还算数吗?
- **机制与步骤**: **硬链接** `ln t n` 只是在目录里**再加一条表项**, 指向**同一个低级标识**, 文件**完全没被复制**, 同时 inode 的**引用计数 +1**; `unlink` 减 1, **只有归零才释放 inode 与数据块** (A p.20). **符号链接** `ln -s t n` 创建**另一个文件** (类型 `l`), 其**数据就是目标路径名**; 访问时内核读该字符串再**重新解析** (A p.21).
- **代价与失效模式**: 符号链接**每次访问都要多一次路径解析** (多跳一层), 且删掉目标后**悬空** (`ENOENT`); 硬链接无额外解析开销, 但**不能指目录** (会造出环, 破坏遍历与计数) 且**不能跨分区** (inode 号只在单个文件系统内唯一).
- **边界**: 符号链接的 `size` = **路径名长度** (`/usr/src/linux` 恰好 14 → `Size: 14`), `Blocks: 0` 表示短路径**内联**在 inode 里 (fast symlink), 不占数据块; 其权限位恒为 `lrwxrwxrwx` 且**被忽略**, 访问控制看目标; `ls -l` 用 `lstat` (显示 `->`), `ls -lL` 才跟随; 链接嵌套有上限 (Linux 通常 40, 超了报 `ELOOP`).

| | 硬链接 (hard link) | 符号链接 (symbolic / soft link) |
|---|---|---|
| 本质 | **同一 inode** 的另一个目录项 | **另一个文件**, 数据是路径串 |
| 占空间 | 一个目录项 | 一个 inode (+ 短路径可内联, 0 数据块) |
| 删原文件 | 仍可用 (计数减 1) | **悬空** |
| 跨分区 / 指目录 | 都**不可** | 都**可** |
| 引用计数 | 目标 inode 的 `nlink` +1 | 不影响目标 |
| 大小 / 权限 | 与原文件相同 (同一 inode) | 路径长度 / 恒 777 被忽略 |

### 2.6 inode 多级索引 (12 直接 + 1/2/3 级间接)

- **要解决的问题 (Crux)**: inode 只有一个, 文件却可以很大; 怎样用**固定大小的 inode** 支持**极大文件**, 同时不为小文件浪费?
- **机制与步骤**: inode 存 $D=12$ 个**直接指针**、1 个**一级间接**、1 个**二级间接**、1 个**三级间接** (B p.9–10; OSTEP 40 Fig 40.1 的 `i_block[15]`, 60 B = 15 个 4 B 指针). 每块装 $P=B/e$ 个指针 → 覆盖 $D+P+P^2+P^3$ 块.

| 层级 | 覆盖数据块 | 4 KiB 块 / 4 B 指针 |
|---|---|---|
| 12 直接 | $12$ | 48 KiB |
| 一级间接 | $1024$ | 4 MiB |
| 二级间接 | $1024^2=1\,048\,576$ | 4 GiB |
| 三级间接 | $1024^3$ | 4 TiB |
| **合计** | $1\,074\,791\,436$ | **4.004 TiB** |

- **代价与失效模式**: 读逻辑块 $n$ 要**逐层读间接块**: $n\le11$ → 1 次; $12\le n\le1035$ → 2 次; $\le1\,049\,611$ → 3 次; 更大 → 4 次 (命题 16.2). 失效: 大文件的块**散布全盘**, 且每层间接都是一次额外 I/O; 若 inode 不在内存则各再加 1.
- **边界**: 间接块是**元数据**, 不计入「文件数据」; 问「文件占多少块」要另加 $1+(1+P)+(1+P+P^2)$ 个间接块. 由 inode 号定位: `blk = inum*s/B`, `sector = (blk*B + inodeStartAddr)/512`; 例 inode 表起点 12 KiB、inode 256 B、块 4 KiB → inode 32 在**块 2、扇区 40** (OSTEP 40 §40.3).

### 2.7 链式 / FAT / 索引三种分配

- **要解决的问题 (Crux)**: 「文件的第 $k$ 块在盘上哪里」这件事, 指针该放在哪?
- **机制与步骤**: **链式**: inode 只存首块, **每个数据块末尾**存下一块指针, 末块存 EOF. **表 (FAT)**: inode/目录项存**首块**, 首块号作**表下标**查下一块, 末项为 **null/EOC**, 空闲块标 **FREE**. **索引**: 指针集中在 inode + 间接块.
- **代价与失效模式**: 链式读第 $n$ 块 $=n+1$ 次块读 (**前 $n$ 次只为取指针**); 断链即丢后续全部数据. FAT 若**整表在内存**, 跟链 0 次 I/O, 读一块只需 1 次数据读; 表不在内存则最坏 $n+1$ 次表读. FAT 的代价是**表大小 ∝ 卷大小** (每块一项). 索引的代价是每层间接块一次 I/O.
- **边界**: FAT **没有真正的 inode** (元数据在目录项), 故**硬链接难以实现**; FAT 表损坏影响全卷, 间接块损坏只影响一段. 现代折中是**区段 (extent)** (指针 + 长度), 见 ext4/XFS.

| 维度 | 链式 | FAT (表) | 索引 |
|---|---|---|---|
| 指针位置 | 每个数据块里 | 全卷一张表 | inode + 间接块 |
| 读第 $n$ 块 | $n+1$ | 表在内存 1; 否则最坏 $n+1$ | 1/2/3/4 |
| 空间开销 | 每块一点 | 每块一项 | 每文件少量 + 间接块 |
| 代表 | 早期系统 | FAT12/16/32 | ext2/3/4, NTFS |

### 2.8 空闲空间管理: bitmap 与两种链表

- **要解决的问题 (Crux)**: 建文件/写新块时要**快速找到空闲块**, 且要尽量拿到**连续**的一段.
- **机制与步骤**: **位图 (bitmap)**: 每块 1 位, 0 空闲 1 已用; 位数 $=x$, 字节 $=\lceil x/8\rceil$, 块 $=\lceil x/(8B)\rceil$ (B p.13). **空闲链表**: 空闲块内存下一空闲块号, 从链头分配. **空闲块列表**: 一块存 $n-1$ 个空闲块号 + 1 个 next 指针, 一次拿一大批 (B p.14–15). **预分配**: ext2/3 建文件时找 **8 块连续**空闲一次给出.
- **代价与失效模式**: 位图的代价是**可能要扫整个位图**才找到一个空闲块; 空闲链表**每次分配至少 1 次磁盘读** (要读该块才知道 next); 空闲块列表快, 但文件**很可能不连续**. 预分配的代价是浪费空间与外部碎片.
- **边界**: 一个 bitmap 块覆盖 $8B$ 个对象 (4 KiB → **32 768** 块 $=128$ MiB), 这在反推容量时最好用; **inode 位图与数据位图是两张表**: 前者位数 = inode 数, 后者 = 数据块数 (PS3 Q3 里两者恰好相等, 因为题设「一块配一 inode」, 是特例而非常态).

### 2.9 缓存与缓冲

- **要解决的问题 (Crux)**: 上述计数动辄几十次 I/O; 怎样把「次数」压下去, 又付出什么?
- **机制与步骤**: 用主存缓存 inode、目录块、数据块 (A p.9 的 disk cache buffer; B p.17). 早期是**固定大小缓存** (启动时约占内存 **10%**, 静态分区); 现代是**统一页缓存 (unified page cache)** — VM 页与文件页共用一个缓存, 按需动态分配 (OSTEP 40 §40.7). 写用**写缓冲**, 延迟 **5–30 s** 再落盘.
- **代价与失效模式**: 缓存让**读**几乎免费 (首次 `open` 7 次读, 之后**同目录再开几乎 0 次**); 但**写不会消失**, 最终必须落盘 — 风险是崩溃丢**尚未落盘**的更新 (持久性/性能权衡). 静态分区的失效是「文件系统用不到 10% 时, 那些页也不能给别人」.
- **边界**: 写缓冲的三项收益是**批量合并 / 调度 / 避免写** (建完就删可完全不写). 需要立即持久就走 `fsync()`, 或 **direct I/O** 绕开缓存, 或裸盘接口; 数据库通常不接受默认权衡.

### 2.10 日志 (journaling) 的 write-ahead 顺序

- **要解决的问题 (Crux)**: 一次 `create` 要改**目录 inode、目录数据、inode 位图、数据位图、空闲计数、新 inode、新数据块** — 多块更新**不是原子的**, 中途掉电就留下「inode 已分配但位图没标」「目录项已写但 inode 未初始化」等不一致 (B p.20).
- **机制与步骤**: 把每次更新当作**事务 (transaction)**, 打**序列号**, 先全部写进盘上**预分配**的**日志 (log)**; 事务**写进日志即 committed**; 之后才写最终位置, 写完后记 **completed** 以便复用日志空间 (B p.22). 顺序是 **先 log → 再最终位置** (write-ahead logging, WAL). 恢复时扫日志, 对 **committed 但未 completed** 的事务**按序重放 (replay)** (B p.23).
- **代价与失效模式**: 每次更新多写一次日志 (写放大); 若顺序反了 (先写数据后写日志), 崩溃时日志无法恢复已写的一半, 性质**直接破坏**. 还有**部分写**风险 (可用校验和/双写缓解).
- **边界**: 两种模式 — **记录所有更新 (含数据块)** 与 **只记 metadata**; 后者快但可能留下「数据是旧的、元数据是新的」. 日志与 **fsck / backup** 互补: 日志管**原子性** (恢复快, 只扫日志), fsck 管**结构不一致** (全盘扫, 慢), backup 管**丢失/误删**.

| 机制 | 解决什么 | 典型开销 | 恢复速度 |
|---|---|---|---|
| 备份 (backup) | 数据丢失/损坏 (含误删) | 周期性, 占空间 | 慢 (要回拷) |
| fsck | 结构不一致 (位图/计数/目录项) | 全盘扫描 | 慢 (与卷大小成正比) |
| 日志 (journaling) | 崩溃时的**原子性** | 每次更新多写一份日志 | 快 (只扫日志) |

---

## 3. 考点与辨析

### 3.1 考点清单

| 考点 | 题型 | 概率 | 答题落点 |
|---|---|---|---|
| FAT / bitmap 各占多少块 | 15 分计算 | **极高** (2023 Q7a/b) | 先 $N=S/B$; FAT $\lceil Ne/B\rceil$; bitmap $\lceil N/(8B)\rceil$; 说 32:1 |
| 删中间块的 I/O 次数 | 计算 + 说明 | **高** (2023 Q7c) | 只改 3 个**盘上块** → 3 写 0 读; 跨块 4 写 |
| 符号链接 vs 硬链接的块访问 | 计算 + 解释 | **高** (2021 Q6a) | 硬链接一遍遍历; 符号链接多一次「读链接 + 重解析」 |
| tabular vs multi-level 性能 | 比较 + 论证 | **高** (2021 Q6b) | 随机访问看「能否直接定位」; 顺序访问看「元数据可否预读/摊薄」 |
| 链接 / read / fd / 目录 四判断 | 选择题 | 中高 (2021 Q1(8)) | 见 §4.1; 三个错项各有独立理由 |
| inode 多级索引上限 | 计算 | 中高 | $N_{\max}=D+P+P^2+P^3$; ≈4 TiB |
| inode 数 / inode 表块数 / 元数据占比 | 计算 | 中 (PS3 Q3) | $\lfloor b_IB/s\rfloor$; $\frac{1025D}{16384}$; 6.26% |
| HDD 三类延迟与平均旋转 | 计算/简答 | 中 | $\frac{30}{R}$ 秒; 7200→4.17 ms |
| SSD 页/块与写放大 | 简答 | 中 | 擦除以块; 放大 $\approx P$ |
| 日志的 WAL 顺序与 committed | 简答/判断 | 中高 | 先 log 后最终位置; 重放未 completed |
| 缓存后 open 为何 0 次 | 情景简答 | 中 | 目录 inode 与数据都在缓存 |

### 3.2 讲内辨析

1. **目录 vs 文件**: 目录**就是**文件 (有 inode、数据块, 甚至间接块), 但内容是映射表, 且**内核禁止应用直接 `write`** — 否则可伪造「名字 → 任意 inode 号」绕过权限.
2. **硬链接 vs 符号链接**: 唯一判据是「**存 inode 号, 还是存路径名**」. 存号 ⇒ 不依赖名字存在 (删原名仍在), 但只能同分区、不能指目录; 存名 ⇒ 跨分区、可指目录, 但会悬空, 且每次多一次解析.
3. **data bitmap vs inode bitmap**: 位数分别等于**数据块数**与 **inode 数**. 只在「一块配一 inode」的题设 (PS3 Q3) 下才相等; 别把 $N$ 拿去算 inode 位图.
4. **FAT vs inode 式索引**: 前者把「块映射」放**全卷一张表**, 表大小 ∝ 卷, 且无 inode 故硬链接难做; 后者放**每文件的 inode + 间接块**, 元数据**按需分配**. 1 TiB 下: FAT $0.098\%$ vs 「一块一 inode」的元数据 $6.26\%$ — 差 64 倍.
5. **链式 vs FAT**: 同一条链, 只是指针从**数据块里**搬到**表里**; FAT 的好处**全部来自「表可整表缓存」**, 不是来自算法本身.
6. **读 vs 写的 I/O 不对称**: 读**不碰**分配结构 (inode 已有指针); 写要改位图与 inode. 所以「读 3 个块 = 9 次」时那 9 次是 inode/数据/atime, 与位图无关.
7. **缓存 vs 缓冲**: 缓存 (cache) 让**读**的 I/O 消失 (可到 0); 缓冲 (buffering) 只让**写**变快、变少, 但**不会消失**, 代价是掉电丢数据.
8. **日志 vs fsck vs 备份**: 事前记 / 事后修 / 防丢失; 日志不防磁盘坏, fsck 修不了被覆盖的内容, 备份不保证结构一致.
9. **静态 vs 动态分区**: 固定 10% 更**可预测**、实现简单; 统一页缓存**利用率**更高, 但被占的资源可能要很久才收回; 无普适最优.
10. **3 写还是 4 写**: 「删中间块」的次数取决于**改了几个盘上块**, 不取决于用 FAT 还是 inode — 元数据全在内存时, vsfs 的 inode 式**同样是 3 写**.

### 3.3 常见错误

1. 把**逻辑块** (4 KiB) 当**扇区** (512 B): I/O 单位是逻辑块, 块再映射到扇区.
2. 柱面说成「一个盘面上的圈」: 柱面是**不同盘面上同半径磁道的集合**.
3. 平均旋转延迟算成**一圈**: 均匀随机位置下是**半圈** $30/R$ 秒.
4. 访问时间只算 seek: 还漏了 rotational latency 与 transfer time.
5. SSD 的擦除单位写成**页**: 读/写是页, **擦除是块** (128 页).
6. SSD 写放大按 1 算: 原地改一页要读整块、擦块、写回整块, 放大 $\approx P$.
7. 以为 SSD 也该做碎片整理: 无寻道, 白耗擦写寿命.
8. 把目录说成「特殊容器, 不是文件」: 目录**就是文件**.
9. 以为元数据全在目录: 只有「名字 → 号」在目录, 其余**大部分在 inode/FCB**.
10. 以为改名要复制数据: `rename` 只改目录项, inode 与数据块不动.
11. 把硬链接当复制文件: 不复制, 只是**另一个目录项指向同一 inode**.
12. 以为删一个硬链接就删数据: 只有**引用计数归零**才释放.
13. 符号链接的 `size` 当成目标文件大小: 是**路径名字符串长度**.
14. 以为 `ls -l` 会跟随符号链接: 要 `ls -lL` (或 `stat` 而非 `lstat`).
15. FAT 说成「每文件一项」: 是**每数据块一项**, 故表大小与卷块数成正比.
16. FAT 块数**下取整** / bitmap 忘了除以 8: 必须 $\lceil\cdot\rceil$, 位 → 字节 → 块.
17. 说 FAT 块数 = bitmap 块数: 32 位项 vs 1 位, 应差 **32 倍**.
18. 删中间块只数「改了几个字段」: 要数**改了几个盘上块**, 并问「是否同块」「是否在内存」.
19. `open` 读次数写成目录层数 $L$: 是 $2L+1$ (根 2 + 中间每层 2 + 目标 inode 1).
20. 以为有权限就一定能写: 还要看 `open` 模式; 只读打开后写会被拒 (capability).
21. 把 fsck 当备份: fsck 修结构不一致, 不能恢复被覆盖的**内容**.
22. 日志写在数据之后: 必须先 log 后最终位置 (WAL), 否则崩溃无法恢复.
23. 以为读文件也要查 bitmap: 不用; 只有**分配**才查.

---

## 4. 真题接口

### 4.1 映射表

| 年份 / 题 | 问什么 | 本手册 |
|---|---|---|
| 2023 Q7(a) | 64 GiB / 4 KiB / 32 位项: FAT 占多少块 | §0.3, §2.7 → **16384** |
| 2023 Q7(b) | 同上: 数据位图占多少块 | §0.3, §2.8 → **512** (32:1 校验) |
| 2023 Q7(c) | 200 块文件删第 99 块: 读写次数 | §2.7, §4.2 → **3 写 0 读** |
| 2021 Q1(8) | 硬链接/符号链接、read 阻塞、fd 是结构?、目录与 unlink/rmdir | §2.4, §2.5, §2.9 → 错项 **A B C** (硬链接不可能「目录↔文件」; `read` 命中缓存不阻塞; fd 只是下标, 不是结构) |
| 2021 Q6(a)(i) | 符号链接 `/home/c3230/bin/monitor` → `/usr/bin/monitor`, 打开 + 读第 3 块 | §2.5, §4.2 → **16** (口径见下) |
| 2021 Q6(a)(ii) | 同一路径改成硬链接, 同上 | §2.5 → **10** |
| 2021 Q6(b)(i) | 大文件**随机**访问: tabular vs multi-level 谁快 | §2.7 → **multi-level** (论证见下) |
| 2021 Q6(b)(ii) | 大文件**顺序**访问: 谁快 | §2.7 → **tabular** (论证见下) |
| PS3 Q3(a)(b) | 1 TiB / 4 KiB 块数; inode 表块数 $D/16$ | §0.3, §2.8 |
| PS3 Q3(c)(d) | inode bitmap 与 data bitmap 各 $D/32768$ 块 | §2.8 |
| PS3 Q3(e)(f) | 元数据 $\frac{1025D}{16384}$ 块; $D=T$ 时 **6.26%** | §0.3 |

> **2021 Q6(a) 的口径 (题面: 每个目录的 inode 各占不同块; 只有 superblock 在内存; 缓存最近访问过的数据块与元数据)**: 符号链接 = 遍历 `/home/c3230/bin` 的 4 层 (8) + 链接自身 inode (1) + 链接数据块 (1) = 10, 再从根重解析 `/usr/bin` (root 已缓存, 0) 加 `usr`、`bin` 各 2 次 (4) + 目标 inode (1) = 5, 最后读第 3 块 (inode 已在内存, 直接指针) 1 → 合计 **16**. 硬链接直接命中目标 inode: 8 + 1 = 9, 再 1 次读数据 = **10**; 差 6 = 读链接数据 (1) + 重解析 `usr`/`bin` (4) + 再读目标 inode (1). **边界**: 若按 fast symlink 内联口径 (路径 ≤60 B, slides 的 `Blocks: 0`) 则链接数据为 0, 答案为 **15**; 若 root 不入缓存, 只有符号链接的重解析 +2 (**硬链接不变**). 无官方答案, 两种口径都要写假设.

> **2021 Q6(b) 的论证 (题面: clean start, 相关结构都不在内存)**: **随机**访问第 $k$ 块 — multi-level 只需 inode + 至多 3 个间接块 (≤4 次, **与 $k$ 无关**); tabular 必须从**首块**沿链走, 表不在内存时最坏 $k$ 次表读 (表连续存放时 $\lceil k/K\rceil$, $K=1024$), **随 $k$ 线性增长** → **multi-level 快**. **顺序**访问 — 两者都把元数据摊薄到约 $1$ 次/1024 块, 但 tabular 的后继指针在表里**连续存放**, 一次读拿到 1024 个后继且可预读; multi-level 每到一层边界都要读一个**散布在数据区**的间接块 (大文件还要跨一/二/三级), 故纯顺序读以 **tabular** 略优. **但要写前提**: 一旦允许 FAT 整表常驻内存 (32 GiB 卷的 FAT 只 32 MiB), 随机访问的差距就大幅缩小.

### 4.2 3 分钟答题模板

**模板 1: FAT / bitmap 块数**

1. **先换单位 (二进制)**: 64 GiB $=2^{36}$, 1 TiB $=2^{40}$ (不是 $10^{12}$), 4 KiB $=2^{12}$.
2. **算 $N=S/B$** 并写出来 (e.g. $2^{24}$); 这一步错, 后面全错.
3. **FAT**: 字节 $=Ne$ → 块 $=\lceil Ne/B\rceil$; 若题给**位宽** $w$ 就用 $\lceil Nw/(8B)\rceil$.
4. **bitmap**: 位 $=N$ → 字节 $=N/8$ → 块 $=\lceil N/(8B)\rceil$.
5. **校验**: FAT:bitmap $=8e:1$ ($e=4$ → 32:1); $16\,384=32\times512$ ✓.
6. 若问 **inode 表**: 块 $=\lceil M_Is/B\rceil$ ($M_I$ = inode 数), **别用 $N$**; 两个 bitmap 的位数分别用 $M_I$ 与 $N$.
7. 收尾一句: 「不足一块按一块计」+ 单位 (块 / MiB).

**模板 2: I/O 次数**

1. **先问三句**: 是**读**还是**写**? 哪些结构**已在内存**? 各结构**是否同块**?
2. **画表**: 步骤 | 读/改什么 | 在内存? | I/O. 表一画, 分数就来.
3. `open`: $2L+1$; 若目标是**新建**, 少读一次目标 inode → $2L$ (再 $+6$ 才是 create 全价).
4. **分配型 write**: 5 = 位图 R/W + inode R/W + 数据 W.
5. **create**: 6 = inode 位图 R/W + 新 inode W + 目录数据 W + 目录 inode R/W.
6. **删中间块**: FAT 块 + bitmap 块 + FCB = **3 写**; 两项**跨 FAT 块**加 1 写; 某结构**不在内存**加 1 读; 要求**擦除**数据再加 1 写.
7. 校验: **写次数 = 改了几个盘上块**; **读次数 = 碰了几个不在内存的块**.

**模板 3: 链接 vs 硬链接路径解析**

1. **列路径段**, 每段「读 inode + 读数据」各 1 次, 起点是 root; 已缓存的段记 0 (要明确说出「root 已缓存」).
2. **硬链接**: 命中目录项就直接得到**目标 inode** → 一遍遍历 + 读目标 inode; 共 $2L+1$ (不含数据).
3. **符号链接**: 先读**链接自身** inode (+ 其数据块 = 目标路径串), 再**从根重解析**目标路径; 减去已缓存的段, 加上目标 inode.
4. 记两条边界: fast symlink (≤60 B) **链接数据不占块**; 目标名与链接名同 inode 时, **目标 inode 会被读两次**.
5. **读第 $k$ 块**: $k<12$ → inode 已在内存, 只加 **1 次数据块读**; 落到间接层则每层再加 1.
6. 报答案: `总数 = 遍历 + (重解析) + 数据块`, 并注明假设.

### 4.3 英文答题句式

1. *A hard link is simply another directory entry that maps a new name to the same inode number; no data is copied, and the inode's link count is incremented.*
2. *A symbolic link is a separate file of type `l` whose data is the pathname of the target, so removing the target leaves a dangling reference that fails with `ENOENT`.*
3. *Because a hard link shares the inode, the file is actually deleted only when the link count drops to zero.*
4. *The FAT stores one entry per data block — the number of the next block in the chain — so its size is proportional to the number of blocks on the volume; with 32-bit entries on a 64 GiB volume this is $2^{24}\times 4 = 64$ MiB, i.e. 16384 blocks.*
5. *A bitmap uses one bit per block and therefore needs $\lceil N/(8B)\rceil$ blocks, which is 32 times fewer than a FAT with 32-bit entries (512 versus 16384 blocks).*
6. *Journaling writes all updates of a transaction to the log before they reach their final locations; a transaction is committed once it is in the log, and recovery replays only the committed but not yet completed transactions.*
7. *Caching recently accessed inodes and directory blocks removes almost all I/O from repeated opens, while write buffering only batches writes — it cannot eliminate them, and it loses unflushed updates on a crash.*
8. *With a cold cache, opening a path of depth $L$ takes $2L+1$ disk reads: two per directory level plus one for the target's inode.*
9. *Each allocating write costs five I/Os — read and write the data bitmap, read and write the inode, and write the data block — whereas creating a file costs six.*
10. *Removing a middle block under tabular allocation changes only the FAT chain, the block bitmap and the FCB, so it costs three writes and no reads.*
