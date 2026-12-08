# Lec02 C 编程 (c programming) — 考场手册

- **来源**: `Lec/Lec02 c programming/Lec02 c programming.pdf` (28 页); 代码 `code example/` 的 `cpu.c` / `io.c` / `mem.c` / `threads.c` / `threads_mutex.c` / `Makefile`; 讲义 `Lec02 c programming 讲义.md` (2310 行, 本文只取考场用得上的部分)
- **对齐 OSTEP**: 本讲无独立章节; 服务 Ch.4–5 (`fork` 读代码), Ch.13–14 (地址空间: 栈/堆), Ch.26–27 (Pthread)
- **对应真题**: 2023 Q1(e) (`fork` 后父 `a-=5`、子 `a+=5`, 比较 $a$ 与 `&a`); 各年「给一段 C 代码问输出」的读代码题; MiniLab1 (`stack.c` / `heap.c`); Tut03 (pthread create/join/传参)
- **一句话**: 本讲**不是独立考点**, 而是读 `fork` / `pthread` / 指针题的**工具书** — 会画内存图、会数 `sizeof`、会判悬垂与越界, 后面每讲的选择题都能少错一半.

---

## 0. 一页速览

### 0.1 概念链

`.c` 源文件 → 预处理 (`#include` 插入 + 宏展开) → 编译 (查语法与类型) → 汇编 (`.o`, 外部符号未定) → **链接 (linking)** (合并库并解析符号) → 可执行文件 → **进程 (process)** (`fork` 复制地址空间) / **线程 (thread)** (`pthread_create` 共享地址空间) → 变量按**存储期 (storage duration)** 分住 **栈 (stack)** / **堆 (heap)** / 全局段 → 用 `&` 取**地址 (address)**, `*` **解引用 (dereference)**, 数组名**退化 (decay)** 成指针 → 堆上对象由 `free` 显式结束生命, 栈上对象随 `}` 自动结束.

### 0.2 必背清单

1. `p->x` 就是 `(*p).x`; 写成 `*p.x` 是 `*(p.x)`, **优先级错**, 编译不过.
2. 数组名在**大多数表达式**里退化为 `&arr[0]` (类型 `T *`); 例外只有 `sizeof(arr)`、`&arr`、以及用字面量初始化数组.
3. `sizeof` 是**编译期运算符**, 给字节数; `strlen` 是**运行期函数**, 数到 `'\0'` 为止. `char s[] = "hello"`: `sizeof` 得 6, `strlen` 得 5.
4. 字符串长度 $n$ 至少占 $n+1$ 字节; `malloc(strlen(s))` 少一个字节, 是经典 off-by-one.
5. `malloc` **不初始化**, 失败返回 `NULL`; `free(NULL)` 合法; `free` 之后指针**悬垂 (dangling)**, 再解引用或二次 `free` 都是 UB.
6. C **只有传值 (pass-by-value)**: 想改调用者的对象就传地址; 想改「指针本身」要传 `int **`.
7. `argc` **含程序名**; `argv[0]` 是程序名; `argv[argc] == NULL`; 用户参数从 `argv[1]` 起, 用前先查 `argc`.
8. `fork` **返回两次**: 子进程得 `0`, 父进程得子 PID, 失败得 $-1$; 变量是**副本**, 但父子打印的 `&a` 是**同一个虚拟地址** (2023 Q1(e)).
9. 线程**共享**全局/堆/代码, **各有栈与寄存器**; `pthread_create` 第 4 个参数是 `void *`, 它指向的对象必须活到 `pthread_join` 返回.
10. 用 pthread 必须加 **`-pthread`** (编译与链接都要); 只写 `#include <pthread.h>` 会在**链接期**报 `undefined reference`.

### 0.3 数值 / 口径 / 易错常数

| 表达式 (64 位 Linux) | 值 | 说明 |
|---|---|---|
| `sizeof(char)` / `sizeof(short)` | 1 / 2 | `sizeof(char)` 按定义为 1 |
| `sizeof(int)` / `sizeof(long)` | 4 / 8 | 两平台 `int` 都是 4 |
| `sizeof(float)` / `sizeof(double)` | 4 / 8 | |
| `sizeof(void *)` / `sizeof(size_t)` | 8 / 8 | 指针大小 = 机器字长 |
| `sizeof("hello")` | 6 | 字面量含 `'\0'` |
| `sizeof(char s[10])` | 10 | 数组按声明大小 |
| `struct { char c; int i; }` | 8 | 3 字节**填充 (padding)** |

