# Lec07 线程概念 (thread concept) — 考场手册

- **来源**: `Lec/Lec07 thread concept/Lec07 thread concept.pdf` (25 页; p.6–8 线程抽象, p.9 动机, p.10–16 Pthreads, p.17–20 竞态, p.21–23 临界区与原子性) + `Lec/Lec07 thread concept/OSTEP 26 threads intro 讲义.md` (Ch.26) + `Lec/Lec07 thread concept/OSTEP 27 threads api 讲义.md` (Ch.27)
- **对齐 OSTEP**: Ch.26 *Concurrency: An Introduction* (为何并发, 共享数据, 不受控调度); Ch.27 *Interlude: Thread API* (`pthread_create` / `pthread_join` / `pthread_exit` 与 mutex 接口)
- **对应真题**: 2023 Q2 (并发判断 5 小题 × 2 分, 必须写理由; (a) 落在本讲); 2021 Q1(2) (并发陈述挑错, 判定 **BCDE** (A 对, B–E 错)); Tut3 Part I–II (`pthread` API + mutex); Mini-Lab 4 (`pthread` + race + 加锁)
- **一句话**: 线程 = 进程内**可独立调度的执行流**, 私有 PC/寄存器/栈/TCB 而**共享地址空间**; 共享 + 不受控调度 ⇒ 竞态 ⇒ 靠临界区与互斥把程序压回确定性.

---

## 0. 一页速览

### 0.1 概念链

进程 (process) > 执行流 (thread of execution) → 拆出**私有执行状态** (PC / 寄存器 / 栈 / TCB) 与**共享进程资源** (代码 / 全局 / 堆 / fd) → 多线程进程 (multithreaded process) → 共享可变数据 + 不受控调度 (uncontrolled scheduling) → 非原子 `x++` (read–modify–write) → **竞态条件 (race condition)** → **临界区 (critical section)** → **互斥 (mutual exclusion)** → 原子操作/锁 → (Lec08) mutex, CV, 信号量 → (Lec09) 死锁.

### 0.2 必背清单

1. **私有四件**: 程序计数器 (PC)、寄存器组、栈 (含内核栈)、TCB; 其余 (代码/全局/静态/堆/fd/信号处理) 全是**进程级共享**.
2. 进程 = **资源分配与保护**单位; 线程 = **调度与执行**单位.
3. 同进程线程切换**不换页表、不刷 TLB** → 比进程切换便宜, 但**不免费** (仍要存/恢复寄存器与栈指针).
4. `x++` **不是一条指令**: 编译成 read–modify–write **三条**; 任意两条之间都可能被切走.
5. 两条 3 指令序列共 $\binom{3+3}{3}=20$ 种交错, **只有 2 种**得 12 → 均匀随机时正确率仅 **10%**.
6. **单核也有竞态**: 抢占式调度 (时间片、中断、系统调用) 能在指令之间插入另一线程.
7. 竞态**三要素** (缺一不成): ①≥2 条执行流; ②并发访问同一**共享可变**对象且至少一个**写**; ③访问次序**缺乏同步**约束.
8. 互斥 = 同一时刻至多一个线程在临界区; 临界区应**尽量短** (它把程序串行化了).
9. 原子指令只保证**单条**操作不可分; 临界区可含任意多条指令 → **仅有原子指令不够**.
10. `pthread_create` 成功返回 **0**, 失败返回**错误码** (不是 $-1$, 不设 `errno`); 每个 `pthread_*` 都要查返回码.
11. 主线程 `return 0` 等价 `exit(0)`, 会杀掉**整个进程**; 必须 `join` 每条可 join 的线程, 或自己 `pthread_exit`.
12. `join` 每个句柄**只能一次**; 已 **detach** 的线程不能 join, 结束时资源自动回收.
13. Linux 里 pthread 就是 **LWP**: `fork()` $=$ `clone(SIGCHLD)`; `pthread_create()` $=$ `clone(CLONE_VM|CLONE_FILES|CLONE_SIGHAND|CLONE_THREAD|...)`; 调度器**不区分**线程与进程.
14. 线程函数**不要** `return &local;` — 返回时栈帧已销毁, join 方拿到悬空指针.

### 0.3 公式 / 数值 / 口径

**私有 vs 共享 (一张表背下来)**:

| 每线程**私有** | 进程内**共享** |
|---|---|
| PC; 寄存器组; 用户栈 + 内核栈; TCB; 线程状态/优先级; 信号掩码 (signal mask) | 代码段 (text); 全局/静态变量; 堆 (heap); 打开文件与 fd 表; 当前目录; 信号处理函数表; 页表 (即整个地址空间) |

