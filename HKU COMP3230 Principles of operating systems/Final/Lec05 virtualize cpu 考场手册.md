# Lec05 虚拟化 CPU (virtualizing the CPU) — 考场手册

- **来源**: `Lec/Lec05 virtualize cpu/Lec05 virtualize cpu.pdf` (24 页, 原名 `03-VirtualizeCPU.pdf`); 汇编例在同夹 `code example/check_syscall.c`
- **对齐 OSTEP**: Ch.6 *Mechanism: Limited Direct Execution* (Figure 6.1 直接执行 / 6.2 加 syscall / 6.3 加 timer / 6.4 xv6 `swtch`)
- **对应真题**: 2023 Q1(a)(b) (重执行同一条 / 非法访存谁处理); 2021 Q1(1) (一定触发 context switch 的动作), Q1(4) (用 TLB miss 替代 timer); PS01 Q1(a)(b) (mode switch 的 cache miss / 专核跑内核), Q2(a)(b1)(b2) (阻塞 `read` 的 mode/context 时间线)
- **一句话**: 让用户程序**直接跑在真实 CPU** 上, 靠 **用户态/内核态 + trap + 陷阱表** 关住特权操作, 靠 **timer 中断 + 上下文切换** 把 CPU 按时间切片借给不同进程 — 前者管**保护 (protection)**, 后者管**虚拟化 (virtualization)**.

---

## 0. 一页速览

### 0.1 概念链

程序**直接执行 (direct execution)** 在真 CPU 上 (不是仿真, 不是假 CPU) → 露出两个洞: ① 用户代码能执行**特权指令**; ② 用户代码可以永不放手 → ① 用**双模式 + trap 指令 + 陷阱表 (trap table) + 系统调用号** 补: 用户态碰特权操作会 trap, 陷入目标由**开机时**装好的表决定, 用户只能给**编号**、不能给地址 → 受控入口 = **系统调用 (system call)**, 处理完 **return-from-trap (自陷入返回)** 回 trap 的**下一条**; ② 用 **timer 中断** 补: 硬件每 $T$ ms 抬一次中断, OS 在**中断处理程序**里重新拿到 CPU → **调度器 (scheduler)** 决定是否换人 → 换人就是**上下文切换 (context switch)**: 硬件已把用户寄存器压进**内核栈 (kernel stack)**, 软件再把内核寄存器存进 **PCB**, 换栈、换页表基址, 最后 `IRET` 进 B → 代价 = **直接开销** (切换代码、TLB 失效) + **间接开销** (cache/TLB 冷启动, 甚至缺页).

### 0.2 必背清单

1. **LDE (受限直接执行)** = 直接跑 + 开机时把硬件「儿童防护」做好; 虚拟化是**时间复用**, 不是空间复制.
2. 两个问题: **受限操作 (restricted operation)** → 保护; **切换 CPU** → 控制/多路复用. 两个机制: **系统调用**, **timer + 上下文切换**.
3. 返回位置铁律: `syscall` → **下一条**; **timer** → **下一条**; **缺页 / TLB miss** → **同一条**; **除零** → **不返回** (终止).
4. **mode switch $\ne$ context switch**: 前者换**特权级**, 后者换**当前进程**. 后者蕴含前者, 前者不蕴含后者.
5. **两级保存**: 陷入时**硬件**把用户寄存器压**本进程内核栈**; 决定换人时**软件**把内核寄存器与内存信息存 **PCB**. 顺序不可交换 (先压栈, 后换栈).
6. **发现者永远是硬件**: 非法访存、缺页、除零、timer 都由 CPU/MMU 先 trap, OS 只是被叫来处理; CPU 不会「自己杀进程」.
7. **只有 timer 能治不合作的进程**: 纯等 syscall 的协作式方案对死循环无效 (只能重启), 上界 $T+D$.
8. **用 TLB miss 计数替代 timer 不行** (2021 Q1(4) 答 B/No): 局部性好的程序可长期零 miss ⇒ 没有时间上界.
9. **context switch 开销** = 直接 (切换代码 + 换栈/换 `CR3` → TLB 失效) + 间接 (cache 冷、TLB 冷、可能缺页); **线程切换不换地址空间**.
10. **mode switch 也有 cache miss** (PS01 Q1a): 地址空间没变, 但**工作集**变了 (内核代码/数据 vs 用户代码/数据).
11. 只有**阻塞型 syscall**、**进程退出**、**时间片到期且策略决定换**、**更高优先级被唤醒且抢占** 才 context switch.
12. CPU 利用率 $U=q/(q+c)$: 量子越小, 切换占比越大, $q\to0$ 时 $U\to0$.

### 0.3 公式 / 数值 / 口径

$$
U=\frac{q}{q+c}
$$

