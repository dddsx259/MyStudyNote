# Lec04 进程抽象 (process abstraction) — 考场手册

- **来源**: `Lec/Lec04 process abstraction/Lec04 process abstraction.pdf` (33 页; p.20–22 三道 `fork` 计数题, p.26–27 挂起状态图)
- **对齐 OSTEP**: Ch.4 *Abstraction: The Process* (抽象 / 状态 / PCB); Ch.5 *Interlude: Process API* (`fork` / `exec` / `wait`)
- **对应真题**: 2023 Q1(e) (fork 后父子变量与虚拟地址); 2021 Q1(1) (何时必然触发上下文切换 (context switch)); PS1 Q3 (fork/exec/wait/zombie); Tut2 quiz Q1–Q3; PA1 (`3230yash` shell)
- **一句话**: OS 用 **PCB + 状态机** 代表一个运行中的程序; `fork` 造副本, `exec` 换映像, `wait` 收尸, 信号负责异步通知.

---

## 0. 一页速览

### 0.1 概念链

程序 (program) 被加载执行 → **进程 (process) = 地址空间 + 寄存器上下文 + 占用资源 + 状态** → 装进 **进程控制块 (PCB)** → **进程表**按 PID 查、**就绪/阻塞链表 (ready/blocked list)** 按状态取 → 生命周期走 **new → ready → running → blocked/terminated** → 操作为 **`fork` (复制) / `exec` (替换) / `exit` (终止) / `wait` (回收) / `signal` (通知) / `suspend` (停用)**.

### 0.2 必背清单

1. **程序是静态的, 进程是动态的**: 同一份 `a.out` 跑 $n$ 次得到 $n$ 个独立进程 (PID、地址空间、PCB 都不同).
2. 进程抽象必须保存四类信息: **内存 (地址空间) / 执行状态 (寄存器) / 占用资源 / 代码与数据**; 少一类就有反例.
3. 五状态六条边; **`blocked` 不能直接到 `running`**, 必须先经 `ready`; **`blocked → ready` 只由事件完成触发**, 不由调度器触发.
4. **`fork` 复制地址空间**: 父子**虚拟地址相同**, 变量是**各自的副本**; 返回值三分: 子 `0` / 父 `子 PID` / 失败 `-1`.
5. $n$ 次**无条件** `fork` 得 $2^n$ 个进程; 有 `if` 过滤时**先画进程树, 再数落在同一语句上的进程**, 不能无脑套 $2^n$.
6. **`exec` 替换当前映像, 不新建进程**: PID 不变, **成功不返回**; 旧代码/数据/栈/PC 全换, 自定义信号处理程序 (signal handler) 重置为 default.
7. `exit` 后父进程未 `wait` → **僵尸 (zombie)**, PCB 仍留在进程表; 父先死而子还活 → **孤儿 (orphan)**, 由 `init`/`systemd` 收养.
8. **信号 (signal) 是软件中断**: 同步 (如 `SIGSEGV`) 与异步 (如 `kill`) 两类; 处置有 default / ignore / catch / mask; **`SIGKILL` 与 `SIGSTOP` 不可捕获、阻塞或忽略**.
9. **挂起 (suspend) 由外部触发**, 进程暂不参与调度; `suspended-blocked` 的事件完成后只能到 `suspended-ready`, 不能直接到 `ready`.
10. **`fork` 之后谁先跑不确定**: 题目只问个数/关系, 不问输出顺序; 要定序就用 `wait`.

### 0.3 公式 / 数值 / 口径

$$
\texttt{fork()}=
\begin{cases}
0, & \text{在子进程中返回},\\
\text{子进程的 PID}>0, & \text{在父进程中返回},\\
-1, & \text{失败 (不创建子进程)}.
\end{cases}
\qquad
N_n=2^{\,n}\ \text{(n 次无条件 fork)}
$$

- **PID 口径**: PID 从 $1$ 开始分配, 所以 $0$ 可以安全地当「你是子进程」的哨兵; 父进程拿到的正数正好用来 `wait`/`kill`.
- **地址口径**: `printf("%p", &a)` 打的是**虚拟地址**; `fork` 不改变虚拟地址布局, 故父子 `&a` 相同, 但写时复制后物理页不同.
- **`exec` 口径**: 成功**不返回**, 失败返回 $-1$ 并设 `errno`; `argv` 必须以 `NULL` 结尾.
- **`wait` 口径**: 返回结束子进程的 PID; 无子进程返回 $-1$ 并设 `ECHILD`; `status` 不是退出码, 要 `WEXITSTATUS(status)`.
- **信号编号**: `SIGINT` $=2$ (Ctrl-C), `SIGCHLD` $=17$ (子进程结束/被终止), `SIGKILL` $=9$, `SIGSTOP` $=19$ (Linux).
- **并发口径**: 任一时刻每个进程恰在一个状态; `running` 进程数 $\le$ 核数 (双核最多 $2$ 个).

