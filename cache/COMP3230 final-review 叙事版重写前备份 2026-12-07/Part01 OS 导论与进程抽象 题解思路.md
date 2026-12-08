# Part01 OS 导论与进程抽象 题解思路

> 生成: final-review skill | 课程: COMP3230 | 单元: Part01 | 源: `tut/Tut01 warmup 讲义.md`, `tut/Tut02 processes 讲义.md`, `assignment/PS01 problem set 1 解答.md`, `final-review/PP02 2023-12-13 Final 中文解析.md` Q1(e), `test&quiz/Final02 2021-12-15 解析.md` Q1(1), `lab/Mini-lab/Lab01–Lab03 题目理解.md`, `Lec/Lec02 c programming 讲义.md` §12.3
> 最后更新: 2026-12-07
> 覆盖: 技巧 / 题型 A1–A6 (每个配一道完整例题) + 证明 P1–P2; 附录 A 逐题登记 Tut01 / Tut02 / PS01 Q1–Q3 / Lab01–03 / PP02 Q1(e) / PP01 Q1(1); 附录 B 技巧覆盖表; 附录 C 与知识点的 D/T 映射

**编号约定**: `A{k}` = 一个可迁移技巧 / 题型, 每条 = 识别信号 + 技巧要点 + 做法 + **一道完整例题** + 为什么 + 变体 + 易错 + 评分点 + 关联; `P{k}` = 证明 archetype. 同一技巧只写一次, 同型题全部进「变体」, 不重复解答. 知识点编号沿用 [Part01 知识点](<Part01 OS 导论与进程抽象 知识点.md>) 的 `D1`–`D35` / `T1`–`T15`.

## 0. 使用方法

- 先看 `A{k}` 的「识别信号」, 自己在 10 秒内说出「先做什么」; 说不出来再读「技巧要点 / 做法」.
- 然后**盖住解析**做「完整例题」; 做完对照「为什么用这个技巧」与「易错」 — 那两处通常就是评分点.
- 「变体」只扫题号与一句话差异, 不重复动手; 认不出差异时再回看对应 `A`.
- 证明题看 `P{k}`; 判断 / 填空 / 读代码 / 短简答看 `A{k}`.
- 本 Part 在 2026 卷面上的落点: Q1 T/F 直接考 `A4` / `A6` / `P2` 的判据; 读代码题 (`fork` / `exec` / 信号) 用 `A1`–`A4`; 错误处理短简答用 `A5`. 30 秒决策表在 §3.
- **两小时路线**: 40 min 做 `A1` + `A6` 的例题 (同一类「fork 语义」的两面) → 30 min 做 `A2` (清单题, 背三层) → 30 min 做 `A3` + `P2` (同一套判据) → 20 min 扫 `A4` 的四问 + `EINTR` → 20 min 做 `A5` 的 `write()` 例子. 证明 `P1` 放在 `A1` 之后立刻做, 因为二者共用「每个进程各执行一次」这句话.

### 0.1 三类题型的答题骨架 (开考先写框架, 再填内容)

**骨架 ① 读代码 / 数输出 (`A1`, `A6`)**

```text
1. 标出 fork 之前的值 (A) 与 fork 的条数
2. 画进程树: 每条 fork 让「会走到它」的进程各分裂一次
3. 标 if 条件: 只有条件为真的分支才进入
4. 对每个 printf 数「有多少进程走到这条语句」
5. 收尾: 顺序不确定; 若问关系式, 消去 A 得 u - x = Δp - Δc
```

**骨架 ② 时间线 / 切换计数 (`A3`, `P2`)**

```text
1. 画双轨: 横轴事件, 纵轴「进程」与「特权级」
2. 每个事件问三句: 谁在跑? user 还是 kernel? 换没换 current 进程?
3. 换进程 → context switch (内含两次 mode switch); 只改特权级 → mode switch
4. 被换下的进程补状态: 阻塞 → blocked, 被抢占 → ready
5. 追问「数据就绪 / 继续跑当前进程」时, 把对应 context switch 划掉
```

**骨架 ③ 错误路径 (`A5`)**

```text
1. 列步骤: 每步「获得什么资源 / 可能返回什么错误码」
2. 列半完成集合: 失败于第 k 步时, 已完成的恰是 r1..r(k-1)
3. 逆序撤销: 标签名 = 它首先释放什么; 失败于 k 就 goto 第 k-1 个标签
4. 上报: return ret (绝不 return 0)
5. 追加一问: 这个对象别人还看得见吗? (已发布 → refcount / 宽限期 / 先 cancel)
```

**骨架 ④ T/F 判断 (Q1, 15%)**

```text
1. 找出题干里的「绝对词」: always / never / must / only / immediately
   —— 出现即高度可疑 (调度里几乎没有「一定」, 只有「阻塞系统调用 / 进程 exit 必然换人」这两条)
2. 把题干拆成「机制断言」与「策略断言」: 机制可以绝对, 策略几乎不能
3. 对每个候选反驳构造一个两行反例 (哪个进程 / 什么状态 / 交错是什么)
4. 先写 T/F, 再写一句理由 —— 缺理由按 0 分处理 (PP02 阅卷口径)
5. 常见绝对句清单: 「I/O 完成就 running」「exec 会新建进程」「mask = ignore」
   「SIGKILL 可捕获」「blocked 可直接 running」「syscall 必然换进程」
```

## 1. 技巧与题型 (每个技巧一道完整例题)

### A1. `fork` 计数与输出分析 (fork counting and output analysis)

- **识别信号**: 题面给一小段含 `fork()` 与 `printf` 的代码, 问「打印几个 `X` / 几个 `Y` / 一共几个进程」; 或问「$n$ 次 `fork` 之后有几个进程」; 或问「输出有几种可能的行序」.
- **技巧要点**: **不要套公式, 数「有多少进程会执行到这条语句」**. 进程数只在 `fork` 那一行翻倍, 且只对**会走到这一行**的进程翻倍; `printf` 的次数 = 走到它的进程数; 顺序一律写「不确定」.
- **做法**:
  1. 从 1 个进程开始画**进程树**; 每遇到一条 `fork`, 让「此刻还会走到它」的每个进程各分裂成父 / 子两支.
  2. 在每条 `if` 边上标条件 (`pid == 0` / `c == 100` / `rc < 0`), 只有**条件为真**的那一支才进入分支体.
  3. 对每个 `printf` / 语句, 数「有多少个进程的路径经过它」 ⇒ 这就是打印次数.
  4. 途中出现 `exec*` 时, 记住成功会让该进程的**后续语句消失** (`D21` / `T8`); 出现 `exit` 则该进程在此终止.
  5. 收尾补一句: 「各进程的先后顺序由调度器决定, 题目只保证次数」.
- **完整例题** (`Tut02 §2.3–2.4` 题组 (a)(b)(c), 同一考点下的三个小问):

  - **题目** (原文):

    ```c
    /* (a) */
    int c = 100;
    fork();
    if (c == 100) printf("X");

    /* (b) */
    pid_t pid = fork();
    if (pid == 0) printf("X");
    printf("Y");

    /* (c) 连续三次无退出的 fork() 之后, 共几个进程? */
    ```

  - **中文翻译**: ① (a): 全局 `c` 初值 100, 调用一次 `fork()`, 若 `c == 100` 就打印 `X`; 会打印几个 `X`? ② (b): `fork()` 后若 `pid == 0` 打印 `X`, 然后无条件打印 `Y`; 会打印几个 `X`、几个 `Y`? ③ (c) 连续三次「每条路径都继续、无人退出」的 `fork()` 之后共有几个进程?
  - **解析**:
    - **(a)**: ① `fork` 前 1 个进程; `fork` 后 2 个 (父 + 子), 二者都从 `fork` 的**返回处**继续 (`D19`) ⇒ 都走到 `if`. ② `c` 是**全局变量**, 位于 **data 段**; `fork` 复制地址空间 ⇒ 两进程各有自己的 `c`, **值都是 100** (`T5`). ③ 条件 `c == 100` 在两边**都为真** ⇒ 各打印一个 `X` ⇒ 共 $\boxed{2\ \text{个 } X}$, 进程总数 2. ④ 陷阱: 变量名叫 `pid` 但条件里判的是 `c`; 即便判 `pid`, 这段代码里也根本没有 `pid` 变量. 若把条件改成 `if (pid == 0)`, 则只有子进入 ⇒ 1 个 `X`.
    - **(b)**: ① 1 次 `fork` ⇒ 2 个进程. ② `pid == 0` 只在**子进程**成立 ⇒ 只有子打印 `X` ⇒ $\boxed{1\ \text{个 } X}$. ③ `printf("Y")` 在 `if` **之外**, 父子都执行 ⇒ $\boxed{2\ \text{个 } Y}$. ④ 次序: `X` 必在**子进程的** `Y` 之前 (同一进程内顺序), 但父的 `Y` 可能在 `X` 前、后或与之交错; 题目只问个数.
    - **(c) 三次 `fork`**: 第 1 次 1→2, 第 2 次每个进程各分一次 2→4, 第 3 次 4→8 ⇒ $\boxed{2^3 = 8}$ 个进程 (归纳证明见 §2 `P1`, 结论见 `T4`). 若每个进程都打印一个标记, 标记打印 8 次.
    - **为什么两问答案不同**: 两题的 `fork` 次数一样, 差别只在「谁能进入分支」. Q1 的条件与 `fork` 无关 (`c`), 故**两支都进**; Q2 的条件正是 `fork` 的返回值, 故**只有一支进**. 这就是「数语句」而不是「数 `fork`」的意义.
