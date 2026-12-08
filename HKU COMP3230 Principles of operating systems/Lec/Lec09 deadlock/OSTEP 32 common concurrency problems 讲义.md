# OSTEP Ch.32 — Common Concurrency Problems: 常见并发 bug

- **来源**: `Lec/Lec09 deadlock/OSTEP 32 common concurrency problems.pdf` (16 页; 原书 `threads-bugs.pdf`)
- **课程**: COMP3230B Principles of Operating Systems (HKU); 对应 `Lec/Lec09 deadlock/Lec09 deadlock.pdf` (四条件 / 预防 / 避免 / 检测) 与 `Lec/Lec08 synchronization/Lec08 synchronization.pdf` (锁 / CV)
- **原书**: OSTEP Ch.32, §32.1–§32.4 + Homework (Code)
- **在线**: http://pages.cs.wisc.edu/~remzi/OSTEP/threads-bugs.pdf
- **本章 Figure**: 32.1–32.7 (共 7 张; 全部讲解)
- **本章教材代码**: Figure 32.2 `atomicity.c`, 32.3 `atomicity_fixed.c`, 32.4 `ordering.c`, 32.5 `ordering_fixed.c`, 32.6 `deadlock.c` — 书中片段全部原文入库; 可运行全文对照 ostep-code `threads-bugs/`. 另附 Homework 的 5 个 `vector_add()` 变体全文

> 一句话: 真实软件里的并发 bug 主要是两类**非死锁 bug** — **原子性违反 (atomicity violation)** 与 **顺序违反 (order violation)**, 二者合计占 Lu et al. 样本的 **97%**; 余下是**死锁 (deadlock)**, 由 **Coffman 四条件**刻画, 可用**预防 (prevention)** 破坏其一, 用**调度避免 (avoidance)** 绕开, 或**检测并恢复 (detect and recover)** 兜底. 本章是 Lec08/Lec09 的「为什么」: 先认得出 bug 模式, 才谈得上修.

---

## 0. 一页速览

| 类别 | 子类 | 占比 / 特征 | 典型修复 |
|---|---|---|---|
| 非死锁 (74 / 105) | **原子性违反** | 与顺序违反合计占非死锁 bug 的 **97%**; 「检查 + 使用」本应原子 | 用同一把锁把整段包成**临界区 (critical section)** |
| 非死锁 | **顺序违反** | 同上; A 必须先于 B, 但没强制 | **条件变量 (condition variable)** 或**信号量 (semaphore)** |
| 死锁 (31 / 105) | **循环等待** | 四条件同时成立 | 锁全序 / 一次性获取 / `trylock` / 无锁 / 调度避免 / 检测恢复 |

---

## 1. 本章 crux

> **CRUX: HOW TO HANDLE COMMON CONCURRENCY BUGS (如何处理常见并发 bug)**
> Concurrency bugs tend to come in a variety of common patterns. Knowing which ones to look out for is the first step to writing more robust, correct concurrent code.

要点: 并发 bug **不是无限多种**, 而是**反复出现的几种模式**. 认出模式 ⇒ 写代码时主动规避, 读代码时快速定位. 本章顺序: 实证统计 (§32.1) → 两类非死锁 bug (§32.2) → 死锁 (§32.3) → Homework 五个 `vector_add()` 变体.

> **为什么先统计再讲机制**: 工程精力有限. 若 97% 的非死锁 bug 只是两种模式, 把检查工具与代码评审的注意力放在这两类上收益最高 — 这是 Tom West 工程格言 (见 §10.3) 的正面用法: 力气花在**高频且廉价可防**处.

---

## 2. §32.1 现实中有哪些类型的 bug? (p.1–2)

结论来自 **Lu et al. [L+08]** 的实证研究: 逐个分析四个主流开源并发软件的**已修复 bug**, 把开发者的修 bug 工作变成一份**定量 bug 分析 (quantitative bug analysis)**. 四个应用: **MySQL** (数据库), **Apache** (Web 服务器), **Mozilla** (浏览器), **OpenOffice** (办公套件).

### 2.1 Figure 32.1: Bugs In Modern Applications

| 应用 (Application) | 它做什么 (What it does) | 非死锁 (Non-Deadlock) | 死锁 (Deadlock) | 合计 |
|---|---|---|---|---|
| MySQL | Database Server | 14 | 9 | 23 |
| Apache | Web Server | 13 | 4 | 17 |
| Mozilla | Web Browser | 41 | 16 | 57 |
| OpenOffice | Office Suite | 6 | 2 | 8 |
| **Total** | — | **74** | **31** | **105** |

**必须看出的三点**:

1. 共 **105** 个 bug, **74 个不是死锁**, 只有 **31 个是死锁** — 约 **70%** 的并发 bug **不是**死锁. 早期研究几乎全盯着死锁, 真实代码却相反.
2. 各应用规模差异极大 (OpenOffice 8 个, Mozilla 近 60 个), 所以**比例**比**绝对数**更值得记.
3. 这是「**已发现并已修复**」的 bug, 不是「实际存在」的 bug; 表给的是**下界**与**模式分布**, 不是 bug 密度.

---

## 3. §32.2 非死锁 bug (一): 原子性违反 (p.2–3)

### 3.1 先看 bug: Figure 32.2

书上先给极短的两线程片段, 请读者自己找 bug (原文: "Before reading the explanation, try figuring out what the bug is. Do it!"):

```c
// Figure 32.2: Atomicity Violation (atomicity.c) -- 书中的两线程片段
Thread 1::
if (thd->proc_info) {           // 检查: 指针非 NULL 才继续
    fputs(thd->proc_info, ...); // 使用: 把字符串打印出去
}

Thread 2::
thd->proc_info = NULL;          // 另一个线程把同一字段置空
```

两个线程访问**同一个结构体字段** `thd->proc_info`: 线程 1 先**检查**非 NULL, 再**使用**; 线程 2 把它设为 `NULL`.

**bug 的交错 (interleaving)**:

| 时刻 | 线程 1 | 线程 2 | `thd->proc_info` |
|---|---|---|---|
| $t_0$ | 读 `proc_info`, 判非 NULL → 进入 if | — | 非 NULL |
| $t_1$ | **被中断** (时间片用完 / 被抢占) | — | 非 NULL |
| $t_2$ | — | 执行 `proc_info = NULL` | `NULL` |
| $t_3$ | 恢复, 调 `fputs(proc_info)` | — | `NULL` |

$t_3$ 时 `fputs` 收到 `NULL` ⇒ **空指针解引用 (NULL-pointer dereference)** ⇒ 崩溃. 程序员的隐含假设是「检查与使用之间不会被插进来」, 而调度器**没有任何义务**保证这点.

### 3.2 形式定义与复现

> "The desired **serializability** among multiple memory accesses is violated (i.e. a code region is intended to be atomic, but the atomicity is not enforced during execution)."

