# OSTEP Ch.14 — Interlude: Memory API: 内存分配接口

- **来源**: `Lec/Lec10 process address space/OSTEP 14 memory api.pdf` (12 页; 原书 `vm-api.pdf`)
- **课程**: COMP3230B Principles of Operating Systems (HKU); 对齐 `Lec/Lec10 process address space/Lec10 process address space.pdf` 的地址空间部分; 本课 **Required Readings** 列 Ch.14
- **原书**: OSTEP Ch.14, §14.1–§14.7 + 内嵌 Aside + Homework (Code)
- **在线**: http://pages.cs.wisc.edu/~remzi/OSTEP/vm-api.pdf
- **本章 Figure**: **本章无编号 Figure** (纯文字 + 代码片段)
- **本章教材代码**: 栈/堆声明片段, `malloc` / `free` 原型, `sizeof` 三段实验, 7 类错误的**完整可编译程序** (`null.c` / `leak.c` / `overflow.c` / `uninit.c` / `dangling.c` / `double-free.c` / `bad-free.c`, 依书本片段补全, 标 **(自拟, 依书中片段补全)**), `brk` / `sbrk` / `mmap` 用法, `calloc` / `realloc` 向量程序

> 一句话: C 里只有两种内存 — **栈 (stack)**, 由编译器**自动**分配/释放, 以及 **堆 (heap)**, 由程序员用 `malloc()` / `free()` **显式**管理. `malloc` 只给一块**未初始化**的字节, `free` 只认 **`malloc` 返回的那个指针**; 其余一切 (越界, 忘初始化, 忘释放, 提前释放, 重复释放, 乱传指针) 都是**未定义行为**. 本章的价值不在接口 (只有两个函数), 而在**七种典型错误**与**两层内存管理**的世界观.

---

## 0. 一页速览

| 节 | 主题 | 关键点 |
|---|---|---|
| §14.1 | 两类内存 | 栈 = **自动 (automatic)**; 堆 = **显式 (explicit)** |
| §14.2 | `malloc()` | 参数 `size_t`; 成功返回 `void *`, 失败返回 `NULL`; 用 `sizeof` |
| §14.3 | `free()` | 只传 `malloc` 返回的指针; **块大小由库自己记** |
| §14.4 | 七类错误 | 未分配 / 不够大 / 未初始化 / 泄漏 / 悬空 / 双重释放 / 非法释放 |
| Aside | 进程退出为何不"漏" | OS 层收回全部页; 进程内堆泄漏 ≠ 系统丢内存 |
| §14.5 | 底层支持 | `brk` / `sbrk` / `mmap`; `malloc` 是**库调用不是系统调用** |
| §14.6 | 其他接口 | `calloc` (清零), `realloc` (改大小, 可能搬家) |
| §14.7 | 小结 | 工具: Purify, **valgrind** |

---

## 1. 本章 crux

> **CRUX: HOW TO ALLOCATE AND MANAGE MEMORY (如何分配与管理内存)**
> In UNIX/C programs, understanding how to allocate and manage memory is critical in building robust and reliable software. What interfaces are commonly used? What mistakes should be avoided?

注意这里的两个问号: **接口** (有什么) 与 **错误** (会踩什么). 前者一页就讲完, 后者才是本章的主体 — 也是所有 C 程序员职业生涯的阴影.

---

## 2. §14.1 两类内存 (Types of Memory) (p.1–2)

跑一个 C 程序, 有两类内存会被分配.

### 2.1 栈内存 (stack memory)

**定义 (栈内存 / 自动内存, stack memory / automatic memory)**: 其**分配与释放由编译器隐式管理**的内存. 因为它自动, 有时也叫 **自动内存 (automatic memory)**.

在 C 里在栈上声明内存很容易. 假设 `func()` 里需要一个整数 `x`:

```c
// 教材代码: 在栈上声明一个整数
void func() {
    int x;      // declares an integer on the stack
    ...
}
```

**注释解析**:

- 编译器负责其余的事: 调用 `func()` 时在栈上**留出空间**.
- 从函数**返回**时, 编译器**释放**这块内存.
- 因此: 若你希望某些信息**活过这次调用**, **最好别**把它留在栈上.

### 2.2 堆内存 (heap memory)

正是"需要长期存活的内存"引出了第二类内存.

**定义 (堆内存, heap memory)**: 其**分配与释放全部由程序员显式处理**的内存.

```c
// 教材代码: 在堆上分配一个整数
void func() {
    int *x = (int *) malloc(sizeof(int));
    ...
}
```

**这一行有两层分配 (书上专门提醒)**:

1. 编译器看到 `int *x` 的声明, 在**栈**上留出**一个指针**的空间;
2. 程序调用 `malloc()`, 在**堆**上请求**一个 `int`** 的空间; 成功则返回该整数的地址, 失败返回 `NULL`; 该地址被**存到栈上**供程序使用.

