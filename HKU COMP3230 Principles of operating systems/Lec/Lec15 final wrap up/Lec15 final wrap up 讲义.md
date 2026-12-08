# Final Wrap-up — 期末串讲 (final wrap-up)

- **来源**: `Lec/Lec15 final wrap up/Lec15 final wrap up.pdf` (**10 页**, 逐页覆盖; p.2 是课程思维导图, p.4 是「HKEAA 认可计算器」搜索截图, 其余为考试安排/范围/建议)
- **课程**: COMP3230B Principles of Operating Systems
- **学习成果**: 覆盖 ILO 1 (OS 结构与核心功能), ILO 2a–2d (进程/线程与 CPU, 内存, 并发, 持久存储), ILO 3 (性能分析), ILO 4 (实践)
- **必读**: 全课讲义 + OSTEP Ch.2–9, 13–22, 26–32, 39–40; Tutorial 与 Assignment 题目
- **位置**: `Lec/Lec15 final wrap up/` (本讲义与 slides 同夹; 是全课收尾讲)
- **承接**: Lec01–Lec14 已分别讲完 **进程/线程 → 并发 → 内存 → 文件** 四条线. 本讲**不引入新机制**, 而是给出**考试形式**, 用一张**课程全景图**把各讲挂回主干, 再用**总表 + 一句话回顾 + 易错点**做最后一遍串讲.

> **怎么用这份讲义**: 先看 §0–§2 确认考试形式与范围, 再用 §4 的总表**自测「每讲一句话」**, 用 §6–§7 的模板**手算一遍**, 最后用 §8–§9 查漏. 开卷考试**不需要背细节**, 但**必须能在 3 分钟内找到并套用**公式/定义.

---

## 0. 一页速览

| 项目 | 内容 (slides 原文口径) |
|---|---|
| 时间 | **2026-12-09 (星期三) 09:30–12:30**, 共 **3 小时** |
| 地点 | **Multi-purpose Area, Level 2, Main Library (New Wing)**; 另设 **Rm 6 / Rm 7 / Rm 8 Library Ext.** |
| 形式 | **开卷 (open book)**: 可带任何**印刷/手写**材料 |
| 计算器 | **必须带**, 且只能用**考试局认可 (approved)** 的型号; 须在卷面填写**品牌与型号** |
| 结构 | **7 题, 共 100 分**; Q1 **判断题 (True/False)**; Q2–Q7 各聚焦一个主题 |
| 范围 | **所有 Lectures, Tutorials, Assignments**; T/F 占 **15%**; Q2–Q7 覆盖 **CPU/进程调度, 并发, 内存管理, 文件系统** |
| 答题 | 写在**指定位置**; 写到页背要**注明并标清题号**; 计算题**写步骤**; 有歧义就**写明假设** |
| 其他 | Past exams 在 **HKU ExamBase**; SFTL 评教 **2026-12-04 前**完成 |

---

## 1. 考试安排 (p.3–5)

### 1.1 时间与地点 (p.3)

- **Time and Date**: 09:30–12:30, **Dec 9, 2026 (Wednesday)**;
- **Venues**:
  - **Multi-purpose Area, Level 2, Main Library (New Wing)**;
  - **Rm 6 Library Ext.**; **Rm 7 Library Ext.**; **Rm 8 Library Ext.**
- 具体到哪一个场, 以考试局/课程最终公布为准; slides 列的是**可用场地集合**.

### 1.2 开卷与计算器 (p.3, p.4)

- **This is an open book examination**: 可带任何 **printed/written materials**;
- **Remember to bring your calculator**;
- 只能用**考试局公布 (approved)** 的计算器; 考生有责任确保计算器**运作正常**, 并在卷面**记录所用品牌与型号**;
- p.4 的截图就是「**hku approved calculator**」的搜索结果, 指向 **HKU Examinations Office** 的 *Approved List of Calculators for Use in ...* — 考前应去该 PDF 核对型号, **不要带未列出的型号**.

### 1.3 答题规范 (p.5)

