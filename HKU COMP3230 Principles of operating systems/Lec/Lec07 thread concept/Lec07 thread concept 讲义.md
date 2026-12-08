# Thread Abstraction & Concurrency: 线程抽象与并发 (thread abstraction and concurrency)

- **来源**: `Lec/Lec07 thread concept/Lec07 thread concept.pdf` (**25 页**, 逐页覆盖 p.1–25)
- **课程**: COMP3230B Principles of Operating Systems
- **学习成果**: ILO 2a - explain how OS manages processes/threads; ILO 2c - explain the underlying causes of concurrency issues; ILO 4 - demonstrate knowledge in applying system software and tools available in modern operating system for software development
- **必读**: OSTEP Ch.26 Concurrency: An Introduction; Ch.27 Interlude: Thread API
- **对齐阅读讲义**: `Lec/Lec07 thread concept/OSTEP 26 threads intro 讲义.md`; `Lec/Lec07 thread concept/OSTEP 27 threads api 讲义.md`
- **位置**: 第 7 讲, 紧接 Lec06 调度 (scheduling) 之后, 为 Lec08 同步 (synchronization) 与 Lec09 死锁 (deadlock) 铺路. 这是课程从「一个进程一条执行流」转向「一个进程多条执行流」的转折点.

> 承接 Lec04–Lec06: 那里一个进程只有一个程序计数器, 调度器在进程之间切换; 本讲把**执行流**从进程里独立出来, 得到**线程 (thread)**.
> 一旦同一进程内有多条执行流并发跑, 就必然出现**竞态条件 (race condition)**; 本讲只定义问题并指出方向 (临界区, 互斥, 原子操作, 硬件 + OS 支持), 具体原语留给 Lec08.
> 术语在本文内首次出现时标英文; 页码指源 PDF 页脚/页序.

---

## 0. 一页速览

| 主题 | 要点 |
|---|---|
| 执行线程 (p.6) | 进程内完成某任务的一段指令序列; 传统进程 = 单线程进程 |
| 多线程进程 (p.6) | 进程内多条执行流; 可并发执行, 共享进程地址空间与全局信息 |
| 每线程私有 (p.8) | 程序计数器, 私有寄存器组, 用户栈与内核栈, 线程控制块 (TCB) |
| 线程状态 (p.8) | new / running / ready / blocked / terminated, 与进程状态机同构 |
| 为何多线程 (p.9) | 表达并行; 创建/终止便宜; 一个线程阻塞不拖死全进程; 用多核; 切换便宜 |
| Pthreads (p.10–14) | `pthread_create` / `pthread_exit` / `pthread_join`; POSIX 只规定行为 |
| Linux 实现 (p.16) | pthread = 轻量进程 (LWP), 用 `clone()` 共享资源; 调度器不区分线程与进程 |
| 竞态 (p.18–20) | `x++` 分解为读-改-写; 交错不同 → 11 或 12; 根因是不受控调度 |
| 临界区 (p.21–22) | 修改共享数据的代码块; 互斥 = 同一时刻至多一个线程在内 |
| 原子操作 (p.23) | 不可中断; 但复杂临界区仅靠原子指令不够 |
| Crux (p.24) | 互斥与同步需要硬件和 OS 提供什么支持? |

---

## 1. 本讲在课程中的位置 (p.1–5)

### 1.1 标题与内容提纲 (p.1, p.3)

- 标题: **Thread Abstraction & Concurrency** (线程抽象与并发).
- 提纲 (p.3) 六件事: 什么是线程; 为何多线程; POSIX 线程 (Pthreads); 并发问题 (concurrency issue); 竞态条件 (race condition); 临界区 / 互斥 / 同步.
- 这份提纲就是本讲的主线: 先把**抽象**立起来 (§2), 再讲**动机** (§3), 再讲**接口** (§4), 最后暴露**问题** (§5–§8).

### 1.2 为什么在 OS 课里学并发 (p.2)

slides 的原话: 「Why are we studying this in OS class?」——「**History**」是唯一一个词的答案.

展开:

1. **OS 是最早的并发程序**. 中断处理程序、设备驱动、内核线程、多处理器调度, 都在同一个内核里并发跑; 保护共享的内核数据结构 (就绪队列, 页表, 文件表) 的需求, 直接催生了锁与条件变量.
2. 这些技术后来被**应用程序员**复用: 多线程程序流行后, 用户态也要处理同样的竞态、死锁、顺序问题.
3. 所以本课学的是**机制 (mechanism)**: 不是某一种库的用法, 而是「为什么需要, 硬件能给什么, OS 怎么封装」.

> 记住这个因果链: **内核并发 → 同步原语 → 用户态多线程复用**. 它解释了为什么 Lec08 的每一条原语都能在 Lec05 的中断/陷阱机制里找到根源.

### 1.3 学习成果 (p.4)

