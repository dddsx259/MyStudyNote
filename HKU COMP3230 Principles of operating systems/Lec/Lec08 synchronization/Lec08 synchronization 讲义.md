# Synchronization: 同步 (synchronization)

- **来源**: `Lec/Lec08 synchronization/Lec08 synchronization.pdf` (**34 页**, 逐页覆盖 p.1–34)
- **课程**: COMP3230B Principles of Operating Systems
- **学习成果**: ILO 2c - describe the principles and techniques used by OS to support concurrency and synchronization control; ILO 4 [Practicability] - demonstrate knowledge in applying system software and tools available in modern operating system
- **必读**: OSTEP Ch.28 Locks (**除 §28.10, §28.11, §28.15, §28.16**); Ch.30 Condition Variables; Ch.31 Semaphores
- **对齐阅读讲义**: `Lec/Lec08 synchronization/OSTEP 28 locks 讲义.md`; `OSTEP 30 condition variables 讲义.md`; `OSTEP 31 semaphores 讲义.md`
- **位置**: 第 8 讲, 紧接 Lec07 的「竞态 + 临界区 + Crux」, 给出三类原语; 末尾的顺序错用直接引出 Lec09 死锁.

> 承接 Lec07: 那里证明了 `x++` 在 20 种交错里有 18 种算错, 并把问题归结为「临界区需要互斥, 顺序需要同步」, 留下 Crux: 硬件与 OS 该提供什么?
> 本讲给三件武器: **锁 (lock)** 管互斥, **条件变量 (condition variable, CV)** 管顺序, **信号量 (semaphore)** 两者都能管.
> 贯穿全讲的一条判据是「**这个原语记不记历史状态**」: 锁记「当前是否被持有」, CV **不记**「曾经 signal 过」, 信号量记**计数**. 这一条直接对应 2023 Final Q2 的判断题.
> 术语在本文内首次出现时标英文; 页码指源 PDF 页序.

---

## 0. 一页速览

| 主题 | 要点 |
|---|---|
| 锁与关中断 (p.5–7) | 锁标记临界区起止, 状态 available / held; 关中断仅单核有效、仅内核态 |
| 原子指令 (p.8) | Test-and-Set 原子地「读旧值 + 写新值」; Compare-and-Swap 条件写; 都是**一条指令** |
| 自旋锁 (p.9–12) | 用原子指令 + `while` 忙等; 保证互斥但浪费 CPU, 且**无公平保证** |
| Pthread mutex (p.13) | `pthread_mutex_t`; 锁不可用时线程转 **blocked**, 不占 CPU |
| 条件变量 (p.15–17) | 内部等待队列; `wait` 原子地释放 mutex + 入队 + 阻塞; `signal`/`broadcast` 唤醒; **Mesa 语义**下醒来要重新竞争 mutex, 故必须 `while` |
| 生产者-消费者 (p.18–21) | CV 版 `while` 判满/空; 信号量版 `empty`/`full`/`mutex` |
| 信号量 (p.22–26) | 受保护整数; `sem_wait` 减 1 且 <0 则阻塞; `sem_post` 加 1 并唤醒一个; **记计数** |
| 读者-写者 (p.27–28) | 读者并发, 写者独占; `readcount` + 两把二值信号量; 偏向读者 |
| 顺序同步 (p.30) | 信号量初值 0; 完成方 `post`, 等待方 `wait`; 先 post 后 wait 也有效 (因为记历史) |
| Follow-up (p.32–34) | `sem_wait(&mutex)` 放在资源信号量之前 → 持有锁等资源 → 死锁 |

---

## 1. 本讲地图与角色 (p.1–4)

slides p.2 的提纲四块, 正好是「从坏到好」的互斥实现加两种同步工具: **互斥锁 (mutex lock)** 的抽象 → 用**原子指令 (atomic instruction)** 构造**自旋等待锁 (spin-waiting lock)** → **条件变量 (condition variable, CV)** 做非忙等顺序同步 → **信号量 (semaphore)** 兼顾两者.

- **ILO 2c** (p.3): 说清 OS 支持并发与同步控制的原理与技术; **ILO 4**: 会用 Pthreads 与 POSIX 信号量这些系统工具.
- **必读取舍** (p.4): Ch.28 **跳过** §28.10 (Linux futex), §28.11 (两阶段锁), §28.15, §28.16 — 只要「自旋锁 + TAS/CAS + 让出 CPU」主线; Ch.30 要 CV + Mesa + 生产者消费者; Ch.31 要信号量 + 二值/计数 + 读者写者 + 顺序同步.

三类原语的定位 (全讲反复用):

| 原语 | 主要用途 | 内部状态 | 记历史? | 谁阻塞 / 谁唤醒 |
|---|---|---|---|---|
| mutex 锁 | 互斥 | locked / free | 记「是否被持有」 | 获锁失败者阻塞; 解锁者唤醒 |
| 条件变量 | 等条件 (顺序) | 等待队列 (无记忆) | **不记** | 条件不成立者 `wait`; 改变条件者 `signal` |
| 信号量 | 互斥 + 顺序 + 资源计数 | 一个整数 + 队列 | **记计数** | `wait` 后值 <0 者阻塞; `post` 者唤醒 |

> 这张表是整讲的骨架. 后面每一节都在回答「它为什么记/不记, 记错了会怎样」.

---

## 2. 互斥与锁 (p.5–6)

### 2.1 为什么需要锁

Lec07 已确认: 竞态的根因是**不受控调度 (uncontrolled scheduling)**. 若能让「进入临界区」这件事本身成为**一次需要许可的原子动作**, 交错就被排除.

slides p.5: 「We need a mechanism to inform OS that a thread is going to enter its critical section」— 需要一个机制**告诉 OS**: 这条线程即将进入临界区, 请提供必要保护.

### 2.2 锁的抽象

**锁 (lock)**: 一种**数据结构**, 用来**标记临界区的开始与结束**; 它表示「共享数据即将被访问」, 并向系统请求保护.

- 锁只有两个状态: **可用 (available / free / unlocked)** 或 **被持有 (held / locked / acquired)**.
- 两个操作 (不同教材命名不同, 本文统一):
  - `acquire(L)` (也叫 `lock(L)`, `P`) — 申请进入;
  - `release(L)` (也叫 `unlock(L)`, `V`) — 声明离开.
- 语义 (slides p.6): 线程想访问共享项 → 先 `acquire` 锁; 若**无人持有** → 获得锁, **成为持有者 (owner)**, 进入临界区; 若**已被别人持有** → 调用**不返回**, 等到锁变回 free 再获得; 持有者离开时 `unlock()`.

### 2.3 代码与时间线 (p.6)

slides 的图:

```text
Thread 1                          Thread 2
--------------------------------- ---------------------------------
acquire LOCK()                    acquire LOCK()   <-- 阻塞在这里
  x++                               (等待 L 变 free)
unlock LOCK()                     (获得 L)
  x += 5                            x += 5
                                  unlock LOCK()
```

写成 C 的骨架 (假设 `lock_t` 与 `lock/unlock` 由库或内核提供):

```c
lock_t L;              /* 全局共享的锁 */
int x = 10;            /* 被保护的共享数据 */

void *t1(void *arg) { lock(&L); x++;   unlock(&L); return NULL; }  /* 临界区: 读-改-写 */
void *t2(void *arg) { lock(&L); x += 5; unlock(&L); return NULL; }
```

### 命题 2.1 (自拟) — 锁的正确使用把临界区变成「整体先后」

