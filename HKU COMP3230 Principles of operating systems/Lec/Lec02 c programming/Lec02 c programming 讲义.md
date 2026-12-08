# C Programming — C 语言与系统编程接口

- **来源**: `Lec/Lec02 c programming/Lec02 c programming.pdf` (**28 页**, 逐页覆盖)
- **课程**: COMP3230B Principles of Operating Systems
- **ILO / 必读**: slides **未列** ILO 与 required reading (只有 p.3 的三个在线参考). 本讲不直接对应某个 ILO, 而是服务 **ILO4 (Practicability)** 与后续所有需要读/写 C 代码的讲次
- **本讲位置**: 第 2 讲, 在 Lec01 课程导论之后, Lec03 OS 导论之前
- **承接与引出**: 承接「你已会用 Python 写程序」这一前提, 补上 **C** 与 **UNIX 系统编程 (systems programming)** 的语法与接口; 引出 Lec03 的**系统调用 (system call)**, Lec04 的 `fork`/`exec`/`wait`, Lec07 的 **Pthread**, Lec08 的互斥锁
- **配套代码**: 同目录 `code example/` 下 `cpu.c`, `mem.c`, `io.c`, `threads.c`, `threads_mutex.c`, `Makefile`, `README.md`; 本文 §16 全文收录并逐段解释

> 本讲以**语言与库的约定 (convention)** 为主: 函数原型, 返回值, 缓冲区边界, 参数传递方式. 这些约定在 C 标准与 POSIX 里是**定义**, 不需要「证明」; 但由它们推出的**可观察行为** (输出长度, 返回值, 越界后果, 竞态结果) 是可以推导并计算的, 本文对这类结论给证明或证明思路. 术语在本文内首次出现时标英文. 页码指源 PDF 页脚页码.

---

## 0. 一页速览

| 主题 | 必须会的东西 | 页码 |
|---|---|---|
| 为何用 C | OS 用 C/汇编实现; 指针, 手动内存, 无运行时 | p.4 |
| 结构与编译 | `gcc x.c -o x`; 预处理 $\to$ 编译 $\to$ 汇编 $\to$ 链接 | p.5 |
| `printf` | 格式串, `%d %f %s %c`, 宽度 `%4d`, 精度 `%.2f`, 返回输出字节数 | p.6–7 |
| `scanf` | 必须传地址 `&`; 返回成功赋值项数 | p.8 |
| `sprintf` | 与 `printf` 同格式化, 但写入字符数组; 无边界检查 | p.9 |
| 兼容性 | 声明必须在语句前 (C89); `for (int i...)` 在 C89 非法 | p.10–12 |
| 字符串 | 无 `string` 类型; `char` 数组 + `'\0'`; `<string.h>` | p.13 |
| `strtok` | 按分隔符切 token; 首次传串, 之后传 `NULL`; 破坏原串 | p.14 |
| 动态内存 | `malloc`/`calloc` + `free`; 先分配再写; `void *` | p.15–16 |
| 参数传递 | 只有传值; 用指针模拟引用 | p.17 |
| 文件流 | `FILE *`, `fopen`/`fgets`/`fprintf`/`fclose` | p.18–20 |
| 文件描述符 | `open`/`read`/`write`/`close`; flags 位或; `mode` 仅 `O_CREAT` 时有效 | p.21–23 |
| `man` | `man fork`, `man -f open`, `man 2 open` | p.24–25 |
| 命令行 | `argc`/`argv`; `argv[0]` 是程序名 | p.26–27 |
| 布尔 | `0`/`NULL` 为假; C99 `<stdbool.h>` 的 `bool`/`true`/`false` | p.28 |

---

## 1. 本讲定位与参考 (p.2–4)

### 1.1 目录四块 (p.2)

slides 的 Contents 只有四项, 本讲义按它组织:

1. **Formatted I/O** (格式化输入输出)
2. **Compatibility** (兼容性)
3. **C string and dynamic memory** (字符串与动态内存)
4. **File I/O** (文件输入输出)

在这四块之外, 本文把 slides 中零散的 **参数传递**, **`man` 命令**, **命令行参数**, **Boolean** 也各立一节, 因为它们都出现在 slides 里且都直接影响后续实验与作业.

### 1.2 三个参考 (p.3)

| 参考 | 地址 | 用途 |
|---|---|---|
| *Programming in C — UNIX System Calls and Subroutines using C*, A. D. Marshall | http://www.cs.cf.ac.uk/Dave/C/CE.html | 系统调用与库函数的入门讲解 |
| The GNU C Library | http://www.gnu.org/software/libc/manual/html_node/index.html | glibc 的权威手册, 查函数语义 |
| *The C Book* | http://publications.gbdirect.co.uk/c_book/ | 语言本身的系统教材 |

**结论 (自拟)**: 这三个参考各有分工, 不能互相替代.

**证明思路**: 语言语法问题 (声明位置, 类型转换) 查 *The C Book*; 库函数 (printf, fopen) 的具体行为查 glibc manual; 「系统调用怎么用, 返回值怎么判」查 Marshall 的教程. 三者覆盖「语法 - 库 - 系统」三层, 缺一层就会在遇到具体问题时找不到权威答案. $\blacksquare$

### 1.3 为什么 OS 用 C 写 (p.4)

slides 的原话: 多数 OS 用**较低级语言 (low-level language)** 实现; **C** 与 **assembly (汇编)** 是常见选择; 你已有 Python 基础, 这里给 C 的概览.

**定义 1.1 (系统编程 (systems programming))**: 编写**直接与 OS 内核, 系统调用, 硬件资源打交道**的程序. 与「应用编程」相比, 它更关心内存布局, 资源生命周期, 错误码, 而较少依赖框架与运行时.

**定义 1.2 (汇编 (assembly))**: 与机器指令近似一一对应的符号化语言. 它没有可移植性, 但能精确控制寄存器与指令.

#### 命题 1.1 (自拟) — OS 选 C 的三个硬性理由

- **假设**: OS 内核需要 (i) 按字节/按位访问任意物理地址与设备寄存器; (ii) 在中断处理等路径上有**可预测的, 常数级**的时间开销; (iii) 同一份源码能编译到多种 CPU 架构.
- **结论**: C 同时满足这三条; Python 一条都不满足.
- **证明**:
  - (i) C 的指针可以直接持有地址并解引用, 且允许 `volatile` 标注设备寄存器; Python 的对象不暴露地址, 变量是名字绑定.
  - (ii) C 没有垃圾回收 (garbage collection, GC), 没有异常展开, 函数调用与循环的开销可静态估算; Python 的每次操作都要经过解释器与对象协议, 且 GC 的停顿不可控.
  - (iii) C 标准只规定抽象机器语义, 由各平台编译器生成目标代码; 汇编则与指令集绑定. 因此 C 是「足够低级以控制硬件, 又足够高级以可移植」的唯一常见选择.
  - 三条都满足, 故结论成立. $\blacksquare$
- **注**: C 不是唯一选择 (历史上也有用 Modula-2, Ada, 现代有 Rust 写部分内核), 但 slides 说的是「common choices」, 与命题不冲突.

#### 命题 1.2 (自拟) — 不能用 Python 写 OS 的核心循环依赖

- **假设**: Python 程序的运行依赖 CPython 解释器, 而解释器本身是一个运行在 OS 上的进程.
- **结论**: 若 OS 内核用 Python 实现, 则「运行内核」需要「先有 OS 提供进程与内存」, 形成循环依赖, 无法自举 (bootstrap).
- **证明**: 执行任何 Python 字节码都需要解释器已加载并可运行; 解释器的加载与运行需要内核提供地址空间, 调度, 系统调用. 若内核本身就是 Python 字节码, 则加载它又需要内核. 这是一个没有基底的递归, 在有限步内无法启动. 而 C 编译出的机器码可以由引导加载程序 (bootloader) 直接装入并跳转执行, 不需要任何运行时. $\blacksquare$
- **推论**: 「用 Python 写 OS」只能写成**跑在别的 OS 上的模拟器**, 不能写成真内核.

### 1.4 C 与 Python 的对照 (便于迁移)

| 维度 | C | Python |
|---|---|---|
| 类型 | 静态, 编译期检查 (弱类型, 可隐式转换) | 动态, 运行期检查 |
| 内存 | 手动 (`malloc`/`free`) | 自动 (引用计数 + GC) |
| 执行 | 编译为机器码, 直接运行 | 解释字节码, 有解释器 |
| 字符串 | `char` 数组 + `'\0'` | `str` 对象, 不可变 |
| 数组 | 连续内存, **不检查越界** | 列表对象, 越界抛异常 |
| 错误 | 返回错误码 / `errno` | 异常 |
| 编译 | `gcc` | 无需编译 (但有字节码缓存) |

**结论 (自拟, 附证明思路)**: C 把「正确性责任」从运行时转移到程序员, 换来的是可预测的开销与对内存的直接控制.

**证明思路**: 上表每一行的 C 侧都缺少运行时检查 (越界, 空指针, 类型), 因此同样的错误在 C 里可能静默产生垃圾数据, 在 Python 里会立刻抛异常. 少掉的检查正是少掉的开销; 而 OS 需要的恰恰是「没有隐藏开销」. 这是一次明确的取舍, 不是 C 的缺陷. $\blacksquare$

---

## 2. 程序结构与编译 (p.5)

### 2.1 最小程序 (p.5 原文)

```c
// Example1.c
#include <stdio.h>
int main()
{
printf( "Beware the differences between C & C++ !!\n" );
getchar();
return 0;
}
```

逐行说明:

| 行 | 作用 |
|---|---|
| `#include <stdio.h>` | 预处理指令: 把标准 I/O 的**声明**插入本文件, 使 `printf`, `getchar` 有原型可查 |
| `int main()` | 程序入口. 返回 `int` 给运行环境 (退出状态) |
| `printf(...)` | 向**标准输出 (standard output, stdout)** 写一串字符 |
| `getchar()` | 从**标准输入 (standard input, stdin)** 读一个字符; 此处用于**暂停**, 等用户按键后才退出 (方便看输出) |
| `return 0;` | 返回退出状态 0, 约定表示成功 |

**编译与运行 (p.5)**:

```bash
gcc Example1.c -o example1
./example1
```

- `-o example1` 指定**输出文件名**; 省略时默认 `a.out`.
- `./` 表示「当前目录」; 不加 `./` 时 shell 只在 `PATH` 里找, 找不到当前目录的可执行文件.

### 2.2 从源码到可执行文件: 四个阶段

**定义 2.1 (翻译单元 (translation unit))**: 一个 `.c` 文件连同它 `#include` 进来的所有头文件内容, 经预处理后形成的整体.

**定义 2.2 (目标文件 (object file))**: 编译后但尚未链接的机器码文件, 扩展名通常 `.o`; 其中的外部符号 (如 `printf`) 还未解析.

#### 命题 2.1 (自拟) — 四个阶段的输入输出类型

- **假设**: 使用 GCC 工具链; 源文件 `hello.c`; 不启用优化.
- **结论**: 流程为
  $$
  \texttt{hello.c}\ \xrightarrow{\text{预处理}}\ \texttt{hello.i}\ \xrightarrow{\text{编译}}\ \texttt{hello.s}\ \xrightarrow{\text{汇编}}\ \texttt{hello.o}\ \xrightarrow{\text{链接}}\ \texttt{a.out}.
  $$
  每一步的产物类型分别是: 展开后的 C 源码, 汇编源码, 目标文件, 可执行文件.
- **证明**: 预处理只做文本替换 (宏展开, 头文件插入, 条件编译), 输出仍是 C 源码, 故 `.i` 是 C; 编译把 C 翻译成汇编, 故 `.s` 是汇编; 汇编器把汇编翻成机器码并打包成**可重定位 (relocatable)** 目标文件, 故 `.o` 是机器码但地址未定; 链接器解析外部符号并把多个 `.o` 与库合并, 分配最终地址, 故输出是可执行文件. 四步的产物层次严格递进, 不能跳步 (例如没有 `.o` 就无法把多个源文件合起来链接). $\blacksquare$
- **可验证的做法**:

```bash
gcc -E hello.c -o hello.i     # 只做预处理
gcc -S hello.c -o hello.s     # 只做到汇编
gcc -c hello.c -o hello.o     # 只做到目标文件
gcc hello.o -o hello          # 只做链接
gcc -save-temps hello.c       # 一次留下全部中间文件
```

- **为何要知道**: PA 里常出现「undefined reference to `xxx`」 — 这是**链接**阶段错, 不是编译错; 说明声明有 (头文件), 定义没有 (没链接对应的 `.c` 或库). 与之相对, 「implicit declaration of function」是**编译**阶段错.

### 2.3 `main` 的返回值与退出状态

**定义 2.3 (退出状态 (exit status))**: 进程结束时交给父进程 (或 shell) 的整数, 用来表示成功/失败. 约定 0 为成功, 非 0 为失败.

#### 命题 2.2 (自拟) — 只有低 8 位可见

- **假设**: `main` 返回 `int`; 父进程用 `waitpid` 取得 `status` 并用 `WEXITSTATUS(status)` 读取.
- **结论**: 可观察的退出状态是返回值的低 8 位, 即 `返回值 & 0xFF`; 因此 `return 256` 与 `return 0` 不可区分.
- **证明**: POSIX 规定 `wait` 系列把退出状态编码进 `status` 的若干位, 其中 `WEXITSTATUS` 只取 8 位. 对 256 取低 8 位: $256 = 2^8$, 二进制为 $1\,0000\,0000$, 低 8 位全 0, 故 `WEXITSTATUS` 得 0. 同理 257 得 1, 511 得 255, 512 得 0. $\blacksquare$
- **验证**: 在 shell 里运行程序后, 用 `echo` 打印上一条命令的**退出状态变量** (shell 里写作问号), 看到的就是这 8 位.
- **实践含义**: 返回错误码时用 $1..255$; 不要用 256 表示「另一种失败」. 也解释了为什么 `null_dereference.c` 被信号杀死时 shell 报告的退出状态是 **139**: 那是「128 + 信号号 11」的 shell 约定, 不是程序自己返回的值 (见 Lec03 命题 21.1).

### 课堂练习 2.1 (自拟) — 预测输出与退出码

- **题面**: 把 Example1.c 的 `return 0;` 改成 `return 257;`, 编译运行, 在 shell 里打印退出状态, 得到什么?
- **解**: $257 = 256+1$, 低 8 位是 1, 故 shell 看到的退出状态为 `1`.
- **要点**: 先算 `返回值 mod 256`, 再看 shell 是否把「被信号杀死」的 128+n 约定叠加进来 (本题没有信号, 不叠加).

---

## 3. 格式化输出: `printf` (p.6–7)

### 3.1 原型与语义 (p.6)

slides 给的原型:

```c
int printf(char *format, arg list ...)
```

标准 C 里的原型是:

```c
#include <stdio.h>
int printf(const char *format, ...);
```

**差异说明 (slides/PDF 问题)**: slides 把参数写成 `char *format` 且用 `arg list ...` 描述可变参数; 标准写法是 `const char *format, ...`. `const` 表示 `printf` 不会修改格式串; 省略 `const` 在 C 里仍能编译 (字符串字面量转 `char *` 只是 deprecated), 但用 `-Wwrite-strings` 会报警告. 考试写原型时以标准为准.

**定义 3.1 (格式串 (format string))**: `printf` 的第一个参数, 由普通字符与**转换说明 (conversion specification)** 组成; 普通字符原样输出, 转换说明从后续参数取值并按规则格式化.

**定义 3.2 (可变参数函数 (variadic function))**: 参数个数不固定的函数, 用 `...` 表示可变部分, 用 `stdarg.h` 的 `va_list`/`va_start`/`va_arg` 读取.

**定义 3.3 (标准输出 (standard output))**: 进程启动时已打开的输出流, 文件描述符为 1; 默认连到终端, 可被 shell 重定向到文件. `printf` 永远写到 stdout.

**函数行为 (slides p.6)**: 按格式串把参数列表打印到标准输出; 第一个参数是描述其余参数格式的字符串; 细节查 `man 3 printf`.

#### 命题 3.1 (自拟) — 返回值是「写出的字节数」

- **假设**: `printf` 成功执行, 没有输出错误 (如磁盘满, 管道关闭).
- **结论**: 返回值为写入的**字符 (字节) 数**, 不含结尾的 `'\0'` (本来也不写 `'\0'`); 出错时返回负值.
- **证明**: `man 3 printf` 规定 "return the number of characters printed (excluding the null byte used to end output to strings)". 因为 `printf` 不写结尾空字符, 计数就是可见字符数. 例: `printf("abc")` 返回 3; `printf("%d", 12345)` 返回 5; `printf("")` 返回 0. 出错 (如 `EOF`) 返回负值. $\blacksquare$
- **用处**: 可以用返回值检查「是否全部写出」, 也是理解 `sprintf` 返回值 (写入字符数) 的基础.