- **返回值口径**: `pthread_create` 成功 `0`, 失败返回**正错误码** (`EAGAIN` / `ENOMEM` / `EINVAL`), **不返回 $-1$, 也不设 `errno`** → 必须 `if (rc != 0)`. `pthread_join` 同. 对比: `fork()` 失败返回 $-1$ 并设 `errno`.
- **竞态定义三要素** (全写出才给满分): ①两条或以上执行流; ②并发访问同一**共享可变**对象, 至少一个**写**; ③访问次序**无同步约束**. 反推三条消除路: 不共享 / 不并发 / 加同步.
- **交错计数**: 两线程各 $m,n$ 条指令且各自保序时, 交错数 $=\binom{m+n}{m}$; 本题 $m=n=3$ → $20$, 正确率 $2/20=10\%$.
- **终值区间**: 初值 $0$, 每线程 $N$ 次自增 → $x\in[N,\,2N]$; $N=10^7$ 时实测约 $1.92$–$1.93\times10^7$ (丢约 3.5%).
- **加速比上界**: $\text{speedup}\le\dfrac{1}{(1-p)+p/n}$, $p$ 可并行比例, $n$ 核数; $p=0.9,n=4$ → $3.08$ (不是 4).
- **量级**: 建进程 $\sim1.2$ ms, 建线程 $\sim0.15$ ms ($\times1000$ 差 $1.05$ s); 每线程默认栈常 8 MiB 量级.

### 0.4 3 秒判断题

| 看到 | 就答 |
|---|---|
| 「线程有自己的地址空间吗」 | **没有**, 共享; 私有的只是 PC/寄存器/栈/TCB |
| 「单核需要锁吗」 | **需要**, 抢占就能让两条流交错 |
| 「`x++` 是原子的吗」 | **不是**, read–modify–write 三条 |
| 「`pthread_create` 失败返回什么」 | 正**错误码**, 不是 $-1$ |
| 「`main` 里 `return 0` 会怎样」 | 终止**整个进程**, 未完成线程一起死 |
| 「join 与 detach 区别」 | join 阻塞并回收; detach 不阻塞、自动回收、不能再 join |
| 「线程切换要换页表吗」 | **不要** (同地址空间); 进程切换才要 |
| 「同进程两线程 `getpid()` 相同吗」 | **相同** (同 TGID); 区分线程用 `gettid()`/`pthread_self()` |
| 「多线程一定更快吗」 | 不一定, 受 Amdahl + 同步开销 + 栈内存限制 |
| 「有了原子指令还要锁吗」 | **要**, 临界区长度不受控 |
| 「不加锁写共享变量会 trap 吗」 | **不会**, 锁是约定, 内核不强制 |

---

## 1. 术语表 (中英)

| 中文 | English (缩写) | 一句话定义 | 易混 / 注意 |
|---|---|---|---|
| 线程 | thread | 进程内一段可独立调度的指令序列 | 是**调度/执行**单位, 不是资源单位 |
| 进程 | process | 拥有独立地址空间的资源分配与保护单位 | 传统进程 = 单线程进程 |
| 执行流 | thread of execution | 一条取指—执行的轨迹, 有自己的 PC | 一个进程可有多条 |
| 多线程进程 | multithreaded process | 进程内有多条执行流的进程 | 共享一套地址空间 |
| 线程控制块 | thread control block (TCB) | OS 保存线程上下文/状态/调度信息的数据结构 | 与 PCB 并列; 每线程一个 |
| 共享地址空间 | shared address space | 同进程线程看到同一套虚拟地址与页表 | 是「通信便宜」与「无隔离」的同一根源 |
| 私有栈 | private stack | 每线程自己的函数调用链与局部变量区 | `return &local` 的坑全在这里 |
| 寄存器上下文 | register context | 该线程的通用寄存器、SP、PC 快照 | 切换时存入 TCB |
| 并发 | concurrency | 多条执行流在**时间上重叠**, 可交错推进 | 单核即可; 不要求同时 |
| 并行 | parallelism | 多条执行流在**同一时刻真正同时**执行 | 要求多核/多处理器 |
| 竞态条件 | race condition | 结果取决于访问交错次序的现象 | 定义要写「共享可变 + 至少一个写 + 无同步」 |
| 数据竞争 | data race | 并发访问同一内存、至少一个写、无同步的具体缺陷 | 是竞态的一种**成因** (Guest02 主题) |
| 临界区 | critical section (CS) | 访问共享资源、必须互斥执行的代码块 | 不是「共享变量」本身, 是**代码区间** |
| 互斥 | mutual exclusion | 保证至多一个线程在临界区内的性质 | 用锁实现; 不是「先后顺序」 |
| 原子性 | atomicity | 一组动作要么全做、要么全不做, 无中间态 | all-or-nothing |
| 原子操作 | atomic operation | 硬件保证不可中途打断的单条操作 | 只解决单条, 不解决整段 |
| 交错 | interleaving | 把多条执行流的指令重排成一个序列 | 保各自程序序; $\binom{m+n}{m}$ 种 |
| 丢失更新 | lost update | 后写者覆盖先写者, 一次自增白做 | `x++` 竞态的典型结果 |
| 非确定性 | indeterminate | 同一程序多次运行输出不同 | 竞态的直接后果 |
| `pthread_create` | thread creation | 建立新线程并让它从入口函数开始跑 | 成功 0; 四参数; 返回错误码 |
| `pthread_exit` | thread exit | 结束**调用它的那条**线程 | 不关文件; `retval` 可被 join 取回 |
| `pthread_join` | join | 阻塞等待目标线程结束并回收其 TCB/栈 | 每句柄一次; `void **` 二级指针 |
| 分离 | detach (detached) | 标记线程结束后资源自动回收 | 分离后**不能** join |
| 互斥锁 | mutex | 提供互斥的二值锁, 有持有者 | 谁 lock 谁 unlock; Lec08 展开 |
| 上下文切换 | context switch | 保存当前执行流上下文、恢复另一条 | 线程切换不换页表, 进程切换要 |
| 轻量进程 | lightweight process (LWP) | 内核可见的、共享地址空间的调度实体 | Linux 中 pthread 即 LWP |
| `clone` | clone | Linux 创建任务并**按标志选择共享哪些资源**的系统调用 | `fork` 是它的特例 |
| 用户级线程 | user-level thread | 由库管理、内核不可见的线程 | 一条阻塞系统调用拖死全进程 |
| 内核级线程 | kernel-level thread | 由内核创建与调度的线程 | 能上多核; 创建/切换进内核 |
| 信号掩码 | signal mask | 该线程屏蔽哪些信号 | POSIX 规定**每线程独立** |

