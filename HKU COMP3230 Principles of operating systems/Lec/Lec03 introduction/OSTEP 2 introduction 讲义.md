# OSTEP Ch.2 — Introduction to Operating Systems: 操作系统导论

- **来源**: `Lec/Lec03 introduction/OSTEP 2 introduction.pdf` (19 页; 原书 `intro.pdf`)
- **课程**: COMP3230B Principles of Operating Systems (HKU); 对应 `Lec/Lec03 introduction/Lec03 introduction.pdf`
- **原书**: OSTEP Ch.2, v1.10, §2.1–§2.7 (+ References / Homework)
- **在线**: http://pages.cs.wisc.edu/~remzi/OSTEP/intro.pdf
- **必读范围**: 全书 (19 页). 课堂重点在 §2.1–§2.4 (虚拟化 CPU / 虚拟化内存 / 并发 / 持久化) 与 §2.5 设计目标; §2.6 历史只记「库 → 系统调用 → 多道程序 → UNIX → PC → Linux」一条线.
- **本章 Figure**: 2.1 `cpu.c`, 2.2 多实例输出, 2.3 `mem.c`, 2.4 多实例输出, 2.5 `threads.c`, 2.6 `io.c` — **全部原文入库**, 见 §3–§6
- **本章教材代码**: 4 个完整 `.c` 程序 (Figure 2.1 / 2.3 / 2.5 / 2.6), 代码与书中排版一致, 只加简体中文行内注释; Figure 2.3 未列 `assert.h` (书中 `assert` 由 `common.h` 间接带入), 已在注释里标明.

> 一句话: OS 用 **虚拟化 (virtualization)** 把 **物理资源 (physical resource)** — CPU, 内存, 磁盘 — 变成「更通用, 更强大, 更好用」的虚拟形态; 于是三个主题: **虚拟化 CPU**, **虚拟化内存**, 加上绕不开的 **并发 (concurrency)** 与 **持久化 (persistence)**. 本章一页代码都不用你背, 但四个程序分别演示了这四件事的「现象」, 后面每一部分就是把现象拆成机制 (mechanism) 与策略 (policy).

---

## 0. 一页速览

| 位置 | 主题 | 关键结论 |
|---|---|---|
| p.1 | 程序在跑什么 | 反复 fetch → decode → execute; 即 **冯·诺依曼模型 (von Neumann model)**; 现代 CPU 乱序并行, 但程序可假设「看似」顺序执行 |
| p.2 | OS 是什么 | 让系统 **正确, 高效, 易用** 地运转的软件体; 旧名 supervisor / master control program |
| p.2 | Crux | **如何虚拟化资源?** 只问 how: 什么 mechanism 与 policy, 如何高效, 需要什么 **硬件 (hardware)** 支持 |
| p.2 | 三种说法 | ① **虚拟机 (virtual machine)** ② 几百个 **系统调用 (system call)** 构成的 **标准库 (standard library)** ③ **资源管理器 (resource manager)** |
| p.3–4 | §2.1 虚拟化 CPU | `cpu.c` 无限循环打印; 同时跑 4 份 → 输出交错; 单 CPU 造出「极多虚拟 CPU」的幻觉 |
| p.5–6 | §2.2 虚拟化内存 | `mem.c` 两进程打印 **同一个虚拟地址** `0x200000`, 各改各的; OS 把每进程私有 **地址空间 (address space)** 映射到共享物理内存 |
| p.7–9 | §2.3 并发 | `threads.c` 期望 $2N$, 大 $N$ 时得 143012 / 137298 等错值; 根因是 `counter++` 三条指令 **不原子 (not atomic)** |
| p.9–11 | §2.4 持久化 | `io.c` 用 `open`/`write`/`close` 造 `/tmp/file`; 底下是 **文件系统 (file system)** + 设备驱动 + journaling / copy-on-write |
| p.11–12 | §2.5 设计目标 | 抽象, 高性能 (低 **开销 (overhead)**), **保护 (protection)** / **隔离 (isolation)**, **可靠性 (reliability)**; 另有能效, 安全, 移动性 |
| p.12–16 | §2.6 简史 | 批处理 (batch processing) → 系统调用 (Atlas) → **多道程序 (multiprogramming)** → UNIX → PC 退步 → Linux |
| p.17, 19 | §2.7 + Homework | 不覆盖网络/图形/深安全; Homework 分 **仿真 (simulation)** 与 **真实代码** 两类 |

---

## 1. 本章在回答什么 (crux)

### 1.1 一个正在运行的程序在做什么 (p.1)

**定义 (取指-译码-执行周期, fetch-decode-execute cycle)**: 处理器 (processor) 每个周期从内存取一条指令, 译码 (decode, 即判断这是哪条指令), 执行 (execute, 即做它该做的事: 两个数相加, 访存, 检查条件, 跳到某函数等), 然后前进到下一条, 直到程序结束.

每秒重复数百万 (今天是数十亿) 次. 这就是 **冯·诺依曼计算模型 (von Neumann model)** 的要点.

> **注 (原文脚注)**: 现代处理器在底下做了很多「古怪而吓人」的事来加速, 例如一次执行多条指令, 甚至乱序发射与完成. 那不是本书关心的; 本书只关心多数程序所假设的简单模型 — 指令 **看似** 一条一条, 有序, 顺序地执行.

### 1.2 OS 的定义与三重身份 (p.2)

程序跑起来时, 还有很多「野事」在发生, 目标只有一个: 让系统好用. 负责这些的软件体就是 **操作系统 (operating system, OS)**: 它负责让系统 **正确**, **高效**, 且 **易用** 地运转.

OS 做到这点的主要手段叫 **虚拟化 (virtualization)**:

> **定义 (虚拟化)**: OS 取一个 **物理资源 (physical resource)** (处理器, 内存或磁盘), 把它变换成自身的一个 **更通用, 更强大, 更好用** 的虚拟形态. 因此有时把 OS 称作 **虚拟机 (virtual machine)**.

要让人能指挥 OS 干活 (跑程序, 分配内存, 访问文件), OS 还要导出 **接口 (interface)**, 即 **应用程序编程接口 (application programming interface, API)**. 典型 OS 导出几百个 **系统调用 (system call)**; 由于 OS 提供这些调用来跑程序, 访存, 访问设备, 所以也常说 OS 给应用提供了一套 **标准库 (standard library)**.

又因为虚拟化让多程序共享 CPU, 各自并发访问自己的指令与数据 (共享内存), 共同访问设备 (共享磁盘), OS 有时被称为 **资源管理器 (resource manager)**. CPU, 内存, 磁盘都是系统资源; OS 的职责是管理它们, 可以按效率, 按公平, 或按其他目标.

### 1.3 Crux 框原文 (p.2)

> **CRUX: HOW TO VIRTUALIZE RESOURCES (如何虚拟化资源)**
> 本书要回答的一个核心问题很简单: OS 如何虚拟化资源? 这是我们的 crux. **为什么** OS 要这么做不是主要问题, 因为答案显然: 它让系统更好用. 所以我们聚焦 **how**: OS 实现了什么机制与策略来达成虚拟化? 它如何高效地做到? 需要什么硬件支持?