- **指针步长**: `p + 1` 前进 `sizeof(*p)` 字节 — `int *` 加 4, `char *` 加 1, `double *` 加 8, `struct S *` 加 `sizeof(struct S)`; `&arr + 1` 跳过**整个数组** ($n\times\text{sizeof}(T)$ 字节).
- **数组名不可赋值**: `arr = p;` 是编译错 (数组不是**左值 (lvalue)**); `arr + 1`、`p = arr`、`arr++` 里只有前两个合法, `arr++` 同样编译错.
- **`malloc` 不初始化**: 内容是垃圾; 要清零用 `calloc(n, size)` 或 `memset`. 别假设 `malloc` 给了 0.
- **栈变量生命周期**: 到所在块 `}` 结束 (函数返回即失效); 返回局部数组/局部变量地址 = 返回**悬垂指针**, 不是「拷贝一份」.
- **退出码**: 进程退出状态只留**低 8 位** (`返回值 & 0xFF`); `return 256` 与 `return 0` 在 shell 里不可区分.

### 0.4 3 秒判断题

| 看到 | 就答 |
|---|---|
| `p->x` 等价于 | `(*p).x` |
| 形参 `int a[10]` 里的 `sizeof(a)` | **8** (已退化), 不是 40 |
| `sizeof(s)` vs `strlen(s)` ($s$ 为数组) | 前者含 `'\0'`, 后者不含 |
| `free(p)` 后 `p` 自动变 `NULL` 吗 | **不**, 仍是悬垂指针; 自己写 `p = NULL` |
| 只 `#include <pthread.h>` 不加 `-pthread` | **链接错** `undefined reference to pthread_create` (老 glibc; 新版并入 libc 也仍须加) |
| `argv[0]` 是什么 | **程序名** (或调用路径) |
| 用户敲了 4 个参数, `argc` | 5 |
| `fork` 后父子打印 `&a` | **同一虚拟地址**; 物理页不同 |
| `char s[5] = "hello"` | 合法但**不是字符串** (没地方放 `'\0'`) |
| `char *p = "abc"; p[0] = 'x';` | **UB**, 通常 SIGSEGV (只读段) |
| `if (strcmp(a, b))` | 判断的是**不相等**; 相等要 `== 0` |

---

## 1. 术语表 (中英)

| 中文 | English (缩写) | 一句话定义 | 易混 / 注意 |
|---|---|---|---|
| 指针 | pointer | 存放**地址**的变量, 类型 `T *` | 自带类型, 不带长度与有效性 |
| 地址 | address | 对象首字节在内存中的编号 | `&x` 得到它; 打印用 `%p` + `(void *)` |
| 解引用 | dereference (`*`) | 由指针得到它指向的对象 | 结果是左值; 空/悬垂解引用是 UB |
| 数组退化 | array decay | 数组名在表达式中变成指向首元素的指针 | `sizeof` / `&arr` 处**不**退化 |
| 结构体 | structure (`struct`) | 若干具名字段打包成一块连续内存 | 字段间可能有 padding |
| 类型别名 | `typedef` | 给已有类型起新名字 | 不是新类型, 只是别名 |
| 栈 | stack | 自动变量的区域, 随调用/返回增长收缩 | 大小有限, 返回即失效 |
| 堆 | heap | `malloc` 家族管理的动态区域 | 生命周期与作用域无关, 必须 `free` |
| 动态分配 | dynamic allocation (`malloc`) | 运行期申请 `n` 字节, 返回指针或 `NULL` | **不初始化** |
| 释放 | `free` | 把 `malloc` 得来的块还给分配器 | `free(NULL)` 合法; 二次 `free` 是 UB |
| 悬垂指针 | dangling pointer | 指向已释放 (或已失效) 内存的指针 | 解引用是 UB, 常"看起来正常" |
| 内存泄漏 | memory leak | 块已无指针引用却未 `free` | 按 次数 $\times$ 块大小 累积 |
| 字符串 | C string | 以 `'\0'` 结尾的 `char` 数组 | 长度 $n$ 需 $n+1$ 字节 |
| 字符串字面量 | string literal | 双引号常量, 存于**只读**段 | 写它是 UB; `char p[] = "..."` 才得副本 |
| 命令行参数 | `argc` / `argv` | 参数个数 (含程序名) 与字符串数组 | `argv[argc] == NULL`; 数字要 `strtol` |
| 文件描述符 | file descriptor (fd) | 内核给已打开文件的小非负整数 | `0/1/2` = stdin/stdout/stderr |
| 编译 | compilation | C 源码 → 汇编 → 目标文件 | 报语法/类型/隐式声明错 |
| 链接 | linking | 合并 `.o` 与库, 解析外部符号 | 报 `undefined reference` / 重复定义 |
| 头文件 | header file (`.h`) | 放**声明** (原型/宏/类型定义) | 放**定义**会多 TU 重复定义 |
| `sizeof` 运算符 | `sizeof` operator | 编译期求类型/对象的字节数 | 不是函数; 对指针恒为 8 |
| 空指针 | null pointer (`NULL`) | 不指向任何对象的指针值 | 解引用 UB; `free(NULL)` 安全 |
| 未定义行为 | undefined behavior (UB) | 标准不给任何保证的操作 | 可能崩、可能静默、可能"看起来对" |