- **计数口径**: 一次非阻塞 syscall = **2 次 mode switch** (进 + 出) + **0 次 context switch**; 阻塞 `read` 的完整计数见 §2.8.
- $q$: 时间片 (量子); $c$: 单次切换开销. 取 $c=0.1$ ms: $q=0.1\to U=0.500$; $q=1\to0.909$; $q=10\to0.990$; $q=100\to0.999$.
- 实测口径 (OSTEP): 1996 年 Linux 1.3.37 / 200 MHz P6, syscall $\approx4\,\mu$s, context switch $\approx6\,\mu$s; 现代 2–3 GHz 机器**亚微秒**.
- timer 周期 $T$ 为**毫秒级** (1–10 ms, 对应内核 `HZ`=1000/250); 抢占上界 $T+D$, $D$ 为响应+处理+调度耗时.
- x86-64 syscall 约定: 编号 `RAX`, 参数 `RDI`/`RSI`/`RDX`/`R10`/`R8`/`R9`, 返回 `RAX`; `RCX` 存返回地址, `R11` 存 flags.
- 内核错误码区间 $[-4095,-1]$: 落在其中就是 `-errno`, glibc 翻成 `-1` + `errno`.
- xv6 `struct context` 偏移: `eip` 0, `esp` 4, `ebx` 8, `ecx` 12, `edx` 16, `esi` 20, `edi` 24, `ebp` 28.

### 0.4 3 秒判断题

| 看到 | 就答 |
|---|---|
| 「触发事件的**同一条**指令被重新执行」 | **TLB miss** (2023 Q1a 选 C), 其次**缺页** |
| 「非法访存谁先发现」 | **CPU/MMU 硬件** trap, OS 再处理 (2023 Q1b 选 D) |
| 「**一定**导致 context switch」 | **阻塞 syscall**、**进程退出** (2021 Q1(1) 选 A、C) |
| 「进了内核, 所以换进程了」 | 错, 只有 mode switch |
| 「用 TLB miss 数替代 timer」 | **不行** (2021 Q1(4) 选 B) |
| 「除零后重做除法」 | 错, 投 `SIGFPE` 终止 |
| 「缺页处理完执行下一条」 | 错, 重做同一条 |
| 「context switch 一定换地址空间」 | 错, 线程切换不换 |
| 「量子越小越好」 | 错, $U=q/(q+c)$ |
| 「用户程序能装陷阱表吗」 | 不能, 那是特权指令 |

---

## 1. 术语表 (中英)

| 中文 | English (缩写) | 一句话定义 | 易混 / 注意 |
|---|---|---|---|
| 受限直接执行 | limited direct execution (LDE) | 让程序直接在真 CPU 上跑, 同时在开机时设好限制 | 虚拟化 = 时间复用, 不是仿真 |
| 直接执行 | direct execution | 用户指令不经解释/翻译, 由硬件直接执行 | 与「虚拟 CPU」不是一回事 |
| 特权指令 | privileged instruction | 仅内核态可执行的指令 (I/O、改 `CR3`、装陷阱表、关中断) | 用户态执行 → trap → 通常杀进程 |
| 用户态 | user mode | 受限执行模式, 只能访问自己的地址空间 | 出错时**先**在用户态, 异常后才进内核 |
| 内核态 | kernel mode | 可执行全部指令、访问全部资源的模式 | 也称 supervisor/system mode |
| 系统调用 | system call | 内核谨慎暴露给应用的受控服务入口 | 通常经 API/库间接调用, 不直接写 trap 指令 |
| 系统调用号 | system-call number | 标识「要哪个服务」的小整数, 陷入前放约定寄存器 | 这层**间接**本身就是保护: 只给编号不给地址 |
| 陷入指令 | trap instruction | 一条同时**升特权级 + 跳到固定入口**的指令 | x86-64 `syscall`; 32 位 `int 0x80`/`sysenter`; ARM `svc` |
| 陷阱表 | trap table | 开机时装好的「事件 → 处理程序地址」表 | x86 叫中断描述符表 (IDT); 用户态不可写 |
| 中断向量 | interrupt vector | 处理程序地址组成的数组, 用向量号作下标 | 号来自**中断控制器** (硬件), 不是寄存器 |
| 自陷入返回 | return-from-trap | 恢复寄存器、降特权级、回到 trap 之后那条指令 | x86 `iret`/`sysret`; 返回**下一条** |
| 中断 | interrupt | 相对当前进程**异步**的告警事件 | 按键、磁盘完成、timer; 返回**下一条** |
| 异常 | exception | 由**当前指令**引起的**同步**事件 | 除零、缺页、非法访存 |
| 故障 | fault | 执行指令**前/中**检测到, 修好可**重做本条** | 缺页、段错误、TLB miss (软件管理) |
| 陷阱 | trap (异常类) | 指令**执行完后**报告, 返回**下一条** | `int`/`syscall` 是故意踩的「陷阱」 |
| 中止 | abort | 不可恢复, 不保证返回 | 双重故障 (double fault) |
| 缺页 | page fault | 访问的页不在内存 (present=0) | 处理完**重做本条**, 可能读磁盘 |
| 除零 | division by zero | `div` 的除数为 0, x86 `#DE` | 是 fault 但不重做: 投 `SIGFPE` 终止 |
| 定时器中断 | timer interrupt | timer 设备每隔 $T$ 抬起的周期性中断 | 抢占的**唯一**可靠来源 |
| 抢占 | preemption | 不靠进程配合, 强制收回 CPU | 与协作式 (cooperative) 相对 |
| 上下文 | context | 恢复执行所需的全部机器状态 | PC、SP、GPR、状态寄存器、页表基址 |
| 上下文切换 | context switch | 保存 A 的上下文、装入 B 的上下文 | 换 `current`、换内核栈、通常换地址空间 |
| 模式切换 | mode switch | 用户态 $\leftrightarrow$ 内核态的特权级变化 | 不等于换进程 |
| 进程控制块 | process control block (PCB) | 内核里描述进程的数据结构 (Linux `task_struct`) | 存内核寄存器上下文与内存信息 |
| 内核栈 | kernel stack | 每进程一块, 供内核态执行用 | 陷入时硬件把用户寄存器压在这里 |
| 参数传递 | argument passing | syscall 参数放约定寄存器/栈 | 第 4 个参数用 `R10` (`RCX` 被 `syscall` 占用) |
| 调度器 | scheduler | 决定「下一个跑谁」的内核部分 | 本讲只讲「能切换」, 策略在 Lec06 |
| 关中断 | disable interrupts | 屏蔽中断投递, 保护临界区 | 只**延后**抢占, 不能取消; 用户态无权执行 |
| 协作式 | cooperative | 靠进程主动 syscall / `yield` / 出错让出 CPU | 死循环时彻底失效 |
| 段错误 | segmentation fault | 访问非法地址/越权, 不可修复的 fault | OS 投 `SIGSEGV`, 默认终止 |
| 直接开销 | direct overhead | 切换代码本身耗掉的 CPU 时间 | 计入 $c$ |
| 间接开销 | induced overhead | cache/TLB 冷启动、缺页等副作用 | 往往比直接开销大得多 |

