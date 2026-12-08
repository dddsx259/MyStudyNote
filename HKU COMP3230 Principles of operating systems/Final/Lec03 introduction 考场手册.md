# Lec03 操作系统导论 (introduction) — 考场手册

- **来源**: `Lec/Lec03 introduction/Lec03 introduction.pdf` (**33 页**, 下称 **S**: p.5 定义, p.7 crux, p.18 四层图, p.20 双模式, p.21 系统调用, p.22–30 四类架构, p.33 总结); 同夹 `OSTEP 2 introduction` = OSTEP **Ch.2** (下称 **O**: 三重身份, 虚拟化, 系统调用 vs 过程调用), `code example/` 8 个 C 程序 + `Makefile`
- **对齐 OSTEP**: Ch.2 *Introduction to Operating Systems* — OS = **虚拟机 (virtual machine) + 标准库 (standard library) + 资源管理器 (resource manager)**; 全章落在「**机制 (mechanism) 与策略 (policy)** 如何虚拟化资源」
- **对应真题**: 2023 Q1(b)(c) (各 2 分选择: 非法访存的异常归属 / 哪个**不是**内存管理技术); 2021 Q1(2)(4) (概念背景: OS 自身是并发程序 / 把 TLB miss 当定时器); 2026 Q1 T/F 高频点 (OS≠内核、microkernel 是否更快、modular≠microkernel、用户态能否执行全部指令)
- **一句话**: OS 是「**一个程序**」, 用**双模式 + trap** 守住「**系统调用**」这唯一入口, 于是一手当**资源管理器**、一手当**抽象层**; 四类架构的差别只在两件事 — **谁在哪个特权级**、**谁能调谁**.

---

## 0. 一页速览

### 0.1 概念链

应用 (application) 要做事 → 只能调 **API/库** → 库中某些路径最终发**系统调用 (system call)** → 特殊指令 **trap** 切入**内核态 (kernel mode)** → 按**系统调用号**查表进 `sys_*` → 内核用**机制** (定时器中断、异常、页表、DMA) 操作**资源** (CPU/内存/磁盘/文件) → 按**策略**做选择 (调度谁、片多长、换出哪页) → 经 **return-from-trap** 回到**用户态 (user mode)** → 应用看到的是**抽象** (进程、私有地址空间、文件), 而不是硬件.

压缩成一句: **抽象是目的, 虚拟化是手段, 系统调用是唯一的门, 双模式是门锁, 架构是门与房间的布局.**

### 0.2 必背清单

1. OS 是**程序**, 两大功能: **资源管理器** (管理 CPU/内存/磁盘/文件, 在冲突请求间裁决) + **应用与硬件之间的接口** (提供 API) — S p.5. O 再加第三身份: **虚拟机**.
2. 四层图 (S p.18): **shell / 实用函数 / 内核 / 硬件**; 只有 **kernel 直接与硬件交互**, shell 与库都在**用户态**.
3. 双模式: **内核态** 又名 **privilege mode / supervisor mode**, 可执行**任意指令**; **用户态**只能执行指令的**子集**.
4. **特权指令**在用户态执行的结果是**异常 (exception)**, 不是「静默忽略」, 也不是「CPU 自己杀掉进程」.
5. **系统调用是唯一入口**: 用户态**不能**直接跳到内核函数中间; 必须走硬件规定的 trap 入口.
6. 四类架构 = **monolithic / layered / microkernel / modular**; 现代 OS 是 **单体 + 分层思想 + 内核模块** 的混合 (S p.33 原句).
7. **microkernel 更慢, 不是更快**: 用户态 server 之间的消息必须由内核转发, 一次文件读的模式切换是单体的 **2 倍**.
8. **modular ≠ microkernel**: modular 的所有模块仍在**内核态、同一地址空间**内, 只多了接口与动态加载.
9. **mechanism 答 how (能不能做/分几步), policy 答 which (在选项中选哪个)**; 一个服务 = 机制 + 策略 + 硬件支持 (S p.7).
10. **fault 类异常重试同一条指令; interrupt 与 syscall 返回下一条** — 这是 2023 Q1(a) 与 Lec13「缺页重试」的共同判据.

### 0.3 公式 / 数值 / 口径

$$
T_{\text{syscall}}\;\approx\;T_{\text{trap}}+T_{\text{save/restore}}+T_{\text{validate/copy}}\;(\,+T_{\text{ctxswitch}}\,),
\qquad
T_{\text{layered}}\;\ge\;2kc
$$