**为什么堆更麻烦**: 因为它**显式** (责任在你) 且**用法更多样**; 堆内存对使用者与系统都提出更多挑战. 所以本章余下都围绕堆.

| 对比 | 栈 | 堆 |
|---|---|---|
| 谁管理 | 编译器 | **程序员** |
| 生命周期 | 随栈帧, 函数返回即失效 | 从 `malloc` 到 `free` (或进程退出) |
| 大小 | 通常较小 (MB 级), 编译期/运行时栈上限 | 可很大 (受地址空间与物理内存限制) |
| 分配速度 | 极快 (挪栈指针) | 较慢 (库要搜索空闲块) |
| 典型错误 | 返回局部变量地址 | 本章七类错误全部 |

---

## 3. §14.2 `malloc()` 调用 (p.2–3)

`malloc()` 很简单: 你传一个大小, 它要么**成功**并返回**新分配空间的指针**, 要么**失败**并返回 `NULL`.

`man malloc` 给出的原型:

```c
#include <stdlib.h>
...
void *malloc(size_t size);
```

**逐项解析**:

- 只需 `#include <stdlib.h>`. 其实**不 include 也行** — C 库默认链接, `malloc` 的代码就在里面; 加头文件只是让编译器**检查调用是否正确** (参数个数与类型).
- 唯一参数类型 `size_t`, 描述**需要多少字节**.

**不要写魔数**: 大多数程序员不会直接写 `10` 这样的数字 (那被认为是**糟糕风格 (poor form)**), 而用各种例程与宏. 例如给一个**双精度浮点**分配空间:

```c
double *d = (double *) malloc(sizeof(double));
```

**为什么用 `sizeof`**: 在 C 里 `sizeof` 一般被看作**编译期运算符 (compile-time operator)**, 即实际大小在**编译期已知**, 于是把常数 (此例 `8`, 一个 `double` 的大小) 替换为 `malloc` 的参数. 因此 `sizeof` 是**运算符**, 不是函数调用 (函数调用会发生在运行时).

### 3.1 `sizeof` 的三个实验 (书上原文)

**实验 1: 传变量名 (指针), 拿不到块大小**

```c
int *x = malloc(10 * sizeof(int));   // 分配 10 个 int, 共 40 字节
printf("%d\n", sizeof(x));           // 打印 4 (32 位) 或 8 (64 位)
```

第一行声明了 10 个整数的数组空间, 没问题. 但第二行 `sizeof()` 返回一个**小值** (32 位机上 4, 64 位机上 8). 原因: 此时 `sizeof()` 以为你在问「**一个指向 int 的指针**有多大」, 而不是「我动态分配了多少内存」.

**实验 2: 静态数组, `sizeof` 如你所愿**

```c
int x[10];
printf("%d\n", sizeof(x));           // 40: 编译器有足够的静态信息
```

此时编译器知道分配了 40 字节, 因为 `x` 是**数组类型**而不是指针.

**实验 3: 字符串, 用 `strlen` 而非 `sizeof`**

```c
// 正确习惯: 为结尾的 '\0' 多留 1 字节
char *s = malloc(strlen(src) + 1);
```

`strlen(s)` 得到字符串长度, **加 1** 是为**字符串结尾字符 (end-of-string character, `'\0'`)** 留位置. 这里用 `sizeof()` 会出错 (若 `src` 是指针, 得到的是指针大小; 若是数组, 得到的可能包含多余空间).

> **TIP: WHEN IN DOUBT, TRY IT OUT (不确定就试一下)** — 若不确定某个例程或运算符的行为, **没有**什么能替代"亲自试一下, 确认它按你预期工作". 读手册与文档有用, 但**实践中的行为**才算数. 写代码测试! 书上说, 他们自己就是靠这个办法核实关于 `sizeof()` 的说法.

### 3.2 强制类型转换 (cast)

`malloc()` 返回**指向 `void` 的指针**. 这是 C 传回一个地址, 让程序员自己决定如何解释的方式. 程序员进一步用 **强制类型转换 (cast)** 帮忙:

```c
double *d = (double *) malloc(sizeof(double));
                      // ↑ 这个 (double *) 就是 cast
```

**cast 并不真的完成什么**, 除了告诉编译器与其他读代码的人: "yeah, I know what I'm doing." (对正确性并非必需 — 现代 C 中 `void *` 可隐式转为对象指针.) 但在 C++ 里必需, 且显式 cast 便于阅读.

---

## 4. §14.3 `free()` 调用 (p.4)

事实证明: **分配**是方程里容易的一半; **知道何时, 如何, 甚至是否**释放才是难的.

要释放不再使用的堆内存, 程序员调用 `free()`:

```c
int *x = malloc(10 * sizeof(int));
...
free(x);
```

**要点**: 该例程只接受**一个参数** — 一个由 `malloc()` 返回的指针. 因此你会注意到: 分配区域的大小**不是由用户传的**, 必须由**内存分配库自己记录**.

