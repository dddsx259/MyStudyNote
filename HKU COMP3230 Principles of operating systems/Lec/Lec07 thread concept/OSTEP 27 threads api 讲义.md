# OSTEP Ch.27 Interlude: Thread API -- 线程 API

- **来源**: `Lec/Lec07 thread concept/OSTEP 27 threads api.pdf` (12 页; 原书 `threads-api.pdf`)
- **课程**: COMP3230B Principles of Operating Systems (HKU); 对应 `Lec/Lec07 thread concept/Lec07 thread concept.pdf` 的 Pthreads 部分 (p.10-16)
- **原书**: OSTEP Ch.27, §27.1-§27.6
- **在线**: http://pages.cs.wisc.edu/~remzi/OSTEP/threads-api.pdf
- **官方代码**: https://github.com/remzi-arpacidusseau/ostep-code/tree/master/threads-api
- **本章 Figure**: 27.1-27.4 (共 4 张; 全部讲解)
- **本章教材代码**: Fig 27.1 `thread_create.c`, Fig 27.2 `thread_return.c`, Fig 27.3 `thread_create_simple_args.c`, Fig 27.4 wrapper `Pthread_mutex_lock`; 另含反面教材「返回栈上变量」`oops` 片段. **全部原文入库并加注**, 原书省略的 `#include`, `main` 收尾与 `common_threads.h` 已补全, 可直接对照编译.

> 一句话: 本章是 **API 插曲 (interlude)**, 只讲「怎么调」不讲「怎么实现」. 一个线程 = **独立调用栈 (call stack)** + **共享地址空间 (address space)**; 创建用 `pthread_create`, 等待结束用 `pthread_join`, 互斥用 `pthread_mutex_t`, 等待条件用 `pthread_cond_t` + 关联互斥锁. 这些接口的关键差别不在语法, 而在**状态语义**: 锁只记「占用/空闲」两个状态, 条件变量根本不记历史, 所以「条件是否已发生」必须由程序员自己的**状态变量**记录, 并在 **Mesa 语义**下用 `while` 重新检查.

---

## 0. 一页速览

| 节 | 主题 | 关键点 |
|---|---|---|
| 开篇 | Crux | OS 应提供什么样的线程创建/控制接口? 怎样既好用又通用? |
| §27.1 | 线程创建 | `pthread_create(&p, attr, start_routine, arg)`; 成功返回 **0**; 入口签名 `void *f(void *)` |
| §27.1 | 参数打包 | 多个参数用 `struct` 打包, 传地址; `void *` 让任意类型都能过桥 |
| §27.2 | 等待结束 | `pthread_join(p, &retval)`; 不 join 又非 detached 会泄漏线程资源 |
| §27.2 | 返回值 | 可返回 `void *`; 通常指向**堆**; **绝不能**返回线程栈上的局部变量 |
| §27.3 | 锁 | `pthread_mutex_t`; 静态 `PTHREAD_MUTEX_INITIALIZER`, 动态 `pthread_mutex_init/destroy` |
| §27.3 | 两个坑 | 不初始化; 不检查 `lock/unlock` 返回值 (失败会静默地破坏互斥) |
| §27.4 | 条件变量 | `pthread_cond_wait(&c, &m)` 原子地「释放 m + 睡眠」, 醒来前重新持有 m |
| §27.4 | 两把锁的分工 | `signal` 只传条件, 因为 `wait` 自带 mutex; signal 通常也应持锁 |
| §27.4 | `while` | Mesa 语义 + 伪唤醒 ⇒ 醒来必须重新检查条件, 用 `while` 不用 `if` |
| §27.5 | 编译 | 必须加 `-pthread`; 只加 `-lpthread` 在部分平台不够 |
| §27.6 | 守则 | 保持简单, 少交互, 初始化, 查返回值, 小心栈指针, 用 CV 不用裸 flag |

---

## 1. 开篇: 为什么需要一套线程 API (p.1)

进程提供「一个运行中的程序」; 线程 (thread) 把「执行流」从进程里再切一刀: 同一进程内可以有多个执行流, 它们**共享地址空间** (代码段, 数据段, 堆, 打开的文件), 但各自有**独立的栈**与**寄存器现场**.

这带来一个直接后果: 线程之间交换数据很容易 (一个全局变量就够), 但**谁来保护共享数据**, **谁等谁**, 全部要程序员自己安排. 本章只给工具, 不给配方.

> **CRUX: HOW TO CREATE AND CONTROL THREADS (如何创建与控制线程)**
> What interfaces should the OS present for thread creation and control? How should these interfaces be designed to enable ease of use as well as utility?

注意措辞: 这里问的是 **接口设计**, 不是实现. 现代 UNIX 的答案是 POSIX 线程库 **Pthreads (POSIX threads)**; 它是一组库函数, 不是新的系统调用. Linux 上它最终落到 `clone()`.