- **为什么用这个技巧**: `fork` 一次调用、两个进程各自返回 (`D19`), 于是「代码被执行几遍」完全由**哪些进程走到这一行**决定; `if` 是唯一能削减执行者的结构 (除 `exit` / `exec` 外). 画树 + 数语句把问题变成纯计数, 不依赖直觉.
- **变体**:
  - `OSTEP Ch.5 自测 11` (第三次 `fork` 写在 `if (rc == 0)` 内, `rc` 来自第二次): 前两次后 4 个进程, 其中第二次得 0 的 2 个再各分一次 ⇒ $4+2=6$ 个 (`T4` 推论).
  - `Lec04 p.22` (Q3 加 `execvp`): 子打印 `X` 后 `execvp("ls", …)`, 父打印 `Y` ⇒ 1X + 1Y; 若 `exec` **失败**则子继续走到 `Y` ⇒ 1X + 2Y (`A2` 有同源分析).
  - `Tut02 §2.4 Q1` 若把 `c == 100` 换成 `pid == 0`: 从 2X 变 1X — 只改条件就换答案, 是 T/F 的常见改写.
  - `Lec04 p.20` 的原题选项 (A. 0 / B. 1 / C. 2 / D. 3): 答 C; 干扰项 D 专收「父子都执行又各自分裂」的错算.
  - `PA1` / `Lab03`: 子在 `exec` 前打印一次, 父 `wait` 后打印一次 ⇒ 各 1 次; 不要给 `exec` 之后的语句计数.
  - 若问「有几种可能的行序」: `1X + 2Y` 时 `X` 必在**子进程的** `Y` 之前, 故不同的可见行序有 3 种 (`X Y Y` / `Y X Y` / `Y Y X`); `2X` 这类同字输出只有 1 种可见行序.