### 3.2 转换说明 (p.7)

slides 只列了四个, 实际常用的还有:

| 说明 | 期望参数类型 | 输出形式 | 例 |
|---|---|---|---|
| `%d` | `int` | 十进制有符号整数 | `printf("%d", -42)` $\to$ `-42` |
| `%u` | `unsigned int` | 十进制无符号整数 | `printf("%u", 42u)` $\to$ `42` |
| `%x` | `unsigned int` | 十六进制小写 | `printf("%x", 255)` $\to$ `ff` |
| `%f` | `double` | 定点小数, 默认 6 位 | `printf("%f", 3.5)` $\to$ `3.500000` |
| `%e` | `double` | 科学计数法 | `printf("%e", 1234.5)` $\to$ `1.234500e+03` |
| `%g` | `double` | 自动选 `%f` 或 `%e`, 去掉尾零 | `printf("%g", 0.0001)` $\to$ `0.0001` |
| `%s` | `char *` | 字符串, 直到 `'\0'` | `printf("%s", "hi")` $\to$ `hi` |
| `%c` | `int` (提升后的 `char`) | 单个字符 | `printf("%c", 'A')` $\to$ `A` |
| `%%` | 无 | 一个字面 `%` | `printf("100%%")` $\to$ `100%` |

**定义 3.4 (字段宽度 (field width) 与精度 (precision))**: `%` 与转换字符之间可以写

$$
\%\ \underbrace{[flags]}_{\text{如 }-}\ \underbrace{[width]}_{\text{最小宽度}}\ \underbrace{.[precision]}_{\text{小数位数或最大字符数}}\ \text{conversion}
$$

- `width` 是**最小**输出宽度, 不足时**右对齐补空格**; `-` 标志改为左对齐.
- `precision` 对 `%f` 是小数点后位数, 对 `%s` 是**最多输出**的字符数.

**易混**: `%4d` 的 4 不是「最多 4 位」, 而是「至少占 4 列」. 若数字本身更长, 会**原样输出**, 不截断 (命题 3.2).

### 3.3 p.7 的例子算到底

**slides 原文**:

```c
int abc = 10;
float efg = 6.54321;
printf("integer is: %4d, float is: %.2f, string is: \" %s \" \n", abc, efg, "So what");
```

**逐项格式化**:

| 转换 | 参数 | 结果 | 说明 |
|---|---|---|---|
| `%4d` | `10` | `  10` (2 个空格 + `10`) | 宽度 4, 数字 2 位, 左补 2 空格 |
| `%.2f` | `6.54321` | `6.54` | 保留 2 位小数, 第 3 位是 3, 舍去 |
| `\" %s \"` | `"So what"` | `" So what "` | `\"` 是转义的双引号, 前后各一个空格 |

**完整输出串** (用 `·` 表示空格以便看清):

```text
integer is:··10, float is: 6.54, string is: " So what "·
```

注意最后引号之后还有**一个空格**, 然后才是换行 — 它来自格式串里的 `\" \n` 中 `\"` 与 `\n` 之间的那个空格.

**输出长度 (算到底)**: `printf` 返回 **58**. 按段相加:

$$
\underbrace{12}_{\text{"integer is: "}}+\underbrace{4}_{\%4d}+\underbrace{2}_{\text{", "}}+\underbrace{10}_{\text{"float is: "}}+\underbrace{4}_{6.54}+\underbrace{2}_{\text{", "}}+\underbrace{11}_{\text{"string is: "}}+\underbrace{13}_{\text{引号段 + 空格 + 换行}}=58.
$$

其中各段长度: `integer is: ` 12; `%4d` 输出 4; `, ` 2; `float is: ` 10; `6.54` 4; `, ` 2; `string is: ` 11; `" So what " ` 12; `\n` 1. 验算: $12+4=16$, $+2=18$, $+10=28$, $+4=32$, $+2=34$, $+11=45$, $+12=57$, $+1=58$. ✓

**结论**: 眼睛数空格最容易漏掉行尾空格; 用「分段 + 逐段核对」, 并以 `printf` 的返回值为准做实测.

#### 命题 3.2 (自拟) — 宽度是下界, 不会截断

- **假设**: 用 `%wd` 打印整数 $n$, $w$ 为字段宽度, 数字的十进制位数为 $L$ (含负号).
- **结论**: 输出长度为 $\max(w,L)$; 当 $L>w$ 时原样输出, 当 $L\le w$ 时左补 $w-L$ 个空格.
- **证明**: C 标准规定字段宽度是**最小**宽度, 不是最大; 若转换结果短于宽度, 用空格填充 (默认右侧对齐, 即左补); 若长于宽度, 不截断. 因此长度取两者较大值, 填充量为 $\max(0,w-L)$. $\blacksquare$
- **例**: `printf("%4d", 12345)` 输出 `12345` (5 个字符, 不截断); `printf("%4d", -7)` 输出 `··-7` (负号计入位数, $L=2$, 补 2 空格).

#### 命题 3.3 (自拟) — `%f` 的舍入不是「四舍五入」那么简单

- **假设**: 参数是 IEEE-754 **双精度 (double)** 或单精度 (float) 的二进制浮点数; `%.kf` 要求保留 $k$ 位小数.
- **结论**: 输出值是把二进制浮点值按**当前舍入模式** (默认 round-to-nearest-even) 舍到 $k$ 位小数后的十进制表示; 因此对某些十进制输入, 结果可能与你手算的「四舍五入」差 1 个末位.
- **证明思路**: 十进制小数 (如 0.1) 在二进制下多为无限循环, 存储时已被舍入; `printf` 再把这个**已经近似的二进制值**舍到 $k$ 位. 两次舍入的方向可能相反, 于是出现「0.145 打印成 0.14」这类现象. 只有当输入值恰好可精确表示为二进制小数 (如 0.5, 0.25) 时, 才与十进制直觉完全一致. $\blacksquare$
- **本讲例子**: `6.54321` 是 `float`, 打印 `%.2f` 得 `6.54`, 与直觉一致; 但换一个数就可能不一致, 所以**不要用浮点做精确的分数计算**.

#### 命题 3.4 (自拟) — 格式说明与参数类型不匹配是未定义行为

- **假设**: `printf("%d", x)` 中 `x` 的实际类型不是 `int` (例如是 `double`).
- **结论**: 行为未定义 (undefined behavior, UB); 常见表现是打印出垃圾值, 而不是编译错误.
- **证明思路**: `printf` 是可变参数函数, 编译器**不知道** `%d` 对应哪个参数的类型; 它按 `%d` 的约定从参数区取一个 `int` 大小的值. 若实际传入 `double`, 参数区里是 8 字节的浮点表示, 取前 4 字节当整数解释, 得到的是位模式的另一种解读, 与数值无关. 标准对这种不匹配不给保证, 故为 UB. $\blacksquare$
- **实践**: 打开 `-Wall -Wformat` 让编译器检查格式串; `gcc -Wformat=2` 更严格.
- **一个例外**: 可变参数调用中, `float` 会被**默认实参提升 (default argument promotion)** 为 `double`, `char`/`short` 提升为 `int`. 所以 p.7 的 `float efg` 传给 `%f` 是合法的 (它已变成 `double`), 而 `%d` 传 `double` 仍然非法.

---

## 4. 格式化输入: `scanf` (p.8)

### 4.1 原型与语义

slides 给的原型:

```c
int scanf(char *format, args....)
```

标准原型:

```c
#include <stdio.h>
int scanf(const char *format, ...);
```

**函数行为 (slides p.8)**: 从**标准输入 (standard input, stdin)** 读字符, 按格式串解释, 把结果**存到 `args` 指定的变量**里; 格式控制串与 `printf` 相似. 细节查 `man 3 scanf`.

**关键区别**: `printf` 把**值**拿出来打印, `scanf` 要把**值写回去**, 所以参数必须是**地址**.

### 4.2 p.8 的例子 (全文)

```c
// Example2.c
#include <stdio.h>
int main()
{
int number;
float fnum;
printf( "Please enter a number then follow by a float number: " );
scanf( "%d %f", &number, &fnum );
printf( "You entered %d & %f\n", number, fnum );
getchar();
return 0;
}
```

**逐行说明**:

| 行 | 作用 |
|---|---|
| `int number; float fnum;` | 两个**未初始化**的局部变量, 值不确定; 必须由 `scanf` 写入后才可读 |
| `scanf("%d %f", &number, &fnum)` | `%d` 读十进制整数写入 `number`; `%f` 读浮点数写入 `fnum`; `&` 取地址 |
| `printf(...)` | 把读到的值打印出来 |
| `getchar()` | 从 stdin 再读一个字符. 此时输入缓冲里还留着 `scanf` 没有消费的**换行符**, `getchar` 把它读走; 若缓冲已空, 则等待用户按键. 作用是**在程序退出前暂停**, 便于观察输出 |

**运行例**:

```text
Please enter a number then follow by a float number: 123 98.654321
You entered 123 & 98.654320
```

**为什么是 `98.654320` 而不是 `98.654321`**: `fnum` 是 `float`, 只有约 7 位有效十进制数字; 98.654321 需要 8 位, 存储时已被舍入 (见 §5.3 的精确计算). 打印时 `%f` 默认 6 位小数, 于是显示为 `98.654320`.

#### 命题 4.1 (自拟) — 为什么 `scanf` 必须收地址

- **假设**: C 只有**传值 (pass-by-value)** 参数传递; `scanf` 的职责是把输入写进调用者的变量.
- **结论**: 只有传入变量的**地址**, `scanf` 才能通过指针解引用写到调用者的存储; 传值则只能改副本, 调用者看不到.
- **证明**: 传值时, 形参是实参值的副本, 位于被调函数的栈帧. 对副本赋值只修改副本, 函数返回后副本销毁, 实参不变. 若传入地址 (类型 `int *`), 被调函数通过 `*p = value` 写入的是该地址指向的对象 — 正是调用者的变量. 因此「写回」在语言层面**只能**经由指针完成. $\blacksquare$
- **推论**: `scanf("%d", number)` 把 `number` 的**值**当地址解释; 这个值未初始化或很小 (如 0), 解引用会写向非法地址 → 段错误 (segmentation fault). 编译器通常给警告 `format '%d' expects argument of type 'int *'`, 但它只是警告.

#### 命题 4.2 (自拟) — 返回值是「成功赋值的项数」

- **假设**: `scanf` 的格式串有 $k$ 个转换说明; 输入流内容确定.
- **结论**: 返回值为**成功完成赋值**的项数, 取值 $0..k$; 若在第一个转换前就遇到输入失败或文件结束, 返回 `EOF` (通常 $-1$).
- **证明**: `man 3 scanf` 规定返回 "the number of input items successfully matched and assigned". 每完成一个转换就加 1; 某个转换失败 (如要整数却读到字母) 时停止, 不再处理后面的转换, 故返回值等于已成功的个数. 若一个都没成功且是输入结束, 返回 `EOF` 以区分「读到 0 项」与「没有输入」. $\blacksquare$
- **代入例**:

| 输入 | 格式 | 返回 | 结果 |
|---|---|---|---|
| `123 98.654321` | `%d %f` | 2 | `number=123`, `fnum=98.654321f` |
| `123 abc` | `%d %f` | 1 | `number=123`, `fnum` **保持未初始化** |
| `abc` | `%d %f` | 0 | 两者都未赋值 |
| 空输入 (Ctrl-D) | `%d %f` | `EOF` (-1) | 无赋值 |

- **实践**: **必须检查返回值**再使用变量. 不检查就等于读未初始化内存 (UB).
- **反例代码 (错误示范)**:

```c
int n;
scanf("%d", &n);   /* 若输入不是数字, n 未被赋值 */
printf("%d\n", n); /* 读未初始化变量: UB */
```

#### 命题 4.3 (自拟) — `printf` 与 `scanf` 的 `%f` 不对称

- **假设**: `printf` 与 `scanf` 都使用 `%f`/`%lf` 说明.
- **结论**: 在 `printf` 中 `%f` 接受 `double` (因为 `float` 会被默认提升); 在 `scanf` 中 `%f` 要求 `float *`, `%lf` 才要求 `double *`. 两者不能混用.
- **证明**: `printf` 是可变参数函数, 实参经过默认实参提升: `float` $\to$ `double`, 所以格式串只需描述提升后的类型, `%f` 就对应 `double`. `scanf` 接收的是**指针**, 指针没有提升规则, 且 `scanf` 必须知道目标对象的**确切大小**才能写入正确字节数: `float` 是 4 字节, `double` 是 8 字节. 若用 `%f` 配 `double *`, 只写 4 字节, 另一半保持未初始化; 若用 `%lf` 配 `float *`, 写 8 字节, 越界破坏相邻内存. 因此必须严格对应. $\blacksquare$
- **记忆**: 「打印时 float 自动变 double, 所以 `%f` 通吃; 输入时要写清是 float 还是 double」.

### 4.3 `scanf` 的格式串规则

| 写法 | 含义 | 例 |
|---|---|---|
| 格式串中的空白 | 匹配输入中**任意数量**的空白 (含 0 个) | `"%d %d"` 可读 `1   2` |
| `%d` | 跳过前导空白, 读整数 | `"%d"` 读 `  -42` 得 -42 |
| `%c` | **不**跳过空白, 读一个字符 | `"%c"` 读到的可能是空格或换行 |
| `%s` | 跳过前导空白, 读到下一个空白为止 | `"%s"` 读 `abc def` 得 `abc` |
| `%19s` | 同 `%s`, 但最多 19 个字符 (防溢出) | 目标数组至少 20 字节 |
| `%f` / `%lf` | 读 `float` / `double` | 类型必须与指针匹配 |

**易错**: 先用 `scanf("%d")` 再用 `scanf("%c")` 读字符, 第二个会读到上一次留下的**换行符**. 解决: 在 `%c` 前加一个空格 (`" %c"`), 或先用 `getchar()` 吃掉换行.

#### 命题 4.4 (自拟) — `%s` 不带宽度会溢出

- **假设**: 目标数组 `char buf[N]`, 用 `scanf("%s", buf)` 读取; 输入的最长空白分隔串长度为 $L$.
- **结论**: 当 $L>N-1$ 时, `scanf` 写入 $L+1$ 字节 (含 `'\0'`), 越过数组边界, 行为未定义.
- **证明**: `%s` 的语义是「读到空白为止, 并在末尾加 `'\0'`」, 没有内建上限. 写入字节数 $=L+1$. 数组容量为 $N$, 所以 $L+1>N$ 即 $L>N-1$ 时越界. 标准对越界不给保证, 故 UB. $\blacksquare$
- **修法**: 用 `scanf("%19s", buf)` (对 `char[20]`), 或改用 `fgets(buf, sizeof buf, stdin)`.

### 课堂练习 4.1 (自拟) — 逐项追踪

- **题面**: 输入为 `12 x` 时, 执行

```c
int a = -1;
double b = -1.0;
int r = scanf("%d %lf", &a, &b);
printf("r=%d a=%d b=%f\n", r, a, b);
```

  输出是什么?
- **解**: `%d` 读到 `12`, `a=12`; 接着 `%lf` 要读浮点, 但下一个非空白字符是 `x`, 转换失败, `b` **保持 -1.0**; 返回值为 1. 输出 `r=1 a=12 b=-1.000000`.
- **要点**: 失败不会「清零」目标变量; 所以初值 $-1$ 能帮你看出「没读到」. 生产代码应检查 `r` 是否等于期望的项数.

---

## 5. `sprintf`: 把格式化结果写进字符串 (p.9)

### 5.1 原型 (p.9)

```c
int sprintf(char *s, const char *format, ...);
```

**语义 (slides p.9)**: 与 `printf` 完全相同, 只是输出**不写到 stdout**, 而是写到 `s` 指向的**字符数组**.

**返回值**: 写入的字符数 (**不含**结尾的 `'\0'`); 出错返回负值.

### 5.2 p.9 的完整例子

```c
#include <stdio.h>
int main()
{
char mystr[50];
int number;
float fnum;
printf( "Please enter a number then follow by a float number: " );
scanf( "%d %f", &number, &fnum );
printf( "You entered %d & %f\n", number, fnum );
sprintf(mystr, "You entered %6d & %.4f\n", number, fnum);
printf("%s", mystr);
return 0;
}
```

**运行与输出 (slides p.9)**:

```text
Please enter a number then follow by a float number: 123 98.654321
You entered 123 & 98.654320
You entered    123 & 98.6543
```