书中用这种 **阴影框 (shaded box)** 标出每一章要解决的具体问题; 一章里可能有一个或多个 crux, 正文细节给出解法, 或至少给出解法的基本参数.

**命题 2.1 (虚拟化不免费) (自拟) — virtualization is not free**
**假设**: 一个 CPU-bound 进程独占一颗 CPU 时完成时间为 $T$; 现在有 $n$ 个同样大小的 CPU-bound 进程在**同一颗** CPU 上分时共享, 调度开销忽略.
**结论**: 每个进程的完成时间约为 $nT$, 且总吞吐量不变 (单位时间完成的指令数不变).
**证明**: 单 CPU 每单位时间只能执行固定条数的指令, 这是物理上限. $n$ 个进程共需 $n \cdot (\text{单进程指令数})$ 条指令的执行时间, 故最后一个进程完成时刻约为 $nT$. 虚拟化改变的是**谁在什么时候跑**, 不改变**总共要跑多少条指令**, 因此它买到的是「好用」而不是「更快」. $\blacksquare$
**用途**: 这条命题解释了为什么 §2.5 要把「低 overhead」列为设计目标 — 分时越粗糙 (切换越少), overhead 越小, 但交互性越差; 这正是后面 mechanism 与 policy 要一起解的问题.

---

## 2. §2.1 虚拟化 CPU (Virtualizing The CPU) (p.3–4)

### 2.1.1 Figure 2.1 `cpu.c` 原文

```c
// cpu.c -- Figure 2.1: Simple Example: Code That Loops And Prints
#include <stdio.h>
#include <stdlib.h>
#include <sys/time.h>     // Spin() 内部要取时间; 原书 figure 列了此头
#include <assert.h>
#include "common.h"       // ostep-code/include: 提供 Spin(seconds)

int main(int argc, char *argv[])
{
    if (argc != 2) {                          // 必须带一个要反复打印的字符串
        fprintf(stderr, "usage: cpu <string>\n");
        exit(1);                              // 参数不对: 返回非 0
    }
    char *str = argv[1];                      // 例: "A" / "B"

    while (1) {                               // 故意死循环: 持续占用 CPU
        Spin(1);                              // 忙等 (busy wait) 约 1 秒
        printf("%s\n", str);                  // 打印一次参数
    }
    return 0;                                 // 正常到不了; 只能被信号杀死
}
```

**入口参数 / 返回值**

| 项 | 说明 |
|---|---|
| `argc`, `argv` | 需要**恰好 1 个**命令行参数; 否则打印 usage 并 `exit(1)` |
| `str` | 指向该参数字符串; 每轮原样打印 |
| `Spin(1)` | `common.h` 里的辅助函数: 反复读时钟直到满 1 秒才返回 (不是 `sleep`, 是**忙等**, 因此真的在烧 CPU) |
| 返回值 | 理论上 `return 0`; 实际由 Ctrl-c 的 `SIGINT` 终止, 永不返回 |
| 与 crux 的对应 | 「一个程序直接在 CPU 上跑」的最朴素形态 — 后面 LDE 协议就是从它出发, 再加限制与抢占 |

**编译说明**: 本章 Figure 2.1 / 2.3 / 2.5 都 `#include "common.h"` (Figure 2.5 另需 `"common_threads.h"`), 这两个头文件来自 OSTEP 代码仓库的 `include/` 目录. 编译时把该目录加进搜索路径, 例如

```text
prompt> gcc -o cpu cpu.c -Wall -I. -I<ostep-code>/include
prompt> gcc -o threads threads.c -Wall -pthread -I<ostep-code>/include
```

Figure 2.6 的 `io.c` 只用标准库, 单独 `gcc -o io io.c` 即可编译.

**编译与单实例运行 (p.3)**

```text
prompt> gcc -o cpu cpu.c -Wall
prompt> ./cpu "A"
A
A
A
A
^C
prompt>
```

输出没什么意思: 程序反复检查时间, 满一秒就打印一次用户传入的字符串 (此处是 "A"), 然后继续. 程序永不结束; 按 **Control-c** (UNIX 下终止前台进程) 才停下.

### 2.1.2 Figure 2.2 同时跑很多个 (p.4)

```text
prompt> ./cpu A & ./cpu B & ./cpu C & ./cpu D &
[1] 7353
[2] 7354
[3] 7355
[4] 7356
A
B
D
C
A
B
D
C
A
...
```

于是有意思了: 机器只有**一颗**处理器, 可这四个程序似乎**同时在跑**.

**这是谁干的?** OS, 借助硬件, 制造了这个幻觉 — 系统仿佛有极大量的虚拟 CPU. 把一颗 CPU (或少量几颗) 变成看似无穷多颗, 从而让许多程序看似同时运行, 就叫 **虚拟化 CPU**. 这是本书第一大部分的主题.

要让程序跑起来, 停下来, 以及告诉 OS 该跑谁, 需要 **API**; API 是多数用户与 OS 打交道的主要方式.

**新问题**: 两个程序都想在同一时刻跑, 谁该跑? 这由 OS 的一条 **策略 (policy)** 回答. 策略在 OS 各处用来回答这类问题, 所以本书会在讲机制 (例如「能同时跑多个程序」这个能力) 的同时讲策略 — 这也再次体现 OS 的 **资源管理器** 角色.

> **注 (原文脚注 4)**: 例子用 `&` 一次跑了四个进程; 在 zsh 里这会把作业放到 **后台 (background)**, 用户能立刻输入下一条命令. 换 shell (如 tcsh) 行为略有不同, 自行查文档.

**命题 2.2 (交错输出不是并行) (自拟) — interleaving, not parallelism**
**假设**: 单 CPU; 四个 `cpu` 进程各自每秒打印一次, `Spin` 期间不放弃 CPU (纯用户态忙等).
**结论**: 四行输出在时间上**不会**严格等间隔 $1\,\mathrm{s}$, 但它们仍然「都出现了」; 从外部看是**时间片轮转 (time slicing)** 造成的交错, 而非四个程序真的同时执行.
**证明思路**: 单 CPU 同一瞬间只执行一条指令, 所以任何时刻至多一个进程在 `printf`. 要让四个都推进, OS 必须周期性把 CPU 从 A 挪到 B, 再到 C, D. 因为每个进程的 `Spin(1)` 是按**墙钟 (wall clock)** 计的, 被换下时它的 1 秒仍在流逝, 所以观察到的打印间隔既非 1 秒也非 4 秒, 而是依赖时间片大小. 关键结论: **「多个程序都在推进」只要求 OS 会切换, 不要求有多颗 CPU**. $\blacksquare$

---

## 3. §2.2 虚拟化内存 (Virtualizing Memory) (p.5–6)

### 3.1 物理内存模型 (p.5)

现代机器呈现的 **物理内存 (physical memory)** 模型非常简单: 内存就是一个 **字节数组 (array of bytes)**.

- 读内存: 给出一个 **地址 (address)**, 才能取到存在那里的数据;
- 写 (更新) 内存: 除地址外还要给出要写的数据.

程序运行时**一直在访存**: 它把数据结构 (data structure) 都放在内存里, 通过 load / store 等指令访问; 别忘**每条指令本身也在内存里**, 所以取指 (instruction fetch) 也是访存.

### 3.2 Figure 2.3 `mem.c` 原文

