# Lec08 同步 (synchronization) — 考场手册

- **来源**: `Lec/Lec08 synchronization/Lec08 synchronization.pdf` (34 页); 对齐 OSTEP Ch.28 *Locks*、Ch.30 *Condition Variables*、Ch.31 *Semaphores*
- **课程**: COMP3230B, ILO 2c (并发与同步控制的原理与技术) + ILO 4 (会用 Pthreads mutex/CV 与 POSIX semaphore)
- **对应真题**: 2023 Q2 (并发判断 5 小题, 10 分); 2023 Q5 (一次放/取 $k$ 个, 10 分); 2021 Q1(2) (并发陈述 5 条) 与 Q1(7) (信号量初值); 2021 Q3 (咖啡问题: note / mutex / mutex+CV, 16 分); PS02 Q1 (锁序) 与 Q2 (读者-写者)
- **一句话**: 互斥靠**锁** (硬件原子指令 + OS 阻塞), 顺序靠 **CV 或信号量**; 全讲只有一条判据 —— 「**这个原语记不记历史**」: mutex 记锁状态, CV **不记**, 信号量**记计数**.

## 0. 一页速览

### 0.1 概念链
竞态 → 临界区 (critical section) → 三要求 (**互斥 / 前进 / 有界等待**) → 硬件原语 (**关中断 / TAS / CAS**) → 自旋锁 (spin lock, 忙等) → OS 支持 (**pthread mutex**, 阻塞而非自旋) → 顺序等待 (**CV / condition variable**: `wait` 原子释放锁, `signal` 只是提示 ⇒ Mesa ⇒ **`while`**) → 计数许可 (**信号量 / semaphore**: `sem_wait`/`sem_post`, **记计数**) → 有界缓冲 (CV 版 / 信号量版) → 读者-写者 (readers-writers, 读者优先 + 写者饥饿) → 顺序同步 (ordering / join, 初值 0).

### 0.2 必背清单
1. 临界区 (critical section) 三要求: **互斥 (mutual exclusion)** / **前进 (progress)** / **有界等待 (bounded waiting)**; TAS 自旋锁满足前两条, **不满足第三条**.
2. 原子性由**硬件**给: TAS/CAS 的 C 伪代码只是语义说明, 真写成普通函数绝不原子.
3. **关中断只对单核有效**, 且只在内核态; 多核上别的核照常进临界区 (2021 Q1(2)A 的反面).
4. `pthread_cond_wait` 三步**原子**: 释放 mutex + 入队 + 阻塞; 返回时**重新持有** mutex, 故调用前必须持锁.
5. **Mesa 语义**: `signal` 只把等待者搬到「等锁」状态, 不交锁、不保证谓词为真 ⇒ 必须 `while (!cond) wait`.
6. **CV 不记历史**: 无等待者时 `signal` 直接丢弃, 后来的 `wait` 仍阻塞 (2023 Q2(d) 判「假」).
7. **信号量记历史**: 计数不丢, 先 `post` 后 `wait` 不阻塞 (2023 Q2(e) 判「真」).
8. `sem_wait`/`sem_post` **不必同一线程** (2023 Q2(c) 判「假」); mutex 有**所有者**, 必须由加锁者解锁.
9. 有界缓冲 CV 版: **一个 mutex + 两个 CV** (`notFull`/`notEmpty`), 满/空判断一律 `while`; 一次放/取 $k$ 个时条件改 `count+k>MAX` / `count<k` ($k$ 为各线程局部量), 且 `signal` 必换 `broadcast` (2023 Q5).
10. 信号量版: `empty=MAX, full=0, mutex=1`; 不变式 $empty+full=MAX$; 顺序**先等资源再拿 `mutex`**.
11. 读者-写者 (课上版) 是**读者优先**, 写者可能**饿死**; 写者独占, 读者可并发 (2023 Q2(b) 判「假」).

### 0.3 公式 / 数值 / 口径
- **初值口径** (最高频送分点): mutex 与二值信号量 $=1$; 顺序同步信号量 $=0$; 计数信号量 $=$ 资源数 $R$; 有界缓冲 `empty=MAX`, `full=0`, `mutex=1`. `empty` 初值 $=$ 缓冲容量, 故「`empty` must be 1」只在容量为 1 时成立 (2021 Q1(7) 里算**错**).
- **负值口径**: 课上/OSTEP 模型允许 `sem_wait` 把值减到负, 此时等待线程数 $=|k|$; `sem_post` 是 $k\leftarrow k+1$, 若仍有等待者再唤醒一个.
- **不变式**: $empty+full=MAX$; 批量版需 $count+k\le MAX$ $\Longleftrightarrow$ $MAX-count\ge k$.
- **自旋代价**: 单核 $N$ 线程争用, 最坏空转 $N-1$ 个时间片; 多核且临界区短时自旋可能优于阻塞 (无上下文切换).
- **并发上限 / 唤醒预算**: 计数信号量初值 $R$ ⇒ 至多 $R$ 线程同时持有资源; $n$ 条线程各等一个事件 ⇒ 完成方 `post` $n$ 次或 `broadcast` 1 次, 屏障由最后到达者 `post` $n-1$ 次.

