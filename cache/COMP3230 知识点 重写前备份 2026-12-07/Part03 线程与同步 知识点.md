# Part03 线程与同步 知识点

> 生成: final-review skill | 课程: COMP3230 | 单元: Part03 (Lec07 Thread Concept + Lec08 Synchronization) | 源: `Lec/Lec07 thread concept/` (Lec07 p.6–25, OSTEP Ch.26–27); `Lec/Lec08 synchronization/` (Lec08 p.5–34, OSTEP Ch.28, 30, 31); `tut/Tut03`, `tut/Tut04`; `assignment/PS02` Q1–Q2
> 最后更新: 2026-12-07
> 覆盖: 线程抽象 / pthread API / 竞态与临界区 / 锁与硬件原语 / CV / 信号量 / 有界缓冲 / 读者-写者 / 哲学家 / 屏障 / 锁粒度 / 并发 bug 三类指针; 保留讲义命题号与 OSTEP 节号; 不设技巧节, 技巧与完整例题见 [Part03 题解思路](<Part03 线程与同步 题解思路.md>) §1

## 0. 本章地图
**在考试中的位置**: 2026-12-09 Final, 3 h, open-book, 7 题 100 分, Q2–Q7 之一聚焦并发. 历史证据: 2023 Q2 是 T/F 5×2 = 10 分 (必须写理由), 2023 Q5 是 CV 改代码 10 分 (一次放/取 $k$ 个), 2021 Q3 是 coffee 问题 16 分 (note / mutex / mutex + CV), 另 2021 Q1(2) 考并发陈述挑错, Q1(7) 考信号量初值. 题型只有三类: **判断 + 理由**、**按模板改代码**、**按三要求评价某实现**.

**三条主线**:

1. **共享 → 竞态 → 临界区 → 互斥**: 线程共享地址空间, 于是 `x++` 会丢更新, 于是要 CS 与锁 (§1 D1, D6–D9).
2. **原语记不记历史**: mutex 记「当前是否被持有」, CV **不记**, 信号量**记计数**. 这一条是 2023 Q2(d)(e) 与全部「先 signal 后 wait」判断题的总答案 (§2 T10).
3. **等待时放不放手上的锁**: `cond_wait` 原子放锁并在返回时重获; `sem_wait` **不放**任何锁; 自旋锁根本不让出 CPU. 这一条决定「先拿 mutex 再等资源」为什么死锁 (§1 D13, D16; §2 T17).

**与前后章的关系**: Lec06 调度给「谁下一个跑」; 本 Part 把执行流从进程里拆出来, 并给三类原语; Lec09/Part04 讲这些原语**用错顺序**如何死锁. 本 Part 只在 D23 给三类并发 bug 的**指针**, 死锁细节见 Part04.

**建议阅读顺序**: D1–D5 (线程与 API) → D6–D9 (竞态、CS、三要求、锁抽象) → D10–D14 (硬件原语、自旋、关中断、yield/park、mutex) → D15–D17 (CV、信号量、顺序同步) → D18–D21 (有界缓冲、读者-写者、哲学家、屏障) → D22–D23 (锁粒度、bug 指针). 只剩 2 小时: 直接背 §3 + T8 + T9 + T10.

## 1. 定义
### D1. 线程 (thread of execution) — `Lec07 p.6, p.8`; `OSTEP Ch.26 §26.1`
- **定义**: 进程内部完成某个任务 (task) 的**一段指令序列**; 传统进程 = 只有一个线程的进程. 线程是**进程内的一个实体**, 同进程线程可并发执行, 并共享该进程的地址空间与全局信息.
- **共享 vs 私有**:

| 每线程**私有** | 进程内**共享** |
|---|---|
| 程序计数器 (program counter, PC); 私有寄存器组; 用户栈 + 内核栈; 线程控制块 (thread control block, TCB); 信号掩码 (signal mask); 线程局部存储 (thread-local storage, TLS) | 代码段 (text); 全局/静态变量; 堆 (heap); 打开文件与文件描述符 (file descriptor, fd) 表; 当前目录; 信号处理函数表; 页表 (整套地址空间) |

- **性质**:
  - 进程是**资源分配与保护**单位, 线程是**调度与执行**单位; 一句话判据: **同进程线程切换不换页表** (证明见 §2 T1).
  - 状态机与进程同构: new → ready → running → blocked → ready, running → terminated; **blocked 不占 CPU**, terminated 但未 join 的线程其 TCB/栈尚未回收.
  - **创建顺序 ≠ 运行顺序**: `OSTEP` 图 26.3–26.5 给出三种合法次序. **并发 (concurrency)** = 时间上重叠, 单核靠切换即可; **并行 (parallelism)** = 同一时刻真正同时, 要多核.
- **直觉**: 进程是「一栋房子 + 一套家具」, 线程是「住在里面的几个人」: 客厅 (地址空间) 共用, 但每人有自己的书桌 (栈) 和正在读的那一页 (PC).
- **易错**: 「线程有自己的地址空间」错; 「线程共享栈」错; 「同进程两线程 `getpid()` 不同」错 (同 thread group ID (TGID), 区分用 `gettid()`/`pthread_self()`); 「单核不会竞态」错.

### D2. 线程控制块 (thread control block, TCB) — `Lec07 p.8`; `OSTEP Ch.26 §26.1`
- **定义**: OS 用来抽象线程实体的数据结构, 每线程一个; 保存该线程的**上下文** (PC、通用寄存器、栈指针 (stack pointer, SP)、状态字)、**线程状态**、**调度信息** (优先级、时间片)、栈边界、TLS 指针、信号掩码与返回值槽.
- **与 PCB 的关系 / 生命周期**: PCB 是进程级 (地址空间、页表、fd 表), TCB 是线程级; Linux 用同一个 `task_struct` 承担两者, 所以线程只是共享得更多的 task. `create` 时分配栈与 TCB, `join` 后回收; detached 线程结束自动回收; 未 join 且未 detach 的线程结束后 TCB 残留 (僵尸线程).
- **直觉**: TCB 就是切换时「打包寄存器和栈指针的盒子」; 换线程 = 存一个盒子、取另一个盒子.
- **易错**: TCB **不存页表** (同进程共享); `pthread_t` 是**不透明句柄**, 不是 TCB 本体, 不能当整数打印; join 之后句柄失效, 再 join 是未定义行为.

### D3. 用户级线程与内核级线程 (user-level vs kernel-level threads) — `Lec07 p.16, p.10`
- **定义**: **用户级线程**由库在用户态创建/调度, 内核只看到一个进程 (**多对一**); **内核级线程**每个线程是一个内核可调度实体 (**一对一**); 两者混合为**多对多** (多个用户线程复用到若干 LWP).
- **对照**:

| 维度 | 用户级 (多对一) | 内核级 (一对一) |
|---|---|---|
| 谁管理 | 用户库, 不陷内核 | 内核 |
| 内核可见性 | 不可见, 当成一个进程 | 每线程一个调度实体 |
| 阻塞系统调用 | **一条阻塞 → 全进程阻塞** | 只阻塞该线程 |
| 多核并行 | **不能** | 能 |
| 切换代价 | 极低 | 较高 (进内核) |

- **Linux 实现**: 每个 pthread 是一个**轻量进程 (lightweight process, LWP)**, 用 `clone()` 而非 `fork()` 创建, 由 flags 指定共享哪些资源; 调度器**不区分**线程与进程.

| `clone` 标志 | 共享对象 |
|---|---|
| `CLONE_VM` | 地址空间 (线程的必要条件) |
| `CLONE_FILES` / `CLONE_FS` / `CLONE_SIGHAND` | fd 表 / cwd-root / 信号处理函数表 |
| `CLONE_THREAD` / `CLONE_SETTLS` | 同一 TGID (同 `getpid()`) / 每线程 TLS 指针不同 |

- **直觉**: `fork()` $=$ `clone(SIGCHLD)` (几乎不共享); `pthread_create()` $=$ `clone(CLONE_VM|CLONE_FILES|...)` (共享一大堆). 进程与线程在内核里是**连续谱**, 由 flags 决定.
- **易错**: 问「Linux pthread 是用户级还是内核级」→ 答「内核可见的一对一 (LWP), 但共享地址空间, 所以切换比进程便宜」; 不要答「纯用户级」. 多对多模型细节**讲义未展开**.

### D4. 线程创建 (pthread_create) 与参数陷阱 — `Lec07 p.11`; `OSTEP Ch.27 §27.1`
- **定义**: POSIX 线程库的创建接口; 成功后系统多一个活执行实体 (自己的栈与寄存器, 同一地址空间).

```c
int pthread_create(pthread_t *thread,              /* 出参: 线程句柄 */
                   const pthread_attr_t *attr,     /* 属性, 常 NULL */
                   void *(*start_routine)(void *), /* 入口函数指针 */
                   void *arg);                     /* 唯一参数 */
```

- **返回值**: 成功 `0`; 失败返回**错误码** (`EAGAIN`/`ENOMEM`/`EINVAL`), **不返回 $-1$, 不设 `errno`**. 对比 `fork()` 失败返回 $-1$ 并设 `errno`.
- **参数的三个陷阱**:
  1. 只能传**一个** `void *`; 多值要打包成 `struct` 传地址.
  2. 参数**必须活到线程读完它**: 字符串字面量有静态生存期, 安全; 创建者的**局部变量地址**在创建者返回后悬空 (`OSTEP Ch.27 §27.1`).
  3. 单值可把整数塞进指针位宽 (`(void *)(long long)v`), 但可移植性依赖「指针不窄于 `long long`」, 属技巧而非规范.
- **性质**: `attr` 是**指针** (slides 写作值类型是笔误); 入口签名必须是 `void *f(void *)`; 创建返回**不代表线程已开跑**, 它可能只在 ready 队列.
- **直觉**: 创建线程像「发起一次函数调用, 但不等待返回」; 谁先跑由调度器决定.
- **易错**: 把返回值当 `-1` 判断; 传 `args` 而不是 `&args`; 把 `pthread_t` 用 `printf("%d")` 打印.

### D5. 等待、结束、自查与取消 (pthread_join / exit / self / cancel / detach) — `Lec07 p.12–14`; `OSTEP Ch.27 §27.2`
- **原型**:

```c
int       pthread_join(pthread_t tid, void **value_ptr); /* 阻塞到 tid 结束; 取回返回值 */
void      pthread_exit(void *retval);                    /* 结束调用它的那条线程 */
pthread_t pthread_self(void);                            /* 当前线程句柄 */
int       pthread_cancel(pthread_t tid);                 /* 请求取消; 默认延迟到取消点 */
int       pthread_detach(pthread_t tid);                 /* 分离: 结束自动回收, 之后不可 join */
```