```c
// mem.c -- Figure 2.3: A Program That Accesses Memory
#include <unistd.h>       // getpid()
#include <stdio.h>
#include <stdlib.h>
#include "common.h"       // Spin(); assert 由 common.h 带入 (原书未单列 assert.h)

int main(int argc, char *argv[])
{
    int *p = malloc(sizeof(int));                        // a1: 堆上分配一个 int
    assert(p != NULL);                                   // 分配失败则中止
    printf("(%d) address pointed to by p: %p\n",
           getpid(), p);                                 // a2: 打印 PID 与 p 的虚拟地址
    *p = 0;                                              // a3: 初值 0
    while (1) {
        Spin(1);                                         // 每秒一次
        *p = *p + 1;                                     // a4: 自增, 只改自己那份内存
        printf("(%d) p: %d\n", getpid(), *p);            // 打印 PID 与当前值
    }
    return 0;
}
```

**入口参数 / 返回值 / 关键点**

| 项 | 说明 |
|---|---|
| 入口 | 本章 figure 里 `main` **不使用** `argc`/`argv` (原书此处**没有**参数检查, 也没有「初值」参数); `*p` 的初值直接写死为 $0$ |
| `malloc` | 请求堆内存; 返回**虚拟地址** `p` |
| `%p` | 打印指针; 打出来的是**虚拟地址**, 不是物理地址 |
| `getpid()` | 取 **进程标识符 (process identifier, PID)**, 每个运行中的进程唯一 |
| 返回值 | 死循环, 永不返回 |
| 与 crux 的对应 | 「内存虚拟化」的最小可观察实验: 同一 VA 在不同进程里指向不同物理帧 |

**单实例输出 (p.5)**

```text
prompt> ./mem
(2134) address pointed to by p: 0x200000
(2134) p: 1
(2134) p: 2
(2134) p: 3
(2134) p: 4
(2134) p: 5
^C
```

程序做了几件事: 先分配内存 (a1), 打印该内存地址 (a2), 把 0 放进新内存的第一个槽 (a3), 然后进循环: 每秒延迟一次, 把 `p` 所指的值加一. 每次打印还带出运行程序的 PID.

第一次结果同样不有意思: 新分配的内存位于 `0x200000`, 程序慢慢更新值并打印.

### 3.3 Figure 2.4 同时跑两份 `mem` (p.6)

```text
prompt> ./mem & ./mem &
[1] 24113
[2] 24114
(24113) address pointed to by p: 0x200000
(24114) address pointed to by p: 0x200000
(24113) p: 1
(24114) p: 1
(24114) p: 2
(24113) p: 2
(24113) p: 3
(24114) p: 3
(24113) p: 4
(24114) p: 4
...
```

两个程序**分配到了同一个地址** `0x200000`, 却各自独立地更新该地址的值 — 仿佛每个运行中的程序都拥有**自己的私有内存**, 而不是与其他程序共享同一份物理内存.

这正是 OS 在做 **内存虚拟化**. 每个进程访问自己的私有 **虚拟地址空间 (virtual address space)**, 有时就简称 **地址空间 (address space)**, OS 以某种方式把它映射到机器的物理内存上. 一个进程内的访存不影响别的进程 (也不影响 OS 自己) 的地址空间; 对运行中的程序而言, 它仿佛独占全部物理内存 — 现实则是物理内存为共享资源, 由 OS 管理.

> **注 (原文脚注 5)**: 要让这个例子跑出「地址相同」的效果, 需确认 **地址空间随机化 (address-space randomization, ASR / ASLR)** 被关闭; 随机化其实是抵御某些安全漏洞的好手段. 作者建议自行了解, 尤其如果你想学怎么用栈溢出 (stack smashing) 攻击系统 — 他们并不推荐这么干.

**命题 2.3 (同一 VA, 不同 PA) (自拟) — same virtual address, different physical frame**
**假设**: 进程 $P_1, P_2$ 都观察到变量在虚拟地址 $v = \texttt{0x200000}$; 二者各自对该地址写入并读到**互不影响**的值 (Figure 2.4).
**结论**: 在任一时刻, $v$ 在 $P_1$ 与 $P_2$ 中被翻译到的**物理地址不同**; 即地址翻译是 **(进程, 虚拟地址) → 物理地址** 的函数, 只给虚拟地址不足以确定物理位置.
**证明**: 反设二者映射到同一物理地址 $pa$. 那么 $P_1$ 写 $v$ 与 $P_2$ 写 $v$ 是同一次写, 二者读到的值必然相同且互相覆盖 — 与观察到的「各自 +1」矛盾. 故映射必不同; 而两进程执行的是同一段代码, 虚拟地址又相同, 唯一能区分它们的只有进程身份, 所以翻译函数必须把进程身份作为输入之一. $\blacksquare$
**与考试的接口**: 2023 Final Q1 的选择题问「`fork` 后父子打印的 `&a` 是否相同」— 值独立而虚拟地址相同, 正是本条命题的另一种说法 (见 Ch.5 讲义).

---

## 4. §2.3 并发 (Concurrency) (p.7–9)

### 4.1 概念 (p.7)

**并发 (concurrency)** 是本书另一主线. 这个术语指「在同一程序里同时 (concurrently) 做很多事」时冒出来, 且必须解决的一大堆问题.

这些问题**最先出现在 OS 自身**: 上面虚拟化的例子里, OS 就在同时摆弄很多东西 — 先跑这个进程, 再跑那个. 这么做会带来一些深刻而有趣的问题.

不幸的是, 并发问题早已不限于 OS 内部: 现代 **多线程 (multi-threaded)** 程序会遇到同样的问题.

### 4.2 Figure 2.5 `threads.c` 原文

```c
// threads.c -- Figure 2.5: A Multi-threaded Program
#include <stdio.h>
#include <stdlib.h>
#include "common.h"           // Spin() 等
#include "common_threads.h"   // Pthread_create / Pthread_join 包装

volatile int counter = 0;     // 两线程共享的全局计数; volatile 防编译器过度优化
int loops;                    // 每线程自增次数 (命令行给定)

void *worker(void *arg) {     // 每个工人线程的入口
    int i;
    for (i = 0; i < loops; i++) {
        counter++;            // 看似一行, 机器上通常是 load → inc → store 三条指令
    }
    return NULL;              // 线程函数返回 NULL
}

int main(int argc, char *argv[]) {
    if (argc != 2) {
        fprintf(stderr, "usage: threads <value>\n");
        exit(1);                              // 参数个数不对
    }
    loops = atoi(argv[1]);
    pthread_t p1, p2;
    printf("Initial value : %d\n", counter);

    Pthread_create(&p1, NULL, worker, NULL);  // 创建线程 1
    Pthread_create(&p2, NULL, worker, NULL);  // 创建线程 2
    Pthread_join(p1, NULL);                   // 等线程 1 结束
    Pthread_join(p2, NULL);                   // 等线程 2 结束
    printf("Final value   : %d\n", counter);  // 期望 2 * loops
    return 0;
}
```

**入口参数 / 返回值 / 关键点**