---

## 2. 机制详解

### 2.1 线程 vs 进程: 共享什么, 私有什么

- **要解决的问题 (Crux)**: 一个进程里能不能有**多个执行点**, 而又不必为每个执行点复制整套地址空间?
- **机制**: 把「执行状态」从「资源」中拆出来. 资源 (地址空间、页表、文件、fd 表) 留在**进程**; 执行状态 (PC、寄存器、栈、TCB) 每**线程**一份. 于是线程被定义为「进程内的一个实体」, 同进程线程**可并发执行**且**共享地址空间与全局信息**.
- **代价**: 共享带来零成本通信, 同时带来**无隔离** — 一个线程的野指针/段错误会毁掉整个进程; 共享可变数据必须同步.
- **边界**: 共享的只是**进程级**资源; 栈、寄存器、PC **永远私有**. 推论: 局部变量天然私有 (在各线程栈上), 全局/静态/`malloc` 出来的对象共享. 「线程各有独立栈」$\ne$「线程各有独立数据」— 2021 Q1(2) D 就错在这里.

| 维度 | 进程 (process) | 线程 (thread) |
|---|---|---|
| 是什么 | 资源分配与保护的**单位** | 调度与执行的**单位** |
| 地址空间 | 每进程一套, 互相隔离 | 同进程线程**共用一套** |
| 切换代价 | 换页表 + 刷 TLB + 换寄存器 | 只换寄存器与栈指针 |
| 创建/销毁 | 贵 (建地址空间、页表、复制父进程) | 便宜 (只建栈与 TCB) |
| 通信 | 需 IPC (管道/共享内存/消息) | 直接读写同一块内存 (所以要同步) |
| 崩溃影响 | 一般不影响别的进程 | 一线程崩 (段错误) 拖死**整个进程** |

### 2.2 为什么用多线程

- **要解决的问题 (Crux)**: 既然多进程也能并发, 为什么还要线程?
- **机制 (五条理由)**:
  1. **表达并行**: 任务天然分块 (每请求一线程、矩阵每块一线程), 代码结构与问题结构同构.
  2. **创建/终止便宜**: 省掉地址空间与页表的建立; 量级 $\sim0.15$ ms vs $\sim1.2$ ms.
  3. **一个线程阻塞不拖死全进程**: 阻塞式系统调用 (如 `read` 等磁盘) 只阻塞发起者, 其他线程继续跑.
  4. **用上多核**: 同一进程的多条线程可各占一核, 拿到单线程拿不到的并行度.
  5. **切换便宜**: 地址空间不变 → 不换页表、不刷 TLB, 保存的上下文也更少.
