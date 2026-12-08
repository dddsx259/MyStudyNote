# Process Abstraction: 进程 (process) 抽象与进程操作

- **来源**: `Lec/Lec04 process abstraction/Lec04 process abstraction.pdf` (**33 页**, 全覆盖; 原名 `02-ProcessAbstraction.pdf`; p.20-22 是三道 `fork` 计数题, p.26-27 是挂起状态图)
- **课程**: COMP3230B Principles of Operating Systems
- **学习成果**: ILO 2a - explain how OS manages processes/threads and discuss the mechanisms and policies in efficiently sharing of CPU resources
- **必读**: OSTEP Ch.4 *Abstraction: The Process*; Ch.5 *Interlude: Process API*; 同夹副本 `OSTEP 4 process.pdf`, `OSTEP 5 process api.pdf`
- **对齐阅读讲义**: `Lec/Lec04 process abstraction/OSTEP 4 process 讲义.md`; `Lec/Lec04 process abstraction/OSTEP 5 process api 讲义.md`
- **本讲位置**: 第 4 讲. 前接 Lec03 (OS 是什么, 提供什么服务); 本讲讲「OS 用什么抽象代表一个运行中的程序」; 后接 Lec05 (如何让多个进程共享一颗 CPU)

> 承接: Lec03 说明了 OS 的两大角色 (资源管理者 / 抽象提供者). 本讲把「抽象提供者」落到实处: 一个运行中的程序在 OS 眼里到底是什么?
> 答案是四样东西的组合 — **地址空间 (address space)** + **执行上下文 (execution context)** + **占用资源** + **状态 (state)**, 再加一个把它们装在一起的数据结构 **进程控制块 (process control block, PCB)**.
> 本讲以定义与 API 约定为主; 少数可当命题用的结论 (如 `fork` 计数, 僵尸态的必然性) 均给证明. 页码指源 PDF 页脚页码; 术语在本文内首次出现时标英文.

---

## 0. 一页速览

| 主题 | 要点 | 页 |
|---|---|---|
| 程序 vs 进程 | 程序是磁盘上「无生命」的指令与数据; **进程 = 执行中的程序实例** | p.5 |
| 抽象要保存的四类信息 | 内存 / 使用中的资源 / 执行状态 / 程序代码与数据 | p.6 |
| 地址空间 (address space) | text (代码) / data (全局+静态) / heap (动态分配) / stack (局部变量, 参数, 返回地址) | p.7 |
| 状态 (state) | new / running / blocked / ready / terminated (zombie) | p.8 |
| 生命周期 | 6 条边; **blocked 不能直接到 running** | p.9 |
| PCB | PID, 状态, PC, 寄存器上下文 (register context), 调度信息, 凭证 (credentials), 内存管理信息, 记账 (accounting), 父/子指针 | p.10-11 |
| 进程表 (process table) | 按 PID 找 PCB; Linux 用哈希表 (hashed table) | p.12 |
| 链表结构 | ready list + blocked list + `Current` 指针 (**per core**) | p.13 |
| 观察工具 | `ps` (无选项只看当前终端) / `pstree` (父子层次) | p.14-15 |
| 创建 | Unix: `fork()` 复制 + `exec()` 换映像; Windows: `CreateProcess()` | p.17-19 |
| `fork` 返回值 | 子进程得 `0`; 父进程得**子进程 PID**; 失败 `-1` | p.19 |
| 三道计数题 | 2 个 X; 1X+2Y; 1X+1Y | p.20-22 |
| 终止与僵尸 | `exit()` / 父进程杀 / 出错; 父进程 `wait*()` 收尸 | p.23-24 |
| 挂起 | 外部触发, 不参与调度; suspended-ready / suspended-blocked | p.25-27 |
| 信号 (signal) | 软件中断; 同步 vs 异步; catch / ignore / mask; `SIGKILL`/`SIGSTOP` 不可捕获 | p.28-32 |

---

## 1. 本讲在课程中的位置 (p.2-4)

p.2 的目录给出本讲的六个问题, 也就是本文的骨架: what is a "process" (§2); represent a "process" (§3-§5); resources used by a process (§3); process states (§5); important OS data structures (§6-§8); operations on processes (§10-§18). p.3 是 ILO 2a, p.4 是必读章节 (OSTEP Ch.4 与 Ch.5).

**与前后的关系**: **前** — Lec03 讲 OS 的服务与结构, OSTEP Ch.2 讲虚拟化的直觉 (为什么要「看起来每个进程独占一台机器」). **后** — Lec05 用本讲的 PCB / 寄存器上下文 / 状态机做上下文切换; Lec06 用 ready queue 与优先级做调度; Lec07 把「地址空间」与「执行流」拆开得到线程 (thread).

---

## 2. 程序 vs 进程 (p.5)

### 2.1 定义

slides 的第一句就是全讲的基调:

> Program itself is a **lifeless thing**.

**程序 (program)**: 存放在磁盘上的指令与数据的静态集合. 它不会自己动.

**进程 (process)**: slides 并列给出四种等价说法, 都要能背:

1. a **program in execution** — 执行中的程序;
2. an **instance** of a program running in a computer — 程序在计算机上的一个运行实例;
3. an **entity** that can be assigned to and executed on a CPU — 可被指派到 CPU 上并执行的实体;
4. a **unit of activity** characterized by
   - the execution of a sequence of instructions (一条条指令的执行),
   - with an execution state (带一个执行状态),
   - and an associated set of system resources (以及一组关联的系统资源).

### 2.2 直觉

**程序 = 菜谱; 进程 = 厨房里正在按菜谱做菜的那一次操作.** 同一份菜谱可以同时开两桌做 (两个进程), 各有自己的锅 (地址空间) 与进度 (寄存器), 互不影响; 菜谱本身 (磁盘上的 `a.out`) 只有一份.

### 命题 2.1 (程序与进程是「一对多」)

- **假设**: 同一份可执行文件 $P$ 被连续执行 $n$ 次 ($n\ge 1$), 每次都成功创建进程.
- **结论**: 磁盘上的 program 有 **1** 份; 系统中同时 (或先后) 存在 **$n$** 个 process, 它们各自有独立的 PID, 地址空间与 PCB; 修改其中一个进程的变量**不影响**其它进程.
- **证明**: 每次执行都触发一次「创建进程」的完整流程 (p.18): 分配内存, 分配 PCB, 初始化 PCB (分配唯一 PID, 设置 PC 与栈指针), 创建其它数据结构, 置 ready 入队. 该流程为每次执行**新分配**地址空间与 PCB, 不复用前一次的; 因此 $n$ 次执行产生 $n$ 个互不共享可写内存的进程. 唯一共享的是磁盘上那份只读的 program 映像 (以及可能被共享的只读代码页, 见 Lec10). 修改某进程的变量只会写它自己的地址空间, 别的进程的页表不指向那些物理页, 故互不影响. $\blacksquare$
- **推论 (考试常问)**: 「程序是静态的, 进程是动态的」不是修辞, 而是有可操作含义的: 进程有**生命周期** (状态会变), 程序没有; 进程有**上下文** (寄存器值), 程序没有.

### 自测 1

- **问**: 同一份 `a.out` 被 shell 连续执行两次, 磁盘上有几个 program? 内存中有几个 process? 它们的虚拟地址相同吗?
- **答**: 一个 program; **两个独立 process**, 各自有 PCB,PID 与地址空间; 两者的**虚拟地址可以完全相同** (都从 `0x400000` 之类开始), 但映射到**不同的物理页** (或共享只读页). 这正是虚拟内存的要点, 见 Lec10.

---

## 3. 进程抽象要保存什么 (p.6)

OS 要「代表」一个运行中的程序, 必须替它保存四类信息. p.6 的图把它们与例子对应起来:

| 类别 (slides 用词) | 内容 | slides 给的例子 |
|---|---|---|
| **Memory** | 进程能访问 (reference) 的内存 | 「The memory that the process can access (or reference) is part of the process」— 即它的地址空间 |
| **Resources in use** | 正在占用的资源 | I/O 设备 (I/O in use), 物理内存 (physical memory) |
| **Execution state** | 寄存器组 (register set) 与状态 | 执行时进程把数据更新/存进 CPU 寄存器, 如**程序计数器 (program counter, PC)**, **栈指针 (stack pointer)**; 以及**当前进程状态** |
| **Program code / Data** | 代码段与数据段 | 见 §4 |