| 项 | 说明 |
|---|---|
| 入口 | 恰好 1 个参数 `loops`; 每线程自增 `loops` 次 |
| `Pthread_create` | 原书脚注 6: 真正的调用是**小写** `pthread_create()`; 大写版本是作者在 `common_threads.h` 里的 **包装 (wrapper)**, 负责检查返回值是否表示成功 |
| `Pthread_join` | 等两个线程都结束, 保证随后的 `printf` 读到最终值 |
| 返回值 | 正常 `0` |
| 与 crux 的对应 | 「共享内存 + 并发执行」导致**正确性**问题; 这就是第二部分要造 **锁 (lock)**, **条件变量 (condition variable)**, **信号量 (semaphore)** 的动机 |

**线程是什么**: 可以把 **线程 (thread)** 想成一个函数, 它与其他函数运行在**同一片内存空间**里, 而且同时有不止一个在活动.

### 4.3 运行结果 (p.8)

```text
prompt> gcc -o threads threads.c -Wall -pthread
prompt> ./threads 1000
Initial value : 0
Final value   : 2000
```

两个线程各加 1000 次, 终值 2000 — 符合期望 $2N$. 但生活没这么简单:

```text
prompt> ./threads 100000
Initial value : 0
Final value   : 143012
// huh??
prompt> ./threads 100000
Initial value : 0
Final value   : 137298
// what the??
```

$N = 100000$ 时, 期望 200000, 却得到 143012; 再跑一次不但又错, 而且错得**不一样**. 事实上反复跑大 $N$, 有时还会**碰巧正确**.

### 4.4 原因: `counter++` 不原子 (p.8–9)

原因与「指令一条一条执行」有关. 程序里增加共享计数器的关键部分要 **三条指令**:

```text
# counter++ 在机器上的三步 (示意, 用 Intel 语法, 不是完整汇编)
mov   eax, counter     # ① load: 把 counter 从内存读进寄存器
add   eax, 1           # ② increment: 寄存器加一
mov   counter, eax     # ③ store: 写回内存
```

因为这三条指令**不是原子地 (atomically, 即「全部一次完成」) 执行**, 奇怪的事情就会发生.

> **CRUX 框 (p.9): HOW TO BUILD CORRECT CONCURRENT PROGRAMS (如何构造正确的并发程序)**
> 同一内存空间里有许多并发执行的线程时, 我们如何构造能正确工作的程序? 需要 OS 提供什么 **原语 (primitive)**? 硬件应提供什么机制? 如何用它们解决并发问题?

**命题 2.4 (`counter++` 会丢更新) (自拟) — lost update**
**假设**: 两个线程各执行 $N$ 次 `counter++`, 每次展开为「load, inc, store」三步, 且线程可在**任意指令边界**被切换; 初值 $0$.
**结论**: 最终值 $F$ 满足 $N \le F \le 2N$; 并且对任意 $N \ge 1$ 都存在一种交错使 $F < 2N$; $N$ 越大, 观察到 $F < 2N$ 的概率越高.
**证明**: 上界: 每次成功自增使值至多 +1, 共至多 $2N$ 次, 故 $F \le 2N$; 每次自增读到的值非负, 值从不减少, 故不可能低于「只有一个线程在跑」的 $N$ (另一个线程的所有更新最多全丢). 严格小于的例子: 设 $N=1$, $F$ 初值 0. 交错为
① T1 load (读 0) → ② T2 load (读 0) → ③ T1 inc (得 1) → ④ T2 inc (得 1) → ⑤ T1 store (写 1) → ⑥ T2 store (写 1).
两次自增都发生了, 但内存里只留下 1 — 一次更新被**覆盖 (lost update)**. 放大到 $N$ 次, 只要有两个线程几乎同时处于「load 之后, store 之前」的窗口, 就丢一次; 窗口越频繁 (循环越紧, $N$ 越大), 丢失越多, 这解释了 143012 与 137298 这种「错且不稳定」的值. $\blacksquare$

| 交错 | T1 的 eax | T2 的 eax | 内存 `counter` |
|---|---|---|---|
| 初态 | – | – | 0 |
| T1 load | 0 | – | 0 |
| T2 load | 0 | 0 | 0 |
| T1 inc | 1 | 0 | 0 |
| T2 inc | 1 | 1 | 0 |
| T1 store | 1 | 1 | **1** |
| T2 store | 1 | 1 | **1** (T1 的 1 被覆盖) |

**为什么 $N=1000$ 常常对**: $N$ 小时两次自增恰好重叠的概率低, 而且线程创建与 join 的时序让两个 worker 大半时间不在同一窗口里. 这是「概率上对」, 不是「保证对」— 这类 bug 最难查.

---

## 5. §2.4 持久化 (Persistence) (p.9–11)

### 5.1 为什么需要持久存储 (p.9)

系统内存里的数据很容易丢: DRAM 等设备以 **易失 (volatile)** 方式保存值; 断电或系统崩溃 (crash), 内存里的数据就没了. 所以我们需要硬件与软件把数据**持久地 (persistently)** 存起来; 这种存储在任何一个系统里都关键, 因为用户非常在乎自己的数据.

- **硬件**: 某种 **输入/输出 (input/output, I/O) 设备**; 现代系统里 **硬盘 (hard disk drive, HDD)** 是长寿命信息的常见仓库, **固态盘 (solid-state drive, SSD)** 也在迅速占领这块地盘.
- **软件**: OS 里管理磁盘的那部分通常叫 **文件系统 (file system)**; 它负责把用户创建的文件**可靠且高效**地存在系统磁盘上.

与 CPU / 内存的抽象不同: OS **不**为每个应用造一个私有, 虚拟化的磁盘; 而是假定用户经常想 **共享** 文件里的信息.

例: 写 C 程序时先用编辑器 (如 Emacs) 建并编辑 `.c` 文件 (`emacs -nw main.c`); 写完用编译器把源码变成可执行文件 (`gcc -o main main.c`); 最后运行它 (`./main`). 可以看到文件如何跨进程共享: 编辑器造出文件作编译器的输入, 编译器用它造出新的可执行文件, 可执行文件再被运行 — 一个新程序就这样诞生.

### 5.2 Figure 2.6 `io.c` 原文

```c
// io.c -- Figure 2.6: A Program That Does I/O
#include <stdio.h>
#include <unistd.h>       // close()
#include <assert.h>
#include <fcntl.h>        // open(), O_WRONLY / O_CREAT / O_TRUNC
#include <sys/types.h>
#include <sys/stat.h>     // S_IRWXU

int main(int argc, char *argv[]) {
    int fd = open("/tmp/file",                        // 目标路径
                  O_WRONLY|O_CREAT|O_TRUNC,           // 只写 + 没有就建 + 有就截断
                  S_IRWXU);                           // 权限: 属主 rwx
    assert(fd > -1);                                  // 失败返回 -1, 断言兜底
    int rc = write(fd, "hello world\n", 12);           // 写 12 字节 (含换行)
    assert(rc == 12);                                  // 要求一次写满
    close(fd);                                         // 关闭, 释放 fd
    return 0;
}
```

**入口参数 / 返回值 / 关键点**