- **假设**: (i) `lock` 的语义是「仅当 free 时原子地置为 held 并返回, 否则等待」; (ii) `unlock` 把 held 置回 free; (iii) 每条线程都**严格配对**地 `lock ... unlock`, 且临界区内不提前 `return`/`longjmp` 逃逸.
- **结论**: 任意两条线程的临界区**不会重叠**, 即互斥成立; 并且交错被压缩为「整段 A 在前」或「整段 B 在前」两种.
- **证明**: 用反证. 设存在时刻 $t$, T1 与 T2 **同时**在临界区内. 由于进入临界区前必须成功执行 `lock`, 设 T1 的成功 `lock` 发生在 $t_1$, T2 的在 $t_2$, 不妨 $t_1<t_2$. T1 在 $t_1$ 之后、离开临界区之前不会 `unlock`. 而 T2 在 $t_2$ 成功 `lock` 的前提是锁为 free, 这只能由一次 `unlock` 造成; 在 $t_2$ 之前唯一的 `unlock` 只能来自 T1, 但 T1 尚未离开, 矛盾. 故至多一条线程在内. 又因每条线程的临界区是一段连续执行, 两者只能整体先后, 交错被消除. $\blacksquare$
- **注**: 证明用到了「配对」与「不逃逸」. 若在临界区内 `return` 而漏掉 `unlock`, 锁永远 held, 其他线程永久阻塞 — 这是真实代码里最常见的死锁来源之一 (Lec09).

### 2.4 一把合格的锁要满足三条 (自拟, 按 OSTEP 术语)

| 性质 | 含义 | 违反的后果 |
|---|---|---|
| **互斥 (mutual exclusion)** | 至多一个线程在临界区 | 数据被并发改写 |
| **进展 (progress)** | 若无人持锁且有人想进, 必须有人能进 | 空闲的锁无人能拿 (如实现 bug) |
| **有界等待 (bounded waiting)** | 等待的线程不能无限被插队 | **饥饿 (starvation)** |

slides 后面反复用这三条评价每种实现: 自旋锁满足互斥, 但**不满足有界等待**; 关中断满足互斥但多核失效.

---

## 3. 用硬件构造锁 (p.7–12)

### 3.1 方案一: 关中断 (p.7)

**思路**: 竞态来自「线程在临界区中间被切走」. 那么**禁止抢占**即可. 关掉中断后, 时钟中断进不来, **调度器 (scheduler) 不会被调用**, 当前线程会一直跑到重新开中断, 别的线程无法转成 running.

```c
/* lock()   */  disable_interrupts();
/* 临界区 */
/* unlock() */  enable_interrupts();
```

### 命题 3.1 (自拟) — 关中断只在单核上提供互斥

- **假设**: 系统有 $n$ 个核, 各核独立执行; 关中断只影响**本核**的中断屏蔽位; 线程不能跨核迁移 (或迁移前不恢复中断).
- **结论**: $n=1$ 时, 关中断足以保证临界区互斥; $n\ge 2$ 时**不足**, 另一核上的线程仍可并发进入同一临界区.
- **证明**: $n=1$ 时, 单核上任何时刻只有一条指令流; 关中断后时钟中断被屏蔽, 不会发生抢占式切换, 线程只有主动阻塞才让出, 临界区不被打断, 互斥成立. $n\ge 2$ 时, 中断屏蔽是**每核私有**的寄存器位: 核 A 关中断时核 B 照常执行, 若 B 上线程也要进同一临界区, 没有任何机制阻止它 (两线程分别绑定两核, 都在关中断后读同一变量即可复现交错), 互斥被破坏. $\blacksquare$
- **其他缺点** (slides): **很少使用 (used rarely)**, 主要在内核特权态下用; 用户态程序无权关中断; 长时间关中断会让系统丢失时钟、I/O 完成等事件, 响应性变差.

> Final 判断题常考「单核上的解法能否直接用于多核」. 关中断就是标准反例: **它解决的是「抢占」, 不是「并行」**.

### 3.2 方案二: 原子指令 (p.8)

**原子指令 (atomic instruction)**: 由硬件保证**执行到底不被打断**的一条特殊指令. slides 给两条.

#### Test-and-Set

```c
/* 语义 (伪代码): 整段由硬件原子执行 */
int TestAndSet(int *ptr, int new) {
    int old = *ptr;   /* 取当前值 */
    *ptr = new;       /* 设为新值 */
    return old;       /* 返回旧值 */
}
```

要点: 它**同时**做两件事 — 「测试旧值」与「设置新值」, 且返回旧值. 这两件事之间**不可能**插入别的访问.

#### Compare-and-Swap

```c
/* 语义 (伪代码): 整段由硬件原子执行 */
int CompareAndSwap(int *ptr, int expected, int new) {
    int temp = *ptr;              /* 取当前值 */
    if (temp == expected)
        *ptr = new;               /* 仅当等于期望值才写 */
    return temp;                  /* 总是返回当前值 */
}
```

要点: **条件写** — 只有当前值等于 `expected` 才更新; 且**总是返回当前值**, 调用者据此判断是否成功. Intel IA-32 / IA-64 上的 `CMPXCHG` 就是它.

> slides 在两条伪代码旁都写了「Guarantee execution till end without interruption」. 记住: **原子性由硬件给, 不由 C 代码给** — 上面的 C 只是**语义说明**, 真写成 C 函数绝不原子.

### 命题 3.2 (自拟) — 用 Test-and-Set 构造的自旋锁保证互斥

- **假设**: `flag` 是内存中初值为 0 的整数; `TestAndSet(&flag, 1)` 原子执行; 每条线程执行 `while (TestAndSet(&flag,1) == 1);` 作为 `lock`, 执行 `flag = 0;` 作为 `unlock`.
- **结论**: 任意时刻至多一条线程能通过 `while` 循环进入临界区.
- **证明**: 设线程 T 通过了循环, 即它那次 `TestAndSet` 返回 0. 由于原子性, 该次调用要么看到 `flag=0` 并把它置 1, 要么看到 `flag=1` 并原样写回 1; 返回 0 只可能是前者. 设 T 通过的时刻为 $t$. 在 $t$ 之前, T 未修改 `flag`; 而在 $t$ 时 `flag` 被置为 1 且直到 T 执行 `flag=0` 之前无人能把它变回 0 (其他线程的 TAS 只会写 1). 任何其他线程想通过循环, 必须在 $t$ 之后某次 TAS 中看到 0; 但在 T 释放前 `flag` 恒为 1, 故不可能. 因此 T 在临界区内时, 别的线程都无法进入. $\blacksquare$
- **注**: 证明的关键是「返回 0」与「置 1」在**同一个原子步**内完成. 若拆成「先读再写」两条普通指令, 两线程可能同时读到 0, 双双进入 — 这正是 Lec07 的丢失更新.

### 3.3 用 Compare-and-Swap 构造 (p.11)

```c
int flag = 0;   /* 0 = 锁空闲 */

/* lock */
while (CompareAndSwap(&flag, 0, 1));   /* 期望 0 改成 1; 返回 0 表示成功, 退出循环 */

/* 临界区 */

flag = 0;                              /* unlock */
```

- 成功: `flag` 原为 0, CAS 返回 0, 循环条件为假 → 进入.
- 失败: `flag` 原为 1, CAS 不改写, 返回 1 (真) → 继续自旋.
- slides p.11 的图用 `flag=0/1` 标注了 T1, T2 的状态迁移, 与 TAS 版完全同构.
- **与 TAS 等价 (自拟)**: 两者都是「原子的条件写」; 用 CAS 模拟 TAS 只需循环 `do { old = *ptr; } while (!CAS(ptr, old, new));`, 用 TAS 模拟 CAS 只需先原子换出旧值, 若不符合期望再换回. 现实差异是 **CAS 更适合无锁数据结构**, 因为调用者能判断「我读到的值有没有被别人改过」.

### 3.4 自旋锁及其代价 (p.9–10)

**自旋锁 (spin-lock)**: `lock` 用一个 `while` 循环**反复测试**锁变量, 不放弃 CPU 直到拿到锁; 这种等待叫**忙等 (busy waiting)** 或 **自旋等待 (spin-waiting)**.