> **这就是 `free(p)` 不需要 `free(p, size)` 的原因**: 库在 `malloc` 时把块大小写进了**块头 (header)** 等元数据. 下一章 (Ch.17) 会看到这些元数据的具体布局.

---

## 5. §14.4 常见错误 (Common Errors) (p.4–7)

书上说: 下面这些错误在本科 OS 课里"一再见". **它们全都能编译并运行, 编译器一声不响**. 编译通过是构建正确 C 程序的**必要**条件, 但**远非充分**条件 — 这一点你会 (常常以惨痛方式) 学到.

> 正因为内存管理如此困难, 许多新语言支持**自动内存管理 (automatic memory management)**: 你仍调用类似 `malloc` 的东西 (通常是 `new`) 分配, 但**永不**需要调用释放; 由 **垃圾回收器 (garbage collector)** 判断哪些内存已无引用, 替你释放.

### 5.1 忘记分配内存 (Forgetting To Allocate Memory)

许多例程要求你**先分配**再调用. 例如 `strcpy(dst, src)` 把字符串从源指针拷到目的指针. 不小心就会写成:

```c
// (自拟, 依书中片段补全) unalloc.c: 未分配就写入
#include <stdio.h>
#include <string.h>

int main(void) {
    char *src = "hello";     // 字符串字面量, 只读
    char *dst;               // oops! unallocated: 野指针, 未初始化
    strcpy(dst, src);        // segfault and die
    printf("%s\n", dst);
    return 0;
}
```

**会发生什么**: 很可能触发 **段错误 (segmentation fault)**. 书上用玩笑定义它: 段错误是「你在内存上做了错事, 你这个愚蠢的程序员, 而我很生气」的 fancy 说法.

**正确写法**:

```c
// 正确: 先按长度 +1 分配, 再拷贝
char *src = "hello";
char *dst = (char *) malloc(strlen(src) + 1);   // +1 for '\0'
strcpy(dst, src);                                // work properly
```

或者用 `strdup()`, 一步完成"按长度分配 + 拷贝" (读 `man strdup`).

**为什么这里会崩**: `dst` 是**栈上未初始化的指针**, 内容是不确定的垃圾值. `strcpy` 向该地址写 ⇒ 要么越界写到别的进程/内核空间 (被 MMU 拦下 ⇒ `SIGSEGV`), 要么悄悄破坏自己的数据 (更糟). 这类**非法访存 (illegal memory access)** 由硬件 trap 交给 OS 处理, 机制见 Ch.15 §5 与 Lec10 的保护一节.

### 5.2 分配的内存不够 (Not Allocating Enough Memory)

相关错误: **分配的字节数不够**, 有时叫 **缓冲溢出 (buffer overflow)**. 上例中常见的错法是"几乎留够":

```c
// (自拟, 依书中片段补全) overflow.c: 少一个字节
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(void) {
    char *src = "hello";                     // 5 个字符 + '\0' = 6 字节
    char *dst = (char *) malloc(strlen(src)); // too small! 只给 5 字节
    strcpy(dst, src);                        // 写 6 字节: 越界 1 字节
    printf("%s\n", dst);                     // 可能"看起来正常"
    free(dst);
    return 0;
}
```

**诡异之处 (书上原话的意思)**: 取决于 `malloc` 的实现与许多其他细节, 这个程序**常常看起来正常运行**. 有时 `strcpy` 会写到分配空间末尾**之后的一个字节**, 但"无害" — 也许覆盖了一个不再使用的变量. 有时这类溢出**极其有害**, 事实上是许多**安全漏洞**的根源 [W06]. 还有些情况是 `malloc` 库本来就多给了些空间, 于是程序确实没踩到别人的值, 工作得很好. 另一些情况则真的会 fault 并崩溃.

**教训**: **即使它曾正确运行过一次, 也不代表它正确**.

### 5.3 忘记初始化分配的内存 (Forgetting to Initialize Allocated Memory)

这个错误里, 你**正确调用了** `malloc()`, 但忘了往新分配的数据结构里**填值**. 别这样!

**后果**: 程序最终会遇到**未初始化读 (uninitialized read)** — 从堆上读到一个**值未知**的数据. 谁知道那里原来是什么? 运气好, 某个值让程序还能工作 (比如 0); 运气不好, 某个随机且有害的值.

```c
// (自拟, 依书中片段补全) uninit.c: 读未初始化的堆
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int *a = (int *) malloc(10 * sizeof(int));  // 未初始化: 内容是垃圾
    int sum = 0;
    for (int i = 0; i < 10; i++)
        sum += a[i];                             // uninitialized read
    printf("sum = %d\n", sum);                   // 每次运行可能不同
    free(a);
    return 0;
}
```

**修法**: 用 `calloc()` (自动清零), 或 `memset(a, 0, n * sizeof(int))`, 或**逐个赋值**.

### 5.4 忘记释放内存 (Forgetting To Free Memory)

