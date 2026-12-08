# OSTEP Ch.5 — Interlude: Process API: 进程 API

- **来源**: `Lec/Lec04 process abstraction/OSTEP 5 process api.pdf` (15 页; 原书 `cpu-api.pdf`)
- **课程**: COMP3230B Principles of Operating Systems (HKU); 与 Ch.4 同属 `Lec/Lec04 process abstraction` 的必读 (OSTEP 编号与 `Lec` 编号互不共享)
- **原书**: OSTEP Ch.5, v1.10, §5.1–§5.7 (+ References / Homework (Simulation) / Homework (Code))
- **在线**: http://pages.cs.wisc.edu/~remzi/OSTEP/cpu-api.pdf
- **必读范围**: 全书 (15 页). §5.1–§5.4 的四个程序 (Figure 5.1–5.4) **必须逐行看懂**; §5.5 的信号与用户概念配合课堂 slides; Homework (Code) 的 8 题是 Lab / PA 的预热.
- **本章 Figure**: 5.1 `p1.c`, 5.2 `p2.c`, 5.3 `p3.c`, 5.4 `p4.c` — **四个完整程序全部原文入库**, 并给运行输出与逐行解析
- **本章教材代码**: 4 个完整 `.c` (Figure 5.1–5.4) **原文入库**, 只加简体中文行内注释; 另附 2 段 Homework (Code) 的完整参考程序 (§10)

> 一句话: UNIX 用**一对**系统调用造进程: **`fork()`** 复制出几乎一模一样的子进程, **`exec()`** 把当前进程的映像整个换掉; 再加 **`wait()`** 让父进程等子进程结束. 这对组合怪, 但它是 shell 能做 **重定向 (redirection)** 与 **管道 (pipe)** 的原因 — 因为在 `fork` 之后, `exec` 之前, shell 可以自由修改子进程的环境. **Final 必记**: `fork` 后父子的**变量值独立**, 但打印出的**虚拟地址可以相同**.

---

## 0. 一页速览

| 位置 | 主题 | 关键结论 |
|---|---|---|
| p.1 | Aside: Interludes | 插曲讲实践, 尤其 OS API 怎么用; 本章: `fork()` + `exec()` + `wait()` |
| p.1 | Crux | OS 该给进程创建与控制提供什么接口? 要强功能, 易用, 高性能 |
| p.1–3 | §5.1 `fork()` | 子进程是调用进程的**几乎完整副本**; 父得子 PID, 子得 0; 输出次序**不确定** (由调度器决定) |
| p.3–4 | §5.2 `wait()` | 父阻塞到子结束; 加上它后输出**确定**; `wait()` 返回结束的子 PID (本例) |
| p.5–6 | §5.3 `exec()` | **不**创建新进程; 用新可执行文件替换代码段/静态数据, 堆栈重新初始化; **成功则不返回** |
| p.6 | TIP Lampson's Law | "Get it right." 抽象与简单不能替代正确; `fork`+`exec` 是「做对了」的设计 |
| p.6–8 | §5.4 为什么这样设计 | shell 在 `fork` 与 `exec` 之间改 fd ⇒ `>` 重定向; `pipe()` ⇒ 管道 (shell 里写作一条竖线); fd 跨 `exec` 保持打开 |
| p.8–10 | §5.5 控制与用户 | `kill()` 发 **信号 (signal)**; Ctrl-c = `SIGINT`, Ctrl-z = `SIGTSTP`; `signal()` 捕获; 用户只能控自己的进程; **超级用户 (superuser/root)** 例外 |
| p.9 | Aside: RTFM | 读 man pages 是系统程序员的必修课 |
| p.9–10 | §5.6 工具 | `ps`, `top`, `kill` / `killall`, CPU 表 |
| p.10–11 | §5.7 小结 | 只是皮毛; 详见 Stevens & Rago [SR05]; 反面观点: `spawn()` [B+19] |
| p.13–15 | Homework | 仿真 `fork.py` (进程树) + 8 道真实编码题 |

---

## 1. 本章在回答什么 (crux)

### 1.1 Aside: 什么是 Interlude (p.1)

**插曲 (interlude)** 会覆盖系统里更偏实践的内容, 尤其聚焦 OS API 以及怎么用它们. 如果你不喜欢实践的东西, 可以跳过这些插曲. **但你该喜欢实践的东西**, 因为它们在真实生活里普遍有用; 比如公司通常不会因为你的「非实践技能」而雇你.

本章讨论 UNIX 系统里的进程创建. UNIX 呈现了造新进程最耐人寻味的方式之一: 一对系统调用 **`fork()`** 与 **`exec()`**. 第三个例程 **`wait()`** 可被想等自己创建的进程结束的进程使用.

> **CRUX: HOW TO CREATE AND CONTROL PROCESSES (如何创建与控制进程)**
> OS 该为进程创建与控制呈现什么接口? 这些接口该如何设计, 才能既功能强大, 又易用, 又高性能?

### 1.2 为什么 `fork` 被称为「最怪的例程」(p.1)

书中原文的警告: `fork()` 系统调用用来创建新进程 [C63], 但先给你打个预防针 — 它肯定是你这辈子调用过的最奇怪的例程.

> **原文脚注 1 (玩笑)**: 好吧, 我们承认不能确定这一点; 谁知道你背着人时都调些什么例程? 但无论你的调用模式多古怪, `fork()` 都相当怪.

要理解「怪」在哪, 只需看三件事:

1. **它返回两次** (父一次, 子一次), 而且两次返回值**不同**;
2. **子进程不从 `main` 开始**, 而是「仿佛自己刚调完 `fork`」;
3. **它把调用者整个复制一份**, 包括地址空间, 寄存器, PC.

---

## 2. §5.1 `fork()` 系统调用 (p.1–3)

### 2.1 Figure 5.1 `p1.c` 原文

```c
// p1.c -- Figure 5.1: Calling fork()
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>       // fork(), getpid()

int main(int argc, char *argv[]) {
    printf("hello (pid:%d)\n", (int) getpid());   // fork 之前: 只有父进程会执行这一行
    int rc = fork();                              // ★ 创建子进程; 父子都从这里「返回」
    if (rc < 0) {                                 // fork 失败
        fprintf(stderr, "fork failed\n");
        exit(1);                                  // 返回非 0
    } else if (rc == 0) {                         // 子进程 (新进程)
        printf("child (pid:%d)\n", (int) getpid());   // 子进程里 getpid() 得到自己的 PID
    } else {                                      // 父进程走这条路 (main)
        printf("parent of %d (pid:%d)\n",
               rc, (int) getpid());               // rc 就是子进程的 PID
    }
    return 0;
}
```

**入口参数 / 返回值 / 关键点**