slides p.10 的三条批评:

1. **浪费处理器时间**: 处理器实际上**只**在执行 `while()` 循环, 什么有用的事都没做; 自旋线程可能把**整个时间片**耗在等锁上.
2. **不能避免无限期推迟 (indefinite postponement)**: 因此**不提供公平性保证 (no fairness guarantee)**.
3. 举例: T1 与 T2 争锁, 由于调度不受控, **可能 T1 永远是幸运者**, T2 每次看到的 `flag` 都是 1.

### 命题 3.4 (自拟) — 自旋锁不满足有界等待

- **假设**: 锁用 §3.2 的 TAS 实现; 调度器可以任意选择就绪线程; 不考虑优先级老化.
- **结论**: 存在一个合法的调度序列, 使某线程**永远**拿不到锁 (饥饿), 尽管锁在无穷多次释放/获取中反复变 free.
- **证明 (构造)**: 令 T2 先持锁并反复「进临界区 → 出临界区」; 每次 T2 执行 `unlock` (`flag=0`) 的瞬间, 调度器都选择让 T1 尚未获得 CPU, 而让 T2 立即再次 `lock` (或让第三条线程 T3 抢到). 对 T1 而言, 它每次被调度时观察到的 `flag` 都是 1, 于是继续自旋; 这样的调度序列对每个时间片都合法, 且 T1 永远等不到 0. 因此不存在「T1 最多等 $k$ 个别人」的界. $\blacksquare$
- **推论**: 自旋锁只保证**互斥**与 (在有人释放时) **进展**, **不保证公平**. 要公平需排队机制 (ticket lock 或 OS 的阻塞队列).

### 3.5 单核上的自旋 (补充说明)

单核上若调度**抢占式**, 自旋线程会被时间片切走, 持锁者终能运行, 所以**不一定死锁**, 但白烧时间片 (slides p.31: 单核忙等代价「quite painful」). 若**不可抢占** (如内核关中断期间) 且自旋者是持锁者之外唯一可运行线程, 则持锁者永远得不到 CPU → **真死锁**. 所以不能简单说「单核自旋必死」.

### 3.6 Crux 与答案 (p.12)

> **The Crux**: How can we develop a lock that does not needlessly waste time spinning on the CPU as well as maintain fairness?
> **The answer is: we need OS support.**

slides 先给结论再解释:

- 原子指令**适用于任意数量的线程/进程, 单处理器或多处理器共享内存都行** (这点比关中断强);
- 但**光靠机器指令不能给出好的互斥解**: 多线程等待时可能无限推迟; 自旋又浪费 CPU;
- 所以需要 OS 介入: 让等不到锁的线程**阻塞 (block)**、**交出 CPU**, 由 OS 维护**等待队列**, 解锁时**唤醒**一个.

| 需求 | 硬件只能给 | OS 补上 |
|---|---|---|
| 原子性 | TAS / CAS + 内存屏障 | — |
| 不浪费 CPU | 无 (指令不能主动睡眠) | 阻塞/唤醒, 等待队列 |
| 公平 | 无 | 队列顺序, 优先级继承/老化 |

---

## 4. Pthread 互斥锁 (p.13)

### 4.1 接口

POSIX 把锁叫 **mutex** (mutual exclusion 的缩写), 类型 `pthread_mutex_t`.

```c
#include <pthread.h>

pthread_mutex_t mutex = PTHREAD_MUTEX_INITIALIZER;  /* 静态初始化 */
/* 或动态: pthread_mutex_init(&mutex, NULL); */

pthread_mutex_lock(&mutex);    /* 获锁; 不可用时调用线程被 OS 阻塞 */
/* 临界区 */
pthread_mutex_unlock(&mutex);  /* 释放; OS 唤醒一个等待者 */

pthread_mutex_destroy(&mutex); /* 用完销毁 */
```

- slides 强调: 「**OS blocks the calling thread if the request lock is not available**」, 于是线程转入 **blocked 状态**. 这是与自旋锁的本质区别: 自旋是 running (空转), 阻塞是 blocked (让出 CPU).
- `pthread_mutex_trylock(&mutex)`: 非阻塞版, 拿不到立即返回错误码 `EBUSY`, 可用于「试一下, 不行就换路」, 也是 Lec09 破坏「不可抢占」的工具.
- **所有权 (ownership)**: mutex 有 owner, 必须由**加锁的同一线程**解锁 (POSIX 对「别的线程解锁」是未定义行为). 这一点后面与信号量对比.

### 4.2 完整例子: 两个线程各加 $N$ 次

```c
#include <stdio.h>
#include <pthread.h>

#define N 1000000

long counter = 0;                                  /* 共享数据 */
pthread_mutex_t mtx = PTHREAD_MUTEX_INITIALIZER;    /* 保护它的锁 */

void *worker(void *arg) {
    for (long i = 0; i < N; i++) {
        pthread_mutex_lock(&mtx);                  /* 进临界区 */
        counter++;                                 /* 读-改-写 */
        pthread_mutex_unlock(&mtx);                /* 出临界区 */
    }
    return NULL;
}

int main(void) {
    pthread_t a, b;

    pthread_create(&a, NULL, worker, NULL);
    pthread_create(&b, NULL, worker, NULL);
    pthread_join(a, NULL);
    pthread_join(b, NULL);

    printf("counter = %ld (expect %d)\n", counter, 2 * N);
    pthread_mutex_destroy(&mtx);
    return 0;
}
```

**预期**: `counter = 2000000`. 若把 `lock/unlock` 注释掉, 结果通常**小于** 2000000 且**每次不同** — 这就是 Lec07 的丢失更新在真实机器上的样子.

**代价**: 每次自增两次系统调用级别的锁操作, 一千万次循环会慢很多. 所以真实代码会把「一批更新」放进一个临界区 (减小锁的粒度/次数), 而不是每条语句一把锁.

### 4.3 状态与「记历史」

- 锁的状态 (`free` / `held`) 是**持久**的: `unlock` 时即使无人等待, 锁也保持 free, 下一个 `lock` 直接成功. 所以 **mutex 记「锁状态」**.
- 但 mutex **不记「谁申请过」**: 解锁**不**给等待者预留名额, 等待者只是被唤醒去**重新竞争**; 因此 Pthread mutex **默认不保证 FIFO 公平**, 要公平需优先级属性或 ticket lock.

---

## 5. 控制同步与条件变量 (p.14–17)

### 5.1 控制同步 (p.14)

**控制同步 (control synchronization)**: 线程 A 必须等其他线程完成特定动作 (或检测到某事件/条件) 之后才能继续; A 要**等**, 别的线程要**通知 (signal)** A.

slides 的简单做法是「A just spins until the condition becomes true」— A 自旋检查标志. **问题**: 低效浪费 CPU; 若 A 优先级高, 还会饿死能做事的线程 (优先级反转的一种表现).

### 5.2 条件变量 (p.15–16)

**条件变量 (condition variable, CV)**: 专为线程间**同步**设计的数据类型, 让线程**不浪费 CPU** 地等待条件.

- 内部有一个**队列**: 条件/事件未满足时, 线程在队列里**睡**着.
- 另一个线程检测到条件成立后, 用 **`signal`** 通知, **唤醒其中一个**等待者 (`broadcast` 唤醒全部).
- **每个 CV 关联一个不同的条件/事件** (slides: each condition variable can be associated to a distinct condition/event). 所以一个程序里常有 `notFULL`, `notEMPTY` 这样的多个 CV.

slides p.16 的比喻: 你手上有牛排 (**共享数据**), 但没有刀叉 (**条件未满足**); 你在「等刀叉」的队列排队 (**`wait`**); 服务员备好刀叉 (**条件成立**), 过来通知 (**`signal`**); 你醒来享用.

### 5.3 Pthread CV 接口 (p.17)