### 0.4 3 秒判断题

| 看到 | 就答 |
|---|---|
| 「程序 vs 进程」 | 静态 vs 动态; 一份程序可对应多个进程 |
| 「`fork` 返回 `0`」 | 当前在**子进程**里 |
| 「`fork` 后父子 `&a`」 | **虚拟地址相同** |
| 「`fork` 后父改 `a`, 子看到?」 | 子看到**原值**, 副本独立 |
| 「父子谁先打印」 | **不确定**, 由调度器决定 |
| 「`exec` 成功后的下一句」 | **不执行** (映像已被替换) |
| 「子退出, 父不 `wait`」 | **zombie**, PCB 还在进程表 |
| 「父先死, 子还活」 | **orphan**, 被 `init` 收养 |
| 「`blocked` 能直接 `running` 吗」 | **不能**, 必经 `ready` |
| 「`SIGKILL` 能 catch 吗」 | **不能** (也不可 mask/ignore) |
| 「`suspended-blocked` 事件完成」 | 变 **`suspended-ready`**, 不是 `ready` |
| 「信号到达一定杀进程吗」 | 不一定: 可 catch/ignore/mask (除 KILL/STOP) |

---

## 1. 术语表 (中英)

| 中文 | English (缩写) | 一句话定义 | 易混 / 注意 |
|---|---|---|---|
| 进程 | process | 执行中的程序实例, 拥有地址空间、寄存器上下文、资源与状态 | 动态; 与程序是一对多 |
| 程序 | program | 磁盘上的指令与数据, 静态且「无生命」 | 无生命周期; 一份程序可跑多个进程 |
| 地址空间 | address space | 进程看到的一段内存地址范围, 由若干区域组成 | 虚拟地址可相同, 物理页不同 |
| 代码段 | text segment | 存放处理器执行的机器指令 | 通常只读; 写它会段错误 |
| 数据段 | data segment | 存放全局变量与静态变量 | 未初始化部分在 BSS, 同归 data |
| 堆 | heap | 动态分配 (`malloc`) 的内存区 | 向高地址生长; 与栈之间可有大片未映射区 |
| 栈 | stack | 存放局部变量、函数参数、返回地址 | 向低地址生长; 每线程一个栈 (Lec07) |
| 新建状态 | new | 进程刚被创建, 尚未就绪 | 分配完内存与 PCB 后才 → `ready` |
| 就绪状态 | ready | 可运行, 只差一颗 CPU | 在 ready 队列; 调度器只能选它 |
| 运行状态 | running | 正在处理器上执行 | 单核至多 $1$ 个; 总数 $\le$ 核数 |
| 阻塞状态 | blocked | 等某事件 (I/O、通信) 才能继续 | 事件完成 → `ready`, 不能 → `running` |
| 终止状态 | terminated | 执行完但尚未被清理 | 即 zombie; 保留退出码供父读取 |
| 进程控制块 | process control block (PCB) | 装一个进程全部管理信息的数据结构 | 每进程恰一个; Linux 为 `task_struct` |
| 进程表 | process table | 按 PID 找 PCB 的表 | Linux 用哈希表; zombie 仍在表里 |
| 就绪/阻塞链表 | ready list / blocked list | 按状态把 PCB 串起来的队列 | 存引用; `Current` 指针**每核一个** |
| 进程树 | process tree | 父子派生关系形成的树 | `pstree` 画的是它, 不是调度顺序 |
| 父/子进程 | parent / child process | 派生者 / 被派生者 | 父死子存 → 子成为 orphan |
| `fork` | fork | 复制调用者, 造出一个新进程 | 调用一次返回两次; 返回值三分 |
| `exec` | exec (`execve`/`execvp`/…) | 用新程序映像替换当前映像 | 不新建进程; 成功不返回 |
| `wait` | wait / waitpid | 等子进程结束并回收其 PCB | 返回 PID; 无子进程 → `-1`/`ECHILD` |
| `exit` | exit / return from `main` | 自愿终止并把退出码交给父进程 | 不会立刻销毁 PCB |
| 僵尸进程 | zombie | 已退出但父进程尚未 `wait`, PCB 还留着 | `ps` 的 STAT 列是 `Z`; 不是 blocked |
| 孤儿进程 | orphan | 父进程已死, 自己还活着 | 被 `init`/`systemd` (PID 1) 收养 |
| 信号 | signal | 通知进程某事件已发生的软件中断 | 同步 (`SIGSEGV`) / 异步 (`kill`) |
| 信号处理程序 | signal handler | 进程为某信号登记的捕获函数 | `exec` 后自定义 handler 重置为 default |
| 挂起 | suspend | 由外部让进程暂不参与调度 | 与 blocked 不互斥; 必须由另一进程 resume |
| 写时复制 | copy-on-write (COW) | `fork` 后先共享只读页, 首次写才复制 | 虚拟地址同; 物理页最终分离 |
| 进程标识号 | process ID (PID) | 进程的唯一编号 | 从 $1$ 起; $0$ 是 `fork` 给子进程的哨兵 |