- **Answer each question in the space provided** (写在题目给的空间里);
- 若要**写到页背**, 必须**清楚注明 (clearly indicate)**, 并**用题号标注续写部分**;
- 这条看似行政, 实际影响得分: 阅卷人找不到续写部分, 等于没写.

---

## 2. 试卷结构与范围 (p.6–7)

### 2.1 结构 (p.6)

- **Total 100 points in Seven questions**; **Answer all questions**;
- **Question 1 — True/False Questions**;
- **Questions 2–7**:
  - 每题**聚焦一个特定主题 (each question focuses on a specific topic)**;
  - 若涉及计算, **show the steps** (必须写步骤);
  - **related to the concepts**: 给一个**情景/场景 (scenario/situation)**, 要求评论或解释与 OS 特性相关的事项;
  - 也可能要求**简短回答 (short answer)**;
- **注意分值分配**: *Don't write too many* — 分值小的题不要写成长篇;
- 若题目**有歧义**, 一定**写下你做的假设 (write down any assumptions)**.

**时间分配建议 (自拟)**: 180 分钟 / 100 分 ≈ **1.8 分钟/分**. Q1 (15 分) 控制在 **20–25 分钟**; Q2–Q7 每题按分值 (通常 10–20 分) 分配 **18–35 分钟**; 留 **15 分钟**检查单位、平局规则与「读/写次数」是否写清.

### 2.2 范围 (p.7)

- **Include all Lectures, Tutorials, & Assignments**;
- **T/F: 15%**;
- **Q2–Q7 的四个主题**:

| 主题 | 对应讲次 | 常见题型 |
|---|---|---|
| **CPU / Process Scheduling** | Lec04–Lec06 | 指标计算, 算法对比, 情景评论 |
| **Concurrency** | Lec07–Lec09 | 改代码, 判断+理由, 死锁/银行家 |
| **Memory Management** | Lec10–Lec13 | 地址翻译, 位数, 页替换手算 |
| **File Systems** | Lec14 | 块数, I/O 次数, 链接, 一致性 |

> **T/F 只占 15 分, 但概念覆盖面最广**: 单核解法不能自动用于多核, `sem_wait/post` 不必同线程, 条件变量不记历史信号, 缺页重试同一条指令等, 都是「一句话判断 + 一句理由」的常见点. 这类题**先判断再写理由**, 理由里点出**反例或机制**, 不要只写「对/错」.

---

## 3. 课程全景图 (p.2)

p.2 的思维导图以 **OS** 为中心, 分出五个分支. 把它当作**索引**: 看到题目先定位分支, 再回忆该分支的机制与策略.

| 分支 | 图上的节点 | 对应讲次 |
|---|---|---|
| **Process and Thread Management** | Scheduling (Terms & Concepts, Scheduling Algorithms), Process (Interrupts, Context Switching, Thread Abstraction, Process Management, Process Abstraction, Unix Signals) | Lec04, Lec05, Lec06, Lec07 |
| **Concurrency and Deadlock** | Synchronization (Semaphores, Mutex Variables, Atomic Instructions, Disable Interrupt, Control Synchronization, Mutual Exclusion), Deadlock (4 Necessary Conditions, Deadlock Prevention, Deadlock Avoidance, Deadlock Detection) | Lec08, Lec09 |
| **Memory Management** | Virtual Memory → Paging (Address Translation, Protection, Page Table → Multi-level Page Table, TLB, Fragmentation), Segmentation, Management Strategies (Free Space Management, Fetch Strategies, Replacement Strategies, Locality) | Lec10–Lec13 |
| **File Management** | File System → Integrity, Access Control, File Organization, Free Space Management, Metadata; Files & Directories | Lec14 |
| **Concepts** | System Calls → User Mode / Kernel Mode; OS Architectures | Lec03 |

**读图方法**:

- 图的**边**表示「上一层用下一层的机制」: 例如 Virtual Memory 用 Paging 做**地址翻译与保护**, Paging 又用 Page Table/TLB 加速, 用 Fragmentation 讨论代价;
- **Management Strategies** 是**策略层**: free space (分段/文件系统都用到), fetch (demand/prefetch), replacement (页替换), locality (为什么缓存有效);
- 考试题若问「这属于哪一层」, 答案通常落在 **mechanism (怎么做)** 与 **policy (选哪个)** 的区分上 (Lec03 的 mechanism vs policy).

---

## 4. 全课总表 (14 讲)

| 讲 | 主题 | 核心机制 | 核心策略/算法 | 必读 | 典型题 |
|---|---|---|---|---|---|
| 01 | Course overview | OS 结构, 课程地图 | — | — | 不直接考 |
| 02 | C programming | 指针/结构体/`malloc`/编译 | — | — | 读代码的工具 |
| 03 | Introduction | 内核/用户态, 系统调用, OS 架构 | mechanism vs policy | OSTEP 2 | 概念判断 |
| 04 | Process abstraction | 进程状态, PCB, `fork`/`exec`/`wait`, 信号 | 调度器的输入 | OSTEP 4, 5 | `fork` 计数, 状态转换 |
| 05 | Virtualize CPU | 受限直接执行, trap, timer, context switch | 何时切换 | OSTEP 6 | 陷阱分类, 重试哪条指令 |
| 06 | Processor scheduling | 就绪队列, 抢占/非抢占 | FIFO/SJF/HRRN/STCF/RR/MLFQ/lottery | OSTEP 7, 8, 9 | 算周转/等待/响应 |
| 07 | Thread concept | 线程 = 调度单位, 共享地址空间 | `pthread` 生命周期 | OSTEP 26, 27 | 竞态条件 |
| 08 | Synchronization | 锁, 原子指令, CV, 信号量 | 互斥/顺序/有界缓冲/读者写者 | OSTEP 28, 30, 31 | 改代码, 判断+理由 |
| 09 | Deadlock | 资源分配图, 银行家 | 预防/避免/检测恢复 | OSTEP 32 | Need/Available/安全序列 |
| 10 | Address space | 地址空间布局, base & bounds | 连续分配 | OSTEP 13–15 | 翻译与越界 |
| 11 | Segmentation & paging | 段表, 页表, PTE | 空闲区管理 (best/worst/first/next fit) | OSTEP 16–18 | 地址翻译, 页表大小 |
| 12 | Improve paging | TLB, 多级页表, 倒排页表 | TLB 替换 | OSTEP 19, 20 | 由位数推页大小/级数 |
| 13 | Finding free page frame | swap, page fault, present 位 | optimal/FIFO/LRU/LFU/clock | OSTEP 21, 22 | 逐步页替换手算 |
| 14 | Files & directories | inode, FAT, bitmap, 目录, 链接, 日志 | 分配/空闲管理/缓存 | OSTEP 39, 40 | FAT/bitmap 块数, I/O 次数 |

---

## 5. 各讲一句话回顾 (Lec01–Lec14)