```c
#include <pthread.h>

pthread_cond_t cond = PTHREAD_COND_INITIALIZER;  /* 或 pthread_cond_init */

pthread_cond_wait(&cond, &mutex);   /* 阻塞等待; 必须持有 mutex */
pthread_cond_signal(&cond);         /* 唤醒一个等待者 */
pthread_cond_broadcast(&cond);      /* 唤醒全部等待者 */
pthread_cond_destroy(&cond);        /* 销毁 */
```

slides 的三句话:

- `pthread_cond_wait()`: 调用线程被 **BLOCKED**, 直到被 `pthread_cond_signal()` / `broadcast()` 唤醒.
- `pthread_cond_signal()`: 唤醒**一个**在 CV 上等待的线程.
- `pthread_cond_broadcast()`: 唤醒**所有**在 CV 上阻塞的线程.

### 5.4 `pthread_cond_wait` 的三步原子语义

这是全讲最容易被考、也最容易写错的细节. `pthread_cond_wait(&cond, &mutex)` 在内部**原子地**完成:

1. **释放 `mutex`**; 2. 把当前线程**加入 `cond` 的等待队列**; 3. **阻塞**, 让出 CPU.

被唤醒后, 它还要**重新获取 `mutex`**, 才从 `wait` 返回. 所以:

> **`wait` 返回时, 调用者再次持有 `mutex`**; 而 `wait` 期间 `mutex` 是**放开**的, 别人才能进来改状态.

### 命题 5.1 (自拟) — 释放锁与入队必须原子, 否则丢唤醒

- **假设**: `wait` 的实现把「释放 mutex」与「入队」拆成两步, 中间可被抢占.
- **结论**: 存在执行序列使 `signal` **丢失**, 等待者永久睡眠 (lost wakeup).
- **证明 (构造)**: 令 A 执行 `wait`. A 先 `unlock(mutex)`, 此时尚未入队; 调度器切到 B. B 拿到 mutex, 改变条件, 调 `signal(cond)`. 由于 `cond` 队列为空, `signal` **什么也不做** (CV **不记历史**). B 释放 mutex. 回到 A, A 把自已入队并阻塞. 此后无人再 `signal`, A 永远等下去, 尽管条件早已成立. $\blacksquare$
- **结论的必要性**: 把三步做成原子后, 「释放锁」与「入队」之间不存在窗口, B 要么在 A 入队后才拿到锁 (于是 `signal` 能看到 A), 要么在 A 释放锁前根本无法进入临界区. 这也解释了为什么 **`wait` 必须传入 mutex**, 而且必须由 `wait` 自己释放.

### 5.5 Mesa 语义: 为什么必须用 `while` 而不是 `if`

**Mesa 语义 (Mesa semantics)**: `signal` 只把等待者从 CV 队列移到**就绪/锁等待**状态, **不把锁交给它**; 被唤醒者要重新竞争 mutex, 等它真正返回时, **条件可能已被别人改坏**.

对比 **Hoare 语义 (Hoare semantics)**: `signal` 立刻把锁与被唤醒者交接, 条件在返回时**保证**成立 (可实现 `if`). Pthreads 采用 **Mesa**, 所以**必须 `while`**.

### 命题 5.2 (自拟) — Mesa 下用 `if` 会取空缓冲区

- **假设**: 有界缓冲, 容量 1, 初始 `count=0`; 两个消费者 C1, C2 都用 `if (count==0) wait(notEMPTY)`, 生产者 P 每次放 1 个并 `signal` 一次.
- **结论**: 存在执行序列使某消费者在 `count=0` 时执行 `take`, 读到无效数据.
- **证明 (构造)**: 初始 C1, C2 都因 `count==0` 进入 `wait`, 都在 CV 队列. P 放入 1 个, `count=1`, `signal` 唤醒 **C1**. C1 从 CV 队列移到「等 mutex」; 此时 P 释放 mutex, 但调度器先让 **C2** 拿到 mutex (C2 并未被 signal, 它可能因虚假唤醒或之前的 signal 已在等锁). C2 检查 `if (count==0)`: 现在 `count=1`, 条件为假, **不 wait**, 直接 `take`, `count=0`. C2 释放 mutex. C1 终于拿到 mutex 并从 `wait` 返回; 由于用的是 `if`, 它**不再检查**, 直接 `take` — 但 `count=0`, 取到空. $\blacksquare$
- **修复**: 把 `if` 改成 `while`, C1 返回后重新检查 `count`, 发现为 0, 再次 `wait`. 代价是可能多等一轮, 收益是正确.

> 一句话记法: **Mesa = 「信号是提示, 不是保证」**, 所以每次醒来都要重新验证条件. 这也是所谓「**没有 while 就没有 CV**」.

### 5.6 什么时候必须 `broadcast`

`signal` 唤醒一个, 在三种情形**不够**: (1) **多个等待者的条件同时变真** (如生产者一次放入 $k$ 个, 多个消费者都能取; 只唤醒一个浪费并发度, 更糟的是被唤醒者拿不到足够资源又睡回去, 信号被「消费」); (2) **同一个 CV 上等待的条件谓词不同**, 被唤醒的可能不是能满足的那类; (3) **读者/写者、屏障 (barrier)** 一类需要全体推进的场合.

`broadcast` 的代价是 **惊群 (thundering herd)**: 全部醒来抢锁, 只有一个能进, 其余再睡, 上下文切换开销大. 所以「够用就 `signal`, 不确定就 `broadcast`」.

### 5.7 谁 wait / 谁 signal / 是否记历史

| 原语 | 谁 wait | 谁 signal | 记历史? | 漏掉 signal 会怎样 |
|---|---|---|---|---|
| mutex | 获锁失败者 | `unlock` 者 | 记「锁状态」, 不记请求 | 不会漏: 锁状态持久, 后来者仍能拿到 |
| CV | 条件不成立者 | **改变条件**的线程 | **不记** | signal 丢失, 等待者可能永久睡 |
| 信号量 | `wait` 后值 <0 者 | `post` 者 | **记计数** | 不丢: 计数留着, 后来的 `wait` 直接通过 |

> 这张表就是 2023 Final Q2 的答案骨架: 「cond 不记历史信号; sem 记计数」.

---

## 6. 生产者-消费者问题 (p.18–21)

### 6.1 问题设定 (p.18)

**生产者-消费者问题 (producer-consumer problem)**, 又称 **有界缓冲问题 (bounded-buffer problem)**: 一个**有限缓冲池 (finite buffer pool)** 被一个或多个**生产者 (producer)** 与一个或多个**消费者 (consumer)** 共享, 每格存一个单位信息; 生产者把数据放入**下一个可用**格, 消费者从池中**取出**数据处理.

### 6.2 同步要求 (p.19)

slides 四条: (1) 缓冲池是**共享资源**, 访问必须协调 (**互斥**); (2) 池**满**时生产者**不得覆盖**, 要等空位; (3) 池**空**时消费者**不得取空**, 要等数据; (4) **信息必须按 FIFO 顺序被消费**.

> 关于第 4 条要精确: 队列本身按 FIFO **出队**, 但**多个消费者**各自取走后何时处理完, 顺序不受控. 所以「FIFO」指的是**出队次序**, 不是「处理完成次序」. 考试若问「该解法是否保证 FIFO 消费」, 答: 保证**出队** FIFO, 不保证**处理完** FIFO.

### 6.3 CV 解法 (p.20–21, 补全为完整骨架)

slides 的伪代码 (`sizeofbuffer` 是容量):