---

## 2. 机制详解

### 2.1 进程抽象要保存什么: 地址空间 / 寄存器 / 资源

- **要解决的问题 (Crux)**: 进程被切走再恢复后, 要表现得像从未被打断; OS 最少必须替它记住什么?
- **四类信息**:
  - **内存 (Memory)**: 地址空间 (text / data / heap / stack) 与页表基址; 进程只能访问自己的地址空间.
  - **执行状态 (Execution state)**: 程序计数器 (PC)、栈指针 (SP)、通用寄存器、状态字, 以及当前进程状态.
  - **占用资源 (Resources in use)**: 打开的文件描述符、I/O 设备、持有的锁、信号处置、凭证 (credentials).
  - **代码与数据 (Program code / Data)**: 映像本身; 没有它连「恢复」都无从谈起.
- **步骤**: 创建时分配内存与 PCB → 初始化 PCB (唯一 PID、父 PID、PC/SP) → 置 `ready` 入队; 切换时把活寄存器**快照**进 PCB, 恢复时反向写回.
- **代价与失效**: 少存寄存器 → 恢复后读到别人的值; 少存内存 → 变量回到旧值; 少存资源 → fd 丢或锁丢; 任一都是可构造的反例.
- **边界**: 地址空间「已定义」不等于「已映射」; `malloc(1<<30)` 成功只表示保留了地址范围, 真正访问才可能缺页.

### 2.2 状态与合法转换

- **要解决的问题 (Crux)**: 用哪几个离散状态概括进程的一生, 哪些转移合法、由什么触发?
- **步骤 (六条合法边)**:

| 边 | 触发条件 |
|---|---|
| `new → ready` | 进程与其数据结构**分配完毕** |
| `ready → running` | 被**调度 (dispatched)** 到 CPU |
| `running → ready` | OS 决定切走 (时间片用完/被抢占) |
| `running → blocked` | 进程**等资源或事件** (如 I/O) |
| `blocked → ready` | **等待的事件发生** (I/O 或事件完成) |
| `running → terminated` | 执行**完成** |

- **关键约束**: `blocked → running` **非法**; `blocked → ready` **只由事件触发**, 不是调度器「选它」; 任一时刻每个进程恰在一个状态, `running` 数 $\le$ 核数.
- **为什么必须这样设计**: 若 `blocked → running` 合法, 事件完成就绕过了调度器 (不公平), 单核上还可能出现两个 `running`; 队列实现也要多判断「CPU 空不空」.
- **代价与失效**: `terminated` 不立刻销毁, 是为了让父进程读**返回码**; 这也直接产生 §2.6 的 zombie.
- **边界**: 状态图不规定「谁先跑」; `ready` 队列里谁被选由调度策略决定 (Lec06).

### 2.3 PCB 与进程表 / 链表

- **要解决的问题 (Crux)**: 系统里有很多进程, 怎样**按 PID 查**、又怎样**按状态取下一个可跑的**?
- **PCB 典型字段**: PID、状态、PC、寄存器上下文、调度信息 (优先级/队列指针)、凭证、内存管理信息 (页表基址)、记账信息、父/子指针、fd 表.
- **两种索引**:
  - **进程表 (process table)**: 存指向 PCB 的指针, 按 PID 查 (Linux 用哈希表); 进程**完全终止**才移除.
  - **链表**: `ready list` + `blocked list` 按状态组织, `Current` 指向正在跑的 PCB 且**每核一份**.