### 0.4 3 秒判断题
| 看到 | 就答 |
|---|---|
| 「单核系统还需要锁吗」 | **需要**; 单核只减少交错, 不消除竞态 |
| 「`cond_signal` 时没人在等」 | 信号**丢失**, CV 不保存 |
| 「`sem_post` 时没人在等」 | **计数 +1 保存**, 后来者直接过 |
| 「被 signal 唤醒后条件一定成立吗」 | **不一定** (Mesa), 必须重查 `while` |
| 「持锁期间会被抢占吗」 | **会** (2021 Q1(2)C 错) |
| 「不加锁写共享变量会被内核 trap」 | **错**, 内核不检查 (2021 Q1(2)E) |
| 「写者之间能并发吗」 | **不能**, 写者独占 |
| 「课上读者-写者解谁饿死」 | **写者** (读者优先) |
| 「`cond_wait` / `sem_wait` 会释放锁吗」 | CV **会**(返回时重新持有); 信号量**不会** ⇒ 持 mutex 等资源 = 死锁 |
| 「一次放 $k$ 个用 signal 还是 broadcast」 | **`broadcast`** + `while` |

## 1. 术语表 (中英)
| 中文 | English (缩写) | 一句话定义 | 易混 / 注意 |
|---|---|---|---|
| 临界区 | critical section (CS) | 访问共享数据的那段代码 | 保护的是**代码段**, 不是变量 |
| 互斥 | mutual exclusion | 至多一条线程在临界区 | 锁的第一目标 |
| 前进 | progress | 无人持锁且有人想进 ⇒ 必须有人能进 | 只管「不浪费机会」, 不等于公平 |
| 有界等待 | bounded waiting | 等待者最多被插队有限次 | 自旋锁**不**满足; ticket lock 满足 |
| 原子指令 | atomic instruction | 硬件保证执行到底不被打断的一条指令 | 原子性来自硬件, 不是 C |
| 测试并设置 | test-and-set (TAS) | 原子地「返回旧值 + 写新值」 | 返回 0 表示抢到 |
| 比较并交换 | compare-and-swap (CAS) | 仅当等于期望值才写, 总返回旧值 | 调用者能判断值是否被别人改过 |
| 自旋锁 | spin lock / busy waiting | 用 `while` 反复测锁变量, 不让出 CPU | 线程仍处 running, 烧时间片 |
| 关中断 | disable interrupts | 屏蔽本核时钟中断以阻止抢占 | 仅单核、仅内核态; 长关会丢中断 |
| 互斥锁 | mutex | 有所有者的锁; 拿不到则**阻塞**而非自旋 | 只能由加锁者解锁; 不保证 FIFO |
| 条件变量 | condition variable (CV) | 内部等待队列, 让线程睡到条件成立 | **无记忆**; 必须配 mutex 使用 |
| Mesa 语义 | Mesa semantics | `signal` 只是提示, 醒来要重新竞争锁 | Pthreads 采用; 故用 `while` |
| 通知一个 | `signal` / `pthread_cond_signal` | 唤醒 CV 队列中一个等待者 | 无人等待时丢弃 |
| 通知全部 | `broadcast` / `pthread_cond_broadcast` | 唤醒全部等待者 | 代价是惊群 (thundering herd) |
| 信号量 | semaphore | 受保护的整数 + 两条原子操作 | 既能互斥也能顺序 |
| 计数信号量 | counting / general semaphore | 初值 $=R$, 管理 $R$ 个同类资源 | 值可 $>1$ |
| 二值信号量 | binary semaphore | 取值只有 0/1 | 可当锁, 但**无所有者** |
| P 操作 | `sem_wait` / `P()` / `down` | 减 1; 减后 $<0$ 则阻塞 | **不**释放任何锁 |
| V 操作 | `sem_post` / `V()` / `up` | 加 1; 有等待者则唤醒一个 | **永不阻塞** |
| 有界缓冲 | bounded buffer | 容量有限的生产者-消费者缓冲池 | 与生产者-消费者问题同义 |
| 读者-写者 | readers-writers problem | 读者可并发, 写者独占 | 课上版读者优先 |
| 写者饥饿 | writer starvation | 写者永远等不到 `readcount=0` | 读者源源不断即发生 |
| 顺序同步 | ordering / control synchronization | 强制 A 在 B 之后执行 (如 join) | 用初值 0 的信号量 |
| 丢失唤醒 | lost wakeup | `signal` 发生在入队前, 等待者永久睡 | 因 `wait` 三步被拆开而出现 |
| 虚假唤醒 | spurious wakeup | 没被 signal 也返回 | `while` 而非 `if` 的第二条理由 |

## 2. 机制详解

