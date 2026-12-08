# OSTEP Ch.39 — Interlude: Files and Directories: 文件与目录

- **来源**: `Lec/Lec14 files and directories/OSTEP 39 files and directories.pdf` (29 页; 原书 `file-intro.pdf`, OSTEP v1.10)
- **课程**: COMP3230B Principles of Operating Systems (HKU); 与 `Lec/Lec14 files and directories/Lec14 files and directories.pdf` 的 file / directory 抽象, hard link, symbolic link 部分对接
- **原书**: OSTEP Ch.39, §39.1–§39.18; 正文 p.1–27, p.28 References, p.29 Homework (Code)
- **在线**: http://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf
- **本章 Figure**: 39.1 (An Example Directory Tree), 39.2 (`fork-seek.c`), 39.3 (Processes Sharing An Open File Table Entry), 39.4 (`dup.c`), 39.5 (The `stat` structure) — 5 张全部讲解, 不写「见 Figure」
- **本章教材代码**: §39.3 创建文件片段与 `creat()` aside, xv6 `struct proc` / `struct file` / `ftable`, Fig 39.2 `fork-seek.c`, Fig 39.4 `dup.c`, §39.7 `fsync` 序列, §39.8 编辑器原子更新序列, §39.8 aside `pstack.c` (mmap), §39.9 `struct stat` (Fig 39.5), §39.12 目录遍历程序与 `struct dirent` — **全部原文入库并逐行加注**; 原书省略的 `#include` 已补全, 使程序可对照编译
- **讲义补充代码 (非原书)**: `redirect.c` (dup2 重定向), `myls.c` (作业 2 最小实现), `pstack_full.c` (按原书片段重构) — 均明确标注, 不冒充原书
- **配套**: Ch.40 (`OSTEP 40 file system implementation 讲义.md`) 讲 vsfs 的磁盘结构与 I/O 计数; 本章只讲 **API 与语义**

> 一句话: 文件是**字节的线性数组** + 一个**低级名字 (low-level name, 即 inode number)**; 目录是 **(人类可读名, 低级名) 对的列表**; 进程通过**文件描述符 (file descriptor, fd)** 经**打开文件表 (open file table, OFT)** 访问文件, 表项里记录**当前偏移 (current offset)**; 删除文件其实是 `unlink()` — 把一个名字从目录里摘掉, 只有**引用计数 (reference count, 又称 link count)** 归零才真正释放 inode 与数据块.

---

## 0. 一页速览

| 节 | 页 | 主题 | 关键点 |
|---|---|---|---|
| 开篇 | 1 | Crux | 如何管理**持久存储 (persistent storage)**; API 是什么 |
| §39.1 | 1–3 | 文件与目录 | 文件 = 线性字节数组 + i-number; 目录 = (name, i-number) 表; 目录树 (Fig 39.1) |
| §39.2 | 3 | 接口总览 | 创建 / 访问 / 删除; 埋下 `unlink()` 之谜 |
| §39.3 | 3–4 | 创建文件 | `open(..., O_CREAT + O_WRONLY + O_TRUNC, mode)`; 返回 fd; `creat()` 是老写法 |
| §39.4 | 5–6 | 读写 | `open/read/write/close`; fd 0/1/2 = stdin/stdout/stderr; 首次 `open` 得 **3** |
| §39.5 | 7–9 | 非顺序访问 | `lseek()` + `SEEK_SET/CUR/END`; 偏移在 `struct file`; **`lseek` 不做磁盘 seek** |
| §39.6 | 9–11 | 共享表项 | `fork()` / `dup()` 共享 **OFT 表项** ⇒ 共享当前偏移 (Fig 39.2/39.3/39.4) |
| §39.7 | 12 | 立即写 | `fsync()` 强制脏数据落盘; 新建文件还要 `fsync` **目录** |
| §39.8 | 12–14 | 重命名 | `rename()` 原子; 编辑器 `tmp + fsync + rename` 模式; mmap aside |
| §39.9 | 14–15 | 文件信息 | `stat()` / `struct stat` (Fig 39.5); inode = metadata |
| §39.10 | 15–16 | 删除 | `unlink()` (不是 "remove") |
| §39.11 | 16–17 | 建目录 | `mkdir`; 空目录含 `.` 与 `..`; 目录 link count = 2 + 子目录数 |
| §39.12 | 17–18 | 读目录 | `opendir/readdir/closedir`; `struct dirent` |
| §39.13 | 18 | 删目录 | `rmdir()` 要求目录为空 |
| §39.14 | 18–20 | 硬链接 | 同 inode 多名字; link count; 归零才删 |
| §39.15 | 20–22 | 符号链接 | 单独类型 `l`; 内容是目标路径名; 可悬空 |
| §39.16 | 22–25 | 权限 | 9 位 rwx × 3 组; `chmod`; 目录的 `x`; ACL; TOCTTOU |
| §39.17 | 24–26 | mkfs / mount | 把多个文件系统拼成一棵树; 挂载点遮蔽 |
| §39.18 | 26–27 | 总结 | 关键术语 (Key File System Terms) |
| 讲义 | – | 综合推演 | fd / OFT / refcnt 计数题; 代码清单; 易错点; 术语对照 |

**三条主线 (读完全章应能复述)**:

1. **名字 → 低级名 → 数据**: 路径名逐级解析到 inode 号, inode 记元数据与数据块位置. 目录本身也是文件, 只是内容被解释成映射表.
2. **一次打开 = 一个 OFT 表项**: fd 是每进程私有的下标; `fork` 与 `dup` 让两个 fd 指向**同一**表项, 于是**偏移共享**; `open` 两次则各有一项, 偏移独立.
3. **删除 = 摘链接**: `unlink` 减 link count; 归零才回收. 硬链接是同一 inode 的另一个名字; 符号链接是**另一个文件**, 内容是路径名字符串.

---

## 1. 开篇: 第三块拼图 — 持久存储 (p.1)

到此为止, 我们已经有了两个关键的 OS 抽象: **进程 (process)** (对 CPU 的虚拟化) 与 **地址空间 (address space)** (对内存的虚拟化). 二者配合, 让程序仿佛拥有自己的私有 CPU 与私有内存, 在一个隔离的世界里运行. 这种幻觉使系统编程容易得多, 所以今天不仅桌面与服务器如此, 连手机等可编程平台也如此.

本节加入第三块拼图: **持久存储 (persistent storage)**. 持久存储设备 (经典硬盘, 或更现代的固态存储) 把信息**永久** (或至少长期) 保存. 与内存不同 — 内存断电即失 — 持久设备上的数据在断电后仍然完整. 因此 OS 必须格外小心: 用户把真正在乎的数据放在这里.

> **CRUX: HOW TO MANAGE A PERSISTENT DEVICE (如何管理持久设备)**
> How should the OS manage a persistent device? What are the APIs? What are the important aspects of the implementation?
> 译: OS 应当如何管理持久设备? API 是什么? 实现中重要的方面有哪些?

接下来几章会讲提高性能与可靠性的技术; **本章先讲 API** — 与 UNIX 文件系统交互时会看到的那些接口.

**本章在课程中的位置**: Lec14 的 slides 先讲磁盘 / SSD 的物理特性 (块, 页, 擦除), 再引出「从系统角度看, 文件就是一个线性字节数组 + 一个低级 id」. 本章把这个说法展开成完整的 API 与语义, Ch.40 再回答「这些结构在磁盘上怎么摆, 一次操作几次 I/O」.

---

## 2. §39.1 文件与目录 (p.1–3)

存储虚拟化的长期演化产生了两个关键抽象: **文件 (file)** 与 **目录 (directory)**.

### 2.1 文件 (file)

**定义 (文件)**: 一个**线性的字节数组 (linear array of bytes)**, 每个字节可读可写.

- 每个文件有一个**低级名字 (low-level name)**, 通常是某个数字; **用户通常不知道**它 (这正是「低级」的含义: 它属于文件系统的内部命名空间, 不属于人类的命名空间).
- 由于历史原因, 文件的低级名字常称 **inode 号 (inode number, i-number)**. 这里先假设每个文件都关联一个 inode 号; inode 的内部结构留给 Ch.40.
- 多数系统里 OS **并不关心文件内容的格式** — 是图片, 文本, 还是 C 代码, 文件系统一概不管. 文件系统的职责只是把数据**持久地**存到磁盘, 并保证你再次请求时**拿到的就是你当初写进去的**.
- 「拿到的就是当初写进去的」听起来平淡, 做起来并不简单: 断电, 崩溃, 坏块都会破坏它, 这正是后续章节 (日志, 一致性) 的主题.

**系统视角 vs 用户视角** (与 Lec14 slides 的说法对接):

| 视角 | 文件的定义 |
|---|---|
| 用户 | 一段有名字, 有关联信息 (创建时间, 类型) 的持久数据集合 |
| 系统 | 一个线性字节数组, 按**逻辑块**分组存放, 有一个**低级 id** (UNIX 叫 inode number, Windows 叫 file reference number) |

两者的桥梁就是这个**低级 id**: 它指向一个数据结构, 里面记着文件属性与数据块位置 — 也就是本章反复出现的 **inode**.

### 2.2 目录 (directory)

**定义 (目录)**: 一种特殊对象, **也有低级名字 (i-number)**, 但内容很特定: 一个 **(用户可读名, 低级名) 对的列表**.

例: 某文件低级名是 "10", 用户用 "foo" 引用它; 那么 "foo" 所在目录里就有一条 `("foo", "10")` 的表项, 把人类可读名映射到低级名.

- 目录中每个表项指向**一个文件或另一个目录**.
- 把目录放进目录, 就得到**任意目录树 (directory tree / directory hierarchy)**, 所有文件与目录都存放在这棵树下.
- 树从**根目录 (root directory)** 开始; UNIX 里根就叫 `/`; 用某种**分隔符 (separator)** 逐级命名, 直到目标文件或目录.
- 目录的另一个等价说法 (Lec14 slides): 目录的内容是一张**符号表 (symbol table)**, 把该目录内的名字映射到对应的**目录项 (directory entry)**; 每个目录项存低级 id 与其他信息.

**定义 (绝对路径名, absolute pathname)**: 从根开始逐级写出的完整名字. 若在根 `/` 下建目录 `foo`, 再在 `foo` 里建文件 `bar.txt`, 则绝对路径名是 `/foo/bar.txt`.

**定义 (工作目录 / 当前目录, working directory / current directory)**: 进程当前所处的位置; 有了它, 用户可以写**相对路径名 (relative pathname)** — 不以 `/` 开头的路径. 二者关系是

$$\text{绝对路径} = \text{工作目录} + \text{相对路径名}.$$

例: 工作目录是 `/home/c3230a/src`, 相对路径 `ws5.cc` 对应的绝对路径就是 `/home/c3230a/src/ws5.cc`.

### 2.3 Figure 39.1: An Example Directory Tree (目录树示例, p.2)

图中是一棵有分支的树:

- 根 `/` 下有两个子目录: `foo` 与 `bar`;
- `/bar` 下又有两个子目录: `bar` 与 `foo`;
- 文件 `bar.txt` 出现在两处: `/foo/bar.txt` 与 `/bar/foo/bar.txt` (名字相同, 位置不同).

**有效目录**: `/`, `/foo`, `/bar`, `/bar/bar`, `/bar/foo`.
**有效文件**: `/foo/bar.txt`, `/bar/foo/bar.txt`.

**必须从图中看出的四件事**:

1. **同名不冲突**: 目录与文件可以同名, 只要在树中位置不同 (图中有两个 `bar`: 一个是根下的目录, 一个是 `/bar` 下的目录). 文件名只需在**其所在目录内**唯一.
2. **文件名常分两段**: `bar` 与 `txt`, 以句点分隔. 第一段是任意名字, 第二段通常表示**类型** (`.c` / `.jpg` / `.mp3`). 但这只是**约定 (convention)** — 通常**没有任何强制**保证 `main.c` 里真是 C 源码. 文件类型 (是普通文件还是目录) 记在**目录项**或 inode 的类型字段里, **不靠扩展名**.
3. **文件系统提供了「命名」这件大事**: 名字是访问任何资源的第一步. UNIX 里文件系统给磁盘, USB 盘, CD-ROM 等一切设备提供**统一的命名方式**, 全都挂在这一棵目录树下.
4. **树结构便于搜索**: 定位文件只需沿路径逐级下降, 代价与路径深度成正比 (Ch.40 会把这个代价算成 I/O 次数).

> **TIP: THINK CAREFULLY ABOUT NAMING (认真对待命名)** — UNIX 里**几乎一切**都通过文件系统命名 [SK09]: 除文件外, 设备, 管道, 甚至**进程** [K84] 都能在一棵看似普通的文件系统里找到 (后者即 `/proc`). 命名的统一性简化了系统的概念模型, 使系统更简单, 更模块化. 因此设计任何系统或接口时, 要认真想清楚用什么名字.

---

## 3. §39.2 文件系统接口 (p.3)

下面细讲接口: **创建**, **访问**, **删除**文件. 看起来直白, 但途中会遇到神秘的删除调用 `unlink()` — 读完本章 (§39.14 硬链接) 它就不神秘了.

本章的叙述顺序 (也是考试出题顺序) 是:

1. 怎么**建** (`open` + `O_CREAT`);
2. 怎么**读写** (`read` / `write`), 顺序与非顺序 (`lseek`);
3. 多个 fd 如何**共享**一个打开文件 (`fork` / `dup`);
4. 怎么**强制持久** (`fsync`) 与怎么**原子替换** (`rename`);
5. 怎么**看元数据** (`stat`);
6. 怎么**删** (`unlink`), 以及为什么必须先把**目录**讲清楚;
7. 目录的一组调用 (`mkdir` / `readdir` / `rmdir`);
8. 两种**链接** (hard / symbolic);
9. **权限**与 **mount**.

**接口一览 (本章出现的系统调用)**:

| 系统调用 | 作用 | 首次出现 |
|---|---|---|
| `open(path, flags, mode)` | 打开或创建文件, 返回 fd | §39.3 |
| `creat(path, mode)` | 老式创建 (等价于 `open` 的三个标志) | §39.3 aside |
| `read(fd, buf, n)` | 从当前偏移读, 返回字节数 | §39.4 |
| `write(fd, buf, n)` | 向当前偏移写, 返回字节数 | §39.4 |
| `close(fd)` | 释放 fd | §39.4 |
| `lseek(fd, off, whence)` | 改当前偏移 | §39.5 |
| `dup(fd)` / `dup2(a, b)` | 复制 fd, 共享同一 OFT 表项 | §39.6 |
| `fsync(fd)` | 强制该文件的脏数据落盘 | §39.7 |
| `rename(old, new)` | 改名, 对崩溃原子 | §39.8 |
| `stat(path, &sb)` / `fstat(fd, &sb)` | 取元数据 | §39.9 |
| `unlink(path)` | 摘掉一个名字 (减 link count) | §39.10 |
| `mkdir(path, mode)` / `rmdir(path)` | 建 / 删目录 | §39.11 / §39.13 |
| `opendir/readdir/closedir` | 读目录 | §39.12 |
| `link(old, new)` | 建硬链接 | §39.14 |
| `mount(dev, dir, type, flags, data)` | 挂载文件系统 | §39.17 |