- **步骤**: `fork` 时分配并初始化 PCB → 挂入进程表 → 置 `ready` 挂入 ready 链表; `exit` 后仍留表 (zombie), `wait` 后才移除并释放全部资源.
- **代价与失效**: 只从进程表删而仍在链表 → 调度器取到已释放 PCB (use-after-free); 只从链表删而仍在表 → `kill(pid)` 找得到却永不调度; 两者都是 bug.
- **边界**: PCB 很大 (Linux `task_struct` 约 800 行), 所以 `fork` 比 `pthread_create` 贵; 线程共享地址空间, 只多栈与少量寄存器 (Lec07).

### 2.4 `fork` 语义与三道计数题

- **要解决的问题 (Crux)**: 一次系统调用怎样造出「另一个自己」, 父子又怎样区分身份?
- **步骤**:
  1. 复制调用者的 PCB, 分配**新 PID**, 子进程 PPID = 父 PID;
  2. **复制地址空间** (现代系统用 COW: 先共享只读页, 写时再复制);
  3. 复制打开的文件描述符表 (指向同一 open file description)、信号处置、凭证;
  4. 父子都从 `fork` 的**返回处**继续执行同一段代码 (不是从 `main` 重来);
  5. 返回值三分: 子 `0` / 父 `子 PID` / 失败 `-1`.
- **三条铁律**: 复制地址空间; **父子虚拟地址相同**; **变量副本独立**; 外加「谁先跑不确定」.
- **代价与失效**: 页表复制 + COW 写故障; 失败返回 `-1` (`EAGAIN`/`ENOMEM`), 此时**没有**子进程; 父不 `wait` → zombie.
- **边界**: 子进程的未决 (pending) 信号集被清空, 但信号处置继承; fd 共享同一打开文件描述 (open file description), 文件偏移也共享.

**Q1 (slides p.20): 会打印几个 `X`?**

```c
int c = 100;                 /* 全局变量, 在 data 段 */
int main() {
    pid_t pid = fork();      /* 1 次 fork -> 2 个进程 */
    if (c == 100) printf("X\n");
    return 0;
}
```

```text
P0 (c=100)
└─ fork ─┬─ 父 (pid>0): c=100 → X
         └─ 子 (pid=0): c=100 → X
```

- **答案: 2 个 X, 共 2 个进程**. 陷阱: 判断的是 `c` 而不是 `pid`, 父子都满足 `c == 100`; 子进程拿到的是 `c` 的副本.
- **谁先跑不确定**: 两个 X 的先后由调度器决定, 题目只问个数.

**Q2 (slides p.21): 会打印几个 `X` 和几个 `Y`?**

```c
pid_t pid = fork();          /* 2 个进程 */
if (pid == 0) printf("X\n"); /* 只有子进程进入 */
printf("Y\n");               /* 在 if 之外, 父子都执行 */
```

```text
P0
└─ fork ─┬─ 父 (pid>0): Y
         └─ 子 (pid=0): X, Y
```

- **答案: 1 个 X, 2 个 Y, 共 2 个进程**. 父进程的 `pid` 是正数, 不进 `if`; `Y` 在分支外, 两边都打.
- **谁先跑不确定**: 1 个 X 与 2 个 Y 的相对次序不确定, 可能交错.

**Q3 (slides p.22): 加 `execvp` 之后?**

```c
pid_t pid = fork();
if (pid == 0) {
    printf("X\n");
    char *args[] = {"ls", "-l", NULL};
    execvp("ls", args);      /* 成功: 不返回 */
}
printf("Y\n");               /* 父进程执行; 子进程已被替换 */
```

```text
P0
└─ fork ─┬─ 父: Y
         └─ 子: X → execvp("ls") ⇒ 映像被替换, 不再回到本程序 (无 Y)
```

- **答案: 1 个 X, 1 个 Y, 进程总数仍是 2** (`exec` 不新建进程). `ls -l` 自己的输出不计入 X/Y.
- **谁先跑不确定**: 父的 `Y` 与子的 `X`、`ls` 输出都可能交错.
- **反例**: 若 `execvp` 失败 (如 `args` 没有 `NULL` 结尾), 子进程继续往下执行 → 变成 **1X 2Y**; 生产代码必须在 `exec` 后 `perror` + `exit`.