| 项 | 说明 |
|---|---|
| 入口 | 本章 figure 的 `main` **不使用** `argv`; 直接跑 `./p1` 即可 |
| `getpid()` | 取本进程的 **进程标识符 (process identifier, PID)** |
| `fork()` 返回 (父) | **子进程的 PID** ($>0$) |
| `fork()` 返回 (子) | **$0$** |
| `fork()` 返回 (失败) | 负数 (`<0`), 此时没有子进程被创建 |
| 返回值 (程序) | `0`; 父子各自 `return 0` 退出 |
| 与 crux 的对应 | 「创建进程」这件事的最小接口, 也是「返回值区分父子」这一设计的样板 |

### 2.2 运行输出 (p.2)

```text
prompt> ./p1
hello (pid:29146)
parent of 29147 (pid:29146)
child (pid:29147)
prompt>
```

详细理解:

1. 进程刚开始跑时, 打印一条 hello 消息, 里面含它的 PID (也叫 **进程标识符**). 该进程 PID 为 29146. 在 UNIX 系统里, 若你想对某进程做点什么 (例如让它停止运行), PID 就是它的**名字**.
2. 然后是有意思的部分: 进程调用 `fork()` 系统调用, 这是 OS 提供的造新进程的办法. **怪的地方**: 被创建出来的进程是调用进程的 **(几乎) 完全副本 (an (almost) exact copy)**.
3. 这意味着在 OS 看来, 现在像有两个 `p1` 的副本在跑, 且两者都即将从 `fork()` 系统调用返回.
4. 新创建的进程 (**子进程 (child)**, 相对地, 创建它的叫 **父进程 (parent)**) **并不从 `main()` 开始跑** — 你可能以为会这样, 但注意 "hello" 只打印了**一次**; 它只是「仿佛自己调用了 `fork()`」那样降生.

**另一个输出次序 (p.3)**

```text
prompt> ./p1
hello (pid:29146)
child (pid:29147)
parent of 29147 (pid:29146)
prompt>
```

同一个程序, 这一跑是子进程先打印. 可见输出**不确定**.

### 2.3 返回值为什么这样设计 (p.3)

你可能已注意到: 子进程**不是**完全一样的副本. 具体说, 虽然它现在有自己的地址空间副本 (即私有内存), 自己的寄存器, 自己的 PC 等, 但它返回给 `fork()` 调用者的**值不同**:

- **父进程**收到新创建子进程的 **PID**;
- **子进程**收到 **$0$**.

这种区分很有用, 因为这样就可以简单地写代码分别处理两种情况 (如上例的 `if/else`).

> **命题 5.1 (`fork` 返回值三分法) (自拟) — three-way fork return**
> **假设**: `fork()` 调用成功; 父子各自从 `fork()` 返回处继续执行同一段代码.
> **结论**: 子进程中 `fork()` 返回 $0$; 父进程中返回**子进程 PID** ($>0$); 调用失败返回 $-1$ 且不创建子进程. 因此 `if (rc == 0)` **只有子进程**进入, `else` 分支**只有父进程**进入.
> **证明**: `fork` 之后系统里有两个进程在执行同一个程序计数器位置之后的指令, 若二者拿到同一个返回值, 程序就无法区分「我是父」还是「我是子」, 也就无法让子进程去 `exec` 而父进程去 `wait` — 整个 shell 模型无法成立. 于是实现必须给二者不同返回值. 取值选择上, 子进程返回 $0$ 是最省事的: 父进程本来就需要子进程的 PID (用来 `wait`/`kill`), 而子进程不需要知道父的 PID (需要时另有 `getppid()`), 所以把「有用的那个值」给父, 把「哨兵值 $0$」给子. 失败时没有子进程, 只能用一个不可能出现的 PID 值 $-1$ 表示. $\blacksquare$

### 2.4 非确定性 (p.3–4)

`p1.c` 的输出**不确定 (non-deterministic)**. 子进程被创建后, 系统里有两个我们关心的活动进程: 父与子. 假设 (为简化) 我们跑在单 CPU 系统上, 那么此刻**要么**子进程跑, **要么**父进程跑. 在我们的例子里父先跑了, 于是先打印它的消息; 其他情况下可能相反.

**谁先跑由 CPU 调度器 (CPU scheduler) 决定** — 这是很快要详细讨论的话题. 因为调度器很复杂, 我们通常无法对「它会选谁」做强假设, 也就无法对「哪个进程先跑」做强假设.

这种非确定性会引出一些有趣的问题, 尤其在多线程程序里; 本书第二部分学并发时会看到更多非确定性.

> **命题 5.2 (`fork` 的进程计数) (自拟) — fork counting**
> **假设**: 从单个进程开始, 顺序执行 $n$ 次**都成功**且**不被任何条件过滤**的 `fork()`; 每个进程都把它所在的那条语句执行到底 (忽略进程提前 `exit` 的情况).
> **结论**: 结束时系统里共有 $2^{n}$ 个进程; 若每个进程都在该语句后打印一个标记, 该标记共打印 $2^{n}$ 次.
> **证明**: 对 $n$ 归纳. $n=0$ 时 $2^0=1$ 个进程, 成立. 设执行完前 $n-1$ 次后有 $2^{n-1}$ 个进程; 第 $n$ 次 `fork` 由这 $2^{n-1}$ 个进程**各自**执行一次, 每次一分为二, 故进程数变为 $2 \cdot 2^{n-1} = 2^{n}$. $\blacksquare$
> **推论 (有过滤时)**: 若某次 `fork` 写在 `if (rc == 0)` 之类的分支里, 只有进入该分支的进程才翻倍. 通法: **先画进程树, 再数落在同一语句上的进程数**, 不要盲目套 $2^n$. (这与 cheatsheet 里 `fork` 计数题的接口一致.)

---

## 3. §5.2 `wait()` 系统调用 (p.3–4)

到此我们没做多少事: 只是造了个子进程, 它打印一条消息然后退出. 有时, 父进程等子进程把它在做的事做完是相当有用的. 这个任务由 **`wait()`** 系统调用完成 (或它更完整的兄弟 **`waitpid()`**).

### 3.1 Figure 5.2 `p2.c` 原文

```c
// p2.c -- Figure 5.2: Calling fork() And wait()
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/wait.h>     // wait()

int main(int argc, char *argv[]) {
    printf("hello (pid:%d)\n", (int) getpid());
    int rc = fork();
    if (rc < 0) {                        // fork failed; exit
        fprintf(stderr, "fork failed\n");
        exit(1);
    } else if (rc == 0) {                // child (new process)
        printf("child (pid:%d)\n", (int) getpid());
    } else {                             // parent goes down this path
        int rc_wait = wait(NULL);        // ★ 阻塞, 直到某个子进程结束
        printf("parent of %d (rc_wait:%d) (pid:%d)\n",
               rc, rc_wait, (int) getpid());   // rc_wait 是结束的子 PID
    }
    return 0;
}
```

**入口参数 / 返回值 / 关键点**