> 「进程可访问的内存属于进程」这句话的实质是**隔离 (isolation)**: 进程只能碰自己的地址空间. 若它能随手访问别人的内存, 抽象就破了. 这条要求后来由 base-and-bounds (Lec10) 与页表 (Lec11-12) 实现, 由硬件在每次访存时检查.

### 命题 3.1 (四类信息缺一不可, 自拟)

- **假设**: 进程 $P$ 在指令 $I$ 处被切走, 稍后要恢复执行. 若 OS 少保存其中任一类信息.
- **结论**: 存在一条 $P$ 的程序, 使它的行为在恢复后与不被打断时不同.
- **证明** (逐类构造):
  - 缺 **Execution state**: $P$ 恢复后寄存器是别人的值; 例 `x = a + b` 读到的 `a` 错.
  - 缺 **Memory**: 恢复后 $P$ 读到自己变量的旧值或别人的值; 例计数器 `i` 回到初始值, 循环重跑.
  - 缺 **Program code / Data**: 进程根本没有代码可执行 — 连「恢复」都无从谈起.
  - 缺 **Resources in use**: $P$ 已打开的 fd 表, 持有的锁丢失; 例 `read()` 返回 EBADF 或死锁 (Lec08).
  四类各自都有反例, 故都必要. $\blacksquare$
- **注**: 严格说「Program code / Data」可以视为 Memory 的一部分; slides 单列它, 是为了强调「代码段与数据段的区分」, 这是 §4 地址空间四段划分的来源.

---

## 4. 进程的地址空间 (p.7)

### 4.1 定义

**地址空间 (address space)**: 进程对自己内存的**视图**, 是一段内存位置 (a range of memory locations / a range of memory addresses). 它从地址 `0` 排到 `max`, 由若干 **区域 (region)** 组成.

### 4.2 四个区域

| 区域 | 存放内容 (slides 原文) |
|---|---|
| **Text segment (代码段)** | Stores the program code that the processor executes |
| **Data segment (数据段)** | Stores global and static variables |
| **Heap (堆)** | Where dynamically allocated memory is placed |
| **Stack (栈)** | Stores local variables, arguments to function, return value for active procedure calls |

p.7 的图里: text 在最底 (低地址), 往上依次 data, heap; **stack 在高地址端向下生长**; heap 与 stack 之间是**空的未映射区**.

> 这块空隙在真实系统里由 OS 按需映射 (栈增长触发缺页, 堆用 `brk`/`mmap` 扩展). 它也是「栈堆之间的巨大空洞」的来源 — Lec10 讲为什么「整块连续分配」会浪费, Lec11 讲分段如何只给在用的段分配物理内存.

### 4.3 命题 4.1 (四段划分是不相交划分, 自拟)

- **假设**: 一个进程的地址空间按 slides 的四段划分, 每个虚拟地址只属于一个区域.
- **结论**: 四段构成对 $[0,\max]$ 的一个划分 (互不相交, 并集为整个地址空间); 但**不是**每个地址都被映射到物理内存 — heap 与 stack 之间可以有大片未映射区.
- **证明思路**: 「划分」的前半 (互不相交 + 并集) 是定义的直接结果: 每个地址按用途归入唯一一段. 后半: 若所有地址都必须映射, 则进程一创建就要占用 $\max+1$ 字节物理内存与页表, 这与「只给在用的内存分配物理页」矛盾 (Lec11 §1.2 的动机). 故地址空间的「已定义」不等于「已映射」; 访问未映射地址会触发缺页或段错误 (Lec05 §11.4). $\blacksquare$
- **工程含义**: 这也是为什么 `int a[1<<30];` 声明在函数内 (栈上) 会立刻崩, 而 `malloc(1<<30)` 可能成功 — 后者只是**保留**了地址范围, 物理页按需才给.

### 自测 2: 变量落在哪个段?

- **问**: 全局 `int g;`, `main` 内 `int x;`, `malloc(64)` 返回的指针目标, 字符串常量 `"abc"` 各在哪?
- **答**:
  - `g` $\to$ **data** 段 (未初始化的全局变量在 BSS, 也归 data 一类);
  - `x` $\to$ **stack**;
  - `malloc(64)` 的 64 字节 $\to$ **heap**;
  - `"abc"` $\to$ 只读常量区 (通常随 text 段一起标为只读, 写它会段错误).

---

## 5. 进程状态与生命周期 (p.8-9)

### 5.1 定义

**进程状态 (process state)**: 指示进程当前活动性质的标志 (an indicator of the nature of the current activity of a process).

slides: 进程在执行生命周期中会经过一系列**离散 (discrete)** 状态.

| 状态 | slides 原文语义 |
|---|---|
| **new (initial, 新建)** | The process is **just being created** |
| **running (运行)** | The process is **executing on a processor** |
| **blocked (阻塞)** | The process is **waiting for some event** (e.g., I/O or communication) to happen before it can proceed |
| **ready (就绪)** | The process is **ready to run** on a processor and is **waiting to be assigned** to a processor |
| **terminated (final / zombie, 终止)** | The process has **finished execution but has not yet been cleaned up**; slides 反问 **why not just discard it?** |

> `ready` 与 `blocked` 的区别是**能否运行**: ready 只差一颗 CPU; blocked 差一个**事件**. 这个区别决定了它们进哪个队列 (§8), 也决定了调度器能不能选它 (只能选 ready).

### 5.2 生命周期的 6 条边 (p.9)

p.9 的图有 6 条边, 每条边上都写了触发条件:

| 边 | 触发条件 (slides) |
|---|---|
| **new $\to$ ready** | Switch to the ready state **after the process and its associated data structures have been allocated** |
| **ready $\to$ running** | When a process is **dispatched** to be executed by the CPU |
| **running $\to$ ready** | **OS decides to switch** a process from running to ready (如时间片用完) |
| **running $\to$ blocked** | When a process **blocks waiting for resources** (e.g. I/O) |
| **blocked $\to$ ready** | When the **waiting event occurred** (I/O or event completion) |
| **running $\to$ terminated** | 执行完成 (completion) |

### 5.3 命题 5.1 (blocked 不能直接到 running)

- **假设**: 状态机只有 §5.2 的 6 条边; 单核.
- **结论**: 一个进程从 `blocked` 出发, 其**下一次**进入 `running` 之前必先经过 `ready`; 即 `blocked $\to$ running` 不是合法转移.
- **证明**: 穷举 `blocked` 的出边: 图中只有 `blocked $\to$ ready` 一条. 因此任何从 `blocked` 出发的路径, 第一步都到 `ready`. 要到 `running`, 必须走 `ready $\to$ running`. 故必先经过 `ready`. $\blacksquare$
- **为什么必须这样设计** (不只是图的约定):
  1. **公平**: 事件完成的进程若直接抢占 CPU, 就绕过了调度器, 调度策略失效 (Lec06).
  2. **单核约束**: 一颗 CPU 上 running 至多一个; 若 `blocked → running` 合法, 就会出现两个 running.
  3. **实现简单**: 队列只有「ready 队列」与「blocked 队列」两种, 事件完成时只需把 PCB 从 blocked 链表摘下来挂到 ready 链表, 不需要判断「现在 CPU 空不空」.

### 5.4 命题 5.2 (任一时刻恰有一个状态, 自拟)

- **假设**: PCB 中有一个 `state` 字段, 每次状态转移都更新它.
- **结论**: 任一时刻, 每个存在的进程恰处于 5 个状态之一; 且 running 状态的进程数 $\le$ 核数.
- **证明思路**: 前半: 状态集合是 5 元集, `state` 字段的取值被约束在其中, 故「至少一个」; 转移是原子的 (在关中断的临界区内改, 见 Lec05 §7.4), 故不会同时处于两个状态. 后半: running 的定义是「正在某个处理器上执行」, 一颗处理器同一时刻只能执行一条指令流, 故每个核至多一个 running. $\blacksquare$
- **考试含义**: 问「双核机器上最多几个 running」时答 **2**, 不是 1.

### 5.5 为何 terminated 要先「挂着」而不是立刻丢

slides 在 p.9 直接给了答案: "With terminated state, it allows **parent process to examine the return code** of the process and see if it executed successfully." 也就是说, 保留终态是为了让父进程能查**返回码**. 这条设计理由在 §16 变成僵尸进程 (zombie).

---

## 6. 进程控制块 PCB (p.10-11)

### 6.1 定义

**进程控制块 (process control block, PCB)**, 又称**进程描述符 (process descriptor)**: OS 用来维护「一个进程的全部管理信息」的数据结构. 每个进程有且仅有一个 PCB.

### 6.2 PCB 的典型字段 (p.10)