**逐项算**:

| 转换 | 参数 | 结果 | 说明 |
|---|---|---|---|
| `%6d` | `123` | `   123` | 宽度 6, 数字 3 位, 左补 3 空格 |
| `%.4f` | `98.654321f` | `98.6543` | 保留 4 位小数; 第 5 位是 2, 舍去 |

**`mystr` 的内容** (用 `·` 表示空格):

```text
You entered···123 & 98.6543·
```

**长度计算**: `"You entered "` 12 + `%6d` 6 + `" & "` 3 + `98.6543` 7 + `\n` 1 = **29**. 因此 `char mystr[50]` 足够 ($29+1=30\le 50$).

#### 命题 5.1 (自拟) — `sprintf` 的返回值可以用来检查缓冲区是否够

- **假设**: `sprintf(buf, fmt, ...)` 返回 $n$, 即不含 `'\0'` 的写入长度; `buf` 的容量为 $C$.
- **结论**: 不溢出当且仅当 $n+1\le C$; 而且**即使溢出**, 返回值仍报告「本该写多少」, 所以可以在事后检查.
- **证明**: `sprintf` 先格式化再写入, 写入 $n$ 个字符后追加 `'\0'`, 共占 $n+1$ 字节. 若 $n+1>C$, 多出的字节写到数组之外, 此时行为已未定义 (可能已破坏其他变量), 所以「事后检查」只能发现问题, 不能挽回. 因此正确做法是**事前**用足够大的缓冲区, 或用 `snprintf` 限制长度. $\blacksquare$
- **注**: 因为事后检查不可靠, C99 引入 `snprintf(char *s, size_t n, const char *fmt, ...)`, 最多写 $n-1$ 个字符加 `'\0'`, 返回「若空间足够本该写的长度」, 可用于判断是否被截断.

```c
char buf[10];
int n = snprintf(buf, sizeof buf, "%s", "abcdefghijklmn");
/* n == 14 (would-be length), buf 内容是 "abcdefghi" + '\0' */
if (n >= (int)sizeof buf) {
    /* 发生了截断, 需要更大的缓冲区 */
}
```

#### 命题 5.2 (自拟) — `printf` 与 `sprintf` 的输出字节序列相同

- **假设**: 同一格式串, 同一组参数, 且 `sprintf` 的目标缓冲区足够大.
- **结论**: 两者产生的字符序列**逐字节相同**, 只是目的地不同 (stdout vs 数组).
- **证明思路**: C 标准把两者定义为「按同一套转换规则生成字符序列」, 区别仅在最终写入对象. 实现上通常共用同一个格式化引擎 (`vfprintf` 系列), `sprintf` 只是把「写字符」的动作重定向到内存. 因此除非发生 I/O 错误或缓冲区溢出, 序列必然相同. $\blacksquare$
- **用处**: 要「先拼好再决定输出到哪」时用 `sprintf`; 例如把一行日志拼进缓冲区, 再 `write` 到文件或 socket.

### 5.3 `float` 精度: 为什么 98.654321 变成 98.654320

**定义 5.1 (有效数字 (significant digits))**: 一个数中从第一个非零数字起算的位数. IEEE-754 **单精度 (single precision)** 有 24 位二进制有效位, 约等于 $\log_{10}(2^{24})\approx 7.22$ 位十进制有效数字.

#### 命题 5.3 (自拟) — 8 位十进制数存进 `float` 必然丢精度

- **假设**: 十进制数 $x$ 需要 $d$ 位有效数字才能精确表示; `float` 只能保证约 7 位.
- **结论**: 当 $d>7$ 时, `float` 存储的是 $x$ 的**最近可表示值** $\hat x\ne x$; 打印时可能看到末位变化.
- **证明**: `float` 的尾数有 24 位, 相邻可表示数的相对间隔约 $2^{-24}\approx5.96\times10^{-8}$. 对 $x\approx98.65$, 绝对间隔约 $98.65\times5.96\times10^{-8}\approx5.9\times10^{-6}$. 而 $x=98.654321$ 的末位是 $10^{-6}$, 与间隔同量级, 故 $x$ 一般不在可表示点上, 只能取最近点 $\hat x$. 计算得 $\hat x=98.65431976318359375$, 它的小数第 7 位起已偏离, 于是 `%f` (6 位小数) 显示 `98.654320`. $\blacksquare$
- **推论**: 需要精确十进制 (金额, 计数) 时不能用 `float`/`double` 直接比较相等; 用整数 (以分为单位) 或十进制库.

### 课堂练习 5.1 (自拟) — 缓冲区大小

- **题面**: 用 `sprintf` 把 `int id` (最大 999999) 与 `double score` (格式 `%.2f`, 整数部分最多 3 位) 拼成 `"id=%d, score=%.2f"`, 缓冲区至少多大?
- **解**: `"id="` 3 + 6 位 + `", score="` 9 + (3+1+2)=6 + `'\0'` 1 = $3+6+9+6+1=25$. 取 32 更安全.
- **要点**: 先算**最长**情况, 再加 1 给 `'\0'`; 不要用「大概够」的缓冲区.

---

## 6. 兼容性 (Compatibility) (p.10–12)

### 6.1 声明的位置 (p.10–11)

slides 的说法: 在**早期版本的 C** 中, 声明 (declaration) 只能出现在**块的开头**, 在任何其他语句之前.

p.10 的例子:

```c
//Example3.c
#include <stdio.h>
int main()
{
/* This may be wrong!
The variable declaration must appear first */
printf( "Declare x next" );
int x;
return 0;
}
```

p.11 的说明: 最新的 C 标准 (**C99**) 允许声明与代码混排, gcc 也支持; 但建议注意某些编译器**尚未支持**该特性; **保持传统写法**可以避免不兼容, 也让代码更易管理.

**定义 6.1 (声明 (declaration))**: 告诉编译器「这个名字是什么类型」的语句, 如 `int x;`. 它不产生运行时代码 (变长数组除外), 只影响编译期的名字表.

**定义 6.2 (语句 (statement))**: 会产生活动的构造, 如表达式语句, `if`, `for`, `return`.

#### 命题 6.1 (自拟) — C89 的块语法要求「先声明后语句」

- **假设**: 使用 C89 (ANSI C, 即 ISO C90) 的语法.
- **结论**: 在同一个块 `{ ... }` 内, 所有声明必须排在所有语句之前; p.10 的 `printf` 之后再 `int x;` 在 C89 下**非法**.
- **证明**: C89 的块语法是 `compound-statement := { declaration-list? statement-list? }`, 即声明列表与语句列表**分段**出现, 不能交错. 因此一旦出现第一条语句, 声明列表就结束, 后面再出现声明不属于任何语法位置, 编译报错. C99 把语法改为 `block-item-list`, 其中 `block-item` 可以是声明或语句, 才允许混排. $\blacksquare$
- **实测 (可复现)**: 用 `gcc -std=c89 -pedantic-errors e3.c` 会报 `ISO C90 forbids mixed declarations and code`; 用 `gcc -std=c99` 通过. 若只想看警告, 用 `-Wdeclaration-after-statement`, 它会提示 `mixing declarations and code is incompatible with standards before C99`.

### 6.2 `for` 循环内的声明 (p.12)

p.12 的例子:

```c
//Example4.c
#include <stdio.h>
int main()
{
/* this is not allowed in early version */
for (int ind=0; ind<10; ind++)
printf("%d\t", ind);
printf("\n");
return 0;
}
```

slides 的说明: 在 `for` 循环里声明循环变量在早期 C 中不允许; 现在 gcc 支持.

#### 命题 6.2 (自拟) — `for` 内声明的变量作用域限于该 `for`

- **假设**: C99 或更新标准; 写法 `for (int ind = 0; ...) { ... }`.
- **结论**: `ind` 的作用域从声明处到 `for` 语句结束; 循环之后不能再使用 `ind`.
- **证明**: C99 规定 `for` 的第一个子句可以是一个声明, 该声明的**作用域 (scope)** 是 `for` 语句本身 (含循环体), 不含语句之后. 因此循环结束后名字 `ind` 已离开作用域, 引用它是「未声明标识符」错误. $\blacksquare$
- **实测**: `-Wgcc-compat` 会提示 `GCC does not allow variable declarations in for loop initializers before C99`; 用 `-std=c89 -pedantic-errors` 则直接报错.

#### 命题 6.3 (自拟) — 「声明前置」没有运行时代价

- **假设**: 把块内声明全部移到块首, 且不涉及变长数组 (variable length array, VLA).
- **结论**: 程序的语义与性能不变, 只有可读性与兼容性改变.
- **证明**: 普通声明只向编译器登记名字与类型, 不生成指令; 初始化语句 (如 `int x = f();`) 若被前移, 会改变**初始化发生的时刻**, 这才可能改变语义. 因此「把无初始化的声明前移」不改变执行顺序, 不生成额外代码, 代价为 0. 若把带初始化的声明前移, 需要保证初始化不依赖尚未计算的语句, 否则语义改变 — 这是唯一需要注意的地方. $\blacksquare$
- **建议**: 采用 slides 的推荐 — 声明放块首, 且**声明时就初始化** (`int x = 0;`), 兼顾兼容性与「不留未初始化变量」.

### 课堂练习 6.1 (自拟) — 判断合法性

- **题面**: 下列代码在 C89 与 C99 下分别是否合法?

```c
int f(void)
{
    int a = 1;
    a = a + 1;
    int b = 2;      /* 语句之后又声明 */
    for (int i = 0; i < b; i++) {
        a += i;
    }
    return a;
}
```

- **解**: C89 下有两处非法: `int b = 2;` (声明在语句后) 与 `for (int i ...)` (for 内声明); C99 下两处都合法. 若要在 C89 下通过, 应把 `int b;` 与 `int i;` 提到块首, 并把 `b = 2;` 与 `i = 0;` 改成赋值语句.
- **要点**: 两个特性是**独立**的语法扩展, 分别对应 p.10 与 p.12 两页.

---

## 7. C 字符串与 `<string.h>` (p.13)

### 7.1 C 没有 `string` 类型

**定义 7.1 (C 字符串 (C string))**: 以**空字符 (null character)** `'\0'` (值为 0 的字节) 结尾的 `char` 数组; 字符串的「长度」指 `'\0'` 之前的字符数.

**定义 7.2 (字符串字面量 (string literal))**: 源码中双引号括起的字符序列, 如 `"hello"`; 编译器在末尾自动加 `'\0'`, 并存放在**只读**数据段 (read-only data).

#### 命题 7.1 — 长度为 $n$ 的字符串至少占 $n+1$ 字节

- **假设**: 字符串按定义 7.1 表示, 长度 $n$ 指 `'\0'` 前的字符数.
- **结论**: 存储它需要 $n+1$ 字节; 若只分配 $n$ 字节, 就没有位置放 `'\0'`, 不再是合法 C 字符串.
- **证明**: 定义要求存在一个值为 0 的字节标记结尾, 且该字节不属于那 $n$ 个字符 (否则长度就是 $n+1$ 或更多). 因此总字节数 $=n+1$. 若只有 $n$ 字节, 全部被字符占用, 不存在结尾标记, 用 `strlen` 等函数会继续读到数组之外, 属于越界读 (UB). $\blacksquare$
- **推论**: 分配时永远写 `malloc(strlen(s) + 1)`, 不要写 `malloc(strlen(s))` — 这是最常见的 off-by-one.

#### 命题 7.2 (自拟) — `strlen` 与 `sizeof` 不是一回事

- **假设**: `char s[] = "hello";` 与 `char *p = "hello";`.
- **结论**: `sizeof(s) == 6`, `strlen(s) == 5`; `sizeof(p)` 是**指针大小** (64 位平台为 8), `strlen(p) == 5`.
- **证明**: `sizeof` 是编译期运算符, 返回**对象/类型的字节数**: 数组 `s` 有 6 个 `char` (含 `'\0'`), 故 6; 指针 `p` 占一个机器字, 故 8. `strlen` 是运行期函数, 从首字节开始数到 `'\0'` 为止, 故两者都是 5. 数组名在 `sizeof` 中不退化, 在函数实参中才退化为指针. $\blacksquare$
- **陷阱**: 在函数 `void f(char s[])` 内 `sizeof(s)` 得到 8 而不是数组长度; 必须另传长度.

### 7.2 `<string.h>` 常用函数 (p.13)

slides 列出: `strcat`, `strcmp`, `strcpy`, `strlen`, `strtok`, `memcpy`, `memset`, ... 下面给原型, 语义与返回值的完整表:

| 函数 | 原型 | 语义 | 返回值 | 陷阱 |
|---|---|---|---|---|
| `strlen` | `size_t strlen(const char *s)` | 数到 `'\0'` 的字符数 | 长度 | 不含 `'\0'` |
| `strcpy` | `char *strcpy(char *dst, const char *src)` | 把 `src` (含 `'\0'`) 拷到 `dst` | `dst` | **不检查** `dst` 容量 |
| `strncpy` | `char *strncpy(char *dst, const char *src, size_t n)` | 最多拷 `n` 字节, 不足补 `'\0'` | `dst` | 若 `src` 长 $\ge n$, **不补** `'\0'` |
| `strcat` | `char *strcat(char *dst, const char *src)` | 把 `src` 接到 `dst` 末尾 | `dst` | 同样不检查容量 |
| `strcmp` | `int strcmp(const char *a, const char *b)` | 按字节字典序比较 | $<0$, $0$, $>0$ | **0 表示相等** |
| `strncmp` | `int strncmp(const char *a, const char *b, size_t n)` | 比较前 `n` 字节 | 同上 | — |
| `strchr` | `char *strchr(const char *s, int c)` | 找字符首次出现 | 指针或 `NULL` | 找 `'\0'` 会返回末尾 |
| `strstr` | `char *strstr(const char *h, const char *n)` | 找子串 | 指针或 `NULL` | — |
| `memcpy` | `void *memcpy(void *dst, const void *src, size_t n)` | 拷 `n` 字节 | `dst` | 区域**重叠**时 UB, 用 `memmove` |
| `memset` | `void *memset(void *s, int c, size_t n)` | 把 `n` 字节设为 `c` | `s` | 只对字节有意义, 不能用来「把 int 数组设为 1」 |

#### 命题 7.3 (自拟) — `strcmp` 的返回值不能当布尔真假用

- **假设**: 用 `if (strcmp(a, b))` 判断两串是否相等.
- **结论**: 该条件在**不相等**时为真, 在相等时为假 — 与直觉相反.
- **证明**: `strcmp` 返回 0 当且仅当两串相等; 非 0 表示不等. C 的条件判断把 0 当假, 非 0 当真. 于是 `if (strcmp(a,b))` 的真假恰好是「不相等」. 正确写法是 `if (strcmp(a, b) == 0)`. $\blacksquare$

#### 命题 7.4 (自拟) — `strcpy` 溢出的条件是长度而不是内容

- **假设**: `char dst[N]; strcpy(dst, src);`, `src` 的长度为 $L$.
- **结论**: 当且仅当 $L+1>N$ 时发生越界写; 与 `src` 的内容无关.
- **证明**: `strcpy` 逐字节复制直到 `'\0'` 并把它也写入, 共 $L+1$ 字节, 且不检查 `dst` 容量. 因此越界条件只由长度决定. 内容只影响哪些字节被写, 不影响写入总量. $\blacksquare$
- **修法**: `snprintf(dst, sizeof dst, "%s", src)`, 或 `strncpy` + 手动保证 `'\0'`, 或用带长度检查的自写函数.

#### 命题 7.5 (自拟) — 字符串字面量不可修改

- **假设**: `char *p = "abc"; p[0] = 'x';`.
- **结论**: 行为未定义, 在常见平台上触发 `SIGSEGV` (段错误).
- **证明**: 字符串字面量存放在只读数据段; 该段被页表标记为只读, 任何写操作都会被 MMU 拒绝并触发保护异常, 内核再把它转成 `SIGSEGV` 投递给进程. 标准把「修改字面量」定义为 UB, 因此即使某些平台可写, 也不能依赖. $\blacksquare$
- **正确写法**: `char p[] = "abc";` — 这是数组初始化, 会在栈上复制一份可写副本.

### 课堂练习 7.1 (自拟) — 算 `sizeof` 与 `strlen`

- **题面**: 给出下列各值 (64 位平台):

```c
char a[] = "abc";
char b[10] = "abc";
const char *c = "abc";
char d[3] = {'a', 'b', 'c'};
```

  求 `sizeof(a)`, `strlen(a)`, `sizeof(b)`, `strlen(b)`, `sizeof(c)`, `strlen(c)`, `sizeof(d)`, `strlen(d)`.