---

## 4. §39.3 创建文件 (p.3–4)

最基本操作: 创建文件. 用 `open` 系统调用 + `O_CREAT` 标志即可.

```c
// create_file.c -- 原书 §39.3 的核心一行, 补全为可编译的完整程序
#include <fcntl.h>
#include <stdio.h>
#include <sys/stat.h>    // S_IRUSR / S_IWUSR
#include <unistd.h>

int main(void) {
    int fd = open("foo", O_CREAT|O_WRONLY|O_TRUNC,
                  S_IRUSR|S_IWUSR);          // 原书这一行: 创建/截断 + 权限
    if (fd < 0) { perror("open"); return 1; } // 失败分支: 打印原因并返回 1
    write(fd, "hello\n", 6);                 // 为可运行补上的收尾 (原书未给)
    close(fd);
    return 0;                                // 成功返回 0
}
```

**逐参数解读** (原书对第二个, 第三个参数的说明):

| 参数 | 含义 |
|---|---|
| `"foo"` | 文件名 (相对当前工作目录) |
| `O_CREAT` | 若不存在则**创建** |
| `O_WRONLY` | 只允许**写** |
| `O_TRUNC` | 若已存在, **截断**为 0 字节 (清空原内容) |
| `S_IRUSR + S_IWUSR` | 权限: owner **可读 + 可写** (即 `0600` 的来由, 见 §17) |

**三个标志的语义要分清**:

- 只给 `O_WRONLY` 而文件不存在 ⇒ `open` 失败 (`ENOENT`), 因为没有任何东西可写;
- 给了 `O_CREAT` 不带 `O_TRUNC` ⇒ 文件存在时**保留原内容**, 偏移为 0, 写入会覆盖开头若干字节而**不缩短**文件;
- `O_CREAT` 时必须给第三个参数 `mode`, 否则新建文件的权限位是栈上的垃圾值 (这是一个经典 bug).

**ASIDE: THE `CREAT()` SYSTEM CALL** — 更老的创建方式是 `creat()`:

```c
// creat_demo.c -- 原书 aside 的 creat() 写法, 补全为完整程序
#include <fcntl.h>
#include <stdio.h>
#include <sys/stat.h>
#include <unistd.h>

int main(void) {
    // option: add second flag to set permissions
    int fd = creat("foo", S_IRUSR|S_IWUSR);  // 原书写 creat("foo"); 实际需要 mode 参数
    if (fd < 0) { perror("creat"); return 1; }
    close(fd);
    return 0;
}
```

可以把 `creat()` 理解为带这些标志的 `open()`: `O_CREAT | O_WRONLY | O_TRUNC`. 因为 `open()` 也能创建文件, `creat()` 已不太受青睐 (它完全可以实现为对 `open()` 的库调用); 但它在 UNIX 掌故里地位特殊: 有人问 Ken Thompson 若重新设计 UNIX 会改什么, 他答: "I'd spell creat with an e."

### 4.1 返回值: 文件描述符 (p.4)

**定义 (文件描述符, file descriptor)**: `open()` 返回的一个**整数**, **每进程私有 (private per process)**, 用于在 UNIX 中访问文件.

- 一旦文件打开, 就用这个 fd 去 `read` / `write` (前提是有权限).
- **定义 (capability, 能力句柄)**: fd 可理解为一种 capability — **不透明的句柄 (opaque handle)**, 给你执行某些操作的权力 [L84].
- 另一种理解: fd 像**指向 `file` 类型对象的指针**; 拿到它就能调用别的「方法」(`read` / `write`) 访问文件.

**为什么用整数而不是指针**: 整数是**每进程私有**的, 因此同一数字在不同进程里可以指不同文件; 内核只在自己的表里把它翻译成对象指针. 用户程序无法伪造一个合法 fd 去访问别人的文件 — 这正是 capability 的安全含义.

### 4.2 内核里的 fd: xv6 的 `struct proc`

fd 由 OS **按进程 (per-process)** 管理: 在 UNIX 的 **proc 结构**里放一个简单结构 (如数组).

```c
// xv6 kernel: struct proc 的相关片段 (原书 §39.3)
struct proc {
    ...
    struct file *ofile[NOFILE]; // Open files
    ...
};
```

**解读**:

- 数组最大 `NOFILE` 个打开文件, **以 fd 为下标**索引, 追踪「本进程打开了哪些文件」.
- 每个元素是一个**指向 `struct file` 的指针**, 用于追踪正在被读写的那个文件的信息 (§39.5 会展开 `struct file`).
- 注意: 数组里存的是**指针**, 不是结构体本身. 这一点决定了 `fork` 与 `dup` 的语义 (共享表项, 见 §39.6).

**命题 39.1 (fd 的分配规则: 最小空闲下标)** — *lowest free descriptor*
**假设**: 进程创建时已打开标准输入/输出/错误, 分别占 fd 0, 1, 2; `open()` 成功.
**结论**: `open()` 返回当前**最小可用**的非负整数. 进程第一次 `open()` 新文件时返回 **3**; 关闭某个 fd 后再 `open()`, 会复用那个更小的空位.
**证明**: `struct proc.ofile[]` 是以下标为 fd 的数组, `open()` 的实现必然扫描该数组取最小空闲下标 — 这也是 POSIX 保证的语义, 因为 shell 的 `2>&1`, `>` 重定向都依赖它 (`dup2` 要能精确落到指定下标). 初态下标 0, 1, 2 被三个标准流占用, 故最小空闲下标为 3. 关闭 fd $k$ 使下标 $k$ 空闲; 下次 `open()` 时, 若 3 已被占用而 $k$ 是最小空位, 就返回 $k$; 若 3 本身仍空着, 则仍返回 3. $\blacksquare$

**推论 (重定向的实现原理)**: 想令 stdout 指向文件, 只需 `close(1)` 再 `open(...)` — 新文件必然拿到下标 **1**. 更稳妥的写法是 `dup2(filefd, 1)` (§7.2 的补充程序), 因为它不依赖「1 恰好是最小空闲」这个时序假设.

### 4.3 三个标准流

| fd | 名字 | 方向 | 对应 C 的 `FILE *` |
|---|---|---|---|
| 0 | 标准输入 (standard input, stdin) | 进程**读**它来获取输入 | `stdin` |
| 1 | 标准输出 (standard output, stdout) | 进程**写**它来输出信息 | `stdout` |
| 2 | 标准错误 (standard error, stderr) | 进程**写**它来输出错误 | `stderr` |

这三个 fd 在进程启动时由 shell 安排好, 因此「第一次 `open` 得 3」几乎是必然的. 例外: 若 shell 先关掉了某个标准流 (例如 `2>&-`), 那个下标就会空出来被复用.

### 4.4 TIP: USE `STRACE` (AND SIMILAR TOOLS)

`strace` 能追踪程序做了哪些系统调用, 参数与返回码, 极其实用. 常用参数:

- `-f` 跟踪 `fork` 出来的子进程;
- `-t` 报告每次调用的时间;
- `-e trace=open,close,read,write` 只跟踪这几个系统调用.

其他系统类似工具: Mac 上是 `dtruss`, 一些老 UNIX 上是 `truss`. 本章后面几乎所有结论 (fd = 3, `unlink` 而非 `remove`, `mv` 用 `rename`, `ls -l` 会 `stat`) 都是用它验证的 — 学会用它, 你就能自己对任何 UNIX 程序做「系统调用考古」.

---

## 5. §39.4 读写文件 (p.5–6)

先读一个已有文件. 命令行里可以用 `cat` 打印内容:

```
prompt> echo hello > foo
prompt> cat foo
hello
prompt>
```

这段 shell 把 `echo` 的输出**重定向**到文件 `foo`, 于是 `foo` 含 "hello"; 再用 `cat` 查看.

### 5.1 `strace` 看 `cat` 做了什么

**`cat` 是怎么访问 `foo` 的?** 用 `strace` 看它做的系统调用 (为可读性删去一些无关调用):

```
prompt> strace cat foo
...
open("foo", O_RDONLY|O_LARGEFILE) = 3
read(3, "hello\n", 4096)          = 6
write(1, "hello\n", 6)            = 6
hello
read(3, "", 4096)                 = 0
close(3)                          = 0
...
prompt>
```

**逐步解读** (与原书叙述一一对应):

1. **`open("foo", O_RDONLY|O_LARGEFILE)`**: 第一件事是把文件**以只读方式**打开. 两点值得注意: 一是标志只有 `O_RDONLY` (不写), 二是用了 **64 位偏移** (`O_LARGEFILE`), 以便处理大于 2 GiB 的文件. 调用**成功**, 返回 fd = **3**.
2. **`read(3, "hello\n", 4096) = 6`**: 第一个参数是 **fd** (告诉 FS 读哪个文件 — 一个进程可以同时开多个文件, 只有 fd 能区分); 第二个参数是**缓冲区**, 读到的内容放这里 (strace 顺手把内容显示在此); 第三个参数是**缓冲区大小**, 此例 4 KB. 返回值是**实际读到的字节数 6** — 5 个字母加 1 个换行.
3. **`write(1, "hello\n", 6) = 6`**: 写到 fd **1** = **标准输出**, 于是 "hello" 出现在屏幕上. `cat` 也可能调用库函数 `printf()`, 由 `printf` 内部完成格式化, 最终仍写标准输出. 所以 strace 里看到的是 `write(1, ...)`, 而不是 `printf`.
4. **`read(3, "", 4096) = 0`**: 文件已无字节, 返回 **0** — 程序由此知道**读到文件末尾 (end of file, EOF)**. 注意: 返回 0 不是错误, 而是「读到 0 字节」; 真正的错误返回 -1.
5. **`close(3)`**: 声明用完文件 `foo`, 传对应 fd. 文件被关闭, 读操作结束.

**写文件的步骤对称**: 先以写方式 `open`, 再 (可能反复) `write`, 最后 `close`. 可以用 `strace` 跟踪自己写的程序, 或跟踪 `dd` 工具, 例如 `dd if=foo of=bar`.

### 5.2 ASIDE: DATA STRUCTURE — THE OPEN FILE TABLE (打开文件表)

每个进程维护一个 **fd 数组**, 每个 fd 指向**系统级打开文件表 (system-wide open file table)** 中的一个表项. 该表项追踪:

- 这个 fd 指向哪个**底层文件** (哪个 inode);
- **当前偏移 (current offset)**;
- 以及其他细节, 如**是否可读 / 可写**, 引用计数等.

**三层结构要背下来** (这是本章所有「共享 / 不共享」问题的判据):

```
进程 A 的 fd 表            系统级 OFT                   inode 表
+-------------+          +------------------+       +--------------+
| 0 -> stdin  |          | 表项 #10         |       | inode #1000  |
| 1 -> stdout |          |  refcnt: 2       | ----> |  size, mode  |
| 2 -> stderr |          |  off: 10         |       |  block[]     |
| 3 ----------|--------> |  readable: 1     |       +--------------+
| 4 ----------|--+       +------------------+
+-------------+  |       +------------------+
                 +-----> | 表项 #11         |
                         |  refcnt: 1       |
                         |  off: 0          |
                         +------------------+
```

- **fd 表是每进程的** (fork 时复制这张表);
- **OFT 表项是系统级的** (fork 时**不**复制, 只增加引用计数);
- **inode 是每文件一份的** (多个 OFT 表项可以指向同一 inode).

### 5.3 命题: `read` 的返回语义

**命题 39.2 (`read` 的返回语义)** — *read semantics*
**假设**: fd 指向普通文件, 请求读 $n$ 字节, 当前偏移为 $o$, 文件大小为 $S$.
**结论**: `read` 返回实际读到的字节数 $r=\max(0,\min(n, S-o))$, 并把偏移更新为 $o+r$; 当 $o\ge S$ 时返回 $0$ (EOF), 偏移不变.
**证明**: 文件是线性字节数组, 可读区间是 $[o,S)$. 一次读最多取 $n$ 字节, 故 $r=\min(n, S-o)$; 若 $o\ge S$ 则区间为空, $r=0$. 由 §6.1 的隐式更新规则, 偏移增加 $r$. 例: $S=300,n=100$ 时, $o=0,100,200$ 各有 $r=100$; $o=300$ 时 $r=0$ — 与 §6.2 的表一致. $\blacksquare$

**注意**: 对管道, 终端, socket 等非普通文件, `read` 可能返回小于 $n$ 的正数 (短读), 甚至被信号中断返回 -1; 因此健壮的程序必须**循环读直到凑够所需字节或遇到 EOF**, 不能假设一次 `read` 就读满.

---

## 6. §39.5 非顺序读写 (p.7–9)

上面所有访问都是**顺序的 (sequential)**: 从头读到尾, 或从头写到尾. 但有时需要在文件的**特定偏移**处读写 — 例如你为文本文件建了**索引 (index)**, 用索引查某个词, 就会在文档的随机偏移处读.

### 6.1 `lseek()` 原型与 `whence`

```c
// lseek 原型 (原书 §39.5)
off_t lseek(int fildes, off_t offset, int whence);
```

- 第一个参数: 熟悉的 **fd**.
- 第二个参数: **偏移量**, 把文件偏移定位到文件内某处.
- 第三个参数: 历史原因叫 **`whence`**, 决定 seek **怎么算**. 摘自 man page 的原文:

```
If whence is SEEK_SET, the offset is set to offset bytes.
If whence is SEEK_CUR, the offset is set to its current
    location plus offset bytes.
If whence is SEEK_END, the offset is set to the size of
    the file plus offset bytes.
```

**逐条翻译并对齐常见用法**:

| `whence` | 新偏移 | 典型用法 |
|---|---|---|
| `SEEK_SET` | `offset` | 跳到绝对位置, 如 `lseek(fd, 200, SEEK_SET)` |
| `SEEK_CUR` | 当前偏移 + `offset` | 相对跳转, 如 `lseek(fd, -5, SEEK_CUR)` 回退 5 字节; `offset=0` 用来**查询**当前偏移 |
| `SEEK_END` | 文件大小 + `offset` | 定位到末尾: `lseek(fd, 0, SEEK_END)` 得文件大小; `lseek(fd, -10, SEEK_END)` 定位到倒数第 10 字节 (实现 `tail` 的起点) |