| 字段 | 作用 |
|---|---|
| **进程标识号 (process identification number, PID)** | 唯一 ID |
| **当前进程状态** | 即 §5 的五个状态之一 |
| **程序计数器 (PC)** | 指出**下一条**要执行的指令的地址 |
| **寄存器上下文 (register context)** | 该进程**最后一次**在 running 状态运行时的寄存器内容**快照 (snapshot)** |
| **调度信息 (scheduling information)** | 进程优先级 (priority), 指向调度队列 (scheduling queue) 的指针等 |

> 注意 PC 与「寄存器上下文」有重叠: PC 是上下文的一部分, 但因为太重要而单列. 「快照」二字也很关键: 它是**某一时刻**的复制, 不是活的寄存器.

### 6.3 PCB 的其余字段 (p.11)

- **凭证 (credentials)**: 决定该进程可以访问哪些资源 (权限身份, 如 uid/gid);
- **内存管理信息 (memory management information)**: 分配给该进程的内存区域 (页表基址, 段表等);
- **记账信息 (accounting information)**: CPU 使用统计, 时间限制 (time limit) 等;
- **指向父进程的指针**;
- **指向子进程的指针们**;
- **指向已分配资源的指针们**;
- … (slides 的省略号: 字段随 OS 演化只增不减).

**Linux 实例**: `struct task_struct`, 位于 `/usr/src/linux/include/linux/sched.h`, 约 **800 行语句**.

### 6.4 为什么 PCB 这么大

因为 PCB 是「进程的一切」的目录:

- 调度要它 (状态, 优先级, 队列指针);
- 内存管理要它 (页表基址);
- 安全要它 (credentials);
- 统计要它 (accounting);
- 家族关系要它 (parent/children 指针);
- 文件系统要它 (打开的 fd 表).

这也解释了一个常被问到的对比: 为什么 `fork` 一个进程比 `pthread_create` 一个线程贵得多 — 前者要复制整个 PCB 与地址空间, 后者共享地址空间, 只多一个栈与少量寄存器 (Lec07).

---

## 7. 进程表 (p.12)

- **问题**: 系统里有很多进程, OS 需要一种方式**快速**由 PID 找到 PCB.
- **做法**: OS 把指向每个 PCB 的**指针**放在一张表 (table) 里.
- **例**: **Linux 的「进程表」组织成哈希表 (hashed table)** 的形式.
- **何时移除**: 当进程**完全 (completely)** 终止时, OS 把它从进程表移除, 并释放它的全部资源.

### 命题 7.1 (进程表与就绪链表是两种不同的索引)

- **假设**: 进程表以 PID 为键 (哈希或数组), ready/blocked 链表以状态与调度顺序组织.
- **结论**: 同一个 PCB 可以**同时**被两者引用; 从进程表删除与从链表删除是**两个独立动作**, 必须都做才算「完全终止」.
- **证明思路**: 进程表提供「给定 PID 找 PCB」的查询, 与进程当前状态无关; 链表提供「给定状态取下一个」的遍历, 与 PID 无关. 一个 PCB 是一块内存, 被两个结构各自持有指针, 互不排斥. 若只从进程表删而仍在链表里, 调度器会取到一个已释放的 PCB (use-after-free); 若只从链表删而仍在表里, `kill(pid)` 仍能找到它, 但它永远不会被调度 — 两种都是 bug. $\blacksquare$
- **推论**: 「完全终止」这个词很关键: 处于 terminated/zombie 的进程**还在进程表里**, 因为父进程可能还要读它的退出状态 (§16).

---

## 8. 进程链表结构 (p.13)

除「按 PID 查」的表之外, OS 还需要「按状态取下一个该跑的进程」的队列:

- OS 维护一个**就绪队列 (ready list)** 和一个**阻塞队列 (blocked list)**, 它们存放**当前没在跑**的进程的**引用 (references)**;
- **`Current`**: 指向当前正在跑的进程的 PCB — slides 特别标注 **per core (每核一个)**;
- 队列中的 PCB 用指针串成链表 (p.13 图中黄色块之间的箭头);
- 现实系统里常有**多个**就绪队列 (每个优先级一个, 每核一个; 见 Lec06 的 MLFQ).

p.13 的图可以读成:

```text
        ready list                blocked list
     +----+    +----+          +----+    +----+
     |PCB | -> |PCB | -> ...   |PCB | -> |PCB | -> ...
     +----+    +----+          +----+    +----+
                 ^
                 |
   Current ---> PCB (正在跑的那个; 每核一个)
```

> 对比记忆: **进程表 = 按 ID 索引 (查询)**; **就绪/阻塞队列 = 按状态链接 (调度)**.

### 命题 8.1 (`Current` 必须每核一份, 自拟)

- **假设**: 有 $k$ 个核, 每个核上独立执行一个进程.
- **结论**: 全局唯一的 `Current` 指针无法表达 $k>1$ 的系统状态; 必须每核一份 (或每核一个运行队列).
- **证明**: 若 `Current` 全局唯一, 则它只能指向一个 PCB; 但 $k$ 个核同时各跑一个进程, 需要同时有 $k$ 个「当前进程」. 取 $k=2$ 即得矛盾. 故必须每核一份. $\blacksquare$
- **补充**: 这正是 Lec06 §16 多处理器调度的起点 — 每核一个队列 (multi-queue) 还是共享一个队列 (single-queue), 是从这里分岔的.

---

## 9. 观察进程: `ps` 与 `pstree` (p.14-15)

### 9.1 `ps`

- 用法: `ps [option]`.
- **无选项时只显示与当前终端 (terminal) 相关的进程** — 这是最常错的点.
- 常用 (Linux):
  - `-e`: 选择**全部**进程;
  - `-f`: 完整格式 (full format);
  - `w`: 宽输出 (wide output);
  - `f`: ASCII 画法的进程层次 (process hierarchy / forest).
- 细节: `man ps` (slides 打趣: maybe asking LLMs is better?).

### 9.2 `pstree`

- 与 `ps` 类似的 Linux 系统程序;
- 进程按**层次 (hierarchy)** 组织 — 每个进程都有父进程, 关系可画成树;
- 用法: `pstree [option]`.

slides 的实机输出 (p.15; 提示符省略):

```text
ps
    PID TTY          TIME CMD
3120691 pts/1    00:00:00 bash
3123097 pts/1    00:00:00 ps

pstree -s 3120691
systemd───sshd───sshd───sshd───bash───pstree

pstree -sp 3120691
systemd(1)───sshd(205)───sshd(3120553)───sshd(3120626)───bash(3120691)───pstree(3123102)
```

读法:

- `-s` 显示指定进程的**祖先链** (show parents);
- `-p` 附上 PID;
- 形状说明: 你登录后开的 `bash` 是 `systemd` 的**第 N 代后代**; **PID 1 是 `systemd`** (现代 Linux 的 init), 它是一切用户态进程的根.

**从输出能看出的两件事**:

1. **每个进程都有父进程** — `pstree` 直接把父子关系画出来, 对应 §11.1 的「进程树」.
2. **两行 `ps` 的 PID 相差约 2400** — 说明系统已创建过大量进程; PID 是**递增分配**且会被回收复用, 所以不能用 PID 大小推断进程的年龄.

---

## 10. 对进程的操作 (p.16)

OS 为进程提供的基础服务 (fundamental services):

1. **创建 (create)** 进程;
2. **销毁 (destroy)** 进程;
3. **挂起 (suspend)** 进程;
4. **恢复 (resume)** 进程;
5. **改变优先级 (change priority)** (为调度服务);
6. **等待 (wait)** 某进程 (父进程等子进程);
7. **检查 (check)** 进程状态;
8. **进程间通信 (interprocess communication, IPC)**.

> 这 8 条就是本讲后面所有内容的索引: 创建 = §11-§12, 销毁 = §15, 挂起/恢复 = §17, 等待 = §14, 检查状态 = §9, 通信 = §18 (信号是最轻量的一种 IPC).

---

## 11. 创建一个新进程 (p.17-19)

### 11.1 父子与进程树 (p.17)

- 一个进程**派生 (spawn)** 出新进程:
  - 创建者 = **父进程 (parent process)**;
  - 新创建者 = **子进程 (child process)**;
  - 子进程还能再创建 $\to$ 形成**进程树 (tree of processes)**.
- 父进程被销毁/终止时, **现代 OS 的典型行为**:
  - **保留子进程 (keeps the child processes)**, 让它们**独立于已终止的父进程继续运行** (proceed independently).

