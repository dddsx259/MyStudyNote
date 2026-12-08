# OSTEP Ch.4 — The Abstraction: The Process: 进程抽象

- **来源**: `Lec/Lec04 process abstraction/OSTEP 4 process.pdf` (13 页; 原书 `cpu-intro.pdf`)
- **课程**: COMP3230B Principles of Operating Systems (HKU); 对应 `Lec/Lec04 process abstraction/Lec04 process abstraction.pdf`
- **原书**: OSTEP Ch.4, v1.10, §4.1–§4.6 (+ References / Homework (Simulation))
- **在线**: http://pages.cs.wisc.edu/~remzi/OSTEP/cpu-intro.pdf
- **必读范围**: 全书 (13 页). 其中 §4.1 (机器状态), §4.4 (三态与两条轨迹), §4.5 (xv6 `proc`) 是课堂与考试的核心; §4.3 的创建步骤要能按顺序背出; Homework 的 `process-run.py` 只作状态机练习.
- **本章 Figure**: 4.1 加载 (program → process), 4.2 状态转换图, 4.3 纯 CPU 轨迹, 4.4 CPU + I/O 轨迹, 4.5 xv6 `struct context` / `enum proc_state` / `struct proc` — **全部讲解**
- **本章教材代码**: Figure 4.5 的 xv6 内核结构体 (**原文入库**, 属书中「关键结构体」类); 本章**无**用户态 `.c` 示例程序 (书里第一个 `.c` 出现在 Ch.2, 进程 API 的 `.c` 在 Ch.5). 仿真器 `process-run.py` 属作业工具, 非教材正文代码.

> 一句话: **进程 (process) 就是正在运行的程序 (a running program)**. 程序本身是「死的东西」— 躺在磁盘上的一堆指令与静态数据; OS 把这些字节变成会跑的东西. 要描述一个进程, 就要清点它的 **机器状态 (machine state)**: 地址空间里的内存, 寄存器 (含 **程序计数器 (program counter, PC)** 与 **栈指针 (stack pointer)**), 以及 I/O 信息 (如打开的文件). 本章给的是**抽象与状态**, 不含 `fork` 细节 (那是 Ch.5).

---

## 0. 一页速览

| 位置 | 主题 | 关键结论 |
|---|---|---|
| p.1 | 开篇 | 进程 = 运行中的程序; 程序是死的, OS 让它活; 典型系统看似同时跑几十上百个进程 |
| p.1 | Crux | 物理 CPU 只有少数几颗, 如何造出「几乎用不完的 CPU」的幻觉? 答案: **虚拟化 CPU** + **时间共享 (time sharing)** |
| p.1–2 | 机制与策略 | **机制 (mechanism)** = 低级方法/协议 (如 **上下文切换 (context switch)**); **策略 (policy)** = 做决策的算法 (如 **调度策略 (scheduling policy)**) |
| p.2 | TIP 时间/空间共享 | 时间共享: 轮流用一会儿; **空间共享 (space sharing)**: 在空间上切开分给使用者 (如磁盘块) |
| p.2–3 | §4.1 抽象 | 机器状态三件套: **地址空间 (address space)**, **寄存器 (register)** (含 PC, 栈指针, 帧指针), **I/O 信息** (打开的文件列表) |
| p.3 | §4.2 API | Create / Destroy / Wait / **杂项控制 (suspend, resume)** / Status 五类 |
| p.4–5 | §4.3 创建 | 加载代码与静态数据 (**急切 (eager)** vs **惰性 (lazy)**) → 建栈 (填 `argc`/`argv`) → 建堆 → 默认三个 **文件描述符 (fd)** → 跳到 `main()` |
| p.5–6 | §4.4 状态 | **运行 (Running)** / **就绪 (Ready)** / **阻塞 (Blocked)**; 转换: scheduled, descheduled, I/O initiate, I/O done |
| p.6–7 | 轨迹 | Figure 4.3 纯 CPU: 一个跑完另一个才跑; Figure 4.4 CPU+I/O: 阻塞让出 CPU, I/O 完成回 Ready 但**不立刻**被调度 |
| p.7–9 | §4.5 数据结构 | **进程列表 (process list)** / **任务列表 (task list)**; 每项是一个 **进程控制块 (process control block, PCB)**; xv6 `struct context` + `enum proc_state` + `struct proc` |
| p.8–9, 10 | 终态 | **僵尸 (zombie)**: 已退出但未清理, 留着让父进程看 **返回码 (return code)**; 父进程 `wait()` 后才回收 |

---

## 1. 本章在回答什么 (crux)

### 1.1 进程的非正式定义 (p.1)

本章讨论 OS 提供给用户的最基础抽象之一: **进程**. 其非正式定义很简单:

> **定义 (进程, process)**: 一个 **正在运行的程序 (a running program)** [V+65, BH70].

**程序 (program)** 本身是没有生命的东西: 它只是躺在磁盘上的一堆 **指令 (instruction)** (可能还有一些 **静态数据 (static data)**), 等着被唤醒. 是 OS 把这些字节拿去跑起来, 把程序变成有用的东西.

### 1.2 为什么需要「很多 CPU」(p.1)

人往往想同时跑不止一个程序: 桌面或笔记本上可能同时跑浏览器, 邮件程序, 游戏, 音乐播放器等等. 事实上, 典型系统表面上可能同时跑几十甚至上百个进程. 这让系统好用: 你不必操心「现在有没有空闲 CPU」, 直接跑程序就行.

> **CRUX: HOW TO PROVIDE THE ILLUSION OF MANY CPUS? (如何提供许多 CPU 的幻觉)**
> 物理 CPU 只有少数几颗, OS 如何提供「几乎用不完的 CPU」这种幻觉?

OS 通过 **虚拟化 CPU (virtualizing the CPU)** 造出这个幻觉: 跑一个进程, 停掉它, 再跑另一个, 如此反复. 当实际上只有一颗 (或少数几颗) 物理 CPU 时, OS 用这种手法让人相信存在许多虚拟 CPU.

> **定义 (CPU 时间共享, time sharing of the CPU)**: 让资源先被一个实体用一小会儿, 再被另一个用一小会儿, 从而被多方共享. 它让用户想跑多少并发 (concurrent) 进程就跑多少; 潜在代价是 **性能**: 因为必须共享 CPU, 每个进程都会跑得更慢.

### 1.3 机制与策略 (p.1–2)

要把 CPU 虚拟化, 并虚拟化得好, OS 既需要一些 **低级机制 (low-level machinery)**, 也需要一些 **高级智能 (high-level intelligence)**.

> **定义 (机制, mechanism)**: 实现某项所需功能的低级方法或协议. 例: 后面会学的 **上下文切换 (context switch)** — 它给 OS 「停下一个程序, 在同一 CPU 上启动另一个」的能力; 这套时间共享机制被所有现代 OS 使用.

