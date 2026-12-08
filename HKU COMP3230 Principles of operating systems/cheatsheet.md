# COMP3230 Cheatsheet

> 词条/概念速查; 对话中学到的内容会增量追加.
> 约定: **定义** 写清设定与含义; 若有命题式结论则写 **假设** + **结论**; 证明/细节见对应讲义. 本课多为机制与约定而非数学定理, 仍须标明「在什么设定下指什么」.
> 命名: 优先讲义/OSTEP 用语; 须附英文全称; 自行整理的概括名须标 `(自拟)`.
> 勾选: 每条顶层词条前的 `- [ ]` 用于标记是否已手写整理入 HandCS, 或已决定省略; `[x]` = 已处理.

---

## 考场手册索引 (Final 2026)

> 开卷考场**优先翻 `Final/` 手册** (每讲 §0 一页速查); 本文件保留为**全量词条库**, 供查定义/假设/结论.
> 入口: [00 总速查](Final/00%20总速查.md) (索引 + 公式墙 + 模板) · [01 术语总表](Final/01%20术语总表.md) · [02 题型模板](Final/02%20题型模板与真题映射.md) · [03 T-F 题库](Final/03%20T-F%20判断题库.md) · [04 全课辨析](Final/04%20全课辨析.md).
> 逐讲手册: `Final/Lec01 …` – `Final/Lec15 …`, `Final/Guest01/02 …` (共 17 份).

## 课程组织

- [ ] **Assessment** / **评分构成**:
    + **含义**: Labs 4% + PS 18% + PA 28% + Final 50%; Final 为 open-book, 无 midterm
    + **注**: 开卷仍考 mechanism/policy 理解, 不能只靠翻书

- [ ] **Slip days** / **宽限日**:
    + **设定**: 适用于 PS / PA 迟交
    + **含义**: 全学期共 5 天额度; 单次作业最多额外 +3 天; 超额后每天扣该作业分的 20%

- [ ] **OSTEP**:
    + **含义**: *Operating Systems: Three Easy Pieces* (Remzi & Andrea Arpaci-Dusseau); 本课 required online textbook
    + **注**: 课堂 slides 与 OSTEP 章节互补 (如 slides 偏架构分类, Ch.2 偏虚拟化直觉)

- [ ] **PA / PS**:
    + **含义**: PA = Programming Assignment (编程作业); PS = Problem Set (书面题集)
    + **注**: 评分权重不同 (见 Assessment); 迟交规则共用 slip days

---

## 名词

- [ ] **Mechanism vs policy** / **机制 vs 策略**:
    + **设定**: 讨论 OS 如何支撑某类服务 (调度, 内存分配, 保护等)
    + **定义**: mechanism = 系统「能做什么 / 用什么原语做」; policy = 「如何选择 / 如何分配」(在机制之上做决策)
    + **注**: 好设计常把二者分离, 以便换策略而不改底层机制

- [ ] **Kernel / User mode** / **内核态 / 用户态**:
    + **设定**: CPU 提供至少两级特权 (privilege / supervisor vs user)
    + **定义**:
        + **内核态 (kernel mode)**: 执行内核代码时; 可执行机器上任意指令, 可直接访硬件与受保护资源
        + **用户态 (user mode)**: 执行应用代码时; 仅允许非特权指令子集; 非法特权操作会 trap
    + **注**: 系统调用经 trap 升到内核态, 再经 return-from-trap 降回用户态 (见 Trap)

- [ ] **System call** / **系统调用**:
    + **设定**: 用户进程需要 OS 提供的服务 (I/O, 进程控制, 文件等), 且自身处于用户态
    + **定义**: 应用向 OS 请求服务的受控接口 (API); 全体系统调用构成该 OS 对应用暴露的服务面
    + **注**: 与普通过程调用不同: 须经 trap 进入内核, 由内核校验并执行, 再 return-from-trap

- [ ] **OS architectures** / **操作系统架构**:
    + **设定**: 如何组织内核代码与特权边界
    + **含义** (四类常见):
        + **Monolithic (单体)**: 多数服务在内核态同一大地址空间; 效率高, 改动牵连大, 一处错易拖垮内核
        + **Layered (分层)**: 按层组织, 下层为上层提供服务; 利于信息隐藏与替换, 层间调用可能增开销
        + **Microkernel (微内核)**: 内核态只留极少核心 (如 IPC, 基本调度); 其余以用户态 server 经消息传递协作; 更安全可扩展, 常因 IPC 有性能代价
        + **Modular (模块化)**: 现代常见形态 — 仍以单体为底, 但以动态可加载 **kernel modules** 扩展; 模块有受保护接口
    + **注**: Linux / 传统 Unix 等多为「单体 + 模块」; 勿把 modular 与纯 microkernel 混为一谈

- [ ] **Process** / **进程**:
    + **设定**: 多道程序 / 分时系统中, OS 把「正在执行的程序」作为调度与资源分配单位
    + **定义**: 执行中的程序实例; 至少包含私有 **地址空间** (典型 Text / Data / Heap / Stack) + 所占资源 (打开文件, 设备等) + **执行状态** (寄存器含 PC, 栈指针; 以及进程状态标志)
    + **注**: Program 是磁盘上的「死」映像; Process 是运行时的「活」实例. 同一程序可对应多个进程. OSTEP 称其 **机器状态 (machine state)** = 地址空间 + 寄存器 + I/O 信息
    + **来源**: slides `Lec04 process abstraction`; OSTEP Ch.4 `OSTEP 4 process`

- [ ] **Time sharing / Space sharing** / **时间共享 / 空间共享**:
    + **设定**: 物理资源少, 要给多使用者「私有」幻觉
    + **定义**:
        + **Time sharing**: 同一资源在时间上轮流占用 (典型: 单核 CPU 多进程)
        + **Space sharing**: 资源在空间上切开分给不同使用者 (典型: 磁盘块分给文件)
    + **结论**: CPU 虚拟化主靠 time sharing + context switch; 勿把「同时看起来在跑」说成 space sharing
    + **来源**: OSTEP Ch.4 TIP

- [ ] **fork 后值独立 vs 虚拟地址可相同** `(自拟)`:
    + **设定**: `fork` 后父子各有变量副本; 2023 Final Q1e
    + **假设**: `fork` 前有 `a = A`; 之后父改 `a`, 子另改或不改
    + **结论**: **值** 独立 (各写各的物理页副本); **打印 `&a` 的虚拟地址可以相同** (`fork` 不改 VA 布局). 勿答「地址也必须不同」
    + **来源**: OSTEP Ch.5; `OSTEP 5 process api` §2

- [ ] **PCB** / **进程控制块** (Process Control Block / process descriptor):
    + **设定**: OS 要管理多个进程
    + **定义**: 内核为每个进程维护的数据结构, 保存管理与切换所需信息. 典型字段含: PID, 父 PID, PC 与通用寄存器上下文, 进程状态, 调度信息 (优先级等), 内存管理信息, 打开文件 / I/O, 信号相关指针等
    + **注**: 进程表 (process table) 常存指向各 PCB 的指针; ready/blocked 等列表链的是 PCB

- [ ] **Process states** / **进程状态**:
    + **设定**: 进程生命周期中, OS 用状态标志刻画「当前在做什么」
    + **定义** (课堂常用五态 + zombie 语义):
        + **new**: 正在创建, 尚未可调度
        + **ready**: 可运行, 等待获得 CPU
        + **running**: 正在 CPU 上执行
        + **blocked** (waiting): 等待某事件 (I/O, 锁, `wait` 等), 暂不能跑
        + **terminated** (含 **zombie**): 已结束执行, 但可能尚未完全清理 (见 Zombie)
    + **注**: 典型转换: new → ready ⇄ running; running → blocked → ready; running → terminated. Suspend 与 Blocked 不同: suspend 常指被显式挂起/换出, 未必在等同一类事件

- [ ] **fork / exec / wait**:
    + **设定**: Unix/Linux 进程创建与同步 API (用户态经系统调用进入内核)
    + **定义**:
        + **`fork()`**: 复制调用进程, 创建几乎相同的子进程 (独立地址空间副本 + 继承部分资源); 父子从 `fork` 返回处继续, 靠返回值区分 (子为 0, 父为子 PID)
        + **`exec` 族**: 用新程序映像 **替换** 当前进程的地址空间与执行映像; PID 不变, 不创建新进程; **成功则不返回**
        + **`wait` / `waitpid` 等**: 父进程等待子进程结束 (或状态变化), 取 exit status 等, 并让内核清除对应 zombie
    + **结论**: 拆开 `fork`/`exec` 的收益: shell 可在二者之间改 fd → 重定向 / 管道, 且不必改被运行程序
    + **注 (易混)**: `fork` = 造新进程 (复制); `exec` = 同 PID 换程序; Windows `CreateProcess` 大致相当于 `fork`+`exec` 合一. 只 `fork` 不 `exec` 会跑同一段代码的两个副本; 只 `exec` 不 `fork` 则当前进程被替换掉
    + **来源**: OSTEP Ch.5 `OSTEP 5 process api`

- [ ] **Zombie** / **僵尸进程**:
    + **设定**: Unix; 子进程已调用 `exit` (或异常终止), 父进程尚未 `wait*`
    + **定义**: 处于 terminated 的进程: 用户态映像与多数资源已释放, 但 **PCB (及 exit status 等摘要) 仍保留**, 供父进程日后取得
    + **注 (易混)**: zombie ≠ 仍在跑的「死循环进程」; 也 ≠ orphan (父先死, 子被 init/ systemd 收养). 父 `wait*` 后内核才彻底删掉该 PCB; 大量未 wait 的子进程会占满进程表项

- [ ] **Signal** / **信号**:
    + **设定**: Unix 进程间 / 内核向进程通知事件
    + **定义**: 软件中断式通知机制. 进程可对多数信号选择: 默认动作 / 忽略 / 捕获 (注册 signal handler); 也可用 mask 暂时阻塞投递
    + **分类**:
        + **同步 (synchronous)**: 由当前指令直接触发 (如非法访存 → `SIGSEGV`, 除零), OS 立即投递给该进程
        + **异步 (asynchronous)**: 由外部事件产生, 相对目标进程到达时刻不可预测 (如 timer, 他进程 `kill()`)
    + **假设 / 例外**: `SIGKILL` 与 `SIGSTOP` **不可** 被捕获, 阻塞或忽略
    + **注**: `fork` 后子进程继承 handler 设置; 随后 `exec` 会把曾自定义的 handler **重置为默认**

- [ ] **Virtualization (OSTEP)** / **虚拟化**:
    + **设定**: OSTEP 对 OS 角色的核心叙事; 物理资源有限且共享
    + **含义**: OS 把物理 CPU / 内存等变成每个进程看来「易用、私有」的虚拟形态. 书中把 OS 说成: 虚拟机 + 系统调用库 + 资源管理器 (三者同一对象的不同侧面)
    + **注**: 此处 virtualization 指 OS 对资源的抽象, 不特指硬件虚拟机监视器 (hypervisor); 后者可作分层架构的例子

- [ ] **Three Easy Pieces** / **三大主题**:
    + **设定**: OSTEP 全书组织
    + **含义**: (1) **Virtualization** — CPU 与 memory 的虚拟化; (2) **Concurrency** — 交错执行下的正确性; (3) **Persistence** — 设备与文件系统上的持久存储
    + **注**: 与课堂「进程/内存/并发/文件」四大职能叙述对应, 用词略不同但主题重合

- [ ] **Trap / return-from-trap**:
    + **设定**: 需从用户态进入内核处理 (系统调用, 异常, 部分中断路径)
    + **定义**:
        + **trap**: 特殊指令/事件使硬件保存用户上下文, 转入预设 **trap handler**, 并提升到内核态
        + **return-from-trap**: 内核处理完毕后恢复用户上下文, 降回用户态, 从中断点附近继续
    + **注 (易混)**: trap 常强调 **同步** 陷入 (由当前指令引发, 含 syscall); interrupt 常强调 **异步** 外部事件. 二者都可能经类似「进内核 → 处理 → 返回」路径, 课堂把 syscall 路径概括为 trap / return-from-trap

- [ ] **Limited Direct Execution (LDE)** / **受限直接执行**:
    + **设定**: OS 要在「让用户程序高速跑在 CPU 上」与「仍能控制/保护」之间折中
    + **定义**: 多数时间让用户代码 **直接** 在 CPU 上执行 (无解释器逐条翻译); 仅在特权操作 / 需 OS 介入时经 trap 进入内核
    + **结论**: 性能接近裸机运行, 控制靠硬件特权 + 系统调用边界实现
    + **来源**: OSTEP Ch.6; `OSTEP 6 limited direct execution-…讲义.md`

- [ ] **Protected Control Transfer** / **受保护的控制转移**:
    + **设定**: 用户程序不能随意跳进内核任意地址
    + **定义**: 硬件提供 user/kernel 模式, trap / return-from-trap, 以及由 OS 在 boot 时装好的 **trap table** (用户只能按 syscall 号请求服务)
    + **结论**: syscall 像过程调用是因为库内藏 trap; 跳转目标由硬件+trap table 决定, 非用户指定地址

- [ ] **Trap table** / **陷阱表**:
    + **设定**: trap / 中断发生时硬件须知道跑哪段内核代码
    + **定义**: boot 时 OS 用特权指令登记各 handler 入口; 硬件记住直至重启; 用户态不可改
    + **结论**: 与中断向量表同类思想; 是 LDE 协议的启动阶段

- [ ] **两类寄存器保存 (LDE context switch)** `(自拟)`:
    + **设定**: timer/syscall 后若调度器决定换进程
    + **定义**: (1) **硬件** 把用户寄存器压到当前进程 **内核栈**; (2) **OS 软件** (`swtch`) 把内核寄存器写入 **进程结构体**, 再装入目标进程并切换内核栈
    + **结论**: return-from-trap 最终恢复的是 **目标进程** 内核栈上的用户寄存器

- [ ] **Resume after trap: same vs next instruction** `(自拟)` / **trap 后重做本条 vs 下一条**:
    + **设定**: Final 易考「从哪条指令继续」
    + **定义**:
        + **重做同一条**: TLB miss, 可处理的 page fault (指令尚未成功完成)
        + **返回下一条**: syscall 完成, timer interrupt (当前指令通常已做完)
        + **不重做**: 除零等不可恢复 → 常杀进程
    + **结论**: 与 fault vs trap 分类一致; 见 `OSTEP 6 limited direct execution-…讲义.md` §8

- [ ] **Context switch vs Mode switch** / **上下文切换 vs 模式切换**:
    + **设定**: 同一 CPU 上多进程 / 用户态与内核态切换
    + **定义**:
        + **Mode switch**: 同一进程内用户态 ⇄ 内核态 (trap / return-from-trap); 不必换进程
        + **Context switch**: OS 把 CPU 从一进程交给另一进程; 保存/恢复寄存器与 PCB 等上下文, 通常伴随地址空间切换
    + **结论**: 每次 context switch 往往含 mode switch; 反之 mode switch (如 syscall) **不必** 换进程

- [ ] **Timer interrupt** / **时钟中断**:
    + **设定**: 分时 / 抢占式调度; 用户进程可能长时间不主动让出 CPU
    + **定义**: 硬件定时器周期性发中断, 强制进入内核, 使调度器有机会切换进程
    + **结论**: 是 OS **主动夺回** CPU 的关键机制 (相对协作式等「等 syscall」被动让出); 纯用户态死循环时必须依赖它


- [ ] **Interrupt vector** / **中断向量**:
    + **设定**: CPU 收到中断/异常后需找到对应处理例程
    + **定义**: 按中断号索引的表 (或等价结构), 存放各 handler 入口地址; 硬件据此跳转
    + **结论**: 不同中断类型 (timer, 设备, 异常等) 经向量表分发到不同内核处理路径

---

## Processor Scheduling (Lec06)

- [ ] **Turnaround / Waiting / Response time** / **周转 / 等待 / 响应时间**:
    + **设定**: 评估 CPU 调度策略
    + **定义**:
        + **Turnaround**: $T_{\mathrm{completion}}-T_{\mathrm{arrival}}$
        + **Waiting**: 在 ready 队列等待的时间
        + **Response**: $T_{\mathrm{firstrun}}-T_{\mathrm{arrival}}$ (交互关键)
    + **注**: 吞吐 = 单位时间完成作业数; 公平含防饿死. 来源: `Lec06 scheduling` §3

- [ ] **FIFO / FCFS** / **先来先服务 (First-In-First-Out / First Come First Served)**:
    + **假设**: 非抢占; 按到达顺序
    + **结论**: 实现简单公平; 长作业在前导致护航 (convoy), 交互差
    + **来源**: 讲义 §7; OSTEP Ch.7

- [ ] **SJF** / **最短作业优先 (Shortest Job First)**:
    + **假设**: 非抢占; CPU burst 已知; 选最短就绪作业
    + **结论**: 同时到达时平均周转优于 FIFO (交换论证最优直觉); 长作业可能饿死; 不知长度时无法直接用
    + **来源**: 讲义 §8

- [ ] **HRRN** / **最高响应比优先 (Highest Response Ratio Next)**:
    + **假设**: 非抢占; $\mathrm{priority}=(W+S)/S$
    + **结论**: 兼顾短作业与老化防饿死
    + **来源**: 讲义 §9

- [ ] **STCF / PSJF** / **最短完成时间优先 (Shortest Time-to-Completion First)**:
    + **假设**: 抢占; 按剩余时间选
    + **结论**: 周转优于非抢占 SJF (可打断长作业); 响应未必好; 切换更多
    + **来源**: 讲义 §10

- [ ] **Round Robin (RR)** / **时间片轮转**:
    + **假设**: 抢占; 量子 $q$; ready 队列轮转
    + **结论**: 响应好; 周转常差; $q$ 过大→FIFO, 过小→切换开销主导
    + **来源**: 讲义 §11

- [ ] **MLFQ** / **多级反馈队列 (Multi-Level Feedback Queue)**:
    + **假设**: 多层优先级队列; 同层 RR; 动态优先级
    + **规则要点**: 新作业进顶层; 累计 allotment 用尽降级; 周期 boost 防饿死; 下层可更长 quantum
    + **结论**: 近似「不知长度的 SJF + 好响应」; 须防 gaming 与配参 (voo-doo constants)
    + **来源**: 讲义 §14; OSTEP Ch.8

- [ ] **Lottery Scheduling** / **彩票调度**:
    + **假设**: 票数表示份额; 每片随机抽赢家
    + **结论**: 长期按比例分享 CPU (概率意义); 实现简单; 短窗有偏差. 相关: ticket transfer/currency/inflation; Stride 为确定性替代
    + **来源**: 讲义 §15; OSTEP Ch.9

- [ ] **Cache affinity vs single-queue MP** `(自拟)` / **多核单队列问题**:
    + **假设**: 多核共享一个 ready 队列
    + **结论**: 锁争用差扩展; 作业跨核破坏缓存亲和. 对策: 每核队列 + work stealing
    + **来源**: 讲义 §16

---

## Threads & Concurrency Intro (Lec07)

- [ ] **Thread** / **线程**:
    + **设定**: 多线程进程内
    + **定义**: 可独立调度的执行序列; 私有 PC/寄存器/栈/TCB; 共享进程地址空间与多数进程级资源
    + **注**: 亦称轻量进程 (LWP); Linux 上常经 `clone` 实现
    + **来源**: `Lec07 thread concept`

- [ ] **Race condition** / **竞态条件**:
    + **假设**: 多线程并发访问并修改共享数据且无充分同步
    + **结论**: 结果依赖交错次序 → 非确定性; 典型如非原子 `x++` 丢更新
    + **来源**: 讲义 §5; OSTEP Ch.26

- [ ] **Critical section & Mutual exclusion** / **临界区与互斥**:
    + **设定**: 保护共享数据的代码块
    + **定义**: CS 内同一时刻至多一线程; 互斥 = 加锁串行化访问
    + **注**: 复杂 CS 需要锁等原语, 仅单次原子指令不够
    + **来源**: 讲义 §6–7

- [ ] **Pthread create/join/exit** / **POSIX 线程基本 API**:
    + **设定**: IEEE 1003.1c Pthreads
    + **定义**: `pthread_create` 建线程; `pthread_join` 等待结束; `pthread_exit` 终止自身 (不关进程级打开文件)
    + **来源**: 讲义 §4; OSTEP Ch.27

---

## Synchronization (Lec08)

- [ ] **Lock / Mutex** / **锁 / 互斥锁 (mutual exclusion)**:
    + **设定**: 多线程进入临界区前需互斥
    + **定义**: 锁有两种状态 available / held; `acquire` 获锁进入 CS, 不可得则阻塞或自旋; `unlock` 释放并唤醒一个等待者
    + **来源**: 讲义 §1; OSTEP Ch.28

- [ ] **Disabling interrupts** / **关中断**:
    + **设定**: 单核, 内核特权态
    + **结论**: CS 内关中断可防抢占; **多核无效** (他核线程仍可进 CS); 用户态不应使用
    + **来源**: 讲义 §2.1

- [ ] **Test-and-Set** / **测试并设置 (atomic instruction)**:
    + **定义**: 原子地「读旧值 + 写新值 + 返回旧值」; 可构造自旋锁 `while (TestAndSet(&flag,1)==1);`
    + **来源**: 讲义 §2.2, §3.1

- [ ] **Compare-and-Swap (CAS)** / **比较并交换 (atomic instruction)**:
    + **定义**: 仅当变量当前值 == expected 才更新为 new, 整条原子; Intel `CMPXCHG`; 可构造自旋锁 `while (CAS(&flag,0,1));`
    + **来源**: 讲义 §2.2, §3.2

- [ ] **Spin-lock / Busy waiting** / **自旋锁 / 忙等**:
    + **假设**: 多核共享内存; 用原子指令实现
    + **结论**: 等待时空转 `while` 循环, **浪费 CPU**; **无公平保证** (可能饥饿); 单核上自旋会死锁
    + **来源**: 讲义 §3.3

- [ ] **Pthread mutex** / **POSIX 互斥锁**:
    + **设定**: `pthread_mutex_t`; `PTHREAD_MUTEX_INITIALIZER` 静态初始化
    + **定义**: `pthread_mutex_lock` 获锁, 不可用时线程转 **blocked** (不占 CPU); `unlock` 唤醒一个; `destroy` 销毁
    + **来源**: 讲义 §4

- [ ] **Condition Variable (CV)** / **条件变量**:
    + **设定**: 等待某条件/事件成立, 不浪费 CPU
    + **定义**: 内部有等待队列; `pthread_cond_wait(&cond,&mutex)` 原子地释放 mutex + 入队 + 阻塞, 醒来后重新获 mutex 返回; `signal` 唤醒一个, `broadcast` 唤醒全部
    + **注 (Mesa 语义)**: 醒来后条件不一定仍成立, 须用 `while` 重新检查 (非 `if`)
    + **来源**: 讲义 §5; OSTEP Ch.30

- [ ] **Semaphore** / **信号量**:
    + **设定**: 含受保护整数变量, 仅经 `sem_wait`/`sem_post` 两条原子操作访问
    + **定义**: `sem_wait` (P/down) 减 1, <0 则入队阻塞; `sem_post` (V/up) 加 1, 有等待者则唤醒一个
    + **分类**: **binary** (0/1, 当互斥锁); **counting** (初值=资源池大小, 管多同类资源)
    + **来源**: 讲义 §7; OSTEP Ch.31

- [ ] **Producer-Consumer / Bounded Buffer** / **生产者-消费者 / 有界缓冲**:
    + **设定**: 有限缓冲池, 多生产者多消费者共享; 满→生产者等, 空→消费者等; 互斥 + FIFO
    + **CV 解法**: `while(count==MAX) cond_wait(notFULL,mv)` / `while(count==0) cond_wait(notEMPTY,mv)`; 用 `while` 非 `if` (Mesa)
    + **信号量解法**: `empty`(MAX) / `full`(0) / `mutex`(1); **先 wait 资源信号量, 再 wait mutex** (否则死锁)
    + **来源**: 讲义 §6, §7.4; 2023 Final Q5

- [ ] **Readers-Writers** / **读者-写者**:
    + **设定**: 读者并发读, 写者独占写, 至多一个写者
    + **解法**: `readcount` + `readMutex`(保护计数) + `semMutex`(保护数据); 第一个读者 `P(semMutex)`, 最后一个读者 `V(semMutex)`
    + **注**: 此解法偏向读者, 写者可能饥饿
    + **来源**: 讲义 §8

- [ ] **Order synchronization via semaphore** / **顺序同步 (自拟)**:
    + **设定**: 约束线程间执行顺序 (A 等 B/C 完成后再继续)
    + **方法**: 信号量初始化为 0; 完成方 `post`, 等待方 `wait` (等几次就 wait 几次)
    + **来源**: 讲义 §9

- [ ] **sem_wait 顺序错用 → 死锁** `(自拟)`:
    + **设定**: 生产者-消费者信号量解法
    + **假设**: 缓冲池满 (`empty=0`); Producer 先 `sem_wait(&mutex)` 再 `sem_wait(&empty)`
    + **结论**: Producer 持 mutex 等 empty 阻塞; Consumer 等 mutex 阻塞 → **循环等待 → 死锁**
    + **正确顺序**: 先 wait 资源信号量 (`empty`/`full`), 再 wait `mutex`
    + **来源**: 讲义 §11; Lec09 死锁四条件伏笔

- [ ] **Zemaphore** / **Zemaphore (用锁+CV 实现的信号量)**:
    + **设定**: 用一把锁 + 一个 CV + 一个 `value` 状态变量实现信号量
    + **定义**: `Zem_wait`: `lock; while(value<=0) cond_wait; value--; unlock`; `Zem_post`: `lock; value++; cond_signal; unlock`
    + **注**: 与 Dijkstra 原版差异 — `value` 不低于 0 (不靠负值记等待者数), 与 Linux 实现一致
    + **来源**: OSTEP Ch.31 §8

- [ ] **Thread throttling via semaphore** / **线程节流 (自拟)**:
    + **设定**: 限制同时进入某区域 (如内存密集区) 的线程数, 防止资源超用 (thrash)
    + **方法**: 信号量初值 = 最大并发数; 进入区 `sem_wait`, 出区 `sem_post`
    + **来源**: OSTEP Ch.31 §7

- [ ] **Atomicity violation** / **原子性违反**:
    + **定义**: 一段代码本应原子执行 (如「检查非 NULL + 使用指针」), 但执行时未强制原子 → 中间可被插入他线程修改 → 崩溃/竞态
    + **修复**: 加锁包住「检查 + 使用」整个区域
    + **来源**: OSTEP Ch.32 §2.1 (Lu et al. 研究中 ~半数非死锁 bug)

- [ ] **Order violation** / **顺序违反**:
    + **定义**: 两组内存访问期望顺序 A before B, 但执行时未强制 (如子线程入口用未初始化的指针)
    + **修复**: 用条件变量 + 状态变量 (或信号量) 强制顺序: 完成方 `signal`, 等待方 `while(state) wait`
    + **来源**: OSTEP Ch.32 §2.2 (Lu et al. 研究中 ~半数非死锁 bug)

- [ ] **trylock + livelock** / **trylock 与活锁**:
    + **设定**: 破坏「不可抢占」条件 — 用 `pthread_mutex_trylock` 试获, 失败则释放已有锁重试
    + **定义**: `trylock` 成功返回 0, 失败返回错误码 (不阻塞); 失败时 `unlock` 已持锁, `goto top` 重试
    + **活锁 (livelock)**: 两线程可能反复同时失败重试, 都在跑但无进展; 缓解: 重试前加随机延迟
    + **来源**: OSTEP Ch.32 §3.3

- [ ] **Lock-free CAS list insert** / **无锁 CAS 链表头插 (自拟)**:
    + **设定**: 用 CAS 实现无锁链表头插, 避免互斥锁
    + **方法**: `do { n->next = head; } while (CAS(&head, n->next, n) == 0);` — CAS 失败说明期间 head 被改, 用新 head 重试
    + **注**: 无锁 → 无死锁 (但仍可能活锁); 删除/查找的无锁实现复杂, 通用性受限
    + **来源**: OSTEP Ch.32 §3.3

---

## Deadlock (Lec09)

- [ ] **Deadlock** / **死锁**:
    + **定义**: 一组线程各持资源并互相等待对方资源, 全体阻塞, 系统停摆
    + **来源**: 讲义 §1; OSTEP Ch.32

- [ ] **Four necessary conditions for deadlock** / **死锁四必要条件**:
    + **假设**: 死锁发生当且仅当四条同时成立
    + **结论**: (1) **互斥 (mutual exclusion)** 资源独占; (2) **持有并等待 (hold-and-wait)** 持有资源同时等额外资源; (3) **不可抢占 (no-preemption)** 资源不能被强制夺走; (4) **循环等待 (circular-wait)** 环中每个线程等下一个线程持有的资源
    + **注**: 破坏任一条 → 死锁不可能发生 (预防的依据)
    + **来源**: 讲义 §4

- [ ] **Resource-allocation graph** / **资源分配图**:
    + **定义**: 节点=线程+资源, 边=hold/wait; 有环 → 循环等待成立 → 检测死锁的依据
    + **来源**: 讲义 §4.1, §7.1

- [ ] **Deadlock prevention** / **死锁预防**:
    + **定义**: 用限制性规则破坏四条件之一, 使死锁不可能发生
    + **破坏循环等待**: 资源全序, 按递增顺序申请 (缺点: 利用率低)
    + **破坏持有并等待**: 一次性申请全部资源 (缺点: 利用率低 + 可能饥饿)
    + **破坏互斥**: 仅对可共享资源 (多数资源不支持非互斥)
    + **破坏不可抢占**: 申请新资源不可得时释放已持有资源 (缺点: 回滚开销 + 可能饥饿)
    + **来源**: 讲义 §5

- [ ] **Deadlock avoidance** / **死锁避免**:
    + **定义**: 不破坏条件; 用全局资源需求知识调度, 使死锁不发生
    + **方法**: (1) 基于调度的避免 (保守, 资源利用不足); (2) 银行家算法
    + **来源**: 讲义 §6

- [ ] **Banker's Algorithm** / **银行家算法**:
    + **假设**: 事先知道各线程最大资源需求 (max); 当前已分配 (loan); claim = max − loan; available = total − Σloan
    + **结论**: 仅当授予后状态 **安全** 才分配; 安全 = 存在一种顺序能让所有线程依次完成并归还资源
    + **安全性检查**: 试分配 → 找 claim ≤ available 的线程, 假设完成归还 loan → 重复直到全部完成 (安全) 或找不到 (不安全)
    + **弱点**: 须事先知道 max; 线程/资源数须固定; 资源变化 (设备故障) 时失效
    + **来源**: 讲义 §6.2; 2023 Final Q6

- [ ] **Detection & Recovery** / **检测与恢复**:
    + **定义**: 允许死锁偶发, 周期检查资源分配图有无环; 恢复靠终止进程
    + **恢复**: 方案1 终止所有死锁进程; 方案2 逐个终止直到环消除; 牺牲者须从头或从 checkpoint 重启
    + **来源**: 讲义 §7

- [ ] **Dining Philosophers** / **哲学家就餐**:
    + **设定**: 五人围圆桌, 五叉, 吃面需同时拿左右两叉; 设计无死锁/无饥饿/高并发的解
    + **朴素解**: 全拿左叉 → 循环等待 → 死锁; 预防: 给叉编号按序拿
    + **来源**: 讲义 §3

---

## Virtual Memory — Address Space & Translation (Lec10)

- [ ] **Address space** / **地址空间**:
    + **设定**: 进程对内存的私有视图
    + **定义**: 含 Text/Code, Data, Heap, Stack 等; 程序以为从 VA 0 起且可很大 (如 32-bit 的 4 GiB)
    + **来源**: Lec10; OSTEP Ch.13

- [ ] **Virtual address / Physical address** / **虚拟地址 / 物理地址**:
    + **定义**: 程序发出的是 VA; OS+MMU 翻译成 PA 再访问 DRAM
    + **来源**: Lec10

- [ ] **MMU** / **内存管理单元** (Memory Management Unit):
    + **定义**: 处理器中专责快速 VA→PA 的硬件
    + **来源**: Lec10

- [ ] **Dynamic relocation / Base and bounds** / **动态重定位 / 基址-界限**:
    + **假设**: 地址空间相对小, 连续放置, (教学上) 同大小
    + **结论**: $\mathrm{PA}=\mathrm{VA}+\mathrm{base}$; 越界则 exception/trap; 每 CPU 一对寄存器, 切换时保存/恢复
    + **来源**: Lec10; OSTEP Ch.15

- [ ] **Internal fragmentation** / **内部碎片**:
    + **定义**: 分到的分区未用满, 内部浪费且不能给别人; base/bounds 下栈堆之间空洞典型
    + **来源**: Lec10

- [ ] **Illegal memory access path** `(自拟)`:
    + **假设**: 用户态访存越界或违例
    + **结论**: **硬件 trap → OS handler** 处理 (常杀进程); 非静默忽略
    + **来源**: Lec10; 2023 Final Q1

- [ ] **Stack vs heap memory** / **栈内存 vs 堆内存** (OSTEP Ch.14):
    + **定义**: 栈 (automatic) 由编译器随函数调用隐式分配/释放; 堆由程序员显式 `malloc`/`free`
    + **注**: 指针变量可在栈上, 指向的对象在堆上
    + **来源**: OSTEP Ch.14 §14.1

- [ ] **`malloc` / `free` are library calls** / **`malloc`/`free` 是库调用** (OSTEP Ch.14):
    + **假设**: 用户态 C 堆分配
    + **结论**: 二者不是系统调用; 库在进程 VA 内管理堆, 必要时经 `brk`/`sbrk`/`mmap` 向 OS 要页
    + **注**: 应用勿直接调 `brk`/`sbrk`
    + **来源**: OSTEP Ch.14 §14.5

- [ ] **Common heap errors** `(自拟)` / **常见堆错误** (OSTEP Ch.14):
    + **列举**: 未分配就写; 缓冲溢出 (少留 `'\0'`); 未初始化读; 泄漏; 悬空指针; 双重释放; 非法 `free`
    + **工具**: valgrind / Purify; 能编译或碰巧跑过 ≠ 正确
    + **Aside**: 进程退出后 OS 收回全部页, 短程序漏 `free` 不永久丢系统内存, 仍是坏习惯
    + **来源**: OSTEP Ch.14 §14.4

---

## Virtual Memory — Segmentation & Paging (Lec11)

- [ ] **Segmentation** / **分段**:
    + **定义**: 按用途把 VA 空间切成段; 每段一对 base/bounds (或段表项); 只为使用中的段分配物理内存
    + **翻译**: offset 越界 → segmentation fault; VA 高位可作 segment id
    + **来源**: Lec11; OSTEP Ch.16

- [ ] **External fragmentation** / **外部碎片**:
    + **定义**: 变长分配后出现许多小空洞, 单个装不下请求但总和可能够
    + **对策**: coalescing; compaction (贵); 策略减轻但不消灭
    + **来源**: Lec11; OSTEP Ch.17

- [ ] **Free-list allocation strategies** / **空闲链表分配策略**:
    + **定义**: Best-fit (最小够用) / Worst-fit (最大块) / First-fit (从头第一个) / Next-fit (从上次位置)
    + **注**: best-fit 长期可能堆更多无用小洞; first/next 更快
    + **来源**: Lec11; OSTEP Ch.17.3

- [ ] **Paging** / **分页**:
    + **定义**: 虚页与页框等大; 任意页入任意帧 → 无外部碎片
    + **翻译**: VPN 索引页表得 PFN; $\mathrm{PA}=(\mathrm{PFN}\ll d)\mid\mathrm{offset}$
    + **来源**: Lec11; OSTEP Ch.18

- [ ] **PTE** / **页表项** (Page Table Entry):
    + **设定**: 每虚页一项
    + **定义**: 含 PFN + valid / present / dirty / reference + 保护位等
    + **来源**: Lec11

- [ ] **Page-table base register** / **页表基址寄存器**:
    + **定义**: 指向当前进程页表物理起点; context switch 时重装; 线性页表下每次访存约两次内存访问
    + **来源**: Lec11

---

## Virtual Memory — TLB & Multi-level (Lec12)

- [ ] **TLB** / **快表** (Translation Lookaside Buffer):
    + **定义**: MMU 内缓存 VPN→PFN 的相联存储器; hit 则直接拼 PA; miss 再查页表并填入
    + **注**: miss 后常 **重执行同一条指令**; 切换可用 flush 或 ASID
    + **来源**: Lec12; OSTEP Ch.19; 2023 Final Q1

- [ ] **Temporal / Spatial locality** / **时间 / 空间局部性**:
    + **定义**: 刚访问的还会再访问; 访问 $x$ 后常访问附近地址 → 小 TLB 仍高命中
    + **来源**: Lec12

- [ ] **Multi-level page table** / **多级页表**:
    + **设定**: 线性页表太大且稀疏
    + **定义**: 页表切成页大小单位; 全无效的页表页不分配; 页目录 PDE 指向有效页表页
    + **代价**: TLB miss 时每多一级多一次内存间接
    + **来源**: Lec12; OSTEP Ch.20

- [ ] **VA bit split (x86 / IA-32e)** `(自拟)`:
    + **假设**: 页大小与 PTE 大小已知, 且每级表占一页
    + **结论**: offset 位数 $=\log_2(\text{page size})$; 每级 index 位数 $=\log_2(\text{page size}/\text{PTE size})$; 32-bit 常 $10{+}10{+}12$; 48-bit VA / 8B PTE 常 $9\times4+12$
    + **来源**: Lec12; 2023 Final Q4

- [ ] **Inverted page table** / **倒排页表**:
    + **定义**: 按 PFN 索引 (项数≈物理帧数); 用哈希由 VPN 查找; 冲突拉链
    + **来源**: Lec12

- [ ] **Semaphore remembers; CV signal does not** `(自拟)`:
    + **设定**: Tut04; 完成通知可能先于 wait
    + **结论**: `sem_post` 增加计数可被后到的 `wait` 消费; 单独 `cond_signal` 若当时无等待者则 **丢失**, 须配共享状态 + `while`
    + **来源**: Tut04; Lec08; 2023 Final Q2

---

## Process Abstraction (Lec04)

> 本讲多为定义与约定; 凡「带保证」的陈述 (如 `fork` 计数) 已给假设/结论. 编号用 slides 页码 (`p.x`).

### Definitions / 定义

- [ ] **Lec04 p.5 — 进程 (process)**:
    + **定义**: **执行中的程序 (a program in execution)** — 程序在计算机上的一个**运行实例**; 可被指派到 CPU 上执行的实体; 由「指令序列的执行 + 一个执行状态 + 一组关联的系统资源」刻画的活动单元
    + **注**: 程序 (program) 本身是「无生命的东西 (a lifeless thing)」; 程序是静态的, 进程是动态的
    + **来源**: Lec04 §2

- [ ] **Lec04 p.6 — 进程抽象的四类信息 (the four pieces of process state)**:
    + **定义**: OS 代表运行中程序必须保存的四类信息: **内存 (memory)** / **使用中的资源 (resources in use)** / **执行状态 (execution state)** / **程序代码与数据 (program code and data)**
    + **注**: 「进程可访问的内存属于进程」即**隔离**; 打破它抽象就失效 (对照 base-and-bounds)
    + **来源**: Lec04 §3

- [ ] **Lec04 p.7 — 地址空间 (address space)**:
    + **定义**: 进程对自身内存的**视图**, 是一段内存位置 (地址) 的范围; 由若干**区域 (region)** 组成, 从地址 $0$ 到 $\max$
    + **四区**: **text (代码段)** 放处理器执行的代码; **data (数据段)** 放全局变量与静态变量; **heap (堆)** 放动态分配的内存; **stack (栈)** 放局部变量, 函数参数, 活动过程调用的返回值
    + **来源**: Lec04 §4

- [ ] **Lec04 p.8 — 进程状态 (process state)**:
    + **定义**: 指示进程当前活动**性质**的标志
    + **五态**: **new (新建)** 正在创建; **running (运行)** 正在某处理器上执行; **blocked (阻塞)** 等某事件 (I/O, 通信) 才能继续; **ready (就绪)** 已可运行, 等被指派处理器; **terminated (终止 / zombie)** 已执行完但尚未清理
    + **来源**: Lec04 §5

- [ ] **Lec04 p.10 — 进程控制块 (process control block, PCB)**:
    + **定义**: OS 用来维护一个进程全部管理信息的数据结构; 又称**进程描述符 (process descriptor)**
    + **字段**: PID, 当前状态, **程序计数器 (PC, 下一条指令地址)**, **寄存器上下文 (register context, 离开 running 时的寄存器快照)**, 调度信息 (优先级, 队列指针), 凭证 (credentials), 内存管理信息, 记账信息 (accounting), 指向父/子进程与已分配资源的指针
    + **实例**: Linux `struct task_struct` (`include/linux/sched.h`, 约 800 行)
    + **来源**: Lec04 §6

- [ ] **Lec04 p.12 — 进程表 (process table)**:
    + **定义**: 存放**指向各进程 PCB 的指针**的表, 便于按 ID 快速定位; Linux 组织为**哈希表 (hashed table)**
    + **注**: 进程**完全 (completely) 终止**时才从表中移除并释放全部资源; 处于 zombie 的进程仍在表里
    + **来源**: Lec04 §7

- [ ] **Lec04 p.13 — 就绪队列与阻塞队列 (ready list / blocked list)**:
    + **定义**: OS 维护的, 存放**当前没在跑**的进程引用的两个链表: 就绪队列与阻塞队列; **Current** 指针指向正在跑的 PCB — slides 标注 **per core (每核一份)**
    + **注**: 与进程表分工不同: 进程表按 ID 索引 (查询), 队列按状态链接 (调度); 同一 PCB 可同时被两者引用
    + **来源**: Lec04 §8

- [ ] **Lec04 p.19 — `fork()` 与 `exec()`**:
    + **定义**: `fork()` = 通过**复制调用进程**创建新进程的系统调用; `exec()` 族 = OS 用**新程序映像替换当前程序映像**
    + **返回值 (fork)**: 子进程得 $0$; 父进程得**子进程 PID** ($>0$); 失败得 $-1$
    + **注**: Windows `CreateProcess()` ≈ `fork()` + `exec()`; 「父子虚拟地址相同, 变量副本独立」
    + **来源**: Lec04 §11.3

- [ ] **Lec04 p.24 — 僵尸进程 (zombie process)**:
    + **定义**: 处于 **terminated** 状态且 PCB 仍被保留的进程
    + **原因**: 保留 PCB 好让父进程取得**退出状态 (exit status)** 与**资源使用情况 (resource usage)**; 父进程调用 `waitpid()` 后才被彻底移除
    + **来源**: Lec04 §14

- [ ] **Lec04 p.25 — 挂起 (suspension)**:
    + **定义**: 暂时**停用 (deactivate)** 进程, 使其**不参与处理器调度**
    + **触发**: 用户请求 / 父进程请求 / OS 为腾内存挂起某 blocked 进程; 被挂起进程须由**另一进程恢复 (resume)**
    + **与 blocked 之别**: blocking 由进程**内部活动**触发; suspend 来自**外部**
    + **来源**: Lec04 §15

- [ ] **Lec04 p.28 — 信号 (signal)**:
    + **定义**: UNIX 中用来**通知进程某事件已发生**的机制; 常称**软件中断 (software interrupt)**; 由 `kill()`, `signal()`, `sigaction()`, `raise()`, `pause()`, `sigsuspend()` 等系统调用实现
    + **编号例**: `SIGINT` $=2$ (Ctrl-c); `SIGCHLD` $=17$ (子进程结束/被终止)
    + **来源**: Lec04 §16.1

- [ ] **Lec04 p.29–30 — 同步信号与异步信号 (synchronous / asynchronous signal)**:
    + **定义**: **同步信号**由**当前进程的当前指令本身**触发并由 OS **立即**投递给该进程 (如非法内存访问, 除零 → `SIGSEGV`); **异步信号**由**外部事件**产生, 到达时刻不可预测 (如 timer alarm, 父进程 `kill()`)
    + **典型链路 (同步)**: 解引用 NULL → 内存保护异常 (硬件) → 陷入内核 → 识别原因 → 投递 `SIGSEGV`
    + **来源**: Lec04 §16.2

- [ ] **Lec04 p.31 — 信号的三种处置 (catch / ignore / mask)**:
    + **定义**: **catch** = 预先用 `signal()`/`sigaction()` 登记 **signal handler**, 收到时由 OS 调用; **ignore** = 告知 OS 不处理该信号; **mask** = 指示 OS 在进程清除 **signal mask** 前**不投递**该类型信号
    + **例外 (必须记)**: **`SIGKILL` 与 `SIGSTOP` 不可被捕获, 阻塞或忽略**
    + **来源**: Lec04 §16.3

- [ ] **Lec04 p.32 — 信号处理程序向量与继承 (signal handler vector and inheritance)**:
    + **定义**: PCB 含指向「按信号编号逻辑排序的 handler 向量」的指针, 每项对应一个 handler
    + **继承**: 子进程**继承**父进程的设置; 但 `exec…()` 加载新映像后, 设过**自定义 handler** 的信号**重置为默认** (ignore/mask 保留)
    + **来源**: Lec04 §16.4

### Propositions / 命题

- [ ] **Lec04 p.20–22 — `fork` 计数 (自拟) (fork counting rule)**:
    + **假设**: 从单进程开始, 顺序执行 $n$ 次**未被 `if` 过滤**且**都成功**的 `fork()`; 每个进程都把它所在语句执行到底
    + **结论**: 结束时共有 $2^{n}$ 个进程; 若每个进程在该语句上打印标记, 则该标记打印 $2^{n}$ 次
    + **推论 (有过滤时)**: 若某次 `fork` 只在部分进程里执行 (如写在 `if (pid==0)` 内), 翻倍只发生在进入该分支的进程上; 通法是**先画进程树, 再数落在同一语句上的进程数**
    + **注**: 与「打印几个 X/Y」类题的接口: Q1 (判 `c==100`) → 2X; Q2 (判 `pid==0`) → 1X 2Y; Q3 (`exec` 成功) → 1X 1Y
    + **来源**: Lec04 §11.1, §12

- [ ] **Lec04 p.21 — `fork` 返回值三分法 (自拟) (three-way fork return)**:
    + **假设**: `fork()` 调用成功; 父子各自从 `fork` 返回处继续执行同一段代码
    + **结论**: 子进程中返回 $0$; 父进程中返回**子进程 PID** ($>0$); 失败返回 $-1$. 故 `if (pid == 0)` **只有子进程**进入
    + **来源**: Lec04 §11.3, §12 (Question 2)

- [ ] **Lec04 p.22 — `exec` 成功则不返回 (自拟) (exec replaces the image)**:
    + **假设**: `execvp`/`exec…` 调用**成功** (可找到并加载新程序)
    + **结论**: 子进程的整个程序映像被替换, 调用点**之后的语句不再执行** → 原函数体里 `exec` 之后的打印**不会发生**
    + **注**: 若 `exec` **失败** (返回 $-1$), 映像未换, 后续语句会继续执行 — 这是「1X 1Y 还是 1X 2Y」的分水岭
    + **来源**: Lec04 §12 (Question 3)

- [ ] **Lec04 p.9 / p.26–27 — 状态转换的合法性 (自拟) (legal state transitions)**:
    + **假设**: 采用 slides 的五态 / 七态模型
    + **结论**: **blocked 不能直接 → running** (必经 ready); `Ready→Running` 标 **Scheduled**, `Running→Ready` 标 **Descheduled**; `Running→Blocked` 为等资源; `Blocked→Ready` 为事件完成; **`Suspended Blocked` 的事件完成后只能 → `Suspended Ready`**, 必须先 `Resume` 才回 `Ready`
    + **来源**: Lec04 §5.1, §15.2–15.3

- [ ] **Lec04 p.23–24 — 僵尸态的必然性 (自拟) (necessity of the zombie state)**:
    + **假设**: OS 要向父进程报告子进程的**退出状态与资源用量**; 子进程退出时父进程可能尚未调用 `wait*()`
    + **结论**: 子进程退出后其 PCB (至少状态 + 退出码 + 记账) **必须保留**到父进程 `wait*()` 为止; 该区间即 zombie, 其长度 $=$ 父进程从子进程退出到调用 `wait*()` 的时间
    + **推论**: 父进程永不 `wait` ⇒ zombie 永不消失; 父进程先死 ⇒ 子进程被 `init`/`systemd` 收养并自动回收
    + **来源**: Lec04 §14 (命题 14.1)

---

## Virtual Memory — Segmentation & Paging 补充 (Lec11)

> 承接上文 `## Virtual Memory — Segmentation & Paging (Lec11)` 节; 这里补 p.6–p.34 的陈述与课堂练习结论.

### Definitions / 定义

- [ ] **Lec11 p.5 — 段 (segment)**:
    + **定义**: 进程地址空间中一段**特定长度的连续虚拟地址**块, 服务于某**特定用途** (text / data / heap / stack)
    + **要点**: 各段可放在物理内存**不同位置**; **只给正在用的段**分配物理内存 → 减少内部碎片
    + **来源**: Lec11 §1

- [ ] **Lec11 p.6 — 段错误 (segmentation fault)**:
    + **定义**: 当 $\text{offset} > \text{segment\_bounds}$ 时由**硬件**产生的异常, 用于阻止越界访问
    + **来源**: Lec11 §2.1

- [ ] **Lec11 p.9–10 — 段表与段表项 (segment table / segment table entry)**:
    + **定义**: 每进程一张**段表**, 含该进程**所有段**的翻译信息 (可放在 MMU, 也可不放); 每项含 **base** (起始物理地址), **bounds** (长度上界), **G** (grow, 生长方向: heap 向上 / stack 向下), **R W E** (读/写/执行保护), **V** (valid, 段未使用则 false, 访问则异常)
    + **共享**: 通过设置保护位, 把**同一物理段**映射进**不同进程的不同逻辑段** → 共享代码**不要求段号相同**
    + **来源**: Lec11 §5

- [ ] **Lec11 p.19 — 页框 / 帧 (page frame / frame)**:
    + **定义**: 物理内存被切成的, **与虚页同大小**的固定块
    + **来源**: Lec11 §10.1

### Propositions / 命题

- [ ] **Lec11 p.6 — 分段翻译与越界检查 (自拟) (segmentation translation and bound check)**:
    + **假设**: 段表项给出 $\text{segment\_base}$ 与 $\text{segment\_bounds}$; $v'$ 落在该段内, $\text{offset}=v'-\text{start}$
    + **结论**: $\mathrm{PA}=\text{segment\_base}+\text{offset}$; 若 $\text{offset}>\text{segment\_bounds}$ 则产生 **segmentation fault**; 检查通过时 PA 落在 $[\text{base},\ \text{base}+\text{bounds}]$ 内, 不越界
    + **来源**: Lec11 §2 (命题 2.1)

- [ ] **Lec11 p.7 — 段号位数与段数 / 段长上限 (自拟) (segment id width bound)**:
    + **假设**: $n$ 位虚拟地址, 高 $k$ 位作**段号**, 低 $n-k$ 位作**段内偏移**
    + **结论**: 最多 $2^{k}$ 个段; 每段最长 $2^{n-k}$ 字节; $2^{k}\cdot2^{n-k}=2^{n}$ (不浪费地址空间)
    + **例**: 16 位 VA, 高 4 位选段 → 16 段, 每段最大 $2^{12}=4096$ B; `0xA1C6` → 段号 $1010_2=10$, offset `0x1C6` $=454$
    + **来源**: Lec11 §3–§4 (命题 3.1)

- [ ] **Lec11 p.11–13 — 变长分配无法消灭外部碎片 (自拟) (variable-size allocation cannot eliminate external fragmentation)**:
    + **假设**: 物理内存按**请求大小**切块分配; 请求大小与释放次序**不受 OS 控制**; **不允许搬迁 (no relocation)**
    + **结论**: 不存在只看空闲链表就能保证「永不出现外部碎片」的策略; 最聪明的策略也只能**缓解**
    + **证明抓手**: 构造「每块空闲都 $<r$ 而总和 $\ge r$」的布局; 策略只能**选哪块切**, 改不了块的大小分布 —— 见讲义命题 6.1
    + **注**: coalescing 只在两块**地址相邻**时有效; 夹着已分配块时无法合并 (命题 7.1)
    + **来源**: Lec11 §6–§7, §16.1

- [ ] **Lec11 p.15–18 — 四种 fit 的切块结果 (自拟) (four fit strategies on the slides' free list)**:
    + **假设**: $\text{freelist}=[16,5,30,14]$ KB (按表头顺序), 请求 $13$ KB; best 取「最小的可装下块」, worst 取「最大的可装下块」, first 取「表头起第一个可装下块」, next 取「**上次停止处**起第一个」
    + **结论**: best → 用 14 剩 $1$; worst → 用 30 剩 $17$; first → 用 16 剩 $3$; next → 从上次位置起命中 30 剩 $17$ (若指针停在表头前则退化为 first, 用 16 剩 $3$)
    + **经验结论**: **长期看 best-fit 比 first/next 浪费更多** (堆满细小无用洞), **first-fit 平均留下更大的洞**
    + **来源**: Lec11 §9 (命题 9.1)

- [ ] **Lec11 p.19–20 — 等大分配消外碎片但留内碎片 (自拟) (paging: no external but internal fragmentation)**:
    + **假设**: 物理内存划成大小 $2^{d}$ 的帧, 虚页同大小, 映射任意
    + **结论**: (i) **无外部碎片** (任一空闲帧都能放任一页); (ii) **仍有内部碎片**, 单页最坏浪费 $2^{d}-1$ 字节, 均匀分布下平均约 $2^{d}/2$
    + **注**: 课堂练习 p.33 第 3 题因此选 **B (internal fragmentation)**, 不能选 D
    + **来源**: Lec11 §10, §17 (命题 10.1)

- [ ] **Lec11 p.21 — 页表项数与线性页表大小 (自拟) (page-table size formula)**:
    + **假设**: $n$ 位虚拟地址, 页大小 $2^{d}$, 每个 **PTE** 占 $e$ 字节, 采用**线性 (单级)** 页表
    + **结论**: $\text{虚页数}=\text{PTE 数}=2^{\,n-d}$; 表大小 $=e\cdot2^{\,n-d}$ 字节
    + **例**: $n=32$, $d=12$, $e=4$ → $2^{20}$ 项, $4$ MiB/进程 (p.27 选择题答 D)
    + **来源**: Lec11 §11 (命题 11.1)

- [ ] **Lec11 p.22 — 虚拟地址拆分为 VPN 与 offset (自拟) (VA split into VPN and offset)**:
    + **假设**: 页大小恰为 $2^{d}$ 字节且页边界按 $2^{d}$ 对齐
    + **结论**: $v=\mathrm{VPN}\cdot2^{d}+\text{offset}$; 低 $d$ 位为 offset, 高 $p=n-d$ 位为 VPN; 虚页数 $2^{p}$, 页大小 $2^{d}$
    + **例**: 16 位 VA, 页 1024 B → 64 页; `0xA1C6` → $p=40$, $d=454$ (验算 $40\times1024+454=41414$)
    + **来源**: Lec11 §12 (命题 12.1)

- [ ] **Lec11 p.24 / p.34 — PFN 左移再相加 (自拟) (PFN must be shifted left)**:
    + **假设**: 帧大小 $2^{d}$ 字节, 帧号 $p'$ 从 $0$ 起编号; 页表项只存**帧号**, 不存物理地址 (段表项存的是**完整物理地址**)
    + **结论**: $\mathrm{PA}=p'\cdot2^{d}+\text{offset}$; 乘 $2^{d}$ 即**左移 $d$ 位**, 等价于「PFN 位段与 offset 位段拼接」
    + **反例**: 若照搬分段的 $\mathrm{PA}=p'+\text{offset}$, $p'=3$, $\text{offset}=2000$ 会得 $2003$ (落在 0 号帧), 正确值是 $3\times1024+2000=5072$
    + **来源**: Lec11 §12.3, §17 (命题 12.2)

- [ ] **Lec11 p.25 — valid 位与 present 位不同 (自拟) (valid bit vs present bit)**:
    + **假设**: PTE 同时含 **V (valid)** 与 **P (present)**
    + **结论**: **V** 回答「该虚页**存在吗** (是否被分配)」, **P** 回答「它**现在在内存里吗**」; 存在但被换出到 swap 的页必须 **V=1, P=0**, 此时 PFN 字段**不可信** (可能存磁盘地址)
    + **来源**: Lec11 §13, Lec13 §4.1

- [ ] **Lec11 p.28 — 线性页表下一次访存 $=$ 2 次物理内存访问 (自拟) (two physical accesses per memory reference)**:
    + **假设**: 页表**线性且完整**放在物理内存; **无 TLB**; 一次数据访存取 1 个字
    + **结论**: 需 **2 次**物理内存访问 (读 PTE + 读数据); 若写且硬件需置 D 位, 可能再写回 PTE. 第 2 次的地址依赖第 1 次结果, 故不能合并 ⇒ 下界就是 2
    + **推论**: 分页**使访存变慢** (用速度换容量/隔离/无外碎片); 课堂练习 p.33 第 2 题的 **B 是唯一的假**
    + **来源**: Lec11 §14 (命题 14.1)

- [ ] **Lec11 p.32 — 分段性质判决 (自拟) (segmentation true/false verdicts)**:
    + **假设**: 按本课约定 (典型 text/data/heap/stack 四段)
    + **结论**: **A, C, H 真**; **B, D, E, F, G 假**. 即: 典型四段 ✓; 不是每线程一段 ✗; 段内必须**物理连续** ✓; 段**不等长** ✗; 各段**不必相邻** ✗; 共享代码**不要求段号相同** ✗; 分段**有**碎片问题 ✗; 段表项地址 $=$ 段表基址 $+$ 段号 $\times$ 项大小 ✓
    + **来源**: Lec11 §17 (Exercise 1)

- [ ] **Lec11 p.33 — 分页性质判决 (自拟) (paging true/false verdicts)**:
    + **假设**: 线性页表按 VPN 连续下标; 页表在物理内存, 由页表基址寄存器指向
    + **结论**: 「页表通常在物理内存」**真**; 「用页表翻译能让程序更快」**假** (多一次访存); 「$n$ 页对应依次排列的 $n$ 个表项」**真**; 分页**有内部碎片** (选 B)
    + **来源**: Lec11 §17 (Exercise 2, 3)

---

## Virtual Memory — Finding Free Page Frame (Lec13)

> 编号用 slides 页码. 手算口径: 3 帧, 初始全空, 参考串 $2\,3\,2\,1\,5\,2\,4\,5\,3\,2\,5\,2$ (12 次引用).

### Definitions / 定义

- [ ] **Lec13 p.7 — 交换空间 (swap space)**:
    + **定义**: 磁盘上一块**专用分区**, OS 把虚页换出到它 / 从它换回; **不受文件管理** (无目录, 无文件名); 由**连续磁道/块**组成以提高读写性能
    + **来源**: Lec13 §3

- [ ] **Lec13 p.8 — 缺页 (page fault)**:
    + **定义**: 地址翻译时, 若该页**有效 (valid)** 但 **present 位 $=0$** (不在物理内存), 处理器产生的**异常 (exception)**; 触发 OS 的 **page-fault handler** 从二级存储调入
    + **注**: 磁盘地址**通常存在 PTE 里**, 与存 PFN 的位**共用** → present $=0$ 时 PFN 字段不可信
    + **来源**: Lec13 §4.1

- [ ] **Lec13 p.9 — 缺页处理五步 (page-fault handling sequence)**:
    + **定义 (步骤)**: ① 从 PTE 取磁盘地址并发 I/O; ② I/O 期间把进程置 **blocked**, 换别的 ready 进程跑; ③ I/O 完成 → 更新 PTE 的 PFN 与 present 位; ④ 解除阻塞并**重试那条引发缺页的指令**; ⑤ 重试引发 **TLB miss**, TLB 从 PTE 取新翻译并更新缓存, 再重试一次
    + **注**: 重试的是**同一条指令** (fault 型异常), 不是下一条
    + **来源**: Lec13 §4.2

- [ ] **Lec13 p.11 — 平均访存时间 (average memory access time, AMAT)**:
    + **定义**: $\mathrm{AMAT}=(\mathrm{Hit}\%\times T_M)+(\mathrm{Miss}\%\times T_D)$, 其中 $T_M$ = 命中时访问内存的代价, $T_D$ = 未命中代价 (**含**从磁盘取回该页**以及**访问该页内存)
    + **来源**: Lec13 §6.2

- [ ] **Lec13 p.13 — 参考串 (reference string)**:
    + **定义**: 用来评价替换策略的一段**内存引用序列**; 在它上面跑算法并算**命中率**
    + **本讲设定**: $2\,3\,2\,1\,5\,2\,4\,5\,3\,2\,5\,2$; **3 帧**; **初始全空**
    + **来源**: Lec13 §7

- [ ] **Lec13 p.12 — 牺牲页 (victim page)**:
    + **定义**: 替换时被选中的「该走」的那一页; 策略由**启发式 (heuristic)** 与**执行开销 (execution overhead)** 两件事刻画
    + **来源**: Lec13 §6.3

- [ ] **Lec13 p.19 — 使用位 (use bit / reference bit)**:
    + **定义**: 每页 1 位, 由**硬件**置 1: 缺页后首次装入时, **或**该页再次被引用时; OS 需**定期清零**, 否则全部变 1 而失去区分度
    + **来源**: Lec13 §13.1

- [ ] **Lec13 p.20 — 时钟替换 (clock replacement / second chance)**:
    + **定义**: 把页框看成**环形链表** + 一个**时钟指针**; 指针所指页 use $=0$ 则替换, use $=1$ 则清 0 并前进; 持续到找到 use $=0$ 的页
    + **理由**: 该页虽然「最老」但最近被访问过 → 给**第二次机会**, 当作「新」页
    + **来源**: Lec13 §13.2

- [ ] **Lec13 p.22–23 — 按需分页与预取 (demand paging / prefetching)**:
    + **定义**: **demand paging** 只在进程**显式引用**该页时装入 (省空间, 但每次首访都要等 I/O); **prefetching (anticipatory paging)** 在有免费帧时**预测并预装入**
    + **注**: 预取需资源 (帧 + 磁盘 I/O), **预测不准时比按需更差**; Linux 用「按需 + 预取」利用空间局部性
    + **来源**: Lec13 §14

- [ ] **Lec13 p.24 — 工作集 (working set)**:
    + **定义**: 进程**正在活跃使用**的那组虚页; 运行期间**不断变化**
    + **来源**: Lec13 §15.1

- [ ] **Lec13 p.24–25 — 抖动 (thrashing)**:
    + **定义**: 多道程序中, 各进程争抢物理内存放工作集; 帧需求超过可用物理内存时, 进程**忙于换页**, **缺页率极高**, 一个进程取页时其已有页被别的进程**偷走**, 恢复后**立刻又缺页** → **CPU 大量空转**, 利用率暴跌
    + **对策**: **挂起或杀掉一些进程**; **不让用户超售 (oversubscribe)**
    + **来源**: Lec13 §15

### Propositions / 命题

- [ ] **Lec13 p.11 — AMAT 的期望值 (自拟) (AMAT as expectation)**:
    + **假设**: 一次访存只有「命中」与「未命中」两种互斥穷尽结果; 命中概率 $h$, 代价 $T_M$; 未命中代价 $T_D$ (含磁盘回取), 均为常数
    + **结论**: $\mathbb{E}[T]=h\,T_M+(1-h)\,T_D$
    + **数值直觉**: $T_M=100$ ns, $T_D=10$ ms 时, $h=99\%$ 的 AMAT 仍约 $100\ \mu$s — 1% 缺页率即慢约千倍
    + **来源**: Lec13 §6.2 (命题 6.1)

- [ ] **Lec13 p.13 — 缺页数与命中率的关系 (自拟) (fault count and hit rate)**:
    + **假设**: 参考串 $R$ 次引用, 每个引用要么命中要么缺页, 互斥穷尽
    + **结论**: 命中次数 $=R-F$; 命中率 $=1-F/R$; 缺页率 $=F/R$
    + **校对表 (12 次引用)**: $F=6\to50\%$; $F=7\to41.7\%$; $F=8\to33.3\%$; $F=9\to25\%$
    + **来源**: Lec13 §7 (命题 7.1)

- [ ] **Lec13 p.15 — FIFO 命中不调整队列 (自拟) (FIFO ignores hits for recency)**:
    + **假设**: 严格 FIFO 语义: 页进队列尾, 换出队头; **命中不改变队列顺序**
    + **结论**: 本串 3 帧下 **9 次缺页 / 命中率 25%**, 命中在第 **3, 8, 10** 步; 9 个缺页位置为 1,2,4,5,6,7,9,11,12
    + **注**: 与 LRU 的唯一但决定性差别就在「命中是否更新次序」
    + **来源**: Lec13 §9.2

- [ ] **Lec13 p.15 — Belady 异常 (自拟) (Belady's anomaly for FIFO)**:
    + **假设**: 使用 **FIFO**; 参考串 $1,2,3,4,1,2,5,1,2,3,4,5$
    + **结论**: **3 帧缺页 9 次, 4 帧缺页 10 次** — 帧数增加, 缺页反而上升
    + **注**: 原因是 FIFO 只看年龄不看「马上要用」, 加帧会改变队列相位; **栈算法** (LRU / optimal) 不会出现此异常
    + **来源**: Lec13 §9 (命题 9.1)

- [ ] **Lec13 p.16 / p.18 — LRU 的循环最坏情形 (自拟) (LRU worst case on a loop)**:
    + **假设**: $k$ 个帧; 循环工作集 $k+1$ 页, 按固定顺序首尾相接循环访问
    + **结论**: LRU 下**每一步都缺页** (缺页率 $100\%$), 因为「最久未用」的页恰是下一轮**马上要用**的页; optimal 每轮只缺 1 次
    + **注**: 本串 3 帧下 LRU 为 **7 次缺页 / 41.7%**, 命中在第 3, 6, 8, 11, 12 步
    + **来源**: Lec13 §10 (命题 10.1)

- [ ] **Lec13 p.17 / p.18 — LFU 的过气热页 (自拟) (LFU keeps stale hot pages)**:
    + **假设**: 帧数 $k\ge2$; 页 $A$ 曾高频被访问, 之后**永不再用**; LFU 计数**不衰减**; 平局按 **FIFO** 破
    + **结论**: $A$ 因计数最大而**永不换出**, 永久占 1 帧 → 实际可用帧只剩 $k-1$; 本串 3 帧下 LFU 为 **6 次缺页 / 50%** (与 optimal 打平, 但属该串巧合)
    + **对策**: 计数器**老化 (aging)** / 按时间窗清零
    + **来源**: Lec13 §11 (命题 11.1)

- [ ] **Lec13 p.19 — 定期清零给出「最近一周期内是否被访问」(自拟) (periodic use-bit clearing as a recency quantizer)**:
    + **假设**: 每固定时间 $T$ 清零全部 use 位; 硬件在每次访存时置 1
    + **结论**: 读到 1 $\iff$ 最近 $T$ 内访问过; 读到 0 $\iff$ 最近 $T$ 内未访问 — 即 use 位是 recency 的**二值量化**, 不是精确时间戳
    + **来源**: Lec13 §13.1 (命题 13.1)

- [ ] **Lec13 p.20 — clock 扫描至多两圈 (自拟) (clock scan bound)**:
    + **假设**: $k$ 个帧全在环形链表上; 扫描期间无新访问置位
    + **结论**: 一次替换中指针前进**不超过 $2k$ 步**; 第一圈若没遇到 use $=0$, 说明全被清成 0, 第二圈第 1 步必中
    + **注**: 本串 3 帧下 clock 为 **8 次缺页 / 33.3%**, 命中在第 3, 8, 10, 12 步
    + **来源**: Lec13 §13.2–13.3 (命题 13.2)

- [ ] **Lec13 p.23 — 预取划算的条件 (自拟) (when prefetching pays off)**:
    + **假设**: 预取正确率 $q$; 预取代价 $c_p$; 不预取而后来用到时的缺页代价 $c_f>c_p$
    + **结论**: 期望收益为正 $\iff q>c_p/c_f$
    + **解读**: $c_f\approx10$ ms, $c_p\approx0.1$ ms 时阈值仅 $1\%$; 但若预取挤占真正需要的帧, 有效 $c_p$ 上升, 阈值随之升高
    + **来源**: Lec13 §14 (命题 14.1)

- [ ] **Lec13 p.24–25 — 抖动判据 (自拟) (thrashing criterion)**:
    + **假设**: $M$ 个可用帧; $n$ 个进程, 当前工作集大小 $w_1,\dots,w_n$; 工作集未被满足前持续缺页
    + **结论**: $\sum_i w_i\le M$ ⇒ 各工作集可同时驻留, **不**发生容量性抖动; $\sum_i w_i>M$ ⇒ 至少一个进程缺帧并**抢别人的页**, 缺页传染 → **抖动**
    + **推论**: 「挂起/杀进程」把 $n$ 降下来, 「禁止超售」不让 $\sum w_i$ 超 $M$ — 都是直接消去该不等式
    + **来源**: Lec13 §15 (命题 15.1)

### Theorems / 定理

- [ ] **Lec13 p.14 — 最优替换定理 (自拟) (optimal replacement attains the fewest faults)**:
    + **假设**: 帧数固定 $k$; 参考串已知; 命中不改内容, 缺页时调入 $r_i$ 并可换出任一在存页; 初始状态相同
    + **结论**: 每步换出「**下次使用最远**」的页 (永不再用视为 $+\infty$) 时, 缺页总数**不大于**任何其他策略; 本串 3 帧下 **6 次缺页 / 50%**
    + **证明抓手**: **交换论证 (exchange argument)** — 设 $O$ 用 $x$ (下次使用 $n(x)$ 最大), 策略 $A$ 用 $y\ne x$ 且 $n(y)\le n(x)$; 在第 $i$ 步把 $A$ 改成与 $O$ 一致, 到两者内存首次分歧后的第一个「用到 $x$ 或 $y$」的时刻, 交换后缺页数不增; 反复交换即得. **最优需未来信息 ⇒ 不可实现, 只作基准**
    + **来源**: Lec13 §8 (定理 8.1)

---

## Files and Directories (Lec14)

> 前半 (p.5–p.22) 按 slides; 后半「拓展」节对齐 2023 Final Q7 的 FAT / bitmap / 删块 I/O 算题.

### Definitions / 定义

- [ ] **Lec14 p.5 — 块设备与逻辑块 (block device / logical block)**:
    + **定义**: 磁盘驱动器 (磁/固态) 属**块设备**: 把存储看成**一维逻辑磁盘块数组**; **逻辑块**是**最小数据传输单位**, 常见 **4 KiB**; 块号 $0$ 到 $N-1$
    + **来源**: Lec14 §1

- [ ] **Lec14 p.6 — HDD 物理层次 (platter / surface / track / sector / cylinder)**:
    + **定义**: **盘片 (platter)** 两面为**记录表面 (surface)**, 绕**主轴 (spindle)** 旋转; 每面分成**同心磁道 (track)**, 每道分成**扇区 (sector)**; **不同盘面上同半径的磁道构成柱面 (cylinder)**
    + **来源**: Lec14 §2

- [ ] **Lec14 p.8 — 访问时间三分 (seek / rotational / transfer)**:
    + **定义**: $T_{\text{access}}=T_{\text{seek}}+T_{\text{rot}}+T_{\text{transfer}}$; **seek** = 读写头移到目标磁道 (平均 0.5–2 ms); **rotational latency** = 等目标扇区转到读写头下 (约 2 ms); **transfer** = 继续旋转以读写并传输数据
    + **来源**: Lec14 §3

- [ ] **Lec14 p.10–11 — SSD 的页与块 (NAND flash page / block)**:
    + **定义**: NAND 闪存, 非易失; **页 (page)** 是**可读/可写的最小结构** (常见 4 或 8 KiB); **块 (block)** 含若干页 (常见 **128 页 = 512 KiB**), 是**可擦除的最小结构**; 块再组成**平面 (plane)**; 每单元存 1/2/3 位; 擦写寿命约 **$10^5$ 次**
    + **关键限制**: **可读页/写页, 但除非擦整块否则不能重写某页**
    + **来源**: Lec14 §5

- [ ] **Lec14 p.12 — SSD 性能特征 (SSD read / erase / program)**:
    + **定义**: 读物理页: 随机访问, **几十 µs**; 擦整块: **几 ms**, 且**须先把块内有效数据拷走**; 写 (program) 页: **几百 µs**; SSD 对外仍提供**标准块接口**, 内部控制逻辑把请求翻译成底层命令
    + **来源**: Lec14 §6

- [ ] **Lec14 p.13 — 文件 (file)**:
    + **定义**: **用户视角** = 记录在持久存储上, 有**人类可读名字**的相关信息集合; **系统视角** = **字节的线性数组**, 按逻辑块分组存放, 并有**低级标识 (low-level id)** = Unix 的 **inode 号** / Windows 的 **文件引用号 (file reference number)**
    + **来源**: Lec14 §7.1

- [ ] **Lec14 p.13 / p.17 — 目录 (directory)**:
    + **定义**: **本身也是一个文件**, 其内容是「**文件名 → 低级标识**」的**映射表 / 符号表**; 目录内每个文件一项 (可为普通文件或目录文件)
    + **例 (p.17 表)**: `.` → 34, `..` → 56, `c0230a` → 123, `c0234a` → 125
    + **来源**: Lec14 §7.2, §10

- [ ] **Lec14 p.14 — 文件系统 (file system)**:
    + **定义**: OS 中**处理文件的那一部分**; 四项职责: **文件管理** (用符号名而非物理设备名/位置), **存储管理** (在设备上分配空间), **文件完整性** (尽可能保证数据有效), **安全** (严格访问控制)
    + **来源**: Lec14 §8

- [ ] **Lec14 p.15 — 文件操作 (file operations)**:
    + **定义 (ADT 操作)**: **open** (把文件关联到进程), **close**, **create** (分配空间 + 目录建新项), **delete** (释放全部空间 + 删目录项), **write** (按当前**文件指针**更新), **read** (从文件指针处拷数据到内存)
    + **来源**: Lec14 §9.1

- [ ] **Lec14 p.16 — 文件属性与文件控制块 (attributes / file control block, FCB)**:
    + **定义 (属性)**: **name**, **low-level id**, **location** (指向数据在设备上的位置), **size**, **accessibility** (谁可 R/W/E), **time/date/user id** (保护, 安全, 用量监控)
    + **存放**: **部分在目录里**, **大部分在 FCB**; Unix 的 FCB 是 **inode**, Windows 是 **file record**
    + **来源**: Lec14 §9.2–9.3

- [ ] **Lec14 p.18–19 — 绝对路径 / 相对路径 / 工作目录 (absolute path / relative path / working directory)**:
    + **定义**: 文件系统从**根目录 `/`** 起形成**目录树**; 从根到文件的完整路径名为**绝对路径名**; **工作目录 (当前目录)** 让路径可**不从根开始** → **相对路径名**; 恒等式: **绝对路径 = 工作目录 + 相对路径名**
    + **目录树优点**: 文件名**只需在给定目录内唯一**; 命名与分组更灵活; 沿路径遍历即可**高效查找**
    + **来源**: Lec14 §11

- [ ] **Lec14 p.20 — 硬链接 (hard link)**:
    + **定义**: **另一个目录项**, 映射到原文件的**同一个低级标识** (同一 inode); `ln target new` / `CreateHardLink`; **文件不被复制**
    + **引用计数 (reference count)**: 系统记录有多少目录项链到同一低级标识; **删一个目录项不删文件**, **计数归零才删**
    + **限制**: **不能指向目录**; **不能跨分区 (另一个文件系统)**
    + **来源**: Lec14 §12

- [ ] **Lec14 p.21 — 符号链接 (symbolic link, soft link)**:
    + **定义**: **另一个文件**, 其**内容是原文件的路径名**; `ln -s` / `mklink` / Shortcut; 是**特殊文件类型**; 删原文件 → **悬空引用 (dangling reference)**
    + **`stat` 读法**: `Size: 14` 是**路径名字符串长度** (`/usr/src/linux` 共 14); `Blocks: 0` 表示短路径内联在 inode; 类型行写 `symbolic link`; `ls -l` 首字符 `l`
    + **来源**: Lec14 §13

### Propositions / 命题

- [ ] **Lec14 p.7 — 逻辑块号换算为柱面/磁头/扇区 (自拟) (logical block to CHS)**:
    + **假设**: $C$ 柱面, 每柱面 $H$ 个磁头, 每道 $S$ 个扇区; 逻辑块按 **C-H-S** 序连续编号, 每块 1 扇区
    + **结论**: $\text{cyl}=\lfloor b/(HS)\rfloor$, $\text{head}=\lfloor (b\bmod HS)/S\rfloor$, $\text{sector}=b\bmod S$
    + **例**: $H=4$, $S=8$, $b=100$ → (3, 0, 4)
    + **来源**: Lec14 §2 (命题 2.1)

- [ ] **Lec14 p.8 — 平均旋转延迟 $=$ 半圈 (自拟) (average rotational latency)**:
    + **假设**: 转速 $R$ RPM, 目标扇区圆周位置均匀随机
    + **结论**: $\mathbb{E}[T_{\text{rot}}]=\dfrac{1}{2}\cdot\dfrac{60}{R}=\dfrac{30}{R}$ 秒
    + **例**: 7200 RPM → 8.33 ms/圈 → **4.17 ms**; 15000 RPM → **2 ms** (与 slides 的 "roughly around 2 ms" 一致)
    + **来源**: Lec14 §3 (命题 3.1)

- [ ] **Lec14 p.12 — SSD 改写一页的最坏代价 (自拟) (worst-case page overwrite cost)**:
    + **假设**: 块含 $P$ 页, 其余 $P-1$ 页均有效; 需原地改某页 1 字节; 擦块 $T_e$, 写页 $T_w$, 读页 $T_r$
    + **结论**: 约 $T_r+T_e+P\cdot T_w$; **写放大 $\approx P$** (本例 $P=128$)
    + **来源**: Lec14 §6 (命题 6.1)

- [ ] **Lec14 p.13 / p.17 — 名字查找的代价 (自拟) (name resolution cost)**:
    + **假设**: 「目录即映射表」; 单目录 $m$ 项; 路径含 $L$ 个分量
    + **结论**: 至少 $L$ 次表查找; 线性扫描最坏 $L\cdot m$ 次比较; 有序表 $O(L\log m)$, 哈希近似 $O(L)$
    + **注**: 深路径与巨型目录都拖慢 `open` → 需要**目录项缓存 (dentry cache)**
    + **来源**: Lec14 §7 (命题 7.1)

- [ ] **Lec14 p.19 — 绝对路径 $=$ 工作目录 $+$ 相对路径 (自拟) (path concatenation)**:
    + **假设**: 工作目录绝对路径 $p_D$; 相对路径 $r$ 不含前导 `/`; `..` 表示上一级
    + **结论**: 拼接后解析到**同一 inode**, 但**字符串未必逐字相同** (`/a/b/../b/c` 与 `/a/b/c`; 符号链接更会改变指向)
    + **来源**: Lec14 §11.2 (命题 11.1)

- [ ] **Lec14 p.20 — 引用计数决定真正删除 (自拟) (reference count governs deletion)**:
    + **假设**: inode 含 $rc$; `link()` 使 $rc{+}1$, `unlink()` 使 $rc{-}1$; 数据与 inode 只在 $rc=0$ 时回收
    + **结论**: $k$ 个硬链接中删掉 $j<k$ 个名字后, 文件数据与属性**完整**, 仍可由剩余 $k-j$ 个名字访问; 删第 $k$ 个名字时才真正释放
    + **注**: `rm` 只是减计数; 打开中的文件被 `rm` 后进程仍能读写 (描述符也算引用)
    + **来源**: Lec14 §12 (命题 12.1)

- [ ] **Lec14 p.20–21 — 硬链接与符号链接的存活 (自拟) (survival of hard vs symbolic link)**:
    + **假设**: 文件 $F$ 有硬链接 $H$ 与符号链接 $S$; 之后 $F$ 被删除
    + **结论**: $H$ **仍有效** (同一 inode, $rc$ 减 1); $S$ **悬空**, 访问报 `ENOENT` (其内容 `"/path/to/F"` 无法再解析)
    + **本质差别**: 硬链接直接存 **inode 号** (不依赖名字), 符号链接存 **名字** (依赖名字仍存在)
    + **来源**: Lec14 §13 (命题 13.1)

- [ ] **Lec14 §15 (拓展) — FAT 的块数 (自拟) (FAT block count)**:
    + **假设**: 卷 $N$ 块, 每块在 FAT 中占一项, 每项 $e$ 字节; FAT 自身也占该卷的块, 块大小 $B$
    + **结论**: $\text{FAT 字节}=N e$; $\text{FAT 块数}=\left\lceil \dfrac{Ne}{B}\right\rceil$
    + **例 (Final Q7)**: $S=64$ GiB, $B=4$ KiB, $e=4$ → $N=2^{24}$; FAT $=2^{26}$ B $=64$ MiB → $\mathbf{16384}$ **块**
    + **来源**: Lec14 §15.2 (命题 15.1)

- [ ] **Lec14 §15 (拓展) — 空闲位图的块数 (自拟) (free-space bitmap block count)**:
    + **假设**: **每块 1 位**; 共 $N$ 块; 块大小 $B$
    + **结论**: 位图位数 $=N$; 字节数 $=\lceil N/8\rceil$; 块数 $=\left\lceil \dfrac{N}{8B}\right\rceil$
    + **例**: $N=2^{24}$ → $2^{21}$ B $=2$ MiB → $\mathbf{512}$ **块**
    + **比例**: FAT(32 位项) 块数 $=32\times$ bitmap 块数 ($16384=32\times512$) — 可用来互查
    + **来源**: Lec14 §15.3 (命题 15.2)

- [ ] **Lec14 §15 (拓展) — FAT 项位宽下界 (自拟) (minimum FAT entry width)**:
    + **假设**: 卷 $N$ 块, 块号 $0..N-1$; 每项还需表示**空闲 (free)** 与 **结束 (EOC)** 等 $s$ 个特殊值
    + **结论**: 至少 $\lceil\log_2 N\rceil$ 位; 含特殊值则 $\lceil\log_2(N+s)\rceil$ 位
    + **例**: $N=2^{24}$ → 至少 **24 位** (含 2 特殊值 25 位), 实用取 **32 位**; FAT12 的 12 位 ⇒ 至多 $2^{12}$ 块 (4 KiB 簇约 16 MiB, 512 B 簇约 2 MiB)
    + **来源**: Lec14 §15.4 (命题 15.3)

- [ ] **Lec14 §15 (拓展) — 删 FAT 文件中间一块的 I/O 次数 (自拟) (I/O cost of deleting a middle block)**:
    + **假设**: FAT 链分配; 摘掉第 $i$ 块 (非首非尾); **FAT / 位图 / FCB 已在内存**; FAT 每块 $B/e=1024$ 项; 第 $i-1$ 与第 $i$ 项**同属一个 FAT 块**; 不必擦除数据块
    + **结论**: **3 次磁盘写, 0 次读**: ① 1 个 FAT 块 (前驱 next 改指向 $i+1$ + 第 $i$ 项清 free); ② 1 个位图块 (第 $i$ 位清 0); ③ 1 个 FCB (长度 $n\to n-1$)
    + **变体**: 若两项**跨 FAT 块** → **4 次写**; 若元数据**不在内存** → 先读 FAT 块 + 位图块 ⇒ **2 读 + 3 写 = 5 次访问**; 链式分配因 next 存在**数据块里** → 需**读**前驱块 (**1 读**); 索引分配只需改索引数组 + 位图 + FCB (**2–3 写**)
    + **例 (Final Q7(c))**: 200 块文件删第 99 块, $\lfloor98/1024\rfloor=\lfloor99/1024\rfloor$ → 同块 ⇒ **3 写 0 读**
    + **来源**: Lec14 §15.5–15.6 (命题 15.4)

---

## Virtual Memory Policies & File Systems (OSTEP 21/22/39/40)

### OSTEP 21/22/39/40 阅读补充

> 来源: `Lec/Lec13 finding free page frame/OSTEP 21 beyond physical memory 讲义.md` / `Lec/Lec13 finding free page frame/OSTEP 22 beyond physical memory policies 讲义.md` / `Lec/Lec14 files and directories/OSTEP 39 files and directories 讲义.md` / `Lec/Lec14 files and directories/OSTEP 40 file system implementation 讲义.md`. 只收「性质 / 命题 / 公式 / 带保证结论」; 证明见讲义.

- [ ] **Ch21 交换空间的容量上界 (swap-capacity bound)**:
    + **假设**: 系统有 $F$ 个物理页帧, 交换空间 (swap space) 有 $S$ 块, 每块存一页; 不考虑文件系统里的代码页 (即所有不在内存的页都在 swap).
    + **结论**: 同时「已分配且有效」的页数 $\le F+S$; 但**同时驻留内存**的页数始终 $\le F$. 超过 $F+S$ 时再换入一页必须先换出或失败.
    + **注**: 代码页 / 未修改的文件页不占 swap, 故真实可映射量可更大.

- [ ] **Ch21 TLB miss 的三种结局 (three cases at a TLB miss)**:
    + **假设**: 硬件翻译流程 (PPT: Fig 21.2), PTE 带 valid 位与 present 位.
    + **结论**: TLB miss 后落且仅落于: (i) `valid=1, present=1` → 读 PTE, 填 TLB, **重试同一条**指令成功; (ii) `valid=1, present=0` → **页错误 (page fault)**, 由 OS 换入; (iii) `valid=0` → **段错误 (segmentation fault)**, 通常终止进程. 另有正交的第四类: 保护位不符 → **保护错误 (protection fault)**.

- [ ] **Ch21 页错误的 I/O 计数 (I/O cost of a page fault)**:
    + **假设**: Fig 21.3 的软件流程; 页不在内存; 忽略 TLB / 页表自身的内存访问 (不是磁盘 I/O).
    + **结论**: 恰好 **1 次磁盘读** (换入该页); 若内存已满且牺牲页 **dirty**, 再加 **1 次磁盘写**. 故单次页错误 I/O $\in\{1,2\}$; 牺牲页 clean 时为 1.

- [ ] **Ch21 页错误后重执行同一条指令 (retry the same instruction)**:
    + **假设**: 指令在翻译/取数阶段失败 (TLB miss 后 present=0, 或 TLB 命中但需重试).
    + **结论**: 该指令**尚未完成**, 处理完必须**重做同一条**, 不能跳到下一条; 与 syscall / 除零等「已完成」事件不同.
    + **注**: 2023 Final Q1 考点.

- [ ] **Ch21 I/O 与计算重叠 (I/O overlap under multiprogramming)**:
    + **假设**: 页错误需一次慢速磁盘读, 期间进程 blocked; 有其它 ready 进程; 支持上下文切换.
    + **结论**: 页错误的服务时间可与另一进程的计算重叠, 硬件利用率不低于串行等待 I/O 的情形.
    + **证明思路**: 见讲义 §4 (磁盘中断唤醒, 等待被其他进程填充).

- [ ] **Ch21 高/低水位与后台换页 (high/low watermark + swap daemon)**:
    + **假设**: OS 想主动保留少量空闲内存, 而非等到内存全满才替换.
    + **结论**: 空闲页 $<$ **LW** 时唤醒后台 **swap/page daemon**, 它换出页直到空闲页 $=$ **HW** 后睡眠; 设计上须 $LW<HW$ (否则震荡).
    + **注**: 约定而非可证定理.

- [ ] **Ch21 聚簇提升磁盘效率 (clustering reduces seek and rotational overhead)**:
    + **假设**: 磁盘每次 I/O 有固定寻道 + 旋转开销; 一次大传输时间正比字节数; 待写页可放相邻块.
    + **结论**: $k$ 页合并为一次写 $\approx$ 1 次定位 $+k$ 页传输, 比 $k$ 次独立写省 $(k-1)(T_{\text{seek}}+T_{\text{rot}})$.

- [ ] **Ch22 平均内存访问时间 (average memory access time, AMAT)**:
    + **假设**: 一次访存命中只付 $T_M$; 未命中须先取磁盘 (付 $T_D$) 再访问内存; 未命中概率 $P_{Miss}$.
    + **公式**: $\mathrm{AMAT}=T_M+P_{Miss}\cdot T_D$; 且 $P_{Hit}+P_{Miss}=1$, 命中率 $=\frac{H}{H+M}$.
    + **注**: 例: $T_M=100\text{ ns}, T_D=10\text{ ms}$: $P_{Miss}=0.1$ → $\approx1.0001\text{ ms}$; $P_{Miss}=0.001$ → $\approx10.1\ \mu s$.

- [ ] **Ch22 磁盘代价主导 AMAT (disk cost dominates AMAT)**:
    + **假设**: $T_D/T_M=10^5$, $P_{Miss}>0$.
    + **结论**: $\partial \mathrm{AMAT}/\partial P_{Miss}=T_D$; $P_{Miss}\gtrsim T_M/T_D=10^{-5}$ 时磁盘项已与内存项同量级 ($P_{Miss}=0.1$ 时大 $10^4$ 倍). 故极小 miss 率也会主导 AMAT.

- [ ] **Ch22 OPT (MIN) 的最优性 (optimality of the MIN/OPT policy)**:
    + **假设**: 引用串已知 (离线); 缓存容量固定 $k$; 冷启动; 仅未命中时替换.
    + **结论**: 每次换出「**未来最远**才被访问」的页, 得到全部策略中**最少**的 miss 数 (Belady).
    + **注**: 用交换论证证明; 平局时可任选, 最优解不唯一; 不可在线实现, 只作比较基准.

- [ ] **Ch22 OS 页缓存无冲突未命中 (no conflict misses in the page cache)**:
    + **假设**: OS 页缓存**全相联 (fully-associative)** — 任何页可放任何帧.
    + **结论**: 只有**强制 (compulsory/cold-start)** 与**容量 (capacity)** 未命中; **没有冲突 (conflict)** 未命中 (后者源于硬件组相联限制).

- [ ] **Ch22 Belady 异常 (Belady's anomaly)**:
    + **假设**: FIFO; 引用串 $1,2,3,4,1,2,5,1,2,3,4,5$.
    + **结论**: 缓存 3 页命中 $3/12=25\%$, 缓存 4 页命中 $2/12=16.7\%$ — **增大缓存反而变差**. 因 FIFO **无栈性质**.

- [ ] **Ch22 LRU 的栈性质 (stack property of LRU)**:
    + **假设**: 同一引用串; 容量 $N$ 与 $N+1$; 均从空缓存开始; LRU 语义.
    + **结论**: 任一时刻 $S_N(t)\subseteq S_{N+1}(t)$; 因而容量 $N$ 命中 ⇒ 容量 $N+1$ 也命中, 命中率**单调不降**.
    + **注**: 对访问步数归纳证明 (讲义 §4.3).

- [ ] **Ch22 栈性质 ⇒ 无异常 (stack property rules out anomalous behaviour)**:
    + **假设**: 算法满足栈性质 (如 LRU).
    + **结论**: 增大缓存不会使命中率下降.
    + **注**: FIFO, Random **不**满足栈性质, 故可异常.

- [ ] **Ch22 无局部性时命中率只由容量决定 (hit rate is capacity-determined without locality)**:
    + **假设**: 每步独立均匀地访问 $U$ 个页之一, 缓存 $k$ 页; 任何以历史为唯一依据的策略.
    + **结论**: 稳态命中率 $\approx k/U$, 与策略无关; $k=U$ 时 (除初始强制 miss) 收敛到 $100\%$.

- [ ] **Ch22 循环顺序负载的 0% 命中率 (zero hit rate for looping-sequential)**:
    + **假设**: 引用串 $0,1,\dots,N-1$ 循环; 缓存 $k=N-1$; LRU 或 FIFO.
    + **结论**: 稳态命中率 $=0$; 例 $N=50,k=49$ 时 0%.
    + **注**: Random 因不按顺序踢页而**非零**, 故 Random 无此病态边角行为.

- [ ] **Ch22 Random 在循环负载下非零命中 (Random avoids the pathological zero)**:
    + **假设**: 同上的循环顺序负载, 缓存 $N-1$, Random 策略.
    + **结论**: 稳态命中率 $>0$ (LRU/FIFO 必为 0).

- [ ] **Ch22 时钟算法单次替换的扫描上界 (bounded scan per replacement)**:
    + **假设**: $\lvert P\rvert$ 页排成环; 手从任意处开始; 只有 use bit (硬件置 1, OS 清零).
    + **结论**: 单次替换最多检查 $\lvert P\rvert+1$ 个页; 若被检查页在扫描期间未被重新引用, 最多 $\lvert P\rvert$ 次跳过后必得牺牲页.
    + **注**: 全 1 时须转整圈再回到起点 (例 4 帧 → 检查 5 次); 2023 Final Q3 的 Clock 手算依据.

- [ ] **Ch22 脏位节省换出写 (dirty-bit aware eviction saves a write)**:
    + **假设**: 候选牺牲页中至少有一个 clean 页; 换出 clean 与 dirty 对正确性等价.
    + **结论**: 优先换 clean 页使本次替换的磁盘写从 1 降为 0; 但这是**延迟**而非永久消除写 (脏页迟早要写回).

- [ ] **Ch22 抖动时准入控制优于抖动 (admission control beats thrashing)**:
    + **假设**: 进程集合工作集总和 $>F$; 换页状态下各进程有效进展率趋近 0; 换页开销不可忽略.
    + **结论**: 把进程集缩到 $\sum \mathrm{WSS}\le F$ 的子集, 总有效吞吐不低于, 通常严格高于运行全集; 即 **thrashing** 时「少做但做好」.
    + **注**: 现代变体: Linux **OOM killer** 直接杀进程 (可能杀错, 如 X server).

- [ ] **Ch22 近似 LRU: use bit + 时钟算法 (approximating LRU via use bit and clock)**:
    + **假设**: 每页一个 **use/reference bit**, 硬件置 1, OS 清零; 页排成环, 指针随替换前进.
    + **结论**: 指针遇 1 则清零前移, 遇 0 则选为牺牲页; 任何「周期性清零 use bits 再按 1/0 区分」的方案都是近似 LRU. 效果: 优于 FIFO/Random, 不及完美 LRU.

- [ ] **Ch39 fd 分配规则 (lowest free descriptor)**:
    + **假设**: 进程已打开 stdin/stdout/stderr (fd 0,1,2); `open` 返回最小可用非负整数.
    + **结论**: 首次 `open` 新文件返回 **3**; 关闭较小 fd 后再 `open` 会复用之.
    + **注**: `cat foo` 的 `open` 返回 3 即此.

- [ ] **Ch39 `read` 的返回语义 (read semantics)**:
    + **假设**: 普通文件, 缓冲区 $n$ 字节, 当前偏移 $o$, 文件大小 $S$.
    + **结论**: 返回 $r=\max(0,\min(n,S-o))$, 偏移更新为 $o+r$; $o\ge S$ 时返回 **0** (EOF) 且偏移不变.

- [ ] **Ch39 `lseek` 不产生磁盘 I/O (`lseek` is metadata-only)**:
    + **假设**: 文件已打开; `whence` 为 `SEEK_SET/CUR/END`.
    + **结论**: 只改内存中该打开文件表项的 `off` 字段并返回新偏移, 磁盘 I/O $=0$.
    + **注**: 与磁盘 **seek** 无关; 但之后在随机偏移读写会**导致**更多磁盘 seek.

- [ ] **Ch39 `fork` 共享打开文件表项 ⇒ 共享偏移 (fork shares the file offset)**:
    + **假设**: 父进程先 `open`, 再 `fork`; 子进程 `lseek`; 父进程 `wait` 后读偏移.
    + **结论**: 父子共享**同一** OFT 表项 (引用计数 +1), 共享 `off`; 故输出 `child: offset 10` 与 `parent: offset 10`.

- [ ] **Ch39 `open` / `dup` / `fork` 的表项数对比 (dup shares, open duplicates)**:
    + **假设**: 同一文件路径.
    + **结论**: `open` 两次 → **2** 个独立表项, 偏移互不影响; `dup` 一次 → 两 fd **共享 1** 个表项, 偏移联动; `fork` → 子进程 fd 与父进程**共享 1** 个表项.
    + **注**: shell 输出重定向用 `dup2()`.

- [ ] **Ch39 `fsync` 的保证与边界 (what fsync does and does not guarantee)**:
    + **假设**: 实现正确; 序列 `write(fd)` → `fsync(fd)`; 文件为新建.
    + **结论**: 返回后文件**内容**已持久; 但「文件名存在于父目录」**未**被保证, 需额外 `fsync` **父目录**.
    + **注**: 该细节常被忽略, 造成应用 bug.

- [ ] **Ch39 `tmp + fsync + rename` 的原子更新 (atomic file update via rename)**:
    + **假设**: `rename` 对崩溃原子 (书中保证); 临时文件已 `fsync`; 崩溃可在任意时刻.
    + **结论**: 崩溃后正式名要么是**完整旧版本**, 要么是**完整新版本**; 不会是写了一半的新内容.
    + **注**: 编辑器保存文件的标准模式.

- [ ] **Ch39 link count 不变式 (link-count invariant)**:
    + **假设**: 无崩溃; 只经 `link`/`unlink`/`mkdir`/`rmdir` 改变目录项.
    + **结论**: `st_nlink` = 引用该 inode 的**目录项个数**; 普通文件即名字个数, **目录 = $2+$ 子目录数**; 只有 `nlink=0` 才释放 inode 与数据块.
    + **注**: 空目录 link count $=2$ (`." 与父目录中那条), 加 1 个子目录变 3.

- [ ] **Ch39 符号链接大小 = 目标路径名长度 (symlink stores the target path)**:
    + **假设**: 符号链接把目标**路径名字符串**作为自身数据.
    + **结论**: `st_size = len(路径名)`; 例 `file2 -> file` 为 4 B, `file3 -> alongerfilename` 为 15 B; 删原文件后成**悬空引用 (dangling reference)**, 而硬链接仍可访问.

- [ ] **Ch39 权限位八进制编码 (octal permission encoding)**:
    + **假设**: `rwx` 三组 (owner/group/other), 每组权值 $4/2/1$.
    + **公式**: $m=8^2(4r_o+2w_o+x_o)+8^1(4r_g+2w_g+x_g)+8^0(4r_u+2w_u+x_u)$.
    + **注**: `600` = `rw-------`, `640` = `rw-r-----`, `644` = `rw-r--r--`, `755` = `rwxr-xr-x`, `777` = `rwxrwxrwx`; 目录的 `x` 位表示**可进入/穿越**.

- [ ] **Ch39 目录不可直接写 (directories are not directly writable)**:
    + **假设**: 目录格式被视为文件系统元数据; FS 对目录完整性负责.
    + **结论**: 只能通过创建/删除其中对象来**间接**更新目录; 故 `mkdir`/`unlink`/`link` 是系统调用而非「写目录」; `rmdir` 要求目录**为空** (仅 `.` 与 `..`).

- [ ] **Ch39 挂载点内容被遮蔽 (mount-point shadowing) (自拟)**:
    + **假设**: 目录 $D$ 原非空; 在 $D$ 上挂载另一文件系统 $F'$.
    + **结论**: 路径 $D/\cdots$ 解析到 $F'$ 的内容; $D$ 原内容不可见, 直到卸载.
    + **注**: 由书中「把新文件系统贴到该目录位置」推出; 讲义标 (自拟).

- [ ] **Ch40 vsfs 的 inode 容量 (inode capacity of vsfs)**:
    + **假设**: inode 表 $b_I$ 块, 块大小 $B$, 每 inode $s$ 字节.
    + **结论**: inode 数 $=\lfloor b_I B/s\rfloor$ (例 $5\times4096/256=80$); 文件/目录数上限 = inode 数.
    + **注**: 支持 10,000 文件需 $\lceil10000/16\rceil=625$ 个 inode 块.

- [ ] **Ch40 由 i-number 定位 inode 的块号与扇区 (inode block and sector address)**:
    + **假设**: inode 表由等长 inode 组成, 起点 `inodeStartAddr`, 块 `blockSize`, 扇区 `sectorSize` (512 B).
    + **公式**: $\text{blk}=\lfloor \text{inumber}\cdot\text{sizeof(inode\_t)}/\text{blockSize}\rfloor$; $\text{sector}=(\text{blk}\cdot\text{blockSize}+\text{inodeStartAddr})/\text{sectorSize}$.
    + **注**: 例 inode 32, 256 B, 起点 12 KB: 偏移 8192 → blk 2 → 20 KB → **扇区 40**.

- [ ] **Ch40 多级索引的最大文件长度 (maximum file size under multi-level indexing)**:
    + **假设**: 块 $B=4$ KB, 指针 4 B ⇒ 每块 $P=1024$ 指针; $d=12$ 个直接指针 + 单级 + 双级 (+ 三级) 间接各 1; 间接块不计入文件数据.
    + **公式**: $S=(d+P+P^2+P^3)B$.
    + **注**: 无 triple: $(12+1024+1024^2)\times4\text{KB}=4{,}299{,}210{,}752\text{ B}\approx4.004\text{ GiB}$; 有 triple: $4{,}402{,}345{,}721{,}856\text{ B}\approx4.004\text{ TiB}$.

- [ ] **Ch40 每次分配型 write = 5 次 I/O (five I/Os per allocating write)**:
    + **假设**: 写新块 (需分配); 无缓存; 位图与 inode 各占独立块.
    + **结论**: ① 读数据位图; ② 写数据位图; ③ 读 inode (整块 read-modify-write); ④ 写 inode; ⑤ 写数据块. 共 **5**.
    + **注**: inode 只有 256 B 却在大块里, 故必须读整块才能改.

- [ ] **Ch40 创建文件 = 6 次 I/O (six I/Os to create a file)**:
    + **假设**: 父目录已存在且无需扩展; 无缓存.
    + **结论**: ① 读 inode 位图; ② 写 inode 位图; ③ 写新 inode; ④ 写目录数据 (加名字→inode 映射); ⑤ 读目录 inode; ⑥ 写目录 inode. 共 **6**; 目录需扩展时另加 I/O.

- [ ] **Ch40 `/foo/bar` 创建 = 10 次 I/O + 每块 5 次 (ten I/Os for creating /foo/bar)**:
    + **假设**: 命题 40.4/40.6 的假设; `bar` 不存在; 之后写 3 个 4 KB 块.
    + **结论**: 路径遍历 **4 次读** (根 inode/根数据/`foo` inode/`foo` 数据; 无需读 `bar` inode) + 创建 **6 次** = **10**; 加 $3\times5=15$ 共 **25** 次 I/O.

- [ ] **Ch40 open 的 I/O 与路径深度成正比 (open cost scales with path depth)**:
    + **假设**: 无缓存; 每级目录数据装一块; 路径含 $L$ 级目录 (含文件所在目录); 根 inode 号已知 (2).
    + **结论**: `open` 的磁盘读次数 $=2L+1$ (每级 2 次: 目录 inode + 目录数据; 末尾 +1 次目标 inode).
    + **注**: `/foo/bar` 即 $L=2$ → 5 次; `/a/b/c` → 7 次.

- [ ] **Ch40 读不碰分配结构 (reads don't access allocation structures)**:
    + **假设**: 只读已存在文件, 不分配新块.
    + **结论**: 位图**不被访问**; inode / 目录 / 间接块已有完成读请求所需的全部信息.
    + **注**: 常见误解; 只有分配时才查位图.

- [ ] **Ch40 预分配提升连续性 (pre-allocation improves contiguity)**:
    + **假设**: ext2/3 风格: 新文件分配数据块时先找 8 块连续空闲一次分配; 单块随机 I/O 开销由寻道+旋转主导.
    + **结论**: 顺序访问时把多次随机定位降为一次定位 + 连续传输, 吞吐更高; 代价是可能浪费空间 / 增加碎片.

- [ ] **Ch40 写缓冲的三收益一风险 (benefits and risk of write buffering)**:
    + **假设**: 写缓冲 5–30 s 后落盘; 崩溃可在落盘前.
    + **结论**: 收益: 批量合并 (省 I/O), 更好的 I/O 调度, 避免写 (对象在写回前被删); 风险: 崩溃丢失未落盘更新 ⇒ 持久性/性能权衡 (`fsync` / direct I/O / raw disk 可绕开).

- [ ] **Ch40 删除中间块的 I/O 计数 (I/O cost of removing a middle block)**:
    + **假设**: 表式分配 (FAT 在内存); 删除第 $k$ 块 ($1<k<n$); 前驱表项与被删表项**同一 FAT 块**; bitmap 与 FCB 在内存; 元数据写回; 不擦除数据.
    + **结论**: **3 次写** (FAT 块, bitmap 块, FCB), **0 次读**; 两表项跨 FAT 块则 4 次写; 若需读入 FCB/bitmap 再加相应读.

- [ ] **Ch40 FAT 与 bitmap 的块数公式 (FAT and bitmap block counts)**:
    + **假设**: 容量 $C$, 块 $B=4$ KiB, FAT 表项 4 B (每块 $B/4=1024$ 项), bitmap 每块 $B\times8$ 位.
    + **公式**: $N=C/B$; $\text{FAT 块数}=\lceil N/1024\rceil$; $\text{bitmap 块数}=\lceil N/32768\rceil$.
    + **注**: $C=32$ GiB ⇒ $N=2^{23}$: FAT 8192 块, bitmap 256 块; $C=64$ GiB ⇒ $N=2^{24}$: FAT 16384 块, bitmap 512 块 (2023 Final Q7).

---

## 2026-12 讲义重写补充 (Lec01–Lec15 + OSTEP)

> 来源: 2026-12 各讲 `*讲义.md` 全量重写; 按讲次/章分组, 仅收主表尚未收录的可考陈述; 证明见对应讲义.

### Lec01 course overview

- [ ] **Subclass / 分班 (subclass)** (p.2):
    + **假设**: 同一课程号下有多个平行班
    + **定义**: 共享大纲与考核标准, 但教师/时间/Moodle 站点独立的教学单位; 本课为 Subclass B, 站点 id `COMP3230_1B_2026`
    + **注**: Moodle 链接只对 B 班有效

- [ ] **Office hour / 答疑时段** (p.2):
    + **假设**: 教师每周留固定答疑窗口
    + **定义**: Monday 9:00am–10:00am, **需预约 (by appointment)**; 邮箱 `jzuming@hku.hk`, 办公室 Rm 301F Chow Yei Ching Building

- [ ] **Policy / 策略** (p.7):
    + **假设**: 机制已提供选择点
    + **定义**: 在机制之上「如何选择」; 例: 时间片多长, 下一个跑哪个进程, 缺页换出哪页

- [ ] **Design trade-off / 设计取舍** (p.7):
    + **假设**: 两个目标不能同时最优
    + **定义**: 按场景放弃一部分; 本课主线是效率 vs 保护, 简单 vs 通用

- [ ] **ILO1–ILO4 / 预期学习成果** (p.10–11):
    + **假设**: 评估课程考核范围时
    + **定义**:
        + ILO1 Fundamentals: 讨论 OS 结构特征 (microkernel, layered, virtualization), 识别核心功能
        + ILO2 Principles: 解释核心功能原理并比较算法; 2a 进程/线程与 CPU, 2b 内存, 2c 并发与同步, 2d 持久存储
        + ILO3 Performance: 分析评估核心功能算法, 解释主要性能问题
        + ILO4 Practicability: 运用线程/系统调用/信号量等工具开发软件

- [ ] **Continuous assessment / 连续评估** (p.13):
    + **假设**: 讨论总评构成时
    + **定义**: 占总评 50% = labs 4% + PS 18% + PA 28%; **无期中 (no midterm)**

- [ ] **Open-book examination / 开卷考试** (p.13):
    + **假设**: 讨论期末形式时
    + **定义**: 期末 3 小时, 占 50%, 可带资料; 降低记忆负担, 不降低手算与索引速度要求

- [ ] **WSL 2 / Windows Subsystem for Linux version 2** (p.20):
    + **假设**: 在 Windows 上搭建课程环境时
    + **定义**: Windows 上跑真实 Linux 内核的轻量虚拟机方案; 与 WSL 1 的「系统调用翻译」不同

- [ ] **CS account** (p.21):
    + **假设**: 需要登录系 Linux 服务器时
    + **定义**: 系里分配的账号, 用于登录 Department's Linux Servers 与提交作业; 新生/非 CS/交换生从 `intranet.cs.hku.hk/csintranet/newstudent.jsp` 申请

- [ ] **评估权重归一 (p.13)** `(自拟)`:
    + **假设**: 权重如 p.13, 不四舍五入
    + **结论**: $4+18+28+50=100$, 连续评估与期末各占 50%, 无期中

- [ ] **及格线约束 (p.13)** `(自拟)`:
    + **假设**: 连续评估得分率 $c$, 期末得分率 $f$, 总分 $=50c+50f$, 及格 50
    + **结论**: 及格 $\iff c+f\ge1$; 例 $c=0.7$ 时 $f\ge0.3$

- [ ] **单次评估的单位权重 (p.13, p.16)** `(自拟)`:
    + **假设**: 4 lab 均分 4%, 3 PS 均分 18%, PA1 15%, PA2 13%
    + **结论**: 单次 lab 1 分, 单次 PS 6 分, PA1 15 分, PA2 13 分; 一次 PS = 6 次 lab

- [ ] **5 天额度至少要两个作业才用完 (p.14)** `(自拟)`:
    + **假设**: 总额度 5 天, 单次最多 3 天
    + **结论**: 至少 2 个作业; 两个作业时唯一解是 $(3,2)$ 或 $(2,3)$

- [ ] **迟交超 3 天必有未覆盖天数 (p.14)** `(自拟)`:
    + **假设**: 迟交 $d$ 天, 额度充足
    + **结论**: 罚 $0.2\max(0,d-3)$; 例 $d=5$ 罚 40%, $d=8$ 罚 100%

- [ ] **额度应给分值高的作业 (p.14)** `(自拟)`:
    + **假设**: 作业原得分 $s$, 未覆盖 1 天损失 $0.2s$, 额度有限
    + **结论**: 按 $s$ 降序分配最优 (交换论证); 每一额度天换回最大的 $0.2s$

- [ ] **罚 20% 是乘法不是减法 (p.14)** `(自拟)`:
    + **假设**: 作业权重 $W$, 得分率 $r$, 未覆盖 $d$ 天
    + **结论**: 贡献从 $rW$ 变 $rW(1-0.2d)$, 损失 $0.2drW$; 例 $W=6$, $r=1$, $d=2$ 时实得 3.6, 损失 2.4

- [ ] **助教分工是一个划分 (p.5)** `(自拟)`:
    + **假设**: 4 tutorial + 2 PA + 3 PS 共 9 个单元, 3 位助教
    + **结论**: 每人恰好 3 个, 9 个单元不重不漏; Yu: T2+PA1+PS2, Pei: T3+PA2+PS1, Gao: T1+T4+PS3

- [ ] **覆盖率引导 fuzzing 会饱和 (p.3–4)** `(自拟)`:
    + **假设**: 覆盖率取有限基本块集合的子集, 每轮单调不减
    + **结论**: 有限轮后不再新增覆盖; 故需更细的 error-coverage 反馈推迟饱和

- [ ] **WSL 2 与原生 Linux 语义一致 (p.20)** `(自拟)`:
    + **假设**: 代码依赖 `fork`/`pthread`/信号等系统调用语义
    + **结论**: WSL 2 用真实 Linux 内核, 语义一致; WSL 1 靠翻译, 可能缺失或不同

- [ ] **Translation unit / 翻译单元** (p.5):
    + **假设**: 讨论从源码到可执行文件的流程时
    + **定义**: 一个 `.c` 文件连同 `#include` 进来的头文件, 经预处理后形成的整体

- [ ] **Four stages / 编译四阶段** (p.5):
    + **假设**: 使用 GCC 工具链时
    + **定义**: `.c` $\to$ (预处理) `.i` $\to$ (编译) `.s` $\to$ (汇编) `.o` $\to$ (链接) 可执行文件

- [ ] **Exit status / 退出状态** (p.5, 补充):
    + **假设**: 进程正常终止并把状态交给父进程时
    + **定义**: 进程结束交给父进程/shell 的整数; 0 表示成功; 只有低 8 位对 `WEXITSTATUS` 可见

- [ ] **Format string / 格式串** (p.6–7):
    + **假设**: 调用 printf 族函数时
    + **定义**: `printf` 第一个参数; 普通字符原样输出, `%` 开头的**转换说明**从后续参数取值格式化

- [ ] **Variadic function / 可变参数函数** (p.6):
    + **假设**: 函数参数个数不固定时
    + **定义**: 参数个数不固定, 用 `...` 表示可变部分, 用 `stdarg.h` 读取; `printf`/`scanf` 都是

- [ ] **C string / C 字符串** (p.13):
    + **假设**: 用 char 数组表示文本时
    + **定义**: 以 `'\0'` 结尾的 `char` 数组; 长度指数组中 `'\0'` 之前的字符数; C **没有** `string` 类型

- [ ] **Pass-by-value / 传值** (p.17):
    + **假设**: C 函数调用时
    + **定义**: 实参值复制给形参, 函数内改形参不影响实参; C 只有这一种; 用指针模拟引用

- [ ] **void \* / 通用指针** (p.15):
    + **假设**: 需要与任意对象指针互转时
    + **定义**: 可持有任意对象指针, 也可赋给任意对象指针; 不能解引用; C 中无需强制转换

- [ ] **Memory leak / 内存泄漏** (p.15–16):
    + **假设**: 已分配块失去所有引用时
    + **定义**: 已分配块失去所有指针引用, 无法 `free`, 但内核仍认为被占用

- [ ] **Dangling pointer / 悬垂指针** (p.15–16):
    + **假设**: 指针所指对象已被 free 时
    + **定义**: 指向已释放内存的指针; 解引用是 UB

- [ ] **File stream / 文件流** (p.18–20):
    + **假设**: 使用 stdio 的 FILE 接口时
    + **定义**: `FILE *` 表示的带缓冲 I/O 通道; 层叠在内核文件描述符之上; 预定义 `stdin`/`stdout`/`stderr`

- [ ] **File descriptor / 文件描述符** (p.22):
    + **假设**: 文件已被 open 后
    + **定义**: 内核给已打开文件的**小非负整数**句柄; 0/1/2 分别是 stdin/stdout/stderr

- [ ] **fopen mode / 打开模式** (p.19):
    + **假设**: 用 fopen 打开普通文件时
    + **定义**: `r` 只读 (不存在则失败); `w` 只写并**截断**; `a` 追加; `r+` 读写不截断; `w+` 读写并截断; `a+` 读写追加

- [ ] **open flags / 打开标志** (p.22):
    + **假设**: 在 Linux 上调用 open 时
    + **定义**: 用按位或组合: `O_RDONLY`(0), `O_WRONLY`(1), `O_RDWR`(2), `O_CREAT`(64), `O_EXCL`(128), `O_TRUNC`(512), `O_APPEND`(1024); `mode` 仅在 `O_CREAT` 时相关

- [ ] **\_Bool / bool** (p.28):
    + **假设**: 使用 C99 或更新标准时
    + **定义**: C99 布尔类型; `<stdbool.h>` 定义 `bool`$\to$`_Bool`, `true`$\to$1, `false`$\to$0; 传统上 0 与 `NULL` 为假

- [ ] **printf 返回输出字节数 (p.6)**:
    + **假设**: 成功写出, 无 I/O 错误
    + **结论**: 返回写入字符数 (不含 `'\0'`, 本来也不写); 出错返回负值; 例 `%4d` 打 10 时整串 58 字节

- [ ] **字段宽度是下界 (p.7)** `(自拟)`:
    + **假设**: `%wd` 打印 $L$ 位数字
    + **结论**: 输出长度 $\max(w,L)$, 不截断; 例 `%4d` 打 12345 输出 5 字符

- [ ] **printf/scanf 的 %f 不对称 (p.7–8)** `(自拟)`:
    + **假设**: `printf` 走默认实参提升, `scanf` 收指针
    + **结论**: `printf` 的 `%f` 接受 `double` (float 自动提升); `scanf` 的 `%f` 要 `float *`, `%lf` 要 `double *`

- [ ] **scanf 返回成功赋值项数 (p.8)**:
    + **假设**: 格式串有 $k$ 个转换
    + **结论**: 返回 $0..k$; 第一个转换前就失败/EOF 返回 `EOF`; 失败项保持原值

- [ ] **sprintf 边界条件 (p.9)** `(自拟)`:
    + **假设**: 返回 $n$, 缓冲容量 $C$
    + **结论**: 不溢出 $\iff n+1\le C$; 溢出后返回值仍报「本该写多少」, 但已 UB, 应改用 `snprintf`

- [ ] **float 约 7 位有效数字 (p.9)** `(自拟)`:
    + **假设**: 十进制数需要 $d>7$ 位有效数字
    + **结论**: `float` 只能存最近可表示值; 例 98.654321 存为 98.65431976318359, `%f` 显示 98.654320

- [ ] **C89 先声明后语句 (p.10–11)**:
    + **假设**: 使用 C89 语法
    + **结论**: 块内声明必须在所有语句之前; `printf` 后写 `int x;` 非法 (C99 起允许)

- [ ] **for 内声明的作用域 (p.12)** `(自拟)`:
    + **假设**: C99 写法 `for (int i = 0; ...)`
    + **结论**: `i` 作用域限于该 `for` 语句 (含循环体); 循环后引用是未声明

- [ ] **字符串长度与存储 (p.13)**:
    + **假设**: C 字符串长度 $n$
    + **结论**: 至少占 $n+1$ 字节 (含 `'\0'`); 只分配 $n$ 字节则 `strlen` 越界读

- [ ] **strlen vs sizeof (p.13)** `(自拟)`:
    + **假设**: `char s[] = "hello"`, `char *p = "hello"`
    + **结论**: `sizeof(s)=6`, `strlen(s)=5`; `sizeof(p)` 是指针大小 (8), `strlen(p)=5`

- [ ] **strcmp 返回 0 才相等 (p.13)**:
    + **假设**: 按字节字典序比较
    + **结论**: $<0$/$0$/$>0$; `if (strcmp(a,b))` 为真表示**不**等

- [ ] **strtok 修改原串 (p.14)** `(自拟)`:
    + **假设**: `s1` 可写
    + **结论**: 每个分隔符首个字节被改写为 `'\0'`; 对字符串字面量调用是 UB; 且最后一个 token 可能含 `'\n'` (fgets 保留换行)

- [ ] **strtok 不可重入 (p.14)** `(自拟)`:
    + **假设**: 内部用静态变量保存位置; 嵌套两层循环
    + **结论**: 内层覆盖外层状态, 结果错误; 用 `strtok_r` 并把 `saveptr` 放栈上

- [ ] **malloc 乘法溢出 (p.15–16)** `(自拟)`:
    + **假设**: `n` 为 `int`, `sizeof(int)=4`, `size_t` 32 位
    + **结论**: `sizeof(int)*n` 在 $n=2^{30}$ 时模 $2^{32}$ 得 0, `malloc(0)` 后写入越界; 用 `calloc` 或先检查 $n\le\text{SIZE\_MAX}/4$

- [ ] **无指针 swap 无效 (p.17)**:
    + **假设**: `void swap(int x, int y)`; 调用 `swap(a,b)`
    + **结论**: `a,b` 不变; 传值只改副本

- [ ] **数组形参退化为指针 (p.17)** `(自拟)`:
    + **假设**: `void f(int a[10])`
    + **结论**: 等价 `int *a`; 函数内 `sizeof(a)` 是指针大小, 必须另传长度

- [ ] **fgetc 必须用 int 接收 (p.19)**:
    + **假设**: 字节 0..255 与 `EOF`(-1) 共 257 种状态
    + **结论**: `char` 无法区分 `0xFF` 与 `EOF`; 用 `int`

- [ ] **fgets 至多读 count-1 字符 (p.19)**:
    + **假设**: `char buf[count]`
    + **结论**: 最多 `count-1` 字符 + `'\0'`; 行更长则截断, 剩余留在流中, 下次继续

- [ ] **write 可能短写 (p.23)** `(自拟)`:
    + **假设**: 请求写 `size` 字节 (管道/磁盘满/信号)
    + **结论**: 返回值可 $0<n<\text{size}$; 必须循环直到写完; `EINTR` 应重试, 返回 0 视为错误

- [ ] **read 返回 0 只表示 EOF (p.23)** `(自拟)`:
    + **假设**: 普通文件, 读 `size` 字节
    + **结论**: 返回实际字节数, 可小于 `size`; 0 表示到末尾; 读文件要循环到 0

- [ ] **argc = 参数个数 + 1 (p.26–27)** `(自拟)`:
    + **假设**: 用户写 $k$ 个参数
    + **结论**: `argc=k+1`; `argv[0]` 是程序名; `argv[argc] == NULL`; 例 `./a.out 12 abc 43 def` 时 `argc=5`

- [ ] **\_Bool 归一化 (p.28)** `(自拟)`:
    + **假设**: 赋任意标量给 `_Bool`
    + **结论**: 非 0 变 1, 0 变 0; 例 `bool b = 42` 后 `b == 1`

- [ ] **条件只看是否为 0 (p.28)** `(自拟)`:
    + **假设**: `if (e)` 中 `e` 为标量
    + **结论**: `e==0` 为假, 否则为真; 故 `if (x = 1)` 恒真, `if (x = 0)` 恒假

- [ ] **Operating system / 操作系统** (p.5):
    + **假设**: 讨论单机通用 OS 时
    + **定义**: 控制应用程序执行的**程序**; 两大功能: 资源管理器 (CPU/内存/磁盘/文件, 在冲突请求间做高效且公平的裁决) + 应用与硬件之间的接口 (提供 API, 简化开发)

- [ ] **Concurrent / 并发** (p.8):
    + **假设**: 存在多个执行流时
    + **定义**: 多个执行流在同一时间段内都处于进行中; 单核交替, 多核可真正同时

- [ ] **Von Neumann model / 冯·诺依曼模型** (p.10):
    + **假设**: 讨论通用计算机的执行模型时
    + **定义**: 指令与数据同存内存, CPU 取指执行; 因此要执行的内容必须先驻留物理内存

- [ ] **Private address space / 私有地址空间** (p.11):
    + **假设**: 多进程共享同一物理内存时
    + **定义**: 每进程独占的虚拟地址范围; 由 OS + MMU 映射到共享物理内存, 进程间隔离

- [ ] **Synchronization primitive / 同步原语** (p.12):
    + **假设**: 共享数据被并发访问时
    + **定义**: 协调并发访问的原语: 互斥锁 (mutex), 条件变量 (condition variable), 信号量 (semaphore)

- [ ] **File system / 文件系统** (p.14):
    + **假设**: 管理磁盘等持久存储时
    + **定义**: 管理存储磁盘的 OS 组件; 把物理介质抽象为**文件**, 提供统一逻辑视图, 并映射文件到物理介质

- [ ] **Protection / 保护** (p.16):
    + **假设**: 多用户/多进程共存时
    + **定义**: 防止执行流访问不该访问的资源 (别的进程内存, 别人文件, 内核数据)

- [ ] **Kernel mode / 内核态** (p.20):
    + **假设**: CPU 提供特权级时
    + **定义**: 又称 privilege/supervisor mode; 最高特权, 可执行任意指令 (含特权指令)

- [ ] **Privileged instruction / 特权指令** (p.20):
    + **假设**: CPU 支持双模式时
    + **定义**: 只能在内核态执行的指令 (关中断, 改页表基址, 直接 I/O); 用户态执行触发异常

- [ ] **Monolithic architecture / 单体架构** (p.22):
    + **假设**: 讨论把组件全放内核的设计时
    + **定义**: 所有组件都在内核, 无清晰模块接口, 交织成一个特权态大程序; 组件间可直接函数调用, 数据直接共享

- [ ] **Layered architecture / 分层架构** (p.24):
    + **假设**: 讨论按层组织的设计时
    + **定义**: 功能相近的组件编成模块, 逐层叠放; 每层只与紧邻上下层通信; 请求可能穿过多层

- [ ] **Information hiding / 信息隐藏** (p.25):
    + **假设**: 讨论层间接口时
    + **定义**: 每层只暴露接口, 隐藏实现; 上层只知紧邻下层接口

- [ ] **VMM / 虚拟机监控器 (hypervisor)** (p.26):
    + **假设**: 讨论硬件虚拟化时
    + **定义**: 虚拟化硬件资源, 让每个 guest OS 以为自己独占机器; 可跑在 host OS 之上 (用户态) 或并入 host 内核; 本质是「OS for OSs」

- [ ] **Kernel module / 内核模块** (p.29):
    + **假设**: 讨论单体内核的扩展方式时
    + **定义**: 可独立编译, 按需加载进内核的代码, 通过明确定义的受保护接口与其他模块交互; 现代 OS 仍以单体为底 + 模块

- [ ] **资源管理器必然要做策略 (p.5)** `(自拟)`:
    + **假设**: 资源有限, 请求之和超过可用量
    + **结论**: 必须排序与分配, 即必须实现策略; 不存在「不选择」的实现

- [ ] **四条核心服务各自独立 (p.6)** `(自拟)`:
    + **假设**: 服务为运行应用/共享内存/应用交互/持久数据
    + **结论**: 分别对应 Lec04–06 / Lec10–13 / Lec07–09 / Lec14, 缺一不可互相推出

- [ ] **Crux 是 how 不是 why (p.7)**:
    + **假设**: 所有 OS 的 why 相同 (更易用更安全)
    + **结论**: 课程主线是 mechanism + policy + hardware support + efficiency 四问

- [ ] **单核并发可行 (p.9)** `(自拟)`:
    + **假设**: 单 CPU, $n$ 进程, 时间片 $q$, 切换开销 $c$
    + **结论**: 每轮墙钟 $\approx n(q+c)$, 每进程每轮得 $q$; 例 $n=1000$, $q=10$ ms, $c=0.1$ ms 时一轮约 10.1 s

- [ ] **不合作进程也须能被夺回 CPU (p.9)** `(自拟)`:
    + **假设**: 进程死循环且不 trap; 无定时器中断
    + **结论**: OS 永不能拿回 CPU; 故定时器中断是必需机制

- [ ] **受限操作必须内核代做 (p.9)** `(自拟)`:
    + **假设**: 用户态要读磁盘
    + **结论**: 特权指令在用户态被拒, 只能系统调用; 否则可绕过权限

- [ ] **超额分配可行的条件 (p.11)** `(自拟)`:
    + **假设**: 各进程工作集 $W_i$, 物理内存 $M$
    + **结论**: $\sum W_i\le M$ 时无换页; 否则必然换页, 可能抖动

- [ ] **未同步读-改-写会丢失更新 (p.12)** `(自拟)`:
    + **假设**: 两线程各执行一次 `balance = balance + 50`, 初值 100
    + **结论**: 存在交错使终值为 150 而非 200 (两者都读到 100)

- [ ] **纯软件检查-后-动作在多核无法互斥 (p.13)** `(自拟)`:
    + **假设**: 两核读锁变量后写占用, 无原子指令
    + **结论**: 两核可能都读到空闲并同时进入临界区; 需 test-and-set 等原子指令

- [ ] **按名访问需要持久索引 (p.15)** `(自拟)`:
    + **假设**: 文件按名字打开, 重启后仍要能找到
    + **结论**: 磁盘上必须持久保存「名字 $\to$ 数据块位置」映射 (目录 + inode)

- [ ] **块大小决定指针开销 (p.15)** `(自拟)`:
    + **假设**: 文件 1 MiB, 块 4 KiB, 指针 4 B
    + **结论**: 256 个数据块, 指针共 1 KiB, 一级索引够; 块改 1 KiB 则需 4 KiB 指针, 需多级

- [ ] **双模式是保护的必要条件 (p.20)** `(自拟)`:
    + **假设**: 用户程序可能恶意
    + **结论**: 无模式位则用户可关中断/改页表/直接 I/O, 保护失效; 故至少两级特权必需

- [ ] **模式切换不等于上下文切换 (p.20–21)** `(自拟)`:
    + **假设**: 进程调用 `getpid`, 内核立即返回
    + **结论**: 2 次模式切换, 0 次上下文切换; 进程未变

- [ ] **系统调用不是普通函数调用 (p.21)** `(自拟)`:
    + **假设**: 应用调用 `write`
    + **结论**: 需特权级切换, 内核栈, 系统调用号/参数 ABI, 内核校验; 普通调用只改 PC/栈

- [ ] **printf 不一定触发系统调用 (p.21)** `(自拟)`:
    + **假设**: 输出到终端, 缓冲未满
    + **结论**: 只写用户态缓冲; 缓冲满/换行/`fflush`/退出时才 `write`

- [ ] **单体高效来自无模式切换 (p.22–23)** `(自拟)`:
    + **假设**: 两内核组件频繁交换数据
    + **结论**: 普通函数调用 (ns 级) 远快于跨特权消息传递 (µs 级)

- [ ] **分层延迟下界 (p.24–25)** `(自拟)`:
    + **假设**: $k$ 层, 每次跨层开销 $c$
    + **结论**: 往返至少 $2kc$; 例 $k=6$, $c=0.5$ µs 时 $\ge6$ µs

- [ ] **微内核切换次数是单体 2 倍 (p.27–28)** `(自拟)`:
    + **假设**: 单体 `read` 2 次切换; 微内核经 server 转发 4 次
    + **结论**: 多付 $2t$; 例 $t=1$ µs 时单体 2 µs, 微内核 4 µs

- [ ] **动态加载省内存 (p.30)** `(自拟)`:
    + **假设**: 全静态内核 200 MiB, 实际需要 60 MiB 模块
    + **结论**: 省 140 MiB 常驻内存; 代价是首次加载延迟与版本匹配

- [ ] **现代 OS 是混合形态 (p.30, p.33)** `(自拟)`:
    + **假设**: 内核态单地址空间 + 模块接口 + 分层子系统
    + **结论**: 不能简单归为纯单体或纯分层; 是「单体 + 模块 + 分层思想」

- [ ] **fork 复制地址空间 (code example)**:
    + **假设**: 全局 `c=100`, `fork` 后父子各自判断 `c==100`
    + **结论**: 父子都打印 `X`; 变量副本独立

- [ ] **SIGSEGV 处理函数返回会重试 (code example)** `(自拟)`:
    + **假设**: 同步异常由当前指令触发, 处理函数不修复映射
    + **结论**: 返回后重执行同一条指令, 再次异常, 无限循环; 需修复映射或 `siglongjmp` 跳走

- [ ] **被信号杀死的退出状态是 128+n (code example)** `(自拟)`:
    + **假设**: 进程被信号 $n$ 终止, shell 用 8 位状态
    + **结论**: 报告 $128+n$; 对 `SIGSEGV` ($n=11$) 得 139

### Lec04 进程抽象 (Process Abstraction)

- [ ] **Process table** / **ready list** / **Current** (p.12-13):
    + **定义**: 进程表按 PID 存 PCB 指针 (Linux 为哈希表); ready list 与 blocked list 按状态串链表存放**未在跑**的进程引用.
    + **约定**: `Current` 指向正在跑的 PCB, **per core** (每核一份).
    + **注**: 同一 PCB 可同时被进程表与某个链表引用; 「完全终止」= 从进程表移除 + 释放资源.

- [ ] **fork 计数** (p.20-22; 自拟):
    + **假设**: 从 1 个进程开始, 顺序执行 $n$ 次未被 `if` 过滤且都成功的 `fork()`.
    + **结论**: 结束时有 $2^{n}$ 个进程; 打印标记 $2^{n}$ 次. 若有条件过滤, 只对进入该分支的进程翻倍 — 应画进程树数「落在同一语句上的进程数」.

- [ ] **父子变量副本独立** (p.20; 自拟):
    + **假设**: `c` 在 `fork` 前为 100, 父进程 `fork` 后写 `c=200`.
    + **结论**: 子进程仍读到 100; 两进程的 `c` 虚拟地址相同, 物理页不同.

- [ ] **exec 覆盖** (p.22; 自拟):
    + **假设**: 子进程在 `pid==0` 分支里成功 `execvp`.
    + **结论**: 子进程不再执行 `exec` 之后的语句, 故 p.22 的题是 1X 1Y; 若 `exec` 失败则变成 1X 2Y.

- [ ] **blocked 不能直接到 running** (p.9, p.26-27):
    + **结论**: `blocked` 的唯一出边是到 `ready`; 要到 running 必经 ready.
    + **理由**: 单核下 running 至多一个; 且若允许直通就绕过了调度器.

- [ ] **Suspended Blocked 事件完成后只到 Suspended Ready** (p.27):
    + **结论**: 事件完成只解除「等」, 不解除「被挂起」; 必须先 resume 才回到可被调度的 Ready.

- [ ] **Direct execution** / **直接执行** (p.12):
    + **定义**: 用户程序**直接在真实 CPU 上**执行, 不是仿真一颗虚拟 CPU; 虚拟化是**时间复用** (跑一个, 停下, 跑另一个).
    + **Crux**: 如何透明地暂停/恢复? 直接执行时如何夺回 CPU?

- [ ] **Exception 三分类** (p.21):
    + **fault**: 指令**执行前**检测到, 部分可修正后恢复 (page fault, segmentation fault).
    + **trap**: 指令**执行完之后立即**检测到, 处理后继续 (`INT` 指令).
    + **abort**: 不可恢复 (double fault).

- [ ] **mode switch $\ne$ context switch** (p.14; 自拟):
    + **假设**: 一次 `getpid()`, 无调度介入.
    + **结论**: 有 2 次 mode switch (user→kernel→user), **0 次** context switch; 反之 context switch **必**伴随至少 2 次 mode switch (切换代码全是特权指令).
    + **记法**: 进内核不等于换进程; 换进程一定要先进内核.

- [ ] **fault 重做本条 / trap 做下一条** (p.21; 自拟):
    + **假设**: 硬件转入处理程序前把返回地址压栈, `IRET` 弹回 PC.
    + **结论**: fault 压的是**出错指令**地址 → 处理后**重做本条**; trap 压的是**下一条**地址 → 处理后**做下一条**; 异步中断在当前指令完成后响应 → 也做下一条.

- [ ] **缺页必须重做, 除零不能重做** (p.21, p.29; 自拟):
    + **假设**: fault 可修复的充要条件是处理程序在返回前消除故障条件.
    + **结论**: 缺页/软件 TLB miss 装页或填 TLB 后重做同一条; 除零与段错误不可修复, 故 OS 投 `SIGFPE` / `SIGSEGV`, 默认终止, 绝不盲目重做 (否则活锁).

- [ ] **TLB miss 通常不是异常** (p.21; 自拟):
    + **假设**: TLB 由 MMU 硬件管理 (x86).
    + **结论**: miss 只表示翻译没缓存, 由硬件 page walk 填好后**指令照常完成**, 无 trap, 不涉及「重做哪条」; 只有**软件管理 TLB** 的架构才 trap 并重做本条.

- [ ] **量子与利用率** (p.18; 自拟):
    + **假设**: 量子 $q$, 每次切换直接开销 $c$, 忽略其他开销.
    + **结论**: CPU 用于用户代码的比例 $U = q/(q+c)$, 随 $q$ 单调递增, $q\to 0$ 时 $\to 0$, $q\to\infty$ 时 $\to 1$.

- [ ] **定时器给出有界失控时间** (p.19; 自拟):
    + **假设**: timer 周期 $T$, 中断响应加处理加决策耗时上界 $D$, 用户态不能关中断.
    + **结论**: 任一进程连续占用 CPU $\le T+D$; 仅靠「等 syscall」对死循环进程无效.

- [ ] **两阶段保存顺序不可交换** (p.16; 自拟):
    + **假设**: 阶段 1 把用户寄存器压到当前内核栈; 阶段 2 把内核寄存器存 PCB 并换栈.
    + **结论**: 阶段 1 必须在阶段 2 之前, 否则压栈目标已变成新进程的栈, 旧现场丢失且污染新进程.

- [ ] **Processor scheduling** / **处理器调度** (p.5):
    + **定义**: 选择下一个由处理器服务的进程/线程的活动.
    + **影响**: 用户 QoS 与体感性能; 资源有效利用 (切换昂贵); 系统吞吐.

- [ ] **三级调度** (p.6):
    + **长程 (job)**: 是否创建新进程, 控制多道程度; **中程 (medium)**: 哪些进程可竞争处理器, 涉及换入换出; **短程 (short-term)**: 下一个跑谁 (本讲范围).

- [ ] **五个指标** (p.7-8):
    + **turnaround** $= T^{\text{done}} - T^{\text{arr}}$; **waiting** $=$ 在就绪队列等待时间之和; **response** $= T^{\text{first}} - T^{\text{arr}}$; **throughput** $=$ 单位时间完成数; **fairness** $=$ 同类同等对待且无进程被无限推迟.
    + **目标**: 前三者最小化, throughput 最大化, fairness 避免 starvation.

- [ ] **Priority scheduling** (p.27):
    + **定义**: 每进程/线程一个优先级号, 调度器选优先级更高者.
    + **静态 vs 动态**: 静态实现简单但不适应环境且可饿死; 动态适应性强但每次决策开销大.

- [ ] **FSS** (p.35):
    + **定义**: 基于**用户/组**权重做调度, 对超额者少给, 不足者多给.
    + **动机**: 按 per-process 平均会让多开进程的用户/应用多占份额.

- [ ] **Lottery scheduling** (p.36):
    + **定义**: 按份额发票, 每次随机抽一张, 持中奖票者得 CPU.
    + **份额**: 100 张票里拿 10 张 = 10% 份额.

- [ ] **单队列 vs 多队列 (多核)** (p.38-41):
    + **单队列**: 所有核共享一个 ready 队列; 缺陷是锁争用随核数增长 + 破坏 cache affinity (作业在核间弹跳).
    + **多队列**: 每核一个队列, 按启发式分配; 优点是少争用 + 保亲和; 问题是 load imbalance, 用 **work stealing** 迁移, 阈值是「黑色艺术」.

- [ ] **本讲统一 workload 的手算结果** (p.13-24; RR $q{=}2$ 为自拟):
    + **设定**: A(0,3) B(2,6) C(4,4) D(6,5) E(8,2), 新进程在时钟滴答前到达.
    + **平均周转**: FIFO 8.6; SJF 7.6; HRRN 8.0; STCF 7.2; RR($q{=}1$) 10.8; RR($q{=}2$) 10.0.
    + **平均响应**: 4.6 / 3.6 / 4.0 / 2.0 / 0.8 / 1.8.

- [ ] **SJF 最优性** (p.16; 自拟):
    + **假设**: $n$ 个作业**同时**到达, 非抢占, 忽略切换开销.
    + **结论**: 按 burst 升序执行使平均周转 (等价平均等待) 最小; 交换逆序对严格降低目标值.

- [ ] **STCF 最优性** (p.20; 自拟):
    + **假设**: 任意到达时刻, burst 已知, 允许抢占, 切换开销为 0.
    + **结论**: 每时每刻跑剩余时间最短者, 使平均周转最小 (即 SRPT 最优性); 现实因抢占有代价且 burst 未知, 只作理论基准.

- [ ] **SJF 可饿死 / HRRN 不饿死** (p.17-18; 自拟):
    + **假设**: 作业无限到达.
    + **结论**: SJF 下可构造「总有更短作业」使某长作业永不入选; HRRN 的优先级 $1+w/s$ 随 $w$ 严格递增且趋于无穷, 故长作业等待有界.

- [ ] **RR 的响应上界** (p.24; 自拟):
    + **假设**: 队列恒有 $n$ 个作业, 量子 $q$, 切换开销 $c$.
    + **结论**: 新入队作业的响应 $\le (n-1)(q+c)+c$, 忽略 $c$ 即 $(n-1)q$ — 响应随负载线性变差.

- [ ] **量子极大时 RR 退化为 FIFO** (p.25):
    + **假设**: 所有 burst $\le q$.
    + **结论**: 量子到期永不发生, 抢占消失, 调度顺序与 FIFO 相同.

- [ ] **MLFQ 的 gaming 与修正** (p.32-33; 自拟):
    + **假设**: 规则为「量子未用完就主动让出则留同层」.
    + **结论**: 纯 CPU-bound 进程在每轮量子到期前 `yield` 即可永久留在最高层; 修正为按**累计 allotment** 降级, 并周期把**所有**进程 boost 回最高层, 且层越低量子越大 ($2^{k-i}$, 总配额 $q_{\min}(2^k-1)$).

- [ ] **彩票调度的期望份额** (p.36-37; 自拟):
    + **假设**: 共 $T$ 张票, 进程 $i$ 持 $t_i$ 张, 每次独立均匀抽一张.
    + **结论**: 每次中奖概率 $t_i/T$, $N$ 次期望中奖 $N t_i/T$; 长期份额 $\to t_i/T$ (大数定律), 方差 $\propto 1/N$. 例: 75/25 的 20 次抽样得 16:4, 属正常抖动.

- [ ] **CFS 份额与权重成正比** (p.44; 自拟):
    + **假设**: $n$ 个可运行进程, 权重 $w_i$, 忽略切换与唤醒延迟.
    + **结论**: 长期份额为 $w_i/\sum_j w_j$; 例: 8 个权重 1 + 1 个权重 2 → 各 $1/10$ 与 $2/10$.

- [ ] **周转与响应不可兼得** (p.26; 自拟):
    + **假设**: 单核, burst 已知, 作业集合固定.
    + **结论**: 本 workload 上 STCF 周转最优 ($7.2$) 但响应 $2.0$; RR($q{=}1$) 响应最优 ($0.8$) 但周转 $10.8$ — 不存在同时最优者; 这正是 MLFQ 要折中的 Crux.

### Threads & Concurrency Intro (Lec07)

- [ ] **L07-01 — 执行线程 (thread of execution)**:
    + **定义**: 在应用**进程内部**, 完成某个任务的一段**指令序列**; 传统进程可视为「只有一个执行线程的进程」
    + **注**: 线程不是新资源, 而是把进程里本来就有的「执行流」显式化
    + **来源**: Lec07 §2.1 (p.6)

- [ ] **L07-02 — 多线程进程 (multithreaded process)**:
    + **定义**: 一个进程内有**多条执行线程**; 同进程线程**可并发执行**, 并**共享**该进程的地址空间与其他全局信息
    + **注**: 线程是「进程内的实体 (an entity within a process)」
    + **来源**: Lec07 §2.1 (p.6)

- [ ] **L07-03 — 每线程私有状态 (per-thread state)**:
    + **定义**: 为支持多线程, 系统必须给每条线程: **程序计数器 (program counter, PC)** / **私有寄存器组** / **栈 (stack) 与内核栈 (kernel stack)** / **线程控制块 (Thread Control Block, TCB)**
    + **共享**: 代码段, 数据段, 堆, 打开的文件, 全局变量, 信号处理函数
    + **来源**: Lec07 §2.4 (p.8)

- [ ] **L07-04 — 线程状态 (thread states)**:
    + **定义**: 与进程同构的五态: **new / ready / running / blocked / terminated**
    + **注**: blocked 不占 CPU; terminated 后 TCB 可能仍待 `pthread_join` 回收
    + **来源**: Lec07 §2.5 (p.8)

- [ ] **L07-05 — POSIX 线程 (POSIX Threads, Pthreads)**:
    + **定义**: IEEE **1003.1c** 的线程创建与同步 API 标准; 只规定**行为**, 实现由库开发者决定
    + **要求**: 处理器寄存器, 栈, **信号掩码 (signal mask)** 由每线程独立维护; 并规定信号投递与**线程取消 (thread cancellation)** 模式
    + **来源**: Lec07 §4.1 (p.10)

- [ ] **L07-06 — 轻量进程 (lightweight process, LWP)**:
    + **定义**: Linux 把每个 pthread 实现为一种与其他进程共享资源的 task; 同应用 LWP 共享地址空间, 打开文件, 全局变量, 堆
    + **实现**: 用 **`clone()`** 而非 `fork()`, 以 `CLONE_VM` / `CLONE_FILES` / `CLONE_SIGHAND` / `CLONE_THREAD` 等标志指定共享哪些资源
    + **注**: 调度器**不区分**线程与进程, 都当 task
    + **来源**: Lec07 §4.6 (p.16)

- [ ] **L07-07 — 竞态条件 (race condition)**:
    + **定义**: 多条线程**并发访问并修改**同一共享数据, 且执行结果依赖访问发生的**特定次序 (a race)** 的情形
    + **后果**: **非确定性计算 (non-deterministic computation)** — 结果未知, 且多次运行很可能不同
    + **三要素**: 多执行流 + 共享可变数据 + 缺同步
    + **来源**: Lec07 §5.5 (p.20)

- [ ] **L07-08 — 临界区 (critical section, CS)**:
    + **定义**: 修改**特定共享数据**的代码块; 必须被保护 (guarded), 使同一时刻**至多一条线程**在内
    + **要求**: 越短越好 (它把程序串行化了)
    + **来源**: Lec07 §6.1 (p.21)

- [ ] **L07-09 — 互斥 (mutual exclusion)**:
    + **定义**: 临界区内的共享数据以**互斥方式**访问 — 同一时刻只允许一条线程; 胜者相当于「锁住」数据, 他者等解锁
    + **别名**: **串行化访问 (serialized access)**
    + **来源**: Lec07 §6.2 (p.22)

- [ ] **L07-10 — 原子操作 (atomic operation)**:
    + **定义**: 不能被中途打断的操作; 硬件保证「要么全做完, 要么一点没做」
    + **注**: 复杂临界区 (如链表遍历) 无法变成一条原子指令, 故**仅有原子操作不够**
    + **来源**: Lec07 §7 (p.23)

- [ ] **L07-11 — 控制同步 (control synchronization)**:
    + **定义**: 线程 A 必须等另一条线程完成某动作后才继续; 与「互斥」(不能同时) 相对, 它约束的是**先后**
    + **工具**: 条件变量, 信号量 (Lec08)
    + **来源**: Lec07 §8 (p.24)

- [ ] **L07-12 — `x++` 被拆成三条动作 (自拟)**:
    + **假设**: `x++` 编译为 `read x to reg` / `inc reg` / `store reg to x`; 两线程各执行一次, `x` 初值 10
    + **结论**: 终值可能是 **11 或 12**; 11 来自**丢失更新 (lost update)**, 后写者覆盖先写者
    + **来源**: Lec07 §5.1–5.2 (p.18–19)

- [ ] **L07-13 — 20 种交错里只有 2 种正确 (自拟)**:
    + **假设**: 两条各 3 条指令的序列**保持程序顺序**, 任意交错等概率
    + **结论**: 洗牌数 $\binom{6}{3}=20$; 只有「一条完整跑完 (含 store) 另一条才开始 read」的 **2** 种得 12; 其余 **18** 种得 11; 故 $P(\text{正确})=2/20=10\%$
    + **来源**: Lec07 §5.4

- [ ] **L07-14 — 单核也会出竞态 (自拟)**:
    + **假设**: 单核 + **抢占式**调度 (时间片中断)
    + **结论**: 只要切换点落在 read 与 store 之间, 同样产生 11; 「只有多核才要同步」是错的
    + **来源**: Lec07 §5.3 (p.19)

- [ ] **L07-15 — 线程切换不必换地址空间 (自拟)**:
    + **假设**: 两线程同属一进程, 共享同一页表; 忽略 PCID 等地址空间标签
    + **结论**: 线程切换**不必**重装页表基址寄存器, **不必**刷 TLB; 跨进程切换则必须 (或依赖 ASID)
    + **推论**: 这是线程切换比进程切换便宜的机制性原因; 但共享地址空间意味着**无隔离**
    + **来源**: Lec07 §2 命题 2.1

- [ ] **L07-16 — 原子指令不足以消除竞态**:
    + **假设**: 临界区包含多条指令 (遍历, 分支, 多次访存)
    + **结论**: 硬件只能让**单条**指令原子, 无法让整段代码原子; 必须由锁等机制把一段代码变成互斥区
    + **来源**: Lec07 §7 (p.23)

- [ ] **L07-17 — 线程与进程的对照 (自拟)**:
    + **假设**: 同一台机器上比较「一个进程一条线程」与「一个进程多条线程」两种组织
    + **结论**: 进程是**资源分配与保护**单位 (独立地址空间); 线程是**调度与执行**单位 (共享地址空间). 线程崩溃可拖死整个进程; 线程通信免 IPC 但需同步
    + **来源**: Lec07 §2.2

- [ ] **L07-18 — Amdahl 上界 (自拟)**:
    + **假设**: 可并行部分占 $p$, 核数 $n$, 忽略同步与调度开销
    + **结论**: 加速比 $\le 1/((1-p)+p/n)$; 例 $p=0.9,n=4$ 时上界约 $3.08$, 不是 4
    + **来源**: Lec07 §3.4

- [ ] **L07-19 — `main` 返回会杀掉所有线程 (自拟)**:
    + **假设**: `main` 用 `return 0;` 退出, 尚有未 `join` 的工作线程
    + **结论**: 等价于 `exit(0)`, **整个进程**结束, 所有线程被终止; 故 `main` 必须 `pthread_join` 每条线程或自己 `pthread_exit`
    + **来源**: Lec07 §4.3

- [ ] **L08-01 — 锁 (lock)**:
    + **定义**: 标记临界区起止的数据结构; 只有 **available (free)** 与 **held (locked/acquired)** 两态
    + **语义**: `acquire` 仅在 free 时原子置 held 并返回, 否则**不返回**; `unlock` 置回 free (并唤醒一个等待者)
    + **来源**: Lec08 §2 (p.5–6)

- [ ] **L08-02 — 关中断 (disabling interrupts)**:
    + **定义**: 在临界区内屏蔽中断, 使调度器不被触发, 当前线程不被抢占
    + **限制**: 只在**单核**有效; 仅内核特权态可用; 长时间关中断伤害响应性
    + **来源**: Lec08 §3.1 (p.7)

- [ ] **L08-03 — 测试并设置 (Test-and-Set, TAS)**:
    + **定义**: 原子指令, **同时**完成「读旧值 + 写新值 + 返回旧值」; 返回 0 表示「原来空闲, 我拿到了」
    + **来源**: Lec08 §3.2 (p.8)

- [ ] **L08-04 — 比较并交换 (Compare-and-Swap, CAS)**:
    + **定义**: 原子指令, 仅当当前值 $=$ `expected` 时写入 `new`, 但**总是返回当前值**; Intel IA-32/IA-64 的 `CMPXCHG`
    + **与 TAS**: 两者能力等价 (都是原子的条件写); CAS 更适合无锁数据结构
    + **来源**: Lec08 §3.2–3.3 (p.8, p.11)

- [ ] **L08-05 — 自旋锁 (spin-lock) 与忙等 (busy waiting)**:
    + **定义**: 用 `while` 循环反复测试锁变量、不放弃 CPU 直到拿到锁; 该等待叫忙等/自旋等待
    + **来源**: Lec08 §3.4 (p.9–10)

- [ ] **L08-06 — 互斥锁 (mutex)**:
    + **定义**: POSIX `pthread_mutex_t`; `pthread_mutex_lock` 在锁不可用时由 OS 把调用线程转为 **blocked** (不占 CPU); `pthread_mutex_unlock` 释放并唤醒一个
    + **所有权 (ownership)**: 有 owner, 必须由加锁的**同一线程**解锁; `pthread_mutex_trylock` 为非阻塞试锁
    + **来源**: Lec08 §4 (p.13)

- [ ] **L08-07 — 条件变量 (condition variable, CV)**:
    + **定义**: 专为线程间**同步**设计的数据类型; 内部有**等待队列**; 条件不满足时线程 `wait` 睡眠, 条件满足时他线程 `signal` (唤醒一个) 或 `broadcast` (唤醒全部)
    + **要点**: 每个 CV 关联一个**特定的条件/事件**
    + **来源**: Lec08 §5.2 (p.15–16)

- [ ] **L08-08 — `pthread_cond_wait` 的三步原子语义**:
    + **定义**: 调用时必须持有 mutex; 内部**原子地**: ① 释放 mutex; ② 把线程加入 CV 队列; ③ 阻塞. 被唤醒后**重新获取 mutex** 才返回
    + **含义**: `wait` 期间锁是放开的 (别人能改状态), 返回时又持有锁
    + **来源**: Lec08 §5.4 (p.17)

- [ ] **L08-09 — Mesa 语义 (Mesa semantics)**:
    + **定义**: `signal` 只把等待者从 CV 队列移到就绪/锁等待状态, **不把锁交给它**; 被唤醒者要重新竞争 mutex, 返回时**条件可能已被别人改坏**
    + **对比**: **Hoare 语义**下 `signal` 立即交接锁, 条件在返回时保证成立 (可用 `if`)
    + **来源**: Lec08 §5.5

- [ ] **L08-10 — 信号量 (semaphore)**:
    + **定义**: 含**受保护整数**的对象, 只能经两条**原子操作**访问: `sem_wait` (P/wait/down) 减 1, 减后 <0 则入队阻塞; `sem_post` (V/signal/up) 加 1, 有等待者则唤醒一个
    + **负值**: 允许为负时, $|k|$ = 等待线程数
    + **来源**: Lec08 §7.1 (p.22–23)

- [ ] **L08-11 — 二值信号量 / 计数信号量**:
    + **二值 (binary)**: 只取 0/1, 当互斥锁用; 初值 1
    + **计数 (counting/general)**: 初值 = **资源个数**, 管一组同类资源; 取资源 `wait`, 还资源 `post`
    + **来源**: Lec08 §7.2, §8.5 (p.24, p.29)

- [ ] **L08-12 — 生产者-消费者 / 有界缓冲 (producer-consumer / bounded buffer)**:
    + **定义**: 有限缓冲池被多个生产者与消费者共享; 每格存一个单位; 生产者放入下一个可用格, 消费者取出处理
    + **要求**: 互斥 + 满时不覆盖 + 空时不取空 + 信息按 FIFO 被消费 (指出队次序)
    + **来源**: Lec08 §6.1–6.2 (p.18–19)

- [ ] **L08-13 — 读者-写者 (readers-writers)**:
    + **定义**: 一组线程访问共享数据: 读者只读, 写者修改; 要求**多读者可并发**, **写者独占**, **至多一个写者**
    + **来源**: Lec08 §8.1 (p.27)

- [ ] **L08-14 — 饥饿 (starvation) 与有界等待 (bounded waiting)**:
    + **定义**: 某线程虽不被永久阻塞, 却因总被插队而**无限期推迟**; 有界等待 = 每个等待者最多等有限个别人
    + **来源**: Lec08 §2.4, §3.4

- [ ] **L08-15 — 惊群 (thundering herd)**:
    + **定义**: `broadcast` 唤醒全部等待者, 只有一个能拿到锁, 其余再睡; 造成大量无谓上下文切换
    + **取舍**: 够用就 `signal`, 不确定就 `broadcast`
    + **来源**: Lec08 §5.6

- [ ] **L08-16 — TAS 自旋锁保证互斥**:
    + **假设**: `flag` 初值 0; `TestAndSet(&flag,1)` 原子; `lock` 为 `while (TAS(&flag,1)==1);`, `unlock` 为 `flag=0`
    + **结论**: 任意时刻至多一条线程在临界区
    + **证明思路**: 返回 0 只可能来自「看到 0 并置 1」这**同一个原子步**; 此后到 `flag=0` 前无人能把它变 0
    + **来源**: Lec08 §3.2 命题 3.2

- [ ] **L08-17 — 关中断只在单核提供互斥**:
    + **假设**: $n$ 核独立执行; 中断屏蔽位**每核私有**
    + **结论**: $n=1$ 有效; $n\ge2$ **无效**, 另一核上的线程照常进临界区
    + **反例**: 两线程绑两核, 都先关中断再读同一变量, 交错照样发生
    + **来源**: Lec08 §3.1 命题 3.1

- [ ] **L08-18 — 自旋锁无有界等待 (自拟)**:
    + **假设**: TAS 自旋锁; 调度器可任意选择就绪线程; 无优先级老化
    + **结论**: 存在合法调度序列使某线程**永远**拿不到锁 (每次 `unlock` 的瞬间都不调度它)
    + **来源**: Lec08 §3.4 命题 3.4

- [ ] **L08-19 — CV 不记历史: signal 会丢**:
    + **假设**: 用 CV 等条件; 在**无等待者**时调用 `signal`
    + **结论**: 该 `signal` **什么也不发生**, 许可不被保存; 之后才 `wait` 的线程会一直睡 (lost wakeup)
    + **来源**: Lec08 §5.5 命题 5.1

- [ ] **L08-20 — `wait` 的释放与入队必须原子**:
    + **假设**: `wait` 把「释放 mutex」与「入队」拆成两步, 中间可被抢占
    + **结论**: 存在序列: A 释放锁未入队 → B 改条件并 `signal` (队列空, 丢失) → A 入队阻塞 → **永久睡**
    + **来源**: Lec08 §5.4 命题 5.1

- [ ] **L08-21 — Mesa 下必须 `while` 而非 `if`**:
    + **假设**: 有界缓冲, 容量 1, 两消费者都用 `if (count==0) wait(notEMPTY)`; 生产者放 1 个并 `signal`
    + **结论**: 被唤醒者可能在重新拿到锁前被第三者抢先取走数据, 返回后不重查 → **取空**
    + **修复**: `while` 重查谓词, 醒来条件不成立就再 `wait`
    + **来源**: Lec08 §5.5 命题 5.2

- [ ] **L08-22 — 何时必须 `broadcast` (自拟)**:
    + **假设**: 一次状态变化可能让**多个**等待者的谓词同时为真, 或一个 CV 上混有两类等待
    + **结论**: `signal` 只唤醒一个, 可能唤醒「仍不能推进」者并消费掉信号 → 必须 `broadcast`
    + **来源**: Lec08 §5.6, §6.5

- [ ] **L08-23 — 信号量记历史 (计数不丢)**:
    + **假设**: 初值 $v_0\ge0$, 允许负值; `wait`/`post` 原子
    + **结论**: 无等待者时连续 $m$ 次 `post` 使值变 $v_0+m$; 之后 $m$ 次 `wait` **立即成功**. 「先 post 后 wait」与「先 wait 后 post」最终效果一致
    + **对比**: CV 的 `signal` 无等待者时丢失 (L08-19) — Final 判断题原句「cond 不记历史信号; sem 记计数」
    + **来源**: Lec08 §7.1 命题 7.1

- [ ] **L08-24 — 二值信号量提供互斥**:
    + **假设**: `lock` 初值 1; 临界区前后配对 `wait`/`post`
    + **结论**: 至多一条线程在内; 锁为 1 且有等待者时总有人能进 (进展)
    + **来源**: Lec08 §7.2 命题 7.2

- [ ] **L08-25 — 信号量无所有者 (自拟)**:
    + **假设**: 用信号量做互斥或「A 等 B」的顺序同步
    + **结论**: `sem_post` 可由**任意**线程执行, 不必是 `sem_wait` 的那条; 这是「顺序同步」的基础, 也意味着误 `post` 会破坏互斥
    + **对照**: mutex 有 owner, 必须由加锁者解锁
    + **来源**: Lec08 §7.2, §7.5

- [ ] **L08-26 — 有界缓冲不变式 `empty + full = MAX`**:
    + **假设**: 初始 `empty=MAX, full=0`; 生产者「wait empty → 放 → post full」, 消费者「wait full → 取 → post empty」
    + **结论**: 任何时刻 (操作完成的瞬间) `empty + full = MAX`; 许可数 = 实际空位数/已填数
    + **来源**: Lec08 §7.3 命题 7.3

- [ ] **L08-27 — CV 版生产者-消费者三条安全性质**:
    + **假设**: `count/in/out/buffer` 只在持 `mv` 时访问; 两个等待条件都用 `while`
    + **结论**: ① 修改互斥; ② 永不 `count>MAX` 或覆盖未取数据; ③ 永不 `count<0` 或取空
    + **注**: 换成 `if` 则 ②③ 失效
    + **来源**: Lec08 §6.4 命题 6.1

- [ ] **L08-28 — 读者-写者解法的正确性**:
    + **假设**: `readcount` 只在持 `readMutex` 时改; 首个读者 `P(semMutex)`, 末个读者 `V(semMutex)`; 写者直接 P/V `semMutex`
    + **结论**: ① 多读者可并发; ② 写者与任何读者互斥; ③ 至多一个写者
    + **不变式**: `semMutex` 被持有 $\iff$ (`readcount>0` 或某写者在内)
    + **来源**: Lec08 §8.3 命题 8.1

- [ ] **L08-29 — 读者优先会饿死写者 (自拟)**:
    + **假设**: 读者不断到达; 写者已在 `wait(semMutex)` 排队
    + **结论**: 新读者看到 `readcount>0` 就直接进入, 不检查有无写者在等 → `readcount` 永不回 0 → 写者永远等
    + **修复**: 加 `turnstile` 二值信号量做写者优先
    + **来源**: Lec08 §8.4 命题 8.2

- [ ] **L08-30 — 顺序同步: 两次 wait 必在两个 post 之后**:
    + **假设**: `order` 初值 0; T2/T3 各 `post` 一次; T1 `wait` 两次后执行 `computation1`
    + **结论**: `computation1` 时 T2/T3 的计算都已完成; 即使两次 `post` 先发生, T1 也能连续通过 (记历史)
    + **来源**: Lec08 §9 命题 9.1

- [ ] **L08-31 — 先拿 mutex 再等资源会死锁**:
    + **假设**: 线程持 `mutex` 时 `wait(S)`, 而 `S` 只能由**需要 `mutex`** 的线程 `post`; 当前 `S` 许可为 0
    + **结论**: 前者等 `S`, 后者等 `mutex` → 二元环 → 死锁
    + **规则**: never block while holding the mutex; 资源信号量必须在 `mutex` **外面**等
    + **来源**: Lec08 §11 命题 11.1

- [ ] **L08-32 — `cond_wait` 与 `sem_wait` 的等待语义不同 (自拟)**:
    + **假设**: 两者都在持有 `mutex` 时调用, 且等待的条件/许可暂不满足
    + **结论**: `cond_wait` **自带释放 mutex** (可在临界区内等); `sem_wait` **不释放任何锁** (在临界区内等会死锁)
    + **来源**: Lec08 §11.5

- [ ] **L08-33 — 交换 `sem_wait` 的四种组合 (自拟)**:
    + **假设**: 生产者/消费者用 `empty`/`full`/`mutex` 三信号量
    + **结论**: 只有「先 empty/full, 后 mutex」正确; 其余三种在**满**或**空**的边界状态死锁
    + **来源**: Lec08 §11.2–11.4

- [ ] **L09-01 — 死锁 (deadlock)**:
    + **定义**: 一组线程各持某些资源, 并阻塞等待**组内其他线程**持有的资源, 全体无法前进
    + **要素**: 线程集合 $|S|\ge2$; 各自持资源; 各自等组内他人资源; 无人能自行释放前进 (永久性)
    + **来源**: Lec09 §1 (p.5–6)

- [ ] **L09-02 — 死锁的四个必要条件 (four necessary conditions)**:
    + **定义**: **互斥 (mutual exclusion)** / **持有并等待 (hold-and-wait)** / **不可抢占 (no-preemption)** / **循环等待 (circular-wait)**
    + **逻辑地位**: 死锁 $\Rightarrow$ 四条同时成立; 破坏任一条 $\Rightarrow$ 死锁不可能. 但四条齐**不**保证死锁
    + **来源**: Lec09 §4 (p.10)

- [ ] **L09-03 — 资源分配图 (resource-allocation graph)**:
    + **定义**: 二部图; 顶点 = 线程 + 资源 (方框内圆点 = 实例数); **分配边** $R\to T$, **请求边** $T\to R$
    + **来源**: Lec09 §4.2 (p.11)

- [ ] **L09-04 — 等待图 (wait-for graph)**:
    + **定义**: 单实例资源下把资源节点消去得到的线程图; 边 $T_i\to T_j$ 表示 $T_i$ 等 $T_j$ 持有的资源; **有环即死锁**
    + **来源**: Lec09 §8.1

- [ ] **L09-05 — 死锁预防 (deadlock prevention)**:
    + **定义**: 用限制性策略**静态破坏**四条件之一, 使死锁不可能发生; 由**程序员**在程序中守规则
    + **四种**: 资源全序 (破循环等待) / 一次申请全部 (破持有并等待) / 只共享 (破互斥) / 申请失败释放全部 (破不可抢占)
    + **来源**: Lec09 §5 (p.12–14)

- [ ] **L09-06 — 死锁避免 (deadlock avoidance)**:
    + **定义**: 不破坏条件; 用**全局知识** (各线程可能抓哪些锁/资源) 动态判断每次分配是否安全, 只批准安全的
    + **两法**: 基于调度的避免; **银行家算法**
    + **责任**: 程序员可自由安排逻辑, **系统**负责策略
    + **来源**: Lec09 §6 (p.15–17)

- [ ] **L09-07 — 安全状态与安全序列 (safe state / safe sequence)**:
    + **定义**: 存在线程排列 $\langle i_1,\dots,i_n\rangle$, 使依次「用当前可用资源补足 `Need` → 跑完 → 归还全部 `Allocation`」可全部完成; 该排列即安全序列
    + **不安全状态 (unsafe)**: 不存在任何安全序列; **不安全 $\ne$ 死锁**, 只是无法保证
    + **来源**: Lec09 §7.2

- [ ] **L09-08 — 银行家算法的数据结构**:
    + **定义**: `Max` (声明最大需求) / `Allocation` (已持有, slides 叫 `loan`) / `Need = Max - Allocation` (未来请求, slides 叫 `claim`) / `Available = Total - ΣAllocation`
    + **来源**: Lec09 §7.1–7.2 (p.17–18)

- [ ] **L09-09 — 检测与恢复 (detection & recovery)**:
    + **定义**: 允许死锁偶发, 周期性检测 (**建资源分配图找环**, 或可化简算法), 发现后**终止进程**或**抢占资源**恢复
    + **牺牲者 (victim)**: 被终止/回滚的进程; 须从头或从 **checkpoint** 重启
    + **来源**: Lec09 §8 (p.19)

- [ ] **L09-10 — 哲学家就餐 (dining philosophers)**:
    + **定义**: 五人围圆桌, 五叉, 吃面需**同时**拿左右两叉; 要求解**无死锁 / 无饥饿 / 高并发**
    + **来源**: Lec09 §3 (p.8–9)

- [ ] **L09-11 — 死锁 $\Rightarrow$ 四条件 (必要性)**:
    + **假设**: 按 §1 定义发生死锁; 资源只能由持有者释放或被抢占
    + **结论**: 互斥, 持有并等待, 不可抢占, 循环等待**全部成立**
    + **证明思路**: 可共享就不会等; 持且等即 hold-and-wait; 可抢占则环可断; 每人有出边 + 有限图 ⇒ 有向环
    + **来源**: Lec09 §4 定理 4.1

- [ ] **L09-12 — 单实例下「有环 ⇔ 死锁」**:
    + **假设**: 每种资源只有**一个**实例
    + **结论**: 资源分配图有环 $\iff$ 死锁; 多实例时环只是**必要**不充分
    + **多实例反例**: $R_1,R_2$ 各 2 实例; $P_1$ 持 1 个 $R_1$ 求 $R_2$, $P_2$ 持 1 个 $R_2$ 求 $R_1$, $P_3$ 持余下各 1 个且不再请求 → 图有环但 $P_3$ 能跑完并释放
    + **来源**: Lec09 §4.2 命题 4.2

- [ ] **L09-13 — 资源全序 ⇒ 无循环等待**:
    + **假设**: 每种资源有唯一编号, 申请新资源时其编号**严格大于**当前持有的所有资源编号
    + **结论**: 等待图无环, 不可能死锁
    + **证明思路**: 环上 $f(r_1)<f(r_2)<\cdots<f(r_k)<f(r_1)$, 矛盾
    + **来源**: Lec09 §5.1 定理 5.1

- [ ] **L09-14 — 一次申请全部 ⇒ 无持有并等待**:
    + **假设**: 申请是原子的: 要么拿到全部所需, 要么一个不拿并阻塞; 运行中不再申请
    + **结论**: 「持有 $\wedge$ 等待」恒假, 无死锁
    + **来源**: Lec09 §5.2 命题 5.2

- [ ] **L09-15 — 申请失败即释放全部 ⇒ 无持有并等待 (自拟)**:
    + **假设**: 申请新资源失败时必须释放全部已持有资源, 重启前不持有
    + **结论**: 等待时持有集合为空, hold-and-wait 恒假
    + **代价**: 回滚/undo 开销, 可能饥饿; 例: 转账 100 不允许半成功
    + **来源**: Lec09 §5.4 命题 5.4

- [ ] **L09-16 — 只授予安全状态 ⇒ 不死锁**:
    + **假设**: 初始安全; 每次请求经「≤Need → ≤Available → 试分配 → 安全性」, 仅在试分配后仍安全时授予, 否则回滚
    + **结论**: 系统始终安全, 因而**永不**死锁
    + **证明思路**: 不变式归纳; 安全序列首个未完成线程的 `Need ≤ Available`, 不会阻塞, 与「全员阻塞」矛盾
    + **来源**: Lec09 §7.6 定理 7.1

- [ ] **L09-17 — 银行家: slides 单资源例**:
    + **假设**: `Total=12`; T1 (max 4, loan 1, claim 3), T2 (6, 4, 2), T3 (8, 5, 3); `Available=2`
    + **结论**: 初始安全, 序列 $\langle T2,T1,T3\rangle$ (Work: $2\to6\to7\to12$); T1 请求 1 → 试分配后 `Work=1` 无人可完成 → **拒**; T2 请求 1 → `Work=1\to6\to7\to12` → **授**
    + **易错**: T1 完成归还 `loan=1` (不是 2), 故 $6+1=7$ 而非 8
    + **来源**: Lec09 §7.4 (p.18)

- [ ] **L09-18 — 银行家: 5 进程 3 资源完整例 (自拟, Final Q6 风格)**:
    + **假设**: `Total=(10,5,7)`; Allocation P0–P4 $=(0,1,0),(2,0,0),(3,0,2),(2,1,1),(0,0,2)$; Max $=(7,5,3),(3,2,2),(9,0,2),(2,2,2),(4,3,3)$
    + **结论**: `Need` $=(7,4,3),(1,2,2),(6,0,0),(0,1,1),(4,3,1)$; `Available=(3,3,2)`; 安全序列 $\langle P1,P3,P4,P0,P2\rangle$ (Work 依次 $(5,3,2),(7,4,3),(7,4,5),(7,5,5),(10,5,7)$)
    + **P1 请求 (1,0,2)**: 试分配后 `Available=(2,3,0)`, P1 `Alloc=(3,0,2)`, `Need=(0,2,0)`; 仍安全 → **授**
    + **P4 请求 (3,3,0)**: A 分量 $3>2$ → **资源不足, 直接拒** (不必判安全)
    + **P0 请求 (0,2,0)**: 试分配 `Work=(2,1,0)`, 五条线程无一可完成 → **不安全, 拒**
    + **来源**: Lec09 §7.5

- [ ] **L09-19 — 银行家: 新增进程要独立重算 (自拟)**:
    + **假设**: 在上一问状态上新增 P5 (`Max=(2,2,2)`, `Allocation=(1,0,0)`)
    + **结论**: 必须重算 `Available=(1,3,0)` 与 `Need[P5]=(1,2,2)`, 旧安全序列作废; 新序列 $\langle P1,P3,P4,P5,P0,P2\rangle$
    + **来源**: Lec09 §7.5 变式

- [ ] **L09-20 — 哲学家朴素解会死锁 (自拟)**:
    + **假设**: 五人严格「先左后右」拿叉; 调度允许五人同时拿完左叉
    + **结论**: 每人持 1 支、等邻居手里那支, 形成五元环 → 永久阻塞
    + **修复**: 叉子编号, 先拿小编号 (定理 3.2); 或限制上桌人数; 或 trylock 退避
    + **来源**: Lec09 §3 命题 3.1, 定理 3.2

- [ ] **L09-21 — 终止环上任一进程可破环 (自拟)**:
    + **假设**: 单实例, 死锁由环 $T_1\to\cdots\to T_k\to T_1$ 构成; 终止释放其全部资源
    + **结论**: 终止环上任一 $T_i$ 后, $T_{i-1}$ 的等待可被满足, 环断开; 多实例时可能还有别的环, 需「一次一个直到消除」
    + **来源**: Lec09 §8 命题 8.1

- [ ] **L09-22 — 银行家安全性算法 (safety algorithm)**:
    + **输入**: `Available`, `Allocation`, `Need`
    + **步骤**: `Work=Available`, 全部 `Finish=false`; 反复找 `Finish[i]==false && Need[i] <= Work` 的 $i$, 令 `Work += Allocation[i]`, `Finish[i]=true`; 全部 true 则**安全** (完成顺序即安全序列), 否则**不安全**
    + **复杂度**: 最坏 $O(n^2 m)$
    + **来源**: Lec09 §7.3

- [ ] **L09-23 — 银行家处理请求的四步 (自拟)**:
    + **步骤**: ① `Request <= Need`? ② `Request <= Available`? ③ 试分配 (改 `Available`/`Allocation`/`Need`); ④ 跑安全性: 安全则授予并保留, 不安全则**回滚**
    + **注**: ①② 任一不满足就直接拒绝/等待, 不做安全性检查; 回滚必须恢复三个量
    + **来源**: Lec09 §7.4–7.5, §12 模板

- [ ] **L09-24 — 死锁检测的可化简算法 (自拟)**:
    + **输入**: `Available`, `Allocation`, `Request` (当前请求)
    + **步骤**: 与安全性算法相同, 但比较的是 `Request` 而不是 `Need`; 化简结束后 `Finish=false` 的线程即在死锁中
    + **来源**: Lec09 §8.1

- [ ] **L09-25 — 三类对策对照 (自拟)**:
    + **预防**: 静态破坏条件; 程序员负责; 代价是利用率与灵活性
    + **避免**: 动态判安全; 系统负责; 需预知 `Max` 与固定线程/资源数
    + **检测恢复**: 允许发生; 运行时兜底; 平时开销小, 恢复费力且可能反复牺牲同一进程
    + **来源**: Lec09 §9 (p.20)

### Virtual Memory — Address Space & Translation (Lec10)

- [ ] **Base and bounds registers** / **基址寄存器与界限寄存器**:
    + **假设**: 每 CPU 一对; bounds 是**长度**而非末地址
    + **结论**: 合法 VA $[0,\text{bounds})$, 合法 PA $[\text{base},\text{base}+\text{bounds})$
    + **注**: 切换进程必须保存/恢复这两个寄存器
    + **来源**: Lec10 p.16, p.26

- [ ] **同一 VA 必须映射到不同 PA** `(讲义 §6.3 命题 6.1)`:
    + **假设**: 进程 A, B 都使用 VA 100 各自的变量, 且要求互不影响
    + **结论**: 若两 VA 100 映到同一物理字节, 则无法保持独立; 故翻译机制是「私有地址空间」的必要条件
    + **注**: 推论: `fork` 后父子 VA 相同而变量独立
    + **来源**: Lec10 p.10; 2023 Final Q1

- [ ] **Affine map properties** / **仿射映射三性质** `(讲义 §13.3 命题 13.1)`:
    + **假设**: $f(v)=v+b$ 定义在 $[0,B)$
    + **结论**: 单射, 严格单调, 像为连续区间 $[b,b+B)$
    + **推论**: 一个 base/bounds 只能表示**一个**连续区间 → 栈堆空洞必被占住 → 内部碎片的结构性来源
    + **来源**: Lec10 p.17, p.24

- [ ] **Bounds check sufficiency** / **越界检查的充分性** `(讲义 §14.2 命题 14.1)`:
    + **假设**: 分区互不重叠; 硬件先查 $0\le v<B$ 再算 $\mathrm{PA}=v+b$; base/bounds 只能内核写
    + **结论**: 进程的任何用户态访存都只能落在自己分区内; 越界只产生 trap, 不产生物理访问
    + **注**: 比较符写错 (`>` 而非 `>=`) 时 $\mathrm{VA}=B$ 正好踩邻区首字节
    + **来源**: Lec10 p.18

- [ ] **Privileged base register** `(讲义 §14.3 命题 14.2)`:
    + **假设**: 用户态可写 base
    + **结论**: 保护失效 — 把 base 改为受害者分区起点即可遍历其内存
    + **来源**: Lec10 p.18

- [ ] **Context switch must reload** `(讲义 §16.5 命题 16.1)`:
    + **假设**: 每 CPU 一对 base/bounds; A, B 分区起点不同
    + **结论**: 不重装则 B 的 VA 按 A 的 base 翻译 → 数据错乱 + 保护失守
    + **来源**: Lec10 p.22, p.26

- [ ] **Whole-block swap overhead** `(讲义 §4.2 命题 4.1, 自拟)`:
    + **假设**: 地址空间 $S$, 磁盘带宽 $B$, 时间片 $T$; 切换要整块换出换入
    + **结论**: 一次切换 $\ge2S/B$; 占比 $\rho=2S/(BT)$, 要 $\rho<1$ 须 $T>2S/B$
    + **数值**: $S=512$ KiB, $B=100$ MiB/s → $10.5$ ms, 与 $T=10$ ms 同量级 → 不可行
    + **来源**: Lec10 p.8

- [ ] **Internal fragmentation bound** `(讲义 §17.2 命题 17.1)`:
    + **假设**: 分区 $P$, 实际引用 $U\le P$, 其余永不访问
    + **结论**: 浪费 $P-U$, 上界 $P$; $U$ 均匀时期望 $P/2$
    + **来源**: Lec10 p.24

- [ ] **Capacity units** / **容量换算** `(自拟)`:
    + **假设**: 采用二进制前缀 (OS 教材惯例)
    + **结论**: $1$ KiB $=2^{10}$ B, $1$ MiB $=2^{20}$ B, $1$ GiB $=2^{30}$ B; $4$ GiB $=4\,294\,967\,296$ B
    + **注**: 先化 $2$ 的幂再算指数, 比先展开字节快

- [ ] **Partition count** / **分区数**:
    + **假设**: 物理内存 $M$, 内核 $K$, 每进程 $P$ (等大), 连续放置
    + **结论**: $N_{\max}=\lfloor(M-K)/P\rfloor$
    + **来源**: Lec10 p.9–10

- [ ] **Bounds is a length** / **bounds 是长度** `(自拟)`:
    + **假设**: 按本课程约定, bounds 解释为**长度**而非末地址
    + **结论**: 末字节在 $\text{base}+\text{bounds}-1$; `VA = bounds` 已越界
    + **来源**: Lec10 p.16

- [ ] **Illegal access path** / **非法访存路径** `(自拟)`:
    + **假设**: 用户态访存越界或违反保护位
    + **结论**: 硬件 trap → OS handler (通常杀进程); 不是 OS 定期扫描, 也不是静默忽略
    + **来源**: Lec10 p.18, p.23; 2023 Final Q1

- [ ] **Segment table entry** / **段表项**:
    + **定义**: base (起始物理地址) + bounds (长度) + G (生长方向) + R/W/E (保护) + V (有效)
    + **注**: G: heap 向上, stack 向下; V=0 表示段未使用, 访问则异常
    + **来源**: Lec11 p.9–10

- [ ] **Segment id width** `(讲义 §3.2 命题 3.1)`:
    + **假设**: VA $n$ 位, 高 $k$ 位段号
    + **结论**: 段数 $\le2^{k}$; 段长 $\le2^{n-k}$; 总空间仍 $2^{n}$
    + **来源**: Lec11 p.7–8

- [ ] **Offset is low bits** `(讲义 §3.3 命题 3.4)`:
    + **假设**: 段起始 VA $=s\cdot2^{n-k}$ (每段固定槽位)
    + **结论**: $\text{offset}=v'-s\cdot2^{n-k}=$ VA 低 $n-k$ 位; 反之 $s=v'\gg(n-k)$
    + **来源**: Lec11 p.7–8

- [ ] **Base+offset stays in segment** `(讲义 §2.3 命题 2.1)`:
    + **假设**: 已通过越界检查 $0\le\text{offset}\le\text{bounds}$
    + **结论**: $\mathrm{PA}=\text{base}+\text{offset}$ 仍在该段物理区间内
    + **来源**: Lec11 p.6

- [ ] **Sharing need not match segment numbers** `(讲义 §5.5 命题 5.2)`:
    + **假设**: A 的第 $i$ 项与 B 的第 $j$ 项 base 相同, 权限均为只读可执行
    + **结论**: 可共享同一物理代码段, $i\ne j$ 无影响; 段号只是进程内部下标
    + **来源**: Lec11 p.9; Exercise 1 F

- [ ] **No variable-size policy kills external fragmentation** `(讲义 §6.3 命题 6.1)`:
    + **假设**: 变长分配, 请求与释放顺序不受控, 不允许搬迁
    + **结论**: 构造每块空闲 $<r$ 而总和 $\ge r$ 的布局即可击败任何策略; 选块不改变大小分布
    + **来源**: Lec11 p.18, p.30

- [ ] **Coalescing only mitigates** `(讲义 §7.3 命题 7.1)`:
    + **假设**: 只合并不搬迁
    + **结论**: 两空闲块之间夹已分配块时无法合并 → 碎片仍在
    + **来源**: Lec11 p.13

- [ ] **Compaction cost** `(讲义 §7.4 命题 7.2)`:
    + **假设**: 已占用 $U$ 字节, 带宽 $B_c$
    + **结论**: 至少搬 $U$ 字节, 耗时 $\ge U/B_c$, 期间相关进程必须挂起
    + **来源**: Lec11 p.13

- [ ] **Best fit wastes more long-run** `(讲义 §9.7)`:
    + **假设**: 请求大小分布稳定, 策略只看空闲链表
    + **结论**: best-fit 每次留最小余块 → 小洞最多 → 长期有效内存最少; first-fit 平均留下更大的洞
    + **来源**: Lec11 p.18

- [ ] **Equal-size blocks kill external fragmentation** `(讲义 §10.3 命题 10.1)`:
    + **假设**: 帧与虚页均 $2^{d}$ 字节, 任意映射
    + **结论**: (i) 无外部碎片; (ii) 内部碎片仍在, 最坏 $2^{d}-1$/页, 平均约半页
    + **来源**: Lec11 p.19–20

- [ ] **PTE count and table size** / **页表项数与大小**:
    + **假设**: VA $n$ 位, 页 $2^{d}$, PTE $e$ 字节, 线性页表
    + **结论**: 虚页数 $=$ PTE 数 $=2^{n-d}$; 页表大小 $=e\cdot2^{n-d}$; **与物理内存无关**
    + **数值**: $32$ 位 + 4 KiB + 4 B → $2^{20}$ 项 → 4 MiB
    + **来源**: Lec11 p.21, p.27

- [ ] **Split VA** / **VA 拆分**:
    + **假设**: 页 $2^{d}$
    + **结论**: $\mathrm{VPN}=v\gg d$; $\text{offset}=v\ \&\ (2^{d}-1)$; $p+d=n$
    + **来源**: Lec11 p.22

- [ ] **Page translation** / **分页翻译**:
    + **假设**: 帧 $2^{d}$, PTE 给 PFN $p'$
    + **结论**: $\mathrm{PA}=p'\cdot2^{d}+\text{off}$; 拼接成立需 $p'$ 位宽 $\le m-d$ 且 $\text{off}<2^{d}$
    + **来源**: Lec11 p.24; Exercise 4

- [ ] **Worked split: 0xA1C6** `(讲义 §4, §12.3)`:
    + **假设**: 16 位 VA; 分段时高 4 位作段号; 分页时页大小 1024 B
    + **分段** (高 4 位): 段号 $10$, offset $454$, 16 段 $\times$ 4 KiB
    + **分页** (页 1024 B): VPN $=40$, offset $=454$, 64 页
    + **验算**: $40\times1024+454=41\,414=\texttt{0xA1C6}$
    + **来源**: Lec11 p.8, p.23

- [ ] **Reverse: PA to PFN** / **由 PA 拆 PFN** `(自拟)`:
    + **假设**: 已知物理地址与页大小 $2^{d}$
    + **结论**: $\text{off}=\mathrm{PA}\ \&\ (2^{d}-1)$; $\mathrm{PFN}=\mathrm{PA}\gg d$; 再由 PFN 反查 VPN 需扫描 (页表单向)
    + **来源**: Lec11 p.24

- [ ] **PFN field width** / **PFN 位宽**:
    + **假设**: 物理地址 $m$ 位, 页 $2^{d}$
    + **结论**: PFN $=m-d$ 位; 反向: 给 PTE 宽 $w$ 与控制位 $c$ → offset $=m-(w-c)$ → 页大小 $=2^{m-(w-c)}$
    + **来源**: Lec11 p.25; 2023 Final Q4

- [ ] **V vs P in PTE** `(讲义 §13.2 命题 13.1)`:
    + **假设**: 同一 PTE 中同时有 valid 位与 present 位
    + **结论**: V = 这个虚页**存在吗**; P = 它**现在在内存里吗**; 换出页必须 V=1 且 P=0
    + **来源**: Lec11 p.25

- [ ] **Paging is slower, not faster** `(自拟)`:
    + **假设**: 无 TLB, 线性页表, 每次访存都要读 PTE
    + **结论**: 页表翻译多一次物理访存; 分页换来的是容量, 隔离, 无外部碎片
    + **来源**: Lec11 p.28, p.33 Exercise 2

- [ ] **Fully associative vs set associative** / **全相联 vs 组相联**:
    + **定义**: 全相联: VPN 与所有项并行比较, 任意项可放任意槽; 组相联: 用 VPN 低 $i$ 位选组, 组内 $w$ 路比 tag
    + **结论**: 组索引 $=\log_2(n/w)$, tag $=$ VPN 位宽 $-$ 组索引位; 全相联无组冲突但比较器 $\Theta(n)$
    + **来源**: Lec12 p.7; 组相联为补充 `(自拟)`

- [ ] **TLB hit / miss access counts** `(讲义 §2.2 命题 2.1)`:
    + **假设**: 无 TLB 时一次访存 = 读 PTE + 取数据
    + **结论**: 命中 1 次物理访存; 未命中 2 次 (TLB 查找在 MMU 内不计)
    + **来源**: Lec12 p.6

- [ ] **TLB miss re-executes same instruction** `(讲义 §2.3 命题 2.2)`:
    + **假设**: TLB 未命中发生在取指/访存中途
    + **结论**: 该指令未完成 → 填表后**重执行同一条**; 对照 syscall 返回后执行**下一条**
    + **来源**: Lec12 p.6; 2023 Final Q1

- [ ] **TLB entry width** `(讲义 §4.2 命题 4.1)`:
    + **假设**: VA $n$, PA $m$, 页 $2^{d}$, 控制位 $c$, 组数 $s$
    + **结论**: $W_{\text{全相联}}=(n-d)+(m-d)+c$; $W_{\text{组相联}}=(n-d-\log_2 s)+(m-d)+c$
    + **数值**: 32 位 VA, 4 KiB 页, 36 位 PA, ASID 8 + valid 1 + 保护 3 + dirty 1 → $20+24+13=57$ 位; 64 项 4 路 → $16+24+13=53$ 位
    + **来源**: Lec12 p.7

- [ ] **Cross-process false hit** `(讲义 §5.3 命题 5.1)`:
    + **假设**: 不 flush 且无 ASID; A, B 同 VPN 映射不同 PFN
    + **结论**: B 会命中 A 的项 → 读写 A 的物理页, 隔离破坏
    + **来源**: Lec12 p.8

- [ ] **ASID reuse** `(讲义 §5.4 命题 5.2)`:
    + **假设**: ASID $a$ 位, 活跃进程 $P>2^{a}-1$
    + **结论**: 必须复用; 复用前须失效旧项, 否则误命中重现
    + **来源**: Lec12 p.8

- [ ] **Stale TLB entry** `(讲义 §5.5 命题 5.3)`:
    + **假设**: OS 改了 PTE 但不失效 TLB
    + **结论**: 命中路径不读页表 → 旧映射继续生效; 必须显式 invalidate
    + **来源**: Lec12 p.8

- [ ] **TLB replacement is page replacement** `(讲义 §6.2 命题 6.1)`:
    + **假设**: 容量有限 + 访问引用串 + 只看历史的淘汰策略
    + **结论**: 容量 + 引用串 + 淘汰策略的同一模型; LRU/FIFO/Clock 结论可搬用; TLB 常用近似 LRU
    + **来源**: Lec12 p.9

- [ ] **Page size vs table size** `(讲义 §7.3 命题 7.1)`:
    + **假设**: VA $n$, 页 $2^{d}$, PTE $e$
    + **结论**: 页表大小 $=e\cdot2^{n-d}$; 页翻倍则表减半 (4 MiB → 1 MiB @16 KiB)
    + **注**: 代价: 内部碎片 $\approx2^{d}/2$; 换入一页 $2^{d}/B$ 更久
    + **来源**: Lec12 p.10

- [ ] **Multi-level is not always smaller** `(讲义 §9.4 命题 9.2)`:
    + **假设**: 全部 PTE 有效
    + **结论**: 两级 = $2^{n-d}/E$ 个页表页 + 1 页目录 = 线性 + 1 页; 省内存的前提是**稀疏**
    + **来源**: Lec12 p.12

- [ ] **L-level miss path** `(讲义 §11.2 命题 11.1)`:
    + **假设**: $L$ 级页表, TLB miss
    + **结论**: 物理访存 $L+1$ 次; 命中 1 次
    + **来源**: Lec12 p.14

- [ ] **Per-level index bits** / **每级索引位数**:
    + **假设**: 每级索引表恰占一页
    + **结论**: $k=\log_2(\text{页大小}/\text{PTE 字节数})=d-\log_2 e$; 32 位 + 4 KiB + 4 B → 10; 48 位 + 4 KiB + 8 B → 9
    + **来源**: Lec12 p.15; 命题 12.1

- [ ] **Level count** / **级数**:
    + **假设**: VPN $v$ 位, 每级至多 $k$ 位
    + **结论**: $L_{\min}=\lceil v/k\rceil$ 且可达; 32 位两级 $10+10+12$; IA-32e $9\times4+12$
    + **来源**: Lec12 p.15, p.21

- [ ] **PTE bits → page size → split** `(讲义 §17.1)`:
    + **假设**: VA 32, PA 40, PTE 32 位含 8 控制位, PTE 占 4 B
    + **结论**: PFN 24 → offset $40-24=16$ → 页 64 KiB → VPN 16 → 每页 $2^{14}$ 项 → $k=14$ → 级数 $\lceil16/14\rceil=2$ → 切分 $2+14+16$
    + **来源**: 2023 Final Q4 风格

- [ ] **IA-32e 逐级** `(讲义 §14)`:
    + **假设**: 48 位 VA, 4 KiB 页, 8 B 表项, 每级恰一页
    + **结论**: $36$ VPN → 小页表 $2^{36}/2^{9}=2^{27}$ → 目录页 $2^{18}$ → 再上 $2^{9}$ → 顶层恰一页
    + **来源**: Lec12 p.18–21

- [ ] **Inverted table size** `(讲义 §15.3 命题 15.1)`:
    + **假设**: 物理内存 $M$, 页 $2^{d}$, 每项 $e'$
    + **结论**: $\approx(M/2^{d})\cdot e'$, 与 VA 位数无关; 4 GiB / 4 KiB → $2^{20}$ 项 → 8 MiB
    + **来源**: Lec12 p.22

- [ ] **TLB is hardware, not an OS table** `(自拟)`:
    + **假设**: 硬件管理的 TLB (x86 风格), 页表在内存
    + **结论**: 由 MMU 查/填; OS 只做 flush, 改 ASID, 改 PTE 后失效
    + **来源**: Lec12 p.6–8

- [ ] **Don't use PTE width as PFN width** `(自拟)`:
    + **假设**: 题目给「PTE 总宽 $w$ + 控制位 $c$ + 物理地址 $m$」
    + **结论**: PFN 宽 $=$ PTE 宽 $-$ 控制位; 用 PTE 宽算页大小必错
    + **来源**: Lec12 p.10

- [ ] **Every level needs valid bit** `(自拟)`:
    + **假设**: 多级页表, 某小页表整页 PTE 全无效
    + **结论**: PDE 只存 PFN 不够; 还要 valid 位判断该小页表是否含有效页
    + **来源**: Lec12 p.13

### Lec13 页替换补充 (手算口径与平局规则)

- [ ] **Lec13 p.18 — LFU 的平局规则 (自拟) (tie-breaking in LFU)**:
    + **假设**: LFU; 多个页的**计数同为最小**; slides 的平局规则是 *use FIFO to break the tie*.
    + **结论**: 换其中**最早装入 (earliest loaded)** 的页. 注意「FIFO 破平」指**装入先后**, 不是「上次引用先后」, 也不是「帧号最小」. 本串 3 帧下 LFU **6 次缺页 / 50%**.
    + **来源**: Lec13 §11.2, §11.4

- [ ] **Lec13 §11.2 — LFU 计数口径决定答案 (自拟) (LFU counter scope)**:
    + **假设**: 4 帧, 2023 Final Q3 的 20 次串 $3,1,4,1,5,9,2,6,5,3,5,8,9,7,9,3,2,3,8,4$; 平局换最早装入.
    + **结论**: **口径 A (本次驻留, 装入记 1)** → **17 次缺页** (官方答案); **口径 B (跨驻留累计)** → **15 次**. 差 2 次. 题面不写口径时, 按「本次驻留」答并**在表头注明**.
    + **来源**: Lec13 §11.2, §11.5

- [ ] **Lec13 §13.5 — 4 帧 clock 与 LFU 的同串对比 (自拟) (4-frame clock vs LFU)**:
    + **假设**: 同一 20 次串, 4 帧, 初始空; clock 用二次机会, LFU 用「本次驻留计数 + 平局换最早装入」.
    + **结论**: **clock 16 次缺页** (命中 4 次: 第 4/9/15/18 步), **LFU 17 次缺页** (命中 3 次: 第 4/11/15 步). 单串上 clock 反而少 1 次, 但**不能**推广为「clock 一定优于 LFU」.
    + **来源**: Lec13 §11.5, §13.5

- [ ] **Lec13 p.14–21 — 五种策略的缺页位点 (自拟) (fault positions on the standard string)**:
    + **假设**: 3 帧, 初始全空, 参考串 $2,3,2,1,5,2,4,5,3,2,5,2$; LFU 平局按 FIFO, 计数按本次驻留.
    + **结论**: 最优 **6** (缺页步 1,2,4,5,7,10) / FIFO **9** (1,2,4,5,6,7,9,11,12) / LRU **7** (1,2,4,5,7,9,10) / LFU **6** (1,2,4,5,7,9) / clock **8** (1,2,4,5,6,7,9,11). 命中率依次 50% / 25% / 41.7% / 50% / 33.3%.
    + **用途**: 考场上先数缺页数, 再用位点表核对「错在哪一步」; 第 6 步是 LRU/LFU 与 FIFO/clock 的分水岭.
    + **来源**: Lec13 §12.1

- [ ] **Lec14 B p.5–6 — 超级块 (superblock)**:
    + **定义**: 记录**整个文件系统**信息的数据结构: 文件系统标识, inode 数, 数据块数, **inode 表 / inode 位图 / 数据块位图的位置**, 根目录 inode; 通常在**文件系统第一块**; 多数文件系统**分布冗余副本**.
    + **用途**: **mount** 时先读它, 才能定位其余盘上结构.
    + **来源**: Lec14 §15.1–15.2

- [ ] **Lec14 B p.7 — inode 表与 inode 位图 (inode table / inode bitmap)**:
    + **定义**: **inode 表**是定长 inode 的数组, **inode 号 = 表的下标**; **inode 位图**每 inode 一位, 标记空闲/在用.
    + **来源**: Lec14 §15.3

- [ ] **Lec14 B p.11–13 — 三种分配方式 (linked / tabular-FAT / indexed)**:
    + **定义**: **链式**: 每块内含下一块指针, inode 只存首块; **表 (FAT)**: 指针集中在**每块一项**的全局表, inode/目录项存首块; **索引**: inode 内 **12 直接 + 1/2/3 级间接**, 间接块装满指针.
    + **来源**: Lec14 §16–§17

- [ ] **Lec14 B p.13–15 — 三种空闲管理 (bitmap / free linked-list / free block-list)**:
    + **定义**: **bitmap**: 每块 1 位, 易找连续区; **free linked-list**: 空闲块串成链, 从链头分配, 每次分配要读一次盘; **free block-list**: 一块存 $n-1$ 个空闲块号 + 1 个后继, 一次读拿一批.
    + **来源**: Lec14 §18

- [ ] **Lec14 B p.19 — 打开文件表与能力 (open file table / capability)**:
    + **定义**: `open` 权限检查通过后, 在**打开文件表**建表项, 返回**下标** (经**文件描述符**); 表项记录**本次允许的操作集合 (capability)**; 每次 `read/write` 仍检查是否在集合内.
    + **含义**: **ACL 决定能否打开, capability 决定打开后能做什么**; 只读打开后即使有写权限也不能写.
    + **来源**: Lec14 §20

- [ ] **Lec14 B p.20–23 — 崩溃一致性三件套 (backup / fsck / journaling)**:
    + **定义**: **备份**: 例行 + 物理 (`dd`) + 逻辑 (`tar`) + 增量; **fsck/chkdsk**: 检查 superblock → 扫描 inode → 用指针重建**空闲块位图** → 重建**空闲 inode 位图**; **日志**: 事务 + 序列号 → 先写 log → **committed** → 写最终位置 → **completed**; 恢复时**按顺序重放未完成事务**.
    + **两种日志模式**: 记录**所有更新 (含数据块)** 或**只记 metadata**.
    + **来源**: Lec14 §21–§22

- [ ] **Lec14 B p.9–10 — 多级索引的最大文件大小 (自拟) (max file size with multi-level index)**:
    + **假设**: 块 $B$, 指针 $e$, 每块 $P=B/e$ 个指针; inode 有 $D$ 个直接 + 1 一级 + 1 二级 + 1 三级间接.
    + **结论**: $N_{\max}=D+P+P^2+P^3$ 块, $\text{size}_{\max}=N_{\max}B$. 例 $B=4$ KiB, $e=4$ B, $D=12$: $N_{\max}=1\,074\,791\,436$, $\text{size}_{\max}\approx4.004$ TiB (直接 48 KiB, 一级 4 MiB, 二级 4 GiB, 三级 4 TiB).
    + **来源**: Lec14 §16.3 (命题 16.1)

- [ ] **Lec14 B p.12 — FAT 跟链与缓存收益 (自拟) (FAT chain walk and caching)**:
    + **假设**: FAT 每块一项, 第 $k$ 项存块 $k$ 的下一块; inode/目录项给出首块 $f$; 到 NULL 结束.
    + **结论**: 文件块序列 = 从 $f$ 沿表项走到 NULL 的**唯一链**, 链长 = 块数; **FAT 在内存**时跟链**不产生磁盘 I/O**, 读第 $n$ 块只需 1 次数据读; **FAT 不在内存**时最坏 $n+1$ 次表块读.
    + **例**: slides 表首块 2 → $[2,5,20,23,19]$ (5 块); 首块 6 → $[6,10,14,0,22,18,13,4,9,1]$ (10 块).
    + **来源**: Lec14 §17.2 (命题 17.2)

- [ ] **Lec14 B p.13 — 位图的位数与字节数 (自拟) (bitmap size in bits and bytes)**:
    + **假设**: $x$ 个数据块, 每块 1 位, 块 $B$ 字节.
    + **结论**: 位图 $x$ 位 $=x/8$ 字节 $=\lceil x/(8B)\rceil$ 块. 例: 1 GiB 卷 + 4 KiB 块 → $x=2^{18}$ → $2^{18}$ 位 $=32$ KiB $=8$ 块 (slides B p.13 的例).
    + **来源**: Lec14 §18.1 (命题 18.1)

- [ ] **Lec14 B p.14 — 空闲链表每次分配要读盘 (自拟) (free linked-list costs one read per allocation)**:
    + **假设**: 链表头在内存, 空闲块内容是下一空闲块号.
    + **结论**: 每次分配**至少 1 次读** (读该块取 next); 若还要写回其指针则再加 1 次写. 故批量分配能摊薄; **free block-list** 一次读可得 $n-1$ 个地址 ($n=B/e$).
    + **来源**: Lec14 §18.2–18.3

- [ ] **Lec14 B p.16 — 无缓存打开路径的读次数 (自拟) (open path I/O count)**:
    + **假设**: 路径 $L$ 个分量; superblock 已加载; 无目录/inode 缓存; 目标文件数据不读.
    + **结论**: **$2L+1$ 次读** (根 2 + 中间每层 2 + 目标 inode 1). 例 `/home/c3230a/overview.txt` ($L=3$) → **7 次**; 有缓存后重复 `open` → **0 次**.
    + **来源**: Lec14 §19 (命题 19.1)

- [ ] **Lec14 B p.18 — mode 761 的读法 (自拟) (mode bits)**:
    + **假设**: 三类用户 owner/group/public, 每类 3 位 R/W/X.
    + **结论**: `7=111` (rwx), `6=110` (rw-), `1=001` (--x) → owner 可读写执行, group 可读写, public 只可执行. 权限可存在 **inode** 里.
    + **来源**: Lec14 §20.1

- [ ] **Lec14 B p.21 — fsck 修不了什么 (自拟) (what fsck cannot fix)**:
    + **假设**: 崩溃后 inode/目录仍在; 数据块无校验和.
    + **结论**: fsck **能**重建两种位图/计数、清理悬空目录项; **不能**恢复已被覆盖的数据, 也**不能**判定交叉链接时哪一方是用户本意. 故 **fsck 不能替代备份**.
    + **来源**: Lec14 §21.3 (命题 21.1)

- [ ] **Lec14 B p.22 — 日志恢复的正确性 (自拟) (journal replay correctness)**:
    + **假设**: 日志写先于 commit 标记; 重放幂等; 恢复只重放 committed 未 completed 的事务.
    + **结论**: 崩溃后最终状态 = 「所有 committed 事务完整生效」; 未 committed 的事务不生效. **顺序必须是 WAL** (先 log 后最终位置), 反过来则无法恢复.
    + **来源**: Lec14 §22.2 (命题 22.1)

- [ ] **Lec14 §24 — 删 FAT 文件中间块的写次数 (自拟) (delete a middle block, writes)**:
    + **假设**: FAT 链; 摘掉第 $i$ 块 (非首非尾); **FAT/位图/FCB 已在内存**; FAT 每块 $B/e=1024$ 项; 第 $i-1$ 与 $i$ 项同块; 不擦数据块.
    + **结论**: **3 写 0 读**: 1 个 FAT 块 (前驱 next 改指 $i+1$ + 第 $i$ 项清 FREE) + 1 个位图块 + 1 个 FCB. 变体: 两项**跨 FAT 块** → **4 写**; 元数据**不在内存** → **2–3 读 + 3 写**; **链式分配** → **1 读 3 写** (先读前驱块); **索引分配** (直接指针) → **2 写** (inode + 位图).
    + **例 (Final Q7(c))**: 200 块删第 99 块, $\lfloor98/1024\rfloor=\lfloor99/1024\rfloor$ → 同块 ⇒ 3 写 0 读.
    + **来源**: Lec14 §24.5

- [ ] **Lec15 p.3 — 期末考试安排 (final exam logistics)**:
    + **定义**: **2026-12-09 (星期三) 09:30–12:30**; 地点 Multi-purpose Area, Level 2, Main Library (New Wing) + Rm 6/7/8 Library Ext.; **开卷**, 可带印刷/手写材料; **必须带计算器**, 仅限考试局认可型号, 卷面填**品牌与型号**.
    + **来源**: Lec15 §1

- [ ] **Lec15 p.6 — 试卷结构 (exam structure)**:
    + **定义**: **7 题 100 分**, 全做; **Q1 判断题**; **Q2–Q7 各聚焦一个主题**; 计算题**写步骤**; 情景题要求**评论/解释**; 有歧义要**写假设**; 分值小的题**不要写太多**.
    + **时间**: 180 分钟 / 100 分 ≈ **1.8 分钟/分**.
    + **来源**: Lec15 §2.1

- [ ] **Lec15 p.7 — 考试范围 (exam scope)**:
    + **定义**: **所有 Lectures, Tutorials, Assignments**; **T/F 占 15%**; Q2–Q7 覆盖 **CPU/进程调度, 并发, 内存管理, 文件系统**.
    + **含义**: T/F 覆盖面最广但分值低; 大题集中在**页替换手算, 多级页表/TLB 位数, 银行家, 同步改代码, FAT/bitmap 算术**.
    + **来源**: Lec15 §2.2

- [ ] **Lec15 p.8–9 — 复习策略 (preparation)**:
    + **定义**: 抓 lecture notes 的 key topics; 读对应 OSTEP 章节; 做 assignment/tutorial 题; **开卷 ≠ 背细节**, 重点是**理解概念**; past exams 在 **HKU ExamBase**.
    + **来源**: Lec15 §10

- [ ] **Lec15 p.10 — SFTL 评教 (course evaluation)**:
    + **定义**: 到 `https://sftl.hku.hk` 完成课程/教授/助教**三份表**, 匿名; 截止 **2026-12-04** (考试前).
    + **来源**: Lec15 §11

### OSTEP 2 Introduction (Ch.2)

- [ ] **虚拟化 (virtualization)** (OSTEP 2 p.2):
    + **设定**: OS 面对物理资源 (physical resource): CPU, 内存, 磁盘
    + **定义**: OS 取一个物理资源, 把它变换成自身一个**更通用, 更强大, 更好用**的虚拟形态; 因此 OS 有时被称作**虚拟机 (virtual machine)**
    + **注**: 只问 **how** (什么机制与策略, 如何高效, 需要什么硬件), 不问 why (why 的答案显然是「更好用」)
    + **来源**: OSTEP 2 §2 + crux 框

- [ ] **OS 的三重身份** (OSTEP 2 p.2):
    + **定义**: ① **虚拟机** (虚拟化资源); ② **标准库 (standard library)** — 导出几百个**系统调用 (system call)**; ③ **资源管理器 (resource manager)** — 在多个程序间分配 CPU/内存/磁盘, 可按效率, 公平或其他目标
    + **注**: 旧名 supervisor / master control program
    + **来源**: OSTEP 2 §2

- [ ] **取指-译码-执行 (fetch-decode-execute)** (OSTEP 2 p.1):
    + **定义**: 处理器每周期从内存取一条指令, 译码 (判断是哪条), 执行 (做它该做的事), 再前进到下一条; 每秒数百万至数十亿次
    + **注**: 即**冯·诺依曼模型 (von Neumann model)**; 现代 CPU 会乱序并行, 但程序可假设「看似」顺序执行
    + **来源**: OSTEP 2 开篇 + 脚注 1

- [ ] **并发 (concurrency)** (OSTEP 2 p.7):
    + **定义**: 在同一程序里「同时做很多事」时出现且必须解决的一整类问题
    + **注**: 最先出现在 OS 自身 (切换进程), 现代**多线程 (multi-threaded)** 程序同样面对; 第二部分主题
    + **来源**: OSTEP 2 §2.3

- [ ] **持久化 (persistence) / 文件系统 (file system)** (OSTEP 2 p.9):
    + **设定**: DRAM 是**易失 (volatile)** 的, 断电/崩溃即失
    + **定义**: 用 I/O 设备 (HDD/SSD) + OS 里的**文件系统**把文件**可靠且高效**地长期保存
    + **注**: 与 CPU/内存不同, OS **不**为每应用造私有虚拟磁盘 — 用户本来就想**共享**文件
    + **来源**: OSTEP 2 §2.4

- [ ] **设计目标四件套** (OSTEP 2 §2.5):
    + **定义**: **抽象 (abstraction)** — 方便易用; **高性能 / 低开销 (overhead)** — 额外时间与额外空间都要小; **保护 (protection)** — 应用间与应用-OS 间互不伤害; **可靠性 (reliability)** — OS 不倒
    + **注**: 保护的核心原则是**隔离 (isolation)**; 另有能效, 安全 (保护的延伸), 移动性
    + **来源**: OSTEP 2 §2.5

- [ ] **命题 2.1 (虚拟化不免费) (自拟)**:
    + **假设**: 某 CPU-bound 进程独占一颗 CPU 需时 $T$; $n$ 个同样大小的进程在同一颗 CPU 上分时共享, 切换开销忽略
    + **结论**: 每个进程完成时间约为 $nT$; 总吞吐量不变
    + **证明思路**: 单 CPU 单位时间只能执行固定条数指令; 虚拟化改变「谁在何时跑」, 不改变「总共要跑多少指令」. 买到的是好用, 不是更快
    + **来源**: OSTEP 2 讲义 §1.3

- [ ] **命题 2.2 (交错输出不是并行) (自拟)**:
    + **假设**: 单 CPU; 四个 `cpu` 进程各每秒打印一次, `Spin` 期间不放弃 CPU
    + **结论**: 四行输出**不会**严格等间隔 1 s, 但它们都能出现; 这是**时间片轮转 (time slicing)** 造成的交错, 不是四个程序真的同时执行
    + **证明思路**: 单 CPU 同一瞬间只执行一条指令 ⇒ 任何时刻至多一个进程在 `printf`; 要让四个都推进, OS 必须周期性地换人. `Spin(1)` 按**墙钟**计时, 被换下时 1 秒仍在流逝 ⇒ 间隔既不等于 1 s 也不等于 4 s
    + **来源**: OSTEP 2 §2.1 + Figure 2.2

- [ ] **命题 2.3 (同一 VA 可对应不同 PA) (自拟)**:
    + **假设**: $P_1, P_2$ 都把某变量看作虚拟地址 $v = \texttt{0x200000}$, 且二者对该地址的读写互不影响
    + **结论**: 任一时刻 $v$ 在 $P_1, P_2$ 中翻译到的物理地址不同; 翻译函数必须以进程身份为输入
    + **证明思路**: 反设映射到同一 PA ⇒ 二者的写是同一次写, 读到的值必相同, 与「各自 +1」矛盾
    + **来源**: OSTEP 2 §2.2; 对应 2023 Final Q1 (`fork` 后 `&a` 相同, 值独立)

- [ ] **命题 2.4 (`counter++` 会丢更新) (自拟)**:
    + **假设**: 两个线程各执行 $N$ 次 `counter++`, 每次展开为 load → inc → store, 线程可在**任意指令边界**被切换, 初值 0
    + **结论**: 终值 $F$ 满足 $N \le F \le 2N$; 且存在交错使 $F < 2N$ (即使 $N=1$); $N$ 越大越容易观察到
    + **证明思路**: 两次 load 都读到同旧值, 两次 store 只留下后一个 ⇒ 一次更新被覆盖. 书上 $N=10^5$ 得 143012 / 137298 且每次不同
    + **来源**: OSTEP 2 §2.3; crux「如何构造正确的并发程序」

- [ ] **机制 vs 策略 (mechanism vs policy)** (OSTEP 4 p.1–2):
    + **定义**: 机制 = 低级方法/协议, 答 **how** (如**上下文切换**); 策略 = 做决策的算法, 答 **which** (如**调度策略**)
    + **注**: 分离二者 = **模块化 (modularity)**: 改策略不必重做机制
    + **来源**: OSTEP 4 §1.3 + TIP

- [ ] **时间共享 vs 空间共享 (time / space sharing)** (OSTEP 4 p.2):
    + **定义**: 时间共享 = 资源轮流被用一小会儿 (CPU, 网络链路); 空间共享 = 资源在空间上切开分给使用者 (磁盘块)
    + **注**: 判据见命题 4.1
    + **来源**: OSTEP 4 TIP

- [ ] **进程 API 五类** (OSTEP 4 p.3):
    + **定义**: **Create** / **Destroy** / **Wait** / **杂项控制** (suspend, resume) / **Status**
    + **注**: 具体到 UNIX 是 `fork` / `exit` / `wait` / `kill`·`SIGSTOP` / `getpid` — 见 OSTEP 5
    + **来源**: OSTEP 4 §4.2

- [ ] **三态 (Running / Ready / Blocked)** (OSTEP 4 p.5–6):
    + **定义**: Running = 正在处理器上执行指令; Ready = 可运行但 OS 选择此刻不跑; Blocked = 在等某事件 (如 I/O 完成) 才能继续
    + **四条合法边**: Ready →Running (**scheduled**), Running→Ready (**descheduled**), Running→Blocked (I/O initiate), Blocked→Ready (I/O done)
    + **注**: **没有 Blocked → Running**; 见命题 4.4
    + **来源**: OSTEP 4 §4.4 + Figure 4.2

- [ ] **进程列表 / 任务列表 / PCB** (OSTEP 4 p.7):
    + **定义**: **进程列表 (process list / task list)** 登记系统里所有进程; 每项是一个 **进程控制块 (process control block, PCB)**, 即含该进程信息的 C 结构, 也叫**进程描述符 (process descriptor)**
    + **注**: xv6 的 PCB 就是 `struct proc`
    + **来源**: OSTEP 4 §4.5 + aside

- [ ] **僵尸状态 (zombie state)** (OSTEP 4 p.8–9):
    + **定义**: 进程已退出但未被清理的**最终状态 (final state)**; 保留 PCB 中的状态, 返回码, 记账信息给父进程看
    + **回收**: 父进程调用 `wait()` 后才清理; 父先死则子被 `init`/`systemd` 收养
    + **来源**: OSTEP 4 §4.5 (命题 4.7)

- [ ] **xv6 的 `struct context`** (OSTEP 4 Figure 4.5):
    + **定义**: 被停下进程要保存/恢复的寄存器: `eip`, `esp`, `ebx`, `ecx`, `edx`, `esi`, `edi`, `ebp` (偏移 0/4/8/12/16/20/24/28)
    + **注**: 与 OSTEP 6 Figure 6.4 的 `swtch` 偏移量严格对应; 与 `struct trapframe` 分工不同 (内核现场 vs 用户现场)
    + **来源**: OSTEP 4 §4.5

- [ ] **命题 4.2 (机器状态足以恢复执行) (自拟)**:
    + **假设**: 进程在指令 $I$ 处被停下, 已保存地址空间, 全部寄存器 (含 PC, 栈指针), I/O 状态, 且恢复前不被破坏
    + **结论**: 能从 $I$ 之后继续, 结果与「从未被停下」一致
    + **证明思路**: 程序行为完全由「下一条指令 + 可见状态」决定; 逐一恢复后, 硬件视角下与「刚执行完 $I$」不可区分, 后续每步一致
    + **来源**: OSTEP 4 讲义 §2

- [ ] **命题 4.3 (创建步骤的次序约束) (自拟)**:
    + **假设**: 创建六步为 ① 建 PCB ② 装载 code/static data ③ 建栈填 `argc`/`argv` ④ 建堆 ⑤ 默认 fd 0/1/2 ⑥ 跳到 `main`
    + **结论**: ②③ 必在 ⑥ 之前; ④ 是**唯一可以惰性化**的一步
    + **证明思路**: ⑥ 一旦执行就取 `main` 首条指令并可能写栈 ⇒ 代码与栈必须已就位; 反之首条指令不要求堆存在
    + **来源**: OSTEP 4 §4.3

- [ ] **命题 4.4 (三态互斥, blocked 必经 ready) (自拟)**:
    + **假设**: 采用 Figure 4.2 的三态模型
    + **结论**: (a) 三态互斥; (b) 任何 Blocked→Running 的合法路径必经过 Ready; (c) Blocked 只能由 Running 进入
    + **证明思路**: 三态按「是否占处理器」「是否等事件」划分, 互斥且穷尽; 进入 Blocked 的唯一边是 `Running --I/O: initiate-->`; 进入 Running 的唯一边来自 Ready
    + **来源**: OSTEP 4 §4.4; 考试常设「I/O 完成直接 Running」陷阱

- [ ] **命题 4.5 (纯 CPU 负载利用率 100%) (自拟)**:
    + **假设**: 至少 1 个 ready 进程; 所有进程不做 I/O; 调度器不空转
    + **结论**: CPU 利用率 $=100\%$; 两个各需 $C$ 的进程总完成时间 $2C$
    + **注**: Homework `-l 5:100,5:100` 不用跑仿真器即可作答
    + **来源**: OSTEP 4 §4.4 + Homework

- [ ] **命题 4.6 (I/O 重叠可缩短总时间) (自拟)**:
    + **假设**: P0 需 $C_0$ 的 CPU + $I$ 的 I/O; P1 需 $C_1$ 的纯 CPU; 单核
    + **结论**: 允许重叠时总时间 $\le C_0+I+C_1$; 若 $C_1 \ge I$ 可做到 $C_0+C_1$; 若禁止切换则回到 $C_0+I+C_1$
    + **证明思路**: 重叠时 I/O 与 P1 的 CPU 并行, 取 $\max(I, C_1)$; 否则 I/O 期间 CPU 空转
    + **来源**: OSTEP 4 §4.4 + Figure 4.4

- [ ] **命题 4.7 (zombie 的必要性) (自拟)**:
    + **假设**: OS 需向父进程报告子进程的退出状态; 二者异步
    + **结论**: 子进程退出后 PCB 至少「状态 + 退出码 + 记账」必须保留到父进程 `wait*()` 为止; 该区间即 zombie, 长度 = 父进程从子退出到 `wait` 的时间
    + **推论**: 父永不 `wait` ⇒ zombie 永不消失; 父先死 ⇒ 子被 init 收养
    + **来源**: OSTEP 4 §4.5

- [ ] **wait() / waitpid()** (OSTEP 5 p.3–4):
    + **定义**: 父进程**阻塞 (block)** 直到某个子进程结束; 返回结束子进程的 PID, 无子可等返回 $-1$
    + **注**: `wait(NULL)` 不关心退出状态; `waitpid` 可指定子进程, 支持 `WNOHANG`, 可取 `status`
    + **来源**: OSTEP 5 §5.2; 命题 5.3

- [ ] **exec() 族** (OSTEP 5 p.5–6):
    + **定义**: 给定可执行文件名与参数, 装载其代码与静态数据, **覆盖**当前代码段与静态数据, 堆栈重新初始化, 然后从新程序入口跑
    + **注**: **不创建新进程** (PID 不变) 而是「**变换 (transform)**」; **成功则不返回**; 六变体 = `l`/`v` × `p` × `e`
    + **来源**: OSTEP 5 §5.3; 命题 5.4

- [ ] **重定向 (redirection)** (OSTEP 5 p.6–8):
    + **做法**: 子进程在 `exec` 前 `close(STDOUT_FILENO)` 再 `open(file, ...)` ⇒ 新文件拿到 fd 1 ⇒ 之后对 stdout 的写进文件
    + **前提**: UNIX 的 `open` 返回**最小空闲 fd**; 且 **fd 跨 `exec` 保持打开**
    + **来源**: OSTEP 5 §5.4 (命题 5.5, 5.6)

- [ ] **命题 5.1 (`fork` 返回值三分法) (自拟)**:
    + **假设**: `fork()` 成功, 父子从同一返回点继续
    + **结论**: 子得 $0$, 父得子 PID ($>0$), 失败 $-1$; `if (rc == 0)` 只有子进程进入
    + **证明思路**: 若二者返回值相同则无法区分父子 ⇒ 无法让子 `exec` 而父 `wait`, shell 模型崩溃; 父需要子 PID (用于 `wait`/`kill`), 子不需要父 PID (另有 `getppid`)
    + **来源**: OSTEP 5 §5.1

- [ ] **命题 5.2 (`fork` 计数) (自拟)**:
    + **假设**: 从 1 个进程开始, 顺序执行 $n$ 次都成功且**不被条件过滤**的 `fork`
    + **结论**: 共 $2^{n}$ 个进程; 每个进程各打印一次标记 ⇒ 共打印 $2^{n}$ 次
    + **推论**: 若 `fork` 写在 `if (rc == 0)` 里, 只有进入该分支的进程翻倍 — 先画树再数, 别套公式
    + **来源**: OSTEP 5 讲义 §2.4

- [ ] **命题 5.3 (`wait` 使子先打印) (自拟)**:
    + **假设**: 父在 `fork` 后立刻 `wait()`, 子会终止
    + **结论**: 子的打印必然早于父的打印
    + **证明思路**: 子先跑 ⇒ 子先打印; 父先跑 ⇒ 卡在 `wait`, 直到子退出才返回 ⇒ 父的打印被推后
    + **注**: 少数情形 `wait` 会在子退出前返回 (man page); 勿把「总会」当教条
    + **来源**: OSTEP 5 §5.2

- [ ] **命题 5.4 (`exec` 成功则不返回) (自拟)**:
    + **假设**: `exec…` 调用成功
    + **结论**: 调用点之后的语句不执行; 映像被替换, 堆栈重新初始化; **PID 不变**
    + **证明思路**: 新映像覆盖旧代码段, 调用点之后的指令已不存在 ⇒ 控制流无法回到那里; PCB 未销毁 ⇒ 是「变换」不是「新建」. 若 `exec` 失败 (返回 $-1$) 则后续语句仍会执行
    + **来源**: OSTEP 5 §5.3; 「1X 1Y 还是 1X 2Y」类题的分水岭

- [ ] **命题 5.5 (重定向依赖最小空闲 fd) (自拟)**:
    + **假设**: 子进程先 `close(STDOUT_FILENO)` (=1) 再 `open(file, O_CREAT|O_WRONLY|O_TRUNC, ...)`; `open` 返回最小空闲 fd
    + **结论**: 新文件恰好拿到 fd 1; 之后对 stdout 的写进文件
    + **证明思路**: 关 1 后最小空闲下标为 1 (0 与 2 仍占用) ⇒ `open` 返回 1; `printf` 按约定写 fd 1
    + **注**: 若先 `open` 再 `close(1)`, 新 fd 可能是 3, 重定向失效
    + **来源**: OSTEP 5 §5.4

- [ ] **命题 5.6 (fd 跨 `exec` 保留, 偏移也保留) (自拟)**:
    + **假设**: fd 未设 `FD_CLOEXEC`; 进程调用 `exec`
    + **结论**: fd 在新程序里仍有效且指向同一打开文件表项, 当前偏移延续; 若设了 `FD_CLOEXEC` 则 `exec` 时自动关闭
    + **证明思路**: `exec` 只替换地址空间, 不销毁 PCB ⇒ `ofile[]` 不变 ⇒ 表项里的偏移不变
    + **来源**: OSTEP 5 §5.4; shell 的 `>`, `|`, `2>&1` 全依赖此条

- [ ] **受限直接执行 (limited direct execution, LDE)** (OSTEP 6 p.1):
    + **定义**: 让程序**直接在 CPU 上跑** (直接执行), 但先把硬件配置好, **限制**它在没有 OS 协助时能做的事
    + **两个问题**: ① 受限操作 (I/O 等) 怎么办; ② OS 不在 CPU 上时怎么夺回 CPU
    + **来源**: OSTEP 6 §6.1, §6.5

- [ ] **陷阱表 (trap table)** (OSTEP 6 p.4–5):
    + **定义**: 开机时由 OS 用**特权指令**设置的「异常事件 → 处理程序地址」表; 硬件记到下次重启
    + **注**: 用户**不能**指定 trap 跳转地址 (否则可跳过权限检查); 只能用**系统调用号 (system-call number)** 请求服务; 装自己的陷阱表 = 接管机器
    + **来源**: OSTEP 6 §6.2

- [ ] **协作式 vs 非协作式 (cooperative / non-cooperative)** (OSTEP 6 p.7–9):
    + **定义**: 协作式 = OS 信任进程会经 syscall / `yield` / 非法操作把 CPU 交回; 非协作式 = OS 用**定时器中断 (timer interrupt)** 强行夺回
    + **注**: 纯用户态死循环使协作式失效, 只能重启; timer 的启动/关闭都是特权操作
    + **来源**: OSTEP 6 §6.3

- [ ] **上下文切换 (context switch)** (OSTEP 6 p.9–10):
    + **定义**: 保存当前进程的通用寄存器, PC, 内核栈指针, 恢复目标进程的这些值, 并**切换内核栈**
    + **两类保存**: 硬件把**用户寄存器**压**内核栈**; OS 软件把**内核寄存器**存进**进程结构 (`struct context`)**
    + **来源**: OSTEP 6 §6.3 + Figure 6.3

- [ ] **xv6 `swtch` (Figure 6.4)** (OSTEP 6 p.12):
    + **定义**: `void swtch(struct context *old, struct context *new)`; 汇编实现上把当前寄存器存入 `*old`, 再从 `*new` 装入
    + **关键三句**: `popl 0(%eax)` 存 `eip`; `movl %esp, 4(%eax)` 存 `esp`; `movl 4(%eax), %esp` **换栈**, 随后 `pushl 0(%eax)` + `ret` 跳进新上下文
    + **来源**: OSTEP 6 §6.3

- [ ] **命题 6.1 (无限制直接执行必然失控) (自拟)**:
    + **假设**: 采用 Figure 6.1 协议 (普通 call 进 `main`, 无模式切换, 无定时器)
    + **结论**: 用户程序死循环且不发 syscall 时, OS **永远**拿不回 CPU; 特权指令也无法阻止
    + **证明思路**: 进入 `main` 后 PC 只在用户代码里; OS 要运行必须有事件把 PC 交给它, 而该协议里既无 trap 也无中断
    + **来源**: OSTEP 6 §6.1

- [ ] **命题 6.2 (trap 是唯一受控入口) (自拟)**:
    + **假设**: 陷阱表只由内核在开机时用特权指令设置; 用户态不能改表, 也不能让 trap 跳到自己指定的地址
    + **结论**: 用户进内核的唯一合法路径是「trap + 系统调用号」; 内核可保证每次进入都先检查编号
    + **推论**: trap 保证「入口」可控, 但**参数**仍须内核再查 (如 `write` 的缓冲区地址不能指向内核空间)
    + **来源**: OSTEP 6 §6.2

- [ ] **命题 6.3 (timer 给出抢占延迟上界) (自拟)**:
    + **假设**: timer 每 $T$ ms 引发一次中断; 中断处理与调度决策耗时 $H$; 进程不配合
    + **结论**: 从「OS 想收回 CPU」到「OS 真正跑起来」的延迟 $\le T+H$, 且与进程行为无关
    + **推论**: $T$ 小 ⇒ 响应好但开销大; $T$ 大 ⇒ 开销小但交互差 — 这正是「性能 vs 控制」
    + **来源**: OSTEP 6 §6.3

- [ ] **命题 6.4 (两类保存缺一不可) (自拟)**:
    + **假设**: 用户寄存器在 trap 时由硬件压入 P 的内核栈; `switch` 时把内核寄存器存进 P 的 `struct context`
    + **结论**: 只做前者 ⇒ 内核续跑点丢失; 只做后者 ⇒ 用户现场丢失
    + **证明思路**: 硬件只保存「进内核那一刻」的寄存器, 不管内核之后改过什么; 内核栈每进程私有, 换栈后读的是别人的栈
    + **来源**: OSTEP 6 §6.3

- [ ] **命题 6.5 (关中断以原子性换延迟) (自拟)**:
    + **假设**: 处理一次中断需 $H$; 处理期间关中断, 关中断时长 $D$
    + **结论**: 关中断使临界区对中断而言原子, 代价是响应延迟增加 $D$; $D$ 期间到达的同类请求可能**丢失**
    + **注**: 只解决单处理器互斥; 多核要靠锁 — 见 Lec08
    + **来源**: OSTEP 6 §6.4

- [ ] **命题 6.6 (重做本条 vs 下一条的判据) (自拟)**:
    + **假设**: 事件发生时正在执行指令 $I$; 处理完后要设置 PC
    + **结论**: $I$ 的预定效果**尚未完成** (TLB miss, 可修复 page fault) ⇒ PC 设回 $I$ (**重做**); $I$ **已按语义完成** (syscall, timer interrupt) ⇒ PC 设为下一条 (`+1` 继续)
    + **证明思路**: 正确性要求每条指令恰好生效一次; 未完成就前进会丢失效果, 已完成又重做会生效两次. 这正是 fault 与 trap/interrupt 的体系结构定义差别
    + **注**: 除零等 **abort** 不可修复, 进程被终止, 谈不上 PC 往哪走
    + **来源**: OSTEP 6 讲义 §7; 2023 Final Q1

- [ ] **mode switch ≠ context switch (自拟)**:
    + **假设**: 一次 `read()` 成功返回**同一**进程
    + **结论**: 有 **mode switch** (user→kernel→user, 至少 2 次), **无 context switch**
    + **判据**: mode switch = 换特权级 (每次 syscall/timer 必然); context switch = 换执行实体 (仅调度器决定换人时)
    + **来源**: OSTEP 6 讲义 §7.2

### OSTEP 7 — Scheduling: Introduction (调度导论)

- [ ] **OSTEP 7 — 工作负载假设 (workload assumptions)**:
    + **假设**: 讨论最简调度模型时, 先接受 ch.7 的 5 条简化
    + **定义**: (1) 各作业运行时间**相同**; (2) 所有作业**同时到达** ($T_{\mathrm{arrival}} = 0$); (3) 一旦开始**跑到完成** (非抢占); (4) 只用 CPU, **不做 I/O**; (5) 每个作业的**运行时间已知** (调度器「全知 / omniscient」)
    + **注**: 第 5 条最不现实; 后续每节各放松一条, 放松哪条就暴露哪个策略的短板
    + **来源**: 讲义 §2; OSTEP §7.1

- [ ] **OSTEP 8 — 多级反馈队列 (MLFQ)**:
    + **假设**: 事先**不知道**作业长度; 系统可维护若干条不同优先级的队列
    + **定义**: 多条**优先级队列**; 就绪作业坐在其中一条; 调度器按**观察到的行为**动态改变其队列 (优先级), 用**过去**预测**未来**
    + **来源**: 讲义 §1, §2; OSTEP §8.1

- [ ] **OSTEP 9 — 比例份额调度 (proportional-share scheduling)**:
    + **假设**: 我们关心的是「每个作业拿到多少百分比」, 而非周转或响应
    + **定义**: 保证每个作业获得一定比例的 CPU 时间; 亦称**公平份额调度 (fair-share scheduling)**
    + **来源**: 讲义 §1; OSTEP §9.1

- [ ] **OSTEP 26 — 线程 (thread)**:
    + **假设**: 一个进程内可以有多个执行流
    + **定义**: 进程内**可独立调度的执行序列**; 有自己的 **PC, 私有寄存器组, 栈** (TCB 保存状态), 但**共享地址空间**
    + **注**: 每个线程很像一个独立进程, **唯一区别是共享地址空间**
    + **来源**: 讲义 §1; OSTEP Ch.26 开篇

### OSTEP 27 Interlude: Thread API (Ch.27)

- [ ] **线程 (thread)** (OSTEP 27 p.1):
    + **定义**: 进程内的一个执行流; 有**独立的调用栈与寄存器现场**, 与同进程其他线程**共享地址空间** (代码, 全局数据, 堆, 打开的文件)
    + **注**: 因此线程间共享数据很容易, 保护共享数据则完全由程序员负责
    + **来源**: OSTEP 27 开篇

- [ ] **线程属性 (thread attributes)** (OSTEP 27 §27.1):
    + **定义**: `pthread_attr_t` 描述线程的栈大小, 调度优先级, detached 等; 需 `pthread_attr_init()` 后使用
    + **注**: 入门代码一律传 `NULL`
    + **来源**: OSTEP 27 p.2

- [ ] **分离线程 (detached thread)** (OSTEP 27 §27.2):
    + **定义**: 终止后由系统自动回收资源的线程; 不需要也不能 `join`
    + **注**: 长驻 worker 线程常用; 普通并行任务应 `join`, 否则可能泄漏栈等资源
    + **来源**: OSTEP 27 p.5

- [ ] **互斥锁 (mutex)** (OSTEP 27 §27.3):
    + **定义**: `pthread_mutex_t`; `pthread_mutex_lock` 与 `pthread_mutex_unlock` 包住**临界区**
    + **语义**: 锁空闲则取得并返回; 被他人持有则不返回, 直到对方 unlock; 只有持有者可 unlock
    + **来源**: OSTEP 27 p.5-6

- [ ] **锁的两种初始化** (OSTEP 27 §27.3):
    + **静态**: `pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;`
    + **动态**: `pthread_mutex_init(&lock, NULL)`; 用完 `pthread_mutex_destroy(&lock)`
    + **注**: 不初始化会导致「有时对有时错」; 生产代码应检查每个返回值
    + **来源**: OSTEP 27 p.6

- [ ] **条件变量 (condition variable, CV)** (OSTEP 27 §27.4):
    + **定义**: `pthread_cond_t`; 一个等待队列, 线程在条件不满足时 `wait`, 别人改变状态后 `signal`
    + **注**: 必须与一把互斥锁配套; CV 本身**不记录条件是否发生**
    + **来源**: OSTEP 27 p.7

- [ ] **`pthread_cond_wait`** (OSTEP 27 §27.4):
    + **定义**: `int pthread_cond_wait(pthread_cond_t *cond, pthread_mutex_t *mutex)`
    + **三步语义**: ① 原子地**释放** mutex; ② 挂入 cond 队列并**睡眠**; ③ 被唤醒后**重新获取** mutex 再返回
    + **注**: 调用时必须已持有 mutex; 返回时仍持有
    + **来源**: OSTEP 27 p.7-8

- [ ] **伪唤醒 (spurious wakeup)** (OSTEP 27 §27.4):
    + **定义**: 某些 pthread 实现可能在没有 signal 时让等待线程醒来
    + **注**: 这是必须用 `while` 重查条件的理由之一
    + **来源**: OSTEP 27 p.8

- [ ] **Mesa 语义 (Mesa semantics)** (OSTEP 27 §27.4):
    + **定义**: signal 只是「状态可能变了」的**提示**, 不保证被唤醒线程运行时条件仍成立
    + **注**: 与之相对的 Hoare 语义要求唤醒后立即切换, 真实系统几乎都用 Mesa
    + **来源**: OSTEP 27 p.8; OSTEP 30 §30.2

- [ ] **状态变量 (state variable)** (OSTEP 27 §27.4):
    + **定义**: 记录「线程等待的条件是否已经发生」的共享变量, 如 `done`, `ready`, `count`
    + **注**: 因为 CV 不记历史, 状态变量不可省; 修改它必须持锁
    + **来源**: OSTEP 27 p.7-8; OSTEP 30 §30.1

- [ ] **命题 27.1 (参数生命周期必须覆盖线程使用期) (自拟)**:
    + **假设**: 线程入口参数是地址 `p`; 创建者在线程读取 `p` 之前离开 `p` 的作用域
    + **结论**: 线程读到已失效的栈内存, 行为不可预测
    + **证明思路**: 创建与运行是并发的, 没有机制保证线程「立刻运行」; 创建者一返回, 栈帧被弹出, 地址可被后续调用复用. 故参数必须活到 `join` 之前, 或放在堆上
    + **来源**: OSTEP 27 §27.1 原文警告

- [ ] **命题 27.2 (返回线程栈地址是未定义行为) (自拟)**:
    + **假设**: 线程入口返回指向其局部变量 (`myret_t oops`) 的指针
    + **结论**: `join` 之后解引用该指针是未定义行为; 可能「碰巧正确」, 也可能被覆盖
    + **证明思路**: 线程 return 时栈帧销毁, 该地址进入空闲栈区, 下一次函数调用即可覆盖; 返回值本身只是地址, 不复制内容
    + **来源**: OSTEP 27 §27.2 反面教材

- [ ] **命题 27.3 (CV 无历史, 故必须有状态变量) (自拟)**:
    + **假设**: 通知方可能在等待方调用 `wait` 之前就 `signal`; CV 不保存信号
    + **结论**: 若等待方无条件 `wait`, 会永久睡死; 必须先检查状态变量, 且状态变量要在持锁下修改
    + **证明思路**: signal 只从队列摘一个等待者; 队列为空时无事可做, 信号消失. 状态变量是唯一能跨时间保留「已发生」的事实
    + **来源**: OSTEP 27 §27.4; OSTEP 30 Fig 30.4

- [ ] **命题 27.4 (Mesa 语义下必须 `while`) (自拟)**:
    + **假设**: 采用 Mesa 语义, 且允许伪唤醒
    + **结论**: `if (cond) wait;` 不足以保证醒来后条件成立; `while (!cond) wait;` 才正确
    + **证明思路**: 从被唤醒到真正运行之间, 别的线程可能改变状态; 伪唤醒时根本没有状态改变. `while` 把「醒来」降级为「值得再看一眼」
    + **来源**: OSTEP 27 §27.4; OSTEP 30 §30.2

- [ ] **命题 27.5 (`wait` 的放锁与睡眠必须原子) (自拟)**:
    + **假设**: `wait` 把「放锁」与「睡眠」分成两步, 中间可被插队
    + **结论**: 会出现丢失唤醒: 通知方在两步之间改状态并 signal, 等待方随后睡下, 永远不醒
    + **证明思路**: 通知方只在「等待者已在队列里」时才可能唤醒它; 若等待者尚未入队, signal 落空. 原子化消除这个窗口
    + **来源**: OSTEP 27 §27.4; OSTEP 30 Fig 30.5

- [ ] **创建 + join**:
    + `pthread_create(&p, NULL, fn, &args); assert(rc == 0);`
    + `pthread_join(p, (void **) &ret);`
    + 参数放**堆**或活在 join 之前; 返回值放**堆**

- [ ] **互斥临界区**:
    + `Pthread_mutex_lock(&m); /* shared */ Pthread_mutex_unlock(&m);`
    + 锁必须初始化; 临界区尽量短

- [ ] **CV 等待 / 通知**:
    + 等待: `lock; while (!cond) wait(&c, &m); unlock;`
    + 通知: `lock; cond = 1; signal(&c); unlock;`

- [ ] **锁 (lock)** (OSTEP 28 §28.1):
    + **定义**: 一个保存锁状态的变量; 状态为 **available (unlocked/free)** 或 **acquired (locked/held)**
    + **语义**: `lock()` 在空闲时取得锁并进入临界区, 被占时不返回; `unlock()` 释放, 若有等待者则其中一个最终取得
    + **注**: 锁只保证互斥, 不保证顺序与公平
    + **来源**: OSTEP 28 p.1-2

- [ ] **粗粒度 / 细粒度锁 (coarse-grained / fine-grained locking)** (OSTEP 28 §28.2):
    + **定义**: 粗粒度 = 一把大锁保护所有临界区; 细粒度 = 不同数据用不同锁
    + **注**: 细粒度并发高, 但要小心死锁与一致性
    + **来源**: OSTEP 28 p.2

- [ ] **锁的三条评价标准** (OSTEP 28 §28.4):
    + **正确性 (correctness)**: 是否提供互斥 (一票否决)
    + **公平性 (fairness)**: 争用者是否都有机会; 是否会**饥饿 (starve)**
    + **性能 (performance)**: 无争用 / 单 CPU 争用 / 多 CPU 争用三种场景
    + **来源**: OSTEP 28 p.3

- [ ] **关中断 (disable interrupts)** (OSTEP 28 §28.5):
    + **定义**: 在临界区内关中断, 使单核上无法被打断
    + **缺点**: 要求信任任意线程执行特权操作; **多核无效**; 长时间关中断会**丢失中断**
    + **注**: 只在 OS 内部有限使用
    + **来源**: OSTEP 28 p.4-5

- [ ] **自旋等待 (spin-waiting)** (OSTEP 28 §28.6):
    + **定义**: 循环检查锁状态, 不让出 CPU
    + **注**: 单核上可能让等待者空烧整个时间片
    + **来源**: OSTEP 28 p.6

- [ ] **测试并设置 (test-and-set, TAS)** (OSTEP 28 §28.7):
    + **定义**: 原子地返回 `*old_ptr` 的旧值, 并把 `*old_ptr` 写成 `new`
    + **架构名**: SPARC `ldstub`, x86 `xchg`
    + **来源**: OSTEP 28 p.6-7

- [ ] **自旋锁 (spin lock)** (OSTEP 28 §28.7):
    + **定义**: 用 TAS 等原子指令实现, 拿不到锁就自旋的锁
    + **注**: 单核上需要**抢占式调度器**, 否则持锁者永不被换下
    + **来源**: OSTEP 28 p.8

- [ ] **比较并交换 (compare-and-swap, CAS)** (OSTEP 28 §28.9):
    + **定义**: 若 `*ptr == expected` 则写 `new`, 无论如何返回原值; 整条原子
    + **注**: 比 TAS 强在**条件更新**, 可用于 lock-free 结构
    + **来源**: OSTEP 28 p.10

- [ ] **链接加载 / 条件存储 (load-linked / store-conditional, LL/SC)** (OSTEP 28 §28.10):
    + **定义**: LL 取值并记住地址; SC 仅当「自 LL 以来该地址未被写过」才写入并返回 1, 否则返回 0
    + **注**: MIPS/Alpha/PowerPC/ARM 提供; 两线程只有一个 SC 能成功
    + **来源**: OSTEP 28 p.11-12

- [ ] **取并加 (fetch-and-add)** (OSTEP 28 §28.11):
    + **定义**: 原子地返回旧值并把值加一
    + **注**: 用于 **ticket lock**
    + **来源**: OSTEP 28 p.12

- [ ] **票据锁 (ticket lock)** (OSTEP 28 §28.11):
    + **定义**: `lock` 用 `FetchAndAdd(&ticket)` 领号; 自旋等 `turn == myturn`; `unlock` 执行 `turn++`
    + **注**: 提供**有界等待**, 不会饥饿
    + **来源**: OSTEP 28 p.13-14

- [ ] **`yield()`** (OSTEP 28 §28.13):
    + **定义**: 系统调用; 把调用者从 **running** 移到 **ready**, 让另一线程运行
    + **注**: 比纯自旋好, 但 100 线程仍有大量上下文切换; 不防饥饿
    + **来源**: OSTEP 28 p.14-15

- [ ] **`park()` / `unpark(tid)`** (OSTEP 28 §28.14):
    + **定义**: Solaris 原语; `park` 让调用线程睡眠, `unpark(tid)` 唤醒指定线程
    + **注**: 与队列配合可造无饥饿锁
    + **来源**: OSTEP 28 p.16

- [ ] **guard 锁** (OSTEP 28 §28.14):
    + **定义**: 一把短临界区的自旋锁, 保护 `flag` 与等待队列的操作
    + **注**: 把自旋从「整个临界区」缩小到「几条簿记指令」
    + **来源**: OSTEP 28 p.16-17

- [ ] **直接移交 (handoff)** (OSTEP 28 §28.14):
    + **定义**: `unlock` 把锁直接交给队首: `unpark(queue_remove(q))`, 且**不把 `flag` 清 0**
    + **注**: 被唤醒者从 `park` 返回时不在 guard 内, 无法安全设 `flag`
    + **来源**: OSTEP 28 p.17-18

- [ ] **唤醒/等待竞态 (wakeup/waiting race)** (OSTEP 28 §28.14):
    + **定义**: 线程即将 `park` 时被切换, 另一线程已 `unpark` 它; 它随后 `park` 就永远睡
    + **解法**: `setpark()` (在 park 前声明即将睡), 或把 guard 传进内核原子完成
    + **来源**: OSTEP 28 p.18

- [ ] **快速用户态互斥量 (futex)** (OSTEP 28 §28.15):
    + **定义**: Linux 的 `futex_wait(address, expected)` / `futex_wake(address)`
    + **编码**: 一个整数的**最高位** = 是否被持有; **其余位** = 等待者数
    + **注**: 无争用快路径只做一次原子操作
    + **来源**: OSTEP 28 p.18-20

- [ ] **两阶段锁 (two-phase lock)** (OSTEP 28 §28.16):
    + **定义**: 第一阶段自旋一段时间; 失败则第二阶段睡眠, 等锁释放时被唤醒
    + **注**: Linux mutex 只自旋一次; Dahm lock 是早期两阶段锁
    + **来源**: OSTEP 28 p.20

- [ ] **优先级反转 / 优先级继承 (priority inversion / inheritance)** (OSTEP 28 §28.14 aside):
    + **定义**: 高优先级线程等低优先级持有的锁, 被中优先级线程间接饿死
    + **解法**: 避免自旋锁; 临时提升低者优先级 (继承); 所有线程同优先级
    + **来源**: OSTEP 28 p.17

- [ ] **命题 28.1 (单 flag 不互斥) (自拟)**:
    + **假设**: 锁只用 `int flag`, `lock` 先 `while (flag == 1)` 再 `flag = 1`
    + **结论**: 存在交错使两个线程都看到 `flag == 0` 并都置 1, 同时进入临界区
    + **证明思路**: test 与 set 是两条普通指令, 中间可被中断; 两个线程各读到旧值 0, 各自写 1. 互斥要求「检查并占用」不可分割
    + **来源**: OSTEP 28 Fig 28.1/28.2

- [ ] **命题 28.2 (TAS 自旋锁提供互斥) (自拟)**:
    + **假设**: `TestAndSet` 原子; 锁初值 0
    + **结论**: 至多一个线程能把 `flag` 从 0 改成 1, 其余线程必在 while 中自旋
    + **证明思路**: 每个线程的「读旧值 + 写 1」是一个原子步; 只有第一个看到 0 的线程返回 0 并获锁; 之后所有原子步返回 1
    + **来源**: OSTEP 28 §28.7

- [ ] **命题 28.3 (单核自旋浪费 N-1 个时间片) (自拟)**:
    + **假设**: 单 CPU; 持锁者在临界区内被抢占; 其余 N-1 个线程各得一个时间片 q, 期间持锁者不被调度
    + **结论**: 浪费 (N-1)q
    + **证明思路**: 等待者拿不到锁 (持有者不在运行), 整个时间片只执行自旋指令
    + **来源**: OSTEP 28 §28.8

- [ ] **命题 28.4 (ticket lock 有界等待) (自拟)**:
    + **假设**: `ticket` 只增不减, 每个线程领到唯一号; `turn` 每次 unlock 加一
    + **结论**: 每个领到号的线程最终都会被叫到, 不会饥饿
    + **证明思路**: 号按申请顺序单调递增; `turn` 从 0 开始逐个加一, 持有较小号的线程先被服务; 有限个线程 ⇒ 有限步后轮到任意给定号
    + **来源**: OSTEP 28 §28.11

- [ ] **命题 28.5 (队列锁的 handoff 不清 flag) (自拟)**:
    + **假设**: `unlock` 发现队列非空, 调 `unpark(队首)` 而不置 `flag = 0`
    + **结论**: 被唤醒者从 `park` 返回时已「持有」锁; 若先清 0, 会有窗口让第三者抢锁
    + **证明思路**: 被唤醒者不在 guard 内, 不能安全地重新设 `flag = 1`; 直接保持 1 等于把所有权传过去, 同时防止第三者插入
    + **来源**: OSTEP 28 §28.14

- [ ] **命题 28.6 (futex 一个整数编码两件事) (自拟)**:
    + **假设**: 最高位表示 held, 其余位表示等待者数
    + **结论**: `mutex < 0` ⇔ 锁被持有; `unlock` 加 `0x80000000` 后为 0 ⇔ 无等待者; 否则需 `futex_wake`
    + **证明思路**: 最高位是符号位; 加 `0x80000000` 清掉 held 位, 剩下的正是等待者计数
    + **来源**: OSTEP 28 Fig 28.10

- [ ] **命题 28.7 (两阶段锁是折中) (自拟)**:
    + **假设**: 临界区短且争用轻; 自旋阶段长度可调
    + **结论**: 两阶段锁能减少「本可立刻拿到却去睡」的切换, 又避免「长期自旋」的浪费; 但最优自旋长度依赖负载
    + **证明思路**: 自旋成功 ⇒ 省一次上下文切换; 自旋失败 ⇒ 只损失有限条指令. 两端代价的平衡点随临界区长度与线程数移动
    + **来源**: OSTEP 28 §28.16

- [ ] **TAS 自旋锁**: `while (TestAndSet(&flag, 1) == 1);` / `flag = 0`

- [ ] **CAS 锁**: `while (CompareAndSwap(&flag, 0, 1) == 1);`

- [ ] **ticket lock**: `myturn = FetchAndAdd(&ticket); while (turn != myturn);` / `turn++`

- [ ] **队列锁**: guard 自旋 → 看 `flag` → 入队 + `park`; unlock → 队空清 flag, 否则 `unpark` 队首

- [ ] **futex 锁**: 快路径 `atomic_bit_test_set(mutex, 31)`; 慢路径 `futex_wait`; unlock 用 `atomic_add_zero(mutex, 0x80000000)`

- [ ] **生产者/消费者 (producer/consumer)** (OSTEP 30 §30.2):
    + **定义**: 生产者把数据放进有界缓冲区, 消费者取出; 缓冲区满则生产者等, 空则消费者等
    + **注**: 又称**有界缓冲区问题 (bounded buffer problem)**; 管道与工作队列都是实例
    + **来源**: OSTEP 30 p.6

- [ ] **有界缓冲区 (bounded buffer)** (OSTEP 30 §30.2):
    + **定义**: 容量有限 (MAX 个槽) 的共享缓冲区; 用 `count` 判满/空, `fill_ptr`/`use_ptr` 环形推进
    + **注**: 多槽减少上下文切换, 并允许多生产者/消费者并发
    + **来源**: OSTEP 30 p.12-13

- [ ] **覆盖条件 (covering condition)** (OSTEP 30 §30.3):
    + **定义**: 各等待者等**不同阈值**时, 无法定向唤醒; 用 `broadcast` 保守地唤醒所有, 各自重查
    + **注**: 代价是多余唤醒; 若「只有 broadcast 才行」, 先怀疑有 bug
    + **来源**: OSTEP 30 p.15-16

- [ ] **命题 30.1 (CV 无历史, 状态变量不可省) (自拟)**:
    + **假设**: 通知方可能在等待方 `wait` 前 signal; CV 不保存
    + **结论**: 等待方必须先用状态变量判断「是否已发生」, 否则可能永久睡
    + **证明思路**: signal 只作用于当前队列; 队列空时无事发生. 只有状态变量能跨时间保留事实
    + **来源**: OSTEP 30 Fig 30.3/30.4

- [ ] **命题 30.2 (`if` 在 Mesa 语义下会失败) (自拟)**:
    + **假设**: 单 CV + `if (count == 0) wait`, 两个消费者
    + **结论**: 被唤醒的消费者可能在真正运行时发现数据已被另一个消费者取走, `get()` 的断言触发
    + **证明思路**: 从 signal 到被唤者运行之间, 第三个线程可改变 `count`; `if` 只检查一次, 不重查
    + **来源**: OSTEP 30 Fig 30.8/30.9

- [ ] **命题 30.3 (单 CV 会同类互唤, 最终全睡) (自拟)**:
    + **假设**: 单 CV + `while`, 两个消费者一个生产者
    + **结论**: 消费者取走数据后的 signal 可能唤醒另一个消费者, 而非生产者; 三人最终全睡
    + **证明思路**: CV 队列不区分等待原因; signal 唤醒的是「某个等待者」, 不保证是「该醒的那类」
    + **来源**: OSTEP 30 Fig 30.10/30.11

- [ ] **命题 30.4 (两 CV 定向唤醒正确) (自拟)**:
    + **假设**: producer 等 `empty` / signal `fill`; consumer 等 `fill` / signal `empty`
    + **结论**: consumer 不会唤醒 consumer, producer 不会唤醒 producer; v2 死锁被设计消除
    + **证明思路**: 每类线程只在自己关心的 CV 上等, 只在对方关心的 CV 上发信号 ⇒ 唤醒类别正确
    + **来源**: OSTEP 30 Fig 30.12

- [ ] **命题 30.5 (覆盖条件必须 broadcast) (自拟)**:
    + **假设**: 多个线程在同一个 CV 上等不同大小的空闲内存; `free` 只 signal 一个
    + **结论**: 可能唤醒一个「需求仍不满足」的线程, 而真正能满足的线程继续睡
    + **证明思路**: signal 的选择与阈值无关; 只有让所有等待者都重查, 才能保证不漏
    + **来源**: OSTEP 30 Fig 30.15

- [ ] **CV join**: `lock; while (!done) wait(&c,&m); unlock;` / `lock; done=1; signal(&c); unlock;`

- [ ] **两 CV 生产者/消费者**:
    + producer: `lock; while (count==MAX) wait(&empty,&m); put; signal(&fill); unlock;`
    + consumer: `lock; while (count==0) wait(&fill,&m); get; signal(&empty); unlock;`

- [ ] **覆盖条件**: `lock; while (bytesLeft < size) wait(&c,&m); ...; unlock;` / `lock; bytesLeft += size; broadcast(&c); unlock;`

- [ ] **信号量 (semaphore)** (OSTEP 31 §31.1):
    + **定义**: 含一个整数值的对象, 只能通过 `sem_wait` / `sem_post` 两条原子操作访问
    + **初始化**: `sem_init(&s, 0, value)`; 第二参数 0 = 同一进程内线程共享
    + **来源**: OSTEP 31 p.1-2

- [ ] **二值信号量 (binary semaphore)** (OSTEP 31 §31.2):
    + **定义**: 初值 1, 值只在 0/1 间变化的信号量; 等价于互斥锁
    + **注**: 初值取 0 会让第一个 wait 就睡; 取 2 会失去互斥
    + **来源**: OSTEP 31 p.3-4

- [ ] **计数信号量 (counting semaphore)** (OSTEP 31 §31.1):
    + **定义**: 初值 N, 表示有 N 份资源可立刻发放
    + **注**: 第 N+1 个 wait 会把值减负并睡眠
    + **来源**: OSTEP 31 p.1-2

- [ ] **顺序同步 (ordering)** (OSTEP 31 §31.3):
    + **定义**: 用初值 0 的信号量让一个线程等另一个线程完成事件
    + **注**: join 例中 parent `wait`, child `post`; child 先 post 时值变 1, 通知被保存
    + **来源**: OSTEP 31 p.4-6

- [ ] **读者-写者锁 (reader-writer lock)** (OSTEP 31 §31.5):
    + **定义**: 允许多读者并发, 写者独占的锁; `readers` 计数 + `writelock`
    + **注**: 首读者 `wait(&writelock)`, 末读者 `post(&writelock)`
    + **来源**: OSTEP 31 p.11-12

- [ ] **写者饥饿 (writer starvation)** (OSTEP 31 §31.5):
    + **定义**: 读者不断进入, `readers` 永不归 0, 写者永远拿不到写锁
    + **解法**: 写者等待时阻止新读者进入 (增加等待标志)
    + **来源**: OSTEP 31 p.11-12

- [ ] **哲学家就餐 (dining philosophers)** (OSTEP 31 §31.6):
    + **定义**: 五个哲学家, 五把叉, 吃饭需左右两把; 要无死锁, 无饥饿, 高并发
    + **注**: 全拿左叉 ⇒ 循环等待死锁; 一人反序拿 ⇒ 破环
    + **来源**: OSTEP 31 p.13-16

- [ ] **线程节流 (throttling)** (OSTEP 31 §31.7):
    + **定义**: 用初值为并发上限的信号量限制同时进入某区域的线程数
    + **注**: 属**准入控制 (admission control)**; 防内存密集区 thrash
    + **来源**: OSTEP 31 p.16

- [ ] **命题 31.1 (初值 = 立刻愿意发放的资源数) (自拟)**:
    + **假设**: 初值 v, 初始无等待者, 尚无 post
    + **结论**: 前 v 个 `sem_wait` 立即通过; 第 v+1 个把值减到 -1 并睡
    + **证明思路**: 每次 wait 减一, 只有减完非负才返回; 从 v 开始最多 v 次非负
    + **来源**: OSTEP 31 §31.3 Kivolowitz 提示

- [ ] **命题 31.2 (信号量记历史, post 可累积) (自拟)**:
    + **假设**: 无等待者时调用 `sem_post`
    + **结论**: 值加一, 该通知被保存; 后来的 `sem_wait` 可直接消费而不睡
    + **证明思路**: 值就是「尚未消费的 post 数」; wait 减一即消费一份. 与 CV 的 signal 丢失形成对比
    + **来源**: OSTEP 31 Fig 31.8

- [ ] **命题 31.3 (先拿 mutex 再等资源会死锁) (自拟)**:
    + **假设**: producer/consumer 中先 `sem_wait(&mutex)`, 再 `sem_wait(&empty/full)`
    + **结论**: consumer 持 mutex 等 full, producer 等 mutex 才能 post full ⇒ 循环等待
    + **证明思路**: 持锁睡眠阻塞了唯一能产生「被等资源」的线程
    + **来源**: OSTEP 31 Fig 31.11

- [ ] **命题 31.4 (读者-写者锁偏向读者) (自拟)**:
    + **假设**: 读者持续到达, 且每个读者到达时 `readers > 0`
    + **结论**: `readers` 不归 0, 写者永远等不到 `writelock`, 可能饥饿
    + **证明思路**: 写者只在 `readers == 0` 时获准; 新读者不检查是否有写者在等, 直接加入
    + **来源**: OSTEP 31 §31.5

- [ ] **命题 31.5 (哲学家破环解无死锁) (自拟)**:
    + **假设**: P4 先右后左, 其余先左后右; 每把叉是二值信号量
    + **结论**: 不可能出现「每人持一把叉等下一把」的循环
    + **证明思路**: 若人人持有第一把, 则 P4 持有 f0, 而 f0 是 P0 的左叉, 二者不能同时持有 f0, 矛盾
    + **来源**: OSTEP 31 Fig 31.16

- [ ] **命题 31.6 (sem_wait/post 不必同一线程) (自拟)**:
    + **假设**: 信号量只要求 wait/post 原子, 不记录持有者
    + **结论**: 一个线程 `sem_wait`, 另一个线程 `sem_post` 是合法且常用的
    + **证明思路**: 信号量是计数资源, 没有 owner 字段; join/生产者消费者都靠跨线程配对工作
    + **注**: 互斥锁相反, 必须谁 lock 谁 unlock
    + **来源**: OSTEP 31 §31.3; 2023 Final Q2

- [ ] **二值锁**: `sem_init(&m,0,1); sem_wait(&m); /* CS */ sem_post(&m);`

- [ ] **生产者/消费者**: `empty=MAX, full=0, mutex=1`; 先 wait 资源, 再 wait mutex; 释放顺序相反

- [ ] **一句话记法**:
    + 锁 = **占用位**, 不记排队历史
    + CV = **门铃**, 按的时候没人就白按
    + 信号量 = **筹码**, 发出去的筹码留在桌上
    + 裸 flag = **便利贴**, 只看当前值, 没人负责叫醒

### OSTEP 32 Common Concurrency Problems (Ch.32)

- [ ] **原子性违反 (atomicity violation)** (OSTEP 32 p.2):
    + **设定**: 多个线程访问同一共享内存位置; 某段代码**本意**要原子执行
    + **定义**: 多个内存访问之间期望的**可串行化 (serializability)** 被破坏 — 即一段代码本应原子, 但执行时**未强制**其原子性 [L+08]
    + **注**: 典型形状是「检查-使用 (check-then-use)」: 检查后, 使用前被别的线程写入
    + **来源**: OSTEP 32 §32.2 + Figure 32.2

- [ ] **顺序违反 (order violation)** (OSTEP 32 p.3):
    + **设定**: 两组内存访问 A 与 B 之间存在**必需**的先后 (A 必须先于 B)
    + **定义**: 两组内存访问之间期望的**顺序被颠倒** — A 本应总在 B 之前执行, 但执行时**未强制**该顺序 [L+08]
    + **注**: 典型形状是「创建者-被创建者」: 新线程在初始化完成前就读全局变量
    + **来源**: OSTEP 32 §32.2 + Figure 32.4

- [ ] **可串行化 (serializability)** (OSTEP 32 p.2):
    + **设定**: 一组并发执行的操作
    + **定义**: 若其效果等价于这些操作按**某个串行顺序**依次执行, 则称该组执行**可串行化**
    + **注**: 原子性违反就是「本该可串行化的两段被交错」
    + **来源**: OSTEP 32 §32.2

- [ ] **原子性假设 (atomicity assumption)** (OSTEP 32 p.3):
    + **设定**: 程序员写下一段依赖「中间不会被插入」的代码
    + **定义**: 代码隐含地假设某个代码区段**不会**被其他线程的访问插入; 该假设若不成立, 代码即失效
    + **来源**: OSTEP 32 §32.2

- [ ] **死锁 (deadlock)** (OSTEP 32 p.5):
    + **设定**: 若干线程各持资源, 又各自等待被对方持有的资源
    + **定义**: 线程 $A$ 持 $L_1$ 等 $L_2$, 而持 $L_2$ 的线程 $B$ 等 $L_1$; 双方互等, **谁也不能前进**
    + **注**: 图 32.6 的代码**不必然**死锁, 只有特定交错 (T1 先拿 L1 → 切换 → T2 拿 L2) 才死锁
    + **来源**: OSTEP 32 §32.3

- [ ] **自死锁 (self-deadlock)** (OSTEP 32 Homework):
    + **设定**: 非递归互斥锁; 同一线程对**同一把**锁连续 `lock` 两次
    + **定义**: 第二次 `lock` 永久阻塞自己 — 因为解锁只能由自己完成, 而自己已阻塞
    + **注**: `vector-global-order.c` 的 `v_dst == v_src` 特例就是为避开它
    + **来源**: OSTEP 32 Homework 第 4 问

- [ ] **资源分配图 (resource allocation graph)** (OSTEP 32 p.6):
    + **设定**: 节点 = 线程与资源; 线程 → 资源 = 持有, 资源 → 线程 = 被请求
    + **定义**: 描述等待关系的有向图; **图中出现环**表示循环等待 (单实例资源下等价于死锁)
    + **来源**: OSTEP 32 Figure 32.7

- [ ] **命题 32.1 (全量加锁修复原子性违反) (自拟) (fixing atomicity violation by uniform locking)**:
    + **假设**: 共享字段 $x$ 的**全部**读/写点都只在持有**同一把**互斥锁 $m$ 时进行; 临界区内不提前释放 $m$; 无递归死锁
    + **结论**: 「检查 $x$ → 依据其值使用 $x$」对任何同样遵守该协议的线程不可分割; 不会出现「检查时非 NULL, 使用时为 NULL」的交错
    + **证明思路**: 写者必须先获得 $m$, 而 $m$ 在读者释放前不可得 ⇒ 写只能整体落在读者临界区之前 (读者见 NULL, 不入分支) 或之后 (读者已用完)
    + **来源**: OSTEP 32 §32.2 + Figure 32.3

- [ ] **命题 32.2 (CV 修复顺序违反) (自拟) (condition-variable fix enforces the required order)**:
    + **假设**: 写方持 $m$ 依次执行「令 $x$ 可用」「置 `flag = 1`」「`signal(c)`」再放锁; 读方持 $m$ 执行 `while (flag == 0) wait(c, m);` 再读 $x$; 只有一个写方, `flag` 只由 0 变 1
    + **结论**: 读方读到 $x$ 时 $x$ 必已可用; 且读方**不会永久阻塞**
    + **证明思路**: 退出 `while` 需持锁读到 `flag == 1`, 而该写发生在 $x$ 可用之后 ⇒ 顺序成立; 若读方先到则 `wait` 原子放锁, 写方必能置位并 `signal` (信号在同锁下发出, 不丢) ⇒ 无永久阻塞
    + **推论**: 不能省状态变量 `flag`, 因为 CV **不记历史信号**; 不能用 `if`, 因为 **Mesa 语义**下唤醒后条件可能已不成立
    + **来源**: OSTEP 32 §32.2 + Figure 32.5; 2023 Final Q2

- [ ] **定理 32.3 (Coffman 必要条件) (Coffman necessary conditions for deadlock)** (OSTEP 32 p.7):
    + **假设**: 系统处于死锁: 存在非空线程集, 每个线程都在等待被集合内另一线程持有的资源, 且无人能前进
    + **结论**: 下列四条**同时**成立, 缺一不可: ① **互斥 (mutual exclusion)**; ② **持有并等待 (hold-and-wait)**; ③ **不可抢占 (no preemption)**; ④ **循环等待 (circular wait)**
    + **证明思路**: 可共享则不会阻塞; 等待者必已持有至少一个资源; 可抢占则链条断开; 沿等待链走必因线程有限而回到起点成环
    + **注**: 逆命题**不成立** (四条成立未必已死锁); 但在**单实例资源 + 每线程至多等一个资源**下, 有环 **⇔** 死锁
    + **来源**: OSTEP 32 §32.3 + [C+71]; 详细证明见讲义 §8

- [ ] **死锁 vs 活锁 vs 饥饿 (deadlock vs livelock vs starvation)**:
    + **死锁**: 全部**阻塞**, 无人运行
    + **活锁**: 全部**运行**, 但反复失败无进展 (trylock 互撞)
    + **饥饿**: 有人能进展, 但**某个**线程长期拿不到资源 (如 MLFQ 未做 boost 时的长作业)

- [ ] **单核解法不能自动拿到多核 (single-core fix does not scale to multicore)**:
    + **含义**: 关中断 / 单 CPU 变量等技巧只保证**单处理器**互斥; 多核上各自关自己的中断, 仍会并发
    + **注**: 多核必须靠**原子指令** (CAS / `xchg`) 或锁; 见 Lec08 与 OSTEP 32 §32.3

- [ ] **多道程序 (multiprogramming)** (OSTEP 13 p.1):
    + **设定**: 多个进程同时就绪; 机器昂贵, 需要提高利用率
    + **定义**: 多个进程同时处于**就绪**状态, OS 在它们之间切换 (例如一个要做 I/O 时)
    + **注**: 目的是提高 **CPU 有效利用率**; 未涉及交互性
    + **来源**: OSTEP 13 §13.2

- [ ] **分时 (time sharing)** (OSTEP 13 p.1):
    + **设定**: 多个交互用户共用一台机器, 各自等及时响应
    + **定义**: 让多个用户/进程**并发**使用机器, 每人得到「独占整台机器」的**幻觉**
    + **注**: 动因是**程序员**厌倦漫长的调试周期; 天真的实现 (整块换出) 太慢
    + **来源**: OSTEP 13 §13.2

- [ ] **透明 (transparency)** (OSTEP 13 p.5):
    + **设定**: OS 实现虚拟内存
    + **定义**: 虚拟化对运行程序**不可见**; 程序表现得像拥有**自己的私有物理内存**
    + **注**: 此词在本课意为 **invisible to the program**, **不是**「信息公开」
    + **来源**: OSTEP 13 §13.4 + 脚注 2

- [ ] **效率 (efficiency)** (OSTEP 13 p.5):
    + **设定**: 虚拟化要落到每次访存
    + **定义**: **时间**上不让程序明显变慢, **空间**上不让支撑结构吃掉太多内存
    + **注**: 时间效率主要靠**硬件支持**, 如 TLB
    + **来源**: OSTEP 13 §13.4

- [ ] **保护 (protection)** (OSTEP 13 p.5):
    + **设定**: 多进程同驻; 每次 load / store / 取指
    + **定义**: 进程**不能**访问或影响其地址空间之外的任何内存 (其他进程或 OS)
    + **注**: 保护带来进程间的**隔离 (isolation)**
    + **来源**: OSTEP 13 §13.4

- [ ] **隔离 (isolation)** (OSTEP 13 p.6):
    + **设定**: 构建可靠系统
    + **定义**: 两个实体恰当隔离 ⇒ **一个失败不影响另一个**; OS 用内存隔离使程序不能影响 OS
    + **注**: **微内核 (microkernel)** 把 OS 内部各块也互相隔离, 以提高可靠性
    + **来源**: OSTEP 13 §13.4 TIP

- [ ] **稀疏 (sparse)** (OSTEP 13 p.6):
    + **设定**: 虚拟地址空间
    + **定义**: 地址空间**大部分地址并未使用**, 但都可被程序按需引用
    + **注**: 与「大」并列: VM 提供**大, 稀疏, 私有**的幻觉
    + **来源**: OSTEP 13 §13.5

- [ ] **延迟分配 (lazy allocation)** (OSTEP 13 Homework):
    + **设定**: `malloc` 大块内存; OS 允许 overcommit
    + **定义**: 分配时只**记账** (建立虚拟映射), 直到**第一次触碰**该页才分配物理帧
    + **注**: 所以 `malloc` 后 RSS 不涨; `free` / 进程退出时 OS 统一收回
    + **来源**: OSTEP 13 Homework + `pmap` 观察

- [ ] **命题 13.1 (整块换出的代价) (自拟) (cost of swapping out the entire address space)**:
    + **假设**: 物理内存 $M$ 字节; 每次切换把整个地址空间写回磁盘再读入另一个; 磁盘带宽 $B$ 字节/秒; 忽略寄存器保存与寻道
    + **结论**: 每次切换的额外 I/O 时间为 $\Theta(M/B)$, 与程序实际用到的内存量**无关**; $M$ 增大时代价线性增长
    + **证明思路**: 换出写 $M$ + 换入读 $M$, 共 $2M$ 字节, 时间 $2M/B$; 以整个空间为单位, 故与工作集无关
    + **注**: 因此分时不能让进程整块换出, 必须让它们**同驻内存**
    + **来源**: OSTEP 13 §13.2

- [ ] **命题 13.2 (两端生长保证不碰撞) (自拟) (opposite-end growth keeps the regions disjoint)**:
    + **假设**: 地址空间大小 $S$; 代码占 $[0,c)$ 且不增长; 堆从 $c$ 向高地址长, 已用 $h$; 栈从 $S$ 向低地址长, 已用 $s$; 不允许重叠
    + **结论**: 堆栈不重叠 $\iff c + h + s \le S$; 剩余空隙为 $S-(c+h+s)$
    + **证明思路**: 堆占 $[c, c+h)$, 栈占 $[S-s, S)$, 不交叠 $\iff c+h \le S-s$
    + **注**: 若每个线程各要一个栈 (多线程), 该布局不再够用, 需按线程单独映射栈
    + **来源**: OSTEP 13 §13.3

- [ ] **命题 13.3 (翻译必须带进程身份) (自拟) (translation must depend on the process identity)**:
    + **假设**: $P_1, P_2$ 同时驻留且物理分区不重叠; 二者都认为自己拥有从 0 起的地址空间
    + **结论**: 不存在只以虚拟地址为自变量的翻译函数; 正确翻译必须是 $f(P, v)$
    + **证明思路**: 取 $v=0$; 若 $f$ 只看 $v$, 则 $f(0)$ 唯一, 但两进程 0 处的代码在**不同**物理位置 ⇒ 至少一个译错
    + **注**: 所以 MMU 必须能拿到**当前进程**的 base (或页表基址)
    + **来源**: OSTEP 13 §13.3

- [ ] **命题 13.4 (打印出来的指针是虚拟地址) (自拟) (printed pointers are virtual addresses)**:
    + **假设**: 用户态程序用 `printf("%p", p)` 打印指针; 未读 `/proc/self/pagemap` 等特权接口
    + **结论**: 打印值是**虚拟地址**, 不是物理地址
    + **证明思路**: 物理地址只在 MMU 翻译**之后**存在, 且不写回任何用户可读寄存器; 用户态能拿到的地址形式只有虚拟地址
    + **注**: 只有内核 (特权态) 能读页表得到物理帧号
    + **来源**: OSTEP 13 §13.3 Aside + 讲义 §5

- [ ] **命题 13.5 (保护的实现前提) (自拟) (precondition for enforcing protection)**:
    + **假设**: 用户态可执行任意非特权指令 (含任意 load/store); 翻译元数据 (base/bounds 或页表基址) 存放于特权寄存器或仅内核可写的内存
    + **结论**: 无论用户怎样构造地址, 都无法访问其地址空间之外的物理内存; 违规时由硬件抛**异常**交内核
    + **证明思路**: 所有访存都先按元数据判定, 非法则**不执行**并抛异常; 元数据用户态不可改, 故允许范围不可变
    + **注**: 依赖「所有访存都被拦截」; 绕过 MMU 的 DMA 是缺口, 需 IOMMU
    + **来源**: OSTEP 13 §13.4 + 讲义 §6

- [ ] **堆内存 (heap memory)** (OSTEP 14 p.2):
    + **设定**: 需要长生命周期, 大小运行时才定的数据
    + **定义**: 分配与释放**全部由程序员显式**处理的内存 (`malloc` / `free`)
    + **注**: 一行 `int *x = malloc(sizeof(int));` 里**两次**分配: 指针在栈, 内存在堆
    + **来源**: OSTEP 14 §14.1

- [ ] **库调用 vs 系统调用 (library call vs system call)** (OSTEP 14 p.8):
    + **设定**: `malloc` / `free` 与 `brk` / `sbrk` / `mmap`
    + **定义**: `malloc` / `free` 是 **C 库**在用户态虚拟地址空间内切块; `brk` / `sbrk` / `mmap` 才是**系统调用**, 负责向 OS 要/还内存
    + **注**: 分配库空闲块不够时才下沉到系统调用
    + **来源**: OSTEP 14 §14.5

- [ ] **程序断点 (program break)** (OSTEP 14 p.8):
    + **设定**: `brk` / `sbrk`
    + **定义**: **堆的末尾**在虚拟地址空间中的位置; `brk(addr)` 直接改到 `addr`, `sbrk(inc)` 按增量改
    + **注**: 应用层**绝不能**自己调 `brk` / `sbrk`, 会与分配库的元数据打架
    + **来源**: OSTEP 14 §14.5

- [ ] **匿名内存区 (anonymous memory region)** (OSTEP 14 p.8):
    + **设定**: `mmap` 的参数选择
    + **定义**: 不与任何文件关联, 而与 **swap space** 关联的内存区; 可当堆用
    + **注**: 大块 `malloc` 常走 `mmap`; 共享库则走**文件映射**
    + **来源**: OSTEP 14 §14.5

- [ ] **缓冲区溢出 (buffer overflow)** (OSTEP 14 p.5):
    + **设定**: 分配 $n$ 字节却写入 $n+1$ 字节 (如 `malloc(strlen(src))` + `strcpy`)
    + **定义**: 写入**越过分配块末尾**; 可能无害, 可能覆写邻接变量, 也可能崩溃
    + **注**: 许多**安全漏洞**的根源; 「跑对一次 ≠ 正确」
    + **来源**: OSTEP 14 §14.4

- [ ] **未初始化读 (uninitialized read)** (OSTEP 14 p.6):
    + **设定**: `malloc` 成功后未写就读取
    + **定义**: 从堆读到**值未知**的数据; 结果依赖该块的历史内容
    + **注**: 修法: `calloc` / `memset` / 逐个赋值
    + **来源**: OSTEP 14 §14.4

- [ ] **内存泄漏 (memory leak)** (OSTEP 14 p.6):
    + **设定**: 显式分配的块不再被使用, 但从未 `free`
    + **定义**: 进程仍"拥有"该块却无法再访问或归还; 长驻进程最终耗尽内存
    + **注**: GC 语言也救不了 — 只要**引用还在**, 收集器就不会释放
    + **来源**: OSTEP 14 §14.4

- [ ] **悬空指针 (dangling pointer)** (OSTEP 14 p.6):
    + **设定**: `free(p)` 之后继续用 `p`
    + **定义**: 指向**已归还**内存的指针; 后续解引用是未定义行为
    + **注**: 若该块被再次 `malloc`, 旧指针会指向**新对象** — 最难查的一类 bug
    + **来源**: OSTEP 14 §14.4

- [ ] **命题 14.1 (`malloc` 不保证清零) (自拟) (malloc does not zero memory)**:
    + **假设**: POSIX `malloc`; 块来自曾 `free` 的堆区或新映射页
    + **定义/结论**: 返回块内容**不确定**; 不能假设为 0
    + **证明思路**: 契约只承诺「至少 `size` 字节, 可读写, 不与在用块重叠」; 为效率不清零; 复用块时内容取决于历史
    + **注**: 要零用 `calloc` (常可复用零页, 未必更慢)
    + **来源**: OSTEP 14 §14.4

- [ ] **命题 14.2 (泄漏的判定标准) (自拟) (definition of a leak)**:
    + **假设**: 进程在时刻 $t$ 之后不再持有指向块 $B$ 的任何指针
    + **结论**: $B$ **永远**无法被释放, 也无法再被访问; 即泄漏, 且不可恢复 (直到进程退出)
    + **证明思路**: `free` 唯一参数是指针; 无指针 ⇒ 任何 `free` 都不以 $B$ 为对象 (传别的值是非法释放); 访问同理
    + **注**: 解释了为何 GC 语言中「仍持有引用」等于不回收
    + **来源**: OSTEP 14 §14.4 + Aside

- [ ] **命题 14.3 (倍增扩容的均摊代价) (自拟) (amortized cost of doubling)**:
    + **假设**: vector 初始容量 1, 满则**容量翻倍**, 单元素拷贝代价为常数
    + **结论**: 连续 $n$ 次 `push` 的总拷贝为 $O(n)$, 每次**均摊** $O(1)$
    + **证明思路**: 总拷贝 $\sum_{k \le \log_2 n} 2^k < 4n$; 除以 $n$ 得 $O(1)$
    + **注**: 若每次只加**固定容量**, 总拷贝 $\Theta(n^2)$, 均摊退化为 $O(n)$ — 这就是必须倍增的定量理由
    + **来源**: OSTEP 14 Homework 第 8 题 + 讲义 §7.2

- [ ] **`sizeof` 的三种结果 (three outcomes of `sizeof`)**:
    + `sizeof(int *)` = 指针大小 (4 或 8) — 对 `int *x = malloc(10*sizeof(int))` 拿到的是**指针**大小, 不是 40
    + `sizeof(int[10])` = 40 — 静态数组类型, 编译器知道总字节数
    + `strlen(s) + 1` — 字符串要额外 1 字节给 `'\0'`; 用 `sizeof` 易错
    + **来源**: OSTEP 14 §14.2

- [ ] **`realloc` 的三个坑 (three pitfalls of `realloc`)**:
    + **坑 1**: `p = realloc(p, n)` 失败时返回 `NULL` 而**原块仍有效** ⇒ 旧指针丢失, 泄漏; 必须用临时变量接
    + **坑 2**: 可能**搬家** (新块 + 拷贝 + 释放旧块) ⇒ 任何指向旧块内部的指针失效
    + **坑 3**: `realloc(p, 0)` 行为依实现而异, 不要依赖
    + **来源**: OSTEP 14 §14.6

- [ ] **"进程退出不泄漏"只对短命程序成立 (no leak only for short-lived processes)**:
    + **两层管理**: OS 层在进程退出时收回**全部页**; 进程内堆层的泄漏不影响系统总内存
    + **仍然错**: 长驻服务会 OOM; 内核泄漏更严重; 且是坏习惯
    + **来源**: OSTEP 14 §14.4 Aside

- [ ] **地址翻译 (address translation)** (OSTEP 15 p.2):
    + **设定**: 每次内存访问 (取指 / load / store)
    + **定义**: 硬件把指令给出的**虚拟地址**变换成数据实际所在的**物理地址**
    + **注**: 属于 **插层 (interposition)**: 在每次访存上插一层, 且对程序透明
    + **来源**: OSTEP 15 开篇 + §15.3

- [ ] **基址与界限 / 动态重定位 (base and bounds / dynamic relocation)** (OSTEP 15 p.5):
    + **设定**: 每个 CPU 一对寄存器; 进程按「装在 0」编译
    + **定义**: $\text{PA} = \text{VA} + \text{base}$; 若 $\text{VA} \ge \text{bounds}$ (或为负) 则抛异常. 因重定位发生在**运行时**且可随时改 base, 故名**动态**
    + **注**: 需硬件翻译电路 + 特权指令; 只能处理「连续 + 小于物理内存 + 等大」的空间
    + **来源**: OSTEP 15 §15.3

- [ ] **静态重定位 (static relocation)** (OSTEP 15 p.6):
    + **设定**: 无硬件支持的早期系统
    + **定义**: **加载器 (loader)** 在程序运行前把指令里的地址**逐个改写成**目标物理偏移
    + **注**: 两个致命问题: **无保护** (可产生坏地址), **难搬家** (偏移已烧进指令)
    + **来源**: OSTEP 15 §15.3 Aside

- [ ] **内存管理单元 (memory management unit, MMU)** (OSTEP 15 p.7):
    + **设定**: CPU 内做翻译的电路
    + **定义**: 处理器中帮助地址翻译的那部分硬件 (含 base/bounds 寄存器与之上的加法器/比较器)
    + **注**: 后续 TLB / 页表遍历都加进 MMU
    + **来源**: OSTEP 15 §15.3

- [ ] **特权模式 / 用户模式 (privileged mode / user mode)** (OSTEP 15 p.8):
    + **设定**: CPU 至少两级特权
    + **定义**: **特权 (内核) 模式**: 可执行任意指令, 访问整台机器; **用户模式**: 只能执行非特权子集
    + **注**: 一个比特 (可能在**处理器状态字**里) 指示当前模式; syscall / 异常 / 中断时切换
    + **来源**: OSTEP 15 §15.4

- [ ] **空闲链表 (free list)** (OSTEP 15 p.9):
    + **设定**: OS 追踪物理内存使用情况
    + **定义**: 记录**未使用物理内存区间**的链表 (每项 = 起点 + 长度)
    + **注**: 分配时摘下/切分, 释放时放回并**合并 (coalesce)** 相邻空闲区
    + **来源**: OSTEP 15 §15.5 + Aside

- [ ] **内部碎片 (internal fragmentation)** (OSTEP 15 p.13):
    + **设定**: 定长槽 (等大地址空间) 方案
    + **定义**: **已分配单元内部**未被使用的空间; 本例栈与堆之间那一大段
    + **注**: 与**外部碎片 (external fragmentation)** 相对 (后者指空闲区间零散无法满足请求)
    + **来源**: OSTEP 15 §15.6

- [ ] **命题 15.1 (两种 bounds 定义等价) (自拟) (equivalence of the two bounds conventions)**:
    + **假设**: 方式一存空间大小 $L$, 方式二存末尾物理地址 $L'$; base 为 $B$; 虚拟地址 $v \ge 0$
    + **结论**: 两种方式判定相同且翻译相同 $\iff L' = B + L$ (方式二须额外检查 $v \ge 0$, 或依赖无符号比较)
    + **证明思路**: $v < L \iff B+v < B+L$; 负地址在方式二需单独拒绝; 合法时都算 $B+v$
    + **来源**: OSTEP 15 §15.3

- [ ] **命题 15.2 (base/bounds 提供保护) (自拟) (base-and-bounds enforces memory protection)**:
    + **假设**: 每次访存都先经 MMU 检查 $\text{VA} \in [0, \text{bounds})$ 再加 base; base/bounds 只能由内核态修改; 用户不能关 MMU
    + **结论**: 用户程序**无法**访问 $[\text{base}, \text{base}+\text{bounds})$ 之外的内存; 越界尝试无访存效果且必触发异常
    + **证明思路**: 非法地址在**产生效果之前**被拦下; 合法地址必落在本分区; 用户改不了边界
    + **来源**: OSTEP 15 §15.4 + §15.5

- [ ] **命题 15.3 (切换进程必须换 base/bounds) (自拟) (context switch must swap base/bounds)**:
    + **假设**: 每 CPU 只有一对 base/bounds; 两进程起点不同
    + **结论**: 若切换时不改 base, 新进程的访存会被翻译到**旧进程**分区 ⇒ 保护与正确性同时失效
    + **证明思路**: 新进程的 $v$ 得到 $B_A + v$, 落在 $A$ 的分区内; 于是读到/破坏 $A$ 的数据, 且访问不到自己
    + **来源**: OSTEP 15 §15.5

- [ ] **命题 15.4 (搬家只需改保存的 base) (自拟) (relocating a stopped process requires only updating base)**:
    + **假设**: 进程已**取消调度**; OS 把其地址空间从 $B$ 整块复制到 $B'$
    + **结论**: 只需把保存的 base 改为 $B'$, 该进程所有访存即正确; 无需改任何指令/数据, 进程察觉不到
    + **证明思路**: $B'+v$ 处内容等于旧 $B+v$ 处内容 (整块复制); 进程只看得到虚拟地址
    + **注**: 这正是动态相对静态的关键优势 — 静态方案已将偏移写进指令
    + **来源**: OSTEP 15 §15.5

- [ ] **命题 15.5 (定长槽方案的碎片量) (自拟) (internal fragmentation under fixed-size slots)**:
    + **假设**: 每进程装入大小固定为 $S$ 的槽; 实际最远用到虚拟地址 $u \le S$
    + **结论**: 单进程浪费 $S - u$; $n$ 个进程总浪费 $nS - \sum_i u_i$; 当 $u_i \ll S$ 时浪费接近 $nS$
    + **证明思路**: 槽内 $[0,S)$ 全部保留给该进程, $[u,S)$ 永不访问 ⇒ 永久闲置; 求和即得结论
    + **来源**: OSTEP 15 §15.6 + Figure 15.2

- [ ] **命题 15.6 (地址空间大于物理内存时 base/bounds 失效) (自拟) (base-and-bounds cannot exceed physical memory)**:
    + **假设**: 纯 base/bounds; 物理内存 $M$; 地址空间 $L > M$
    + **结论**: 不存在合法 base 能完整装入该进程; 必有部分地址无法翻译到物理内存
    + **证明思路**: 完整装入需 $[\text{base}, \text{base}+L) \subseteq [0,M)$, 即 $L \le M$, 与 $L > M$ 矛盾
    + **注**: 必须引入「部分页不在内存 + page fault」的机制 (Ch.21)
    + **来源**: OSTEP 15 §15.1 + §15.6

- [ ] **命题 15.7 (对齐时加法退化为按位或) (自拟) (aligned base turns addition into bitwise OR)**:
    + **假设**: $\text{bounds} = 2^k$; base 是 $2^k$ 的倍数; $0 \le \text{VA} < 2^k$
    + **结论**: $\text{PA} = \text{base} + \text{VA} = \text{base} \mid \text{VA}$, 且 PA 的低 $k$ 位等于 VA 的低 $k$ 位 (页内偏移不变)
    + **证明思路**: base 低 $k$ 位全 0, VA 高位全 0, 相加无进位 ⇒ 高位取 base, 低位取 VA
    + **注**: 分页把它制度化: 只有 VPN 被翻译成 PFN, offset 原样保留
    + **来源**: OSTEP 15 讲义 §8.3

- [ ] **`VA == bounds` 是越界 (the boundary is exclusive)**:
    + **含义**: 合法区间是 $[0, \text{bounds})$, **左闭右开**; $\text{VA} = \text{bounds}$ 已越界
    + **例**: `base = 0x8000, bounds = 0x4000` 时 `0x3FFF` 合法, `0x4000` fault
    + **来源**: OSTEP 15 §15.3 Example Translations

- [ ] **越界 fault ≠ 访问坏地址 (out-of-bounds fault is not a bad-address access)**:
    + **含义**: fault 的语义是**这次访存不发生**; 并未尝试访问某个非法物理地址
    + **注**: 与 TLB miss / page fault 一样属于**可修复/可处理**的异常, 最终常终止进程
    + **来源**: OSTEP 15 §15.3–15.4

- [ ] **静态重定位 vs 动态重定位 (static vs dynamic relocation)**:
    + **静态**: 加载器改写指令中的地址; 快但**无保护**, **难搬家**
    + **动态**: 每次访存加 base; 有保护, 可搬家, 可换人, 代价是多一对寄存器与加法/比较电路
    + **来源**: OSTEP 15 §15.3

### OSTEP 16 — Segmentation (分段)

- [ ] **OSTEP 16 — 段 (segment)**:
    + **定义**: 地址空间中一段**连续**, 具有**特定长度**的区域; 经典地址空间有三段: 代码 (code), 堆 (heap), 栈 (stack)
    + **注**: 段是**逻辑**划分 (按用途), 不是按大小; 与分页的「页」正相反
    + **来源**: 讲义 §2.1; OSTEP §16.1

- [ ] **OSTEP 17 — 外部碎片 / 内部碎片**:
    + **定义**: 外部 = 空闲块之间的洞太小, 单块不够; 内部 = 分出去的块**比请求大**, 块内浪费
    + **注**: 本章主攻外部碎片; 内部碎片在分页, 伙伴算法里回来
    + **来源**: 讲义 §2.2

- [ ] **OSTEP 18 — 页 / 页框 (page / page frame)**:
    + **定义**: 页 = 虚拟地址空间的**等大**单元; 页框 = 物理内存的**等大**槽位, 每个可装一个页
    + **注**: 任意页可进任意空闲帧 ⇒ **无外部碎片**; 代价是最后一页填不满 (**内部碎片**)
    + **来源**: 讲义 §1–§2

- [ ] **OSTEP 19 — TLB (translation-lookaside buffer)**:
    + **定义**: MMU 内的**地址翻译缓存 (address-translation cache)**, 缓存 VPN→PFN
    + **规模**: 典型 32/64/128 项, **全相联 (fully associative)**, 硬件**并行**搜索
    + **来源**: 讲义 §1, §5

### OSTEP 20 — Paging: Smaller Tables (更小的页表)

- [ ] **Ch20 §20.1 — 线性页表 (linear page table)**:
    + **设定**: 分页的地址翻译; 虚拟地址切成 VPN 与 offset.
    + **定义**: 一个按 **VPN 直接索引** 的页表项数组; 第 VPN 项给出该虚拟页的 PFN 与控制位. 亦称 array-based page table.
    + **注**: 实现最简单, 但为整个虚拟地址空间的每个 VPN 都留一项, 对稀疏地址空间极浪费.
    + **来源**: 讲义 §1; OSTEP §20 开篇.

- [ ] **Ch20 §20.2 — 分页 + 分段混合 (hybrid paging and segmentation)**:
    + **设定**: 地址空间按逻辑段 (code / heap / stack) 划分.
    + **定义**: 每个段一张**线性页表**; 每段一对 base/bounds: **base 指向该段页表的物理起点**, **bounds 给出该段页表的项数** (最大有效页号 + 1, 越界阈值).
    + **注**: 段间空洞不再需要无效 PTE; 但依赖分段的用法假设, 且页表大小不整齐会带来外部碎片.
    + **来源**: 讲义 §3; OSTEP §20.2.

- [ ] **Ch20 §20.3 — 页目录 (page directory) 与页目录项 (page directory entry, PDE)**:
    + **设定**: 两级或多级页表.
    + **定义**: 页目录是一个数组, 每个 PDE 对应**一页页表**; PDE 至少含 valid 与 PFN (该页表页的帧号).
    + **关键语义**: `PDE.valid = 1` 表示「它指向的那页页表中**至少有一个** PTE 的 valid 为 1」; 不是「该页所有 PTE 都有效」. `PDE.valid = 0` 时 PDE 其余字段未定义.
    + **来源**: 讲义 §4.2; OSTEP §20.3.

- [ ] **Ch20 §20.4 — 倒排页表 (inverted page table)**:
    + **设定**: 想避免「每进程一张大页表」.
    + **定义**: 系统只有**一张**表, **每个物理页一项**; 表项记录使用该页的 `(pid, VPN)`; 查找靠哈希/搜索.
    + **注**: 表大小与物理内存成正比, 与进程数/VA 大小无关; 但 TLB miss 查找贵, 共享页难处理. PowerPC 是例子.
    + **来源**: 讲义 §7; OSTEP §20.4.

- [ ] **Ch20 §20.5 — 把页表换到磁盘 (swapping page tables to disk)**:
    + **设定**: 页表即使缩小后仍可能装不下.
    + **定义**: 把页表放在**内核虚拟内存**中, 使其中的页表页也能被换出到磁盘.
    + **注**: 代价是地址翻译的失败路径更复杂 (页表页本身可能缺页); 细节见 VAX/VMS 案例.
    + **来源**: 讲义 §8; OSTEP §20.5.

- [ ] **Ch20 §20.6 — 页遍历 (page walk)**:
    + **设定**: TLB miss, 多级页表.
    + **定义**: 从页目录基址开始, 逐级读 PDE/PTE, 最后得到数据页 PFN 的过程.
    + **注**: $L$ 级页表需要 $L$ 次页表内存读; 加数据访问共 $L+1$ 次.
    + **来源**: 讲义 §9; OSTEP §20.3, Fig 20.6.

- [ ] **Ch21 §21.1 — 交换空间 (swap space)**:
    + **设定**: 物理内存不够, 需要磁盘暂存页.
    + **定义**: 磁盘上预留的区域; 页从内存**换出 (swap out)** 到它, 从它**换入 (swap in)** 到内存; 按页大小为单位读写.
    + **注**: 大小决定「同时能有多少页有效」的上界; 代码页/未修改文件页可不占 swap.
    + **来源**: 讲义 §2; OSTEP §21.1.

- [ ] **Ch21 §21.2 — 存在位 (present bit)**:
    + **设定**: PTE 中新增一位以支持换页.
    + **定义**: `present=1` = 页在物理内存; `present=0` = 页不在内存, 在磁盘某处.
    + **注**: `present=0` 时 PTE 的 PFN 字段被**复用**为磁盘地址; `valid` 与 `present` 正交.
    + **来源**: 讲义 §3.2–3.4; OSTEP §21.2.

- [ ] **Ch21 §21.3 — 缺页处理程序 (page-fault handler)**:
    + **设定**: 缺页发生后.
    + **定义**: OS 中负责服务缺页的代码; 找空闲帧 (或换出牺牲页), 读磁盘, 更新 PTE (`present=1`, PFN), **重试同一条指令**.
    + **注**: 几乎所有系统都用软件处理; 硬件只负责抛异常.
    + **来源**: 讲义 §4; OSTEP §21.3, Fig 21.3.

- [ ] **Ch21 §21.4 — 页替换策略 (page-replacement policy)**:
    + **设定**: 内存满, 需要腾出帧.
    + **定义**: 选择「踢出/替换」哪一页的算法.
    + **注**: 机制 (present bit, 缺页处理) 在 Ch.21; 策略 (选谁) 在 Ch.22.
    + **来源**: 讲义 §5; OSTEP §21.4.

- [ ] **Ch21 §21.6 — 低水位 / 高水位 (low watermark / high watermark, LW/HW)**:
    + **设定**: OS 想主动保留少量空闲内存.
    + **定义**: 空闲页 $<$ LW 时唤醒后台 **swap/page daemon**; daemon 换出页直到空闲页 $=$ HW, 然后睡眠.
    + **注**: 设计要求 $LW<HW$; 这是约定, 不是可证定理.
    + **来源**: 讲义 §7.1; OSTEP §21.6.

- [ ] **Ch21 开篇 — 覆盖 (memory overlay)**:
    + **设定**: 早期内存不足的系统.
    + **定义**: 程序员手工把代码/数据在内存与磁盘间搬进搬出的技术.
    + **注**: 虚拟内存要消灭的正是这种负担.
    + **来源**: 讲义 §1.1; OSTEP Ch.21 开篇.

- [ ] **Ch21 §21.5 — TLB miss 的三种结局 (自拟) (three cases at a TLB miss)**:
    + **假设**: 硬件翻译流程 (Fig 21.2); PTE 带 valid/present.
    + **结论**: TLB miss 后落且仅落于:
        + `valid=1, present=1` → 读 PTE, 填 TLB, **重试同一条**指令成功;
        + `valid=1, present=0` → **缺页**, OS 换入;
        + `valid=0` → **段错误**, 通常终止进程.
    + **注**: 另有正交的第四类: 保护位不符 → **保护错误**.
    + **来源**: 讲义 §6.1.

- [ ] **Ch22 §22.1 — 内存作为页缓存 (memory as a cache for virtual pages)**:
    + **设定**: 主存只装全部虚拟页的一个子集.
    + **定义**: 主存是虚拟页的缓存; 目标是最小化 cache miss (从磁盘取页), 等价于最大化 cache hit.
    + **来源**: 讲义 §2.1; OSTEP §22.1.

- [ ] **Ch22 §22.2 — 最优替换策略 (optimal replacement policy, OPT / MIN)**:
    + **设定**: 引用串已知 (离线).
    + **定义**: 每次换出**未来最远才被访问**的缓存页; 平局可任选.
    + **注**: 理论上 miss 最少; 不可在线实现, 只作比较基准. 由 Belady 提出, 原名 MIN.
    + **来源**: 讲义 §3.1; OSTEP §22.2.

- [ ] **Ch22 §22.3 — 先进先出 (first-in first-out, FIFO)**:
    + **设定**: 页按装入顺序排队.
    + **定义**: 替换时换出**最早进来**的页; 命中不改变队列顺序.
    + **注**: 实现最简单; 不看访问历史, 可能踢掉马上要用的页; 有 Belady 异常.
    + **来源**: 讲义 §4.1; OSTEP §22.3.

- [ ] **Ch22 §22.4 — 随机替换 (Random)**:
    + **设定**: 内存压力下.
    + **定义**: 随机选一页作为牺牲页.
    + **注**: 实现简单; 表现取决于抽签; 不给随机种子时命中率不唯一.
    + **来源**: 讲义 §5; OSTEP §22.4.

- [ ] **Ch22 §22.5 — 局部性原理 (principle of locality)**:
    + **设定**: 程序访问内存的行为.
    + **定义**: 程序倾向于反复访问某些代码序列 (循环) 与数据结构 (数组); 因而历史可预测未来.
    + **注**: 两种形式: **空间局部性 (spatial locality)** (邻近页也可能被访问) 与 **时间局部性 (temporal locality)** (最近访问的页可能再被访问). 它是启发式, 不是硬规则.
    + **来源**: 讲义 §6.1; OSTEP §22.5.

- [ ] **Ch22 §22.8 — 使用位 / 引用位 (use bit / reference bit)**:
    + **设定**: 近似 LRU.
    + **定义**: 每页一位; 页被访问时**硬件置 1**; 硬件从不清零, 由 **OS 清零**.
    + **来源**: 讲义 §9.1; OSTEP §22.8.

- [ ] **Ch22 §22.9 — 脏位 / 修改位 (dirty bit / modified bit)**:
    + **设定**: 页被写过.
    + **定义**: 硬件在页被写时置 1; 用于换出时决定是否必须写回.
    + **注**: clean 页换出免费; dirty 页换出要写 1 次; 优先换 clean 可省这次写.
    + **来源**: 讲义 §10; OSTEP §22.9.

- [ ] **Ch22 §22.10 — 页选择策略 (page selection policy)**:
    + **定义**: 决定**何时把页取入内存**的策略.
    + **注**: 常见有 **按需调页 (demand paging)** 与 **预取 (prefetching)**.
    + **来源**: 讲义 §11; OSTEP §22.10.

- [ ] **Ch22 §22.11 — 抖动 (thrashing)**:
    + **设定**: 运行进程集合的内存需求超过物理内存.
    + **定义**: 系统不断换页, 几乎全部时间花在换页而非有效计算.
    + **注**: 应对: **工作集 (working set)** + **准入控制 (admission control)**; 现代 Linux 用 **OOM killer**.
    + **来源**: 讲义 §12; OSTEP §22.11.

- [ ] **Ch22 §22.12 — 抗扫描性 / 自适应替换缓存 (scan resistance / Adaptive Replacement Cache, ARC)**:
    + **定义**: 抗扫描算法像 LRU 但避免其在循环顺序负载下的最坏行为; ARC 是代表.
    + **注**: 现代页替换算法仍演化; SSD 让该领域复兴.
    + **来源**: 讲义 §13; OSTEP §22.12.

- [ ] **Ch22 §22.6 — 无局部性时命中率只由容量决定 (自拟) (hit rate is capacity-determined without locality)**:
    + **假设**: 每步独立均匀访问 $U$ 个页之一; 缓存 $k$ 页; 历史型策略.
    + **结论**: 稳态命中率 $\approx k/U$; 与策略无关; $k=U$ 时收敛到 100%.
    + **来源**: 讲义 §7.1.

- [ ] **Ch22 §22.7 — 完美 LRU 的实现代价 (自拟)**:
    + **假设**: 4 GB 内存 / 4 KB 页; 每个物理页一个时间字段.
    + **结论**: 有 $2^{20}\approx100$ 万页; 每次替换扫描全部时间字段找最久未用, 代价约 $10^6$ 次比较, 不可接受 → 需要近似.
    + **来源**: 讲义 §8.

### OSTEP Ch.39 文件与目录 (Files and Directories)

- [ ] **Directory** / **目录**:
    + **定义**: 特殊对象, 内容是 **(用户可读名, 低级名) 对的列表**; 自身也有 i-number
    + **必有表项**: `.` (自己) 与 `..` (父目录); 应用**不能直接 write** 目录
    + **来源**: OSTEP Ch.39 §39.1, §39.11

- [ ] **Directory tree** / **目录树**:
    + **定义**: 目录套目录形成的层次结构, 根为 `/`; 文件只需在**所在目录内**唯一
    + **路径名**: 绝对路径 = 从 `/` 写起; 绝对路径 = 工作目录 + 相对路径
    + **来源**: OSTEP Ch.39 §39.1; Lec14 slides

- [ ] **File descriptor (fd)** / **文件描述符**:
    + **定义**: `open()` 返回的整数, **每进程私有**, 是访问文件的 capability (不透明句柄)
    + **结构**: `struct proc.ofile[NOFILE]`, 以 fd 为下标, 元素是 `struct file *`
    + **来源**: OSTEP Ch.39 §39.3

- [ ] **Open file table (OFT)** / **打开文件表**:
    + **定义**: 系统级表项数组 (`ftable`), 表项 `struct file { ref, readable, writable, ip, off }`
    + **三层**: 每进程 fd 表 → 系统级 OFT 表项 → inode; `off` 在**表项**里, 不在 inode 里
    + **来源**: OSTEP Ch.39 §39.4–§39.5

- [ ] **Current offset** / **当前偏移**:
    + **定义**: 下一次 read/write 的起点; `read/write` 隐式加 $N$, `lseek` 显式改
    + **`lseek` 三态**: `SEEK_SET` = 绝对值; `SEEK_CUR` = 当前 + offset; `SEEK_END` = 文件大小 + offset
    + **来源**: OSTEP Ch.39 §39.5

- [ ] **`rename` 与原子文件更新** / **atomic file update**:
    + **保证**: `rename` (通常) 对**崩溃原子**: 崩溃后只有旧名或新名, 无中间态
    + **模式**: 写 `foo.txt.tmp` → `fsync` → `close` → `rename(tmp, foo.txt)`
    + **来源**: OSTEP Ch.39 §39.8

- [ ] **目录相关调用** / **mkdir / readdir / rmdir**:
    + **`mkdir`**: 建空目录, 含 `.` 与 `..`; mode 还要与 umask 相与
    + **`readdir`**: `opendir` → 循环 `readdir` 直到 NULL → `closedir`; `struct dirent { d_name, d_ino, d_off, d_reclen, d_type }`
    + **`rmdir`**: 要求目录**为空** (只含 `.` 与 `..`), 否则 `ENOTEMPTY`
    + **来源**: OSTEP Ch.39 §39.11–§39.13

- [ ] **Hard link** / **硬链接**:
    + **定义**: `link(old, new)` 在同一 inode 上再加一个名字; **不复制数据**
    + **限制**: 不能指向**目录** (防环), 不能**跨文件系统** (i-number 只在单 FS 内唯一)
    + **来源**: OSTEP Ch.39 §39.14

- [ ] **Symbolic link** / **符号链接 (软链接)**:
    + **定义**: 独立文件 (类型 `l`), **数据是目标路径名**; `ln -s target new`
    + **推论**: `st_size` = 路径名长度; 权限位恒 `lrwxrwxrwx` 且被忽略; 删原文件 ⇒ **悬空 (dangling)**
    + **与硬链接**: 硬链接同 inode; 软链接有自己的 inode, 每次访问重新解析路径
    + **来源**: OSTEP Ch.39 §39.15

- [ ] **Permission bits** / **权限位**:
    + **定义**: 9 位 = owner/group/other × `rwx`, 权值 $4/2/1$, 八进制表示
    + **目录**: `r` 列出名字; `w` 建/删表项; `x` **穿越** (cd, 路径解析)
    + **来源**: OSTEP Ch.39 §39.16

- [ ] **ACL** / **访问控制列表**:
    + **定义**: 每目录一份名单, 逐用户/组给 `rlidwka` 等权限; 比 owner/group/other 更细
    + **超级用户**: 本地 FS 的 root 可无视权限; AFS 用 `system:administrators`
    + **来源**: OSTEP Ch.39 §39.16

- [ ] **`mkfs` / `mount`** / **造文件系统与挂载**:
    + **`mkfs`**: 在设备上写空 FS (超级块 + 位图 + inode 表 + 根目录)
    + **`mount`**: 取已存在目录为**挂载点**, 把新 FS 贴到树上; 原内容被**遮蔽**, 卸载后恢复
    + **来源**: OSTEP Ch.39 §39.17

- [ ] **TOCTTOU** / **检查与使用竞态**:
    + **设定**: 高权限服务「先 `lstat` 检查, 再 `open` 使用」, 两步间有窗口
    + **攻击**: 攻击者在该窗口 `rename` 掉目标, 换成指向 `/etc/passwd` 的链接 ⇒ 提权
    + **缓解**: 减少 root 服务; `O_NOFOLLOW`; 事务型 FS; `openat` 绑定目录 fd
    + **来源**: OSTEP Ch.39 §39.16 aside

- [ ] **fd 分配 = 最小空闲下标**:
    + **设定**: 进程启动时 fd 0/1/2 已占用
    + **结论**: 首次 `open` 返回 **3**; 关掉 fd $k$ 后下次可能复用 $k$
    + **来源**: 讲义 §4.2 (命题 39.1)

- [ ] **`read` 返回语义**:
    + **设定**: 请求 $n$ 字节, 偏移 $o$, 文件大小 $S$
    + **结论**: $r=\max(0,\min(n, S-o))$; 偏移 $+=r$; $o\ge S$ 返回 0 (EOF)
    + **来源**: 讲义 §5.3 (命题 39.2)

- [ ] **`fork` 共享偏移**:
    + **设定**: 父 `open` 后 `fork`; 子 `lseek(fd,10,SEEK_SET)`
    + **结论**: 父子共享同一表项 ⇒ 父读到 `off=10`; refcnt = 2
    + **来源**: 讲义 §7.1 (命题 39.4); Fig 39.2/39.3

- [ ] **`dup` 与 `open` 的差别**:
    + **设定**: 同一文件路径
    + **结论**: `open` ×2 ⇒ 2 个表项 (偏移独立); `dup` ⇒ 1 个表项 (偏移联动); `fork` ⇒ 1 个表项
    + **来源**: 讲义 §7.3 (命题 39.5)

- [ ] **`fsync` 的边界**:
    + **设定**: 新建文件, 调用 `write` → `fsync(fd)`
    + **结论**: 文件内容已持久; 但「名字在父目录中」未保证, 需再 `fsync` 目录
    + **来源**: 讲义 §8 (命题 39.6)

- [ ] **`tmp + fsync + rename` 原子性**:
    + **设定**: `rename` 对崩溃原子; 临时文件已 fsync
    + **结论**: 崩溃后 `foo.txt` 只可能是完整旧版或完整新版
    + **来源**: 讲义 §9.1 (命题 39.7)

- [ ] **符号链接大小 = 路径名长度**:
    + **设定**: 链接数据就是目标路径名字符串
    + **结论**: `st_size = len(p)`; 例 `file2 -> file` 为 4 B, `file3 -> alongerfilename` 为 15 B
    + **来源**: 讲义 §16.2 (命题 39.9)

- [ ] **挂载点遮蔽** `(自拟)`:
    + **设定**: 非空目录 $D$ 上挂载另一个 FS $F'$
    + **结论**: 访问 `D/...` 得到 $F'$ 内容; $D$ 原内容不可见, 卸载后恢复
    + **来源**: 讲义 §18.2 (命题 39.10)

- [ ] **`lseek` ≠ 磁盘 seek**: 只改内存 `off`, 0 次 I/O; 磁盘 seek 是后续 I/O 才可能发生

- [ ] **`fork` 后偏移共享**: 不是独立副本; 所以 `parent: offset 10`

- [ ] **`open` 两次不共享偏移**: 即使指向同一 inode, 也是两个表项

- [ ] **`rm` = `unlink`**: 只减 link count; 有硬链接时数据仍在

- [ ] **`fsync(file)` 不够**: 新建文件还要 `fsync` 目录

- [ ] **目录的 `x` 是穿越**: 没有 `x` 连 `stat` 其中的文件都不行

- [ ] **`chmod 600` 是八进制**: 不是十进制 600

- [ ] **目录 `nlink = 2 + 子目录数`**: 不是「里面几个文件」

- [ ] **`readdir` 顺序不保证**: 要字母序须自己排序

- [ ] **vsfs 布局** / **Very Simple File System**:
    + **五区**: 超级块 (S) + inode 位图 (i) + 数据位图 (d) + inode 表 (I) + 数据区 (D)
    + **本例**: 64 块 × 4 KB; S=块0, i=1, d=2, I=块3–7 (5 块), D=块8–63 (56 块); inode 256 B ⇒ 16 个/块 ⇒ **80 个 inode**
    + **来源**: OSTEP Ch.40 §40.2

- [ ] **Superblock** / **超级块**:
    + **定义**: 存 FS 自身参数: inode/数据块数, inode 表起始块, 块大小, 魔数, 状态
    + **注**: 挂载时**先读**超级块; 真实 FS 常备份多份
    + **来源**: OSTEP Ch.40 §40.2

- [ ] **i-number → 扇区**:
    + **公式**: `blk = inum * sizeof(inode_t) / blockSize`; `sector = (blk*blockSize + inodeStartAddr) / sectorSize`
    + **例**: 256 B inode, 4 KB 块, 表起点 12 KB, 512 B 扇区; inode 32 ⇒ blk=2, sector=**40**
    + **来源**: OSTEP Ch.40 §40.3

- [ ] **Multi-level index** / **多级索引**:
    + **定义**: 直接 + 单级 + 双级 + 三级间接组成的不平衡树; 每块装 $P=B/p$ 个指针 (4 KB/4 B ⇒ 1024)
    + **最大**: $S=(12+P+P^2+P^3)B$; 无三级 $\approx4.004$ GiB, 有三级 $\approx4.004$ TiB
    + **来源**: OSTEP Ch.40 §40.3

- [ ] **Directory entry** / **目录项**:
    + **布局**: `(inum, reclen, strlen, name)`; `reclen = 8 + 4*ceil(strlen/4)` (示例布局)
    + **删除**: `inum=0` 标记空槽, 新表项可复用更大的旧槽
    + **来源**: OSTEP Ch.40 §40.4

- [ ] **Bitmap** / **位图**:
    + **定义**: 每 bit 标记一个对象空闲 (0) / 已用 (1); vsfs 有 inode bitmap 与 data bitmap 各一
    + **容量**: 一块管 $8B$ 个对象 (4 KB ⇒ **32768**)
    + **来源**: OSTEP Ch.40 §40.5

- [ ] **Pre-allocation** / **预分配**:
    + **定义**: 分配数据块时先找**连续 8 块** (ext2/3), 提高文件在盘上的连续性
    + **代价**: 可能浪费空间; 顺序读从「多次定位」变「一次定位 + 连续传输」
    + **来源**: OSTEP Ch.40 §40.5

- [ ] **正式访问路径** / **access path**:
    + **open**: 冷缓存读 $2L+1$ 次 ($L$ = 目录级数); `/foo/bar` ⇒ 5 次
    + **读一块**: 读 inode + 读数据 + 写 inode (atime) = 3 次
    + **分配型 write**: 位图 R/W + inode R/W + 数据 W = **5 次**
    + **create**: inode 位图 R/W + inode W + 目录数据 W + 目录 inode R/W = **6 次** (不扩目录)
    + **`/foo/bar` 创建**: 4 次路径读 + 6 = **10 次**; 再写 3 块 = 10 + 15 = **25 次**
    + **来源**: OSTEP Ch.40 §40.6; Fig 40.3/40.4

- [ ] **Unified page cache** / **统一页缓存**:
    + **定义**: VM 页与文件页共用同一缓存, 内存按需在二者间动态分配 (对比早期固定 10% 静态分区)
    + **写缓冲**: 延迟 5–30 s, 收益 = 合并 / 调度 / 免写; 风险 = 崩溃丢更新
    + **绕开**: `fsync`; direct I/O; raw disk
    + **来源**: OSTEP Ch.40 §40.7

- [ ] **open 读次数 $=2L+1$**:
    + **设定**: 冷缓存, 每目录数据占一块, 根 inode 号 = 2
    + **结论**: 每级目录读 inode + 数据共 2 次, 最后读目标 inode 1 次
    + **来源**: 讲义 §6.1 (命题 40.4)

- [ ] **create = 6 次 I/O**:
    + **设定**: 父目录已存在且无需扩展
    + **结论**: 6 次 (见上「正式访问路径」); 若计新 inode 所在块的 read-modify-write 则 7 次 (书中脚注口径)
    + **来源**: 讲义 §6.2 (命题 40.6)

- [ ] **`/foo/bar` 全流程 = 25 次**:
    + **设定**: 文件不存在, 创建后写 3 个 4 KB 块
    + **结论**: 4 (路径) + 6 (create) + 3×5 (写) = 25
    + **来源**: 讲义 §6.2 (命题 40.7)

- [ ] **多级索引块数**:
    + **设定**: 4 KB 块, 4 B 指针, 12 直接 + 单 + 双 + 三
    + **结论**: 100 MB 文件 = 25,600 数据块 + 26 间接块 = 25,626 块; 读最后一块 4 次 I/O
    + **来源**: 讲义 §9.12

- [ ] **记号与四个公式**:
    + **记号**: 容量 $C$, 块 $B$, 数据块 $N=C/B$, 表项宽 $w$ bit, 每 FAT 块项数 $K=\lfloor 8B/w\rfloor$
    + **公式**: FAT 字节 $=Nw/8$; FAT 块 $=\lceil Nw/(8B)\rceil=\lceil N/K\rceil$; bitmap 块 $=\lceil N/(8B)\rceil$
    + **开销比例**: FAT $=w/(8B)$; bitmap $=1/(8B)$ (与 $N$ 无关)
    + **来源**: 讲义 §9.1

- [ ] **32 GiB / 4 KiB / 32 bit**:
    + **$N$**: $2^{23}=8,388,608$
    + **FAT**: $2^{28}$ bit $=32$ MiB ⇒ **8192 块**
    + **bitmap**: $2^{20}$ B $=1$ MiB ⇒ **256 块**
    + **来源**: 讲义 §9.2

- [ ] **64 GiB / 4 KiB / 32 bit** (2023 Final Q7):
    + **$N$**: $2^{24}$
    + **FAT**: $2^{26}$ B $=64$ MiB ⇒ **16384 块**
    + **bitmap**: $2^{21}$ B $=2$ MiB ⇒ **512 块**
    + **来源**: 讲义 §9.3

- [ ] **FAT16 / 256 MiB / 4 KiB**:
    + **$N$**: $2^{16}=65,536$ (正好用尽 16 位)
    + **FAT**: $2^{20}$ bit $=128$ KiB ⇒ **32 块**
    + **bitmap**: **2 块**
    + **来源**: 讲义 §9.4

- [ ] **反向题**:
    + **给 FAT 块数求容量**: 项数 $=(\text{FAT 块}\times B)/4$ ⇒ $C=$ 项数 $\times B$
    + **给容量求项宽**: $w\ge\log_2 N$; 16 GiB/4 KiB ($N=2^{22}$) 用 16 位**不够**
    + **来源**: 讲义 §9.7

- [ ] **bitmap 三个量别混**:
    + **位数** = 对象数; **字节数** = 位数/8; **块数** = 字节数/块大小
    + **例**: 32 GiB ⇒ $2^{23}$ 位 ⇒ $2^{20}$ B ⇒ 256 块
    + **来源**: 讲义 §9.8

- [ ] **设定 (必须写进答案)**:
    + FAT 元数据 (FAT / bitmap / FCB) **都已在内存**; 元数据修改后**写回**
    + 4 KiB 块, 32 位表项 ⇒ 每 FAT 块 **1024 项**
    + 文件 200 块**物理连续** (逻辑第 $i$ 块在物理块 $i$); 删第 **99** 块; 数据**不擦除**

- [ ] **结论: 3 次写, 0 次读**:
    + **FAT**: 项 98 改为指向 100, 项 99 置 FREE; 两项**同块** ⇒ 1 写
    + **bitmap**: 第 99 位置 0 ⇒ 1 写
    + **FCB**: 块数 200→199, size $-4$ KiB ⇒ 1 写
    + **数据块**: 不读不写
    + **来源**: 讲义 §9.10 (命题 9.2)

- [ ] **变体 (要会讨论)**:
    + 前驱项与被删项**跨 FAT 块** ⇒ FAT 写 2 次, 共 **4 写**
    + FAT / bitmap / FCB 有任一**不在内存** ⇒ 相应 **+1 读**
    + 要求**安全擦除** (写零) ⇒ **4 写**
    + 删**首块**: 改 FCB 首块指针; 删**末块**: 前驱置 EOF; 都仍 3 写
    + **碎片化**时不保证同块, 一般按 4 写答

- [ ] **通用公式**:
    + **写次数** $=F+B_m+1$; $F$ = 被改的 FAT 块数 $=\lfloor (p+m)/K\rfloor-\lfloor (p-1)/K\rfloor+1$ ($p$ = 首个被删表项, $m$ = 连续删块数)
    + **例**: 删 100–199 共 100 块 ⇒ $p=100, m=100$ ⇒ $F=1$ ⇒ 3 写
    + **来源**: 讲义 §9.10

- [ ] **vsfs 对照 (同操作)**:
    + **冷缓存**: inode R + 间接块 R/W + inode W + bitmap R/W ⇒ **6 次 (3 读 3 写)**
    + **元数据全在内存**: 间接块 W + inode W + bitmap W ⇒ **3 写** (与 FAT 相同)
    + **下标 < 12** (直接指针): 无间接块 ⇒ 冷缓存 4 次
    + **来源**: 讲义 §9.11

- [ ] **inode 数 ≠ 数据块数**: vsfs 例 80 个 inode, 56 个数据块

- [ ] **扇区 ≠ 块**: 字节地址 20480 还要除以 512 得扇区 40

- [ ] **写 inode 是整块 RMW**: 所以算「读 inode + 写 inode」两次 I/O

- [ ] **读文件不查 bitmap**: 只有分配才碰分配结构

- [ ] **最大文件大小不含间接块**: 间接块是元数据, 单独计块数

- [ ] **FAT 没有 inode**: 元数据在目录项, 不能做硬链接

- [ ] **删中间块不搬数据**: 链式/表式只改链接

- [ ] **FAT/bitmap 块数要向上取整**: 不足一块按一块

- [ ] **逻辑块 ≠ 物理块**: 「初 98/99 两项相邻」需要文件物理连续这个前提

- [ ] **`FAT 占比` 与容量无关**: 只由 $w/(8B)$ 决定