| ILO | 含义 | 在本讲的落点 |
|---|---|---|
| ILO 2a | explain how OS manages processes/threads | TCB, 线程状态, 每线程私有上下文 |
| ILO 2c | explain the underlying causes of concurrency issues | 不受控调度, 非原子 `x++`, 共享可变数据 |
| ILO 4 | apply system software and tools | `pthread_create/join/exit` 的可编译程序 |

### 1.4 必读 (p.5)

- OSTEP **Ch.26 Concurrency: An Introduction**: 用 `thread.c` 演示两个线程各增 1 亿次, 结果远小于 2 亿; 引出「不可控调度 + 共享数据」.
- OSTEP **Ch.27 Interlude: Thread API**: `pthread_create`, `pthread_join`, `pthread_mutex_lock`, `pthread_cond_wait` 的接口约定.

本讲只用到 Ch.26 的「竞态」直觉与 Ch.27 的**创建/等待**部分; 锁与条件变量在 Lec08 展开.

---

## 2. 什么是线程 (p.6–8)

### 2.1 定义

- **执行线程 (thread of execution)**: 在应用进程内部, 完成某个任务 (task) 的**一段指令序列 (a sequence of instructions)**.
- **传统进程**可以看成「**只有一个执行线程**的进程」. 这是理解线程的第一步: 线程不是新东西, 只是把进程里本来就有的「执行流」显式化.
- **多线程进程 (multithreaded process)**: 一个进程内有**多条执行线程**.
- **线程是进程内的一个实体 (an entity within a process)**, 同进程的多个线程:
  - **可以并发执行 (can execute concurrently)**;
  - **共享该进程的地址空间 (address space) 与其他全局信息**.

### 2.2 一句话区分「进程」与「线程」

| 维度 | 进程 (process) | 线程 (thread) |
|---|---|---|
| 是什么 | 资源分配与保护的**单位** | 调度与执行的**单位** |
| 地址空间 | 每个进程一套, 互相隔离 | 同进程线程**共用一套** |
| 切换代价 | 换页表, 刷 TLB, 换寄存器 | 只换寄存器与栈指针 (地址空间不变) |
| 崩溃影响 | 一般不影响别的进程 | 一个线程崩 (如段错误) 会拖死**整个进程** |
| 通信 | 需 IPC (管道, 共享内存, 消息) | 直接读写同一块内存 (所以需要同步) |

> 这张表是 Final 选择题的高频对照. 特别是最后两行: **共享带来方便, 也带来竞态**; **隔离带来安全, 也带来通信成本**.

### 2.3 从一段代码看「并发」 (p.7)

slides p.7 并排放了几段伪代码, 用来说明「同一组函数调用, 可以串行做, 也可以分给多条执行流做」.

**写法 A: 单线程顺序执行** (传统进程):

```c
int main(void) {
    funcA();      // 第 1 件事
    funcB();      // 第 2 件事, 必须等 A 做完
    funcC();      // 第 3 件事
    funcD();      // 第 4 件事
    return 0;
}
```

**写法 B: 两个线程分工** (slides 右侧 Thread1 / Thread2 + Join):

```c
#include <pthread.h>
#include <unistd.h>

/* 线程 1 负责 A 与 C, 之后做一次 write */
void *thread1(void *arg) {
    funcA();
    funcC();
    write(1, "T1 done\n", 8);   // 写标准输出
    return NULL;
}

/* 线程 2 负责 B 与 D, 之后做一次 read */
void *thread2(void *arg) {
    funcB();
    funcD();
    read(0, NULL, 0);          // 读标准输入 (示意)
    return NULL;
}

int main(void) {
    pthread_t t1, t2;

    pthread_create(&t1, NULL, thread1, NULL);  // 创建线程 1
    pthread_create(&t2, NULL, thread2, NULL);  // 创建线程 2

    pthread_join(t1, NULL);   // 等线程 1 结束
    pthread_join(t2, NULL);   // 等线程 2 结束

    return 0;                 // 两个线程都已结束, 进程安全退出
}
```

**slides 想说明的两点**:

1. **任务划分改变的是「谁先做」, 不改变「做什么」**. 两种写法的总工作量一样, 但 B 中 A 与 B 可以重叠执行 (若有两核, 真正并行).
2. **`Join()` 是收口**: 主线程必须等两条支流都汇合, 否则主线程一返回, 整个进程 (含未完成的线程) 就消失.

> **常见误解**: 以为「创建两个线程 = 两件事一定同时开始」. 实际由调度器决定; 单核上只是**交替**执行, 线程 2 完全可能先跑完.

### 2.4 为了支持多线程, 系统必须给每个线程什么 (p.8)

slides 明确列出四项**私有**内容:

| 私有资源 | 为什么必须私有 |
|---|---|
| **程序计数器 (program counter, PC)** | 每个线程停在**自己**的下一条指令; 共用 PC 就无法独立推进 |
| **私有寄存器组 (private set of registers)** | 线程的中间计算结果 (如 `x++` 读进寄存器的值) 不能互相覆盖 |
| **栈 (stack) 与内核栈 (kernel stack)** | 每个线程有自己的函数调用链与局部变量; 陷入内核处理系统调用时也要有独立的内核栈 |
| **线程控制块 (Thread Control Block, TCB)** | OS 用来抽象线程实体的数据结构: 保存上述上下文 + 线程状态 + 调度信息 |