> **定义 (策略, policy)**: OS 内部做某类决策的算法. 例: 给定若干可跑的程序, OS 该跑哪个? 由 OS 里的 **调度策略 (scheduling policy)** 决定, 它大概会用 **历史信息** (过去一分钟里谁跑得多), **负载知识 (workload knowledge)** (跑的是哪类程序), 与 **性能指标 (performance metrics)** (系统在优化交互性能, 还是 **吞吐 (throughput)**) 来做决策.

> **TIP: SEPARATE POLICY AND MECHANISM (分离策略与机制)**
> 许多 OS 里的常见设计范式是把高层策略与底层机制分开 [L+75]. 可以把机制想成回答系统的 **how** 问题 (例如: OS 怎么做一次 context switch?), 策略回答 **which** 问题 (例如: OS 此刻该跑哪个进程?). 分开二者使你能改策略而不必重想机制, 因而是一种 **模块化 (modularity)** — 一条通用的软件设计原则.

> **TIP: USE TIME SHARING (AND SPACE SHARING) (用时间共享, 也用空间共享)**
> 时间共享是 OS 共享资源的基本手法: 让资源被一个实体用一小会儿, 再被另一个用一小会儿, 于是该资源 (如 CPU 或网络链路) 可被多方共享. 与时间共享对应的是 **空间共享 (space sharing)**: 把资源在 (空间上) 切开分给想用它的人. 例如磁盘空间天然是空间共享资源: 一个 **块 (block)** 一旦分给某个文件, 通常在用户删掉原文件之前不会再分给别的文件.

**命题 4.1 (时间共享 vs 空间共享的判据) (自拟) — time vs space sharing**
**假设**: 一类资源被 $n$ 个使用者使用, 且资源本身不可分割地「切开」给某一使用者长期占用.
**结论**: 若任一时刻只有一个使用者能使用资源 (如 CPU 的执行单元), 则共享方式必是**时间共享**; 若资源可被划分成互不重叠的部分并同时分给不同使用者 (如磁盘块, 内存帧), 则可用**空间共享**.
**证明**: 若资源在同一时刻只能服务一个使用者, 要让 $n$ 个使用者都推进, 只能沿时间轴串行分配 (轮流), 这就是时间共享. 若资源可分成不相交的若干份, 且各份能同时被独立使用, 则把每份长期分给一个使用者即可, 无需轮流, 这就是空间共享. 两者可以叠加: CPU 是时间共享, 但它访问的内存是空间共享的. $\blacksquare$

---

## 2. §4.1 抽象: 进程 (The Abstraction: A Process) (p.2–3)

OS 对「正在运行的程序」提供的抽象, 就叫 **进程**. 如前所述, 进程就是一个正在运行的程序; 在任意瞬间, 我们可以通过清点它执行过程中访问或影响的系统各部分, 来概括这个进程.

要理解进程由什么构成, 就得理解它的 **机器状态 (machine state)**: 程序运行时能读或更新的东西. 在给定时刻, 机器的哪些部分对这次执行重要?

| 组成 | 内容与理由 |
|---|---|
| **内存 (memory) / 地址空间** | 指令在内存里; 运行中程序读写的 **数据 (data)** 也在内存里. 因此进程能寻址的那片内存 — 叫它的 **地址空间 (address space)** — 是进程的一部分 |
| **寄存器 (register)** | 许多指令显式读或更新寄存器, 显然它们是执行的一部分 |
| **特殊寄存器** | **程序计数器 (program counter, PC)** (有时叫 **指令指针 (instruction pointer, IP)**) 告诉我们程序下一条要执行哪条指令; 类似地, **栈指针 (stack pointer)** 与相关 **帧指针 (frame pointer)** 用来管理栈上的函数参数, 局部变量与返回地址 |
| **持久存储 / I/O 信息** | 程序也常访问持久存储设备; 这类 I/O 信息可以包括该进程当前打开的文件列表 |

**命题 4.2 (机器状态足以恢复执行) (自拟) — machine state determines resumption**
**假设**: 一个进程在指令 $I$ 处被停下; 我们保存了它的内存内容 (地址空间), 全部寄存器 (含 PC 与栈指针), 以及 I/O 状态 (打开的文件与偏移), 且这些内容在它被恢复前不被破坏.
**结论**: 该进程能从 $I$ 之后继续执行, 且结果与「从未被停下」完全一致.
**证明思路**: 程序的行为完全由「下一条指令 + 可见状态」决定: 取指由 PC 决定, 译码由指令位决定, 执行效果只依赖寄存器与内存. 若这些值逐一恢复, 那么从硬件角度看, 系统与「刚执行完 $I$ 的状态」不可区分 (状态等价), 后续每一步自然一致. 这正是 **上下文切换 (context switch)** 与 Ch.6 讨论的「保存/恢复寄存器」之所以可行的理由; 也是为什么 I/O 状态 (打开文件, 当前偏移) 也算进程状态的一部分. $\blacksquare$
**注意**: 保存的是**可观察状态**, 不含 cache, TLB 等硬件缓存 — 那些可以丢弃 (代价是变慢), 因为它们的值是可从内存重建的.

---

## 3. §4.2 进程 API (Process API) (p.3)

虽然真实进程 API 的讨论留到后面一章 (即 OSTEP Ch.5), 这里先给出任何 OS 接口都必须包含的大致内容. 这些 API 以某种形式存在于任何现代 OS 上.

| 能力 | 说明 |
|---|---|
| **创建 (Create)** | OS 必须有某种创建新进程的方法. 你在 shell 里敲一条命令, 或双击一个应用图标, OS 就被调用去创建一个新进程来跑你指定的程序 |
| **销毁 (Destroy)** | 既然有创建接口, 系统也提供强制销毁进程的接口. 当然, 许多进程会自己跑完退出; 但它们不退出时, 用户可能想杀掉它们, 所以一个能中止失控进程 (**失控进程, runaway process**) 的接口很有用 |
| **等待 (Wait)** | 有时等某进程停止运行很有用, 因此常提供某种等待接口 |
| **杂项控制 (Miscellaneous Control)** | 除杀进程或等进程外, 有时还能做别的控制. 例如多数 OS 提供某种方法 **挂起 (suspend)** 一个进程 (让它停一会儿不跑), 再 **恢复 (resume)** 它 (让它继续跑) |
| **状态 (Status)** | 通常还有接口取进程的一些状态信息, 例如它跑了多久, 或它处于什么状态 |

> **与课堂的接口**: 课堂 slides 会把这张表展开成 Unix 的 `fork` + `exec`, `wait*`, signal, 以及 Windows 的 `CreateProcess`. **本章只要建立「五类能力」的分类直觉**; `fork` 的返回值细节、`exec` 不返回等, 统统放在 Ch.5 讲义.