本章的定位是**参考手册**: 锁与条件变量的概念在 Ch.28 与 Ch.30 才展开, 这里先把 API 见一遍.

---

## 2. §27.1 线程创建 (p.1-2)

### 2.1 函数原型

```c
#include <pthread.h>

int pthread_create(pthread_t *thread,
                   const pthread_attr_t *attr,
                   void *(*start_routine)(void *),
                   void *arg);
```

成功返回 **0**; 失败返回**错误码** (不是 `-1`, 也不设置 `errno` 之外的全局状态). 这一点与 `fork()` 的「负值失败」完全不同, 是考试与作业里最常见的笔误.

### 2.2 四个参数

| 参数 | 类型 | 含义 | 入门取值 |
|---|---|---|---|
| `thread` | `pthread_t *` | 输出参数; 库把新线程的标识写进这块内存, 之后 `join` 要用 | `&p` |
| `attr` | `const pthread_attr_t *` | 线程属性: 栈大小, 调度优先级, detached 等 | `NULL` 表示默认 |
| `start_routine` | `void *(*)(void *)` | **函数指针**: 线程从哪个函数开始跑 | 函数名 |
| `arg` | `void *` | 传给入口函数的**唯一**参数 | `&args` 或 `NULL` |

`attr` 要先 `pthread_attr_init()` 才能设置; 绝大多数情况默认值就够, 直接传 `NULL`. 书中原话: 「in most cases, the defaults will be fine」.

### 2.3 函数指针为什么长这样

第三个参数是「指向函数的指针」, 这个函数**接收一个 `void *`, 返回一个 `void *`**. 若入口参数改成 `int`, 原型就变成:

```c
int pthread_create(pthread_t *thread,
                   const pthread_attr_t *attr,
                   void *(*start_routine)(int),   // 参数是 int
                   int arg);                      // 第四参数也跟着变
```

若入口返回 `int`, 则:

```c
int pthread_create(pthread_t *thread,
                   const pthread_attr_t *attr,
                   int (*start_routine)(void *),  // 返回 int
                   void *arg);
```

为什么全用 `void *`? 因为 C 没有泛型: `void *` 是**万能指针**, 可以指向任意类型, 从而让同一套 `pthread_create` 服务所有函数签名. 代价是类型安全由程序员负责, 必须自己 `cast` 回来.

### 2.4 教材代码: Fig 27.1 创建线程 (完整版)

原书只给到 `pthread_create` 后省略号; 下面补上 `join` 与返回值检查, 成为可编译程序.

```c
// thread_create.c -- 原书 Figure 27.1, 补全 join
#include <stdio.h>
#include <pthread.h>
#include <assert.h>

typedef struct {
    int a;
    int b;
} myarg_t;                                  // 把多个参数打包成一个类型

void *mythread(void *arg) {
    myarg_t *args = (myarg_t *) arg;         // 还原成调用者打包的类型
    printf("%d %d\n", args->a, args->b);     // 打印 10 20
    return NULL;                             // 本例无返回值
}

int main(int argc, char *argv[]) {
    (void) argc; (void) argv;
    pthread_t p;
    myarg_t args = { 10, 20 };               // 必须活到线程读完它

    int rc = pthread_create(&p, NULL, mythread, &args);
    assert(rc == 0);                         // 0 = 成功
    rc = pthread_join(p, NULL);              // 等 p 结束; 不关心返回值
    assert(rc == 0);
    printf("done\n");
    return 0;
}
```

编译与运行:

```text
prompt> gcc -o thread_create thread_create.c -Wall -pthread
prompt> ./thread_create
10 20
done
```

输出顺序确定: `main` 在 `pthread_join` 里等, 所以 `10 20` 一定在 `done` 之前.

### 2.5 逐行解析

| 行 | 作用 | 若写错会怎样 |
|---|---|---|
| `myarg_t args = {10, 20};` | 在 `main` 栈上准备参数 | 若把 `args` 放进一个立刻返回的函数, 线程读到垃圾 |
| `pthread_create(&p, NULL, mythread, &args)` | 创建线程, 入口 `mythread`, 参数 `&args` | 传 `args` (而非 `&args`) 会编译警告或崩溃 |
| `assert(rc == 0)` | 检查创建是否成功 | 不检查则后续 `join` 一个未初始化的 `p` |
| `pthread_join(p, NULL)` | 阻塞到 `p` 结束 | 不 join 且非 detached, 线程资源 (栈, 描述符) 不回收 |
| `return NULL` | 线程正常结束 | 从入口 `return` 等价于 `pthread_exit` |

### 2.6 创建之后得到了什么

一旦 `pthread_create` 返回, 系统里就多了一个**活的执行实体**: 它有自己的**调用栈**, 自己的寄存器 (含 PC, 栈指针), 但在**同一地址空间**里跑.

由此得到三条推论:

1. **共享**: 全局变量, 堆对象, 打开的文件描述符, 都能被所有线程看到.
2. **私有**: 每个线程的局部变量在**自己的栈**上, 别的线程「正常途径」拿不到.
3. **危险**: 正因如此, 把一个线程栈上的地址交给另一个线程 (或当作返回值) 是未定义行为.

> **命题 27.1 (参数生命周期必须覆盖线程使用期) (自拟)**
> **假设**: 线程 $T$ 的入口参数是地址 $p$; 创建者在线程读取 $p$ 之前就离开了 $p$ 所在的作用域.
> **结论**: 线程读到的是**已失效的栈内存**, 内容可能被后续调用覆盖; 程序行为不可预测.
> **证明思路**: 线程与创建者是并发的, 没有任何机制保证「创建后立刻运行」; 创建者返回时栈帧被弹出, 该地址可被任意后续调用复用. 故必须让参数活在 `join` 之前, 或放到堆上.
> **来源**: OSTEP 27 §27.1 原文警告 + Figure 27.1 注释.

---

## 3. §27.2 等待线程结束 (p.2-5)

### 3.1 `pthread_join` 原型

```c
int pthread_join(pthread_t thread, void **value_ptr);
```

两个参数:

- `thread`: 要等哪个线程, 就是 `pthread_create` 写进 `pthread_t` 的那个值.
- `value_ptr`: **指向「返回值指针」的指针**. 因为 join 要**改写**调用者的变量, 所以必须传地址; 线程返回值本身是 `void *`, 于是类型是 `void **`.

不关心返回值时传 `NULL`.

### 3.2 教材代码: Fig 27.2 等待线程完成 (完整版)

```c
// thread_return.c -- 原书 Figure 27.2, 补全 #include
#include <stdio.h>
#include <stdlib.h>
#include "common_threads.h"                 // Pthread_create / Pthread_join / Malloc

typedef struct { int a; int b; } myarg_t;
typedef struct { int x; int y; } myret_t;

void *mythread(void *arg) {
    myarg_t *args = (myarg_t *) arg;
    printf("args %d %d\n", args->a, args->b);
    myret_t *rvals = Malloc(sizeof(myret_t));   // 堆上分配: 寿命超过线程
    rvals->x = 1;
    rvals->y = 2;
    return (void *) rvals;                       // 返回堆地址, 安全
}

int main(int argc, char *argv[]) {
    (void) argc; (void) argv;
    pthread_t p;
    myret_t *rvals;
    myarg_t args = { 10, 20 };
    Pthread_create(&p, NULL, mythread, &args);
    Pthread_join(p, (void **) &rvals);           // 取回 void *, 存进 rvals
    printf("returned %d %d\n", rvals->x, rvals->y);
    free(rvals);                                 // 谁分配谁释放
    return 0;
}
```

运行结果:

```text
prompt> gcc -o thread_return thread_return.c -Wall -pthread
prompt> ./thread_return
args 10 20
returned 1 2
```

### 3.3 `common_threads.h`: 书中的 wrapper

书中所有示例都用大写开头的包装函数 (`Pthread_create`, `Pthread_join`, `Malloc`), 它们是 `common_threads.h` 里的宏或函数: 调用小写版本并 `assert` 成功. 这是「检查每一个返回值」的最小实现, 适合教学程序; 生产代码不应在失败时直接 `exit`, 而应做恢复或错误上报.

```c
// common_threads.h -- 书中 wrapper 的最小可用版 (函数形式, 便于单步)
#ifndef __common_threads_h__
#define __common_threads_h__

#include <pthread.h>
#include <assert.h>
#include <stdlib.h>

static inline void *Malloc(size_t size) {
    void *p = malloc(size);
    assert(p != NULL);
    return p;
}

static inline void Pthread_create(pthread_t *t, const pthread_attr_t *attr,
                                  void *(*fn)(void *), void *arg) {
    int rc = pthread_create(t, attr, fn, arg);
    assert(rc == 0);
}

static inline void Pthread_join(pthread_t t, void **ret) {
    int rc = pthread_join(t, ret);
    assert(rc == 0);
}

static inline void Pthread_mutex_lock(pthread_mutex_t *m) {
    int rc = pthread_mutex_lock(m);
    assert(rc == 0);
}

static inline void Pthread_mutex_unlock(pthread_mutex_t *m) {
    int rc = pthread_mutex_unlock(m);
    assert(rc == 0);
}

static inline void Pthread_cond_wait(pthread_cond_t *c, pthread_mutex_t *m) {
    int rc = pthread_cond_wait(c, m);
    assert(rc == 0);
}

static inline void Pthread_cond_signal(pthread_cond_t *c) {
    int rc = pthread_cond_signal(c);
    assert(rc == 0);
}

/* 书中后几章还用到 Mutex_* / Cond_* 这组短名, 一并给出 */
static inline void Mutex_init(pthread_mutex_t *m) {
    int rc = pthread_mutex_init(m, NULL);
    assert(rc == 0);
}

static inline void Cond_init(pthread_cond_t *c) {
    int rc = pthread_cond_init(c, NULL);
    assert(rc == 0);
}

static inline void Mutex_lock(pthread_mutex_t *m) { Pthread_mutex_lock(m); }
static inline void Mutex_unlock(pthread_mutex_t *m) { Pthread_mutex_unlock(m); }
static inline void Cond_wait(pthread_cond_t *c, pthread_mutex_t *m) {
    Pthread_cond_wait(c, m);
}
static inline void Cond_signal(pthread_cond_t *c) { Pthread_cond_signal(c); }

#endif
```