**与进程共享的内容**: 地址空间中的代码段 (text)、数据段 (data)、堆 (heap)、打开的文件、全局变量、信号处理函数等「进程级」资源.

### 2.5 线程状态 (p.8)

slides: 「Like process, each thread transits among a series of discrete thread states: **new, running, ready, blocked, and terminated**」.

```text
           创建                被调度
   new ----------> ready ------------> running
                      ^                  |
       时间片用完/被抢占 |                  | 等待事件 (I/O, 锁, CV)
                      +------------------+
                      |                  v
                      |               blocked
                      |                  |
                      +------------------+
                         事件发生 (就绪)

   running ---------> terminated  (线程函数返回 / pthread_exit / 被取消)
```

- **new**: 刚被创建, 尚未进入就绪队列.
- **ready**: 可运行, 等 CPU.
- **running**: 正在某个核上执行.
- **blocked**: 等某事件 (I/O 完成, 锁可用, 条件成立); **不占 CPU**.
- **terminated**: 已结束, 但资源 (TCB, 返回值) 可能还没被回收, 要等 `pthread_join`.

### 命题 2.1 (自拟) — 同进程线程切换不必换地址空间, 因而不必刷 TLB

- **假设**: 两个线程属于同一进程, 共享同一套页表; 处理器没有为不同地址空间打标签的机制 (无 PCID/ASID), 或虽有但本讨论忽略; 线程切换只换寄存器与栈.
- **结论**: 同进程线程切换**不需要**重装页表基址寄存器, 也**不需要**刷新快表 (translation lookaside buffer, TLB); 跨进程切换则两者都必须做 (或依赖 PCID 打标签).
- **证明**: 地址翻译只依赖「虚拟地址 + 当前页表」. 同进程两线程的地址空间**是同一个**, 页表基址寄存器的值不变, 故已缓存的 VPN→PFN 映射仍然有效, 无需失效. 跨进程时页表基址改变, 旧 TLB 项属于**另一个地址空间**, 若不刷新就会把别人的映射当自己的用, 故必须失效或按 ASID 区分. 于是同进程切换少了两件最贵的活, 这正是 slides p.9 所说「thread switching as compared to process switching」开销更低的**机制性原因**. $\blacksquare$
- **推论**: 线程切换便宜**不代表免费**: 仍要保存/恢复寄存器、切换栈、可能进内核; 而共享地址空间意味着**没有隔离**, 一个线程的野指针能踩坏同进程所有线程的数据.

---

## 3. 为什么用多线程 (p.9)

slides 给的理由可分四类, 下面逐条展开并给出可算的对照.

### 3.1 让本征并行的任务更容易表达

有些任务天然分块: Web 服务器每个请求一条线程; 矩阵分块乘法每块一条线程; GUI 一条线程画界面、一条线程做后台计算. 用线程写, 代码结构与问题结构**同构**; 用进程写则要额外设计 IPC.

### 3.2 性能之一: 创建/终止更便宜

**假设 (自拟示例数字, 只用于说明量级)**: 创建一个进程约 $1.2\ \mathrm{ms}$ (要建地址空间、页表、复制父进程信息), 创建一个线程约 $0.15\ \mathrm{ms}$ (共享地址空间, 只建栈与 TCB). 若要并发处理 $N=1000$ 个任务:

$$
\text{进程方案耗时} \approx 1000 \times 1.2\ \mathrm{ms} = 1.2\ \mathrm{s},\qquad
\text{线程方案耗时} \approx 1000 \times 0.15\ \mathrm{ms} = 0.15\ \mathrm{s}.
$$

差额约 $1.05\ \mathrm{s}$. 真实数字随系统变化, 但**比例关系**是稳定的: 线程创建省掉了地址空间与页表的建立.

### 3.3 性能之二: 一个线程阻塞, 其他线程还能跑

slides 的对照:

- **传统单线程进程**: 一旦调用**阻塞式系统调用 (blocking system call)** (如 `read` 等磁盘), **整个进程**被移到阻塞队列, 什么都不能做.
- **多线程进程**: 只有发起调用的那条线程阻塞, 同进程其他线程继续运行.

例: 一个字处理程序, 一条线程等用户输入, 一条线程做拼写检查, 一条线程自动存盘. 若单线程, 等输入时拼写检查就得停.

### 3.4 性能之三: 用上多核

一个进程的多条线程可以**各自跑在一个核上**, 这是单进程单线程拿不到的并行度.

**注意**: 多线程**不自动**等于加速. 若线程间共享数据且同步很重, 加速比会被串行部分限制 (Amdahl 定律). 设可并行部分占 $p$, 核数 $n$:

$$
\text{speedup} \le \frac{1}{(1-p) + p/n}.
$$

例: $p=0.9$, $n=4$ → 上界 $1/(0.1+0.225) \approx 3.08$, 不是 4.

### 3.5 性能之四: 同进程线程切换更便宜

由命题 2.1: 地址空间不变 → 不换页表, 不刷 TLB. 此外线程栈小, 保存的上下文少.

### 3.6 代价 (slides 未列, 但必须知道)

- **无隔离**: 一个线程段错误 → 整个进程死.
- **同步开销**: 共享数据要加锁, 锁会串行化, 还带来死锁风险 (Lec09).
- **调试难**: 交错不确定, bug 难复现.
- **栈空间**: 每线程一个栈, 线程太多会吃光虚拟地址空间 (默认栈常为 8 MiB 量级).

---

## 4. POSIX 线程 (Pthreads) (p.10–16)

### 4.1 标准与定位 (p.10)

- **POSIX 线程 (POSIX Threads, Pthreads)**: IEEE **1003.1c** 定义的**线程创建与同步 API 标准**.
- 为什么用: UNIX 系 (Solaris, Linux, macOS) 普遍支持; **标准只规定行为, 实现由库的作者决定** (所以同一段代码在不同系统上性能与细节可能不同).
- POSIX 明确要求: **处理器寄存器, 栈, 信号掩码 (signal mask) 由每个线程独立维护**.
- POSIX 还规定: OS 如何向 pthread **投递信号**, 以及若干**线程取消 (thread cancellation) 模式**.

> 这三句是考点: 「寄存器/栈/信号掩码私有」对应 §2.4; 「只规定行为」解释了为什么 `pthread_create` 的返回码要用 `errno` 风格检查而不是查全局 `errno`.

### 4.2 创建线程 `pthread_create` (p.11)

slides 给的原型 (注意 slides 把 `attr` 写成了值类型, 实际是**指针**):

```c
#include <pthread.h>

int pthread_create(pthread_t *thread,           /* 出参: 线程句柄 */
                   const pthread_attr_t *attr,  /* 属性, 常用 NULL */
                   void *(*thrfunc)(void *),    /* 入口函数 */
                   void *args);                 /* 传给入口函数的单一参数 */
```

四个参数的语义:

| 参数 | 类型 | 说明 |
|---|---|---|
| `thread` | `pthread_t *` | 指向 `pthread_t` 的变量; 成功后其中存放**线程句柄**, 后续 `join`/`cancel` 都要用它 |
| `attr` | `const pthread_attr_t *` | 线程属性 (栈大小, 分离状态, 调度策略); **多数情况传 `NULL`** 用默认值 |
| `thrfunc` | `void *(*)(void *)` | **函数指针**, 线程一被创建就从这里开始执行 |
| `args` | `void *` | 传给 `thrfunc` 的**唯一**参数; 要传多个值就打包成结构体, 传结构体地址 |

**返回值**: 成功返回 `0`; 失败返回错误码 (**不是** -1, 也**不设置** `errno`). 所以正确写法是 `if (pthread_create(...) != 0) { ... }`.

**典型用法**: 线程通常**从 `main()` 里创建**, 于是 `main` 所在线程成为「主线程 (master thread)」.

### 4.3 结束线程 `pthread_exit` (p.12)

```c
#include <pthread.h>

void pthread_exit(void *retval);   /* retval: 线程的返回值 */
```

- 终止**调用它的那条线程** (不是整个进程).
- 通常在**工作完成后**调用; `retval` 可被另一线程用 `pthread_join` 取回.
- **不会关闭文件**: 线程内打开的文件在线程结束后**仍然打开**, 因为文件描述符是**进程级**资源.
- 线程入口函数 `return NULL;` 与 `pthread_exit(NULL);` 对「结束本线程」等价; 但 `return` 会先执行栈上局部对象的析构 (C++ 场景), `pthread_exit` 不会.

> **大坑**: 若 `main` 用 `return 0;` 退出, 等价于调用 `exit(0)`, 会**终止整个进程**, 包括还在跑的其他线程. 所以 `main` 必须 `pthread_join` 每条线程, 或自己 `pthread_exit`.

### 4.4 等待线程 `pthread_join` (p.13–14)

slides p.13 的标题就是「Joining is one way for a thread (especially main/master thread) to wait for other threads to exit」.

```c
#include <pthread.h>

int pthread_join(pthread_t thread_id,   /* 要等的线程 */
                 void **value_ptr);     /* 出参: 接收该线程的返回值 */
```

- **阻塞调用线程**, 直到 `thread_id` 指定的线程终止.
- `value_ptr` 是「指向 `void *` 的指针」, 用来取回目标线程 `pthread_exit(retval)` 的 `retval`; **不关心就传 `NULL`**.
- 成功返回 `0`, 失败返回错误码.
- **每个可 join 的线程只能被 join 一次**; join 之后 TCB 与栈被回收, 再 join 同一句柄是未定义行为.
- 若线程被创建为 **detached (分离)** 状态, 则不能 join, 结束时资源自动回收.