```c
#define MAX 8
int buffer[MAX];
int count = 0, in = 0, out = 0;
pthread_mutex_t mv = PTHREAD_MUTEX_INITIALIZER;
pthread_cond_t notFULL = PTHREAD_COND_INITIALIZER;
pthread_cond_t notEMPTY = PTHREAD_COND_INITIALIZER;

void *producer(void *arg) {
    while (1) {
        int d = generating_data();
        pthread_mutex_lock(&mv);                  /* 进临界区 */
        while (count == MAX)                      /* 池满 */
            pthread_cond_wait(&notFULL, &mv);     /* 等空位: 放开 mv 并睡 */
        buffer[in] = d;                            /* 放入 */
        in = (in + 1) % MAX;
        count++;                                   /* 更新计数 */
        pthread_cond_signal(&notEMPTY);            /* 通知: 有数据了 */
        pthread_mutex_unlock(&mv);                 /* 出临界区 */
        remaining_work();
    }
    return NULL;
}

void *consumer(void *arg) {
    while (1) {
        pthread_mutex_lock(&mv);
        while (count == 0)                         /* 池空 */
            pthread_cond_wait(&notEMPTY, &mv);     /* 等数据 */
        int d = buffer[out];                       /* 取出 */
        out = (out + 1) % MAX;
        count--;
        pthread_cond_signal(&notFULL);             /* 通知: 有空位了 */
        pthread_mutex_unlock(&mv);
        consume_data(d);
        remaining_work();
    }
    return NULL;
}
```

**对应 slides 原码**: `lock(mv)` / `while (count == sizeofbuffer) cond_wait(notFULL, mv)` / `append(d, buffer)` / `cond_signal(notEMPTY)` / `unlock(mv)`; 消费者对称.

### 6.4 正确性证明 (互斥 + 不溢出 + 不空取)

### 命题 6.1 (自拟) — 上述 CV 解法满足三条安全性质

- **假设**: `count`, `in`, `out`, `buffer` 只在持有 `mv` 时访问; `MAX>0`; 所有 `wait` 都用 `while` 包裹.
- **结论**: (i) 缓冲区的修改互斥; (ii) 永不发生 `count > MAX` 或覆盖未取数据; (iii) 永不发生 `count < 0` 或取空.
- **证明**:
  - (i) 对 `count/in/out/buffer` 的每次访问都在 `pthread_mutex_lock(&mv)` 与 `unlock` 之间, 由命题 2.1, 两段临界区不重叠.
  - (ii) 生产者只在**通过** `while (count == MAX)` 之后才写. 通过意味着检查时刻 `count < MAX`; 由于检查与写入都在同一临界区内 (无别人能改 `count`), 写入时仍有 `count <= MAX-1`, 写后 `count <= MAX`. 写入位置 `in` 处若是未取数据, 则 `count` 必为 `MAX`, 与 `count<MAX` 矛盾, 故不会覆盖.
  - (iii) 对称: 消费者通过 `while (count == 0)` 后 `count >= 1`, 取后 `count >= 0`; 取的位置 `out` 处必有数据 (否则 `count=0`, 矛盾). $\blacksquare$
- **注**: 证明只用到「临界区互斥 + 条件用 while 重查」. 若把 `while` 换成 `if`, (ii)(iii) 都会失效 (命题 5.2).

**活跃性 (liveness)**: 该解法**不会忙等** (wait 让出 CPU); 在「生产者/消费者都无限次尝试」的公平调度假设下, 不会饿死. 但 Pthreads **不保证** 哪个等待者被唤醒, 故**不保证**单个线程的有界等待.

### 6.5 改代码: 一次放/取 $k$ 个 (2023 Final Q5 风格)

**新需求**: 生产者一次产生 $k$ 个数据, 必须**一起**放入; 消费者一次取 $k$ 个, 必须**一起**取出. 缓冲区容量 `MAX`.

**关键改动两点**:

1. 条件从 `count == MAX` / `count == 0` 变成 **`MAX - count < k`** / **`count < k`** (需要 $k$ 个连续空位/数据);
2. `signal` 改成 **`broadcast`**, 因为一次状态变化可能让**多个**等待者都满足条件, 或唤醒的那一个未必能推进.

```c
#define K 3

void *producer_k(void *arg) {
    while (1) {
        int d[K];
        generate_k(d);                            /* 一次产生 K 个 */
        pthread_mutex_lock(&mv);
        while (MAX - count < K)                   /* 需要 K 个空位 */
            pthread_cond_wait(&notFULL, &mv);
        for (int i = 0; i < K; i++) {             /* 一次性放入 */
            buffer[in] = d[i];
            in = (in + 1) % MAX;
            count++;
        }
        pthread_cond_broadcast(&notEMPTY);        /* 可能满足多个消费者 */
        pthread_mutex_unlock(&mv);
    }
    return NULL;
}

void *consumer_k(void *arg) {
    while (1) {
        pthread_mutex_lock(&mv);
        while (count < K)                         /* 需要 K 个数据 */
            pthread_cond_wait(&notEMPTY, &mv);
        int d[K];
        for (int i = 0; i < K; i++) {             /* 一次性取出 */
            d[i] = buffer[out];
            out = (out + 1) % MAX;
            count--;
        }
        pthread_cond_broadcast(&notFULL);         /* 可能满足多个生产者 */
        pthread_mutex_unlock(&mv);
        consume_k(d);
    }
    return NULL;
}
```

**为什么这里 `signal` 不够 (两条独立理由)**:

- **理由 A (谓词可能同时为真)**: 设 `MAX=12`, `K=3`, `count=9` (空位 3), 生产者 P1, P2 都在 `notFULL` 上等 (各需 3 空位). 消费者取走 3 个 → `count=6`, 空位 6, **P1 与 P2 都能推进**. 只 `signal` 唤醒 P1, P2 继续睡; 若此后消费者被 `count<K` 阻塞而不再取, P2 的空位其实一直够, 却长期得不到唤醒.
- **理由 B (唤醒错的对象)**: 若批量 $k$ 不统一 (有的放 1 个, 有的放 $k$ 个), 消费者取走 1 个后 `signal(notFULL)` 可能唤醒「需要 $k$ 个空位」的生产者; 它发现空位不够又睡回去, 这次信号已被消费, **另一个只需 1 个空位的生产者**本可推进却仍在睡. 极端情况下无人再发信号 → 停滞.

**为什么 `while` 仍然必须**: `broadcast` 唤醒全部, 但只有一个能先拿到 mutex; 其余醒来时条件可能又被改坏 (Mesa). 所以每个醒来者都要**重新检查** `MAX-count<K` / `count<K`.

> 记忆: **批量操作 ⇒ 条件变成「够不够一批」+ `broadcast` + `while`**. 三者缺一, Final 的改代码题就会扣分.

---

## 7. 信号量 (p.22–26)

### 7.1 定义与接口 (p.22–23)

**信号量 (semaphore)**: 另一种同步工具, **既能当互斥锁, 也能做控制同步**. 它是一个对象, 内部含一个**受保护的整数变量 (protected integer variable)**; 只能通过两条**原子操作**访问.

```c
#include <semaphore.h>

sem_t k;
sem_init(&k, 0, x);     /* 第二参 0 = 线程间共享 (非进程间); 初值 x */

sem_wait(&k) {          /* 也叫 P() / wait / down */
    k = k - 1;                    /* 原子地减 1 */
    if (k < 0)
        place_thread_in_queue(k); /* 阻塞 */
}

sem_post(&k) {          /* 也叫 V() / signal / up */
    k = k + 1;                    /* 原子地加 1 */
    if (there_are_waiters(k))
        wake_up_one(k);           /* 唤醒一个 */
}
```

命名对照 (slides 明说): `sem_wait` = `P()` (Dijkstra, proberen「测试」) = `wait` = `down`; `sem_post` = `V()` (verhogen「增加」) = `signal` = `up`.

**负值的含义**: 若允许 `k` 变负, 则 $|k|$ 就是**等待线程数**. 例如 `k=-2` 表示 2 条线程在睡. 这解释了 `sem_post` 为何「加 1 后若有等待者就唤醒一个」: 加 1 把 `k` 从 -2 变成 -1, 仍有 1 个在等; 从 -1 变成 0, 最后一个被唤醒.