- $k$ 层、每跨一层边界的固定开销 $c$: 请求下行 $k$ 次 + 返回上行 $k$ 次, 故 $\ge 2kc$.
- **mechanism vs policy 判定句式**: 「若换一种做法只改变**在若干选项里选哪个**, 步骤与能力不变 → **策略**; 若换一种做法改变**能不能做 / 从哪里进 / 分几步 / 需要什么硬件** → **机制**.」一句话版: **机制提供可能性, 策略在可能性里选**.
- 量级 (估算, 非 slides, 只用于比倍数): 同态函数调用 $\sim1$ ns; 一次模式切换 $\sim0.1$–$1\ \mu$s; 一次系统调用 $\sim0.1$–$1\ \mu$s; 微内核一次 IPC 往返 $\sim2$–$10\ \mu$s. 结论只看倍数: **跨特权级比同态调用贵 $10^2$–$10^3$ 倍**.
- **四类架构对照** (完整表在 §2.5):

| 架构 | 性能 | 隔离 | 可扩展 | 实现复杂度 |
|---|---|---|---|---|
| monolithic | 最高 (无跨界调用) | 最低 (单一特权域) | 最低 (改动要重编译) | 起步低 / 维护高 |
| layered | 低 (穿 $2k$ 层) | 中 (边界可由设计者选) | 中 (可换一层) | 高 (分层纪律) |
| microkernel | 最低 (IPC 转发) | 最高 (故障域 = 一个 server) | 高 (加一个 server) | 高 (IPC 协议 + 版本) |
| modular | 高 (接近单体) | 低 (仍在同一域) | 最高 (动态加载) | 中 (接口约束) |

- **系统调用 vs 库调用: 三问定界**: ①**有没有跨用户/内核边界** (有没有 `syscall` / `int 0x80`)? ②**有没有可能阻塞/被换下** (会阻塞才可能伴随 context switch)? ③**返回哪条指令** (syscall → 下一条; 普通调用 → 调用点之后, 但**始终在用户态**)?
- **模式切换代价来源** 5 条: ①trap 指令造成**流水线冲刷/序列化**; ②保存/恢复**寄存器组并换内核栈**; ③**参数校验与拷贝** (`copy_from_user`, 指针合法性); ④**cache/TLB 污染** (内核热数据挤掉用户热数据); ⑤若顺带换进程, 再加**页表基址切换** (CR3 → TLB 失效).

### 0.4 3 秒判断题

| 看到 | 就答 |
|---|---|
| 「OS 是硬件还是程序」 | **程序**; 两大功能 = 资源管理器 + 接口 |
| 「shell 属于内核吗」 | **不**; 用户态, 只 kernel 直接碰硬件 |
| 「microkernel 更快吗」 | **不**, 消息传递要内核转发 → 更慢 |
| 「modular 是 microkernel 吗」 | **不**, 全在内核态同一地址空间 |
| 「用户态能执行所有指令吗」 | **不能**, 只有子集; 特权指令 → 异常 |
| 「syscall 完成后返回哪」 | **下一条** (`syscall` 本身已执行完) |
| 「缺页 / TLB miss 后返回哪」 | **同一条** (该指令从未完成) |
| 「一次 syscall 一定 context switch 吗」 | **不一定**; 只保证 **2 次 mode switch** |
| 「中断与异常是一层概念吗」 | **不**: 中断异步外部, 异常同步内部 |
| 「机制与策略怎么分」 | 机制 = how/能不能; 策略 = which/选哪个 |
| 「比较两种架构先答什么」 | **谁在哪个特权级 + 谁能调谁**, 再给一个代价 |
| 「现代 OS 属哪一类」 | 单体 + 分层思想 + 内核模块 (混合) |

---

## 1. 术语表 (中英)