另一个常见错误叫 **内存泄漏 (memory leak)**: 忘了 `free`. 在**长期运行**的应用或系统 (包括 OS 自身) 里这是**大问题** — 慢慢漏, 最终耗尽内存, 此时只能重启.

```c
// (自拟, 依书中片段补全) leak.c: 每轮漏一块
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    for (int i = 0; i < 1000000; i++) {
        int *p = (int *) malloc(1024 * sizeof(int));  // 每轮 4KB
        p[0] = i;                                     // 用了, 但从不 free
        // free(p);  ← 漏掉这一行
    }
    printf("done\n");   // 短命进程能跑完, 长驻服务会 OOM
    return 0;
}
```

**注意**: 用**垃圾回收语言**也**帮不上**这里 — 若你仍持有某块内存的**引用**, 任何 GC 都**永远不会**释放它, 所以内存泄漏在更现代的语言里**仍是问题**.

**"短命程序不 free 也行"的诱惑**: 程序很短, 马上退出; 进程死时 OS 会收回它的全部分配页, 所以严格说不发生泄漏. 这**确实"能工作"** (见下面 Aside), 但**是坏习惯** — 长期看, 你作为程序员的目标之一是养成**好习惯**: 理解自己在如何管理内存, 并 (在 C 这类语言里) 释放你分配的每一块. 即使你能逃掉, 也**最好**养成"显式分配的每一个字节都显式释放"的习惯.

> **ASIDE: WHY NO MEMORY IS LEAKED ONCE YOUR PROCESS EXITS (进程退出为何不"漏"内存)**
> 系统里有**两层**内存管理. 第一层由 **OS** 做: 进程运行时把内存交给它, 进程退出 (或死亡) 时**收回**. 第二层在**每个进程内部**, 例如堆里你调 `malloc()` / `free()` 的那层. 即使你忘了 `free` (于是堆里"漏"了), OS 在程序结束时仍会**收回该进程的全部内存** (包括 code, stack, 以及这里的 heap). 不管你的堆处于什么状态, 进程一死, OS 就把那些页全收回去 — 所以尽管你没 `free`, **也没有内存真的丢失**.
> 因此对**短命程序**, 泄漏常不造成运行问题 (虽然可能被认为是**糟糕风格**). 但当你写**长期运行的服务** (如 Web 服务器或数据库, 它们**永不退出**), 泄漏就是大得多的问题, 最终会在内存耗尽时崩溃. 当然, 更大的问题是在**一个特定程序内部**泄漏: 那就是 **OS 自身**. 这再次说明: 写内核代码的人干的是最苦的活.

### 5.5 用完之前就释放 (Freeing Memory Before You Are Done With It)

有时程序在**还没用完**内存时就 `free` 了它; 这种错误叫 **悬空指针 (dangling pointer)**, 顾名思义也不是好事.

```c
// (自拟, 依书中片段补全) dangling.c: 释放后继续读
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int *a = (int *) malloc(10 * sizeof(int));
    for (int i = 0; i < 10; i++) a[i] = i;
    free(a);                       // 归还给分配库
    printf("%d\n", a[3]);          // dangling pointer: 未定义行为
    return 0;
}
```

**后果**: 后续使用可能让程序**崩溃**, 也可能**覆盖有效内存** — 例如你 `free()` 之后又 `malloc()` 了别的东西, 分配库把**错误释放的那块**回收再利用, 于是你的旧指针正指向新对象.

### 5.6 重复释放 (Freeing Memory Repeatedly)

程序有时会**多次释放**同一块内存; 这叫 **双重释放 (double free)**. 结果是**未定义 (undefined)** 的.

```c
// (自拟, 依书中片段补全) double-free.c
#include <stdlib.h>

int main(void) {
    int *a = (int *) malloc(10 * sizeof(int));
    free(a);
    free(a);      // double free: 分配库的元数据被破坏
    return 0;
}
```

**为什么危险**: 分配库可能**被搞糊涂**, 做出各种奇怪的事; **崩溃是常见结果**. 现代 `malloc` (glibc) 通常会检测并 `abort`, 但**不要依赖**它.

### 5.7 错误地调用 `free()` (Calling `free()` Incorrectly)

最后要讨论的问题: **错误地**调用 `free()`. 毕竟 `free()` 期望你只传**先前从 `malloc()` 得到的那个指针**. 传别的东西时, 坏事**会且确实会**发生.

```c
// (自拟, 依书中片段补全) bad-free.c: 传数组中间的指针
#include <stdlib.h>

int main(void) {
    int *a = (int *) malloc(10 * sizeof(int));
    free(a + 5);    // invalid free: 不是 malloc 返回的指针
    return 0;
}
```

**同类错误**: 对**栈地址**调用 `free` (`int x; free(&x);`), 对**字符串字面量**调用 `free`, 对**已经 `free` 过**的指针再 `free` (即 5.6). 这类**非法释放 (invalid free)** 危险, 当然要避免.