### 3.4 教材代码: Fig 27.3 更简单的参数传递

如果只传一个整数 (例如 `long long int`), 不必打包结构体: 直接把整数塞进指针的位宽里. 这是「偷渡」, 可移植性依赖「指针不窄于 `long long`」, 教学与考试里常见.

```c
// thread_create_simple_args.c -- 原书 Figure 27.3
#include <stdio.h>
#include "common_threads.h"

void *mythread(void *arg) {
    long long int value = (long long int) arg;   // 从指针位宽里取回整数
    printf("%lld\n", value);
    return (void *) (value + 1);                  // 返回值也用同一招传回
}

int main(int argc, char *argv[]) {
    (void) argc; (void) argv;
    pthread_t p;
    long long int rvalue;
    Pthread_create(&p, NULL, mythread, (void *) 100);
    Pthread_join(p, (void **) &rvalue);           // 101
    printf("returned %lld\n", rvalue);
    return 0;
}
```

输出:

```text
100
returned 101
```

### 3.5 危险写法: 返回线程栈上的地址

原书给出这段「反面教材」, 只改了 Fig 27.2 的返回方式:

```c
void *mythread(void *arg) {
    myarg_t *args = (myarg_t *) arg;
    printf("%d %d\n", args->a, args->b);
    myret_t oops;               // 分配在线程栈上: 错!
    oops.x = 1;
    oops.y = 2;
    return (void *) &oops;      // 返回时栈帧已销毁
}
```

`oops` 是 `mythread` 的局部变量. 线程 `return` 时栈帧被弹出, 这块内存随时会被下一次函数调用覆盖. 调用者在 `pthread_join` 之后再去读 `rvals->x`, 读到什么**完全不确定**: 可能恰好是 1 和 2 (所以「有时能跑」), 也可能已被覆盖 (所以「有时崩溃」). gcc 通常会对「返回局部变量地址」给出警告, 这就是要重视编译警告的理由.

### 3.6 不是所有线程都要 join

书中强调: 多线程程序**不一定**都用 join.

- **长驻服务**: 多线程 Web 服务器创建一组 worker 线程, 主线程无限循环 `accept` 并把请求分给 worker, 这种程序不 join.
- **并行计算**: 创建线程去算一个任务, 主线程必须等所有线程完成后才能汇总或进入下一阶段, 这种必须 join.

### 3.7 join 与「过程调用」的区别

`pthread_create` 后立刻 `pthread_join`, 效果上等价于「调用一个函数」, 那为什么不用过程调用? 因为线程的价值在于**同时**跑多个执行流. 若只创建一个线程并立刻等它, 确实不如直接调用. 真实程序总是创建**多个**线程, 或用线程去重叠 I/O.

---

## 4. §27.3 锁 (p.5-7)

本章的锁指 **互斥锁 (mutex)**, POSIX 的 `pthread_mutex_t`.

### 4.1 原型与语义

```c
int pthread_mutex_lock(pthread_mutex_t *mutex);
int pthread_mutex_unlock(pthread_mutex_t *mutex);
```

- 锁空闲时, `lock` 取得锁并返回, 调用者进入**临界区 (critical section)**.
- 锁被别的线程持有时, `lock` **不返回**, 直到对方 `unlock`.
- 只有**持锁的线程**可以 `unlock`; 多个线程可以同时卡在 `lock` 里.
- 成功返回 0.

### 4.2 完整可运行例子: 两个线程各加一百万次

```c
// counter.c -- 用 mutex 保护共享计数器; 去掉 lock/unlock 会得到错误结果
#include <stdio.h>
#include <pthread.h>
#include <assert.h>

#define N 1000000

long long counter = 0;                          // 共享数据
pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;

void *worker(void *arg) {
    (void) arg;
    for (int i = 0; i < N; i++) {
        pthread_mutex_lock(&lock);              // 进入临界区
        counter = counter + 1;                  // 读-改-写三步, 必须原子
        pthread_mutex_unlock(&lock);            // 离开临界区
    }
    return NULL;
}

int main(void) {
    pthread_t p1, p2;
    int rc = pthread_create(&p1, NULL, worker, NULL);
    assert(rc == 0);
    rc = pthread_create(&p2, NULL, worker, NULL);
    assert(rc == 0);
    pthread_join(p1, NULL);
    pthread_join(p2, NULL);
    printf("counter = %lld\n", counter);        // 一定是 2000000
    return 0;
}
```