| 中文 | English (缩写) | 一句话定义 | 易混 / 注意 |
|---|---|---|---|
| 操作系统 | operating system (OS) | 控制应用执行、管理资源、并提供应用与硬件间接口的**程序** | ≠ 内核; OS = 内核 + 系统程序 + 库/shell |
| 资源管理器 | resource manager | 在冲突请求间裁决 CPU/内存/磁盘/文件的角色 | 有资源不足就**必然**有策略; 高效与公平冲突 |
| 抽象 | abstraction | 用接口隐藏实现细节 (进程/地址空间/文件) | 抽象是**目的**, 虚拟化是**手段** |
| 虚拟化 | virtualization | 把物理资源变成更通用、更强大、更好用的虚拟形态 | O 的第三身份: OS 也像**虚拟机** |
| 内核 | kernel | 特权态、常驻、直接管理资源与硬件的核心部分 | shell、实用函数**不在**内核 |
| 用户态 | user mode | 较低特权级, 只能执行指令子集 | 出非法访存**之前**进程在用户态 (2023 Q1b) |
| 内核态 | kernel mode | 最高特权级 (privilege/supervisor), 可执行任意指令 | 进内核 **≠** 换进程 |
| 特权指令 | privileged instruction | 只能在内核态执行的指令 (`cli/sti`, `hlt`, 改 CR3, `in/out`) | 用户态执行 → **异常** |
| 系统调用 | system call | 应用向 OS 请求资源/服务的**受控入口** | 唯一入口; 返回**下一条** |
| 陷入 | trap | 由特殊指令引起的 user→kernel 受控转移 | 也指异常的一类 (有意陷入, 如 syscall) |
| 中断 | interrupt | **异步、外部**、与当前指令无关的打断 (时钟/设备) | 返回**下一条** |
| 异常 | exception | **同步、内部**、由当前指令引发的内部事件 | fault 类重试**同一条** |
| 单体架构 | monolithic architecture | 全部组件交织成一个内核态大程序, 彼此直接函数调用 | 最快, 但无隔离、bug 跨界传播 |
| 分层架构 | layered architecture | 功能相近者组成层, 每层只与相邻上下层通信 | 请求穿多层 → 比单体慢 |
| 微内核 | microkernel | 只留 IPC/调度/地址空间, 其余移到用户态 server | 更稳、更可扩展, **不是更快** |
| 模块化 | modular approach | 单体 + 明确定义且受保护的接口 + 可动态加载模块 | **仍是内核态同一地址空间** |
| 内核模块 | kernel module | 可独立编译、按需装入内核的代码 (Linux `.ko`) | 版本不匹配会被拒载 |
| 机制 | mechanism | 实现服务的原语与步骤, 答 **how** | 例: 定时器中断, 页表, trap |
| 策略 | policy | 在机制给出的选择点上如何选, 答 **which** | 例: 时间片长度, 换出哪一页 |
| shell | shell (command interpreter) | 用户态命令解释器, 解析命令并请内核做事 | 不是内核; 有 bug 不拖垮内核 |
| 应用程序接口 | application program interface (API) | OS 暴露给应用的函数/系统调用约定 | API ≠ syscall: 一个 API 可含 0…n 个 syscall |
| 返回用户态 | return-from-trap | 恢复用户上下文并降回用户态, 从 trap 后继续 | syscall 返回到**下一条** |
| 模式切换 | mode switch | CPU 特权级在 user/kernel 间切换 | syscall: 2 次 mode switch, 0 次 ctx switch |
| 上下文切换 | context switch | 保存当前进程上下文、恢复另一个进程 | 一定换进程; 不一定换地址空间 (同进程线程) |
| 虚拟机监控器 | virtual machine monitor (VMM) / hypervisor | 虚拟化硬件, 让每个 guest OS 以为独占一台机器 | Type 1 裸机 / Type 2 宿主 / 混合 (KVM) |
| 服务进程 | server | 微内核中在用户态提供某项 OS 服务的进程 | 崩溃可重启 → 故障域小 |
| 进程间通信 | inter-process communication (IPC) | server 之间传消息的机制, 微内核的核心 | 必须经内核 → 性能开销来源 |

---

## 2. 机制详解

### 2.1 角色一: 资源管理器 (resource manager)

- **Crux**: 物理资源少 ($R$ 个 CPU、$M$ 字节内存)、请求多且互相冲突 ($\sum r_i>R$); 怎样让 $n$ 个应用共享, 又不让它们直接碰硬件?
- **步骤**: ①**记账** (谁占了什么) → ②**多路复用** (时间上分时: CPU 时间片; 空间上分区: 页框分配) → ③**冲突裁决** (按「高效且公平」排序) → ④**回收** (进程终止/页换出时归还).
- **代价**: 每次裁决都要进内核 (模式切换 + 策略计算); 记账本身要元数据 (PCB、页表、文件表) 占内存.
- **失效**: 只抽象不裁决 → **超售 (overcommit)** → 抖动 (Lec13); 只裁决不记账 → 资源泄漏、无法公平.
- **边界**: OS **不产出计算**, 它让别人跑得更好; 「高效」与「公平」在资源不足时**必然冲突** — S p.5 用 and 连接两者, 实际是持续取舍.
- **并发这一面**: OS 自身是**并发程序** (S p.12): 进程队列、页表、文件表会被系统调用、中断与多核同时访问; 所以资源管理器必须自带同步原语, 否则一次 `fork` 与一次时钟中断可能同时改同一条链表. 这正是 2021 Q1(2) 的题面背景.

### 2.2 角色二: 抽象与接口 (abstraction / interface)

- **Crux**: 硬件千差万别 (磁盘的柱面/扇区、不同网卡、不同 CPU), 应用不可能也不应该直接面对; 怎样给一个**稳定、统一**的表面?
- **步骤**: ①定义抽象 (进程 ← CPU, 私有地址空间 ← 物理内存, 文件 ← 磁盘块, socket ← 网卡) → ②导出 **API** (系统调用约定) → ③把硬件差异关在实现里 (驱动/文件系统).
- **代价**: 每个抽象都要元数据与检查 (页表、inode、PCB); 抽象层越厚, 单次操作越慢 (但编程与移植成本大降).
- **失效**: 抽象漏出实现细节 (如「块大小」「页大小」影响性能) → 应用被迫依赖硬件; 抽象过强 → 无法表达特殊需求.
- **边界**: O 的说法: OS 同时是**虚拟机 + 标准库 + 资源管理器**; 「标准库」这一身份正对应本节的 API.