> **通法**: ① 画树, 每遇到一条 `fork` 让「会执行到它」的进程各分裂一次; ② 标出 `if` 条件, 只有进入分支的进程才翻倍; ③ 对每个 `printf` 数「有多少进程会执行到这条语句」; ④ 顺序一律写「不确定」.

### 2.5 `exec`: 替换映像, 不新建进程

- **要解决的问题 (Crux)**: 怎样在**不换 PID** 的前提下, 把另一个程序装进当前进程?
- **步骤**:
  1. 内核读取并校验新 ELF (路径查找、权限、格式);
  2. **释放旧用户地址空间** (text / data / heap / stack);
  3. 按新 ELF 建立新映射, 把 `argv`/`env` 复制到新栈;
  4. 设 **PC = 新程序入口**, **SP = 新栈顶**;
  5. 把设过**自定义 handler** 的信号处置重置为 default;
  6. 返回用户态, 从新程序入口 (`_start`, 再到 `main`) 开始执行.
- **保留**: PID、PPID、打开的文件描述符 (除非 `FD_CLOEXEC`)、凭证、信号屏蔽字 (mask)、`ignore` 设置.
- **重置**: 旧代码/数据/堆/栈、PC/SP、自定义信号 handler.
- **代价与失效**: 成功**不返回**, 所以 `exec` 之后的语句只在失败时执行; 失败返回 $-1$ 并设 `errno` (`ENOENT`/`EACCES`/`ENOEXEC`); `argv` 缺 `NULL` 结尾会读越界.
- **边界**: `exec` 不创建新进程; `fork` + `exec` + 父 `wait` 是 shell 的标准姿势; Windows `CreateProcess()` 近似于 `fork + exec`.

### 2.6 `wait` / `exit` 与僵尸 / 孤儿

- **要解决的问题 (Crux)**: 子进程的退出状态交给谁, PCB 什么时候才能真的删除?
- **步骤**:
  1. 子进程 `exit(status)` 或从 `main` 返回 → 释放地址空间、fd 等, 但**保留 PCB** (状态 `terminated`、退出码、资源用量);
  2. 父进程调用 `wait`/`waitpid` 读取 `status`;
  3. 内核把该 PCB 从进程表移除, 回收 PID 与全部资源.
- **僵尸的必然性**: 若退出即销毁 PCB, 父进程的 `wait` 就无从取得退出状态; OS 又无法预知父何时 `wait`, 所以只能保留到父调用为止. 这段「已死但未收尸」就是 **zombie**.
- **孤儿**: 父进程先死, 子进程还活着 → 被 `init`/`systemd` (PID 1) **收养**, 之后正常退出并被回收; 通常不是问题.
- **代价与失效**: 父永不 `wait` → 僵尸永久占 PCB 与 PID, 大量僵尸会耗尽进程表; 对策是 `SIGCHLD` + `waitpid(-1, …, WNOHANG)`.
- **边界**: `wait` 返回**任意一个**已结束子进程; 多个子进程要用 `waitpid` 指定; `status` 用 `WIFEXITED`/`WEXITSTATUS`/`WIFSIGNALED`/`WTERMSIG` 解码; 无子进程 → `-1`/`ECHILD`.

### 2.7 信号: 发送 / 处理 / 默认动作

- **要解决的问题 (Crux)**: 进程之间 (以及内核 → 进程) 怎样**异步**通知「某事件发生了」?
- **步骤**:
  1. **产生**: 同步信号由当前指令触发 (非法访存 → `SIGSEGV`, 除零 → `SIGFPE`); 异步信号由外部事件产生 (`kill`, 定时器, 终端 Ctrl-C → `SIGINT`); 内核也会发 (`SIGCHLD`).
  2. **未决 (pending)**: 信号记在目标进程的未决集合里.
  3. **递送**: 进程从内核态返回用户态时检查并递送.
  4. **处置**: default / ignore / catch / mask 四选一.
- **四种处置**:

| 处置 | 信号到达时 | 之后还会递送吗 |
|---|---|---|
| default | 执行默认动作 (终止 / 终止+core / 停止 / 忽略) | 不会 |
| ignore | 直接丢弃 | 不会 |
| catch | 跳去执行 handler, 返回后继续原指令流 | 不会 (该次已处理) |
| mask | **暂不递送**, 保持未决 | **会**, 解除 mask 后补送 |

