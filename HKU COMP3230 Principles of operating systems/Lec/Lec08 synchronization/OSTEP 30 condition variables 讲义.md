# OSTEP Ch.30 -- Condition Variables: 条件变量

- **来源**: `Lec/Lec08 synchronization/OSTEP 30 condition variables.pdf` (19 页; 原书 `threads-cv.pdf`)
- **课程**: COMP3230B Principles of Operating Systems (HKU); 对应 `Lec/Lec08 synchronization/Lec08 synchronization.pdf` 的 condition variable 部分
- **原书**: OSTEP Ch.30, §30.1-§30.4
- **在线**: http://pages.cs.wisc.edu/~remzi/OSTEP/threads-cv.pdf
- **官方代码**: https://github.com/remzi-arpacidusseau/ostep-code/tree/master/threads-cv
- **公共头文件**: 代码里的 `Pthread_*` 包装函数与 `common_threads.h` 见 `Lec/Lec07 thread concept/OSTEP 27 threads api 讲义.md` §3.3
- **本章 Figure**: 30.1-30.15 (共 15 张; 全部讲解)
- **本章教材代码**: Fig 30.1 无同步的 join, Fig 30.2 自旋版, Fig 30.3 CV 版 join, Fig 30.4 无状态变量, Fig 30.5 无锁, Fig 30.6 put/get v1, Fig 30.7 生产者/消费者线程, Fig 30.8 单 CV + if, Fig 30.10 单 CV + while, Fig 30.12 两 CV + while, Fig 30.13/30.14 多 slot 正确版, Fig 30.15 覆盖条件; 另含 Fig 30.9/30.11 的逐步 trace 复述. **全部原文入库并加注**; 完整程序补全了 `main` 与 `#include`, 只展示同步逻辑的片段保留书中编号以便对照 trace.

> 一句话: 锁让线程**互斥**, 但无法让线程「**等到某条件成立**」; **条件变量 (condition variable, CV)** 是一个**显式等待队列**, `pthread_cond_wait` 原子地「**释放锁 + 睡眠**」, 醒来前**重新持锁**; `signal` 只唤醒**一个**, `broadcast` 唤醒**全部**. CV **完全不记历史**: 没有等待者时 `signal` 直接丢失, 所以必须用**独立状态变量**记录条件, 并在 **Mesa 语义**下用 `while` 循环重新检查. 学界用生产者/消费者问题把这三个坑 (if, 单 CV, 不持锁) 逐个暴露.

---

## 0. 一页速览

| 节 | 主题 | 关键点 |
|---|---|---|
| §30.1 | CV 定义 | 显式队列; `wait` 放锁 + 睡, 返回前重获锁; `signal` 唤醒一个 |
| §30.1 | join 例 | 状态变量 `done` 必要; 持锁 signal; `while` 而非 `if` |
| §30.1 | 反例 | 无 `done` ⇒ signal 丢失; 不持锁 ⇒ 检查与睡眠之间被插队 |
| §30.2 | 生产者/消费者 | 有界缓冲区; 多 producer / consumer |
| §30.2 | v1 单 CV + if | 两 consumer 时: 被唤者醒来发现数据被抢走, assertion 触发 |
| §30.2 | v2 单 CV + while | 修了 v1, 但 consumer 可能唤醒 consumer ⇒ 全员睡死 |
| §30.2 | v3 两 CV + while | `empty`/`fill` 分工, 定向唤醒, 正确 |
| §30.2 | 多 slot | `fill_ptr`/`use_ptr` 环形; `count` 判满/空 |
| §30.3 | 覆盖条件 | 各线程等不同阈值 ⇒ `broadcast`; 代价是多余唤醒 |
| §30.4 | 总结 | 持锁, 状态变量, while, 多 CV, 必要时 broadcast |

---

## 1. §30.1 定义与例程 (p.1-5)

### 1.1 问题: 线程要等一个条件

线程经常需要「等某件事成立再继续」. 最典型的例子是父线程等子线程结束, 即 **join**:

```c
// Figure 30.1 -- 还没有任何同步 (补 #include 以便对照)
#include <stdio.h>
#include <pthread.h>
#include "common_threads.h"

void *child(void *arg) {
    printf("child\n");
    // 问题: 如何表示「已完成」?
    return NULL;
}

int main(int argc, char *argv[]) {
    printf("parent: begin\n");
    pthread_t c;
    Pthread_create(&c, NULL, child, NULL);   // child
    // 问题: 如何等待 child?
    printf("parent: end\n");
    return 0;
}
```

期望输出:

```text
parent: begin
child
parent: end
```

### 1.2 自旋版 (Fig 30.2)

最直接的想法是共享一个标志, 父线程循环检查:

```c
// Figure 30.2 -- 自旋等待, 正确但极其低效 (补 #include)
#include <stdio.h>
#include <pthread.h>
#include "common_threads.h"

volatile int done = 0;

void *child(void *arg) {
    printf("child\n");
    done = 1;
    return NULL;
}

int main(int argc, char *argv[]) {
    printf("parent: begin\n");
    pthread_t c;
    Pthread_create(&c, NULL, child, NULL);
    while (done == 0)
        ;                                 // spin
    printf("parent: end\n");
    return 0;
}
```

`volatile` 只阻止编译器把读缓存进寄存器, **不提供原子性或内存序**. 这个版本「一般能工作」, 但父线程在整个等待期间**烧 CPU**, 而且某些情况下 (编译器/CPU 重排) 并不可靠.

> **CRUX: HOW TO WAIT FOR A CONDITION (如何等待一个条件)**
> In multi-threaded programs, it is often useful for a thread to wait for some condition to become true before proceeding. The simple approach, of just spinning until the condition becomes true, is grossly inefficient and wastes CPU cycles, and in some cases, can be incorrect. Thus, how should a thread wait for a condition?

### 1.3 条件变量的定义

**条件变量 (condition variable, CV)**: 一个**显式队列 (explicit queue)**, 线程在条件不满足时把自己挂上去等待; 另一个线程在改变状态后, 唤醒一个或多个等待者.

思想来源: Dijkstra 的「**私有信号量 (private semaphores)**」[D68]; Hoare 在研究 **monitor** 时把它命名为条件变量 [H74].

声明与初始化:

```c
pthread_cond_t c;                                  // 声明
pthread_cond_t c = PTHREAD_COND_INITIALIZER;       // 静态初始化
pthread_cond_init(&c, NULL);                       // 动态初始化
```

两个操作:

```c
int pthread_cond_wait(pthread_cond_t *c, pthread_mutex_t *m);
int pthread_cond_signal(pthread_cond_t *c);
```

- `wait`: 线程把自己挂到 `c` 的队列上并睡眠.
- `signal`: 唤醒 `c` 队列上的**一个**等待者 (至少一个).

### 1.4 `wait` 的关键语义

`pthread_cond_wait(c, m)` 调用时**必须已经持有锁 `m`**. 它在一次原子操作里:

1. **释放** `m`;
2. 把调用线程挂到 `c` 的队列并**睡眠**;
3. 被唤醒后,**重新获取** `m`, 然后才返回到调用者.

为什么必须释放锁? 若不释放, 能改变条件的线程根本进不了临界区, 永远无法 `signal`, 双方死锁.

为什么返回前要重新加锁? 为了让「从 `wait` 返回到检查条件」这段代码仍然受锁保护, 否则刚醒来条件就可能被改.

> 这个「放锁 + 睡」必须是**原子的**. 如果分成两步, 中间被插队, 就会重现 §1.8 的丢失唤醒竞态.

### 1.5 join 例: 用 CV 等待子线程 (Fig 30.3)

```c
// Figure 30.3 -- Parent Waiting For Child: Use A Condition Variable
#include <stdio.h>
#include <pthread.h>
#include "common_threads.h"

int done = 0;
pthread_mutex_t m = PTHREAD_MUTEX_INITIALIZER;
pthread_cond_t  c = PTHREAD_COND_INITIALIZER;

void thr_exit() {
    Pthread_mutex_lock(&m);
    done = 1;                          // 先改状态
    Pthread_cond_signal(&c);           // 再唤醒
    Pthread_mutex_unlock(&m);
}

void *child(void *arg) {
    printf("child\n");
    thr_exit();
    return NULL;
}

void thr_join() {
    Pthread_mutex_lock(&m);
    while (done == 0)
        Pthread_cond_wait(&c, &m);     // 放锁睡; 醒来重获锁
    Pthread_mutex_unlock(&m);
}

int main(int argc, char *argv[]) {
    printf("parent: begin\n");
    pthread_t p;
    Pthread_create(&p, NULL, child, NULL);
    thr_join();
    printf("parent: end\n");
    return 0;
}
```

### 1.6 两种执行顺序

1. **parent 先运行**: 创建 child 后继续跑, 调 `thr_join`; 拿锁, 看到 `done == 0`, 调 `wait` (放锁并睡). child 随后运行, 打印 `child`, 调 `thr_exit`: 拿锁, `done = 1`, `signal` 唤醒 parent, 放锁. parent 从 `wait` 返回 (已重新持锁), 退出循环, 放锁, 打印 `parent: end`.
2. **child 先运行**: child 置 `done = 1` 并 `signal` (此时没人等, 信号直接返回), 结束. parent 后调 `thr_join`, 看到 `done == 1`, **不进 `wait`**, 直接返回.

### 1.7 状态变量 `done` 为什么必要 (Fig 30.4)

