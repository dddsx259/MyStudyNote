# OSTEP Ch.31 -- Semaphores: 信号量

- **来源**: `Lec/Lec08 synchronization/OSTEP 31 semaphores.pdf` (20 页; 原书 `threads-sema.pdf`)
- **课程**: COMP3230B Principles of Operating Systems (HKU); 对应 `Lec/Lec08 synchronization/Lec08 synchronization.pdf` 的 semaphore 部分
- **原书**: OSTEP Ch.31, §31.1-§31.9
- **在线**: http://pages.cs.wisc.edu/~remzi/OSTEP/threads-sema.pdf
- **官方代码**: https://github.com/remzi-arpacidusseau/ostep-code/tree/master/threads-sema
- **公共头文件**: 代码里的 `Pthread_*` / `Mutex_*` / `Cond_*` 与 `common_threads.h` 见 `Lec/Lec07 thread concept/OSTEP 27 threads api 讲义.md` §3.3
- **平台提示**: 本章程序用 `sem_init` (匿名信号量); macOS 不提供该接口, 需改用 §8 的 Zemaphore 或命名信号量 `sem_open`, Linux 可直接编译
- **本章 Figure**: 31.1-31.17 (共 17 张; 全部讲解)
- **本章教材代码**: Fig 31.1 初始化, Fig 31.2 `sem_wait`/`sem_post` 定义, Fig 31.3 二值信号量, Fig 31.6 顺序同步, Fig 31.9 put/get, Fig 31.10 生产者/消费者初版, Fig 31.11 **错误**加锁, Fig 31.12 **正确**加锁, Fig 31.13 读者-写者锁, Fig 31.15 哲学家错误解, Fig 31.16 破环解, Fig 31.17 Zemaphore; 另含 Fig 31.4/31.5/31.7/31.8 的线程 trace. **全部原文入库并加注**; 完整程序补全了 `main` 与 `#include`, 同步逻辑片段保留书中编号以便对照.

> 一句话: **信号量 (semaphore)** 是一个带整数值的对象, 只有两个原子操作: `sem_wait` (减一, 若变负则睡) 与 `sem_post` (加一, 若有等待者则唤醒一个). **初值决定用途**: 初值 1 = 锁; 初值 0 = 顺序/通知; 初值 $N$ = 计数资源. 它与条件变量最大的区别是**记历史**: 无人等待时 `sem_post` 把计数加一, 后来的 `sem_wait` 可以直接消费. 因此 `sem_wait` 与 `sem_post` **不必由同一线程配对**, 这也是考试判断题的常考点.

---

## 0. 一页速览

| 节 | 主题 | 要点 |
|---|---|---|
| §31.1 | 定义 | 整数 + `sem_wait` (减 1, 小于 0 睡) + `sem_post` (加 1, 唤醒一个); 初值决定行为 |
| §31.1 | 历史名 | `P()` = `sem_wait` (prolaag/probeer), `V()` = `sem_post` (verhoog); 也称 down/up |
| §31.1 | 不变量 | Dijkstra 原版: 值为负时, 绝对值 = 等待线程数 |
| §31.2 | 二值信号量 | 初值 1; 状态只有 0/1; 等价于互斥锁 |
| §31.3 | 顺序同步 | 初值 0; parent `wait`, child `post`; 两种执行顺序都正确 |
| §31.4 | 生产者/消费者 | `empty` = MAX, `full` = 0; 加 `mutex` 互斥; **顺序错则死锁** |
| §31.5 | 读者-写者 | `readers` 计数 + `writelock`; 首读者锁写, 末读者放写 |
| §31.6 | 哲学家就餐 | 全拿左叉 ⇒ 死锁; 一人反序拿 ⇒ 破环 |
| §31.7 | 线程节流 | 初值 = 允许并发的上限; 防止 thrash |
| §31.8 | Zemaphore | value + lock + CV; `while (value <= 0) wait`; 值不低于 0 |
| §31.9 | 总结 | 信号量可当锁也可当条件; 泛化要小心 |

---

## 1. §31.1 信号量的定义 (p.1-3)

> **CRUX: HOW TO USE SEMAPHORES (如何使用信号量)**
> How can we use semaphores instead of locks and condition variables? What is the definition of a semaphore? What is a binary semaphore? Is it straightforward to build a semaphore out of locks and condition variables? To build locks and condition variables out of semaphores?

### 1.1 对象与两个操作

**信号量 (semaphore)**: 一个含**整数值 (integer value)** 的对象, 只能通过两条**原子**例程访问:

```c
#include <semaphore.h>

sem_t s;
sem_init(&s, 0, 1);
```

`sem_init` 的参数:

| 参数 | 含义 |
|---|---|
| `&s` | 要初始化的信号量 |
| `0` | 第二参数为 0 表示**同一进程内的线程间共享**; 跨进程共享需非 0 (见 man page) |
| `1` | **初值**; 它决定信号量的行为 |

### 1.2 两个操作的语义 (Fig 31.2)

```c
int sem_wait(sem_t *s) {
    decrement the value of semaphore s by one
    wait if value of semaphore s is negative
}

int sem_post(sem_t *s) {
    increment the value of semaphore s by one
    if there are one or more threads waiting, wake one
}
```