- **`join`**: 阻塞调用者; `value_ptr` 是**指向 `void *` 的指针** (要改写调用者变量, 故二级); 不关心返回值传 `NULL`; **每个可 join 线程只能 join 一次**, join 后 TCB 与栈被回收; detached 线程不能 join.
- **`exit` / `cancel`**: `exit` 只结束**本条**线程, **不关闭**它打开的文件 (fd 是进程级); C 中 `return NULL` 与 `pthread_exit(NULL)` 等价, C++ 中 `return` 会析构栈对象. `cancel` 默认 **deferred (延迟)** 模式, 只在**取消点 (cancellation point**, 如 `read`、`pthread_testcancel`) 生效; 细节**讲义未展开**.
- **性质**: `main` 里 `return 0` 等价 `exit(0)`, 会杀掉**整个进程**及未完成线程 ⇒ 必须 join 每条线程或自己 `pthread_exit`. 长驻服务 (Web worker) 可不 join, 改用 detach; 并行计算必须 join 才能汇总.
- **直觉**: join 是「收口」, detach 是「放养」.
- **易错**: 二次 join; 对 detached 线程 join; `return &local;` (栈帧销毁, 悬空指针; 返回值应放堆或写进共享结构).

### D6. 竞态条件 (race condition) 与数据竞争 (data race) — `Lec07 p.18–20`; `OSTEP Ch.26 §26.4`
- **定义**: **竞态条件** = 多条执行流并发访问并修改同一共享数据项, 且执行结果取决于访问发生的**特定次序 (a race)**. **数据竞争** = 更具体的缺陷: 两条线程访问**同一内存位置**, 至少一个**写**, 且之间**没有同步**.
- **`x++` 的三条机器动作** (x86):

```asm
mov  0x8049a1c, %eax   ; read:   内存 → 寄存器
add  $0x1, %eax        ; modify: 寄存器 + 1
mov  %eax, 0x8049a1c   ; write:  寄存器 → 内存
```

- **两种交错**: 若 T1 的 read 与 write 之间插入 T2 的完整 read-modify-write, 两次 read 都读到旧值, 后写覆盖先写 ⇒ **丢失更新 (lost update)**, 终值 11 而非 12. 单核靠**时间片/中断/阻塞系统调用**切换即可复现, 多核可靠真并行复现.
- **三必要条件** (缺一不成): ①两条或以上执行流; ②并发访问同一**共享可变**对象, 至少一个**写**; ③访问**缺乏同步**. 反推三条消除路: **不共享** (复制/消息传递)、**不并发** (串行化)、**加同步** (锁/CV/信号量).
- **量化**: 两条各 3 条指令且各自保序的交错数 $\binom{3+3}{3}=20$, 只有 2 种得 12 ⇒ 均匀随机下正确率 $2/20=10\%$. 两线程各 $N$ 次自增的终值区间 $[N,2N]$; `t1.c` 中 $N=10^7$, 实测 $1.92$–$1.93\times10^7$ (丢约 3.5%).
- **直觉**: 竞态不是「偶发小概率」, 在细粒度访问下**错误是常态**; 结果是**非确定 (indeterminate)** 的, 加一句 `printf` 就可能「修好」它.
- **易错**: `volatile` **不提供原子性**, 只约束编译器不缓存/重排; 「无数据竞争」≠「无竞态」, 先检查后使用 (time-of-check to time-of-use, TOCTOU) 可无 data race 仍是逻辑竞态; 无锁写共享变量**不会**被内核 trap, 锁只是程序员约定.

### D7. 临界区与互斥 (critical section & mutual exclusion) — `Lec07 p.21–22`; `OSTEP Ch.26 §26.4`
- **定义**: **临界区 (critical section, CS)** = 一段访问共享资源 (变量/数据结构) 的代码, 且**必须不被多于一个线程并发执行**. **互斥 (mutual exclusion)** = 保证「若一个线程正在 CS 内执行, 其他线程被阻止进入」.
- **性质**: 胜出线程实际上「锁住」共享数据, 其他线程等它「解锁」, 这叫**串行化访问 (serialized access)**; 效果是把不可控交错压成「整段 A 先」或「整段 B 先」两种 (证明见 §2 T2).
- **两条要求**: ①同一时刻至多一个线程在 CS 内; ②CS 应**尽可能短** (它把程序串行化, 越长越伤性能). 例: `x++` 本身就是一个 CS; 链表插入的「找位置 + 改指针」也是 CS, 且长得多.
- **边界**: 锁保护的是**访问共享数据的那段代码**, 不是变量本身; 边界画小 (漏一行读/写) 仍竞态; 画大则串行化过久; 多个相关变量 (`processed` 与 `remaining`) 必须用**同一把锁**保护, 否则会看到不一致快照.
- **直觉**: CS 是「厕所门」, 互斥是「门上的锁」; 门里的事必须做完再出来.
- **易错**: 以为原子指令足够 (CS 可含任意多条指令, 见 §1 D10); 以为 CS 一定是「一大段代码」(本例就是一句 `counter = counter + 1`); 以为不加锁的写会被硬件拦住.

### D8. 临界区三要求 (mutual exclusion / progress / bounded waiting) — `Lec08 p.5–6`; `OSTEP Ch.28 §28.4`
- **定义**:

| 要求 | 含义 | 违反后果 | 谁违反 |
|---|---|---|---|
| **互斥 (mutual exclusion)** | 至多一个线程在 CS | 数据被并发改写 | 单 flag 方案 (§2 T5 反例) |
| **前进 (progress)** | 无人持锁且有人想进 ⇒ 必须有人能进 | 空闲的锁无人能拿 | 实现 bug |
| **有界等待 (bounded waiting)** | 等待者被插队的次数有上界 | **饥饿 (starvation)** | TAS 自旋锁 (§2 T6)、读者优先解 (§2 T15) |

- **性能三维** (`OSTEP Ch.28 §28.4`): **无争用** (一次 `lock/unlock` 多贵, 越简单越好)、**单核争用** (自旋会烧掉整个时间片)、**多核争用** (短 CS 时自旋可能优于阻塞). 三者结论可相反, 不存在处处最优的实现.
- **性质**: 互斥是**一票否决**; 前进只管「不浪费机会」, 不等于公平; 有界等待才排除饥饿.
- **直觉**: 互斥 = 不能同时; 前进 = 别空着; 有界等待 = 别一直轮不到我.
- **易错**: 把 progress 与 bounded waiting 混为一谈; 说「自旋锁满足三要求」(只满足前两条); 说「mutex 保证 FIFO」(默认不保证).

### D9. 锁 (lock) 抽象 — `Lec08 p.5–6`; `OSTEP Ch.28 §28.1`
- **定义**: 一个**变量**, 保存锁在某一瞬间的状态: **可用 (available / free / unlocked)** 或 **被持有 (held / locked / acquired)**; 持有者称 **owner**.
- **语义**:

```c
lock(L);      /* 若 L 空闲: 原子地取锁、成为 owner、返回; 若被他人持有: 不返回 */
/* 临界区 */
unlock(L);    /* 置回 free; 若有等待者, 其中一个最终取得锁 */
```

- **性质**:
  - 锁只保证**互斥**, 不保证**顺序**也不保证**公平**: 「A 先 lock 就先拿到」是错的.
  - 锁的状态**持久**: 无人等待时 `unlock` 后锁就停在 free, 下一次 `lock` 直接成功; 但 `unlock` **不**给后来者预留名额.
  - 命名: `acquire/release` = `lock/unlock`; Dijkstra 的 `P/V` 是信号量命名, 不要混用.
- **与信号量的区别**: mutex 有 **owner**, 必须由加锁者解锁; 二值信号量**无 owner**, 任意线程可 `post` (见 §1 D16).
- **直觉**: 锁不是「数据上的封条」, 而是「进门的许可」.
- **易错**: 以为锁能表达「等 count > 0」 (锁无法表达条件, 要靠 CV/信号量); 临界区内 `return`/`longjmp` 漏 `unlock`, 锁永久 held.

### D10. 硬件原子指令与票据锁 (atomic instructions & ticket lock) — `Lec08 p.8, p.11–12`; `OSTEP Ch.28 §28.7, §28.9, §28.11`
- **定义**: **原子指令 (atomic instruction)** 由硬件保证执行到底不被打断; 下面的 C 只是**语义说明**, 真写成普通函数绝不原子. 典型四条: 测试并设置 (test-and-set, TAS)、比较并交换 (compare-and-swap, CAS)、取并加 (fetch-and-add, FAA)、链接加载/条件存储 (load-linked/store-conditional, LL/SC).
- **四条原语** (变量先定义: `ptr` 指向被操作的内存字, `new`/`expected` 是整数):

```c
int TestAndSet(int *ptr, int new) {                    /* TAS: 原子交换, 返回旧值 */
    int old = *ptr;  *ptr = new;  return old;
}
int CompareAndSwap(int *ptr, int expected, int new) {  /* CAS: 条件写, 总返回旧值 */
    int old = *ptr;  if (old == expected) *ptr = new;  return old;
}
int FetchAndAdd(int *ptr) {                            /* FAA: 原子加一, 返回旧值 */
    int old = *ptr;  *ptr = old + 1;  return old;
}
/* LL/SC (选读): SC 仅当自 LL 以来该地址未被写过才成功 */
```

- **用 TAS 造锁**: `while (TestAndSet(&flag, 1) == 1) ;` 作为 `lock`, `flag = 0;` 作为 `unlock`; 用 CAS 造锁把条件写成 `while (CompareAndSwap(&flag, 0, 1));`. 两者在「只做自旋锁」时行为相同; CAS 更强之处是**调用者能判断值有没有被别人改过**, 故可用于无锁 (lock-free) 结构.
- **票据锁 (ticket lock)** (`OSTEP Ch.28 §28.11`, 必读范围外但 Lec08 用它作有界等待的标准答案):

```c
int ticket = 0, turn = 0;                  /* 初值 */
lock:   int myturn = FetchAndAdd(&ticket); /* 领号 */
        while (turn != myturn) ;           /* 等叫号 */
unlock: turn = turn + 1;                   /* 叫下一个 */
```

- **输入 / 输出 / 复杂度 / 正确性**: 输入 `flag`/`ticket` 与并发线程, 输出互斥进入; 每条原语 $O(1)$; ticket lock 仍**自旋**, 但号**单调递增**, 每个线程最多等「号差」个 CS ⇒ **有界等待** (证明见 §2 T7); TAS/CAS 自旋锁无此保证 (§2 T6).
- **直觉**: TAS = 「先抢牌子再看旧值」; CAS = 「比对无误才动手」; ticket = 「取号排队, 叫号进场」.
- **易错**: 以为 TAS/CAS 能保护整段 CS (只保一条指令); 以为 atomic 的 C 代码天然原子; 忘了 ticket 计数器会回绕 (32 位溢出行为**讲义未展开**).