中文: **多个内存访问之间期望的可串行化 (serializability) 被破坏** — 某段代码**本意要原子执行**, 但执行时**没强制其原子性**. 书上说, 这段代码对「非 NULL 检查」与「`fputs()` 里的使用」之间有一个**原子性假设 (atomicity assumption)**.

**定义 (可串行化, serializability)**: 若一组并发执行的操作, 其效果等价于这些操作按**某个串行顺序**依次执行, 则称这组执行**可串行化**. 这里要求「检查」与「使用」之间不被别人的写插入.

**复现手法**: ostep-code 的 `atomicity.c` 就是 Figure 32.2 的完整包装 (相同结构体, 补上 `#include`, `main`, `Pthread_create` / `Pthread_join`), 它用 `sleep(2)` (t1) 与 `sleep(1)` (t2) 把窗口放大到必现:

```bash
prompt> gcc -o atomicity atomicity.c -Wall -pthread
prompt> ./atomicity
main: begin
t1: before check
t1: after check
                 t2: begin
                 t2: set to NULL
t1: use!
Segmentation fault (core dumped)      # 打印 use! 之后才踩空
```

| 手法 | 做法 | 作用 |
|---|---|---|
| 放大窗口 | 检查与使用之间插 `sleep` | 罕见交错变**必现** |
| 控制次序 | 让写者正好落在窗口中间 | 构造**恶意交错** (adversarial interleaving) |
| 反复运行 | `while true; do ./prog; done` | 撞概率窗口 (见 §6.2) |

把 t2 的 `sleep(1)` 改成 `sleep(5)`, 窗口就躲过去, 程序"看起来正确" — 但不能因此认为代码对.

> **TIP: IT COMPILED OR IT RAN ≠ IT IS CORRECT (编译通过或跑过一次 ≠ 正确)** — 这类 bug 的可怕之处是**编译器一声不响**, 且**大部分时间**跑得好好的. "But it worked before!" 不是论据; 交错变了它就不工作.

### 3.3 修复: Figure 32.3 — 用锁把「检查 + 使用」包成临界区

```c
// Figure 32.3: Atomicity Violation Fixed (atomicity_fixed.c)
pthread_mutex_t proc_info_lock = PTHREAD_MUTEX_INITIALIZER;

Thread 1::
pthread_mutex_lock(&proc_info_lock);      // 进入临界区
if (thd->proc_info) {
    fputs(thd->proc_info, ...);           // 检查与使用在同一临界区内
}
pthread_mutex_unlock(&proc_info_lock);    // 离开临界区

Thread 2::
pthread_mutex_lock(&proc_info_lock);      // 写者也必须拿同一把锁
thd->proc_info = NULL;
pthread_mutex_unlock(&proc_info_lock);
```

**为什么这样就对**: 关键是「**所有**访问该字段的代码都用**同一把**锁」(书上原话: "Of course, other code that accesses the structure should also acquire this lock before doing so."). 只要 t2 的写无法插入 t1 的临界区, 「检查-使用」对 t2 就是**原子**的. 完整文件 `atomicity_fixed.c` 只是把 `atomicity.c` 的两个线程各包上 `Pthread_mutex_lock(&proc_info_lock)` / `unlock`, 其余逐行相同; 运行稳定打印 `100`.

**注意副作用**: t1 持锁 `sleep(2)`, t2 被卡 2 秒. 正确性有代价 — 临界区里**不该放慢操作** (尤其别 `sleep`). 现实写法是把数据拷到局部变量再放锁, 或用引用计数.

### 3.4 命题 32.1 (全量加锁修复原子性违反) (自拟) (fixing atomicity violation by uniform locking)

**假设**:

- 共享字段 $x$ 的**全部**读/写点 (含检查与使用) 都只在持有**同一把**互斥锁 $m$ 时进行;
- 临界区内不会提前释放 $m$, 也不存在递归死锁.

**结论**: 任何「检查 $x$ 的值 → 依据该值使用 $x$」的执行序列, 对任何**同样遵守该协议**的线程都是不可分割的; 即不会出现「检查时 $x \ne \text{NULL}$, 使用时 $x = \text{NULL}$」的交错.

**证明**: 设线程 $A$ 在临界区内读到 $x \ne \text{NULL}$ 并使用它. 由于 $A$ 从进入到离开始终持锁 $m$, 线程 $B$ 若要写 $x$ 必须先获得 $m$, 而 $m$ 在 $A$ 释放前不可获得 (互斥语义). 因此 $B$ 的写只能发生在 $A$ 的临界区**之前**或**之后**: 若在之前, 则 $A$ 读到 `NULL`, 根本不进入使用分支; 若在之后, 则 $A$ 的使用已完成. 两种情形都不会「读到非 NULL 后又看到 NULL」. $\blacksquare$

**注 (为什么必须"全量")**: 只给 t1 加锁, 忘给 t2 加锁, 等于白加; 只给 `fputs` 加锁, 不给 `if` 加锁, 检查与使用仍被拆开. 锁协议是**全局约定**, 局部正确没用.

---

## 4. §32.2 非死锁 bug (二): 顺序违反 (p.3–5)

### 4.1 先看 bug: Figure 32.4

```c
// Figure 32.4: Ordering Bug (ordering.c)
Thread 1::
void init() {
    mThread = PR_CreateThread(mMain, ...);   // 创建线程 2
}

Thread 2::
void mMain(...) {
    mState = mThread->State;                 // 假设 mThread 已经初始化
}
```

线程 2 (`mMain`) 一被创建就可能**立刻**跑. 它假定 `mThread` 已被线程 1 赋值**且非 NULL**. 若线程 2 在赋值前执行 `mMain`, 它读到 `mThread` 的**初值** — 书上假设初值 `NULL`, 于是崩溃; 若初值不是 `NULL`, 后果更怪: 通过野指针**访问任意内存**.

### 4.2 形式定义

> "The desired **order** between two (groups of) memory accesses is flipped (i.e., A should always be executed before B, but the order is not enforced during execution)" [L+08].

中文: **两组内存访问之间期望的顺序被颠倒** — A 本应**总是**先于 B, 但执行时**没强制**这个顺序.

| 时刻 | 线程 1 (creator) | 线程 2 (created) | `mThread` |
|---|---|---|---|
| $t_0$ | 调 `PR_CreateThread` | 尚未存在 | `NULL` |
| $t_1$ | (调度器让新线程先跑) | 进入 `mMain` | `NULL` |
| $t_2$ | — | 读 `mThread->State` | `NULL` → 解引用 |

$t_1$ 处**没有任何同步**: `PR_CreateThread` 返回之前新线程就可能已经在跑. 「创建」与「初始化完成」是两件事.

**可运行版 `ordering.c` 的骨架** (其余是 `printf` 与 `main`):