- **解**:
  - `sizeof(a)=4` (3 字符 + `'\0'`), `strlen(a)=3`.
  - `sizeof(b)=10` (显式大小), `strlen(b)=3`.
  - `sizeof(c)=8` (指针), `strlen(c)=3`.
  - `sizeof(d)=3`, `strlen(d)` **未定义** — `d` 没有 `'\0'`, `strlen` 会越界读到别处, 结果不可预测.
- **要点**: 数组大小与字符串长度解耦; 没有 `'\0'` 的 `char` 数组不是字符串.

---

## 8. `strtok`: 按分隔符切分 (p.14)

### 8.1 原型与语义 (p.14)

```c
char *strtok(char *s1, const char *s2);
```

**语义 (slides p.14)**: 把 `s1` 指向的字符串切成一系列 **token (记号)**, 每个 token 由 `s2` 中的一个或多个字符**分隔**.

**调用约定**:

- **第一次**调用: 第一个参数传**要切的字符串** `s1`.
- **后续**调用: 第一个参数传 `NULL`, 表示「接着上次的位置继续切」.
- 返回: 指向当前 token 的指针; 没有更多 token 时返回 `NULL`.

### 8.2 p.14 的完整例子

```c
#include <stdio.h>
#include <string.h>
int main()
{
char mystr[50];
char *piece;
int i = 1;
printf( "Please enter a sentence: " );
fgets(mystr, 50, stdin);
if (strlen(mystr) > 0) {
piece = strtok(mystr, " ");
while (piece) {
printf("%d %s\n", i++, piece);
piece = strtok(NULL, " ");
}
}
return 0;
}
```

**运行 (slides p.14)**:

```text
Please enter a sentence: I am a happy boy
1 I
2 am
3 a
4 happy
5 boy
```

**逐行说明**:

| 行 | 作用 |
|---|---|
| `fgets(mystr, 50, stdin)` | 从 stdin 读**一行**, 最多 49 字符, 保留换行符, 末尾加 `'\0'` |
| `strlen(mystr) > 0` | 排除「读到空」的情况 (如立即 EOF) |
| `strtok(mystr, " ")` | 第一次调用, 以空格为分隔符, 返回第一个 token |
| `while (piece)` | 只要返回非 `NULL` 就继续; `NULL` 表示切完 |
| `strtok(NULL, " ")` | 后续调用, 继续切 |

### 8.3 实测细节: 最后一个 token 带换行

**这一点 slides 没有显示, 但实际运行会看到**: `fgets` 把行尾的 `'\n'` 也读进来了, 而分隔符只有空格 `" "`, 所以最后一个 token 是 `"boy\n"` 而不是 `"boy"`.

把打印改成 `printf("%d [%s]\n", i++, piece);` 后实测 (输入 `I am a happy boy` 后回车):

```text
1 [I]
2 [am]
3 [a]
4 [happy]
5 [boy
]
```

第 5 行在 `]` 之前多了一个换行, 证明 token 里含 `'\n'`. slides 的输出看起来正常, 只是因为 `%s` 打印 `"boy\n"` 后又加了一个 `\n`, 视觉上是「boy 后面空一行」, 不仔细看会忽略.

**修法**:

- 把分隔符写成 `" \n"` (或 `" \t\n"`), `strtok` 会同时把换行当分隔符, 最后 token 就是 `"boy"`.
- 或在 `fgets` 之后手动去掉行尾换行: `mystr[strcspn(mystr, "\n")] = '\0';`.

**若输入没有换行** (例如从管道读 `printf 'I am a happy boy'`), 最后 token 就是 `"boy"`; 所以行为**依赖输入是否带换行**, 这正是要显式处理的原因.

#### 命题 8.1 (自拟) — `strtok` 会修改原字符串

- **假设**: `s1` 是可写的字符数组, 分隔符为 `s2` 中的字符.
- **结论**: `strtok` 会把每个分隔符的**第一个字节改写为 `'\0'`**, 从而在原串内部「切断」出 token; 原串内容被破坏.
- **证明**: `strtok` 要返回一个**合法的 C 字符串指针**, 即返回值指向的字节序列必须以 `'\0'` 结尾. 但原串中 token 的结尾处是分隔符, 不是 `'\0'`. 因此实现必须在分隔符位置写入 `'\0'` (并用内部状态记住下一个起点), 才能让返回值满足 C 字符串的定义. 写操作发生在 `s1` 上, 故原串被修改. $\blacksquare$
- **推论**: 不能对**字符串字面量**调用 `strtok` (`strtok("a b", " ")` 是 UB, 因为字面量只读); 若要保留原串, 先复制一份.

#### 命题 8.2 (自拟) — `strtok` 不是可重入的, 嵌套调用会互相破坏

- **假设**: `strtok` 用**静态 (static) 内部变量**保存「下次从哪里继续」; 同一线程内嵌套两层 `strtok` 循环.
- **结论**: 内层循环会覆盖外层的保存位置, 外层循环恢复后从错误位置继续, 结果错误.
- **证明**: 静态变量在进程/线程内只有一份. 外层第一次调用把「剩余位置 $p_1$」写入该变量; 内层调用把它改成 $p_2$; 外层下一次调用读到的是 $p_2$ 而不是 $p_1$, 于是跳过或重复 token. 由于没有任何机制为两层分别保存状态, 嵌套必然互相干扰. $\blacksquare$
- **修法**: 用 **`strtok_r`** (reentrant 版本), 它把状态放在调用者提供的 `char **saveptr` 里:

```c
char *outer_save = NULL;
char *inner_save = NULL;
for (char *a = strtok_r(buf1, ";", &outer_save); a; a = strtok_r(NULL, ";", &outer_save)) {
    for (char *b = strtok_r(a, ",", &inner_save); b; b = strtok_r(NULL, ",", &inner_save)) {
        /* 两层互不干扰 */
    }
}
```

- **多线程**: `strtok_r` 的 `saveptr` 在栈上, 天然线程私有; `strtok` 的静态变量是共享的, 多线程同时用会数据竞争.

#### 命题 8.3 (自拟) — 连续分隔符不产生空 token

- **假设**: 分隔符集合为 `s2`, 输入中两个分隔符相邻, 或串首就是分隔符.
- **结论**: 相邻分隔符被视为**一个**分隔; 串首与串尾的分隔符不产生空 token.
- **证明**: 算法先跳过所有连续分隔符, 再收集非分隔符字符作为 token, 遇到下一个分隔符停止. 「跳过连续分隔符」的循环使任意长度的分隔符串只消耗一次边界; 串首没有前置 token, 串尾没有后续 token. 因此 token 数等于「非分隔符的极大连续段」的个数. $\blacksquare$
- **例**: `"  a,b ,c "` 以 `", "` 为分隔符, 极大非分隔段是 `a`, `b`, `c`, 共 3 个 token.
- **对比**: 若需要保留空字段 (如 CSV 中的空列), `strtok` 不合适, 要自己扫描或按固定分隔符切.

### 课堂练习 8.1 (自拟) — 追踪 token 数

- **题面**: 对 `"a,,b, c"` 调用 `strtok(s, ",")`, 依次返回什么? 共几个 token?
- **解**: 返回 `a`, `b`, ` c` (注意第三个 token 前有一个空格, 因为空格不是分隔符), 共 **3** 个. 连续的两个逗号被当作一个分隔.
- **要点**: 分隔符是**字符集合**, 不是「整串匹配」; 空格只有在 `s2` 中出现时才被当分隔符.

---

## 9. 动态内存 (Dynamic Memory) (p.15–16)

### 9.1 三个函数 (p.15)

slides 给的原型:

```c
void *malloc(size_t size);
void free(void *ptr);
```

完整的一组:

| 函数 | 原型 | 语义 | 初始化 | 失败时 |
|---|---|---|---|---|
| `malloc` | `void *malloc(size_t size)` | 分配 `size` 字节, 返回指向起始地址的指针 | **不初始化** | 返回 `NULL` |
| `calloc` | `void *calloc(size_t n, size_t size)` | 分配 $n\times\text{size}$ 字节, 并全部置 0 | 清零 | 返回 `NULL` |
| `realloc` | `void *realloc(void *p, size_t size)` | 把 `p` 指向的块调整到 `size` 字节 | 新区域不初始化 | 返回 `NULL` (原块仍有效) |
| `free` | `void free(void *ptr)` | 释放 `malloc`/`calloc`/`realloc` 返回的块 | — | `free(NULL)` 合法, 什么都不做 |

**定义 9.1 (堆 (heap))**: 进程地址空间中用于**动态分配**的区域, 由 `malloc` 家族管理; 与栈 (自动变量, 函数返回即失效) 相对.

**定义 9.2 (通用指针 (generic pointer))**: 类型为 `void *` 的指针, 可以持有任意对象指针的值, 也可以赋给任意对象指针; 但不能解引用 (`*p` 非法), 因为不知道指向类型的大小.

**定义 9.3 (内存泄漏 (memory leak))**: 已分配的块失去所有指针引用, 无法再 `free`, 但内核仍认为它被占用.

**定义 9.4 (悬垂指针 (dangling pointer))**: 指向已释放内存的指针; 解引用它是 UB.

### 9.2 `void *` 的转换规则

slides p.15 的例子:

```c
//create an array of 10 integers
//notice the use of sizeof for portability
int *data = (int*) malloc(sizeof(int) * 10);
free(data);
```

#### 命题 9.1 (自拟) — C 里 `malloc` 的强制转换是多余的, 但无害

- **假设**: C (不是 C++) 编译器; `malloc` 的声明可见.
- **结论**: `int *data = malloc(sizeof(int) * 10);` 与加 `(int *)` 完全等价.
- **证明**: C 标准规定 `void *` 与任意对象指针类型之间可以**隐式**相互转换, 赋值时自动完成, 不需要显式转换. 在 C++ 中该隐式转换不存在, 所以 C++ 代码必须写转换. 因为转换不改变位模式, 在 C 里加不加都得到同一指针值, 故等价. $\blacksquare$
- **为什么仍建议加**: 在 C++ 编译器下也能编译; 且能让读者一眼看出类型. 但若忘了 `#include <stdlib.h>`, 编译器会把 `malloc` 当成返回 `int` 的函数, 此时**加转换会掩盖错误** (报错变成 warning), 不加转换则会报 `assignment makes pointer from integer without a cast` — 这是「不加更好」的一个理由.

### 9.3 分配大小与 `sizeof`

**`sizeof` 的作用 (slides p.15 注释)**: 用 `sizeof(int)` 而不是写死 4, 保证在不同平台上都正确.

#### 命题 9.2 (自拟) — 分配字节数 = 元素大小 $\times$ 元素个数

- **假设**: 要存 $n$ 个类型 $T$ 的元素, 每个占 $s=\texttt{sizeof}(T)$ 字节.
- **结论**: 需要 $n\cdot s$ 字节, 写成 `malloc(sizeof(T) * n)`; 在常见平台上 `sizeof(int)=4`, 故 10 个 `int` 是 40 字节.
- **证明**: 数组元素在内存中连续排列, 第 $i$ 个元素的地址是 `base + i*s`; 要容纳下标 $0..n-1$, 最后一个元素占到最后字节 `base + (n-1)s + s - 1 = base + ns - 1`, 故总字节数 $ns$. $\blacksquare$
- **注**: `malloc` 返回的地址满足**最大对齐要求** (通常 8 或 16 字节), 因此可以安全地存放任何基本类型.

### 9.4 slides p.16 的错误示范

p.16 的第一段代码 (**有 bug**):

```c
int i;
char * Aarray;
for (i=0; i<length; i++)
Aarray[i] = '\0';
```

**三处问题**:

1. `Aarray` **未初始化** — 它的值是不确定的垃圾地址, 写 `Aarray[i]` 是往随机地址写.
2. `length` **未定义** — 这段代码里没有声明 `length`, 无法编译 (slides 只给了片段).
3. 即使 `length` 有定义, 循环次数也可能超过实际分配的大小 — 但这里根本没有分配.

slides 的提醒: 有时错误**不会立刻出现**, 会花很多时间调试; 永远要在用数组前分配, 用完 `free`.

#### 命题 9.3 (自拟) — 未初始化指针的写入是未定义行为

- **假设**: 指针变量 `p` 未初始化 (自动变量), 执行 `*p = value`.
- **结论**: 行为未定义; 可能 (i) 静默覆盖其他变量/堆数据, (ii) 触发 `SIGSEGV`, (iii) 什么也不发生.
- **证明思路**: 自动变量的初值不确定 (标准不要求清零), 所以 `p` 的位模式可以是任意值. 该值可能落在可写区域 (覆盖别的对象, 不报错), 也可能落在未映射区域 (MMU 拒绝, 触发段错误). 标准对「解引用不确定指针」不给任何保证, 故为 UB. 三种结果都符合标准. $\blacksquare$
- **危害**: 结果 (i) 最危险 — 程序继续跑, 但数据已被破坏, 错误在很远的地方才显现.

**正确写法 (slides p.16 第二段)**:

```c
char * charray;
int * intarray;
charray = (char *) malloc(sizeof(char)*256);
intarray = (int *) malloc(sizeof(int)*64);
/* ... 使用 ... */
free(charray);
free(intarray);
```

**算一下大小**: `charray` 是 $256\times1=256$ 字节; `intarray` 是 $64\times4=256$ 字节 (设 `sizeof(int)=4`).

**完整可运行版本** (补上 `main`, 检查 `NULL`, 并演示内容):

```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(void)
{
    char *charray = malloc(sizeof(char) * 256);
    int *intarray = malloc(sizeof(int) * 64);

    if (charray == NULL || intarray == NULL) {   /* 必须检查分配失败 */
        fprintf(stderr, "out of memory\n");
        free(charray);                           /* free(NULL) 是合法的 */
        free(intarray);
        return EXIT_FAILURE;
    }

    memset(charray, 0, sizeof(char) * 256);      /* 清零, 等价于写入 256 个 '\0' */
    for (int i = 0; i < 64; ++i) {
        intarray[i] = i * i;                     /* 写入 0, 1, 4, ... */
    }
    strcpy(charray, "hello");                    /* 5 + 1 字节, 远小于 256 */

    printf("%s, intarray[10] = %d\n", charray, intarray[10]);

    free(charray);                               /* 成对释放, 顺序无所谓 */
    free(intarray);
    return EXIT_SUCCESS;
}
```

**参数与返回值**:

| 调用 | 参数 | 返回值 | 说明 |
|---|---|---|---|
| `malloc(sizeof(char) * 256)` | 字节数 | 指针或 `NULL` | 不初始化; 内容随机 |
| `memset(p, 0, n)` | 指针, 填充字节, 长度 | `p` | 把 $n$ 字节都设为 0 |
| `strcpy(dst, "hello")` | 目标, 源 | `dst` | 写 6 字节 (含 `'\0'`) |
| `free(p)` | 指针 | 无 | 之后 `p` 悬垂, 建议立刻 `p = NULL` |

**与考点的对应**: 「先分配再写」是 Lab/PA 里最常见的崩溃原因; 段错误 (SIGSEGV) 在 Lec03 会与信号, 地址空间一起再讲. 分配失败返回 `NULL` 这一点在 `mem.c` (§16.3) 里被简化省略, 生产代码必须检查.

#### 命题 9.4 (自拟) — 泄漏会按「分配次数 $\times$ 块大小」线性累积

- **假设**: 每次循环 `malloc(40)` 且从不 `free`; 循环执行 $N$ 次; 每块实际占用约 40 字节 (忽略分配器元数据).
- **结论**: 泄漏总量约 $40N$ 字节; 若每秒执行 1000 次, 一天泄漏 $40\times1000\times86400=3\,456\,000\,000$ 字节 $\approx3.22$ GiB.
- **证明**: 每次泄漏一块, 共 $N$ 块, 每块 40 字节, 故 $40N$. 代入 $N=1000\times86400=8.64\times10^7$: $40\times8.64\times10^7=3.456\times10^9$ 字节; 除以 $2^{30}$ 得 $3.456\times10^9/1.0737\times10^9\approx3.22$ GiB. $\blacksquare$
- **实践**: 长跑服务里, 泄漏最终必然导致 `malloc` 返回 `NULL`; 所以「忘 `free`」不是风格问题, 是**定时炸弹**.

#### 命题 9.5 (自拟) — `malloc(sizeof(T) * n)` 的乘法可能溢出