### D11. 自旋锁 (spin lock) 与忙等 (busy waiting) — `Lec08 p.9–10`; `OSTEP Ch.28 §28.7–28.8`
- **定义**: `lock` 用一个 `while` 循环**反复测试**锁变量, 不放弃 CPU 直到拿到锁; 这种等待叫**忙等 (busy waiting)** 或**自旋等待 (spin-waiting)**. 线程始终处于 **running**, 不是 blocked.
- **代价**:
  - **单核**: 持锁者被抢占后, 其余 $N-1$ 个线程各跑一个时间片, 每个都只自旋; 最坏浪费 $(N-1)q$ ($q$ 为时间片), 这段时间 CPU 没推进任何有用工作.
  - **多核**: 线程 A 在核 1 持锁, B 在核 2 自旋等一个**很短的 CS**, 锁很快释放, 自旋不浪费多少周期 ⇒ 有效.
  - **无公平**: 调度器可能永远让某线程当「幸运者」, 别人每次看到的都是 1 (证明见 §2 T6).
- **正确性前提**: 单核上必须**抢占式调度**; 若不可抢占且自旋者是唯一可运行线程, 持锁者永远得不到 CPU ⇒ **真死锁**.
- **直觉**: 自旋 = 站在门口一直拧把手; 阻塞 = 留电话号码回去睡觉.
- **易错**: 「单核自旋必死」不严谨 (抢占式下只是白烧时间片); 「自旋锁公平」错; 「自旋锁能用在不可睡眠的内核路径」对, 但要短.

### D12. 关中断 (disabling interrupts) — `Lec08 p.7`; `OSTEP Ch.28 §28.5`
- **定义**: 进入 CS 前屏蔽本核时钟中断, 使调度器不被调用, 当前线程一直跑到重新开中断.

```c
lock:   disable_interrupts();
/* 临界区 */
unlock: enable_interrupts();
```

- **性质 (只对单核有效)**: 中断屏蔽位是**每核私有**的寄存器; 核 A 关中断时核 B 照常执行, B 上的线程仍可并发进入同一 CS. 故 $n=1$ 时足以互斥, $n\ge2$ 时**不足** (证明见 §2 T4).
- **其他缺点**: 用户态程序**无权**关中断 (特权操作); 信任问题 (恶意程序可 `lock()` 后死循环, OS 拿不回控制); 长时间关中断会丢时钟/设备完成中断; 只在 OS 内部短临界区使用.
- **直觉**: 关中断解决的是「**抢占**」, 不是「**并行**」; 它让本核不再切换, 不能让别的核停下.
- **易错**: Final 判断题的标准反例 —— 「单核上的解法能否直接推广到多核」, 答不能, 理由写 per-core interrupt mask.

### D13. 让出与停泊 (yield and park/unpark) — `OSTEP Ch.28 §28.13–28.14`
- **定义**: `yield()` 是 OS 原语, 把调用者从 **running** 移到 **ready** (deschedule), 让另一个线程跑; `park()` 让调用线程**睡眠** (blocked), `unpark(tid)` 唤醒**指定**线程.
- **yield 版锁**: `while (TestAndSet(&flag,1)==1) yield();` — 两线程单核时有效; 100 线程时持锁者被抢占后其余 99 个各 `lock→yield` 一轮, 共 99 次上下文切换, 仍浪费, 且**不防饥饿**.
- **队列 + park 版 (handoff)** (变量: `flag` 锁是否被持有, `guard` 保护簿记的自旋锁, `q` 等待队列):

```c
lock(m):   while (TAS(&m->guard,1)==1) ;          /* 只在这几条指令上自旋 */
           if (m->flag == 0) { m->flag = 1; m->guard = 0; }
           else { queue_add(m->q, gettid()); setpark(); m->guard = 0; park(); }
unlock(m): while (TAS(&m->guard,1)==1) ;
           if (queue_empty(m->q)) m->flag = 0;     /* 无人等: 直接放锁 */
           else unpark(queue_remove(m->q));        /* 有人等: 直接移交, flag 保持 1 */
           m->guard = 0;
```

- **关键设计**: ①`guard` 仍是自旋锁, 所以方案**没有完全消除自旋**, 只把自旋从「整个 CS」缩到「几条簿记指令」; ②`unpark` 时**不清 `flag`**, 把锁**直接移交 (handoff)** 给队首; ③`setpark()` 声明「我即将睡」, 若 `unpark` 先到则后续 `park()` 立即返回, 解决 **wakeup/waiting race (唤醒/等待竞态)**.
- **性质 / 边界**: 队列版 **FIFO 公平**, 需 OS 支持 (Solaris `park/unpark`; Linux futex 属必读范围外). 若把「释放 guard」放在 `park()` **之后**, 线程先睡死且 guard 仍被握, 任何 `unlock` 都卡在 guard 自旋 ⇒ 系统挂起. 另有**优先级反转 (priority inversion)**: 高优先级线程自旋等低优先级持锁者, 被中优先级线程插队 ⇒ 高优先级饿死; 对策是**优先级继承 (priority inheritance)** 或不用自旋锁 (`OSTEP Ch.28 §28.14`).
- **易错**: 以为 `park()` 返回后要从 `lock` 开头重来 (它从 `park` 那一行继续, 且此时已持有锁); `setpark()` 放在 `queue_add` 之前 (顺序应是先入队, 再 setpark, 再放 guard).

### D14. 互斥锁 (mutex) — `Lec08 p.13`; `OSTEP Ch.27 §27.3`, `Ch.28 §28.2`
- **定义**: POSIX 的锁类型 `pthread_mutex_t`; 拿不到锁时**不返回**, 由 OS 把调用线程转为 **blocked** (让出 CPU), 解锁时唤醒一个等待者.
- **接口**:

```c
pthread_mutex_t m = PTHREAD_MUTEX_INITIALIZER;   /* 静态; 动态用 pthread_mutex_init(&m,NULL) */
pthread_mutex_lock(&m);    /* 不可用 → blocked, 不烧 CPU */
/* 临界区 */
pthread_mutex_unlock(&m);  /* 唤醒一个等待者去重新竞争 */
pthread_mutex_destroy(&m); /* 与 init/静态初始化配对 */
```

- **性质**:
  - **有 owner**: 必须由加锁的同一线程解锁; 别的线程解锁是未定义行为 (与二值信号量的根本区别).
  - 默认**不保证 FIFO**: 解锁只是唤醒等待者**重新竞争**, 不是把锁交给它.
  - `pthread_mutex_trylock`: 锁被占立即返回 `EBUSY`, 不睡; `pthread_mutex_timedlock`: 等到超时或拿到锁.
  - 每次加解锁可能陷内核, 千万次循环显著变慢 ⇒ 把**一批更新**放进同一 CS, 而不是每条语句一把锁.
- **两个经典错误** (`OSTEP Ch.27 §27.3`): ①锁**未初始化** (内部字段随机, 「有时能跑」最坏); ②**不检查返回值** (失败时静默地破坏互斥).
- **直觉**: mutex 是「有主人的锁」; 自旋锁是「没主人的抢椅子」.
- **易错**: 以为「二值信号量可以替代 mutex」— 功能可以, **语义不等价** (无 owner); 以为 mutex 公平; 在 CS 内 `return` 漏解锁.

### D15. 条件变量 (condition variable, CV) — `Lec08 p.15–17`; `OSTEP Ch.30 §30.1`
- **定义**: 一个**显式等待队列**; 条件不满足时线程把自己挂上去睡, 另一个线程改变状态后用 `signal` 唤醒**一个** (或 `broadcast` 唤醒**全部**). 每个 CV 只对应**一个**条件/事件.
- **`pthread_cond_wait(&cv, &m)` 的三步原子语义** (全讲最易考):
  1. **释放** `m`; 2. 把调用线程**加入 `cv` 队列**并**阻塞**; 3. 被唤醒后**重新获取 `m`**, 才从 `wait` 返回.
  - 调用时**必须已持有** `m`; `wait` 期间 `m` 是**放开**的, 别人才能进来改状态; 返回时保证**重新持有** `m`, 但**不保证谓词为真**.
- **`signal` / `broadcast`**: `signal` 唤醒队列中一个 (至少一个), `broadcast` 唤醒全部; 无人等待时 **signal 直接丢失** (CV **不记历史**). 建议**持锁修改状态并 signal**.
- **用 CV 实现 join** (`OSTEP Ch.30 §30.1` Fig 30.3; 状态变量 `done` + mutex + CV):

```c
int done = 0;                    /* 状态变量: 真正的历史由它记 */
void thr_exit(void) { lock(&m); done = 1; signal(&c); unlock(&m); }  /* 先改状态, 再通知 */
void thr_join(void) { lock(&m); while (done == 0) wait(&c, &m); unlock(&m); }
```

- **性质**:
  - **Mesa 语义 (Mesa semantics)**: `signal` 只把等待者移到「等锁」状态, **不交锁**; 等它真正返回时谓词可能已被别人改坏 ⇒ 必须 `while` 重查. 对比 **Hoare 语义**: 唤醒后立即切换, 谓词保证成立 (可实现 `if`); Pthreads 用 Mesa.
  - **伪唤醒 (spurious wakeup)**: 某些实现可能无 `signal` 也让等待者返回; 这是 `while` 的第二条理由.
  - 还要有**状态变量** (`done`, `count`): CV 只是队列, 不记「条件是否已发生」.
- **直觉**: 牛排 (共享数据) 有了, 但刀叉 (条件) 没到; 你在「等刀叉」队列里排队 (`wait`), 服务员备好刀叉来通知 (`signal`), 你醒来享用.
- **易错**: 用 `if` 包 `wait`; 不持锁调用 `wait`; `wait` 第二个参数传 `NULL`; 在 `unlock` 之后才 `signal`; 以为「被 signal 唤醒后条件一定成立」.

### D16. 信号量 (semaphore) — `Lec08 p.22–26`; `OSTEP Ch.31 §31.1–31.2`
- **定义**: 一个含**受保护整数** `v` 的对象, 只能通过两条**原子**操作访问; 初值决定用途.

```c
sem_init(&s, 0, v);        /* 第二参 0 = 线程间共享; v = 初值 */
sem_wait(&s) {             /* = P() = down: 原子减 1, 减后 < 0 则阻塞 */
    s->v = s->v - 1;  if (s->v < 0) block();
}
sem_post(&s) {             /* = V() = up: 原子加 1, 有等待者则唤醒一个; 永不阻塞 */
    s->v = s->v + 1;  if (waiters) wake_one();
}
```