### 2.1 为什么需要锁 + 临界区三要求
- **Crux**: `x++` 是「读-改-写」三步, 调度器可在任意两步之间切走, 两条线程都读到旧值 → **丢失更新 (lost update)**. 把「进入临界区」变成一次**需要许可的原子动作**, 交错就被排除.
- **步骤**: `acquire` 锁 → 检查/修改共享数据 → `release`. 锁只有 **available (free)** 与 **held (locked)** 两态; 已被持有时 `acquire` **不返回**.
- **代价与失效 / 边界**: 锁把并行压成串行, 临界区越长吞吐越低; 临界区内 `return`/`longjmp` 漏掉 `unlock` ⇒ 锁永久 held ⇒ 其他线程永久阻塞. **边界**: 要保护**所有**共享可写状态 (含 `count/in/out` 与数组本身), 只保护其中一个仍会错.

| 要求 | 含义 | 违反的后果 | 谁违反 |
|---|---|---|---|
| 互斥 | 至多一个线程在临界区 | 数据被并发改写 | 只用 load/store 的尝试 |
| 前进 | 空闲锁 + 有人想进 ⇒ 有人能进 | 锁「卡死」无人可用 | 实现 bug (等待者互等) |
| 有界等待 | 等待时间有上界 | **饥饿 (starvation)** | TAS 自旋锁、读者优先解 |

### 2.2 硬件原语: 关中断 / TAS / CAS / 自旋代价
- **Crux**: 「先检查再设置」在软件层面永远有窗口 (两条普通指令之间可被抢占), 所以必须请硬件给一条**不可分割**的指令.
- **步骤 (三种原语 + 自旋锁)**:

```c
/* ① 关中断: 只屏蔽本核, 阻止抢占; 仅内核态可用 */
disable_interrupts();              /* lock */
enable_interrupts();               /* unlock; 二者之间即临界区 */

/* ② Test-and-Set: 原子地「读旧值 + 写新值」, 返回旧值 */
int TestAndSet(int *ptr, int new) {
    int old = *ptr;  *ptr = new;     /* 测试 + 设置, 中间不可插入 */
    return old;                       /* 0 表示我抢到了 */
}
int CompareAndSwap(int *ptr, int expected, int new) {   /* ③ CAS: 原子的条件写 */
    int old = *ptr;
    if (old == expected) *ptr = new;  /* 只有等于期望值才写 */
    return old;
}
/* 用 TAS 造自旋锁: flag 初值 0 = 空闲 */
void lock(int *flag)   { while (TestAndSet(flag, 1) == 1) ; }   /* 忙等 */
void unlock(int *flag) { *flag = 0; }
```

- **代价与失效 / 边界**: 自旋线程处于 **running**, 单核上白烧时间片 (最坏 $N-1$ 个); **无公平保证** (不满足有界等待); 关中断在多核**完全失效**, 且有信任问题 (用户态无权) 与丢中断风险. **边界**: 要有界等待需换机制 —— `FetchAndAdd` 的 **ticket lock** (领号 `myturn`, 等 `turn == myturn`, 号单调递增故无饥饿), 或直接让 OS 阻塞. 多核短临界区自旋反而合理; 内核不可睡眠处也只能自旋.

### 2.3 pthread mutex 接口
- **Crux**: 自旋浪费 CPU 且不公平; 需要 OS 把等不到锁的线程转成 **blocked** 并交出 CPU, 解锁时唤醒一个.
- **步骤 (完整可运行骨架)**:

```c
#include <pthread.h>
pthread_mutex_t mtx = PTHREAD_MUTEX_INITIALIZER;  /* 或 pthread_mutex_init(&mtx, NULL) */
long counter = 0;                                 /* 被保护的共享数据 */
void *worker(void *arg) {
    for (long i = 0; i < N; i++) {
        pthread_mutex_lock(&mtx);  counter++;     /* 拿不到 → blocked; 临界区: 读-改-写 */
        pthread_mutex_unlock(&mtx);               /* 释放 → OS 唤醒一个等待者 */
    }
    return NULL;
}
/* main: pthread_create ×2 → pthread_join ×2 → pthread_mutex_destroy(&mtx) */
```

- **代价与失效 / 边界**: 每次加解锁都可能陷入内核, 千万次循环显著变慢 ⇒ 把**一批更新**放进同一临界区. `pthread_mutex_trylock` 非阻塞, 失败返回 `EBUSY` (PS02 Q1 用它破坏「持有并等待」, 但可能**活锁**). mutex **有所有者** —— 必须由加锁线程解锁 (别人解锁是未定义行为); 默认**不保证 FIFO**, 解锁只是唤醒等待者去**重新竞争**. 2021 Q3(2) 的「任意人数补咖啡」就是最小用法: `lock; if (coffee==0) Buy(); unlock;` —— 临界区只包「检查 + 补货」这一小段.

### 2.4 条件变量: wait 三步 / Mesa 与 while / broadcast / 不记历史
- **Crux**: 线程要等某个**条件**成立 (不只是等锁). 自旋检查浪费 CPU 且可能饿死能改条件的线程; 需要「条件不成立就睡, 有人改变条件再叫醒」.
- **步骤**: `wait` 内部**原子地**做三件事 —— ①**释放 mutex** ②**加入 CV 等待队列** ③**阻塞**; 被唤醒后还要**重新获取 mutex** 才返回. 故 `wait` 期间锁是放开的, 别人才能进来改状态.