1. **Lec01 课程导论**: OS 是**资源管理器 + 应用与硬件的接口**, 全课按「进程/并发/内存/文件」四条线展开 — 本讲只交代地图与评分, 不直接出题.
2. **Lec02 C 预备**: 指针, 数组, 结构体, `malloc/free`, 编译链接 — 它是**读懂 `fork`/`pthread` 代码**的工具, 不是考点.
3. **Lec03 引论**: OS 通过**系统调用 (system call)** 从用户态陷入内核态; 结构有 monolithic/layered/microkernel/modular; 核心区分是 **mechanism vs policy**.
4. **Lec04 进程抽象**: **进程 = 执行中的程序 + 地址空间 + 资源 + 状态**; 状态 `new/ready/running/blocked/terminated`; `fork` 复制地址空间 (父子虚拟地址相同, 变量副本独立), `exec` 换映像, `wait` 收尸.
5. **Lec05 CPU 虚拟化**: **受限直接执行 (limited direct execution)**; 系统调用是**自愿**交权, timer interrupt 是**非自愿**交权; **mode switch ≠ context switch**; TLB miss / page fault / syscall 都**重试同一条指令** (trap 返回下一条).
6. **Lec06 调度**: 指标 = **周转 (completion−arrival)**, **等待 (turnaround−burst)**, **响应 (first run−arrival)**; FIFO 简单但护航效应, SJF/STCF 最优但需预知, RR 响应好但上下文切换多, MLFQ 用**多级队列 + 反馈**兼顾, lottery 按票数比例分配.
7. **Lec07 线程**: 线程是**调度单位**, 同进程线程**共享地址空间** (故有竞态), 创建比进程便宜; `pthread_create/join`; Linux 用 `clone` 实现 **LWP**.
8. **Lec08 同步**: 临界区三要求 = **互斥/前进/有限等待**; 锁可用 **Test-and-Set / Compare-and-Swap** 实现; **CV 不记历史信号**, 必须 `while` 重查条件; **信号量记计数**, `sem_wait/post` 不必同线程; 有界缓冲与读者写者是两大模板.
9. **Lec09 死锁**: 四必要条件 = **互斥/持有并等待/不可抢占/循环等待**; 预防破坏其一, 避免用**银行家算法** (Need = Max − Allocation, 试分配后判安全), 检测靠资源分配图找环, 恢复靠终止/回滚.
10. **Lec10 地址空间**: 进程以为自己独占从 0 起的地址空间 (text/data/heap/stack); **base & bounds** 做翻译与保护; 内部碎片 (栈堆之间空隙) 引出分段.
11. **Lec11 分段与分页**: 分段按用途切**变长**段 (base/bounds/G/R/W/E/V), 有**外部碎片**; 分页用**等大**页/帧, 无外部碎片, 但页表大且每次访存**两次物理访问**; 32 位 VA + 4 KiB 页 → $2^{20}$ 个 PTE, 线性页表 4 MiB/进程.
12. **Lec12 加速与缩小页表**: **TLB** 缓存 VPN→PFN, 命中只一次数据访存; 多级页表把 VPN 切段, 未用的整棵子树不分配; IA-32e 48 位 VA 用 **9/9/9/9/12**; 倒排页表按 **PFN** 索引; TLB 项 = **VPN + PFN + 控制位**.
13. **Lec13 找空闲页框**: present=0 → **缺页**, 处理完**重试同一条指令**; 内存满时按策略换出; 3 帧参考串上 optimal 6 / FIFO 9 / LRU 7 / LFU 6 / clock 8; **LFU 平局用 FIFO**, 计数按**本次驻留**; clock 至多扫 $2k$; 帧需求超可用 → **抖动**.
14. **Lec14 文件与目录**: 文件 = **字节数组 + 低级标识 (inode 号)**; 目录 = **名字 → 低级标识**的表; 硬链接共享 inode (引用计数), 符号链接存路径 (可悬空); 盘上用 **superblock + inode 表 + 两种 bitmap**; 分配有链式/FAT/索引; 一致性靠 **备份/fsck/日志**.

---

## 6. 四大模块考点串讲

### 6.1 CPU / 进程调度

**指标公式** (设进程 $i$ 到达 $a_i$, 运行 $b_i$, 完成 $c_i$, 首次运行 $f_i$):

$$
T^{\text{turn}}_i=c_i-a_i,\qquad
T^{\text{wait}}_i=T^{\text{turn}}_i-b_i,\qquad
T^{\text{resp}}_i=f_i-a_i .
$$

**算法对照**:

| 算法 | 抢占? | 依据 | 优点 | 缺点 |
|---|---|---|---|---|
| FIFO/FCFS | 否 | 到达顺序 | 简单, 无饥饿 | **护航效应 (convoy effect)** |
| SJF | 否 | 最短 burst | 平均等待最优 (非抢占) | 需预知 burst, 长作业饥饿 |
| HRRN | 否 | 响应比 $(w+b)/b$ | 兼顾长短, 防饥饿 | 仍需预知 burst |
| STCF | 是 | 剩余时间最短 | 平均周转最优 (抢占) | 切换多, 需预知 |
| RR | 是 | 时间片轮转 | 响应好, 公平 | 片太小 → 切换开销; 片太大 → 退化成 FIFO |
| MLFQ | 是 | 多级队列 + 反馈 | 无需预知, 兼顾交互与批处理 | 参数多, 可能饥饿 (需 aging) |
| Lottery | 是 | 票数随机 | 比例份额, 实现简单 | 随机性, 短期不准 |

**小例 (自拟)**: A(到达 0, burst 7), B(2, 4), C(4, 1).

- FIFO: A 0–7, B 7–11, C 11–12 → 周转 $7,9,8$ (均值 8), 等待 $0,5,7$ (均值 4);
- SJF (非抢占): A 0–7 必须等 (A 先到且不可抢占), C 7–8, B 8–12 → 周转 $7,10,4$ (均值 7), 等待 $0,6,3$ (均值 3).

> 注意: SJF 的「最优」是**在所有作业同时到达**时的结论; 有到达时间且**非抢占**时, 先到的长作业仍会造成等待. 答题时要写清「是否抢占」「是否同时到达」.

### 6.2 并发与死锁

**互斥的三要求**: **mutual exclusion**, **progress**, **bounded waiting**; 临界区代码要短, 不能阻塞.

**锁的原语** (概念): `lock()` 自旋或阻塞, `unlock()` 唤醒; 硬件原子指令 **Test-and-Set / Compare-and-Swap** 是基础; 单核关中断不能推广到多核 (其他核仍能进临界区).

**条件变量 (condition variable, CV)**: `wait(cv, mutex)` 原子地释放锁并阻塞; `signal/broadcast` 唤醒; **CV 不保存历史信号**, 所以等待方必须

```c
pthread_mutex_lock(&m);
while (!cond)                 // 必须 while, 不能 if
    pthread_cond_wait(&cv, &m);
/* 使用共享数据 */
pthread_mutex_unlock(&m);
```

**信号量 (semaphore)**: `sem_wait` (P) 减 1, 小于 0 则阻塞; `sem_post` (V) 加 1 并唤醒; **信号量记计数**, 所以 `wait` 与 `post` **不必在同一线程**.

**有界缓冲 (bounded buffer)** 骨架:

```c
// 信号量版: empty=N, full=0, mutex=1
sem_wait(&empty); sem_wait(&mutex);
buf[in] = item; in = (in+1) % N;
sem_post(&mutex); sem_post(&full);
```

**死锁四条件**: 互斥, 持有并等待, 不可抢占, 循环等待. **银行家算法**步骤:

1. 算 **Need = Max − Allocation**;
2. 算 **Available**;
3. 找 Need ≤ Available 的进程, 假定其完成并归还 Allocation, 重复;
4. 若所有进程都能完成 → **安全**, 否则不安全;
5. 请求时先**试分配**, 再判安全; 不安全则**拒绝** (回滚).

**小例 (自拟, 单一资源 10 个)**: 已分配 $(3,3,2)$, Max $(6,5,4)$ → Need $(3,2,2)$, Available $=10-8=2$. 安全序列: P3 (Need 2) → 归还 2, Available 4; P2 (Need 2) → 7; P1 (Need 3) → 10. 若 P1 再请求 1, 试分配后 Available $=1$, 三个 Need 都 $\ge2$ → **不安全, 拒绝**.

### 6.3 内存管理

**地址翻译**:

- **base & bounds**: $\text{PA}=\text{base}+\text{VA}$, 要求 $0\le \text{VA}<\text{bounds}$, 否则 **异常**;
- **分段**: $\text{offset}=\text{VA}-\text{段起点}$, $\text{PA}=\text{base}+\text{offset}$, 越界 → **段错误**;
- **分页**: VA 切成 **VPN + offset** ($d$ 位 offset, 页大小 $2^d$), $\text{PA}=\text{PFN}\cdot 2^d+\text{offset}$.