- **性质**:
  - **记历史 / 记计数**: 无等待者时连续 $m$ 次 `post` ⇒ 值 $v_0+m$; 之后 $m$ 次 `wait` **立即成功** (证明见 §2 T10). 这是与 CV 的根本区别.
  - **Dijkstra 负值不变量**: 值为负时, $\lvert v\rvert$ = 等待线程数; 例 `-3` 表示 3 条线程在睡. (Zemaphore 实现不出现负值, 见下.)
  - **无 owner**: `sem_wait` 与 `sem_post` **不必由同一线程** (join 里 parent `wait`、child `post`; 生产者 `post(&full)`、消费者 `wait(&full)`). 这是 2023 Q2(c) 判假的原因.
  - **二值 vs 计数**: **二值信号量 (binary semaphore)** 取值只有 0/1, 初值 1 当锁; **计数信号量 (counting semaphore)** 初值 $R$ 管 $R$ 个同类资源.
  - `sem_trywait` 非阻塞 (失败返回 `EAGAIN`); `sem_getvalue` 只给**快照**, 不能用来决定是否 `wait` (TOCTOU).
- **Zemaphore (用锁 + CV 实现信号量, `OSTEP Ch.31 §31.8`)**: `value` 恒 $\ge0$; `wait` 里 `while (value <= 0) cond_wait; value--;`, `post` 里 `value++; cond_signal;`. 说明「信号量 = 锁 + CV + 整数」, 但反方向 (用信号量实现 CV 的原子放锁+睡) 很难.
- **直觉**: 信号量是「停车场的空位计数器」; `wait` 取一个位, `post` 还一个位; 先还后取也认账.
- **易错**: 以为 `sem_post` 会阻塞 (永不); 初值写错 (顺序同步写 1、互斥写 0 都错); 以为它和 mutex 一样有 owner; 多 `post` 一次 ⇒ 计数变 2 ⇒ 两线程同时进 CS.

### D17. 顺序同步 (ordering / control synchronization) — `Lec08 p.30`; `OSTEP Ch.31 §31.3`
- **定义**: 约束不同线程操作的**先后**: 线程 A 必须等 B (或 B 与 C) 完成某动作后才能继续. 与互斥不同: 互斥是「不能同时」, 顺序是「必须先后」.
- **信号量解法** (变量: `order` 初值 0, 表示「已完成事件」的许可数):

```c
sem_init(&order, 0, 0);          /* 一开始没有任何「已完成」许可 */
/* T1 */ sem_wait(&order); sem_wait(&order); computation1();
/* T2 */ computation2(); sem_post(&order);
/* T3 */ computation3(); sem_post(&order);
```

- **复杂度**: 每次 `wait`/`post` $O(1)$; 无忙等.
- **正确性要点**: T1 两次 `wait` 成功共需 **2 次** `post`; 全系统只有 T2/T3 各 `post` 一次且在各自 `computation` **之后** ⇒ `computation1` 必在两者之后 (证明见 §2 T16). 即使 T2/T3 在 T1 第一次 `wait` **之前**就 post 了两次 (值变 2), T1 的两次 `wait` 也能连续通过 —— 因为信号量**记历史**.
- **边界**: **CV 版 join 见 §1 D15**; 用 CV 做「先 signal 后 wait」会丢信号. 推广到 $n$ 线程**屏障**见 §1 D21.
- **直觉**: 初值 0 = 「开始时没有任何人交过作业」; 每交一份 `post` 一次, 收齐 $n$ 份才放行.
- **易错**: 初值写成 1 (变成互斥锁, T1 会直接通过); 用 `signal` 代替 `post`; 忘了「完成方 post, 等待方 wait」的方向.

### D18. 有界缓冲 / 生产者-消费者 (bounded buffer / producer-consumer) — `Lec08 p.18–21, p.25–26`; `OSTEP Ch.30 §30.2`, `Ch.31 §31.4`
- **输入**: 容量 `MAX` 的环形缓冲 `buf[0..MAX-1]`, 下标 `in` (生产者下一个写位置) 与 `out` (消费者下一个读位置), 计数 `count` = 当前数据个数; 多个生产者/消费者并发调用 `put`/`get`.
- **输出**: 每次 `put` 把 1 个数据放进下一个空位, 每次 `get` 取出下一个数据; 满足 ①对 `buf/in/out/count` 的访问互斥; ②满时**不覆盖**; ③空时**不取空**; ④按 FIFO **出队** (不保证处理完成顺序).
- **CV 版步骤** (一个 mutex + 两个 CV; 变量先定义: `mv` 保护全部共享状态, `notFull` 等空位, `notEmpty` 等数据):

```c
producer: lock(&mv);
          while (count == MAX) wait(&notFull, &mv);     /* 满则睡; 必须 while */
          buf[in] = d; in = (in+1) % MAX; count++;
          signal(&notEmpty);                            /* 有数据了 */
          unlock(&mv);
consumer: lock(&mv);
          while (count == 0) wait(&notEmpty, &mv);      /* 空则睡 */
          d = buf[out]; out = (out+1) % MAX; count--;
          signal(&notFull);                             /* 有空位了 */
          unlock(&mv);
```

- **信号量版步骤** (三个信号量; 次序**不可交换**): `wait(empty) → wait(mutex) → put → post(mutex) → post(full)`; 消费者对称. 初值 `empty=MAX, full=0, mutex=1`; 不变式 `empty + full = MAX` (临界区外, §2 T13).
- **一次放/取 $k$ 个 (2023 Q5)**: 条件改为**够不够一批** —— 生产者 `while (count + k > MAX) wait(&notFull, &mv)`, 消费者 `while (count < k) wait(&notEmpty,&mv)`; 循环 $k$ 次放/取后 `count += k` / `count -= k`; `signal` 必换 **`broadcast`** (一次状态变化可能让多个等待者同时满足; 且 $k$ 逐线程不同时 `signal` 可能叫醒「需要更大空位」的那个, 它睡回去后信号被消费).
- **复杂度**: 每次 `put`/`get` $O(1)$ (批量 $O(k)$); 等待是阻塞, 不烧 CPU; 无争用时仅两次锁操作.
- **正确性要点**: 互斥来自 `mv`/`mutex`; 不溢出/不取空来自「`while` 重查 + 检查与写入在同一 CS」; 批量版还需 `count + k \le MAX`, 它同时保证「从 `in` 起的 $k$ 个位置在环上连续空闲」.
- **边界**: **`mutex` 不能省**: `empty/full` 只保证数量, 不保证 `in/out/buf` 互斥; **`while` 不能换 `if`** (§2 T9); 先 `wait(mutex)` 再 `wait(empty/full)` 会死锁 (§2 T17); 单 CV 会「消费者唤醒消费者」⇒ 全睡死.
- **易错**: 见上四条; 另: 「`empty` 必须为 1」只在 `MAX=1` 时成立 (2021 Q1(7) 的错项).

### D19. 读者-写者 (readers-writers problem) — `Lec08 p.27–28`; `OSTEP Ch.31 §31.5`
- **输入**: 共享数据结构; **读者**只读, **写者**修改; 多个读者/写者并发到达.
- **输出**: 满足 ①多个读者可**并发读**; ②写者更新时**禁止读**; ③任意时刻**至多一个写者**.
- **步骤** (变量: `semMutex` 保护数据, 初值 1; `readMutex` 保护 `readcount`, 初值 1; `readcount` 当前读者数):

```c
StartRead:  wait(&readMutex); readcount++;
            if (readcount == 1) wait(&semMutex);   /* 第一个读者挡住写者 */
            post(&readMutex);
EndRead:    wait(&readMutex); readcount--;
            if (readcount == 0) post(&semMutex);   /* 最后一个读者放行写者 */
            post(&readMutex);
StartWrite: wait(&semMutex);      EndWrite: post(&semMutex);
```

- **复杂度**: 每次进入/离开 $O(1)$; 读临界区不持有 `semMutex`, 故读者可并发.
- **正确性要点**: 不变式 $I$: **`semMutex` 被持有 $\iff$ (`readcount>0` 或某写者在内)**; 由 $I$ 推出三条要求 (证明见 §2 T14).
- **边界 / 公平性**: 课上版是**读者优先 (reader-preference)**: 新读者看到 `readcount>0` 就直接进, **不检查有没有写者在等**; 只要读者源源不断, `readcount` 永不回 0, **写者饥饿 (writer starvation)** (证明见 §2 T15). 改**写者优先 (writer-preference)**: 加 `turnstile` 二值信号量, 写者到达先关闸门, 新读者被挡在门外 (`StartRead` 先 `wait(turnstile)`); 代价是反过来可能饿死读者. 两者都**不是 FIFO**.
- **直觉**: 第一个进阅览室的读者顺手把「装修中」的牌子挂上, 最后一个走的读者把牌子摘下.
- **易错**: 把 `readcount` 的自增放在 `readMutex` 外; 把课上版说成「公平」或「写者优先」; 以为读者-写者锁一定比 mutex 快 (簿记更多, 短读临界区可能更慢).

### D20. 哲学家就餐 (dining philosophers problem) — `OSTEP Ch.31 §31.6` (`Lec08` 正文未展开)
- **输入**: 5 个哲学家围圆桌, 5 把叉 `forks[0..4]` 各一把 (二值信号量初值 1); 哲学家 `p` 的左边是 `forks[p]`, 右边是 `forks[(p+1) % 5]`; 吃饭需**同时**持有左右两把.
- **输出**: `get_forks(p)` / `put_forks(p)`, 满足**无死锁**, 尽量**无饥饿**、并发度高.
- **错误解 (全先拿左叉)**:

```c
get_forks(p): wait(&forks[left(p)]); wait(&forks[right(p)]);
put_forks(p): post(&forks[left(p)]); post(&forks[right(p)]);
```

死锁推演: P0 持 f0 等 f1, P1 持 f1 等 f2, …, P4 持 f4 等 f0 ⇒ 五把叉全被持有, 形成**循环等待 (circular wait)**.
- **正确解 (破环, 全序申请)**: 令 `p == 4` 的哲学家**反序**拿 (先右 f0, 再左 f4), 其余仍先左后右. 等价说法: 给资源全序 $f_0<f_1<\dots<f_4$, 所有哲学家按**同一方向**申请.
- **复杂度**: 每次 `get_forks`/`put_forks` $O(1)$; 等待阻塞.
- **正确性要点**: 若所有人都拿到第一把, P4 拿的是 f0, 而 f0 又是 P0 的第一把 ⇒ P0 与 P4 争 f0, 不可能同时持有 ⇒ 至少一人拿不到第一把 ⇒ 五元环不成立 (证明见 §2 T18).
- **边界**: 反序/全序只保证**无死锁**, **不保证无饥饿** (信号量不保证 FIFO; 某哲学家可能长期抢不到); 其他解法: 服务员 (最多允许 4 人同时取叉)、`trywait` 失败放下重试 (可能活锁). 死锁四条件与预防详见 **Part04**.
- **直觉**: 五个人围成一圈, 每人左手边一把刀; 同时伸手就会互相等; 让一个人改用右手, 环就断了.
- **易错**: 只让 P4 反序就够 (不必所有人反序); 「反序」不等于「公平」.