去掉 `done`, 只保留锁和 CV:

```c
void thr_exit() {
    Pthread_mutex_lock(&m);
    Pthread_cond_signal(&c);           // 没有状态可改
    Pthread_mutex_unlock(&m);
}

void thr_join() {
    Pthread_mutex_lock(&m);
    Pthread_cond_wait(&c, &m);         // 无条件检查, 直接睡
    Pthread_mutex_unlock(&m);
}
```

若 child 先跑, `signal` 时父线程还没睡, 信号**丢失**. 父线程随后无条件 `wait`, 永远没人再 `signal`, 于是**永久睡死**.

**结论**: `done` 记录的是「线程关心的那个值」. 睡眠, 唤醒, 加锁**都围绕它**. CV 只是队列, 不记状态.

### 1.8 不持锁的竞态 (Fig 30.5)

再假设「不需要锁也能 wait/signal」:

```c
void thr_exit() {
    done = 1;
    Pthread_cond_signal(&c);
}

void thr_join() {
    if (done == 0)
        Pthread_cond_wait(&c);         // 假设接口允许不传锁
}
```

竞态如下: 父线程判断 `done == 0`, 决定要睡; 但在它真正调用 `wait` **之前**被中断. 子线程跑完, `done = 1`, `signal` (无人等, 丢失). 父线程回来后执行 `wait`, **永远睡下去**.

> **TIP: ALWAYS HOLD THE LOCK WHILE SIGNALING (发 signal 时始终持锁)**
> 虽然并非所有情况下都严格必要, 但持锁 signal 最简单也最不容易错. `wait` 侧则是**强制**: `wait` 假定调用时持锁, 睡时放锁, 返回前重新持锁. 一句话: 调用 `signal` 或 `wait` 时都持锁, 就不会错.

### 1.9 为什么先用 `while` 包起来

join 例里 `while` 看起来「只执行一次判断」, 似乎 `if` 也行. 但书里坚持 `while`, 理由在 §30.2 完全展开:

- **Mesa 语义**: signal 只表示「状态可能变了」, 被唤醒的线程真正运行时, 状态可能又被别人改了.
- **伪唤醒**: 某些实现可能在没有 signal 时唤醒等待者.

所以「醒来」不等于「条件成立」, 必须重新检查. 用 `while` 是**永远正确**的写法.

---

## 2. §30.2 生产者/消费者 (有界缓冲区) (p.6-14)

### 2.1 问题

**生产者/消费者问题 (producer/consumer problem)**, 又叫 **有界缓冲区问题 (bounded buffer problem)**, 最早由 Dijkstra 提出 [D72]. 场景:

- 一个或多个 **生产者 (producer)** 生成数据项, 放进缓冲区.
- 一个或多个 **消费者 (consumer)** 从缓冲区取出数据项消费.

真实系统中的例子:

- 多线程 Web 服务器: 生产者把 HTTP 请求放进工作队列, 消费者线程取出处理.
- UNIX 管道: `grep foo file.txt | wc -l` 中, `grep` 是生产者, `wc` 是消费者, 内核里的 **管道 (pipe)** 就是那个有界缓冲区.

缓冲区是共享资源, 所以**必须同步**, 否则会出现「往满的缓冲区写」或「从空的缓冲区读」.

### 2.2 put/get: 单 slot (Fig 30.6)

```c
int buffer;
int count = 0;                       // initially, empty

void put(int value) {
    assert(count == 0);              // 缓冲区必须为空
    count = 1;
    buffer = value;
}

int get() {
    assert(count == 1);              // 缓冲区必须为满
    count = 0;
    return buffer;
}
```

`put` 假定缓冲区为空, 放入值后把 `count` 置 1; `get` 假定为满, 取出后置 0. 单 slot 的协议就这两条断言.

### 2.3 生产者/消费者线程 (Fig 30.7)

```c
void *producer(void *arg) {
    int i;
    int loops = (int) arg;
    for (i = 0; i < loops; i++) {
        put(i);
    }
    return NULL;
}

void *consumer(void *arg) {
    while (1) {
        int tmp = get();
        printf("%d\n", tmp);
    }
    return NULL;
}
```

### 2.4 v1: 单 CV + `if` (Fig 30.8, 错误)

只加一把锁不够: 缓冲区满时生产者必须**等**, 空时消费者必须**等**. 于是引入一个 CV:

> 下面三段 (v1/v2/v3) 是书中的**同步逻辑片段**: 省略了 `#include`, 全局变量的初始化与 `main`, 只保留 p1-p6 / c1-c6 的骨架, 便于对照 trace. 可运行的完整版见 §2.10 的 `pc.c`.