- **代价与失效**: ①无隔离; ②同步开销, 锁把并行串行化, 还可能死锁 (Lec09); ③调试难, 交错不确定、bug 难复现; ④每线程一个栈, 线程太多吃光虚拟地址空间; ⑤线程数超过核数后调度开销可能反超收益.
- **边界**: 「多线程」$\ne$「更快」. $p=0.9,n=4$ 时加速比上界只有 $3.08$. 若任务逻辑独立、几乎不共享数据, **用进程更合适** (隔离更强、崩溃不外溢).

### 2.3 Pthread 生命周期: create → run → exit → join/detach

- **要解决的问题 (Crux)**: 线程被创建之后, 谁让它开始跑、谁负责它结束、谁回收它的栈与 TCB?
- **步骤**:
  1. **create**: `pthread_create(&tid, NULL, worker, &arg)`. 四参数 = 出参句柄 / 属性 (常 `NULL`) / 入口函数指针 / **唯一**的 `void *` 参数. 要传多个值就**打包成结构体传地址**. 成功返回 `0`.
  2. **run**: 何时真正开跑由**调度器**决定; **创建顺序 $\ne$ 运行顺序** (OSTEP 图 26.3–26.5 给出三种次序, 输出可能是 `A` 先也可能是 `B` 先).
  3. **exit**: `return NULL;` 或 `pthread_exit(NULL);` 只结束**本条**线程; **不关闭**它打开的文件 (fd 是进程级); 返回值是 `void *`, 可被 join 取回.
  4. **join**: `pthread_join(tid, &ret)` 阻塞调用者直到目标结束, 取回返回值并**回收 TCB 与栈**; 不关心返回值传 `NULL`. 每个句柄**只能 join 一次**.
  5. **detach** (替代 4): `pthread_detach(tid)` 立即分离, 线程结束时资源**自动回收**, 之后**不能再 join**.
- **完整示例骨架** (create/join + 传参 + 编译):

```c
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>

#define N 4
#define TIMES 1000000

long long counter = 0;                          /* 全局: 所有线程共享 */
pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;

typedef struct { int id; long long times; } arg_t;   /* 多值参数打包 */

void *worker(void *p) {
    arg_t *a = (arg_t *)p;
    for (long long i = 0; i < a->times; i++) {
        pthread_mutex_lock(&lock);              /* 临界区入口 (Lec08 展开) */
        counter = counter + 1;                  /* read-modify-write */
        pthread_mutex_unlock(&lock);            /* 临界区出口 */
    }
    printf("worker %d done\n", a->id);
    return NULL;                                /* 等价 pthread_exit(NULL) */
}

int main(void) {
    pthread_t t[N];
    arg_t args[N];

    for (int i = 0; i < N; i++) {               /* ① 先全部 create */
        args[i].id = i;
        args[i].times = TIMES;
        int rc = pthread_create(&t[i], NULL, worker, &args[i]);
        if (rc != 0) { fprintf(stderr, "create: %d\n", rc); exit(1); }
    }
    for (int i = 0; i < N; i++)                 /* ② 再全部 join */
        pthread_join(t[i], NULL);

    printf("counter = %lld (expect %lld)\n", counter, (long long)N * TIMES);
    return 0;                                   /* 所有线程已结束, 安全退出 */
}
```

  编译运行: `cc -Wall -pthread counter.c -o counter && ./counter`. **`-pthread` 编译与链接都要**; 漏掉常见症状是 `undefined reference to pthread_create`. 把 `lock/unlock` 两行删掉, 终值就**偏小且每次不同**.
- **代价与失效**: 忘记 join → 主线程提前 `return` / `exit`, **整个进程连同未完成线程一起消失**; 或线程结束但 TCB 不回收, 堆积成「僵尸线程」. 二次 join 是**未定义行为**. `return &local;` 是悬空指针.
- **边界**: 不是所有线程都要 join — 长驻服务 (Web worker) 可 detach; 但**并行计算**必须 join 才能汇总. `create` 后**立刻** `join` 等价于普通函数调用, 拿不到并发好处 (Tut3 明确点出「先都 create, 再都 join」).

### 2.4 竞态是怎么产生的: `x++` 的三步与两种交错

- **要解决的问题 (Crux)**: 两条线程各对 `x` 做一次 `x++`, 初值 10, 为什么终值可能是 **11** 而不是 12? 怎样保证总是 12?
- **机制**: `x++` 是 C 语句, 不是机器指令. 编译器生成**三条**:

```asm
mov  0x8049a1c, %eax    ; ① read:  把 x 从内存装入寄存器
add  $0x1, %eax         ; ② modify: 寄存器加 1
mov  %eax, 0x8049a1c    ; ③ write:  写回内存
```

- **时间线 A — 正确 (终值 12)**: T1 整段跑完, T2 才开始.