---

## 2. 机制详解

### 2.1 指针与地址运算 (`&a`、`*p`、数组名退化)

- **Crux**: 函数只拿到**值**的副本, 但 OS 代码到处要「就地修改」和「按偏移遍历」; 需要一种能表示「对象在哪里」的值.
- **机制**: ①`&x` 类型 `T *`, 值是首字节地址; `*p` 类型 `T`, 且是**左值**. ②`p[i]` $\equiv$ `*(p + i)`, 加法按 `sizeof(*p)` **缩放** (`int *` 的 `p+1` 前进 4 字节). ③`arr` 退化为 `&arr[0]`, 故 `arr[i]` $\equiv$ `*(arr+i)` $\equiv$ `i[arr]` (合法但别写). ④`q - p` 得**元素个数**; 只有指向同一数组的两指针相减才有定义.
- **代价与失效**: 指针**不携带长度与有效性**, 编译器不查越界/悬垂; `NULL` 解引用通常立刻 SIGSEGV, 越界写却可能静默改坏别处.
- **边界**: `sizeof(arr)` 只在**数组定义所在作用域**给数组大小; 作实参传进 `T a[]` 后恒为 8. `&arr` 与 `arr` **值相同但类型不同** (`T (*)[n]` vs `T *`), `&arr+1` 跳过整个数组.

### 2.2 结构体与 `p->x`

- **Crux**: 把相关字段 (如线程参数 `id` + 数组指针 + 长度) 绑成一个对象, 用一个指针传进函数/线程.
- **机制**: ①`struct point { int x; int y; };` — 此时 `struct point` 才是完整类型名. ②`typedef struct point point_t;` 之后可写 `point_t a = {1, 2};` (`typedef` 只起名). ③对象用 `a.x`, 指针用 `p->x`, 后者是 `(*p).x` 的**语法糖** (`.` 优先级高于 `*`). ④`void f(point_t *p)` 才能改调用者的结构体.
- **代价与失效**: `a = b` 是**逐字节浅拷贝** — 字段里有指针时两者指向同一块堆, 一方 `free` 后另一方悬垂; `p->x` 在 `p == NULL` 时是 UB.
- **边界**: `sizeof(struct)` $\ge$ 字段之和, 差额是**填充 (padding)**; 比较结构体不能用 `==`, 要逐字段比 (`memcmp` 对 padding 敏感).

### 2.3 `malloc` / `free` 与堆生命周期