编译运行:

```text
prompt> gcc -o counter counter.c -Wall -pthread
prompt> ./counter
counter = 2000000
```

把 `lock/unlock` 注释掉, 结果通常小于 2000000 且每次不同: 两个线程的「读-改-写」交错, 后写的覆盖先写的, 这就是**数据竞争 (data race)**.

### 4.3 原书指出的两个错误

书上那段「想当然」的代码有两个毛病:

```c
pthread_mutex_t lock;               // 错 1: 没有初始化
pthread_mutex_lock(&lock);
x = x + 1;
pthread_mutex_unlock(&lock);        // 错 2: 没有检查返回值
```

1. **未初始化**: 锁的内部字段是随机值, `lock/unlock` 行为未定义. 可能「有时能跑」, 这是最坏的 bug.
2. **未检查返回值**: `lock` 或 `unlock` 失败时 (例如对非法的 mutex, 或递归加锁), 代码会**静默地**继续, 互斥已经破了却没人知道.

### 4.4 两种初始化方式

**静态**: 编译期初始化, 适合全局锁.

```c
pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;
```

**动态**: 运行时初始化, 适合放在结构体里或 `malloc` 出来的锁.

```c
pthread_mutex_t lock;
int rc = pthread_mutex_init(&lock, NULL);   // 第二参数是属性, NULL = 默认
assert(rc == 0);
/* ... 使用 ... */
pthread_mutex_destroy(&lock);               // 用完销毁
```

书中说他们通常用动态方式, 且提醒 `destroy` 要与 `init` 配对.

### 4.5 教材代码: Fig 27.4 错误检查 wrapper

```c
// Keeps code clean; only use if exit() OK upon failure
void Pthread_mutex_lock(pthread_mutex_t *mutex) {
    int rc = pthread_mutex_lock(mutex);
    assert(rc == 0);
}
```

这个 wrapper 把「检查返回值」封装掉, 让主逻辑干净. 注释里的限制很重要: **只在「失败就该退出」的程序里用**; 真实系统里失败要报告并恢复.

### 4.6 两个「不阻塞」的变体

```c
int pthread_mutex_trylock(pthread_mutex_t *mutex);
int pthread_mutex_timedlock(pthread_mutex_t *mutex,
                            struct timespec *abs_timeout);
```

- `trylock`: 锁已被持有就**立即失败返回** (返回 `EBUSY`), 不睡.
- `timedlock`: 等到超时或拿到锁, 谁先发生就返回. 超时设为 0 就退化成 `trylock`.

书中建议**一般避免**这两个, 但在「不能无限期卡在加锁上」的场合有用, 例如后面讲**死锁 (deadlock)** 时.

---

## 5. §27.4 条件变量 (p.7-9)

### 5.1 原型与配套关系

```c
int pthread_cond_wait(pthread_cond_t *cond, pthread_mutex_t *mutex);
int pthread_cond_signal(pthread_cond_t *cond);
```

**条件变量 (condition variable, CV)** 必须与一把**互斥锁**配套使用. 调用 `wait` 时**必须已经持有这把锁**; 调用 `signal` 时书中建议也持锁.

### 5.2 `wait` 到底做了什么

`pthread_cond_wait(&c, &m)` 在**一次原子操作**里完成三件事:

1. **释放**互斥锁 `m`;
2. 把调用线程挂到 `c` 的等待队列并**睡眠**;
3. 被唤醒后,**重新获取** `m`, 然后才从 `wait` 返回.

为什么必须释放锁? 因为不释放的话, 另一个线程根本拿不到锁, 也就无法修改条件并 `signal`, 双方死锁. 为什么返回前要重新加锁? 因为「检查条件 + 进入临界区」必须整体受锁保护, 否则刚醒来条件又可能被别人改掉.

### 5.3 典型用法

```c
pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;
pthread_cond_t  cond = PTHREAD_COND_INITIALIZER;

/* 等待方 */
Pthread_mutex_lock(&lock);
while (ready == 0)                    // 用 while, 不用 if
    Pthread_cond_wait(&cond, &lock);  // 原子: 放锁 + 睡; 醒来重获锁
Pthread_mutex_unlock(&lock);

/* 通知方 */
Pthread_mutex_lock(&lock);
ready = 1;                            // 先改状态
Pthread_cond_signal(&cond);           // 再发通知
Pthread_mutex_unlock(&lock);
```

### 5.4 完整例子: 用条件变量实现 join