| 时刻 | Thread 1 | Thread 2 | 内存 $x$ |
|---|---|---|---|
| 0 | — | — | 10 |
| 1 | read $x\to r_1$ (得 10) | | 10 |
| 2 | $r_1 \leftarrow r_1+1$ (11) | | 10 |
| 3 | write $r_1\to x$ | | **11** |
| 4 | | read $x\to r_2$ (得 11) | 11 |
| 5 | | $r_2 \leftarrow r_2+1$ (12) | 11 |
| 6 | | write $r_2\to x$ | **12** |

- **时间线 B — 丢更新 (终值 11)**: 两次 read 都发生在任一 write 之前.

| 时刻 | Thread 1 | Thread 2 | 内存 $x$ |
|---|---|---|---|
| 0 | — | — | 10 |
| 1 | read $x\to r_1$ (得 10) | | 10 |
| 2 | | read $x\to r_2$ (得 **10**) | 10 |
| 3 | $r_1 \leftarrow r_1+1$ (11) | | 10 |
| 4 | write $r_1\to x$ | | **11** |
| 5 | | $r_2 \leftarrow r_2+1$ (11) | 11 |
| 6 | | write $r_2\to x$ | **11** ← 覆盖 11, 一次自增丢失 |

- **两种成因**: ①**多核**: 两组三条指令在两个核上真正同时跑; ②**单核**: 在指令之间发生**线程切换** (时间片到期、中断、阻塞系统调用), 切换点不可预测, 同样得 11.
- **量化**: 两线程各 3 条指令、各自保序 → 交错数 $\binom{6}{3}=20$; 只有「一条整段先行」的 2 种得 12, 其余 18 种得 11 → 均匀随机时正确率仅 $2/20=10\%$. 所以竞态不是「小概率偶发」, 在这种细粒度下**错误是常态** (OSTEP `t1.c` 两线程各 $10^7$ 次, 实测远小于 $2\times10^7$).
- **代价与失效**: 结果是**非确定性 (indeterminate)** — 不知道输出是什么, 且多次运行很可能不同; bug 难复现, 加 `printf` 就可能「修好」它.
- **边界**: 三要素缺一不成: 只读共享无竞态; 各自私有数据无竞态; 有同步 (锁/原子) 也无竞态. 但**无数据竞争也可能有逻辑竞态** (见 §3.2).

### 2.5 临界区与原子性

- **要解决的问题 (Crux)**: 怎样保证「读—改—写」这三条不被别的线程插进来?
- **机制**: 把**修改特定共享数据的代码块**标记为**临界区**, 并要求**互斥**: 同一时刻至多一个线程在内. 胜出的线程实际上「锁住」了共享数据, 其他线程等它「解锁」, 这叫**串行化访问**. 效果: 把 §2.4 的 20 种交错压成 **2 种** (T1 先 / T2 先), 两种都给出 12.
- **原子性视角**: **原子操作 (atomic operation)** = 不可中途打断, 「要么全做完, 要么一点没做」. 假想硬件有 `memory-add 0x8049a1c, $1` 一条搞定, 问题就消失. 但**仅有原子指令不够**: 临界区可能含**任意多条**指令 (链表遍历、多变量更新、分支), 硬件不可能把整段程序变成一条原子指令 → 需要「把一段代码变成互斥区」的机制, 原子指令只是**砖块** (Lec08 的 Test-and-Set / CAS).
- **两条要求**: ①同一时刻至多一个线程在临界区内; ②临界区**尽量短** (它串行化了程序, 越长越伤性能).
- **代价与失效**: 锁把并行变串行, 粒度太粗损失性能; 粒度太细/边界漏掉一行 → 仍然竞态; 加锁顺序不当 → 死锁 (Lec09); 忘记 unlock → 其他线程永久阻塞.
- **边界**: 锁是**程序员之间的约定**, 内核**不强制** — 不加锁直接写共享变量**不会**触发 trap (2021 Q1(2) E 正是此陷阱). 硬件只在你**主动**执行原子指令时提供原子性.

### 2.6 用户级 vs 内核级线程 与 LWP

- **要解决的问题 (Crux)**: 线程的创建、切换、调度, 该由**用户库**做还是由**内核**做?
- **机制 (三种模型)**:
  - **多对一 (many-to-one) / 用户级线程**: 库在用户态管理全部线程, 内核只看到**一个**进程. 切换不陷内核, 极快.
  - **一对一 (one-to-one) / 内核级线程**: 每个用户线程对应一个内核调度实体, 内核直接调度.
  - **多对多 (many-to-many)**: 复用若干 **LWP (lightweight process)**, 兼顾两者; Solaris 的经典模型.
- **对照**:

| 维度 | 用户级线程 | 内核级线程 |
|---|---|---|
| 谁管理 | 用户库 (无内核参与) | 内核 |
| 内核可见性 | 不可见, 当成一个进程 | 每个线程一个调度实体 |
| 阻塞系统调用 | **一条阻塞 → 全进程阻塞** | 只阻塞该线程 |
| 多核并行 | **不能** (内核只调度一个实体) | 能 |
| 切换代价 | 极低 (不陷内核) | 较高 (进内核) |
| 典型 | 历史库 (如旧版 green threads) | Linux NPTL, Windows |

- **LWP 口径**: 讲义 p.16 说 Linux 把每个 pthread 实现为 **LWP** — 一个「标准进程式实体」, 同应用的所有 LWP **共享**地址空间、打开文件、全局变量与堆; 因此**调度器不区分线程与进程**. 现代 Linux 用 NPTL, 实际是 **1:1** (每个 pthread 一个内核任务), 所以既「像 LWP」又「能上多核」.
- **代价与失效**: 纯用户级线程一条 `read` 阻塞就冻住整个进程, 且拿不到多核; 纯内核级线程创建/切换都要陷内核, 线程数上千时开销显著.
- **边界**: 考试问「Linux 的 pthread 是用户级还是内核级」→ 答「实现为 LWP/内核可见的 1:1, 但**共享地址空间**, 所以切换比进程便宜」; 不要答成「纯用户级」.

### 2.7 `clone` 的实现视角

- **要解决的问题 (Crux)**: Linux 内核只有 `task_struct` 和 `clone()`, 并没有「线程」这个对象类型 — 线程从哪来?
- **机制**: 线程 = **共享得更多的 task**. `clone(flags)` 用标志位决定子任务与父任务**共享哪些资源**, 于是「进程」与「线程」变成同一机制的两个端点:

```text
fork()            -> clone(SIGCHLD)                                   // 几乎什么都不共享
pthread_create()  -> clone(CLONE_VM | CLONE_FS | CLONE_FILES |
                           CLONE_SIGHAND | CLONE_THREAD |
                           CLONE_SYSVSEM | CLONE_SETTLS | ...)         // 共享一大堆
```

- **关键标志**:

| 标志 | 共享对象 | 效果 |
|---|---|---|
| `CLONE_VM` | 地址空间 (页表) | 看到同一块内存 — 线程的**必要条件** |
| `CLONE_FILES` | fd 表 | 一方 `close`, 另一方也失效 |
| `CLONE_FS` | 文件系统信息 (cwd/root) | 共享当前目录 |
| `CLONE_SIGHAND` | 信号处理函数表 | 一方改 handler, 全体生效 |
| `CLONE_THREAD` | 线程组 | 同 TGID → `getpid()` 相同, `gettid()` 不同 |
| `CLONE_SETTLS` | 线程局部存储 (TLS) | 让每线程的 TLS 指针不同 |

- **要点**: `CLONE_VM` 共享地址空间, 但**栈必须另给** — 所以 `clone` 有一个 `child_stack` 参数, 由 pthread 库 `mmap` 出每线程的栈. 这也解释了「共享一套地址空间, 却各有各的栈」.
- **代价与失效**: 共享 fd 表 → 一方 `close` 影响另一方; 共享信号处理 → 一方改 handler 全体变; 无 MM 隔离 → 野指针踩坏全进程数据.
- **边界**: `getpid()` 区分不了线程 (同 TGID), 要 `gettid()` 或 `pthread_self()`. 「进程 vs 线程」在内核里是**连续谱**, 由 flags 决定, 不是两个物种.

---

## 3. 考点与辨析

### 3.1 考点清单

| 考点 | 题型 | 概率 | 答题落点 |
|---|---|---|---|
| 线程 vs 进程: 共享/私有划分 | 选择/判断/简答 | **高** | 私有: PC/寄存器/栈/TCB; 共享: 代码/全局/堆/fd |
| 同进程线程切换是否换页表 | 判断 | **高** | 不换; 不刷 TLB, 故更便宜 |
| `x++` 拆三条 + 排出得 11 的交错 | 手算/简答 | **高** | read–modify–write; 两次 read 在 write 之前 |
| 单核是否也会竞态 | 判断 (2021 Q1(2) A) | **高** | 会, 抢占式调度即可 |
| 竞态三要素 / 如何消除 | 简答 | **高** | 共享+写+无同步; 三条消除路 |
| Pthread 生命周期与返回值 | 简答/读代码 | **高** | create 0/错误码; join 一次; detach 不 join |
| 忘记 join 的后果 | 判断 | 中高 | 主线程 `return` 杀掉整个进程 |
| 用户级 vs 内核级线程 | 简答 | 中 | 阻塞系统调用与多核两条判据 |
| `clone` 与 LWP | 简答 | 中 | flags 决定共享; 调度器不区分 |
| 临界区与原子性局限 | 简答 | 中 | 原子只保单条; 临界区可任意长 |

