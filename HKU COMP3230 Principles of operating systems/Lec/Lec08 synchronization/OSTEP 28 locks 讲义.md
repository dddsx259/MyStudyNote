# OSTEP Ch.28 -- Locks: 锁

- **来源**: `Lec/Lec08 synchronization/OSTEP 28 locks.pdf` (22 页; 原书 `threads-locks.pdf`)
- **课程**: COMP3230B Principles of Operating Systems (HKU); 对应 `Lec/Lec08 synchronization/Lec08 synchronization.pdf` 的 locks 部分
- **原书**: OSTEP Ch.28, §28.1-§28.17 (本章 **全章** 入库, 含旧版讲义跳过的 §28.10 LL/SC, §28.11 Fetch-and-Add, §28.15 futex, §28.16 两阶段锁)
- **在线**: http://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks.pdf
- **官方代码**: https://github.com/remzi-arpacidusseau/ostep-code/tree/master/threads-locks
- **本章 Figure**: 28.1-28.10 (共 10 张; 全部讲解)
- **本章教材代码**: Fig 28.1 单 flag 失败锁, Fig 28.3 Test-and-Set 自旋锁, Fig 28.4 CAS, Fig 28.5 LL/SC, Fig 28.6 用 LL/SC 造锁, Fig 28.7 ticket lock, Fig 28.8 yield 版, Fig 28.9 队列 + park/unpark 版, Fig 28.10 Linux futex 锁; 另含 Peterson 算法全文. **全部原文入库并加注**, 另补一份可直接编译运行的同语义程序 (TAS + ticket lock) 与两阶段锁核心片段.

> 一句话: 锁是一个**变量**, 只有 `available` / `held` 两个状态; 用普通 load/store 实现不了互斥, 必须靠**硬件原子指令 (Test-and-Set, Compare-and-Swap, LL/SC, Fetch-and-Add)**; 硬件原语能保证正确, 但**自旋**在单核与高争用下浪费 CPU, 于是要在**操作系统支持**下把等待者**睡眠**并放进**队列**, 由 `unlock` 直接**移交 (handoff)** 给下一个线程; 现代锁是「**硬件原语 + OS 支持**」的混合体 (futex, 两阶段锁).

---

## 0. 一页速览

| 节 | 主题 | 要点 |
|---|---|---|
| §28.1 | 锁的基本思想 | `lock()`/`unlock()` 包住临界区; 锁状态 = available / acquired |
| §28.2 | Pthread 锁 | `pthread_mutex_t`; 粗粒度 vs 细粒度 |
| §28.3 | 造锁需要什么 | 硬件原子指令 + OS 支持; Crux: 如何高效 |
| §28.4 | 评估锁 | 正确性 (互斥), 公平性 (无饥饿), 性能 (无争用/单核/多核) |
| §28.5 | 关中断 | 单核简单; 多核无效; 信任问题; 中断丢失 |
| §28.6 | 只用 load/store | 单 flag: test 与 set 之间有窗口 ⇒ 双线程都进临界区 |
| §28.7 | Test-and-Set | 原子「读旧值 + 写新值」; 自旋锁正确; 需抢占式调度 |
| §28.8 | 评估自旋锁 | 正确; 不公平; 单核浪费 $N-1$ 个时间片, 多核且短临界区尚可 |
| §28.9 | Compare-and-Swap | 条件更新; 比 TAS 更强; 可做 lock-free |
| §28.10 | LL/SC | load-linked + store-conditional; 仅当期间无写才成功 |
| §28.11 | Fetch-and-Add | 原子加一并返回旧值; ticket lock 保证**有界等待** |
| §28.12 | 自旋太多 | 硬件不够, 必须请 OS 帮忙 |
| §28.13 | yield | 自旋时让出 CPU; 两线程有效; 100 线程仍有上下文切换开销; 不防饥饿 |
| §28.14 | 队列 + park | guard 自旋锁保护 flag + queue; `unpark` 直接传锁; `setpark` 防 wakeup/waiting race |
| §28.15 | futex | 一个整数同时编码「锁是否被持有」与「等待者数」; 快路径只做一次原子操作 |
| §28.16 | 两阶段锁 | 先自旋一段, 拿不到再睡眠; 混合方案 |
| §28.17 | 总结 | 硬件原语 + OS 支持 = 现代锁 |

---

## 1. §28.1 锁的基本思想 (p.1-2)

### 1.1 要解决的问题

并发编程的根本问题: 我们想**原子地**执行一串指令, 但单处理器上的**中断 (interrupt)** 或多核上的**并行执行**让这做不到. 典型的临界区是:

```c
balance = balance + 1;
```

它看起来是一条语句, 实际是「load, add, store」三步. 两个线程交错时, 两次 load 都读到旧值, 两次 store 只留下后一个, 于是一次更新丢失.

### 1.2 锁的语义

**锁 (lock)** 是一个**变量**, 保存锁在某一瞬间的状态:

- **available (unlocked / free)**: 没有线程持有.
- **acquired (locked / held)**: **恰有一个**线程持有, 该线程称为 **持有者 (owner)**, 应当正在临界区内.

```c
lock_t mutex;              // 全局分配的锁变量
// ...
lock(&mutex);
balance = balance + 1;     // 临界区
unlock(&mutex);
```

`lock()` 的语义:

- 锁空闲 ⇒ 调用线程取得锁, 成为 owner, 进入临界区.
- 锁被他人持有 ⇒ `lock()` **不返回**, 直到锁被释放; 其他线程因此进不了临界区.

`unlock()` 的语义:

- 锁变回 free.
- 若无等待者, 状态就停在 free.
- 若有等待者 (卡在 `lock()` 里), 其中一个会 (最终) 注意到状态变化, 取得锁并进入临界区.

除了状态, 锁的数据结构里通常还藏「谁持有」「等待队列」等信息, 但这些对锁的用户**不可见**.

### 1.3 锁把一部分调度权还给程序员

通常线程由程序员创建, 由 OS **任意**调度. 锁让程序员能说: 「这段代码里**至多一个**线程活跃」. 这把传统 OS 调度的混乱, 变成一种可控的活动.