| 项 | 说明 |
|---|---|
| `wait(NULL)` 参数 | `NULL` 表示**不关心**子进程的退出状态; 若给 `int *status`, 内核会把退出状态写进去 |
| `wait(NULL)` 返回值 | 结束的那个子进程的 **PID**; 没有子进程可等时返回 $-1$ |
| `rc_wait` 与 `rc` | 本例二者相等 (都是那个子进程的 PID); 多子进程时可能不等 |
| 谁会执行到 | 只有父进程 (因为写在 `else` 里) |
| 与 crux 的对应 | 「等待」能力 (Ch.4 API 五类之一) 的具体形态; 也是消除 non-determinism 的最简单手段 |

### 3.2 运行输出 (p.4)

```text
prompt> ./p2
hello (pid:29266)
child (pid:29267)
parent of 29267 (rc_wait:29267) (pid:29266)
prompt>
```

在这个例子里, 父进程调用 `wait()` 来 **阻塞 (block, 即延迟自己的执行)** 直到子进程跑完. 子进程完成后, 父进程被 **解除阻塞 (unblocked)**, `wait()` 在父进程中返回.

### 3.3 为什么加了 `wait` 输出就确定了 (p.4)

书在这里故意留了个思考题: 「加一个 `wait()` 调用使上面的输出确定. 你能看出为什么吗? 去吧, 想想.」然后原文插一句 "(waiting for you to think .... and done)".

**答案**:

1. 子进程可能**先**跑, 和之前一样, 于是先于父打印;
2. 但如果父进程**恰好先**跑, 它会立刻调 `wait()`; 这个系统调用**不会返回**, 直到子进程跑完并退出.

因此即使父先跑, 它也会礼貌地等子进程跑完, 然后 `wait()` 返回, 然后父才打印自己的消息.

> **命题 5.3 (`wait` 使子先打印) (自拟) — why wait makes ordering deterministic**
> **假设**: 父进程在 `fork` 之后立刻调用 `wait()` (不是先跑别的一大段), 且子进程会终止, `wait()` 返回前子进程已退出.
> **结论**: 子进程的打印**必然**先于父进程的打印.
> **证明**: 分两种情形. ① 子先被调度: 它打印, 然后退出, 父之后才打印. ② 父先被调度: 父执行到 `wait()`, 按 `wait` 的语义, 它在子进程退出前不返回, 因此父的打印被推迟到子退出之后. 两种情形下子打印都更早, 故次序确定. $\blacksquare$
> **注意 (原文脚注 2)**: `wait()` 在子进程退出**之前**返回的情形存在少数几个; 详情照例读 man page. 作者提醒: 要对本书中任何绝对且无保留的陈述保持警惕, 例如 "子进程总会先打印" 或 "UNIX 是世界上最好的东西, 比冰淇淋还好".

---

## 4. §5.3 `exec()` 系统调用 (p.5–6)

进程创建 API 最后且重要的一块是 **`exec()`** 系统调用. 当你想跑一个**与调用程序不同**的程序时, 它就有用. 例如 `p2.c` 里 `fork()` 只在你想继续跑同一程序的副本时有用; 但你常常想跑另一个程序 — `exec()` 干的就是这个.

### 4.1 Figure 5.3 `p3.c` 原文

```c
// p3.c -- Figure 5.3: Calling fork(), wait(), And exec()
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <string.h>       // strdup()
#include <sys/wait.h>

int main(int argc, char *argv[]) {
    printf("hello (pid:%d)\n", (int) getpid());
    int rc = fork();
    if (rc < 0) {                            // fork failed; exit
        fprintf(stderr, "fork failed\n");
        exit(1);
    } else if (rc == 0) {                    // child (new process)
        printf("child (pid:%d)\n", (int) getpid());
        char *myargs[3];
        myargs[0] = strdup("wc");            // program: "wc"        argv[0] = 程序名
        myargs[1] = strdup("p3.c");          // arg: input file      argv[1] = 输入文件
        myargs[2] = NULL;                    // mark end of array   argv 必须以 NULL 结尾
        execvp(myargs[0], myargs);           // runs word count     成功则不返回
        printf("this shouldn't print out");  // 只有 exec 失败才会执行到这里
    } else {                                 // parent goes down this path
        int rc_wait = wait(NULL);
        printf("parent of %d (rc_wait:%d) (pid:%d)\n",
               rc, rc_wait, (int) getpid());
    }
    return 0;
}
```

**入口参数 / 返回值 / 关键点**

| 项 | 说明 |
|---|---|
| `myargs` | `char *[]`, **以 `NULL` 结尾**; `myargs[0]` 按约定是**程序名** (会被新程序当成 `argv[0]`) |
| `strdup` | 复制字符串到堆上 (因为字符串字面量是只读的, 而 `exec` 家族的签名是 `char *const argv[]`) |
| `execvp(file, argv)` | `v` = 参数用**数组 (vector)** 传; `p` = 用 **`PATH` 环境变量**去找可执行文件 (所以不必写 `/usr/bin/wc`) |
| `execvp` 返回 | **成功不返回**; 失败返回 $-1$ 并置 `errno` |
| 返回值 (程序) | 父进程 `0`; 子进程已被 `wc` 取代, 最终由 `wc` 的退出码决定 |
| 与 crux 的对应 | 「跑另一个程序」的接口; 与 `fork` 拆开是 shell 能改环境的前提 (§5.4) |

### 4.2 运行输出 (p.5)

```text
prompt> ./p3
hello (pid:29383)
child (pid:29384)
29
107
1030 p3.c
parent of 29384 (rc_wait:29384) (pid:29383)
prompt>
```

子进程调用 `execvp()` 去跑程序 `wc` (word count, 词数统计程序). 事实上它在源文件 `p3.c` 上跑 `wc`, 于是告诉我们该文件有多少 **行, 词, 字节**: 29 行, 107 个词, 1030 字节.

### 4.3 `exec` 的语义 (p.5–6)

`fork()` 怪; 它的同伙 `exec()` 也不那么正常. 它做的事: 给定一个可执行文件的名字 (如 `wc`) 与一些参数 (如 `p3.c`), 它**从该可执行文件装载代码 (与静态数据)**, 并用它**覆盖当前的代码段 (code segment) 与当前静态数据**; 程序的堆, 栈以及内存空间的其他部分被**重新初始化**. 然后 OS 就直接跑那个程序, 把参数作为该进程的 `argv` 传进去.

因此:

- 它**不创建新进程**; 相反, 它把**当前正在运行的程序** (原来是 `p3`) **变换 (transforms)** 成另一个正在运行的程序 (`wc`);
- 子进程里 `exec()` 之后, 几乎就像 `p3.c` 从未跑过;
- **一次成功的 `exec()` 调用永不返回**.