### 3.2 讲内辨析 (8 对)

1. **线程 vs 进程**: 进程有**独立地址空间**、是资源分配与保护单位; 线程**共享**地址空间、是调度与执行单位, 只私有 PC/寄存器/栈/TCB. 判据一句话: **同进程线程切换不换页表**.
2. **并发 vs 并行**: 并发 = 时间上**重叠**、可交错推进 (单核靠切换即可); 并行 = **同一时刻真正同时** (要多核). 单核能并发, 不能并行; 并行的程序一定并发, 反之不成立.
3. **用户级 vs 内核级线程**: 看**谁调度**和**内核可见性**. 用户级切换快但一条阻塞系统调用拖死全进程、不能上多核; 内核级反之. Linux pthread 是内核可见的 1:1 (LWP), 不是纯用户级.
4. **`join` vs `detach`**: join **阻塞**调用者、**取回返回值**、**回收** TCB/栈, 且每句柄只能一次; detach **不阻塞**、**不能取返回值**、结束时**自动回收**、之后**不能** join. 要结果用 join, 长驻 worker 用 detach.
5. **竞态 vs 数据竞争** (与 Guest02 接口): 竞态 (race condition) 是**结果**依赖交错次序的更宽概念; 数据竞争 (data race) 是「并发访问同一内存 + 至少一个写 + 无同步」这一**具体缺陷**, 是竞态最常见的**成因**; **无数据竞争仍可能有逻辑竞态** (如「先检查后使用」的 TOCTOU), 所以「工具没报 data race」$\ne$「程序正确」.
6. **锁保护的边界**: 锁保护的是**访问共享数据的那段代码 (临界区)**, 不是变量本身. 边界画小了 (漏一行读/写) → 仍竞态; 画大了 → 串行化过久; 多个相关变量 (如 `processed` 与 `remaining`) 若用**两把锁**保护, 仍可能看到不一致快照, 应用**同一把锁**. 且锁是**约定**: 不加锁的写不会被 trap.
7. **原子指令 vs 锁**: 原子指令只保证**单条**操作不可分, 适合单个计数器 (`atomic_fetch_add`); 锁保证**一段代码**互斥, 适合多步/多变量. 「有原子指令就够」错在临界区长度不受控.
8. **`pthread_exit` vs `return`**: C 中「结束本线程」效果相同; 差别在 C++ 里 `return` 会析构栈上局部对象, `pthread_exit` 不会. 而 `main` 里的 `return 0` 是第三者 — 它等价 `exit(0)`, 杀**整个进程**.

### 3.3 常见错误

1. 认为**线程各有独立地址空间** → 错. 共享; 私有的只有 PC/寄存器/栈/TCB (2021 Q1(2) D 的变体).
2. 认为**共享变量自动安全** / 「全局的读写是原子的」 → 错. 只要有一条写且无同步, 就可能竞态.
3. **忘记 join** (或 `main` 直接 `return 0`) → 主线程退出杀掉整个进程, 或线程 TCB 不回收.
4. 线程函数 **`return &local;`** → 错. 返回时栈帧销毁, join 拿到悬空指针; 应在堆上 `malloc` 或写进 `arg` 指向的共享结构.
5. 认为**单核没有竞态** → 错. 抢占式调度在指令间切换就能复现 (2021 Q1(2) A 的正确表述是「单核也要用锁」).
6. **把并发当并行** (或反之): 说「单核上两线程并行执行」→ 错, 只能并发/交错.
7. 认为 **`pthread_create` 失败返回 $-1$ 并设 `errno`** → 错, 返回**错误码**, 应 `if (rc != 0)`.
8. 认为 **`getpid()` 能区分线程** → 错, 同进程线程 `getpid()` 相同; 用 `gettid()`/`pthread_self()`.
9. **二次 join 同一句柄**, 或对已 detach 的线程 join → 未定义行为.
10. 认为**有了原子指令就没有竞态** → 错, 原子只保单条; 多步临界区仍会交错.
11. 认为**持锁期间不会被抢占/切换** → 错 (2021 Q1(2) C). 恰恰因为会被抢占, 才需要锁.
12. 认为**不加锁写共享变量会触发陷阱/被内核拦住** → 错 (2021 Q1(2) E). 锁是约定, 无强制.
13. 认为**线程切换和进程切换一样贵** → 错, 同进程切换不换页表、不刷 TLB.
14. 认为**线程越多越快** → 错, 受 Amdahl、同步开销、栈内存与调度开销限制.