```c
pr_thread_t *PR_CreateThread(void *(*start_routine)(void *)) {
    pr_thread_t *p = malloc(sizeof(pr_thread_t));
    p->State = PR_STATE_INIT;
    Pthread_create(&p->Tid, NULL, start_routine, NULL);  // 新线程此刻就可能跑 mMain
    sleep(1);                                            // 掩耳盗铃: 只降低概率
    return p;                                            // 返回后 main 才赋给 mThread
}
```

`sleep(1)` 睡的是**创建者**, 它不建立任何顺序保证; 慢机器或高负载下 1 秒可能不够. 修法必须是**同步原语**, 不是"睡久一点".

### 4.3 修复: Figure 32.5 — 用条件变量强制顺序

```c
// Figure 32.5: Fixing The Ordering Violation (ordering_fixed.c)
pthread_mutex_t mtLock = PTHREAD_MUTEX_INITIALIZER;
pthread_cond_t  mtCond = PTHREAD_COND_INITIALIZER;
int mtInit = 0;                             // 状态变量: 是否已初始化

Thread 1::
void init() {
    ...
    mThread = PR_CreateThread(mMain, ...);

    // signal that the thread has been created...
    pthread_mutex_lock(&mtLock);
    mtInit = 1;                             // 先改状态
    pthread_cond_signal(&mtCond);           // 再发信号
    pthread_mutex_unlock(&mtLock);
    ...
}

Thread 2::
void mMain(...) {
    ...
    // wait for the thread to be initialized...
    pthread_mutex_lock(&mtLock);
    while (mtInit == 0)                     // 用 while 防虚假唤醒
        pthread_cond_wait(&mtCond, &mtLock);
    pthread_mutex_unlock(&mtLock);

    mState = mThread->State;
    ...
}
```

**逻辑分两支**:

1. **线程 2 先跑**: 拿 `mtLock`, 见 `mtInit == 0`, 调 `pthread_cond_wait` — 该调用**原子地**放锁并睡眠. 于是线程 1 能拿到锁, 置 `mtInit = 1` 并 `signal`. 线程 2 被唤醒, 重拿锁, 重查条件, 退出循环再读 `mThread` — 此时赋值一定完成.
2. **线程 1 先跑**: 先赋值 `mThread`, 再置 `mtInit = 1` 并 `signal`. 线程 2 之后进来在 `while` 处直接看到 `mtInit == 1`, **不睡眠**, 直接往下走.

| 细节 | 少了会怎样 |
|---|---|
| 状态变量 `mtInit` | 信号不记账; 若 signal 先于 wait, 线程 2 永远睡下去 (CV 不记历史) |
| `while` 而非 `if` | **Mesa 语义**下被唤醒后条件可能已不成立, `if` 会带着错误状态往下跑 |
| 改状态与 signal 在同一锁内 | 否则 wait 方可能在「检查条件」与「真正睡下」之间被插入, 丢信号 |

**书上注**: 其实可直接拿 `mThread` 当状态变量 (非 NULL 即已初始化), 这里为了简单另用 `mtInit`. **`ordering_fixed.c` 与 `ordering.c` 的差别**只有三处: 增加 `mtLock` / `mtCond` / `mtInit`; 把「置 1 + signal」移到 `main` 中赋值 `mThread` **之后** (信号必须表示"`mThread` 已可用", 而非"线程已创建"); `mMain` 开头插入 `while (mtInit == 0) wait`.

### 4.4 命题 32.2 (CV 修复顺序违反) (自拟) (condition-variable fix enforces the required order)

**假设**: 写方持 $m$ 时依次执行「令 $x$ 可用」「置 `flag = 1`」「`signal(c)`」再放锁; 读方持 $m$ 时执行 `while (flag == 0) wait(c, m);` 然后读 $x$; 只有一个写方, `flag` 只由 0 变 1.

**结论**: 读方读到 $x$ 时 $x$ 必已可用; 且读方**不会永久阻塞**.

**证明**: *顺序性*: 读方退出 `while` 的前提是持锁读到 `flag == 1`; 而 `flag = 1` 由写方在 $x$ 可用**之后**, 持锁时写入. 由互斥性, 读方读到时写方临界区已提交, 故读方随后读 $x$ 时写方的写已在程序顺序上先完成. *无永久阻塞*: 若读方在置位前检查, 它 `wait` 时原子放锁; 写方随后能拿锁, 置位, `signal`, 唤醒读方 (信号在同一锁下发出, 不丢). 若读方在置位后检查, 则 `flag == 1`, 不睡. 两种都前进. $\blacksquare$

**推论 (为何不能省 `flag`)**: 只 `signal` 而无状态变量时, `signal` 早于 `wait` 则信号**丢失**, 读方永远睡. 这是 2023 Final Q2「cond 不记历史信号」的直接应用.

---

## 5. §32.2 小结 (p.5)

Lu et al. 的非死锁 bug 里 **97%** 是**原子性违反**或**顺序违反**. 两点推论: 写代码时看到「检查后再用」「A 必须先于 B」这两种形状, 就该问「中间会被插进来吗」; 做工具时, 静态/动态检查器应优先盯这两类. 书上也提醒: 并非所有 bug 都像例子这样好修, 有些需要更深入理解程序, 或大规模重组代码与数据结构.

---

## 6. §32.3 死锁 bug 初识 (p.5–6)

### 6.1 Figure 32.6: Simple Deadlock

```c
// Figure 32.6: Simple Deadlock (deadlock.c)
Thread 1:                     Thread 2:
pthread_mutex_lock(L1);       pthread_mutex_lock(L2);
pthread_mutex_lock(L2);       pthread_mutex_lock(L1);
```

**死锁 (deadlock)**: 线程 1 已持 `L1` 并在等 `L2`; 持 `L2` 的线程 2 正在等 `L1`. 双方互等, **谁也不能前进**.

**注意用词**: 书上明确说这段代码**不必然**死锁. 只有交错恰为「T1 拿 L1 → 上下文切换 → T2 拿 L2 → T2 试图拿 L1」时才死锁 — 是**可能 (may occur)** 而非**必然 (must occur)**, 与原子性违反的"窗口"同类.

### 6.2 完整可运行版: `deadlock.c`