### D21. 屏障 (barrier) — `Lec08 p.30` (推论); `OSTEP Ch.31` 未展开
- **定义 / 输入 / 输出**: $n$ 条线程的**屏障**: 每条线程到达后必须**等**其余 $n-1$ 条也到达, 才能一起继续; 用于分阶段并行 (如 Jacobi 每轮迭代后同步).
- **步骤 (信号量实现, 一次性)**: 变量 `m` 保护 `count`, `count` 已到达数, `release` 初值 0, `i` 为循环变量.

```c
lock(&m); count++;
if (count == n) { count = 0; for (i = 0; i < n-1; i++) post(&release); } /* 最后一个放行 */
else { unlock(&m); wait(&release); return; }                              /* 其余各等一次 */
unlock(&m);
```

- **CV 版**: 同样用 `count`; 最后到达者 `count = 0; broadcast(&c);`, 其余 `while (count != 0) wait(&c, &m);`; 必须 `broadcast`, 用 `signal` 只放行一个.
- **复杂度**: 每次屏障 $O(n)$ 次 `post`/唤醒; 等待阻塞, 不烧 CPU.
- **正确性要点**: 最后一个到达者之前, 任何线程都在 `wait`; 它 `post`/`broadcast` 后全体可继续; `count` 必须在锁内重置, 否则下一轮误判.
- **边界**: **可重用屏障**需要「代 (generation)」计数或两个 turnstile 交替, 否则上一轮残留的许可会被下一轮线程提前消费; 细节**讲义未展开**. 只用 `signal` 唤醒一个不够, 必须 `broadcast` 或 `post` $n-1$ 次.
- **直觉**: 起跑线上的「各就各位」; 人到齐才发令.
- **易错**: 用 `signal` 而非 `broadcast`; 忘记重置 `count`; 把一次性屏障直接循环使用 (经典 bug).

### D22. 线程安全数据结构与锁粒度 (thread-safe data structures & lock granularity) — `OSTEP Ch.28 §28.2`; `Tut03 Part II`
- **定义**: **线程安全 (thread-safe)** = 多条线程并发调用同一对象/函数时, 仍满足其规格 (无丢失更新、无不一致快照、无崩溃). 实现手段: ①内部加锁; ②无共享状态/可重入; ③原子操作; ④让调用者加锁 (文档声明).
- **锁粒度 (lock granularity)**: **粗粒度 (coarse-grained)** = 一把大锁保护所有临界区: 简单、不易死锁, 但任何时刻只有一个线程能进任何 CS, **并发度低**; **细粒度 (fine-grained)** = 不同数据用不同锁 (如哈希表每桶一把): 并发度高, 但要小心**死锁** (加锁顺序) 与**一致性** (该用一把锁保护的东西被拆开).
- **权衡**: 临界区越短、锁越细 ⇒ 并发度越高; 但锁本身有开销 (原子指令/系统调用/缓存行弹跳), 锁太多会让簿记成本超过收益; 且细粒度锁的组合容易破坏不变量.
- **一致性规则**: 多个**相关**变量必须由**同一把锁**保护 (`Tut03`: `processed` 与 `remaining` 若用两把锁, 读者可能看到「已处理 + 未处理 ≠ 总数」的中间快照).
- **直觉**: 粗粒度 = 整栋楼一把钥匙; 细粒度 = 每个房间一把钥匙; 钥匙多了方便, 但拿两把时顺序错就死锁.
- **易错**: 以为「加了锁就 thread-safe」(复合操作如 `if (!map.contains(k)) map.put(k,v)` 仍需外部锁); 以为「线程安全 ⇒ 可组合」(两个线程安全的操作串起来不一定安全); 把只读数据也加锁 (可用读写锁/不可变对象).

### D23. 并发 bug 三类 (atomicity violation / order violation / deadlock) — `OSTEP Ch.32` (本文只做指针)
- **定义**:
  1. **原子性违反 (atomicity violation)**: 本应作为一个原子单元的多步操作被交错. 典型: 先检查后使用 (check-then-act)、`x++`、`if (ptr != NULL) ptr->f()` 与并发的 `free(ptr)`.
  2. **顺序违反 (order violation)**: A 必须在 B 之前发生, 但代码没有强制这一顺序. 典型: 线程在初始化完成前使用对象 (`create` 返回后立刻假设子线程已写好共享结构); 读者在写者完成前读到旧值.
  3. **死锁 (deadlock)**: 一组线程各持资源并等对方释放, 形成**循环等待**, 谁也无法推进. 典型: 转账 A→B 与 B→A 各锁一个账户 (`PS02 Q1`); 哲学家全拿左叉.
- **区分**: 原子性/顺序违反是**有人推进但结果错** (或永久睡死); 死锁是**整体卡住**. **饥饿 (starvation)** 不是死锁: 系统在推进, 只是某人永远轮不到.
- **检测**: 数据竞争用 `valgrind --tool=helgrind` / ThreadSanitizer; 死锁用锁序检查/资源分配图. 内核数据竞争见 `Guest02`; 死锁四条件、预防/避免/检测详见 **Part04**.
- **直觉**: 原子性 = 「这段别插队」; 顺序 = 「先来后到」; 死锁 = 「互相等对方先松手」.
- **易错**: 把死锁当唯一并发 bug (多数 bug 不是死锁); 把 data race 当全部 (无 data race 仍可有逻辑竞态); 用「加一把大锁」掩盖顺序 bug.

## 2. 定理与性质
### T1. 同进程线程切换不必换页表, 因而不必刷 TLB — `Lec07` 命题 2.1; `OSTEP Ch.26 §26.1`
- **假设**: 两线程属于同一进程, 共享同一套页表; 切换只换寄存器与栈; 忽略 PCID/ASID 或视作可用.
- **结论**: 同进程线程切换**不需要**重装页表基址寄存器, 也**不需要**刷新 TLB (translation lookaside buffer); 跨进程切换两者都必须做 (或依赖 PCID 打标签).
- **证明思路**:
  1. 地址翻译只依赖「虚拟地址 + 当前页表基址」.
  2. 同进程两线程的地址空间是同一个, 页表基址不变, 已缓存的 VPN→PFN 映射仍有效, 无需失效.
  3. 跨进程时页表基址改变, 旧 TLB 项属于**另一个地址空间**, 不刷新就会把别人的映射当自己的用, 故必须失效或按 ASID 区分.
  4. 故同进程切换少了两件最贵的活, 这是「线程比进程轻」的机制性原因.
- **用法 / 识别信号**: 判断题「线程切换要换页表吗」「为什么线程切换比进程便宜」; 答「不换页表、不刷 TLB, 但要存/恢复寄存器与栈指针」.
- **反例 / 易错**: 线程切换**不免费**; 共享地址空间意味着**无隔离**, 一个线程的野指针能踩坏同进程所有线程的数据. 线程迁移到另一个核时该核 TLB 可能冷, 这层代价**讲义未展开**.

### T2. 互斥把不可控交错压成两种确定顺序 — `Lec07` 命题 6.1; `OSTEP Ch.26 §26.4`
- **假设**: 两条线程各对同一变量执行一次 `x++` (3 条指令); 进入/离开 CS 本身原子; CS 覆盖完整三条指令.
- **结论**: 终值**必然**为 12; 只剩「T1 整段先」与「T2 整段先」两种顺序.
- **证明思路**:
  1. 互斥 ⇒ 任一时刻至多一条线程在 CS 内 ⇒ T1 的三条与 T2 的三条**不会交错**, 只能整体先后.
  2. T1 先: 读 10 写 11; T2 读 11 写 12.
  3. T2 先: 对称, 也得 12.
  4. 两种顺序都无丢失更新, 故终值确定为 12.
- **用法 / 识别信号**: 「加锁后终值是否唯一」「20 种交错里几种正确」(计数见 §1 D6).
- **反例 / 易错**: 若锁只包住 `store` 而没包住 `read`, 仍会丢更新; 互斥保证的是「CS 不重叠」, 不是「线程按调用顺序执行」.

### T3. 假并行: create–join–create–join 退化为串行 — `Tut03 Part I` (自拟); `OSTEP Ch.27 §27.2`
- **假设**: 单线程 main 依次执行任务 A、B, 写法为 `create(A); join(A); create(B); join(B)`; A、B 各自耗时 $t_A,t_B$, 期间不互相等待.
- **结论**: 总墙钟时间 $t_A+t_B$, 与完全串行相同, **没有并行**; 只有 `create(A); create(B); join(A); join(B)` 才可能重叠, 时间约 $\max(t_A,t_B)$ (有足够核时).
- **证明思路**:
  1. `join(A)` 阻塞到 A 结束才返回.
  2. 因此 `create(B)` 只能在 A 结束后执行, B 的整个区间落在 A 之后.
  3. 两区间不重叠, 总时间 = 两段之和.
  4. 若先 create 两个再 join, 两个区间可重叠, 总时间由较长者决定 (单核时是 CPU 时间之和, 但 I/O 等待可重叠).
- **用法 / 识别信号**: 读代码题「这段程序有没有真正并行」; Tut03 明确要求「先都 create, 再都 join」.
- **反例 / 易错**: 若 B 依赖 A 的结果, 串行是**必须**的, 不是 bug; 单核上「重叠」只对 I/O 阻塞有意义, 对纯 CPU 任务不减少总 CPU 时间.

### T4. 关中断只在单核上提供互斥 — `Lec08` 命题 3.1; `OSTEP Ch.28 §28.5`
- **假设**: $n$ 个核独立执行; 关中断只影响**本核**的中断屏蔽位; 线程不跨核迁移 (或迁移前不恢复中断).
- **结论**: $n=1$ 时关中断足以保证 CS 互斥; $n\ge2$ 时**不足**.
- **证明思路**:
  1. $n=1$: 单核任何时刻只有一条指令流; 关中断后时钟中断被屏蔽, 不发生抢占式切换, CS 不被打断 ⇒ 互斥.
  2. $n\ge2$: 中断屏蔽是每核私有的寄存器位, 核 A 关中断时核 B 照常执行.
  3. 若 B 上线程也要进同一 CS, 没有任何机制阻止它; 两线程分别在两核上读同一变量即可复现交错.
  4. 故多核下互斥被破坏; 且用户态无权关中断、长关会丢中断, 所以它只用于内核短 CS.
- **用法 / 识别信号**: 「单核解法能否推广到多核」的标准反例; 答「它解决抢占, 不解决并行」.
- **反例 / 易错**: 不要答「关中断能用于多核但慢」; 也不要答「单核不需要同步」(单核有抢占式调度, 仍需互斥, 只是可用锁或关中断).