---

## 4. §4.3 进程创建: 再细一点 (Process Creation: A Little More Detail) (p.4–5)

有一个谜团该揭开一点: 程序如何变成进程? 具体说, OS 怎样让一个程序跑起来? 进程创建实际怎么发生?

### 4.1 Figure 4.1: Loading — 从程序到进程 (p.4)

图中左边是磁盘上的 **程序 (Program)**: `code` (代码), `static data` (静态数据); 右边是内存里的 **进程 (Process)**, 其地址空间自低到高排着 `code`, `static data`, `heap` (堆), `stack` (栈). 中间一支箭头写着 **Loading**: 取磁盘上的程序, 读进进程的地址空间.

```text
  磁盘 (Disk)                        内存 (Memory) / 进程地址空间
  ┌──────────────┐                  ┌──────────────────┐ 高地址
  │              │                  │  stack           │
  │  Program     │   Loading:       ├──────────────────┤
  │  ┌────────┐  │  取盘上程序,     │  heap            │
  │  │ code   │  │  读进进程的      ├──────────────────┤
  │  ├────────┤  │  地址空间        │  static data     │
  │  │static  │  │  ───────────►    ├──────────────────┤
  │  │ data   │  │                  │  code            │
  │  └────────┘  │                  └──────────────────┘ 低地址
  └──────────────┘
```

**必须看出的三件事**:

1. **程序在磁盘上是死的**: 只有 `code` 与 `static data` 两段; **堆与栈是进程才有的**, 创建时才建立.
2. **加载是复制**: 磁盘上的字节被读进内存, 之后进程改的是内存里的副本, 磁盘上的可执行文件不受影响 (所以你可以同时跑同一个程序的多个副本).
3. **地址空间的相对次序固定**: 代码与静态数据在下, 堆向上长, 栈在上方向下长 — 这个布局会在 Ch.13–Ch.15 (地址空间) 与 Ch.16–Ch.18 (分段/分页) 里再次出现.

### 4.2 创建进程的完整步骤 (p.4–5)

OS 为跑一个程序要做的第一件事, 是把它的 **代码** 与任何 **静态数据** (例如已初始化的变量) 装入内存, 装入进程的地址空间. 程序起初以某种 **可执行格式 (executable format)** 存在磁盘 (或现代系统的闪存 SSD) 上; 因此把程序与静态数据装入内存的过程, 需要 OS 从磁盘读那些字节并放到内存某处 (如 Figure 4.1 所示).

**急切 vs 惰性**:

- **早期 (或简单) OS**: 加载是 **急切地 (eagerly)** 做的, 即在跑程序之前一次性全部装完.
- **现代 OS**: 则 **惰性地 (lazily)** 做, 即只在程序执行过程中需要某段代码或数据时才装它.

要真正理解代码与数据的惰性加载如何工作, 你得先懂 **分页 (paging)** 与 **交换 (swapping)** 的机制 (内存虚拟化部分). 现在只需记住: 在跑任何东西之前, OS 显然必须做点工作, 把程序重要的部分从磁盘弄进内存.

代码与静态数据装进内存后, OS 在跑进程前还要做几件事:

1. **分配运行时栈 (run-time stack / stack)**: C 程序用栈放局部变量, 函数参数与返回地址; OS 分配这片内存并交给进程. OS 还会用参数初始化栈 — 具体说, 它会填好 `main()` 函数的参数, 即 `argc` 与 `argv` 数组.
2. **可能分配堆 (heap)**: C 程序里堆用于显式请求的 **动态分配 (dynamically-allocated)** 数据; 程序通过调 `malloc()` 请求这种空间, 通过调 `free()` 显式释放. 堆是链表, 哈希表, 树等数据结构所需要的. 堆起初很小; 随着程序运行并通过 `malloc()` 库 API 请求更多内存, OS 可能介入, 给进程分配更多内存来满足这些调用.
3. **其他初始化, 尤其与 I/O 相关**: 例如 UNIX 系统里, 每个进程默认有三个打开的 **文件描述符 (file descriptor)**: 分别对应 **标准输入 (standard input)**, **标准输出 (standard output)** 与 **标准错误 (standard error)**; 这些描述符让程序容易从终端读输入, 往屏幕打输出.

**最后一步**: 把代码与静态数据装入内存, 建好并初始化栈, 做完 I/O 相关设置后, OS 就 (终于) 把程序执行的舞台搭好了. 于是它剩最后一项任务: 从入口点, 也就是 `main()`, 开始跑程序. 通过一种专门机制 (下一章讨论) 跳到 `main()` 例程, OS 把 CPU 的控制权交给新创建的进程, 程序于是开始执行.

**把步骤压缩成背诵版**

```text
① 建进程表项 (PCB)
② 分配内存, 从磁盘装载 code + static data   (eager 或 lazy)
③ 建栈, 填 argc/argv
④ (可能) 建堆
⑤ I/O 初始化: 默认 fd 0/1/2
⑥ 设 PC = main 入口, return-from-trap 进用户态
```

> **注**: 第 ⑥ 步在 Ch.6 的 Figure 6.2 里展开为「Fill kernel stack with reg/PC → return-from-trap → restore regs → move to user mode → jump to main」. 本章只说「通过某种专门机制」, 因为 trap / return-from-trap 还没讲.

**命题 4.3 (创建步骤的次序约束) (自拟) — ordering constraints in creation**
**假设**: 上表六步是创建进程的必要工作; 程序入口 `main()` 的第一条指令就会用到栈 (保存返回地址/局部变量) 与 `argv`.
**结论**: ③ 必在 ⑥ 之前; ② 必在 ⑥ 之前 (否则取指取不到代码); 若程序一启动就 `malloc`, 则 ④ 可在 ⑥ 之后按需发生, 因此 ④ 是**唯一可以惰性化**的一步.
**证明**: ⑥ 一旦执行, CPU 就开始取 `main` 的第一条指令并可能立刻写栈, 所以此时栈与代码必须已在内存中, 否则会取指失败或写坏别人内存 ⇒ ②③ 必须先完成. 反之堆的分配可以推迟到第一次 `malloc` 时 (甚至更晚, 到第一次真正访问该页时), 因为 `main` 的第一条指令并不要求堆已存在 ⇒ ④ 可后置. ⑤ 也可延后到第一次 I/O, 但默认 fd 必须在程序看到它们之前就位. $\blacksquare$

---

## 5. §4.4 进程状态 (Process States) (p.5–6)

现在我们大致知道进程是什么, 也知道它怎么被创建, 接下来谈进程在给定时刻可能处于的不同 **状态**. 「进程可处于这些状态之一」的想法来自早期计算机系统 [DV66, V+65].