```c
// deadlock.c -- Figure 32.6 的完整可运行版 (ostep-code/threads-bugs)
#include <stdio.h>
#include <stdlib.h>
#include <pthread.h>
#include <unistd.h>

#include "common.h"
#include "common_threads.h"          // Pthread_* 宏: 失败即 assert

pthread_mutex_t L1 = PTHREAD_MUTEX_INITIALIZER;   // 全局两把锁
pthread_mutex_t L2 = PTHREAD_MUTEX_INITIALIZER;

void *thread1(void *arg) {
    printf("t1: begin\n");
    printf("t1: try to acquire L1...\n");
    Pthread_mutex_lock(&L1);         // ① 先 L1
    printf("t1: L1 acquired\n");
    printf("t1: try to acquire L2...\n");
    Pthread_mutex_lock(&L2);         // ② 再 L2: 可能已被 t2 占住
    printf("t1: L2 acquired\n");
    Pthread_mutex_unlock(&L1);
    Pthread_mutex_unlock(&L2);
    return NULL;
}

void *thread2(void *arg) {
    printf("                           t2: begin\n");
    printf("                           t2: try to acquire L2...\n");
    Pthread_mutex_lock(&L2);         // ③ 先 L2 (顺序相反)
    printf("                           t2: L2 acquired\n");
    printf("                           t2: try to acquire L1...\n");
    Pthread_mutex_lock(&L1);         // ④ 再 L1: 可能已被 t1 占住
    printf("                           t2: L1 acquired\n");
    Pthread_mutex_unlock(&L1);
    Pthread_mutex_unlock(&L2);
    return NULL;
}

int main(int argc, char *argv[]) {
    if (argc != 1) { fprintf(stderr, "usage: main\n"); exit(1); }
    pthread_t p1, p2;
    printf("main: begin\n");
    Pthread_create(&p1, NULL, thread1, NULL);
    Pthread_create(&p2, NULL, thread2, NULL);
    Pthread_join(p1, NULL);          // 一旦死锁, join 永不返回
    Pthread_join(p2, NULL);
    printf("main: end\n");           // 死锁时永远看不到这一行
    return 0;
}
```

**跑法与观察**: 窗口极窄 (两条 `lock` 之间只有打印), 单次运行往往**不死锁**. ostep-code 给 `deadlock_run.sh` 反复跑直到撞上:

```bash
# deadlock_run.sh -- 反复跑, 直到撞上死锁
while true; do
    ./deadlock
done
```

撞上时输出停在 `t2: try to acquire L1...`, 且**没有任何进程退出** — 死锁现场, `Ctrl-C` 结束.

> **工程启示**: 死锁"有时发生"最要命 — 测试一万次都过, 上线偶然触发, 现场难复现. 所以要在**设计时**排除 (见 §8), 而不是靠测试撞.

### 6.3 Figure 32.7: 死锁依赖图 (The Deadlock Dependency Graph)

```text
       持有 (Holds)                想要 (Wanted by)
  T1 ──────────────▶ L1 ◀──────────────── T2
  T1 ◀────────────── L2 ◀──────────────── T2
       想要 (Wanted by)            持有 (Holds)
```

圆圈是线程, 方框是锁; 线程 → 锁 = 「该线程**持有**这把锁」; 锁 → 线程 = 「这把锁**被该线程请求**」. 沿箭头走会出现 **T1 → L1 → T2 → L2 → T1** 的**环 (cycle)**.

> **图上出现环 ⇒ 死锁** (单实例资源, 每线程至多持一个待等资源的标准模型). 这条判据在 Lec09 的**资源分配图 (resource allocation graph)** 一节已证; 本图是最小例子.

---

## 7. 死锁为什么会发生? (p.6–7)

这么简单的死锁, 只要两线程**按同样顺序**拿锁就不会发生. 那为什么真实系统还死锁?

**原因一: 大型代码库里的复杂依赖**. 以 OS 自身为例: **虚拟内存系统 (virtual memory system)** 为了从磁盘换入一个块, 可能访问**文件系统 (file system)**; 文件系统为把块读进来又需要一页内存, 回头找虚拟内存系统. 两条路径各持一把锁再请求对方 ⇒ **天然的循环依赖**. 所以大系统的加锁策略必须**刻意设计**.

**原因二: 封装 (encapsulation) 反噬**. 软件工程教我们隐藏实现细节以便模块化, 但**模块化与加锁配合很差**. Jula et al. [J+08] 指出: 有些看似无害的接口几乎在"邀请"你死锁.

```java
Vector v1, v2;
v1.AddAll(v2);     // 把 v2 的内容加到 v1
```

因为方法要**多线程安全**, 实现必须同时获取 `v1` 与参数 `v2` 的锁, 并以某个**任意顺序** (比如先 `v1` 后 `v2`) 拿. 若另一线程几乎同时调 `v2.AddAll(v1)`, 就可能死锁 — 而这一切对**调用方完全隐藏**.

> **"封装反噬"的精确含义**: 你无法通过阅读**自己的**代码发现死锁, 因为锁在**别人的**封装里, 顺序由库决定.

---

## 8. 死锁的四个条件 (p.7)

**定理 32.3 (Coffman 必要条件, Coffman et al. 1971)**: 死锁发生, 必须**同时**满足:

1. **互斥 (mutual exclusion)**: 线程对所需资源要求**排他控制** (如占住一把锁).
2. **持有并等待 (hold-and-wait)**: 线程**持有**已获得的资源, 同时**等待**更多资源.
3. **不可抢占 (no preemption)**: 资源**不能被强制**从持有者手中夺走.
4. **循环等待 (circular wait)**: 存在一条**线程循环链**, 链上每个线程持有至少一个**被链中下一个线程请求**的资源.

**若四条中任一不成立, 死锁不可能发生.** 故 §9 的预防就是**逐条破坏**.

**证明 (必要性)**: 设系统已死锁: 存在非空线程集合 $S$, 其中每个线程都在等待某资源, 该资源被 $S$ 中另一线程持有, 且无人能前进.

- *互斥*: 若资源可共享, 等待者可直接获得同一资源, 不会阻塞, 与"都在等"矛盾.
- *持有并等待*: 每个线程等待时必已持有至少一个资源 (否则它没有可释放的东西, 不构成死锁链), 同时等在下一个.
- *不可抢占*: 若可强行夺走, 等待者直接取走持有者的资源, 链条断开.
- *循环等待*: 从死锁线程 $T_0$ 出发, 它在等 $r_0$, $r_0$ 被 $T_1$ 持有; $T_1$ 也在等 $r_1$, 被 $T_2$ 持有; 如此继续. 线程集有限 ⇒ 必回到某个已出现的线程, 形成环. $\blacksquare$

**逆命题不成立**: 四条同时成立**不一定**已死锁 (环上线程可能被外部事件救出, 或资源多实例). 但在**单实例资源 + 每线程至多等一个资源**下, 有环 **⇔** 死锁 (Lec09 已证).

---

## 9. 死锁预防 (Prevention): 各破一条 (p.7–12)

### 9.1 破循环等待: 锁的全局全序 (total ordering)

**最实用, 最常被采用**的技术: 写加锁代码时**永不**制造循环等待, 最直接的做法是给**锁获取**规定一个**全序 (total order)**:

```c
// 全序: L1 < L2, 任何线程都按此顺序获取
lock(L1);
lock(L2);
...
unlock(L2);
unlock(L1);
```