### 5.8 七类错误总表

| # | 错误 | 英文 | 典型后果 | 修法 |
|---|---|---|---|---|
| 1 | 忘记分配 | forgetting to allocate | segfault / 野指针写 | 先 `malloc` 再写 |
| 2 | 分配不够 | buffer overflow | 静默越界, 安全漏洞 | `strlen + 1`, `n * sizeof(T)` |
| 3 | 忘记初始化 | uninitialized read | 读到垃圾值 | `calloc` / `memset` / 赋值 |
| 4 | 忘记释放 | memory leak | 长驻进程 OOM | 每个 `malloc` 配一个 `free` |
| 5 | 提前释放 | dangling pointer | 崩溃或覆盖新对象 | 用完再 free; free 后置 `NULL` |
| 6 | 重复释放 | double free | 元数据损坏, abort | 只 free 一次; free 后置 `NULL` |
| 7 | 非法释放 | invalid free | 崩溃 / 堆损坏 | 只传 `malloc` 返回的指针 |

### 5.9 工具: valgrind 与 Purify

正因为内存错误如此频繁, 已经发展出一整圈生态工具来帮你找问题. 书上推荐 **Purify** [HJ92] 与 **valgrind** [SN05], 两者都极擅长帮你定位内存问题的来源. 一旦习惯这些强大工具, 你会奇怪自己以前是怎么活下来的.

```bash
# 编译时带调试符号, 便于 valgrind 报出行号
prompt> gcc -g -o leak leak.c
prompt> valgrind --leak-check=yes ./leak
==12345== HEAP SUMMARY:
==12345==     in use at exit: 4,096,000,000 bytes in 1,000,000 blocks
==12345==   definitely lost: 4,096,000,000 bytes in 1,000,000 blocks
```

**怎么读**: `definitely lost` = 确定泄漏 (没有任何指针指向它); `indirectly lost` = 通过某个泄漏的结构间接丢失; `still reachable` = 退出时仍有指针可达 (常可忽略). 对 `dangling.c`, valgrind 会报 **Invalid read**; 对 `bad-free.c`, 报 **Invalid free()**.

**为什么 valgrind 能看见而 `gdb` 看不见**: `gdb` 只能看**崩溃那一刻**的现场; 泄漏与越界往往**不崩溃**. valgrind 把程序放在**合成 CPU (synthetic CPU)** 上跑, 逐条指令检查每次访存是否落在已分配块内, 所以能抓"没崩但错"的访问.

---

## 6. §14.5 底层 OS 支持 (Underlying OS Support) (p.8)

你可能注意到: 我们讨论 `malloc()` / `free()` 时**没谈系统调用**. 原因很简单: 它们**不是系统调用, 而是库调用 (library call)**.

**定义 (库调用 vs 系统调用)**: `malloc` / `free` 由 **C 库 (libc)** 实现, 在用户态的**虚拟地址空间内**切块; 只有当库的**空闲块不够**时, 它才通过**系统调用**向 OS 要更多内存或还回去.

| 接口 | 类型 | 作用 |
|---|---|---|
| `brk(void *addr)` | 系统调用 | 改变**程序断点 (program break)**, 即**堆末尾**的位置; 参数是新断点地址; 新断点更大则堆变大, 更小则堆变小 |
| `sbrk(intptr_t inc)` | 系统调用 | 传**增量** (不是绝对地址), 其余类似 |
| `mmap(...)` | 系统调用 | 建立**匿名内存区 (anonymous memory region)** — 不与任何文件关联, 而与**交换空间 (swap space)** 关联; 这块内存可当堆用 |

**两条硬规则**:

1. **绝不要直接调用 `brk` 或 `sbrk`**. 它们由**内存分配库**使用; 你若自己用, 很可能把某处**搞得 (可怕地) 出错** — 库以为堆尾在 A, 你却把它挪到 B.
2. 应用层坚持用 `malloc()` / `free()` (以及 `calloc` / `realloc`).

**`mmap` 的两副面孔**: 既可以**映射文件** (共享库就是这么加载的), 也可以建**匿名区** (大块 `malloc` 常走这条路). 匿名区的页在内存压力下可被换出到 swap, 回来时内容仍在 (这与文件映射不同). 细节在虚拟内存后续章节.

```c
// mmap 匿名区的典型用法 (仅示意, 应用层一般不需要)
#include <sys/mman.h>
size_t size = 1 << 20;                // 1MB
void *p = mmap(NULL,                  // 让内核选地址
               size,                  // 字节数 (按页向上取整)
               PROT_READ | PROT_WRITE,// 可读写
               MAP_PRIVATE | MAP_ANONYMOUS, // 私有 + 匿名
               -1, 0);                // 无文件
if (p == MAP_FAILED) { /* 失败 */ }
// 用完: munmap(p, size);
```