- `sem_wait`: 先把值**减一**; 若减完为**负**, 调用者睡眠; 否则立即返回.
- `sem_post`: 把值**加一**; 若有等待者, 唤醒**一个**.

这两条操作**原子**执行. 多线程同时调用时, 内部也需要临界区保护, 但这是实现细节, 使用者可以假设它们不可分割.

### 1.3 历史名与不变量

- `sem_wait` 旧名 **`P()`**; `sem_post` 旧名 **`V()`**. 这两个字母来自荷兰语, 具体词源在历史上变过: 早期说 `P` 来自 `passering` (通过), `V` 来自 `vrijgave` (释放); 后来 Dijkstra 说 `P` 是 `prolaag` (由 `probeer` 尝试 + `verlaag` 减少 缩成), `V` 是 `verhoog` (增加). 也有人叫 **down / up**.
- **不变量 (Dijkstra 原版)**: 当信号量的值为**负**时, 其**绝对值等于等待线程数**. 例: 值 $-3$ 表示 3 个线程在睡.

书上强调: 这个不变量「用户一般看不到」, 但值得记住, 因为它解释了「负值不是错误, 而是在记账」.

### 1.4 一个常见误解

信号量**不是**「一个可以被随意读写的整数 + 两个函数」. 用户**不能**直接读它的值来做判断, 因为读到的值随时可能被别的线程改掉; 所有同步决策必须通过 `wait`/`post` 完成.

> **命题 31.1 (初值 = 初始化后愿意立刻发放的资源数) (自拟)**
> **假设**: 信号量初值为 $v$, 初始无等待者.
> **结论**: 在没有任何 `post` 之前, 最多有 $v$ 个 `wait` 能立即通过; 第 $v+1$ 个 `wait` 会把值减到负并睡眠.
> **证明思路**: 每次 `wait` 把值减一, 只有减完仍非负才立即返回; 从 $v$ 开始, 前 $v$ 次减到 $v-1, \dots, 0$ 都非负, 第 $v+1$ 次减到 $-1$ 为负, 故睡. 这正是「初值 = 可立刻给出的资源数」.
> **来源**: OSTEP 31 §31.3 的 Kivolowitz 提示.

---

## 2. §31.2 二值信号量 (锁) (p.3-4)

### 2.1 用信号量当锁 (Fig 31.3)

```c
sem_t m;
sem_init(&m, 0, X);      // init to X; what should X be?

sem_wait(&m);
// critical section here
sem_post(&m);
```

初值 `X` 取多少? 答案是 **1**.

理由: 锁只有「持有」与「未持有」两个状态; 初值 1 表示「一开始可以把锁发出去一次」. 若取 0, 第一个 `sem_wait` 就会睡, 没人能进临界区; 若取大于 1, 多个线程能同时通过, 互斥失效.

### 2.2 单线程 trace (Fig 31.4)

单线程时值从 1 减到 0, `wait` 立即返回; `post` 加回 1, 无等待者可唤醒. 两线程的情形见下.

### 2.3 两线程 trace (Fig 31.5)

设 Thread 0 先拿锁, Thread 1 后到.

| 值 | T0 状态 | T1 状态 | 动作 |
|---|---|---|---|
| 1 | Run | Ready | 初始 |
| 0 | Run | Ready | T0 `wait` 返回, 进临界区 |
| 0 | Ready | Run | T0 被中断, 切到 T1 |
| -1 | Ready | Run | T1 `wait`, 值减到 $-1$ |
| -1 | Ready | Sleep | T1 发现值为负, 睡 |
| -1 | Run | Sleep | 切回 T0, T0 继续临界区 |
| -1 | Run | Sleep | T0 `post`, 值加到 0 |
| 0 | Run | Ready | T0 `post` 唤醒 T1 |
| 0 | Ready | Run | 切到 T1 |
| 0 | Ready | Run | T1 从 `wait` 返回 |
| 1 | Ready | Run | T1 `post`, 值加回 1 |

要点: T1 尝试拿已持有的锁时, **值变负并睡眠**; 只有 T0 再次运行并 `post` 后, T1 才被唤醒.

### 2.4 为什么叫二值信号量

用锁时, 信号量的值只会在 **0 与 1** 之间变化 (等待时可能短暂为负, 但「有效状态」就是「有无」两种), 所以叫 **二值信号量 (binary semaphore)**. 若只用二值语义, 完全可以用更简单的实现, 不必支持任意计数.

---

## 3. §31.3 用信号量做顺序同步 (p.4-6)

### 3.1 问题: 父等子

信号量的第二个经典用途是**排序 (ordering)**: 让一个线程等另一个线程完成某事.

```c
// Figure 31.6 -- A Parent Waiting For Its Child (补 #include)
#include <stdio.h>
#include <pthread.h>
#include <semaphore.h>
#include "common_threads.h"

sem_t s;

void *child(void *arg) {
    printf("child\n");
    sem_post(&s);                 // signal here: child is done
    return NULL;
}

int main(int argc, char *argv[]) {
    sem_init(&s, 0, 0);           // 初值 0: 一开始没有已完成资源
    printf("parent: begin\n");
    pthread_t c;
    Pthread_create(&c, NULL, child, NULL);
    sem_wait(&s);                 // wait here for child
    printf("parent: end\n");
    return 0;
}
```