- **代价与失效**: handler 异步运行且只能用 async-signal-safe 函数; 处理信号要进内核 (**mode switch**), 但**不一定**换进程 (context switch); `SIGKILL`/`SIGSTOP` 不可捕获/阻塞/忽略; **mask 是延迟不是丢弃**.
- **边界**: `fork` 后子进程继承处置但不继承 pending; `exec` 后自定义 handler 重置为 default, 而 `ignore` 与 `mask` 保留.

### 2.8 挂起 (suspend)

- **要解决的问题 (Crux)**: 内存紧张或用户要求时, 怎样让进程「先别跑」又不丢已保存的状态?
- **步骤**: 外部触发 (用户 Ctrl-Z、父进程请求、OS 为腾内存换出) → 从 `ready`/`blocked` 移到 **`suspended-ready`/`suspended-blocked`** → 不参与调度, 必要时换出到磁盘 → 由**另一个进程**恢复 (resume) 回 `ready`/`blocked`.
- **七状态图新增的边**:

| 边 | 含义 |
|---|---|
| `running → suspended-ready` | 正在跑的进程被直接挂起 |
| `ready → suspended-ready` | 就绪进程被挂起 |
| `blocked → suspended-blocked` | 阻塞进程被挂起 (最常见: 换出) |
| `suspended-ready → ready` | resume, 恢复成普通就绪 |
| `suspended-blocked → blocked` | resume, 恢复成普通阻塞 |
| `suspended-blocked → suspended-ready` | 它等的事件完成, 但仍在挂起集合 |

- **代价与失效**: 换出/换入是磁盘 I/O; `suspended-blocked` 事件完成后**不能**直接到 `ready`, 必须先 resume, 否则「挂起」会被事件完成意外清除.
- **边界**: `blocked` 由**进程内部**的等待触发, `suspend` 由**外部**强加; 两者不互斥, 可同时是 blocked 且 suspended.

---

## 3. 考点与辨析

### 3.1 考点清单

| 考点 | 题型 | 概率 | 答题落点 |
|---|---|---|---|
| 进程 vs 程序, 进程的四种定义 | 选择/简答 | 高 | 「执行中的程序实例」; 一对多 |
| 抽象要保存的四类信息 | 简答 | 中高 | 内存/寄存器/资源/代码数据, 各举反例 |
| 地址空间四段 | 选择/简答 | 中 | text/data/heap/stack; 栈向低地址长 |
| 五状态六条边 | 画图/选择 | **高** | `blocked → running` 非法; 事件触发 `→ ready` |
| PCB 字段与进程表/链表 | 简答 | 中高 | 按 PID 查 vs 按状态取; `Current` 每核 |
| `fork` 返回值与副本独立 | 选择/代码 | **高** | 子 `0`/父 PID/失败 `-1`; 虚拟地址同 |
| `fork` 计数/输出 | 选择/填空 | **高** | 画树数语句; 2X / 1X2Y / 1X1Y |
| `exec` 语义 | 选择/简答 | **高** | 替换映像, 不新建, 成功不返回 |
| zombie / orphan | 简答 | 高 | 未 `wait` vs 父先死; `ps` 的 `Z` |
| signal 处置与例外 | 选择/简答 | 中高 | default/ignore/catch/mask; KILL/STOP 例外 |
| 挂起七状态图 | 画图/选择 | 中 | suspended-blocked 只能 → suspended-ready |
| mode switch vs context switch | 选择/简答 | 中高 | 进内核 ≠ 换进程 (Lec05) |

### 3.2 讲内辨析