- **Crux**: 栈对象随函数返回消失, 数组大小又必须编译期定; 要「活得比函数久」+「大小运行期才定」, 只能上**堆 (heap)**.
- **机制**: ①`T *p = malloc(sizeof(T) * n);` — 字节数 = 元素大小 $\times$ 个数 (`sizeof(*p)` 比 `sizeof(T)` 更抗改动). ②**检查 `NULL`**, 否则解引用是 UB. ③使用 (内容**未初始化**). ④`free(p); p = NULL;`.
- **代价与失效**: ①**泄漏** (忘 `free`, 按 `次数 × 块大小` 累积); ②**悬垂** (`free` 后继续用); ③**二次 `free`** 或 `free` 非 `malloc` 指针 → 堆元数据被破坏, 可能立刻 `SIGABRT`; ④分配器元数据与对齐开销, 大量小块会**碎片化**.
- **边界**: `free(NULL)` 是合法空操作; `realloc` 失败返回 `NULL` 但**原块仍有效** (别写 `p = realloc(p, n)`); `malloc(0)` 可返回 `NULL` 或不可解引用的唯一指针; `calloc` 清零且标准要求它检测乘法溢出.

### 2.4 字符串与 `'\0'`

- **Crux**: C 没有字符串类型, 只有 `char`; 用「字符数组 + 结尾 0 字节」表示, 长度靠**扫描**, 所以每个操作都要自己保证容量.
- **机制**: ①`char s[] = "hi";` 是栈上 3 字节**可写副本**, `sizeof(s) == 3`. ②`char *p = "hi";` 是 8 字节指针, 指向**只读段**的字面量. ③`strlen` 数到 `'\0'` 前 (**不含**); `sizeof` 给数组总字节 (**含**). ④`strcpy`/`strcat`/`sprintf`/`scanf("%s")` 都**不检查**目标容量 → 用 `snprintf(dst, sizeof dst, ...)` 或 `strncpy` + 手动补 `'\0'`.
- **代价与失效**: 少分配 1 字节 → 越界写; 缺 `'\0'` → `strlen`/`%s` 越界读; 写字符串字面量 → 只读页保护, SIGSEGV; `strncpy` 在源长 $\ge n$ 时**不补** `'\0'`.
- **边界**: `strcmp` 返回 **0 才相等**; 含 `'\0'` 的二进制数据不能当字符串 (用 `memcpy`/`fwrite`); `strtok` 会**改写**原串且不可重入.

### 2.5 `argc` / `argv`

- **Crux**: 程序启动时要拿到「命令行上写了什么」; C 用「字符串指针数组 + 计数」把 shell 切好的词交给 `main`.
- **机制**: ①`int main(int argc, char *argv[])`, 等价 `char **argv`. ②`argc` = 词数 **含程序名**; `argv[0]` 程序名; 用户参数是 `argv[1]..argv[argc-1]`; `argv[argc] == NULL`. ③每个 `argv[i]` 都是**字符串**, 当数字用必须 `strtol(text, &end, 10)` 并检查 `errno == ERANGE`、`end == text`、`*end != '\0'`.
- **代价与失效**: 不查 `argc` 就取 `argv[1]` → 越界读 (读到 `NULL` 再解引用即段错误); `atoi` 让 `"abc"` 与 `"0"` 都返回 0, **无法区分**; `scanf("%s", argv[1])` 会写坏参数区.
- **边界**: 参数总量有上限 (`ARG_MAX`, 通常 2 MiB); `argv` 字符串标准允许修改, 但不可写超原长; 第三个参数 `envp` (环境变量) 本课不考.

### 2.6 编译 / 链接流程与 `-pthread`

- **Crux**: 一个报错该改源码、改头文件、还是改命令行? **看它发生在哪一步**.
- **机制 (四步)**: ①**预处理** 展开 `#include`/宏/条件编译 → 仍是 C 源码 (`.i`). ②**编译** C → 汇编 (`.s`), 查语法、类型、隐式声明. ③**汇编** → **目标文件 (object file)** `.o`, 机器码已生成、外部符号未定. ④**链接** 合并多个 `.o` 与库、解析符号、分配最终地址.

```bash
gcc -c hello.c -o hello.o            # 编译+汇编, 不链接 (要 .i 用 -E)
gcc hello.o -o hello                 # 只链接
gcc -std=c11 -O0 -pthread t.c -o t   # 线程程序: 编译与链接都要 -pthread
```