- **假设**: `n` 是 `int`, 值为 $2^{30}$; `sizeof(int)=4`; `size_t` 为 32 位无符号.
- **结论**: `sizeof(int) * n` 先按 `size_t` 计算, 结果为 $2^{32}\bmod 2^{32}=0$, 于是 `malloc(0)` 返回一个「零字节」的块; 随后写 $n$ 个元素会越界, 造成堆破坏.
- **证明**: `sizeof` 的结果类型是 `size_t` (无符号), 与 `int` 相乘时 `n` 被转换为 `size_t`, 乘法在模 $2^{32}$ 下进行. $4\times2^{30}=2^{32}\equiv0\pmod{2^{32}}$. `malloc(0)` 可以返回 `NULL` 或一个不可用的最小块, 两者都不能容纳 $2^{30}$ 个 `int`. 因此后续写入越界. $\blacksquare$
- **修法**: 先检查 `n > SIZE_MAX / sizeof(int)`, 或使用 `calloc(n, sizeof(int))` (标准要求 `calloc` 检测乘法溢出并返回 `NULL`).

### 课堂练习 9.1 (自拟) — 找出三处错误

- **题面**:

```c
char *p;
strcpy(p, "hello");
printf("%s\n", p);
free(p);
```

- **解**:
  1. `p` 未初始化/未分配 — `strcpy` 写到随机地址.
  2. 即使补上 `p = malloc(6)`, 也要检查返回值是否为 `NULL`.
  3. `free` 的是从未由 `malloc` 返回的指针 (若 `p` 未分配), UB; 且释放后 `p` 悬垂, 不应再使用.
- **正确版本**: `char *p = malloc(6); if (!p) return 1; strcpy(p, "hello"); puts(p); free(p); p = NULL;`

---

## 10. 参数传递 (Parameter Passing) (p.17)

### 10.1 C 只有传值

**定义 10.1 (传值 (pass-by-value))**: 调用函数时, 实参的**值**被复制给形参; 函数内对形参的修改不影响实参.

**定义 10.2 (传引用 (pass-by-reference))**: 形参是实参的**别名**, 函数内修改形参即修改实参. C **没有**这个机制; 用指针模拟.

### 10.2 `swap` 的正反两版

**无效版 (无指针)**:

```c
void swap_wrong(int x, int y)
{
    int temp = x;
    x = y;
    y = temp;
}

int main(void)
{
    int a = 3, b = 5;
    swap_wrong(a, b);
    printf("a=%d b=%d\n", a, b);   /* 仍然 a=3 b=5 */
    return 0;
}
```

**有效版 (slides p.17)**:

```c
#include <stdio.h>

void swap(int *x, int *y)
{
    int temp = *x;
    *x = *y;
    *y = temp;
}

int main(void)
{
    int a = 3, b = 5;
    swap(&a, &b);
    printf("a=%d b=%d\n", a, b);   /* a=5 b=3 */
    return 0;
}
```

**逐行说明 (有效版)**:

| 行 | 作用 |
|---|---|
| `void swap(int *x, int *y)` | 形参是两个**指针**, 接收地址 |
| `int temp = *x;` | 把 `x` 指向的对象 (即 `a`) 的值 3 存入 `temp` |
| `*x = *y;` | 把 `y` 指向的对象 (`b`) 的值 5 写到 `a` |
| `*y = temp;` | 把 3 写到 `b` |
| `swap(&a, &b)` | 传 `a`, `b` 的地址; 类型 `int *` |

#### 命题 10.1 (自拟) — 无指针的 `swap` 必然无效

- **假设**: 函数 `void swap_wrong(int x, int y)`; 调用 `swap_wrong(a, b)`.
- **结论**: `a`, `b` 的值不变.
- **证明**: 传值语义把 `a` 的值复制到 `x`, `b` 的值复制到 `y`; `x`, `y` 是独立对象. 函数体内的交换只改 `x`, `y`, 不触及 `a`, `b`. 函数返回后 `x`, `y` 销毁, `a`, `b` 从未被写. 所以不变. $\blacksquare$

#### 命题 10.2 (自拟) — 用指针的 `swap` 正确

- **假设**: `x = &a`, `y = &b`; 执行上述函数体.
- **结论**: 返回后 `a` 与 `b` 的值互换.
- **证明**: 记初值 $a=A$, $b=B$. 执行 `temp = *x` 后 $temp=A$; 执行 `*x = *y` 后 $a=B$; 执行 `*y = temp` 后 $b=A$. 三次赋值都作用在 `a`, `b` 上 (通过指针), 最终 $(a,b)=(B,A)$. $\blacksquare$

#### 命题 10.3 (自拟) — 传指针仍然是传值

- **假设**: `void f(int *p) { p = NULL; }`, 调用 `f(&a)`.
- **结论**: `a` 不受影响, 只是函数内的**指针副本**被改成 `NULL`; 但 `*p = 1` 会改 `a`.
- **证明**: 指针本身也是一个值, 传参时被复制. 形参 `p` 是副本, 改 `p` 只改副本; 而 `*p` 解引用的是副本所指向的对象, 该对象与 `a` 是同一个, 故写 `*p` 会改 `a`. 因此「能改指向的对象, 不能改指针本身」. $\blacksquare$
- **推论**: 若要在函数内改「指针变量」本身, 需要传 `int **`.

#### 命题 10.4 (自拟) — 数组参数会退化为指针

- **假设**: `void f(int a[10])` 或 `void f(int a[])`, 在函数内求 `sizeof(a)`.
- **结论**: `sizeof(a)` 等于指针大小 (64 位平台 8), 不等于 $10\times4=40$; 函数**无法**从形参得知数组长度.
- **证明**: C 标准规定, 数组类型的形参在函数声明中会被调整为「指向元素类型的指针」, 即 `int a[10]` 等价 `int *a`. 因此 `a` 在函数内是指针, `sizeof` 得到指针大小. 要获得长度必须另传一个参数 (`size_t n`) 或用哨兵值. $\blacksquare$
- **实践**: 任何接收数组的函数都要同时接收长度, 这是 C 接口的固定模式.

### 课堂练习 10.1 (自拟) — 预测输出

- **题面**:

```c
void g(int *p, int n) { *p = n; p = &n; *p = 99; }
int main(void) { int a = 1; g(&a, 7); printf("%d\n", a); return 0; }
```

  输出什么?
- **解**: `*p = n` 把 `a` 改为 7; `p = &n` 让 `p` 指向**形参** `n` (局部变量); `*p = 99` 改的是 `n`, 不是 `a`. 输出 `7`.
- **要点**: 重新绑定指针不影响原对象; 这正是命题 10.3.

---

## 11. 文件 I/O: `FILE` 流 (p.18–20)

### 11.1 `FILE` 对象与流 (p.18)

**定义 11.1 (文件流 (file stream))**: 由 `FILE *` 表示的, 带**缓冲**的 I/O 通道; 它把「读/写字节」的高层操作映射到内核的**文件描述符 (file descriptor)** 上.

**定义 11.2 (缓冲 (buffering))**: 标准 I/O 库在用户空间维护的一块内存, 先把多次小读写攒起来, 再一次性调用 `read`/`write`, 以减少系统调用次数.

**函数表 (slides p.18 + 标准原型)**:

| 函数 | 原型 | 语义 | 返回值 |
|---|---|---|---|
| `fopen` | `FILE *fopen(const char *filename, const char *mode)` | 打开文件, 建立流 | 成功返回 `FILE *`; 失败 `NULL` |
| `fclose` | `int fclose(FILE *stream)` | 冲洗缓冲并关闭 | 成功 0; 失败 `EOF` |
| `fgetc` | `int fgetc(FILE *stream)` | 读下一个字符 | 该字符 (转 `int`) 或 `EOF` |
| `fgets` | `char *fgets(char *s, int count, FILE *stream)` | 读一行 (至多 `count-1` 字符) | `s` 或 `NULL` |
| `fputc` | `int fputc(int c, FILE *stream)` | 写一个字符 | 写入的字符或 `EOF` |
| `fputs` | `int fputs(const char *s, FILE *stream)` | 写字符串 (不含 `'\0'`) | 非负或 `EOF` |
| `fprintf` | `int fprintf(FILE *stream, const char *format, ...)` | 格式化写 | 写入字符数或负值 |
| `fscanf` | `int fscanf(FILE *stream, const char *format, ...)` | 格式化读 | 成功项数或 `EOF` |

### 11.2 `fopen` 的模式 (p.19)

| 模式 | 含义 | 文件不存在时 | 是否截断 |
|---|---|---|---|
| `r` | 只读, 从开头 | **失败**, 返回 `NULL` | 否 |
| `w` | 只写, 从开头 | 创建 | **是**, 清空原内容 |
| `a` | 追加写, 写到末尾 | 创建 | 否 |
| `r+` | 读写, 从开头 | 失败 | 否 |
| `w+` | 读写, 从开头 | 创建 | **是** |
| `a+` | 读写, 写在末尾 | 创建 | 否 |

#### 命题 11.1 (自拟) — `w` 与 `r+` 的关键差别是「截断」

- **假设**: 已存在文件内容为 `"abcdef"`; 分别用 `"w"` 与 `"r+"` 打开, 各写入 `"XY"`.
- **结论**: `"w"` 先把文件长度截为 0, 写后内容为 `"XY"`; `"r+"` 不截断, 写后内容为 `"XYcdef"`.
- **证明**: `"w"` 的语义是「打开用于写入, 若存在则**截断**为长度 0」; `"r+"` 的语义是「打开用于读写, 位置在开头, **不截断**」. 写入从位置 0 开始覆盖 2 字节; 前者文件只剩这 2 字节, 后者后面 4 字节保留. $\blacksquare$
- **实践**: 想「改文件中间几个字节」用 `"r+"`; 想「重写整个文件」用 `"w"`. 用错会丢数据.

### 11.3 `fgetc` 为什么返回 `int` (p.19)

slides 特意用问句标出: 「`fgetc` returns an integer ??」并说明它把下一个字符**作为 `unsigned char`** 读入.

#### 命题 11.2 (自拟) — 必须用 `int` 才能区分 `EOF`

- **假设**: 字节取值范围是 $0..255$; `EOF` 是一个负整数 (通常 $-1$).
- **结论**: 用 `char` 接收 `fgetc` 的返回值无法区分「读到字节 `0xFF`」与「文件结束」; 用 `int` 可以.
- **证明**: 字节值共 256 种, 加上 `EOF` 共 257 种状态, 需要至少 9 位才能编码; `char` 只有 8 位 (且是否有符号由实现决定). 若 `char` 有符号, 读到的 `0xFF` 会被解释为 $-1$, 与 `EOF` 相同, 循环会提前结束. `int` 至少 16 位, 能同时容纳 0..255 与 $-1$, 故可区分. $\blacksquare$
- **推论**: 正确写法是 `int c; while ((c = fgetc(fp)) != EOF) { ... }`; 不要写成 `char c`.

### 11.4 `fgets` 的边界 (p.19)

#### 命题 11.3 (自拟) — `fgets` 至多读 `count-1` 个字符

- **假设**: `char buf[count]; fgets(buf, count, fp);`; 当前行还剩 $L$ 个字符 (含换行).
- **结论**: 本次最多读入 `count-1` 个字符, 然后写 `'\0'`; 若 $L\le\text{count}-1$, 整行读完 (含换行); 否则行被截断, 剩余字符留在流中, **下一次 `fgets` 接着读**.
- **证明**: `fgets` 的语义是「读字符直到换行或已读 `count-1` 个或遇到 EOF, 再追加 `'\0'`」. 缓冲区只有 `count` 字节, 要留 1 字节给 `'\0'`, 故最多装 `count-1` 个字符. 若没读到换行就装满, 函数返回但未消费的字符仍在流中. $\blacksquare$
- **推论 (要读多少次)**: 若一行有 $L$ 个字符 (含换行), 用 `count` 读, 需要的调用次数是 $\lceil L/(\text{count}-1)\rceil$.

#### 命题 11.4 (自拟) — 缓冲把 $N$ 次系统调用变成 $N/B$ 次

- **假设**: 用 `fputc` 逐字符写 $N$ 个字节; 流的缓冲区大小为 $B$; 每次 `write` 系统调用有固定开销 $c_s$, 每次 `fputc` 的用户态开销 $c_u$.
- **结论**: 无缓冲时系统调用次数为 $N$ (每次一个字节); 有缓冲时约为 $\lceil N/B\rceil$, 总开销从 $N(c_s+c_u)$ 降到 $N c_u+\lceil N/B\rceil c_s$.
- **证明**: 缓冲未满时 `fputc` 只写内存, 不陷入内核; 缓冲满 (或 `fflush`/`fclose`) 时一次性 `write` 整个缓冲. 因此每 $B$ 字节才发生一次系统调用, 次数 $\lceil N/B\rceil$; 两次开销相加即得总开销. 由于 $c_s\gg c_u$ (系统调用要切换特权级), 节省的主要是 $c_s$ 部分. $\blacksquare$
- **注**: 这也解释了为什么 `printf` 的输出在程序崩溃时可能丢失 — 数据还在用户态缓冲里, 没 `fflush`. 调试时可在 `printf` 后加 `fflush(stdout)`, 或写 `stderr` (默认无缓冲).

### 11.5 标准流 (p.20)

**三个预定义流 (p.20)**:

```c
FILE *stdin;    /* 标准输入,  fd 0 */
FILE *stdout;   /* 标准输出,  fd 1 */
FILE *stderr;   /* 标准错误,  fd 2 */
```

- `putchar(c)` 等价于 `fputc(c, stdout)`.
- `fprintf(stderr, ...)` 用于错误信息: 它不被 shell 的 `>` 重定向到普通输出文件, 便于分离正常输出与错误.

**结论 (slides p.20)**: 有了文件流的概念, 输入输出可以**统一**成「对流的读写」, 设备, 管道, 普通文件都按同一套接口处理.

**证明思路**: `stdin`/`stdout`/`stderr` 本身就是 `FILE *`, 与 `fopen` 返回的类型相同; 因此所有流函数都能作用于它们. 设备与管道只是「打开时得到不同的文件描述符」, 上层接口不变. 这就是「一切皆文件」思想在 C 库层的体现. $\blacksquare$

### 11.6 完整示例: 统计文件的行数与最长行

下面是一个完整可编译的程序, 演示 `fopen`/`fgets`/`fclose` 与错误处理 (行数, 最长行长度):

```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(int argc, char *argv[])
{
    FILE *fp;
    char line[256];
    long lines = 0;
    size_t longest = 0;

    if (argc != 2) {
        fprintf(stderr, "Usage: %s file\n", argv[0]);
        return EXIT_FAILURE;
    }

    fp = fopen(argv[1], "r");                 /* 只读打开 */
    if (fp == NULL) {                         /* 必须检查失败 */
        perror(argv[1]);                      /* 打印 "文件名: 错误原因" */
        return EXIT_FAILURE;
    }

    while (fgets(line, sizeof line, fp) != NULL) {
        size_t len = strlen(line);
        lines++;
        if (len > longest) {
            longest = len;
        }
    }

    if (ferror(fp)) {                         /* 区分「读到 EOF」与「读出错」 */
        perror("read");
        fclose(fp);
        return EXIT_FAILURE;
    }

    fclose(fp);
    printf("lines=%ld longest=%zu\n", lines, longest);
    return EXIT_SUCCESS;
}
```

**参数与返回值**:

| 调用 | 参数 | 返回值 | 说明 |
|---|---|---|---|
| `fopen(argv[1], "r")` | 路径, 模式 | `FILE *` 或 `NULL` | 失败时 `errno` 有原因 |
| `perror(prefix)` | 前缀串 | 无 | 输出 `prefix: strerror(errno)` |
| `fgets(line, 256, fp)` | 缓冲, 容量, 流 | `line` 或 `NULL` | `NULL` 表示 EOF 或错误 |
| `strlen(line)` | 串 | 长度 | 含换行, 不含 `'\0'` |
| `ferror(fp)` | 流 | 非 0 表示有错误 | 与 `feof` 区分 |
| `fclose(fp)` | 流 | 0 或 `EOF` | 会冲洗缓冲 |

**与考点的对应**: 这段程序是 Lab 里「读文件, 按行处理」的模板; `fgets` 的截断语义 (命题 11.3) 决定了 `line` 不能太小, 否则一行被拆成多次, 统计会偏大. 若必须处理超长行, 应循环拼接或用 `getline` (POSIX).

---

## 12. 底层 I/O: 文件描述符 (p.21–23)

### 12.1 流与描述符的层次 (p.21)

slides 的说明: 文件流提供**更高层**的接口, 它**层叠在**原始的文件描述符 (file descriptor) 之上; 描述符与流都能表示「到设备/管道/套接字/普通文件的连接」; 流级 I/O 更灵活方便.

```text
应用程序
   |  printf / fopen / fgets ...        <- stdio: 带用户态缓冲, 可移植
   v
FILE 流 (FILE *)
   |  read / write / open / close ...   <- 系统调用: 进入内核
   v
文件描述符 (int)  --->  内核中的打开文件表
```