> **命题 5.4 (`exec` 成功则不返回) (自拟) — exec replaces the image**
> **假设**: `execvp`/`exec…` 调用**成功** (能找到并装载新程序).
> **结论**: 调用点**之后**的语句不再执行; 原进程的代码段, 静态数据被新程序覆盖, 堆与栈重新初始化; **PID 不变**, 但程序变了.
> **证明**: `exec` 的语义是把新映像装进**当前进程**的地址空间, 并令 PC 指向新程序入口. 调用点之后的指令属于旧映像的代码段, 已被覆盖; 即使 PC 想回去也找不到那条指令. 因此控制流不可能再回到调用点之后. 又因为进程控制块 (PCB) 没有被销毁, PID 与父进程关系保持不变, 所以「变换」而非「新建」. 反过来, 若 `exec` **失败** (返回 $-1$), 映像未换, 后续语句继续执行 — 这正是「1X 1Y 还是 1X 2Y」类题的分水岭. $\blacksquare$

> **TIP: GETTING IT RIGHT (LAMPSON'S LAW) (做对)**
> 正如 Lampson 在他备受推崇的 *Hints for Computer Systems Design* [L83] 中所说: "Get it right. Neither abstraction nor simplicity is a substitute for getting it right." 有时你就是得做对的事, 而一旦做对, 它比别的选择好得多. 设计进程创建 API 有很多办法; 但 `fork()` 与 `exec()` 的组合既简单又极其强大. 这里 UNIX 的设计者就是**做对了**. 又因为 Lampson 经常「做对」, 我们以他的名字命名这条定律.

### 4.4 `exec` 的六个变体 (p.4 脚注 3)

在 Linux 上, `exec()` 有六个变体: `execl()`, `execlp()`, `execle()`, `execv()`, `execvp()`, `execvpe()`.

| 后缀字母 | 含义 |
|---|---|
| `l` (list) | 参数**逐个列出**: `execl("/bin/ls", "ls", "-l", NULL)` |
| `v` (vector) | 参数放在**数组**里: `execv(path, argv)` |
| `p` (path) | 用 **`PATH`** 搜索可执行文件, 不必给全路径 |
| `e` (environment) | 显式传 **环境变量数组** `envp` |

**为什么这么多变体**: 只是「参数怎么给」与「要不要搜 `PATH`/传 `envp`」的排列组合, 底层都是同一个系统调用. 记住 `execvp` (数组 + 搜 PATH) 与 `execl` (列表) 两个最常用的即可.

---

## 5. §5.4 为什么? 接口的动机 (p.6–8)

### 5.1 一个大问题: 为什么把简单的事弄这么怪 (p.6)

你可能会问一个大问题: 创建一个新进程本该是简单的动作, 为什么我们要为它造这么怪的接口?

答案: **`fork()` 与 `exec()` 的分离 (separation) 对构建 UNIX shell 至关重要**, 因为它让 shell 能在调用 `fork()` **之后**、调用 `exec()` **之前**跑代码; 这段代码可以**改变即将运行程序的环境 (environment)**, 于是各种有趣功能就能轻松实现.

### 5.2 shell 只是用户程序 (p.6)

**shell** 只是一个用户程序 (还有很多 shell: tcsh, bash, zsh 等等). 它给你显示一个 **提示符 (prompt)**, 然后等你往里敲东西. 你敲一条命令 (即一个可执行程序的名字加任意参数); 多数情况下 shell 随后会:

```text
① 找出该可执行文件在文件系统里的位置
② 调 fork() 造一个子进程来跑这条命令
③ 调某个 exec() 变体去跑这条命令
④ 调 wait() 等这条命令完成
⑤ 子进程结束后, shell 从 wait() 返回, 再次打印提示符, 准备下一条命令
```

**ASIDE 里的一条实话 (原文脚注 4)**: shell 有很多种; tcsh, bash, zsh 只是其中几个. 你该挑一个, 读它的 man page, 多学一点; 所有 UNIX 专家都这么干.

### 5.3 重定向: `>` 是怎么实现的 (p.6–8)

`fork()` 与 `exec()` 的分离让 shell 能相当容易地做一整套有用的事. 例如:

```text
prompt> wc p3.c > newfile.txt
```

上例中 `wc` 的输出被 **重定向 (redirected)** 进输出文件 `newfile.txt` (`>` 号就是表示重定向的方式).

shell 完成这件事的方式很简单: 子进程被创建后, 在调用 `exec()` 之前, shell (具体说, 是在子进程里执行的那段代码) **关闭标准输出**, 并**打开文件 `newfile.txt`**. 这样, 即将运行的 `wc` 的任何输出都发往该文件而不是屏幕.

**为什么这样就行**: 因为 **打开的文件描述符在 `exec()` 调用之后仍保持打开** (open file descriptors are kept open across the `exec()` call), 这使上述行为成为可能 [SR05].

> **命题 5.5 (重定向依赖「最小空闲 fd」规则) (自拟) — redirection needs lowest-free-fd**
> **假设**: 子进程在 `exec` 之前先 `close(STDOUT_FILENO)` (= 关掉 fd 1), 然后 `open("./p4.output", O_CREAT|O_WRONLY|O_TRUNC, S_IRWXU)`; UNIX 的 `open` 返回**当前最小的空闲** fd.
> **结论**: 新打开的 `p4.output` 恰好拿到 fd **1**; 之后子进程 (以及 `exec` 后的 `wc`) 对「标准输出」的任何写都进文件, 不进终端.
> **证明**: 关闭 fd 1 使下标 1 变为空闲; 此刻 fd 0 (stdin) 与 fd 2 (stderr) 仍被占用, 故最小空闲下标就是 1; 由「最小空闲」规则, `open` 返回 1. `printf`/`wc` 都按约定写 fd 1, 而 fd 1 现在指向该文件, 于是写被路由到文件. $\blacksquare$
> **推论**: 若子进程**先** `open` 再 `close(1)`, 则新文件可能拿到 fd 3, 而 fd 1 被关掉 — 重定向失效 (输出直接丢失或报错). 次序不能颠倒.

> **命题 5.6 (fd 跨 `exec` 保留; 偏移也保留) (自拟) — descriptors survive exec**
> **假设**: `open` 得到的 fd 没有 `FD_CLOEXEC` 标志; 进程调用 `exec`.
> **结论**: 该 fd 在新程序里**仍然有效且指向同一打开文件表项**, 当前偏移也延续; 反之, 若设了 `FD_CLOEXEC`, `exec` 时该 fd 被自动关闭.
> **证明**: `exec` 只替换地址空间 (代码/数据/堆/栈) 与重新设置 PC 等, **不**销毁 PCB, 因而 PCB 里的 fd 数组 (`ofile[]`) 不变; fd 数组的每项指向系统级打开文件表项, 表项里的**当前偏移 (current offset)** 也随之保留. `FD_CLOEXEC` 是内核对「exec 时关闭」这一需求的显式实现, 因此在设了它时行为相反. $\blacksquare$
> **用途**: shell 的 `>`, `<`, `2>&1`, 以及 `pipe()` 全部依赖这条; 也是 Lab 里「重定向」题的理论依据.

### 5.4 Figure 5.4 `p4.c` 原文

```c
// p4.c -- Figure 5.4: All Of The Above With Redirection
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <string.h>
#include <fcntl.h>        // open(), O_CREAT / O_WRONLY / O_TRUNC
#include <sys/stat.h>     // S_IRWXU
#include <sys/wait.h>

int main(int argc, char *argv[]) {
    int rc = fork();
    if (rc < 0) {                              // fork failed
        fprintf(stderr, "fork failed\n");
        exit(1);
    } else if (rc == 0) {                      // child: redirect standard output to a file
        close(STDOUT_FILENO);                  // ① 关掉 fd 1
        open("./p4.output", O_CREAT|O_WRONLY|O_TRUNC,
             S_IRWXU);                         // ② 新文件占回 fd 1 (最小空闲)
        // now exec "wc"...
        char *myargs[3];
        myargs[0] = strdup("wc");              // program: wc
        myargs[1] = strdup("p4.c");            // arg: file to count
        myargs[2] = NULL;                      // mark end of array
        execvp(myargs[0], myargs);             // runs word count
    } else {                                   // parent goes down this path (main)
        int rc_wait = wait(NULL);              // 等子进程 (wc) 结束
    }
    return 0;
}
```

**入口参数 / 返回值 / 关键点**

| 项 | 说明 |
|---|---|
| `close(STDOUT_FILENO)` | 关 fd 1; `STDOUT_FILENO` 就是 $1$ |
| `open(...)` 返回值 | 被**丢弃**, 这是原书的写法; 实战应 `assert` 或检查它是否等于 1 |
| `S_IRWXU` | 属主可读, 写, 执行 (`0700`) |
| 子进程输出 | 被写进 `./p4.output`, 屏幕上看不到 |
| 父进程 | 只 `wait`; `rc_wait` 未使用, 打开 `-Wall` 会有 unused 警告 (原书如此) |
| 与 crux 的对应 | 「分离 `fork` 与 `exec`」带来的第一个实际能力: 重定向 |

运行结果 (p.7):

```text
prompt> ./p4
prompt> cat p4.output
32
109
846 p4.c
prompt>
```

**输出里至少有两件有趣的小事**:

1. 跑 `p4` 时看起来**什么也没发生**; shell 只是打印提示符, 立刻准备好接受下一条命令. 其实不然: `p4` 确实调了 `fork()` 造出新子进程, 然后通过 `execvp()` 跑了 `wc`. 你在屏幕上看不到任何输出, 因为它被重定向到文件 `p4.output` 了.
2. 当你 `cat` 那个输出文件, 会发现跑 `wc` 的预期输出都在那里.

### 5.5 管道 (pipes) (p.7)

UNIX **管道 (pipes)** 用类似方式实现, 只是用 **`pipe()`** 系统调用. 这时:

- 一个进程的输出被接到一个**内核内的管道 (即队列)**;
- 另一个进程的输入被接到**同一个管道**;
- 于是前者的输出无缝地成为后者的输入, 长而有用的命令链就能串起来.

简单例子: 找文件里某个词, 再数它出现多少次; 用管道与 `grep`, `wc` 很容易 — 在命令提示符敲

```text
prompt> grep -o foo file | wc -l
```

然后惊叹结果即可.

**与 `fork`/`exec` 分离的关系**: shell 对管道里的**每个**命令 `fork` 一次, 在每个子进程里 `dup2` 好管道的读/写端, 再 `exec`; 因为 fd 跨 `exec` 保留 (命题 5.6), 新程序根本不知道自己的输入输出被接了管道 — **不必改 `grep` 或 `wc` 的源码**.

### 5.6 本章只画了轮廓 (p.7)

我们只在高层勾勒了进程 API; 关于这些调用还有很多细节要学, 要消化. 例如讲文件系统 (第三部分) 时会学到更多关于 **文件描述符** 的东西. 目前只需说: `fork()`/`exec()` 组合是创建与操纵进程的强大方式.

---

## 6. §5.5 进程控制与用户 (Process Control And Users) (p.8–10)

### 6.1 信号: `kill()` (p.8)

除 `fork()`, `exec()`, `wait()` 之外, UNIX 系统里还有很多与进程交互的接口. 例如 **`kill()`** 系统调用用来向进程发 **信号 (signals)**, 包括暂停, 死亡以及其他有用的命令.

为方便起见, 多数 UNIX shell 把某些按键组合配置成向当前运行的进程投递特定信号:

| 按键 | 信号 | 默认效果 |
|---|---|---|
| **Ctrl-c** | **`SIGINT`** (interrupt) | 打断; 通常终止进程 |
| **Ctrl-z** | **`SIGTSTP`** (stop) | 让进程在执行中途**暂停**; 之后可用命令 (如许多 shell 里的 **`fg`** 内建命令) 恢复它 |

整个信号子系统提供了丰富的基础设施, 把外部事件投递给进程, 包括在单个进程内接收与处理这些信号的方式, 以及向单个进程乃至整个 **进程组 (process group)** 发信号的方式.

要使用这种通信方式, 进程应使用 **`signal()`** 系统调用去「**捕获 (catch)**」各种信号; 这样做保证了当某个特定信号被投递给该进程时, 它会**暂停正常执行**, 转而跑一段响应此信号的特定代码. 详见 Stevens & Rago [SR05].

### 6.2 谁能给谁发信号 (p.9)

这自然引出一个问题: 谁能给一个进程发信号, 谁不能?

一般来说, 我们用的系统可以同时有多个使用者; 如果其中某人能任意发 `SIGINT` 这类信号 (去打断一个进程, 很可能终止它), 系统的**可用性与安全性**就会受损.

于是现代系统包含一个很强的 **用户 (user)** 概念:

1. 用户输入密码建立 **凭证 (credentials)** 后 **登录 (logs in)**, 从而获得对系统资源的访问权;
2. 用户随后可以启动一个或多个进程, 并对它们行使完全控制 (暂停它们, 杀掉它们等);
3. **用户一般只能控制自己的进程**;
4. OS 的工作是把资源 (如 CPU, 内存, 磁盘) 分配给每个用户 (及其进程), 以满足总体系统目标.

### 6.3 Aside: 超级用户 (root) (p.10)

系统一般需要一个能管理系统, 且不像多数用户那样受限的用户. 这样的用户应能杀掉任意进程 (例如它在滥用系统时), 即使那个进程不是该用户启动的; 这样的用户还应能运行 `shutdown` (顾名思义, 关掉系统) 这类强大命令.

在 UNIX 类系统里, 这些特殊能力被赋予 **超级用户 (superuser)**, 有时叫 **root**. 多数用户杀不了别人的进程, 但超级用户可以.

> 当 root 很像当蜘蛛侠: 能力越大, 责任越大 [QI15]. 因此为提高安全性 (并避免代价高昂的错误), 通常最好当普通用户; 如果你确实需要 root, 请小心行事, 因为计算世界的一切破坏力此刻都在你指尖.

> **ASIDE: RTFM — READ THE MAN PAGES (去读 man page)**
> 本书很多次在提到某个系统调用或库调用时, 会叫你去读 **手册页 (manual pages, man pages)**. man page 是 UNIX 系统上原本的文档形式; 要意识到它们被创造时还不存在「万维网」这东西.
>
> 花些时间读 man page 是系统程序员成长的关键一步; 那些页面里藏着大量有用的细节. 特别值得读的是你所用的 shell 的 man page (如 tcsh 或 bash), 以及你程序所调用的任何系统调用的 man page (以便看清有哪些返回值与错误条件).
>
> 最后, 读 man page 还能让你少丢脸. 当你问同事某个 `fork()` 的精妙之处, 他们可能只回一句: "RTFM." 这是同事在温和地敦促你 Read The Man pages; 那个 F 只是给这句话加点颜色...

---

## 7. §5.6 有用的工具 (Useful Tools) (p.9–10)

| 工具 | 用途 |
|---|---|
| **`ps`** | 看有哪些进程在跑; 读 man page 找有用的 flag (`ps aux`, `ps -ef`) |
| **`top`** | 显示系统里的进程以及它们吃掉多少 CPU 与其他资源. 有趣的是, 你跑它时, `top` 常常宣称自己才是最大的资源吃货; 也许它有点自大 |
| **`kill`** | 向进程发任意信号 (`kill -9 PID` 发 `SIGKILL`) |
| **`killall`** | 稍微用户友好一点的版本, 按名字杀. **小心使用**: 若不小心杀了窗口管理器, 你面前的计算机可能变得相当难用 |
| CPU 表 (CPU meter) | 快速一瞥系统负载; 作者在 Mac 工具栏上常驻 MenuMeters |

**总的原则**: 关于系统里正在发生什么, 信息越多越好.

---

## 8. §5.7 小结 (p.10–11)

我们介绍了 UNIX 进程创建相关的一些 API: `fork()`, `exec()`, `wait()`. 但我们只是**掠过表面**. 更多细节当然要读 Stevens 与 Rago [SR05], 尤其 Process Control, Process Relationships 与 Signals 三章; 其中智慧甚多.

虽然我们对 UNIX 进程 API 的热情依然强烈, 也该指出这种热情并不一致. 例如 Microsoft, Boston University 与 ETH 的系统研究者最近一篇论文详述了 `fork()` 的一些问题, 并主张改用其他更简单的进程创建 API, 例如 **`spawn()`** [B+19]. 去读它以及它引用的相关工作, 以理解这个不同的视角. 一般来说相信本书是好的, 但也要记住: 作者有观点, 而那些观点可能 (总是) 不像你以为的那样被广泛共享.

> **ASIDE: KEY PROCESS API TERMS (关键进程 API 术语)**
>
> - 每个进程有一个名字; 多数系统里那个名字是一个数, 叫 **进程号 (process ID, PID)**.
> - **`fork()`** 系统调用在 UNIX 系统里用来创建新进程. 创建者叫 **父进程 (parent)**; 新创建的进程叫 **子进程 (child)**. 正如真实生活里有时会发生的那样 [J16], 子进程是父进程几乎一模一样的副本.
> - **`wait()`** 系统调用让父进程等待其子进程完成执行.
> - **`exec()`** 系列系统调用让子进程摆脱与父进程的相似性, 去执行一个全新的程序.
> - UNIX **shell** 常用 `fork()`, `wait()`, `exec()` 来启动用户命令; `fork` 与 `exec` 的分离使 **输入/输出重定向**, **管道** 等功能成为可能, 且**不需要改动被运行的程序**.
> - 进程控制以 **信号 (signals)** 的形式提供, 信号可以让作业停止, 继续, 甚至终止.
> - 某个特定人能控制哪些进程, 被封装在 **用户 (user)** 概念里; OS 让多个用户进入系统, 并保证用户只能控制自己的进程.
> - **超级用户 (superuser)** 能控制所有进程 (还能做很多别的事); 出于安全原因, 这个角色应少用且慎用.

---

## 9. Homework (Simulation): `fork.py` (p.13)

这个仿真作业聚焦 **`fork.py`**, 一个简单的进程创建仿真器, 显示进程在单个「家族」树里如何关联. 运行细节见相关 README.

| # | 题目要点 | 推理提示 |
|---|---|---|
| 1 | `./fork.py -s 10`, 预测每步之后的进程树, 用 `-c` 核对; 换 seed 或 `-a` 加动作 | 每个 `fork` 让当前进程多一个子; 每个 `exit` 摘掉一个节点 |
| 2 | `-f` 控制 **fork 百分比** (0.1–0.9), 配 `-a 100` | `fork` 概率高 ⇒ 树宽而深 (接近满 $b$ 叉树); 低 ⇒ 大量 `exit`, 树窄 |
| 3 | `-t` 反向输出: 给树, 猜动作 | 树只记录父子关系, 丢掉**次序**与**时间**, 因此多解 |
| 4 | `./fork.py -A a+b,b+c,c+d,c+e,c-` 看 `c` 退出后它的孩子 | 子进程被 **孤儿 (orphan)**; UNIX 里被 `init`/`systemd` **收养 (reparent)**; `-R` 表现不同策略 |
| 5 | `-F` 只看最终树 | 练习从「一串动作」折叠成「一棵树」 |
| 6 | `-t -F` 由最终树反推动作 | 何时唯一确定? (单链时) 何时不唯一? (有并列兄弟时) |

> **与命题 5.2 的联系**: 第 1, 5 题本质上是在数「$2^{n}$ 会被哪些 `exit` 削掉」. 手算时先画树, 再在每个节点上标注「此刻还活着吗」, 比套公式可靠.

---

## 10. Homework (Code): 8 题与两段参考程序 (p.14–15)

> **ASIDE: CODING HOMEWORKS (编码作业)**
> 编码作业是一些小练习, 让你在真机上写代码, 以获得对一些基本 OS API 的体验. 毕竟你 (大概) 是个计算机科学家, 所以该喜欢写代码, 对吧? 如果不喜欢, 总还有 CS 理论, 但那相当难. 当然, 要真正成为专家, 你得花不止一点时间在机器上折腾; 找到每一个借口去写点代码, 看它怎么工作. 花这个时间, 成为你知道自己能成为的智者.

### 10.1 八题要点 (题面摘要 + 关键结论)

| # | 题面 | 要点 / 结论 |
|---|---|---|
| 1 | `fork` 前把变量 `x` 设为 100; 子进程里 `x` 是多少? 父子都改 `x` 会怎样? | 子进程看到 **100**; 二者改的是**各自的副本**, 互不影响 (命题 5.1 的推论). 见下面的参考程序 |
| 2 | `open` 一个文件后再 `fork`; 父子都能用那个 fd 吗? 同时写会怎样? | 能, fd 在 `fork` 后被**共享同一打开文件表项** ⇒ **共享当前偏移**, 并发写会交错甚至互相覆盖. 这与 Ch.39 的 `fork-seek.c` 是同一考点 |
| 3 | 子打 "hello", 父打 "goodbye"; **不用 `wait`** 也让子先打印 | 用 `pipe()` 或 `sleep` 都不算严格; 正解: 父 `read` 一个管道直到子写完 (即用 IPC 做同步), 或用 `SIGSTOP`/`SIGCONT` |
| 4 | `fork` 后试遍 `exec*` 跑 `/bin/ls`; 为何这么多变体? | 六个变体 = 「参数列表 vs 数组」×「搜不搜 `PATH`」×「传不传 `envp`」; 底层同一个系统调用 |
| 5 | 父用 `wait` 等子; `wait` 返回什么? 子里调 `wait` 会怎样? | 返回结束子进程的 PID; 子里调 `wait` 通常返回 $-1$ (它没有子进程), 即 `ECHILD` |
| 6 | 改用 `waitpid`, 何时更有用? | 需要**等特定某个子进程** (多子时)、要**非阻塞** (`WNOHANG`)、要拿 `status` 时 |
| 7 | 子 `close(STDOUT_FILENO)` 后再 `printf` | `printf` 的缓冲数据写不出去; 可能静默丢弃或返回错误 (`EBADF`), 取决于缓冲与实现 — 说明 stdout 只是 fd 1 |
| 8 | 两个子进程, 用 `pipe()` 把一方的 stdout 接到另一方 stdin | `pipe(fds)` → 两个 `fork` → 各 `dup2` 一端 → `exec`; 就是 shell 里的一条竖线 |

### 10.2 参考程序 A: 第 1 题的「值 vs 地址」

```c
// hw_fork_var.c -- Homework (Code) 第 1 题: 变量在父子间是否共享
// 编译: gcc -o hw_fork_var hw_fork_var.c -Wall
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/wait.h>

int main(void) {
    int x = 100;                       // 只有父进程执行到这里
    printf("before fork: x=%d &x=%p pid=%d\n", x, (void *)&x, (int)getpid());

    pid_t rc = fork();                 // 父子都从下面继续; 子进程拿到 x 的副本
    if (rc < 0) { perror("fork"); return 1; }

    if (rc == 0) {                     // 子进程
        x = x + 5;                     // 只改子进程自己那份副本
        printf("child : x=%d &x=%p pid=%d\n", x, (void *)&x, (int)getpid());
        exit(0);                       // 子进程结束; 不用 return, 以免冲掉父的缓冲
    }

    x = x - 5;                         // 父进程改自己那份
    wait(NULL);                        // 保证子先打印完, 输出整齐
    printf("parent: x=%d &x=%p pid=%d\n", x, (void *)&x, (int)getpid());
    return 0;
}
```

**预期观察**

| 观察 | 原因 |
|---|---|
| `before fork` 只打印一次 | 子进程不从 `main` 重来, 从 `fork` 返回处继续 |
| 子打印 `x=105`, 父打印 `x=95` | 两份**独立副本**; 若共享, 结果会是 100 或 90 |
| 两行的 `&x` **相同** | `fork` 复制地址空间, 虚拟地址布局不变 (2023 Final Q1e: $u = x - 10$, $v = y$) |
| 物理位置 | 可因 **写时复制 (copy-on-write, COW)** 不同; `printf` 打的是虚拟地址, 与物理位置无关 |

### 10.3 参考程序 B: 第 8 题的管道版 `hello` / `goodbye`

```c
// hw_pipe_two.c -- Homework (Code) 第 3 + 8 题: 用 pipe 保证子先说 hello
// 编译: gcc -o hw_pipe_two hw_pipe_two.c -Wall
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <string.h>
#include <sys/wait.h>

int main(void) {
    int fds[2];                        // fds[0] 读端, fds[1] 写端
    if (pipe(fds) < 0) { perror("pipe"); return 1; }

    pid_t rc = fork();
    if (rc < 0) { perror("fork"); return 1; }

    if (rc == 0) {                     // 子进程: 先说 hello, 再通知父
        close(fds[0]);                 // 子不读, 关读端
        printf("hello\n");
        fflush(stdout);                // 把缓冲刷出去, 保证顺序可见
        write(fds[1], "x", 1);         // 写一个字节当「我说完了」的信号
        close(fds[1]);
        exit(0);
    }

    close(fds[1]);                     // 父不写, 关写端
    char c;
    read(fds[0], &c, 1);               // 阻塞直到子写完 ⇒ 不用 wait 也保证顺序
    close(fds[0]);
    printf("goodbye\n");
    wait(NULL);                        // 回收子进程, 避免 zombie
    return 0;
}
```

**入口 / 返回 / 说明**: 无参数; 成功返回 0. `read` 在管道无数据时**阻塞**, 于是父进程被「子进程已经打印完」这件事同步住 — 这是不用 `wait` 而保证顺序的正规做法 (用 `sleep` 只是赌时间). 若把 `read` 换成 `wait`, 也能保证, 但那正是题目禁止的.

---

## 11. 本章小结

1. **`fork()`**: 复制出几乎完全相同的子进程; 父得子 PID, 子得 0, 失败负数; 子进程不从 `main` 开始, 而是从 `fork` 返回点继续; 谁先跑由调度器决定 ⇒ 输出不确定.
2. **值独立 / 地址相同**: 子进程有自己的地址空间副本, 改同名变量互不影响; 但虚拟地址布局相同 ⇒ `&x` 打印出来一样. 物理帧可因 COW 不同. (Final 高频)
3. **`wait()`**: 父阻塞到子结束; 加上它后子先打印是**必然**的; `wait` 返回结束子进程的 PID (传 `NULL` 时不需要状态). `waitpid` 可指定子进程 / 非阻塞.
4. **`exec()`**: **不**新建进程; 用新可执行文件覆盖代码段与静态数据, 堆栈重新初始化; **成功则不返回**; 六个变体 = `l`/`v` × `p` × `e`.
5. **为什么拆开 `fork` 与 `exec`**: shell 在两者之间改 fd ⇒ 重定向; 用 `pipe()` 接两个子进程 ⇒ 管道; 因为 **fd 跨 `exec` 保留**, 被运行的程序完全不需要知道自己被重定向了.
6. **重定向的三步**: `close(STDOUT_FILENO)` → `open(file)` (拿到 fd 1, 因「最小空闲」规则) → `exec`.
7. **信号**: `kill()` 发信号; Ctrl-c = `SIGINT` (终止), Ctrl-z = `SIGTSTP` (暂停, 可用 `fg` 恢复); `signal()`/`sigaction()` 捕获.
8. **用户与 root**: 用户只能控制自己的进程; root 能控制所有进程, 也能 `shutdown`; 平时别用 root.
9. **工具**: `ps`, `top`, `kill`, `killall`; 并记住 **RTFM** — 读 man page.
10. **争议**: `fork` 并非人人喜欢, [B+19] 主张 `spawn()`; 但 `fork`+`exec` 的分离确实是 shell 强大功能的基础 (Lampson's Law: get it right).

---

## 12. 关键术语中英对照

| 中文 | English | 含义 / 出处 |
|---|---|---|
| 插曲 | interlude | 偏实践的章节 (p.1) |
| 进程号 | process ID (PID) | 进程在系统里的名字 (p.2) |
| 父进程 | parent | 创建新进程的那个 (p.2) |
| 子进程 | child | 被创建出来的那个 (p.2) |
| 副本 | exact copy | `fork` 造出的几乎完全一样的东西 (p.2) |
| 地址空间 | address space | 进程私有内存 (p.3) |
| 寄存器 | register | 进程私有 CPU 状态 (p.3) |
| 系统调用 | system call | OS 导出的接口 (p.2) |
| 非确定性 | non-determinism | 结果依赖调度, 不可预测 (p.3) |
| CPU 调度器 | CPU scheduler | 决定谁先跑 (p.3) |
| 阻塞 | block | `wait` 让父停下等子 (p.4) |
| 解除阻塞 | unblocked | 子结束后父恢复 (p.4) |
| 等待 | wait / waitpid | 父等子结束的系统调用 (p.3–4) |
| 词数统计 | word count (`wc`) | `exec` 例子里的目标程序 (p.5) |
| 代码段 | code segment | 被 `exec` 覆盖的部分 (p.5) |
| 静态数据 | static data | 同上 (p.5) |
| 重新初始化 | re-initialized | `exec` 后堆栈的状态 (p.6) |
| 变换 | transform | `exec` 的本质: 不新建进程 (p.6) |
| 执行映像 | executable image | 被装载的新程序 (p.5) |
| 环境 | environment | 子进程在 `fork` 与 `exec` 之间可被改的东西 (p.6) |
| shell | shell | 读命令并 `fork`/`exec` 的用户程序 (p.6) |
| 提示符 | prompt | shell 等你敲命令的符号 (p.6) |
| 重定向 | redirection | `>` 把输出写进文件 (p.7) |
| 文件描述符 | file descriptor (fd) | 打开文件的整数句柄 (p.7) |
| 标准输出 | standard output (`STDOUT_FILENO` = 1) | 默认写屏幕 (p.7) |
| 管道 | pipe | 内核里的队列, 接一程序输出到另一程序输入 (p.7) |
| 捕获 | catch | 用 `signal()` 接管信号 (p.9) |
| 信号 | signal | 外部事件投递给进程的机制 (p.8) |
| 进程组 | process group | 可一起收信号的进程集合 (p.9) |
| 用户 | user | 登录后拥有进程的身份 (p.9) |
| 凭证 | credentials | 登录时建立的信任凭据 (p.9) |
| 超级用户 | superuser / root | 能控制所有进程的角色 (p.10) |
| 手册页 | man pages | UNIX 的原始文档 (p.9) |
| 孤儿进程 | orphan | 父先死, 被 init/systemd 收养 (p.13, Homework) |
| 进程树 | process tree | `fork` 形成的家族关系 (p.13) |

---

## 13. 自测

1. **返回值**: `fork` 在父与子中各返回什么? 失败时? (答: 子 PID / 0 / 负数.)
2. **hello 次数**: 为什么 `p1.c` 的 `hello` 只打印一次? (答: 子进程从 `fork` 返回点继续, 不从 `main` 重来.)
3. **顺序**: 没有 `wait` 时父一定后打印吗? (答: 不一定; 由调度器决定.)
4. **wait 的保证**: 有 `wait` 时子一定先**跑完**吗? (答: 父打印前一定已等到子结束; 子的执行可能晚于父进入 `wait`.)
5. **exec**: `exec` 之后 `printf("this shouldn't print out")` 为什么看不到? (答: 成功则不返回, 旧映像的代码已被覆盖.)
6. **fork+exec**: 为什么 `exec` 前要 `fork`? (答: `exec` 会换掉当前进程; 要保留 shell 自己, 必须让子进程去变身.)
7. **重定向**: 为什么 `close(1)` 之后 `open` 的新文件会拿到 fd 1? (答: 最小空闲 fd 规则, 命题 5.5.)
8. **fd 继承**: `exec` 之后 fd 还在吗? 偏移还在吗? (答: 都在, 除非设了 `FD_CLOEXEC`, 命题 5.6.)
9. **信号**: Ctrl-c 与 Ctrl-z 各发什么信号, 效果差在哪? (答: `SIGINT` 终止; `SIGTSTP` 暂停, 可 `fg` 恢复.)
10. **权限**: 为什么普通用户杀不了别人的进程? 谁可以? (答: 用户隔离; root.)
11. **计数题**: 单进程连续执行 3 次无条件 `fork`, 共几个进程? 若第 3 次写在 `if (rc == 0)` 里 (此处 `rc` 来自第 2 次 `fork`), 共几个? (答: $2^{3}=8$ 个; 第二种情况前两次后已有 4 个进程, 其中第 2 次得到 `rc == 0` 的只有 2 个, 它们各再 `fork` 一次 ⇒ $4 + 2 = 6$ 个. 通法: 画树, 在每条边上标 `rc`, 再数谁执行了那次 `fork`.)
12. **Final Q1e**: 父 `a = a - 5` 打 `(u, v)`, 子 `a = a + 5` 打 `(x, y)`, 初值 $A$. 关系? (答: $u = x - 10$; $v = y$ — 值独立, 虚拟地址相同.)

---

## 14. 与课堂 `Lec04 process abstraction` 对照

| OSTEP Ch.5 | 课堂 slides |
|---|---|
| `fork` 复制地址空间; 返回值区分父子 | Unix 创建: `fork` + `exec`; 「为何拆两步」 |
| 变量副本独立 + 虚拟地址可相同 | Final Q1e 同考点; 地址空间隔离的直觉 |
| `wait` / zombie 取状态 | terminated / zombie 直到父 `wait*` |
| `exec` 替换映像, 成功不返回 | `exec` 六变体; 与 Windows `CreateProcess` 对比 |
| 重定向 / `pipe` / fd 跨 `exec` 保留 | shell 管道, 后台作业; Lab process |
| 信号 `SIGINT` / `SIGTSTP`; 用户 / root | slides 信号专节 (`SIGKILL`, `SIGSTOP`, `SIGCHLD`) |
| `ps` / `top` / `kill` | 工具页; `pstree` |

**阅读顺序建议**: 先在 Ch.4 建立「进程 = 运行中的程序 + 机器状态 + 三态」, 再读本章拿到真实 API, 然后读 Ch.6 看 `fork` 与 `exec` 底下靠什么机制 (trap, 内核栈) 完成. 做 Lab 的进程题时, 把命题 5.5 与 5.6 当作检查表: **fd 是不是拿到了 1? exec 之后它还开着吗?**