- **代价与失效 (报错 → 病因)**: `implicit declaration of function` = 缺头文件 (**编译**); `expected ';'` = 语法 (**编译**); `undefined reference to 'pthread_create'` = 没连 `libpthread`, 即忘 `-pthread` (**链接**); `multiple definition of 'g'` = 在头文件里**定义**变量, 被多个 TU 各定义一次 (**链接**).
- **边界**: `-pthread` 同时管两件事 — 编译期定义 `_REENTRANT` 等宏, 链接期连线程库. 注意 glibc $\ge$ 2.34 已把 `libpthread` 并入 `libc`, 漏 `-pthread` **可能照样链接成功**, 但会丢编译期宏、行为不保证; 只写 `-lpthread` 同样不规范. 库标志放**命令行最后** (链接器从左到右解析).

### 2.7 读 `fork` / `pthread` 代码的 5 个关注点

1. **谁在跑 — 进程还是线程**: 见 `fork` 画**进程树** (执行到它的进程各自一分为二); 见 `pthread_create` 列**线程表** (地址空间不变, 只多一条执行流).
2. **共享还是私有**: `fork` 后变量全是**副本** (虚拟地址相同, 物理页不同, 写时复制); 线程间**全局/堆/静态共享**, 只有**栈与寄存器私有**. 同一句 `counter++`, 在 fork 题里不用锁, 在线程题里必须锁.
3. **返回值与参数**: `fork` **三分法** ($0$ = 子, 正数 = 父且值为子 PID, $-1$ = 失败); `pthread_create` 成功返回 `0`, 第 4 个参数**原样**传给 `worker(void *)`, 不靠返回值传参.
4. **生命周期与同步点**: 有没有 `wait` / `pthread_join`? 不 join 就 `main` 返回, **整个进程结束, 所有线程被杀**; 传进线程的 `&arg` 必须活到 `join` 返回, 否则线程读已回收的栈.
5. **有没有竞态**: 共享可写变量有锁吗? `counter++` 是「读—加—写」三步, 交错即丢更新; 打印**顺序**由调度决定, 题目通常只问**个数**, 问顺序必须答「不确定」.

### 2.8 三段必读代码

**代码 A: `fork` 的父子副本与地址 (对应 2023 Q1(e))**

```c
#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>

int g = 100;                   /* 全局: 每个进程各一份 */

int main(void)
{
    int a = 100;               /* 栈: 每个进程自己的栈 */
    pid_t pid = fork();        /* 1 次 fork -> 2 个进程, 都从这继续 */

    if (pid == 0) {            /* 子进程: 返回 0 */
        a += 5; g += 5;
        printf("child : a=%d g=%d &a=%p\n", a, g, (void *)&a);
    } else if (pid > 0) {      /* 父进程: 返回子 PID */
        a -= 5; g -= 5;
        wait(NULL);            /* 等子进程, 让次序可读 */
        printf("parent: a=%d g=%d &a=%p\n", a, g, (void *)&a);
    } else { perror("fork"); return 1; }   /* 返回 -1: 没造出子进程 */
    return 0;
}
```

```text
child : a=105 g=105 &a=0x7ffd1a2b3c4c
parent: a=95  g=95  &a=0x7ffd1a2b3c4c
```

- 子 $105$、父 $95$: 设 `fork` 前 $a=A$, 则子 $A+5$、父 $A-5$, 故 **$u = x - 10$** (父 = 子 $-10$) — 这就是 2023 Q1(e) 的答案; 选项里 $u=x+10$ 的**方向是错的**.
- 两行 `&a` **完全相同** $\Rightarrow$ **$v = y$**: `fork` 不改虚拟地址布局, 变的是物理页 (COW); `printf` 打的是**虚拟地址**.
- 去掉 `wait` 后两行**先后顺序不确定**; 题目只问值与地址关系, 不问顺序.

**代码 B: pthread 的 create/join 与传参**