1. **进程 vs 程序 vs 线程**: 程序是磁盘上的静态指令与数据; 进程是它的一个运行实例, 有独立地址空间与 PCB; 线程是进程内的执行流, 共享地址空间, 只独占栈与寄存器 (Lec07). 一句话: 程序「是什么」, 进程「跑起来的那一次」, 线程「进程里的一条执行流」.
2. **`fork` vs `exec`**: `fork` **造新进程** (复制地址空间, 进程数 $+1$); `exec` **换映像** (不造进程, 进程数不变). `fork` 返回两次, `exec` 成功不返回. shell 用 `fork` 出子进程, 子进程 `exec` 目标程序, 父进程 `wait`.
3. **`wait` vs `exit`**: `exit` 由**子进程**调用, 结束自己并交出退出码; `wait` 由**父进程**调用, 等子进程结束并收尸. 只有 `exit` 没有 `wait` → zombie; 只有 `wait` 没有子进程 → `-1`/`ECHILD`.
4. **zombie vs orphan**: zombie 是「**子已死, 父未收尸**」, PCB 还在; orphan 是「**父已死, 子还活**」, 被 `init` 收养. 僵尸要父进程 `wait` 才消失; 孤儿通常会正常跑完并被收养者回收.
5. **blocked vs ready**: ready 只差 **CPU** (可被调度); blocked 差一个 **事件** (I/O 完成、信号、通信). blocked 的事件发生后只能进 ready, 不能直接 running. 记忆: ready 是「排队等 CPU」, blocked 是「排队等事件」.
6. **signal vs 系统调用**: 系统调用是进程**主动**请求内核服务 (`fork`/`open`/`read`), 同步返回; 信号是**别人 (或内核) 异步通知**进程, 可能打断当前指令流去跑 handler. 信号可以看作一种轻量 IPC, 但它不是「调用」, 没有返回值.
7. **模式切换 (mode switch) vs 上下文切换 (context switch)**: mode switch 只是 CPU 从用户态切到内核态 (系统调用、异常、中断都会发生), **进程可能仍是同一个**; context switch 是保存当前进程上下文并换另一个进程上 CPU. 处理信号要 mode switch, 但不一定 context switch; 2021 Q1(1) 问的是「必然 context switch」.
8. **`blocked` vs `suspended`**: blocked 是「我在等事件」(内部触发), suspended 是「别人叫我先别跑」(外部触发); suspended 进程可能已被换出内存, 必须由另一进程 resume; 两者可叠加成 `suspended-blocked`.
9. **`fork` 的「复制」vs 「共享」**: 地址空间内容复制 (COW 延迟物理复制), 但**打开文件描述**是共享的 (同一 open file description, 共享文件偏移); 所以父子写同一 fd 会互相影响文件位置, 而写同一变量不会.

### 3.3 常见错误

1. **认为 `fork` 后父进程改变量会影响子进程** → 错. 地址空间被复制, 子进程看到的是自己的副本; 父写 `a=200`, 子仍读到 `100` (命题 12.1).
2. **认为 `&a` 在父子中不同** → 错. `fork` 不改变虚拟地址布局, 父子打印的 `&a` 是**同一个虚拟地址**; 不同的只是物理页 (COW). 2023 Q1(e) 的 $v=y$ 就是这个.
3. **认为 `fork` 后谁先跑是确定的** → 错. 由调度器决定; 题目只问个数/关系. 要定序必须 `wait`.
4. **认为 `exec` 会返回** → 错. 成功时映像已被替换, 后面的代码不存在; 只有失败才返回 $-1$.
5. **忘记 `wait`, 产生僵尸** → 子进程退出后 PCB 留在进程表, `ps` 显示 `Z`; 长期运行的服务会积累僵尸.
6. **把 zombie 当成 blocked** → 错. zombie 已经**终止**, 不会再被调度; blocked 还活着, 事件完成就能回 ready.
7. **认为 signal 一定会被处理** → 错. 可以 ignore, 也可以走 default (可能直接终止); 只有设了 handler 才 catch. `SIGKILL`/`SIGSTOP` 连 catch/mask 都不行.
8. **只记 `fork` 返回 `0` 或正数, 忘了失败返回 `-1`** → 错. 失败时没有子进程, 必须检查 `rc < 0`; 否则父进程会把 $-1$ 当子 PID 去 `wait`.
9. **无脑套 $2^n$** → 错. 只有**无条件**的 $n$ 次 `fork` 才是 $2^n$; 有 `if` 过滤时按进程树数「落在同一语句上的进程」.
10. **认为 `exec` 后 PID 会变** → 错. `exec` 不新建进程, PID、PPID、fd 都保留.
11. **认为 `mask` 等于 `ignore`** → 错. mask 只是**延迟递送**, 解除后还会补送; ignore 是直接丢弃.
12. **认为 `suspended-blocked` 事件完成会变 `ready`** → 错. 只能变 `suspended-ready`, 还要 resume 才回到可调度的 `ready`.
13. **把 `wait` 的 `status` 直接当退出码** → 错. 要用 `WEXITSTATUS(status)`; 直接打印常见到 `256` 这类编码值.
14. **认为 `SIGKILL` 也能被捕获** → 错. `SIGKILL` 与 `SIGSTOP` 不可捕获、阻塞或忽略, 这是内核的最终手段.

---

## 4. 真题接口