### 1.4 一个需要记住的边界

锁只保证**互斥**, 不保证**顺序**, 也不保证**公平**. 「A 先 `lock` 就一定先拿到」是错的; 具体谁下一个拿, 取决于实现 (自旋, 队列, 调度器). 这一点在后面评估锁时会反复出现.

---

## 2. §28.2 Pthread 锁 (p.2)

POSIX 把锁叫 **mutex**, 因为它提供线程间的**互斥 (mutual exclusion)**: 一个线程在临界区里, 就把其他线程排除在外, 直到它完成.

```c
pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;

Pthread_mutex_lock(&lock);        // wrapper; 失败则退出
balance = balance + 1;
Pthread_mutex_unlock(&lock);
```

注意 POSIX 版本**把锁变量传进去**, 而不是用全局唯一的一把锁. 这不是语法装饰, 而是并发设计:

- **粗粒度锁 (coarse-grained locking)**: 一把大锁保护所有临界区. 简单, 但任何时刻只有一个线程能进任何临界区, 并发度低.
- **细粒度锁 (fine-grained locking)**: 不同数据/结构用不同锁. 并发度高, 但要小心**死锁** (加锁顺序) 与**一致性** (该用一把锁保护的东西被拆开).

---

## 3. §28.3 如何造一把锁 (p.3)

> **CRUX: HOW TO BUILD A LOCK (如何造锁)**
> How can we build an efficient lock? Efficient locks provide mutual exclusion at low cost, and also might attain a few other properties we discuss below. What hardware support is needed? What OS support?

答案分两层:

1. **硬件**: 提供几条**原子指令**, 让「读旧值 + 写新值」这类复合操作不可分割.
2. **OS**: 提供**睡眠 / 唤醒**原语与队列管理, 让等锁的线程不要空烧 CPU.

后面几节就是按「硬件原语从弱到强, OS 支持从无到有」的顺序展开.

---

## 4. §28.4 评估锁 (p.3)

评估一把锁, 看书上给的三个标准.

### 4.1 正确性 (correctness)

锁是否真的提供**互斥**? 是否阻止多个线程同时进入临界区? 这是**一票否决**的指标: 不正确, 其他都不用谈.

### 4.2 公平性 (fairness)

争用的线程是否都有公平机会拿到锁? 更极端的问法: **是否有线程会饥饿 (starve)**, 永远拿不到?

### 4.3 性能 (performance)

分三种场景, 因为结论可能完全相反:

| 场景 | 问题 | 典型结论 |
|---|---|---|
| 无争用 (uncontended) | 单线程反复 lock/unlock, 开销多大? | 越简单越好, 最好一条原子指令 |
| 单 CPU 多线程争用 | 持锁者被抢占后会怎样? | 自旋会浪费整个时间片 |
| 多 CPU 多线程争用 | 自旋等另一个核上的短临界区值不值? | 短临界区时自旋反而合理 |

> **命题 28.1 (三准则互相拉扯) (自拟)**
> **假设**: 锁的实现只能占少量指令, 且没有无限的硬件资源.
> **结论**: 不存在一种实现在三种性能场景下都最优; 「正确 + 公平 + 快」通常要在具体负载下折中 (自旋 vs 睡眠, 公平 vs 吞吐).
> **证明思路**: 自旋省去上下文切换但浪费 CPU; 睡眠省 CPU 但切换有开销; 队列保证公平但增加临界区内的簿记. 三者的代价发生在不同场景, 无法同时消除.
> **来源**: OSTEP 28 §28.4-§28.17 的展开逻辑.

---

## 5. §28.5 控制中断 (p.4-5)

最早的互斥方案: 在临界区内**关中断 (disable interrupts)**. 这是为**单处理器**发明的.

```c
void lock() {
    DisableInterrupts();
}
void unlock() {
    EnableInterrupts();
}
```

单核上, 关中断后临界区不会被打断, 执行起来「像」原子的.

**优点**: 简单. 不用挠头就能明白为什么有效.

**缺点**:

1. **信任问题**: 这要求允许**任意调用线程**执行特权操作 (开关中断). 贪婪的程序可以在开始时就 `lock()` 从而垄断 CPU; 恶意程序可以 `lock()` 后死循环, OS 永远拿不回控制, 只能重启系统. 把通用同步建立在「信任所有应用」上, 方向就错了.
2. **多核无效**: 多个线程在不同 CPU 上跑, 各自尝试进同一个临界区; 关中断只影响本核, 别的核照样进.
3. **中断丢失**: 长时间关中断会让设备完成信号被错过. 例如 CPU 错过了「磁盘读完成」, OS 就不知道该唤醒等这个读的进程.

**用途**: 仅在 OS **内部**有限场景使用 (OS 信任自己), 例如访问内核数据结构时短暂关中断. **不作为通用同步方案**.

---

## 6. §28.6 失败的尝试: 只用 load/store (p.5-6)

### 6.1 单 flag 方案 (Fig 28.1)

```c
typedef struct __lock_t { int flag; } lock_t;

void init(lock_t *mutex) {
    // 0 -> lock is available, 1 -> held
    mutex->flag = 0;
}

void lock(lock_t *mutex) {
    while (mutex->flag == 1)      // TEST the flag
        ;                         // spin-wait (do nothing)
    mutex->flag = 1;              // now SET it!
}

void unlock(lock_t *mutex) {
    mutex->flag = 0;
}
```

思路: 第一个线程 `lock()` 时看到 `flag == 0`, 跳出循环, 把它置 1; 后来的线程看到 1, 自旋等待.

### 6.2 正确性问题: 两个线程都进去了 (Fig 28.2)

设 `flag = 0` 开始, 交错如下:

```text
Thread 1                              Thread 2
call lock()
while (flag == 1)                     // flag = 0, 退出循环
interrupt: switch to Thread 2
                                      call lock()
                                      while (flag == 1)   // flag = 0, 也退出
                                      flag = 1;           // 置 1
interrupt: switch to Thread 1
flag = 1;                                                 // 也置 1
```