**定义 (当前偏移, current offset)**: 每个被进程打开的文件, OS 都跟踪一个「当前」偏移, 决定**下一次 read/write 从文件内哪里开始**.

偏移的更新有两种方式:

1. **隐式**: 一次读/写 $N$ 字节, 就把 $N$ 加到当前偏移上.
2. **显式**: 用 `lseek` 按上面的 `whence` 规则改.

偏移保存在 §6.3 的 `struct file` 里 (由 `struct proc` 引用). xv6 的简化定义:

```c
// xv6 kernel: struct file (原书 §39.5, 简化版)
struct file {
    int ref;              // 引用计数 (reference count)
    char readable;        // 是否可读
    char writable;        // 是否可写
    struct inode *ip;     // 指向底层 inode
    uint off;             // 当前偏移 (current offset)
};
```

**逐字段解读**:

| 字段 | 作用 | 本章哪里用到 |
|---|---|---|
| `ref` | **引用计数**: 有多少个 fd (可能跨进程) 指向这个表项 | `fork` / `dup` 后 refcnt 变 2 (Fig 39.3) |
| `readable` / `writable` | 打开时声明的读写意图 (决定 `read`/`write` 是否被允许) | `open` 的 `O_RDONLY` / `O_WRONLY` |
| `ip` | 指向底层 `struct inode`, 即真正的文件元数据 | 多个表项可指向同一 inode (两次 `open`) |
| `off` | **当前偏移**: 下一次读写的起点 | `lseek` 改的就是它; 共享表项 ⇒ 共享它 |

**打开文件表 (open file table)**: 这些 `struct file` 代表系统中所有**当前打开**的文件. xv6 直接用一个数组存, 并**整表一把锁**:

```c
// xv6 kernel: ftable (原书 §39.5)
struct {
    struct spinlock lock;
    struct file file[NFILE];
} ftable;
```

**解读**: 全系统只有 `NFILE` 个可同时打开的文件表项; 一把 `spinlock` 保护整张表 (简单但并发度低 — 对比 Ch.28 的粗/细粒度锁). 由于 `open` / `close` / `dup` 都要改这张表, 高并发服务器上它会成为热点.

### 6.2 三个 offset 追踪表 (必须会推)

**例 1: 打开 300 字节的文件, 每次读 100 字节**

| 系统调用 | 返回码 | 当前偏移 |
|---|---|---|
| `fd = open("file", O_RDONLY);` | 3 | 0 |
| `read(fd, buffer, 100);` | 100 | 100 |
| `read(fd, buffer, 100);` | 100 | 200 |
| `read(fd, buffer, 100);` | 100 | 300 |
| `read(fd, buffer, 100);` | **0** | 300 |
| `close(fd);` | 0 | – |

**三点要注意**:

1. 打开时当前偏移**初始化为 0**.
2. 每次 `read()` 都把它**推进**读到的字节数, 所以进程只要反复 `read()` 就能拿到下一段.
3. 最后在文件末尾之后 `read()` 返回 **0**, 告诉进程「已读完」.

**例 2: 同一文件打开两次, 各读一次**

| 系统调用 | 返回码 | OFT[10] 偏移 | OFT[11] 偏移 |
|---|---|---|---|
| `fd1 = open("file", O_RDONLY);` | 3 | 0 | – |
| `fd2 = open("file", O_RDONLY);` | 4 | 0 | 0 |
| `read(fd1, buffer1, 100);` | 100 | 100 | 0 |
| `read(fd2, buffer2, 100);` | 100 | 100 | 100 |
| `close(fd1);` | 0 | – | 100 |
| `close(fd2);` | 0 | – | – |

**解读**: 分配了两个 fd (3 和 4), 各自指向**不同的打开文件表项** (表中记为 10 和 11; **OFT = open file table**). 两个当前偏移**各自独立**更新 — 这正是「每次逻辑上的打开/读/写彼此独立」的含义.

**易错**: 两个表项虽然指向**同一个 inode**, 但 `off` 是**表项**的字段, 不是 inode 的字段. 所以「同一文件」不等于「共享偏移」.

**例 3: 用 `lseek()` 定位后再读**

| 系统调用 | 返回码 | 当前偏移 |
|---|---|---|
| `fd = open("file", O_RDONLY);` | 3 | 0 |
| `lseek(fd, 200, SEEK_SET);` | 200 | 200 |
| `read(fd, buffer, 50);` | 50 | 250 |
| `close(fd);` | 0 | – |

**解读**: `lseek` 先把偏移设到 200; 随后 `read` 读 50 字节并把偏移推到 250. 这里只需**一个**打开文件表项 (同例 1).

**例 4 (补充, 与作业 3 `mytail` 对接): 用 `SEEK_END` 读文件最后 100 字节**

| 系统调用 | 返回码 | 当前偏移 |
|---|---|---|
| `fd = open("file", O_RDONLY);` | 3 | 0 |
| `lseek(fd, 0, SEEK_END);` | 300 | 300 (得到文件大小) |
| `lseek(fd, -100, SEEK_END);` | 200 | 200 |
| `read(fd, buffer, 100);` | 100 | 300 |

**用途**: 这就是 `tail -n` 一类工具的思路 — 先 `SEEK_END` 拿大小, 再往回跳若干字节, 只读尾部, 而不必从头扫整个文件.

**命题 39.3 (`lseek` 不产生磁盘 I/O)** — *lseek is metadata-only*
**假设**: `lseek` 的第三个参数为 `SEEK_SET/CUR/END` 之一; 文件已打开.
**结论**: `lseek` 只修改内存中该打开文件表项的 `off` 字段并返回新偏移, 磁盘 I/O 次数为 0.
**证明**: 偏移 `off` 存在内存中的 `struct file` 里, 修改它不需要触及 inode 或数据块; 文件内容的完整性不受影响. 而磁盘 I/O 只能由读/写数据或元数据的请求产生, `lseek` 不发出这类请求. $\blacksquare$

### 6.3 ASIDE: CALLING `LSEEK()` DOES NOT PERFORM A DISK SEEK

命名很糟, 很多学生混淆. 分清三件事:

- `lseek()` **只改 OS 内存里**一个变量 (该进程下一次读写的起始偏移), **绝不产生任何磁盘 I/O**.
- **磁盘寻道 (disk seek)** 是另一回事: 当发往磁盘的读/写**不在上一读写所在的磁道**时, 必须移动磁头 (机械盘), 或做一次跨页/跨块的访问 (SSD).
- `lseek()` 之后去那些随机位置读写, **会**导致更多磁盘寻道; 所以 `lseek()` 可能导致**后续**读写发生 seek, 但它本身不触发任何 I/O.

**一句话记忆**: `lseek` 是「改书签」, 不是「翻书」. 改书签不花力气, 翻到那一页才花.

---

## 7. §39.6 共享打开文件表项: `fork()` 与 `dup()` (p.9–11)

多数情况下 fd → OFT 表项是**一对一**的. 一个进程打开文件, 读, 关闭, 该文件就有一个唯一的 OFT 表项. 即使别的进程同时读同一文件, **各自也有自己的表项** — 这样每次逻辑上的读写都独立, 各有自己的当前偏移.

但有几种**共享 (shared)** 的情况, 它们是 shell 重定向, 父子进程协作的基础.

### 7.1 `fork()` 之后的共享 — Figure 39.2 (`fork-seek.c`)

父进程 `fork()` 出子进程时, 打开文件表项会被**共享**.

```c
// fork-seek.c (原书 Figure 39.2; 原书省略的 #include 已补全)
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <fcntl.h>
#include <assert.h>
#include <sys/wait.h>

int main(int argc, char *argv[]) {
    int fd = open("file.txt", O_RDONLY);   // 父进程打开文件 -> 一个 OFT 表项
    assert(fd >= 0);

    int rc = fork();                        // 创建子进程; 子进程继承 fd, 共享同一 OFT 表项
    if (rc == 0) {                          // 子进程分支
        rc = lseek(fd, 10, SEEK_SET);       // 子进程改共享 offset 为 10
        printf("child: offset %d\n", rc);   // 打印 lseek 的返回值 = 10
    } else if (rc > 0) {                    // 父进程分支
        (void) wait(NULL);                  // 等子进程结束 (保证 lseek 先发生)
        printf("parent: offset %d\n",
               (int) lseek(fd, 0, SEEK_CUR)); // 读共享 offset 的当前值
    }
    return 0;
}
```

**运行输出**:

```
prompt> ./fork-seek
child: offset 10
parent: offset 10
prompt>
```

**Figure 39.3 讲解 (Processes Sharing An Open File Table Entry)**: 图中有三层结构:

1. **父进程的 fd 数组**: 下标 3 处一个指针;
2. **子进程的 fd 数组**: 下标 3 处一个指针 (fork 后子进程复制了父的 fd 表);
3. 两个指针**指向同一个 OFT 表项**: `refcnt: 2`, `off: 10`, `inode: ` 指向 **Inode #1000 (file.txt)**.

**关键**: 这里终于用到了 `struct file` 的**引用计数 `ref`**. 表项被共享时**引用计数递增**; 只有两个进程都 `close` 它 (或退出) 后, 表项才被移除. 也就是说:

$$\text{refcnt}(\text{表项}) = \#\{\text{指向它的 fd}\}.$$

**入口 / 返回值 / 与考点对应**:

| 项 | 内容 |
|---|---|
| 入口参数 | `argc, argv` 未使用; 依赖当前工作目录下存在 `file.txt` |
| 关键返回值 | `open` → fd (≥0); `fork` → 子进程 0 / 父进程 子 PID; `lseek(fd,10,SEEK_SET)` → 10; `lseek(fd,0,SEEK_CUR)` → 10 |
| 输出分支 | 子进程打印 `child: offset 10`; 父进程 `wait` 后打印 `parent: offset 10` |
| 对应 crux | 「fork 后哪些资源被复制, 哪些被共享」; **OFT 表项共享 ⇒ offset 共享** |
| 对应 2023 Final Q1 | 「`fork` 后父子虚拟地址相同但变量副本独立」— 这里给出**例外**: **打开文件表项不复制而是共享** |

**命题 39.4 (`fork` 共享打开文件表项 ⇒ 共享偏移)** — *fork shares the file offset*
**假设**: 父进程先 `open` 得到 fd, 再 `fork`; 子进程对该 fd 调 `lseek`; 父进程在子进程结束后读取偏移; 无其他进程干扰.
**结论**: `fork` 后父子共享**同一个** `struct file` 表项 (引用计数 +1), 因而共享 `off`; 子进程的 `lseek` 对父进程可见 ⇒ 输出 `parent: offset 10`.
**证明**: POSIX 规定 `fork` 时子进程继承父进程的 fd 表**副本**, 但副本中每个指针**指向原表项**, 不复制表项本身; 因此 `off` 只有一份. 若输出是 0 (表示各有一份), 与实现及实测输出均矛盾 (实际打印 10). 子进程 `lseek` 到 10 后, 父进程用 `SEEK_CUR` 读出同一变量即为 10. $\blacksquare$

> **用途**: 父子/兄弟进程可以**协作写同一个输出文件**而无需额外协调 — 因为共享同一偏移, 写操作天然接续, 不会互相覆盖.

**易错**: `fork` 复制的是**fd 表** (数组), 复制后两个数组长度相同, 下标相同; 但数组元素是**指针**, 指向同一批 OFT 表项. 所以「fd 表复制了, 表项没复制」. 另外, 子进程 `exec` 后 fd 仍然有效 (除非设了 close-on-exec), 这是 shell 管道 `ls | wc` 能工作的基础.

### 7.2 `dup()` — Figure 39.4 (`dup.c`)

**定义 (`dup`)**: 创建一个新 fd, 指向与某个已有 fd **相同的底层打开文件 (同一 OFT 表项)**. 同族还有 `dup2()`, `dup3()`.

```c
// dup.c (原书 Figure 39.4; #include 已补全)
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <fcntl.h>
#include <assert.h>

int main(int argc, char *argv[]) {
    int fd = open("README", O_RDONLY);  // 打开 README, 得到第一个 fd
    assert(fd >= 0);
    int fd2 = dup(fd);                  // 新 fd 指向同一个 OFT 表项 (refcnt+1)
    // now fd and fd2 can be used interchangeably  // 两者等价, 共享 offset
    return 0;
}
```

| 项 | 内容 |
|---|---|
| 入口参数 | 需当前目录有 `README` 文件 |
| 返回值 | `open` → fd (如 3); `dup(fd)` → 新的最小空闲 fd (如 4); 失败返回 -1 |
| 结构效果 | 两个 fd 指向**同一 OFT 表项**, 故 `off`/`readable` 共享; 但两个 fd **可以独立 close** (refcnt 递减) |
| 考点 | shell 的**输出重定向**就用 `dup2()` 实现: `close(1); dup2(filefd, 1)` 让 stdout 指向文件 |

**`dup` 与 `open` 的关键差别**: `dup` 不新建表项, 所以**不重置偏移**; 用它读文件是「接着上次的位置读」. 而 `open` 每次都新建表项, 偏移从 0 开始.

**讲义补充程序 (非原书): `dup2` 实现输出重定向**

```c
// redirect.c -- 讲义补充: 用 dup2 把 stdout 重定向到文件 (说明 shell 的 > 如何工作)
#include <assert.h>
#include <fcntl.h>
#include <stdio.h>
#include <unistd.h>

int main(void) {
    int fd = open("out.txt", O_WRONLY|O_CREAT|O_TRUNC, 0600);  // 目标文件, 得 fd 3
    assert(fd >= 0);
    int rc = dup2(fd, 1);        // 让下标 1 也指向 fd 的表项 (必要时先关掉原 1)
    assert(rc == 1);             // dup2 成功时返回第二个参数
    close(fd);                   // 原 fd 不再需要, 关掉后 refcnt 仍为 1 (被 1 引用)
    printf("hello, redirect\n"); // 这行不再上屏, 而是写进 out.txt
    return 0;
}
```

**行为说明**: `dup2(fd, 1)` 的语义是「把 `newfd` (此处 1) 变成 `oldfd` 的副本」. 若 1 原本打开, 会先被**原子地**关闭. 因此 `printf` (最终 `write(1, ...)`) 写入的是 `out.txt`. 运行后 `cat out.txt` 可见 `hello, redirect`. 这正是 shell 执行 `cmd > out.txt` 的内部动作, 也是 `2>&1` 的含义 (把 2 复制成 1 的副本).