```c
pthread_cond_t cv = PTHREAD_COND_INITIALIZER;   /* 每个 CV 只对应一个条件/事件 */
int ready = 0;                                  /* 状态变量: 真正的「历史」由它记 */
/* 等待方: 先持锁, 再用 while 包住 wait */
pthread_mutex_lock(&mtx);
while (!ready)                                  /* 必须 while: 虚假唤醒 + Mesa */
    pthread_cond_wait(&cv, &mtx);               /* 原子: 放开 mtx + 睡; 返回时重新持有 */
pthread_mutex_unlock(&mtx);                     /* 到这里 ready 必为真, 且持有 mtx */

/* 改变条件的一方: 持锁改状态 → 通知 → 解锁 */
pthread_mutex_lock(&mtx);
ready = 1;                                      /* 先改状态 */
pthread_cond_signal(&cv);                       /* 唤醒一个; 要全体推进用 broadcast */
pthread_mutex_unlock(&mtx);
```

- **为什么 `while` 不用 `if`**: ①**Mesa 语义**下被唤醒者要重新竞争锁, 等它真正返回时条件可能已被第三条线程改坏 (容量 1 的缓冲: C1 被唤醒但 C2 先抢到锁取走唯一数据, C1 回来 `count=0`); ②**虚假唤醒**允许未被 `signal` 也返回. 用 `if` 的直接后果是**取空 / 覆盖**.
- **为什么三步必须原子 (lost wakeup)**: 若拆成「先解锁, 再入队」, 中间被切走: B 拿锁 → 改条件 → `signal` (队列空 ⇒ **什么也不做**) → 解锁; 回到 A 才入队并阻塞 ⇒ 条件早已成立却永远睡. 这就是「CV **不记历史**」的机制根源 (2023 Q2(d)).
- **什么时候 `broadcast`**: (1) 一次状态变化可能让**多个**等待者同时满足 (批量放/取 $k$ 个); (2) 同一 CV 上等的谓词**不同**, `signal` 可能叫醒错的对象; (3) 读者/写者、屏障等需全体推进. 代价是**惊群**; 记法 **够用就 `signal`, 不确定就 `broadcast`**. **谁 wait / 谁 signal**: 条件不成立者 `wait`, **改变条件的那条线程** `signal` (先改状态再通知, 状态变量不可省).
- **边界 / 应用 (2021 Q3(3) 咖啡问题标准答案)**: 无咖啡者睡在 `empty` 上, 补货者 `broadcast` 全体; 喝与买都在 mutex 内, 故「同时只一人喝」自动成立.

```c
int coffee = 1;  pthread_mutex_t mutex;  pthread_cond_t empty;   /* 已初始化 */
int WaitThenDrink() {
    pthread_mutex_lock(&mutex);
    while (coffee == 0) pthread_cond_wait(&empty, &mutex);  /* 没咖啡就睡: 不用 if */
    Drink();                                    /* 持锁喝 ⇒ 同时只一人在房间 */
    int should_buy = (coffee == 0);             /* 喝完可能刚好见底 */
    pthread_mutex_unlock(&mutex);
    return should_buy;
}
void BuyCoffee() {
    pthread_mutex_lock(&mutex);  Buy();          /* coffee = 1 */
    pthread_cond_broadcast(&empty);              /* 全体都能来喝 ⇒ broadcast */
    pthread_mutex_unlock(&mutex);
}
```

### 2.5 信号量: 计数 / PV / 记历史 / 二值当锁 / 不必同线程
- **Crux**: 需要一个**能记住「已经发生过几次」**的同步量 —— CV 不记, 于是「先 post 后 wait」会丢掉许可; 信号量用一个受保护的整数补上这个记忆.
- **步骤**: `sem_init(&s, 0, v0)` (第二参 0 = 线程间共享, `v0` = 初值); `sem_wait` = `P()` = `down`, 原子的「减 1, 减后 $<0$ 则阻塞」; `sem_post` = `V()` = `up`, 原子的「加 1, 有等待者则唤醒一个」, **永不阻塞**.
- **记历史 (命题)**: 无等待者时连续 $m$ 次 `sem_post` ⇒ 值变 $v_0+m$; 之后 $m$ 次 `sem_wait` **立即成功**. 故「先 post 后 wait」与「先 wait 后 post」最终效果一致 —— 许可被**保存**, 后来者可补领. 对比 CV: 无等待者时 `signal` 什么也不发生.
- **二值当锁**: `sem_init(&lock,0,1)`; `sem_wait` 取令牌 (1→0), `sem_post` 还令牌 (0→1) 并唤醒一个 ⇒ 互斥 + 前进.
- **代价与失效 / 边界**: **没有所有者** —— 任意线程都能 `post`, 多 `post` 一次就多放一个线程进临界区 (计数变 2, 互斥立破); 初值写错等于没锁. 正因为无所有者, **A `wait`、B `post` 完全合法** (2023 Q2(c) 说「必须同一线程」是错的), 这是用它做「事件通知 / join / 顺序同步」的基础; mutex 反过来**不允许**跨线程解锁. `sem_wait` **不释放任何锁**, 故持 mutex 等信号量必死锁; `sem_getvalue` 只给快照, **不能**用来决定是否 `wait` (TOCTOU).