### T5. 用 Test-and-Set 构造的自旋锁保证互斥 — `Lec08` 命题 3.2; `OSTEP Ch.28 §28.7`
- **假设**: `flag` 初值 0; `TestAndSet(&flag,1)` 原子执行; `lock` 为 `while (TestAndSet(&flag,1)==1);`, `unlock` 为 `flag=0;`.
- **结论**: 任意时刻至多一条线程能通过 `while` 进入 CS.
- **证明思路** (反证):
  1. 设 T 通过了循环, 即它那次 TAS 返回 0; 由原子性, 返回 0 只可能是「看到 0 并置 1」.
  2. 设该时刻为 $t$; 在 $t$ 之前 T 从未把 `flag` 置 0 (未执行 `unlock`), 而在 $t$ 时 `flag` 被置 1.
  3. 直到 T 执行 `flag=0` 之前, 其他线程的 TAS 只会把 1 再写回 1, 无人能把它变回 0.
  4. 故其他线程要通过循环必须在 $t$ 之后某次 TAS 中看到 0, 但 T 释放前 `flag` 恒为 1, 矛盾.
- **用法 / 识别信号**: 要求「证明某锁满足互斥」; 关键句是「返回 0 与置 1 在同一个原子步内」.
- **反例 / 易错**: 若把 TAS 拆成「先读再写」两条普通指令, 两线程可能同时读到 0 双双进入 (即 §1 D6 的丢失更新); 证明只给互斥, 不给公平.

### T6. 自旋锁不满足有界等待 — `Lec08` 命题 3.4; `OSTEP Ch.28 §28.8`
- **假设**: 锁用 TAS 实现; 调度器可任意选择就绪线程; 不考虑优先级老化.
- **结论**: 存在合法调度序列, 使某线程**永远**拿不到锁 (饥饿), 尽管锁在无穷多次释放/获取中反复变 free.
- **证明思路** (构造):
  1. 令 T2 先持锁并反复「进 CS → 出 CS」.
  2. 每次 T2 `unlock` (`flag=0`) 的瞬间, 调度器都让 T1 尚未获得 CPU, 而让 T2 立即再次 `lock` (或让 T3 抢到).
  3. 对 T1 而言, 它每次被调度时观察到的 `flag` 都是 1, 于是继续自旋.
  4. 这样的调度对每个时间片都合法, 且 T1 永远等不到 0 ⇒ 不存在「最多等 $k$ 个别人」的界.
- **用法 / 识别信号**: 「自旋锁公平吗」「三要求里哪条不满足」; 答「互斥✓ 前进✓ 有界等待✗」.
- **反例 / 易错**: 自旋锁**不**保证公平, 但也不必然饥饿 (取决于调度); 「ticket lock 才给出有界等待」是标准对照.

### T7. 票据锁提供有界等待 — `OSTEP Ch.28 §28.11` (选读, 但 Lec08 用作标准答案)
- **假设**: `ticket` 单调递增且不溢出; `turn` 每次 `unlock` 加 1; 线程数有限; `FetchAndAdd` 原子.
- **结论**: 每个线程拿到号后, 最多等「我的号 − 当前 `turn`」个 CS 就能进入 ⇒ **有界等待**, 无饥饿.
- **证明思路**:
  1. `FetchAndAdd(&ticket)` 原子地返回旧值并把 `ticket` 加 1, 故所有号**唯一且单调**.
  2. `turn` 从 0 开始, 每次 `unlock` 恰好加 1, 故 `turn` 依次经过每个号.
  3. 号 $m$ 的线程在 `turn == m` 时进入; 在它之前只有 $m - \text{当前 } turn$ 个号需要服务.
  4. 每个 CS 都会结束并 `unlock`, 故等待上界 = 号差, 有限.
- **用法 / 识别信号**: 「如何让自旋锁公平」「ticket/turn 各是什么」.
- **反例 / 易错**: 仍**自旋** (浪费 CPU), 只解决公平不解决忙等; 32 位 `ticket` 回绕行为**讲义未展开**; 不能防优先级反转.

### T8. `wait` 的「放锁 + 入队」必须原子, 否则丢唤醒 — `Lec08` 命题 5.1; `OSTEP Ch.30 §30.1`
- **假设**: `wait` 把「释放 mutex」与「入队」拆成两步, 中间可被抢占; CV 不记历史.
- **结论**: 存在执行序列使 `signal` **丢失**, 等待者永久睡眠 (**lost wakeup**).
- **证明思路** (构造):
  1. A 执行 `wait`: 先 `unlock(m)`, 此时尚未入队.
  2. 调度到 B: B 拿到 `m`, 改变条件, 调 `signal(cv)`; 队列为空 ⇒ **什么也不做**.
  3. B 释放 `m`; 回到 A, A 把自己入队并阻塞.
  4. 此后无人再 `signal`, A 永远等下去, 尽管条件早已成立.
- **用法 / 识别信号**: 「为什么 `wait` 必须传 mutex」「为什么 `wait` 要自己放锁」「先 signal 后 wait 会怎样」.
- **反例 / 易错**: 把三步做成原子后窗口消失; 持锁 `signal` 也消除该窗口 (B 要么在 A 入队后拿到锁, 要么在 A 放锁前进不来). 注意: 这不是「CV 记不记历史」的定义, 而是「不记历史 + 非原子 wait」共同导致的 bug.

### T9. Mesa 语义下用 `if` 会取空 — `Lec08` 命题 5.2; `OSTEP Ch.30 §30.2`
- **假设**: 容量 1 的有界缓冲, 初值 `count=0`; 两个消费者 C1, C2 都用 `if (count==0) wait(notEMPTY)`; 生产者每次放 1 个并 `signal` 一次.
- **结论**: 存在执行序列使某消费者在 `count=0` 时执行 `take`.
- **证明思路** (构造):
  1. C1, C2 都因 `count==0` 进入 `wait`, 都在 CV 队列.
  2. P 放入 1 个, `count=1`, `signal` 唤醒 C1; C1 只是移到「等 mutex」.
  3. P 释放 mutex 后, 调度器先让 **C2** 拿到 mutex; C2 检查 `if (count==0)`: 现在 `count=1`, 不 wait, 直接 `take`, `count=0`.
  4. C1 终于拿到 mutex 并从 `wait` 返回; 因为用 `if`, 它**不再检查**, 直接 `take` ⇒ 取空.
- **用法 / 识别信号**: 「为什么必须 `while` 不能 `if`」; 标准答案是 Mesa + 伪唤醒, 并给这条 trace.
- **反例 / 易错**: 把 `if` 改 `while` 即可 (醒来重查, 为 0 就继续睡); `while` 的代价是可能多等一轮, 收益是正确.

### T10. CV 不记历史, 信号量记计数 — `Lec08` 命题 7.1; `OSTEP Ch.30 §5.1`, `Ch.31 §31.3`
- **假设**: 无等待者时执行 `signal` (CV) 或 `post` (信号量); 之后才有线程 `wait`.
- **结论**: CV 的 `signal` **直接丢失**, 后来的 `wait` 仍阻塞; 信号量的 `post` 把值加 1 **保存下来**, 后来的 `wait` 立即成功. 无等待者时连续 $m$ 次 `post` ⇒ 值 $v_0+m$.
- **证明思路**:
  1. CV 的内部状态只是一个等待队列; `signal` 的语义是「从队列摘一个等待者」, 队列空则无事可做, 也没有计数器可加.
  2. 信号量的 `post` 语义是「值加 1, 若有等待者再唤醒一个」; 无等待者时只做加法.
  3. 后来 `wait` 做「值减 1, 若为负才睡」; 只要值 $>0$ 就立即返回, 相当于**消费**了之前的 `post`.
  4. 故「先 post 后 wait」与「先 wait 后 post」最终效果一致 (只要不越过 0 以下), 而 CV 两者不等价.
- **用法 / 识别信号**: 2023 Q2(d)(e); 「CV 能不能当信号量」「顺序同步该用谁」; 答「CV 无记忆, 要用状态变量; 信号量记计数」.
- **反例 / 易错**: 不要把「CV 不记历史」误解成「CV 不能用于顺序同步」—— 配上状态变量 `done` 与 `while` 就可以 (§1 D15); 也不要把「信号量记计数」误解成「信号量能表达任意谓词」—— 它只保证计数, 谓词仍要自己 `while` 重查.

### T11. 二值信号量提供互斥与前进 — `Lec08` 命题 7.2; `OSTEP Ch.31 §31.2`
- **假设**: `lock` 初值 1; 每条线程 CS 前后配对 `sem_wait(&lock)` / `sem_post(&lock)`.
- **结论**: 至多一条线程在 CS; 且只要有线程想进且锁为 1, 就有人能进 (前进).
- **证明思路**:
  1. 把「值 1」看作「令牌存在」; `sem_wait` **原子地取走令牌** (1→0) 或阻塞.
  2. `sem_post` **原子地放回令牌** (0→1) 并唤醒一个; 令牌只有一个.
  3. 取走者进入 CS, 未取到者阻塞 ⇒ 至多一人在内 (互斥).
  4. 令牌存在时总有人能取到 ⇒ 前进.
- **用法 / 识别信号**: 「二值信号量能当锁吗」「它和 mutex 有何不同」.
- **反例 / 易错**: **没有 owner**: `post` 可由任意线程执行; 多 `post` 一次计数变 2 ⇒ 两线程同时进 CS, 互斥被破坏. 这一点与 mutex 相反.

### T12. CV 版有界缓冲满足三条安全性质 — `Lec08` 命题 6.1; `OSTEP Ch.30 §30.2`
- **假设**: `count/in/out/buf` 只在持有 `mv` 时访问; `MAX>0`; 所有 `wait` 都用 `while` 包裹.
- **结论**: ①对缓冲的修改互斥; ②永不 `count > MAX` 或覆盖未取数据; ③永不 `count < 0` 或取空.
- **证明思路**:
  1. 每次访问都在 `lock(&mv)` 与 `unlock` 之间, 由互斥 ⇒ 两段 CS 不重叠 (①).
  2. 生产者只在**通过** `while (count == MAX)` 后才写; 通过意味着检查时 `count < MAX`.
  3. 检查与写入在同一 CS 内, 无人能改 `count`, 故写时仍有 `count <= MAX-1`, 写后 `count <= MAX`; 若 `in` 处有未取数据则 `count = MAX`, 矛盾 ⇒ 不覆盖 (②).
  4. 消费者对称: 通过 `while (count == 0)` 后 `count >= 1`, 取后 `count >= 0`; `out` 处必有数据 (③).
- **用法 / 识别信号**: 要求「证明该解法正确」; 关键句「CS 互斥 + while 重查」.
- **反例 / 易错**: 若 `while` 换 `if`, ②③ 都失效 (`T9`); 若省掉 `mv`, 即使 `count` 用原子操作, `in/out/buf` 仍会竞态.