---

## 2. 机制详解

### 2.1 系统调用完整路径 (六步)

1. **用户 stub**: 应用调 `open()` → 这**确实是**一次普通函数调用, 进入 C 库 (glibc); 库按调用约定把参数放进 `RDI`/`RSI`/`RDX`/`R10`/`R8`/`R9`, 把**编号**放进 `RAX` (现代 glibc 把 `open` 实现为 `openat`, 编号 `0x101`=257, 故 `RDI`=`AT_FDCWD`=-100).
2. **trap 指令** (`syscall`): 硬件**同时**做三件事 — 把特权级升到内核态; 把 PC、flags 和部分寄存器压到**本进程内核栈**; 按编号/向量**查表**跳到内核里一个**固定**入口.
3. **陷阱表**: 这张表在**开机时**由 OS 用特权指令写入, 硬件记住到下次重启; 用户程序**不能**指定跳转地址. 否则可以跳到「权限检查之后」那半段内核代码, 等于让内核替它跑任意序列.
4. **内核处理**: 入口代码保存剩余寄存器 → 检查编号是否合法 → **检查参数** (`write` 的缓冲区地址是否落在用户空间) → 调 `sys_openat()`. 编号走的是**系统调用表**, 与中断向量表是同一设计思想: 小整数作下标查函数指针数组.
5. **返回**: 结果放回 `RAX`; `sysret`/`iret` 恢复寄存器、降特权级, 回到**trap 之后那条用户指令** (PC 是硬件压进去的「下一条」).
6. **回到库**: glibc 用 `cmp rax, -4095` 判断是否落在 $[-4095,-1]$; 是则转 `errno` 路径并返回 `-1`, 否则直接返回 fd. 这一层把「内核负错误码」翻译成 POSIX 的 `-1`+`errno`.

> **为什么必须经过库**: 不同 OS/架构的陷入指令、编号、参数寄存器都不同; 库把它们吸收掉, 应用只依赖 API. **为什么要有编号**: 用户只能「请求服务」, 不能「指定代码位置」— 这是保护模型的地基.

### 2.2 LDE 的两个问题

| 问题 | 不解决的后果 | 机制 | 硬件提供什么 | OS 做什么 |
|---|---|---|---|---|
| **受限操作** (I/O、改页表、关中断) | 任何进程可读写整块磁盘、改页表, 保护全失效 | syscall + trap + 陷阱表 + 编号 | 双模式、trap/return-from-trap 指令、存表指令、特权指令检查 | 开机装表; 处理 syscall; **复查参数** |
| **切换 CPU** (一个进程赖着不走) | 进程可独占 CPU, 分时不存在 | timer 中断 + 调度 + context switch | 可编程 timer、中断线/APIC、压栈保存现场 | 开机启 timer; 中断里决策; 做切换 |

- **直接执行的收益**: 原生速度, 无逐条解释开销. **代价**: 必须补这两个洞, 这就是名字里 "limited" 的来源.
- **验收标准是透明性**: 进程不该察觉自己被切走; 因此切换必须发生在**指令边界** (硬件在当前指令执行完后才响应中断), 且上下文必须完整保存/恢复.

### 2.3 timer 与抢占