**为什么有效**: 假设存在环, 环上必有某线程先拿"较大"的锁再等"较小"的锁, 违反全序 ⇒ 矛盾.

复杂系统锁远多于两把, 全序难做 (也可能没必要), 于是用**偏序 (partial ordering)**: 只对**确实可能一起被请求**的锁规定相对顺序.

**Linux 实例** [T+94] (v5.2, `mm/filemap.c` 顶部注释): 列出 **10 组**获取顺序, 既有简单如 `i_mutex` before `i_mmap_rwsem`, 也有复杂如 `i_mmap_rwsem` before `private_lock` before `swap_lock` before `i_pages lock`.

**代价**: 全序与偏序都需要**仔细设计**加锁策略, 且顺序只是**约定** — 一个粗心的程序员就能绕过它. 锁顺序还要求对整个代码库及其调用关系有深入理解; **一处失误**就可能招来那个"D"字开头的词 (书上脚注: "D" stands for "Deadlock").

### 9.2 TIP: 按锁地址排序 (Enforce Lock Ordering by Lock Address)

有些函数必须一次拿两把锁, 如 `do_something(mutex_t *m1, mutex_t *m2)`. 若代码**总是**先 `m1` 后 `m2` (或总反之), 仍可能死锁: 一个线程传 `(L1, L2)`, 另一个传 `(L2, L1)`.

**技巧**: 用**锁的地址**定序, 按地址**高到低**获取:

```c
if (m1 > m2) {              // grab in high-to-low address order
    pthread_mutex_lock(m1);
    pthread_mutex_lock(m2);
} else {
    pthread_mutex_lock(m2);
    pthread_mutex_lock(m1);
}
// Code assumes that m1 != m2 (not the same lock)
```

无论调用者以什么顺序传参, 函数**总是按同一全局顺序**拿锁 ⇒ 无环 ⇒ 无死锁. 书上称这是"简单而高效的无死锁多锁获取实现".

**两个必须写清的假设**: (1) `m1 != m2` — 同一把非递归互斥锁重复 `lock` 会**自死锁**; (2) 比较的是**地址**, 与锁的语义无关, 所以这是**纯机制**技巧, 不需要理解业务.

### 9.3 破持有并等待: 一次性原子地拿全部锁

```c
pthread_mutex_lock(prevention);   // begin acquisition: 全局"预防锁"
pthread_mutex_lock(L1);
pthread_mutex_lock(L2);
...
pthread_mutex_unlock(prevention); // end
```

**为什么有效**: 先拿 `prevention`, 保证整个多锁获取期间不会有不合时宜的切换插进来 (别人拿锁也得先拿它). 于是没人"持有一部分锁再等". 即使另一线程以**不同顺序**拿 `L1`, `L2`, 也没问题 — 它拿锁时同样持着 `prevention`.

**缺点**: (1) **封装又反噬** — 调用例程时必须**预先知道**它内部要拿哪些锁并提前全部拿到; (2) **降低并发** — 所有锁必须 **early on (at once)** 拿到, 持锁时间变长 ⇒ 等待变多.

### 9.4 破不可抢占: `trylock` + 回退

`pthread_mutex_trylock()`: 锁**可用**则拿到并返回成功; **被占**则返回错误码 (不阻塞). 用它可写出**无死锁, 对顺序鲁棒**的协议:

```c
top:
pthread_mutex_lock(L1);
if (pthread_mutex_trylock(L2) != 0) {   // L2 被占? 不阻塞
    pthread_mutex_unlock(L1);           // 释放已持有的 L1
    goto top;                            // 退回起点重试
}
```

另一线程即使按**相反顺序** (`L2` 然后 `L1`) 走同一协议, 程序仍无死锁.

**新问题 — 活锁 (livelock)**: 两线程可能**反复**同时走到这段代码, **反复**拿不全两把锁. 都在跑 (所以**不是**死锁), 但**没有进展**. 缓解: 回退前加**随机延迟**, 降低反复互相干扰的概率.

**两个诚实的说明**: (1) 封装问题依旧 — 若锁藏在被调例程里, "跳回开头"很难实现; 若沿途还获取了别的资源 (例如 `malloc` 了内存), 失败时必须**仔细释放**再回到 `top`. (2) 它**没有真正**增加抢占 (强行夺锁), 而是让开发者**优雅地放弃自己**的持有; 但很实用. **适用范围**: 锁就在本函数内的场景 (如 Java vector 方法).

### 9.5 破互斥: 无锁 (lock-free) 数据结构

最后一条思路: **干脆不要互斥**. Herlihy [H91, H93] 的想法是用**硬件强指令**构造**不用锁**的数据结构 — 这类方法叫 **无锁 (lock-free)**, 更强形式叫 **无等待 (wait-free)**.

**(a) compare-and-swap (CAS)** — 一条**原子**的"读—比较—条件写":

```c
// 教材代码: compare-and-swap 的语义 (硬件原子执行)
int CompareAndSwap(int *address, int expected, int new) {
    if (*address == expected) {     // 当前值仍等于我读到的旧值
        *address = new;             // 才写入新值
        return 1;                   // success
    }
    return 0;                       // failure: 期间被别人改过
}
```

**(b) 用 CAS 做原子自增**:

```c
// 教材代码: 用 CAS 实现原子加 (无锁)
void AtomicIncrement(int *value, int amount) {
    do {
        int old = *value;                                     // 读当前值
    } while (CompareAndSwap(value, old, old + amount) == 0);  // 失败就重试
}
```

**为什么正确**: 每轮重试都**重新读** `old`. CAS 只在"内存值仍等于本轮读到的 `old`"时成功, 此时写入 `old + amount` 正是"在当前值上加 amount". 期间有人改过则 CAS 失败, 循环重读 ⇒ 不丢更新. **代价**: 无锁 ⇒ 无死锁, 但**活锁仍可能**.

**(c) 链表头插: 有竞态 → 加锁 → 无锁**

```c
// 教材代码 (第一版): 朴素头插 -- 有 race condition
void insert(int value) {
    node_t *n = malloc(sizeof(node_t));
    assert(n != NULL);
    n->value = value;
    n->next = head;    // ① 新节点指向当前头
    head = n;          // ② 把头换成新节点
}
```

**bug 在哪**: 两线程同时插入时可能都读到**同一个旧头**, 各自令 `n->next = 旧头`, 再各自写 `head`; 后写者覆盖前写者 ⇒ **前一个节点丢失**. 结果依赖交错, 不保证两个节点都在链表里.

```c
// 教材代码 (第二版): 用锁保护临界区
void insert(int value) {
    node_t *n = malloc(sizeof(node_t));
    assert(n != NULL);
    n->value = value;
    pthread_mutex_lock(listlock);   // begin critical section
    n->next = head;
    head = n;
    pthread_mutex_unlock(listlock); // end critical section
}
```