### 2.6 有界缓冲: CV 版与信号量版 (含一次放/取 $k$ 个)
- **Crux**: 容量 `MAX` 的环形缓冲被多方共享, 需同时满足 ①访问互斥 ②满时不得覆盖 ③空时不得取空 ④按 FIFO **出队**. CV 版把「空位数」隐含在 `count` 里, 信号量版把它显式记进 `empty`/`full` 的**计数**.
- **CV 版 (完整骨架, 注意 `while`)**:

```c
#define MAX 8
int buf[MAX], count = 0, in = 0, out = 0;
pthread_mutex_t mv = PTHREAD_MUTEX_INITIALIZER;
pthread_cond_t notFull = PTHREAD_COND_INITIALIZER, notEmpty = PTHREAD_COND_INITIALIZER;  /* 有空位 / 有数据 */
void *producer(void *arg) {
    while (1) {
        int d = produce();  pthread_mutex_lock(&mv);
        while (count == MAX)                       /* 用 if 会覆盖: 醒来可能又满 */
            pthread_cond_wait(&notFull, &mv);      /* wait 自带放开 mv */
        buf[in] = d;  in = (in + 1) % MAX;  count++;
        pthread_cond_signal(&notEmpty);            /* 有数据了: 叫一个消费者 */
        pthread_mutex_unlock(&mv);
    }
}
void *consumer(void *arg) {
    while (1) {
        pthread_mutex_lock(&mv);
        while (count == 0) pthread_cond_wait(&notEmpty, &mv);   /* 用 if 会取空 */
        int d = buf[out];  out = (out + 1) % MAX;  count--;
        pthread_cond_signal(&notFull);             /* 有空位了: 叫一个生产者 */
        pthread_mutex_unlock(&mv);  consume(d);
    }
}
```

- **信号量版 (完整骨架, 注意三初值与 wait 次序)**:

```c
sem_t empty, full, mutex;              /* empty = 空位数, full = 已填数, mutex = 互斥 */
void init(void) {
    sem_init(&empty, 0, MAX);  sem_init(&full, 0, 0);  sem_init(&mutex, 0, 1);
}
void *producer(void *arg) {
    while (1) {
        int d = produce();
        sem_wait(&empty);              /* ① 先占空位 (可能阻塞, 但绝不持锁等) */
        sem_wait(&mutex);              /* ② 再进临界区 */
        buf[in] = d;  in = (in + 1) % MAX;
        sem_post(&mutex);              /* ③ 出临界区 */
        sem_post(&full);               /* ④ 已填数 +1 */
    }
}
void *consumer(void *arg) {
    while (1) {
        sem_wait(&full);               /* ① 先占数据 */
        sem_wait(&mutex);
        int d = buf[out];  out = (out + 1) % MAX;
        sem_post(&mutex);  sem_post(&empty);   /* ② 出临界区, 空位 +1 */
        consume(d);
    }
}
```

- **一次放/取 $k$ 个 (2023 Q5: $k$ 逐线程不同, 且 $k\le MAX$)**:

```c
void *producer_k(void *arg) {
    while (1) {
        int d[K];  generate_k(d, K);                 /* K 是本线程的局部量 */
        pthread_mutex_lock(&mv);
        while (count + K > MAX)                      /* 要 K 个连续空位 */
            pthread_cond_wait(&notFull, &mv);
        for (int i = 0; i < K; i++, in = (in + 1) % MAX)  buf[in] = d[i];
        count += K;                                  /* 一次性放入 K 个 */
        pthread_cond_broadcast(&notEmpty);            /* 可能满足多个消费者 */
        pthread_mutex_unlock(&mv);
    }
}
void *consumer_k(void *arg) {
    while (1) {
        pthread_mutex_lock(&mv);
        while (count < K) pthread_cond_wait(&notEmpty, &mv);   /* 要 K 个数据 */
        int d[K];  for (int i = 0; i < K; i++, out = (out + 1) % MAX)  d[i] = buf[out];
        count -= K;                                  /* 一次性取出 K 个 */
        pthread_cond_broadcast(&notFull);              /* 可能满足多个生产者 */
        pthread_mutex_unlock(&mv);  consume_k(d, K);
    }
}
```

- **为什么批量版必须 `broadcast`**: ①一次取走 $K$ 个可能让**多个**生产者的 `MAX-count>=K` 同时为真, 只叫一个就浪费并发度; ②$k$ 各线程不同时, `signal` 可能叫醒「需要更大空位」的那个, 它检查后睡回去, 信号被**消费**掉, 另一个本可推进的仍在睡 ⇒ 停滞.
  - **边界 / 失效**: `mutex` **不能省** (`empty`/`full` 只保证数量, 不保证 `in/out/buf` 互斥); **先拿 `mutex` 再等 `empty`/`full` 会死锁** (§3.3 第 6 条); `signal` 不保证唤醒谁, 故**不保证**单线程有界等待.