---

## 4. 真题接口

### 4.1 映射表

| 年份 / 题 | 问什么 | 本手册 | 落点 |
|---|---|---|---|
| 2023 Q2(a) | 「多核上正确的并发解在单核上是否仍正确」→ **真** | §2.4, §3.3 第 5 条 | 单核只是交错更少的一种调度 |
| 2023 Q2(b)–(e) | 读者-写者 / `sem_wait` 与 `sem_post` 是否须同线程 / CV 存不存历史 / 信号量有无计数 | §3.2 第 5、6 条 (概念底座) | 主体在 Lec08; 本讲只给「共享 + 无同步」的判据 |
| 2021 Q1(2) | 5 条并发陈述挑 **INCORRECT**, 判定 **B, C, D, E** (A 为正确陈述) | §2.5 边界, §3.2 第 6 条, §3.3 第 1/5/11/12 条 | A 对 (单核也要锁); D 错在「独立栈 ⇒ 修改不可见」; E 错在「无锁写会 trap」 |
| Tut3 Part I | `create`/`join`/`self`/`exit` 原型与「先都 create 再都 join」 | §2.3, §4.2 | 假并行: create–join–create–join |
| Tut3 Part II | 丢失更新 `counter++` + mutex 保护 | §2.4, §2.5 | 无锁终值偏小且不稳定 |
| Mini-Lab 4 | 4 线程各加 $10^6$ 次, 期望 `4000000` | §2.3 示例骨架, §2.5 | `pthread` + `-pthread` + 锁边界 |
| Lab04 起始文件 | 识别 `counter++` 竞态并用 CV/semaphore 修复 | §2.4 时间线 B | 题面允许 CV 或 semaphore |

### 4.2 3 分钟答题模板

**A. pthread 程序 (5 步)**

1. **声明共享状态**: 全局/静态变量 + `pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;`; 参数用结构体打包 (不要传局部变量的地址给寿命更长的线程).
2. **写入口函数**: 签名固定 `void *worker(void *arg)`; 第一行 cast 回真实类型; 临界区内 `lock … unlock`; 结尾 `return NULL;`.
3. **先全部 create**: 循环 `pthread_create(&t[i], NULL, worker, &args[i])`, **逐个检查返回值** `!= 0`.
4. **再全部 join**: 循环 `pthread_join(t[i], NULL)` (要结果就传 `&ret`). 需要「不等」的线程改用 `pthread_detach`.
5. **收尾**: 打印/校验结果 (如 `counter == N*TIMES`); 编译 `cc -Wall -pthread`. 自检: 无 `return &local`, 无未初始化锁, 无二次 join.

**B. 竞态分析 (3 步)**

1. **找共享**: 列出被 ≥2 条线程访问的**可变**对象 (全局/静态/堆/`arg` 指向的结构). 纯局部变量与只读数据划掉.
2. **拆指令**: 把每条访问写成 read–modify–write 的原子步序列, 标出**窗口** (read 与 write 之间).
3. **排交错**: 构造一条**坏**交错 (两次 read 都在任一 write 之前) 并给出终值; 再说明加锁后只剩 2 种顺序、终值唯一. 最后写清结论: 「结果依赖调度 ⇒ 竞态条件; 修复 = 让临界区互斥」.

### 4.3 英文答题句式

1. *A thread is the unit of scheduling and execution, whereas a process is the unit of resource allocation and protection; threads of the same process share one address space but each has its own program counter, registers, and stack.*
2. *Switching between threads of the same process does not require changing the page table or flushing the TLB, which is why it is cheaper than a process switch.*
3. *The statement `x++` is not atomic: it is compiled into a load, an add, and a store, and a context switch between the load and the store lets both threads read the same old value, so one update is lost.*
4. *A race condition occurs when two or more threads access a shared mutable object concurrently, at least one of them writes, and their accesses are not synchronized, so the result depends on the interleaving.*
5. *A race condition can occur on a single core as well, because preemptive scheduling may switch threads between any two instructions.*
6. *`pthread_create` returns zero on success and an error code on failure; it does not return $-1$ and does not set `errno`, so the return value must be checked explicitly.*
7. *If the main thread returns from `main` without joining the others, the whole process is terminated and the remaining threads never complete.*
8. *A thread must not return the address of a local variable, because its stack frame is destroyed when the thread exits; the result should be allocated on the heap or written into a shared structure.*
9. *Mutual exclusion guarantees that at most one thread executes the critical section at a time, which turns an unpredictable interleaving into two possible orders with a single deterministic result.*
10. *Atomic instructions only make a single operation indivisible; since a critical section may contain many instructions, mutual exclusion still requires a lock built on top of them.*