```c
int loops;                          // must initialize somewhere...
cond_t cond;
mutex_t mutex;

void *producer(void *arg) {
    int i;
    for (i = 0; i < loops; i++) {
        Pthread_mutex_lock(&mutex);              // p1
        if (count == 1)                          // p2
            Pthread_cond_wait(&cond, &mutex);    // p3
        put(i);                                  // p4
        Pthread_cond_signal(&cond);              // p5
        Pthread_mutex_unlock(&mutex);            // p6
    }
    return NULL;
}

void *consumer(void *arg) {
    int i;
    for (i = 0; i < loops; i++) {
        Pthread_mutex_lock(&mutex);              // c1
        if (count == 0)                          // c2
            Pthread_cond_wait(&cond, &mutex);    // c3
        int tmp = get();                         // c4
        Pthread_cond_signal(&cond);              // c5
        Pthread_mutex_unlock(&mutex);            // c6
        printf("%d\n", tmp);
    }
    return NULL;
}
```

**单 producer + 单 consumer 时能工作**; 但**两个 consumer** 就出错.

### 2.5 v1 的错误 trace (Fig 30.9)

设 Tc1, Tc2 是消费者, Tp 是生产者, `count = 0` 开始.

1. Tc1 运行: 拿锁 (c1), 看 `count == 0` (c2), `wait` 睡 (c3), 放锁.
2. Tp 运行: 拿锁 (p1), 看 `count == 0`, 不睡; `put` 使 `count = 1` (p4); `signal` 唤醒 Tc1 (p5) — **Tc1 只是变成 ready, 还没运行**; Tp 继续, 发现缓冲满, `wait` 睡 (p6, p1-p3).
3. **Tc2 插进来**: 拿锁 (c1), 看到 `count == 1` (c2), **不睡**; `get` 取走数据, `count = 0` (c4); `signal` 唤醒 Tp (c5); 放锁 (c6).
4. Tc1 终于运行, 从 `wait` 返回 (重新持锁), 调 `get` (c4) — 但此时 `count == 0`, **assertion 触发**.

**根因 (Mesa 语义)**: producer 唤醒 Tc1 时, 只是告诉它「状态可能变了」; 从被唤醒到真正运行之间, 状态被 Tc2 改回去了. 唤醒**不保证**醒来时条件仍成立.

**Hoare 语义** 对比: 唤醒后**立即**把 CPU 交给被唤醒线程, 保证它看到的状态不变. 这种语义实现难, 性能也差; **几乎所有真实系统都用 Mesa 语义** [LR80], 所以必须假设「醒来后条件可能已变」.

### 2.6 v2: 单 CV + `while` (Fig 30.10, 仍错)

把 `if` 改成 `while`:

```c
void *producer(void *arg) {
    int i;
    for (i = 0; i < loops; i++) {
        Pthread_mutex_lock(&mutex);
        while (count == 1)                       // p2: while 而非 if
            Pthread_cond_wait(&cond, &mutex);    // p3
        put(i);                                  // p4
        Pthread_cond_signal(&cond);              // p5
        Pthread_mutex_unlock(&mutex);            // p6
    }
    return NULL;
}

void *consumer(void *arg) {
    int i;
    for (i = 0; i < loops; i++) {
        Pthread_mutex_lock(&mutex);
        while (count == 0)                       // c2
            Pthread_cond_wait(&cond, &mutex);    // c3
        int tmp = get();                         // c4
        Pthread_cond_signal(&cond);              // c5
        Pthread_mutex_unlock(&mutex);            // c6
        printf("%d\n", tmp);
    }
    return NULL;
}
```

这修好了 v1: Tc1 醒来后重新检查 `count`, 若为 0 就继续睡, 不会错误地 `get`.

但还有**第二个 bug**, 与「只有一个 CV」有关.

### 2.7 v2 的错误 trace (Fig 30.11)

1. Tc1, Tc2 先后运行, 都因 `count == 0` 睡下.
2. Tp 运行, `put` 使 `count = 1`, `signal` 唤醒 Tc1, 然后 Tp 循环回去, 发现满, 也睡下.
3. Tc1 醒来, 重查 `count == 1`, 取走数据 (`count = 0`), 然后 `signal`.
4. **关键**: 这个 `signal` 应该唤醒 producer, 但队列里还睡着 Tc2; 若实现唤醒了 **Tc2**, Tc2 醒来发现 `count == 0`, 又睡回去; Tp 仍在睡; Tc1 也睡.
5. **三个线程全睡**, 没人能再改变状态 ⇒ **死锁**.

**根因**: **单个 CV 无法区分「等空位」与「等数据」两类等待者**. consumer 的 `signal` 可能唤醒另一个 consumer, producer 的 `signal` 可能唤醒另一个 producer. 唤醒必须**定向**.

### 2.8 v3: 两个 CV + `while` (Fig 30.12, 正确)