### 2.7 读者-写者 (读者优先 + 写者饥饿)
- **Crux**: 只读的线程不该互相排斥 (读者可并发), 但写者必须**独占**; 需要「第一个进场的读者替全体读者挡住写者, 最后一个离场的读者放行」.
- **步骤 (完整骨架, 二值信号量)**:

```c
sem_t semMutex;    /* 保护共享数据: 谁持有谁独占 (第一个读者 / 写者) */
sem_t readMutex;   /* 保护 readcount 计数器 */
int readcount = 0;
void init(void) { sem_init(&semMutex, 0, 1); sem_init(&readMutex, 0, 1); }
void StartRead(void) {
    sem_wait(&readMutex);  readcount++;              /* 独占计数器 */
    if (readcount == 1) sem_wait(&semMutex);         /* 第一个读者: 锁住数据 */
    sem_post(&readMutex);
}
void EndRead(void) {
    sem_wait(&readMutex);  readcount--;
    if (readcount == 0) sem_post(&semMutex);         /* 最后一个读者: 放行写者 */
    sem_post(&readMutex);
}
void StartWrite(void) { sem_wait(&semMutex); }       /* 写者直接抢数据锁 */
void EndWrite(void)   { sem_post(&semMutex); }
```

- **为什么「第一个 P、最后一个 V」**: 不变式 *`semMutex` 被持有 ⟺ (`readcount>0` 或某写者在内)*. 后续读者只看 `readcount`, 不碰 `semMutex`, 故能并发; 写者必须等 `readcount` 归 0.
- **代价与失效 / 边界 (写者饥饿)**: 新读者看到 `readcount>0` 就直接进入, **不检查有没有写者在等**; 只要读者源源不断, `readcount` 永不回 0, 写者**永远**等. 修复方向是加 `turnstile`: 写者到达先关闸门, 新读者被挡在门外 (变成**写者优先**, 代价是读者可能饿死, PS02 Q2(b)).
  - **边界**: 课上这份解**不是** FIFO, 也不保证写者之间有序; 问「是否公平」一律答「读者优先, 写者可能饥饿」.

### 2.8 顺序同步 (ordering / join)
- **Crux**: 约束**先后** —— T1 必须等 T2 与 T3 都算完才能继续. CV 不记历史, 若 T2 在 T1 `wait` 之前就 `signal`, 信号丢失 ⇒ T1 白等; 用**初值 0 的信号量**, 「先完成」被计数保存下来.
- **步骤**:

```c
sem_t order;
sem_init(&order, 0, 0);      /* 初值 0: 一开始没有任何「已完成」许可 */
/* Thread 1 */               /* Thread 2 */            /* Thread 3 */
sem_wait(&order);            computation2();           computation3();
sem_wait(&order);            sem_post(&order);         sem_post(&order);
computation1();
```

- **为什么初值 0 / 正确性**: 初值 = 「一开始已有几个许可」; 顺序同步开始时**没有任何事件发生**, 故 0 (互斥锁「一开始可以进」, 故 1). T1 两次 `wait` 成功共需 **2 次** `post`, 而全系统只有 T2/T3 各 `post` 一次且在各自 `computation` **之后** ⇒ `computation1` 必在两者之后. 即使 T2/T3 在 T1 第一次 `wait` **之前**就 post 了两次 (值变 2), 两次 `wait` 仍能连续通过 —— 这正是信号量优于 CV 之处.
- **边界**: 推广到 $n$ 线程屏障: 最后到达者 `post` $n-1$ 次, 其余各 `wait` 一次.

## 3. 考点与辨析

### 3.1 考点清单
| 考点 | 题型 | 概率 | 答题落点 |
|---|---|---|---|
| 并发陈述判对错 + **写理由** | T/F 5 小题 | **高** (2023 Q2, 2021 Q1(2)) | 先判真伪, 再点「单核仍需锁 / 写者独占 / 不必同线程 / CV 不记历史 / 信号量记计数」 |
| 有界缓冲改成一次 $k$ 个 | 改代码 10 分 | **高** (2023 Q5) | 条件改 `count+k>MAX` / `count<k` + `while` + **`broadcast`** |
| 信号量初值判断 | 多选 / 填空 | **高** (2021 Q1(7)) | `empty=MAX`(可变), `full=0`, `mutex=1`; `post` 永不阻塞 |
| mutex + CV 解决新问题 | 写代码 (咖啡问题) | 中高 (2021 Q3(3)) | `while` 包 `wait` + 状态变量 + 改变者 `broadcast` |
| 读者-写者 + 写者饥饿 | 简答 / 改代码 | 中高 (PS02 Q2) | 读者优先; `turnstile` 改写者优先 |
| 三要求评价某实现 | 简答 | 中 | 自旋: 互斥✓ 前进✓ 有界等待✗ |
| 顺序同步 / join | 写代码 | 中 | 初值 0, 完成方 `post`, 等待方 `wait` |