```c
#include <stdio.h>
#include <stdlib.h>
#include <pthread.h>

typedef struct {               /* 一个线程一份参数 */
    int id, *arr, n;           /* 共享数组指针 + 长度 */
    long sum;                  /* 结果写回, join 后读 */
} task_t;

static void *worker(void *arg) /* 签名固定: void *(*)(void *) */
{
    task_t *t = arg;           /* 第 4 个实参原样传进来 */
    long s = 0;
    for (int i = 0; i < t->n; ++i) s += t->arr[i];  /* 只读共享数组 */
    t->sum = s;                /* 只写自己那份, 无竞态 */
    printf("thread %d: sum=%ld\n", t->id, s);
    return NULL;               /* 结果走结构体, 不用返回值 */
}

int main(void)
{
    task_t tasks[4];           /* 栈上: 活到 main 返回, 覆盖所有 join */
    pthread_t tids[4];
    int *shared = malloc(sizeof(int) * 5);
    if (shared == NULL) return 1;
    for (int i = 0; i < 5; ++i) shared[i] = i + 1;   /* 1..5 */
    for (int i = 0; i < 4; ++i) {
        tasks[i] = (task_t){ .id = i, .arr = shared, .n = 5, .sum = 0 };
        pthread_create(&tids[i], NULL, worker, &tasks[i]);  /* 传函数名, 不写 () */
    }
    for (int i = 0; i < 4; ++i) {
        pthread_join(tids[i], NULL);        /* 结束后才能安全读 sum */
        printf("main: task %d -> %ld\n", i, tasks[i].sum);
    }
    free(shared);              /* 所有线程都已结束, 释放才安全 */
    return 0;
}
```

```text
thread 2: sum=15
thread 0: sum=15          <- 四行顺序不确定 (谁先被调度谁先打)
thread 3: sum=15
main: task 0 -> 15        <- main 的四行按 0,1,2,3 固定顺序
main: task 1 -> 15
main: task 2 -> 15
main: task 3 -> 15
```

- 四个 sum 都是 $1+2+3+4+5=15$; **`thread` 行顺序不确定**, `main` 行因逐个 join 而**确定** — 这就是「用 join 换确定性」.
- 若把 `tasks` 换成循环里的 `task_t t;` 再传 `&t`, 线程可能读到被复用的栈 → 悬垂; 若 `main` 不 join 就 `return`, 进程结束、线程全灭.

**代码 C: 悬空、越界、二次 `free` 三类 UB**

```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static char *make_bad(void)    /* 错 1: 返回局部数组 -> 悬垂 */
{
    char buf[8];               /* 栈上数组, 函数返回即失效 */
    strcpy(buf, "hello");      /* 6 字节, 放得下 */
    return buf;
}

int main(void)
{
    char *p = malloc(8);       /* 只有 8 字节 */
    if (p == NULL) return 1;
    strcpy(p, "hello");        /* 5 + '\0' = 6, 刚好 */
    printf("%s\n", p);
    p[10] = 'x';               /* 错 2: 越界写, 踩坏堆元数据 */
    printf("still here\n");    /* 常常不崩: UB 最危险之处 */

    free(p);
    printf("%s\n", p);         /* 错 3: free 后使用 (悬垂读) */
    free(p);                   /* 错 4: 二次 free */

    printf("%s\n", make_bad());/* 读已回收的栈帧: 垃圾或崩溃 */
    return 0;
}
```

- **输出说明**: 在终端上通常先看到 `hello` / `still here` (行缓冲), 之后可能在 `free` 处被 glibc 检出并 `abort` (Linux 退出码 **134** $=128+6$, 由 SIGABRT 计); 若 stdout 是管道 (全缓冲), 连前两行都会随 `abort` 一起丢掉. 也可能打印垃圾、也可能什么都不发生 — **具体输出不可预测**, 判卷只看你是否指出「这是 UB」.
- **修法**: ①改由调用者传缓冲区 (`void f(char *out, size_t n)`) 或 `malloc` 代替返回局部数组; ②分配前算清 `strlen(s) + 1`, 写前查下标; ③`free` 后立刻 `p = NULL`, 每块只 `free` 一次.

---

## 3. 考点与辨析

### 3.1 考点清单

| 考点 | 题型 | 概率 | 答题落点 |
|---|---|---|---|
| `fork` 后变量值/地址关系 | 选择/填空 | **高** (2023 Q1(e)) | 副本独立; `&a` 相同; $u=x-10,\ v=y$ |
| 给一段 C 代码问输出 | 读代码 | **高** | 先标类型与段, 再走控制流, 最后判 UB |
| `sizeof` vs `strlen` 的值 | 填空 | **高** | 数组含 `'\0'`; 指针恒 8; 形参已退化 |
| `malloc` 字节数 / 泄漏 / 悬垂 | 选择/简答 | 中高 | `sizeof(T)*n`; 字符串 `+1`; `free` 后置 NULL |
| 传值 vs 传指针 (`swap`) | 简答/读代码 | 中高 | 只有传值; 指针也是值 |
| `argc` / `argv` 计数与取用 | 填空 | 中高 | 含程序名; 先查 `argc`; `strtol` 校验 |
| 编译错 vs 链接错 | 判断/选择 | 中 | `undefined reference` = 链接 = 缺库/缺 `-pthread` |
| pthread 传参与 join 生命周期 | 简答 | 中 | 参数活到 join; 不 join 则 main 返回杀线程 |
| 结构体大小 / `p->x` | 填空 | 中 | padding; `p->x` $=$ `(*p).x` |
| 文件描述符 0/1/2 与 `open` flags | 填空 | 中 | 位或组合; `mode` 只在 `O_CREAT` 时有效 |