> 这与早期设计 (父死则连带杀子) 不同. Linux 里这些孤儿子进程会被 `init`/`systemd` **收养 (reparent)**, 于是 `pstree` 里它们直接挂在 PID 1 下面.

### 11.2 OS 创建进程时做什么 (p.18)

按 slides 的顺序, 五组动作:

1. **为进程分配内存** (allocate memory for the process);
2. **必须分配 PCB 的空间** (space for PCB must be allocated);
3. **初始化 PCB**:
   - 分配唯一 PID (assign a unique process ID);
   - 保存 PID 与父进程 ID (save the process ID, parent ID);
   - 把**程序计数器与栈指针设为合适值** (set PC and stack pointer to appropriate values);
4. **创建其它数据结构**: 内存, 文件 (files), 记账 (accounting);
5. **把状态设为 Ready, 并放进 Ready 队列**.

### 命题 11.1 (创建时必须设置 PC 与 SP, 而不能沿用父进程的)

- **假设**: 新进程 $C$ 由父进程 $P$ `fork` 得到 (或由 `exec` 装入新映像), $C$ 有自己的地址空间.
- **结论**: $C$ 的 PC 与 SP 必须被**重新设定**为该地址空间内的合法地址; 若照抄 $P$ 的 PC/SP, $C$ 一被调度就会崩溃或执行错误代码.
- **证明**:
  - PC: $P$ 的 PC 是 $P$ 地址空间里某条指令的地址. $C$ 的地址空间虽然与 $P$ **虚拟地址相同** (`fork` 的情形), 但若 $C$ 是 `exec` 后的新映像, 该虚拟地址上可能是**完全不同的指令**, 甚至未映射 $\Rightarrow$ 取指缺页或执行垃圾.
  - SP: 栈指针必须指向 $C$ 的栈顶; 沿用 $P$ 的 SP 在 `exec` 后指向新映射之外的地址 $\Rightarrow$ 第一次 `push` 就段错误.
  故必须显式设定. $\blacksquare$
- **注**: `fork` 的情形比较微妙 — 因为地址空间被**复制**, 父子 PC 恰好相同, 且都从 `fork` 的返回处继续; 这不是「照抄」, 而是「复制后自然相同」. 真正的「设定」发生在 `exec`: 内核按新 ELF 的入口地址设 PC, 按新栈顶设 SP.

### 11.3 创建进程的 API (p.19)

| 系统 | API | 含义 (slides 原文) |
|---|---|---|
| Unix | `fork()` | A system call that creates a new process by **duplicating the calling process** |
| Unix | `exec()` 族 | OS **replaces the current program image with a new program image** |
| Windows | `CreateProcess()` | Creates a new process **and its primary thread** and loads program for execution |

slides 明确: **`CreateProcess()` is similar to `fork() + exec()`** — Windows 一步完成「造进程 + 装程序」, Unix 分两步.

> Unix 的两步设计更灵活: 父子可以先共享一会儿状态, 在 `fork` 与 `exec` 之间做重定向 (shell 的 `>` 就是这么实现的: `fork` 后子进程 `close(1)` 再 `open` 目标文件, 最后 `exec`). 这在 Windows 上要用额外的参数完成.

---

## 12. `fork` 的语义 (p.19, p.20-22) ★

### 12.1 三个必须记牢的事实

1. **`fork` 复制调用进程**: 新进程是调用者的**副本** — 包括地址空间, 打开的文件描述符, 信号处置, 凭证.
2. **父子虚拟地址相同, 但变量是各自的副本**: 因为地址空间被**复制**, 同一个虚拟地址在两个进程里映射到**不同的物理页** (写时复制 (copy-on-write) 只是延迟复制, 语义不变).
3. **返回值三分法**:

$$
\texttt{fork()} =
\begin{cases}
0, & \text{在子进程中返回 (child)},\\
\text{子进程的 PID} > 0, & \text{在父进程中返回 (parent)},\\
-1, & \text{失败 (fork failed)}.
\end{cases}
$$

- **定义, 无需证明** (这是 Unix API 约定). 但要理解它**为什么**这样设计: 子进程需要知道「我是子进程」($0$ 是唯一不可能是合法 PID 的值, 因为 PID 从 1 开始), 父进程需要知道「我的孩子是谁」(以便 `wait`); 一次调用同时给两边不同的答案, 是最高效的做法 — 否则要再加一个 `getppid()` 调用.

### 12.2 命题 12.1 (父子变量副本独立)

- **假设**: 全局变量 `int c = 100;` 在 `fork()` 之前存在; 父进程在 `fork` 后执行 `c = 200;`.
- **结论**: 子进程看到的 `c` 仍是 `100`; 父进程看到 `200`. 两个 `c` 的虚拟地址相同, 物理页不同.
- **证明**: `fork` 复制地址空间 (slides p.19: "duplicating the calling process"). 复制后, 两进程的页表把同一虚拟地址映射到**不同的物理页** (或先共享只读, 写时复制). 父进程写 `c` 时: 若页已共享, 硬件触发的写保护 fault 会让内核先复制该页, 再让父进程写副本 (Lec05 §11.4 的 fault 重做本条). 无论哪种实现, 父进程的写**只作用于它自己的物理页**, 子进程的页未被修改. 故子进程读到 `100`. $\blacksquare$
- **反例说明「若共享可写页会怎样」**: 若两进程真的共享同一个可写物理页, 父写 `c=200` 后子读到 `200` — 这违背进程隔离 (命题 3.1), 且使 `fork` 后的程序无法推理自己的变量. 故实现必须保证写时分离.

### 12.3 命题 12.2 (`fork` 计数: $n$ 次无条件 `fork` 得 $2^n$ 个进程)

- **假设**: 程序从单进程开始 (初始 1 个进程), 顺序执行 $n$ 次**未被 `if` 过滤**的 `fork()` 调用, 且每次调用都成功.
- **结论**: 全部调用结束时, 系统中该家族共有 $2^{n}$ 个进程; 若每个进程都打印一个标记, 则该标记被打印 $2^{n}$ 次.
- **证明** (对 $n$ 归纳):
  - **基础** $n=0$: 没有 `fork`, 只有 1 个进程, 而 $2^0=1$, 成立.
  - **归纳步**: 设执行完前 $n-1$ 次 `fork` 后有 $2^{n-1}$ 个进程. 第 $n$ 次 `fork` 由**每一个**现存进程各执行一次 (因为它们都顺着同一条代码流跑到这条语句). 每次调用把 1 个进程变成 2 个 (父 + 子), 即进程数翻倍:
    $$
    N_n = 2\,N_{n-1} = 2\cdot 2^{n-1} = 2^{n}.
    $$
  - 每次调用都成功且不被条件过滤, 故每个进程都会执行它, 无例外; 归纳完成. $\blacksquare$