**为什么必须 join (三个理由)**:

1. **保证主线程不提前退出** (见 4.3 的大坑).
2. **回收资源**, 避免僵尸线程堆积.
3. **取得结果**, 实现「并行计算 + 汇总」.

### 4.5 slides p.15 的完整例子: 逐行讲解

slides 原文:

```c
#include <stdio.h>
#include <pthread.h>
void *func1 (void *arg){
   int x = *((int*)arg);
   printf("The integer passed in is %d\n", x);
   printf("Thread: Process id is %d\n", (int)getpid());
   pthread_exit(NULL);
}
int main() {
   pthread_t thread_id;
   int x = 1;

   printf("Main process: Process id is %d\n", (int)getpid());

   pthread_create(&thread_id, NULL, func1,(void*)&x);
   pthread_join(thread_id, NULL);
   return 0;
}
```

逐行解析:

| 行 | 作用 | 要注意的点 |
|---|---|---|
| `int x = *((int*)arg);` | 把 `void *` 转回 `int *` 再解引用, 得到 `1` | `arg` 指向的是 `main` 栈上的 `x`; 只有 `main` 在 `join`, 该地址才一直有效 |
| `printf(... %d\n", x);` | 打印传入的整数 | 输出顺序可能与下一行互换 (两条 `printf` 之间可能被切) |
| `getpid()` | 取**进程号** | 同一进程的所有线程 `getpid()` **相同**; 想区分线程要用 `gettid()` |
| `pthread_exit(NULL);` | 结束本线程 | 等价于 `return NULL;` |
| `pthread_create(&thread_id, NULL, func1, (void*)&x);` | 创建线程 | `(void*)&x` 是 `int *` → `void *` 的隐式转换, 显式写出更清楚 |
| `pthread_join(thread_id, NULL);` | 等线程结束 | 不取返回值, 故第二参 `NULL` |

**预期输出** (顺序只有第一行确定):

```text
Main process: Process id is 12345
The integer passed in is 1
Thread: Process id is 12345
```

- `main` 的 `printf` 在 `pthread_create` **之前**, 所以它一定先打印.
- 后两行都来自新线程, 顺序由该线程内部程序顺序决定, 一般稳定; 但若系统有多个线程打印, 交错就不可预测.
- **两个 PID 相同**正是「线程属于同一进程」的直接证据.

**编译与运行** (Linux/macOS; slides 未写 `#include <unistd.h>`, 实际编译 `getpid` 要补上):

```bash
cc -Wall -pthread lec07_example.c -o lec07_example
./lec07_example
```

> `-pthread` 同时作用于编译与链接; 漏掉它可能出现「`pthread_create` undefined reference」或行为异常.

### 4.6 Linux 里的 Pthreads: 轻量进程 (p.16)

slides 的要点:

- 在 Linux 中, 每个 pthread 被实现为**标准进程式实体** — **轻量进程 (lightweight process, LWP)**.
- 同一多线程应用的所有 LWP **共享**内存地址空间, 打开的文件, 全局变量, 堆等.
- 为实现线程, Linux 用 **`clone()`** 而不是 `fork()`.
- `clone()` 接受参数, **指定与子任务共享哪些资源**.
- 这意味着**调度器不区分线程与进程** (the scheduler does not differentiate between a thread and a process).

`clone()` 常用标志 (与 slides 的「共享哪些资源」对应):

| 标志 | 共享/复制的对象 | 效果 |
|---|---|---|
| `CLONE_VM` | 地址空间 | 子任务与父任务看到同一块内存 (线程的必要条件) |
| `CLONE_FS` | 文件系统信息 (cwd, root) | 共享当前目录 |
| `CLONE_FILES` | 文件描述符表 | 一方 `close` 影响另一方 |
| `CLONE_SIGHAND` | 信号处理函数表 | 共享 handler |
| `CLONE_THREAD` | 线程组 | 子任务与父任务同属一个线程组, `getpid()` 返回同一 TGID |
| `CLONE_SYSVSEM` | System V 信号量 undo 信息 | 共享 |
| `CLONE_SETTLS` | TLS | 设置线程局部存储 |
| `CLONE_CHILD_CLEARTID` | 清零子任务 TID | 配合 futex 实现 join 唤醒 |

**进程 vs 线程在 Linux 内核里的真实关系**:

```text
fork()                 -> clone(SIGCHLD)                        // 什么都不共享
pthread_create()       -> clone(CLONE_VM | CLONE_FS | CLONE_FILES |
                               CLONE_SIGHAND | CLONE_THREAD |
                               CLONE_SYSVSEM | CLONE_SETTLS | ...)  // 共享一大堆
```

两者最终都创建 `task_struct`, 都进同一个调度器. 所以「线程」在 Linux 里**不是**特殊对象, 只是**共享得更多的 task**.