**位数模板** (Lec12/Final Q4):

1. 页大小 $2^d$ → offset $=d$ 位;
2. VPN 位数 $=\text{VA 位数}-d$;
3. 若分 $k$ 级, 每级索引位数相加 $=$ VPN 位数 (常见 $9/9/9/9/12$);
4. 页表项数 $=2^{\text{VPN 位数}}$; 每级页表大小 $=2^{\text{index}}\times$ PTE 字节数;
5. TLB 项宽 $=$ VPN 位 $+$ PFN 位 $+$ 控制位 (valid/dirty/ASID 等).

**页替换**: 3 帧参考串 $2\,3\,2\,1\,5\,2\,4\,5\,3\,2\,5\,2$ → optimal 6 (50%), FIFO 9 (25%), LRU 7 (41.7%), LFU 6 (50%), clock 8 (33.3%); **LFU 平局换最早装入**, 计数按**本次驻留**; **clock 的 use 位在扫过时清 0**; **抖动判据** $\sum w_i>M$.

### 6.4 文件系统

**核心结构**: superblock, inode 表, inode bitmap, data bitmap; inode 用 **12 直接 + 1/2/3 级间接**; FAT 是「每块一项」的表; 空闲管理用 bitmap / 空闲链 / 空闲块列表.

**公式**:

$$
N=\frac{S}{B},\qquad
\text{FAT 块数}=\left\lceil\frac{Ne}{B}\right\rceil,\qquad
\text{bitmap 块数}=\left\lceil\frac{N}{8B}\right\rceil,\qquad
\text{FAT}:\text{bitmap}=8e:1 .
$$

$$
N_{\max}=D+P+P^2+P^3,\quad P=\frac{B}{e},\qquad
\text{size}_{\max}=N_{\max}\cdot B .
$$

**I/O 次数**: 无缓存 `open` 路径 $2L+1$ 次读; FAT 删中间块 (元数据在内存, 两项同块) **3 写 0 读**; 链式分配删中间块 **1 读 3 写**; 索引分配 (直接指针) **2 写**.

---

## 7. 计算题模板 (考场 5 分钟版)

1. **页表 / TLB 位数**: ① 页大小 → offset 位数; ② VA − offset → VPN 位数; ③ 按级切分并核对总和; ④ PTE 数 $\times$ 字节数 → 页表大小; ⑤ TLB 项宽 $=$ VPN + PFN + 控制位. **检查**: 单位 (KiB/MiB), 是否含 valid 位.
2. **页替换**: ① 画表 (引用 | 缺页 | 各帧), ② 每步先判命中, ③ 缺页时**按题目平局规则**选牺牲页, ④ 表头写清「LFU 计数按本次驻留 / 平局换最早装入」, ⑤ 用 $1-F/12$ 反查百分数.
3. **银行家**: ① Need = Max − Allocation; ② Available = 总资源 − ΣAllocation; ③ 反复找 Need ≤ Available 的进程; ④ 请求先试分配再判安全; ⑤ 写「安全/不安全」与**安全序列**; ⑥ 若题目说「新进程独立于上一问」, 回到原始状态.
4. **FAT / bitmap**: ① 统一单位; ② $N=S/B$; ③ FAT $=\lceil Ne/B\rceil$; ④ bitmap $=\lceil N/(8B)\rceil$; ⑤ 用 $32\times$ 互查 (32 位项).
5. **inode / I/O 次数**: ① $P=B/e$; ② $N_{\max}=D+P+P^2+P^3$; ③ 按逻辑块号定层数 (直接/一级/二级/三级); ④ 读次数 $=$ 层数 $+1$ (+ inode 若不在内存); ⑤ 删除/修改按「改了哪些**盘上结构**」计数, 同块合并.

---

## 8. 常见易错点

### 8.1 进程与调度