初值 `X` 应该是 **0**: 一开始没有任何「已完成」的资源可以拿.

### 3.2 情形 1: parent 先 wait (Fig 31.7)

| 值 | Parent | Child | 动作 |
|---|---|---|---|
| 0 | Run | Ready | 创建 child |
| -1 | Run | Ready | parent `wait`, 值减到 $-1$ |
| -1 | Sleep | Ready | 值为负, parent 睡 |
| -1 | Sleep | Run | 切到 child |
| -1 | Sleep | Run | child `post`, 值加到 0 |
| 0 | Ready | Run | 唤醒 parent |
| 0 | Run | Ready | parent 从 `wait` 返回 |

### 3.3 情形 2: child 先 post (Fig 31.8)

| 值 | Parent | Child | 动作 |
|---|---|---|---|
| 0 | Run | Ready | 创建 child |
| 0 | Ready | Run | 切到 child |
| 1 | Ready | Run | child `post`, 值加到 1 |
| 1 | Ready | Run | 无等待者, 不唤醒 |
| 1 | Run | Ready | parent `wait`, 值减到 0 |
| 0 | Run | Ready | 非负, 立即返回 |

**关键**: child 先 `post` 时, 值从 0 变 1, 这个「通知」被**保存**下来; parent 后来 `wait` 直接把 1 消费掉, 不睡. 这与条件变量「无等待者时 signal 丢失」形成鲜明对比.

### 3.4 设置初值的通用思路

> **TIP: SETTING THE VALUE OF A SEMAPHORE (如何定初值)**
> 想「初始化之后, 我愿意立刻给出多少份资源」. 锁: 1 份 (愿意立刻把锁发出去). 顺序: 0 份 (开始时没有任何「已完成」). 缓冲区: `empty` 给 MAX 份空位, `full` 给 0 份数据.

---

## 4. §31.4 生产者/消费者 (有界缓冲区) (p.6-11)

问题定义见 Ch.30: 生产者放数据, 消费者取数据, 缓冲区容量有限.

### 4.1 put/get (Fig 31.9)

```c
int buffer[MAX];
int fill = 0;
int use = 0;

void put(int value) {
    buffer[fill] = value;          // Line F1
    fill = (fill + 1) % MAX;       // Line F2
}

int get() {
    int tmp = buffer[use];         // Line G1
    use = (use + 1) % MAX;         // Line G2
    return tmp;
}
```

### 4.2 初版: 两个信号量 (Fig 31.10)

> 下面两段 (Fig 31.10 / Fig 31.11 / Fig 31.12) 是书中的**同步逻辑片段**, 省略了 `main`, 全局变量初始化与 `loops` 的定义; 可运行的完整版见 §4.6 的 `pc_sem.c`.

```c
sem_t empty;
sem_t full;

void *producer(void *arg) {
    int i;
    for (i = 0; i < loops; i++) {
        sem_wait(&empty);          // Line P1: 等空位
        put(i);                    // Line P2
        sem_post(&full);           // Line P3: 通知有数据
    }
    return NULL;
}

void *consumer(void *arg) {
    int tmp = 0;
    while (tmp != -1) {
        sem_wait(&full);           // Line C1: 等数据
        tmp = get();               // Line C2
        sem_post(&empty);          // Line C3: 通知有空位
        printf("%d\n", tmp);
    }
    return NULL;
}

int main(int argc, char *argv[]) {
    // ...
    sem_init(&empty, 0, MAX);      // MAX are empty
    sem_init(&full, 0, 0);         // 0 are full
    // ...
}
```

**MAX = 1 且单 producer / 单 consumer 时能工作**:

1. consumer 先跑, `wait(&full)` 把值减到 $-1$, 睡.
2. producer 跑, `wait(&empty)` (初值 1) 通过, 放入数据, `post(&full)` 把值从 $-1$ 加到 0 并唤醒 consumer.
3. producer 若继续, 下一轮 `wait(&empty)` 会因值为 0 而睡; 若 consumer 先跑, 它取走数据并 `post(&empty)`.

多 producer / 多 consumer 也能工作, **只要 MAX = 1**. 但 MAX > 1 时出问题.

### 4.3 MAX > 1 的竞态

设 MAX = 10, 两个 producer Pa 与 Pb 同时调 `put`.

1. Pa 先跑, 在 F1 把数据写进 `buffer[0]`, 但**还没来得及**把 `fill` 加到 1 就被中断.
2. Pb 跑, 也在 F1 把数据写进 `buffer[0]`, **覆盖了 Pa 的数据**.
3. 两份数据只剩一份 ⇒ 数据丢失.

根因: `put` 里的「写 buffer + 改 `fill`」是**临界区**, 初版没有互斥.

### 4.4 错误加锁: 死锁 (Fig 31.11)

最直接的想法是加一把 `mutex`:

```c
void *producer(void *arg) {
    int i;
    for (i = 0; i < loops; i++) {
        sem_wait(&mutex);          // Line P0 (NEW LINE)
        sem_wait(&empty);          // Line P1
        put(i);                    // Line P2
        sem_post(&full);           // Line P3
        sem_post(&mutex);          // Line P4 (NEW LINE)
    }
    return NULL;
}

void *consumer(void *arg) {
    int i;
    for (i = 0; i < loops; i++) {
        sem_wait(&mutex);          // Line C0 (NEW LINE)
        sem_wait(&full);           // Line C1
        int tmp = get();           // Line C2
        sem_post(&empty);          // Line C3
        sem_post(&mutex);          // Line C4 (NEW LINE)
        printf("%d\n", tmp);
    }
    return NULL;
}
```

这**不工作**, 会**死锁**:

1. consumer 先跑, 拿到 `mutex` (C0), 然后 `wait(&full)` (C1); 缓冲区空, 值变负, consumer **睡**, 但它**仍持有 mutex**.
2. producer 跑, 第一件事 `wait(&mutex)` (P0); mutex 被 consumer 持有, producer 也**睡**.
3. consumer 等 `full`, producer 等 `mutex`; 而能 `post(&full)` 的正是 producer ⇒ **循环等待**.

### 4.5 正确版: 缩小锁的范围 (Fig 31.12)

把 `mutex` 的获取/释放**只包住 `put`/`get`**, 不包住 `empty`/`full` 的等待:

```c
void *producer(void *arg) {
    int i;
    for (i = 0; i < loops; i++) {
        sem_wait(&empty);          // Line P1: 先等资源
        sem_wait(&mutex);          // Line P1.5 (lock)
        put(i);                    // Line P2
        sem_post(&mutex);          // Line P2.5 (unlock)
        sem_post(&full);           // Line P3
    }
    return NULL;
}

void *consumer(void *arg) {
    int i;
    for (i = 0; i < loops; i++) {
        sem_wait(&full);           // Line C1: 先等数据
        sem_wait(&mutex);          // Line C1.5 (lock)
        int tmp = get();           // Line C2
        sem_post(&mutex);          // Line C2.5 (unlock)
        sem_post(&empty);          // Line C3
        printf("%d\n", tmp);
    }
    return NULL;
}
```

**加锁顺序的规则**: 先 `wait` **资源信号量** (`empty` 或 `full`), 再 `wait` **互斥信号量** (`mutex`). 释放顺序相反. 这样等资源时**不持锁**, 不会挡住对方 `post`.

### 4.6 完整可运行程序

```c
// pc_sem.c -- 信号量版生产者/消费者 (对应 Fig 31.9-31.12)
#include <stdio.h>
#include <pthread.h>
#include <semaphore.h>
#include <assert.h>

#define MAX   5
#define LOOPS 20

int buffer[MAX];
int fill = 0;
int use  = 0;

sem_t empty;                         // 空位数
sem_t full;                          // 数据数
sem_t mutex;                         // 保护 buffer/fill/use

void put(int value) {
    buffer[fill] = value;
    fill = (fill + 1) % MAX;
}

int get(void) {
    int tmp = buffer[use];
    use = (use + 1) % MAX;
    return tmp;
}

void *producer(void *arg) {
    (void) arg;
    for (int i = 0; i < LOOPS; i++) {
        sem_wait(&empty);            // 先等空位
        sem_wait(&mutex);            // 再拿锁
        put(i);
        sem_post(&mutex);            // 放锁
        sem_post(&full);             // 通知有数据
    }
    return NULL;
}

void *consumer(void *arg) {
    (void) arg;
    for (int i = 0; i < LOOPS; i++) {
        sem_wait(&full);             // 先等数据
        sem_wait(&mutex);
        int tmp = get();
        sem_post(&mutex);
        sem_post(&empty);            // 通知有空位
        printf("%d\n", tmp);
    }
    return NULL;
}

int main(void) {
    pthread_t p, c;
    sem_init(&empty, 0, MAX);        // MAX 个空位
    sem_init(&full,  0, 0);          // 0 个数据
    sem_init(&mutex, 0, 1);          // 二值锁
    assert(pthread_create(&p, NULL, producer, NULL) == 0);
    assert(pthread_create(&c, NULL, consumer, NULL) == 0);
    assert(pthread_join(p, NULL) == 0);
    assert(pthread_join(c, NULL) == 0);
    printf("done\n");
    return 0;
}
```

编译运行:

```text
prompt> gcc -o pc_sem pc_sem.c -Wall -pthread
prompt> ./pc_sem
0
1
...
19
done
```

若环境是 macOS, 系统头文件可能没有 `sem_init` (POSIX 匿名信号量); 书上的 Homework 也提示 Mac 上要先用锁 + CV 实现一个信号量 (即 §31.8 的 Zemaphore), 或者用命名信号量 `sem_open`. Linux 上可直接编译.

---

## 5. §31.5 读者-写者锁 (p.11-12)

### 5.1 动机

不同的访问需要不同的锁:

- **写 (insert / update)**: 改变数据结构, 必须独占.
- **读 (lookup)**: 只读; 只要没有写者正在改, **多个读者可以并发**.

支持这种模式的锁叫 **读者-写者锁 (reader-writer lock)** [CHP71].