### 5.1 简化三态 (p.5–6)

| 状态 | 定义 |
|---|---|
| **运行 (Running)** | 进程正在某个处理器上跑. 这意味着它在执行指令 |
| **就绪 (Ready)** | 进程已准备好运行, 但由于某种原因 OS 选择此刻不跑它 |
| **阻塞 (Blocked)** | 进程执行了某种操作, 使它在**别的事件**发生前不准备运行. 常见例: 进程向磁盘发起 I/O 请求后变为阻塞, 于是另一个进程可以使用处理器 |

### 5.2 Figure 4.2: 状态转换图 (p.6)

图中三个圆圈是 `Running`, `Ready`, `Blocked`, 四条边:

```text
                     Scheduled
      ┌────────┐  ──────────────►  ┌───────────┐
      │ Ready  │                   │  Running  │
      └────────┘  ◄──────────────  └───────────┘
           ▲       Descheduled            │
           │                             │ I/O: initiate
           │ I/O: done                   ▼
           │                       ┌───────────┐
           └───────────────────────│  Blocked  │
                                   └───────────┘
```

更准确地说, 书中的图是:

- `Ready --Scheduled--> Running`
- `Running --Descheduled--> Ready`
- `Running --I/O: initiate--> Blocked`
- `Blocked --I/O: done--> Ready`

**逐条解读**:

1. 进程可**由 OS 裁量**在 ready 与 running 之间移动. 从 ready 移到 running 意味着该进程被 **调度 (scheduled)**; 从 running 移到 ready 意味着被 **取消调度 (descheduled)**.
2. 进程一旦变为 **阻塞** (例如发起 I/O 操作), OS 会让它保持阻塞, 直到某事件发生 (例如 I/O 完成); 那时进程重新移到 **ready** (并且如果 OS 决定, 也可能**立刻**移到 running).
3. **注意没有 `Blocked → Running` 这条边**: 阻塞结束后必须先回到 ready, 再等调度. 这是考试常设的陷阱选项.

**命题 4.4 (三态互斥与 blocked 的必经之路) (自拟) — states are exclusive; blocked must pass ready**
**假设**: 采用 Figure 4.2 的三态模型; 进程在任一时刻只处于一个状态.
**结论**: (a) 三态互斥; (b) 从 Blocked 到 Running 的任何**合法**路径必经过 Ready; (c) Blocked 只可能由 Running 进入.
**证明**: (a) 三态的定义分别以「是否占用处理器」与「是否在等事件」为判据, 三者条件互斥且穷尽 (占用处理器 ⇒ Running; 不占用且不需等 ⇒ Ready; 不占用且需等 ⇒ Blocked). (b) 图中从 Blocked 出发只有一条边到 Ready, 而 Running 只能由 Ready 经 Scheduled 进入, 故任何 Blocked→…→Running 的路径必含 Ready. (c) 图中进入 Blocked 的唯一边是 `Running --I/O: initiate--> Blocked`, 因为只有正在跑的进程才可能自己发起 I/O; 就绪或阻塞中的进程不会「发起」任何东西. $\blacksquare$
**推论**: 「I/O 完成时进程直接开始跑」这种说法在**状态机层面**永远错; 只能说「I/O 完成使它 ready, 而调度器可能立刻调度它」.

### 5.3 Figure 4.3: 纯 CPU 的两进程轨迹 (p.6)

先想象两个进程都在跑, 且**只用 CPU** (不做 I/O). 此时每个进程状态的轨迹如下:

| 时间 (Time) | Process 0 | Process 1 | 备注 (Notes) |
|---|---|---|---|
| 1 | Running | Ready | |
| 2 | Running | Ready | |
| 3 | Running | Ready | |
| 4 | Running | Ready | Process 0 此刻结束 |
| 5 | – | Running | |
| 6 | – | Running | |
| 7 | – | Running | |
| 8 | – | Running | Process 1 此刻结束 |

**解读**: 这张表假设调度器「一次只跑一个, 且让当前进程跑到结束」— 也就是后面要学的 **FIFO / 非抢占 (non-preemptive)** 风格. 现实中时间片更细, 会看到 Running/Ready 来回切换, 但**只有 CPU 的负载下 CPU 永不空闲**.

**命题 4.5 (纯 CPU 负载下利用率为 100%) (自拟) — CPU utilization with CPU-only workload**
**假设**: 系统里至少有 1 个 ready 进程, 且所有进程都不做 I/O (不阻塞); 调度器不空转.
**结论**: CPU 利用率 $=100\%$; 若两个各需 $C$ 个时间单位的进程串行跑, 总完成时间为 $2C$.
**证明**: 只要还有未完成且不阻塞的进程, 调度器总能选一个来跑 (至少有一个 ready), 因此每个时间单位都有进程在执行 ⇒ 利用率 $=1$. 两个各需 $C$ 的进程互不阻塞, 只能一个接一个用那唯一的 CPU, 故最后完成时刻为 $2C$. $\blacksquare$
**用途**: 这正是 Homework 第 1 题 `-l 5:100,5:100` 的答案 — 两进程都 100% 用 CPU, **利用率必然是 100%**, 不用跑仿真器也能推出来.

### 5.4 Figure 4.4: CPU + I/O 的两进程轨迹 (p.7)

下一个例子里, 第一个进程跑了一段时间后发起 I/O. 此刻该进程阻塞, 给另一个进程运行机会.

| 时间 | Process 0 | Process 1 | 备注 |
|---|---|---|---|
| 1 | Running | Ready | |
| 2 | Running | Ready | |
| 3 | Running | Ready | Process 0 发起 I/O |
| 4 | Blocked | Running | Process 0 阻塞, |
| 5 | Blocked | Running | 于是 Process 1 运行 |
| 6 | Blocked | Running | |
| 7 | Ready | Running | I/O 完成 |
| 8 | Ready | Running | Process 1 此刻结束 |
| 9 | Running | – | |
| 10 | Running | – | Process 0 此刻结束 |

**更细的过程**: Process 0 发起 I/O 并阻塞等待它完成; 进程在例如从磁盘读或等网络包时变阻塞. OS 认识到 Process 0 没在用 CPU, 就开始跑 Process 1. Process 1 运行期间 I/O 完成, 把 Process 0 移回 **ready**. 最后 Process 1 结束, Process 0 运行, 然后结束.

**注意**: 即使在这么简单的例子里, OS 也做了许多决策:

1. 系统必须决定在 Process 0 发起 I/O 时去跑 Process 1; 这样做通过让 CPU 保持忙碌, 提高了 **资源利用率 (resource utilization)**.
2. 系统决定在 Process 0 的 I/O 完成时**不切回** Process 0. 这个决定好不好并不清楚. 你怎么看? 这类决策由 OS 的 **调度器 (scheduler)** 做, 是几章之后的话题.