两个线程都看到 `flag == 0` 并都把它置 1, 于是**都进入临界区**. 根因是 `test` 与 `set` **不是原子的**: 中间可以插进另一个线程.

### 6.3 性能问题: 自旋

等待方不停地检查 `flag`, 这叫 **自旋等待 (spin-waiting)**. 在单核上尤其糟: 等待方等的那个持锁线程**根本没机会跑** (除非发生上下文切换), 自旋者的整个时间片都白烧.

> **TIP: 把并发想成一个恶意的调度器 (think about concurrency as a malicious scheduler)**
> 理解并发代码的办法: 假装自己是一个**恶意的调度器**, 专门在最不合适的时刻打断线程, 来破坏它们脆弱的同步尝试. 具体的交错序列也许概率很低, 但只要**可能**, 就足以证明方案不成立. 有时候要「恶意地思考」.

---

## 7. §28.7 用 Test-and-Set 构造自旋锁 (p.6-8)

### 7.1 测试并设置 (test-and-set, TAS) 指令

```c
int TestAndSet(int *old_ptr, int new) {
    int old = *old_ptr;    // 取旧值
    *old_ptr = new;        // 写新值
    return old;            // 返回旧值
}
```

关键是这三步由**一条指令原子完成**. 名字来自它的能力: 在「**测试**旧值」(返回它) 的同时「**设置**新值」.

各架构叫法不同: SPARC 叫 `ldstub` (`load/store unsigned byte`), x86 叫 `xchg` (`atomic exchange`) 的加锁版本.

### 7.2 自旋锁实现 (Fig 28.3)

```c
typedef struct __lock_t {
    int flag;
} lock_t;

void init(lock_t *lock) {
    // 0: lock is available, 1: lock is held
    lock->flag = 0;
}

void lock(lock_t *lock) {
    while (TestAndSet(&lock->flag, 1) == 1)
        ;                                 // spin-wait (do nothing)
}

void unlock(lock_t *lock) {
    lock->flag = 0;
}
```

### 7.3 正确性: 两种情况

- **锁空闲** (`flag = 0`): `TestAndSet(flag, 1)` 返回旧值 0, 调用者不进循环, 取得锁; 同时 `flag` 被原子地置 1.
- **锁被持有** (`flag = 1`): `TestAndSet` 返回 1, 调用者继续自旋; 每次还会把 1 再写回 1 (无变化). 直到持锁者 `unlock` 把 `flag` 置 0, 下一次 `TestAndSet` 才返回 0 并原子置 1, 取得锁.

**为什么正确**: 「测试旧值」与「设置新值」合成一条原子操作, 于是**只有一个**线程能把 `flag` 从 0 原子地改成 1. 其余线程必然看到旧值 1.

### 7.4 自旋锁与调度器

这种锁叫 **自旋锁 (spin lock)**: 最简单的一类锁, 拿不到就烧 CPU 循环. 要在**单核**上正确工作, 它要求**抢占式调度器 (preemptive scheduler)**: 靠定时器中断把持锁线程换下去, 否则自旋者永远等不到锁释放.

### 7.5 ASIDE: Peterson 算法 (历史)

在硬件原子指令普及之前, 人们用纯 load/store 实现两线程互斥. Dekker 在 1960 年代给出第一个解, Peterson 后来简化 [P81]:

```c
int flag[2];
int turn;

void init() {
    // indicate you intend to hold the lock w/ 'flag'
    flag[0] = flag[1] = 0;
    // whose turn is it? (thread 0 or 1)
    turn = 0;
}

void lock() {
    // 'self' is the thread ID of caller
    flag[self] = 1;                 // 表示自己想进
    turn = 1 - self;                // 把优先权让给对方
    while ((flag[1-self] == 1) && (turn == 1 - self))
        ;                           // 对方也想进且轮到自己时才等
}

void unlock() {
    // simply undo your intent
    flag[self] = 0;
}
```

`flag[i]` = 「线程 i 想进临界区」; `turn` = 「两线程都想进时谁让谁」. 书上的评价很直接: 这类「无硬件支持」的研究热过一阵, 但在**现代硬件的松散内存一致性模型 (relaxed memory consistency model)** 下不再可靠, 实际系统都用硬件原子指令.

---

## 8. §28.8 评估自旋锁 (p.9-10)

### 8.1 正确性

**通过**. 自旋锁只允许一个线程进入临界区.

### 8.2 公平性

**不通过**. 自旋锁**不提供任何公平性保证**; 在争用下, 某个线程可能一直自旋, 永远拿不到锁, 即**饥饿 (starvation)**.

### 8.3 性能

- **单 CPU**: 持锁线程在临界区内被抢占, 调度器可能让其余 $N-1$ 个线程各跑一个时间片; 每个都只会自旋, 直到持锁线程再次被调度. 这 $N-1$ 个时间片**全是浪费**.
- **多 CPU** (线程数约等于 CPU 数): 线程 A 在 CPU 1 持锁, 线程 B 在 CPU 2 自旋; 临界区通常很短, 锁很快释放, B 很快拿到. 自旋等待「另一个核上的短临界区」**不浪费多少周期**, 因此是有效的.

> **命题 28.2 (单核自旋的最坏浪费) (自拟)**
> **假设**: 单 CPU; 一个线程在临界区内被抢占; 其余 $N-1$ 个线程依次获得一个完整时间片, 每个时间片长度 $q$; 持锁线程在所有这些线程跑完之前不再被调度.
> **结论**: 纯自旋浪费的时间为 $(N-1)q$, 这段时间 CPU 没有推进任何有用工作.
> **证明思路**: 每个等待线程拿到 CPU 后只反复执行原子指令与跳转, 锁的持有者不在运行, 锁不可能释放; 故整个时间片都在空转.
> **来源**: OSTEP 28 §28.8 原文的 $N-1$ 论证.

---

## 9. §28.9 Compare-and-Swap (p.10-11)