> 这也解释了两件事: (1) `getpid()` 相同的现象 (同一 TGID); (2) 为什么线程切换对内核来说只是「换一个 task 跑」, 代价主要来自地址空间是否改变 (命题 2.1).

---

## 5. 并发问题: `x++` 为什么会算错 (p.17–20)

### 5.1 slides 的提问 (p.18)

> Suppose the value of `x` was originally 10, what will be the outcome after two threads executed the instruction?
> It can be **11 or 12**. Why? And how can we guarantee to always get 12?

slides 把 `x++` 拆成三条机器级动作:

```text
read  x to reg      // 把 x 从内存读进寄存器
inc   reg           // 寄存器加 1
store reg to x      // 写回内存
```

### 5.2 两个具体的坏交错 (p.19)

slides p.19 画了两种交错 (TS = thread switch, 线程切换):

**交错 1 (多核真并行或单核切换都可达)**:

| 时刻 | Thread 1 | Thread 2 | 内存 `x` |
|---|---|---|---|
| 1 | `read x to reg` (得 10) | | 10 |
| 2 | | `read x to reg` (得 10) | 10 |
| 3 | | `inc reg` (得 11) | 10 |
| 4 | | `store reg to x` | **11** |
| 5 | `inc reg` (得 11) | | 11 |
| 6 | `store reg to x` | | **11** |

**交错 2**:

| 时刻 | Thread 1 | Thread 2 | 内存 `x` |
|---|---|---|---|
| 1 | `read x to reg` (得 10) | | 10 |
| 2 | `inc reg` (得 11) | | 10 |
| 3 | | `read x to reg` (得 10) | 10 |
| 4 | | `inc reg` (得 11) | 10 |
| 5 | | `store reg to x` | **11** |
| 6 | `store reg to x` | | **11** |

两种都得到 **11**: 后写的那次把先写的那次**覆盖**了, 一次自增**丢失 (lost update)**.

### 5.3 slides p.19 的两个成因

1. **多处理器 / 多核 (multiprocessor or multi cores)**: 两组三条指令可以在**两个核上真正同时**执行, 交错是硬件级的.
2. **单核 (single core)**: 靠**线程切换 (thread switch)** 在两条指令之间插入另一线程; 因为切换点不可预测, 同样能产生 11.

> 关键: **单核也会出竞态**. 很多人以为「只有多核才要同步」, 错. 只要有**抢占式调度** (时间片到期、中断、系统调用), 单核上两条执行流也会交错.

### 5.4 交错到底有多少种 (自拟计数, 用于量化「结果有多不确定」)

**假设**: 两条线程各自的三条指令**保持程序顺序** (read 在 inc 前, inc 在 store 前); 任意交错等概率.

两条长度 3 的序列的**洗牌 (shuffle)** 数为

$$
\binom{3+3}{3} = \binom{6}{3} = 20.
$$

逐个数出终值:

- 只有「一条线程**完整跑完** (含 store), 另一条才开始 read」才得 12. 这样的交错只有 **2** 种 (T1 全先 或 T2 全先).
- 其余 **18** 种都是「两次 read 都发生在任一 store 之前」, 两次都写 11, 终值 11.

于是若交错均匀随机, 得到正确结果 12 的概率只有

$$
P(\text{正确}) = \frac{2}{20} = 10\%.
$$

**结论**: 竞态不是「偶发小概率」, 在这种细粒度下**错误是常态**. 这也是为什么 OSTEP Ch.26 的实验里两个线程各加 1 亿次, 结果远小于 2 亿.

### 5.5 并发问题的根因 (p.20)

slides 原文:

- **The main issue is uncontrolled scheduling** — 线程**何时**执行不可预测, 也**不能预测**它被调度后**跑多久**.
- **竞态条件 (race condition)**: 「several threads access and modify a shared data item concurrently and the outcome of the execution depends on the particular order (a race) in which the accesses took place」.
- 后果: **非确定性计算 (non-deterministic computation)** — 不知道结果是什么, 且**多次运行很可能不同**.

把定义拆成**三个必要条件**, 缺一不成竞态:

1. **两个或以上**执行流;
2. 它们**并发**访问 (至少一个**写**) 同一份**共享可变数据**;
3. 访问**缺乏同步**, 即交错次序不受约束.

> 这三个条件同时给出**消除竞态的三条路**: 不共享 (复制数据/消息传递); 不并发 (串行化); 加同步 (锁/CV/信号量, Lec08). 考试问「如何避免竞态」时按这三条答最稳.

---

## 6. 临界区与互斥 (p.21–22)

### 6.1 临界区

- 多线程程序里**大部分代码是安全的**: 不访问共享数据的计算, 各线程互不干扰.
- **修改特定共享数据的代码块必须被保护 (must be guarded)**. 这样的代码块叫 **临界区 (critical section, CS)**.
- 要求:
  1. **同一时刻至多一个线程**处于访问该共享数据的临界区;
  2. 临界区应**尽可能快地执行完** (它串行化了程序, 越长越伤性能).