**书上脚注的问题**: 为何锁拿得这么晚 (不在入口就拿)? 因为 `malloc` **不需要**保护 (分配库自己线程安全), 早拿锁只会拉长临界区. 这写法**假设** `malloc` 线程安全 (现代 `malloc` 确实如此).

```c
// 教材代码 (第三版): 无锁头插 (lock-free)
void insert(int value) {
    node_t *n = malloc(sizeof(node_t));
    assert(n != NULL);
    n->value = value;
    do {
        n->next = head;                                  // 读当前头
    } while (CompareAndSwap(&head, n->next, n) == 0);    // 头没变才换上
}
```

**为什么正确**: CAS 把"检查头是否仍是我读到的那个"与"更新头"合并成原子操作. 若期间别人换过头, CAS 失败, 循环**用新头重试** (重新执行 `n->next = head`). 于是每次成功都建立在"我看到的头就是当时的头"之上, 不丢节点.

**局限**: 做一个能**插入, 删除, 查找**的无锁链表**远非易事** (删除涉及"节点被回收但别人还持有指针"等难题), 详见 [H01, H91, H93].

---

## 10. 通过调度避免死锁 (Avoidance via Scheduling) (p.12–13)

**避免 (avoidance)** 不改造加锁代码, 而是要求**全局知识** (知道各线程**可能**拿哪些锁), 再**调度**它们使死锁不可能发生.

### 10.1 例 1: 两处理器, 四线程

已知 T1, T2 会拿 `L1` 与 `L2`; T3 只拿 `L2`; T4 不拿锁.

| | T1 | T2 | T3 | T4 |
|---|---|---|---|---|
| L1 | yes | yes | no | no |
| L2 | yes | yes | yes | no |

**只要 T1 与 T2 不同时跑, 就不会死锁**. 一种合法排布:

| 时间 | CPU 1 | CPU 2 |
|---|---|---|
| 第一段 | T1 | T3 |
| 第二段 | T2 | T4 |

**关键观察**: `(T3, T1)` 或 `(T3, T2)` **重叠是安全的**: T3 只拿一把锁, 永远无法构成环 (环至少需要两线程各持一把并互等).

### 10.2 例 2: 竞争更激烈

T1, T2, T3 **都**要拿 `L1` 和 `L2`; T4 不拿锁.

| 时间 | CPU 1 | CPU 2 |
|---|---|---|
| 第一段 | T1 | T4 |
| 第二段 | T2 | (空) |
| 第三段 | T3 | (空) |

即把 T1, T2, T3 **全排到同一处理器串行跑**. **代价**: **静态调度 (static scheduling)** 变**保守**, 本来能并行的三个任务被迫串行, 总时间**显著变长**. 书上原话: "the fear of deadlock prevents us from doing so, and the cost is performance."

### 10.3 Dijkstra 银行家算法 (Banker's Algorithm)

最著名的**避免**算法是 **Dijkstra 的银行家算法 (Banker's Algorithm)** [D64]: 每次分配前判断"分配后系统是否仍处于安全状态", 只有安全才分配. **两个致命限制**: (1) 只适用于**极有限的环境** (如**嵌入式系统 (embedded system)**, 你完全知道要跑哪些任务, 各需哪些锁); (2) **限制并发**. 故**调度避免不是通用方案**. 完整数据结构, 安全性算法与手算例子见 `Lec/Lec09 deadlock/Lec09 deadlock 讲义.md` §7 (含 2023 Final 风格的多资源算例).

> **TIP: DON'T ALWAYS DO IT PERFECTLY (Tom West's Law)**
> Tom West (《Soul of a New Machine》[K81] 主角) 的名言: **"Not everything worth doing is worth doing well"**. 若坏事**很少**发生且**代价小**, 就不该花大力气防它; 若你在造航天飞机, 出事代价是爆炸, 这条建议**不适用**. 有读者反对说这是提倡平庸 — 但工程现实 (截止日期, 资源约束) 决定了你永远要在"哪些做好, 哪些先放下"之间选择, 难的是**知道何时该做哪样**.

---

## 11. 检测与恢复 (Detect and Recover) (p.13–14)

最后一条通用策略: **允许死锁偶尔发生**, 检测到它时再采取行动.