### T13. 信号量版有界缓冲的不变式 `empty + full = MAX` — `Lec08` 命题 7.3; `OSTEP Ch.31 §31.4`
- **假设**: 初始 `empty=MAX, full=0`; 生产者严格「wait empty → … → post full」, 消费者严格「wait full → … → post empty」; 计数按有符号语义.
- **结论**: 在**没有线程处于 put/get 临界区内**的稳定时刻, `empty + full = MAX`; 临界区内被占用的那一格暂时既不算 empty 也不算 full, 故和可短暂为 `MAX-1`. 两值的「真实许可数」分别等于空位数与已填数.
- **证明思路** (归纳):
  1. 初始 $MAX + 0 = MAX$, 成立.
  2. 生产者的一对操作: `wait(empty)` 减 1, `post(full)` 加 1, 整对完成后和不变.
  3. 消费者的一对操作: `wait(full)` 减 `full`, `post(empty)` 加 `empty`, 整对完成后和不变.
  4. 其余操作不改这两个值; 成对操作结束后和恢复 `MAX`, 故在临界区外恒为 `MAX`; 每次放/取各改变空位/已填各 1, 「许可数 = 实际数量」随之保持.
- **用法 / 识别信号**: 「写出三信号量初值」「证明不会溢出/取空」「初值判断」.
- **反例 / 易错**: 漏 `post` 或多做一次 `post`, 不变式立刻破, 表现为缓冲越界或提前放行; `empty` 不能写死为 1 (只有 `MAX=1` 时才是 1).

### T14. 读者-写者解满足三条要求 — `Lec08` 命题 8.1; `OSTEP Ch.31 §31.5`
- **假设**: `readcount` 只在持有 `readMutex` 时修改; `semMutex` 只由「第一个读者/最后一个读者/写者」获取与释放; 所有 P/V 配对.
- **结论**: ①多读者可并发; ②写者与任何读者互斥; ③至多一个写者.
- **证明思路**:
  1. 先证不变式 $I$: `semMutex` 被持有 $\iff$ (`readcount>0` 或某写者在内). 初始 `readcount=0`, `semMutex` 未持有, $I$ 成立.
  2. 第一个读者 (`readcount` 0→1) 在 `readMutex` 保护下 `wait(semMutex)`, 此后两侧同真; 后续读者不动 `semMutex`; 最后一个读者 (1→0) `post(semMutex)`, 两侧同假.
  3. 写者 `wait(semMutex)` 要求 `readcount=0` 且无写者, 取得后 $I$ 右侧「某写者在内」为真; `post` 后同假.
  4. ①: 后续读者只竞争 `readMutex` 片刻, `do_reading` 期间不持 `semMutex`, 故可并发. ②: 写者在内时持 `semMutex`, 新读者若 `readcount==0` 必阻塞; 若 `readcount>0` 则由 $I$ 写者不可能在内. ③: 两写者都 `wait(semMutex)`, 二值信号量只允许一个通过.
- **用法 / 识别信号**: 「为什么第一个读者 P、最后一个读者 V」「写者能否与读者共存」.
- **反例 / 易错**: 该证明只给安全性质, **不给公平性** (见 T15); 它也不保证读者之间 FIFO.

### T15. 读者优先导致写者饥饿 — `Lec08` 命题 8.2; `OSTEP Ch.31 §31.5`
- **假设**: 读者不断到达; 调度公平 (每个就绪线程最终被调度); 写者已在 `wait(semMutex)` 上排队.
- **结论**: 存在读者到达序列使写者**永远**等不到 `readcount=0`.
- **证明思路** (构造):
  1. 写者 W 到达时已有 1 个读者 R1 在内 (`readcount=1`, `semMutex=0`), W 阻塞在 `semMutex`.
  2. 只要在 R1 离开前总有新读者到达, `readcount` 就保持 $\ge1$.
  3. 新读者 `StartRead` 时看到 `readcount>0`, **不检查有没有写者在等**, 直接 `readcount++` 并进入读区.
  4. 于是 `readcount` 永不回 0, `EndRead` 永不 `post(semMutex)`, W 永远等.
- **用法 / 识别信号**: PS02 Q2(a); 「课上读者-写者谁饿死」「是否公平」.
- **反例 / 易错**: 修复方向是加 `turnstile` (写者到达先关闸门), 变成写者优先, 但可能反过来饿死读者; 两种都不是 FIFO, 公平性与吞吐是取舍.

### T16. 顺序同步: `computation1` 必在 `computation2` 与 `computation3` 之后 — `Lec08` 命题 9.1; `OSTEP Ch.31 §31.3`
- **假设**: `order` 初值 0; T2/T3 各恰好 `post` 一次; T1 恰好 `wait` 两次; 每个 `computation` 在其 `post` 之前完成.
- **结论**: T1 执行 `computation1` 时, `computation2` 与 `computation3` 都已完成.
- **证明思路**:
  1. 设 T1 完成两次 `wait` 的时刻为 $t$.
  2. 每次 `wait` 成功返回要求当时值 $\ge0$ (减 1 后不阻塞), 即此前至少有一次未被领走的 `post`.
  3. 两次成功共需 **2 次** `post`; 全系统只有 T2/T3 各 `post` 一次, 且都在各自 `computation` 之后.
  4. 故这 2 次 `post` 都发生在 $t$ 之前 ⇒ 两个 `computation` 都在 $t$ 之前完成.
- **用法 / 识别信号**: 「用信号量实现 join / 先后约束」「初值为什么是 0」.
- **反例 / 易错**: 强健性: T2/T3 在 T1 第一次 `wait` 之前就 post 两次 (值 2), T1 仍能连续通过 —— 因为信号量记历史; 若换成 CV 且无状态变量, 这两次 `signal` 会丢失, T1 白等.

### T17. 先拿 mutex 再等资源信号量, 必然可能死锁 — `Lec08` 命题 11.1, §11; `OSTEP Ch.28 §28.14`
- **假设**: 某线程在持有 `mutex` 时调用 `sem_wait(S)`, 而 `S` 只能由**另一条需要 `mutex` 才能推进**的线程 `post`; 系统处于 `S` 的许可为 0 的状态.
- **结论**: 存在可达状态使两条线程互相等待, 死锁.
- **证明思路**:
  1. 前者持有 `mutex` 并阻塞在 `S`.
  2. 能 `post(S)` 的线程必须先获得 `mutex` (按假设), 但 `mutex` 已被前者持有.
  3. 故后者阻塞在 `mutex`; 前者等 `S`, 后者等 `mutex`, 形成二元环.
  4. 前者在 `sem_wait` 中**不释放** `mutex`, 后者未持有资源 ⇒ 环无法打破.
- **用法 / 识别信号**: 「交换 `sem_wait` 顺序会怎样」; 标准反例: 缓冲满时生产者 `wait(mutex)` 后 `wait(empty)`.
- **反例 / 易错**: 规则是 **never block while holding the mutex**; 资源信号量 (等别人做事) 必须在 `mutex` **外面**等. 与 CV 的对照: `cond_wait` **自带释放 mutex**, 所以在 CS 里等是安全的; `sem_wait` **不释放任何锁**, 顺序错就死. 死锁四条件与预防见 **Part04**.

### T18. 哲学家反序/全序申请打破循环等待 — `OSTEP Ch.31 §31.6`
- **假设**: 5 把叉为二值信号量初值 1; `p != 4` 先左后右, `p == 4` 先右后左; 每人必须同时持两把才吃.
- **结论**: 不会发生死锁 (不存在五元循环等待).
- **证明思路**:
  1. 反设死锁, 则每人持一把、等另一把, 形成 $P_0 \to f_1 \to P_1 \to \dots \to P_4 \to f_0 \to P_0$ 的环.
  2. 在这条环上, 每个人「持有的第一把」正是其申请顺序中的第一把.
  3. P4 的第一把是 f0, 而 P0 的第一把也是 f0; 二者不可能同时持有 f0.
  4. 故至少一人拿不到第一把, 环不成立. 等价地: 给资源全序 $f_0<\dots<f_4$, 所有人按同一方向申请 ⇒ 资源分配图无环.
- **用法 / 识别信号**: 「哲学家为什么死锁」「如何破环」「与全序资源申请的关系」.
- **反例 / 易错**: 反序只保证**无死锁**, **不保证无饥饿**; 全序申请是通用方法 (转账按账户 id 排序也是它, 见 PS02 Q1); 死锁四条件见 Part04.

## 3. 必背公式表
### 3.1 三类原语对照 (2023 Q2 的答案骨架)
| 原语 | 内部状态 | 记历史? | 谁 wait | 谁唤醒 | wait 时放锁? | 有 owner? |
|---|---|---|---|---|---|---|
| mutex | held/free + owner + 队列 | 只记当前状态 | 抢不到锁者 | `unlock` 者 | — | **是** |
| CV | 等待队列 | **不记**; 空队列时 signal 丢失 | 谓词不成立者 | 改状态者 `signal`/`broadcast` | **是** (原子放锁+睡) | 否 |
| semaphore | 整数 + 队列 | **记计数** | 资源不足者 | `post` 者 | **否** | 否 |

### 3.2 数值与公式
| 名称 | 公式 / 值 | 适用条件 | 备注 |
|---|---|---|---|
| 交错数 | $\binom{m+n}{m}$ | 两线程各 $m,n$ 条指令, 各自保序 | $m=n=3$ → 20 |
| 正确率 | $2/20=10\%$ | 两线程各一次 `x++`, 交错均匀 | 只有「整段先行」2 种得 12 |
| 终值区间 | $[N,2N]$ | 初值 0, 两线程各 $N$ 次自增 | $N=10^7$ 实测约 $1.93\times10^7$ |
| 加减混合 | $[-25,10]$ | A `+10` 次, B `-25` 次, 非原子 | 极端: 全生效 / 全丢失 |
| 自旋浪费 | $(N-1)q$ | 单核, $N$ 线程争用, 时间片 $q$ | 持锁者被抢占 |
| 加速比上界 | $\dfrac{1}{(1-p)+p/n}$ | 可并行比例 $p$, $n$ 核 | $p=0.9,n=4$ → 3.08 |
| `pthread_create` | 成功 `0`, 失败**错误码** | — | 不返回 $-1$, 不设 `errno` |
| 信号量负值 | $\lvert v\rvert$ = 等待线程数 | $v<0$ | Dijkstra 不变量 |

### 3.3 CV 模板 (2023 Q5 / 2021 Q3 直接套)
```c
/* 通用等待方: 三件套 = 状态变量 + mutex + CV */
pthread_mutex_lock(&m);
while (!pred())                      /* 必须 while: Mesa + 伪唤醒 */
    pthread_cond_wait(&cv, &m);      /* 原子: 放锁 + 睡; 返回时重新持锁 */
/* 此处 pred() 为真, 且持有 m */
pthread_mutex_unlock(&m);

/* 通用改变方: 先改状态, 再通知, 最后解锁 */
pthread_mutex_lock(&m);
make_pred_true();                    /* 例: count++ / done = 1 / ready = 1 */
pthread_cond_signal(&cv);            /* 多个等待者可能同时满足 → broadcast */
pthread_mutex_unlock(&m);
```