- **协作式 (cooperative)**: OS 什么都不做, 等进程自己 syscall、`yield`、或做非法操作. 大多数程序确实频繁进内核, 所以「通常够用」.
- **致命缺陷**: 进程进入**纯用户态死循环**且永不 syscall 时, PC 永远停在用户页, OS 的代码一次也不会被取指 ⇒ OS 永远拿不回 CPU, 只能重启.
- **非协作方案**: timer 设备被编程为每 $T$ ms 抬一次中断; 中断到来时当前进程被硬件中止, 预先装好的处理程序运行, OS 重新掌权. 「启动 timer」「关掉 timer」都是**特权指令**.
- **上界**: 从被分派起连续占用 CPU 不超过 $T+D$. 这条只保证**有界**, 不保证**公平** — 公平是 Lec06 的事.
- **为什么用户态不能关中断**: 否则进程可无限推迟 timer, 上界失效; 内核关中断窗口也必须短, 关太久会丢中断、抬高响应延迟.
- **2021 Q1(4) 的替代方案 (用 TLB miss 数触发中断) 为什么不行**:
  1. TLB miss 次数由**程序的访存模式**决定, 与「过了多少时间」无关; 工作集小、局部性好的程序可以长时间零 miss ⇒ **没有时间上界**, OS 可能永远回不来.
  2. 在**硬件管理 TLB** 的架构 (x86) 上, TLB miss 由 MMU 自己做 page walk, **根本不 trap**, 计数事件也就无从触发.
  3. 计数可被**利用**: 程序可在关键区故意制造 miss 来「提前」被打断, 也可刻意避免 miss 来赖住 CPU.
  4. 计数是 per-CPU 的, 与「当前进程跑了多久」不对应, 无法做公平记账.

### 2.4 上下文切换: 保存/恢复什么, 开销多大

**两级保存 (必背)**:

| 时机 | 谁保存 | 保存什么 | 存到哪里 |
|---|---|---|---|
| 陷入 (syscall / 异常 / 中断) 那一刻 | **硬件** (隐式) | 用户寄存器 (PC、flags、部分 GPR) | 该进程的**内核栈** |
| OS 决定从 A 换到 B 时 | **软件** (显式) | 内核寄存器 + 内存信息 (页表基址) | A 的 **PCB** (`struct context`) |

- **为什么两层都要**: 只做第一层, 内核自己的「续跑点」丢了; 只做第二层, 用户现场在换栈后读的是别人的栈. 硬件管用户现场, 软件管内核现场.
- **为什么顺序不能反**: 压栈隐式使用 SP; 换栈之后再压 A 的用户寄存器就写进了 B 的栈. 故「先压栈, 后换栈」.
- **最小上下文集合**: PC、SP、通用寄存器、状态寄存器 (条件码)、地址空间标识 (页表基址); 浮点/SIMD 状态另算 (`XSAVE`/`XRSTOR`). 缺 PC → 从切换代码里取指; 缺 SP → 栈帧错位; 缺条件码 → `cmp`/`jl` 走反; 缺页表基址 → 访问别人的地址空间.
- **七步动作 (p.15)**: 存 A 的上下文 → 改 A 的状态 (ready/blocked) → 把 A 挂到对应队列 → 按策略选 B → 装入 B 的上下文 → 改 B 的状态 → 把控制交给 B.
- **内核栈视角 (p.16)**: ①陷入 ②A 的用户寄存器入 A 内核栈 ③跑处理程序 ④调度决策 ⑤A 的内核寄存器/内存信息入 A 的 PCB ⑥从 B 的 PCB 恢复 ⑦**换到 B 的内核栈** ⑧从 B 的内核栈恢复 B 的用户寄存器 ⑨`IRET` 进 B.
- **xv6 `swtch` 的关键一行**: `movl 4(%eax), %esp` — 这一句才是「换人」的临界点; 之后 `pushl`/`ret` 都在新栈上, `ret` 返回到 B 上次调 `swtch` 的下一条.
- **直接开销**: 切换代码本身, CPU 这段时间没为应用做有用计算; 换 `CR3` 还会让 TLB 失效 (PCID 可缓解).
- **间接开销**: 新进程的指令/数据可能不在 cache、不在内存 (一上来就缺页)、TLB 要重填. 这部分常比「几条 `mov`」大一个量级.
- **利用率**: $U=q/(q+c)$ 单调递增, $q\to0$ 时 $U\to0$; 所以量子不能无限小, 真实系统取 1–100 ms.

### 2.5 mode switch vs context switch: 区别与发生时机

| 维度 | mode switch | context switch |
|---|---|---|
| 变的是什么 | 特权级 (CPL) | **当前进程** (`current`)、内核栈、通常还有页表基址 |
| 地址空间 | 不变 | 进程切换**变**, 线程切换**不变** |
| 保存内容 | 用户寄存器 → 内核栈 (硬件) | 内核寄存器 + 内存信息 → PCB (软件) |
| 每次进内核都有? | **是** (进 1 次 + 出 1 次) | **否**, 只有调度器决定换人才有 |
| 典型触发 | syscall、异常、中断、`IRET` | 阻塞、退出、时间片到期、被抢占 |
| 开销 | 较小 (一次陷入/返回) | 较大 (两级保存 + cache/TLB 冷) |