### 2.3 双模式与特权指令 (dual mode / privileged instruction)

- **Crux**: 应用要用硬件 (I/O、改映射), 但一旦能直接操纵就能破坏别人; 「请勿这样做」的约定可被恶意程序忽略, 所以必须**硬件强制**.
- **步骤**: ①PSW 里的 **mode bit** 记录当前特权级 → ②指令集分两级 → ③用户态遇**特权指令** → 硬件报**异常** (非法指令/保护错) → ④进内核只能经**固定入口** (trap vector / IDT) → ⑤内核态可执行任意指令, `return-from-trap` 降回用户态.
- **特权指令例**: 关/开中断 (`cli/sti`)、装定时器、改页表基址 (`mov cr3`)、直接 I/O (`in/out`)、停机 (`hlt`)、改 mode bit、装中断向量.
- **代价**: 双模式本身几乎免费; 贵的是**每次跨界**的保存/恢复与校验 (§0.3).
- **失效**: 有 mode bit 但入口不唯一 → 应用可跳进内核中段执行; 有双模式但**无 MMU** → 仍可读别人内存 (双模式是**必要不充分**条件).
- **边界**: `syscall` 指令本身**必须允许**在用户态执行, 否则没有入口; 它不是特权指令, 而是「受控的门」.

### 2.4 系统调用: 唯一入口 (概念层, 细节接口 → Lec05)

- **Crux**: 应用要服务, 又不能自己执行特权操作; 怎样给一条**唯一、可检查、可返回**的通道?
- **步骤** (x86-64 Linux 为例): ①系统调用号放 `rax`, 参数放 `rdi/rsi/rdx/r10/r8/r9` → ②执行 `syscall`: 硬件存 PC/PSW、换内核栈、跳到固定入口 → ③内核按号查 `sys_call_table` → `sys_write` → ④**校验**: 指针属于调用者? 长度越界? 权限够? → ⑤返回值放 `rax`; 出错时**内核返回负错误码**, 包装函数再转成 `-1` 并置 `errno` → ⑥`sysret` 回用户态, 从 `syscall` 的**下一条**继续.
- **三条铁律**: (i) 用户态**不能直接 call 内核函数**; (ii) 参数**不可信**, 必须拷贝并检查 (TOCTOU: 检查后用户又改指针); (iii) 系统调用号是**索引**, 越界必须拒绝.
- **层次**: 同一次「输出 hi」在不同层可能 0 次或 1 次陷入 —

| 层 | 例子 | 是否陷入内核 |
|---|---|---|
| 应用代码 | `printf("hi")` | 否 (先写用户态缓冲) |
| C 库函数 | `printf`, `fopen`, `malloc` | **可能** (缓冲满、`fopen` 分配 `FILE`、`malloc` 走 `brk`/`mmap`) |
| 系统调用包装 | `write`, `open`, `brk`/`mmap` | **是** |
| 内核实现 | `sys_write`, `sys_open` | 已在内核 |

- **代价**: 一次 syscall = trap entry + 保存/恢复 + 校验拷贝, 比同态调用贵 $10^2$–$10^3$ 倍; 可用**批量**摊销 (缓冲 I/O、`readv/writev`、`io_uring`).
- **失效**: 校验缺失 → 内核提权漏洞; 阻塞型 syscall → 进程被换下, **此时**才有 context switch.
- **边界**: **API ≠ syscall**. 见 §2.8: `null_dereference.c` 的崩溃**不经过**系统调用, 而是异常; `printf` 缓冲未满可能 **0 次** syscall; `malloc` 小对象可能 0 次 (`brk` 一次拿一大块); `getpid()` 恰 1 次.

### 2.5 四类 OS 架构对照

- **Crux**: 同一份服务清单, 用**什么方式切开组件** (组件边界) 并**分配特权级** (特权边界), 才能同时兼顾效率、隔离与可扩展? 答案不是一个最优点, 而是一条取舍轴.
- **步骤 (对照四类)**: ①定组件边界 (有无明确接口) → ②定特权边界 (哪些组件在用户态) → ③定调用方式 (直接函数调用 / 相邻层 / 消息) → ④按性能、隔离、可扩展、实现复杂度打分.