### 命题 7.1 (自拟) — 信号量**记历史** (计数不丢)

- **假设**: `sem_wait`/`sem_post` 原子; 允许值为负; 初值 $v_0\ge 0$.
- **结论**: 若在**没有**任何等待者时连续执行 $m$ 次 `sem_post`, 则值变为 $v_0+m$; 之后到来的 $m$ 次 `sem_wait` 会**立即成功** (不阻塞). 即「先 post 后 wait」与「先 wait 后 post」在最终效果上一致 (只要不越过 0 以下).
- **证明**: 无等待者时, `sem_post` 只做 $k\leftarrow k+1$, 不唤醒任何人, 故 $m$ 次后 $k=v_0+m$. 此后每次 `sem_wait` 做 $k\leftarrow k-1$; 只要减后 $k\ge 0$ 就不入队, 直接返回. 前 $m$ 次减后分别得 $v_0+m-1,\dots,v_0\ge 0$, 全部立即成功. 因此许可被**保存**下来, 后来者可以「补领」. $\blacksquare$
- **对比 CV**: CV 的 `signal` 在没有等待者时**什么也不发生**, 许可**不保存** (命题 5.1). 这是两者最本质的差别, 也是 Final 判断题的原句: 「cond 不记历史信号; sem 记计数」.

### 7.2 二值信号量当互斥锁 (p.24)

**二值信号量 (binary semaphore)**: 取值只能是 0 或 1, 只允许一个线程进临界区.

```c
sem_t lock;
sem_init(&lock, 0, 1);       /* 初值 1 = 空闲 */

void *worker(void *arg) {
    while (1) {
        sem_wait(&lock);      /* 1 -> 0, 获得; 若已 0 则阻塞 */
        /* 临界区 */
        sem_post(&lock);      /* 0 -> 1, 唤醒一个等待者 */
        /* 其余代码 */
    }
    return NULL;
}
```

slides p.24 的三线程图: 初态 `lock=1`; T1 抢到后 `lock=0`; T2, T3 相继 `wait`, 图中记作 `lock=0 (q=1)`, `lock=0 (q=2)`; T1 `post` 后 `lock` 回到 1 并唤醒 T2 (T2 取走令牌后 `lock` 又变 0). 注意 slides 用「值不低于 0 + 队列长度 $q$」记账, 与 §7.1 的「负值记等待者」等价, 考试按题目给的语义走.

### 命题 7.2 (自拟) — 二值信号量提供互斥

- **假设**: `lock` 初值 1; 每条线程临界区前后配对 `sem_wait(&lock)` / `sem_post(&lock)`.
- **结论**: 至多一条线程在临界区; 且只要有线程想进且锁为 1, 就有人能进 (进展).
- **证明**: 把「值 1」看作「令牌存在」. `sem_wait` **原子地取走令牌** (1→0) 或阻塞, `sem_post` **原子地放回令牌** (0→1) 并唤醒一个. 令牌只有一个, 取走者进入临界区, 未取到者阻塞, 故至多一人在内; 令牌存在时总有人能取到, 故进展成立. $\blacksquare$
- **与 mutex 的差别**: 信号量**没有所有者** — `sem_post` 可以由**任何**线程执行, 不必是执行 `sem_wait` 的那条. 这既是灵活性 (可用于「A 等 B」), 也是危险 (误 post 会让信号量计数错乱, 如多 post 一次就多一个线程进临界区).

### 7.3 信号量解生产者-消费者 (p.25–26)

```c
#define MAX 8
int buffer[MAX];
int in = 0, out = 0;
sem_t empty;   /* 空位数, 初值 MAX */
sem_t full;    /* 已填数, 初值 0   */
sem_t mutex;   /* 互斥,  初值 1   */

void init(void) {
    sem_init(&empty, 0, MAX);
    sem_init(&full,  0, 0);
    sem_init(&mutex, 0, 1);
}

void *producer(void *arg) {
    while (1) {
        int d = generating_data();
        sem_wait(&empty);          /* 占一个空位 (可能阻塞) */
        sem_wait(&mutex);          /* 进临界区 */
        buffer[in] = d;
        in = (in + 1) % MAX;
        sem_post(&mutex);          /* 出临界区 */
        sem_post(&full);           /* 已填数 +1 */
        remaining_work();
    }
    return NULL;
}

void *consumer(void *arg) {
    while (1) {
        sem_wait(&full);           /* 占一个数据 (可能阻塞) */
        sem_wait(&mutex);          /* 进临界区 */
        int d = buffer[out];
        out = (out + 1) % MAX;
        sem_post(&mutex);
        sem_post(&empty);          /* 空位数 +1 */
        consume_data(d);
        remaining_work();
    }
    return NULL;
}
```

三个信号量的分工: `empty`/`full` 是**计数信号量**, 管「还有几个位置/几个数据」; `mutex` 是**二值信号量**, 管「谁能改 `in/out/buffer`」.

### 命题 7.3 (自拟) — 不变式 `empty + full = MAX`

- **假设**: 初始 `empty=MAX, full=0`; 生产者严格「wait empty → … → post full」, 消费者严格「wait full → … → post empty」; 计数按有符号语义.
- **结论**: 任何时刻 (在任一操作完成的瞬间) `empty + full = MAX`; 且 `empty, full` 的「真实许可数」分别等于空位数与已填数.
- **证明**: 初始成立. 生产者: `wait(empty)` 使 `empty` 减 1, `post(full)` 使 `full` 加 1, 和不变; 消费者: `wait(full)` 减 `full`, `post(empty)` 加 `empty`, 和不变. 其余操作不改这两个值. 由归纳, 和恒为 `MAX`. 又因每次放/取各改变空位/已填各 1, 「许可数 = 实际数量」也随之保持. $\blacksquare$
- **推论**: `empty` 不可能大于 `MAX`, 也不会小于 $-$等待者数; 若代码把 `post` 漏掉或多做一次, 不变式立刻破, 表现为「缓冲越界」或「提前放行」.

### 7.4 为什么 `mutex` 不能省

若去掉 `mutex`, 两个生产者可能同时读到同一个 `in`, 都往同一格写, 后写覆盖先写; `in` 也可能被两次自增只生效一次 (Lec07 §5). `empty`/`full` 只保证**数量**够, 不保证对 `in/out/buffer` 的访问互斥.

### 7.5 mutex 与二值信号量的对比

| 维度 | Pthread mutex | 二值信号量 |
|---|---|---|
| 所有者 | **有**, 必须由加锁者解锁 | **无**, 任意线程可 `post` |
| 典型用途 | 纯互斥 | 互斥 **或** 顺序通知 |
| 误用后果 | 非持有者 unlock 未定义 | 多 `post` 会破坏互斥 (计数变 2) |
| 是否有优先级继承 | 可配置 | 通常没有 |

> 这张表解释了一个常见判断题: 「二值信号量可以替代 mutex」— **功能上可以, 语义上不等价**, 因为没有所有权, 也就没有「谁必须释放」的约束.

---

## 8. 读者-写者问题 (p.27–28)

### 8.1 问题与要求 (p.27)

**读者-写者问题 (readers-writers problem)**: 一组线程访问共享数据:

- **读者 (reader)**: 只读;
- **写者 (writer)**: 修改.

典型场景: 数据库访问, 链表的查找与更新.

同步要求 (slides 三条):

1. **多个读者可以并发读**;
2. **写者更新时禁止读**;
3. **任意时刻至多一个写者** (写者之间也互斥).

### 8.2 二值信号量解法 (p.28, 原码 + 补全)