```c
// cv_join.c -- 原书 §27.4 的 ready 模式, 改写成 join
#include <stdio.h>
#include <pthread.h>
#include <assert.h>

int done = 0;                                   // 状态变量: 记录条件是否已发生
pthread_mutex_t m = PTHREAD_MUTEX_INITIALIZER;
pthread_cond_t  c = PTHREAD_COND_INITIALIZER;

void *child(void *arg) {
    (void) arg;
    printf("child\n");
    pthread_mutex_lock(&m);
    done = 1;                                   // 改变状态
    pthread_cond_signal(&c);                    // 唤醒等待者
    pthread_mutex_unlock(&m);
    return NULL;
}

int main(void) {
    pthread_t p;
    printf("parent: begin\n");
    int rc = pthread_create(&p, NULL, child, NULL);
    assert(rc == 0);

    pthread_mutex_lock(&m);
    while (done == 0)                           // 若 child 已跑完, 这里直接跳过
        pthread_cond_wait(&c, &m);
    pthread_mutex_unlock(&m);

    pthread_join(p, NULL);
    printf("parent: end\n");
    return 0;
}
```

两种执行顺序都正确:

- **parent 先**: 拿到锁, `done == 0`, `wait` 放锁睡; child 跑完置 `done = 1` 并 `signal`; parent 醒来重获锁, 退出循环.
- **child 先**: `done = 1`, `signal` 时没人等 (信号丢掉); parent 后到, 看到 `done == 1`, 不进 `wait`.

### 5.5 为什么 `signal` 不需要传锁

`signal` 只做一件事: 把 `c` 的等待队列里的一个线程移出并置为 ready. 它不改「条件」本身, 所以不需要锁参数. 但**修改条件** (`ready = 1`) 与 `signal` 通常都放在持锁区间里, 否则会出现「检查后, 睡眠前被插队」的竞态: 等待方判断 `ready == 0`, 还没来得及 `wait`, 通知方就改了 `ready` 并 `signal`; 等等待方真正 `wait` 时, 通知已经过去, 于是永远睡下去. 这把锁把「检查 + 睡眠」与「修改 + 通知」串行化, 消除该窗口.

### 5.6 为什么用 `while` 而不是 `if`

书中的解释有两条, 都很重要:

1. **Mesa 语义 (Mesa semantics)**: `signal` 只是「状态可能变了」的**提示 (hint)**, 不保证被唤醒的线程真正运行时状态仍然成立. 从被唤醒到真正拿到 CPU 之间, 别的线程可能已经把条件又改回去. 醒来后必须重新检查.
2. **伪唤醒 (spurious wakeup)**: 某些 pthread 实现可能在没有 `signal` 的情况下让等待线程醒来. 若不重新检查, 线程会误以为条件已成立.

所以规则是: **醒来 = 可能变了, 不是一定变了**. 用 `while` 重新检查, 不成立就继续睡.

### 5.7 不要用裸 flag 自旋代替条件变量

书中给了一个诱人的替代:

```c
while (ready == 0)
    ;               // spin
```

通知方只需 `ready = 1;`. 书上明确说 **Don't ever do this**, 两个理由:

1. **性能差**: 自旋一直烧 CPU, 等得越久浪费越大.
2. **容易错**: Xiong 等人的研究发现, 这类「临时同步 (ad hoc synchronization)」大约**一半**有 bug [X+10]. 条件变量就是为这件事设计的, 不要省这一步.

---

## 6. §27.5 编译与运行 (p.9)

所有例子都要包含 `<pthread.h>`, 链接时必须加 `-pthread`:

```text
prompt> gcc -o main main.c -Wall -pthread
```

只写 `-lpthread` 在部分平台 (尤其较老的 Linux 与某些 glibc 配置) 不够, 因为 `-pthread` 还会定义必要的宏并调整编译选项. 书中原话: 「you must also explicitly link with the pthreads library, by adding the `-pthread` flag」.

编译成功只说明**能生成可执行文件**, 不说明并发逻辑正确. 数据竞争要用工具查, 例如 valgrind 的 **helgrind**:

```text
prompt> valgrind --tool=helgrind ./main
```

本章 Homework 就是围绕 `main-race.c`, `main-deadlock.c`, `main-signal.c` 等程序练习用 helgrind 找问题.

---

## 7. §27.6 总结与线程 API 守则 (p.9-10)

本章覆盖了 pthread 库的最小集合: 创建, join, 锁, 条件变量. 书上说: 「You don't need much else to write robust and efficient multi-threaded code, except patience and a great deal of care」.