```c
int loops;
cond_t empty, fill;                  // 两个 CV
mutex_t mutex;

void *producer(void *arg) {
    int i;
    for (i = 0; i < loops; i++) {
        Pthread_mutex_lock(&mutex);
        while (count == 1)
            Pthread_cond_wait(&empty, &mutex);   // 等「空」
        put(i);
        Pthread_cond_signal(&fill);              // 通知「有数据」
        Pthread_mutex_unlock(&mutex);
    }
    return NULL;
}

void *consumer(void *arg) {
    int i;
    for (i = 0; i < loops; i++) {
        Pthread_mutex_lock(&mutex);
        while (count == 0)
            Pthread_cond_wait(&fill, &mutex);    // 等「有数据」
        int tmp = get();
        Pthread_cond_signal(&empty);             // 通知「有空位」
        Pthread_mutex_unlock(&mutex);
        printf("%d\n", tmp);
    }
    return NULL;
}
```

**分工**:

| 线程 | 在哪个 CV 上等 | signal 哪个 CV | 语义 |
|---|---|---|---|
| producer | `empty` | `fill` | 等空位; 放入后通知「有数据」 |
| consumer | `fill` | `empty` | 等数据; 取走后通知「有空位」 |

于是 **consumer 永不唤醒 consumer, producer 永不唤醒 producer**, v2 的死锁被**设计消除**.

### 2.9 多 slot 环形缓冲区 (Fig 30.13-30.14)

单 slot 太受限: 生产者放一个就得等消费者取走. 改成 `MAX` 个槽的**环形缓冲区 (circular buffer)**:

```c
int buffer[MAX];
int fill_ptr = 0;
int use_ptr = 0;
int count = 0;

void put(int value) {
    buffer[fill_ptr] = value;
    fill_ptr = (fill_ptr + 1) % MAX;
    count++;
}

int get() {
    int tmp = buffer[use_ptr];
    use_ptr = (use_ptr + 1) % MAX;
    count--;
    return tmp;
}
```

同步逻辑只改等待条件: producer 只在 `count == MAX` 时睡, consumer 只在 `count == 0` 时睡.

### 2.10 完整可运行程序

把 Fig 30.13/30.14 补上 `main`, 就是下面这个程序. 单 producer, 单 consumer, 各做 `LOOPS` 次.

```c
// pc.c -- 多 slot 生产者/消费者 (对应 Fig 30.13-30.14)
#include <stdio.h>
#include <pthread.h>
#include <assert.h>

#define MAX   5
#define LOOPS 20

int buffer[MAX];
int fill_ptr = 0;
int use_ptr  = 0;
int count    = 0;

pthread_mutex_t mutex = PTHREAD_MUTEX_INITIALIZER;
pthread_cond_t  empty = PTHREAD_COND_INITIALIZER;   // 等空位
pthread_cond_t  fill  = PTHREAD_COND_INITIALIZER;   // 等数据

void put(int value) {
    buffer[fill_ptr] = value;
    fill_ptr = (fill_ptr + 1) % MAX;
    count++;
}

int get(void) {
    int tmp = buffer[use_ptr];
    use_ptr = (use_ptr + 1) % MAX;
    count--;
    return tmp;
}

void *producer(void *arg) {
    (void) arg;
    for (int i = 0; i < LOOPS; i++) {
        pthread_mutex_lock(&mutex);
        while (count == MAX)                          // 满才睡
            pthread_cond_wait(&empty, &mutex);
        put(i);
        pthread_cond_signal(&fill);                   // 通知消费者
        pthread_mutex_unlock(&mutex);
    }
    return NULL;
}

void *consumer(void *arg) {
    (void) arg;
    for (int i = 0; i < LOOPS; i++) {
        pthread_mutex_lock(&mutex);
        while (count == 0)                            // 空才睡
            pthread_cond_wait(&fill, &mutex);
        int tmp = get();
        pthread_cond_signal(&empty);                  // 通知生产者
        pthread_mutex_unlock(&mutex);
        printf("%d\n", tmp);
    }
    return NULL;
}

int main(void) {
    pthread_t p, c;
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
prompt> gcc -o pc pc.c -Wall -pthread
prompt> ./pc
0
1
...
19
done
```

输出**一定是 `0` 到 `19` 的递增序列**, 因为只有一个 producer 且它按顺序放入; 但每行之间的调度次序可能变化. 若开多个 producer, 数字的**出现顺序**就不确定了.

多 slot 的收益: 单 producer/consumer 时**减少上下文切换** (生产者可以连续放多个); 多 producer/consumer 时允许**并发生产/消费** (对 buffer 的修改仍被 mutex 串行化).