**何时必须用描述符 (slides p.21 的三条)**:

1. 要做**特定于某类设备**的控制操作 (如 `ioctl`), 流接口不暴露.
2. 要把**整个文件读进内存**再解析 — 直接 `read` 更直接, 也避免流的缓冲干扰.
3. 要把描述符**传给子进程** — 子进程无法直接继承 `FILE *` 这套用户态缓冲状态.

#### 命题 12.1 (自拟) — 流不能被子进程直接继承的原因

- **假设**: 父进程用 `FILE *` 打开文件, 缓冲区里有未冲洗的数据; 调用 `fork` 创建子进程.
- **结论**: 子进程继承的是 **fd 表**与 `FILE` 结构的**内存副本**; 二者不共享同一份用户态缓冲, 因此父子各自冲洗缓冲会把同一批数据写两次.
- **证明**: `FILE` 结构位于父进程的**用户态内存**, `fork` 会复制地址空间, 于是子进程得到一份**副本** (含缓冲区内容的副本). 若父子都 `fclose` (隐式 `fflush`), 同一批缓冲数据会被写两次, 文件内容重复. 而文件描述符表也被复制, 但两者指向内核中**同一个打开文件描述**, 共享文件偏移. 因此「用 fd 显式传递」比「继承流」语义清楚. $\blacksquare$
- **实践**: `fork` 之后子进程若要用 stdio, 应先 `fflush(NULL)` 再 `fork`, 或直接用 fd.

### 12.2 描述符与 `open` (p.22)

**定义 12.1 (文件描述符 (file descriptor, fd))**: 内核分配给「已打开文件」的**小的非负整数**, 是进程访问该文件的句柄; 进程的 fd 表把整数映射到内核的打开文件描述.

**预定义描述符**: `0` = stdin, `1` = stdout, `2` = stderr.

```c
#include <fcntl.h>
int open(const char *filename, int flags[, mode_t mode]);
int close(int filedes);
```

**flags (slides p.22)**: 用**按位或 (bitwise OR)** 组合; 常用值如下 (Linux 上的八进制值):

| flag | 值 | 含义 |
|---|---|---|
| `O_RDONLY` | `0` | 只读 |
| `O_WRONLY` | `1` | 只写 |
| `O_RDWR` | `2` | 读写 |
| `O_CREAT` | `0100` (64) | 不存在则创建 |
| `O_EXCL` | `0200` (128) | 与 `O_CREAT` 合用: 已存在则失败 |
| `O_TRUNC` | `01000` (512) | 已存在则截断为 0 |
| `O_APPEND` | `02000` (1024) | 每次写都追加到末尾 |

**mode (slides p.22)**: 与访问权限有关, **只在指定 `O_CREAT` 时相关**; 例如 `0644` 表示 owner 读写, group 与其他只读.

#### 命题 12.2 (自拟) — flags 是互不重叠的位, 所以能按位或

- **假设**: 每个 flag 对应一个二进制位; 组合通过 `|` 完成.
- **结论**: 任意组合都能唯一还原出「用了哪些 flag」; 例如 `O_WRONLY | O_CREAT | O_TRUNC` 的值为 $1|64|512=577$.
- **证明**: 各 flag 的值为 $2$ 的幂或 0: $1=2^0$, $64=2^6$, $512=2^9$. 按位或把各位置 1, 不同位互不影响, 故结果为 $1+64+512=577$; 从结果中检查某一位是否为 1 即可判断该 flag 是否存在. 若两个 flag 共用一位, 就无法区分, 标准不会这样定义. $\blacksquare$
- **注**: `O_RDONLY` 是 0, 所以「只读」就是「不加写标志」; 这也是为什么 `open(path, O_RDONLY)` 的 flags 值为 0.

#### 命题 12.3 (自拟) — `mode` 最终权限 = `mode & ~umask`

- **假设**: 进程的 `umask` 为 `022`; 调用 `open(path, O_CREAT|O_WRONLY, 0666)`.
- **结论**: 实际创建的权限是 $0666\ \&\ \sim022 = 0644$.
- **证明**: `umask` 的每一位表示「要屏蔽掉的权限位」. `~022` 在低 9 位上是 `755` (八进制). 按位与: $0666\ \&\ 0755$ 逐位: 6&7=6, 6&5=4, 6&5=4, 故得 `0644`. 即 group 与 other 的写位被屏蔽. $\blacksquare$
- **实践**: 这就是为什么 `fopen(..., "w")` 创建的文件通常是 `0644` 而不是 `0666`.

### 12.3 `read` / `write` (p.23)

```c
#include <unistd.h>
ssize_t read(int filedes, void *buffer, size_t size);
ssize_t write(int filedes, const void *buffer, size_t size);
```

**语义 (slides p.23)**:

- `read` 把「一块信息」从已打开文件读到**内存中的缓冲区**, 数据按字节序列装入.
- `write` 把内存中连续的 `size` 字节写到已打开文件.

**返回值**:

| 返回值 | `read` | `write` |
|---|---|---|
| $>0$ | 实际读到的字节数 | 实际写出的字节数 |
| $0$ | 文件结束 (EOF) | 通常不出现 (写 0 字节无意义) |
| $-1$ | 出错, 原因在 `errno` | 出错, 原因在 `errno` |

**类型 `ssize_t`**: 有符号的 `size_t`, 因为它要能返回 $-1$.

#### 命题 12.4 (自拟) — `write` 可能「短写」, 必须循环

- **假设**: 请求写 `size` 字节到 fd; 目标可能是普通文件, 管道, 套接字, 或磁盘已满.
- **结论**: `write` 的返回值 $n$ 可以满足 $0<n<\text{size}$; 只调用一次不能保证全部写完.
- **证明思路**: POSIX 只保证「写入不超过 `size` 字节」, 不保证一次写完. 对管道, 若剩余空间小于 `size`, 内核先写一部分; 对普通文件, 磁盘满时也可能部分成功; 若被信号中断且已写部分, 返回已写字节数. 因此正确做法是循环, 直到写完或出错. $\blacksquare$
- **推论**: `io.c` 的 `write_all` 正是这个循环 (见 §12.4); 忽略短写会**静默丢失数据**.

#### 命题 12.5 (自拟) — `read` 也可能「短读」, 且 `0` 只表示 EOF

- **假设**: 请求读 `size` 字节; 文件剩余不足 `size`, 或读到的是管道/终端.
- **结论**: `read` 返回实际可用的字节数, 可能小于 `size`; 返回 0 当且仅当已到文件末尾 (对普通文件).
- **证明**: `read` 的语义是「至多读 `size` 字节」, 内核有多少给多少. 对普通文件, 只有位置到达末尾才返回 0; 对管道, 写端关闭且无数据时返回 0; 对终端, 一行一行给. 因此不能假设一次读满. $\blacksquare$
- **实践**: 读文件时要循环累加, 直到返回 0; 不能用「一次 `read` 的返回值等于文件大小」来判断读完.

#### 命题 12.6 (自拟) — `fork` 后父子共享文件偏移

- **假设**: 父进程打开文件得到 fd, 未读; `fork` 后父子都从该 fd 读.
- **结论**: 父子共享**同一个文件偏移**, 一方读走 $k$ 字节, 另一方的下一次读从 $k$ 之后开始; 总读取不重复.
- **证明**: `fork` 复制 fd 表, 但两个表项指向内核中**同一个打开文件描述 (open file description)**, 偏移量保存在后者里, 而不是 fd 表项里. 因此任意一方推进偏移, 另一方都看到. 若要各自独立偏移, 需 `dup` 后各自 `lseek`, 或重新 `open`. $\blacksquare$
- **注**: 这一点在 Lec04 (进程) 与 Lec14 (文件) 都会再用到.

### 12.4 p.21–23 的配套程序 `io.c` 全文

```c
#define _POSIX_C_SOURCE 200809L

#include <errno.h>
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

static void print_usage(const char *program)
{
    fprintf(stderr, "Usage: %s [path]\n", program);
    fprintf(stderr, "Default path: ./io_demo_output.txt\n");
}

static int write_all(int file_descriptor, const char *data, size_t length)
{
    size_t written = 0;

    while (written < length) {
        ssize_t result = write(file_descriptor, data + written, length - written);

        if (result < 0) {
            if (errno == EINTR) {          /* 被信号中断: 重试 */
                continue;
            }
            return -1;                     /* 其他错误: 交给调用者 */
        }
        if (result == 0) {                 /* 写 0 字节: 视为错误, 否则会死循环 */
            errno = EIO;
            return -1;
        }

        written += (size_t)result;         /* 只推进实际写出的字节数 */
    }

    return 0;
}

int main(int argc, char *argv[])
{
    const char *path = "io_demo_output.txt";
    const char message[] = "hello world\n";
    const size_t message_length = sizeof(message) - 1;
    int file_descriptor;

    if (argc > 2) {
        print_usage(argv[0]);
        return EXIT_FAILURE;
    }
    if (argc == 2) {
        path = argv[1];
    }

    file_descriptor = open(path, O_WRONLY | O_CREAT | O_TRUNC, 0644);

    write_all(file_descriptor, message, message_length);

    close(file_descriptor);

    printf("Wrote %zu bytes to %s\n", message_length, path);
    return EXIT_SUCCESS;
}
```

**一处需要注意的省略**: 原程序**没有检查** `open` 与 `write_all` 的返回值. 若 `open` 失败 (如目录不存在, 无写权限), `file_descriptor` 为 $-1$, 后续 `write` 会对 $-1$ 操作并失败, 但程序仍打印 "Wrote ...", 给出误导性的成功信息. 生产代码应写成:

```c
    file_descriptor = open(path, O_WRONLY | O_CREAT | O_TRUNC, 0644);
    if (file_descriptor < 0) {
        perror(path);
        return EXIT_FAILURE;
    }
    if (write_all(file_descriptor, message, message_length) != 0) {
        perror("write");
        close(file_descriptor);
        return EXIT_FAILURE;
    }
    close(file_descriptor);
```

**参数与返回值**:

| 项 | 说明 |
|---|---|
| `argv[1]` (可选) | 输出文件路径; 缺省 `io_demo_output.txt` |
| `open` 的 flags 为 `O_WRONLY` 加 `O_CREAT` 加 `O_TRUNC` (按位或) | 只写, 不存在则创建, 存在则清空; 权限 `0644` 再经 `umask` 过滤 |
| `write_all(fd, data, len)` | 循环写直到写完; 成功返回 0, 失败返回 $-1$ |
| `close(fd)` | 释放描述符; 进程退出时内核也会关闭, 但显式关闭是好习惯 |
| 退出码 | 成功 0; 参数错误或 I/O 错误非 0 |

**算一下**: `message` 是 `"hello world\n"`, `sizeof(message)` 含结尾 `'\0'` 为 13, 故 `message_length = 12`; 程序打印 `Wrote 12 bytes`, 用 `xxd` 看文件内容是

```text
00000000: 6865 6c6c 6f20 776f 726c 640a            hello world.
```

即 12 个字节, 无 `'\0'` — 因为用 `write` 写的是**指定长度**的字节, 不是 C 字符串.

**`write_all` 的三个细节 (都是考点)**:

1. `data + written` 与 `length - written`: 每次从上次停下的位置继续, 请求剩余长度.
2. `EINTR`: 系统调用可能被信号打断; 这不是真错误, 应重试.
3. `result == 0`: 对普通文件几乎不会发生, 但对某些特殊 fd 可能; 若不处理会**死循环** (因为 `written` 不前进).

**与 p.21–23 的对应**: 这段代码正好演示「流 vs 描述符」的第一条差别 — 它绕过了 `FILE` 的缓冲, 直接 `open`/`write`/`close`, 所以文件内容与写入顺序完全确定, 不会因为崩溃丢缓冲.

---

## 13. `man` 命令 (p.24–25)

### 13.1 手册节 (section)

| section | 内容 | 例子 |
|---|---|---|
| 1 | 用户命令 | `man 1 ls` |
| 2 | **系统调用** (内核接口) | `man 2 open`, `man 2 fork` |
| 3 | **库函数** (C 库) | `man 3 printf`, `man 3 malloc` |
| 5 | 文件格式 | `man 5 passwd` |
| 7 | 概念/约定 | `man 7 signal` |
| 8 | 系统管理命令 | `man 8 mount` |

**用法 (slides p.24)**:

```bash
man fork          # 直接查 fork; 若有同名条目, 显示编号最小的那个
man -f open       # 列出所有叫 open 的手册页 (等价于 whatis open)
man 2 open        # 指定看 section 2: 系统调用 open
man 3 printf      # 指定看 section 3: 库函数 printf
man man           # 看 man 自己的用法
```

**结论 (slides p.24)**: 系统里同一个名字可能有多份手册页, 返回的**可能不是你要的那个**; 用 `man -f` 先列出, 再选编号.

#### 命题 13.1 (自拟) — 「同名不同节」不是重复, 而是不同层次的接口

- **假设**: `open` 在 section 2 与 section 3 都有条目.
- **结论**: section 2 的 `open` 是**系统调用** (参数是 flags/mode, 返回 fd); section 3 的 `open` 是**库函数** (可能带额外封装). 二者语义相关但不是同一个符号.
- **证明**: 手册按「接口所属层次」分节, 不是按名字去重. 系统调用由内核实现, 库函数由 C 库实现; 同名可以共存, 因为链接时解析的符号不同 (库函数最终也可能调用系统调用). 若只看名字不看节, 就会读到错误的参数表. $\blacksquare$
- **实践**: 查「系统调用怎么用」看 section 2; 查「C 库函数怎么用」看 section 3 (例如 `printf` 在 3, 没有 2).

### 课堂练习 13.1 (自拟) — 选对节

- **题面**: 要查 `fork` 的返回值语义, 应该用哪条命令? 要查 `printf` 的格式说明, 呢?
- **解**: `fork` 是系统调用, 用 `man 2 fork` (或直接 `man fork`, 因为通常只有 2 节); `printf` 是库函数, 用 `man 3 printf`.
- **要点**: 先想「这是内核接口还是 C 库」, 再决定节号.

---

## 14. 命令行参数 (p.26–27)

### 14.1 `main` 的完整声明 (p.26)

```c
int main(int argc, char *argv[]);
/* 等价写法: int main(int argc, char **argv) */
```

| 符号 | 含义 |
|---|---|
| `argc` | 参数个数 (**含**程序名自身) |
| `argv[0]` | 程序名 (或调用时写的路径) |
| `argv[1]` ... `argv[argc-1]` | 其余参数 |
| `argv[argc]` | 标准保证为 `NULL` (哨兵) |

**slides p.26 的例子**: `ps aux`; `ls -l`; `ls -l -t -r` 时 `argc=4`, `argv[0]="ls"`, `argv[1]="-l"`, `argv[2]="-t"`, `argv[3]="-r"`.

#### 命题 14.1 (自拟) — `argc` 恰好比「用户写的参数个数」多 1

- **假设**: shell 按空白切分命令行, 程序名算第 0 个参数.
- **结论**: 若用户写了 $k$ 个参数, 则 `argc = k+1`; `argv` 的有效下标是 $0..k$, 且 `argv[k+1] == NULL`.
- **证明**: 程序名本身要被传入 (否则程序无法知道自己叫什么), 故参数向量长度是 $k+1$; C 标准要求 `argv[argc]` 是空指针作为结尾标记, 所以数组实际有 $k+2$ 个槽, 但 `argc` 只数到 $k+1$. $\blacksquare$
- **代入**: `./a.out 12 abc 43 def` $\to$ $k=4$, `argc=5`.

### 14.2 p.27 的完整程序

```c
#include <stdio.h>
int main(int argc, char **argv)
{
int i = 1;
printf("You have entered %d arguments\n", argc);
printf("They are:\n");
printf("CMD: %s\n", argv[0]);
while (i < argc) {
printf("arg%d: %s\n", i, argv[i]);
i++;
}
return 0;
}
```

**运行 (slides p.27)**:

```text
Cprog> ./a.out 12 abc 43 def
You have entered 5 arguments
They are:
CMD: ./a.out
arg1: 12
arg2: abc
arg3: 43
arg4: def
```

**逐行说明**:

| 行 | 作用 |
|---|---|
| `int i = 1;` | 从 1 开始, 因为 `argv[0]` 是程序名, 单独打印 |
| `printf("... %d ...", argc)` | 先报总数 |
| `printf("CMD: %s\n", argv[0])` | 打印程序名 |
| `while (i < argc)` | 遍历 `argv[1]..argv[argc-1]` |
| `argv[i]` | 第 $i$ 个参数字符串 |