| 架构 | 组件边界 | 特权边界 | 优点 | 缺点 | 代表 |
|---|---|---|---|---|---|
| **monolithic** | 无明确模块接口, 组件交织 | 全部在内核态 | **极高效率**; 数据结构直接共享 | bug 波及他组件且难定位; 架构相关代码散布; 更易被恶意组件破坏 | 早期 UNIX, MS-DOS |
| **layered** | 按功能成层, 只与相邻层通信 | 设计者可自选 (THE 多在内核) | 逐层构造/调试; 信息隐藏; 可替换一层; **可选内核边界** | 请求穿多层, 比单体慢; 分层难定 | THE, MULTICS 部分 |
| **microkernel** | 内核只留最基本 (IPC/调度/地址空间), 其余是 **server** | 多数功能在**用户态** | 稳定/安全 (攻击面小); 可扩展、可移植、可伸缩; server 崩溃可重启 | 消息传递**必须经内核** → 显著性能开销 | Mach, QNX, L4, seL4 |
| **modular** | 核心组件各自成模块, 接口受保护, **任意模块可调任意模块** | 全部在内核态 | 接近单体的速度; 可**动态加载**; 省内存; 易扩展 | 仍无故障隔离; 模块与内核版本耦合; 依赖图复杂 | Solaris, Linux, 传统 UNIX |

- **monolithic 为何最快**: 同态、同地址空间 → 组件调用只是一次函数调用 (压栈/跳转/返回), 无模式切换、无参数编组. 代价是**没有隔离**: 一处越界写可改别的组件的数据或函数指针.
- **layered 的代价可算**: 每跨一层边界至少一次控制转移 + 一次参数处理, 下行 $k$ 次 + 上行 $k$ 次 → $\ge2kc$; 故 S p.24 明说 *efficiency can be less than monolithic*.
- **microkernel 的代价可算**: 单体一次 `read` 跨 2 次边界; 微内核路径为「应用 → 内核 → 文件 server → 内核 → 应用」, 跨 **4 次**; 切换次数比 $4/2=2$.
- **modular 的「任意调任意」不破坏封装**: 封装由**接口**保证 (函数签名 + 不透明指针), 不由层数保证; 分层额外限制的是**调用图**, 不是封装的必要条件.
- **现代结论** (S p.33): *modern OSs tend to use the monolithic approach with layers and kernel modules for extensibility* — 即「单体的地址空间 + 模块化的组织 + 分层的子系统」.
- **代价与失效**: 架构选错的症状很具体 — 单体里一个驱动 bug 变成整机 panic; 纯微内核里每次 I/O 都付 IPC 转发; 分层里一次 `read` 穿过六七层.
- **边界**: 不存在「最优架构」, 只有「在给定负载与硬件上让步最小的架构」; 现代系统的混合形态就是这个让步的结果.

### 2.6 mechanism vs policy

- **定义** (S p.7, O p.2): **机制 (mechanism)** = 实现某类服务的具体手段/原语, 答 **how**; **策略 (policy)** = 在机制提供的选择点上如何选, 答 **which**.
- **三要素**: 一个可运行的服务 = **机制 + 策略 + 硬件支持** (S p.7 的 how 三问). 缺机制不能执行; 缺策略无法在冲突请求间裁决; 缺硬件支持机制不能被强制.
- **例子表**:

| 服务 | 机制 (how) | 策略 (which) | 硬件支持 |
|---|---|---|---|
| CPU 分时 | 上下文切换 + 定时器中断 | 时间片长度、下一个谁 (RR/MLFQ) | 定时器、特权级、保存/恢复寄存器 |
| 虚拟内存 | 页表 + TLB + 缺页异常 | 替换算法 (LRU/clock)、帧分配 | MMU、TLB、页表基址寄存器 |
| 磁盘 I/O | DMA + 完成中断 + 请求队列 | 磁盘调度 (SSTF/电梯) | DMA 控制器、中断线 |
| 保护 | 双模式 + 页表权限位 | 哪些页可写、哪些共享 (COW) | mode bit、MMU |
| 系统调用 | trap 入口 + 号表分发 | 谁能调什么 (权限检查规则) | `syscall` 指令、MSR 入口配置 |

- **判定三问**: ①换成另一种做法后**还能不能做**这件事? 不能 → 机制. ②只是**选哪个**变了? → 策略. ③题面出现「应该/更好/多久/哪一页」→ 策略; 出现「怎样实现/需要什么硬件/从哪进」→ 机制.
- **混杂点**: 2021 Q1(4) 的「用 TLB miss 次数当定时器」看似机制创新, 实则**机制不成立** — 它依赖被监管者的行为, 给不出时间上界.
- **代价与失效**: 策略选错只损失**性能** (正确性不变); 机制缺失或被绕过则**功能不成立** (没有定时器就没有抢占, 没有 MMU 就没有隔离). 所以答题时「机制」必须给硬件支持, 「策略」必须给评价指标.
- **边界**: 同一机制可配不同策略 (页表可配 LRU 或 clock); 策略**不能超越机制的能力** (机制不提供时钟源, 就没有时间片可谈).

### 2.7 中断 / 异常 (概念层分类)

- **Crux**: 机器上随时会发生「当前执行流必须让路」的事件; 怎样**分类**它们、从哪进内核、处理完回到**哪一条**指令?