### 3.2 讲内辨析
1. **mutex vs 二值信号量**: 功能都能互斥, **语义不等价** —— mutex 有**所有者** (只能加锁者解锁), 二值信号量**没有** (`post` 可来自任何线程, 故能表达「A 等 B」). 误用后果: 多 `post` 一次 ⇒ 计数变 2 ⇒ 两线程同时进临界区.
2. **CV vs 信号量**: ①**记不记历史** —— CV 不记 (`signal` 无人等即丢弃), 信号量记计数; ②**能不能当计数器** —— 信号量初值可 $>1$ 管资源池, CV 的队列长度不是许可; ③**等待时放不放手上的锁** —— `cond_wait` **自带释放** mutex 并重新获取, `sem_wait` **不释放**任何锁. 第③条正是「CV 里可以等, 信号量要等在锁外」的根因.
3. **`signal` vs `broadcast`**: `signal` 唤醒一个 (轻, 但可能叫醒「还满足不了」的那个); `broadcast` 唤醒全部 (稳, 但有惊群). 判据: **一次状态变化可能让多个等待者同时满足** (批量 $k$ 个、屏障、读者写者) ⇒ 必须 `broadcast`.
4. **`while` vs `if`**: `if` 只查一次, 醒来不复查 ⇒ Mesa 下条件可能已被改坏, 加上虚假唤醒 ⇒ **取空 / 覆盖**; `while` 每次醒来重查, 代价是可能多睡一轮, 收益是正确. 铁律: **`wait` 永远包在 `while (!cond)` 里**.
5. **自旋 vs 阻塞**: 自旋线程处 **running**, 无上下文切换开销, 但烧时间片且**无有界等待**; 阻塞线程处 **blocked**, 省 CPU 但要两次切换. 选择: 多核 + 短临界区 + 不可睡眠 (内核) → 自旋; 长等待或用户态 → 阻塞.
6. **关中断 vs 原子指令 (单核/多核)**: 关中断解决的是「**抢占**」, 只影响本核 ⇒ 单核有效、多核无效, 且用户态无权、长关丢中断; TAS/CAS 解决的是「**并行下的读改写**」⇒ 任意多核多线程都有效. 「单核解不能推广多核」的标准反例就是关中断.
7. **读者优先 vs 写者优先**: 读者优先 (课上版) 吞吐高, 但写者可能**饿死**; 写者优先 (`turnstile`, 或 `waiting_writers>0` 就让新读者等) 保证写者能进, 但读者可能饿死. 两者都**不是** FIFO —— 公平性与吞吐是取舍, 不存在全满足的解.
8. **死锁 vs 饥饿 (锁序)**: 死锁是**循环等待**, 系统整体卡住, 谁都推进不了 (PS02 Q1: A 锁 `from` 再锁 `to`, B 反之); 饥饿是**有人一直推进、某人永远轮不到** (自旋锁、写者). 修死锁靠**全局锁序** (`id` 小的先锁) 或 `trylock` 回退; 修饥饿靠**排队/老化/换优先权**. 二者不能混答.

### 3.3 常见错误
1. 认为 `sem_wait` 与 `sem_post` 必须同一线程配对 → **错**, 二值信号量常是 A `wait`、B `post`; 只有 mutex 要求同线程.
2. 认为 CV 会**保存** `signal` (先 signal 后 wait 也能过) → **错**, CV 不记历史, 必须先有状态变量 + `while` 复查.
3. 用 `if` 代替 `while` 包 `cond_wait` → **错**, Mesa 下会取空/覆盖 (容量 1 双消费者即复现).
4. 忘记 `unlock` (临界区内 `return`/`longjmp` 提前逃逸) → 锁永久 held, 其他线程永久阻塞.
5. 有界缓冲省掉 `mutex` → **错**, `empty`/`full` 只管数量, 不管 `in/out/buf` 的互斥.
6. 先 `sem_wait(&mutex)` 再 `sem_wait(&empty)` → **死锁** (持锁等资源); 规则: **never block while holding the mutex**.
7. 多核上只靠关中断做互斥 → **错**, 中断屏蔽是每核私有的寄存器位.
8. `signal` 发到**错的条件变量** (生产者在 `notFull` 上 signal) → 该醒的不醒, 表现为永久挂起.
9. 把**计数**信号量当互斥锁 (初值 $>1$) → 多线程同时进临界区, 互斥失效.
10. 读者-写者解说成「公平」或「写者优先」 → **错**, 课上版读者优先, 写者饿死.
11. 认为 `sem_post` 可能阻塞 (如「缓冲满时消费者 `post(&empty)` 会等」) → **错**, `post` 只加 1, 永不阻塞 (2021 Q1(7)G).
12. 认为多核正确解在单核会失效, 或单核解能直接上多核 → 两个方向都错: 前者错 (单核只是交错更少的特例), 后者错 (关中断是反例).

## 4. 真题接口