**命题 4.6 (I/O 重叠能缩短总时间, 但不必然) (自拟) — overlapping I/O with CPU**
**假设**: Process 0 需 $C_0$ 个时间单位的 CPU 加 $I$ 个时间单位的 I/O (I/O 期间不需要 CPU); Process 1 需 $C_1$ 个时间单位的纯 CPU. 单 CPU.
**结论**: 若 I/O 与 CPU 能重叠, 总完成时间 $\le C_0 + I + C_1$; 当 $C_1 \ge I$ 时可做到 $C_0 + C_1$ (I/O 完全被藏住); 反之若调度器在 I/O 期间**不**切走 (即 `SWITCH_ON_END` 风格), 总时间回到 $C_0 + I + C_1$.
**证明**: 串行执行时 CPU 在 I/O 期间空闲, 时间线为 $C_0$ (跑 P0) + $I$ (等 I/O) + $C_1$ (跑 P1), 合计 $C_0+I+C_1$. 允许重叠时, P0 阻塞期间跑 P1, 这 $I$ 个单位的 I/O 与 P1 的 CPU 时间并行; 若 $C_1 \ge I$, 则 I/O 全部落在 P1 执行期内, 总时间 $= C_0 + \max(I, C_1) + $ 剩余 $= C_0 + C_1 \le C_0+I+C_1$. 若 $C_1 < I$, 则 P1 跑完后仍需等 I/O 剩余 $I - C_1$, 总时间 $= C_0 + I$. $\blacksquare$
**与 Figure 4.4 对照**: 那里 $C_0 = 3$, $I = 4$ (第 3 末发起, 第 7 完成), $C_1 = 5$ (第 4–8 跑), 于是总时间 $= 3 + \max(4,5)$ 再加收尾 $\approx 10$; 若不许重叠则要 $3+4+5 = 12$.

### 5.5 自测: 状态机与两个旋钮 (Final 向)

- **问**: 单核. P0 在 `read()` 上等磁盘; 磁盘完成后 P0 先进入哪一态? 若调度器选择让正在跑的 P1 继续跑完当前时间片, P0 会停在哪? 这与「I/O 一完成就立刻跑发行者」差在 **机制** 还是 **策略**?
- **答**: I/O 完成 → **Ready** (不是 Running; Running 必须经调度). 若 P1 继续, P0 停在 **Ready**. 「完成 I/O 后是否立即抢占」是 **策略**; Ready/Blocked/Running 之间**合法的转换集合**与「如何切换」才是 **机制** 侧. Homework 的 `-I IO_RUN_IMMEDIATE` vs `IO_RUN_LATER` 正是在玩这个策略旋钮.

---

## 6. §4.5 数据结构 (Data Structures) (p.7–9)

OS 也是一个程序, 像任何程序一样, 它有一些关键数据结构来跟踪各种相关信息.

- 为了跟踪每个进程的状态, OS 大概会维护某种 **进程列表 (process list)**: 对所有 ready 的进程, 以及其他信息 (哪个进程当前在跑) 的登记.
- OS 还必须以某种方式跟踪 **阻塞** 的进程; 当 I/O 事件完成时, OS 应确保**唤醒正确的进程**, 让它重新 ready 以便运行.

Figure 4.5 展示了 xv6 内核 [CK+08] 里 OS 需要跟踪的每进程信息类型. 真实 OS (如 Linux, macOS, Windows) 里有类似的进程结构; 去找来看, 会发现它们复杂得多.

> **ASIDE: DATA STRUCTURE — THE PROCESS LIST (进程列表)**
> OS 里满是各种要讲的重要数据结构; **进程列表** (也叫 **任务列表, task list**) 是第一个. 它是最简单的之一, 但任何能同时跑多个程序的 OS 都会有类似结构, 用来跟踪系统里所有正在跑的程序. 有时人们把存放单个进程信息的那个结构叫 **进程控制块 (Process Control Block, PCB)**, 这不过是「含每个进程信息的 C 结构」的花哨说法 (有时也叫 **进程描述符 (process descriptor)**).

### 6.1 Figure 4.5 原文: xv6 的 `context` / `proc_state` / `proc`

```c
// Figure 4.5: The xv6 Proc Structure
// 以下三段同属 Figure 4.5; 原书分三段排版, 这里合并并加注

// the registers xv6 will save and restore
// to stop and subsequently restart a process
struct context {
    int eip;    // 指令指针: 恢复后从哪条指令继续
    int esp;    // 栈指针: 恢复后用的是哪个栈
    int ebx;    // 以下为通用寄存器: 切换时必须原样保存/恢复
    int ecx;
    int edx;
    int esi;
    int edi;
    int ebp;    // 帧指针 (frame pointer)
};

// the different states a process can be in
enum proc_state {
    UNUSED,     // 槽位空闲, 可分配给新进程
    EMBRYO,     // 正在创建 (初态)
    SLEEPING,   // 睡眠: 等某事件 (≈ Blocked)
    RUNNABLE,   // 可运行: 等处理器 (≈ Ready)
    RUNNING,    // 正在处理器上跑
    ZOMBIE      // 已退出, 等父进程回收 (终态)
};

// the information xv6 tracks about each process
// including its register context and state
struct proc {
    char *mem;                    // Start of process memory      进程内存起点
    uint sz;                      // Size of process memory       进程内存大小
    char *kstack;                 // Bottom of kernel stack       本进程内核栈底
                                  // for this process
    enum proc_state state;        // Process state                当前状态
    int pid;                      // Process ID                   进程号
    struct proc *parent;          // Parent process               父进程
    void *chan;                   // If !zero, sleeping on chan   非零则睡在 chan 上
    int killed;                   // If !zero, has been killed    非零则已被标记杀死
    struct file *ofile[NOFILE];   // Open files                   打开文件表
    struct inode *cwd;            // Current directory            当前工作目录
    struct context context;       // Switch here to run process   切到这里即可继续跑它
    struct trapframe *tf;         // Trap frame for the           当前中断的 trap frame
                                  // current interrupt
};
```

**编译说明**: 这是 **xv6 内核头文件片段**, 不能单独编译 — `uint`, `NOFILE`, `struct file`, `struct inode`, `struct trapframe` 都来自 xv6 自己的头文件 (`types.h` / `param.h` / `fs.h` / `x86.h`). 学完分页与文件系统后回来看这张图会更有感觉.

**入口 / 返回**: 这是**内核结构体定义**, 不是函数 — 没有入口参数与返回值. 它的「接口」是: **context switch 代码把 `struct context` 当作保存/恢复的容器**; `swtch(&old->context, &new->context)` 的两次参数就是两个进程的 `context` 字段地址 (见 Ch.6 Figure 6.4).