- **只 mode 不 context 的例子**: `getpid()` 一次 — 两次 mode switch (进/出), 零次 context switch. 同理: 缺页处理完返回**本进程**、timer 中断后调度器**仍选原进程**、syscall 立即返回数据.
- **既有 mode 又有 context 的例子**: 阻塞 `read` (进内核 → 换人 → 出内核)、时间片到期且策略决定换、进程 `exit`.
- **逻辑关系**: context switch **蕴含**至少一次 mode switch (调度器与 `CR3`/内核栈的修改都是特权操作, 只能在核内做); 反之不成立. 一句话: **进内核不等于换进程; 换进程一定要先进内核**.
- **四种「不一定」**: ① 中断发生 $\ne$ 换进程 (只是给调度器一个决策机会); ② syscall 返回 $\ne$ 回原进程 (`read` 阻塞时可能被换走); ③ 唤醒 $\ne$ 立刻换 (P 变 Ready, 策略可能仍跑 Q); ④ mode switch 的保存 $\ne$ 省掉 context switch 的保存 (层次不同).

### 2.6 中断/异常分类与「返回哪条指令」

| 类 | 触发时机 | 同步? | 硬件压的返回地址 | 例 |
|---|---|---|---|---|
| **中断 (interrupt)** | 与当前指令无关, 指令**执行完后**响应 | 异步 | **下一条** | timer、I/O 完成、按键 |
| **故障 (fault)** | 指令**执行前/中**检测到 | 同步 | **出错那条** | 缺页、段错误、软件管理 TLB miss |
| **陷阱 (trap)** | 指令**执行完后立即**报告 | 同步 | **下一条** | `int`/`syscall` |
| **中止 (abort)** | 不可恢复 | 同步 | 不可靠 | 双重故障 |

- **判据只有一句**: 这条指令的**预定效果完成了没有**? 没完成 ⇒ 必须重做 (否则效果永久丢失); 已完成 ⇒ 下一条 (否则效果发生两次).
- **除零的微妙处**: 硬件压的确实是出错那条 (`#DE` 是 fault), 但**软件选择不重做** — 重做只会再除一次, 死循环. 正确处理是投 `SIGFPE` 并终止. 「返回地址指向本条」是硬件事实, 「要不要重做」是软件决定.
- **段错误同理**: 也是 fault, 但地址根本无法修复, 装页也救不了; OS 投 `SIGSEGV`, 默认终止.

### 2.7 四列表: 谁触发 / 硬件做什么 / OS 做什么 / 返回哪里

| 事件 | 谁触发 | 硬件做什么 | OS 做什么 | 返回哪里 |
|---|---|---|---|---|
| **系统调用** `syscall` | **用户程序**执行 trap 指令 | 升特权级; PC/flags/部分寄存器压内核栈; 查陷阱表跳固定入口 | 存剩余寄存器; 查编号; **复查参数**; 执行服务; 结果放 `RAX` | **下一条** (trap 已执行完) |
| **timer** | **timer 设备** (异步, 与指令无关) | 当前指令**执行完**后响应; 取向量号; 压现场; 查中断向量表 | 记账; 跑调度器; 可能做 context switch | **下一条** (或换人后 B 的下一条) |
| **缺页** page fault | **MMU** 发现 present=0 | 压**出错指令**地址; 升特权级; 查表进处理程序 | 找空闲帧/选 victim (脏页先写回); 读盘; 更新页表置 present=1 | **同一条** (访存尚未完成) |
| **TLB miss** | **MMU** (硬件管理: 不 trap; 软件管理: trap) | 硬件管理: 自己 page walk, 软件不可见; 软件管理: 压出错指令地址 | 硬件管理: 无; 软件管理: 填 TLB 项 | 硬件管理: **指令照常完成**; 软件管理: **同一条** |
| **除零** | 当前指令 (`div`) | 压**出错指令**地址; 升特权级 | 投 `SIGFPE`; 默认**终止**进程 | **不返回** (不重做) |
| **非法访存** | **MMU** 保护检查失败 | 压出错指令地址; 升特权级; trap | 判定不可修复; 投 `SIGSEGV`; 终止 (或交给 handler) | 通常**不返回**; 若 handler 改 PC 则从新 PC 继续 |
| **I/O 中断** | **设备** (磁盘/网卡, 异步) | 当前指令执行完后响应; 压现场; 查向量表 | 收数据/清状态; 唤醒等待进程 (置 Ready); 可能触发抢占 | **下一条** (被中断的指令已完成) |

> 这张表覆盖 2023 Q1(a)(b) 的全部选项: 「重执行同一条」只有 TLB miss (和缺页); 「非法访存由谁处理」= 硬件先 trap, OS 在硬件支持下处理.