### 7.3 三种「多 fd」情形的对照

| 操作 | fd 个数 | OFT 表项个数 | 共享 `off`? | refcnt 变化 |
|---|---|---|---|---|
| `open` 同一文件两次 | 2 | **2** | 否 | 各自 1 |
| `dup(fd)` | 2 | **1** | 是 | 1 → 2 |
| `fork()` 后父子各一个 fd | 2 | **1** | 是 | 1 → 2 |
| `open` 后再 `fork`, 子进程再 `open` | 3 | **2** | 前两个共享, 第三个独立 | 2 与 1 |

**命题 39.5 (`dup` 与 `open` 的差别)** — *dup shares, open duplicates*
**假设**: 对同一文件路径.
**结论**: `open` 两次 ⇒ 两个**独立** OFT 表项, 偏移互不影响 (例 2); `dup` 一次 ⇒ 两个 fd **共享同一**表项, 偏移联动; `fork` ⇒ 子进程的 fd 与父进程**共享同一**表项.
**证明**: `open` 的语义是「新建一次打开 (open file description)」, 必须在 OFT 中分配新表项并把 `off` 初始化为 0; `dup` 的语义是「复制 fd 指向的打开描述」, 文档明确共享同一描述与偏移; `fork` 复制 fd 表但不复制打开描述 (见命题 39.4). 三者的表项数量因此分别为 2, 1, 1. $\blacksquare$

**推论 (close 的时机)**: 表项只有在 `refcnt` 归零时才被回收. 所以 `dup` 之后**两个 fd 都要 close**; `fork` 之后父子都要 close (或退出), 表项才消失. 忘记 close 会造成 fd 泄漏 (进程 fd 数有上限 `NOFILE`).

---

## 8. §39.7 用 `fsync()` 立即写入 (p.12)

多数时候, 程序调 `write()` 只是告诉文件系统: **请在未来的某个时刻**把这份数据写到持久存储.

- 为性能, 文件系统会把这样的写**缓冲 (buffer) 在内存**一段时间 (比如 5 秒, 或 30 秒); 之后才真正发给存储设备.
- 从应用看, 写似乎很快完成; 只在少数情况 (写调用之后, 写盘之前机器崩溃) 才会丢数据.
- 这就是 **lazy write (延迟写)** 策略: 用「崩溃可能丢最后几秒数据」换「写操作的极低延迟」.

但**有些应用需要比「最终一致」更强的东西**. 例如**数据库管理系统 (database management system, DBMS)**, 要实现正确的**恢复协议 (recovery protocol)**, 就必须能把写**强制**刷到磁盘. 每次事务提交都要落盘, 否则重放日志时无法确定哪些事务已生效.

**定义 (`fsync(int fd)`)**: UNIX 提供的接口. 对某 fd 调用时, 文件系统把该文件所有**脏 (dirty, 尚未写回)** 数据**强制写到磁盘**; `fsync()` 在所有这些写完成后才返回.

```c
// fsync_demo.c -- 原书 §39.7 的核心序列, 补全为完整程序
#include <assert.h>
#include <fcntl.h>
#include <string.h>
#include <sys/stat.h>
#include <unistd.h>

int main(void) {
    char buffer[] = "hello\n";
    int size = (int) strlen(buffer);

    int fd = open("foo", O_CREAT|O_WRONLY|O_TRUNC,
                  S_IRUSR|S_IWUSR);      // 创建/截断 foo
    assert(fd > -1);
    int rc = write(fd, buffer, size);    // 只是"稍后写": 数据先进页缓存
    assert(rc == size);
    rc = fsync(fd);                      // 强制现在写盘
    assert(rc == 0);                     // 返回 0 表示已持久
    close(fd);                           // 原书此段未写, 补上以完整
    return 0;
}
```

| 项 | 内容 |
|---|---|
| 入口参数 | `fd` 必须是已打开的可写文件描述符 |
| 返回值 | 成功 0; 失败 -1 (并设 `errno`) |
| 保证 | 返回后, 该 fd 对应的**数据与元数据**已落盘 (若实现正确) |
| 易错 | **只 fsync 文件不够**: 新建文件时还要 `fsync` **所在目录**, 才能保证「这个目录项」也持久 |

**有意思的是**: 上面这段**并不保证**你可能期待的一切. 有些情况下还需要 `fsync()` **包含该文件的目录**:

- 只 fsync 文件 ⇒ 文件**内容**在磁盘上, 但「文件是目录的一部分」这个**目录项**可能还在内存里;
- 增补这一步后, 不仅文件本身在盘上, 而且「若文件是新建的, 它也 durably 成为目录的一部分」.
- 这类细节常被忽略, 导致大量应用层 bug [P+13, P+14].

**补全版: 同时 fsync 文件与目录**

```c
// fsync_dir.c -- 讲义补充: 新建文件后, 文件与父目录都要 fsync
#include <assert.h>
#include <fcntl.h>
#include <string.h>
#include <sys/stat.h>
#include <unistd.h>

int main(void) {
    int fd = open("foo", O_CREAT|O_WRONLY|O_TRUNC, S_IRUSR|S_IWUSR);
    assert(fd > -1);
    assert(write(fd, "hello\n", 6) == 6);
    assert(fsync(fd) == 0);        // ① 文件内容 + 该文件 inode 落盘
    assert(close(fd) == 0);

    int dfd = open(".", O_RDONLY); // ② 打开父目录 (目录也能 open, 但不能 write)
    assert(dfd > -1);
    assert(fsync(dfd) == 0);       // 目录项 (name -> inode) 落盘
    assert(close(dfd) == 0);
    return 0;
}
```

**注意**: 目录必须以 `O_RDONLY` 打开 (写目录被禁止, 见 §12), 但 `fsync` 一个只读打开的目录 fd 仍然有效 — `fsync` 作用于「该对象在缓存中的脏状态」, 与 fd 的读写意图无关.

**命题 39.6 (`fsync` 的保证与边界)** — *what fsync does and does not guarantee*
**假设**: 文件系统实现正确; 调用序列为「`write(fd,...)` → `fsync(fd)`」; 文件是**新建**的.
**结论**: `fsync(fd)` 返回后, 文件**内容**已持久; 但「该文件名存在于其父目录」这一点**未**被保证; 需额外 `fsync` 父目录的 fd (或使用后续章节的日志/原子更新手段) 才能保证崩溃后文件名仍可解析.
**证明思路**: `write` 只更新文件数据块与 inode, `fsync(fd)` 的作用域是**该 fd 指向的文件**; 目录项属于**目录**这个对象的的数据块, 不在该 fd 的作用域内. 因此目录项的脏状态可能仍在缓存. 只有对目录调用 `fsync` 才会把目录数据写回. 书中明确点出这一点并指出它常被忽略. $\blacksquare$

---

## 9. §39.8 重命名文件 (p.12–14)

命令行用 `mv` 改名; 这里把 `foo` 改名为 `bar`:

```
prompt> mv foo bar
```

用 `strace` 可以看到 `mv` 用了系统调用 `rename(char *old, char *new)`, 它恰好两个参数: 原文件名 (`old`) 与新名 (`new`).

**一个有趣的保证**: `rename()` **通常**实现为**对系统崩溃原子 (atomic with respect to system crashes)** 的调用: 若在改名期间崩溃, 文件**要么叫旧名, 要么叫新名**, 不会出现奇怪的中间状态. 因此 `rename()` 对「需要原子更新文件状态」的应用至关重要.

**「原子」在这里的准确含义**: 崩溃后 (重启并做恢复), 目录内容只会呈现两种状态之一 — 旧名指向旧 inode, 或新名指向该 inode; 不存在「两个名字都在」或「两个名字都不在」的中间态. 它**不**保证新名字立刻可见于其他正在运行的机器 (那是分布式文件系统的一致性问题), 也**不**保证 `rename` 之前的 `write` 已落盘 (那要 `fsync`).

### 9.1 编辑器如何原子更新文件

设想用编辑器 (如 emacs) 在文件中间插入一行. 文件叫 `foo.txt`. 为保证「新文件 = 原内容 + 插入的行」, 编辑器可这样做 (为简单略去错误检查):

```c
// atomic_save.c -- 编辑器的原子更新序列 (原书 §39.8), 补全为完整程序
#include <assert.h>
#include <fcntl.h>
#include <stdio.h>          // rename()
#include <string.h>
#include <sys/stat.h>
#include <unistd.h>

int main(void) {
    char buffer[] = "hello, new version\n";
    int size = (int) strlen(buffer);

    int fd = open("foo.txt.tmp", O_WRONLY|O_CREAT|O_TRUNC,
                  S_IRUSR|S_IWUSR);          // 用临时名建新版本
    assert(fd > -1);
    write(fd, buffer, size);                 // write out new version of file
    fsync(fd);                               // 强制新文件内容落盘
    close(fd);                               // 关闭
    rename("foo.txt.tmp", "foo.txt");        // 原子地把临时名换成正式名
    return 0;
}
```

**逐步解说** (与原书四步一一对应):

1. 用**临时名字** (`foo.txt.tmp`) 写出新版本;
2. `fsync()` 强制新文件内容与元数据落盘;
3. `close()`;
4. 当应用确信新文件的**元数据与内容**都在磁盘上后, 把临时文件 **`rename`** 成原文件名.

最后一步**原子地**把新文件换到位, **同时删除旧版本**, 于是实现了**原子文件更新 (atomic file update)**.

**为什么必须有第 2 步**: 若先 `rename` 再慢慢写数据, 崩溃后正式名可能指向一个**内容不全**的 inode — 这正是要避免的「中间状态」. 顺序必须是「先让新内容持久, 再做名字切换」.

**命题 39.7 (`tmp + fsync + rename` 的原子性)** — *atomic file update via rename*
**假设**: `rename` 对崩溃原子 (书中所述保证); 临时文件已 `fsync`; 崩溃可发生在任意时刻.
**结论**: 崩溃后 `foo.txt` 要么是**完整的旧版本**, 要么是**完整的新版本**, 绝不会是「写了一半的新内容」.
**证明思路**: 崩溃若发生在第 4 步之前, 正式名 `foo.txt` 从未被改动 ⇒ 旧版本完整; 临时文件是垃圾但可被忽略. 崩溃若发生在第 4 步的 `rename` 期间, 由 rename 的原子性, 目录项要么仍指向旧 inode, 要么已指向新 inode, 不存在「指向半个文件」的状态; 而新 inode 的内容已在第 2 步 fsync 过 ⇒ 新版本完整. $\blacksquare$

### 9.2 ASIDE: `MMAP()` AND PERSISTENT MEMORY (p.13, 客座小节 by Terence Kelly)

**定义 (内存映射, memory mapping)**: `mmap()` 在**文件的字节偏移**与**调用进程的虚拟地址**之间建立对应: 前者叫 **backing file (后备文件)**, 后者是它的 **in-memory image (内存映像)**. 之后进程用 CPU 的 load/store 指令访问该映像.

把文件的持久性与内存的访问语义结合, 就得到一种叫 **持久内存 (persistent memory)** 的软件抽象, 它能让应用省去「内存格式 ↔ 存储格式」的相互转换 [K19].

原书刊出的 `pstack.c` 片段 (完整程序在 OSTEP 代码仓库):

```c
// pstack.c 片段 (原书 §39.8 aside by Terence Kelly)
// 原书只刊出这一段 (完整程序在 OSTEP 代码仓库); 大括号按源码缩进结构补全
p = mmap(NULL, file_size, PROT_READ|PROT_WRITE,
         MAP_SHARED, fd, 0);                        // 把文件映射进进程地址空间
assert(p != MAP_FAILED);                            // 映射失败则中止

for (int i = 1; i < argc; i++)                      // 处理每个命令行参数
    if (strcmp(argv[i], "pop") == 0) {              // pop 分支
        if (p->n > 0)                               // stack not empty  // 栈非空
            printf("%d\n", p->stack[--p->n]);       // 弹出并打印
    } else {                                        // push 分支
        if (sizeof(pstack_t) + (1 + p->n) * sizeof(int)
            <= file_size)                           // stack not full  // 栈未满
            p->stack[p->n++] = atoi(argv[i]);       // 压入
    }
```

**说明**:

- 程序把**持久栈**存在文件 `ps.img` 里 (可用 `truncate` / `dd` 造一个全零文件); 文件内容是「栈大小计数 + 一个 int 数组」.
- `mmap()` 后在 `MAP_SHARED` 模式下, 用 **C 指针**访问 `p->n` 与 `p->stack`, 改动会写回文件 ⇒ 一次调用 `push` 的值可由下一次调用 `pop` 出来 (持久).
- `MAP_SHARED` 与 `MAP_PRIVATE` 的区别是考试易错点: 前者改动**写回文件**并对其他映射者可见, 后者是**写时复制 (copy-on-write)** 的私有副本.
- **崩溃风险**: 若崩溃发生在 push 的「自增」与「赋值」之间, 持久栈会处于**不一致状态**; 应用需用「对失败原子」的机制更新持久内存 [K20].

**按原书片段重构的可编译版本 (讲义补充, 非原书全文)**: 下面的程序补上了原书省略的类型定义与 `main`, 结构与片段一致, 便于动手实验.

```c
// pstack_full.c -- 讲义补充: 按原书 pstack.c 片段重构, 可编译运行
// 用法: ./pstack_full push 1 2 3   |   ./pstack_full pop
// 准备: dd if=/dev/zero of=ps.img bs=4096 count=1
#include <assert.h>
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <unistd.h>

#define MAX_ITEMS 1024
typedef struct {          // pstack_t: 文件头 + 栈数组, 整体映射到内存
    int n;                // 当前栈内元素个数
    int stack[MAX_ITEMS]; // 栈内容, 自底向上
} pstack_t;

int main(int argc, char *argv[]) {
    int fd = open("ps.img", O_RDWR);        // 打开后备文件
    assert(fd > -1);
    struct stat st;
    assert(fstat(fd, &st) == 0);
    size_t file_size = (size_t) st.st_size; // 映射长度 = 文件大小

    pstack_t *p = mmap(NULL, file_size, PROT_READ|PROT_WRITE,
                       MAP_SHARED, fd, 0);  // MAP_SHARED: 改动写回文件
    assert(p != MAP_FAILED);

    for (int i = 1; i < argc; i++) {
        if (strcmp(argv[i], "pop") == 0) {          // pop
            if (p->n > 0)                           // stack not empty
                printf("%d\n", p->stack[--p->n]);   // 弹出并打印
        } else {                                    // push
            if (sizeof(pstack_t) + (1 + p->n) * sizeof(int) <= file_size)
                p->stack[p->n++] = atoi(argv[i]);   // 压入
        }
    }
    assert(munmap(p, file_size) == 0);      // 解除映射, 脏页由内核回写
    close(fd);
    return 0;
}
```