### 4.1 映射表
| 年份 / 题 | 问什么 | 本手册 |
|---|---|---|
| 2023 Q2(a) | 多核正确解在单核仍正确? | §0.4, §3.3 第 12 条 (真) |
| 2023 Q2(b) | 两个写者可同时写? | §2.7, §3.3 第 10 条 (假) |
| 2023 Q2(c) | `sem_wait`/`sem_post` 必须同线程? | §2.5 边界 (假) |
| 2023 Q2(d)(e) | CV 保存历史信号? 信号量先 post 后 wait? | §2.4 lost wakeup (假); §2.5 记历史 (真) |
| 2023 Q5 | 一次放/取 $k$ 个 ($k$ 逐线程不同) | §2.6 批量版: `while` + `broadcast` |
| 2021 Q1(2) | 并发陈述 5 条哪条 INCORRECT | §0.2 第 1/3/8 条; 答案 B、C、D、E |
| 2021 Q1(7) | 信号量初值哪条 INCORRECT | §0.3 初值与容量口径; 答案 B、C、G |
| 2021 Q3(3) | mutex + CV 的 `WaitThenDrink`/`BuyCoffee` | §2.4 末尾完整代码 |
| PS02 Q1 / Q2 | 转账死锁与锁序 / 读者优先与写者饥饿 | §3.2 第 8 对, §2.7 |

### 4.2 3 分钟答题模板

**模板一: CV 改代码 5 步** (2023 Q5 风格)
1. **列状态**: 共享变量 (`count/in/out/buf`)、哪个 mutex、哪几个 CV, 各 CV 对应一个条件.
2. **把谓词写成 `while` 条件**: 从「满/空」改成「**够不够一批**」—— 生产者 `count + k > MAX`, 消费者 `count < k`.
3. **改批量动作**: 循环 $k$ 次放/取, 最后一次性 `count += k` / `count -= k`.
4. **改通知**: `signal` → `broadcast`, 理由写「多个等待者可能同时满足 / 可能叫醒错的对象」.
5. **复核**: 每个 `wait` 都在 `while` 里; 每对 `lock/unlock` 配对; 通知在**改完状态之后**、`unlock` **之前**.

**模板二: 信号量初始化 4 问** (2021 Q1(7) 风格)
1. **它是互斥还是计数?** 互斥 ⇒ 1; 管 $R$ 个资源 ⇒ $R$; 表示「已发生的事件数」⇒ 0.
2. **它能大于 1 吗?** 能 ⇒ 「must be 1」类陈述是错的 (如 `empty` 应 $=MAX$).
3. **谁 `wait` 谁 `post`?** 取走资源者 `wait`、补充资源者 `post`; 方向反了就是初值反了.
4. **`post` 会阻塞吗?** 不会 —— 任何「`post` 可能阻塞」的选项都错.

**模板三: 判断 + 理由 3 行式** (2023 Q2 必须写理由)
- 第 1 行: **判真伪** (`True.` / `False.`), 只写一个词, 不写「部分正确」.
- 第 2 行: **指出被违反或被满足的机制**, 用术语: `mutex ownership`、`Mesa semantics`、`no history`、`counting`、`writer exclusiveness`、`per-core interrupt mask`.
- 第 3 行: **给一个反例或正向机制** (「若 signal 时队列为空, 信号即丢弃, 后续 wait 仍阻塞」/「post 使计数 +1, 后续 wait 直接减 1 返回」). 三行写满即得分, 不要展开证明.

### 4.3 英文答题句式
1. *A correct solution must satisfy three properties: mutual exclusion (at most one thread in the critical section), progress (if the lock is free and some thread wants in, one must get in), and bounded waiting (no thread waits forever).*
2. *A test-and-set spin lock provides mutual exclusion and progress but not bounded waiting, because the scheduler may always pick another contender.*
3. *Disabling interrupts gives mutual exclusion only on a single-core machine; on a multicore machine another core can still enter the critical section, since the interrupt mask is per-core.*
4. *`pthread_cond_wait` atomically releases the mutex, puts the caller on the condition queue, and blocks; on return it re-acquires the mutex.*
5. *A condition variable keeps no history: a `signal` issued when nobody is waiting is simply lost, so the later `wait` still blocks.*
6. *Because Pthreads uses Mesa semantics, the signalled thread only re-contends for the mutex and the predicate may have changed by the time it returns; hence `wait` must be enclosed in a `while` loop, not an `if`.*
7. *Unlike a condition variable, a semaphore is a counter: a `sem_post` with no waiter increments the value, so a later `sem_wait` succeeds immediately.*
8. *`sem_wait` and `sem_post` need not be executed by the same thread, whereas a mutex must be unlocked by the thread that locked it.*
9. *Writers require exclusive access: no two writers, and no reader and writer, may access the shared data simultaneously.*
10. *To move $k$ items at a time, the producer waits while `count + k > MAX` and the consumer waits while `count < k`; `broadcast` is required because one state change may enable several waiters, and `while` is still required because the predicate must be re-checked after wakeup.*
11. *A single-core-only solution such as disabling interrupts cannot be generalised to multicore systems.*