### 6.2 字段表: 每项在讲什么

| 字段 | 含义 | 为什么需要 / 对应本章哪一点 |
|---|---|---|
| `char *mem`, `uint sz` | 进程用户内存的起点与大小 | 机器状态里的「地址空间」; 分段/分页讲完后这里会变成页表指针 |
| `char *kstack` | 本进程 **内核栈 (kernel stack)** 的栈底 | trap 时硬件把用户寄存器压在这里; 每个进程各有一份, 才能安全地进出内核 |
| `enum proc_state state` | 当前状态 | 三态的细化版本; 调度器按它挑进程 |
| `int pid` | 进程号 | UNIX 里进程的「名字」, `kill`/`wait` 都靠它 |
| `struct proc *parent` | 父进程指针 | 回收 zombie, 传送退出状态 |
| `void *chan` | 非零表示睡在该 **通道 (channel)** 上 | xv6 用「睡在某个地址上」实现阻塞与唤醒; 对应 Blocked 的「等事件」 |
| `int killed` | 非零表示已被标记杀死 | 杀进程不能硬拔, 得让它到安全点自己退 |
| `struct file *ofile[NOFILE]` | 打开文件表, 以 fd 为下标 | 机器状态里的「I/O 信息」 |
| `struct inode *cwd` | 当前工作目录 | 相对路径解析的起点 (Ch.39) |
| `struct context context` | 被切走时保存的寄存器快照 | 上下切换的容器; 见下 |
| `struct trapframe *tf` | 当前中断的 trap frame | 保存「trap 那一刻」的用户寄存器, 与 `context` 分工不同 |

**`context` 与 `tf` 的分工 (易混点)**

| | `struct context` | `struct trapframe *tf` |
|---|---|---|
| 保存什么 | **内核**在 `swtch` 时的 callee-saved 寄存器 (eip, esp, ebx, …) | **用户态**进入内核那一刻的全部寄存器 (含 PC, flags) |
| 谁保存 | OS 软件 (`swtch`) | 硬件 (trap 时压栈), 内核再整理成结构 |
| 何时用 | 进程 A ↔ 进程 B 切换 | 内核 → 用户态的 return-from-trap |
| 一句话 | 「内核线程的续跑点」 | 「用户程序的续跑点」 |

### 6.3 寄存器上下文与上下文切换 (p.7–8)

从图中可以看到 OS 跟踪的几项重要信息. **寄存器上下文 (register context)** 会保存被停下进程的寄存器内容. 当一个进程被停下, 它的寄存器会被保存到这个内存位置; 通过恢复这些寄存器 (即把值放回真正的物理寄存器), OS 就能继续运行该进程.

我们会在此后章节更详细地学习这项叫 **上下文切换 (context switch)** 的技术.

### 6.4 初态与终态: 为什么需要 Zombie (p.8–9)

图中还能看到, 除了 running, ready, blocked 之外, 进程还能处于其他状态:

- 有时系统会有一个 **初始状态 (initial state)**, 进程在被创建时处于该状态 (xv6 的 `EMBRYO`);
- 进程也可能被置于一个 **最终状态 (final state)**: 它已退出, 但尚未被清理. 在 UNIX 类系统里这叫 **僵尸状态 (zombie state)**.

这个最终状态有用, 因为它允许其他进程 (通常是创建它的 **父进程 (parent)**) 检查该进程的 **返回码 (return code)**, 看这个刚结束的进程是否执行成功 (UNIX 类系统里, 程序成功完成任务通常返回 0, 否则返回非 0). 完成后, 父进程会做最后一次调用 (例如 `wait()`), 等待子进程结束, 同时告知 OS: 可以清理任何指向这个已消亡进程的相关数据结构了.

> **原文脚注**: 是的, 僵尸状态. 就像真僵尸一样, 这些僵尸相对容易杀掉; 不过通常推荐用别的技术.

**命题 4.7 (zombie 的必要性) (自拟) — why zombie cannot be freed at exit**
**假设**: OS 需要把子进程的退出状态 (返回码) 与资源用量报告给父进程; 子进程退出时父进程可能尚未调用 `wait*()`; 二者是异步的.
**结论**: 子进程退出后, 其 PCB 中至少「状态 + 退出码 + 记账信息」必须保留到父进程调用 `wait*()` 为止; 这段区间就是 zombie, 其长度等于父进程从子进程退出到调用 `wait*()` 的时间; 若父进程永不 `wait`, zombie 永不消失.
**证明**: 若退出时立刻释放 PCB, 则父进程之后无法取得返回码 (信息被销毁), 与假设矛盾 ⇒ 必须保留. 保留的那部分就构成 zombie 状态, 因此 zombie 的存续时间正是「父进程尚未 `wait` 的那段时间」. 父进程永不调用 `wait` 时, 这段时间无限长, 于是 zombie 永久占用一个 PCB 槽 (这就是泄漏). $\blacksquare$
**推论 (两种回收路径)**: 父进程先死 ⇒ 子进程被 `init`/`systemd` **收养 (reparent)**, 由它自动回收, zombie 也随之清掉. 这条推论在 Ch.5 的 `fork.py` Homework 第 4 题 (孤儿进程) 会再遇到.

---

## 7. §4.6 小结 (p.9)

我们已经引入了 OS 最基本的抽象: **进程**. 它相当简单地被看作一个运行中的程序. 带着这个观念, 接下来要进入细节: 实现进程所需的**低级机制**, 以及智能地调度它们所需的**高级策略**. 把机制与策略结合起来, 我们就能理解 OS 如何虚拟化 CPU.

> **ASIDE: KEY PROCESS TERMS (关键进程术语)**
>
> - **进程 (process)** 是 OS 对「运行中的程序」的主要抽象. 在任意时刻, 进程可由其 **状态 (state)** 描述: 地址空间中的内存内容, CPU 寄存器的内容 (含 PC 与栈指针等), 以及关于 I/O 的信息 (例如可读写的打开文件).
> - **进程 API (process API)** 由程序可以发起的、与进程相关的调用组成. 典型地包括创建, 销毁, 以及其他有用的调用.
> - 进程存在于许多不同的 **进程状态 (process states)** 之一, 包括 running, ready to run, blocked. 不同事件 (如被调度或取消调度, 或等待 I/O 完成) 使进程在这些状态之间转换.
> - **进程列表 (process list)** 含系统里所有进程的信息. 每个条目放在有时称为 **进程控制块 (PCB)** 的东西里, 它不过是一个含某个特定进程信息的结构.

---

## 8. Homework (Simulation) 说明 (p.12–13)

原 PDF 第 12–13 页是 **Homework (Simulation)**: 用 `process-run.py` 观察**进程状态如何随程序运行而改变** — 程序或者用 CPU (例如执行一条 add 指令), 或者做 I/O (例如向磁盘发请求并等它完成). 细节见该作业的 README.