### 2.8 一条阻塞 `read` 的时间线 (PS01 Q2 / 2021 Q1 接口)

设 P 调 `read()` 但无数据, 调度到 Q; 设备中断后按题面约定**立即**调度回 P:

| 题面空号 | 谁 / 什么态 | 动作 | 该空的答案 |
|---|---|---|---|
| 1–2 | **P**, user → trap | 调 `read()` 库函数, 编号/参数就位, 执行 `syscall` | **mode** switch |
| 3 | **P**, kernel | 运行 `sys_read`; 无数据 → P 置 **blocked**, 入阻塞队列 | — |
| 4–5 | **Q**, kernel | 调度器选 Q, 从 Q 的 PCB 恢复内核现场 (换栈/换页表基址) | **context** switch |
| 6–7 | **Q**, user | `iret` 降特权级, 跑 Q | **mode** switch |
| 8–9 | **Q**, kernel | 设备中断: 压现场, 跑 handler, 唤醒 P (P→**Ready**), 调度器改选 P | **mode** switch |
| 10–11 | **P**, kernel | 恢复 P 的内核现场, 继续 `sys_read`, 把数据拷到用户缓冲区 | **context** switch |
| 12–13 | **P**, user | `sysret`, 回到库里的 `read` 包装 | **mode** switch |

- **计数口径**: 13 空 = **4 次 mode** (空 2/6/8/12) + **2 次 context** (空 4/10). 规律: **每次换人前后各夹一次 mode switch**, 所以 context 的次数决定 mode 的下限.
- **为什么不是「一直留在内核」**: 内核态跑的是「代表某进程执行」的代码, 它必须回到**某个**用户态才能让程序推进; 故 `IRET` 一定有一次 mode switch, 哪怕紧接下一次中断.
- **变体 b1 (数据已就绪)**: P 不进 blocked, 内核里直接把数据拷到用户缓冲区 → 只有进/出两次 mode switch, **零次** context switch; Q 即使 Ready 也不强制抢占.
- **变体 b2 (唤醒但继续跑 Q)**: 中断仍要 mode switch 进 handler, handler 把 P 置 Ready; 调度器选 Q ⇒ **没有**换到 P 的 context switch; 出核再一次 mode switch. P 的状态是 **Ready** (已醒未跑).
- **2021 Q1(1) 的判定**: 阻塞 syscall (A) 必然换走; 进程退出 (C) 必然换人; timer (B) 在非抢占下不换; 磁盘中断唤醒别人 (D) 不必然换; 进内核 (E) 只是 mode switch.

---

## 3. 考点与辨析

### 3.1 考点清单

| 考点 | 题型 | 概率 | 答题落点 |
|---|---|---|---|
| 「重执行同一条」是哪件事 | 单选 | **高** (2023 Q1a) | TLB miss; 对比 syscall/timer 的下一条 |
| 非法访存由谁发现/处理 | 单选 | **高** (2023 Q1b) | 硬件 trap, OS 在硬件支持下处理 |
| 哪些动作**一定**触发 context switch | 多选 | **高** (2021 Q1(1)) | 阻塞 syscall、进程退出; 排除 timer/进内核 |
| TLB miss 计数替代 timer | 判断+理由 | 中高 (2021 Q1(4)) | 不行: 无时间上界 + 硬件管理不 trap |
| mode switch 为何也有 cache miss | 简答 | 中高 (PS01 Q1a) | 工作集变了, 地址空间没变 |
| 阻塞 `read` 填空时间线 | 填空 | **高** (PS01 Q2a) | 见 §2.8; 换人前后各一次 mode |
| mode/context 计数 | 简答/填空 | **高** | 一次 syscall = 2 mode + 0 context |
| 上下文最小集合 | 简答 | 中高 | PC/SP/GPR/状态寄存器/页表基址 |
| 切换开销与 $U=q/(q+c)$ | 计算/简答 | 中 | 直接 + 间接; $q\to0$ 时 $U\to0$ |
| 陷阱表为何要被保护 | 简答 | 中 | 改表 = 用户态拿内核执行权 |
| LDE 定义与两个问题 | 简答 | 中 | 直接跑 + 限制; 受限操作/切换 CPU |

### 3.2 讲内辨析 (≥7 对)