1. **`fork` 后父子虚拟地址相同, 但变量是副本**: 父写不影响子; 返回值父子不同 (子 0, 父为子 pid).
2. **`fork` 不保证谁先跑**: 输出顺序不确定; 计数题要按「进程数 × 每个进程的打印」算.
3. **`exec` 不创建新进程**: 它**替换**当前进程的地址空间; `fork` + `exec` 才是「新程序」.
4. **mode switch ≠ context switch**: 系统调用可只切模式不换进程; 时间片到才可能换进程.
5. **trap 返回下一条, fault 重试同一条**: 系统调用/trap → 下一条; 缺页/TLB miss → 同一条.
6. **单核关中断不能用于多核**: 其他核仍在跑, 必须用原子指令/锁.
7. **SJF 最优有前提**: 同时到达 + 非抢占; 有到达时间时先到的长作业仍会挡路.
8. **RR 的时间片不是越小越好**: 太小 → 切换开销占比高; 太大 → 退化成 FIFO.
9. **周转/等待/响应别混**: 响应只看**首次运行**, 等待 = 周转 − burst.

### 8.2 并发与死锁

10. **CV 不记历史信号**: `signal` 在没有等待者时丢失; 等待方必须 `while` 重查条件.
11. **`if` 代替 `while`**: 被唤醒后条件可能又变假 (Mesa 语义), 必须重新检查.
12. **`sem_wait/post` 必须同线程**: 错; 信号量记计数, 可由不同线程/进程配对.
13. **锁只保护临界区, 不保护「意图」**: 检查与使用之间若释放锁, 仍可能竞态.
14. **死锁 ≠ 饥饿**: 死锁是**循环等待**且永远无法推进; 饥饿是「一直抢不到」但系统仍在动.
15. **四条件缺一不可**: 破坏任一即可**预防**; 银行家是**避免** (不破坏条件, 动态判安全).
16. **银行家试分配后忘记回滚**: 不安全时要恢复原状态再拒绝.
17. **Need 用 Max − Allocation**: 不是 Max − Available, 也不是 Allocation − Max.

### 8.3 内存

18. **页大小与 offset 位数**: $2^d$ 字节页 → offset $d$ 位; 不要把 KiB 当「位数」.
19. **PFN 左移 $d$ 位再拼 offset**: $\text{PA}=\text{PFN}\cdot2^d+\text{offset}$, 不是 PFN + offset.
20. **多级页表省的是「未使用的子树」**: 不是「每个 PTE 变小」; 每级页表仍占一个页.
21. **TLB 命中仍要查权限**: TLB 项含控制位; 保护检查不能省.
22. **缺页重试同一条指令**: 写成「下一条」直接丢分.
23. **present=0 时 PFN 字段不可信**: 同一批位存的是磁盘地址.
24. **LFU 平局与计数口径**: 平局换**最早装入**; 计数按**本次驻留** (2023 Final: 4 帧 20 次 → 17 次缺页).
25. **Belady 异常只针对 FIFO**: LRU/optimal 是栈算法, 不会出现.
26. **抖动是系统级现象**: 判据 $\sum w_i>M$; 「缺页多」不等于抖动.

### 8.4 文件系统

27. **FAT 是「每块一项」**: 表大小与**卷块数**成正比, 不是「每文件一项」.
28. **bitmap 位数按数据块数**: inode bitmap 才按 inode 数; 两者不要混.
29. **FAT 块数上取整**: $\lceil Ne/B\rceil$; bitmap 先除 8 再除块大小.
30. **FAT : bitmap = 32 : 1**: 32 位项 vs 1 位, 可用来互查.
31. **删中间块数「结构」不数「字段」**: 同 FAT 块内的两次表项修改只算 1 次写.
32. **「元数据已在内存」才 0 读**: 否则先读 FAT 块/位图块.
33. **硬链接不复制文件**: 只是另一个目录项指向同一 inode; 引用计数归零才删.
34. **符号链接的 `Size` 是路径长度**: 不是目标文件大小; 删原文件会悬空.
35. **fsck 不是备份**: fsck 修结构不一致, 不能恢复被覆盖的数据.
36. **日志必须先写 log 再写最终位置**: 反过来 (先写数据) 崩溃时无法恢复.