- **推论 (条件过滤)**: 若某次 `fork` 只在**部分进程**里执行 (如写在 `if (pid == 0)` 分支内), 则翻倍只发生在进入该分支的进程上. 这正是 p.20-22 三题与「打印几次」类题目的通法: **先画进程树, 再数落在同一条语句上的进程数**, 不是无脑套 $2^{\#\text{fork}}$.

### 12.4 完整可运行例子: `fork` + 变量副本

```c
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/wait.h>

int main(void) {
    int x = 100;                    /* 栈上的局部变量, 位于 stack 段 */
    printf("before fork: x=%d (pid:%d)\n", x, (int) getpid());

    pid_t rc = fork();              /* 1 次 fork -> 2 个进程; 都从这里继续 */
    if (rc < 0) {                   /* 失败: 没有子进程被创建 */
        fprintf(stderr, "fork failed\n");
        exit(1);
    } else if (rc == 0) {           /* 子进程: fork 返回 0 */
        x = 200;                    /* 只改子进程自己的副本 */
        printf("child : x=%d (pid:%d)\n", x, (int) getpid());
    } else {                        /* 父进程: fork 返回子进程 PID */
        wait(NULL);                 /* 等子进程结束, 保证输出次序可读 */
        printf("parent: x=%d (pid:%d), child pid=%d\n", x, (int) getpid(), (int) rc);
    }
    return 0;                       /* 父子各自 return, 各自 exit */
}
```

**参数与返回值**:

| 项 | 说明 |
|---|---|
| `fork()` 无参数 | 内核复制调用者的 PCB 与地址空间 |
| 返回 `0` | 当前是子进程 |
| 返回 `>0` | 当前是父进程, 值是子进程 PID |
| 返回 `-1` | 失败 (如进程数超限), `errno` 说明原因 |

**预期输出** (父子次序不确定, 但 `x` 的值确定):

```text
before fork: x=100 (pid:1001)
child : x=200 (pid:1002)
parent: x=100 (pid:1001), child pid=1002
```

**与考点的对应**: 中间两行证明命题 12.1 — 子进程把 `x` 改成 200, 父进程读到的还是 100. 若两者共享同一物理页, 父进程就会打印 200, 那是错的.

---

## 13. 三道 `fork` 计数题 (p.20-22) — 按 slides 顺序就地讲解

> 这三题是 33 页版的重点, 也是 Final 选择题的同型题. 通法: (1) 画进程树; (2) 每个进程各自跑完 `fork` 之后的全部代码; (3) 数「谁进 if, 谁打印」.

### 13.1 Question 1 (p.20): 会打印几个 `X`?

```c
int c = 100;              /* 全局变量, 位于 data 段 */

int main() {
    /* Fork the process */
    pid_t pid = fork();   /* 1 次 fork -> 2 个进程; pid 在两边取值不同 */

    if (c == 100) {       /* 注意: 判的是 c, 不是 pid */
        printf("X\n");
    }

    /* ... */

    return 0;
}
```

- 选项: A. 0 / B. 1 / C. 2 / D. 3
- **答案: C (2 个 X)**.

**思路与解答**:

1. `fork()` 把 1 个进程变 2 个: 父进程与子进程. 两者都从 `fork` **返回处**继续, 执行同一条 `if` 语句.
2. `c` 是**全局变量**, 位于 data 段. 子进程的地址空间是父进程的副本, 所以 `c` 在**两个**进程里都是 `100` (命题 12.1).
3. `if (c == 100)` 在两个进程中都为真 $\to$ **各自打印一个 X** $\to$ 共 **2 个**.
4. 陷阱: `pid` 变量虽然存在 (子进程里是 0, 父进程里是子进程 PID), 但 `if` 里**根本没用它**, 所以「父子只有一方进分支」在这里不成立. 出题人正是用「变量名像 `pid` 但判的是 `c`」来筛人.

**所用定理**: 命题 12.2 (一次 `fork` 进程数翻倍) + `fork` 返回值约定 (§12.1) + 命题 12.1 (副本独立).

### 13.2 Question 2 (p.21): 会打印几个 `X` 和几个 `Y`?

```c
int main() {
    /* Fork the process */
    pid_t pid = fork();   /* 2 个进程 */

    if (pid == 0) {       /* 只有子进程进入 (fork 在子进程中返回 0) */
        printf("X\n");
    }

    printf("Y\n");        /* 在 if 之外: 父子都执行 */

    /* ... */

    return 0;
}
```

- 选项: A. 1X 1Y / B. 2X 1Y / C. 1X 2Y / D. 2X 2Y
- **答案: C (1X 2Y)**.

**思路与解答**:

1. `fork` 后 2 个进程.
2. `pid == 0` 只有**子进程**成立 $\to$ 只有子进程打印 `X` $\to$ **1 个 X** (父进程的 `pid` 是子进程 PID, 是正数, 不进分支).
3. `printf("Y\n")` 在 `if` **之外**, 父子都要执行 $\to$ **2 个 Y**.
4. **顺序不确定**: 父子并发, 两个 Y 与那个 X 的**相对次序**由调度决定 (终端上可能交错). 题目只问个数, 不问顺序 — 这是 `fork` 题的一贯约定.

**所用定理**: `fork` 返回值三分法 (§12.1); 命题 12.2.

### 13.3 Question 3 (p.22): 加 `execvp` 之后?

```c
int main() {
    /* Fork the process */
    pid_t pid = fork();

    if (pid == 0) {                    /* 子进程 */
        printf("X\n");

        char *args[] = {"ls", "-l", NULL};   /* argv 数组, 必须以 NULL 结尾 */
        execvp("ls", args);            /* 用 ls 的映像替换子进程的映像 */
    }

    printf("Y\n");                     /* 父进程执行; 子进程成功 exec 后已不存在这段代码 */

    /* ... */

    return 0;
}
```

- 选项: A. 1X 1Y / B. 2X 1Y / C. 1X 2Y / D. 2X 2Y
- **答案: A (1X 1Y)**.

**思路与解答**:

1. `fork` 后 2 个进程; 只有子进程进 `if`, 先打印 `X` $\to$ **1 个 X**.
2. `execvp` 成功时: 子进程的**整个程序映像 (program image) 被 `ls` 替换** — 代码段, 数据段, 堆, 栈全部换新; `main` 剩下的语句**不复存在**.
3. 于是子进程**永远不会**执行到 `printf("Y\n")`; 而父进程会执行 `printf("Y\n")` 一次 $\to$ **1 个 Y**.
4. 所以选 A. 注意 `ls -l` 自己的输出 (文件列表) 与本题问的 `X`/`Y` 无关, 只数 X/Y.
5. **易错点**: 若 `execvp` **失败** (例如 `ls` 不在 `PATH` 里, 或 `args` 没有 `NULL` 结尾), 它返回 `-1` 且**不换映像**, 子进程会继续往下执行 $\to$ 变成 1X 2Y (选项 C). 本题 `ls` 一定存在, 故按成功情形答 A. 这也说明生产代码里 `exec` 之后应当紧跟 `perror` + `exit`, 不能假设它一定成功.

**所用定理**: `exec` 语义 (§11.3: replaces the current program image) + 返回值约定. `fork`+`exec` 的组合正是 shell 执行命令的标准姿势 (父 `fork` $\to$ 子 `exec` $\to$ 父 `wait`).

### 13.4 对上 Final Q1 的提醒

2023 Final Q1 考过「`fork` 后父子**虚拟地址相同**, 但变量值各自独立」与「子进程拿到 0」. 本讲三题正好覆盖: Q1 考**副本独立** (两方都是 `c==100`), Q2 考**返回值** (谁是 0), Q3 考 **`exec` 覆盖**.

---

## 14. `exec` 与 `wait` 的完整语义 (p.19, p.23)

### 14.1 `exec` 族

**定义**: 用新程序映像替换当前程序映像. slides 的原话: "OS replaces the current program image with a new program image".

**关键性质** (每一条都能出题):

1. **不创建新进程**: PID 不变, PCB 不变, 父子关系不变. 变的只是地址空间内容与 PC/SP.
2. **成功则不返回**: 新映像从它的 `main` 开始执行, 原程序的调用栈, 代码, 数据全部丢弃. 所以「`exec` 之后那句 printf」不会执行 (p.22).
3. **保留的东西**: 打开的文件描述符 (除非设了 `FD_CLOEXEC`),PID, 父进程, 凭证, 信号屏蔽字 (mask).
4. **重置的东西**: 自定义信号处理程序 (signal handler) 被重置为默认 (Lec04 §18.5), 因为旧 handler 的代码在新映像里已不存在.
5. **失败才返回 `-1`**: 并设 `errno` (如 `ENOENT` 找不到文件).

### 14.2 `wait` 族

| 函数 | 作用 |
|---|---|
| `wait(&status)` | 等**任意一个**子进程结束, 返回其 PID; `status` 带退出码 |
| `waitpid(pid, &status, options)` | 等**指定**子进程; `options` 可含 `WNOHANG` (不阻塞) |
| `wait4`, `waitid` | 更细的控制 (资源用量, 更多选项) |

**语义要点**:

- 若子进程已结束但未被 `wait`, 它处于 **zombie** 状态, `wait` 立即返回并**回收**它 (§16);
- 若没有子进程, `wait` 返回 `-1` 并设 `ECHILD`;
- `status` 不是退出码本身, 要用宏解析: `WIFEXITED(status)` / `WEXITSTATUS(status)` / `WIFSIGNALED(status)` / `WTERMSIG(status)`.

### 14.3 完整可运行例子: `fork` + `exec` + `wait`

```c
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/wait.h>

int main(void) {
    printf("hello (pid:%d)\n", (int) getpid());

    pid_t rc = fork();
    if (rc < 0) {                       /* fork 失败 */
        fprintf(stderr, "fork failed\n");
        exit(1);
    } else if (rc == 0) {               /* 子进程 */
        printf("child (pid:%d)\n", (int) getpid());

        char *myargs[3];
        myargs[0] = "wc";               /* 要执行的程序名 (在 PATH 中查找) */
        myargs[1] = "notes.txt";        /* 传给 wc 的参数: 文件名 */
        myargs[2] = NULL;               /* argv 必须以 NULL 结尾 */

        execvp(myargs[0], myargs);      /* 成功: 不返回; 失败: 返回 -1 */
        printf("this shouldn't print out\n");   /* 只有 execvp 失败才会到这里 */
        exit(1);                        /* 失败要主动退出, 别让子进程继续跑父进程的代码 */
    } else {                            /* 父进程 */
        int wc = wait(NULL);            /* 等任意子进程结束, 返回其 PID */
        printf("parent of %d (wc:%d) (pid:%d)\n", rc, wc, (int) getpid());
    }
    return 0;
}
```

**逐项解释**:

| 项 | 说明 |
|---|---|
| `execvp(file, argv)` 参数 | `file` 是程序名, 会在 `PATH` 的每个目录里找; `argv[0]` 按约定是程序名本身, `argv` 必须以 `NULL` 结尾 |
| `execvp` 返回值 | **成功不返回**; 失败返回 `-1` 并设 `errno` |
| `wait(NULL)` 参数 | `NULL` 表示不关心退出状态 |
| `wait` 返回值 | 结束的子进程 PID; 无子进程则 `-1` |
| 输出示例 | `hello (pid:1001)` / `child (pid:1002)` / `  3  20 120 notes.txt` / `parent of 1002 (wc:1002) (pid:1001)` |

**与考点的对应**:

1. **`rc` 在父子两侧取值不同** — 对应 Q2 的 1X 2Y.
2. **`execvp` 成功则下面的 `printf` 不执行** — 对应 Q3 的 1X 1Y.
3. **`wc` 的输出是子进程 (新映像) 打的**, 与父进程的 `printf` 交错 — 顺序不确定.
4. **`wait` 返回的 PID 等于 `rc`** — 因为只有一个子进程; 若有多个子进程, `wait` 返回的是**任意一个**已结束的, 所以多子进程时要用 `waitpid` 指定.
5. **`exit(1)` 那行不能省**: 若 `execvp` 失败而子进程继续执行 `return 0`, 父进程会看到「子进程正常退出」, 而实际上命令根本没执行 — 这类 bug 在 shell 实现里很常见.

---

## 15. 进程终止 (p.23)

- **自愿终止 (voluntary)**: 进程执行最后一条语句后请求 OS 删除自己 — `exit()`, 或从 `main()` **return**.
- **非自愿终止 (involuntary)**:
  - 父进程可以**终止 (terminate)** 子进程的执行 (通过发送**终止信号 (termination signal)**);
  - 若干错误/故障条件 (error and fault conditions) 也会导致进程终止 (如除零, 非法访存, 见 Lec05 §11.4).
- **返回终止状态 (return termination status)** 由子进程交给父进程; 父进程用 `wait()`, `wait4()`, `waitid()`, `waitpid()` 取得.
- 之后 OS **反分配 (de-allocate)** 该进程的资源.

> 「return from main」与 `exit()` 等价: C 运行时在 `main` 返回后调用 `exit`, 它再触发内核的进程终止流程.

---

## 16. 僵尸进程 (zombie process, UNIX) (p.24)

### 16.1 定义与机制

- 进程处于 terminated 状态时, 我们称它为**僵尸进程 (zombie)**.
- 进程退出后, OS **仍然保留该进程的 PCB**, 好让父进程 (必要的话) 拿到信息:
  - **退出状态 (exit status)**;
  - **资源使用情况 (resource usage)**.
- 父进程用 `waitpid()` (及同类) **通知 OS** 把这个僵尸子进程**彻底移除**.

### 命题 16.1 (僵尸态是「保留 PCB 直到父进程取走」的必然产物)

- **假设**: (i) OS 要向父进程报告子进程的退出状态与资源用量; (ii) 子进程退出时父进程可能还活着, 且未必已调用 `wait*()`.
- **结论**: 子进程退出后, 其 PCB (至少状态 + 退出码 + 记账信息) 必须继续存在, 直到父进程调用 `wait*()` 读取为止; 这段「已死但未收尸」的区间就是僵尸态. 若父进程永不 `wait`, 僵尸就永不消失.
- **证明**: 反证 — 若退出时立刻销毁 PCB, 则 (i) 要求的退出状态与资源用量无处保存, 父进程的 `wait*()` 无从返回这些值, 与 (i) 矛盾. 因此必须保留; 又因 OS 无法预知父进程何时调用 `wait*()`, 保留期只能由「父进程调用 `wait*()`」这一外部事件终结. 于是僵尸态的长度等于父进程从子进程退出到调用 `wait*()` 的时间. $\blacksquare$
- **工程对策** (讲义延伸, 非 slides 要求):
  - 父进程用 `SIGCHLD` 信号处理 + `waitpid(-1, ..., WNOHANG)` 及时回收;
  - 父进程先死则子进程被 `init`/`systemd` 收养并自动回收, 所以「孤儿」通常不成为问题, 真正的问题是「僵尸」.

### 16.2 僵尸与孤儿

| 概念 | 定义 | 谁负责清理 |
|---|---|---|
| **僵尸 (zombie)** | 已退出但父进程尚未 `wait`; PCB 还在 | 父进程 `wait*()` |
| **孤儿 (orphan)** | 父进程已死, 自己还活着 | `init`/`systemd` 收养, 之后正常退出并被回收 |

> 记忆: 僵尸是「死人不放手」, 孤儿是「活人没人管」. 用 `ps` 看, 僵尸的 `STAT` 列是 `Z`.

---

## 17. 挂起进程 (suspending a process) (p.25-27)

### 17.1 定义与原因 (p.25)

**挂起 (suspend)**: 暂时**停用 (deactivate)** 进程, 使它在**处理器调度 (processor scheduling)** 中**不再被考虑**.

为什么挂起:

1. 应**用户请求** (如 `Ctrl-Z`);
2. 应**父进程请求**;
3. OS 可能主动挂起一个 **blocked** 进程, 以便把它占的内存腾给另一个 ready 进程 (即**换出 (swap out)**).

被挂起的进程必须由**另一个进程恢复 (resume)**.

**挂起 vs 阻塞 的区别** (slides 原文): **blocking is triggered by internal activity of the process, while suspend is coming from external**.

| | Blocked (阻塞) | Suspended (挂起) |
|---|---|---|
| 触发来源 | 进程**自己**发起的等待 (等 I/O, 等通信) | **外部**: 用户 / 父进程 / OS |
| 含义 | 等某事件才能继续 | 暂不参与调度 (可能已被换出内存) |
| 谁能解除 | 事件发生 (I/O 完成) | 必须由另一进程 `resume` |
| 是否占内存 | 通常仍在内存 | 可能被换出到磁盘 |

> 一句话: **blocked 是「我在等」, suspended 是「别人叫我先别跑」**. 两者**不互斥** — 一个进程可以同时是 blocked 且 suspended (p.27 的 suspended-blocked).

### 17.2 五状态图 (p.26)

p.26 是**不含挂起**的基础五状态图. 它的四条边与四句标注一一对应:

```text
New --(after allocation)--> Ready --Scheduled--> Running --completion--> Terminated
                               ^                    |
                               |  Descheduled       |  Waiting for resource or event
                               +------- Running     v
                              Blocked --(I/O or event completion)--> Ready
```

即 `Ready $\to$ Running` 是 **Scheduled**; `Running $\to$ Ready` 是 **Descheduled**; `Running $\to$ Blocked` 是 **Waiting for resource or event**; `Running $\to$ Terminated` 是 **completion**.

### 17.3 加入挂起后的七状态图 (p.27)

在 p.26 基础上新增两个**绿色**状态:

- **Suspended Ready (挂起就绪)**: 已就绪但被挂起, 不参与调度;
- **Suspended Blocked (挂起阻塞)**: 在等待事件的同时被挂起.

新增的粉色边 (必须逐条记住):

| 边 | 含义 |
|---|---|
| **Running $\to$ Suspended Ready** | 正在跑的进程被挂起 (直接 suspend) |
| **Ready $\to$ Suspended Ready** | 就绪进程被挂起 |
| **Blocked $\to$ Suspended Blocked** | 阻塞进程被挂起 (最常见: OS 为腾内存换出阻塞进程) |
| **Suspended Ready $\to$ Ready** | **Resume**: 恢复成普通就绪, 等被调度 |
| **Suspended Blocked $\to$ Blocked** | **Resume**: 恢复成普通阻塞, 继续等事件 |
| **Suspended Blocked $\to$ Suspended Ready** | 它等的事件发生了 (**I/O or event completion**) — 但仍在挂起集合里, 只是从「挂起阻塞」变「挂起就绪」 |

**易错**: `Suspended Blocked` 事件完成后**不能**直接变 `Ready`, 只能变 `Suspended Ready`; 必须先 `Resume` 才回到可被调度的 `Ready`. 原因: 挂起是外部强加的, 事件完成只解除了「等」, 没解除「被挂起」.

### 命题 17.1 (挂起不改变「等待依赖」, 自拟)

- **假设**: 进程 $P$ 因等事件 $e$ 而 blocked, 随后被挂起成 suspended-blocked.
- **结论**: $e$ 发生后, $P$ 只能进入 suspended-ready; 它既不满足 running 的条件 (不在调度集合内), 也不满足 ready 的条件 (仍被挂起).
- **证明**: 由 p.27 的状态图, suspended-blocked 的出边只有两条: 到 blocked (resume) 与到 suspended-ready (事件完成). 没有到 running 或 ready 的边. 因此 $e$ 发生后唯一可走的是到 suspended-ready. 若允许直接到 ready, 则「挂起」这个属性会在事件完成时被意外清除, 与「挂起只能由 resume 解除」的定义矛盾. $\blacksquare$

### 自测 3: 挂起路径

- **问**: 一个进程在等磁盘 `read()` 时被 OS 换出, 之后磁盘中断到达, 再到被恢复调度. 画状态序列.
- **答**: `running $\to$ blocked` (发起 read) $\to$ `suspended blocked` (被 OS 换出) $\to$ `suspended ready` (磁盘 I/O 完成) $\to$ `ready` (被 resume) $\to$ `running` (被 schedule).

---

## 18. 信号 (signals) (p.28-32)

### 18.1 定义 (p.28)

**信号 (signal)**: UNIX 系统用来**通知进程某事件已发生**的机制; 有时被称为**软件中断 (software interrupt)**.

基本上由系统调用实现: `kill()`, `signal()`, `sigaction()`, `raise()`, `pause()`, `sigsuspend()` 等.

每个信号有一个**数值 / 符号名**:

- `SIGINT`: value = **2**, 按下 Ctrl-c 时产生;
- `SIGCHLD`: value = **17**, 子进程执行结束或被终止时产生.

> `kill()` 的名字很误导: 它只是**发信号**, 不等于杀进程; 只有当信号是 `SIGKILL` (且对方不能捕获) 时才必然致死.

### 18.2 同步信号 vs 异步信号 (p.29-30)

| 类型 | 定义 (slides 语义) | 例 |
|---|---|---|
| **同步信号 (synchronous signal)** | 由**当前运行进程的当前指令本身**触发, 并被 OS **立即**投递给该进程 | 非法内存访问 (illegal memory access), 除零 (division by zero) |
| **异步信号 (asynchronous signal)** | 由**外部事件/活动**产生, 在目标进程收到信号的时刻**不是**由它当前的动作触发; 到达时刻不可预测 (arrive at unpredictable times) | 定时器警报 (timer alarm); 父进程用 `kill()` 杀子进程 |

#### 两条完整链路 (p.29 图 / p.30 图)

- **同步** (p.29): 进程 X 解引用 NULL 指针 $\to$ 内存保护异常 (memory protection exception) $\to$ 跳到 OS 的中断处理例程 $\to$ OS 识别异常原因 $\to$ 向 X 投递 `SIGSEGV`.
  要点: 「访问非法地址」是**一条指令**干的, 所以是**同步**; OS 不是「碰巧」发现, 而是被硬件异常**同步**地拉进来的.
- **异步** (p.30): 进程 X 调用 `kill(Y, SIGKILL)` $\to$ 切到内核态 (switch to kernel mode) $\to$ OS 向 Y 投递 `SIGKILL`.
  要点: Y 完全不知道 X 何时动手 $\to$ **异步**. 这与 2023 Final Q1 的「非法访存是硬件 trap, 再由 OS 处理」是同一套机制视角 (详见 Lec05 §11.4).

### 18.3 进程如何处置信号: catch / ignore / mask (p.31)

进程可以决定**捕获 (catch)**, **忽略 (ignore)** 或**屏蔽 (mask)** 一个信号:

- **捕获 (catch)**: 事先指定一个例程 — **信号处理程序 (signal handler)** — 让 OS 在该进程收到该信号时调用它; 用 `signal()` 或 `sigaction()` 把 handler 登记给 OS.
- **忽略 (ignore)**: 告诉 OS 我不想处理这个信号.
- **屏蔽 (mask)**: 指示 OS **在该进程清除信号屏蔽字 (signal mask) 之前, 不要投递该类型信号** (不是丢弃 — 是暂缓递送).
- **例外 (必须背)**: **`SIGKILL` 与 `SIGSTOP` 不能被捕获, 阻塞或忽略** (cannot be caught, blocked or ignored).

> slides 在 "Catching" 条目旁另写了一句 "Using OS's default action". 按标准 UNIX 语义, **default / ignore / catch** 是三个并列的处置方式, 而 mask 是「暂缓递送」的第四种动作. 复习以「可设 handler / 可忽略 / 可 mask, 但 `SIGKILL`/`SIGSTOP` 三者皆不可」为准.

#### 三种处置的语义差别 (自拟)

| 处置 | 信号到达时 | 之后还是否会递送 |
|---|---|---|
| default | 执行该信号的默认动作 (终止 / 终止+core / 停止 / 忽略) | 不再 |
| ignore | 丢弃 | 不再 |
| catch | 跳去执行 handler, 返回后继续原指令流 | 不再 (该次已处理) |
| mask | **不递送**, 保持 pending | **会** — 解除 mask 后补送 |

- 关键区别: **mask 是延迟, 不是丢弃**; ignore 是丢弃. 这是最常考的一句话.

### 18.4 OS 怎么知道该进程要如何处理某信号 (p.32)

- 进程的 **PCB 里有一个指向「信号处理程序向量 (vector of signal handlers)」的指针**, 逻辑上按**信号编号排序**; 每一项对应那个信号的 handler 函数.
- **子进程继承父进程的设置** (a child process inherits the setting from its parent).
- **但** 若之后用 `exec...()` 加载新程序映像: 凡设过**自定义 handler** 的信号, 其处置会被**重置为默认 (default)**.

> 为什么 `exec` 要重置? 因为旧 handler 的代码在旧映像里, `exec` 之后那段代码已经不存在了 — 继续指过去就是野指针. 而 `ignore` 与 `mask` 设置在 `exec` 后是**保留**的 (POSIX 约定).

### 18.5 一张表: `fork` 与 `exec` 对信号处置的影响 (自拟)

| 项目 | `fork` 后 | `exec` 后 |
|---|---|---|
| 自定义 handler | 继承 | **重置为 default** |
| `ignore` 设置 | 继承 | **保留** |
| `mask` (屏蔽字) | 继承 | **保留** |
| pending 信号 | 不继承 (子进程清空) | 保留 |

- 记忆: `exec` 只「清掉」那些**依赖旧代码**的设置 (handler), 不依赖代码的设置 (ignore / mask) 留下来.

### 自测 4: 信号的三个易错点

- **问**: (a) `SIGKILL` 和 `SIGINT` 在「能否 catch/mask」上有何不同? (b) 同步 `SIGSEGV` 的典型触发链? (c) 父进程设了 `SIGUSR1` 的 handler, 子进程 `exec` 了 `/bin/ls`, 该 handler 还在吗?
- **答**:
  - (a) `SIGKILL` 与 `SIGSTOP` **不可**捕获/阻塞/忽略; `SIGINT` 可以设 handler, 也可以 mask.
  - (b) NULL 解引用 $\to$ 内存保护故障 (protection fault, 硬件异常) $\to$ 陷入内核 $\to$ 内核识别原因 $\to$ 投递 `SIGSEGV` (同步).
  - (c) **不在**. `exec` 把自定义 handler 重置为默认; 子进程是 `ls`, 它对 `SIGUSR1` 用默认动作.

---

## 19. 代码档案: `check_syscall.c` 与系统调用入口 (与 Lec05 共用)

本讲反复说「进程通过系统调用获得 OS 服务」. 同夹 `code example/check_syscall.c` 用最短的代码把这句话落到指令上:

```c
#include <fcntl.h>

void test_open() {
    int fd = open("test.txt", O_RDONLY);   /* 请求内核服务: 打开文件 */
}                                          /* fd 未使用, 也没有 close -> fd 泄漏 */

int main() {
    test_open();
    return 0;
}
```

编译 (同夹 `Makefile` 的规则):

```bash
gcc -S -O0 check_syscall.c -o check_syscall.s
```

- `-S` 只生成汇编;
- `-O0` 关闭优化. 若开 `-O2`, 编译器发现 `fd` 无人使用, 会**删掉整个 `open` 调用**, 汇编里就看不到 `syscall` 了.

`test_open` 的汇编 (Intel 语法):

```asm
test_open:
    endbr64                  # CET 安全检查: 合法间接跳转目标
    push    rbp              # 保存调用者的 RBP
    mov     rbp, rsp         # 建立本函数栈帧
    sub     rsp, 16          # 留 16 字节给局部变量
    mov     esi, 0           # 第 2 参数 flags = O_RDONLY = 0
    lea     rax, [rip+.LC0]  # 装入 "test.txt" 的地址
    mov     rdi, rax         # 第 1 参数 filename -> RDI
    mov     eax, 0           # 清 EAX (调用约定: 无向量寄存器参数)
    call    open@PLT         # 进入 glibc 的 open
    mov     [rbp-4], eax     # 保存返回值 fd
    leave                    # 撤销栈帧
    ret                      # 返回调用者
```

**参数与返回值**:

| 项 | 含义 |
|---|---|
| `open(path, flags)` | `path` 是文件路径; `flags` 里 `O_RDONLY = 0` 表示只读 |
| 返回 `fd >= 0` | 文件描述符, 是内核 **fd 表**的下标 (0/1/2 已被 stdin/stdout/stderr 占用) |
| 返回 `-1` | 失败, 原因在 `errno` (如 `ENOENT`) |

**与考点的对应**:

1. **用户态到内核态的跳板**: 真正把特权级切过去的是 glibc 里的 `syscall` 指令, 不是这里的 `call open@PLT`. 从 `test_open` 看, `open` 只是一次**普通函数调用**; 这正是 API 层制造的假象 (§ p.6 的层次图).
2. **`fork`/`exec`/`wait` 也是同一种机制**: 它们都是 C 库函数, 底下也是一条陷入指令. 所以「系统调用 = 库函数 + 一条特殊指令」这个模型对本讲所有操作都成立.
3. **`-O0` 的必要性**: 与「观测机制」有关 — 想看见机制, 就不能让优化把机制删掉.

> 完整的汇编逐行分析, `0x101` 为什么是 `openat`, `cmp` 与 `-4095` 的错误区间判断, 见 `Lec/Lec05 virtualize cpu/Lec05 virtualize cpu 讲义.md` §3.4. 本讲只要求知道「`open` 最终会变成一条陷入指令」.

---

## 20. 小结 (p.33) 逐句对读

slides 的四句总结, 逐句对应本文:

1. 为管理和控制运行中的进程 (应用), OS 需要**若干机制**来跟踪进程当前状态.
   - $\to$ §5 的状态机 + §6 的 PCB.
2. 需要**各种数据结构**: 进程控制块 (PCB), 进程表 (process table) 与各种链表 (lists).
   - $\to$ §6-§8. 三种结构各管一件事: PCB 装信息, 进程表按 PID 查, 链表按状态取.
3. OS 提供**一组操作**让我们与进程打交道 (create / destroy / suspend / resume / wait / IPC / …).
   - $\to$ §10-§18.
4. Unix 引入**信号**, 让**用户态 (user mode) 进程之间**可以交互; **内核也用它**向进程通知系统事件.
   - $\to$ §18. 注意「内核也用它」: `SIGSEGV`, `SIGCHLD`, `SIGALRM` 都是内核产生的.

---

## 21. 常见错误

1. **`Suspended Blocked` 事件完成 $\to$ `Suspended Ready`**, 不是 `Ready` (p.27). 这是状态图题的第一大坑.
2. **`blocked` 不能直接 $\to$ `running`**: 必经 `ready` (p.9, p.26, p.27 三张图一致).
3. **`fork` 返回值是「三分法」**: 子 `0` / 父正数 / 失败 `-1`. 「父子虚拟地址相同, 变量副本独立」.
4. **`fork` 计数题不是无脑 $2^{\#\text{fork}}$**: 数的是「落在同一语句上的进程数」(命题 12.2 的推论).
5. **`exec` 成功则不返回**: 后面同一函数体的语句不再执行 (p.22 的 C 选项陷阱). 失败才返回 `-1`.
6. **`exec` 会重置自定义 handler**, 但 `ignore`/`mask` 保留.
7. **`zombie` 不是 bug, 是设计**: 保留 PCB 供父进程读退出状态; 父进程不 `wait` 才成为问题 (命题 16.1).
8. **`ps` 无选项只看当前终端**, 不是「看全部进程」; 看全部要 `-e`.
9. **`pstree` 显示的层级是父子关系**, 不是调度顺序, 也不是创建时间顺序.
10. **`mode switch $\ne$ context switch`**: 处理信号要进内核, 却不一定要换进程 (Lec05 §6).
11. **`fork` 之后「谁先跑」不确定**: 不要把输出顺序当答案; 题目只问个数.
12. **`wait` 的 `status` 不是退出码**: 要 `WEXITSTATUS(status)` 才是; 直接打印 `status` 会得到 `256` 这类值.
13. **`malloc` 成功 $\ne$ 物理内存已分配**: 地址空间是「保留」不是「已映射」(命题 4.1); 真正访问才可能缺页.
14. **`SIGKILL`/`SIGSTOP` 既不能 catch 也不能 mask**: 别把「可以忽略」推广到所有信号.

## 22. 自检清单

读完本讲, 应能不查书回答:

- [ ] 用四种等价说法定义「进程」(p.5), 并说明「程序 vs 进程」的差别.
- [ ] 说出进程抽象必须保存的四类信息, 并给每类一个「不保存就出错」的例子 (命题 3.1).
- [ ] 画出地址空间四段, 说明各自存什么, 向哪个方向生长, 哪两段之间有空洞.
- [ ] 默写五个状态与六条边, 并说明 `blocked` 为什么不能直接到 `running` (命题 5.1).
- [ ] 列出 PCB 的至少 8 个字段, 并说清 `PC` 与 `register context` 的关系.
- [ ] 区分「进程表」与「ready/blocked 链表」各自的用途与索引方式 (命题 7.1).
- [ ] 解释 `Current` 为什么是 per core (命题 8.1).
- [ ] 说出 `ps` 与 `pstree` 各自看什么; `-s` 与 `-p` 分别做什么.
- [ ] 默写 `fork` 返回值三分法, 并解释为什么子进程拿 `0`.
- [ ] 证明「$n$ 次无条件 `fork` 得 $2^n$ 个进程」(命题 12.2), 并说明条件过滤时怎么数.
- [ ] 把 p.20-22 三题的答案 (2X; 1X 2Y; 1X 1Y) 与理由讲清, 包括 `exec` 失败时会变成什么.
- [ ] 说明 `exec` 之后哪些东西保留 (PID, fd, mask, ignore), 哪些被重置 (handler, 代码/数据/栈).
- [ ] 用命题 16.1 解释僵尸态的必然性, 并说出它和孤儿的区别.
- [ ] 画出七状态图, 逐条说出六条粉色边, 并解释 `Suspended Blocked` 为什么不能直接到 `Ready`.
- [ ] 区分同步信号与异步信号, 给出各自的完整触发链.
- [ ] 说明 catch / ignore / mask 三者的差别, 特别是「mask 是延迟不是丢弃」.
- [ ] 说明 `SIGKILL`/`SIGSTOP` 的特殊性, 以及 `fork`/`exec` 对信号设置的影响 (表 §18.5).

## 23. 与前后章

- **前**: Lec03 导论 (OS 的服务与结构, 为什么需要进程抽象); OSTEP Ch.2 (虚拟化的直觉: 每个进程以为自己独占一台机器).
- **并行必读**: OSTEP Ch.4 *Abstraction: The Process* (正式定义, 状态, PCB); OSTEP Ch.5 *Process API* (`fork`/`exec`/`wait` 的完整 `.c` 例子, 本文 §12.4 与 §14.3 与它对齐).
- **后**: Lec05 (用 PCB 里的 register context 做上下文切换; trap / interrupt / timer; mode switch vs context switch); Lec06 (就绪队列 + 优先级 + 状态机, 决定「下一个跑谁」); Lec07 (把地址空间与执行流拆开, PCB 里再分出线程控制块 TCB; `fork` 与 `pthread_create` 的成本差异来自这里); Lec08-Lec09 (阻塞状态与信号量/条件变量; 死锁时进程都在 blocked); Lec13 (blocked + suspended 的组合就是「换出」, 与页替换算法共用「腾内存」的动机).