> **TIP: USE WHILE (NOT IF) FOR CONDITIONS (条件检查用 while)**
> 用 `while` **永远正确**; 用 `if` 只在特定语义下可能正确. 此外, 某些线程包可能**伪唤醒 (spurious wakeup)**: 一次 `signal` 唤起两个线程. `while` 也是对此的防护.

---

## 3. §30.3 覆盖条件 (p.14-16)

### 3.1 问题: 该唤醒谁

考虑一个多线程内存分配库 (Fig 30.15):

```c
// how many bytes of the heap are free?
int bytesLeft = MAX_HEAP_SIZE;

cond_t c;
mutex_t m;

void *allocate(int size) {
    Pthread_mutex_lock(&m);
    while (bytesLeft < size)
        Pthread_cond_wait(&c, &m);
    void *ptr = ...;                 // get mem from heap
    bytesLeft -= size;
    Pthread_mutex_unlock(&m);
    return ptr;
}

void free(void *ptr, int size) {
    Pthread_mutex_lock(&m);
    // return some memory to the heap
    bytesLeft += size;
    Pthread_cond_signal(&c);         // whom to signal??
    Pthread_mutex_unlock(&m);
}
```

每个线程等的**阈值不同**: 有的等 10 字节, 有的等 100 字节. 一个 `signal` 只能叫醒一个, 叫醒谁由实现决定.

### 3.2 场景

设初始 `bytesLeft = 0`.

1. Ta 调 `allocate(100)` 睡下.
2. Tb 调 `allocate(10)` 睡下.
3. Tc 调 `free(50)`, `bytesLeft = 50`, `signal`.

若 `signal` 叫醒 **Ta**, Ta 需要 100, 只有 50, 重查后继续睡; Tb 需要 10, 本可以被满足, 却**没人叫醒它**. 若之后没有新的 `free`, Tb 永远睡.

### 3.3 解法: `broadcast`

把 `signal` 换成:

```c
pthread_cond_broadcast(&c);          // 唤醒所有等待者
```

所有等待者都醒来, 各自在 `while` 里重查: 不够的继续睡, 够的取走. 这样**不会漏掉**任何一个该醒的线程.

**代价**: 可能叫醒很多**不该**醒的线程; 它们醒来, 发现不够, 再睡回去, 白费 CPU. Lampson 与 Redell 把这种「保守地覆盖所有该醒情况」的条件叫 **覆盖条件 (covering condition)** [LR80].

### 3.4 一个诊断经验

> 若你的程序「只有把 `signal` 改成 `broadcast` 才工作」, 而你认为它不该需要 `broadcast`, 那**多半有 bug**, 去修它.

生产者/消费者那种「两类等待者」应该用**两个 CV** 定向唤醒, 而不是靠 broadcast 掩盖. 但像内存分配器这种「各线程等不同阈值」的场景, `broadcast` 是最直接的解.

### 3.5 完整可运行版本: 分配器示意

原书 `allocate` 里 `void *ptr = ...` 与 `free` 的堆操作是省略的. 下面补成一个可编译的示意程序, 用一块静态堆模拟.

```c
// alloc_demo.c -- 覆盖条件示意: 各线程等不同大小, 用 broadcast
#include <stdio.h>
#include <pthread.h>
#include <assert.h>

#define MAX_HEAP_SIZE 1024

static char heap[MAX_HEAP_SIZE];
static int bytesLeft = 0;             // 从 0 开始: 两个线程都必须等
static int offset = 0;

static pthread_mutex_t m = PTHREAD_MUTEX_INITIALIZER;
static pthread_cond_t  c = PTHREAD_COND_INITIALIZER;

void *allocate(int size) {
    pthread_mutex_lock(&m);
    while (bytesLeft < size)
        pthread_cond_wait(&c, &m);       // 等足够空间
    void *ptr = heap + offset;           // 从静态堆切一块
    offset += size;
    bytesLeft -= size;
    pthread_mutex_unlock(&m);
    return ptr;
}

void myfree(void *ptr, int size) {       // 不能叫 free: 与 stdlib 冲突
    (void) ptr;
    pthread_mutex_lock(&m);
    bytesLeft += size;                   // 真实分配器要维护空闲链表; 这里只记账
    pthread_cond_broadcast(&c);          // 关键: 唤醒所有等待者
    pthread_mutex_unlock(&m);
}

static void *ask100(void *arg) {
    (void) arg;
    allocate(100);
    printf("ask100 done\n");
    return NULL;
}

static void *ask10(void *arg) {
    (void) arg;
    allocate(10);
    printf("ask10 done\n");
    return NULL;
}

int main(void) {
    pthread_t a, b;
    assert(pthread_create(&a, NULL, ask100, NULL) == 0);
    assert(pthread_create(&b, NULL, ask10, NULL) == 0);
    /* 只回收 50 时, 够 ask10 不够 ask100; 若 signal 叫醒 ask100, ask10 会被漏掉.
       再回收 60, 累计 110, 两个请求都能满足. */
    myfree(heap, 50);
    myfree(heap, 60);
    assert(pthread_join(a, NULL) == 0);
    assert(pthread_join(b, NULL) == 0);
    printf("both done\n");
    return 0;
}
```