| 项 | 说明 |
|---|---|
| 入口 | 本章 figure 不使用 `argv`; 路径写死为 `/tmp/file` |
| `open` 返回 | **文件描述符 (file descriptor, fd)**, 失败为 $-1$; 后面用 fd 而不是路径来指代这个文件 |
| `write` 返回 | 实际写入的字节数; 这里断言等于 12 |
| `close` | 声明不再读写; 进程退出时内核也会关掉未关的 fd |
| 与 crux 的对应 | 用户态**不能直接碰磁盘**; 三个调用被路由到 **文件系统**, 由它决定数据落在盘上何处并维护元数据 |

**注意**: 本 PDF 的 Figure 2.6 **没有** `fsync` — 它只演示三条系统调用. 书中到 §39.7 讨论持久化时才会强调 `fsync(fd)` (把脏数据尽快落到持久介质), 并指出新建文件还要 `fsync` 其所在**目录**. 考试以「`open` → `write` → `close` 三条调用」这条主线为准, 但要知道少了 `fsync` 就没有「已落盘」的保证.

### 5.3 文件系统在底下做了什么 (p.10–11)

程序为了完成这件事, 向 OS 发了三次调用: 第一次 `open()` 打开并创建文件; 第二次 `write()` 写数据; 第三次 `close()` 关闭文件, 表示程序不会再写它. 这些 **系统调用** 被路由到 OS 里叫 **文件系统** 的部分, 由它处理请求并向用户返回某种错误码.

你可能好奇 OS 为真正写盘做了什么. 作者说: 可以给你看, 但你得先保证闭上眼 — 它就是这么难看. 文件系统要做相当多的工作: 先**找出这份新数据该放在磁盘上哪里**, 再在各种自己维护的结构里**记录**它. 这需要向底层存储设备发 I/O 请求, 去读或更新那些结构. 任何写过 **设备驱动 (device driver)** 的人都知道, 让设备替你干活是个精细活, 需要对底层设备接口与其确切语义有深入知识. 幸运的是, OS 通过系统调用给了访问设备的标准而简单的办法, 所以 OS 有时被看作 **标准库**.

**性能与可靠性上的两个惯例**:

1. **延迟写 (delayed write)**: 为了性能, 多数文件系统会先把写拖延一会儿, 期望把它们 **批处理 (batch)** 成更大的组.
2. **写协议 (write protocol)**: 为处理写过程中系统崩溃的问题, 多数文件系统采用某种精巧的写协议, 例如 **日志 (journaling)** 或 **写时复制 (copy-on-write, COW)**, 仔细安排写盘的**顺序**, 以保证写序列中途失败后系统还能恢复到合理状态.

为了让各种常见操作高效, 文件系统用许多不同的数据结构与访问方法, 从简单链表到复杂 B 树.

> **CRUX 框 (p.11): HOW TO STORE DATA PERSISTENTLY (如何持久存储数据)**
> 文件系统是 OS 中负责管理持久数据的部分. 要正确做到这点需要什么技术? 要高性需要什么机制与策略? 面对硬件与软件的失败, 可靠性如何达成?

### 5.4 一个常考对照: 为什么磁盘不做「私有虚拟盘」

| | CPU / 内存 | 磁盘 |
|---|---|---|
| OS 给的抽象 | **每进程私有**的虚拟 CPU, 私有地址空间 | **共享**的文件系统命名空间 |
| 理由 | 隔离 (isolation) 带来保护与易用; 进程间不需要看见彼此的寄存器/内存 | 用户**本来就想共享**数据 (编译器读编辑器写的文件); 共享是需求而非缺陷 |
| 剩下的问题 | 调度 (谁跑), 翻译 (VA→PA) | 命名 (name), 权限 (permission), 崩溃一致性 (crash consistency), 性能 |

---

## 6. §2.5 设计目标 (Design Goals) (p.11–12)

现在你知道 OS 大致做什么了: 取物理资源 (CPU, 内存, 磁盘) 并虚拟化; 处理与并发相关的棘手问题; 把文件持久保存, 使它们长期安全. 既然要造这样的系统, 就得先有几个目标来聚焦设计与实现, 并在必要时做 **权衡 (trade-off)** — 找到正确的权衡组合是构建系统的关键.

| 目标 | 含义与理由 |
|---|---|
| **抽象 (abstraction)** | 最基本的目標之一: 造出抽象让系统方便易用. 抽象是 CS 里一切工作的基础: 它让大程序可拆成小块, 让人能用 C 这样的 **高级语言 (high-level language)** 而不想汇编, 写汇编而不想 **逻辑门 (logic gate)**, 用门造处理器而不想晶体管. 抽象太基础, 以致我们常忘了它的重要性 — 本书不会忘, 每部分都会讨论发展出来的主要抽象 |
| **高性能 (performance) / 低开销** | 另一个目标是提供高性能, 换句话说: 把 OS 的 **开销 (overhead)** 降到最小. 虚拟化与易用很值, 但不能不计代价. 开销有两种形式: **额外时间** (更多指令) 与 **额外空间** (内存或磁盘). 要尽量把其中之一或两者都压小; 但完美不总能达到, 要学会发现并 (在合适处) 容忍 |
| **保护 (protection)** | 应用之间, 以及应用与 OS 之间都要保护. 既然要让许多程序同时跑, 就要保证一个程序的恶意或意外行为不伤害其他程序; 更不能让应用伤害 OS 本身 (那会影响系统上所有程序) |
| **隔离 (isolation)** | 保护是 OS 一条主要原则的核心, 那就是隔离: 把进程彼此隔开是保护的关键, 也是 OS 许多工作的基础 |
| **可靠性 (reliability)** | OS 必须不停运转; 它挂了, 系统上所有应用都挂. 由于这种依赖, OS 常追求高度可靠. OS 越来越复杂 (有时含数百万行代码), 造一个可靠的 OS 相当难 — 该领域很多进行中的研究正聚焦于此 |
| 其他 | **能效 (energy efficiency)** 在绿色计算时代重要; **安全 (security)** 可看作保护的延伸, 针对恶意应用, 在网络时代尤其关键; **移动性 (mobility)** 随设备变小而日益重要. 系统用法不同, 目标就不同, 实现也会有差异; 但本书讲的许多原则在各类设备上都适用 |

---

## 7. §2.6 简史 (Some History) (p.12–16)

更丰富的材料见 Brinch Hansen 的 OS 史 [BH00].

### 7.1 早期: 只是库 (Just Libraries) (p.12–13)

起初 OS 干得不多, 基本上只是一组常用函数的 **库 (library)**. 例如不必每个程序员都写底层 I/O 处理代码, 「OS」提供这类 API, 让开发者日子好过些.

这些老 **大型机 (mainframe)** 上通常一次只跑一个程序, 由**人类操作员 (operator)** 控制. 你以为现代 OS 该做的许多事 (例如决定作业以什么顺序跑) 都由这位操作员完成. 如果你是个聪明的开发者, 会对操作员客气点, 好让他把你的作业挪到队列前面.

这种计算模式叫 **批处理 (batch processing)**: 一批作业先摆好, 再由操作员「成批」运行. 那时的计算机**不用于交互**, 原因是成本: 让用户坐在机器前用它实在太贵, 因为大部分时间机器会闲置, 而闲置每小时也要烧掉设施几十万美元 [BH00].

### 7.2 超越库: 保护与系统调用 (p.13)