1. **mode switch vs context switch**: 前者换**特权级**, 后者换**当前进程**. `getpid()` 两次 mode、零次 context; 阻塞 `read` 两者都有. context 蕴含 mode, mode 不蕴含 context.
2. **trap vs fault vs abort**: trap 是**故意**踩进去 (`syscall`), 指令已完成, 返回**下一条**; fault 是**被动**撞上 (缺页), 指令未完成, 修好**重做本条**; abort 不可恢复 (双重故障), 不保证返回.
3. **被动抢占 vs 主动让出**: 主动让出靠 syscall/`yield`, 依赖进程**配合**, 死循环时失效; 被动抢占靠 timer, 由硬件强制, 有上界 $T+D$. 前者是「请求」, 后者是「剥夺」.
4. **系统调用 vs 库函数**: `open()` 是库函数, 里面藏着 `syscall` 指令; `printf` 可能完全不进内核 (纯用户态缓冲), 也可能因缓冲区满而调 `write`. 判断标准是「有没有一条 trap 指令」, 不是「名字像不像」.
5. **中断 vs 异常**: 中断**异步** (与当前指令无关, 如 timer、I/O), 异常**同步** (由当前指令引起, 如除零、缺页). 两者在硬件入口处**几乎走同一条路** (压栈→查表→跳处理程序), 差别在向量号来源与返回地址.
6. **TLB miss vs page fault**: 都常「重做同一条」, 但 TLB miss 只是**翻译没缓存**, 页**在内存**, 无磁盘 I/O (硬件管理时甚至不进 OS); page fault 是 present=0, 页**不在内存**, 要读盘 (或至少要改页表). 2023 Q1(a) 之所以选 TLB miss, 是因为它是四个选项里唯一「指令未完成」的.
7. **关中断 vs timer 抢占**: 关中断只是**推迟**中断投递, timer 到点仍会挂起, 开中断后立刻被服务; 它不能**取消**抢占, 只能延后, 且延太久会丢中断. 用户态无权关中断, 否则上界失效.
8. **硬件保存 vs 软件保存**: 硬件存**用户**现场到内核栈 (隐式, 陷入时); 软件存**内核**现场到 PCB (显式, 决策后). 两者层次不同, 谁也替代不了谁.
9. **进程切换 vs 线程切换**: 进程切换换地址空间 (换 `CR3`, TLB 失效), 线程切换同地址空间, 只换栈与寄存器 ⇒ 便宜得多 (Lec07).
10. **直接开销 vs 间接开销**: 直接是切换代码本身; 间接是 cache/TLB 冷启动与可能的缺页. 后者解释了为什么「少切换」本身有价值.

### 3.3 常见错误 (≥10 条)

1. 说「系统调用返回后**重做** syscall」→ 错. trap 压的是**下一条**, 重做会让 `read` 读两次、`write` 写两遍.
2. 说「缺页处理完执行**下一条**」→ 错. fault 压的是出错指令, 必须**重做本条**, 否则那次访存永久丢失.
3. 说「mode switch 一定换进程」→ 错. 进内核只是换特权级, `current`/内核栈/页表都可以不变.
4. 说「context switch 一定换地址空间」→ 错. **线程切换**同地址空间, 只换栈与寄存器.
5. 认为 trap 是「软件定期**轮询**」→ 错. trap 是**硬件**在指令边界识别指令/事件后做的**受控转移**, 不是轮询; 轮询给不出响应上界.
6. 把 timer 归成**异常** (同步) → 错. timer 是**异步中断**, 返回下一条; 归错类就会答错「重做哪条」.
7. 忘记保存 **PC/寄存器** → 错. 缺 PC 会从切换代码里取指; 缺 SP 会踩别人的栈; 缺条件码会让 `cmp`+`jl` 走反.
8. 说「**CPU 自己**杀掉非法访存的进程」→ 错. CPU/MMU 只负责 trap, 终止是**内核**做的 (`SIGSEGV`).
9. 说「TLB miss 一定进 OS、一定要读磁盘」→ 错. 硬件管理 TLB 时 MMU 自己 page walk; 而且页在内存, 无磁盘 I/O.
10. 说「除零后重做本条」→ 错. 硬件返回地址确实指向本条, 但软件**不重做**: 投 `SIGFPE` 终止.
11. 认为「虚拟化 CPU = 造一颗虚拟 CPU」→ 错. 程序**直接**跑在真 CPU 上, 虚拟化是时间复用.
12. 认为「只靠等 syscall 就能夺回 CPU」→ 错. 纯用户态死循环时彻底失效, 必须有 timer.
13. 认为「用户程序可以装陷阱表/关中断」→ 错. 都是特权指令, 用户态执行会 trap.
14. 认为「关中断可以无限期阻止抢占」→ 错. 内核关中断窗口必须短, 否则丢中断、响应变差; 且这只在单核有效.
15. 认为「量子越小越好」→ 错. $U=q/(q+c)$, $q\to0$ 时利用率趋 0, 还有 cache/TLB 冷启动的间接开销.
16. 把 context switch 的两次保存合并成一次 → 错. 硬件一层 (用户现场→内核栈) + 软件一层 (内核现场→PCB), 顺序还不能反.

---

## 4. 真题接口

### 4.1 映射表