```c
sem_t semMutex;    /* 保护共享数据: 0 = 有写者或读者在内 */
sem_t readMutex;   /* 保护 readcount */
int readcount = 0;

void init(void) {
    sem_init(&semMutex, 0, 1);
    sem_init(&readMutex, 0, 1);
}

void StartRead(void) {
    sem_wait(&readMutex);          /* 独占 readcount */
    readcount++;
    if (readcount == 1)            /* 第一个读者 */
        sem_wait(&semMutex);       /* 锁住数据, 挡住写者 */
    sem_post(&readMutex);          /* 放开 readcount */
}

void EndRead(void) {
    sem_wait(&readMutex);
    readcount--;
    if (readcount == 0)            /* 最后一个读者 */
        sem_post(&semMutex);       /* 放开数据, 允许写者 */
    sem_post(&readMutex);
}

void StartWrite(void) { sem_wait(&semMutex); }
void EndWrite(void)   { sem_post(&semMutex); }

/* 线程体: reader 调 StartRead/do_reading/EndRead; writer 调 StartWrite/do_writing/EndWrite */
```

slides 用 `P()/V()` 表示, 与 `sem_wait/sem_post` 一一对应.

### 8.3 正确性证明

### 命题 8.1 (自拟) — 该解法满足三条要求

- **假设**: `readcount` 只在持有 `readMutex` 时修改; `semMutex` 只由「第一个读者/最后一个读者/写者」获取与释放; 所有 P/V 配对.
- **结论**: (i) 多读者可并发; (ii) 写者与任何读者互斥; (iii) 至多一个写者.
- **证明**:
  - 先证不变式 $I$: **`semMutex` 被持有 ⟺ (`readcount>0` 或某写者在内)**.
    - 初始 `readcount=0`, `semMutex=1` (未持有), $I$ 成立.
    - 第一个读者 (`readcount` 由 0 变 1): 在 `readMutex` 保护下执行 `wait(semMutex)`, 此后 $I$ 左侧为真, 右侧 `readcount>0` 亦真.
    - 后续读者 (`readcount` 由 $k\ge1$ 变 $k+1$): 不动 `semMutex`, 两侧仍真.
    - 读者离开且 `readcount` 由 1 变 0: 执行 `post(semMutex)`, 两侧同假.
    - 写者: `wait(semMutex)` 要求 `readcount=0` 且无写者 (否则阻塞), 取得后 $I$ 两侧为真 (右侧「某写者在内」), 离开 `post` 后同假.
  - (i) 两个读者只要 `readcount>0` 就已跨过第一个读者的门槛, 后续读者只竞争 `readMutex` 短暂片刻, `do_reading` 期间**不持有** `semMutex`, 可并发.
  - (ii) 若写者在内, 它持有 `semMutex`, 任何读者在 `StartRead` 里若 `readcount==0` 就必须 `wait(semMutex)` 而阻塞; 若 `readcount>0`, 由 $I$ 写者不可能在内, 矛盾. 故写者与读者不共存.
  - (iii) 两写者都要 `wait(semMutex)`, 二值信号量只允许一个通过, 故至多一个在内. $\blacksquare$

### 8.4 写者饥饿: 偏向读者的代价 (命题 8.2, 自拟)

- **假设**: 读者不断到达; 调度公平 (每个就绪线程最终都会被调度); 写者已在 `wait(semMutex)` 上排队.
- **结论**: 存在读者到达序列使写者**永远**等不到 `readcount=0`.
- **证明 (构造)**: 设写者 W 到达时已有 1 个读者 R1 在内 (`readcount=1`, `semMutex=0`), W 阻塞在 `semMutex`. 只要在 R1 离开前总有新读者到达, `readcount` 就保持 $\ge1$; 新读者调用 `StartRead` 时看到 `readcount>0`, **不会**去检查是否有写者在等, 直接 `readcount++` 并进入读区. 于是 `readcount` 永不回 0, `EndRead` 永不 `post(semMutex)`, W 永远等. 由于读者到达序列可以任意长, 该执行合法. $\blacksquare$
- **修复方向 (写者优先)**: 加一个 `turnstile` 二值信号量: 新读者先过 `turnstile`, 写者到达时先 `wait(turnstile)` 把后续读者挡在门外, 等现有读者走完即可进入. 代价是反过来可能饿死读者.
- **与 Final 判断题的联系**: 「写者必须独占」对 (命题 8.1); 「该解法读者优先、写者可能饥饿」对 (命题 8.2); 「多个读者可同时读」只**在没有写者时**成立, 因为后来读者根本不检查写者.

### 8.5 计数信号量管资源池 (p.29)

**计数信号量 (counting semaphore)** / **通用信号量 (general semaphore)**: 初值设为**资源个数**, 用于管理**一组同类资源**.

取资源 `sem_wait(&pool)` (减 1; 若 <0 则阻塞), 还资源 `sem_post(&pool)` (加 1; 有等待者则唤醒一个). 例: 数据库连接池 10 条连接, `sem_init(&pool, 0, 10)`; 工作线程取连接前 `wait`, 用完 `post`. 不需要额外 mutex, 因为计数本身就承担了互斥分配资源的职责.

---

## 9. 线程间的顺序同步 (p.30)

### 9.1 问题

**顺序同步 (order of execution / control synchronization)**: 约束不同线程操作的**先后**. slides 的例子: **Thread1 要等 Thread2 与 Thread3 都完成任务后, 才执行自己的操作**.

### 9.2 信号量解法 (slides 原码)

```c
sem_t order;
sem_init(&order, 0, 0);      /* 初值 0: 一开始没有任何「完成」许可 */

/* Thread 1 */
sem_wait(&order);            /* 等第一个完成 */
sem_wait(&order);            /* 等第二个完成 */
computation1();

/* Thread 2 */
computation2();
sem_post(&order);            /* 报告: 我完成了 */

/* Thread 3 */
computation3();
sem_post(&order);            /* 报告: 我完成了 */
```

### 命题 9.1 (自拟) — `computation1` 必在 `computation2` 与 `computation3` 之后

- **假设**: `order` 初值 0; T2, T3 各恰好 `post` 一次; T1 恰好 `wait` 两次; 每个 `computation` 在其 `post` 之前完成.
- **结论**: T1 执行 `computation1` 时, `computation2` 与 `computation3` 都已完成.
- **证明**: 设 T1 完成两次 `wait` 的时刻为 $t$. 每次 `wait` 成功返回, 要求当时信号量值 $\ge 0$ (减 1 后不阻塞), 即此前至少有一次未被「领走」的 `post`. 两次成功共需 **2 次** `post`. 而全系统只有 T2, T3 各 `post` 一次, 且 `post` 在各自 `computation` **之后**. 故这 2 次 `post` 都发生在 $t$ 之前, 从而 `computation2`, `computation3` 都在 $t$ 之前完成. $\blacksquare$
- **强健性**: 即使 T2, T3 在 T1 第一次 `wait` **之前**就 `post` 了两次 (`order=2`), T1 的两次 `wait` 也能立即连续通过 (命题 7.1 的「记历史」), 结论不变. 这正是信号量优于 CV 的地方: **先发生的事件不会丢**. 同一「计数 + post/wait」思路可推广到 $n$ 条线程的**屏障 (barrier)**: 最后一条到达的线程 `post` $n-1$ 次, 其余各 `wait` 一次.

---

## 10. 小结 (p.31)

slides 四条: (1) 用**互斥原语** (mutex 或 binary semaphore) 作访问共享数据的**守卫 (guard)**; (2) 自旋等待锁在**单处理器**上因忙等而开销**很痛** (painful); (3) **条件变量**提供**非忙等**: 睡眠等别人唤醒; (4) **信号量**同时支持同步与互斥.

用一张表收束:

| 需求 | 首选 | 理由 |
|---|---|---|
| 短临界区, 多核, 不允许睡眠 (内核) | 自旋锁 | 无上下文切换开销 |
| 长临界区或需等条件 | mutex + CV | 阻塞不烧 CPU; `broadcast` 精确唤醒 |
| 计数资源 / 先后顺序 | 信号量 | **记计数**, 先 post 后 wait 不丢 |

---

## 11. Follow-up: 交换 `sem_wait` 的顺序 (p.32–34)

slides 最后三页问同一个问题: **如果把生产者/消费者里 `sem_wait` 的顺序交换, 会怎样?**

### 11.1 原始 (正确) 顺序

```c
/* Producer */                    /* Consumer */
sem_wait(&empty);                 sem_wait(&full);
sem_wait(&mutex);                 sem_wait(&mutex);
append(d, buffer);                d = take(buffer);
sem_post(&mutex);                 sem_post(&mutex);
sem_post(&full);                  sem_post(&empty);
```

规则: **先等资源 (empty/full), 再拿互斥锁 (mutex)**.

### 11.2 只交换生产者 (p.32)

```c
/* Producer (交换后) */
sem_wait(&mutex);      /* 先拿锁 */
sem_wait(&empty);      /* 再等空位 */
append(d, buffer);
sem_post(&full);
sem_post(&mutex);      /* 最后才放锁 */
```

**死锁推演** (设缓冲池已满: `empty=0, full=MAX, mutex=1`):

1. P `wait(mutex)` 成功 → `mutex=0`;
2. P `wait(empty)` → `empty=-1`, **P 阻塞但持有 mutex**;
3. C `wait(full)` 成功 → `full=MAX-1`;
4. C `wait(mutex)` → `mutex=-1`, **C 阻塞等 mutex**.

P 等 `empty` 变正 (只有 C 取走数据才会 `post(empty)`); C 等 `mutex` 变 1 (只有 P 能 `post(mutex)`); P 等 C, C 等 P → **循环等待 (circular wait)**, 双方永久阻塞.

### 11.3 只交换消费者 (p.33)

**死锁推演** (设缓冲池已空: `empty=MAX, full=0, mutex=1`):

1. C `wait(mutex)` 成功 → `mutex=0`;
2. C `wait(full)` → `full=-1`, **C 阻塞但持有 mutex**;
3. P `wait(empty)` 成功 → `empty=MAX-1`;
4. P `wait(mutex)` → `mutex=-1`, **P 阻塞等 mutex**.

对称的死锁: C 持锁等数据, P 有数据却进不了临界区.

### 11.4 两边都交换 (p.34)

```c
/* Producer */                    /* Consumer */
sem_wait(&mutex);                 sem_wait(&mutex);
sem_wait(&empty);                 sem_wait(&full);
sem_post(&full);                  sem_post(&empty);
sem_post(&mutex);                 sem_post(&mutex);
```

在「满」或「空」的边界状态, 仍会重演 §11.2/§11.3 的死锁: 先拿 `mutex` 的一方在资源信号量上阻塞, 另一方在 `mutex` 上阻塞. 对称**不**带来安全, 只让双方**都**有机会先拿锁, 从而**更频繁**撞上死锁.

### 11.5 形式化: 两条规则

### 命题 11.1 (自拟) — 先拿 mutex 再等资源必然可能死锁

- **假设**: 某线程在持有 `mutex` 时调用 `sem_wait(S)`, 其中 `S` 只能由**另一条需要 `mutex` 才能推进**的线程 `post`; 系统处于 `S` 的许可为 0 的状态.
- **结论**: 存在可达状态使两条线程互相等待, 死锁.
- **证明**: 该线程持有 `mutex` 并阻塞在 `S`; 能 `post(S)` 的线程必须先获得 `mutex` (按假设), 但 `mutex` 已被前者持有, 故它阻塞在 `mutex`. 于是前者等 `S`, 后者等 `mutex`, 形成二元环; 前者在 `wait` 中不释放 `mutex`, 后者未持有资源, 环无法打破. $\blacksquare$
- **规则**: 资源信号量是「等别人做事的许可」, `mutex` 是「改共享状态的许可」, 前者必须在后者**外面**等 — **never block while holding the mutex**.
- **与 CV 的对照**: `cond_wait` **自带释放 mutex**, 所以「在临界区里等」安全; `sem_wait` **不释放任何锁**, 所以顺序错就死. 这是两者在等待语义上的根本区别.

**四种顺序组合**:

| 生产者顺序 | 消费者顺序 | 结果 |
|---|---|---|
| empty → mutex | full → mutex | **正确** |
| mutex → empty | full → mutex | 满缓冲时死锁 |
| empty → mutex | mutex → full | 空缓冲时死锁 |

> 这就是 Lec09 的引子: 死锁不是「锁坏了」, 而是「获取顺序成环」.

---

## 12. 常见错误

1. **把 CV 当信号量用**: 以为 `signal` 会「存着」; CV **不记历史**, 无等待者时信号丢失 (命题 5.1).
2. **用 `if` 而不是 `while` 包 `cond_wait`**: Mesa 语义下醒来条件可能已假, 会取空/覆盖 (命题 5.2).
3. **`cond_wait` 没持锁**, 或以为返回时条件一定成立: POSIX 要求持锁; 返回时只保证**重新持有 mutex**, 不保证谓词为真.
4. **`signal` 发错条件变量**: 生产者在 `notFULL` 上 `signal` 而不是 `notEMPTY` (或反之), 该醒的不醒.
5. **一次放入/取出多个仍用 `signal`**: 应 `broadcast` (§6.5).
6. **忘记 `mutex` 保护 `count/in/out`**: `empty/full` 只保证数量, 不保护索引与数组 (§7.4).
7. **先 `wait(mutex)` 再 `wait(empty/full)`**: 死锁 (§11); 规则是 never block while holding the mutex.
8. **信号量初值搞错**: 顺序同步必须 0, 互斥必须 1; 二值信号量跨线程 `post` 会失去所有权语义, 多 `post` 直接破坏互斥 (§7.5).
9. **认为关中断/自旋锁能直接用于多核或保证公平**: 关中断是每核的 (命题 3.1); 自旋无有界等待 (命题 3.4); 临界区内 `return` 漏 `unlock` 会让锁永久 held; 读者-写者解也不是写者优先, 写者会饿死 (命题 8.2).

---

## 13. 自检清单

- [ ] 能说出锁的两个状态与 `acquire/release` 的完整语义 (不可用时不返回).
- [ ] 能默写 TAS 与 CAS 的语义伪代码, 并强调「原子性由硬件给」.
- [ ] 能用反证证明 TAS 自旋锁的互斥性 (命题 3.2), 并构造序列说明它无有界等待 (命题 3.4).
- [ ] 能说清关中断为什么只对单核有效, 并给出两核反例 (命题 3.1).
- [ ] 能写出 `pthread_cond_wait` 的三步原子动作, 并解释为什么必须原子 (命题 5.1).
- [ ] 能默写 CV 版生产者-消费者, 两个等待条件都用 `while`; 能举出 `if` 导致取空的具体交错 (命题 5.2).
- [ ] 能默写信号量的 `sem_wait`/`sem_post` 语义与 P/V 别名, 解释负值含义, 并证明它记历史而 CV 不记 (命题 7.1, 5.1).
- [ ] 能默写信号量版生产者-消费者, 说明三个信号初值与分工, 并证明 `empty + full = MAX` (命题 7.3).
- [ ] 能默写读者-写者解法, 说明「第一个读者 P, 最后一个读者 V」的理由, 并构造写者饥饿序列 (命题 8.1, 8.2).
- [ ] 能默写顺序同步代码, 并证明 T1 必在 T2/T3 之后 (命题 9.1).
- [ ] 能画出「交换 `sem_wait`」的四格表, 并推演满/空两种死锁 (§11).
- [ ] 能一句话说清 CV 与信号量的等待语义差别: `cond_wait` 释放锁, `sem_wait` 不释放.