> **注意**: 原书的条件 `sizeof(pstack_t) + (1 + p->n) * sizeof(int) <= file_size` 在 `MAX_ITEMS` 固定时略显保守 (它按「头 + 元素」估算, 而结构体已含整个数组), 这里保留原书写法以便对照. 真正要防的是**越界写**, 所以还需 `p->n < MAX_ITEMS`.

---

## 10. §39.9 获取文件信息 (p.14–15)

除访问外, 我们还期待文件系统保存关于每个文件的不少信息.

**定义 (元数据, metadata)**: 关于文件的数据 (大小, 低级名, 拥有者, 时间等), 统称**元数据**. 更一般地, 文件系统内**非纯用户数据**的一切信息都常被称为元数据.

查看方式: `stat()` / `fstat()` 系统调用 — 接收**路径名** (或 fd), 填好一个 `stat` 结构.

### 10.1 Figure 39.5: The `stat` structure

```c
// struct stat (原书 Figure 39.5), 每个字段后为原书注释
struct stat {
    dev_t     st_dev;      // ID of device containing file
    ino_t     st_ino;      // inode number
    mode_t    st_mode;     // protection
    nlink_t   st_nlink;    // number of hard links
    uid_t     st_uid;      // user ID of owner
    gid_t     st_gid;      // group ID of owner
    dev_t     st_rdev;     // device ID (if special file)
    off_t     st_size;     // total size, in bytes
    blksize_t st_blksize;  // blocksize for filesystem I/O
    blkcnt_t  st_blocks;   // number of blocks allocated
    time_t    st_atime;    // time of last access
    time_t    st_mtime;    // time of last modification
    time_t    st_ctime;    // time of last status change
};
```

**字段用途 (考点要能点出五个)**:

| 字段 | 含义 | 易错点 |
|---|---|---|
| `st_size` | 文件**字节数** | 不等于占用磁盘空间 (稀疏文件可远小于) |
| `st_ino` | **低级名 (inode 号)** | 只在**单个文件系统内**唯一 |
| `st_nlink` | **硬链接数** (多少个名字指向这个 inode) | 目录的 `nlink` 含 `.` 与父目录项 |
| `st_blocks` | 实际分配的**块数** (512 B 为单位) | 通常大于 `st_size/512` 所需, 因块粒度 |
| `st_atime / st_mtime / st_ctime` | 最后访问 / 最后修改内容 / 最后改变 inode 状态 | `ctime` 不是创建时间 (是状态变更时间) |

### 10.2 实测输出 (Linux)

```
prompt> echo hello > file
prompt> stat file
  File: 'file'
  Size: 6          Blocks: 8          IO Block: 4096   regular file
Device: 811h/2065d  Inode: 67158084  Links: 1
Access: (0640/-rw-r-----)  Uid: (30686/remzi)   Gid: (30686/remzi)
Access: 2011-05-03 15:50:20.157594748 -0500
Modify: 2011-05-03 15:50:20.157594748 -0500
Change: 2011-05-03 15:50:20.157594748 -0500
```

**读这份输出**:

- `Size: 6` — `hello\n` 共 6 字节; `Blocks: 8` — 实际分配 8 个 512 B 块 $=4$ KB (一个文件系统块), 这是**块粒度**造成的空间放大:
$$\text{空间放大率} = \frac{\text{st\_blocks}\times 512}{\text{st\_size}} = \frac{4096}{6}\approx 683.$$
- `Inode: 67158084` — 低级名; `Links: 1` — 只有一个目录项指向它.
- `Access: (0640/-rw-r-----)` — **八进制 0640** 与符号形式对应: owner `rw-`, group `r--`, other `---`.
- 三个时间: access / modify / change. 此例三者相同, 因为文件刚创建, 一切事件都挤在同一瞬间.

**讲义补充: 自己调用 `stat()` 的程序** (作业 1 的最小版本)

```c
// stat_demo.c -- 讲义补充: 模仿 stat(1), 打印 size / blocks / links / inode
#include <assert.h>
#include <stdio.h>
#include <sys/stat.h>
#include <time.h>

int main(int argc, char *argv[]) {
    assert(argc == 2);                 // 需要一个路径参数
    struct stat sb;
    int rc = stat(argv[1], &sb);        // 按路径查元数据
    if (rc != 0) { perror("stat"); return 1; }

    printf("inode   : %llu\n", (unsigned long long) sb.st_ino);
    printf("size    : %lld\n", (long long) sb.st_size);
    printf("blocks  : %lld (x512B)\n", (long long) sb.st_blocks);
    printf("links   : %llu\n", (unsigned long long) sb.st_nlink);
    printf("mode    : 0%o\n", sb.st_mode & 07777);   // 低 12 位是权限 + setuid 等
    printf("mtime   : %s", ctime(&sb.st_mtime));     // ctime 自带换行
    return 0;
}
```

**`fstat` 与 `stat` 的差别**: 前者用 fd (已经打开, 免去路径解析), 后者用路径 (会重新解析, 有 TOCTTOU 风险, 见 §17.5).

### 10.3 inode

**定义 (inode)**: 每个文件系统通常把上面这类信息存在一个叫 **inode** 的结构里.

- 初学者可把 inode 理解为**文件系统持久保存的数据结构**, 内含 `stat` 里那类信息.
- **所有 inode 都在磁盘上**; **活跃的 inode 副本通常缓存在内存**中以加速访问.
- 有的文件系统把类似结构叫 `dnode`, `fnode` 等, 基本思路相同.
- inode 内部字段 (ext2 的简化版) 与多级索引留给 Ch.40 §40.3.

> **命名澄清**: 本章 §39.1 说「inode 号就是低级名」, §39.9 说「inode 是存元数据的结构」. 两者不矛盾: **i-number 是名字, inode 是名字指向的对象**. 说「文件 67158084」指的是 i-number; 说「读 inode」指的是把那个结构读进内存.

---

## 11. §39.10 删除文件 (p.15–16)

你已经会创建与访问文件 (顺序或非顺序). 但怎么**删除**? 用 UNIX 的话, 大概会 `rm`. 那 `rm` 用的是哪个系统调用?

```
prompt> strace rm foo
...
unlink("foo")      = 0
...
```

删掉无关输出后, 只剩一个神秘名字的调用: **`unlink()`**. 它只接收要删的文件名, 成功返回 0.

**于是产生一个谜题**: 为什么叫 `unlink` 而不是 `remove` / `delete`? 要回答它, 必须先理解**目录**, 以及 §39.14 的**硬链接**.

> 剧透: 因为「删除文件」在实现上只是**把目录里那条『名字 → inode 号』的链接摘掉**, 并把 inode 的引用计数减一; 只有当计数归零, 数据块才被释放. 详见 §15.

---

## 12. §39.11 创建目录 (p.16–17)

除文件外, 还有一组与目录相关的系统调用: 创建, 读, 删目录.

**首要规则**: **你永远不能直接写目录**. 因为目录的格式被视为**文件系统元数据**, 文件系统认为自己对目录数据的**完整性 (integrity)** 负责; 因此你只能**间接**更新目录 — 例如在其中创建文件, 子目录或其他类型的对象. 这样文件系统能保证目录内容符合预期.

> **为什么这条规则重要**: 若允许应用随意 `write` 目录的数据块, 应用就能伪造出「名字 → 任意 inode 号」的映射, 从而绕过权限检查访问别人的文件. 所以内核只提供 `mkdir` / `link` / `unlink` / `rename` 这些**语义明确**的入口, 由它自己维护目录格式.

创建目录用一个系统调用 `mkdir()`; 同名程序 `mkdir` 可直接用:

```
prompt> strace mkdir foo
...
mkdir("foo", 0777)     = 0
...
prompt>
```

**刚创建的目录是「空」的, 但有最低限度的内容**: 恰好**两个表项**:

- 一个指向**自己** — 称 **`.` (dot) 目录**;
- 一个指向**父目录** — 称 **`..` (dot-dot)**.

用 `ls -a` 能看到:

```
prompt> ls -a
./   ../
prompt> ls -al
total 8
drwxr-x---  2 remzi remzi     6 Apr 30 16:17 ./
drwxr-x--- 26 remzi remzi  4096 Apr 30 16:17 ../
```

> 注意 `ls -al` 中第一列首字符 `d` 表示**目录**; 目录的 `Links` 数为 **2** — 正是 `.` 与父目录中指向它的那条表项 (见命题 39.8).

**`mkdir` 的第二个参数 (mode) 与 umask**: `mkdir("foo", 0777)` 只是**请求** 0777, 实际权限还要与进程的 **umask (文件模式创建掩码)** 相与. 若 umask 是 022, 实际得到 `0755` 即 `drwxr-xr-x`. 这解释了为什么上面的输出是 `drwxr-x---` (该例 umask 为 027).

**目录大小的含义**: `ls -al` 里 `./` 的 size 是 6 或 4096 之类, 取决于文件系统 — 它是**目录数据块占用的字节数**, 不是「目录里有多少文件」. `..` 的 size 常是 4096, 因为父目录较大.

**TIP: BE WARY OF POWERFUL COMMANDS (小心强大的命令)** — `rm` 是「权力过大也是坏事」的绝佳例子:

```
prompt> rm *        # * 匹配当前目录所有文件
prompt> rm -rf *    # 递归进入每个目录并删其全部内容
```

危险在于「不小心在文件系统根目录下执行」⇒ 把一切文件和目录都删掉. 强大的命令是双刃剑: 少量按键完成大量工作, 也能迅速造成巨大伤害.

---

## 13. §39.12 读目录 (p.17–18)

`ls` 就是在读目录. 下面写一个类似 `ls` 的小工具.

不是把目录当文件 `open`, 而要用**一组新的调用**: `opendir()`, `readdir()`, `closedir()`.

```c
// readdir_demo.c: 打印当前目录内容 (原书 §39.12; #include 已补全)
#include <stdio.h>
#include <stdlib.h>
#include <dirent.h>
#include <assert.h>

int main(int argc, char *argv[]) {
    DIR *dp = opendir(".");          // 打开当前目录 (目录句柄)
    assert(dp != NULL);              // 失败则中止

    struct dirent *d;
    while ((d = readdir(dp)) != NULL) {   // 一次读一个目录项, 直到 NULL
        printf("%lu %s\n", // 打印 inode 号 + 文件名
               (unsigned long) d->d_ino,
               d->d_name);
    }
    closedir(dp);                    // 关闭目录句柄
    return 0;
}
```

| 项 | 内容 |
|---|---|
| 入口参数 | 无 (固定打开 `"."`); 若扩展可接受目录名参数 |
| 返回值 | `opendir` → `DIR*` (失败 NULL); `readdir` → 下一个 `struct dirent*`, 读完返回 NULL; `closedir` → 0 |
| 输出分支 | 循环体每轮打印 `inode号 文件名`, 顺序由文件系统决定 (不保证字母序) |
| 与考点对应 | `ls` 只拿到 name↔inode 映射; `ls -l` 还需对每个文件 `stat()` 拿详细元数据 |

**为什么用 `DIR *` 而不是 fd**: 目录项是**变长记录**, 且读取要维护「读到第几条」的内部状态; `DIR` 把这个状态封装起来, 应用只需反复 `readdir` 直到 NULL. `readdir` 返回的 `struct dirent *` 通常指向**库内部的静态缓冲区**, 因此下一次 `readdir` 会覆盖它 — 要保存内容必须**拷贝**.

**`struct dirent` 的内容**:

```c
// struct dirent (原书 §39.12)
struct dirent {
    char           d_name[256]; // filename
    ino_t          d_ino;       // inode number
    off_t          d_off;       // offset to the next dirent
    unsigned short d_reclen;    // length of this record
    unsigned char  d_type;      // type of file
};
```

因为目录**信息很少** (基本上只是名字 → inode 号映射, 加一点细节), 程序若想得到更多信息 (如文件长度), 就要对每个文件调 `stat()`. 这正是 `ls` 加 `-l` 时做的事; 可以用 `strace` 对比 `ls` 与 `ls -l` 自行验证.

**讲义补充: `myls.c` (作业 2 的最小实现, 非原书代码)**

```c
// myls.c -- 讲义补充: 列出指定目录 (默认 ".") 的 inode 号与名字
#include <assert.h>
#include <dirent.h>
#include <stdio.h>

int main(int argc, char *argv[]) {
    const char *path = (argc > 1) ? argv[1] : ".";  // 默认当前目录
    DIR *dp = opendir(path);
    assert(dp != NULL);

    struct dirent *d;
    while ((d = readdir(dp)) != NULL) {             // 逐个目录项
        printf("%-10lu %s\n",
               (unsigned long) d->d_ino,            // 低级名
               d->d_name);                          // 人类可读名
    }
    closedir(dp);
    return 0;
}
```

**加 `-l` 的思路**: 对每个 `d_name` 拼出完整路径, 调 `stat()` 取 `st_mode` (类型 + 权限), `st_nlink`, `st_size`, 再用 `localtime` 格式化 `st_mtime`. 这与 `ls -l` 的内部流程一致 — 目录遍历只给名字, 细节全靠 `stat`.

**可观察的实验**: 在同一个目录里 `myls` 多次运行, 输出顺序**可能不同** (取决于目录数据块的物理布局与删除留下的空洞); 但 `ls` 默认会排序, 所以看起来「稳定」. 这也说明**目录项的顺序不是接口的一部分**.

---

## 14. §39.13 删除目录 (p.18)

用 `rmdir()` (同名程序 `rmdir`).

与删文件不同, **删目录更危险**: 一条命令可能删掉大量数据. 因此 `rmdir()` 要求**目录必须为空** (只含 `.` 与 `..`) 才能删; 对非空目录调用会**直接失败** (`ENOTEMPTY`).

**「空」的准确含义**: 目录的数据块里除了 `.` 与 `..` 没有其他表项. 已被 `unlink` 但仍有进程打开的文件**不算**表项, 因此不影响 `rmdir` 成功 — 那些文件的数据块要等最后一个 fd 关闭才释放.

**`rm -rf` 为什么能删非空目录**: 它自己递归: 先对目录内每个表项 `unlink` 或递归 `rmdir`, 最后再 `rmdir` 这个空目录. 内核并没有提供「递归删除」这个系统调用.