例: `x++` 本身就是一个临界区 (三条指令必须整体原子); 链表插入的「找位置 + 改指针」也是临界区, 且比 `x++` 长得多.

### 6.2 互斥

**互斥 (mutual exclusion)**: 临界区内的共享数据必须以**互斥方式**访问 — 同一时刻只允许一个线程进入.

slides 的措辞链: 胜出的线程实际上「**锁住 (locked)**」了共享数据; 其他线程必须等它「**解锁 (unlocked)**」; 这叫**串行化访问 (serialized access)**.

```text
Thread 1                      Thread 2
----------------------------- -----------------------------
enter CS (获得许可)
  x++                          尝试进入 CS -> 等待
exit  CS (释放许可)
                              enter CS
                                x += 5
                              exit  CS
```

### 命题 6.1 (自拟) — 互斥把「不确定的 20 种交错」压成「两种确定结果」

- **假设**: 两条线程各自对同一变量执行一次 `x++`; 进入/离开临界区本身是原子的 (不会在「检查 + 置位」中间被切开); 临界区覆盖完整的三条指令.
- **结论**: 在互斥保护下, 终值**必然**为 12; 且两种执行顺序 (T1 先 或 T2 先) 都给出 12.
- **证明**: 互斥保证任一时刻至多一条线程在临界区内, 故 T1 的三条指令与 T2 的三条指令**不会交错**, 只可能整体先后. 若 T1 先: T1 读 10, 写 11; T2 读 11, 写 12. 若 T2 先: 同理得 12. 两种顺序都无丢失更新, 故终值确定为 12. $\blacksquare$
- **注**: 这里用的是「临界区整体互斥」这一**比原子指令更强**的性质. §7 会说明为什么单靠一条原子指令不够.

---

## 7. 原子操作 (p.23)

**原子操作 (atomic operation)**: 该操作**不能被中途打断**, 硬件保证它「**要么全做完, 要么一点没做** (either has done or not done at all)」.

- 若 `x++` 是原子的, §5 的交错就不存在: 读-改-写不可分割, 终值必为 12.
- **但 slides 紧接着指出局限**: 「critical sections may contain more complicated operations, e.g., linked list traversal」— 临界区可能包含**任意多条**指令 (遍历、分支、多次访存), 硬件不可能把一整段程序变成一条原子指令.
- 所以: **仅有原子操作是不够的 (Just having Atomic operations is not good enough)**. 我们需要的是「**把一段代码变成互斥区**」的机制, 而原子指令只是**实现该机制的砖块** (Lec08 的 Test-and-Set / Compare-and-Swap).

> 这条推理是 Lec08 的入口: 原子指令 → 自旋锁 → OS 支持的阻塞锁 → 条件变量/信号量. 考试常问「为什么有了原子指令还要锁」, 答案就是「临界区长度不受控」.

---

## 8. 同步与 Crux (p.24)

多线程进程里还有**另一类**交互, 不是「争抢同一数据」, 而是「**等对方做完某动作**」:

- 例: **工人 (worker) 必须等老板 (boss) 派活**, 老板不派, 工人无法开始.
- 这类交互叫 **控制同步 (control synchronization)** 或**顺序约束**: 线程 A 的执行必须发生在 B 的某个动作之后.
- 它和互斥**不同**: 互斥是「不能同时」, 同步是「必须先后」. 两者都需要原语支持, 但用的原语不同 (Lec08: 互斥用锁, 顺序用条件变量/信号量).

**The Crux (p.24)**:

> How to provide support for mutual exclusion? for synchronization? What support do we need from hardware and the OS?

翻译: **如何为互斥与同步提供支持? 我们需要硬件和 OS 提供什么?**

这是本讲留给 Lec08 的核心问题. 预告答案的结构:

| 需求 | 硬件给什么 | OS 给什么 |
|---|---|---|
| 互斥 (短临界区, 多核) | 原子指令 (Test-and-Set, CAS), 内存屏障 | 自旋锁封装; 阻塞锁 (mutex) |
| 互斥 (长临界区/单核) | 关中断 (仅内核/单核) | 阻塞 + 唤醒, 等待队列 |
| 顺序同步 | 原子指令 + 内存可见性 | 条件变量, 信号量 |

---

## 9. 小结 (p.25)

slides 的五条:

1. 线程又叫**轻量进程 (lightweight process)**.
2. 每条线程是进程内**可独立调度执行**的代码片段.
3. 线程有**自己的 PC, 寄存器内容, 栈**, 但与其他线程**共享同一进程地址空间**.
4. 与进程管理类似, OS 用 **TCB** 抽象线程实体.
5. 多进程/多线程带来**并发问题**; OS 的责任之一就是提供**同步与协调机制**.

补充一条本讲隐含的主线:

> **共享 → 竞态 → 临界区 → 互斥 → 需要原语**. 这条链把 p.6 的「共享地址空间」一路推到 p.24 的 Crux; Lec08 就是给这条链补上答案.