**命题 14.1 (`malloc` 不保证清零) (自拟) (malloc does not zero memory)**
**假设**: 使用 POSIX `malloc`; 该块来自之前被 `free` 的堆内存或刚从 OS 映射来的页.
**结论**: `malloc` 返回的块内容**不确定**; 不能假设它是 0.
**证明**: `malloc` 的契约只承诺"一块至少 `size` 字节, 可读写, 不与在用块重叠"的空间. 为了**效率**, 分配库**不会**清零: 复用空闲块时清零是纯开销; 从 OS 新映射的页虽通常是**零页 (zero page)**, 但一旦复用就不再保证. 因此内容取决于历史, 契约上不确定. $\blacksquare$
**注**: 需要零就用 `calloc`, 它显式承诺清零 (实现上可复用零页, 因此常常**不比** `malloc` 慢).

**命题 14.2 (泄漏的判定标准) (自拟) (definition of a leak)**
**假设**: 进程在时刻 $t$ 之后不再持有指向块 $B$ 的任何指针 (含寄存器, 栈, 全局, 其他堆块内的指针).
**结论**: $B$ 永远无法被程序释放, 也永远无法再被访问; 这块空间即**泄漏**, 且它是**不可恢复**的 (直到进程退出).
**证明**: C 的 `free` 需要指针作为唯一参数; 若不存在任何指向 $B$ 的指针, 则任何 `free(p)` 调用都不可能以 $B$ 为对象 (传其他值只会造成非法释放). 而访问也一样需要指针. 于是 $B$ 既不能被读写, 也不能被归还, 只能等 OS 在进程终止时统一收回. $\blacksquare$
**推论**: GC 语言里"仍持有引用"同理 — 只要引用在, 收集器就认为它可达, 不会释放.

---

## 7. §14.6 其他调用 (Other Calls) (p.8–9)

内存分配库还支持几个调用.

| 调用 | 原型 (简化) | 语义 |
|---|---|---|
| `calloc` | `void *calloc(size_t nmemb, size_t size)` | 分配 `nmemb * size` 字节, **并清零**; 避免"以为已清零却忘初始化"的错误 |
| `realloc` | `void *realloc(void *ptr, size_t size)` | 把 `ptr` 指向的块改为 `size` 字节: **可能搬新家**, 拷贝旧内容, 返回**新指针** |

### 7.1 `realloc` 的三个坑

1. **返回值必须接住**: `p = realloc(p, n);` 若失败返回 `NULL`, **原块仍然有效**; 直接 `p = realloc(p, n)` 会**丢掉**旧指针 ⇒ 泄漏. 正确写法用临时变量:
   ```c
   void *tmp = realloc(p, new_size);
   if (tmp == NULL) { /* 原块还在, 处理失败 */ }
   else p = tmp;
   ```
2. **可能搬家**: `realloc` 常在原地扩展; 但若后面没空间, 它会**分配新块 + 拷贝 + 释放旧块**. 于是**任何指向旧块内部的指针都会失效**.
3. **`realloc(p, 0)`** 的行为依实现而异 (可能等价 `free(p)` 并返回 `NULL`), 不要依赖.

### 7.2 用 `realloc` 做可增长数组 (vector)

Homework 第 8 题要求写一个 vector 风格的动态数组, 并与链表对比.

```c
// vector.c -- (自拟, Homework 第 8 题要求) 用 realloc 实现可增长数组
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    int *data;       // 指向堆上的元素数组
    size_t size;     // 当前元素个数
    size_t cap;      // 当前容量 (元素个数)
} vec_t;

static void vec_init(vec_t *v) {
    v->data = NULL;  // 空 vector: 第一次 push 才分配
    v->size = v->cap = 0;
}

static void vec_push(vec_t *v, int x) {
    if (v->size == v->cap) {                  // 满了: 扩容
        size_t newcap = (v->cap == 0) ? 4 : v->cap * 2;   // 倍增
        int *tmp = realloc(v->data, newcap * sizeof(int));
        if (tmp == NULL) { perror("realloc"); exit(1); }
        v->data = tmp;                        // 必须接住返回值
        v->cap  = newcap;
    }
    v->data[v->size++] = x;                   // 追加
}

static void vec_free(vec_t *v) {
    free(v->data);                            // data 可能为 NULL: free(NULL) 合法
    v->data = NULL;
    v->size = v->cap = 0;
}

int main(void) {
    vec_t v; vec_init(&v);
    for (int i = 0; i < 100; i++) vec_push(&v, i);
    printf("size = %zu, cap = %zu, last = %d\n", v.size, v.cap, v.data[99]);
    vec_free(&v);                             // 每个 malloc/realloc 都有对应释放
    return 0;
}
```

**与链表对比**:

| 维度 | 动态数组 (`realloc`) | 链表 |
|---|---|---|
| 随机访问 | $O(1)$ | $O(n)$ |
| 尾部插入 (均摊) | $O(1)$ | $O(1)$ (有尾指针) |
| 中间插入 | $O(n)$ (搬移) | $O(1)$ (改指针) |
| 空间开销 | 可能**浪费** (容量 > 大小) | 每节点一个指针 |
| 局部性 | 好 (连续) | 差 (散落) |
| 扩容代价 | 偶尔 $O(n)$ 拷贝, **均摊 $O(1)$** | 无扩容概念 |

**命题 14.3 (倍增扩容的均摊代价) (自拟) (amortized cost of doubling)**
**假设**: vector 初始容量为 1, 每次满时容量**翻倍**, 单次元素拷贝代价为常数.
**结论**: 连续 $n$ 次 `push` 的总拷贝代价为 $O(n)$, 故每次 `push` 的**均摊 (amortized)** 代价为 $O(1)$.
**证明**: 设第 $k$ 次扩容后容量为 $2^k$. 总拷贝量为 $\sum_{k=0}^{\lceil \log_2 n \rceil} 2^k \le 2^{\lceil \log_2 n \rceil + 1} \le 4n$, 即 $O(n)$. 除以 $n$ 次操作, 均摊 $O(1)$. $\blacksquare$
**注**: 若每次只加**固定常数**容量, 拷贝量变成 $\sum_{k} k = \Theta(n^2)$, 均摊退化为 $O(n)$ — 这是"为什么必须倍增"的定量理由.

---

## 8. §14.7 小结 (Summary) (p.9)

我们介绍了处理内存分配的若干 API. 和往常一样, 这里只覆盖了基础; 更多细节在别处: 读 **K&R 的 C 书** [KR88] 与 **Stevens** [SR05] 第 7 章. 关于如何自动检测并**修好**这类问题, 见 Novark et al. [N+07] (Exterminator) — 该文也有一份常见问题的漂亮总结.

**本章的"世界观"** (比 API 重要):

1. **两层管理**: OS 管"页", 库管"块". 这解释了"进程退出不泄漏"与"再大的堆也只是虚拟地址".
2. **所有权 (ownership)**: 谁 `malloc`, 谁 `free`; 跨模块传递指针时, **所有权必须写进约定**, 否则必漏或双重释放.
3. **未定义行为不是"随便"**: 越界 / 悬空 / 双重释放都可能**今天没事, 明天崩**, 且可被攻击者利用.

---

## 9. Homework (Code): 九个练习 (p.11–12)

教材 Homework 让你**先写 buggy 程序 (有趣!)**, 再用工具找 bug, 然后体会工具之强大. 工具是调试器 (**gdb**) 与内存错误检测器 **valgrind** [SN05].

| 题 | 要求 | 预期观察 |
|---|---|---|
| 1 | 写 `null.c`: 整型指针置 `NULL` 后解引用 | 运行时 **segfault** |
| 2 | 加 `-g` 编译, `gdb ./null` 后 `run` | gdb 显示停在出错行, 可 `bt` 回溯 |
| 3 | `valgrind --leak-check=yes ./null` | 报 **Invalid read/write of size 4** + 地址 |
| 4 | `malloc` 后忘 `free` 就退出 | 程序正常结束; gdb 看不出问题; valgrind 报 **definitely lost** |
| 5 | `malloc` 100 个 `int`, 写 `data[100] = 0` | 可能"正常"; valgrind 报 **Invalid write of size 4** |
| 6 | `free` 后再读某元素 | 可能正常返回旧值; valgrind 报 **Invalid read** |
| 7 | 把数组**中间**的指针传 `free` | 可能崩; 需要工具 (valgrind / glibc 的 `abort`) |
| 8 | 用 `realloc` 实现 vector, 与链表比性能 | 见 §7.2; 用 valgrind 找泄漏 |
| 9 | 继续熟悉 gdb / valgrind | 目标: 成为 UNIX/C 环境的专家级调试者 |

**`null.c` 的参考实现** (第 1 题):

```c
// null.c -- (自拟, Homework 第 1 题)
#include <stdio.h>

int main(void) {
    int *p = NULL;      // 明确的空指针
    printf("%d\n", *p); // 解引用: SIGSEGV
    return 0;
}
```

**第 5 题的细节**: `data[100]` 是第 **101** 个元素 (下标从 0 起). 越界 4 字节. 为什么"常常不崩": 分配库的块头/对齐填充就在旁边, 那个字节可能落在**填充区**里, 于是程序"活着但已损坏". 这也解释了为什么这类 bug 能被攻击者利用 (覆盖堆元数据 ⇒ 任意写).

**第 7 题**: `free(a + 5)` 里的指针**不是** `malloc` 返回的地址. 分配库要靠块头找到元数据; 传错地址会读到垃圾元数据 ⇒ 崩溃或堆损坏. 有些实现直接 `abort`.

---

## 10. 与 COMP3230 的衔接