> **ASIDE: THREAD API GUIDELINES (线程 API 守则)**
>
> 1. **Keep it simple (保持简单)**: 线程交互越简单越好, 花哨的交互一定出 bug.
> 2. **Minimize thread interactions (最小化线程交互)**: 每增加一条交互路径, 就多一类交错.
> 3. **Initialize locks and condition variables (初始化)**: 不初始化会出现「有时对有时错」的玄学.
> 4. **Check your return codes (检查返回值)**: 每个 `pthread_*` 都要查; 不查会看到无法解释的行为.
> 5. **Be careful with arguments and return values (小心参数与返回值)**: 传栈上变量的引用, 多半是错的.
> 6. **Each thread has its own stack (每个线程有自己的栈)**: 局部变量天然私有; 要共享就放堆或全局.
> 7. **Always use condition variables to signal (用 CV 而不是 flag)**: 裸 flag 自旋又慢又容易错.
> 8. **Use the manual pages (查 man page)**: Linux 的 pthread man page 写得很细.

---

## 8. 三个原语的状态语义对照

这是本章最容易被「会调 API」掩盖的部分. 期末考试 (尤其判断题) 常问「条件变量记不记历史」, 答案与锁, 信号量都不同.

### 8.1 一把锁记什么

**锁只记当前状态**: `available` 或 `held` (以及持有者是谁, 等待队列). 它**不记历史**: 不记「曾经有几个线程想拿锁」, 也不记「刚刚有人 unlock 过」. `unlock` 之后锁就是空闲; 如果没有等待者, 这次 `unlock` 不留下任何「可被后来者消费」的凭证.

- **谁 wait**: 想进临界区但锁被占的线程, 在 `lock` 里等.
- **谁 signal**: 没有单独的 signal; `unlock` 直接释放, 由下一个 `lock` 的线程 (或等待队列) 接手.
- **Mesa 语义与 while**: 锁本身不涉及条件判断, 所以不存在「醒来重查」; 但「持锁后重新检查共享状态」仍是必须的, 因为从 `lock` 返回到读状态之间, 状态可能已被上一个持锁者改过.

### 8.2 条件变量记什么

**条件变量不记任何状态**. 它只是一个**等待队列**: 线程把自己挂上去, 别人把它摘下来. 如果 `signal` 时队列为空, 这个信号**直接丢失**, 不会存起来给未来的等待者.

正因如此, 必须有一个**独立的状态变量** (如 `done`, `count`, `ready`) 记录「条件是否已经发生」. 条件变量的正确用法永远是「状态变量 + 锁 + CV」三件套:

- **谁 wait**: 条件不满足的线程, 持锁检查后 `wait`.
- **谁 signal**: 改变状态的那个线程, 改完状态后 `signal` / `broadcast`.
- **Mesa 语义下为什么用 while**: 唤醒只是提示; 从唤醒到运行之间状态可能又变, 且可能伪唤醒. `while` 重新检查, 不满足继续睡.

### 8.3 裸 flag 记什么

裸 flag (`volatile int ready`) **记状态, 但不记等待者**. 它没有队列, 等待方只能自旋; 通知方写一下就走. 它无法表达「唤醒恰好一个」, 也无法避免丢失通知 (虽然 flag 本身留在内存里, 后来者能看到, 但等待方在「看到 0」与「再次读」之间没有原子性保障). 这就是书上禁止用它的原因.

### 8.4 对照表

| 原语 | 记不记历史状态 | 谁 wait | 谁 signal / 释放 | 是否必须配状态变量 | Mesa 下是否 `while` |
|---|---|---|---|---|---|
| 互斥锁 `pthread_mutex_t` | 只记当前 held/free, 不记历史 | 抢不到锁的线程 | 持锁者 `unlock` | 否 (但临界区内的条件仍需另查) | 不适用 |
| 条件变量 `pthread_cond_t` | **完全不记**; 无等待者时 signal 丢失 | 条件不满足者, 持锁 `wait` | 改状态者 `signal`/`broadcast` | **是** | **是** |
| 裸 flag / 自旋 | 记状态, 不记等待者 | 等待方自旋 | 通知方写 flag | 是 (flag 本身) | 不适用 (无唤醒) |

---

## 9. 本章代码清单 (入口 · 返回 · 考点)

| 出处 | 程序 | 入口 | 输出 / 返回 | 对应考点 |
|---|---|---|---|---|
| Fig 27.1 | `thread_create.c` | `myarg_t {10, 20}` | 打印 `10 20`, `done` | 创建 + 参数打包 + join |
| Fig 27.2 | `thread_return.c` | `myarg_t {10, 20}` | `args 10 20` / `returned 1 2` | 返回值经 `void **` 取回; 堆分配 |
| Fig 27.3 | `thread_create_simple_args.c` | 整数 100 | `100` / `returned 101` | 单值经指针位宽传递 |
| §27.2 | `oops` 片段 | 无 | 未定义 | **禁止**返回线程栈地址 |
| §27.3 | 未命名 `counter.c` | 两个线程各 $10^6$ 次 | `counter = 2000000` | 互斥保护读-改-写 |
| Fig 27.4 | `Pthread_mutex_lock` | mutex 指针 | 无 (失败 `assert`) | 检查返回值 |
| §27.4 | `cv_join.c` | 无 | `parent: begin` / `child` / `parent: end` | CV + 状态变量 + while |