---

## 9. 考前自检清单

- [ ] 能在 30 秒内写出周转/等待/响应三个公式, 并解释 SJF 最优的前提.
- [ ] 能默写 `fork` 计数题的结论 (父子虚拟地址相同, 变量副本独立).
- [ ] 能说出 trap/fault 的返回地址差异 (下一条 vs 同一条).
- [ ] 能写出临界区三要求, 并说明 `while` 不能换成 `if`.
- [ ] 能写出有界缓冲的 CV 版与信号量版骨架.
- [ ] 能背死锁四条件, 并完整走一遍「Need → Available → 安全序列」.
- [ ] 能由 VA 位数与页大小推出 VPN 切分、PTE 数与页表大小.
- [ ] 能说出 TLB 项包含哪些字段, 以及 TLB miss 后发生什么.
- [ ] 能默写 3 帧参考串的五种策略缺页数 (6/9/7/6/8) 与对应命中率.
- [ ] 能说清 LFU 的平局规则与计数口径, 并算出 4 帧 20 次的 17 次缺页.
- [ ] 能描述 clock 的指针动作, 证明至多扫 $2k$.
- [ ] 能写出抖动判据, 并说明「挂起进程」与「禁止超售」分别做了什么.
- [ ] 能算 FAT/bitmap 块数 (16384/512) 并互查 32 倍关系.
- [ ] 能算 inode 最大文件大小 ($\approx4.004$ TiB) 与读第 $n$ 块的层数.
- [ ] 能说清硬链接/符号链接在「删原文件」后的存活差异.
- [ ] 能说出日志的 committed/completed 与崩溃恢复顺序.

---

## 10. 准备建议与 past exams (p.8–9)

- **Try to focus on key topics covered in the lecture notes**;
- **Read related sections of the readings would be helpful** (OSTEP 对应章);
- **Questions from the assignments and tutorials** 有助于理解 key topics/concepts;
- **Open-book means you don't need to memorize the details**; **should focus on understanding of the concepts**;
- **Past exams**: **HKU ExamBase** (p.9) — 建议按题型做 1–2 套, **限时**, 重点练**页替换表**与**文件系统算术**.

**复习顺序建议 (自拟)**: ① Lec13/14 手算 (最费时间, 先练); ② Lec06/09 计算 (调度与银行家); ③ Lec12 位数推导; ④ Lec08 代码骨架; ⑤ Lec03–05/07/10/11 概念 (T/F 用). 开卷材料按「公式页 / 模板页 / 易错页」做**索引标签**, 考场上先翻索引再翻正文.

---

## 11. SFTL 评教 (p.10)

- 到 **SFTL 系统**: `https://sftl.hku.hk`;
- 系统里有**说明, FAQ 与表格清单**;
- **课程, 教授, 助教各有独立表格**;
- 评价**匿名保存**, 不含身份信息;
- 若找不到课程, 发邮件给 **Teaching and Learning Evaluation and Measurement Unit (T&LEMU)**;
- **截止日期: 2026-12-04** (考试前).

> 这条虽然与考试内容无关, 但 **12 月 4 日** 在考试 (12 月 9 日) 之前, 容易被忘; 先做完再复习.

---

## 12. 结课寄语

全课的四条主线可以压成四句话:

1. **CPU**: 用**受限直接执行 + 调度**把一颗 CPU 虚拟成很多颗;
2. **并发**: 用**锁/CV/信号量**把「共享」变成「可控」, 用**死锁避免**防止互相等待;
3. **内存**: 用**分页 + TLB + 多级页表 + 替换**把「小内存」虚拟成「大内存」;
4. **文件**: 用**inode/目录/bitmap/日志**把「块设备」变成「有名字、可共享、崩溃后可恢复」的持久数据.

考试只考**能不能用这四句话解释一个具体情景**, 以及**能不能把数算对**. 祝顺利.