**与 link count 的关系**: 每删一个子目录, 父目录的 `nlink` 减一 (因为子目录的 `..` 不再指向它). 所以 `rmdir` 之后父目录的 `Links` 会变小 — 可以用 `stat` 观察到.

---

## 15. §39.14 硬链接 (p.18–20)

现在回答 `unlink()` 之谜. 先理解一种新的「在文件系统树里制造表项」的方式: 系统调用 **`link()`**.

**`link()` 接收两个参数**: 一个旧路径名, 一个新路径名; 把新文件名「链接」到旧文件上, 本质是**为同一文件再创造一个引用方式**. 命令行程序 `ln` 做这件事:

```
prompt> echo hello > file
prompt> cat file
hello
prompt> ln file file2
prompt> cat file2
hello
```

我们创建了含 "hello" 的文件, 又用 `ln` 为它建**硬链接** `file2`; 之后通过 `file` 或 `file2` 都能打开同一文件.

**`link()` 的工作方式**: 它只是在你指定的目录里**再创建一个名字**, 并让这个名字指向**原来的 inode 号 (低级名)**. 文件**完全没有被复制**; 现在只是有两个人类可读名 (`file`, `file2`) 指向同一文件. 用 `ls -i` 直接看目录内容:

```
prompt> ls -i file file2
67158084 file
67158084 file2
prompt>
```

`-i` 让 `ls` 打印 inode 号 — 可见 `link` 只是**对同一 inode 号 (67158084) 新建了一个引用**.

### 15.1 为什么叫 unlink

**创建文件其实做了两件事**:

1. 造一个结构 (**inode**), 追踪该文件几乎所有相关信息 (大小, 块在磁盘哪里等);
2. 把一个**人类可读名**链接到这个文件, 并把这条链接放进**目录**.

建硬链接后, 文件系统**无法区分**原名 (`file`) 与新名 (`file2`) — 二者都只是指向 inode 67158084 中元数据的**链接 (link)**. 没有「主名」与「副本」之分, 这是与符号链接最根本的区别.

**因此, 从文件系统中删除一个文件, 就是调 `unlink()`**:

```
prompt> rm file
removed 'file'
prompt> cat file2
hello
```

为什么删了 `file` 还能读 `file2`? 因为 `unlink(file)` 会在 inode 里检查**引用计数 (reference count)**, 有时也叫 **链接计数 (link count)**: 它让文件系统追踪**有多少个不同的文件名链接到这个 inode**.

- `unlink()` **摘掉**「人类可读名 ↔ inode 号」之间那条**链接**, 并把计数**减一**;
- **只有计数降到 0**, 文件系统才释放该 inode 与相关数据块, 从而真正「删除」文件.

### 15.2 观察 link count 变化 (完整序列)

用 `stat()` 就能看到引用计数. 下面创建三个链接再逐个删除, **盯住 link count**:

```
prompt> echo hello > file
prompt> stat file
... Inode: 67158084   Links: 1 ...
prompt> ln file file2
prompt> stat file
... Inode: 67158084   Links: 2 ...
prompt> stat file2
... Inode: 67158084   Links: 2 ...
prompt> ln file2 file3
prompt> stat file
... Inode: 67158084   Links: 3 ...
prompt> rm file
prompt> stat file2
... Inode: 67158084   Links: 2 ...
prompt> rm file2
prompt> stat file3
... Inode: 67158084   Links: 1 ...
prompt> rm file3
```

**逐步解读**:

| 操作 | inode | Links | 说明 |
|---|---|---|---|
| `echo hello > file` | 67158084 | 1 | 新建: 1 个目录项 |
| `ln file file2` | 67158084 | 2 | 第二个名字 |
| `stat file2` | 67158084 | 2 | 两个名字看到**同一** inode 与同一计数 |
| `ln file2 file3` | 67158084 | 3 | 第三个名字 |
| `rm file` (= `unlink`) | 67158084 | 2 | 只减计数, 数据与 inode 仍在 |
| `rm file2` | 67158084 | 1 | 仍剩 `file3` |
| `rm file3` | 67158084 | **0** | 计数归零 → 才真正释放 inode 与数据块 |

**命题 39.8 (link count 不变式)** — *link-count invariant*
**假设**: 文件系统无崩溃; 只通过 `link` / `unlink` / `mkdir` / `rmdir` 改变目录项.
**结论**: 任一 inode 的 `st_nlink` 恰好等于**引用它的目录项个数**; 因此对普通文件 `nlink = 名字个数`, 对目录 `nlink = 2 + 子目录个数`; 且只有当 `nlink = 0` 时 inode 与数据块被释放.
**证明 (对操作序列归纳)**: 初态 (文件创建) 有 1 个目录项, `nlink=1`, 成立. `link(old,new)` 增加 1 个目录项并把计数 +1, 差保持不变; `unlink(name)` 删除 1 个目录项并把计数 −1, 差保持不变; 失败的操作不改变任何一侧. 因此「计数 = 目录项数」恒成立. 释放条件由 `unlink` 的定义给出: 计数减到 0 才释放, 否则文件仍可经其余名字访问 (如删 `file` 后 `cat file2` 仍输出 hello). 特别地, 目录自建时含 `.` 与父目录中指向它的表项 ⇒ 计数 2; 每增加一个子目录, 该子目录的 `..` 又引用它一次 ⇒ 计数 +1, 故 `nlink = 2 + #subdirs`. $\blacksquare$

> **考题型**: 「空目录的 link count 是多少? 加一个子目录后呢?」答: **2**; **3** (再加一个子目录变 4).

**推论 (为什么 `find . -type d` 的计数对不上)**: 有些系统用 `nlink` 加速判断「目录是否还有子目录」. 但现代文件系统的目录可能被压缩或索引化 (如 ext4 的 htree), `nlink` 的语义仍是「引用数」, 只是不再总是等于 `2 + 子目录数` 的简单形式. 课程以课本模型为准: `2 + 子目录数`.

**硬链接的三个限制 (对应 §16 的符号链接)**:

1. **不能指向目录** — 否则目录树出现**环 (cycle)**, `fsck` 与遍历都会出问题;
2. **不能跨文件系统** — inode 号只在**单个文件系统内**唯一, 跨分区后同一个数字可能指另一个文件;
3. **不增加数据副本** — 删任一个名字都不影响其他名字, 数据只在计数归零时释放.

---

## 16. §39.15 符号链接 (p.20–22)

还有一类非常有用的链接: **符号链接 (symbolic link)**, 有时叫**软链接 (soft link)**.

**硬链接的局限** (前一节已列):

- **不能**为目录建硬链接 (怕在目录树里造出**环 (cycle)**);
- **不能**跨磁盘分区硬链接 (因为 **inode 号只在单个文件系统内唯一**, 不跨文件系统);
- 等等.

因此创造了符号链接 [MJLF84] (Fast File System 的副产品之一). 用同一个 `ln`, 加 `-s`:

```
prompt> echo hello > file
prompt> ln -s file file2
prompt> cat file2
hello
```

**表面相似, 实质不同**.

### 16.1 差别 1: 符号链接本身是一个文件, 且是另一种类型

已知类型有**普通文件 (regular file)** 与**目录 (directory)**; 符号链接是文件系统认识的**第三种类型**. `stat` 一看便知:

```
prompt> stat file
... regular file ...
prompt> stat file2
... symbolic link ...
```

`ls` 也能看出来: 长格式输出的**最左列首字符**: `-` 普通文件, `d` 目录, `l` 软链接, `c` 字符设备, `b` 块设备, `p` FIFO. 还能看到符号链接的**大小** (此例 4 字节) 与它指向谁:

```
prompt> ls -al
drwxr-x---  2 remzi remzi   29 May  3 19:10 ./
drwxr-x--- 27 remzi remzi 4096 May  3 15:14 ../
-rw-r-----  1 remzi remzi    6 May  3 19:10 file
lrwxrwxrwx  1 remzi remzi    4 May  3 19:10 file2 -> file
```

**注意 `lrwxrwxrwx` 的权限位**: 符号链接自身的权限位**总是 777 且被忽略** — 访问控制由**目标文件**的权限决定. 这是考试易错点.

**为什么 `file2` 是 4 字节?** 因为符号链接的构造方式是: **把被链接文件的路径名当作链接文件的数据**. 我们链接到名字 `file`, 所以 `file2` 只有 4 字节. 若链接到更长的路径名, 链接文件就更大:

```
prompt> echo hello > alongerfilename
prompt> ln -s alongerfilename file3
prompt> ls -al alongerfilename file3
-rw-r-----  1 remzi remzi    6 May  3 19:17 alongerfilename
lrwxrwxrwx  1 remzi remzi   15 May  3 19:17 file3 -> alongerfilename
```

Lec14 slides 里还有一个真实例子 (指向绝对路径), 正好用来说明「长路径 ⇒ 大链接」:

```
atctam@atctam-LinuxPC:~/src> ls -l linux
lrwxrwxrwx 1 atctam users 14 Nov 30 16:48 linux -> /usr/src/linux
atctam@atctam-LinuxPC:~/src> stat linux
  File: `linux' -> `/usr/src/linux'
  Size: 14        Blocks: 0       IO Block: 4096   symbolic link
```

`/usr/src/linux` 共 14 个字符, 故 size 为 14; `Blocks: 0` 说明这个短路径可能**内联 (inline)** 存在 inode 里, 没占数据块 — 这是实现细节, 不影响「大小 = 路径名长度」的结论.

### 16.2 差别 2: 悬空引用 (dangling reference)

由于构造方式, 符号链接可能指向**不存在的路径**:

```
prompt> echo hello > file
prompt> ln -s file file2
prompt> cat file2
hello
prompt> rm file
prompt> cat file2
cat: file2: No such file or directory
```

与硬链接**完全相反**: 删掉原文件后, 这个链接指向的路径名**已不存在** — 链接「悬空」了. 注意错误信息来自**打开目标失败**, 而不是「`file2` 不存在」: `file2` 这个目录项还在, `lstat` 能成功, 只有 `stat`/`open` 会失败.

**命题 39.9 (符号链接的大小 = 目标路径名长度)** — *symlink stores the target path*
**假设**: 符号链接 `L` 指向路径名 $p$; 文件系统把 $p$ 作为 `L` 的**数据**存储 (不额外压缩/填充).
**结论**: $\operatorname{st\_size}(L) = \operatorname{len}(p)$; 例 `file2 -> file` 为 4 字节, `file3 -> alongerfilename` 为 15 字节, `linux -> /usr/src/linux` 为 14 字节.
**证明**: `stat` 的 `st_size` 是「文件有多少字节」. `L` 的数据就是字符串 $p$ 的字符序列 (4 个字符 "file" / 15 个字符 "alongerfilename" / 14 个字符 "/usr/src/linux"), 故大小为 $\operatorname{len}(p)$; 三处实测输出 4, 15, 14 与之一致. $\blacksquare$

### 16.3 硬链接 vs 符号链接 (对比表)

| 维度 | 硬链接 (hard link) | 符号链接 (symbolic link) |
|---|---|---|
| 本质 | 目录里**新增一个名字**, 指向同一 inode | **新建一个文件** (类型 `l`), 内容是目标路径名 |
| inode | 与原文件**同一个** inode 号 | **自己的** inode, 类型不同 |
| inode 计数 | 使 `nlink` +1 | 不影响目标文件的 `nlink` |
| 能否指向目录 | **不能** (防环) | 能 (但可能造成遍历问题) |
| 能否跨文件系统 | **不能** (inode 号只在单个 FS 内唯一) | 能 (存的是路径名, 与 FS 无关) |
| 删除原文件后 | 仍可访问 (计数 >0) | **悬空 (dangling)** |
| 大小 | 与原文件相同 (同一 inode) | 目标路径名长度 |
| 权限位 | 与原文件相同 (同一 inode) | 恒为 `lrwxrwxrwx`, 被忽略 |
| 解析时机 | 无解析, 直接命中 inode | 每次访问都要**重新解析**路径 |
| 命令 | `ln target new` / Windows `CreateHardLink` | `ln -s target new` / Windows `mklink` 或快捷方式 |

**一个有用的推论**: 符号链接可以指向**另一个符号链接**, 形成链; 内核在解析时有**嵌套层数上限** (Linux 通常 40), 超过则返回 `ELOOP`. 硬链接不可能成环 (不能指向目录), 所以没有这个问题.

**`lstat` 与 `stat` 的差别**: `lstat("file2")` 返回**链接自身**的信息 (类型 `l`, size 4), `stat("file2")` 会**跟随**链接返回目标的信息. `ls -l` 用 `lstat` (所以能看到 `->`), 而 `ls -lL` 用 `stat` (显示目标属性).

---

## 17. §39.16 权限位与访问控制列表 (p.22–25)

进程抽象提供了两个核心虚拟化 (CPU 与内存), 使进程以为自己有私有 CPU/内存; 实际上 OS 在底下用各种技术在竞争实体间**安全地共享**有限物理资源.

文件系统也呈现磁盘的虚拟视图: 把一堆裸块变成好用的文件与目录. 但**显著不同**于 CPU/内存: 文件**常被不同用户与进程共享**, 并非 (总是) 私有. 因此文件系统通常有更全面的机制来支持**各种程度的共享**.

### 17.1 经典 UNIX 权限位

```
prompt> ls -l foo.txt
-rw-r--r--  1 remzi wheel  0 Aug 24 16:29 foo.txt
```

只看第一部分 `-rw-r--r--`:

- **首字符**是**文件类型**: `-` 普通文件 (此处即是), `d` 目录, `l` 符号链接, 等等. 它与权限 (基本) 无关, 暂忽略.
- 接下来**九个字符** (`rw-r--r--`) 才是**权限位 (permission bits)**, 对每个普通文件/目录/其他实体规定**谁能以何种方式访问**.

**权限分三组**:

1. **owner (拥有者)** 能做什么;
2. **group (同组用户)** 能做什么;
3. **anyone / other (其他人)** 能做什么.

**三种能力**: **读 (read)**, **写 (write)**, **执行 (execute)**.

上例: owner 可读可写 (`rw-`); 组 `wheel` 成员只可读 (`r--`); 其他所有人也只可读 (`r--`).

拥有者可用 `chmod` (**change file mode**) 改权限. 若要让**除拥有者外任何人都不能访问**:

```
prompt> chmod 600 foo.txt
```

这条命令为 owner 打开**可读位 (4)** 与**可写位 (2)** (二者 OR 起来得 6), 而把 group 与 other 的权限位分别设为 0 与 0, 于是权限变成 `rw-------`.

### 17.2 权限的编码 (公式 + 证明)

**公式 39.1 (权限位的八进制编码)**:
$$\boxed{\ m \;=\; 8^{2}\,(4r_o+2w_o+x_o)\;+\;8^{1}\,(4r_g+2w_g+x_g)\;+\;8^{0}\,(4r_u+2w_u+x_u)\ }$$
其中 $r,w,x\in\{0,1\}$ 分别表示该组 (owner / group / other) 的读, 写, 执行位.

**证明**: 九位权限在 `stat` 的 `st_mode` 中按「owner 三位, group 三位, other 三位」排列, 每组三位的权值从高到低为 $4,2,1$ (读, 写, 执行); 三位二进制数 $b_2b_1b_0$ 的值就是 $4b_2+2b_1+b_0$. 把三组分别放在八进制的三个数位上, 即得上式 (八进制每位恰对应三位二进制). $\blacksquare$

**常用值 (必背)**:

| 八进制 | 符号 | 含义 |
|---|---|---|
| 600 | `rw-------` | 仅 owner 读写 (上例 `chmod 600`) |
| 640 | `rw-r-----` | owner 读写, group 读 (stat 输出中的 `0640`) |
| 644 | `rw-r--r--` | owner 读写, 其他人读 (`foo.txt`) |
| 666 | `rw-rw-rw-` | 所有人读写 (少见, 危险) |
| 755 | `rwxr-xr-x` | 可执行程序/目录的常见值 |
| 777 | `rwxrwxrwx` | 所有人全权 (`mkdir("foo", 0777)` 的请求值) |

**注意 `chmod` 是八进制**: `chmod 600` 不是十进制的六百, 而是八进制的 $6\cdot8^2+0\cdot8+0=384$ (十进制). 这一点在考试里经常被用来设置陷阱.

### 17.3 执行位 (x) 的特殊之处

**对普通文件**: `x` 位决定**程序能否被运行**.

```
prompt> ./hello.csh
hello, from shell world.
```

若没设好执行位:

```
prompt> chmod 600 hello.csh
prompt> ./hello.csh
./hello.csh: Permission denied.
```

**对目录**: `x` 位的行为不同 — 它允许用户 (或组, 或所有人) **进入 (cd)** 该目录, 并与**可写位**配合来**在其中创建文件**.

**目录权限的精确语义 (常考)**:

| 位 | 对目录的含义 |
|---|---|
| `r` | 可以**列出**目录内容 (读目录数据块, 即 `ls`) |
| `w` | 可以在目录中**创建 / 删除 / 改名**表项 (改目录数据块) |
| `x` | 可以**穿越 (traverse)** 目录, 即路径解析时「进入」它, 访问其中的已知名字 |

**三个反直觉的推论**:

1. 只有 `r` 没有 `x`: 能 `ls` 看到名字, 但**不能** `stat` 或打开其中任何文件 (路径解析需要 `x`);
2. 只有 `x` 没有 `r`: 知道名字就能访问 (如 `cat dir/known.txt`), 但**不能** `ls` 列出有哪些名字;
3. 删除文件看的是**目录的 `w`**, 不是文件本身的权限 — 所以「文件只读」并不能阻止别人删它, 只要他对目录可写.

### 17.4 访问控制列表 (ACL)

除权限位外, 有些文件系统 (如分布式文件系统 **AFS**) 提供更精细的控制: 每个目录一份**访问控制列表 (access control list, ACL)**.

**定义 (ACL)**: 一种更通用, 更强大的表示「**谁能访问某资源**」的方式; 在文件系统中, 它让用户能列出一份非常具体的名单, 说明谁能/不能读某组文件 — 相对 owner/group/everyone 三档模型灵活得多.

实例 (某作者 AFS 账号里的私有目录):

```
prompt> fs listacl private
Access list for private is
Normal rights:
  system:administrators rlidwka
  remzi               rlidwka