- **易错**: ① 无脑 $2^{\#\text{fork}}$ — 有 `if` 过滤时不成立; ② 忘了 `fork` 之后父子**都**继续执行同一段代码, 以为只有子跑; ③ 把「打印几次」与「几个进程」混为一谈 (进程数含不打印的); ④ 给出确定的行序; ⑤ 忽略 `exec` 成功会让该进程的后续语句消失.
- **口径提醒**: 题目问「几个进程」时**包含**已经不打印 / 已 `exec` 的进程; 问「打印几次」时只数执行到该语句的. 两者常被混为一问, 答题时分两行写清.
- **评分点**: 「一次 `fork` 两个进程各自返回」+「`if` 只让一支进入」两句在, 就给满; 只写数字不写理由通常减半.
- **关联**: `Part01 §1 D19, D21` + `§2 T4, T5, T8`.

### A2. `fork` / `exec` / `wait` 的状态、共享与不同 (state, sharing, and what survives `exec`)

- **识别信号**: 「`fork` 之后、`exec` 之前, 哪些东西父子共享、哪些各自独立」「`execve` 之后哪些被替换、哪些保留」「父进程不 `wait` 会留下什么」.
- **技巧要点**: 把属性分**三层**再答 —— **身份层** (PID, PPID, 凭证), **内存层** (地址空间内容, 映像, 栈堆), **内核对象层** (fd 表, 信号处置 / pending, 统计). 每层问两句: 「`fork` 是复制还是共享?」「`exec` 是替换还是保留?」 共享的判据是「两边指向**同一个内核对象**」.
- **做法**:
  1. 锚定时间点: 「`fork` 返回后 / `exec` 成功前」是一个**窗口**, 题目问的通常是这期间.
  2. 逐层过表 (见下), 每答一条写一个**判据**, 不只写结论.
  3. 对 `exec` 单独问「换映像」: 替换 = 代码 / 数据 / 堆 / 栈 / PC / SP / `argv`; 保留 = PID / PPID / 打开的 fd (除非 `FD_CLOEXEC`) / 凭证 / 信号 mask / `ignore` 设置; 重置 = 自定义 handler.
  4. 收尾补「父不 `wait` ⇒ zombie (`Z`)」, 因为题目常把它放在同一题的第 (c) 小问.

| 层 | 属性 | `fork` 之后 | `exec` 之后 |
|---|---|---|---|
| 身份 | PID / PPID | 不同 (子 PPID = 父 PID) | **保留** |
| 身份 | 凭证 uid/gid | 继承 | 保留 (除非 setuid) |
| 内存 | 代码 / 数据 / 堆 / 栈 | 内容相同, **COW 副本** | **全部替换** |
| 内存 | PC / SP / 寄存器 | 复制 (父子同处 `fork` 返回点) | **重置**为新入口 / 新栈顶 |
| 内核对象 | fd 表 | 数组副本, **表项指向同一 open file description** (共享偏移) | **保留** (除非 close-on-exec) |
| 内核对象 | 信号处置 | 继承 | 自定义 handler **重置为 default**; `ignore` 保留 |
| 内核对象 | pending 信号 | **清空** (不继承) | 保留 |
| 内核对象 | 信号 mask | 继承 | **保留** |
| 记账 | CPU 时间 / 用量 | 各自累计 | 保留 (仍是同一进程) |

- **完整例题** (`PS01 Q3 (a)(b)(c)`):

  - **题目** (原文, 题面转述): Shell 进程 `S` 执行 `fork()` 造出子进程 `C`; `C` 调用 `execve("/bin/echo", …)`; `S` 调用 `waitpid` 等 `C`; `echo` 正常退出, 退出码 0. **(a)** 在 `fork` 之后、`execve` 之前, 列出 **2 个父子共享**与 **3 个不同**的属性. **(b)** `execve` 之后, 列出 **≥3 个被替换**与 **≥2 个保留**的属性. **(c)** 若 `S` 从不调用 `waitpid`, 有什么**可见产物**?
  - **中文翻译**: 同上 (PS01 要求英文作答; 每个小问下方给可抄句式).
  - **解析**:
    - **(a) 共享 (任答 2 个)**:
      ① **fd 表的逻辑视图** — 子进程的 fd 数组是副本, 但每一项指向**同一个 open file description**, 所以**文件偏移共享** (`D19` 边界). 判据: 父读 10 字节后, 子再读会从第 11 字节开始.
      ② **内存内容初始相同** — 物理页经 **COW** 先共享只读 (`D20`), 首次写入才复制. 判据: 不写则物理页相同, 写则分离.
      ③ 当前工作目录与 `umask`; ④ **信号处置** (handler 设置); ⑤ **凭证** (UID/GID); ⑥ 环境变量初值.
      - **反面**: 「地址空间」在 `fork` 瞬间内容相同, 但它是**副本**而非共享 — 判据是「写一个, 另一个是否看见」. 答 *address space is shared* 会被扣分; 正确说法是 *identical contents, private copies (COW)*.
    - **(a) 不同 (任答 3 个)**:
      ① **PID** (且子的 PPID = `S`); ② **`fork` 的返回值** (父得子 PID, 子得 0); ③ **地址空间写后物理分离**, 寄存器 / PC / 栈指针各自演化; ④ **进程状态 / 调度实体**独立; ⑤ **pending 信号集** (子为空) 及其他 per-process 内核状态; ⑥ 资源用量统计各自累计.
    - **(b) 被替换 (任答 3 个)**: ① 程序映像 / text (换成 `/bin/echo`); ② data / BSS / heap; ③ 用户栈内容与布局; ④ 入口点 / PC 与用户寄存器上下文 (从新程序 `_start` 开始); ⑤ 原有用户映射 (换成新映射); ⑥ 原 `argv` / `env` 被 `execve` 的参数取代.
    - **(b) 保留 (任答 2 个)**: ① **PID** (同一进程身份); ② **PPID** (父仍是 `S`); ③ 默认打开的 **fd** (除非 close-on-exec); ④ 凭证 (除非 setuid 二进制改有效 ID); ⑤ 控制终端 / 会话 / 进程组; ⑥ 信号 **mask**.
    - **(c)**: **僵尸进程 (zombie)**. `C` 已终止, 但退出状态留在 PCB / 进程表里, 直到父进程 `wait*` 收尸 (`D23` / `T7`); `ps` 的 STAT 列显示 `Z`. 它不是 blocked — 已不会再被调度; 它也不是 orphan (父还活着).
    - **英文作答句式 (可直接抄)**: *(a)* "After `fork`, the child shares the open-file-description table view (hence the file offset), the COW memory image, the current working directory and the signal dispositions; it differs in its PID, in the value returned by `fork`, and in its private address-space copies, registers and pending-signal set. *(b)* `execve` replaces the program image, the data/BSS/heap, the user stack, the entry point and the argument vector, while the PID, the PPID, the open file descriptors and the credentials are preserved. *(c)* A zombie: the child has terminated but its exit status stays in the process table until the parent reaps it, shown as state `Z` by `ps`."
- **为什么用这个技巧**: `fork` 的语义是「复制到足以独立运行」, `exec` 的语义是「换映像但不换身份」(`D19` / `D21`); 三层拆分正好对应这两句的边界 — 身份不复制、内存复制、内核对象有的共享有的复制. 按层回答就不会出现「地址空间共享」这种半对半错的句子.
- **变体**:
  - `Tut02 §2.2` (复制了什么 / 什么不同): 同一清单的口头版; 补「孤儿 `getppid()` 常为 1」.
  - `Lab03` (`fork` + `execl` + `wait`): 只问「子得 0 / 父得子 PID」「`exec` 成功后其后代码不执行」「`pstree -sp` 看到 `bash → lab3 → sleep`」— (a)(b) 的最简应用.
  - `OSTEP Ch.5 §5.4` (重定向): 用「fd 跨 `exec` 保留 + `open` 取最小空闲 fd」解释 `>` 如何生效 — (b) 的逆向应用 (既然保留, 就能在 `exec` 前改好).
  - `PS01 Q3(a)` 若问「3 个共享 + 2 个不同」: 同一清单换个数; 注意「信号 mask」在 `fork` 后算**共享**, 别错列为不同.
  - `Lec04 p.19` 的两个附带考点: ① `CreateProcess` 一步完成「造进程 + 装程序」, 等价于 `fork + exec`, 但它没有「窗口」可改环境, 重定向只能靠参数; ② 「为什么子进程拿 0」— PID 从 1 起, 0 不可能是合法 PID, 故可作哨兵, 而父需要子 PID 去 `wait` / `kill`, 于是把有用的值给父. 后者常作为 (a) 的追问.
- **易错**: ① 说「地址空间共享」— 应是 COW 副本; ② 说「fd 各自独立」— fd **数组**是副本, **表项**指向同一打开文件, 偏移共享; ③ 漏掉「pending 信号不继承」; ④ 以为 `exec` 会重置信号 mask (错: mask 与 `ignore` 保留, 只有自定义 handler 复位); ⑤ 把 zombie 说成 blocked, 或说「`ps` 看不到」; ⑥ 只写结论不写判据, 简答题被扣理由分.
- **追问 (常与 (c) 连着问)**: 「若子进程 `execve` **失败**会怎样」— `execve` 返回 `-1`, 映像未换, 子进程**继续执行** `execve` 之后的代码 (通常是 `perror` + `exit(1)`); 若代码没写这两行, 子进程会跑完父进程剩下的逻辑, 父进程看到「正常退出」而命令根本没执行 — 这是 shell 实现的经典 bug (`T8`).
- **评分点**: (a) 共享与不同各写满个数, 且至少一条带判据; (b) 替换与保留各写满; (c) 写出 zombie 且给 `Z` / 未 `wait` 的解释.
- **关联**: `Part01 §1 D19, D20, D21, D22, D23` + `§2 T5, T7, T8`.

### A3. mode switch / context switch 时间线 (switch accounting)

- **识别信号**: 题面给一段「进程 P 调 `read()` → 阻塞 → 换到 Q → 设备中断 → 换回 P」的流程, 要求**填空**: 每一步「在哪个进程 / 什么特权级」或「这是 mode 还是 context switch」; 或问「这一步是否**必然**发生 context switch」.
- **技巧要点**: 两个判据一次问清 —— **换没换 `current` 进程** (决定 context vs mode) + **谁在跑 / 什么特权级** (决定填哪一栏). 进入内核 ≠ 换进程 (`T2`); 唤醒 ≠ 抢占 (`T6`); 每次 context switch **内含**两次 mode switch.
- **做法**:
  1. 画**双轨时间线**: 横轴事件, 纵向两栏「进程」与「特权级」.
  2. 每个箭头只问三件事: 事件是什么 (syscall / 中断 / 调度决定) → 哪个进程在跑 → 什么态 (user / kernel).
  3. 判切换类型: 换了进程 $\Rightarrow$ **context switch**; 没换进程而只改特权级 $\Rightarrow$ **mode switch**.
  4. 每次 context switch 顺手标被换下进程的**新状态** (blocked / ready).
  5. 追问「数据已就绪」「调度器选择继续跑当前进程」时, 把对应的 context switch **划掉**, 并说明 P 停在 ready.
- **完整例题** (`PS01 Q2 (a) 13 空时间线`, 题面转述):

  - **题目** (按 PS01 Q2(a) 的空位顺序 1–13): 进程 P 调用 `read()` 读设备; 此时**无数据**, P 阻塞; 调度器换到进程 Q; Q 在用户态运行时**设备中断**到达; 中断处理程序把 P 唤醒, 调度器决定**立即**换回 P; P 完成 `sys_read` 后返回用户态. 每空填「哪个进程 + 什么特权级」, 或填「mode switch / context switch」.
  - **中文翻译**: 同上. 关键约定: 阻塞 `read` 无数据 ⇒ P 阻塞并调度 Q; 设备中断唤醒 P 后调度器**立即**调度回 P.
  - **解析** (逐空, 不跳步):

| # | 空位问什么 | 答案 | 理由 |
|---|---|---|---|
| 1 | syscall 之前的进程 / 特权级 | **P, user** | 用户程序调 `read()`, 尚在用户态 |
| 2 | 第一次切换的类型 | **mode switch** | 进内核但不换进程 |
| 3 | 执行 `sys_read` 时 | **P, kernel** | 同一进程在特权态跑内核代码 |
| 4 | 无数据阻塞后的切换 | **context switch** | P 已 blocked, `current` 必须改变 |
| 5 | return-from-trap 之前 | **Q, kernel** | 换到 Q 后先在核内准备返回 |
| 6 | 该次切换的类型 | **mode switch** | 内核 → 用户, 仍是 Q |
| 7 | 设备中断之前 | **Q, user** | Q 在用户态运行时被中断 |
| 8 | 该次切换的类型 | **mode switch** | Q 进内核, 未换进程 |
| 9 | 执行中断处理程序时 | **Q, kernel** | 同一进程处理中断 |
| 10 | 唤醒 P 并决定换回后的切换 | **context switch** | `current` 从 Q 改为 P |
| 11 | 恢复原 `sys_read` 时 | **P, kernel** | P 在内核继续未完成的调用 |
| 12 | return-from-syscall 的切换 | **mode switch** | 内核 → 用户, 仍是 P |
| 13 | 回到 `read()` 包装函数时 | **P, user** | 用户态继续, 返回值为字节数 |

    - **时间线 (写进答卷最稳)**:

```text
P user --[mode]--> P kernel (sys_read; 无数据 → blocked)
      --[context]--> Q kernel --[mode]--> Q user
      --[mode (中断)]--> Q kernel (handler: 唤醒 P; 调度 P)
      --[context]--> P kernel (resume sys_read) --[mode]--> P user
```

    - **计数**: 全程 **4 次 mode switch** (进 P 核 / 出 Q 用户 / 进 Q 核 / 出 P 用户) + **2 次 context switch** (P→Q, Q→P). 校验: 两个 context switch 都发生在内核里, 它们与四次「进核 / 出核」的模式切换**交替**出现, 不重叠计数 — 若把每次 context 也算成两次 mode, 就会得到 8 次的错值.
    - **状态栏**: P 在段 4 后为 **blocked**; 段 10 后回到 **running**; Q 在段 10 后为 **ready** (被抢占, 未阻塞).
    - **一句话解释为什么第 2 空不是 context switch**: 内核在这里只是**替 P** 读设备; `current` 仍指 P, 页表未换, 只换了栈与特权级 (`D8`).
- **口径提醒**: 「填特权级」时不要写「内核态/用户态」之外的第三种 (如「中断态」); 「填进程」时若此刻在跑内核代码, 仍要写**调用它的那个进程** (内核不是进程). 这两点是此类题最常见的表述扣分.
- **为什么用这个技巧**: 时间线题的所有空都能由两个判据推出, 而这两个判据正是 `T2` 与 `T6` 的结论; 一旦按「事件 → 进程 → 特权级 → 切换类型」的固定顺序填, 就不会把「进内核」误当「换进程」.
- **变体**:
  - `PS01 Q2(b1)` (数据**已就绪**): P 不进 blocked ⇒ 只有 2 次 mode switch, **0 次 context switch**; Q 虽为 ready 也不构成抢占.
  - `PS01 Q2(b2)` (中断唤醒 P, 但调度器**继续跑 Q**): 中断仍要 mode switch 进 handler; 无换到 P 的 context switch; 出核再一次 mode switch; **P 的状态是 ready**.
  - `PP01 2021 Q1(1)` (多选: 抢占 / 非抢占下**必然**换进程的动作): 只有**阻塞系统调用**与**进程 `exit`** 必然 (A, C); 时钟中断 (时间片未到则继续跑它)、磁盘中断 (只把别人标 ready)、进内核本身都不必然.
  - `Tut01 §1.8 自测 1` (一次成功的 `read()` 一定 context switch 吗): 不一定 — 数据在页缓存里就直接返回, 只有阻塞等待才换人.
  - `Tut01 §1.7` (interrupt vs signal): 键盘中断 → 内核 → 向前台进程组递送 `SIGINT`; 这是「硬件层 → 进程通知层」的两级, 与 mode/context 是两个维度.
  - `PS01 Q1(a)` (mode switch 为何也有 cache miss): 不换进程但换**工作集** (内核代码/数据挤掉用户工作集); `cross-ref Part02`.
- **易错**: ① 把「进内核」写成 context switch; ② 把「设备中断唤醒 P」当成「P 立刻 running」(唤醒只到 ready, 是否换人是策略); ③ 漏掉 `return-from-trap` 那一次 mode switch (每次进出内核各一次, 成对出现); ④ 把 Q 在段 10 后的状态写成 blocked (它是被抢占, 应为 ready); ⑤ 数 mode switch 时把 context switch 内部的两次漏算或重算.
- **评分点**: 每一个空只判「进程 / 特权级 / 切换类型」三者是否都对; 常见扣分是第 4 与第 10 空填成 mode (只看「有没有进内核」), 或第 6、12 空漏填.
- **关联**: `Part01 §1 D8, D14, D15` + `§2 T2, T6`.

### A4. 信号处理与 `EINTR` / `waitpid` 语义 (signals, EINTR, reaping)

- **识别信号**: 「注册 handler」「某信号能否被捕获 / 屏蔽」「`read` 返回 `-1` 且 `errno == EINTR` 时怎么办」「父进程怎样才算正确收尸」「`SIGKILL` 与 `SIGSTOP` 的特殊性」.
- **技巧要点**: 四问框架 —— **谁产生** (同步 / 异步) → **怎么处置** (default / ignore / catch / mask) → **有没有例外** (`SIGKILL` / `SIGSTOP`) → **执行上下文** (handler 在用户态异步运行, 只能调 async-signal-safe 函数). 再加两条工程规则: 慢系统调用遇 `EINTR` 必须**循环重试**; 父进程用 `waitpid` + `SIGCHLD` (或 `WNOHANG` 轮询) 收尸.
- **做法**:
  1. 判定来源: 由**当前指令**触发 (非法访存 → `SIGSEGV`, 除零) 是**同步**; 由外部事件 (`kill`, 定时器, Ctrl-C) 是**异步** (`D24`).
  2. 写处置: `signal(sig, handler)` / `sigaction` 注册 ⇒ catch; 不注册走 default; `mask` 是**暂缓递送**, 不是丢弃.
  3. 查例外: 目标是 `SIGKILL` (9) / `SIGSTOP` (19), 直接答「不可捕获 / 屏蔽 / 忽略」.
  4. 处理 `EINTR`: 凡可能阻塞的 `read` / `write` / `wait`, 用 `do { … } while (n < 0 && errno == EINTR);` 包住.
  5. 收尸: `waitpid(pid, &st, 0)` 阻塞等指定子进程; 轮询用 `WNOHANG`; 用 `WIFEXITED` / `WEXITSTATUS` / `WIFSIGNALED` / `WTERMSIG` 解码, 不要直接打印 `status`.

| 四问 | 判据 | 本例题答案 |
|---|---|---|
| 谁产生 | 与当前指令绑定 ⇒ 同步; 外部事件 ⇒ 异步 | `SIGUSR1` 由 `kill` 从外部发 ⇒ **异步** |
| 怎么处置 | 注册了 handler ⇒ catch; 否则 default; mask 只延迟 | **catch**, handler 内 `_exit(0)` |
| 有无例外 | `SIGKILL` / `SIGSTOP` 三者皆不可 | 追问 (d): **不可**处理 |
| 执行上下文 | handler 异步、可用函数受限 | 只调 `write` / `_exit`, 不调 `printf` / `malloc` |

- **完整例题** (`Lab02 signal`, 题目原文 + 追问 (d)(e) 为延伸):

  - **题目** (原文, 题面转述): 在 `Lab02 signal.c` 中: (1) 用 `signal()` 把 `SIGUSR1` 绑定到 `sigusrHandler`; (2) 在 handler 内终止进程; (3) 把 `getpid()` 写入 `pid.txt`, 以便另一个终端用 `kill -USR1` 加上从该文件读到的 PID 进行测试. 追问: **(d)** `SIGKILL` 能否用同样方式「处理」? **(e)** 若该进程正在 `read()` 一个慢设备, 收到信号后 `read` 返回什么, 应该怎么改?
  - **中文翻译**: 同上.
  - **解析**:
    - **(1) 注册**: `signal(SIGUSR1, sigusrHandler);` — `signal` 是快速注册接口, 语义上等价于用 `sigaction` 装 handler; 注册后进程对该信号的处置从 **default** 变为 **catch** (`D24` 的四种处置表). `SIGUSR1` 是**异步**信号 (由 `kill` 从外部产生), 到达时刻不可预测.
    - **(2) handler 内终止**:

      ```c
      static void sigusrHandler(int sig) {
          (void)sig;
          write(STDOUT_FILENO, "caught SIGUSR1\n", 15);  /* async-signal-safe */
          _exit(0);                                     /* 不用 exit: 不 flush stdio */
      }
      ```

      这里用 `_exit` 而不是 `exit`: `exit` 会 flush stdio 缓冲, 而 `printf` 及其缓冲在信号上下文里**不是 async-signal-safe**; 同理 handler 内不要 `printf` / `malloc` / `free`.
    - **(3) 把 PID 写到文件**: `pid_t p = getpid();` 再写入 `pid.txt`. 关键是**让外部拿到本进程的 PID**, `kill` 才能定向投递; 不要写 `getppid()` (那是 shell 的 PID), 也不要写 `getpid()` 的返回值到子进程的文件里 (父子会覆盖).
    - **(d) `SIGKILL` 不可「处理」**: 它**不能被捕获、阻塞或忽略** (`D24` 例外); `sigaction` 对它会失败 (`EINVAL`). 理由: 它是管理员 / 内核终止进程的**最后手段**, 若可捕获, 恶意或 buggy 进程就能拒绝退出, 资源管理失效. 同理 `SIGSTOP` (19) 不可捕获 / 屏蔽 — 所以 shell 的 job control 永远有效.
    - **(e) `EINTR`**: 阻塞中的 `read` 被信号打断后, 内核让 handler 先跑, 该系统调用**提前返回** `-1` 并置 `errno = EINTR`; 它**不是**失败, 也不返回 0 (0 才是 EOF). 正确写法是**循环重试** (`T11`):

      ```c
      ssize_t n;
      do {
          n = read(fd, buf, nbytes);
      } while (n < 0 && errno == EINTR);
      if (n < 0) { perror("read"); exit(1); }
      ```

      补充: 若父进程要为该子进程收尸, 用 `waitpid(child, &st, 0)`; 想不阻塞就用 `WNOHANG` 轮询; 判断「被哪个信号杀死」用 `WIFSIGNALED(st)` + `WTERMSIG(st)` — 这正是 shell 报「Segmentation fault」的方式.
    - **为什么 handler 返回不一定安全**: 若被捕获的是**同步**信号 (`SIGSEGV`), handler 返回后内核会**重执行**那条故障指令 ⇒ 无限重试 (`T3`); 要真正跳出必须修好映射或 `siglongjmp` 跳走.
- **为什么用这个技巧**: 信号题的失分点集中在「处置」与「上下文」两处: 前者是**语义** (mask ≠ ignore, KILL 例外), 后者是**并发安全** (`EINTR`, async-signal-safe). 用四问逐条过, 就能同时答到语义与实现.
- **变体**:
  - `Tut02 §5.1` (PA1 要求): shell **自身**忽略或自处理 `SIGINT` 回到提示符, **子进程**各自处理; 子因信号终止时 shell 打印信号名 / 编号 — (1)(2) 的工程版.
  - `Lec03 §21.8` (`signal_handler_1.c`): 捕获 `SIGSEGV` 后 `return` ⇒ **重执行**故障指令 ⇒ 无限重试 (`T3`); 对比 `signal_handler_2.c` 用 `siglongjmp` 跳出 (但会跳过栈上清理).
  - `Lec04 §18.5` (`fork` / `exec` 对信号设置的影响): `fork` 继承处置但清空 pending; `exec` 重置自定义 handler, 保留 `ignore` 与 `mask` — 常与 `A2` 合并出题.
  - `Lab03` / `Tut02 §3.3` (`wait` 与 `WNOHANG`): `wait(NULL)` 返回结束子进程 PID; 无子进程返回 `-1` (`ECHILD`); `status` 要用 `WEXITSTATUS` 解.
  - `Tut01 §1.6` (同步 `SIGSEGV` / 异步 `SIGINT`): 只要求分类, 不作完整解答; 分类判据与 (1) 相同.
  - `Tut01 §4.3` (`errno` + `perror`): 系统调用失败一律「检查返回值 → 看 `errno` → `perror` 报因」, 与 (e) 的重试是同一套错误处理入口 (`A5` 的 report 一步).
- **口径提醒**: 写「信号编号」时用 Linux 值 (`SIGINT` = 2, `SIGKILL` = 9, `SIGSTOP` = 19, `SIGCHLD` = 17); 写「handler 何时运行」时答「进程从内核态返回用户态时递送」, 不是「立刻打断当前指令」.
- **易错**: ① 把 mask 当 ignore (mask 是**延迟**, 解除后补送); ② 说 `SIGKILL` 可以忽略 (三者皆不可); ③ 捕获 `SIGSEGV` 后 `return` 以为修好了 (会无限重试); ④ 把 `EINTR` 当真实错误退出, 或把 `read` 返回 0 当「被信号打断」; ⑤ handler 里调 `printf` / `malloc`; ⑥ 直接 `printf("%d", status)` 当退出码.
- **追问 (PA1 必答)**: 「父进程如何知道子进程是被信号杀的」— `waitpid` 的 `status` 用 `WIFSIGNALED(st)` 判定, 再用 `WTERMSIG(st)` 取信号号; 若只想在子结束时被通知, 可装 `SIGCHLD` handler 并在其中 `waitpid(-1, &st, WNOHANG)` 循环回收 — 这也是「不产生僵尸」的标准做法 (`T7` 的对策).
- **评分点**: (1)–(3) 各一个调用点; (d) 必须写出「不可捕获 / 屏蔽 / 忽略」三连; (e) 必须写出 `errno == EINTR` **且**重试.
- **关联**: `Part01 §1 D22, D23, D24` + `§2 T3, T7, T11`.

### A5. 错误路径分析: check / clean up / report (error-path review)

- **识别信号**: 给一段多做几步初始化的 C 函数 (加锁 / 分配 / 注册 / 起 DMA), 问「失败时哪里错」「补全错误路径」「为什么会泄漏 / double free」; 或问「为什么错误处理代码最难测」.
- **技巧要点**: 三步法 —— ① **列步骤** (按执行顺序编号, 标出每步可能失败); ② **列半完成状态** (失败时已经做了什么); ③ **逆序撤销 + 上报** (最近做的先撤, 最后 `return` 错误码). 再加一问「**谁还看得见**这个东西」— 若对象已发布给别的 CPU / 框架 / 设备, 就不能直接释放 (`T13`).
- **做法**:
  1. 把函数体按「获取资源」切成 $n$ 步, 每步写出它**获得**什么 (锁 / 块 / 缓冲 / IRQ / 注册项).
  2. 对每个可能的失败点 $k$, 写出半完成集合 $\{r_1,\dots,r_{k-1}\}$.
  3. 为每步配一个清理标签, 标签名 = 「它首先释放什么」, 顺序与获取**严格相反**; 失败于第 $k$ 步就 `goto` 第 $k-1$ 步的标签 (`T12` 的不变式).
  4. 上报: `return ret` (或 `-Exxx`), 绝不 `return 0`.
  5. 追问「对象是否已共享」: 若是, 换成 refcount / 宽限期 / cancel-then-free (`D33`), 不要 `free`.
  6. 若要答「为什么难测」: 罕见 + $2^n$ 组合 + 三元对齐 (`D35`).

| 步 | 动作 | 获得什么 | 可能失败码 |
|---|---|---|---|
| 1 | 检查 fd 与权限 | — (不获得资源) | `EBADF` / `EACCES` |
| 2 | 给文件加锁 | 文件锁 | 阻塞 (不返回错误) |
| 3 | 分配磁盘块 | 磁盘块 | `ENOSPC` |
| 4 | 从用户缓冲拷入页缓存 | 半份数据 | `EFAULT` |
| 5 | 标脏页 + 写日志 | 半写的日志记录 | `EIO` |
| 6 | 解锁 | — | — |
| 7 | 返回 | — | — |

- **完整例题** (`Guest01 p.6–9, p.14`: 简化 ext4 `write()` 第 4 步失败):

  - **题目** (原文, 代码与步骤取自 slides): 一次 `write()` 的 7 步如上一张表. 设第 ④ 步失败 (用户缓冲的第二页未映射, `EFAULT`). **(a)** 此刻的半完成状态是什么? **(b)** 写出错误路径 (含清理顺序与上报), 并说明三职责. **(c)** 若失败点换成第 ③ 步 (`ENOSPC`, 磁盘满), 错误路径有何不同? **(d)** 为什么这类 bug 难以用普通测试发现?
  - **中文翻译**: 同上.
  - **解析**:
    - **(a) 半完成状态**: 失败于第 ④ 步 ⇒ ①②③ 已完成、④ 未完成 ⇒ **文件锁被持有 · 磁盘块已分配 · 数据半拷贝** (第一页已拷, 第二页失败). 三样都必须撤销: 锁不还会让**其他进程永久等待**; 块不还会让**磁盘空间泄漏到重启**; 半拷贝的数据会让文件**内容错乱**, 而调用者被告知「什么都没写」— 数据与承诺不一致.
    - **(b) 错误路径** (原文风格):

      ```c
      ret = copy_from_user(page, buf, n);   /* 第 4 步失败 */
      if (ret)
          goto out_free;
      ...
      out_free:
          free_blocks(inode, n);            /* 撤销第 3 步 */
      out_unlock:
          inode_unlock(inode);              /* 撤销第 2 步 */
          return -EFAULT;                   /* 上报 */
      ```

      三职责逐条对上: **check** = `if (ret)`; **clean up** = 先 `free_blocks` 再 `inode_unlock`, 顺序与获取 (lock → alloc) **相反**; **report** = `return -EFAULT`. 编译期**不会**检查任何一条 — 漏掉 `if` 或少一个标签照样编过 (`D30`).
    - **(c) 第 3 步失败 (`ENOSPC`)**: 半完成集合变成「锁被持有, **还没有分配任何块**」⇒ 错误路径只需 `inode_unlock` 就 `return -ENOSPC`, 不需要 `free_blocks` (若沿用第 4 步的错误路径, 会 `free_blocks` 一个从未分配的块 ⇒ 破坏 allocator). 这说明:**没有单一错误路径**, 每一步的清理集合不同 (`T12` 的 $k$ 依赖). 同理第 5 步 `EIO` 时半完成集合是「内存数据 + 磁盘记录写了一半」, 还要处理日志一致性.
    - **(d) 难测**: ① 罕见 — `ENOSPC` / `ENOMEM` 分支平时不跑, handler 的运行频率约等于其错误的频率; ② 组合爆炸 — $n$ 个可失败调用有 $2^n$ 种成功 / 失败组合, 只有「全成功」每天在跑; ③ 三元对齐 — 需要「错误 + 特定调用者 + 特定状态」同时成立 (`D35`). 所以要用故障注入 / 定向 fuzz / 静态分析 + LLM 五步去找.
- **为什么用这个技巧**: 错误路径的正确性条件是**结构性**的 (与已完成步骤一一对应且逆序), 所以只要能列出「步骤表」与「半完成集合」, 无需运行也能判定对错; 反之, 只读「有没有 `if`」看不出漏层与换序.
- **变体**:
  - `Guest01 p.10` (`setup()` 的三步 `goto` 链): 三步三标签, 逐层贯穿; 问「十步要几个标签」⇒ 十个, 全靠人工保序.
  - `Guest01 p.19` (标签被交换): 第 5 步跳 `err_irq` ⇒ 释放**从未申请**的 IRQ; 第 6 步跳 `err_iomem` ⇒ 跳过 IRQ 造成**泄漏** — `T12` 断裂 ①.
  - `Guest01 p.20` (新增第 6½ 步忘给标签): 代码当时是对的, 一年后加一步就错 — `T12` 断裂 ②, 也是「记录只存在于代码形状里」的直接后果.
  - `Guest01 p.27` (RCU): 错误路径 `kfree(obj)` 而对象已 `list_add_rcu` 发布 ⇒ 应改 `list_del_rcu` + `kfree_rcu` (`T13`).
  - `Guest01 p.29` (超时): `wait_for_completion_timeout` 失败后 `kfree(buf)` ⇒ 应先 `cancel_dma` + `wait_for_completion` (`T14`).
  - `Guest01 p.32` (静默失败): `hw_init` 失败只 `dev_warn` 然后 `return 0` ⇒ 谎言传播 (`T15`).
  - `Lab01` (`lab1-heap.c`): `malloc` → 用 → `free` 的配对; 漏 `free` 是最小规模的同一类错误.
  - `Tut02 §3.4` (`/proc/{pid}/stat`): 「后台错误记在哪里」的正面例子 — 错误若无返回值可报, 必须落到一个**可查询**的位置 (文件 / 日志 / 计数器).
- **易错**: ① 只写 `return -E…` 不清理; ② 清理顺序与获取顺序**相同**; ③ 对不同失败点套用同一个清理链 (会释放未持有的资源); ④ 对象已发布还直接 `free`; ⑤ 超时当取消; ⑥ 失败返回 0 / 只打 warning; ⑦ 把 cleanup 写成「rollback 全局事务」— 内核错误路径通常只撤销本函数已做的.
- **追问 (加分点)**: 「若同样的代码用 Rust 写会怎样」— 编译器**强制**检查每个 `Result` (漏检查编译不过), 并在作用域结束时**自动插入**清理 (RAII), 所以三职责里的 check 与 clean up 不再靠手写; 但 report 的**语义选择** (返回哪个错误码、是否降级) 仍由人决定.
- **评分点**: 半完成集合写对 (锁 / 块 / 半数据三样) + 撤销顺序相反 + 上报错误码, 三段齐全才满分; 只说「要清理」不给具体项通常减半.
- **关联**: `Part01 §1 D29, D30, D31, D32, D33, D34, D35` + `§2 T12, T13, T14, T15`.

### A6. `fork` 后「值独立、地址相同」判断 (value independent, address identical)

- **识别信号**: 代码在 `fork` 后让父子**各自修改同一个变量**并 `printf` 它的**值**与**地址**; 问两组打印值的关系 ($u,v$ 与 $x,y$), 或问「`&a` 是否相同」「子进程看到的初值是多少」.
- **技巧要点**: 两句话定答案 —— **值**: 从 `fork` **前**的初值各自演化, 互不可见 (各写自己的物理页); **地址**: `fork` 不改虚拟地址布局 ⇒ `&a` 两边**相同** (`printf` 打的是虚拟地址). 再加一句: **每个进程只跑一条分支**, 不要把一个进程里的两次打印算成两次执行.
- **做法**:
  1. 设 `fork` 前 `a = A` (题目通常隐含).
  2. 判定分支归属: `if (fork() == 0)` 的分支体 = **子**; `else` = **父**; 若返回值先存进 `rc`, 则看 `rc == 0` / `rc > 0`.
  3. 分别算出两边的值: 子 $x = A + \Delta_c$, 父 $u = A + \Delta_p$; 消去 $A$ 得 $u - x = \Delta_p - \Delta_c$.
  4. 地址: 直接写 $v = y$ (同一虚拟地址), 补一句「物理页因 COW 不同, 但打印不出这个差别」.
  5. 若给的是选项, 先按**结构**筛 (差多少 + 地址是否相等), 再核对符号是否与代码一致.
- **完整例题** (`PP02 2023-12-13 Q1(e)`):

  - **题目** (原文):

    ```c
    if (fork() == 0)
    { a = a + 5; printf("%d, %d\n", a, &a); }
    else
    { a = a - 5; printf("%d, %d\n", a, &a); }
    ```

    设 $u, v$ 为**父进程**打印的两个值, $x, y$ 为**子进程**打印的两个值. 下列哪项为真?

    A. $u = x + 10$ 且 $v = y$
    B. $u = x + 10$ 且 $v \ne y$
    C. $u = x + 5$ 且 $v = y$
    D. $u = x + 5$ 且 $v \ne y$

  - **中文翻译**: 若 `fork()` 返回 0 (当前是子进程), 执行 `a = a + 5` 并打印 $a$ 与 `&a`; 否则 (父进程) 执行 `a = a - 5` 并打印 $a$ 与 `&a`. 设父进程打印的两个数为 $u, v$, 子进程打印的两个数为 $x, y$, 哪项成立?
  - **解析**:
    - ① 设 `fork` 前 `a = A`. ② `if (fork() == 0)`: **子**进程走 `then` 分支 ⇒ $x = A + 5$; **父**进程走 `else` 分支 ⇒ $u = A - 5$. ③ 消去 $A$: $u - x = (A-5) - (A+5) = -10$ ⇒ $u = x - 10$. ④ 地址: `fork` 复制地址空间但不改变虚拟地址布局, 两边的 `a` 在**同一虚拟地址**上 (物理页不同, 写后 COW 分离) ⇒ $v = y$. ⑤ 于是严格结论:

      $$\boxed{u = x - 10,\qquad v = y}$$

    - ⑥ **对选项**: 四个选项都写成 $u = x + 10$ 或 $u = x + 5$, 与代码方向相反 — 即**没有一个选项在符号上严格成立**. 但只有 **A** 同时抓住两个结构特征 (「相差 10」与「地址相同」); 选项集显然是按「父 +5 / 子 −5」的分支分配写的. 考场处理: 选 **A**, 并在括号里补一句 *"assuming the parent executes the `+5` branch"* (题面允许极简写假设), 同时把 $u = x - 10$ 的推导写在旁边 — 这样即使选项有勘误也不会被判错.
    - ⑦ 若把代码改成 `if (fork() == 0) { a = a - 5; … } else { a = a + 5; … }` (父 +5, 子 −5), 则 $u = A+5$、$x = A-5$ ⇒ $u = x + 10$, 选项 A 完全成立. 这说明**判分支归属**是本题的第一道关.
- **为什么用这个技巧**: `fork` 的复制语义使「同一虚拟地址」与「独立物理页」同时成立 (`T5`), 于是值与地址必须**分开回答**; 只要先定分支归属、再消去初值 $A$, 关系式就是一次减法, 不依赖记忆.
- **变体**:
  - `OSTEP Ch.5 Homework (Code) 第 1 题` (`x = 100`, 子 `x += 5`, 父 `x -= 5`): 同结构, `&x` 相同 ⇒ 子 105 / 父 95, 即 $u = x - 10$.
  - `Tut02 §2.5` (COW 观察): 先 `fork` 再各自写, 用「`&x` 相同、值不同」验证 COW; 若某页从未被写则物理上仍共享.
  - `PP02 Q1(e)` 若改问「子进程看到的 `a` 初值是多少」: 答 $A$ (不是 $A \pm 5$), 且**父在 `fork` 之后**的修改不影响子.
  - `PS01 Q3(a)` 的「内存共享 / 地址空间不同」: 与本题互补 — 值独立是「写后分离」, 地址相同是「布局不变」.
  - `Tut01 §1.3` 与 `Lab01` (`&p` 在栈, `p` 指向堆): 同一个「地址相同 / 对象不同」的直觉在栈堆题里再现.
- **易错**: ① 认为 `&a` 不同 (打的是**虚拟**地址); ② 认为父改 `a` 会影响子 (全局变量也在 data 段, 同样被复制); ③ 把两个分支都算在同一个进程里; ④ 忘记「`fork` **之前**的修改双方都能看到」(只有 `fork` 之后的写才分离); ⑤ 死记 $u = x + 10$ 而不看分支方向 — 这正是 2023 卷的选项陷阱.
- **追问 (常在同一题里)**: 若 `a` 是**函数内局部变量**而非全局, 结论不变 — 局部变量在栈上, 栈同样被复制, 地址同样相同; 若是 `static` 变量 (在 data/BSS), 同样被复制. 换句话说,**存储类别只影响它落在哪一段 (D13), 不影响「值独立、地址相同」这个结论**.
- **评分点**: 「差 10」(方向对) 与「`&a` 相同」两个判断各 1 分; 只写其一通常得一半.
- **关联**: `Part01 §1 D19, D20` + `§2 T5`.

## 2. 证明 archetypes

> 本 Part 只有两条值得写成证明的结论: `P1` (计数) 与 `P2` (两种切换). 其余「为什么」类问题 (`blocked` 为何不能直接 `running`、僵尸为何必然) 的证明在知识点 `T6` / `T7`, 考到简答时按那两条的关键步骤复述即可.

### P1. $n$ 次无条件 `fork` 得 $2^n$ 个进程（归纳证明）

- **陈述**: 假设从**单个**进程开始, 顺序执行 $n$ 次都成功、且不被任何条件过滤的 `fork()` 调用, 每个进程都把代码执行到底 (不提前 `exit`). 则全部调用结束后, 系统中该家族共有 $2^{n}$ 个进程; 若每个进程都在某条语句后打印一个标记, 该标记共打印 $2^{n}$ 次.
- **证明思路**: 对 $n$ 做归纳. 关键是「第 $n$ 次 `fork` 由**每一个**现存进程各执行一次」— 因为它们都顺着同一条代码流走到这条语句 (没有 `if` 过滤、没有 `exit`), 而 `fork` 的语义正是「1 个进程变成 2 个」(`D19`).
- **关键步骤**:
  1. **基础** $n = 0$: 没有 `fork`, 只有 1 个进程, 而 $2^{0} = 1$, 成立.
  2. **归纳假设**: 执行完前 $n-1$ 次 `fork` 后共有 $N_{n-1} = 2^{\,n-1}$ 个进程, 且它们都位于第 $n$ 条 `fork` 语句**之前** (因为无人退出、无边过滤).
  3. **归纳步**: 第 $n$ 次调用由这 $2^{\,n-1}$ 个进程**各自**执行一次; 每次调用把 1 个进程一分为二 (父 + 子), 故
     $$N_n = 2\cdot N_{n-1} = 2\cdot 2^{\,n-1} = 2^{n}.$$
  4. **打印次数**: 每个进程都执行到该语句 (前提: 无过滤、无退出), 故标记次数 $=$ 进程数 $=2^{n}$.
  5. 归纳完成. $\blacksquare$
- **考法**:
  - 直接要求「证明」或「说明为什么是 $2^n$」; 给分点通常是「每个现存进程都执行一次」+「每次翻倍」两句.
  - **反向考法 (更高频)**: 给带 `if` 的版本, 问「$2^n$ 还成立吗, 为什么」. 标准答: 归纳步的前提「所有进程都执行到第 $n$ 条 `fork`」失效 — 只有进入分支的进程才翻倍, 故必须**画树数语句** (`T4` 推论). 例: 第三次 `fork` 写在 `if (rc == 0)` 内 ($rc$ 来自第二次) ⇒ $4 + 2 = 6$, 不是 8.
  - **再进一步**: 把某条 `fork` 换成会 `exit` 的分支, 问进程数 — 同理, 归纳前提「无人退出」被破坏; 若换成 `exec` 成功, 则「打印次数」减少而进程数不变.
  - **陷阱**: 问「$n=3$ 时共几次 `fork` 调用被执行」— 答 $1+2+4=7$ 次 (不是 3 次), 因为每个进程各执行一次.
- **推广 (常作为追问)**: 若起始不是 1 个而是 $k$ 个互不相关的进程 (各自独立跑同一段代码), 则 $n$ 次无条件 `fork` 后共有 $k\cdot 2^{n}$ 个进程 — 证明只需把基础步换成 $n=0$ 时的 $k$ 个, 归纳步不变. 例: 先 `fork` 一次 (得 2 个), 再各自执行 3 次无条件 `fork` ⇒ $2\cdot 2^{3}=16$.
- **前提清单 (缺一即失效)**: ① 每次调用都成功; ② 无 `if` 过滤; ③ 无进程提前 `exit`; ④ 无进程被信号杀死; ⑤ 不计 `exec` 造成的「同一进程换映像」(进程数不变). 答「为什么这题不是 $2^n$」时, 逐条对照这五项即可.
- **书写规范 (拿满分)**: 明写「对 $n$ 归纳」→ 写基础步 → 写归纳假设 (必须包含「所有进程都位于第 $n$ 条 `fork` 之前」这一条, 它正是条件过滤会破坏的地方) → 写 $N_n = 2N_{n-1}$ → 收尾. 缺「归纳假设含位置信息」通常扣一半.
- **来源**: `Lec04 §12.3 命题 12.2` (含 $n$ 归纳与「条件过滤」推论); `OSTEP Ch.5 §2.4 命题 5.2`; 完整例题见 `A1`.

### P2. 系统调用只引起模式切换, 不必然引起上下文切换（论证）

- **陈述**: 进程 A 调用一个**不阻塞**的系统调用 (如 `getpid()`, 或数据已在页缓存中的 `read()`), 内核处理完毕立即返回. 则期间发生 **2 次模式切换** (用户→内核, 内核→用户), 而**没有**上下文切换: 当前进程始终是 A.
- **证明思路**: 把两个定义摊开对比 —— 模式切换只改 **CPU 特权级与栈**; 上下文切换要改 **「当前进程」指针、页表基址, 并保存 / 恢复寄存器组** (`D8`). 再证「本情形不需要后者」: `getpid` 只读当前进程结构, 既不阻塞也不触发调度.
- **关键步骤**:
  1. 系统调用路径: `syscall` 指令 ⇒ 硬件存 PC/PSW、切到内核栈、跳到内核入口 (第 1 次模式切换); 内核执行 `sys_getpid`; `sysret` 返回用户态 (第 2 次模式切换) — 都只改特权级与栈 (`D6`).
  2. 上下文切换的**必要触发条件**是「当前进程不能再继续」: 它 blocked 了, 或它终止了, 或调度器决定抢占换人 (`T2` 的 2021 Q1(1) 判据).
  3. `getpid` 不满足任一条件: 它不睡眠、不退出、不需要换人 ⇒ 无上下文切换.
  4. 反证: 若每次系统调用都必然换进程, 则「调度策略」将无处生效 (每次进内核都被强制换人), 且 `current` 指针在内核里被无谓改写 — 与「调度器决定下一个跑谁」的定义矛盾.
  5. 故结论成立; 并且**反向蕴含成立**: 上下文切换必然包含两次模式切换 (进出内核), 故「context switch ⇒ mode switch」为真, 反之不然. $\blacksquare$
- **考法**:
  - **判断 / 多选** (`PP01 2021 Q1(1)`): 「无论抢占式还是非抢占式, 哪些行为**必然**导致上下文切换」— 只有**阻塞系统调用**与**进程 `exit`**; 时钟中断、磁盘中断、单纯进内核都**不必然** (见 `A3` 变体).
  - **填空时间线** (`A3`): 每个箭头填 mode 还是 context, 用的就是这条论证.
  - **简答**: 「一次 `read()` 一定换进程吗」— 答「不一定; 数据就绪时只有模式切换, 阻塞等待时才有上下文切换」.
  - **陷阱选项**: 「进入内核态一定换进程」「中断一定换进程」「系统调用返回时一定换进程」— 三个都错.
  - **升级版**: 问「那为什么 `fork()` 之后几乎一定换人」— 因为父与子都是可运行的独立调度实体, 调度器通常会让子先跑; 但这仍是**策略**决定, 不是 `fork` 的机制必然.
- **常见反驳与回应** (简答题写上一两句能拿理由分):
  - 「但它换了内核栈」— 栈的切换是**模式切换**的一部分 (每个进程本来就有自己的内核栈, `kstack`), 换栈不等于换进程.
  - 「但 cache 被污染了」— 性能影响不等于**调度**语义; `PS01 Q1(a)` 正是问「不换进程为何也有 cache miss」.
  - 「但中断把别人标成 ready 了」— 只是就绪队列变长, 换不换人是**策略** (`T6`), 不是必然.
  - 「但返回时要恢复寄存器」— 恢复的是**同一进程**进入内核时保存的 trap frame, 不是另一个进程的上下文.
- **来源**: `Lec03 §12.2 命题 12.2`; `Tut01 §1.2 / §1.7 / §1.8 自测 1`; `PS01 Q2(b1)(b2)`; `PP01 2021 Q1(1)`; 知识点 `D8` / `T2`.

## 3. 30 秒决策表

| 题面信号 | 先试 | 完整例题 | 备注 |
|---|---|---|---|
| 「打印几个 X / Y」「共几个进程」 | 画进程树 + 数语句 | `A1` (`Tut02 Q1–Q2` + 三次 `fork`) | 有 `if` 时不能用 $2^n$ |
| 代码里有 `execvp` / `execve` | 先问「成功还是失败」 | `A2` (`PS01 Q3`) | 成功 ⇒ 后续语句消失 |
| 「fork 后 exec 前共享/不同」「exec 后替换/保留」 | 三层拆分 (身份/内存/内核对象) | `A2` (`PS01 Q3(a)(b)`) | fd 表项指向同一 open file description |
| 「父不 wait」「`ps` 里看到 Z」 | zombie 三件套 (PCB / 退出码 / 回收) | `A2(c)` | 与 orphan 区分 |
| 填时间线 / 「mode 还是 context」 | 换没换 `current` 进程 | `A3` (`PS01 Q2(a)`) | 进内核 ≠ 换进程 |
| 「哪些动作必然换进程」 | 当前进程能否继续 | `A3` 变体 (`2021 Q1(1)`) | 只有阻塞 + exit |
| 「注册 handler」「能否捕获 / 屏蔽」 | 四问框架 + KILL/STOP 例外 | `A4` (`Lab02`) | mask 是延迟不是丢弃 |
| 「read 返回 -1」「errno」 | 查 `EINTR` → 循环重试 | `A4(e)` | 0 才是 EOF |
| 「waitpid 返回什么」「status 怎么解」 | `WIFEXITED` / `WEXITSTATUS` | `A4` 变体 (`Tut02 §3.3`) | status 不是退出码 |
| 多资源初始化 + 「哪里有 bug / 补标签」 | 步骤表 + 半完成集合 + 逆序 | `A5` (`Guest01 write()`) | 不同失败点不同清理链 |
| 「能否直接 free」「超时后能否释放」 | 问「谁还看得见」 | `A5` 变体 (RCU / 超时) | 已发布 ⇒ 先撤发布或先取消 |
| 「父子各自改 a 并打印 a 与 &a」 | 先定分支归属, 再消去 $A$ | `A6` (`PP02 Q1(e)`) | 值独立, 地址相同 |
| 「证明 $2^n$」「这个 $2^n$ 为什么错」 | 查归纳前提是否成立 | `P1` | 前提 =「每个进程都执行到它」 |
| 「syscall 会不会换进程」「read 一定阻塞吗」 | 当前进程能否继续 | `P2` | 双向蕴含只成立一半 |

**用表方法**: 先读题面找「信号词」→ 只需一列就能定位 `A`/`P` → 打开该 `A` 的「做法」照着走. 若两列都像 (例如「fork 后打印 &a」既像 `A1` 又像 `A6`), 按**问的是次数还是关系**分: 问次数走 `A1`, 问值与地址的关系走 `A6`.

## 附录 A: 源题索引

| 来源 | 题号 / 小节 | 主题 | archetype | 备注 |
|---|---|---|---|---|
| Tut01 | Part I §1.1 | 三个核心问题: syscall / context switch / interrupt | `P2`, `A3` | 概念框架 |
| Tut01 | Part I §1.2 | user vs kernel mode; 进内核 ≠ 换进程 | `P2`, `A3` | 与 `D5` 对应 |
| Tut01 | Part I §1.3 | program vs process; 地址空间四段 | `A6` | 「指针在栈, 所指在堆」是 `D25` 考点 |
| Tut01 | Part I §1.4 | PCB 与状态; 为何必须有 PCB | `A2` | 与 `D12` / `D16` 对应 |
| Tut01 | Part I §1.5 | `fork` / `exec` / `wait` API 三角 | `A1`, `A2` | 口诀「造 / 改 / 收」 |
| Tut01 | Part I §1.6 | 信号: 同步 `SIGSEGV` / 异步 `SIGINT`; 三种处置 | `A4` | KILL/STOP 例外 |
| Tut01 | Part I §1.7 | mode ≠ context; interrupt ≠ signal | `A3`, `P2` | 两张对照表 |
| Tut01 | Part I §1.8 自测 1 | 成功 `read()` 一定 context switch 吗 | `A3` 变体 | 答「不一定」 |
| Tut01 | Part I §1.8 自测 2 | interrupt 与 signal 是一层吗 | `A3` 变体 | 硬件层 vs 通知层 |
| Tut01 | Part I §1.8 自测 3 | `&p` 与 `p` 各在哪 | `A6` | 栈 / 堆 |
| Tut01 | Part II §2.1–2.3 | workbench2 工作流; 编译三类问题 | — | 环境题, 不作 archetype |
| Tut01 | Part III §3.1–3.2 | 指针 / 数组 / 结构体; 底层 I/O vs stdio | `A6` | fd 与 `FILE *` 的分层 |
| Tut01 | Part IV §4.1–4.3 | signal / sigaction; gdb; `errno` + `perror` | `A4`, `A5` | `A5` 的 report 一步 |
| Tut02 | §1 | process 抽象 / PCB / 状态直觉 | `A2` | 与 `D11` / `D16` 对应 |
| Tut02 | §2.1 | `fork` 接口与返回值三分法 | `A1`, `A2` | 一次调用两次返回 |
| Tut02 | §2.2 | 复制了什么 / 什么不同; 孤儿 | `A2` | (a) 小问的清单来源 |
| Tut02 | §2.3 | 多 `fork` 计数 $2^n$; 三次 → 8 | `A1`, `P1` | 完整例题的一部分 |
| Tut02 | §2.4 Q1 | `c == 100` → 2 个 X | `A1` | 完整例题的一部分 |
| Tut02 | §2.4 Q2 | `pid == 0` → 1X + 2Y | `A1` | 完整例题的一部分 |
| Tut02 | §2.5 | COW: 先共享只读, 写时复制 | `A6` | 「`&x` 同, 值可不同」 |
| Tut02 | §2.6 | gdb 跟 fork (`follow-fork-mode`) | — | 工具, 不作 archetype |
| Tut02 | §3.1–3.3 | `exit` / `wait*` / zombie / `WNOHANG` / 宏解码 | `A2`, `A4` | `status` 解码 |
| Tut02 | §3.4 | `/proc/{pid}/stat` | `A5` | 「后台错误记在哪里」的实例 |
| Tut02 | §4.1–4.2 | `exec` 语义; shell 标准模式 (gap) | `A2` | gap = 改 fd 的窗口 |
| Tut02 | §4.3 | 路径查找 (`/`, `./`, PATH 搜索) | `A2` 变体 | PA1 口径 |
| Tut02 | §5.1 | signals 对 PA1: 继承、exec 重置、shell 不被 Ctrl-C 杀 | `A4` | 完整例题的工程版 |
| Tut02 | §5.2 | pipes + `dup2`; 必须关不用的端 | — | `cross-ref Part04` |
| Tut02 | §7 | PA1 需求对照表 (`wait` / 报信号 / 无僵尸) | `A2`, `A4` | 评分点 |
| Tut02 | §8 | 头文件速查 | — | 开卷查阅用 |
| Tut02 | §9 | 练习顺序 (fork+wait → exec → pipe) | `A1`–`A4` | 复习路线 |
| PS01 | Q1(a)(b) | mode switch 的 cache 污染; 专核跑内核 | `P2`, `A3` | `cross-ref Part02` (Lec05) |
| PS01 | Q2(a) | 13 空 mode / context 时间线 | `A3` | **完整例题** |
| PS01 | Q2(b1) | 数据已就绪 ⇒ 无 context switch | `A3` 变体 | 2 mode, 0 context |
| PS01 | Q2(b2) | 中断唤醒但继续跑 Q | `A3` 变体 | P 为 ready |
| PS01 | Q3(a) | `fork` 后 / `exec` 前: 2 共享 + 3 不同 | `A2` | **完整例题** |
| PS01 | Q3(b) | `execve` 后: ≥3 替换 + ≥2 保留 | `A2` | 同例题 (b) |
| PS01 | Q3(c) | 父不 `waitpid` ⇒ zombie | `A2` | 同例题 (c) |
| PS01 | Q4 | 调度 (RR / MLFQ / lottery) | — | `cross-ref Part02` |
| Lab01 | `lab1-stack.c` | 返回局部数组指针 ⇒ 悬空指针 | `A6` | 栈帧失效 |
| Lab01 | `lab1-heap.c` | `malloc` → 填值 → `free`; 泄漏 | `A5` | 资源配对 (alloc / free) |
| Lab01 | 命令行 | `argc` / `argv` + 字符串转数字 | `A6` | `argv` 是最小输入面 |
| Lab02 | 题面任务 1–3 | 注册 `SIGUSR1`; handler 内退出; 写 `pid.txt` | `A4` | **完整例题** |
| Lab02 | 与讲义对照 | `SIGKILL` / `SIGSTOP` 不可捕获 | `A4(d)` | 追问 (d) |
| Lab03 | 题面任务 1–3 | `fork` → 子 `execl` → 父 `wait` | `A2` | 变体 |
| Lab03 | `pstree -sp` 观察 | 进程树 `bash → lab3 → sleep` | `A2` | 父子关系不是调度顺序 |
| PP02 2023-12-13 | Q1(e) | `fork` 值独立 / 地址相同 (COW) | `A6` | **完整例题** (选项符号有勘误) |
| PP01 2021-12-15 | Q1(1) | 必然导致上下文切换的动作 (A, C) | `A3` 变体, `P2` | 判据: 当前进程能否继续 |

## 附录 B: 技巧覆盖表

| 技巧 | A 编号 | 完整例题 | 变体数 | 状态 |
|---|---|---|---|---|
| `fork` 计数与输出分析 (画树数语句) | `A1` | `Tut02 §2.3–2.4` 题组 (Q1, Q2, 三次 `fork`) | 5 | covered |
| `fork` / `exec` / `wait` 三层拆分 (身份/内存/内核对象) | `A2` | `PS01 Q3 (a)(b)(c)` | 5 | covered |
| 双轨时间线 + 两判据 (换没换进程 / 什么特权级) | `A3` | `PS01 Q2 (a)` 13 空 | 6 | covered |
| 信号四问框架 + `EINTR` 重试 + 收尸 | `A4` | `Lab02 signal` (含追问 d, e) | 5 | covered |
| 错误路径三步法 (步骤 → 半完成 → 逆序撤销) | `A5` | `Guest01 p.6–9` ext4 `write()` 第 4 步 | 7 | covered |
| 值/地址分离判断 (先定分支, 再消去 $A$) | `A6` | `PP02 Q1(e)` | 5 | covered |
| 归纳证明 $2^n$ | `P1` | `Lec04 命题 12.2` / `A1` 例题 | 4 种考法 | covered |
| mode switch 不蕴含 context switch 的论证 | `P2` | `Lec03 命题 12.2` / `A3` 例题 | 5 种考法 | covered |

**状态口径**: `covered` = 有完整例题 + 至少 4 个变体; `partial` = 只有变体没有完整例题; 本表全部 `covered`, 无 `partial`.

## 附录 C: 与知识点的 D/T 映射

| 本文件 | 主要关联 | 次要关联 |
|---|---|---|
| `A1` | `T4` (fork 计数), `D19` (fork 返回值) | `D21` / `T8` (exec 截断), `T5` (副本独立) |
| `A2` | `D19`, `D21`, `T5`, `T8` | `D20` (COW), `D22` (wait), `D23` / `T7` (zombie) |
| `A3` | `D8` (两种切换), `T2`, `T6` | `D14` (五状态), `D5` (双模式), `D6` (trap 路径) |
| `A4` | `D24` (信号四处置), `T11` (EINTR) | `T3` (重执行本条), `D22` (status 解码), `D23` |
| `A5` | `D30` (三职责), `D31` (goto 链), `T12` (逆序) | `D29` (error vs bug), `D33` / `T13` / `T14`, `D34` / `T15`, `D35` |
| `A6` | `T5` (值独立地址相同), `D20` (COW) | `D19` (fork 复制), `D13` (地址空间) |
| `P1` | `T4` | `D19`, `A1` |
| `P2` | `T2`, `D8` | `D6` (trap), `D7` (interrupt / exception), `A3` |

## 附录 D: 英文短答句式库 (按 archetype)

> 用途: COMP 简答要求「中文简答 + English short answer」; 以下句式可直接改写, 不要整段背.

| archetype | 开场句 | 收尾句 (结论) |
|---|---|---|
| `A1` 计数 | "After each `fork()` the calling process is duplicated, and both processes resume at the point of return." | "Hence the marker is printed $2^{n}$ times when the calls are unconditional; with `if` filtering the count must be obtained by tracing the process tree." |
| `A2` 共享/不同 | "`fork()` duplicates the calling process; `exec()` replaces the image of the calling process without creating a new one." | "Therefore the child differs in PID, in the `fork` return value and in its private address space, while the open-file descriptions, the credentials and the signal dispositions are shared." |
| `A3` 切换 | "A mode switch changes only the privilege level and the stack, whereas a context switch changes the process that is running." | "Thus servicing the system call costs two mode switches and, when the call does not block, no context switch." |
| `A4` 信号 | "A signal is an asynchronous notification delivered by the kernel; `SIGKILL` and `SIGSTOP` cannot be caught, blocked or ignored." | "Consequently a slow system call interrupted by a handler returns `-1` with `errno` set to `EINTR`, and the caller must retry it." |
| `A5` 错误路径 | "The error path must check the failure, undo the steps already performed in reverse order, and report the error." | "Returning `0` after a failure hides the error; the object may also still be in use by another CPU, so it must be unpublished (or cancelled) before it is freed." |
| `A6` 值/地址 | "The parent and the child have private copies of the same virtual address space, initially shared through copy-on-write." | "Hence the values differ by the sum of the two updates, while the printed addresses are identical because both print virtual addresses." |
| `P1` 证明 | "We prove the claim by induction on the number of unconditional `fork()` calls." | "Every existing process executes the next call once, so the population doubles; by induction the final count is $2^{n}$." |
| `P2` 论证 | "Mode switching and context switching are different operations: only the latter changes the current process." | "A non-blocking system call leaves the process runnable, so the scheduler has no reason to switch away from it." |

**未覆盖 / 说明**:
- `Tut01 Part II` (Linux 工作流) 与 `Tut02 §5.2` (pipes / `dup2`) 属操作与文件主题, 不作本 Part 的 archetype; 后者在 `Part04` 的管道题里展开.
- `PS01 Q1` (mode switch 的 cache 污染) 与 `PS01 Q4` (调度) 的机制在 Lec05 / Lec06, 本 Part 只借它们做 `P2` / `A3` 的追问, 标 `cross-ref Part02`.
- `PS01 Q3` 官方要求英文作答; `A2` 解析末给了可直接抄的英文句式, 完整英文模板另见 PP 文档 (`PP01` / `PP02`).
