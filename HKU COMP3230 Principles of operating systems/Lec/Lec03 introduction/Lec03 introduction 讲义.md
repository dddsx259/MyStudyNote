# Introduction to Operating Systems — OS 是什么, 核心服务与架构

- **来源**: `Lec/Lec03 introduction/Lec03 introduction.pdf` (**33 页**, 逐页覆盖)
- **课程**: COMP3230B Principles of Operating Systems
- **ILO**: **ILO1 – Fundamentals**: 讨论不同 OS 结构 (如 **微内核 (microkernel)**, **分层 (layered)**, **虚拟化 (virtualization)** 等) 的特征, 并识别 OS 的**核心功能 (core functions)** (p.2)
- **必读 (p.4)**: OSTEP **Ch.2 Introduction to Operating Systems** (http://pages.cs.wisc.edu/~remzi/OSTEP/intro.pdf); **Deitel** *Operating Systems* 3e **§1.10–1.13** (Moodle 链接)
- **本讲位置**: 第 3 讲, 在 Lec01 课程导论与 Lec02 C 之后, 是全部技术讲次的总纲
- **承接与引出**: 承接 Lec02 的 C 与系统调用语法; 本讲回答「OS 到底提供什么服务, 为什么需要它」; 引出 Lec04 的**进程 (process)**, 以及后面按 ILO2a–2d 展开的四大职能

> 本讲是**概念与架构**讲: 定义多, 可算的少. 但「OS 为什么必须这样做」几乎每条都能给出**反例证明** (去掉某个机制会怎样). 本文对凡含可验证断言的**命题与结论**都附证明或证明思路; 纯术语定义则以例子说明其边界. 术语在本文内首次出现时标英文. 页码指源 PDF 页脚页码.

---

## 0. 一页速览

| 主题 | 要点 | 页码 |
|---|---|---|
| OS 是什么 | 控制应用执行的**程序**; 两大功能: 资源管理器 + 应用与硬件之间的接口 | p.5 |
| 核心服务 | 跑应用 / 共享内存 / 应用互交互 / 访问持久存储 | p.6 |
| Crux | 不问 why, 问 **how**: 机制, 策略, 硬件支持, 效率 | p.7 |
| 进程管理 | 进程是执行中的程序; 5 个 OS 责任 (管理, 特权, 多 CPU 幻觉, 夺回 CPU, 调度) | p.8–9 |
| 内存管理 | 冯·诺依曼模型; 私有地址空间, 保护, 超额分配, 空闲空间 | p.10–11 |
| 并发 | OS 本身是并发程序; 共享数据需同步原语 | p.12–13 |
| 文件管理 | 文件系统把物理存储抽象为文件; 统一逻辑视图 | p.14–15 |
| OS 目标 | 易用, 保护, 高效, 可移植, 可靠, 防未授权访问 | p.16 |
| 结构层次 | shell / 实用函数 / **内核 (kernel)** / 硬件 | p.18 |
| 双模式 | 内核态 (privilege/supervisor) 与用户态 | p.20 |
| 系统调用 | 用户态请求内核服务的受控入口; **模式切换** 靠 trap | p.21 |
| 四种架构 | 单体 (monolithic) / 分层 (layered) / 微内核 (microkernel) / 模块化 (modular) | p.19, 22–30 |
| 现代趋势 | 仍以单体为底, 用分层思想 + 可动态加载内核模块 | p.30, p.33 |

---

## 1. 本讲的学习成果与目录 (p.2–3)

### 1.1 ILO1 (p.2)

slides 原文:

> [ILO1 – Fundamentals] discuss the characteristics of different structures of the Operating Systems (such as microkernel, layered, virtualization, etc.) and identify the core functions of the Operating Systems.

拆成两件事:

1. **识别核心功能** — OS 到底提供哪些服务 (p.6, p.8–15).
2. **讨论结构特征** — 这些功能如何被组织进不同的**架构 (architecture)** (p.17–30).

### 1.2 目录三块 (p.3)

1. **Purpose and Functions of Operating Systems** (OS 的目的与功能)
2. **Core Services** (核心服务)
3. **OS Architectures (Implementation design)** (OS 架构, 即实现设计)

**结论 (自拟)**: 三块是「为什么需要 $\to$ 提供什么 $\to$ 怎么组织」的递进, 不是三个并列话题.

**证明思路**: 第一块回答「OS 存在的理由」(p.5–7), 第二块列出「具体服务清单」(p.6, p.8–15), 第三块讨论「同一个服务清单可以用哪些结构实现」(p.17–30). 后一块必须以前一块为前提: 不知道要提供什么服务, 就无法评价架构好坏. 因此顺序是依赖顺序. $\blacksquare$

#### 命题 1.1 (自拟) — ILO1 的两半分别由哪些页覆盖

- **假设**: 本讲 33 页按 p.3 的三块组织.
- **结论**: 「核心功能」由 p.5–15 覆盖, 「结构特征」由 p.17–30 覆盖; p.2–4 与 p.31–33 是头尾 (目标, 阅读, 实例, 总结).
- **证明**: 按页标题归类: p.5–16 的主题词是 function, service, management, goal; p.17 起标题变为 OS Architectures, 之后是 Monolithic, Layered, Microkernel, Modular. 两段的主题词没有交叉, 且 p.16 的 Goals 是功能部分的收尾. 故覆盖关系如结论. $\blacksquare$

---

## 2. 必读与参考 (p.4)

| 阅读 | 范围 | 链接 |
|---|---|---|
| OSTEP **Ch.2** *Introduction to Operating Systems* | 全章 | http://pages.cs.wisc.edu/~remzi/OSTEP/intro.pdf |
| Deitel et al., *Operating Systems* 3e | **§1.10–1.13** (第 1 章) | Moodle `mod/resource/view.php?id=4273355` |

**定义 2.1 (必读 (required reading))**: 课程明确要求课前阅读的材料; 考试范围以 slides + 必读为准, 其他参考书用于补充表述.

**OSTEP Ch.2 的视角 (补充说明)**: OSTEP 把 OS 描述成「**虚拟机 (virtual machine)** + **标准库 (standard library)** + **资源管理器 (resource manager)**」三者的统一体. 这与 p.5 的两大功能一致, 只是多强调了「虚拟化」这一实现手段.

### 命题 2.1 (自拟) — 为什么先读 Ch.2 再听本讲

- **假设**: Ch.2 用「虚拟化 CPU 与内存」的叙事给出 OS 的直觉; 本讲用「服务清单 + 架构」的叙事给出结构.
- **结论**: 先读 Ch.2 能为本讲的每个服务提供**具体例子**, 使「机制/策略」不停留在口号.
- **证明思路**: 本讲 p.9 的「如何提供多 CPU 的幻觉」与 p.11 的「私有内存空间」, 在 Ch.2 里分别对应进程抽象与地址空间抽象的具体讨论. 没有这些例子, 「resource manager」只是一个标签; 有了例子, 才能判断某个架构 (如微内核) 在哪种服务上会付出什么代价. 因此阅读顺序影响理解深度, 不影响知识点集合. $\blacksquare$

---

## 3. OS 是什么 (p.5)

### 3.1 定义

slides 原文:

> A **PROGRAM** that
> - **controls the execution of application programs**
>   - which program runs first? for how long? which program to be suspended or swapped out? ...
> - Two main functions
>   - primarily as a **resource manager**
>     - Managing resources - CPUs, memory, disks, files, ...
>     - Decides between conflicting requests for efficient and fair use of resources
>   - An **interface between applications and hardware**
>     - Separates applications from the hardware they access
>     - OS provides the **APIs (Application Program Interfaces)** for programs to ask for OS services/resources
>     - This greatly simplifies application development

**定义 3.1 (操作系统 (operating system, OS))**: 一个**程序**, 它控制应用程序的执行, 并承担两项主功能 — 作为**资源管理器 (resource manager)** 管理 CPU, 内存, 磁盘, 文件等资源, 在冲突请求之间做出「高效且公平」的裁决; 以及作为**应用与硬件之间的接口 (interface)**, 把应用与它访问的硬件隔开, 并通过 **API** 提供服务.

**定义 3.2 (应用程序接口 (Application Program Interface, API))**: OS 提供给应用程序调用的一组函数/系统调用约定; 应用通过这些约定请求服务, 而不直接操作硬件.

**定义 3.3 (挂起 (suspend) 与换出 (swap out))**: 挂起指让进程暂时不参与调度; 换出指把它的内存内容写到磁盘以腾出物理内存. 二者都出现在 p.5 的「which program to be suspended or swapped out」一问里.

**为什么这个定义值得逐字读 (证明思路)**: 定义里有三个可考的成分 — (i) OS 是**程序** (不是硬件, 不是库); (ii) 它的动作是**控制执行**, 而控制的三个具体问题 (谁先, 多久, 谁被挂起/换出) 正好对应后面 Lec05 (机制) 与 Lec06 (调度策略); (iii) 两项功能分别对应「资源管理」与「抽象接口」, 这两条是后面所有架构讨论的评价维度. 少答任一条, 定义就不完整. $\blacksquare$

### 3.2 命题 3.1 (自拟) — 「资源管理器」必然要做策略选择

- **假设**: 资源总量有限 (一个或少数 CPU, 有限内存); 多个应用同时提出请求; 请求之和超过可用量.
- **结论**: OS 必须**排序与分配**, 即必须实现某种策略; 不存在「不选择」的实现.
- **证明**: 设可用量为 $R$, 请求为 $r_1,\dots,r_n$, 且 $\sum r_i>R$. 若不做选择, 则要么全部拒绝 (应用无法运行, 违背 p.6 的第一条服务), 要么全部接受 (超出 $R$, 不可能). 因此必须有一个规则决定「谁先得到, 得到多少, 谁等待」; 这个规则就是策略. 即使规则是「先到先得」, 它也是一种策略. $\blacksquare$
- **推论**: 「高效 (efficient)」与「公平 (fair)」在资源不足时**必然冲突**: 把 CPU 全给一个进程效率最高但最不公平; 均分最公平但上下文切换开销大. 这就是 p.5 用 and 连接两个目标, 而又说 decides 的原因 — 它是一场持续的取舍.

#### 命题 3.2 (自拟) — 「接口」功能要求 OS 拦截特权操作

- **假设**: 应用需要 I/O, 内存映射, 创建进程等操作; 这些操作若由应用直接执行, 可以破坏其他应用或 OS.
- **结论**: OS 必须让这些操作**只能经由它**完成, 即需要硬件提供「特权级 + 陷入 (trap)」机制; 仅靠约定不够.
- **证明 (反例)**: 若应用可直接执行 I/O 指令, 它就能读写任意磁盘块, 包括别的用户的文件与 OS 自身; 若可直接改页表, 它就能访问任意物理内存. 任何「请勿这样做」的约定都可以被恶意程序忽略, 因此必须有**硬件强制**: CPU 在用户态拒绝特权指令, 应用只能通过 trap 请求内核代做. 这正是 Lec03 p.20–21 与 Lec05 的主题. $\blacksquare$

### 3.3 p.5 三个问题的后续归属

| p.5 的问题 | 后续讲次 | 关键概念 |
|---|---|---|
| which program runs first? | Lec06 | 调度策略 (FCFS, SJF, RR, MLFQ) |
| for how long? | Lec05, Lec06 | 时间片, 定时器中断 |
| which program to be suspended or swapped out? | Lec05, Lec13 | 进程状态, 换页 (page out) |

---

## 4. 核心服务 (p.6)

slides 列出四条:

1. 让应用能在计算机系统上**运行**.
2. 让运行中的应用**使用并共享内存**.
3. 让运行中的应用**彼此交互**.
4. 让应用**访问并共享存放在持久存储 (persistent storage) 上的数据**.

**定义 4.1 (持久存储 (persistent storage))**: 断电后内容仍保留的存储 (磁盘, SSD, 文件); 与内存 (断电即失) 相对.

### 命题 4.1 (自拟) — 四条服务分别对应一个技术块, 且互不替代

- **假设**: 四条服务如 p.6 所列; 课程技术讲次按 Lec04–Lec14 划分.
- **结论**: 服务 1 $\to$ 进程与 CPU (Lec04–06); 服务 2 $\to$ 地址空间与内存 (Lec10–13); 服务 3 $\to$ 并发与同步 (Lec07–09); 服务 4 $\to$ 文件系统 (Lec14). 任一服务都不能由其他三条推出.
- **证明**: 逐条构造「缺一不可」的例子:
  - 只有 1 没有 2: 应用能跑, 但两个应用会写同一块物理内存, 互相破坏 — 需要地址空间与保护.
  - 只有 2 没有 3: 两进程各有私有内存, 但无法交换数据 — 需要 IPC (管道, 共享内存, 信号).
  - 只有 3 没有 4: 进程能通信, 但重启后数据全丢 — 需要文件系统.
  - 只有 4 没有 1: 有文件却没有进程去读写 — 服务无从谈起.
  故四条各自解决一个独立问题, 不能互相替代. $\blacksquare$
- **注**: 「共享」一词在服务 2 与服务 4 中都出现, 但含义不同: 内存共享是**同时**可见 (并发访问), 文件共享是**持久**可见 (跨进程, 跨重启). 这是易混点.

| p.6 服务 | 关键问题 | 对应 ILO | 讲次 |
|---|---|---|---|
| 运行应用 | 谁跑, 跑多久, 怎么切换 | ILO2a | Lec04–Lec06 |
| 使用/共享内存 | 私有地址空间, 保护, 容量 | ILO2b | Lec10–Lec13 |
| 应用交互 | 共享数据的正确性 | ILO2c | Lec07–Lec09 |
| 持久数据 | 命名, 布局, I/O 代价 | ILO2d | Lec14 |

---

## 5. 问题的核心: The Crux (p.7)

### 5.1 slides 原文

> **The crux of our problem**
> - How does the operating system support these services?
> - "Note that **why** the OS does this is not the main question, as the answer should be obvious: it makes the system easier to use."
> - "Thus, we focus on the **how**: what **mechanisms and policies** are implemented by the OS to support its services? How does the OS do so **efficiently**? What **hardware support** is needed?"

**结论**: 本课程的主线不是「OS 有什么用」, 而是「OS 用什么**机制**, 按什么**策略**, 借助什么**硬件支持**, **高效地**提供这些服务」.

**证明思路 (为什么问 how 才有内容)**: 「why」的答案对所有 OS 都一样 (让系统更好用, 更安全), 无法区分不同设计; 「how」的答案因机制, 策略, 硬件而异, 才有比较, 评估与考试价值. 一门课若只讲 why, 就只能重复一句话; 讲 how 才有 Lec04–Lec14 的十四讲. $\blacksquare$

### 5.2 三个关键词

**定义 5.1 (机制 (mechanism))**: 实现某类服务的**具体手段与原语**, 回答「怎么做/能做什么」. 例: 用**定时器中断 (timer interrupt)** 周期性夺回 CPU; 用**页表 (page table)** 做地址翻译.

**定义 5.2 (策略 (policy))**: 在机制提供的选择点上**如何选**, 回答「选哪个」. 例: 时间片给多长; 缺页时换出哪一页 (Lec13).

**定义 5.3 (硬件支持 (hardware support))**: 机制所依赖的 CPU/MMU/设备能力. 例: 双模式 (kernel/user), trap 指令, MMU, TLB, 定时器, 原子指令.

#### 命题 5.1 (自拟) — 任何 OS 服务都能拆成「机制 + 策略 + 硬件支持」

- **假设**: 某服务 $S$ 需要 OS 介入 (不是纯用户态计算).
- **结论**: 描述 $S$ 的完整方案必须回答三问: 用什么原语 (机制), 在何处做选择 (策略), 依赖哪些硬件能力 (硬件支持). 缺一项, 方案不可实现或不可评价.
- **证明**: 没有机制, 服务无法执行; 没有策略, 同一机制无法在冲突请求间做决定 (命题 3.1); 没有硬件支持, 机制无法被强制执行 (命题 3.2 的反例: 约定可被绕过). 因此三者是实现的必要条件. 反过来, 给定三者就足以描述一个可运行的服务方案 (机制给出步骤, 策略给出分支, 硬件给出保证). $\blacksquare$
- **例 (本讲的用法)**: 「让多个进程共享 CPU」= 机制: 上下文切换 (context switch) + 定时器中断; 策略: 调度算法; 硬件: 定时器, 特权级, 保存/恢复寄存器的指令.

### 课堂练习 5.1 (自拟) — 拆解「防止应用写别人的内存」

- **题面**: 用机制/策略/硬件支持三要素描述「进程 A 不能写进程 B 的内存」.
- **解**:
  - **机制**: 每个进程独立**页表**; 页表项带保护位 (读/写/用户/内核); 访存时由 MMU 检查.
  - **策略**: 哪些页可写, 哪些只读, 哪些共享 (如 `fork` 后的写时复制 (copy-on-write)); 由 OS 在建立/修改映射时决定.
  - **硬件支持**: MMU 做翻译与权限检查; 违规时触发异常 (exception), 内核再决定投递 `SIGSEGV` 或终止进程.
- **要点**: 三要素缺一: 没有 MMU 就只能靠软件检查 (慢且可绕过); 没有策略就不知道哪页该可写; 没有机制就没有执行路径.

### 命题 5.2 (自拟) — 「高效」是第三条独立要求, 不能由前两条推出

- **假设**: 一个方案有正确的机制与合理的策略.
- **结论**: 它仍然可能因为开销过大而不可用; 效率必须单独评估.
- **证明 (构造)**: 设想用「每次访存都让内核软件查表」实现地址翻译: 机制正确 (能翻译), 策略可以任意 (如按进程优先), 但每次访存都要陷入内核, 开销比直接访存高几个数量级. 因此正确 + 合理策略 $\not\Rightarrow$ 可用. 这正是为什么需要 MMU/TLB 这类硬件加速 (Lec12). $\blacksquare$

---

## 6. 进程与处理器管理 (p.8–9)

### 6.1 进程是什么 (p.8)

slides 原文:

> - A **process** is basically a **program in execution**.
> - Process needs **resources** to accomplish its task: CPU, memory, I/O, files, initial data.
> - Process **termination** requires **reclamation** of any reusable resources.
> - Typically system has many processes, some are user processes, some are OS/kernel/system processes, running **concurrently** on one or more CPUs (cores).

**定义 6.1 (进程 (process))**: 正在执行的程序; 它需要 CPU, 内存, I/O, 文件, 初始数据等资源才能完成任务, 终止时其可复用资源要被回收.

**定义 6.2 (用户进程 (user process) 与内核进程 (kernel process))**: 用户进程运行用户程序; 内核进程 (也称系统进程) 属于 OS 自身, 承担如页回收, 日志写回等工作.

**定义 6.3 (并发 (concurrent))**: 多个执行流在**同一时间段**内都处于进行中. 在单核上它们**交替**执行, 在多核上可以**真正同时**执行; 两者都叫并发.

**为什么进程需要资源 (证明思路)**: 「执行」不是抽象动作, 而是要取指令 (需要内存), 读写数据 (需要内存与寄存器), 与外界交互 (需要 I/O 与文件). 没有这些资源, 程序无法推进; 因此 OS 必须以进程为单位**分配**资源, 并在进程结束时**回收**, 否则资源会泄漏. 这就是 p.8 后两句的因果链. $\blacksquare$

### 6.2 OS 的五个责任 (p.9)

slides 列出五问. 每问都必须能答「用什么机制/策略」:

| p.9 的问题 | 简要回答 | 详细讲次 |
|---|---|---|
| 如何管理与控制应用进程? | 用进程控制块 (process control block, PCB) 记录状态; 用队列组织; 用状态机迁移 | Lec04 |
| 如何执行受限操作? | 用户态只能发**系统调用**, 由内核在特权态代做 | Lec03 §12–13, Lec05 |
| 如何提供「很多 CPU」的幻觉? | **时间共享 (time sharing)**: 每个进程轮流得到一个时间片 | Lec05, Lec06 |
| 即使进程不合作, 如何夺回 CPU? | 硬件**定时器中断**强制打断; 不能靠进程主动让出 | Lec05 |
| 如何设计有效且高效的调度器? | 用可观测信息 (优先级, 历史用量) 近似「理想调度」 | Lec06 |

#### 命题 6.1 (自拟) — 单核上「并发」的可行性

- **假设**: 只有 1 个 CPU; 有 $n$ 个进程; 时间片为 $q$; 上下文切换开销为 $c$.
- **结论**: 只要 $q>0$, 所有进程都能在有限时间内推进; 一个「完整轮次」的墙钟时间约为 $n(q+c)$, 每个进程获得的 CPU 时间约为 $q$.
- **证明**: 调度器按固定顺序把 CPU 分给各进程, 每个进程运行 $q$ 后被定时器中断抢占, 保存上下文, 换下一个. 一轮包含 $n$ 个时间片与 $n$ 次切换, 故墙钟 $n(q+c)$. 每个进程每轮得 $q$ 的 CPU 时间. 因为 $q>0$, 每轮都有正进展, 故无饥饿. $\blacksquare$
- **代入**: $n=1000$, $q=10$ ms, $c=0.1$ ms $\Rightarrow$ 一轮 $1000\times10.1\ \mathrm{ms}=10.1$ s. 即一个进程从被调度到再次被调度, 最多等约 10 秒 — 这就是「响应时间」与「吞吐量」的取舍来源 (Lec06).

#### 命题 6.2 (自拟) — 不合作的进程也必须能被夺回 CPU

- **假设**: 某进程进入死循环且从不发起系统调用; OS 没有定时器中断.
- **结论**: OS 永远无法拿回 CPU, 其他进程饿死; 因此定时器中断是**必需**机制, 不是优化.
- **证明**: 若进程不主动 trap, 且硬件不产生异步中断, 则 CPU 控制权只在 trap 时转移. 死循环里没有 trap, 控制权永不转移. 这是一个可构造的场景 (如 `while (1) {}`), 故仅靠「合作式让出」不够. 定时器中断由硬件周期性触发, 强制进入内核, 使调度器有机会切换. $\blacksquare$
- **注**: 这正是 Lec03 的 code example `process_terminate_1.c` 里子进程 `while (1) {}` 的情形: 它能被 `Ctrl-C` 或 `kill` 终止, 靠的就是内核的中断/信号机制.

#### 命题 6.3 (自拟) — 受限操作必须由内核代做

- **假设**: 用户进程要读磁盘; CPU 有内核态/用户态两种模式.
- **结论**: 用户进程不能直接发磁盘 I/O 指令, 必须经系统调用让内核在特权态执行.
- **证明**: 磁盘 I/O 指令是**特权指令 (privileged instruction)**, 在用户态执行会触发异常. 若允许用户态执行, 进程就能读任意块, 绕过文件权限 (违背 §10 的 protection 目标). 因此硬件在用户态拒绝该指令, 进程只能 trap 到内核; 内核检查参数与权限后代为执行, 再把结果返回. $\blacksquare$
- **推论**: 「应用做 I/O」这句话在实现上是「应用请求内核做 I/O」; 系统调用是唯一合法通道.

---

## 7. 内存管理 (p.10–11)

### 7.1 冯·诺依曼模型 (p.10)

slides 原文:

> - **Von Neumann model** of computing
>   - Instructions & data of a running process must be in **physical memory** in order to execute.
> - Main objective
>   - With limited memory and many processes running concurrently, OS determines **what should be in memory**
>   - To optimize **CPU utilization** and computer **response to users**.

**定义 7.1 (冯·诺依曼模型 (von Neumann model))**: 计算机由 CPU, 内存, I/O 组成; 程序 (指令) 与数据存放在同一内存中, CPU 从内存取指令执行. 因此**要执行的东西必须先在内存里**.

**定义 7.2 (物理内存 (physical memory))**: 机器上实际安装的 RAM, 容量有限; 每个字节有唯一的**物理地址 (physical address)**.

**定义 7.3 (CPU 利用率 (utilization))**: CPU 忙于执行用户/内核代码的时间比例; 若 CPU 常等 I/O, 利用率就低.

#### 命题 7.1 (自拟) — 「必须在内存中」推出「内存是调度之外的第二资源约束」

- **假设**: 冯·诺依曼模型; 物理内存容量 $M$; 每个进程的执行需要其当前指令与数据在内存中.
- **结论**: 同时可运行的进程数受 $M$ 限制; 当需求超过 $M$ 时, OS 必须做**换入换出 (swap in/out)** 或**按需调页 (demand paging)**, 否则无法再多跑一个进程.
- **证明**: 若所有进程的当前工作集 (working set) 之和超过 $M$, 则至少有一个字节不能同时驻留; 缺它的进程无法执行其下一条指令. 因此要么等待 (降低并发), 要么把别的进程的部分内容移到磁盘 (换出), 腾出空间. 两种做法都是 OS 的选择, 且都有开销. $\blacksquare$
- **代入**: 4 个进程各声明 2 GiB 地址空间, 物理内存 8 GiB. 若各自实际只访问 1 GiB (工作集), 总和 4 GiB $<$ 8 GiB, 可以同时驻留; 若都真的要访问 2 GiB, 总和 8 GiB 已满, 再多一个进程就必须换出.

### 7.2 OS 的四个责任 (p.11)

slides 原文的四问, 以及对应的机制:

| p.11 的问题 | 回答 (机制) | 讲次 |
|---|---|---|
| 运行中的进程如何共享单一物理内存池? | 给每个进程一个**私有地址空间 (private address space)** 的抽象; 虚拟地址经 MMU 翻译到物理地址 | Lec10, Lec11 |
| 如何控制一个应用能访问哪些内存位置? | 页表/段表的**保护位**; 越权访问触发异常 | Lec11, Lec12 |
| 总内存需求超过物理上限时怎么办? | 借助**更大更慢的磁盘**: 换出/按需调页 | Lec13 |
| 如何管理空闲空间? 用完了怎么办? | 空闲链表/位图; 从运行进程**回收** (换出) 部分内存 | Lec11 (空闲管理), Lec13 (回收) |

**定义 7.4 (私有地址空间 (private address space))**: 每个进程看到的独立虚拟地址范围; 进程以为自己独占内存, 实际由 OS + MMU 映射到共享的物理内存.

#### 命题 7.2 (自拟) — 私有地址空间与保护都需要硬件地址翻译

- **假设**: 进程使用虚拟地址; 物理内存被多进程共享.
- **结论**: 若没有 MMU 在每次访存时做「虚拟地址 $\to$ 物理地址 + 权限检查」, 就无法同时做到「地址连续好用」与「进程间隔离」.
- **证明**: 若进程直接用物理地址, 则 (i) 地址空间不连续, 程序难以编写 (需要知道哪块空闲); (ii) 隔离只能靠软件检查, 而软件检查可被跳过 (命题 3.2 的反例). 引入 MMU 后, 进程只见虚拟地址, 映射由 OS 决定, 每次访存的权限由硬件强制检查. 因此 MMU 是同时满足「抽象」与「保护」的必要条件. $\blacksquare$
- **代价**: 每次访存多一次翻译 (页表查询); 为降低开销引入 **TLB (translation lookaside buffer)** 与多级页表 (Lec12).

#### 命题 7.3 (自拟) — 超额分配 (overcommit) 可行的条件是「工作集之和 $\le$ 物理内存」

- **假设**: $n$ 个进程, 第 $i$ 个的地址空间为 $A_i$, 当前工作集为 $W_i\le A_i$; 物理内存 $M$.
- **结论**: 若 $\sum W_i\le M$, 所有进程可同时驻留而无换页; 若 $\sum W_i>M$, 必然发生换页, 性能下降.
- **证明**: 工作集是「当前真正需要驻留」的页集合; 总和不超过 $M$ 时, 每页都能找到页框, 无需换出. 超过 $M$ 时, 由鸽笼原理, 至少有一页不能在内存中, 访问它就会缺页, 触发换入并可能换出别的页. $\blacksquare$
- **注**: 这就是为什么「每个进程都 `malloc` 了 10 GiB」不一定崩: 只要不同时**访问**, 物理内存不会被占满; 但一旦同时访问, 就会频繁换页 (抖动 (thrashing), Lec13).

---

## 8. 并发 (p.12–13)

### 8.1 OS 本身是并发程序 (p.12)

slides 原文:

> - OS is a **concurrent program**
> - Many internal kernel data structures may be updated **concurrently** by multiple execution logics
> - Nowadays, **multi-core** systems and **multi-thread** programs are prevalent
> - Threads can update shared data **simultaneously**
> - When there are many concurrent tasks running within the same memory space, how can we build a **correctly working** program?
> - Programs or OS have to carefully access shared data, with the use of proper **synchronization primitives**, in order to work correctly.

**定义 8.1 (线程 (thread))**: 进程内的执行流; 同一进程的多个线程共享地址空间与打开文件, 但各有自己的寄存器与栈.

**定义 8.2 (同步原语 (synchronization primitive))**: 用于协调并发访问的原语, 如**互斥锁 (mutex)**, **条件变量 (condition variable)**, **信号量 (semaphore)**.

**定义 8.3 (临界区 (critical section))**: 访问共享数据的那段代码; 必须保证同一时刻至多一个执行流在其中.

**为什么 OS 自己也怕并发 (证明思路)**: 内核数据结构 (如进程队列, 页表, 文件表) 会被系统调用, 中断处理, 多个 CPU 上的线程同时访问. 若这些访问不互斥, 一次 `fork` 与一次时钟中断可能同时改同一个链表, 造成链表断裂或计数错误 — 后果是内核崩溃, 而不是某个用户程序出错. 因此内核比用户程序更依赖同步原语. $\blacksquare$

### 8.2 命题 8.1 (自拟) — 未同步的「读-改-写」会丢失更新

- **假设**: 共享整数 `balance` 初值 100; 两个线程各执行一次 `balance = balance + 50`; 每条高级语句编译为 LOAD/ADD/STORE 三条指令.
- **结论**: 存在合法交错使最终值为 150 (而不是 200).
- **证明 (构造)**:

| 步 | 线程 A | 线程 B | `balance` |
|---|---|---|---|
| 1 | LOAD R1 $\leftarrow$ 100 | | 100 |
| 2 | | LOAD R2 $\leftarrow$ 100 | 100 |
| 3 | ADD R1 $\leftarrow$ 150 | | 100 |
| 4 | | ADD R2 $\leftarrow$ 150 | 100 |
| 5 | STORE `balance` $\leftarrow$ 150 | | 150 |
| 6 | | STORE `balance` $\leftarrow$ 150 | 150 |

  该交错保持每个线程内部的指令顺序, 故调度器允许; 最终值 150, 丢失了一次 +50. $\blacksquare$
- **注**: 这个例子与 Lec02 的 `threads.c` 同构, 只是把 `counter++` 换成「加 50」以便看清. 修法是让读-改-写成为**原子 (atomic)** 操作, 即放进临界区.

### 8.3 OS 的三个责任 (p.13)

| p.13 的问题 | 回答 | 讲次 |
|---|---|---|
| 需要哪些同步原语? | 锁, 条件变量, 信号量; 各有「记不记历史」的语义差别 | Lec08 |
| 硬件与 OS 要提供什么支持? | 硬件**原子指令** (test-and-set, compare-and-swap), 关中断 (仅单核), futex 等 | Lec08 |
| 如何用它们解决并发问题? | 有界缓冲, 生产者-消费者, 读者-写者; 注意死锁 | Lec08, Lec09 |

#### 命题 8.2 (自拟) — 纯软件「检查后动作」在多核上无法保证互斥

- **假设**: 两个 CPU 核同时执行「读锁变量, 若空闲则写入占用」的软件协议, 中间没有原子指令.
- **结论**: 两个核可能都读到「空闲」, 都写入「占用」, 于是同时进入临界区.
- **证明 (构造)**: 设锁变量 `lock=0`. 核 1 读得 0; 在它写 1 之前, 核 2 也读得 0; 然后两者都写 1 并进入. 由于两个读与写之间没有硬件保证的原子性, 该交错可实现. 要排除它, 必须让「读并写」成为一个不可分割的原子操作 (如 `test-and-set`). $\blacksquare$
- **注**: 单核上关中断可以阻止交错, 但多核上关中断只影响本核, 别的核照样跑 — 这是 Lec08 的经典结论, 也是 2023 Final Q2 的判断点.

---

## 9. 文件管理 (p.14–15)

### 9.1 文件系统 (p.14)

slides 原文:

> - The component in OS that manages storage disks is called the **file system**
> - Responsible for storing any data the user created in a **reliable and efficient** manner on the disks of the system
> - **File System**
>   - Provides a **uniform, logical view** of information storage
>   - **Abstracts** physical properties to logical storage unit - **file**
>   - **Maps** files onto physical media and provides mechanisms for applications to manage and access files

**定义 9.1 (文件系统 (file system))**: OS 中管理存储磁盘的组件; 负责把用户数据可靠且高效地存在磁盘上, 并把物理介质抽象为**文件**这一逻辑单元.

**定义 9.2 (文件 (file))**: 文件系统提供的逻辑存储单元; 用户按**名字**访问, 不需要知道数据在磁盘上的物理位置.

**定义 9.3 (统一逻辑视图 (uniform logical view))**: 不论底层是机械磁盘, SSD, 还是网络存储, 应用看到的都是「目录 + 文件 + 读写接口」.

**为什么需要抽象 (证明思路)**: 磁盘的物理结构是「柱面, 磁道, 扇区」, 且有坏块, 寻道延迟, 缓存等细节. 若应用直接按物理地址读写, 任何硬件更换都会让程序失效, 且多个应用会互相覆盖. 抽象成文件后, 名字 $\to$ 数据的映射由文件系统维护, 应用只依赖读写接口. 这是「接口隔离硬件」在存储上的体现 (p.5 的第二项功能). $\blacksquare$

### 9.2 OS 的三个责任 (p.15)

| p.15 的问题 | 回答 | 讲次 |
|---|---|---|
| 如何管理持久设备? 新文件放哪, 删文件发生什么? | 空闲块管理 (位图/空闲链表), 分配策略; 删除释放块并改元数据 | Lec14 |
| 如何实现文件系统? 按文件名怎么找到数据? | 目录项 $\to$ inode/索引结构 $\to$ 数据块; 需要磁盘上的数据结构 | Lec14 |
| 如何降低文件系统 I/O 代价? | 缓存 (cache), 预读, 批量写回, 减少寻道 | Lec14 |

#### 命题 9.1 (自拟) — 按名访问必须有「名字 $\to$ 位置」的持久索引

- **假设**: 文件按名字打开; 重启后仍要能找到同一文件的数据.
- **结论**: 磁盘上必须持久保存「名字 $\to$ 数据块位置」的映射; 该映射不能只存在内存里.
- **证明**: 若映射只在内存, 重启后内存清空, 名字无法定位数据, 文件内容虽在磁盘上却不可访问 — 违背持久性. 因此映射必须写入磁盘, 且更新时要保证一致性 (否则掉电会产生半更新的元数据). 这就是目录与 inode 等磁盘结构的必要性. $\blacksquare$

#### 命题 9.2 (自拟) — 块大小决定「指针开销」与「内部碎片」的取舍

- **假设**: 文件大小 $S=1$ MiB; 块大小 $B=4$ KiB; 每个块指针占 4 字节; 文件用「索引块存指针」的方式定位数据块.
- **结论**: 文件占 $S/B=256$ 个数据块; 若用一个索引块存全部指针, 需要 $256\times4=1024$ 字节 $=1$ KiB, 恰好能放进一个 4 KiB 块; 若块大小改为 1 KiB, 则需要 1024 个块与 $4096$ 字节指针, 超过一个索引块, 必须用多级索引.
- **证明**: 数据块数 $=S/B$; 指针总字节 $=4\cdot S/B$. 代入 $S=2^{20}$, $B=2^{12}$: $2^{20}/2^{12}=2^8=256$, 指针 $256\times4=1024$ 字节. 索引块容量 $B=4096$ 字节, $1024\le4096$, 故一级够. 若 $B=2^{10}$, 块数 $2^{10}=1024$, 指针共 $4096$ 字节; 而一个 1 KiB 的索引块只能装 $1024/4=256$ 个指针, 故需要 $4096/1024=4$ 个索引块, 即必须引入多级索引. $\blacksquare$
- **注**: 块越小, 内部碎片越小, 但指针开销与索引层数越大; 这是 Lec14 的核心取舍.

#### 命题 9.3 (自拟) — 磁盘的随机访问代价由「寻道 + 旋转 + 传输」组成

- **假设**: 一次随机 4 KiB 读的寻道约 5 ms, 旋转延迟约 2 ms, 传输约 0.1 ms; 顺序读时无需重复寻道.
- **结论**: 随机读 256 个块约 $256\times7.1\ \mathrm{ms}\approx1.82$ s; 顺序读同样数据约 $5+2+256\times0.1\ \mathrm{ms}=32.6$ ms, 相差约 56 倍.
- **证明**: 随机访问每块都要重新定位磁头, 单块代价 $5+2+0.1=7.1$ ms; 256 块共 $1817.6$ ms. 顺序访问只付一次定位, 之后每块只付传输 $0.1$ ms: $7+25.6=32.6$ ms. 比值 $1817.6/32.6\approx55.8$. $\blacksquare$
- **推论**: 文件系统要尽量把**逻辑上连续**的数据放在**物理上连续**的块, 并用缓存/预读把随机变顺序 — 这就是 p.15 第三问的动机.

---

## 10. OS 的目标 (p.16)

slides 列出六条:

1. 让系统**方便易用 (convenient and easy to use)**.
2. 在应用之间, 以及 OS 与应用之间提供**保护 (protection)**.
3. 让计算机系统资源被**高效 (efficient)** 使用.
4. 能在**多种硬件配置 (many hardware configurations)** 上运行.
5. 提供高度**可靠 (reliability)**: 不因孤立的应用/硬件错误而整体失效.
6. 保护资源免受用户与软件的**未授权访问 (unauthorized access)**.

**定义 10.1 (保护 (protection))**: 防止一个执行流访问它不该访问的资源 (别的进程的内存, 别人的文件, 内核数据).

**定义 10.2 (可靠性 (reliability))**: 系统在部分组件出错时仍能继续提供(可能是降级的)服务的能力.

### 命题 10.1 (自拟) — 六条目标两两之间存在冲突

- **假设**: 六条目标如 p.16 所列, 且实现每条都需要成本.
- **结论**: 至少有三对目标是**直接冲突**的, 不可能同时最优: (效率, 保护), (效率, 可移植), (易用, 效率).
- **证明 (逐对构造)**:
  - **效率 vs 保护**: 每次访存都做权限检查要花时间; 去掉检查最快, 但保护失效 (命题 3.2).
  - **效率 vs 可移植**: 为某硬件做专用优化最快, 但换硬件就要重写; 抽象层可移植但多一层开销 (Lec03 §15 的分层).
  - **易用 vs 效率**: 提供丰富的抽象 (文件, 进程, 虚拟内存) 让编程容易, 但每个抽象都要元数据与检查. 极端例子: 每次 I/O 都同步等待最简单, 但 CPU 利用率低.
  因此「同时最优」不可能; 实际 OS 是按场景取平衡. $\blacksquare$
- **推论**: 评价一个 OS 设计, 不能只问「快不快」, 要问「在哪个目标上做了让步」.

#### 命题 10.2 (自拟) — 「不因孤立错误整体失效」要求故障隔离

- **假设**: 一个应用可能崩溃或恶意破坏; 系统要满足目标 5.
- **结论**: 必须把应用与内核, 应用与应用**隔离**在不同的保护域; 否则一个应用的错误会传播.
- **证明**: 若应用与内核共享同一特权级与同一地址空间, 应用的空指针写会直接破坏内核数据, 导致整机崩溃. 隔离 (用户态/内核态 + 独立地址空间) 把错误的传播范围限制在该进程内; 内核只需终止它并回收资源. 因此隔离是可靠性的前提. $\blacksquare$

---

## 11. OS 架构: 为什么需要「结构」(p.17–19)

### 11.1 复杂度问题 (p.19)

slides 原文:

> - Operating Systems tend to be **complex**
>   - Provide many services and support variety of hardware and software
> - Operating system **architectures** help manage this complexity
>   - Organize operating system components (functionalities)
>   - Specify the **privilege level** with which each component executes
> - Common options
>   - **Monolithic Architecture**
>   - **Layered Architecture**
>   - **Microkernel Architecture**
>   - **Modular Approach**

**定义 11.1 (操作系统架构 (OS architecture))**: 对 OS 组件的**划分方式** (哪些功能放在一起) 与**特权级分配** (每部分在内核态还是用户态运行) 的总和.

**结论 (自拟)**: 架构不是「画法」, 而是两个可考核的决策: **组件边界**与**特权边界**.

**证明思路**: slides 把架构的作用写成两条 — organize components 与 specify privilege level. 前者决定模块之间怎么调用, 后者决定谁能直接碰硬件. 任何架构描述 (单体, 分层, 微内核, 模块化) 的差别都能落到这两条上: 单体把所有组件放一个特权域; 微内核把多数组件移到用户域; 分层规定调用只能相邻; 模块化保留单一特权域但强制接口. 因此用这两个维度可以完整区分四种架构. $\blacksquare$

### 11.2 典型结构图 (p.18)

p.18 的图把系统自上而下分成四层, 图上的三句注释是考点:

| 层 | slides 注释 | 作用 |
|---|---|---|
| **Shell (命令壳)** | "Usually we call it the shell, which is the interface for users to interact with OS" | 用户输入命令, shell 解析并请求 OS 服务 |
| **实用函数/库 (utility functions)** | "Contains a set of utility functions that will be used or called by application programs and the command layer" | 供应用与命令层调用的公共函数 |
| **内核 (kernel)** | "Which is the core of OS; it manages resources and directly interacts with computer hardware" | 资源管理与硬件交互的核心 |
| **硬件 (hardware)** | (图底部) | CPU, 内存, 设备 |

**定义 11.2 (内核 (kernel))**: OS 中运行在特权态, 直接管理资源与硬件的核心部分.

**定义 11.3 (shell)**: 位于用户态的命令解释器, 读取用户输入并调用相应程序/系统调用; 它**不是**内核的一部分.

#### 命题 11.1 (自拟) — shell 与 utility 都在用户态

- **假设**: p.18 的四层图中, 只有 kernel 直接与硬件交互.
- **结论**: shell 与 utility functions 运行在用户态, 它们要访问硬件必须经内核 (系统调用).
- **证明**: 图中只有 kernel 标注 "directly interacts with computer hardware"; 若 shell 也在内核态, 图中就无须把 kernel 单列为核心. 且 shell 的功能 (解析命令, 创建子进程) 全部可由系统调用完成, 不需要特权指令. 因此它们属于用户态. $\blacksquare$
- **推论**: shell 有 bug 不会拖垮内核; 这也是「用户态程序」相对「内核模块」的可靠性优势.

---

## 12. 用户态与内核态 (p.20)

### 12.1 两种模式

slides 原文:

> - CPU operates in (at least) **two modes**
> - **Kernel mode**
>   - Also known as **privilege mode** or **supervisor mode**
>   - CPU is running in kernel mode when the OS kernel executes
>   - It is at the "highest" privilege level and can execute **any instruction** the machine is capable of executing
> - **User mode**
>   - CPU is put in user mode when a user application is executing
>   - Running in a **lower privilege level**
>   - Only a **subset** of the machine instructions is available
>   - Ensures that one user program cannot execute instruction that may interfere with operation of other user programs

**定义 12.1 (内核态 (kernel mode))**: CPU 的最高特权级; 可执行机器上任意指令, 包括所有**特权指令 (privileged instruction)**; 内核代码在此模式运行.

**定义 12.2 (用户态 (user mode))**: 较低特权级; 只能执行指令的一个子集; 应用代码在此模式运行.

**定义 12.3 (特权指令 (privileged instruction))**: 只能在特权态执行的指令, 如关中断, 改页表基址寄存器, 直接 I/O, 停机. 在用户态执行会触发异常.

#### 命题 12.1 (自拟) — 双模式是保护的必要条件

- **假设**: 系统要满足 p.16 的 protection 目标; 用户程序可能恶意.
- **结论**: 若没有模式位 (所有代码同特权), 则无法阻止用户程序破坏 OS 或其他进程.
- **证明 (反例构造)**: 没有模式位时, 用户程序可以直接执行「关中断」(此后定时器无法夺回 CPU), 「改页表基址」(映射到任意物理内存), 「直接 I/O」(读写任意磁盘块). 任一条都足以绕过全部保护. 因此必须由硬件提供模式位, 在用户态拒绝这些指令; 内核态才允许. 双模式因而是保护的**必要条件** (不是充分条件 — 还需要地址空间隔离等). $\blacksquare$
- **注**: 「至少两种」— 有些架构有更多环 (ring), 如 x86 的 ring 0–3; 本课只讨论两级.

### 12.2 模式切换与上下文切换的区别

**定义 12.4 (模式切换 (mode switch))**: CPU 特权级在用户态与内核态之间的切换, 由 trap/中断/异常触发. 它**不一定**换进程.

**定义 12.5 (上下文切换 (context switch))**: 保存当前进程的寄存器/栈等上下文, 恢复另一个进程的上下文, 使 CPU 改跑另一个进程. 它**一定**涉及进程改变.

#### 命题 12.2 (自拟) — 系统调用只引起模式切换, 不必然引起上下文切换

- **假设**: 进程 A 调用 `getpid()`, 内核处理完毕立即返回.
- **结论**: 期间发生 2 次模式切换 (用户 $\to$ 内核, 内核 $\to$ 用户), 但进程一直是 A, 没有上下文切换.
- **证明**: 模式切换只改 CPU 的特权级与栈; 上下文切换要改「当前进程」指针并换页表基址, 保存/恢复寄存器组. `getpid` 的实现只读当前进程结构, 不阻塞, 不调度, 故不需要换进程. 因此「2 次模式切换, 0 次上下文切换」. $\blacksquare$
- **易混**: 反之, 定时器中断可能既做模式切换又做上下文切换 (如果调度器决定换人); 也可能只做模式切换 (如果继续跑当前进程). 两者不是一一对应.

---

## 13. 系统调用 (p.21)

### 13.1 定义与机制

slides 原文:

> - A **system call** is a mechanism that allows an application program to make a **request to the OS** for resources/services
> - the set of system calls is the **interface (API)** to the services provided by the OS
> - When a system call occurs, the system switches from **user mode to kernel mode** and executes the corresponding kernel's system function
> - We call this **mode switch**
> - This is achieved by some **special instructions** that helps the process to **trap** into the kernel and **return-from-trap** back to user mode

**定义 13.1 (系统调用 (system call))**: 应用向 OS 请求资源/服务的受控机制; 全体系统调用构成 OS 对应用暴露的**接口**.

**定义 13.2 (陷入 (trap))**: 由特殊指令 (如 x86 的 `syscall`/`int 0x80`) 引发的, 从用户态进入内核态的受控转移; 硬件保存返回地址与部分上下文, 跳到内核预设的入口.

**定义 13.3 (return-from-trap)**: 内核处理完毕后, 用特殊指令恢复用户上下文并降回用户态, 从 trap 之后的位置继续执行.

#### 命题 13.1 (自拟) — 系统调用不是普通函数调用

- **假设**: 应用调用 `write(1, "hi", 2)`.
- **结论**: 它与调用用户态函数有本质区别: 需要特权级切换, 需要内核栈, 需要按 ABI 传系统调用号与参数, 且返回值要经过内核校验.
- **证明**: 普通函数调用只改栈指针与 PC, 仍在用户态, 只能访问调用者的地址空间. 系统调用要进入内核, 而用户态不能直接跳到内核代码 (否则内核可被任意跳入), 必须经硬件规定的 trap 入口; 内核还要在**内核栈**上保存用户上下文, 用寄存器或栈传系统调用号与参数, 并在执行前检查指针是否属于调用者. 这些步骤普通调用都没有. $\blacksquare$
- **具体例子 (x86-64 Linux)**: `write` 的系统调用号放在 `rax`, 参数依次放 `rdi`, `rsi`, `rdx`; 执行 `syscall` 后 CPU 切到内核; 内核根据 `rax` 查表调用 `sys_write`, 检查缓冲区 `rsi` 是否可读, 再返回字节数或负错误码. glibc 的 `write()` 只是把这些步骤包装成一个函数.

### 13.2 系统调用与库函数的关系

| 层次 | 例子 | 是否陷入内核 |
|---|---|---|
| 应用代码 | `printf("hi")` | 否 (先写用户态缓冲) |
| C 库函数 | `printf`, `fopen`, `malloc` | 可能 (缓冲满/需要更多内存时) |
| 系统调用包装 | `write`, `open`, `brk`/`mmap` | **是** |
| 内核实现 | `sys_write`, `sys_open` | 已在内核 |

#### 命题 13.2 (自拟) — `printf` 不一定触发系统调用

- **假设**: 输出到终端, 缓冲区未满.
- **结论**: `printf` 只把字符写进用户态缓冲, 不陷入内核; 只有缓冲满, 遇到换行 (行缓冲) 或 `fflush`/`exit` 时才调用 `write`.
- **证明**: stdio 的实现用 `FILE` 结构维护缓冲; `printf` 格式化后写入缓冲并更新计数, 只有满足冲洗条件才调用 `write`. 因此「调用 `printf`」与「发生系统调用」之间没有一一对应. $\blacksquare$
- **考点**: 这也是「模式切换次数」类题目的常见陷阱 — 先问「有没有跨过系统调用边界」.

### 课堂练习 13.1 (自拟) — 数模式切换

- **题面**: 程序依次执行: `printf("a")` (缓冲未满), `write(1, "b", 1)`, `getpid()`, 然后正常退出. 若 `printf` 的缓冲在退出时才冲洗, 期间发生多少次**用户态 $\to$ 内核态**的切换?
- **解**: `printf` 0 次; `write` 1 次; `getpid` 1 次; 退出时冲洗缓冲 1 次 (`write`); 进程终止本身还要一次 `exit_group`. 若只数前三条, 是 2 次; 加上退出路径至少 3 次. 答「2 次 (不含退出)」或「≥3 次 (含退出)」都应说明口径.
- **要点**: 先确定「哪些操作跨边界」, 再数; 不要把所有库函数都当成系统调用.

---

## 14. 单体架构 (Monolithic Architecture) (p.22–23)

### 14.1 定义 (p.22)

slides 原文:

> - **Every OS component is contained in the kernel**
> - OS code did not structure its components as modules with clearly defined interfaces
> - All its components are **interwoven into one large program** that runs in privilege mode
> - Any component (within kernel) can directly communicate with any other (e.g. by using function calls)
> - Data structures are easily shared as all in one program

**定义 14.1 (单体架构 (monolithic architecture))**: 所有 OS 组件都放在内核里, 组件之间没有清晰定义的模块接口, 交织成一个运行在特权态的大程序; 组件间可直接函数调用, 数据结构直接共享.

### 14.2 优点与缺点 (p.23)

**优点**: 往往**非常高效 (highly efficient)**.

**缺点** (slides 五条):

1. 组件可直接与硬件交互; **架构相关代码散布整个内核**.
2. 组件可**直接访问彼此的数据与函数**.
3. 一处改动**可能影响其他组件**.
4. 一个组件的 bug **会波及另一个组件**; 微妙的错误**难以定位源头**.
5. 更容易受**恶意代码 (组件)** 的破坏.

#### 命题 14.1 (自拟) — 单体的高效来自「没有模式切换与没有接口编组」

- **假设**: 两个内核组件 A, B 需要频繁交换数据; 二者都在内核态, 同一地址空间.
- **结论**: A 调用 B 只是一次普通函数调用, 开销为压栈/跳转/返回; 若把 B 移到用户态, 同样的交换要经消息传递 (至少 2 次模式切换 + 拷贝), 开销高一个数量级以上.
- **证明**: 同一特权级, 同一地址空间内, 函数调用不需要改变 CPU 模式, 不需要切换页表, 参数可直接用指针传递. 跨特权级则必须 trap, 保存上下文, 由内核拷贝或映射参数, 再 return-from-trap. 设普通调用约 1 ns 量级, 一次模式切换约 0.1–1 µs 量级 (差 100–1000 倍), 故单体在「调用密集」的场景显著更快. $\blacksquare$
- **注**: 这是「效率」与「隔离」的第一次正面冲突 (命题 10.1), 也是微内核要付代价的原因.

#### 命题 14.2 (自拟) — 单体下 bug 会跨组件传播

- **假设**: 内核是一个大地址空间, 组件之间没有硬件隔离; 组件 A 有一个缓冲区溢出.
- **结论**: 该溢出可以改写组件 B 的数据或函数指针, 导致 B 的行为异常, 甚至整个内核崩溃.
- **证明**: 同一地址空间内, 指针可以指向任意内核地址, 硬件不区分「这是 A 的数据」还是「这是 B 的数据」. 因此 A 的越界写会落到 B 的内存上; 若改的是函数指针或返回地址, 控制流会被劫持. 由于没有隔离边界, 错误无法被限制在 A 内. $\blacksquare$
- **现实**: Linux 等单体内核用「模块化 + 代码审查 + 内存保护 (只读数据段, SMEP/SMAP)」缓解, 但没有从根本上消除.

---

## 15. 分层架构 (Layered Architecture) (p.24–25)

### 15.1 定义 (p.24)

slides 原文:

> - Groups components that perform **similar function or specific role** into a module and **layers** the modules one on top of the other
> - Each layer communicates **only with layers immediately above and below it**
> - Processes' requests might **pass through many layers** before being serviced
> - System efficiency can be **less than monolithic kernels**

**定义 15.1 (分层架构 (layered architecture))**: 把功能相近或角色相同的组件编成模块, 模块按层叠放; 每层只与紧邻的上下层通信; 请求可能穿过多层才被服务.

**定义 15.2 (信息隐藏 (information hiding))**: 每层只暴露接口, 隐藏内部实现; 上层不需要知道下层的实现细节.

### 15.2 优点 (p.25)

slides 列出:

- **构造与调试简单**: 可从最低层开始调试, 逐层加上去, 直到整个系统正确.
- **信息隐藏**: 每层只知道紧邻下层提供的接口.
- 可以**用另一种实现替换某一层**, 不影响系统其他部分.
- 设计者可以**选择内核/用户边界画在哪里**.

#### 命题 15.1 (自拟) — 分层把「调试」从整体变为逐层

- **假设**: 系统有 $k$ 层; 每层可独立测试; 一个 bug 只可能在某层的实现或其与相邻层的接口.
- **结论**: 自底向上逐层测试时, 第 $i$ 层出错只需在「第 $i$ 层实现 + 第 $i-1$ 层接口」范围内查找, 而不必怀疑上面所有层.
- **证明**: 由「每层只与紧邻层通信」, 第 $i$ 层的输入只来自第 $i-1$ 层, 输出只去第 $i+1$ 层. 在测试第 $i$ 层时, 下面的层已被验证正确, 上面的层尚未接入; 因此错误来源被限制在两层之内. 若不分层, 任意组件都可能影响任意其他组件 (命题 14.2), 排查范围是全系统. $\blacksquare$

#### 命题 15.2 (自拟) — 分层增加延迟, 下界是「层数 $\times$ 每层开销」

- **假设**: 一个请求从第 $k$ 层传到第 1 层再返回; 每经过一层边界有固定开销 $c$ (参数检查, 格式转换, 可能的模式切换); 忽略实际服务时间.
- **结论**: 总延迟至少 $2kc$ (下行 $k$ 次, 上行 $k$ 次); 若每层还要做格式转换, 开销更高.
- **证明**: 请求每跨一层边界至少发生一次控制转移与一次参数处理; 下行跨 $k$ 个边界, 返回再跨 $k$ 个, 共 $2k$ 次, 每次 $\ge c$, 故总延迟 $\ge2kc$. 单体架构中同样功能可能只需 1 次函数调用, 故分层在「跨层多」的场景更慢. $\blacksquare$
- **代入**: $k=6$, $c=0.5$ µs $\Rightarrow$ 下界 $2\times6\times0.5=6$ µs; 同样功能在单体内一次调用约 0.05 µs, 差 120 倍. 这解释了 p.24 的结论「efficiency can be less than monolithic」.

#### 命题 15.3 (自拟) — 「内核/用户边界画在哪」是分层架构的额外自由度

- **假设**: 分层只规定调用顺序, 不规定每层在哪个特权级.
- **结论**: 设计者可以把某些层放到用户态, 从而在「效率」与「隔离」之间移动边界; 这是分层相对单体的结构性优势.
- **证明**: 特权级是每层可独立选择的属性: 把文件系统层放内核态, 调用快但风险集中; 放用户态, 隔离好但每次调用要模式切换. 因为层间接口已经定义清楚, 移动边界不需要重写接口, 只需改「谁在哪个态执行」. 单体没有这种自由度 (所有组件同态). $\blacksquare$

---

## 16. 虚拟机: 分层的一个例子 (p.26)

### 16.1 定义与结构

slides 原文:

> - **Virtual machine monitor (VMM)**
>   - Also named as **hypervisor**
>   - Runs on top of **host OS** — in **user mode** OR incorporated into host OS — **kernel mode**
>   - **Virtualizing the hardware resources** and giving the illusion to each running OS that it controls the machine (which is a virtual machine)
> - In essence, it serves as **an OS for OSs**.

**定义 16.1 (虚拟机监控器 (virtual machine monitor, VMM))**: 又称 **hypervisor (管理程序)**; 它虚拟化硬件资源, 让每个运行的 OS 以为自己独占一台机器 (虚拟机 (virtual machine)).

**定义 16.2 (宿主 (host) 与客户 (guest))**: host 是运行 VMM 的那一层 (OS 或硬件); guest 是跑在虚拟机里的 OS.

**两种部署**:

| 类型 | 运行位置 | 特权 | 例 |
|---|---|---|---|
| Type 1 (裸机) | 直接跑在硬件上 | 最高 | Xen, VMware ESXi |
| Type 2 (宿主) | 跑在 host OS 之上 | 用户态 | VirtualBox, VMware Workstation |
| 混合 | 并入 host OS 内核 | 内核态 | KVM (Linux 内核模块) |

#### 命题 16.1 (自拟) — VMM 必须能截获 guest 的特权指令

- **假设**: guest OS 以为自己在内核态, 会执行改页表, 关中断等特权指令; 实际硬件由 host/VMM 控制.
- **结论**: VMM 必须让这些指令**陷入 (trap)** 到 VMM, 由 VMM 模拟或安全执行 (trap-and-emulate); 否则 guest 会破坏 host 或其他 guest.
- **证明**: 若 guest 的特权指令直接在真实硬件上生效, guest 就能改真实页表, 关真实中断, 从而访问/破坏其他虚拟机. 因此硬件必须把「guest 内核态」降为「非最高特权」, 让敏感指令触发 trap; VMM 在 trap 中检查并模拟. 对无法 trap 的指令, 需要硬件虚拟化支持 (Intel VT-x, AMD-V). $\blacksquare$
- **注**: 这就是「OS for OSs」的含义: VMM 对 guest OS 扮演「硬件 + 特权管理者」的角色, 正如 OS 对应用扮演的角色.

---

## 17. 微内核架构 (Microkernel Architecture) (p.27–28)

### 17.1 定义 (p.27)

slides 原文:

> - Moves **as much functionalities** from the **kernel space** into **user space processes** (being called as **servers**)
> - Attempt to **keep kernel small**
> - The system becomes **more stable** as only the **bare essentials** are running in kernel mode
> - More easy to **extend and port** to other platforms

**定义 17.1 (微内核 (microkernel))**: 只把**最基本**的功能 (如地址空间管理, 线程调度, **进程间通信 (inter-process communication, IPC)**) 留在内核态; 文件系统, 设备驱动, 网络协议等以**用户态服务进程 (server)** 的形式实现.

**定义 17.2 (服务进程 (server))**: 运行在用户态, 通过消息传递提供某项 OS 服务的进程; 在微内核里它替代了单体内核的一个组件.

### 17.2 优缺点 (p.28)

**优点 (Pros)**:

- **可扩展 (extensible)**, **可移植 (portable)**, **可伸缩 (scalable)**.
- **更安全, 更可靠**: 内核态代码更少, 攻击面更小; 一个 server 崩溃可以重启, 不必重启整机.

**缺点 (Con)**:

- 用户态 server 之间通过**消息交换 (message exchange)** 交互, 而消息传递**需要内核帮助**.
- 由于通信必须经过内核, 带来**显著的性能开销 (significant performance overhead)**.

#### 命题 17.1 (自拟) — 微内核的一次文件读, 模式切换次数至少是单体的 2 倍

- **假设**: 单体: 应用 `read()` $\to$ 内核文件系统 $\to$ 返回, 共 2 次模式切换. 微内核: 应用 $\to$ 内核 (转发) $\to$ 文件 server $\to$ 内核 (转发) $\to$ 应用, 共 4 次.
- **结论**: 微内核的切换次数是单体的 2 倍; 若每次切换耗时 $t$, 则多付 $2t$.
- **证明**: 每次跨特权级边界都是一次模式切换. 单体路径只跨两次 (进入, 返回); 微内核路径中, 应用与 server 都在用户态, 二者不能直接互调 (不同地址空间), 必须由内核转发消息, 于是路径为「应用 $\to$ 内核 $\to$ server $\to$ 内核 $\to$ 应用」, 跨 4 次. 因此次数比 $4/2=2$. $\blacksquare$
- **代入**: 若一次切换约 1 µs, 单体约 2 µs, 微内核约 4 µs; 对每秒百万次 I/O 的服务, 差额是每秒 2 秒的 CPU 时间 — 这就是 p.28 所说「significant」的量化含义.
- **补充**: 实际微内核 (如 seL4, QNX) 用**共享内存 + 批量传递 + 快速 IPC** 降低这个开销, 但结构性的「至少两次额外切换」无法消除.

#### 命题 17.2 (自拟) — 微内核的可靠性优势来自「故障域变小」

- **假设**: 单体与微内核都发生「文件系统代码有一个空指针解引用」的 bug.
- **结论**: 单体会整机崩溃 (内核态异常); 微内核只让文件 server 崩溃, 其他服务与内核仍可运行 (崩溃可被监督进程重启).
- **证明**: 单体的文件系统代码在内核态, 空指针解引用触发内核异常, 而内核异常没有「上级」可以恢复, 只能停机. 微内核的文件系统在用户态进程, 异常被内核按普通进程信号处理, 终止该 server; 由于接口是消息, 其他进程收到「服务不可用」而不是整机失效. 故故障域从「整机」缩小到「一个 server」. $\blacksquare$

---

## 18. 模块化途径 (Modular Approach) (p.29–30)

### 18.1 定义 (p.29)

slides 原文:

> - Most **modern operating systems** still adopt the **monolithic architecture** but implement **kernel modules**
> - Each core component is **separated** and implemented as a **module**
> - The whole kernel is a **collection of modules**

**定义 18.1 (内核模块 (kernel module))**: 一段可独立编译, 按需加载进内核的代码, 通过**明确定义的受保护接口**与其他模块交互.

**定义 18.2 (可动态加载模块 (dynamically loadable module))**: 在系统运行时按需 `insmod`/`modprobe` 装入, 不用时卸载的模块; Linux 的 `.ko` 文件即此类.

### 18.2 相对分层的优势 (p.30)

slides 原文:

> - Overall, similar to layers but is **more flexible and efficient** as
>   - each kernel module has **well-defined, protected interfaces**; **any module can call any other module**
>   - more efficient to communicate between modules as they are **all in kernel**
>   - allows certain features to be implemented **dynamically and loaded as needed** (dynamically loadable modules)
>   - **Memory is conserved** as only required modules are loaded in memory
>   - more **extensible** as kernel modules can be modified separately and new modules can be added easily
> - Examples: **Solaris, Linux, and traditional Unix kernels**

**对比表**:

| 维度 | 分层 | 模块化 |
|---|---|---|
| 调用限制 | 只能相邻层 | 任意模块可调任意模块 |
| 通信开销 | 跨层多, 开销大 | 同在内核, 开销小 |
| 加载方式 | 编译期确定 | 可动态加载/卸载 |
| 内存占用 | 全部在内存 | 只加载需要的模块 |
| 扩展方式 | 替换整层 | 增删单个模块 |

#### 命题 18.1 (自拟) — 模块化的「任意调用」不破坏封装

- **假设**: 每个模块有明确定义且受保护的接口; 模块间可任意调用.
- **结论**: 任意调用只影响「调用图」, 不影响「接口约束」; 封装由接口保证, 而不是由层数保证.
- **证明**: 封装的本质是「只能通过公开接口访问, 不能直接碰内部数据」. 模块化把接口写成函数签名 + 数据结构不透明指针, 调用者只能按签名传参; 因此即使 A 直接调用 C (跳过 B), 也不能违反 C 的接口. 分层用「只许相邻」额外限制了调用图, 但那是**调用顺序**的约束, 不是封装的必要条件. 所以模块化可以既灵活又保持封装. $\blacksquare$
- **代价**: 调用图不受限, 意味着依赖关系可能变复杂, 需要靠接口文档与代码审查维持.

#### 命题 18.2 (自拟) — 动态加载能省内存, 省多少取决于「未使用模块」的大小

- **假设**: 内核全部功能静态编译约 $200$ MiB; 某机器实际只需要其中 $60$ MiB 的模块; 未使用模块不加载.
- **结论**: 动态加载节省约 $200-60=140$ MiB 常驻内存.
- **证明**: 静态编译时全部代码段/数据段进入内存, 占用 $200$ MiB; 动态加载时只装入被引用的模块, 占用 $60$ MiB (忽略模块元数据与对齐). 差值即节省量. $\blacksquare$
- **注**: 代价是「首次使用时要加载」的延迟, 以及模块与内核版本必须匹配 (否则拒绝加载).

#### 命题 18.3 (自拟) — 现代 OS 是「单体 + 模块 + 分层思想」的混合

- **假设**: Linux, Windows, macOS 的内核都允许动态模块/驱动, 且内部按子系统分层.
- **结论**: 它们不能被简单归为「纯单体」或「纯分层」; 准确说法是「单体的地址空间 + 模块化的组织 + 分层的子系统」.
- **证明**: 从特权级看, 所有内核模块都在内核态同一地址空间 (单体特征); 从组织看, 模块有独立接口, 可动态加载 (模块化特征); 从内部调用看, 子系统 (VFS, 内存管理, 调度) 有清晰的层次 (分层特征). 三个维度同时成立, 故是混合形态. 这也解释了 p.33 的总结「modern OSs tend to use the monolithic approach with layers and kernel modules for extensibility」. $\blacksquare$

---

## 19. 实例: 四个真实系统的架构图 (p.31–32)

p.31 与 p.32 是四张**纯图片** (PDF 文本层只有图注与来源), 分别是:

| 系统 | slides 标注的来源 |
|---|---|
| Windows | *Windows Internals* Part 1 |
| Linux | *Anatomy of the Linux Kernel* by M. Tim Jones |
| Mac OS X | *Kernel Programming Guide* by Apple |
| Android | Android Developers |

图上共同标出的分界是 **user-mode** 与 **kernel-mode**.

**读图要点 (自拟补充, 非 slides 文字)**:

1. 四个系统在 user-mode 都有「应用 + 库/运行时」两层; Android 还多一层 **Android Runtime (ART)** 与 Java/Kotlin 框架.
2. kernel-mode 里都能看到「系统调用接口 + 内核子系统 + 驱动 + 硬件抽象」的结构; Windows 的 `HAL`, Linux 的 `arch` 层, macOS 的 `Mach + BSD`, Android 的 Linux 内核.
3. 四个都是 §18.3 所说的混合形态: 内核态是单一地址空间 (单体), 但子系统与驱动按模块组织.
4. macOS 的 **Mach** 是微内核出身, 但在 macOS 里与 BSD 层一起放在内核态, 属于「混合内核」— 这是「架构分类不是非黑即白」的最好例子.

### 命题 19.1 (自拟) — 用「特权边界 + 模块边界」两个维度可以对四个系统定位

- **假设**: 只允许用两个维度: 组件在哪个特权级, 组件之间是否有明确接口.
- **结论**: Windows/Linux/Android 都是「内核态 + 模块化接口」; macOS 是「内核态 + 模块化接口 + 微内核血统 (Mach)」; 四者都不把文件系统/驱动整体放在用户态 (与纯微内核不同).
- **证明**: 按两维度逐个判定: 四者的驱动与文件系统都在 kernel-mode (第一维相同); 四者都有驱动接口/模块机制 (第二维相同). macOS 的 Mach 提供 IPC 与任务/线程抽象, 但 BSD 层与文件系统仍在核心态, 故不是纯微内核. 因此定位如结论. $\blacksquare$
- **注**: 图中细节以原图为准; 本讲义不给未在 PDF 文本中出现的具体模块名, 避免臆造.

---

## 20. 总结 (p.33)

slides 原文:

> - **What is OS?** It is a **resource manager** that manage & coordinate the use of resources amongst users, and it also provides an **abstractive view** on the computer to users.
> - Different OS architectures have their **advantages and disadvantages**; however, **modern OSs tend to use the monolithic approach with layers and kernel modules for extensibility**.

两条结论, 分别对应本讲的两半:

1. **OS 的定义**: 资源管理器 + 抽象视图 (p.5 的两大功能).
2. **架构的结论**: 没有绝对最优架构; 现代 OS 用「单体 + 分层 + 模块」的混合来兼顾效率与扩展性.

### 命题 20.1 (自拟) — 本讲所有架构比较都可以还原为「效率 vs 隔离/扩展」

- **假设**: 单体, 分层, 微内核, 模块化四种架构如 p.22–30 所述.
- **结论**: 四种架构的取舍都落在同一条轴上: 把组件放在内核态 (快, 但风险集中) 还是用户态 (隔离好, 但通信慢); 分层额外牺牲调用自由换取可调试性, 模块化在单体内部找回灵活性.
- **证明**: 单体: 全内核态 $\to$ 最快, 隔离最差. 微内核: 多数用户态 $\to$ 隔离最好, 最慢. 分层: 特权级不固定, 但调用受限 $\to$ 调试友好, 延迟随层数增加. 模块化: 全内核态 + 接口约束 $\to$ 接近单体的速度, 优于单体的可维护性. 四者的位置都能由「特权级 + 调用约束」两个变量解释, 故可还原为同一取舍. $\blacksquare$
- **考试用法**: 遇到「比较 X 与 Y」的题, 先答「X 把什么放在内核态, Y 放在哪」, 再答「因此谁快谁稳」, 最后给一个具体代价 (切换次数/层数/内存).

---

## 21. 配套代码: 进程创建, 终止与信号 (`code example/`)

p.5 说 OS 是「控制应用执行的程序」, p.21 说应用只能经**系统调用**请内核做事. slides 本身**没有** `fork`/`exec`/`signal` 的页面 (33 页里没有); 这一节用同目录 `code example/` 的 9 个程序 (补充材料) 把这些话变成可运行的现象: `fork` 造进程, `exec` 换程序, `wait` 收尸, `exit` 终止, `signal` 捕获异常, 空指针解引用触发 `SIGSEGV`.

### 21.1 `Makefile`: 一键编译全部示例

```make
CC      = gcc
CFLAGS  = -Wall -Wextra -g
SRCS    = $(wildcard *.c)
BINS    = $(SRCS:.c=)

.PHONY: all clean

all: $(BINS)

%: %.c
	$(CC) $(CFLAGS) -o $@ $<

clean:
	rm -f $(BINS)
```

**解释**:

| 元素 | 含义 |
|---|---|
| `CFLAGS = -Wall -Wextra -g` | 打开常用警告, 保留调试符号; 对观察 `fork`/信号行为足够 |
| `SRCS` 行 | 用 `wildcard` 通配当前目录所有 `.c` |
| `BINS` 行 | 后缀替换: 把 `.c` 去掉, 得到可执行文件名 |
| `%: %.c` | **模式规则**: 任意 `X` 由 `X.c` 生成 |
| `$@` / `$<` | 自动变量: 目标名 / 第一个依赖 |
| `.PHONY` | `all` 与 `clean` 不是真实文件 |

> **排版说明**: 代码块内 `$(wildcard ...)`, `$@`, `$<` 的 `$` 是 make 语法, 不是公式定界符; 本文的 `$...$` 公式全部在代码块之外.

**编译**: 在 `code example/` 下执行 `make`, 得到 `null_dereference`, `process_create_1/2/3`, `process_terminate_1/2`, `signal_handler_1/2` 共 8 个可执行文件.

### 21.2 `null_dereference.c`: 非法访存触发 `SIGSEGV`

```c
#include <stdio.h>

int main() {

    printf("I am going to trigger SIGSEV\n");
    int *ptr = NULL;
    *ptr = 42; // Trigger SIGSEGV

    return 0;
}
```

**逐行**: 打印提示; 把空指针赋给 `ptr`; 向地址 0 写 42. 地址 0 所在页通常**未映射** (内核故意留空, 让空指针立即崩溃), 于是 MMU 拒绝写, 触发**保护异常 (protection fault)**, 内核把它转成 `SIGSEGV` 投递给进程; 默认动作是终止并可能产生 core dump.

**实测 (macOS, clang)**:

```text
I am going to trigger SIGSEV
Segmentation fault: 11
```

shell 报告的退出状态是 **139**.

#### 命题 21.1 (自拟) — 被信号杀死的退出状态是 $128+n$

- **假设**: 进程被信号 $n$ 终止; shell 用 8 位退出状态报告结果.
- **结论**: shell 报告的值为 $128+n$; 对 `SIGSEGV` ($n=11$) 得 139.
- **证明**: shell 约定: 正常退出时退出状态是进程返回值; 被信号终止时, 用一个能与其他值区分的编码, 即 $128+n$ (因为 $n\le64$, $128+n$ 落在 $129..192$, 与常见返回值 0..127 不冲突). 代入 $n=11$ 得 139. $\blacksquare$
- **注**: 这个 139 不是程序 `return` 的, 所以不能用「低 8 位」去解释 (Lec02 命题 2.2 管的是正常退出).

### 21.3 `process_create_1.c`: `fork` 之后父子都执行同一段代码

```c
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/types.h>
#include <sys/wait.h>

int c = 100;

int main() {

    // Fork the process
    pid_t pid = fork();

    if (c == 100) {
        printf("X\n");
    }


    // terminate the processes properly
    if (pid != 0) {
        int status;
        waitpid(pid, &status, 0);
    }

    return 0;
}
```

**`fork` 的语义**: 复制调用进程, 几乎完全相同; **父进程**得到子进程 PID ($>0$), **子进程**得到 0; 失败返回 $-1$. 父子都从 `fork` 之后继续执行.

**逐步分析**:

1. `fork` 前只有父进程; `c` 是**全局变量**, 初值 100.
2. `fork` 后有两个进程, 各自有 `c` 的副本 (值都是 100).
3. 两个进程都进入 `if (c == 100)`, 都打印 `X`.
4. 父进程 (`pid != 0`) 执行 `waitpid`, 阻塞等待子进程结束; 子进程跳过该分支, 直接 `return 0` 退出.

**实测输出**: 两行 `X`; 两者的先后顺序**不确定** (取决于调度).

```text
X
X
```

**考点**: `c` 是全局变量也**不共享**; `fork` 复制的是地址空间, 父子各写各的 (写时复制). 若在 `if` 前加 `c++` 再判断, 父子会看到不同的值 — 但 `fork` 之前改才会影响双方.

### 21.4 `process_create_2.c`: 用 `pid == 0` 区分父子

```c
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/types.h>
#include <sys/wait.h>

int main() {

    // Fork the process
    pid_t pid = fork();

    if (pid == 0) {
        printf("X\n");
    }

    printf("Y\n");

    // terminate the processes properly
    if (pid != 0) {
        int status;
        waitpid(pid, &status, 0);
    }

    return 0;
}
```

**逐步分析**:

1. 子进程 (`pid == 0`) 打印 `X`, 然后**也**会执行后面的 `printf("Y\n")`.
2. 父进程跳过 `X`, 打印 `Y`.
3. 父进程 `waitpid` 等子进程.

**实测输出**: 恰好一行 `X`, 两行 `Y`; 顺序上 `X` 一定在**子进程的** `Y` 之前, 但父进程的 `Y` 可以出现在任意位置 (包括 `X` 前).

```text
X
Y
Y
```

**考点**: `fork` 之后没有「只属于父」或「只属于子」的自动分支; 分支完全由 `pid` 的值决定. 若忘了 `if`, 两个进程会把后续代码都执行一遍 — 这是 `fork` 题最常见的错误.

### 21.5 `process_create_3.c`: `fork` + `execvp` 换程序

```c
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/types.h>
#include <sys/wait.h>

int main() {

    // Fork the process
    pid_t pid = fork();

    if (pid == 0) {
        printf("X\n");

        char *args[] = {"ls", "-l", NULL};
        execvp("ls", args);
    }

    printf("Y\n");

    // terminate the processes properly
    if (pid != 0) {
        int status;
        waitpid(pid, &status, 0);
    }

    return 0;
}
```

**`execvp` 的语义**: 用新程序**替换**当前进程的地址空间与执行映像; PID 不变, 不创建新进程; **成功不返回**, 失败返回 $-1$.

**逐步分析**:

1. 子进程打印 `X`.
2. 子进程构造参数数组 `{"ls", "-l", NULL}` (`argv[0]` 是程序名, 末尾必须 `NULL`), 调用 `execvp`.
3. `execvp` 成功: 子进程变成 `ls -l`, 列出目录后退出; 后面的 `printf("Y\n")` **不会**被执行.
4. 父进程打印 `Y`, 然后 `waitpid` 等子进程 (`ls`) 结束.
5. `execvp` 若失败 (如 `ls` 不在 `PATH`), 子进程继续执行 `printf("Y\n")` 并 `return 0` — 这是「exec 失败后必须处理的路径」.

**实测输出** (本机): 先 `X`, 随后是 `ls -l` 的列表, 最后一行 `Y`; `ls` 输出与 `Y` 的相对顺序取决于调度.

**考点**: 「`fork` + `exec`」是 shell 执行命令的标准两步: 先复制出子进程, 再在子进程里换程序; 父进程 `wait` 收尸. Ass1 (Lec01 §11) 的骨架就是这三步.

### 21.6 `process_terminate_1.c`: 子进程死循环, 父进程永远等

```c
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/types.h>
#include <sys/wait.h>

int main() {

    // Fork the process
    pid_t pid = fork();

    if (pid == 0) {
        while (1) {}
    }

    // terminate the processes properly
    if (pid != 0) {
        int status;
        waitpid(pid, &status, 0);
    }

    return 0;
}
```

**行为**: 子进程进入空死循环, 永不退出; 父进程 `waitpid` **阻塞**, 永远不返回. 整个程序不结束, 只能由外部 `Ctrl-C` (`SIGINT`) 或 `kill` 终止.

**要点**:

- `waitpid(pid, &status, 0)` 的第三个参数 0 表示**阻塞等待**; 若要非阻塞, 用 `WNOHANG`.
- 这个例子说明「进程终止」不是自动的: 不调用 `exit`/`return`, 进程就一直占着 CPU (或被调度).
- 与 §6 命题 6.2 呼应: 死循环进程能被 `Ctrl-C` 终止, 靠的是内核的中断/信号机制, 不是进程配合.

### 21.7 `process_terminate_2.c`: 子进程退出, 父进程死循环 — 僵尸

```c
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/types.h>
#include <sys/wait.h>

int main() {

    // Fork the process
    pid_t pid = fork();

    if (pid == 0) {
        exit(-1);
    }

    while (1) {}

    return 0;
}
```

**行为**: 子进程 `exit(-1)` 后立即终止; 父进程进入死循环, **从不 `wait`**.

**后果**: 子进程的退出状态没有被父进程取走, 内核保留它的 **PCB** 与退出状态, 该进程处于 **僵尸 (zombie)** 状态 (`Z`). 因为父进程永不退出, 僵尸一直存在.

**定义 21.1 (僵尸进程 (zombie process))**: 已终止但父进程尚未 `wait` 的进程; 用户态资源已释放, 但 PCB 与退出状态保留.

**验证**: 在另一个终端用 `ps -o pid,ppid,stat,command` 可以看到 `Z` 状态; 父进程被 `kill` 后, 僵尸被 `init`/`systemd` 收养并回收.

**考点**: 「子进程先退出, 父进程后 `wait`」是正常路径; 「父进程不 `wait`」才产生僵尸. 若父进程先退出, 子进程成为 **孤儿 (orphan)**, 被 `init` 收养 — 两者不要混淆.

### 21.8 `signal_handler_1.c`: 捕获 `SIGSEGV` 后返回 — 会无限重试

```c
#include <stdio.h>
#include <signal.h>
#include <setjmp.h>

void handle_segv(int sig) {
    printf("Caught SIGSEGV: %d, but I don't want to die T_T\n", sig);
    return;
}

int main() {
    signal(SIGSEGV, handle_segv); // Quick signal registration

    printf("I am going to trigger SIGSEV\n");
    int *ptr = NULL;
    *ptr = 42; // Trigger SIGSEGV

    return 0;
}
```

**`signal` 的语义**: `signal(SIGSEGV, handler)` 注册处理函数; 信号到达时内核从用户态「插入」一次对 `handler` 的调用, 处理完再返回被打断的位置.

**逐步分析**:

1. 注册 `handle_segv`.
2. 向地址 0 写 42, 触发保护异常, 内核投递 `SIGSEGV`.
3. `handle_segv` 打印一行, 然后 `return`.
4. 返回后, CPU **重新执行那条引发异常的指令** (`*ptr = 42`).
5. 地址 0 仍然不可写, 于是**再次**触发 `SIGSEGV`, 回到第 3 步.

**实测**: 程序在 1 秒内打印了约 38 万行 `Caught SIGSEGV: 11, ...`, 不是「打印一次然后继续」.

#### 命题 21.2 (自拟) — 处理函数从故障指令返回会导致无限重试

- **假设**: 同步异常 (如缺页, 保护错误) 由当前指令触发; 处理函数返回时不修改引发异常的地址映射.
- **结论**: 返回后同一条指令再次执行, 再次触发同一异常, 形成无限循环.
- **证明**: 异常发生时, 硬件保存的返回地址是**引发异常的那条指令** (而不是下一条), 因为该指令没有完成, 必须重试. 处理函数只返回, 不修复映射, 则重试条件不变, 异常必然再次发生. 因此循环. $\blacksquare$
- **对比**: 系统调用 trap 保存的返回地址是**下一条**指令 (调用已完成), 所以返回后继续; 页缺失 (page fault) 的返回地址是本条指令, 处理函数必须把页换入后返回, 重试才会成功 — 这正是 Lec13 的机制.
- **推论**: 「捕获信号」不等于「修复错误」; 对 `SIGSEGV` 要么修复映射, 要么跳走 (见 21.9), 要么终止.

### 21.9 `signal_handler_2.c`: 用 `siglongjmp` 跳出故障指令

```c
#include <stdio.h>
#include <signal.h>
#include <setjmp.h>

static sigjmp_buf env;

void handle_segv(int sig) {
    printf("Caught SIGSEGV: %d, but I don't want to die T_T\n", sig);
    siglongjmp(env, 1); // Jump directly out of the faulting instruction
    return;
}

int main() {
    signal(SIGSEGV, handle_segv); // Quick signal registration

    if (sigsetjmp(env, 1) == 0) {
        printf("I am going to trigger SIGSEV\n");
        int *ptr = NULL;
        *ptr = 42; // Trigger SIGSEGV
    } else {
        printf("Recovered safely!\n");
    }

    printf("Program finished normally.\n");
    return 0;
}
```

**机制**:

- `sigsetjmp(env, 1)` 保存当前执行上下文 (寄存器, 栈指针, 信号掩码), 首次返回 0.
- 故障发生时, `handle_segv` 调用 `siglongjmp(env, 1)`, 直接恢复上下文并让 `sigsetjmp` 「返回 1」.
- 于是 `if` 走 `else` 分支, 从故障点**跳出**, 不再重试那条指令.

**实测输出**:

```text
I am going to trigger SIGSEV
Caught SIGSEGV: 11, but I don't want to die T_T
Recovered safely!
Program finished normally.
```

**要点与风险**:

1. `sigsetjmp`/`siglongjmp` 是**非局部跳转 (non-local jump)**; 它跳过中间栈帧, 不会执行这些帧里的清理代码 (如 `fclose`, `free`), 可能泄漏资源.
2. 在信号处理函数里调用 `printf` 严格来说**不是 async-signal-safe**; 生产代码应只调用 `write` 等安全函数.
3. 这段代码「恢复」的只是控制流, 地址 0 仍然不可写; 它没有修复问题, 只是绕开.

#### 命题 21.3 (自拟) — `SIGKILL` 与 `SIGSTOP` 不可捕获

- **假设**: 用户想用 `signal`/`sigaction` 给 `SIGKILL` (9) 或 `SIGSTOP` (19) 注册处理函数.
- **结论**: 注册会失败 (返回错误), 这两个信号也不能被忽略或阻塞.
- **证明**: POSIX 规定这两个信号的默认动作不能被改变, 因为它们是管理员/内核终止或暂停进程的最后手段; 若可捕获, 进程就能「赖着不死」, 破坏资源管理. 实现上 `sigaction` 对它们返回 `EINVAL`. $\blacksquare$
- **用处**: `process_terminate_1.c` 的死循环只能用 `SIGKILL` 或 `SIGINT` 终止; 若进程捕获了 `SIGINT`, 就只剩 `SIGKILL`.

### 21.10 九个示例的对照

| 文件 | 演示的概念 | 对应 slides | 关键接口 |
|---|---|---|---|
| `null_dereference.c` | 非法访存 $\to$ `SIGSEGV` | p.16 (可靠性), p.20 (保护) | 指针, MMU |
| `process_create_1.c` | `fork` 复制地址空间 | p.8 (进程) | `fork`, `waitpid` |
| `process_create_2.c` | `pid` 区分父子 | p.8, p.9 | `fork` |
| `process_create_3.c` | `fork` + `exec` | p.5 (控制执行) | `fork`, `execvp`, `waitpid` |
| `process_terminate_1.c` | 阻塞等待 / 死循环 | p.9 (夺回 CPU) | `waitpid`, 信号 |
| `process_terminate_2.c` | 僵尸 | p.8 (终止与回收) | `exit`, `waitpid` |
| `signal_handler_1.c` | 同步异常重试 | p.21 (trap) | `signal` |
| `signal_handler_2.c` | 非局部跳转恢复 | p.21 | `sigsetjmp`/`siglongjmp` |
| `Makefile` | 批量编译 | — | `gcc`, make |

---

## 22. 常见错误

1. **把 shell 当内核**: shell 是用户态程序, 靠系统调用请内核做事 (命题 11.1).
2. **认为「模式切换 = 上下文切换」**: 系统调用只换特权级, 不一定换进程 (命题 12.2).
3. **认为微内核「没有内核」**: 微内核仍有最小内核 (IPC, 调度, 地址空间), 只是把其他功能移到用户态.
4. **认为分层一定比单体好**: 分层增加跨层延迟 (命题 15.2), 且调用受限; 它换的是可调试性.
5. **把模块化等同于微内核**: 模块化仍是单体内核 (同一特权域), 只是有接口与动态加载 (命题 18.3).
6. **认为 `fork` 后变量共享**: `fork` 复制地址空间, 父子变量独立 (21.3).
7. **忘了 `exec` 成功不返回**: `exec` 之后的代码只在失败时执行 (21.5).
8. **不 `wait` 导致僵尸**: 子进程先退出而父进程不 `wait`, 会留下 zombie (21.7).
9. **以为捕获 `SIGSEGV` 就修好了**: 处理函数返回会重试故障指令 (命题 21.2); 必须修复映射或跳走.
10. **把 `SIGKILL` 当可捕获**: 它不可捕获, 不可忽略, 不可阻塞 (命题 21.3).

---

## 23. 自检清单

- [ ] 能用一句话说出 OS 的两大功能, 并各举两个具体服务.
- [ ] 能把 p.6 的四条核心服务映射到 ILO2a–2d 与具体讲次.
- [ ] 能复述 p.7 的 crux, 并用「机制/策略/硬件支持」三要素拆解一个服务.
- [ ] 能列出进程管理的五个问题, 并说出各自的机制 (PCB, 系统调用, 时间片, 定时器, 调度器).
- [ ] 能解释冯·诺依曼模型为什么使内存成为第二资源约束, 并算一个 overcommit 的例子.
- [ ] 能用工整的交错表证明「未同步的读-改-写会丢失更新」.
- [ ] 能说出文件系统的三个责任 (持久设备, 实现, I/O 代价) 与「按名访问需要持久索引」的理由.
- [ ] 能区分内核态/用户态, 说明双模式为什么是保护的必要条件, 并解释系统调用与普通函数调用的四点差别 (trap / return-from-trap).
- [ ] 能用「特权级 + 调用约束」两维度比较单体, 分层, 微内核, 模块化, 并各给一个代价.
- [ ] 能画出 `fork` + `exec` + `wait` 的流程, 预测 `process_create_1/2/3` 的输出, 并解释 `SIGSEGV` 处理函数返回后为什么会无限重试 (以及 `siglongjmp` 如何绕开).