### 9.1 比较并交换 (compare-and-swap, CAS) 的定义 (Fig 28.4)

```c
int CompareAndSwap(int *ptr, int expected, int new) {
    int original = *ptr;
    if (original == expected)
        *ptr = new;
    return original;
}
```

语义: 若 `*ptr == expected`, 就把它改成 `new`; 否则**什么都不做**; 无论哪种情况都返回**原值**, 让调用者知道成功与否. 整条操作原子. SPARC 叫 **compare-and-swap**, x86 叫 **compare-and-exchange**.

### 9.2 用 CAS 造锁

```c
void lock(lock_t *lock) {
    while (CompareAndSwap(&lock->flag, 0, 1) == 1)
        ;                                 // spin
}
```

`unlock` 与 TAS 版相同 (`flag = 0`). 逻辑: 若 `flag == 0` (期望值), 原子地换成 1, 取得锁; 否则返回 1, 继续自旋.

### 9.3 为什么说 CAS 更强

TAS 只会「无条件交换」; CAS 能做**条件更新**: 只有当前值等于期望值时才写. 这个能力可以拿来做 **无锁 (lock-free)** 数据结构 (如无锁链表, 无锁队列) 里的「比较后再改」. 但如果只用它做简单自旋锁, 行为与 TAS 版**完全相同**.

---

## 10. §28.10 Load-Linked / Store-Conditional (p.11-12)

### 10.1 链接加载 / 条件存储 (load-linked / store-conditional, LL/SC) (Fig 28.5)

有些平台 (MIPS, Alpha, PowerPC, ARM) 提供一对配合使用的指令:

```c
int LoadLinked(int *ptr) {
    return *ptr;
}

int StoreConditional(int *ptr, int value) {
    if (no update to *ptr since LL to this addr) {
        *ptr = value;
        return 1;               // success!
    } else {
        return 0;               // failed to update
    }
}
```

- **Load-linked (LL)**: 像普通 load 一样取值, 同时在硬件里「记住」这个地址.
- **Store-conditional (SC)**: 只有当「自上次 LL 以来该地址没有被别人写过」时才写入并返回 1; 否则不写, 返回 0.

### 10.2 用 LL/SC 造锁 (Fig 28.6)

```c
void lock(lock_t *lock) {
    while (1) {
        while (LoadLinked(&lock->flag) == 1)
            ;                            // spin until it's zero
        if (StoreConditional(&lock->flag, 1) == 1)
            return;                      // if set-to-1 was success: done
        // otherwise: try again
    }
}

void unlock(lock_t *lock) {
    lock->flag = 0;
}
```

**为什么会失败**: 线程 A 执行 LL 读到 0; 在它执行 SC 之前被中断, 线程 B 也执行 LL 读到 0 并先执行 SC 成功把 `flag` 改成 1; A 再执行 SC 时, 硬件发现「LL 之后该地址被写过」, 于是失败. 只有**一个**线程能成功, 互斥成立.

### 10.3 更短的等价写法

书上给了一个学生 David Capel 提出的紧凑版:

```c
void lock(lock_t *lock) {
    while (LoadLinked(&lock->flag) ||
           !StoreConditional(&lock->flag, 1))
        ;                                 // spin
}
```

`||` 短路: 若 LL 读到 1, 整个条件为真, 直接进入下一轮自旋 (不执行 SC); 若 LL 读到 0, 则执行 SC, 只有 SC 成功 (`!1 == 0`) 时条件为假, 退出循环. 与长版逻辑等价.

---

## 11. §28.11 Fetch-and-Add 与 ticket lock (p.12-14)

### 11.1 取并加 (fetch-and-add) 的定义

```c
int FetchAndAdd(int *ptr) {
    int old = *ptr;
    *ptr = old + 1;
    return old;
}
```

原子地「返回旧值, 并把值加一」. 用它可造 **票据锁 (ticket lock)** (Mellor-Crummey 与 Scott [MS91]).

### 11.2 ticket lock 实现 (Fig 28.7)

```c
typedef struct __lock_t {
    int ticket;
    int turn;
} lock_t;

void lock_init(lock_t *lock) {
    lock->ticket = 0;
    lock->turn = 0;
}

void lock(lock_t *lock) {
    int myturn = FetchAndAdd(&lock->ticket);   // 领号
    while (lock->turn != myturn)
        ;                                      // 等叫号
}

void unlock(lock_t *lock) {
    lock->turn = lock->turn + 1;               // 叫下一个号
}
```

### 11.3 与自旋锁的关键差别: 有界等待

每个线程先原子领一个号 `myturn`, 然后等 `turn == myturn`. `unlock` 只是把 `turn` 加一. 由于号是**单调递增**发出的, 「每个拿到号的线程最终都会被叫到」, 即**无饥饿 (no starvation)**. 之前用 TAS 的线程可能永远抢不到, 而 ticket lock **保证前进 (progress)**.