```

含义: 系统管理员与用户 `remzi` 都能在该目录中 **l**ookup, **i**nsert, **d**elete, **a**dminister 文件, 以及 **r**ead, **w**rite, **l**ock 这些文件.

要允许别人 (此处是另一位作者) 访问:

```
prompt> fs setacl private/ andrea rl
```

(于是 andrea 获得 `r` 与 `l` 权限.)

**ASIDE: SUPERUSER FOR FILE SYSTEMS (文件系统的超级用户)** — 谁有权做文件系统的特权操作 (例如为省空间删除不活跃用户的文件)?

- **本地文件系统**: 通常有个 **superuser (即 root)**, 可无视权限访问**所有**文件.
- **分布式文件系统如 AFS** (有 ACL): 一个叫 `system:administrators` 的组, 其成员被信任做这些事.
- 两种情形下这些「被信任的用户」都是**固有安全风险**: 攻击者若能冒充这类用户, 就能访问系统里全部信息, 破坏隐私与保护保证.

### 17.5 ASIDE: TIP — BE WARY OF TOCTTOU (小心 TOCTTOU)

1974 年 McPhee 指出 [BD96]: 若在「有效性检查」与「与之对应的操作」之间存在时间间隔, 通过多任务, 检查所依赖的变量可在这段时间里被**故意改变**, 导致控制程序执行了**无效操作**. 今天称之为 **TOCTTOU (Time Of Check To Time Of Use)** 问题, 且至今仍会发生.

书中的例子: 一个以 **root** 运行 (因而有权限访问所有文件) 的邮件服务, 把来信追加到用户 inbox:

1. 调 `lstat()` 检查目标确实属于该用户的**普通文件**, 而不是指向别处的链接;
2. 检查通过后, 把新邮件写入该文件.

**问题**: 检查与更新之间的空隙. 攻击者 (收信人, 有权限访问自己的 inbox) 通过 `rename()` 把 inbox 换成指向敏感文件 (如 `/etc/passwd`) 的链接. 若这个切换恰在检查与访问之间发生, 服务就会把邮件内容写进敏感文件 — **权限提升 (privilege escalation)**: 攻击者由此能写 `/etc/passwd`, 添加 root 账户, 控制系统.

**时间线画出来**:

```
  服务 (root)                        攻击者 (普通用户)
  -----------                        -----------------
  lstat("inbox") -> 普通文件, OK
                                     rename("inbox", "inbox.bak")
                                     symlink("/etc/passwd", "inbox")
  open("inbox", O_APPEND)  ---------> 实际打开 /etc/passwd
  write(fd, mail)                    (邮件内容写进 /etc/passwd)