**为什么可行**: 若 OS **一年**才死锁一次, 你**重启**就好. 死锁若罕见, 这种"非解"其实**很务实** (Tom West's Law 的又一应用).

**数据库系统的做法**: (1) **死锁检测器 (deadlock detector)** 周期性运行, 构建**资源图 (resource graph)**; (2) 检查是否有**环**; (3) 有环则系统需**重启**; (4) 若重启前需修数据结构, 可能要**人工介入**. 更多细节见 [B+87, K87].

**与 Lec09 §8 的对应**: 检测 = 建资源分配图找环; 恢复 = 终止环上进程 / 回滚. 本章额外强调**成本判断**: 检测有开销, 所以**周期性**而非持续; 恢复可能**破坏性**, 所以先算代价.

---

## 12. §32.4 小结 (p.14)

| 类别 | 特征 | 应对 |
|---|---|---|
| 非死锁: 原子性违反 | 本应原子的一段被拆开 | **加锁**包住整段 (全量加锁) |
| 非死锁: 顺序违反 | A 应先于 B, 但没强制 | **CV / 信号量** + 状态变量 |
| 死锁 | 循环等待 | **小心设计 + 锁获取顺序**; 无锁结构; 调度避免; 检测恢复 |

**书上的总结**: 非死锁 bug 出奇地常见, 但通常**更容易修**. 死锁与并发本身一样古老, 相关论文数以百计; 实践中**最好的解法**是**小心, 制定一个锁获取顺序, 从而一开始就预防死锁**. **无等待 (wait-free)** 方法有前途 (一些结构已进入常用库与 Linux), 但**缺乏通用性**, **开发复杂**会限制其价值. 也许**最好的解法是新的并发编程模型**: 在 **MapReduce** [GD02] 里, 程序员可描述某类并行计算而**完全不用锁**. 最后一句值得抄下: **"Locks are problematic by their very nature; perhaps we should seek to avoid using them unless we truly must."**

---

## 13. Homework (Code): 五个 `vector_add()` 变体 (p.16)

Homework 用简化的 **vector 对象** (`add()` + `init()`) 演示五种处理死锁的方式. 共享脚手架: `common_threads.h` (pthread 包装宏, 失败即 `assert`), `vector-header.h` (`VECTOR_SIZE = 100`, `vector_t` = 一把锁 + 100 个 `int`), `main-header.h` (全局参数), `main-common.c` (`main` + 参数解析 + `worker`).

`worker()` 每轮从 `args` 决定 `add(v0, v1)` 的顺序; `-d` 让**奇数号线程**反序, `-p` 让每线程用**自己的一对**向量, `-n` 线程数, `-l` 循环数, `-t` 计时, `-v` 详细输出:

```c
// main-common.c 的 worker(): 每轮调 vector_add, 各变体只改 vector_add
void *worker(void *arg) {
    thread_arg_t *args = (thread_arg_t *) arg;
    int i, v0, v1;
    for (i = 0; i < loops; i++) {
        if (args->vector_add_order == 0) { v0 = args->vector_0; v1 = args->vector_1; }
        else                             { v0 = args->vector_1; v1 = args->vector_0; }
        print_info(0, args->tid, v0, v1);   // -v: "->add(v0,v1)"
        vector_add(&v[v0], &v[v1]);         // 关键: 各变体不同
        print_info(1, args->tid, v0, v1);   // -v: "<-add(v0,v1)"
    }
    return NULL;
}
```

### 13.1 变体 1: `vector-deadlock.c` — 天真地"dst 先 src"

```c
void vector_add(vector_t *v_dst, vector_t *v_src) {
    Pthread_mutex_lock(&v_dst->lock);          // 先目的
    Pthread_mutex_lock(&v_src->lock);          // 后源
    int i;
    for (i = 0; i < VECTOR_SIZE; i++)
        v_dst->values[i] = v_dst->values[i] + v_src->values[i];
    Pthread_mutex_unlock(&v_dst->lock);
    Pthread_mutex_unlock(&v_src->lock);
}
```

**Figure 32.6 的翻版**: 一个线程调 `add(v1, v2)` (先锁 1 后锁 2), 另一个调 `add(v2, v1)` (先锁 2 后锁 1); `-d` 正是制造这种交叉, `-l` 调大 ⇒ 窗口变多 ⇒ 更可能死锁.

### 13.2 变体 2: `vector-global-order.c` — 按地址全序

```c
void vector_add(vector_t *v_dst, vector_t *v_src) {
    if (v_dst < v_src) {                       // 目的地址小: 先 dst 后 src
        Pthread_mutex_lock(&v_dst->lock);
        Pthread_mutex_lock(&v_src->lock);
    } else if (v_dst > v_src) {                // 目的地址大: 先 src 后 dst
        Pthread_mutex_lock(&v_src->lock);
        Pthread_mutex_lock(&v_dst->lock);
    } else {                                   // special case: 同一个向量
        Pthread_mutex_lock(&v_src->lock);      // 只锁一次, 防自死锁
    }
    int i;
    for (i = 0; i < VECTOR_SIZE; i++)
        v_dst->values[i] = v_dst->values[i] + v_src->values[i];
    Pthread_mutex_unlock(&v_src->lock);
    if (v_dst != v_src)                        // 同一向量时只解一次
        Pthread_mutex_unlock(&v_dst->lock);
}
```

**为什么无死锁**: §9.2 的按地址排序. 无论 `-d` 与否, 函数对任意两个向量都按**地址从小到大**拿锁 ⇒ 无环. **为什么有 `same vector` 特例**: 若 `v_dst == v_src`, 两把锁其实是**同一把**; 非递归互斥锁第二次 `lock` 会**永久阻塞** = **自死锁 (self-deadlock)**, 所以特例只锁一次, 只解一次. (`v1 + v1` 的语义是每元素翻倍, 逻辑合法.)

### 13.3 变体 3: `vector-try-wait.c` — trylock + 回退

```c
int retry = 0;

void vector_add(vector_t *v_dst, vector_t *v_src) {
  top:
    if (pthread_mutex_trylock(&v_dst->lock) != 0) {   // 目的锁被占: 直接重试
        goto top;                                     // 首次 try 其实可换成 lock
    }
    if (pthread_mutex_trylock(&v_src->lock) != 0) {   // 源锁被占
        retry++;                                      // 记一次失败
        Pthread_mutex_unlock(&v_dst->lock);           // 退回已持有的锁
        goto top;                                     // 从头再来
    }
    int i;
    for (i = 0; i < VECTOR_SIZE; i++)
        v_dst->values[i] = v_dst->values[i] + v_src->values[i];
    Pthread_mutex_unlock(&v_dst->lock);
    Pthread_mutex_unlock(&v_src->lock);
}
```

**书上问: 第一次 `trylock` 真的需要吗?** 不需要 — 那时**没有持有任何锁**, "拿不到就重来"与"阻塞等待"等价, 用 `lock` 语义更清楚也更省 CPU. 只有**第二次**必须 `trylock` (否则退化成变体 1 而死锁). **retry 计数**反映**竞争强度**: `-n` 越大, 重试越多; 代价是忙等与可能的**活锁**.

### 13.4 变体 4: `vector-avoid-hold-and-wait.c` — 全局预防锁

```c
pthread_mutex_t global = PTHREAD_MUTEX_INITIALIZER;  // 让"获取多锁"变原子

void vector_add(vector_t *v_dst, vector_t *v_src) {
    Pthread_mutex_lock(&global);               // 进入"获取区"
    Pthread_mutex_lock(&v_dst->lock);
    Pthread_mutex_lock(&v_src->lock);
    Pthread_mutex_unlock(&global);             // 拿到后立刻放掉 global
    int i;
    for (i = 0; i < VECTOR_SIZE; i++)
        v_dst->values[i] = v_dst->values[i] + v_src->values[i];
    Pthread_mutex_unlock(&v_dst->lock);
    Pthread_mutex_unlock(&v_src->lock);
}
```

**主要问题**: `global` 是**单点串行化** — 所有线程的**锁获取阶段**被迫排队, 于是即使 `-p` (各线程用不同向量, 本该完全并行) 也会在 `global` 上撞车, 吞吐随线程数增加**不升反降**. 它**也没有消除死锁风险**: 只有**所有**多锁获取都走 `global` 时才安全.

### 13.5 变体 5: `vector-nolock.c` — 无锁 fetch-and-add

```c
// taken from https://en.wikipedia.org/wiki/Fetch-and-add
int fetch_and_add(int *variable, int value) {
    asm volatile("lock; xaddl %%eax, %2;"       // x86: 带 lock 前缀的原子 exchange-and-add
                 :"=a" (value)                  // 输出: eax (加之前的旧值)
                 :"a" (value), "m" (*variable)  // 输入: eax = value, 内存操作数
                 :"memory");                    // 告诉编译器内存被改过
    return value;
}

void vector_add(vector_t *v_dst, vector_t *v_src) {
    int i;
    for (i = 0; i < VECTOR_SIZE; i++)
        fetch_and_add(&v_dst->values[i], v_src->values[i]);  // 逐元素原子加
}
```

**语义是否与其它版本完全相同?** **不同**, 两处差异: (1) **没有整体原子性** — 其它版本把 100 个元素的累加包成**一个**临界区, 这里每个元素各自原子, **中间状态可见** (另一线程可能在 `i = 50` 时读到"前 50 个已加, 后 50 个没加"); (2) 若源向量会被别的线程同时改, 逐元素读到的源值可能来自**不同时刻** (跨元素撕裂读), 加锁版看到的是**一致快照**. **性能**: `-p` (无竞争) 时最好; 无 `-p` (强竞争) 时**缓存行争用 (cache-line contention)** 会让它退化 — `xadd` 每次都锁缓存行.

### 13.6 十个 Homework 问题的答案要点

| 问题 | 要点 |
|---|---|
| 1. `-n 2 -l 1 -v` 输出每次变? | 调度不确定 ⇒ `->add` / `<-add` 的交错次序不同 |
| 2. 加 `-d` 并调大 `-l`? | 更可能死锁, 但**不保证**每次死锁 (窗口概率) |
| 3. `-n` 有保证不死锁的值? | `-n 1` 只有一个线程; `-n >= 2` + `-d` 都可能 |
| 4. global-order 为何无死锁? 同向量特例? | 按地址全序拿锁; 同一把锁重复 `lock` 会自死锁 |
| 5. `-t -n 2 -l 100000 -d` 多久? | 比加锁版慢/不稳定; 循环与线程增加 ⇒ 时间近线性增长 |
| 6. `-p` 呢? | 各线程操作**不同**向量 ⇒ 无竞争, 应接近线性加速 |
| 7. try-wait 首次 `trylock` 必要? 快吗? | 不必要; 比全局顺序慢 (忙等); `-n` 增大 ⇒ retry 暴增 |
| 8. avoid-hold-and-wait 主要问题? | 全局锁串行化所有获取; 有/无 `-p` 都慢 |
| 9. nolock 语义一样吗? | 不一样: 无整体原子性 (逐元素), 读者可见中间状态 |
| 10. 性能比较? | 无竞争时无锁最快; 强竞争时 `xadd` 缓存行争用, 未必赢 |

> **一句话记住五个变体**: 天真顺序 (会死锁) → 地址全序 (预防, 最实用) → trylock (预防, 会忙等) → 全局锁 (预防, 牺牲并行) → 无锁 (破互斥, 语义变了).

---

## 14. 术语对照

| 中文 | English | 含义 / 本章位置 |
|---|---|---|
| 并发 bug | concurrency bug | 只在特定交错下才触发的缺陷; §32.1 |
| 原子性违反 | atomicity violation | 本应原子的一段被拆开; §3 |
| 顺序违反 | order violation | A 应先于 B 的顺序未被强制; §4 |
| 可串行化 | serializability | 并发效果等价于某个串行顺序; §3.2 |
| 原子性假设 | atomicity assumption | 程序员默认为真的"不会被插"假设; §3.2 |
| 交错 | interleaving | 多线程指令的交替次序; 全章 |
| 恶意交错 | adversarial interleaving | 最坏情形的调度次序; §3.2 |
| 死锁 | deadlock | 互相等待, 谁也不能前进; §6 |
| 活锁 | livelock | 都在跑但无进展 (trylock 反复失败); §9.4 |
| 自死锁 | self-deadlock | 同一线程重复锁同一非递归锁; §13.2 |
| 互斥 | mutual exclusion | 四条件之一; §8 |
| 持有并等待 | hold-and-wait | 四条件之一; §8 |
| 不可抢占 | no preemption | 四条件之一; §8 |
| 循环等待 | circular wait | 四条件之一; §8 |
| 死锁预防 | deadlock prevention | 破坏四条件之一; §9 |
| 死锁避免 | deadlock avoidance | 靠全局知识调度绕开; §10 |
| 死锁检测与恢复 | detect and recover | 允许发生, 事后处理; §11 |
| 全序 / 偏序 | total / partial ordering | 锁获取顺序的两级强度; §9.1 |
| 资源分配图 | resource allocation graph | 有环表示死锁; §6.3 |
| 银行家算法 | Banker's Algorithm | Dijkstra 的经典避免算法; §10.3 |
| 无锁 / 无等待 | lock-free / wait-free | 不用锁的数据结构; §9.5 |
| 比较并交换 | compare-and-swap (CAS) | 硬件原子指令; §9.5 |
| 静态调度 | static scheduling | 运行前定死谁在哪个 CPU; §10.2 |

---

## 15. 与课件的衔接 (Lec08 / Lec09)

| 本章 | 课件 | 关系 |
|---|---|---|
| §3 原子性违反 | Lec08 临界区 / 互斥 | 本章给"为什么需要临界区"的实证案例 |
| §4 顺序违反 | Lec08 条件变量 / `join` | "CV 用来强制顺序"的最小例子 |
| §8 四条件 | Lec09 §4 四条件 | 同一组条件; 课件补**资源分配图**判据 |
| §9.1 全序 | Lec09 §3.1 预防-全序; §5.2 哲学家破环 | 本章补 Linux 实例与**按地址排序** |
| §9.3 一次性获取 | Lec09 §3.2 破坏持有并等待 | 同构; 本章补"降低并发"的代价 |
| §9.4 trylock | Lec09 §3.3 破坏不可抢占 | 同构; 本章明确"不是真抢占" |
| §9.5 无锁 CAS | Lec08 §5.2 CAS / 自旋; Lec09 §3.4 | 本章补链表头插的三个版本 |
| §10 调度避免 | Lec09 §4 + §7 银行家 | 本章只讲定位; **数字算例在 Lec09 讲义** |
| §11 检测恢复 | Lec09 §8 检测与恢复 | 同构; 本章补数据库实践与成本判断 |

**Final 提示 (2023 Q2 风格)**: 判断/选择题常考「单核解法不能自动拿到多核」「写者要独占」「信号量记计数而 CV 不记」「`sem_wait/post` 不必同线程」. §3.3, §4.3, §9.4 正好是这些判断的**反例素材库**.

---

## 16. 自检清单

1. 能不看书画出 Figure 32.2 的**四步交错表**, 并指出第几步崩溃.
2. 能说出两类非死锁 bug 的**形式定义**, 并各举一个本章之外的例子.
3. 能解释「只给 t1 加锁, 不给 t2 加锁」为什么等于没加.
4. 能默写 Coffman **四条件**, 并给出**必要性证明**骨架.
5. 能判断"先 A 后 B / 先 B 后 A"的两段加锁代码**是否必然**死锁; 若不一定, 说明需要什么交错.
6. 能写出**按地址排序**的 `do_something(m1, m2)`, 并说明 `m1 == m2` 时为何不行.
7. 能解释 trylock 方案的**活锁**, 以及随机延迟为什么能缓解.
8. 能写出 CAS 版的 `AtomicIncrement` 与链表头插, 并说明"失败重试"为何不丢更新.
9. 能说明调度避免为什么**牺牲并行**, 以及它为什么**不是**通用方案 (银行家算例在 Lec09).
10. 能区分**死锁 / 活锁 / 饥饿**三种"不前进".