```c
/* 2021 Q3 coffee: coffee > 0 为谓词; Drink() 使 coffee 减 1; mutex 与 CV empty 已初始化 */
int coffee = 1;
int WaitThenDrink(void) {
    pthread_mutex_lock(&mutex);
    while (coffee == 0) pthread_cond_wait(&empty, &mutex);  /* 没咖啡就睡 */
    Drink();                                   /* 持锁喝 ⇒ 同时至多一人在房间 */
    int should_buy = (coffee == 0);            /* 喝完可能刚好见底 */
    pthread_mutex_unlock(&mutex);
    return should_buy;
}
void BuyCoffee(void) {
    pthread_mutex_lock(&mutex);
    coffee = 1;                                /* 补满 */
    pthread_cond_broadcast(&empty);            /* 全体等待者都可能来喝 */
    pthread_mutex_unlock(&mutex);
}
```

### 3.4 信号量初值与不变式
| 用途 | 信号量 | 初值 | 不变式 / 含义 |
|---|---|---|---|
| 互斥 | `mutex` | 1 | 令牌; 0/1 |
| 顺序 / join | `order` | 0 | 值 = 已完成事件数 − 已消费数 |
| 有界缓冲 | `empty` / `full` / `mutex` | `MAX` / 0 / 1 | $empty+full=MAX$ (临界区外) |
| 计数资源池 | `pool` | $R$ | 值 = 剩余资源数 |
| 节流 | `throttle` | `MAX_CONCURRENT` | 同时进入数上限 |
| 哲学家 | `forks[i]` | 1 | 每叉一把 |
| 屏障 | `release` / `count` | 0 / 0 | 最后到达者 `post` $n-1$ 次 |

### 3.5 有界缓冲条件 (含批量 $k$)
| 版本 | 生产者等待条件 | 消费者等待条件 | 通知 |
|---|---|---|---|
| 单格 | `while (count == MAX)` | `while (count == 0)` | `signal` 对侧 CV |
| 批量 $k$ | `while (count + k > MAX)` | `while (count < k)` | **`broadcast`** |
| 信号量版 | `wait(empty)` 再 `wait(mutex)` | `wait(full)` 再 `wait(mutex)` | `post(mutex)` 再 `post(full/empty)` |

### 3.6 读者-写者条件 (背这四行)
```c
StartRead : wait(&readMutex); if (++readcount == 1) wait(&semMutex); post(&readMutex);
EndRead   : wait(&readMutex); if (--readcount == 0) post(&semMutex); post(&readMutex);
StartWrite: wait(&semMutex);      EndWrite: post(&semMutex);
/* 读者优先: 新读者不检查写者 ⇒ 写者饥饿; 写者优先: StartRead 先 wait(&turnstile) */
```

## 4. 与 past paper 的对应
| Past paper | 题号 | 考点 | 本文小节 |
|---|---|---|---|
| 2023 Final (PP02) | Q2(a)(b) 多核解在单核仍正确? / 两写者并发? (T / F) | 单核只是交错更少; 写者独占 | §1 D12, D19; §2 T4, T14 |
| 2023 Final (PP02) | Q2(c)(d)(e) sem 须同线程? / CV 存 signal? / 先 post 后 wait? (F / F / T) | 无 owner; 不记历史; 记计数 | §1 D16; §2 T8, T10 |
| 2023 Final (PP02) | Q5 一次放/取 $k$ 个 (10 分) | 条件 `count+k>MAX`/`count<k` + `broadcast` | §1 D18; §3.3, §3.5 |
| 2021 Final (PP01) | Q1(2) 并发陈述 5 条挑错 (答案 B/C/D/E) | 单核仍需锁 / 独立栈 / 持锁可被抢占 / 无锁写不 trap | §1 D1, D6, D7, D14 |
| 2021 Final (PP01) | Q1(7) 信号量初值 (答案 B/C/G) | `empty=MAX` 而非 1; `post` 永不阻塞 | §1 D16, D18; §3.4 |
| 2021 Final (PP01) | Q3 coffee (16 分: note / mutex / mutex+CV) | `while` + 状态变量 + `broadcast` | §1 D15; §3.3 |
| PS02 | Q1 `transfer` 死锁 | 锁序 / 循环等待 (细节 Part04) | §1 D22; §2 T17 |
| PS02 | Q2 readers-writers fairness | 读者优先 ⇒ 写者饥饿 | §1 D19; §2 T15 |
| Tut03 | Part I create/join, 假并行 | 先都 create 再都 join | §1 D4–D5; §2 T3 |
| Tut03 | Part II `counter++` + mutex | 丢失更新与锁边界 | §1 D6, D14 |
| Tut04 | II semaphore vs CV (lost signal) | 先 post 后 wait | §1 D16; §2 T10 |

> 2023 Q2 是 T/F 5×2 且**必须写理由**: 按「判真伪 → 点机制 (mutex ownership / Mesa / no history / counting / writer exclusiveness / per-core mask) → 给反例或正向机制」三行写. 2023 Q5 与 2021 Q3 的改代码模板见 §3.3–§3.5, 完整例题与变体见 `Part03 题解思路` §1.

## 5. 自检清单
- [ ] 能默写线程私有四项与共享项, 说出「同进程切换不换页表」的理由, 并区分并发/并行.
- [ ] 能默写 `pthread_create` 四参数与返回码约定, 说出三个参数陷阱; 会判 create–join–create–join 的假并行.
- [ ] 能把 `x++` 拆三条、排出得 11 的交错、算出 $20/2/10\%$, 并说出竞态三要素与三条消除路.
- [ ] 能默写三要求, 判定自旋锁 / 关中断 / 读者优先解各违反哪条; 能默写 TAS/CAS/FAA 并证明 TAS 互斥.
- [ ] 能解释关中断为何不能推广到多核 (T4), 以及 ticket lock 为何有界等待 (T7).
- [ ] 能默写 `cond_wait` 三步, 画 lost wakeup 反例 (T8), 说明 Mesa + 伪唤醒为何要 `while` (T9).
- [ ] 能默写有界缓冲 CV 版 / 信号量版 + 三初值 + 不变式 + 批量 $k$ (T12, T13), 以及读者-写者四行与写者饥饿 (T14, T15).
- [ ] 能说出哲学家破环与全序申请的关系 (T18), 并知道死锁细节在 Part04.
- [ ] 能区分原子性违反 / 顺序违反 / 死锁三类 bug (D23).

## 附录: 覆盖对照
| source | item | doc section | status |
|---|---|---|
| `Lec07` p.6–9 | 线程定义, 私有/共享, TCB, 状态, 为何多线程 | §1 D1, D2 | covered |
| `Lec07` p.10–16 | Pthreads create/exit/join/取消, LWP, `clone` | §1 D3–D5 | covered |
| `Lec07` p.17–25 | `x++` 三指令, 两种交错, 竞态, CS, 原子局限, Crux | §1 D6–D10; §2 T2 | covered |
| `OSTEP Ch.26` §26.1–26.6 | 线程抽象, `t0.c`/`t1.c`, 三指令 trace, 睡眠/唤醒 | §1 D1, D6, D15, D17; §2 T2 | covered |
| `OSTEP Ch.27` §27.1–27.6 | create 参数/返回值陷阱, join, mutex, CV, `-pthread`, 守则 | §1 D4, D5, D14, D15, D23 | covered |
| `Lec08` p.5–8 | 锁抽象, 三要求, 关中断, TAS/CAS | §1 D8–D10, D12; §2 T4, T5 | covered |
| `Lec08` p.9–13 | 自旋锁, 无公平, 需 OS 支持, pthread mutex | §1 D11, D14; §2 T6 | covered |
| `Lec08` p.15–21 | CV, wait 三步, Mesa, 有界缓冲, 批量 $k$ | §1 D15, D18; §2 T8, T9, T12 | covered |
| `Lec08` p.22–28 | 信号量, 二值/计数, 三信号量, 读者-写者 | §1 D16, D18, D19; §2 T10–T15 | covered |
| `Lec08` p.30–34 | 顺序同步, 屏障推论, 交换 `sem_wait` 死锁 | §1 D17, D21; §2 T16, T17 | covered |
| `OSTEP Ch.28` §28.1–28.9 | 锁评估, 自旋, TAS, CAS | §1 D9–D11; §2 T5, T6 | covered |
| `OSTEP Ch.28` §28.11–28.14 | ticket lock; yield, park/unpark, handoff, 优先级反转 | §1 D10, D13; §2 T7 | covered (ticket 选读) |
| `OSTEP Ch.28` §28.10, §28.15, §28.16 | LL/SC 细节, futex, 两阶段锁 | §1 D10 (仅一句) | `[范围外]` 必读除外 |
| `OSTEP Ch.30` §30.1–30.4 | CV join, P/C v1–v3, 覆盖条件 | §1 D15, D18; §2 T8–T10 | covered |
| `OSTEP Ch.31` §31.1–31.5 | 信号量, 二值/计数, 顺序, P/C, 读者-写者 | §1 D16–D19; §2 T11, T13, T14 | covered |
| `OSTEP Ch.31` §31.6–31.9 | 哲学家, 节流, Zemaphore, 总结 | §1 D20; §2 T18; §3.4 | covered |
| `OSTEP Ch.32` | 并发 bug 分类 | §1 D23 (仅指针) | covered (指针) |
| `Tut03` Part I–III | create/join, 假并行, mutex, CV | §1 D4–D7, D14, D15; §2 T3 | covered |
| `Tut04` I–III | semaphore API, lost signal, PA2 | §1 D16; §2 T10 | covered |
| `PS02` Q1–Q2 | transfer 死锁, readers-writers fairness | §1 D19, D22; §2 T15, T17 | covered |
| `题集06` P1–P2 + `题集07` P1–P6 | 证明与练习: TAS/CAS, CV while, sem 顺序, RW 饥饿 | §2 T5, T9, T15, T17; §1 D18 | covered |
| 2023 Q2, Q5 | 判断题 5×2, 批量 CV 改代码 | §4; §3.3, §3.5 | covered |
| 2021 Q1(2), Q1(7), Q3 | 并发陈述, 信号量初值, coffee | §4; §3.3, §3.4 | covered |

**missing / 未展开**: 多对多线程模型细节; `pthread_cancel` 的状态机与 cleanup handler; ticket 计数器回绕; 线程迁移导致的目标核 TLB 冷启动; 可重用屏障的 generation 实现; futex/两阶段锁/LL-SC 细节 (必读范围外). 这些均已在对应条目标「讲义未展开」或 `[范围外]`, 不影响 Final 口径.