**注意**: `argv` 里的都是**字符串**; 要当数字用必须转换.

### 14.3 字符串转数字

| 函数 | 原型 | 行为 | 缺点 |
|---|---|---|---|
| `atoi` | `int atoi(const char *s)` | 转 `int` | **无法区分**「0」与「不是数字」 |
| `atol` / `atof` | 类似 | 转 `long` / `double` | 同上 |
| `strtol` | `long strtol(const char *s, char **end, int base)` | 转 `long`, `end` 指出停在哪 | 需要检查 `end` 与 `errno` |

#### 命题 14.2 (自拟) — 为什么示例程序用 `strtol` 而不是 `atoi`

- **假设**: 用户可能输入 `abc`, `12x`, 或超出 `int` 范围的数.
- **结论**: `atoi` 对这三种情况都返回 0 或截断值, 无法与合法输入区分; `strtol` 通过 `end` 指针与 `errno` 能区分.
- **证明**: `atoi` 的返回值只有一个整数, 没有「成功/失败」通道; 输入 `abc` 时它返回 0, 而输入 `0` 也返回 0, 信息已丢失. `strtol` 返回转换结果的同时, 把「第一个未转换字符」的地址写入 `end`: 若 `*end != '\0'`, 说明后面还有垃圾; 若 `end == s`, 说明一个字符都没转换; 若结果越界, 设 `errno = ERANGE`. 三个信号合起来足以判定失败. $\blacksquare$
- **代码 (与 `cpu.c` 的 `parse_positive_int` 同构)**:

```c
#include <errno.h>
#include <limits.h>
#include <stdlib.h>

int parse_int(const char *text, int *value)
{
    char *end = NULL;
    long parsed;

    errno = 0;
    parsed = strtol(text, &end, 10);
    if (errno == ERANGE || end == text || *end != '\0' ||
        parsed < INT_MIN || parsed > INT_MAX) {
        return -1;
    }
    *value = (int)parsed;
    return 0;
}
```

**参数与返回值**: 输入 `text`, 输出 `*value`; 成功 0, 失败 $-1$. 四个检查分别对应「溢出」「没转换」「有残余字符」「超出 `int` 范围」.

---

## 15. 布尔 (Boolean) (p.28)

### 15.1 传统约定 (p.28)

slides 的说法: C 传统上用「**0 与 `NULL` 指针为假, 其他值为真**」的约定 (布尔 (Boolean) 值).

#### 命题 15.1 (自拟) — 条件表达式只看「是否为 0」

- **假设**: `if (e)` 中的 `e` 是任意标量表达式 (整数, 指针, 浮点).
- **结论**: `e` 与 0 比较: 等于 0 走 `else`, 不等于 0 走 `then`; 与 `e` 的具体大小无关.
- **证明**: C 标准规定 `if` 的条件按「与 0 比较是否相等」解释. 因此 `if (-1)`, `if (0.5)`, `if ("x")` (指针非空) 都为真. $\blacksquare$
- **陷阱**: `if (x = 1)` 是**赋值**, 表达式的值是 1, 恒真; 编译器通常给 `-Wparentheses` 警告. 应写 `if (x == 1)`.

#### 命题 15.2 (自拟) — `if (x = 0)` 恒假, `if (x = 1)` 恒真

- **假设**: `x` 是 `int`; 条件写成赋值表达式.
- **结论**: 前者恒走 `else`, 后者恒走 `then`; 且 `x` 被赋成 0 或 1.
- **证明**: 赋值表达式的值是**赋进去的值**. `x = 0` 的值为 0, 条件为假; `x = 1` 的值为 1, 条件为真. 与 `x` 原来的值无关. $\blacksquare$

### 15.2 C99 的 `<stdbool.h>` (p.28)

slides 的说明: 布尔类型在 C99 中加入; `#include <stdbool.h>` 后可用 C++ 风格的 `bool`, `true`, `false`; 该头文件定义:

| 宏 | 展开为 |
|---|---|
| `bool` | `_Bool` |
| `true` | 整数常量 `1` |
| `false` | 整数常量 `0` |

**定义 15.1 (`_Bool`)**: C99 引入的布尔类型关键字; 它的大小由实现决定 (常见为 1 字节), 取值只有 0 与 1.

#### 命题 15.3 (自拟) — 赋给 `_Bool` 的任何非零值都变成 1

- **假设**: `bool b; b = 42;` 或 `b = 0.5;`.
- **结论**: `b` 的值是 1, 不是 42 或 0.5.
- **证明**: C 标准规定, 转换为 `_Bool` 时, 与 0 不相等的值转换为 1, 等于 0 的转换为 0. 这是**布尔归一化**, 不是保留原值. 因此 `b == 1` 为真, 但 `b == 42` 为假. $\blacksquare$
- **推论**: `bool` 适合做标志; 若要保留原值 (如错误码), 用 `int`.

#### 命题 15.4 (自拟) — `bool` 不是新类型, 只是宏

- **假设**: `#include <stdbool.h>`; 代码里写 `bool`.
- **结论**: 预处理后 `bool` 变成 `_Bool`; `true`/`false` 变成 `1`/`0`. 因此 `printf("%d", true)` 输出 1.
- **证明**: `<stdbool.h>` 的内容是 `#define bool _Bool`, `#define true 1`, `#define false 0`; 预处理阶段做纯文本替换, 编译器看到的只有 `_Bool` 与字面量. $\blacksquare$
- **注**: 在 C++ 里 `bool`, `true`, `false` 是**关键字**, 不需要这个头文件; 这也是「C 与 C++ 相似但不同」的一个例子.

---

## 16. 配套示例程序: 从 C 到 OS 概念 (`code example/`)

同目录的 `code example/` 有 5 个 C 程序与 1 个 `Makefile`. 它们不是语法练习, 而是**把本讲的 C 知识直接接到后续 OS 讲次**: `cpu.c` 看 CPU 虚拟化, `mem.c` 看地址空间, `io.c` 看文件描述符, `threads.c` / `threads_mutex.c` 看并发与同步. 下面逐个给全文与解释.

### 16.1 `Makefile` 全文

```make
CC = gcc
CFLAGS = -std=c11 -O0
THREAD_FLAGS = -pthread
PROGRAMS = cpu mem threads threads_mutex io

.PHONY: all clean

all: $(PROGRAMS)

cpu: cpu.c
	$(CC) $(CFLAGS) $< -o $@

mem: mem.c
	$(CC) $(CFLAGS) $< -o $@

threads: threads.c
	$(CC) $(CFLAGS) $(THREAD_FLAGS) $< -o $@

threads_mutex: threads_mutex.c
	$(CC) $(CFLAGS) $(THREAD_FLAGS) $< -o $@

io: io.c
	$(CC) $(CFLAGS) $< -o $@

clean:
	rm -f $(PROGRAMS)
```

> **排版说明**: 原文件用 `$(CC)` 这类写法引用变量, 用 `$@` (目标名) 与 `$<` (第一个依赖) 这两个自动变量. 本文一律写作 `$(CC)` 与 `$@` / `$<` — GNU make 把 `$(X)` 与 `${X}` 视为等价, 编译行为完全相同.

**逐项解释**:

| 元素 | 含义 |
|---|---|
| `CC = gcc` | 变量定义; 后面用 CC 这个变量名引用 |
| `CFLAGS = -std=c11 -O0` | C11 标准, **关闭优化** (`-O0`). 关闭优化对 `threads.c` 很关键: 开 `-O2` 时编译器可能把循环优化掉, 竞态反而消失 |
| `THREAD_FLAGS = -pthread` | 链接 Pthread 并定义线程相关宏; 必须加在**编译与链接**命令上 |
| `PROGRAMS = ...` | 目标列表 |
| `.PHONY: all clean` | 声明 `all`/`clean` 不是真实文件, 避免与同名文件冲突 |
| `all: PROGRAMS` | 默认目标: 依赖 5 个程序 (`PROGRAMS` 变量) |
| `cpu: cpu.c` + 缩进命令 | 规则: 由 `cpu.c` 生成 `cpu` |
| `$<` / `$@` | 自动变量: 第一个依赖 / 目标名 |
| `clean:` + `rm -f` | 删除产物; `-f` 让文件不存在也不报错 |

**编译与运行 (来自 `README.md`)**:

```bash
make                                   # 生成 5 个可执行文件
taskset -c 0 ./cpu "I am A" 5          # 绑定到 CPU 0
./threads 100000                       # 竞态版
./threads_mutex 100000                 # 互斥版
./io                                   # 写 io_demo_output.txt
make clean                             # 清理
```

**`taskset -c 0` 的作用**: 把进程绑定到 0 号 CPU. 多进程示例若不加绑定, 会被内核分散到不同核, 观察不到「同一个 CPU 上轮转」的效果.

**`setarch x86_64 -R` 的作用**: 关闭 **地址空间布局随机化 (Address Space Layout Randomization, ASLR)**, 让 `mem.c` 打印的地址在多次运行间稳定, 便于比较.

### 16.2 `cpu.c`: 观察 CPU 虚拟化

```c
#define _GNU_SOURCE
#define _POSIX_C_SOURCE 200809L

#include <errno.h>
#include <sched.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <unistd.h>

enum {
    DEFAULT_ROUNDS = 5,
    MAX_ROUNDS = 1000000
};

static void print_usage(const char *program)
{
    fprintf(stderr, "Usage: %s [message] [rounds]\n", program);
    fprintf(stderr, "Defaults: message=A, rounds=%d\n", DEFAULT_ROUNDS);
}

static int parse_positive_int(const char *text, const char *name, int *value)
{
    char *end = NULL;
    long parsed;

    errno = 0;
    parsed = strtol(text, &end, 10);
    if (errno == ERANGE || end == text || *end != '\0' ||
        parsed < 1 || parsed > MAX_ROUNDS) {
        fprintf(stderr, "Invalid %s: %s (must be 1..%d)\n",
                name, text, MAX_ROUNDS);
        return -1;
    }

    *value = (int)parsed;
    return 0;
}

/* The book's Spin(1), written locally so this file has no hidden dependency. */
static void spin_for_one_second(void)
{
    struct timespec start;
    struct timespec now;

    if (clock_gettime(CLOCK_MONOTONIC, &start) == -1) {
        perror("clock_gettime");
        exit(EXIT_FAILURE);
    }

    for (;;) {
        double elapsed;

        if (clock_gettime(CLOCK_MONOTONIC, &now) == -1) {
            perror("clock_gettime");
            exit(EXIT_FAILURE);
        }

        elapsed = (double)(now.tv_sec - start.tv_sec) +
                  (double)(now.tv_nsec - start.tv_nsec) / 1000000000.0;
        if (elapsed >= 1.0) {
            return;
        }
    }
}

int main(int argc, char *argv[])
{
    const char *message = "A";
    int rounds = DEFAULT_ROUNDS;

    if (argc > 3) {
        print_usage(argv[0]);
        return EXIT_FAILURE;
    }

    if (argc >= 2) {
        message = argv[1];
    }
    if (argc == 3 && parse_positive_int(argv[2], "rounds", &rounds) != 0) {
        return EXIT_FAILURE;
    }

    for (int i = 0; i < rounds; ++i) {
        int current_cpu;

        spin_for_one_second();
        current_cpu = sched_getcpu();

        printf("(%ld) [CPU %d] p: %s\n", (long)getpid(), current_cpu, message);
        fflush(stdout);
    }

    return EXIT_SUCCESS;
}
```

**参数与输出**:

| 项 | 说明 |
|---|---|
| `argv[1]` | 打印的标签, 缺省 `"A"` |
| `argv[2]` | 轮数, 缺省 5; 必须是 $1..1000000$ |
| 每轮 | 忙等 **1 秒**, 再取当前 CPU 号, 打印 `(pid) [CPU n] p: 标签` |
| 输出例 | `(12345) [CPU 0] p: A` |
| 退出码 | 参数错误非 0, 正常 0 |

**与考点的对应**:

1. **`spin_for_one_second` 是忙等 (busy wait)**: 它不睡眠, 一直占着 CPU 读时钟. 三个这样的进程绑在同一个 CPU 上, 就会**互相抢占**, 输出交错 — 这直观展示了 **CPU 虚拟化 (CPU virtualization)**: 物理上只有一个 CPU, 每个进程都「以为自己一直在跑」.
2. **`sched_getcpu()`** 返回当前线程所在的 CPU 号; 不加 `taskset` 时, 多进程可能在不同核上, 输出里 CPU 号会不同.
3. **`getpid()`** 打印进程号, 用于区分是哪个进程的输出行.
4. **`fflush(stdout)`**: 输出是行缓冲/全缓冲, 不冲洗可能丢失或乱序; 这里每次打印后冲洗, 保证时间顺序可见.
5. **时间计算**: 每轮 1 秒, 5 轮 = 5 秒; 3 个进程并发绑在 1 个 CPU 上, 墙钟时间约 $3\times5=15$ 秒 (不是 5 秒) — 因为 CPU 只有一个, 忙等是**真占 CPU**.

**运行方式 (README)**:

```bash
./cpu "I am A" 5
./cpu "I am A" 5 & ./cpu "I am B" 5 & ./cpu "I am C" 5 & wait
```

#### 命题 16.1 (自拟) — 三个忙等进程的总墙钟时间约为 $3T$

- **假设**: 3 个进程各忙等 $T$ 秒, 都绑定到**同一个** CPU; 忽略调度开销与其他负载.
- **结论**: 从第一个进程启动到最后一个结束, 墙钟时间约为 $3T$, 而不是 $T$.
- **证明**: 忙等进程在等待期间**始终处于可运行状态**, 不会让出 CPU. 单 CPU 在任一时刻只能运行一个进程, 因此 3 个进程的 CPU 时间总和 $3T$ 必须串行地分摊到墙钟时间上; 在无空闲的前提下, 墙钟时间 $\ge3T$. 调度开销使实际值略大于 $3T$. $\blacksquare$
- **推论**: 把同样的程序绑到 3 个不同核上, 墙钟时间回落到约 $T$ — 这就是「核数」与「并发度」的关系, 也是 Lec06 调度与 Lec07 线程要讨论的.

### 16.3 `mem.c`: 观察地址空间

```c
#define _POSIX_C_SOURCE 200809L

#include <errno.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <unistd.h>

enum {
    DEFAULT_ROUNDS = 5,
    MAX_ROUNDS = 1000000
};

static void print_usage(const char *program)
{
    fprintf(stderr, "Usage: %s [initial-value] [rounds]\n", program);
    fprintf(stderr, "Defaults: initial-value=0, rounds=%d\n", DEFAULT_ROUNDS);
}

static int parse_int(const char *text, const char *name, int *value)
{
    char *end = NULL;
    long parsed;

    errno = 0;
    parsed = strtol(text, &end, 10);
    if (errno == ERANGE || end == text || *end != '\0' ||
        parsed < INT_MIN || parsed > INT_MAX) {
        fprintf(stderr, "Invalid %s: %s\n", name, text);
        return -1;
    }

    *value = (int)parsed;
    return 0;
}

static int parse_positive_int(const char *text, const char *name, int *value)
{
    char *end = NULL;
    long parsed;

    errno = 0;
    parsed = strtol(text, &end, 10);
    if (errno == ERANGE || end == text || *end != '\0' ||
        parsed < 1 || parsed > MAX_ROUNDS) {
        fprintf(stderr, "Invalid %s: %s (must be 1..%d)\n",
                name, text, MAX_ROUNDS);
        return -1;
    }

    *value = (int)parsed;
    return 0;
}

/* The book's Spin(1), written locally so this file has no hidden dependency. */
static void spin_for_one_second(void)
{
    struct timespec start;
    struct timespec now;

    if (clock_gettime(CLOCK_MONOTONIC, &start) == -1) {
        perror("clock_gettime");
        exit(EXIT_FAILURE);
    }

    for (;;) {
        double elapsed;

        if (clock_gettime(CLOCK_MONOTONIC, &now) == -1) {
            perror("clock_gettime");
            exit(EXIT_FAILURE);
        }

        elapsed = (double)(now.tv_sec - start.tv_sec) +
                  (double)(now.tv_nsec - start.tv_nsec) / 1000000000.0;
        if (elapsed >= 1.0) {
            return;
        }
    }
}

int main(int argc, char *argv[])
{
    int initial_value = 0;
    int rounds = DEFAULT_ROUNDS;
    int *p;

    if (argc > 3) {
        print_usage(argv[0]);
        return EXIT_FAILURE;
    }

    if (argc >= 2 && parse_int(argv[1], "initial-value", &initial_value) != 0) {
        return EXIT_FAILURE;
    }
    if (argc == 3 && parse_positive_int(argv[2], "rounds", &rounds) != 0) {
        return EXIT_FAILURE;
    }

    p = malloc(sizeof(*p));

    *p = initial_value;
    printf("(%ld) memory address of p: %p\n", (long)getpid(), (void *)p);
    fflush(stdout);

    for (int i = 0; i < rounds; ++i) {
        spin_for_one_second();
        (*p)++;
        printf("(%ld) p: %d\n", (long)getpid(), *p);
        fflush(stdout);
    }

    free(p);
    return EXIT_SUCCESS;
}
```