| 类别 | 触发源 | 同步? | 返回地址 | 例 |
|---|---|---|---|---|
| **中断 (interrupt)** | 外部设备/定时器 | 异步 | **下一条**指令 | 时钟、键盘、磁盘完成、网卡 |
| **异常 fault** | 当前指令本身, 可修复 | 同步 | **同一条**指令 | 缺页、保护错、TLB miss、除零 |
| **异常 trap** | 当前指令本身, 有意 | 同步 | **下一条**指令 | `syscall` / `int 0x80`、断点 `int3` |
| **异常 abort** | 硬件/严重错误 | 同步 | 不返回 | 机器检查、双重错误 |

- **分类口径**: 中断再分**可屏蔽 (maskable)** 与**不可屏蔽 (NMI)**; 异常按「能否恢复」分 fault / trap / abort. 系统调用归 **trap 类异常** (有意陷入).
- **2023 Q1(a) 直接考**: TLB miss 是 fault → 重试**同一条**; 除零是 fault 但通常不可恢复 → 进程被杀, 不重跑; 时钟中断是 interrupt → 恢复**下一条**; syscall 完成 → **下一条**.
- **2023 Q1(b) 直接考**: 非法访存**发生前**进程在**用户态** (B 错); 最先发现的是 **MMU/CPU** 的保护检查 (C 错); 终止进程是**内核**做的, 不是 CPU 自己 `exit` (A 错); **D 对** = 内核在 CPU/MMU 硬件支持下处理该异常.
- **代价与失效**: 分类错就答错返回地址 — 该重试的被跳到下一条, 指令效果丢失; 该继续的被拉回去重试, 就成死循环. 处理程序只 `return` 而不修复条件时, 重试必然再次失败.
- **与 signal 的区别**: signal 是**内核 → 进程**的软件通知 (SIGSEGV/SIGINT), 不是硬件事件; 保护异常 → 内核决定投递 `SIGSEGV`.
- **边界**: 「重试同一条」≠「一定成功」; 处理程序不修复条件就**无限重试** (`signal_handler_1.c` 实测 1 秒约 38 万行).

### 2.8 配套代码给出的四个现象 (`code example/`)

- `null_dereference.c`: 用户态写地址 0 → MMU 保护检查失败 → **异常** → 内核投递 `SIGSEGV` → 进程终止; shell 报告 $128+11=139$. 说明「异常 ≠ 系统调用」.
- `process_create_1/2/3.c`: `fork` / `execvp` / `waitpid` 全是**系统调用**; shell 执行命令的三步 (fork → exec → wait) 正是 S p.5「控制应用执行」的落地.
- `process_terminate_1.c`: 子进程 `while (1) {}` 不主动 trap, 内核只能靠**定时器中断**夺回 CPU → 证明定时器中断是**必需机制**, 不是优化.
- `signal_handler_1/2.c`: 处理函数 `return` → **重试故障指令** → 死循环; `siglongjmp` 跳出 → 不再重试. 与 §2.7 的返回地址表互为印证.

---

## 3. 考点与辨析

### 3.1 考点清单

| 考点 | 题型 | 概率 | 答题落点 |
|---|---|---|---|
| OS 定义 + 两大功能 | T/F、简答 | **高** | 「程序」+ 资源管理器 + 应用/硬件接口 |
| 内核 vs OS、shell 归属 | T/F | **高** | OS = 内核 + 系统程序 + 库/shell |
| 双模式与特权指令 | 选择/T-F | **高** | 用户态只执行子集; 特权指令 → 异常 |
| 系统调用 vs 库调用 | T/F、简答 | **高** | 是否跨边界; 返回哪条; 是否阻塞 |
| 四类架构比较 | 简答 | **高** | 特权级 + 调用约束 + 一个具体代价 |
| microkernel 更快? | T/F | **高** | 更慢; 2 倍模式切换 / IPC 转发 |
| modular vs microkernel | T/F | **中高** | 同一特权域, 只多接口与动态加载 |
| mechanism vs policy | 简答/判断 | **高** | 各举一例 + 一句判定句式 |
| 中断 vs 异常、返回哪条 | 选择 | **高** (2023 Q1a/b) | 同步/异步; 同一条/下一条 |
| mode switch vs context switch | T/F | **中高** | 2 次 vs 0 次 |
| 术语英译 | 填空 | 中 | §1 的 27 条 |

### 3.2 讲内辨析