**先讲清仿真器的三个旋钮**, 否则题目没法推理:

| 旋钮 | 取值 | 含义 |
|---|---|---|
| `-l L:P,...` | 例 `5:100,5:100` | 每进程的指令数 : 其中 **用 CPU 的比例** (`100` = 全 CPU, `0` = 只发 I/O) |
| `-S` | `SWITCH_ON_IO` / `SWITCH_ON_END` | 进程发 I/O 时, 系统是**切到别的进程**, 还是**等这个进程彻底跑完**再切 |
| `-I` | `IO_RUN_IMMEDIATE` / `IO_RUN_LATER` | I/O 完成后, 是**立刻**运行发行者, 还是**等当前在跑的进程**继续跑 |
| `-c` / `-p` | | 分别打印计算后的统计与逐步轨迹, 用来核对预测 |

**各题的推理要点 (不抄题号, 只给思考方向)**

1. `-l 5:100,5:100`: 两进程都 100% 用 CPU, 没有 I/O ⇒ 由命题 4.5, **利用率 100%**, 总时间 = 两进程指令数之和 (串行). 用 `-c` 验证.
2. `-l 4:100,1:0`: 一个 4 条 CPU 指令, 一个只发 1 次 I/O 然后等. 关键在于 **I/O 期间 CPU 是否空闲**: 若 I/O 进程先发请求, 另一进程正好可以填满那段等待.
3. `-l 1:0,4:100`: 只是把 2 的顺序调换. 若顺序影响总时间, 说明**顺序 (policy)** 在这里有影响: 先发 I/O 能让等待与计算重叠.
4. `-S SWITCH_ON_END`: 一个进程做 I/O 时**不**切走, 于是 CPU 在 I/O 等待期**空转** ⇒ 利用率下降. 这是「协作式 + 不重叠」的极端.
5. `-S SWITCH_ON_IO`: 同两个进程, 但允许在 I/O 等待时切走 ⇒ 与第 4 题对比, 总时间应缩短, 利用率上升.
6. `-I IO_RUN_LATER` + `-S SWITCH_ON_IO`, 进程 `-l 3:0,5:100,5:100,5:100`: I/O 完成时**不**抢占, 让当前进程继续. 要问: 资源是否被有效利用? (答: 可能不是 — I/O 已就绪的进程排在 ready 队列, 而 CPU 继续跑一个长 CPU 进程, 从「I/O 设备利用率」看没问题, 从「交互响应」看变差.)
7. `-I IO_RUN_IMMEDIATE`: I/O 一完成就运行发行者. 与第 6 题对比: 何时更好? (直觉: 刚完成 I/O 的进程很可能马上又要 I/O, 先让它跑可以尽快把设备再喂满, 提高设备利用率; 代价是打断当前进程, 增加切换.)
8. `-s 1/-s 2/-s 3 -l 3:50,3:50`: 随机负载, 综合预测轨迹, 并对比 `-S` / `-I` 四种组合. 这一题没有唯一答案, 重点是**能预测趋势并用 `-c` 验证**.

> **考试向提醒**: `-S` / `-I` 改的都是 **策略 (policy)** 旋钮; 底层**状态集合**与「能不能切换」仍是 **机制 (mechanism)**. 别把「调度器选了谁」说成「机制不同」.

---

## 9. 本章小结

1. **进程 = 运行中的程序**. 程序是死的 (磁盘上的指令 + 静态数据), 进程是活的; 一个系统表面上有几十上百个进程.
2. **Crux**: 物理 CPU 少, 怎么造出「几乎无限多 CPU」? 答案: **虚拟化 CPU** + **CPU 时间共享**; 代价是每个进程变慢.
3. **机制 vs 策略**: 机制回答 **how** (context switch), 策略回答 **which** (调度策略). 分离二者是模块化, 也是本课反复出现的分析框架.
4. **机器状态** = 地址空间 (含代码, 静态数据, 堆, 栈) + 寄存器 (含 PC, 栈指针, 帧指针) + I/O 信息 (打开文件). 命题 4.2 说明: 保存这三样就能恢复执行.
5. **API 五类**: Create, Destroy, Wait, 杂项控制 (suspend/resume), Status. 具体到 UNIX 就是 `fork`, `exit`, `wait`, `kill`/`SIGSTOP`, `getpid` 等 — 见 Ch.5.
6. **创建六步**: 建 PCB → 装载 code/static data (eager 或 lazy) → 建栈填 `argc`/`argv` → 建堆 → 默认 fd 0/1/2 → 跳到 `main()`.
7. **三态 + 四条边**: Ready ⇄ Running (scheduled / descheduled), Running → Blocked (I/O initiate), Blocked → Ready (I/O done). **没有 Blocked → Running** (命题 4.4).
8. **两条轨迹**: Figure 4.3 (纯 CPU, 利用率 100%) 与 Figure 4.4 (CPU + I/O, I/O 期间切换提高利用率; I/O 完成后回 Ready 但不一定立刻跑).
9. **数据结构**: 进程列表 / 任务列表; 每项是 PCB / 进程描述符; xv6 用 `struct proc` (`mem`, `sz`, `kstack`, `state`, `pid`, `parent`, `chan`, `killed`, `ofile[]`, `cwd`, `context`, `tf`) + `struct context` (eip, esp, ebx, ecx, edx, esi, edi, ebp) + `enum proc_state` (UNUSED, EMBRYO, SLEEPING, RUNNABLE, RUNNING, ZOMBIE).
10. **Zombie 有用**: 已退出但保留返回码等信息给父进程; 父进程 `wait()` 后才回收 (命题 4.7).

---

## 10. 关键术语中英对照