| 年份 / 题 | 问什么 | 本手册 |
|---|---|---|
| 2023 Q1(a) | 哪件事让系统从**同一条**指令重执行 (答 C) | §2.6, §2.7, §3.2-6 |
| 2023 Q1(b) | 非法访存异常并终止, 哪句对 (答 D) | §2.6, §2.7, §4.3-7 |
| 2021 Q1(1) | 哪些动作**一定**导致 context switch (答 A、C) | §2.5, §2.8, §4.2 |
| 2021 Q1(4) | 用 TLB miss 数替代 timer 行不行 (答 B, 不行) | §2.3, §4.3-10 |
| PS01 Q1(a) | mode switch 为何也有显著 cache miss | §2.5, §0.2-10 |
| PS01 Q1(b) | 专核跑内核能否减开销, 整体是否有益 | §2.4, §2.5 |
| PS01 Q2(a) | 阻塞 `read` 的 13 空时间线 | §2.8 |
| PS01 Q2(b1) | 数据已就绪时还要不要 context switch (不要) | §2.8 变体 b1 |
| PS01 Q2(b2) | 中断唤醒 P 但继续跑 Q, P 是什么态 (Ready) | §2.8 变体 b2 |
| Lec06 接口 | 量子/开销权衡 $U=q/(q+c)$ | §2.4, §0.3 |

### 4.2 3 分钟答题模板

**(a) syscall 时间线 6 步**

1. **用户态**: 应用调库函数 (如 `read`), 库按约定放**编号** (`RAX`) 与**参数** (`RDI`/`RSI`/`RDX`/`R10`).
2. **trap**: 执行 `syscall` — 硬件升特权级、压 PC/flags/部分寄存器到**本进程内核栈**、按编号查陷阱表跳固定入口.
3. **内核**: 保存剩余现场, 校验编号与参数, 调 `sys_xxx()`; 若需等待 (无数据) → 进程置 blocked, **发生 context switch**.
4. **被换走**: 调度器选 B, 换内核栈与页表基址, 从 B 的 PCB 恢复, `IRET` 进 B (此时 B 侧多一次 mode switch).
5. **完成/唤醒**: I/O 完成后 (中断或轮询) 唤醒该进程 → Ready; 被再次调度时从内核栈恢复现场, 继续 `sys_xxx()`.
6. **返回**: 结果放 `RAX`, `sysret` 降特权级回用户态, 回到**trap 的下一条**; 库把负错误码翻成 `-1`+`errno`.

**(b) trap 四问 (任何事件都能套)**

1. **谁触发**? 用户指令 (`syscall`)、当前指令 (`div`/访存)、设备 (timer/I/O)、还是 MMU (缺页/保护)?
2. **硬件做什么**? 升特权级 + 压哪些寄存器 + 压**哪条**返回地址 + 查哪张表 (陷阱表/中断向量表).
3. **OS 做什么**? 修复故障 (装页/填 TLB)、执行服务、终止进程、还是记账 + 调度.
4. **返回哪里**? 指令**未完成** → 同一条; 已完成 → 下一条; 不可修复 → 不返回.

**(c) mode vs context 判定 2 步**

1. **第一步: 问 `current`/内核栈/页表基址变了吗**? 变了 ⇒ **context switch**; 没变 ⇒ 没有.
2. **第二步: 问特权级变了吗**? 变了 ⇒ **mode switch**. 注意: context switch **一定**被夹在两次 mode switch 之间 (先 mode 进内核, 再 context 换人, 最后 mode 出内核).

| 判定结果 | 典型场景 |
|---|---|
| 只 mode, 无 context | `getpid()`; 缺页处理完回本进程; timer 后仍跑原进程 |
| mode + context | 阻塞 `read`; 时间片到期换人; 进程 `exit` |
| 只 context, 无 mode | **不存在** (切换代码是特权操作) |

### 4.3 英文答题句式 (可直接抄)

1. *Limited direct execution runs the user program directly on the real CPU, while the OS sets up the hardware at boot time so that privileged operations and the timer keep the process in check.*
2. *A system call starts in a library stub that places the system-call number in `RAX` and the arguments in the agreed registers, then executes a trap instruction; the hardware raises the privilege level, saves the return PC on the per-process kernel stack, and jumps to the handler recorded in the trap table.*
3. *The trap table is installed by the kernel at boot time with a privileged instruction, so a user program can specify only a system-call number, never the kernel address to jump to; otherwise it could jump past the permission checks.*
4. *A mode switch changes only the privilege level, whereas a context switch changes the running process; therefore a context switch implies at least one mode switch, but a system call such as `getpid()` performs two mode switches and no context switch.*
5. *The timer interrupt is asynchronous: the hardware services it only after the current instruction completes, so the interrupted instruction is not re-executed and execution resumes at the next instruction.*
6. *A page fault is a fault, so the saved PC points to the faulting instruction; after the handler loads the page and updates the page table, the same instruction is restarted because the memory access never completed.*
7. *An illegal memory access is detected by the MMU, which traps to the kernel; the OS then handles the exception with hardware support and normally delivers `SIGSEGV` and terminates the process.*
8. *A TLB miss means only that the translation is not cached while the page is resident in memory; with a hardware-managed TLB the MMU walks the page table itself and the instruction simply completes.*
9. *Context switching is not free: besides the switch code itself, the new process finds the caches and the TLB cold, and may even incur page faults, so the CPU utilization is only $q/(q+c)$ for a quantum $q$ and a switching cost $c$.*
10. *Counting TLB misses instead of using a hardware timer does not work, because a program with good locality may generate almost no TLB misses and thus never give the OS a chance to regain the CPU.*