---

## 10. 小结

1. 线程 = 独立栈 + 共享地址空间; 这决定了「什么能共享, 什么会踩踏」.
2. `pthread_create` 成功返回 **0**, 失败返回错误码; 入口是 `void *f(void *)`.
3. 多参数用结构体打包; 参数地址必须活到线程用完; 返回值放**堆**上, 不要返回栈地址.
4. `pthread_join(p, &ret)` 既等待结束又取回返回值; 长驻服务可以不 join, 并行任务通常要 join.
5. 锁必须**初始化**; `lock/unlock` 要查返回值; 临界区要尽量短.
6. `pthread_cond_wait` 原子地「放锁 + 睡」, 返回前重新持锁; `signal` 只传条件变量.
7. CV **不记历史**, 所以必须有状态变量; 必须持锁修改状态并 signal.
8. Mesa 语义 + 伪唤醒 ⇒ **永远用 `while` 重新检查条件**.
9. 不要用裸 flag 自旋代替 CV; 编译加 `-pthread`.

---

## 11. 术语对照

| 中文 | English | 说明 |
|---|---|---|
| 线程 | thread | 进程内的执行流, 有独立栈, 共享地址空间 |
| 线程标识 | thread ID (`pthread_t`) | `pthread_create` 填写, `pthread_join` 使用 |
| 入口函数 | start routine | 签名 `void *f(void *)` |
| 线程属性 | thread attributes (`pthread_attr_t`) | 栈大小, 优先级, detached 等 |
| 等待线程结束 | join | `pthread_join` 阻塞到目标线程终止 |
| 分离线程 | detached thread | 结束后自动回收, 不需 join |
| 互斥锁 | mutex (mutual exclusion) | `pthread_mutex_t` |
| 临界区 | critical section | 访问共享数据的代码段 |
| 数据竞争 | data race | 两个线程无同步地访问同一内存且至少一个写 |
| 条件变量 | condition variable (CV) | `pthread_cond_t`, 等待/通知的队列 |
| 信号 | signal | `pthread_cond_signal`, 唤醒**至少一个**等待者 |
| 广播 | broadcast | `pthread_cond_broadcast`, 唤醒**所有**等待者 |
| 伪唤醒 | spurious wakeup | 没有 signal 也可能醒来 |
| Mesa 语义 | Mesa semantics | signal 只是提示, 醒来状态可能已变 |
| Hoare 语义 | Hoare semantics | 唤醒后立即切换到被唤线程, 状态保证不变 |
| 状态变量 | state variable | 记录条件是否发生, 如 `done`, `count` |
| 静态初始化 | static initialization | `PTHREAD_MUTEX_INITIALIZER` / `PTHREAD_COND_INITIALIZER` |
| 包装函数 | wrapper | 调小写版本并 `assert` 成功 |

---

## 12. 易错点与自测

**易错点**

1. 把 `pthread_create` 的失败返回当 `-1`. 它返回**错误码**, 成功是 **0**.
2. 忘记 `pthread_join`, 又没设 detached, 线程资源不回收.
3. 把 `pthread_t` 当整数打印. 它是**不透明类型**, 在不同平台可能是结构体或 `unsigned long`.
4. 返回线程栈上的局部变量. 这是未定义行为, 不是「偶尔慢」.
5. 静态初始化写成 `PTHREAD_MUTEX_INITIALIZER()` (带括号). 它是宏, 不带括号.
6. 用 `if` 而不是 `while` 包 `pthread_cond_wait`. 在 Mesa 语义与伪唤醒下会出错.
7. `pthread_cond_wait(&c)` 少传锁. 原型要求两个参数, 编译就会报错.
8. 不持锁调用 `pthread_cond_wait`. 语义要求调用时持有 mutex, 否则行为未定义.
9. 用裸 flag 自旋等条件. 又慢又容易错.
10. 编译只加 `-lpthread`. 应该加 `-pthread`.

**自测**

1. `pthread_create` 的四个参数分别是什么? 哪个是输出参数?
2. 为什么入口函数与返回值都用 `void *`? 若入口收 `int`, 原型怎么改?
3. `pthread_join(p, &rvals)` 中 `rvals` 的类型是什么? 为什么不是 `void *`?
4. 线程返回 `&oops` (局部变量) 为什么危险? 什么情况下「看起来能跑」?
5. 静态初始化与动态初始化各写一行; `destroy` 何时调用?
6. `pthread_cond_wait` 的三步原子操作是什么? 为什么必须释放锁?
7. 如果 `signal` 时没有等待者, 信号去哪了? 这解释了为什么需要状态变量吗?
8. 为什么用 `while` 包 `wait`? 举出两个理由.
9. 把 `counter.c` 的锁去掉, 终值范围是多少? 为什么不是确定的?
10. `-pthread` 与 `-lpthread` 的区别是什么?