OS 从「常用服务的库」走向在机器管理中扮演更中心角色, 一个重要方面是认识到: 代表 OS 运行的代码是**特殊的**, 它控制设备, 因此应与普通应用代码区别对待.

为什么? 想象你允许任何应用从磁盘任意位置读: 隐私概念立刻崩塌, 任何程序都能读任何文件. 所以把文件系统实现成一个**库**毫无意义 — 需要别的东西.

于是 **系统调用 (system call)** 的思想被发明出来, 由 Atlas 计算系统 [K+61, L78] 开创. 不再是「把 OS 例程做成库, 你直接过程调用」, 而是增加**一对特殊的硬件指令与硬件状态**, 使进入 OS 成为一个更正式, 更受控的过程.

**系统调用 vs 过程调用 (procedure call) 的关键区别**: 系统调用在**转移控制 (跳) 进 OS 的同时, 提升硬件特权级 (privilege level)**.

- 用户应用运行在 **用户态 (user mode)**: 硬件限制应用能做什么; 例如用户态应用通常**不能**向磁盘发起 I/O 请求, 不能访问任意物理内存页, 不能在网络上发包.
- 发起系统调用时 (通常通过一条叫 **陷入 (trap)** 的特殊硬件指令), 硬件把控制转移到一个**预先指定**的 **陷阱处理程序 (trap handler)** (OS 事先设好的), 同时把特权级升到 **内核态 (kernel mode)**.
- 内核态下 OS 对系统硬件有完全访问权, 因而能发起 I/O 请求, 或给程序更多内存.
- 服务完成后, OS 通过一条特殊的 **return-from-trap** 指令把控制交回用户, 该指令在**降回用户态的同时**把控制交回应用离开的地方.

### 7.3 多道程序时代 (The Era of Multiprogramming) (p.14)

OS 真正起飞是在大型机之外 — 小型机 (minicomputer) 时代. Digital Equipment 的 PDP 系列这类经典机器让计算机便宜得多; 于是一个大机构不再需要一台巨型机, 机构里一小群人就能有自己的计算机.

成本下降的一个主要影响是开发者活动增加: 更多聪明人摸到了计算机, 让系统做出更有趣, 更漂亮的事.

特别是 **多道程序 (multiprogramming)** 因「更好利用机器资源」的愿望而变得普遍: 不再一次只跑一个作业, 而是把若干作业装入内存并**在它们之间快速切换**, 从而提高 **CPU 利用率 (utilization)**. 这种切换尤其重要, 因为 I/O 设备慢: 让程序占着 CPU 等它的 I/O 被服务, 是浪费 CPU 时间 — 为什么不切到另一个作业跑一会儿?

在 I/O 与 **中断 (interrupt)** 并存的情况下支持多道程序与重叠执行, 迫使 OS 的概念发展在多个方向上创新:

- **内存保护 (memory protection)** 变重要: 不能让一个程序访问另一个程序的内存;
- 理解如何处理多道程序引入的 **并发 (concurrency)** 问题也很关键: 在有中断的情况下保证 OS 行为正确是个巨大挑战.

### 7.4 UNIX 与 Aside: UNIX 的重要性 (p.14–15)

那个时代一项重大实践进步是 **UNIX** 操作系统的引入, 主要归功于 Bell Labs (是的, 电话公司) 的 Ken Thompson (与 Dennis Ritchie). UNIX 从不同 OS 借来许多好想法 (尤其 Multics [O72], 也有 TENEX [B+72] 与 Berkeley Time-Sharing System [S68]), 但把它们变得更简单, 更易用. 这个团队很快把装着 UNIX **源码 (source code)** 的磁带寄给全世界的人, 其中许多人参与进来并为系统添砖加瓦.

> **ASIDE: THE IMPORTANCE OF UNIX (UNIX 的重要性)**
> 很难夸大 UNIX 在 OS 史上的重要性. 受更早系统 (尤其 MIT 著名的 Multics) 影响, UNIX 把许多伟大想法汇到一起, 造出一个既简单又强大的系统.
>
> 原始「Bell Labs」UNIX 背后的统一原则是: **造小而强的程序, 让它们能连起来组成更大的工作流**. 你敲命令的 **shell (命令解释器)** 提供 **管道 (pipe)** 这类原语来支持这种元级编程, 于是把程序串起来完成更大任务变得容易. 例: 要找出文本文件里含 "foo" 的行, 再数有多少行, 就敲 `grep foo file.txt|wc -l`, 用 `grep` 与 `wc` (word count) 两个程序完成任务.
>
> UNIX 环境对程序员与开发者都友好, 还为新的 C 语言提供编译器. 让程序员容易写自己的程序并分享, 使 UNIX 极受欢迎; 作者把副本免费送给任何索取者 (开源软件的早期形态) 大概也帮了大忙.
>
> 同样关键的是代码的**可及性与可读性**: 一个用 C 写的漂亮, 小巧的内核邀请别人来玩它, 加新功能. 例如 Berkeley 由 Bill Joy 领导的一个有进取心的团体做了一个出色的发行版 (**Berkeley Systems Distribution, BSD**), 有先进的虚拟内存, 文件系统与网络子系统. Joy 后来参与创办 Sun Microsystems.
>
> 不幸的是, 各公司试图宣称所有权并从中获利, 使 UNIX 的传播稍被拖慢 — 律师介入的不幸 (但常见) 后果. 许多公司有自己的变体: Sun 的 SunOS, IBM 的 AIX, HP 的 HPUX (绰号 "H-Pucks"), SGI 的 IRIX. AT&T/Bell Labs 与其他玩家之间的法律纠纷给 UNIX 蒙上阴影, 许多人怀疑它能否活下来, 尤其当 Windows 出现并占据大半 PC 市场之后...

### 7.5 现代: PC 的退步与回归 (p.14–16)

小型机之后来了新一类机器: 更便宜, 更快, 面向大众的 **个人计算机 (personal computer, PC)**. 由 Apple 早期机器 (如 Apple II) 与 IBM PC 引领, 这类新机器很快成为计算的主导力量, 因为低价让一台机器配一张桌子成为可能, 而不必一个工作组共享一台小型机.

不幸的是, 对 OS 而言 PC 起初是一次大**倒退**: 早期系统忘了 (或从不知道) 小型机时代学到的教训. 例如 DOS (Microsoft 的 Disk Operating System) 不认为内存保护重要; 于是恶意 (或只是编得差) 的应用可以把内存乱涂.

- 第一代 Mac OS (v9 及更早) 对作业调度采用 **协作式 (cooperative)** 方式; 于是不小心卡进死循环的线程可以接管整个系统, 逼你重启.
- 这一代系统缺失的 OS 特性可以列很长, 长到这里说不完.

幸运的是, 受了几年罪之后, 小型机 OS 的老特性开始回到桌面:

- **Mac OS X / macOS** 以 UNIX 为内核, 具备成熟系统该有的一切特性.
- **Windows** 同样吸收了计算史上许多伟大想法, 尤其从 **Windows NT** 开始, 那是 Microsoft OS 技术的巨大飞跃.
- 今天的手机跑的操作系统 (如 Linux) 更像 1970 年代小型机跑的东西, 而不是 1980 年代 PC 跑的东西 (谢天谢地); 很高兴看到 OS 黄金时代发展出的好想法进入了现代世界. 更好的是这些想法仍在发展.