**参数与输出**:

| 项 | 说明 |
|---|---|
| `argv[1]` | `p` 指向的整数初值, 缺省 0 |
| `argv[2]` | 轮数, 缺省 5 |
| 首行 | `(pid) memory address of p: 0x...` — 打印**虚拟地址** |
| 每轮 | 忙等 1 秒, 再 `(*p)++`, 打印新值 |
| 输出例 | `(12345) memory address of p: 0x7f8a2c4056b0` / `(12345) p: 1` |

**与考点的对应**:

1. **`%p` 打印的是虚拟地址 (virtual address)**, 不是物理地址. 两个进程即使打印出**相同**的 VA, 也各自映射到不同的物理页 (Lec10 地址空间, Lec11 分页).
2. **`malloc(sizeof(*p))`**: 用 `sizeof(*p)` 而不是 `sizeof(int)`, 好处是若把 `p` 的类型改成 `long *`, 分配大小自动跟着变 — 这是 slides 强调「用 `sizeof` 保证可移植」的进阶写法.
3. **关掉 ASLR (`setarch -R`)** 后, 同一程序多次运行的 `p` 地址相同; 不关时每次不同. 这解释了为什么「地址」不能写死在程序里.
4. **`(*p)++` 与 `*p++` 的区别**: 前者自增**指向的值**, 后者自增**指针**. 本程序要前者, 故加括号.

#### 命题 16.2 (自拟) — 两个进程的相同虚拟地址对应不同物理地址

- **假设**: 两个进程各自 `malloc` 得到同一虚拟地址 $v$ (关闭 ASLR 时很可能); 两者都写 $v$.
- **结论**: 一个进程写 $v$ 不会改变另一个进程读到的值; 二者的物理页不同.
- **证明**: 每个进程有独立的**页表**, 把虚拟页号映射到物理页框号. 相同的 $v$ 只说明两进程的虚拟页号相同, 不说明页表项相同. 硬件翻译用**当前进程的页表基址寄存器**, 因此同一 $v$ 在两个进程里可以指向不同页框. 写操作只改本进程映射到的页框. $\blacksquare$
- **运行方式**: `setarch x86_64 -R ./mem 100 5 & setarch x86_64 -R ./mem 200 5 & wait` — 两个进程各打印自己的地址与递增序列, 互不影响.

### 16.4 `io.c`: 底层文件 I/O

`io.c` 的全文与逐项解释见 **§12.4** (同一个文件, 不重复粘贴). 这里只补 README 的运行方式与观察点:

```bash
./io                     # 写默认文件
cat io_demo_output.txt   # 应看到 hello world
./io /tmp/out.txt        # 指定路径
```

观察点: 文件内容恰好 12 字节, 没有 `'\0'`; 若把 `open` 的 `O_TRUNC` 去掉, 重复运行会在原内容后覆盖 (而不是追加), 可能留下旧内容的后半段 — 这是 `w` 与 `r+` 差别 (命题 11.1) 在 fd 层的对应.

### 16.5 `threads.c`: 竞态 (race)

```c
#define _POSIX_C_SOURCE 200809L

#include <errno.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <pthread.h>

enum {
    DEFAULT_LOOPS = 100000,
    MAX_LOOPS = 100000000
};

int counter = 0;
int loops = DEFAULT_LOOPS;
pthread_mutex_t counter_mutex = PTHREAD_MUTEX_INITIALIZER;

static void print_usage(const char *program)
{
    fprintf(stderr, "Usage: %s [loops]\n", program);
    fprintf(stderr, "Default: loops=%d\n", DEFAULT_LOOPS);
}

static int parse_positive_int(const char *text, const char *name, int *value)
{
    char *end = NULL;
    long parsed;

    errno = 0;
    parsed = strtol(text, &end, 10);
    if (errno == ERANGE || end == text || *end != '\0' ||
        parsed < 1 || parsed > MAX_LOOPS) {
        fprintf(stderr, "Invalid %s: %s (must be 1..%d)\n",
                name, text, MAX_LOOPS);
        return -1;
    }

    *value = (int)parsed;
    return 0;
}

static void *worker(void *arg)
{
    (void)arg;

    for (int i = 0; i < loops; ++i) {
        counter++;
    }

    return NULL;
}

int main(int argc, char *argv[])
{
    pthread_t p1;
    pthread_t p2;
    int join_failed = 0;

    if (argc > 2) {
        print_usage(argv[0]);
        return EXIT_FAILURE;
    }
    if (argc == 2 && parse_positive_int(argv[1], "loops", &loops) != 0) {
        return EXIT_FAILURE;
    }

    printf("Initial value : %d\n", counter);

    pthread_create(&p1, NULL, worker, NULL);
    pthread_create(&p2, NULL, worker, NULL);

    pthread_join(p1, NULL);
    pthread_join(p2, NULL);

    printf("Final value   : %d\n", counter);
    printf("Expected value: %d\n", 2 * loops);
    return counter == 2 * loops ? EXIT_SUCCESS : EXIT_FAILURE;
}
```

**参数与返回值**:

| 项 | 说明 |
|---|---|
| `argv[1]` | 每个线程的循环次数, 缺省 100000 |
| `pthread_create(&p, NULL, worker, NULL)` | 参数: 线程 id 输出, 属性 (`NULL` 默认), 入口函数, 传给入口的参数 |
| `pthread_join(p, NULL)` | 等待线程结束; 第二个参数可接收返回值 |
| 退出码 | 若 `counter == 2*loops` 返回 0, 否则返回 1 |

**实测输出 (Apple clang 21, `-O0`, `./threads 100000`)**:

```text
Initial value : 0
Final value   : 104413
Expected value: 200000
```

**为什么少了**: `counter++` 在机器层面是**读-改-写**三步:

```text
LOAD  r, [counter]     ; 读
ADD   r, r, 1          ; 加
STORE [counter], r     ; 写
```

两个线程可能同时读到旧值, 各自加 1 后写回, 结果只增加 1 而不是 2. 这就是 **数据竞争 (data race)**.

#### 命题 16.3 (自拟) — 存在一种交错使最终值小于 $2n$

- **假设**: 两个线程各执行 $n$ 次 `counter++`; `counter++` 由 LOAD/ADD/STORE 三条原子指令组成; 初值 0.
- **结论**: 存在一种合法交错, 使最终值等于 $2n-1$ (或更小); 因此程序的结果不确定.
- **证明 (构造)**: 取 $n=1$. 设线程 A, B 各执行一次. 交错:
  1. A: LOAD 得 0;
  2. B: LOAD 得 0;
  3. A: ADD 得 1, STORE 写 1;
  4. B: ADD (基于它读到的 0) 得 1, STORE 写 1.
  最终 `counter=1`, 而期望是 2. 该交错满足「每个线程内部顺序不变」, 是调度器允许的, 故存在. 对 $n>1$, 每次发生这种交错就少 1, 故可少到 $2n-1$ 甚至更低. $\blacksquare$
- **注**: 这不是「编译器 bug」, 也不是「硬件坏了」; 是**未同步的共享写**本身没有定义结果.

### 16.6 `threads_mutex.c`: 用互斥锁修复

```c
#define _POSIX_C_SOURCE 200809L

#include <errno.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <pthread.h>

enum {
    DEFAULT_LOOPS = 100000,
    MAX_LOOPS = 100000000
};

int counter = 0;
int loops = DEFAULT_LOOPS;
pthread_mutex_t counter_mutex = PTHREAD_MUTEX_INITIALIZER;

static void print_usage(const char *program)
{
    fprintf(stderr, "Usage: %s [loops]\n", program);
    fprintf(stderr, "Default: loops=%d\n", DEFAULT_LOOPS);
}

static int parse_positive_int(const char *text, const char *name, int *value)
{
    char *end = NULL;
    long parsed;

    errno = 0;
    parsed = strtol(text, &end, 10);
    if (errno == ERANGE || end == text || *end != '\0' ||
        parsed < 1 || parsed > MAX_LOOPS) {
        fprintf(stderr, "Invalid %s: %s (must be 1..%d)\n",
                name, text, MAX_LOOPS);
        return -1;
    }

    *value = (int)parsed;
    return 0;
}

static void *worker(void *arg)
{
    (void)arg;

    for (int i = 0; i < loops; ++i) {
        pthread_mutex_lock(&counter_mutex);
        counter++;
        pthread_mutex_unlock(&counter_mutex);
    }

    return NULL;
}

int main(int argc, char *argv[])
{
    pthread_t p1;
    pthread_t p2;
    int join_failed = 0;

    if (argc > 2) {
        print_usage(argv[0]);
        return EXIT_FAILURE;
    }
    if (argc == 2 && parse_positive_int(argv[1], "loops", &loops) != 0) {
        return EXIT_FAILURE;
    }

    printf("Initial value : %d\n", counter);

    pthread_create(&p1, NULL, worker, NULL);
    pthread_create(&p2, NULL, worker, NULL);

    pthread_join(p1, NULL);
    pthread_join(p2, NULL);

    pthread_mutex_destroy(&counter_mutex);

    printf("Final value   : %d\n", counter);
    printf("Expected value: %d\n", 2 * loops);
    return counter == 2 * loops ? EXIT_SUCCESS : EXIT_FAILURE;
}
```

**与 `threads.c` 的两处差别**:

1. `worker` 里用 `pthread_mutex_lock` / `pthread_mutex_unlock` 把 `counter++` 包成**临界区 (critical section)**.
2. `main` 在 `join` 之后调用 `pthread_mutex_destroy`.

**实测输出 (`./threads_mutex 100000`)**: `Final value : 200000`, 与期望一致.

#### 命题 16.4 (自拟) — 加锁后结果恒为 $2n$

- **假设**: 所有对 `counter` 的修改都在同一把互斥锁保护的临界区内; 两线程各执行 $n$ 次.
- **结论**: 最终值恒为 $2n$, 与交错无关.
- **证明**: 互斥锁保证**至多一个**线程处于临界区. 于是任意一次 `counter++` 的 LOAD/ADD/STORE 三步与另一次 `counter++` 的三步不会交错; 每次自增都在「上一次的最终值」上进行. 归纳: 设已完成的原子自增次数为 $k$, 则 `counter` 的值为 $k$; 第 $k+1$ 次自增读到的就是 $k$, 写回 $k+1$. 共 $2n$ 次, 终值 $2n$. $\blacksquare$
- **代价**: 每次循环两次锁操作; 在无争用时也至少两条原子指令, 比不加锁慢. 这正是「正确性 vs 性能」的取舍, Lec08 会讨论更细的锁实现 (自旋, 睡眠, 乐观并发).

**与 Final 的关系**: 这类「给出有竞态的代码, 要求加锁/条件变量修好」的题是 Lec08 与 2023 Final Q5 的原型; 本题只演示最基础的互斥, 有界缓冲还要配合条件变量.

### 16.7 四个程序的分工

| 程序 | 观察对象 | 对应讲次 | 关键接口 |
|---|---|---|---|
| `cpu.c` | CPU 被多进程轮转 | Lec05, Lec06 | `sched_getcpu`, `getpid`, `clock_gettime` |
| `mem.c` | 每进程独立地址空间 | Lec10, Lec11 | `malloc`, `%p`, ASLR |
| `io.c` | 文件描述符与短写 | Lec14 (前置) | `open`, `write`, `close`, `errno` |
| `threads.c` | 数据竞争 | Lec07, Lec08 | `pthread_create`, `pthread_join` |
| `threads_mutex.c` | 互斥修复 | Lec08 | `pthread_mutex_lock/unlock` |

---

## 17. 函数原型速查 (便于开卷翻查)

| 函数 | 原型 | 头文件 | 返回值要点 |
|---|---|---|---|
| `printf` | `int printf(const char *fmt, ...)` | `<stdio.h>` | 输出字节数 |
| `fprintf` | `int fprintf(FILE *f, const char *fmt, ...)` | `<stdio.h>` | 同上 |
| `sprintf` | `int sprintf(char *s, const char *fmt, ...)` | `<stdio.h>` | 写入 `s` 的字符数 |
| `snprintf` | `int snprintf(char *s, size_t n, const char *fmt, ...)` | `<stdio.h>` | 本应写入的长度 |
| `scanf` | `int scanf(const char *fmt, ...)` | `<stdio.h>` | 成功项数 / `EOF` |
| `fgets` | `char *fgets(char *s, int n, FILE *f)` | `<stdio.h>` | `s` 或 `NULL` |
| `fopen` | `FILE *fopen(const char *p, const char *m)` | `<stdio.h>` | `FILE *` 或 `NULL` |
| `strlen` | `size_t strlen(const char *s)` | `<string.h>` | 长度 (不含 `'\0'`) |
| `strcpy` | `char *strcpy(char *d, const char *s)` | `<string.h>` | `d` |
| `strcmp` | `int strcmp(const char *a, const char *b)` | `<string.h>` | 0 表示相等 |
| `strtok` | `char *strtok(char *s, const char *d)` | `<string.h>` | token 或 `NULL` |
| `malloc` | `void *malloc(size_t n)` | `<stdlib.h>` | 指针或 `NULL` |
| `free` | `void free(void *p)` | `<stdlib.h>` | 无 |
| `open` | `int open(const char *p, int flags, mode_t m)` | `<fcntl.h>` | fd 或 $-1$ |
| `read` | `ssize_t read(int fd, void *b, size_t n)` | `<unistd.h>` | 字节数 / 0 / $-1$ |
| `write` | `ssize_t write(int fd, const void *b, size_t n)` | `<unistd.h>` | 字节数 / $-1$ |
| `close` | `int close(int fd)` | `<unistd.h>` | 0 或 $-1$ |

---

## 18. 常见错误

1. **`scanf` 忘了 `&`**: 把变量值当地址, 通常直接段错误; 编译器只给警告.
2. **`printf`/`scanf` 的 `%f` 混用**: 打印用 `%f` 接 `double`; 输入 `float` 用 `%f`, `double` 用 `%lf`.
3. **不检查 `scanf`/`fgets`/`fopen`/`malloc` 的返回值**: 失败后继续使用未初始化或空指针, UB.
4. **`malloc` 之后不检查 `NULL`, 或分配大小算错**: 尤其是 `strlen(s)` 忘了 `+1`, 以及 `sizeof(int) * n` 的溢出.
5. **未分配就写数组**: slides p.16 的反例; 错误可能延迟暴露.
6. **`strcpy`/`strcat`/`sprintf`/`scanf("%s")` 不限制长度**: 缓冲区溢出.
7. **把 `strcmp` 的返回值当布尔**: 0 才是相等.
8. **对字符串字面量调用 `strtok` 或写入**: 只读段, 段错误.
9. **`fgetc` 用 `char` 接收**: 无法区分 `0xFF` 与 `EOF`.
10. **`write` 只调一次就认为写完**: 短写会丢数据; 要循环 (见 `io.c` 的 `write_all`).

---

## 19. 自检清单

- [ ] 能默写 `printf`, `scanf`, `sprintf`, `malloc`, `fopen`, `fgets`, `open`, `read`, `write` 的原型与返回值含义.
- [ ] 能算出 `%4d`, `%6d`, `%.2f`, `%.4f` 的具体输出, 并数出总字符数.
- [ ] 能解释 `printf` 的 `%f` 与 `scanf` 的 `%f`/`%lf` 为什么不对称.
- [ ] 能说明 C89 与 C99 在「声明位置」和「for 内声明」上的差别, 并写出两种标准下的合法版本.
- [ ] 能解释 `strlen` 与 `sizeof` 的区别, 并算出一个 `char[]` 的两个值.
- [ ] 能说明 `strtok` 为什么修改原串, 为什么不可重入, 以及 `strtok_r` 怎么用.
- [ ] 能写出 `swap` 的指针版本, 并证明无指针版本为什么无效.
- [ ] 能解释 `FILE *` 与 fd 的层次差别, 以及三种必须用 fd 的场合.
- [ ] 能说明 `write` 为什么会短写, 并写出 `write_all` 的循环骨架.
- [ ] 能解释 `threads.c` 为什么结果小于 `2n`, 以及 `threads_mutex.c` 为什么恒等于 `2n`.