### 5.2 实现 (Fig 31.13)

```c
typedef struct _rwlock_t {
    sem_t lock;            // binary semaphore (basic lock)
    sem_t writelock;       // allow ONE writer/MANY readers
    int   readers;         // #readers in critical section
} rwlock_t;

void rwlock_init(rwlock_t *rw) {
    rw->readers = 0;
    sem_init(&rw->lock, 0, 1);
    sem_init(&rw->writelock, 0, 1);
}

void rwlock_acquire_readlock(rwlock_t *rw) {
    sem_wait(&rw->lock);
    rw->readers++;
    if (rw->readers == 1)              // first reader gets writelock
        sem_wait(&rw->writelock);
    sem_post(&rw->lock);
}

void rwlock_release_readlock(rwlock_t *rw) {
    sem_wait(&rw->lock);
    rw->readers--;
    if (rw->readers == 0)              // last reader lets it go
        sem_post(&rw->writelock);
    sem_post(&rw->lock);
}

void rwlock_acquire_writelock(rwlock_t *rw) {
    sem_wait(&rw->writelock);
}

void rwlock_release_writelock(rwlock_t *rw) {
    sem_post(&rw->writelock);
}
```

### 5.3 机制

`lock` 保护 `readers`; 首读者 `wait(&writelock)` 挡住写者, 后续读者只加计数; 末读者 `post(&writelock)` 放行写者; 写者直接对 `writelock` 做 `wait`/`post`.

### 5.4 缺点: 写者饥饿

这个实现**偏向读者**: 只要读者源源不断地来, `readers` 永远不归 0, 写者就永远拿不到 `writelock`. 这叫 **写者饥饿 (writer starvation)**.

更复杂的实现可以在写者等待时**阻止新读者进入** (例如加一个 `writer_waiting` 标志, 让新读者在写者后面排队). 书上把这留作练习.

### 5.5 完整可运行测试

```c
// rwlock_demo.c -- 3 readers + 1 writer
#include <stdio.h>
#include <pthread.h>
#include <semaphore.h>
#include <assert.h>

typedef struct _rwlock_t { sem_t lock, writelock; int readers; } rwlock_t;

static void rwlock_init(rwlock_t *rw) {
    rw->readers = 0;
    sem_init(&rw->lock, 0, 1);
    sem_init(&rw->writelock, 0, 1);
}

static void rwlock_acquire_readlock(rwlock_t *rw) {
    sem_wait(&rw->lock);
    rw->readers++;
    if (rw->readers == 1)
        sem_wait(&rw->writelock);
    sem_post(&rw->lock);
}

static void rwlock_release_readlock(rwlock_t *rw) {
    sem_wait(&rw->lock);
    rw->readers--;
    if (rw->readers == 0)
        sem_post(&rw->writelock);
    sem_post(&rw->lock);
}

static void rwlock_acquire_writelock(rwlock_t *rw) { sem_wait(&rw->writelock); }
static void rwlock_release_writelock(rwlock_t *rw) { sem_post(&rw->writelock); }

static rwlock_t rw;
static int shared = 0;

static void *reader(void *arg) {
    (void) arg;
    for (int i = 0; i < 1000; i++) {
        rwlock_acquire_readlock(&rw);
        int snapshot = shared;              // 只读
        (void) snapshot;
        rwlock_release_readlock(&rw);
    }
    return NULL;
}

static void *writer(void *arg) {
    (void) arg;
    for (int i = 0; i < 1000; i++) {
        rwlock_acquire_writelock(&rw);
        shared++;                          // 独占写
        rwlock_release_writelock(&rw);
    }
    return NULL;
}

int main(void) {
    pthread_t r[3], w;
    rwlock_init(&rw);
    for (long i = 0; i < 3; i++)
        assert(pthread_create(&r[i], NULL, reader, (void *) i) == 0);
    assert(pthread_create(&w, NULL, writer, NULL) == 0);
    for (int i = 0; i < 3; i++)
        assert(pthread_join(r[i], NULL) == 0);
    assert(pthread_join(w, NULL) == 0);
    printf("final shared = %d (expect 1000)\n", shared);
    return 0;
}
```

### 5.6 ASIDE: Hill 定律