### 4.1 映射表

| 年份 / 题 | 问什么 | 本手册 |
|---|---|---|
| 2023 Q1(e) | `fork` 后父 `a=a-5`、子 `a=a+5`, 各打印 `a, &a`; 问 $u,v$ 与 $x,y$ 的关系 | §2.4, §4.2; 答 $u=x-10$, $v=y$ |
| 2021 Q1(1) | 哪些动作在抢占/非抢占下都**必然** context switch | §2.2, §3.2 第 7 条; 阻塞系统调用、终止当前进程; 时钟/磁盘中断在非抢占下不一定 |
| PS1 Q3(a) | `fork` 后、`exec` 前: 2 个共享 + 3 个不同 | §2.4; 共享 fd 表/COW 内存; 不同 PID/返回值/地址空间 |
| PS1 Q3(b) | `execve` 之后: ≥3 被替换 + ≥2 保留 | §2.5; 替换代码/栈堆/入口; 保留 PID/fd |
| PS1 Q3(c) | 父从不 `waitpid` 的可见产物 | §2.6; zombie (`ps` 的 `Z`) |
| Tut2 quiz Q1–Q3 | 2X / 1X2Y / 1X1Y | §2.4 三道题 |
| PA1 (`3230yash`) | shell: `fork`→`exec`→`wait`, pipe, SIGINT, `/proc` watch | §2.4–§2.7 |

### 4.2 3 分钟答题模板

**模板 A: fork 计数 3 步**

1. **画树**: 从 1 个进程开始; 每遇到一条 `fork`, 让当前所有「会执行到它」的进程各分裂成父/子两支.
2. **标条件**: 只在 `if (pid == 0)`、`if (c == 100)` 之类分支里的 `fork` 才让「进入者」翻倍; 不进入的进程不分叉.
3. **数语句**: 对每个 `printf` 数有多少个进程会执行到; 末尾补一句「谁先跑不确定, 只保证个数」.

**模板 B: fork/exec/wait 时间线**

1. 父调用 `fork()`: 父得子 PID, 子得 `0`.
2. 子在 `fork` 与 `exec` 之间做重定向 (`close`/`dup2`) → `execvp`; 成功则旧代码不再执行, 失败 `perror` + `exit(1)`.
3. 父 `waitpid(child, &status, 0)`; 用 `WIFEXITED`/`WEXITSTATUS` 取退出码, 用 `WIFSIGNALED`/`WTERMSIG` 报信号.
4. 检查: 每个 `fork` 都有对应 `wait`; 不留 zombie; 不把父子输出顺序写死.

**模板 C: 信号处理 4 问**

1. **谁产生**: 同步 (当前指令触发, 如 `SIGSEGV`) 还是异步 (`kill`/定时器/终端)?
2. **怎么处置**: default / ignore / catch / mask? mask 是延迟, ignore 是丢弃.
3. **有没有例外**: 若信号是 `SIGKILL`/`SIGSTOP`, 则不可捕获、阻塞或忽略.
4. **执行上下文**: handler 在用户态异步运行, 只调 async-signal-safe 函数; 若随后 `exec`, 自定义 handler 复位为 default.

### 4.3 英文答题句式

1. *A process is a program in execution — an instance of a program running on a computer, with its own address space, register context, and set of system resources.*
2. *`fork()` creates a new process by duplicating the calling process, so the child gets a copy of the parent's address space, including its code, data, heap, and stack.*
3. *The child's virtual address of a variable is identical to the parent's, yet the two values are independent because the pages are copied on write.*
4. *`exec()` replaces the current program image with a new one; it does not create a new process, and on success it never returns.*
5. *The parent calls `wait()` or `waitpid()` to reap a terminated child, retrieve its exit status, and let the kernel free its PCB.*
6. *A zombie is a process that has terminated but whose PCB is retained because its parent has not yet called `wait()`; an orphan is a process whose parent has died and which is reparented to `init`.*
7. *If no handler is installed and the signal is not ignored or masked, the kernel performs the signal's default action, which is usually to terminate the process; `SIGKILL` and `SIGSTOP` cannot be caught, blocked, or ignored.*
8. *A ready process only lacks a CPU, whereas a blocked process is waiting for an event; a blocked process can only become ready when that event occurs, never directly running.*
9. *Suspension is imposed externally: a suspended process is not considered by the scheduler until another process resumes it, and a suspended-blocked process becomes suspended-ready — not ready — when its event completes.*