> **ASIDE: AND THEN CAME LINUX (然后是 Linux)**
> UNIX 运气不错: 一个年轻的芬兰黑客 Linus Torvalds 决定写自己的 UNIX 版本, 大量借用原系统背后的原则与想法, 但不借代码基, 从而避开了合法性问题. 他争取到全世界许多人的帮助, 利用了已存在的成熟 GNU 工具 [G85], 很快 Linux 诞生 (现代开源软件运动也随之而来).
>
> 互联网时代到来后, 多数公司 (Google, Amazon, Facebook 等) 选择跑 Linux, 因为它免费且能 readily 改造成适合自己需要的样子; 很难想象若没有这样的系统, 这些新公司还能成功. 智能手机成为主导的用户平台后, Linux 也在那里站稳 (通过 Android), 原因大致相同. Steve Jobs 把他基于 UNIX 的 NeXTStep 操作环境带回 Apple, 于是 UNIX 在桌面也流行起来 (尽管许多 Apple 用户大概并不知道这个事实). 于是 UNIX 活了下来, 且比以往更重要.

---

## 8. §2.7 小结与 Homework (p.17, 19)

### 8.1 本章覆盖与不覆盖 (p.17)

今天 OS 让系统相对易用; 你今天用的几乎每个 OS 都受本书将讨论的发展影响.

因时间限制, 本书**不覆盖** OS 的若干部分:

- OS 里有大量**网络 (networking)** 代码 — 留给网络课;
- **图形设备 (graphics device)** 特别重要 — 留给图形课;
- 有些 OS 书大讲 **安全 (security)**; 本书只在「OS 必须为运行中的程序提供保护, 并让用户能保护自己的文件」这个意义上涉及, 不深入安全课里的深层问题.

本书**会**覆盖: CPU 与内存虚拟化的基础, 并发, 以及经设备与文件系统的持久化. 路很长, 但大部分相当酷; 走到尽头, 你会对计算机系统真正如何工作有新的体会.

### 8.2 Homework 节 (p.19, meta)