> **TIP: SIMPLE AND DUMB CAN BE BETTER (简单笨拙可能更好, HILL'S LAW)**
> 不要低估简单方案. 加锁时, 简单的**自旋锁**常常最好, 因为它易实现且快. 读者-写者锁听起来高级, 但实现复杂, 复杂往往意味着慢. **先试简单笨拙的方案**.

Hill 在研究 CPU cache 时发现, 简单的**直接映射 (direct-mapped)** cache 常常比花哨的**组相联 (set-associative)** 设计表现更好, 因为简单设计查得快. 他总结为「**Big and dumb is better**」, 这就是 **Hill 定律**.

注意: 读者-写者锁**不一定**比普通锁快. 它增加簿记开销, 高争用或读临界区很短时可能更慢 [CB08].

---

## 6. §31.6 哲学家就餐 (p.13-16)

### 6.1 哲学家就餐问题 (dining philosophers problem) 设定

五个哲学家围圆桌坐, 每两人之间有一把叉子, 共五把. 哲学家会交替**思考**与**吃饭**; 吃饭需要**左右两把叉子**.

每个哲学家的主循环 (线程号 `p` 从 0 到 4):

```c
while (1) {
    think();
    get_forks(p);
    eat();
    put_forks(p);
}
```

目标是让 `get_forks` / `put_forks` 满足: **无死锁**, **无饥饿**, **并发度高**.

### 6.2 辅助函数

```c
int left(int p)  { return p; }
int right(int p) { return (p + 1) % 5; }
```

`p` 的左边是 `forks[p]`; 右边是 `forks[(p+1) % 5]`. 取模处理 P4 的右边是 `f0` 的情况.

五把叉子用五个二值信号量表示, 初值都是 1:

```c
sem_t forks[5];
for (int i = 0; i < 5; i++)
    sem_init(&forks[i], 0, 1);
```

### 6.3 错误解: 全拿左叉 (Fig 31.15)

```c
void get_forks(int p) {
    sem_wait(&forks[left(p)]);       // 先拿左
    sem_wait(&forks[right(p)]);      // 再拿右
}

void put_forks(int p) {
    sem_post(&forks[left(p)]);
    sem_post(&forks[right(p)]);
}
```

**死锁**: 若每个哲学家都先拿到左叉, 再等右叉:

- P0 持 f0 等 f1, P1 持 f1 等 f2, P2 持 f2 等 f3, P3 持 f3 等 f4, P4 持 f4 等 f0.

五把叉子全被持有, 每个人都在等下一把 ⇒ **循环等待 (circular wait)**, 谁也无法前进.

### 6.4 正确解: 打破依赖 (Fig 31.16)

让**最高号的 P4 反序拿**: 先右后左; 其余仍先左后右.

```c
void get_forks(int p) {
    if (p == 4) {
        sem_wait(&forks[right(p)]);  // P4 先拿右 (f0)
        sem_wait(&forks[left(p)]);   // 再拿左 (f4)
    } else {
        sem_wait(&forks[left(p)]);   // 其余先拿左
        sem_wait(&forks[right(p)]);  // 再拿右
    }
}
```

`put_forks` 不变.

**为什么能破环**: 若所有人都拿到第一把叉子, P4 拿的是 f0, 而 f0 同时是 P0 的**左叉**. 于是 P0 与 P4 争 f0, 不可能同时持有; 至少有一人拿不到第一把叉, 循环等待被打破. 这与 Lec09 的「**全序资源申请 (total ordering)**」是同一思想: 给所有资源一个全序, 每个线程按同一方向申请.

### 6.5 完整可运行程序

```c
// dining.c -- 5 个哲学家, P4 反序拿叉
#include <stdio.h>
#include <pthread.h>
#include <semaphore.h>
#include <assert.h>

#define N 5
#define MEALS 3

sem_t forks[N];

int left(int p)  { return p; }
int right(int p) { return (p + 1) % N; }

void get_forks(int p) {
    if (p == 4) {
        sem_wait(&forks[right(p)]);
        sem_wait(&forks[left(p)]);
    } else {
        sem_wait(&forks[left(p)]);
        sem_wait(&forks[right(p)]);
    }
}

void put_forks(int p) {
    sem_post(&forks[left(p)]);
    sem_post(&forks[right(p)]);
}

void *philosopher(void *arg) {
    long p = (long) arg;
    for (int i = 0; i < MEALS; i++) {
        get_forks((int) p);
        printf("philosopher %ld eating (meal %d)\n", p, i + 1);
        put_forks((int) p);
    }
    return NULL;
}

int main(void) {
    pthread_t t[N];
    for (int i = 0; i < N; i++)
        sem_init(&forks[i], 0, 1);
    for (long i = 0; i < N; i++)
        assert(pthread_create(&t[i], NULL, philosopher, (void *) i) == 0);
    for (int i = 0; i < N; i++)
        assert(pthread_join(t[i], NULL) == 0);
    printf("all done\n");
    return 0;
}
```

注意: 这里省略了 `think()` (真实程序应让哲学家思考一段时间); 没有 `think` 时, 五个线程会尽快抢叉, 仍应能全部完成, 因为破环解保证无死锁.

---

## 7. §31.7 线程节流 (p.16)

**问题**: 如何防止「太多」线程同时做某事, 把系统拖垮?

**解法**: 用一个信号量限制并发数, 初值设为「允许的上限」. 这叫 **节流 (throttling)**, 属于**准入控制 (admission control)**.

典型场景: 创建几百个线程并行计算, 但某段代码 (**内存密集区, memory-intensive region**) 每个线程都要申请大量内存. 若全部同时进入, 总申请量超过物理内存, 系统开始 **thrash (换页颠簸)**, 整个计算慢如蜗牛.

```c
sem_t throttle;
sem_init(&throttle, 0, MAX_CONCURRENT);

// 进入内存密集区前:
sem_wait(&throttle);
// ... 内存密集区 ...
sem_post(&throttle);
```

初值 = 最多允许多少个线程同时在里面. 第 `MAX_CONCURRENT + 1` 个线程会在 `sem_wait` 处睡, 直到有人 `post`.

---

## 8. §31.8 用锁 + CV 实现信号量: Zemaphore (p.16-18)

### 8.1 实现 (Fig 31.17)

```c
// Figure 31.17 -- 用锁 + CV 实现信号量 (Cond_* / Mutex_* 见 Ch.27 的 common_threads.h)
#include <pthread.h>
#include "common_threads.h"

typedef struct __Zem_t {
    int value;
    pthread_cond_t cond;
    pthread_mutex_t lock;
} Zem_t;

// only one thread can call this
void Zem_init(Zem_t *s, int value) {
    s->value = value;
    Cond_init(&s->cond);
    Mutex_init(&s->lock);
}

void Zem_wait(Zem_t *s) {
    Mutex_lock(&s->lock);
    while (s->value <= 0)
        Cond_wait(&s->cond, &s->lock);
    s->value--;
    Mutex_unlock(&s->lock);
}

void Zem_post(Zem_t *s) {
    Mutex_lock(&s->lock);
    s->value++;
    Cond_signal(&s->cond);
    Mutex_unlock(&s->lock);
}
```

### 8.2 与 Dijkstra 原版的差异

- **Zemaphore 的 `value` 不会小于 0**. 它不靠负值记录等待者数, 而是靠条件变量的队列.
- **Dijkstra 原版**允许值为负, 负值的绝对值 = 等待线程数.

书里说, Zemaphore 的行为「更容易实现, 且与当前 Linux 实现一致」.

### 8.3 为什么 `wait` 里用 `while`

`Cond_wait` 是 Mesa 语义的: 醒来时 `value` 可能又被别的线程减到 0 或负. 所以必须 `while (s->value <= 0)` 重新检查, 不能 `if`. 这里正好把 Ch.30 的规则用上了.

### 8.4 反向为什么难

**用信号量实现条件变量要难得多**. 条件变量的 `wait` 需要**原子地「释放锁 + 睡眠」**, 而信号量没有「一次原子地释放另一把锁并睡眠」的接口. Birrell 记录了在 Windows 上实现时出现的一连串 bug [B04]. 这说明「信号量是锁 + CV 的泛化」这个说法**并不完全成立**.

> **TIP: BE CAREFUL WITH GENERALIZATION (泛化要小心)**
> Lampson: 「Don't generalize; generalizations are generally wrong」. 信号量可以看作锁与条件变量的泛化, 但这种泛化不一定必要, 也不一定更好.

---

## 9. 信号量的状态语义: 本章三问

### 9.1 记不记历史状态

**信号量记历史, 而且就是靠历史工作**. 它的整数值就是「**尚未被消费的 post 数**」:

- 无人等待时 `sem_post`, 值加一, 这次通知被**保存**下来.
- 后来的 `sem_wait` 看到正值, 直接减一并通过, 相当于**消费**了之前的 `post`.

这就是为什么顺序同步 (初值 0) 里, child 先 `post` 也不会丢: 值从 0 变 1, parent 后来 `wait` 拿到它. 这与 CV「无等待者时 signal 丢失」是**根本区别**.

### 9.2 谁 wait, 谁 post

- **谁 wait**: 需要资源/需要等事件的线程, 调 `sem_wait`.
- **谁 post**: 产生资源/完成事件的线程, 调 `sem_post`.

关键是: **`sem_wait` 与 `sem_post` 不必由同一线程配对**. 例如 join 里 parent `wait`, child `post`; 生产者/消费者里 producer `post(&full)`, consumer `wait(&full)`. 这正是 2023 Final 判断题「`sem_wait` 与 `sem_post` 必须同一线程」为**假**的原因.

对比: 互斥锁的 `lock` 与 `unlock` **必须由同一线程** (谁加锁谁解锁); 信号量没有这个限制.

### 9.3 Mesa 语义下为什么用 `while`

信号量本身**不需要 while**: `sem_wait` 是「减一 + 必要时睡」的原子操作, 醒来时值已经被 `post` 加过, 语义上保证通过. 你写不出「醒来后发现值又没了」的情况, 除非用错.

但有两处仍然出现 `while`:

1. **用锁 + CV 实现信号量 (Zemaphore)**: `while (s->value <= 0)` 重新检查, 因为 `Cond_wait` 是 Mesa 语义.
2. **用信号量实现「条件等待」**: 若把信号量当 CV 用 (等任意谓词), 必须自己 `while` 重查共享状态, 因为信号量只保证「计数」, 不保证谓词成立.

### 9.4 对照表

| 原语 | 记不记历史 | 谁 wait | 谁 signal / post | 同一线程配对? | Mesa 下是否 `while` |
|---|---|---|---|---|---|
| 互斥锁 | 只记当前 held/free | 抢不到锁者 | 持锁者 `unlock` | **必须** | 不适用 |
| 条件变量 | **不记**; signal 会丢 | 条件不满足者 | 改状态者 `signal` | 否 | **是** |
| 信号量 | **记计数**; post 可累积 | 资源不足者 | 产生资源者 `sem_post` | **不必** | 本身不需要; Zemaphore 需要 |

---

## 10. 小结

1. 信号量 = 整数 + `sem_wait` (减一, 负则睡) + `sem_post` (加一, 唤醒一个).
2. **初值决定用途**: 1 = 锁; 0 = 顺序; $N$ = 计数资源.
3. 二值信号量等价于互斥锁; 值只有 0/1.
4. 顺序同步里 child 先 `post` 不丢通知, 因为信号量**记历史**; CV 则会丢.
5. 生产者/消费者: `empty` 初值 MAX, `full` 初值 0; 还要一把 `mutex` 保护 `put`/`get`.
6. **加锁顺序**: 先等资源信号量, 再拿 mutex; 顺序反了会死锁.
7. 读者-写者: 首读者锁写, 末读者放写; 简单版**偏向读者**, 写者可能饥饿.
8. 哲学家就餐: 全拿左叉死锁; 一人反序拿 (或全序申请) 破环.
9. 线程节流: 信号量初值 = 并发上限.
10. Zemaphore 用 value + lock + CV; `sem_wait`/`sem_post` 不必同一线程, 互斥锁的 lock/unlock 必须同一线程.

---

## 11. 术语对照

| 中文 | English | 说明 |
|---|---|---|
| 信号量 | semaphore | 带整数值的同步对象 |
| 二值信号量 | binary semaphore | 值只有 0/1, 当锁用 |
| 计数信号量 | counting semaphore | 初值 $N$, 表示 $N$ 份资源 |
| 等待 | `sem_wait` / `P` / `down` | 减一, 负则睡 |
| 发布 | `sem_post` / `V` / `up` | 加一, 唤醒一个 |
| 顺序同步 | ordering | 用初值 0 让一个线程等另一个 |
| 生产者/消费者 | producer/consumer | 有界缓冲区问题 |
| 有界缓冲区 | bounded buffer | 容量有限的共享队列 |
| 互斥 | mutual exclusion | 同一时刻至多一个线程在临界区 |
| 读者-写者锁 | reader-writer lock | 多读者并发, 写者独占 |
| 写者饥饿 | writer starvation | 读者不断来, 写者永不获锁 |
| 哲学家就餐 | dining philosophers | 五叉五人的循环等待问题 |
| 节流 | throttling | 限制并发进入某区域的线程数 |

---

## 12. 代码清单 (入口 · 返回 · 考点)

| 出处 | 名称 | 入口 | 输出 / 结果 | 考点 |
|---|---|---|---|---|
| Fig 31.1 | `sem_init` | `&s, 0, 1` | 0 成功 | 第二参数 0 = 线程间共享 |
| Fig 31.2 | `sem_wait`/`sem_post` | 信号量指针 | 无 | 减一/加一; 负值睡 |
| Fig 31.3 | 二值锁 | 初值 1 | 无 | 初值 = 1 |
| Fig 31.6 | 顺序同步 | 初值 0 | `parent: begin/end` | 两种顺序; post 可累积 |
| Fig 31.9 | put/get | `fill`, `use` | 无 | 环形下标 |
| Fig 31.10 | 初版 P/C | `empty=MAX`, `full=0` | MAX=1 正确 | 无 mutex 时 MAX>1 竞态 |
| Fig 31.11 | 错误加锁 | +`mutex` | **死锁** | 持锁等资源 |
| Fig 31.12 | 正确加锁 | 先资源后 mutex | 正确 | 缩小锁范围 |
| Fig 31.13 | RW lock | `readers` | 无 | 首读者/末读者 |
| Fig 31.15 | 哲学家错误 | 全先左 | **死锁** | 循环等待 |
| Fig 31.16 | 哲学家正确 | P4 反序 | 无死锁 | 破环 |
| Fig 31.17 | Zemaphore | `value`, lock, cond | 无 | 用 CV 实现信号量 |

---

## 13. 易错点与自测

**易错点**

1. 把信号量初值当「随便设」. 初值决定它是锁 (1), 顺序 (0), 还是计数资源 ($N$).
2. 以为 `sem_wait` 只是减一. 减完为负还要**睡**.
3. 以为 `sem_post` 一定要有人等才有用. 无人等时它把值加一, **保存**了这次通知.
4. 在生产者/消费者里先拿 `mutex` 再等 `empty`/`full`. 会死锁.
5. 忘了给 `put`/`get` 加 `mutex`. MAX > 1 时数据会被覆盖.
6. 以为读者-写者锁一定更快. 它簿记更多, 可能更慢.
7. 哲学家就餐里五人都先拿左叉. 必然循环等待.

**自测**

1. `sem_wait` 与 `sem_post` 的精确语义是什么? 值为负时代表什么?
2. 二值信号量的初值为什么必须是 1? 取 0 或 2 会怎样?
3. 顺序同步里初值为什么是 0? 画出 child 先 `post` 的 trace.
4. 生产者/消费者里 `empty` 与 `full` 的初值各是多少? 为什么?
5. 为什么「先拿 mutex 再等 full」会死锁? 谁等谁?
6. 正确的加锁顺序是什么? 为什么?
7. 读者-写者锁里, 首读者与末读者各做了什么?
8. 哲学家就餐的破环解为什么有效? 与全序资源申请是什么关系?
9. 为什么说 `sem_wait`/`sem_post` 不必同一线程? 举一个例子.