```

**缓解**: 没有简单完美的解法 [T+08]. 有用的做法:

- **减少需要 root 权限运行的服务**;
- `O_NOFOLLOW` 标志: 若目标是符号链接, 让 `open()` **失败**, 从而挡掉依赖符号链接的攻击;
- 更激进: 使用**事务型文件系统 (transactional file system)** [H+18] (部署很少);
- 常规 (但无力) 的建议: **写高权限代码时务必小心**.

**与本章 API 的联系**: 这正是 `lstat` 与 `stat` 必须分开的原因, 也是为什么 `openat` / `fstatat` 这类**以目录 fd 为基准**的接口被引入 — 它们把「检查的目录」与「操作的目录」绑定成同一个对象, 缩小 TOCTTOU 窗口.

---

## 18. §39.17 创建与挂载文件系统 (p.24–26)

最后: 如何把**许多底层文件系统**组装成**一棵完整目录树**? 分两步: 先**制造 (make)** 文件系统, 再**挂载 (mount)** 使其内容可访问.

### 18.1 `mkfs`

多数文件系统提供一个工具, 通常叫 **`mkfs`** (读作 "make fs"). 思路: 给它一个**设备** (如磁盘分区 `/dev/sda1`) 与一个**文件系统类型** (如 `ext3`), 它就在该分区上写出一个**空文件系统**, 从**根目录**开始.

> "And mkfs said, let there be a file system!"

**`mkfs` 具体写了什么** (与 Ch.40 的布局对接):

1. **超级块 (superblock)**: 魔数, 块数, inode 数, inode 表起始块等;
2. **位图 (bitmap)**: inode 位图与数据位图, 初始只有根目录占用的位是 1;
3. **inode 表**: 全部清零, 但**根目录的 inode (通常是 2)** 被初始化 (类型 = 目录, 数据块指向一个含 `.` 与 `..` 的块);
4. **根目录的数据块**: 写入 `.` (指向自己) 与 `..` (指向自己, 因为根没有父目录).

### 18.2 `mount`

创建后, 文件系统还需在**统一的文件系统树**里变得可访问. 这由 `mount` 程序完成 (它调用 `mount()` 系统调用做实际工作).

**定义 (挂载点, mount point)**: `mount` 取一个**已存在的目录**作为**目标挂载点**, 把新文件系统「**贴 (paste)**」到目录树的那个位置.

**例子**: 有一个未挂载的 ext3 文件系统在分区 `/dev/sda1` 上, 其内容是: 根目录含两个子目录 `a` 与 `b`, 各自含一个名为 `foo` 的文件. 想在挂载点 `/home/users` 挂上它:

```
prompt> mount -t ext3 /dev/sda1 /home/users
```

成功后, 看新文件系统根目录的内容:

```
prompt> ls /home/users/
a  b
```

于是:

- `/home/users/` 现在指**新挂载文件系统的根**;
- 可访问 `/home/users/a`, `/home/users/b`;
- 文件 `foo` 可通过 `/home/users/a/foo` 与 `/home/users/b/foo` 访问.

**这就是 mount 的美妙之处**: 不必有一堆分离的文件系统; mount 把所有文件系统**统一成一棵树**, 使命名统一方便.

**查看系统上挂了什么, 挂在哪** — 直接运行 `mount`:

```
/dev/sda1 on /            type ext3  (rw)
proc      on /proc        type proc  (rw)
sysfs     on /sys         type sysfs (rw)
/dev/sda5 on /tmp         type ext3  (rw)
/dev/sda7 on /var/vice/cache type ext3 (rw)
tmpfs     on /dev/shm     type tmpfs (rw)
AFS       on /afs         type afs   (rw)
```

这份「混乱的混合」说明: `ext3` (标准磁盘文件系统), `proc` (访问当前进程信息的文件系统), `tmpfs` (只放临时文件的文件系统), `AFS` (分布式文件系统) 等, 都被**粘到这一台机器的同一棵文件系统树**上.

**命题 39.10 (挂载点内容被遮蔽) (自拟)** — *mount-point shadowing*
**假设**: 目录 $D$ 原本非空; 在 $D$ 上挂载另一个文件系统 $F'$.
**结论**: 访问路径 `D/...` 得到的是 $F'$ 的内容; $D$ 原有内容**不可见** (被遮蔽), 直到卸载该挂载.
**证明思路**: 书中把 mount 描述为「取一个已存在的目录作为目标挂载点, 把新文件系统**贴**到树的那个位置」, 并且挂载后用 `ls /home/users/` 看到的是**新文件系统的根** (`a b`) 而非 $D$ 的原内容. 既然路径解析在这一点转到 $F'$ 的根 inode, 原目录的数据块不再被该路径引用, 故不可见. $\blacksquare$

**实践提醒**: 挂载点被遮蔽**不等于**内容被删除. 卸载后原内容仍在. 但若在**已挂载**的情况下往挂载点写文件, 写的是新文件系统; 卸载后才看到旧内容 — 这常造成「文件去哪了」的困惑.

**`umount` 与 `EBUSY`**: 卸载要求该文件系统上**没有**进程的工作目录或打开的文件, 否则返回 `EBUSY`. `lsof +f -- /mnt` 可以查出谁在占用.

---

## 19. §39.18 总结 + 关键术语 (p.26–27)

UNIX (乃至任何系统) 的文件系统接口看似简陋, 但要掌握有很多要理解; 最好的办法就是**大量使用**它, 并读 Stevens [SR05].

**ASIDE: KEY FILE SYSTEM TERMS (关键术语) — 原书逐条, 附中文解读**

- **文件 (file)**: 可创建/读/写/删除的字节数组; 有唯一的**低级名 (i-number)**.
  - 补充: 「唯一」是在**单个文件系统内**唯一, 不是全局.
- **目录 (directory)**: 一组**元组 (tuple)** 的集合, 每个元组含「人类可读名 + 它映射到的低级名」; 每个表项指向另一个目录或一个文件; 目录本身也有低级名; 总有 `.` (自己) 与 `..` (父) 两个特殊表项.
  - 补充: 目录是**特殊类型的文件**, 其数据块被解释成映射表; 应用不能直接 `write` 它.
- **目录树 / 目录层次 (directory tree / hierarchy)**: 从根开始把所有文件与目录组织成一棵大树.
- **访问文件**: 进程必须用系统调用 (通常 `open()`) 向 OS 请求权限; 获得许可后 OS 返回 **fd**, 之后按权限与意图用它读写.
- **fd**: 每进程私有; 指向 OFT 中的表项; 表项追踪访问的是哪个文件, **当前偏移**及其他信息.
- **`read`/`write` 隐式更新偏移**; 也可以用 `lseek()` 显式改, 从而**随机访问**文件不同部分.
- **强制写入持久介质**必须用 `fsync()` 或相关调用; 既要正确又要高性能很难 [P+14].
- **多个名字指向同一文件**: 用**硬链接**或**符号链接**, 各有优劣, 用前想清楚; **删除文件只是对它做最后一次 `unlink()`**.
- **共享控制**: 多数文件系统有启用/禁用共享的机制; 粗略形式是**权限位**, 更精细的是 **ACL**.

**一句话串起全章**: 「路径名 → 目录项 → i-number → inode → 数据块」是读; 「新建 inode + 目录项 + 计数 1」是建; 「摘目录项 + 计数减一, 归零才回收」是删; 「同一 inode 两个名字」是硬链接; 「新文件存路径名」是软链接.

---

## 20. 综合推演: fd, OFT 表项与 refcnt 的计数题 (讲义自拟, 对应考法)

> 这类题考的是「谁是每进程的, 谁是系统级的」. 只要肯画三层图, 一定能做对.

### 20.1 题面

某进程已正常启动 (fd 0/1/2 已占用), 当前目录下有文件 `a.txt` 与 `b.txt`. 依次执行:

```c
int fd1 = open("a.txt", O_RDONLY);   // (1)
int fd2 = open("a.txt", O_RDONLY);   // (2)
int fd3 = dup(fd1);                  // (3)
int pid = fork();                    // (4)
if (pid == 0) {                      // 子进程
    lseek(fd1, 100, SEEK_SET);       // (5)
    close(fd1);                      // (6)
    exit(0);
}
wait(NULL);                          // (7)
printf("%ld\n", lseek(fd2, 0, SEEK_CUR));  // (8)
```

### 20.2 逐步推演

| 步骤 | fd 表 (父) | OFT 表项 | refcnt | 说明 |
|---|---|---|---|---|
| 初态 | 0,1,2 占用 | – | – | 三个标准流 |
| (1) | 3 → T1 | T1 (off=0, inode a) | 1 | `open` 新建表项 |
| (2) | 4 → T2 | T2 (off=0, inode a) | 1 | 再 `open` 又一次打开, **新表项** |
| (3) | 5 → T1 | T1 | **2** | `dup` 复制 fd, 不复制表项 |
| (4) | 子进程复制 fd 表 | T1, T2 | T1: **3**, T2: **2** | `fork` 后子进程的 3,4,5 指向同样的表项 |
| (5) | – | T1 (off=100) | 3 | 子进程改的是**共享**表项 |
| (6) | 子进程 3 关闭 | T1 | **2** | 只减 refcnt; 父进程的 3,5 仍指向 T1 |
| (7) | 子进程退出, 其 4,5 也关 | T1, T2 | T1: **1**, T2: **1** | 子进程退出会关闭它所有 fd |
| (8) | – | T2 (off=0) | 1 | `lseek(fd2, 0, SEEK_CUR)` 返回 **0** |

**答案**: 第 (8) 行打印 **0**.

**为什么不是 100**: 因为 `fd2` 指向 **T2**, 而子进程改的是 **T1**. 这正是「`open` 两次 ⇒ 两个独立偏移」的直接后果. 若把 (2) 改成 `int fd2 = dup(fd1);`, 则 fd2 也指向 T1, 第 (8) 行会打印 100.

### 20.3 三个必问的追问

1. **何时 T1 被销毁?** 父进程关闭 3 与 5 (或退出) 之后, refcnt 归零, 表项被回收. 只要还有一个 fd 指着它, 它就在.
2. **`fork` 后子进程 `close(fd1)` 会不会影响父进程读?** 不会 — 父进程的 fd 3 仍指向 T1, refcnt 只从 3 减到 2. 但**偏移**的改动是共享的, 会互相影响.
3. **inode 什么时候释放?** 与 OFT 表项无关, 只看 **link count**: 目录项被 `unlink` 到 0 才释放. 即使 refcnt 还是 1 (有进程开着), 文件也可以已经「没有名字」— 此时数据仍可读写, 关闭最后一个 fd 才回收空间 (这就是 `tmpfile()` 的原理).

> **`tmpfile()` 的经典技巧**: 创建一个文件后立即 `unlink` 它, 于是它在目录树里没有名字 (`nlink = 0`), 但进程手里的 fd 让 refcnt = 1, 数据块不释放; 进程退出 (或关闭 fd) 时空间自动回收, 天然免去「忘记删临时文件」的问题.

---

## 21. 本章代码 / 结构体清单 (入口 · 返回 · 考点)

| 出处 | 名称 | 入口参数 | 返回值 / 输出 | 对应考点 |
|---|---|---|---|---|
| §39.3 | `open("foo", O_CREAT+O_WRONLY+O_TRUNC, S_IRUSR+S_IWUSR)` | 路径 + 标志 + 权限 | fd (≥0) 或 -1 | 创建文件; `O_TRUNC` 清空; 权限位 |
| aside | `creat("foo", mode)` | 路径 + 权限 | fd | 等价于 `open` 的 `O_CREAT+O_WRONLY+O_TRUNC` |
| §39.3 | xv6 `struct proc` | – | `ofile[NOFILE]` 数组 | fd 是**每进程**的数组下标 |
| §39.5 | `lseek(fd, offset, whence)` | fd, 偏移, `SEEK_SET/CUR/END` | 新偏移 (≥0) 或 -1 | 随机访问; **不做磁盘 seek** |
| §39.5 | xv6 `struct file` | – | `ref/readable/writable/ip/off` | 偏移在**表项**里, 不在 inode 里 |
| §39.5 | xv6 `ftable` | – | `lock + file[NFILE]` | 系统级打开文件表, 一把大锁 |
| Fig 39.2 | `fork-seek.c` | 无 (需 `file.txt`) | 打印 `child: offset 10` / `parent: offset 10` | `fork` 共享 OFT ⇒ 共享 offset |
| Fig 39.4 | `dup.c` | 无 (需 `README`) | fd, fd2 两个 fd | `dup` 共享 OFT; shell 重定向 |
| 补充 | `redirect.c` | 无 | 生成 `out.txt` | `dup2` 原子重定向 |
| §39.7 | `fsync(fd)` 序列 | fd | 0 成功 | 持久化保证; 还需 fsync 目录 |
| 补充 | `fsync_dir.c` | 无 | 生成 `foo` | 文件 + 目录都要 fsync |
| §39.8 | `tmp + fsync + rename` | 文件名 | 无 (成功则原子替换) | 原子文件更新 |
| §39.8 | `pstack.c` 片段 | `pop`/`push` 命令 | 打印弹出值 | `mmap` 把文件当内存 (持久内存) |
| 补充 | `pstack_full.c` | 同上 | 同上 | 可编译版持久栈 |
| §39.9 | `struct stat` (Fig 39.5) | – | 13 个字段 | inode 的内容清单 |
| 补充 | `stat_demo.c` | 一个路径 | 打印 inode/size/blocks/links | 作业 1 |
| §39.12 | `opendir/readdir/closedir` 程序 | `"."` | `DIR*` / `dirent*` / 0 | 目录 = (name, inode) 表 |
| §39.12 | `struct dirent` | – | `d_name/d_ino/d_off/d_reclen/d_type` | 目录项字段 |
| 补充 | `myls.c` | 目录 (默认 `.`) | 打印 inode + 名字 | 作业 2 |

**原书 p.29 的四个编程作业 (本章代码的练习方向)**:

1. **Stat**: 自己实现 `stat` 命令, 打印 size, blocks, link count 等; 观察目录的 link count 随表项数如何变化.
2. **List Files**: 实现 `ls`, 带 `-l` 时用 `stat` 打印 owner/group/permissions; 可接受一个目录参数.
3. **Tail**: 实现 `mytail -n file`; 要求高效 — 用 `lseek` 跳到接近末尾, 读一块, 再往回找够 $n$ 行, 最后正序打印.
4. **Recursive Search**: 从当前目录 (或给定目录) 递归打印整棵树; 类似 `find`.

---

## 22. 易错点与自测

### 22.1 易错点 (逐条给出「错在哪」)

1. 以为 `lseek` 会移动磁盘磁头. **不会**; 它只改内存里的 `off`. 磁盘 seek 是**后续** I/O 才可能发生的.
2. 以为 `fork` 后子进程有独立的文件偏移. **共享** (同一 OFT 表项), 所以 `parent: offset 10`.
3. 以为 `open` 两次共享偏移. **不共享** (两个 OFT 表项), 即使它们指向同一 inode.
4. 以为 `rm` = 删数据. 实际是 `unlink` **减 link count**, 归零才释放; 有硬链接 (或还有进程打开) 时数据仍在.
5. 以为符号链接有原文件的 inode. 它是**独立文件** (`l` 类型), 内容是**路径名字符串**, 大小 = 字符串长度.
6. 以为 `fsync(file)` 就够了. 新建文件还要 `fsync` **目录**, 否则崩溃后可能「文件内容在, 但名字不在」.
7. 把目录的 `x` 位当「执行」. 对目录它是「**进入/穿越 (cd)**」的权限; 没有 `x` 连 `stat` 其中的文件都不行.
8. 以为 `chmod 600` 是 6-0-0 十进制. 是**八进制**, 且每组三位是 `rwx` 的 $4/2/1$ 加权.
9. 以为目录的 `nlink` 就是「里面有几个文件」. 它是 **2 + 子目录数**; 普通文件才是「几个名字」.
10. 以为 `readdir` 返回的顺序稳定或按字母序. **不保证**; 要排序得自己 `qsort`.
11. 以为 `rename` 会保留旧文件的 inode. 它把**目录项**改指向新的 inode (跨文件系统时 `mv` 才会退化成「复制 + 删除」).
12. 以为符号链接的 `rwxrwxrwx` 表示「谁都能访问」. 那是**占位值**, 真正生效的是目标文件的权限.

### 22.2 自测 (先答再看括号)

1. 300 字节文件, 每次 `read` 100 字节, 第 4 次 `read` 返回? 偏移多少? (答: 0; 仍是 300)
2. `fork` 后父子的 fd 指向几个 OFT 表项? 偏移共享吗? (答: 1 个; 共享)
3. `ln a b` 之后 `stat a` 的 Links 是? `rm a` 之后? (答: 2; 1, 且 `b` 仍可读)
4. `ln -s alongerfilename file3` 中 `file3` 的大小? (答: 15 字节)
5. 空目录的 link count? 再加 3 个子目录? (答: 2; 5)
6. `chmod 640` 的符号形式? (答: `rw-r-----`)
7. 为什么删除文件的系统调用叫 `unlink`? (答: 因为删除只是摘掉一个「名字→inode」的链接并减计数)
8. 为什么 `rename` 对崩溃原子很重要? 举一个应用模式. (答: 编辑器 `tmp+fsync+rename` 原子替换)
9. 只 `fsync` 文件不 `fsync` 目录, 崩溃后可能出现什么状态? (答: 文件内容已在盘上, 但目录里没有这个名字 — 文件「失联」)
10. 目录只有 `r` 没有 `x`, 能 `ls` 吗? 能 `cat dir/f` 吗? (答: 能列出名字; 不能访问其中任何文件)
11. 符号链接的 `stat` 与 `lstat` 有何不同? (答: `stat` 跟随到目标, `lstat` 返回链接自身)
12. 为什么 `dup2` 比 `close(1); open(...)` 更可靠? (答: 前者一步原子完成, 且能指定目标下标, 不依赖「最小空闲」的时序)

### 22.3 与 Ch.40 的接口

本章所有「几次 I/O」「inode 里有什么」「位图怎么用」的问题都留给 Ch.40. 具体地:

| 本章概念 | Ch.40 对应 |
|---|---|
| i-number | 由 i-number 算 inode 的扇区号 (§40.3) |
| inode 存元数据 | ext2 inode 字段表 (Fig 40.1) |
| 目录 = (name, i-number) 表 | `(inum, reclen, strlen, name)` 布局 (§40.4) |
| link count | inode 的 `links count` 字段 |
| 挂载 / 超级块 | 块 0 的 superblock (§40.2) |
| 空闲空间 | inode bitmap + data bitmap (§40.5) |
| 一次 `open` 走多少路 | 路径遍历的 I/O 计数 (§40.6) |
| 一次 `write` 的代价 | 分配型写 = 5 次 I/O (§40.6) |

---

## 23. 术语对照 (中英, 按出现顺序)

| 中文 | English | 一句话 |
|---|---|---|
| 持久存储 | persistent storage | 断电不丢数据的设备 |
| 文件 | file | 线性字节数组 + 低级名 |
| 低级名 / i-number | low-level name / inode number | 文件系统内部用的数字名字 |
| 目录 | directory | (名字, 低级名) 对的列表 |
| 目录树 / 目录层次 | directory tree / hierarchy | 从根 `/` 展开的树 |
| 绝对路径名 | absolute pathname | 从 `/` 写起的完整路径 |
| 相对路径名 | relative pathname | 相对工作目录的路径 |
| 工作目录 | working directory | 进程当前所在目录 |
| 文件描述符 | file descriptor (fd) | 每进程私有的整数句柄 |
| 能力句柄 | capability | 不透明 / 授予权限的句柄 |
| 打开文件表 | open file table (OFT) | 系统级表项数组 |
| 当前偏移 | current offset | 下次读写的起点 |
| 引用计数 | reference count | 多少 fd 指向该表项 |
| 链接计数 | link count | 多少目录项指向该 inode |
| 脏数据 | dirty data | 已改未写回的缓存数据 |
| 原子 (对崩溃) | atomic (w.r.t. crashes) | 崩溃后只呈现前后两态之一 |
| 元数据 | metadata | 关于文件的数据 |
| 硬链接 | hard link | 同一 inode 的另一个名字 |
| 符号链接 / 软链接 | symbolic link / soft link | 内容是目标路径名的独立文件 |
| 悬空引用 | dangling reference | 链接指向不存在的路径 |
| 权限位 | permission bits | 9 位 rwx, 三组 |
| 访问控制列表 | access control list (ACL) | 逐用户/组的精细授权 |
| 超级用户 | superuser (root) | 可无视权限的用户 |
| 挂载 | mount | 把文件系统贴到目录树上 |
| 挂载点 | mount point | 被贴上的那个目录 |
| 时间检查与使用 | TOCTTOU | 检查与使用之间的竞态 |

---

## 24. 附: 本章速查卡 (考前 3 分钟)

```
open 创建: O_CREAT | O_WRONLY | O_TRUNC + mode
fd 分配  : 最小空闲下标; 首次 3 (0/1/2 已占)
offset   : 在 OFT 表项 (struct file.off), 不在 inode
read 语义: r = max(0, min(n, S-o)); 偏移 += r; o>=S 返回 0
lseek    : 只改内存 off, 0 次磁盘 I/O
fork     : 复制 fd 表, 共享表项 => 共享 off, refcnt+1
dup      : 新 fd 指向同一表项 => 共享 off, refcnt+1
open x2  : 两个表项 => off 独立
fsync    : 强制脏数据落盘; 新建文件还要 fsync 目录
rename   : 对崩溃原子; 模式 = tmp + fsync + close + rename
stat     : st_ino/st_size/st_nlink/st_blocks/st_atime,mtime,ctime
unlink   : 摘目录项 + nlink--; nlink==0 才释放
mkdir    : 空目录含 . 与 ..; 目录 nlink = 2 + 子目录数
readdir  : opendir/readdir/closedir; struct dirent {d_ino,d_name}
rmdir    : 要求目录为空
硬链接   : link(); 同 inode; 不能指目录/跨 FS; 删名不删数据
符号链接 : ln -s; 独立文件 (l); size = 路径名长度; 可悬空
权限     : 9 位 = owner/group/other × rwx(4/2/1), 八进制
目录 x   : 穿越; 目录 w: 建/删表项; 目录 r: 列出名字
mount    : mkfs 造空 FS; mount 贴到挂载点; 原内容被遮蔽
```

**最后一句话**: 本章的所有「奇怪」之处 — `unlink` 的名字, `lseek` 不 seek, `dup` 不复制, `fork` 共享偏移 — 都源于同一个设计: **名字 (目录项) 与对象 (inode) 分离, 打开 (OFT 表项) 与对象再分离**. 把这三层分清, 本章就没有需要背的东西了.