### 3.2 讲内辨析

1. **数组 vs 指针**: 数组是**对象** (有大小、不可赋值、`sizeof` 给总字节); 指针是**值** (8 字节、可重指向、`sizeof` 恒 8). 只在「退化后」可混用, 而退化**丢掉长度** — 故 `void f(int a[10])` 里的 `10` 只是注释.
2. **`malloc` vs 栈数组**: 栈数组大小编译期定、随 `}` 自动回收、几乎零成本; `malloc` 大小运行期定、活到 `free`、有元数据开销且可能失败. 判据: **要跨函数活 → 堆; 只在函数内用 → 栈**.
3. **`free(p)` vs `p = NULL`**: `free` 是「把块还给分配器」(堆侧记账), `p = NULL` 是「让这个指针不再指向它」(指针侧). **只 `free` 不置空** → 悬垂; **只置空不 `free`** → 泄漏. 两者都要, 顺序是先 `free` 后置空.
4. **值传递 vs 指针传递**: C **只有传值**; 「指针传递」传的是**地址这个值**, 所以能改被指对象, 不能改调用者的指针变量本身 (那要 `int **`). 一句话: 能改「指向的东西」, 不能改「指向哪儿」.
5. **`char[]` vs `char *`**: `char s[] = "abc"` 是 4 字节可写副本; `char *p = "abc"` 是 8 字节指针, 指向**只读**字面量 (写它 SIGSEGV). 判据: **要改字符 → 数组; 只读 → 指针**.
6. **编译错 vs 链接错 vs 运行时错**: 编译错 = 语法/类型/隐式声明 (改源码); 链接错 = 符号找不到或重复定义 (改命令行/多文件); 运行时错 = 段错误/UB/逻辑错 (改数据与生命周期). 三者修的地方完全不同.
7. **`sizeof` vs `strlen`**: 前者**编译期**算类型字节数 (含 `'\0'`, 对指针给 8); 后者**运行期**扫到 `'\0'` (不含它). `char s[10] = "abc"`: `sizeof` 10, `strlen` 3.
8. **`fork` 的「复制」vs 线程的「共享」**: 全局 `int counter = 0;` 在 `fork` 后是**两个**对象 (各自 `++` 互不影响); 在 `pthread_create` 后是**一个**对象 (不加锁就丢更新). 这是「fork 题不用锁、线程题必须锁」的根源.

### 3.3 常见错误

1. **返回局部数组/局部变量地址** → 函数一返回栈帧就失效, 调用者拿到悬垂指针. 改: 调用者传缓冲区, 或 `malloc` 后由调用者 `free`.
2. **越界写** (`p[n]`、`strcpy` 到不够大的缓冲、`malloc(strlen(s))` 忘了 `+1`) → 踩坏相邻数据或堆元数据, **常常不立刻崩**, 在很远的地方才出错.
3. **忘 `free`** → 泄漏; 长跑服务里最终 `malloc` 返回 `NULL`; 循环里 `malloc` 不 `free` 是经典写法错误.
4. **重复 `free` / `free` 后继续用 / `free` 非 `malloc` 指针** → double free 或 UB; glibc 常报 `free(): double free detected` 并 `abort`.
5. **`sizeof(ptr)` 当数组长度** → 恒得 8; 形参 `T a[]` 也已退化, 必须另传 `n`; `sizeof(p)/sizeof(p[0])` 对指针恒为 2 ($8/4$).
6. **把 `argv[0]` 当第一个用户参数** → 它是程序名; 用户参数从 `argv[1]` 起, 取前必须查 `argc > 1`.
7. **忘 `-pthread`** → 链接期 `undefined reference to 'pthread_create'`; 只 `#include <pthread.h>` 只解决声明, 不解决链接.
8. **写字符串字面量** (`char *p = "abc"; p[0] = 'x';`) → 只读段, SIGSEGV; 要改就 `char p[] = "abc";`.
9. **`scanf("%d", x)` 忘 `&`** → 把 `x` 的值当地址写, 通常段错误.
10. **`pthread_create(&t, NULL, worker(), &arg)`** → 多写一对括号, 传的是 `worker` 的**返回值**; 应传函数名 `worker`.
11. **`printf("%d", sizeof(x))`** → `sizeof` 是 `size_t`, 应用 `%zu`; 类型不匹配是 UB.