说明: 子线程与 `myfree` 的相对次序不确定, 所以这个示意程序**不保证**复现「漏唤醒」; 要稳定复现, 需要让 ask100 确定先睡下再回收 (真实作业 `main-two-cvs-while` 用可控的 sleep 串做到). 这里只演示 `broadcast` 的语义: **所有等待者都醒, 各自在 `while` 里重查**.

**注意**: 原书把函数命名为 `free`, 与 `<stdlib.h>` 的 `free` 冲突, 直接编译会报错, 所以这里改名为 `myfree`; 真实内存分配器通常用 `xfree` 或放在命名空间里.

---

## 4. §30.4 总结 (p.16)

条件变量是锁之外的重要同步原语: 它让线程在状态不满足时**睡眠**, 状态改变时被**唤醒**. 本章用它解决了:

- join;
- 生产者/消费者 (有界缓冲区);
- 覆盖条件 (内存分配器).

**规则汇总**:

1. **持锁**调用 `wait` 与 `signal` (`wait` 是强制, `signal` 是建议).
2. 用**状态变量**记录条件, CV 只负责队列.
3. **`while` 而非 `if`** 检查条件 (Mesa + 伪唤醒).
4. 用**多个 CV** 区分不同条件, 做**定向**唤醒.
5. 无法定向时用 **`broadcast`** (覆盖条件).

---

## 5. 条件变量的状态语义: 本章三问

### 5.1 记不记历史状态

**CV 完全不记历史**. 它只是一个等待队列:

- `signal` 时若队列为空, 信号**直接消失**, 不会保存给未来的等待者.
- `signal` 唤醒一个后, 队列里剩下的等待者**不会**因为「曾经有一个 signal」而自动醒来.

这就是为什么 `done`, `count` 这类**状态变量**不可省: 状态变量才有历史, CV 没有.

对比记忆:

| 原语 | 历史状态 |
|---|---|
| 锁 | 只记当前 held/free, 不记「曾有几个等待者」 |
| 条件变量 | **不记任何状态**, 无等待者时 signal 丢失 |
| 信号量 | **记计数**, `sem_post` 在无人等时把值加一, 后来的 `sem_wait` 可消费 |

### 5.2 谁 wait, 谁 signal

- **谁 wait**: 条件不满足的线程, **持锁**检查状态后 `wait`.
- **谁 signal**: **改变状态**的线程, 改完状态后 `signal` / `broadcast`.

在生产者/消费者里:

| 角色 | wait 在 | signal 谁 |
|---|---|---|
| producer | `empty` (等空位) | `fill` (告诉消费者有数据) |
| consumer | `fill` (等数据) | `empty` (告诉生产者有空位) |

一个容易记的口诀: **我等的条件由对方改变, 我改变的状态通知对方**.

### 5.3 Mesa 语义下为什么用 `while`

三个理由叠加:

1. **signal 只是提示**: 从被唤醒到真正运行之间, 其他线程可能已经改变了状态 (v1 的 bug).
2. **单 CV 会错误唤醒**: 即使状态没被改, 被唤醒的也可能是「同类」线程, 它重查后发现条件不成立 (v2 的 bug).
3. **伪唤醒**: 实现可能在无 signal 时唤醒.

`while` 把「醒来」与「条件成立」解耦: 醒来只说明**值得再看一眼**. 重查后不成立就继续 `wait`.

---

## 6. 小结

1. 锁解决互斥, 不解决「等条件」; CV 是**显式等待队列**.
2. `wait(c, m)` 原子地「释放 m + 睡眠」, 返回前重新获取 m.
3. CV **不记历史**, 所以需要状态变量 `done` / `count`.
4. 持锁 signal 最安全; 不持锁会在「检查」与「睡眠」之间留下竞态.
5. 生产者/消费者 v1 用 `if`: 被唤醒者可能发现数据被抢走 ⇒ assertion.
6. v2 改 `while`: 修好 v1, 但单 CV 会「consumer 唤醒 consumer」⇒ 全睡死.
7. v3 用 `empty` / `fill` 两个 CV 定向唤醒 ⇒ 正确.
8. 多 slot 用 `fill_ptr` / `use_ptr` 环形推进, `count` 判满/空.
9. 覆盖条件 (各线程等不同阈值) 用 `broadcast`; 代价是多余唤醒.
10. 若只有 `broadcast` 才能跑, 先怀疑有 bug, 别急着掩盖.

---

## 7. 术语对照