原 PDF 第 19 页的 **Homework** 节说明全书作业分**两类**, 并指向 [ostep-projects](https://github.com/remzi-arpacidusseau/ostep-projects). **本章无编号仿真题单** (只有对作业类型的说明), 所以本节按「作业类型 + 可做的实验」讲.

1. **仿真类 (simulation)**: 计算机系统的仿真就是一个简单程序, 假装做真实系统里有趣的那部分, 然后报告一些输出指标来说明系统行为. 例如硬盘仿真器可以接受一串请求, 模拟它们在具有特定性能特征的硬盘上要花多久, 然后报告请求的平均延迟.
   - 好处: 不必跑真实系统就能探索系统行为; 甚至能造现实里不存在的系统 (例如快得难以想象的硬盘), 从而看到未来技术的潜在影响.
   - 坏处: 仿真按其本性只是**近似**; 若漏掉真实行为的重要方面, 结果就是错的. 所以仿真结果总要**带着怀疑**看待 — 真实世界里系统怎么表现才是要紧的.
2. **真实代码类**: 有的偏**测量 (measurement)**, 有的只需小规模开发与实验. 两者都只是踏入更大世界的尝试: 在 UNIX 类系统上用 C 写系统代码. 作者强烈建议在作业之外做项目来夯实系统技能.
3. **环境**: 需要在 UNIX 类机器上 (Linux, macOS 或类似系统), 装 C 编译器 (`gcc`) 与 Python, 并会用真正的代码编辑器编代码.

**可做的实验 (与 §2.1–§2.4 一一对应)**

| 实验 | 命令 | 观察点 |
|---|---|---|
| CPU 虚拟化 | `./cpu A & ./cpu B & ./cpu C & ./cpu D &` | 输出交错; 若用 `time`, 注意墙钟远大于 CPU 时间之和? 用 `top` 看四个进程抢一颗核 |
| 内存虚拟化 | `./mem & ./mem &` | 两个 PID 打印**同一虚拟地址**却各自递增; 若开了 ASLR 地址会不同 |
| 并发 | `./threads 1000` / `./threads 100000` | 小 $N$ 常得 $2N$; 大 $N$ 得错值且每次不同 |
| 持久化 | `./io` 后 `cat /tmp/file` | 得到 `hello world`; 用 `strace -e trace=open,write,close ./io` 看三条系统调用 |

---

## 9. 本章小结

1. **程序在跑**就是反复取指, 译码, 执行; 这就是冯·诺依曼模型. OS 让「跑程序」这件事变得好用: 你能同时跑很多个, 共享内存, 与设备交互.
2. **虚拟化**是 OS 的核心手法: 把物理资源变成更通用, 更强大, 更好用的虚拟形态; 因此 OS 有时被叫虚拟机, 有时被叫标准库 (几百个系统调用), 有时被叫资源管理器.
3. **虚拟化 CPU** (§2.1): 单 CPU 上跑多份 `cpu`, 输出交错 — 这是分时, 不是并行. 谁先跑由 **policy** 回答.
4. **虚拟化内存** (§2.2): 两份 `mem` 打印同一虚拟地址 `0x200000` 却各自独立 — 每进程有私有地址空间, OS 负责映射到共享物理内存.
5. **并发** (§2.3): 两个线程各加 $N$ 次, 期望 $2N$, 实测可能只有 143012 — 因为 `counter++` 是 load/inc/store 三条**非原子**指令, 交错执行会 **丢更新**. 这引出第二部分 (锁, 条件变量, 信号量).
6. **持久化** (§2.4): 内存易失, 所以需要 I/O 设备 + 文件系统; `open`/`write`/`close` 是用户可见的全部魔法, 底下有磁盘布局, 元数据, 延迟写, journaling / COW.
7. **设计目标** (§2.5): 抽象, 低开销, 保护/隔离, 可靠性; 另有能效, 安全, 移动性. 目标是用来做权衡的.
8. **历史** (§2.6): 库 → 系统调用 (Atlas) → 多道程序 (小型机, UNIX) → PC 退步 (DOS 无内存保护, Mac OS 协作式调度) → 回归 (macOS 基于 UNIX, Windows NT 起) → Linux 通吃服务器与手机.
9. **机制 vs 策略**: 机制回答 how (如 context switch, trap), 策略回答 which (如调度谁). 本章两处点明: 多程序同时想跑时「谁先跑」是 policy; 虚拟化本身是 mechanism 的集合.

---

## 10. 关键术语中英对照

| 中文 | English | 本章含义 / 出处 |
|---|---|---|
| 操作系统 | operating system (OS) | 让系统正确, 高效, 易用地运转的软件体 (p.2) |
| 虚拟化 | virtualization | 把物理资源变成更通用, 更强大, 更好用的虚拟形态 (p.2) |
| 虚拟机 | virtual machine | OS 的别名之一, 强调它造的是一台「虚拟机器」 (p.2) |
| 物理资源 | physical resource | CPU, 内存, 磁盘 (p.2) |
| 系统调用 | system call | OS 导出的 API, 典型有几百个 (p.2) |
| 标准库 | standard library | 因为 OS 提供这些调用, 有时这样称呼 OS (p.2) |
| 资源管理器 | resource manager | OS 的另一身份: 管理 CPU/内存/磁盘 (p.2) |
| 机制 | mechanism | 实现某项功能所需的低级方法或协议, 回答 **how** (p.2, §2.5) |
| 策略 | policy | OS 内部做某类决策的算法, 回答 **which** (p.2) |
| 冯·诺依曼模型 | von Neumann model | 取指-译码-执行的顺序模型 (p.1) |
| 取指 / 译码 / 执行 | fetch / decode / execute | 处理器每周期三步 (p.1) |
| 物理内存 | physical memory | 一个字节数组, 读写都要地址 (p.5) |
| 地址空间 | address space | 进程私有的虚拟地址范围 (p.6) |
| 虚拟地址空间 | virtual address space | 同 address space (p.6) |
| 地址空间随机化 | address-space randomization (ASLR) | 让虚拟地址每次不同的安全特性; 演示需关闭 (p.6 脚注) |
| 进程标识符 | process identifier (PID) | 每运行进程唯一的编号 (p.5) |
| 并发 | concurrency | 同一程序内同时做很多事引出的一类问题 (p.7) |
| 多线程 | multi-threaded | 多个线程共享同一内存空间 (p.7) |
| 原子地 | atomically | 全部一次完成, 中间不被插入 (p.9) |
| 原语 | primitive | OS 提供的基本操作 (如加锁) (p.9) |
| 持久化 | persistence | 让数据在断电/崩溃后仍存在 (p.9) |
| 易失 | volatile | 断电即失 (DRAM) (p.9) |
| 文件系统 | file system | OS 中管理磁盘, 可靠高效存文件的部分 (p.9) |
| 硬盘 / 固态盘 | hard disk drive (HDD) / solid-state drive (SSD) | 持久存储的硬件形态 (p.9) |
| 输入/输出 | input/output (I/O) | 与设备打交道 (p.9) |
| 文件描述符 | file descriptor (fd) | `open` 返回的整数句柄 (p.10) |
| 设备驱动 | device driver | OS 里懂具体设备接口的代码 (p.10) |
| 延迟写 | delayed write | 先攒着再成批写, 换性能 (p.10) |
| 日志 / 写时复制 | journaling / copy-on-write (COW) | 应对写盘途中崩溃的写协议 (p.11) |
| 抽象 | abstraction | 把复杂藏起来, 让系统易用 (p.11) |
| 开销 | overhead | 额外的时间 (指令) 与空间 (内存/磁盘) (p.12) |
| 保护 | protection | 应用之间, 应用与 OS 之间互不伤害 (p.12) |
| 隔离 | isolation | 保护的核心原则, 把进程隔开 (p.12) |
| 可靠性 | reliability | OS 不倒; 它倒则全倒 (p.12) |
| 批处理 | batch processing | 作业成批交给操作员跑 (p.13) |
| 用户态 / 内核态 | user mode / kernel mode | 受限模式 / 特权模式 (p.13) |
| 陷入 | trap | 升特权并跳进内核的硬件指令 (p.13) |
| 陷阱处理程序 | trap handler | OS 预设的入口 (p.13) |
| 返回自陷入 | return-from-trap | 降特权并回到用户程序的硬件指令 (p.13) |
| 过程调用 | procedure call | 不升特权的普通函数调用 (p.13) |
| 多道程序 | multiprogramming | 内存装多个作业并快速切换 (p.14) |
| 中断 | interrupt | 外部事件打断当前执行 (p.14) |
| 利用率 | utilization | CPU 忙碌的比例 (p.14) |
| 小型机 | minicomputer | PDP 那一代 (p.14) |
| 管道 | pipe | 把一程序输出接到另一程序输入 (p.15) |
| 协作式调度 | cooperative scheduling | 靠进程自愿让出 CPU (p.16) |
| 仿真 | simulation | 用程序近似真实系统行为 (p.19) |
| 测量 | measurement | 在真机上量化性能的作业类型 (p.19) |

---

## 11. 自测

1. **程序与进程**: 「程序是死的东西」这句话在 §2.1 的 `cpu.c` 里怎么体现? (答: 源码躺在盘上不动; 跑起来的是进程, 才有 PID 与每秒一次的输出.)
2. **机制 vs 策略**: (a) 让 CPU 能在进程间切换的是什么? (b) 决定下一个跑谁的是什么? (答: (a) context switch, mechanism; (b) 调度策略, policy.)
3. **交错 vs 并行**: 四个 `./cpu` 在单核上输出交错, 是否说明有四颗核? (答: 否; 时间片轮转即可产生交错; 用 `nproc` 或 `top` 可验证核数.)
4. **同一 VA**: 两份 `mem` 都打印 `0x200000`, 是否说明它们共享一个变量? (答: 否; 各自的地址空间把同一 VA 映射到不同物理帧, 见命题 2.3.)
5. **丢更新**: 若把 `counter++` 换成 `counter = counter + 1` 并加 `volatile`, 结果会变对吗? (答: 不会; `volatile` 只阻止优化掉访存, 不保证三条指令原子.)
6. **期望值**: `./threads N` 的终值范围? 上界何时达到? (答: $[N, 2N]$; 只有两线程的自增从不重叠时才达到 $2N$.)
7. **持久化接口**: `io.c` 里三次系统调用分别做什么? 哪个返回值可用来判断「是否真的写了 12 字节」? (答: 建/开文件, 写, 关; `write` 的返回值.)
8. **为什么不做私有虚拟盘**: 用一句话说明 OS 为何给 CPU/内存造私有抽象, 却不给磁盘造. (答: 进程之间不需要看见彼此的寄存器与内存, 但用户确实要共享文件.)
9. **设计目标**: 说出四个主要目标并各配一个例子. (答: 抽象 — 文件; 低开销 — 少切换; 保护/隔离 — 用户态; 可靠性 — 崩溃后能恢复.)
10. **历史因果**: 为什么「协作式调度 + 死循环」会逼你重启? 后来靠什么机制解决? (答: 进程不让出 CPU, OS 就没机会运行; 靠 timer interrupt 强制抢占, 见 Ch.6.)

---

## 12. 与课堂 `Lec03 introduction` 对照

| OSTEP Ch.2 | 课堂 slides |
|---|---|
| 虚拟化 CPU / 内存 + 四个示例程序 | 「OS 要回答的问题」与进程/内存管理职责 |
| 并发 + `counter++` 非原子 | 并发与 **同步 (synchronization)** 原语的职责 |
| 持久化 + 文件系统 + journaling | 文件管理 (file management) 职责 |
| 设计目标 (抽象, 性能, 保护, 可靠) | Goals of OS |
| syscall / user·kernel mode 的历史叙事 | 同主题的机制页 (更细的实现) |
| 三大主题 (虚拟化/并发/持久化) | OS 架构 (architecture) 分类 (monolithic, microkernel 等) 更细 |

**阅读顺序建议**: 先读本章建立「三个主题 + 机制/策略」的框架, 再读 Ch.4 (进程抽象) 与 Ch.5 (`fork`/`exec`), 然后 Ch.6 (LDE) 把「怎么高效又可控地切换」补上. 本章的四个程序不必背, 但要能说清每个程序**演示了哪个主题**, 以及**现象背后的机制叫什么**.