---

## 4. 真题接口

### 4.1 映射表

| 年份 / 题 | 问什么 | 本手册 |
|---|---|---|
| 2023 Q1(e) | `fork` 后父 `a=a-5`、子 `a=a+5`, 各打印 `a, &a`; 问 $u,v$ 与 $x,y$ 的关系 | §2.1, §2.8 代码 A; 答 $u=x-10$, $v=y$ |
| 读代码类题 (给 10–20 行 C 问输出) | 指针、数组、`malloc`、`fork` 计数 | §2.8 三段代码, §4.2 模板 |
| MiniLab1 (`stack.c` vs `heap.c`) | 为何返回局部数组是悬垂, 堆版本为何可以 | §2.3, §2.8 代码 C |
| Tut03 / MiniLab4 (pthread) | create/join、传参、丢失更新 | §2.7, §2.8 代码 B |
| 各年 T/F 中的 C 小项 | `sizeof`/数组退化/`free` 后置空 | §0.3, §0.4, §3.2 |

> **注**: 本讲不单独出大题; 它的分都在「读懂别人的代码」里 — 2023 Q1(e) 表面考进程, 实际考的是「`&a` 打印虚拟地址」这条 C 事实.

### 4.2 3 分钟答题模板 (读代码题)

1. **标类型与存储区**: 每个变量写一行 `名字 : 类型 @ 段` (全局/静态/栈/堆); 见 `malloc` 就画一块堆, 见 `[]` 就写下标范围.
2. **画内存图**: 左边栈帧, 右边堆块, 指针画箭头; 数组标 `0..n-1`, 字符串标 `'\0'`.
3. **走控制流**: `fork` 画进程树; 线程列成表 (**共享**列 / **私有**列); 循环至少写下第 1 次、第 2 次与最后一次.
4. **判 UB**: 越界、悬垂、未初始化、写只读段、二次 `free` — 命中任一条就**别预测具体值**, 直接答「undefined behavior, 可能崩也可能静默」.
5. **写输出**: 个数确定的逐个列; 顺序不确定的**明说「顺序由调度决定」**, 只给集合.
6. **回查三个「差 1」**: `sizeof` 比 `strlen` 多 1; `argc` 比用户参数多 1; 字符串分配要 `+1`.

### 4.3 英文答题句式

1. *A pointer stores the address of an object; dereferencing it yields the object itself, and `p->x` is shorthand for `(*p).x`.*
2. *An array name decays to a pointer to its first element in most expressions, which is why `sizeof` inside a function returns the pointer size rather than the array size.*
3. *`malloc` returns uninitialized heap memory and `NULL` on failure; every successful allocation needs exactly one matching `free`, after which the pointer dangles.*
4. *C is strictly pass-by-value: to let a function modify the caller's object we pass its address, and to modify the pointer itself we must pass a pointer to that pointer.*
5. *After `fork`, the child receives a copy of the parent's address space, so both processes print the same virtual address for a variable while holding independent values.*
6. *A C string is a `char` array terminated by `'\0'`; a string of length $n$ occupies $n+1$ bytes, and `strlen` counts only the characters before the terminator.*
7. *`undefined reference to pthread_create` is a link-time error caused by omitting `-pthread`, not a syntax error in the source file.*
8. *`argv[0]` is the program name, so user arguments start at `argv[1]`, and `argc` is one greater than the number of arguments typed.*
9. *Each thread shares the heap and global data but has its own stack, so an argument passed to `pthread_create` must stay alive until that thread is joined.*