| 中文 | English | 说明 |
|---|---|---|
| 条件变量 | condition variable (CV) | 显式等待队列 |
| 等待 | wait | 放锁 + 睡; 返回前重获锁 |
| 信号 | signal | 唤醒至少一个等待者 |
| 广播 | broadcast | 唤醒所有等待者 |
| 状态变量 | state variable | 记录条件是否成立, 如 `done`, `count` |
| 生产者/消费者 | producer/consumer | 有界缓冲区的生产与消费 |
| 有界缓冲区 | bounded buffer | 容量有限的共享缓冲区 |
| 环形缓冲区 | circular buffer | `fill_ptr`/`use_ptr` 取模回绕 |
| 覆盖条件 | covering condition | 保守唤醒所有, 由各自重查 |
| Mesa 语义 | Mesa semantics | signal 只是提示, 醒来状态可能已变 |
| Hoare 语义 | Hoare semantics | 唤醒后立即切换, 状态保证不变 |
| 伪唤醒 | spurious wakeup | 无 signal 也可能醒来 |
| 临界区 | critical section | 受锁保护的代码段 |
| 竞争条件 | race condition | 结果依赖不可控的交错 |
| 断言 | assertion | 用 `assert` 抓住协议被破坏的时刻 |

---

## 8. 代码清单 (入口 · 返回 · 考点)

| 出处 | 名称 | 入口 | 输出 / 结果 | 考点 |
|---|---|---|---|---|
| Fig 30.2 | 自旋 join | `done` 全局 | 正确但烧 CPU | 为什么需要 CV |
| Fig 30.3 | CV join | `done`, `m`, `c` | `child` / `parent: end` | wait 三步语义; 状态变量 |
| Fig 30.4 | 无 `done` | 只有 `m`, `c` | 可能永久睡死 | signal 丢失 |
| Fig 30.5 | 无锁 | 无 | 可能永久睡死 | 检查与睡眠的竞态 |
| Fig 30.6 | `put`/`get` v1 | `count`, `buffer` | 断言检查空/满 | 单 slot 协议 |
| Fig 30.8 | 单 CV + if | `loops` | 两 consumer 时 assertion | Mesa 语义 |
| Fig 30.10 | 单 CV + while | `loops` | 三线程全睡 | 定向唤醒的必要性 |
| Fig 30.12 | 两 CV + while | `loops` | 正确 | `empty`/`fill` 分工 |
| Fig 30.13 | 环形 put/get | `MAX` | 正确 | `fill_ptr`/`use_ptr` |
| Fig 30.14 | 多 slot 同步 | `MAX` | 正确 | 满/空条件 |
| Fig 30.15 | 覆盖条件 | `bytesLeft` | 需要 broadcast | 各线程阈值不同 |
| §2.10 | `pc.c` | 1 producer, 1 consumer | `0` 到 `19`, 然后 `done` | 完整可编译 |

---

## 9. 易错点与自测

**易错点**

1. 不持锁调用 `pthread_cond_wait`. 语义要求调用时持锁, 否则未定义.
2. 用 `if` 检查条件. Mesa 语义 + 伪唤醒下必须 `while`.
3. 以为 `signal` 会「保存」给未来的等待者. CV **不记历史**.
4. 用单个 CV 同时表达「空」与「满」. 会同类互唤, 最终全睡.
5. 在 `wait` 之外修改 `count` 却不持锁. 破坏状态变量的一致性.
6. 把 `broadcast` 当万能药. 它掩盖 bug, 且带来多余唤醒.
7. 以为 `signal` 时被唤醒的线程「立即运行」. 它只是变 ready.
8. 忘记 `pthread_cond_init` / `PTHREAD_COND_INITIALIZER`.
9. 在生产者/消费者里把 `signal` 放在 `unlock` 之后. 虽有时可行, 但更容易出竞态; 持锁 signal 更安全.
10. 把 `pthread_cond_wait` 的第二个参数写成 `NULL`. 必须传关联的 mutex.

**自测**

1. `pthread_cond_wait` 的三步原子操作是什么? 为什么释放锁与睡眠必须原子?
2. 为什么 join 例需要 `done`? 去掉后哪种执行顺序会挂?
3. 为什么 `signal` 通常要持锁? 不持锁的竞态画出来.
4. v1 (单 CV + if) 在几个 consumer 时出错? 画出 trace.
5. v2 (单 CV + while) 修好了什么? 又留下什么 bug?
6. v3 为什么用两个 CV 就能消除 v2 的死锁?
7. 多 slot 版本里 producer 与 consumer 各在什么条件下睡?
8. 覆盖条件为什么必须 `broadcast`? 举出 Ta/Tb/Tc 的例子.
9. 什么情况下 `broadcast` 是错的解法? 应该怎么改?
10. CV 与信号量在「记不记历史」上的根本区别是什么?