---

## 10. 常见错误

1. **「线程有自己的地址空间」** — 错. 线程共享进程地址空间; 私有的是 PC, 寄存器, 栈, TCB.
2. **「单核不会出竞态」** — 错. 抢占式调度在指令间切换就能产生 §5.2 的交错.
3. **「用了原子指令就没有竞态」** — 错. 原子指令只保证**单条**操作原子; 多步临界区仍会交错 (p.23).
4. **「`x++` 是一条指令, 所以原子」** — 错. C 语句 ≠ 机器指令; 通常编译成 read-modify-write 三条.
5. **「`pthread_create` 失败返回 -1 并设 `errno`」** — 错. 它**返回错误码**, 成功为 0; 应 `if (rc != 0)` 判断.
6. **「线程函数 `return` 会关闭它打开的文件」** — 错. 文件描述符是进程级资源, 仍保持打开 (p.12).
7. **「`main` 里 `return 0` 只是结束主线程」** — 错. 等价 `exit(0)`, 会杀掉整个进程的所有线程; 必须 `join` 或 `pthread_exit`.
8. **「`pthread_join` 可以重复调用同一个句柄」** — 错. 只能 join 一次; 重复 join 是未定义行为.
9. **「线程越多越快」** — 错. 受 Amdahl 定律与同步开销限制; 还可能耗尽栈空间/调度开销反超.
10. **「`getpid()` 能区分线程」** — 错. 同进程线程 `getpid()` 相同; 要区分用 `gettid()` 或 `pthread_self()`.
11. **「线程切换和进程切换一样贵」** — 错. 同进程线程切换不换地址空间 (命题 2.1), 通常更便宜.
12. **「`pthread_exit` 与 `return` 在任何语言里都完全等价」** — 不严谨. C 中效果相同; C++ 中 `return` 会析构栈对象, `pthread_exit` 不会.

---

## 11. 自检清单

- [ ] 能一句话说清进程与线程的分工 (资源分配单位 vs 调度执行单位).
- [ ] 能默写线程**私有**四项 (PC, 寄存器, 栈+内核栈, TCB) 与**共享**三项 (代码, 数据/堆, 打开文件).
- [ ] 能画出 new/ready/running/blocked/terminated 五状态图并说明每条边的事件.
- [ ] 能默写 `pthread_create` 四个参数的类型与含义, 并说明返回值约定.
- [ ] 能默写 `pthread_exit` 与 `pthread_join` 的原型, 并解释 `void **value_ptr` 为什么是二级指针.
- [ ] 能说明为什么 `main` 必须 `join` 或 `pthread_exit`, 不能只 `return 0`.
- [ ] 能写出 slides p.15 的例子并预测「两个 PID 相同」.
- [ ] 能解释 Linux 用 `clone()` 实现 pthread, 并列出至少 4 个 `CLONE_*` 标志的作用.
- [ ] 能把 `x++` 拆成三条机器动作, 并手工排出得 11 的交错.
- [ ] 能算出两条 3 指令序列共有 $\binom{6}{3}=20$ 种交错, 其中只有 2 种得 12.
- [ ] 能说出竞态的三个必要条件, 并由它们反推三条消除途径.
- [ ] 能区分**互斥** (不能同时) 与**同步/顺序** (必须先后), 各举一例.
- [ ] 能解释为什么「仅有原子指令不够」, 并指出它只是 Lec08 锁的砖块.
- [ ] 能复述 p.24 的 Crux, 并列出硬件与 OS 各自要提供什么.

---

## 12. 附录: 本讲 API 速查

| API | 原型要点 | 成功返回 | 失败返回 | 备注 |
|---|---|---|---|---|
| `pthread_create` | `(pthread_t *, const pthread_attr_t *, void *(*)(void *), void *)` | 0 | 错误码 | 线程句柄写入第一参 |
| `pthread_exit` | `(void *retval)` | 不返回 | — | 结束调用线程, 不关文件 |
| `pthread_join` | `(pthread_t, void **)` | 0 | 错误码 | 阻塞直到目标线程结束; 每线程只能 join 一次 |
| `pthread_self` | `(void)` | 当前线程 ID | — | 类型 `pthread_t`, 不要当整数直接打印 |
| `pthread_detach` | `(pthread_t)` | 0 | 错误码 | 分离后不能 join, 结束自动回收 |
| `getpid` | `(void)` | 进程号 | — | 同进程线程相同 |
| `gettid` | `(void)` | 线程号 | — | Linux 特有; 用于区分线程 |

**编译**: `cc -Wall -pthread file.c -o file` (`-pthread` 编译与链接都要).

**与后续讲次的接口**:

- Lec08 会用 `pthread_mutex_t` / `pthread_cond_t` / `sem_t` 解决本讲 §5 的竞态与 §8 的顺序问题.
- Lec09 会讨论这些原语**用错顺序**时如何死锁 (本讲 §8 的「等对方」一旦成环就是死锁).