1. **kernel vs OS**: 内核是**跑在特权态、常驻、直接管硬件**的那部分; OS 还包括**用户态**的 shell、实用函数、库、系统程序 (S p.18 四层图). 判断句:「shell 崩溃不会拖垮内核」只能说明 shell 不在内核, 不能说明 shell 不是 OS 的一部分.
2. **system call vs function call**: 普通调用只改栈与 PC, 同特权级, 只访问调用者地址空间; 系统调用要**提升特权级**、换内核栈、按 ABI 传号与参数、由内核**校验参数**, 失败时由包装函数返回 `-1` 并置 `errno`. 一句话: **系统调用 = 一条特殊指令 + 一次特权级提升** (O 的原话: 转移控制**同时**提升特权级).
3. **microkernel vs monolithic**: 单体把文件系统/驱动放**内核态**, 组件直接互调; 微内核把它们放**用户态 server**, 靠**消息**经内核转发. 单体快而无隔离; 微内核稳而慢. 判据不是「有没有内核」(两者都有), 而是**多少功能在用户态**.
4. **modular vs microkernel**: modular 可以是「单体的升级版」— 所有模块仍在**内核态同一地址空间**, 只是有受保护接口、可动态加载; 微内核把模块**搬出内核**. 因此 modular 保留了单体的速度, 也保留了单体的**无隔离**.
5. **mechanism vs policy**: 机制是「能做」, 策略是「选哪个」. 例: 定时器中断 (机制) 与时间片多长 (策略); 页表+缺页异常 (机制) 与换出哪页 (策略). 反着答的典型错误是「LRU 是一种机制」— 它是策略.
6. **interrupt vs exception**: 中断**异步、外部**、与当前指令无关, 返回**下一条**; 异常**同步、内部**、由当前指令引起, fault 类返回**同一条**. 所以「时钟中断导致重试同一条指令」是错的, 「缺页导致重试同一条」是对的.
7. **内核态 vs 用户态**: 不是两个进程, 而是**同一个 CPU 的两种特权级**; 切换由 trap/中断/异常触发, 只改特权级与栈 (mode switch). 用户态不是「不能访问内核数据」这么简单, 而是**指令集受限 + 地址空间受限** (后者靠 MMU).
8. **抽象 vs 虚拟化**: 抽象是**接口层面**的「隐藏细节」; 虚拟化是**资源层面**的「把一份变多份/把小变大」. 进程是抽象, 时间分片让单 CPU 看起来像多 CPU 是虚拟化.
9. **mode switch vs context switch**: 前者换特权级 (同一进程), 后者换进程. `getpid()` = 2 次 mode switch + **0** 次 context switch; 阻塞 `read` 可能两者都有.

### 3.3 常见错误

1. 把 **OS 等同于内核** → 错; 内核只是 OS 的特权态核心, shell/库/系统程序也在 OS 里.
2. 认为 **microkernel 更快** → 错; 消息必须经内核转发, 一次文件读的模式切换是单体的 2 倍.
3. 把 **modular 当 microkernel** → 错; modular 全部模块仍在**内核态同一地址空间**, 没有故障隔离.
4. 认为**所有指令都能在用户态执行** → 错; 只有子集, 特权指令触发异常.
5. 把**中断当异常** (或反之) → 错; 中断异步外部、返回下一条; 异常同步内部、fault 重试同一条.
6. 认为**系统调用是普通函数调用** → 错; 它要跨特权级、换栈、传号、校验参数, 贵 $10^2$–$10^3$ 倍.
7. 认为一次 syscall **必然**伴随 context switch → 错; 通常只有 2 次 mode switch, 0 次 context switch.
8. 认为 **shell 属于内核** → 错; 它在用户态, 靠系统调用请内核做事.
9. 认为**异常处理完都执行下一条** → 错; fault 类 (缺页、保护错、TLB miss) 重试**同一条**.
10. 认为「有了双模式就一定安全」→ 错; 还需 MMU 做地址隔离、trap 入口唯一, 否则可跳进内核中段或读别人内存.
11. 认为**微内核没有内核** → 错; 它仍有最小内核 (IPC、调度、地址空间), 只是把其他功能搬走.
12. 认为**分层一定优于单体** → 错; 分层多付 $2kc$ 延迟, 且调用图受限; 它换来的是可调试性.
13. 把 **fragmentation 当内存管理技术** (2023 Q1(c)) → 错; 它是分页/分段带来的**现象/问题**, 不是技术.
14. 把 **mechanism 与 policy 反着答** → 错; 机制答 how/能不能, 策略答 which/选哪个.

---

## 4. 真题接口

### 4.1 映射表