> **ASIDE: TIP -- LESS CODE IS BETTER CODE (LAUER'S LAW)**
> 程序员常吹嘘自己写了多少代码, 这从根本上错了. 该吹的是「用了多少代码完成这件事」. 短而清晰的代码更容易懂, 更少 bug. Hugh Lauer 谈 Pilot OS 时说: 「如果同样的人有两倍时间, 他们能用一半代码做出一样好的系统.」这就是 **Lauer 定律**.

---

## 12. §28.12 自旋太多怎么办 (p.13-14)

硬件锁只有几行, 而且**正确**, 这是极好的两个性质. 但某些情况下效率很差:

两个线程在单 CPU 上, 线程 0 持锁时被中断; 线程 1 尝试拿锁, 发现被占, 开始自旋; 自旋; 再自旋; 直到定时器中断把线程 0 换回来释放锁, 线程 1 才能拿到. 这段时间 CPU 完全空转. 有 $N$ 个线程争用时, 可能浪费 $N-1$ 个时间片.

> **CRUX: HOW TO AVOID SPINNING (如何避免自旋)**
> How can we develop a lock that doesn't needlessly waste time spinning on the CPU?

**光靠硬件解决不了. 需要 OS 支持**: 让等待的线程**睡眠**, 并在锁释放时**唤醒**它.

---

## 13. §28.13 简单方案: yield (p.14-15)

### 13.1 代码 (Fig 28.8)

```c
void init() {
    flag = 0;
}

void lock() {
    while (TestAndSet(&flag, 1) == 1)
        yield();                    // give up the CPU
}

void unlock() {
    flag = 0;
}
```

`yield()` 是一个 OS 原语 (系统调用): 把调用者从 **running** 移到 **ready**, 让另一个线程运行. 效果是「让出 CPU」, 把自己**去调度 (deschedule)**.

线程三态: **running** (正在跑), **ready** (可跑但没被选上), **blocked** (等事件).

### 13.2 效果分析

- **两线程单 CPU**: 效果好. 拿不到锁就 yield, 另一个线程跑完临界区释放锁, 本线程再拿.
- **100 个线程**: 持锁者被抢占后, 其余 99 个各自 `lock()` → `yield()` 一轮, 共 99 次**上下文切换**. 比纯自旋 (浪费 99 个时间片) 好, 但上下文切换本身开销可观, 仍有大量浪费.
- **不解决饥饿**: 某线程可能一直 yield, 而其他线程反复进出临界区, 它永远轮不到.

---

## 14. §28.14 用队列: 睡眠而非自旋 (p.15-18)

### 14.1 核心思路

之前方案的问题是「把太多事交给调度器」: 谁下一个跑, 由调度器决定; 如果它选错, 线程只能自旋或 yield, 既浪费又不防饥饿.

解决办法: **显式控制谁下一个拿锁**. 用一个**队列**记录等待者, 再加 OS 提供的**睡眠/唤醒**原语:

- `park()`: 让调用线程睡眠.
- `unpark(threadID)`: 唤醒指定线程.

(Solaris 提供的接口; Linux 的对应物是 futex, 见 §28.15.)

### 14.2 锁实现 (Fig 28.9)

```c
typedef struct __lock_t {
    int flag;
    int guard;
    queue_t *q;
} lock_t;

void lock_init(lock_t *m) {
    m->flag = 0;
    m->guard = 0;
    queue_init(m->q);
}

void lock(lock_t *m) {
    while (TestAndSet(&m->guard, 1) == 1)
        ;                                  // acquire guard lock by spinning
    if (m->flag == 0) {
        m->flag = 1;                       // lock is acquired
        m->guard = 0;
    } else {
        queue_add(m->q, gettid());         // 入队
        m->guard = 0;
        park();                            // 睡眠
    }
}

void unlock(lock_t *m) {
    while (TestAndSet(&m->guard, 1) == 1)
        ;                                  // acquire guard lock by spinning
    if (queue_empty(m->q))
        m->flag = 0;                       // let go of lock; no one wants it
    else
        unpark(queue_remove(m->q));        // hold lock (for next thread!)
    m->guard = 0;
}
```

### 14.3 关键设计点

1. **guard 是自旋锁**: 保护 `flag` 与 `q` 的操作. 这段临界区只有几条指令, 自旋代价可接受. 所以这个方案**没有完全消除自旋**, 只是把自旋从「整个临界区」缩小到「几条簿记指令」.
2. **获锁路径**: 在 guard 内看 `flag`. 为 0 ⇒ 置 1, 取得锁; 否则把自己 (用 `gettid()` 取线程号) 入队, 释放 guard, 然后 `park()`.
3. **释放路径**: 在 guard 内看队列. 空 ⇒ `flag = 0`; 非空 ⇒ `unpark` 队首.
4. **锁被「直接移交」**: `unpark` 时**不**把 `flag` 清 0. 因为被唤醒的线程是从 `park()` 返回, 它**不在 guard 内**, 无法安全地去设 `flag`. 所以释放者把「锁的所有权」直接传给队首, `flag` 保持 1. 这称为 **handoff (移交)**.

**留给读者的问题**: 如果把「释放 guard」放在 `park()` **之后**, 会怎样? 答案: 线程先睡死, 而 guard 还握着, 任何想 `unlock` 的线程都会卡在 guard 自旋上, 系统挂起.

### 14.4 wakeup/waiting race 与 `setpark()`

**竞态**: 线程 A 判断锁被占, 已入队, 正**准备** `park()`; 此时被切换. 持锁线程 B 释放锁, 看到队首是 A, 调用 `unpark(A)`. A 回到 CPU 后**才**执行 `park()` — 但唤醒已经发生过了, 于是 A 永远睡下去. 这叫 **wakeup/waiting race (唤醒/等待竞态)**.

**Solaris 的解法**: 加第三个系统调用 `setpark()`: 在 `park()` 之前调用, 声明「我即将睡」. 若在真正 `park()` 之前有 `unpark` 到达, 后续 `park()` **立即返回**, 不睡.

```c
queue_add(m->q, gettid());
setpark();                 // new code
m->guard = 0;
```

**另一种解法**: 把 `guard` 传进内核, 让内核**原子地**完成「释放 guard + 把线程入队并睡眠」.

### 14.5 ASIDE: 优先级反转 (priority inversion)

避免自旋锁还有**正确性**上的理由. 设 T2 高优先级, T1 低优先级, 调度器总优先跑 T2:

1. T2 因 I/O 阻塞, T1 运行, 拿到自旋锁进入临界区.
2. T2 的 I/O 完成, 立即抢占 T1.
3. T2 想拿同一把锁, 但 T1 持有; T2 **自旋**, 而 T1 没机会跑完临界区释放锁 ⇒ T2 **永远自旋**, 系统挂死.

三线程版更糟: T3 最高, T1 最低. T1 持锁; T3 抢占 T1 后等锁; T2 (中等) 抢占 T1 并运行; T3 等 T1, T1 又被 T2 压着, 于是**高优先级的 T3 被中优先级的 T2 间接饿死**.

**对策**:

- 避免 (自旋) 锁;
- **优先级继承 (priority inheritance)**: 高优先级线程等低优先级线程时, 临时把低者优先级提升, 让它跑完临界区;
- 最简单: 所有线程同优先级.

Mars Pathfinder 就因优先级反转出过故障 [R97].

---

## 15. §28.15 不同 OS, 不同支持: Linux futex (p.18-20)

### 15.1 futex 接口

Linux 提供 **快速用户态互斥量 (futex, fast user-space mutex)**, 每个 futex 关联一个**物理内存位置**和一个**内核队列**. 两个调用:

- `futex_wait(address, expected)`: 若 `*address == expected`, 让调用者睡眠; 否则立即返回.
- `futex_wake(address)`: 唤醒该队列上的一个线程.

### 15.2 Linux mutex 实现 (Fig 28.10)

```c
void mutex_lock (int *mutex) {
    int v;
    // Bit 31 was clear, we got the mutex (fastpath)
    if (atomic_bit_test_set (mutex, 31) == 0)
        return;
    atomic_increment (mutex);
    while (1) {
        if (atomic_bit_test_set (mutex, 31) == 0) {
            atomic_decrement (mutex);
            return;
        }
        // Have to wait. First to make sure futex value
        // we are monitoring is negative (locked).
        v = *mutex;
        if (v >= 0)
            continue;
        futex_wait (mutex, v);
    }
}

void mutex_unlock (int *mutex) {
    // Adding 0x80000000 to counter results in 0 if and
    // only if there are not other interested threads
    if (atomic_add_zero (mutex, 0x80000000))
        return;
    // There are other threads waiting for this mutex,
    // wake one of them up.
    futex_wake (mutex);
}
```

### 15.3 这段代码妙在哪

**一个整数编码两件事**:

- **最高位 (bit 31)**: 是否被持有. 置位 ⇒ 整数为负 ⇒ 锁被持有.
- **其余位**: 等待者数量.

**快路径 (fast path)**: 无争用时, `lock` 只做一次 `atomic_bit_test_set`, 成功就直接返回; `unlock` 只做一次 `atomic_add_zero`, 若加 `0x80000000` 后恰好为 0 (说明没有等待者) 就直接返回. 也就是说, **无争用时的开销只有一次原子操作**.

**慢路径**: 若最高位已被占, `lock` 先把等待者计数加一, 然后在循环里再试一次; 失败则读当前值, 若仍为负 (仍被持有) 就 `futex_wait(mutex, v)`. `unlock` 若发现还有其他位 (有等待者), 就 `futex_wake` 唤醒一个.

**为什么 `futex_wait` 要传 `expected`**: 防止「检查时锁已释放」的丢失唤醒: 若内核发现当前值已不等于 `v`, 说明状态在用户态检查之后变过, 直接返回让调用者重试.

> 书上建议读者自己把这段「真实世界的锁」啃完: 「Do it and become a master of Linux locking, or at least somebody who listens when a book tells you to do something」.

---

## 16. §28.16 两阶段锁 (p.20)

**两阶段锁 (two-phase lock)** 承认「自旋有时是有用的, 尤其锁马上就要释放」:

- **第一阶段**: 先自旋一段时间, 期望能拿到锁.
- **第二阶段**: 若自旋阶段没拿到, 就**睡眠**, 等锁空闲时被唤醒.

历史上的 **Dahm lock** (1960 年代初) 就是这种思路. Linux 上面那段代码也是一种两阶段锁, 但它**只自旋一次**; 更一般的实现会「自旋固定时长后再用 futex 睡」.

两阶段锁是**混合方案 (hybrid)** 的又一例: 把两个好想法组合起来可能更好. 但到底好不好, 取决于硬件环境, 线程数, 负载细节. 「造一把对所有场景都好的通用锁」是非常难的事.

---

## 17. §28.17 总结 (p.20)

现代锁 = **硬件支持** (更强的原子指令) + **OS 支持** (`park`/`unpark`, `futex`). 细节因系统而异, 真实实现高度调优. 想看更多, 读 Solaris 与 Linux 的源码; 想比较不同锁策略在现代多核上的表现, 读 David 等人的论文 [D+13].

---

## 18. 锁的状态语义: 本章三问

### 18.1 记不记历史状态

**锁只记当前状态**: `available` 或 `held` (以及持有者/队列等隐藏信息; ticket lock 是例外, 它用 `ticket`/`turn` 记录发号顺序). 它**不记历史**:

- 不记「曾经有几个线程想拿锁」;
- 不记「刚刚有人 unlock 过」;
- `unlock` 之后若没有等待者, 这次 `unlock` 不留下任何可被后来者「消费」的凭证.

这一点与**信号量**形成鲜明对比: 信号量把「释放」累加进计数值, 后来的 `sem_wait` 可以消费之前 `sem_post` 留下的历史. 条件变量则相反, 它连计数值都没有, 无等待者时 signal 直接丢失.

### 18.2 谁 wait, 谁 signal

- **谁 wait**: 想进临界区但锁被占的线程, 在 `lock()` 里等 (自旋或睡眠).
- **谁 signal**: **没有单独的 signal**. `unlock()` 就是释放动作; 若用队列实现, `unlock` 会 `unpark` 队首, 直接把锁**移交**给它.

### 18.3 Mesa 语义下为什么用 while

锁本身不涉及「条件判断」, 所以**不存在 CV 意义上的 while 重查**. 但有两个相关点必须说清:

1. 从 `lock()` 返回到真正读共享数据之间, 上一个持锁者可能已经改过数据; 所以**持锁后仍要重新读状态**, 不能依赖加锁前的判断.
2. 如果线程要等的是「某个条件」而不是「锁本身」, 锁是不够的: 你无法用 `lock/unlock` 表达「等 count > 0」. 这正是 Ch.30 条件变量要解决的问题. 用锁 + 自旋轮询条件, 会退化成 §28.6 的性能问题.

### 18.4 对照表

| 原语 / 方案 | 记不记历史 | 谁 wait | 谁唤醒 / 释放 | 公平性 | 备注 |
|---|---|---|---|---|---|
| 关中断 | 不记 | 无 (直接禁止打断) | `EnableInterrupts` | 无 | 仅单核, OS 内部 |
| 单 flag | 只记 0/1 | 等待方自旋 | 持锁者置 0 | 无 | **不正确** |
| TAS 自旋锁 | 只记 0/1 | 等待方自旋 | 持锁者置 0 | 无, 会饥饿 | 单核需抢占 |
| ticket lock | 记 ticket/turn | 等待方自旋 | `turn++` | **有界等待** | 仍自旋 |
| yield 版 | 只记 0/1 | 等待方 yield | 持锁者置 0 | 无 | 减少空转 |
| 队列 + park | 记 flag + 队列 | 等待方入队 `park` | `unpark` 队首, 直接传锁 | **FIFO 公平** | 需 OS 支持 |
| futex 锁 | 最高位 + 等待计数 | 自旋一次后 `futex_wait` | `futex_wake` | 接近 FIFO | 快路径一次原子操作 |

---

## 19. 可运行版本: 用 GCC 原子内建函数

书中的 `TestAndSet`, `CompareAndSwap`, `FetchAndAdd` 是**伪代码**, 真实平台要用编译器内建或汇编. 下面用 GCC 的 `__atomic_*` 写一个能编译运行的自旋锁与 ticket lock.

```c
// spinlock_demo.c -- TAS 自旋锁 + ticket lock, 4 线程各加 250000 次
#include <stdio.h>
#include <pthread.h>
#include <assert.h>

#define NTHREAD 4
#define NLOOP   250000

/* ---------- TAS 自旋锁 ---------- */
typedef struct { int flag; } spinlock_t;

static void spin_init(spinlock_t *l) { l->flag = 0; }

static void spin_lock(spinlock_t *l) {
    // __atomic_exchange_n 等价于 TestAndSet: 写入 1 并返回旧值
    while (__atomic_exchange_n(&l->flag, 1, __ATOMIC_ACQUIRE) == 1)
        ;                                   // 旧值为 1 ⇒ 已被占, 自旋
}

static void spin_unlock(spinlock_t *l) {
    __atomic_store_n(&l->flag, 0, __ATOMIC_RELEASE);
}

/* ---------- ticket lock ---------- */
typedef struct { int ticket; int turn; } ticket_t;

static void ticket_init(ticket_t *l) { l->ticket = 0; l->turn = 0; }

static void ticket_lock(ticket_t *l) {
    int myturn = __atomic_fetch_add(&l->ticket, 1, __ATOMIC_RELAXED); // 领号
    while (__atomic_load_n(&l->turn, __ATOMIC_ACQUIRE) != myturn)
        ;                                   // 等叫号
}

static void ticket_unlock(ticket_t *l) {
    __atomic_fetch_add(&l->turn, 1, __ATOMIC_RELEASE);                // 叫下一个
}

/* ---------- 测试 ---------- */
static long long counter = 0;
static spinlock_t slock;

static void *worker(void *arg) {
    (void) arg;
    for (int i = 0; i < NLOOP; i++) {
        spin_lock(&slock);
        counter++;                          // 读-改-写, 受锁保护
        spin_unlock(&slock);
    }
    return NULL;
}

int main(void) {
    pthread_t t[NTHREAD];
    spin_init(&slock);
    for (int i = 0; i < NTHREAD; i++)
        assert(pthread_create(&t[i], NULL, worker, NULL) == 0);
    for (int i = 0; i < NTHREAD; i++)
        assert(pthread_join(t[i], NULL) == 0);
    printf("counter = %lld (expect %d)\n", counter, NTHREAD * NLOOP);

    /* ticket lock 单独自测: 单线程连续加解锁不应死锁 */
    ticket_t tl; ticket_init(&tl);
    ticket_lock(&tl); ticket_unlock(&tl);
    printf("ticket lock ok\n");
    return 0;
}
```

编译运行:

```text
prompt> gcc -o spinlock_demo spinlock_demo.c -Wall -O2 -pthread
prompt> ./spinlock_demo
counter = 1000000 (expect 1000000)
ticket lock ok
```

### 19.1 两阶段锁的核心片段

```c
// 两阶段锁的骨架: 第一阶段自旋, 第二阶段阻塞 (由 pthread_create 启动的 worker 调用)
#include <pthread.h>
#define SPIN_ROUNDS 1000
typedef struct { pthread_mutex_t m; } twophase_t;

static void tp_lock(twophase_t *l) {
    for (int i = 0; i < SPIN_ROUNDS; i++)
        if (pthread_mutex_trylock(&l->m) == 0)
            return;                          // 自旋阶段拿到
    pthread_mutex_lock(&l->m);               // 自旋失败, 转入睡眠
}

static void tp_unlock(twophase_t *l) {
    pthread_mutex_unlock(&l->m);
}
```

`pthread_mutex_trylock` 在锁被占时立即返回 `EBUSY` 而不睡眠, 用它模拟「自旋」; 循环 `SPIN_ROUNDS` 次仍失败, 才调用会阻塞的 `pthread_mutex_lock`. 这就是两阶段锁的骨架.

---

## 20. 小结

1. 锁只有 `available` / `held` 两个状态, 用 `lock/unlock` 包住临界区.
2. 单 flag 方案**不正确**: test 与 set 之间有窗口, 双线程可同时进入.
3. **Test-and-Set** 把「读旧值 + 写新值」合成原子操作, 由此得到正确的自旋锁.
4. 自旋锁**正确但不公平**; 单核上浪费 $N-1$ 个时间片, 多核短临界区下表现尚可.
5. **Compare-and-Swap** 做条件更新, 比 TAS 更强, 可用于 lock-free.
6. **LL/SC** 用「LL 之后是否被写过」判定 SC 能否成功, 只有一方能成功.
7. **Fetch-and-Add** 造 ticket lock, 首次给出**有界等待**.
8. **yield** 比纯自旋好, 但 100 线程时上下文切换开销仍大, 且不防饥饿.
9. **队列 + park/unpark** 把锁直接移交给队首; `flag` 不清零是**故意**的; `setpark` 解决唤醒/等待竞态.
10. **futex** 用一个整数编码「持有位 + 等待者数」, 无争用时只做一次原子操作.
11. **两阶段锁** 先自旋后睡眠, 是混合方案的典型.
12. 现代锁 = 硬件原语 + OS 支持.

---

## 21. 术语对照

| 中文 | English | 说明 |
|---|---|---|
| 锁 | lock | 保护临界区的同步变量 |
| 互斥锁 | mutex | POSIX 对锁的称呼, 强调 mutual exclusion |
| 临界区 | critical section | 访问共享数据的代码段 |
| 自旋等待 | spin-waiting / spinning | 循环检查锁状态, 不睡眠 |
| 自旋锁 | spin lock | 用自旋等待的锁 |
| 测试并设置 | test-and-set (TAS) | 原子地返回旧值并写入新值 |
| 比较并交换 | compare-and-swap (CAS) | 相等才写, 返回原值 |
| 链接加载 / 条件存储 | load-linked / store-conditional (LL/SC) | 期间无写才成功 |
| 取并加 | fetch-and-add | 原子加一并返回旧值 |
| 票据锁 | ticket lock | 领号 + 叫号, 有界等待 |
| 公平性 | fairness | 每个争用者都有机会 |
| 饥饿 | starvation | 某线程永远拿不到锁 |
| 有界等待 | bounded waiting | 等待时间有上界 |
| 粗粒度 / 细粒度锁 | coarse-grained / fine-grained locking | 一把大锁 vs 多把细锁 |
| 让出 CPU | yield | running → ready, 让别的线程跑 |
| 停泊 / 唤醒 | park / unpark | 睡眠指定线程 / 唤醒指定线程 |
| 唤醒/等待竞态 | wakeup/waiting race | unpark 在 park 之前到达导致永远睡 |
| 快速用户态互斥量 | futex | Linux 的用户态快速路径 + 内核队列 |
| 两阶段锁 | two-phase lock | 先自旋, 失败再睡 |
| 优先级反转 | priority inversion | 高优先级等低优先级, 被中优先级插队 |
| 优先级继承 | priority inheritance | 临时提升低优先级者以跑完临界区 |

---

## 22. 代码清单 (入口 · 返回 · 考点)

| 出处 | 名称 | 入口 | 返回 / 输出 | 考点 |
|---|---|---|---|---|
| Fig 28.1 | 单 flag `lock_t` | `init`, `lock`, `unlock` | 无 | **错误**示范: test/set 非原子 |
| Fig 28.2 | 交错 trace | 两线程 | 两者都置 1 | 用恶意调度器证明不互斥 |
| Fig 28.3 | TAS 自旋锁 | `TestAndSet(&flag, 1)` | 无 | 原子指令造锁 |
| §28.7 | Peterson | `flag[2]`, `turn` | 无 | 纯 load/store 历史方案, 现代硬件失效 |
| Fig 28.4 | CAS | `ptr, expected, new` | 原值 | 条件更新 |
| Fig 28.5 | LL/SC | `ptr`, `value` | 1 成功 / 0 失败 | 期间无写才成功 |
| Fig 28.6 | LL/SC 锁 | 同上 | 无 | 两线程只有一个 SC 成功 |
| Fig 28.7 | ticket lock | `FetchAndAdd(&ticket)` | 无 | 有界等待 |
| Fig 28.8 | yield 锁 | `yield()` | 无 | 减少空转, 不防饥饿 |
| Fig 28.9 | 队列 + park | `park`, `unpark`, `gettid` | 无 | handoff; flag 不清零; setpark |
| Fig 28.10 | futex 锁 | `futex_wait`, `futex_wake` | 无 | 最高位 + 等待者计数 |
| §19 | `spinlock_demo.c` | 4 线程 × 250000 | `1000000` | 可编译 TAS + ticket |

---

## 23. 易错点与自测

**易错点**

1. 以为「锁是一个布尔变量, 用 `if` 检查一下就行」. 必须靠**原子指令**完成 test + set.
2. 以为自旋锁公平. 它**不保证**任何公平性; ticket lock 才有有界等待.
3. 以为关中断能用于多核. 只能挡住**本核**的中断.
4. 在单核上使用自旋锁却禁用抢占. 持锁者永远不被换下, 自旋者永远等不到.
5. 把 `unlock` 写成「清 flag 再唤醒」. 队列版必须**直接移交**, 不能把 `flag` 清 0.
6. 以为 `park()` 之后回到 `lock()` 开头. 它是从 `park()` 那一行**继续**, 且此时**已持有锁**.
7. 把 `setpark()` 放在 `queue_add` 之前. 顺序应是先入队, 再 `setpark`, 再放 guard.
8. 以为 futex 的最高位只是「符号位, 没用」. 它正是「锁被持有」的标志.
9. 以为 CAS 与 TAS 在造锁时行为不同. 只做简单自旋锁时二者等价; CAS 的额外能力在条件更新.
10. 以为两阶段锁一定比自旋锁快. 它取决于自旋时长与临界区长度.

**自测**

1. 用 Fig 28.2 的交错说明: 为什么单 flag 方案不互斥?
2. `TestAndSet` 的返回值是什么? 为什么它能区分「锁空闲」与「锁被占」?
3. 自旋锁在单核多线程下的最坏浪费是多少个时间片? 为什么?
4. CAS 与 TAS 的区别是什么? 各举一个适用场景.
5. LL/SC 中 SC 失败的条件是什么? 失败后应该怎么做?
6. ticket lock 为什么能保证无饥饿? `turn` 与 `ticket` 各是什么?
7. yield 方案在 100 线程时为什么仍不好? 它解决饥饿了吗?
8. Fig 28.9 中 `unlock` 为什么不清 `flag`? 若清了会发生什么?
9. wakeup/waiting race 是什么? `setpark()` 如何解决?
10. futex 锁的一个整数里, 最高位与其余位各表示什么?
11. 两阶段锁的两个阶段分别做什么? 为什么它是混合方案?