| 本章 | 衔接点 | 说明 |
|---|---|---|
| §14.4 越界/非法访存 | Lec10 保护; Ch.15 bounds | 硬件 trap → OS 处理; 用户态表现为 `SIGSEGV` |
| §14.5 `brk` / `mmap` | Ch.17 空闲空间管理 | 库如何在堆内切块 (分割/合并/隐式链表) |
| §14.5 匿名映射 | Ch.21–22 换页 | 匿名页可被换出到 swap; 内容与文件映射不同 |
| §14.1 栈/堆 | Ch.13 地址空间 | heap 向高, stack 向低; 本讲义的 Fig 13.3 |
| §14.3 `free` 不传大小 | Ch.17 | 大小记在块头, 这决定了元数据开销 |
| §14.6 `realloc` | 数据结构课 | 均摊分析, 几何增长 |

**一句话**: 本章是**用户态视角** (`malloc` 怎么用); Ch.17 是**实现视角** (库怎么在堆里切块); Ch.21–22 是**系统视角** (页从哪来, 不够了怎么办).

---

## 11. 易错对照

| 写法 | 错在哪 | 正确写法 |
|---|---|---|
| `char *dst; strcpy(dst, src);` | 未分配 | `malloc(strlen(src)+1)` |
| `malloc(strlen(src))` | 少 `'\0'` | `malloc(strlen(src) + 1)` |
| `malloc(10 * sizeof(int))` 后直接读 | 未初始化 | `calloc` / `memset` / 赋值 |
| `sizeof(ptr)` 当数组大小 | 拿到指针大小 | 自己记 `n`, 或 `sizeof(array)` (仅数组类型) |
| `p = realloc(p, n)` | 失败时丢旧指针 | 用临时变量接住 |
| `free(a + 5)` | 非 `malloc` 返回值 | 传原指针 |
| `free(p); free(p);` | 双重释放 | 只释放一次; 释放后置 `NULL` |
| 函数返回局部数组的地址 | 栈帧已失效 | 用 `malloc` 或调用者传缓冲区 |
| 泄漏后靠"进程会退出" | 长驻服务会 OOM | 每个分配配一个释放 |

---

## 12. 术语对照

| 中文 | English | 含义 / 本章位置 |
|---|---|---|
| 栈内存 | stack memory | 编译器自动管理; §14.1 |
| 自动内存 | automatic memory | 栈内存的别名; §14.1 |
| 堆内存 | heap memory | 程序员显式管理; §14.1 |
| 分配 / 释放 | allocate / deallocate | `malloc` / `free`; §14.2–14.3 |
| 强制类型转换 | cast | `(double *) malloc(...)`; §14.2 |
| 编译期运算符 | compile-time operator | `sizeof`; §14.2 |
| 字符串结尾符 | end-of-string character | `'\0'`; §14.2 |
| 缓冲区溢出 | buffer overflow | 分配不够; §14.4 |
| 未初始化读 | uninitialized read | 读垃圾值; §14.4 |
| 内存泄漏 | memory leak | 忘 `free`; §14.4 |
| 悬空指针 | dangling pointer | 释放后仍使用; §14.4 |
| 双重释放 | double free | 重复 `free`; §14.4 |
| 非法释放 | invalid free | 传错指针; §14.4 |
| 垃圾回收器 | garbage collector | 自动回收无引用内存; §14.4 |
| 库调用 | library call | `malloc` 的真实身份; §14.5 |
| 程序断点 | program break | 堆的末尾地址; §14.5 |
| 匿名内存区 | anonymous memory region | `mmap` 建立, 可与 swap 关联; §14.5 |
| 交换空间 | swap space | 换出页的去处; §14.5 |
| 零页 | zero page | 新映射页的初值; §14.5 |
| 均摊代价 | amortized cost | 倍增扩容 $O(1)$; §7.2 |
| 合成 CPU | synthetic CPU | valgrind 的执行模型; §5.9 |

---

## 13. 自检清单

1. 能说出栈与堆在**管理者 / 生命周期 / 速度**上的三点差别.
2. 能解释 `int *x = malloc(sizeof(int))` 这一行里**两次**分配各在哪.
3. 能解释 `free(p)` 为什么不需要大小; 大小到哪去了.
4. 能默写**七类错误**的英文名, 并为每类写一个 3 行以内的触发例子.
5. 能说明"进程退出后不泄漏"的**两层内存管理**理由, 以及它为什么**不**适用于内核与长驻服务.
6. 能解释 `sizeof(x)` 在 `int *x` 与 `int x[10]` 上结果不同的原因.
7. 能写出 `realloc` 的**安全**调用模式, 并说明为什么直接赋值有泄漏风险.
8. 能证明倍增扩容的**均摊**代价是 $O(1)$ (命题 14.3).
9. 能用 valgrind 的三个关键输出 (`Invalid read` / `Invalid free` / `definitely lost`) 反推错误类型.
10. 能说清 `malloc` 与 `brk` / `mmap` 的层次关系, 以及为什么应用层不能直接玩 `brk`.