| 年份 / 题 | 问什么 | 本手册 |
|---|---|---|
| 2023 Q1(b) | 用户程序非法访存并终止: 哪句对 → **D** (内核在 CPU/硬件支持下处理) | §2.3, §2.7「2023 Q1(b)」条 (逐项驳 A/B/C) |
| 2023 Q1(c) | 哪个**不是**内存管理技术 → **D. Fragmentation** | §3.3 第 13 条; 概念上属「技术 vs 现象」, 不是机制 vs 策略 |
| 2021 Q1(2) | OS 并发五陈述, 哪条 **INCORRECT** → **B/C/D/E** (A「单核也要锁」为真) | **概念背景**: §2.1 的「OS 自身是并发程序」+ §3.2 第 9 条; 主题详解在 Lec08 |
| 2021 Q1(4) | 用 TLB miss 次数当定时器可行否 → **不可行** | §2.6「混杂点」; 答法: 定时器必须是**独立于被监管者行为**的时钟源 |
| 2026 Q1 T/F 常见点 | OS=内核? microkernel 更快? modular=microkernel? 用户态全指令? 中断=异常? syscall=函数调用? | §0.4, §3.2, §3.3 |
| Lec05 接口 | trap/return-from-trap、mode vs context switch 的**细节** | 本手册只到概念层 (§2.4), 不重复 Lec05 |

> **口径说明**: 2023 Q1(b)(c) 是**单选** (题面写明 each has ONLY ONE correct answer), 故答题时**选一个最对的**, 不要多选; 2021 Q1 的每问则可能**多选** (题面写明 one or more, 必须找出全部).

### 4.2 3 分钟答题模板

**模板 1: 「X 是什么 / 为什么需要 X」**

1. **一句定义** (把主语限定为「程序 / 机制 / 策略」, 不要写「一个软件」这种空话).
2. **两个角色**: 资源管理器 (管什么、怎么裁决) + 接口/抽象 (给谁用什么 API).
3. **边界**: 谁在用户态、谁在内核态; 需要什么**硬件支持** (mode bit / MMU / 定时器 / `syscall` 指令).
4. **代价**: 一句量级 (模式切换 $\sim\mu$s, 比函数调用贵 $10^2$–$10^3$ 倍).
5. **失效**: 去掉它会怎样 (反例) — 这一句最拿分.

**模板 2: 比较两种架构**

1. 先答**特权边界**: 组件在**内核态**还是**用户态** (这是第一判据).
2. 再答**调用约束**: 组件之间是**直接函数调用**还是**消息传递**, 是否只能相邻层.
3. 然后给**代价与收益**: 性能 (切换次数 / 层数)、隔离 (故障域)、可扩展 (能否动态加)、实现复杂度.
4. 最后一句**具体数字**: 单体 2 次切换 vs 微内核 4 次; 分层 $\ge2kc$; modular 省下未用模块的常驻内存.

**模板 3: T/F 判断**

1. 先写 **True/False**, 再写一句**机制/反例**, 理由里必须出现术语 (trap / MMU / privilege / IPC).
2. 常见「半对」陷阱: 「microkernel 更可靠」→ 真; 「microkernel 更快」→ 假. 拆开判, 不要整句判.

**模板 4: 数 mode switch / context switch**

1. **标出跨边界的点**: 每条 syscall 记 1 次「进入」+ 1 次「返回」; 普通库调用与纯计算记 0.
2. **判阻塞**: 若 syscall 不阻塞 (如 `getpid`), 记 0 次 context switch; 若阻塞等待 I/O 且调度器换人, 再 +1.
3. **判退出路径**: `exit`/`exit_group` 本身也是 syscall; `printf` 的缓冲可能在退出时才冲洗 (再加 1 次 `write`).
4. **写口径**: 「是否计入退出、是否计入 `printf` 冲洗」必须先声明, 否则同一程序能数出 2 或 3.

### 4.3 英文答题句式

1. *An operating system is a program that controls the execution of application programs; it acts both as a resource manager that arbitrates conflicting requests for CPU, memory, disk and files, and as an interface that hides the hardware behind a set of APIs.*
2. *The kernel is only the privileged, always-resident core of the operating system; the shell and utility libraries run in user mode and reach the hardware only through system calls.*
3. *A system call is the only controlled entry into the kernel: the application executes a special trap instruction, the hardware raises the privilege level and transfers control to a fixed entry point, and the kernel validates every argument before performing the service.*
4. *A system call differs from an ordinary function call in that it crosses the user/kernel boundary, switches to a kernel stack, passes a call number and arguments by a fixed ABI, and reports failure with a negative error code that the wrapper converts into `-1` with `errno` set.*
5. *A mechanism answers how a service is implemented, whereas a policy answers which option is chosen among those the mechanism offers; for example, the timer interrupt is a mechanism, while the length of the time slice is a policy.*
6. *In a monolithic kernel all components share one privileged address space and call each other directly, which is fast but gives no fault isolation; in a microkernel most services are user-space servers that communicate by messages, which is more reliable and extensible but slower because every message must be relayed by the kernel.*
7. *A modular kernel keeps all modules in kernel mode but gives each a well-defined, protected interface and allows modules to be loaded dynamically, so it approaches the speed of a monolithic kernel while being more extensible.*
8. *An interrupt is asynchronous and external and resumes at the next instruction, whereas an exception is synchronous and caused by the current instruction; a fault such as a page fault therefore re-executes the same instruction after it has been handled.*