| 中文 | English | 含义 |
|---|---|---|
| 进程 | process | 正在运行的程序 (p.1) |
| 程序 | program | 磁盘上的指令 + 静态数据, 死的 (p.1) |
| 机器状态 | machine state | 进程运行时能读/改的东西的总和 (p.2) |
| 地址空间 | address space | 进程能寻址的内存范围 (p.2) |
| 寄存器 | register | CPU 内的存储, 指令直接读写 (p.2) |
| 程序计数器 | program counter (PC) | 下一条要执行的指令地址 (p.2) |
| 指令指针 | instruction pointer (IP) | 同 PC (p.2) |
| 栈指针 | stack pointer | 指向栈顶, 管理参数/局部变量/返回地址 (p.2) |
| 帧指针 | frame pointer | 指向当前栈帧 (p.2) |
| 机制 | mechanism | 实现功能的低级方法/协议, 答 how (p.1) |
| 策略 | policy | 做决策的算法, 答 which (p.2) |
| 上下文切换 | context switch | 保存 A 的寄存器并恢复 B 的, 从而换人跑 (p.1) |
| 调度策略 | scheduling policy | 决定下一个跑谁 (p.2) |
| 时间共享 | time sharing | 轮流用一小会儿 (p.1) |
| 空间共享 | space sharing | 在空间上切开分给使用者 (p.2) |
| 吞吐 | throughput | 单位时间完成的工作量 (p.2) |
| 负载知识 | workload knowledge | 知道跑的是哪类程序 (p.2) |
| 性能指标 | performance metrics | 优化交互延迟还是吞吐等 (p.2) |
| 模块化 | modularity | 改一处不影响另一处 (p.3) |
| 创建 / 销毁 / 等待 | Create / Destroy / Wait | 进程 API 的三类基本能力 (p.3) |
| 挂起 / 恢复 | suspend / resume | 让进程暂停 / 继续 (p.3) |
| 失控进程 | runaway process | 不自己退出, 需要被杀的进程 (p.3) |
| 加载 | loading | 把盘上程序读进地址空间 (p.4) |
| 可执行格式 | executable format | 盘上程序的格式 (p.4) |
| 急切 / 惰性 | eager / lazy | 一次装完 / 用到才装 (p.4) |
| 分页 / 交换 | paging / swapping | 支撑惰性加载的机制 (p.5) |
| 运行时栈 | run-time stack | 放局部变量, 参数, 返回地址 (p.5) |
| 堆 | heap | `malloc`/`free` 管理的动态内存 (p.5) |
| 动态分配 | dynamically-allocated | 运行时请求的内存 (p.5) |
| 文件描述符 | file descriptor (fd) | 打开文件的整数句柄 (p.5) |
| 标准输入/输出/错误 | standard input / output / error | 默认的 fd 0/1/2 (p.5) |
| 运行 / 就绪 / 阻塞 | Running / Ready / Blocked | 简化三态 (p.5–6) |
| 调度 / 取消调度 | scheduled / descheduled | Ready→Running / Running→Ready (p.6) |
| 阻塞 | blocked | 在等事件, 不能跑 (p.6) |
| 资源利用率 | resource utilization | 资源忙碌的比例 (p.7) |
| 调度器 | scheduler | OS 里做「跑谁」决策的部分 (p.7) |
| 进程列表 / 任务列表 | process list / task list | 跟踪所有进程的结构 (p.7) |
| 进程控制块 | process control block (PCB) | 存单个进程信息的结构 (p.7) |
| 进程描述符 | process descriptor | 同 PCB (p.7) |
| 寄存器上下文 | register context | 被停下进程的寄存器快照 (p.7) |
| 内核栈 | kernel stack | 每进程一份, trap 时压用户寄存器 (p.8) |
| 初始状态 | initial state | 进程创建中 (xv6 `EMBRYO`) (p.8) |
| 最终状态 | final state | 已退出未清理 (p.8) |
| 僵尸状态 | zombie state | UNIX 的最终状态名 (p.8) |
| 返回码 | return code | 成功 0, 否则非 0 (p.9) |
| 父进程 | parent | 创建该进程的进程 (p.8) |
| 仿真 | simulation | 用程序近似系统行为 (p.12) |

---

## 11. 自测

1. **定义**: 「进程是运行中的程序」这句话里, 「运行中」具体加了什么? (答: 有地址空间, 有一份寄存器值 (含 PC), 有 I/O 状态; 程序本身只有盘上的字节.)
2. **机制/策略**: context switch 与「下一个跑谁」分别属于哪一侧? (答: 机制 / 策略.)
3. **时间/空间**: CPU, 磁盘块, 内存帧, 网络链路各属于哪种共享? (答: 时间, 空间, 空间, 时间.)
4. **机器状态**: 若只保存内存不保存寄存器, 能否正确恢复? (答: 不能; PC 丢了就不知从哪继续, 栈指针丢了栈就废了.)
5. **创建次序**: 为什么建栈必须在跳到 `main` 之前? (答: `main` 的第一条指令就可能用栈, 见命题 4.3.)
6. **eager vs lazy**: 惰性加载需要哪两个机制支撑? (答: 分页与交换, 见 Ch.18/Ch.21.)
7. **状态机**: 列出四条合法边, 并说明为什么没有 `Blocked → Running`. (答: 见命题 4.4.)
8. **利用率**: 两进程都 100% 用 CPU, 单核, 利用率是多少? 为什么不用跑仿真器? (答: 100%; 命题 4.5.)
9. **I/O 重叠**: 若 I/O 时间比另一个进程的 CPU 时间还长, 总时间由谁决定? (答: I/O 时间, 见命题 4.6 的第二种情形.)
10. **xv6**: `struct context` 与 `struct trapframe` 各存什么, 谁保存? (答: 内核 callee-saved 寄存器 (软件 `swtch` 保存) / 用户态 trap 那一刻的全部寄存器 (硬件压栈).)
11. **zombie**: 父进程一直不 `wait`, 会发生什么? 若父进程先死呢? (答: zombie 永久占 PCB; 子进程被 init 收养并回收.)
12. **PCB**: 进程列表与 PCB 是什么关系? (答: 列表是登记册, 每项是一个 PCB 或指向 PCB 的指针.)

---

## 12. 与课堂 `Lec04 process abstraction` 对照

| OSTEP Ch.4 | 课堂 slides |
|---|---|
| 进程 = 运行中的程序; 机器状态三件套 | Process vs Program; 进程四类信息 (memory / resources / execution state / code·data) |
| 时间/空间共享; 机制 vs 策略 | 后文调度章反复用; 本章先立术语 |
| API 五类 (Create…Status) | `fork`/`exec`/`CreateProcess`, `wait*`, signal 细节 |
| 急切 vs 惰性加载; 六步创建 | 创建时 OS 步骤 (分配 PCB, 放进 ready 队列) |
| 三态 + Figure 4.3/4.4 轨迹 | new/ready/running/blocked/terminated 五态全图; suspend 与 block 的区别 |
| xv6 `proc` / `context`; process list = PCB 集合 | PCB 字段表; process table; ready/blocked list; `ps` / `pstree` |
| Zombie 用途一句话 | Zombie + `wait` 专节; `SIGCHLD` |
| (本章无 signal) | **信号 (signal)** 专节 — 以 slides 为准 |
| Homework `process-run.py` | 可用作状态机与「I/O 重叠」的实验补充 |

**阅读顺序建议**: 先读本章建立「进程抽象 + 三态轨迹 + PCB 直觉」, 再对照 slides 补 suspend 与 signal, 然后读 Ch.5 拿到 `fork`/`exec`/`wait` 的真实 API, 最后读 Ch.6 看这些机制在硬件层面如何实现 (trap, timer interrupt, context switch).
