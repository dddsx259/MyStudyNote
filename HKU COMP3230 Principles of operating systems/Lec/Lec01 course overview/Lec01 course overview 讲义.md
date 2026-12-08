# Course Overview — 课程导论: 课程政策, 学习目标与工具链

- **来源**: `Lec/Lec01 course overview/Lec01 course overview.pdf` (**21 页**, 逐页覆盖; 含 p.8–9 两页纯图片的课堂讨论页)
- **课程**: COMP3230B Principles of Operating Systems, 2026–27, Subclass B
- **授课**: Prof. Zuming Jiang (`jzuming@hku.hk`), Rm 301F, Chow Yei Ching Building; Office hour: Monday 9:00am–10:00am (by appointment)
- **ILO / 必读**: slides **未列** ILO 与 required reading. 本讲是课程政策与学习安排, 不是技术章节; 技术性 ILO 见 `Lec03 introduction` 起的各讲
- **本讲位置**: 第 1 讲 (学期第一堂). 无先修要求
- **承接与引出**: 承接「你已经会写程序」这一前提; 引出 **Lec02 C Programming** (工具链) 与 **Lec03 Introduction** (OS 是什么). Assessment 里的 Ass1/Ass2 又把这两讲直接串到 **Lec04–Lec09** 的进程与并发

> 本讲绝大多数内容是 **政策陈述 (policy statement)**, 不是数学命题. 凡属政策, 本文标明 slides 页码并给出**依据 (source)**; 凡能算的 (权重, 及格线, slip day, 时间预算) 一律算到底并给 **证明**. 术语在本文内首次出现时标英文. 页码指源 PDF 页脚页码.

---

## 0. 一页速览

| 维度 | 内容 |
|---|---|
| 课程 | COMP3230B, Subclass B; 教师 Prof. Zuming Jiang; 3 位助教 (p.2, p.5) |
| 站点 | Moodle course id `COMP3230_1B_2026`, id=139745 (p.6) |
| 目标 | 现代 OS 组件 + **机制 (mechanism)** / **策略 (policy)** + 设计取舍 (design trade-off) (p.7) |
| 学习成果 | ILO1 基础 / ILO2 原理 (2a 进程, 2b 内存, 2c 并发, 2d 存储) / ILO3 性能 / ILO4 实用 (p.10–11) |
| 教材 | **OSTEP** (*Operating Systems: Three Easy Pieces*), 必读, 免费在线 (p.12) |
| 连续评估 50% | 4 个实验 (lab) 4% + 3 个问题集 (PS) 18% + 2 个编程作业 (PA) 28%; **无期中** (p.13) |
| 期末 50% | 3 小时, **开卷 (open-book)** (p.13) |
| 迟交 | **slip day**: 仅 PS/PA, 每人 5 天, 单次最多 3 天, 超额每天罚 20% (p.14) |
| 平台 | Ubuntu 22.04/24.04, 系 Linux 服务器, WSL 2, 课程 Docker 镜像 (p.20) |
| 账号 | 新 CS / 非 CS / 交换生从 CS intranet 申请 (p.21) |

---

## 1. 课程标识与教学团队 (p.1–2)

### 1.1 课程名与分班

- 课程全名: **Principles of Operating Systems** (操作系统原理).
- 本讲义对应 **Subclass B** (分班 B).
- 课程代码写作 **COMP3230B**: `COMP3230` 是课程号, `B` 是分班字母.

**定义 1.1 (分班 (subclass))**: 同一门课按学生来源或时间分成若干平行班, 各班共享课程大纲与考核标准, 但教师, 上课时间, Moodle 站点可以不同. 本课有 A/B 等分班, 本文所有链接与 id 都只对 **B 班** 有效.

> **注**: 分班的一个直接后果是 **Moodle 站点 id 不同**. 若你从同学那里拿到 A 班的链接, 会看到另一套 Announcements 与截止日期. 做题前先确认自己在 `COMP3230_1B_2026`.

**该定义的直接推论 (证明思路)**: 分班是「学生集合的划分」, 每个学生恰属于一个班; 因此「课程内容」在各班之间共享, 而「站点, 时间, 助教分配」按班独立. 若两个班的链接相同, 划分就退化为同一个班, 与「Subclass B」的存在矛盾. 所以看到不同 id 是定义使然, 不是错误. $\blacksquare$

### 1.2 教师与联系方式 (p.2)

| 项目 | 内容 |
|---|---|
| 姓名 | Prof. Zuming Jiang |
| 个人主页 | https://jzuming.github.io/ |
| 邮箱 | `jzuming@hku.hk` |
| 办公室 | Rm 301F, Chow Yei Ching Building |
| Office hour | Monday 9:00am–10:00am, **需预约 (by appointment)** |

**定义 1.2 (office hour)**: 教师每周固定留出的答疑时段. 本课是「固定时段 + 预约」, 即时间固定但需要先约, 避免多人同时到访排队.

**为何要注意「by appointment」(证明思路)**: 若 office hour 是「随时可去」, 那么「固定时段」这个信息就没有约束力; 正因为要预约, 「周一 9:00–10:00」才既是**可用窗口**, 也是**最晚确认时间**. 实践含义: 想在同一周见到老师, 应在周一之前发邮件约.

### 1.3 命题 1.1 (自拟) — 联系方式的三条信息缺一不可

- **假设**: 学生要就课程问题联系教师; 可用渠道只有邮箱, 办公室, office hour 三者.
- **结论**: 三条信息分别回答「写给谁」「去哪里」「什么时候」, 少任何一条都无法闭环.
- **证明**: 设目标为「在有限时间内完成一次当面答疑」. 没有邮箱, 无法预约, 而 office hour 要求预约 → 无法确定是否被接待; 没有办公室, 即使约到也不知道地点; 没有 office hour, 有邮箱与地址也无法确定教师何时在. 三者分别对应「渠道 (who)」「地点 (where)」「时间 (when)」, 缺一则该三元组不完整, 流程无法执行. $\blacksquare$
- **注**: 这是「政策信息也要结构化」的例子 — 考试若出问答题问「如何联系教师」, 三条都写才算完整.

---

## 2. 教师的研究方向: 本课的问题意识 (p.3–4)

### 2.1 五篇代表论文 (p.3)

slides 列出教师参与的五个工作, 主题集中在 **操作系统与设备驱动的测试**, 尤其是 **数据竞争 (data race)** 与 **错误处理 (error handling)**:

| 会议 / 年份 | 题目 (slides 原文) | 主题 |
|---|---|---|
| TDSC 2023 | Testing Error Handling Code with Software Fault Injection and Error-Coverage-Guided Fuzzing | 错误处理代码的测试: 软件故障注入 + 错误覆盖率引导的模糊测试 |
| NDSS 2022 | Context-Sensitive and Directional Concurrency Fuzzing for Data-Race Detection | 上下文敏感, 有向的并发模糊测试, 检测数据竞争 |
| TSE 2022 | Hybrid Static-Dynamic Analysis of Data Races Caused by Inconsistent Locking Discipline in Device Drivers | 静态 + 动态混合分析: 设备驱动中「加锁规矩不一致」导致的数据竞争 |
| ISSRE 2019 | Fuzzing Error Handling Code in Device Drivers Based on Software Fault Injection | 基于软件故障注入, 对设备驱动错误处理代码做模糊测试 |
| SANER 2019 | Detecting Data Races Caused by Inconsistent Lock Protection in Device Drivers | 检测设备驱动中「锁保护不一致」导致的数据竞争 |

### 2.2 四个必须认识的术语

**定义 2.1 (模糊测试 (fuzzing))**: 自动生成大量 (半) 随机输入并反复运行被测程序, 用崩溃, 断言失败, 覆盖率变化等信号发现缺陷的测试方法. 关键词是 **自动生成输入** 与 **用运行结果反馈**.

**定义 2.2 (故障注入 (fault injection))**: 人为地在系统中制造错误 (例如让某次内存分配返回 `NULL`, 让某次系统调用返回错误码), 以观察程序的**错误处理路径**是否被正确执行. 与「等错误自然发生」相比, 故障注入让罕见路径**可控地**被触发.

**定义 2.3 (数据竞争 (data race))**: 两个执行流 (线程 (thread) 或中断处理程序) 访问同一内存位置, 至少一个是写, 且两次访问之间**没有同步 (synchronization)**, 从而结果依赖于交错顺序. 数据竞争是「未定义行为 (undefined behavior)」, 也是本课 **Lec08 synchronization** 要正面解决的问题.

**定义 2.4 (错误处理 (error handling))**: 程序在检测到错误后执行的补救逻辑 (清理资源, 回滚, 返回错误码, 重试). 它平时不被执行, 因此最容易被写错又最难被测到 — 这正是上面五篇论文的共同动机.

**四个定义为何总一起出现 (证明思路)**: 数据竞争需要**并发**才发生; 错误处理代码需要**故障**才执行; 而故障注入正是「可控地制造故障」, fuzzing 正是「自动地制造并发与输入」. 于是「并发 + 故障」这两个罕见条件, 分别由 fuzzing 与故障注入负责触发, 覆盖率的细粒度信号负责判断是否触发到. 五篇论文就是这四件事的不同组合. $\blacksquare$

### 2.3 命题 2.1 (自拟) — 覆盖率引导的 fuzzing 会在有限步内饱和

- **假设**: 被测程序的可观测覆盖率只取**有限**个状态 (例如有限个基本块 (basic block) 的集合, 或有限个边 (edge) 的集合); 每轮 fuzzing 只会**新增**覆盖或保持不变; 每轮至少消耗一个尚未尝试过的输入.
- **结论**: fuzzing 的覆盖率集合在有限轮后不再增大 (饱和), 之后继续跑只增加输入数量, 不增加覆盖.
- **证明**: 覆盖率可以看作所有基本块集合的子集, 即 $\mathcal{P}(B)$, 其中 $B$ 是基本块全集且 $|B|<\infty$; 子集总数为 $2^{|B|}$, 有限. 每轮的覆盖率集合按假设单调不减 (只增不减), 因此它在这条单调链上最多取 $2^{|B|}$ 个不同值. 一旦某轮没有新增覆盖, 由单调性, 后续轮次也不可能减少, 故不再增大; 而在最坏情况下, 每轮至少新增一个基本块, 至多 $|B|$ 轮之后必然无法再新增. $\blacksquare$
- **注**: 这个命题解释了为什么论文要设计 **错误覆盖率 (error-coverage)** 这种更细的反馈信号 — 只看普通覆盖率时, 错误处理分支几乎不被进入, 反馈信号「没变化」, fuzzer 就失去方向. 细粒度反馈把「饱和」推后.
- **与后续课程的关系**: 数据竞争与错误处理都是**并发正确性**问题; 本课 Lec08 (锁, 条件变量, 信号量) 与 Lec09 (死锁 (deadlock)) 会给出避免与检测的机制.

### 2.4 关于研究入门与 LLM (p.4)

slides 的原话要点:

- 「Talk to me if you have new ideas for OS research!」
- **New**: 有想法可以直接找老师聊.
- **Previous**: 先读遍相关文献, 弄清自己的方法与已有工作的差别.
- **Now**: 「ask your LLMs」 — 文献调研这一步可以借助大语言模型 (large language model, LLM).

**结论 (自拟, 附证明思路)**: LLM 能替代的是「找文献, 做初步归纳」, 不能替代的是「判断差别是否成立」.

**证明思路**: 文献调研的输出是「已有工作清单 + 每条与我的差别」. 清单与摘要可由 LLM 高速生成, 但「差别是否真实存在, 是否足够新颖」必须回到原文核对, 因为 LLM 的陈述可能不准确 (hallucination, 幻觉). 若把未经核对的说法当作创新点, 就会把「已有人做过」误判为「新」. 因此流程必须是 **LLM 起草 → 人工核对原文 → 再判断**. $\blacksquare$

---

## 3. 助教与分工 (p.5)

| 助教 | 邮箱 | 负责 |
|---|---|---|
| Mr. Yu, Miao | `miaoyu.hku@connect.hku.hk` | Tutorial 2 + PA1 + PS2 |
| Mr. Pei, Yuxing | `yuxing.pei@connect.hku.hk` | Tutorial 3 + PA2 + PS1 |
| Miss Gao, Mingyan | `mingyan.gao@connect.hku.hk` | Tutorials 1 & 4 + PS3 |

**术语 (p.5 脚注)**: **PA** = Programming Assignment (编程作业); **PS** = Problem Set Assignment (问题集作业).

### 命题 3.1 (自拟) — 三位助教的分工恰好是一个「划分」

- **假设**: 课程共有 4 个 tutorial (编号 1–4), 2 个 PA (编号 1–2), 3 个 PS (编号 1–3), 合计 $4+2+3=9$ 个作答/讲解单元.
- **结论**: 上表把 9 个单元**不重不漏**地分给 3 位助教, 每人恰好 3 个.
- **证明**: 逐项核对. Tutorial 编号出现情况: 2 (Yu), 3 (Pei), 1 与 4 (Gao) — 四个编号各出现一次. PA: 1 (Yu), 2 (Pei) — 各一次. PS: 2 (Yu), 1 (Pei), 3 (Gao) — 各一次. 于是 9 个单元全部出现且无重复, 是一个划分 (partition). 每人名下: Yu 有 Tutorial 2, PA1, PS2 共 3 个; Pei 有 Tutorial 3, PA2, PS1 共 3 个; Gao 有 Tutorial 1, Tutorial 4, PS3 共 3 个. $3+3+3=9$. $\blacksquare$
- **用处**: 遇到「某题该问谁」时, 从**单元类型**反查助教, 不要只记名字.

---

## 4. Moodle 课程站点 (p.6)

- **Moodle 课程 ID**: `COMP3230_1B_2026`
- **URL**: https://moodle.hku.hk/course/view.php?id=139745

slides 列出的站点区块:

1. Homepage
2. Course Information
3. **Teaching plan**
4. Reading List
5. Lecture Notes
6. Assignments 的说明与提交
7. Announcements and Updates
8. Web references
9. **Discussion Forum** (同学互答与提问)

**定义 4.1 (Moodle)**: HKU 使用的课程管理系统 (course management system). 本课所有**有时效性**的信息 (截止日期改动, 补充材料, 勘误) 都从这里发布; slides 与讲义不是权威时间源.

### 命题 4.1 (自拟) — 站点区块可归为四类, 用途互不重叠

- **假设**: 上列 9 个区块各有唯一主要用途.
- **结论**: 它们可归为「**信息** (What/When): Course Information, Teaching plan, Announcements」「**材料** (Learn): Reading List, Lecture Notes, Web references」「**作业** (Do): Assignments」「**交流** (Ask): Discussion Forum」四类, 且每个区块只属于一类.
- **证明**: 按「读它时的动作」分类: 读信息是**看**, 读材料是**学**, 读作业页是**交**, 读论坛是**问**. 九个区块的标题已经点明动作对象, 逐个代入即可, 且没有区块同时承担两种动作 (Announcements 只发布, 不收集提交; Assignments 只收集, 不发布通知). 故分类是划分. $\blacksquare$
- **实践含义**: 找「什么时候交」去 Announcements 与 Assignments, 不要翻 Lecture Notes; 找「这周讲什么」去 Teaching plan.

---

## 5. 课程目标 (p.7)

slides 用三条列出:

1. 介绍 OS 的基础 (fundamentals), 学习 OS **各组件 (component)** 的操作细节与设计背后的原理.
2. **理解**构成现代 OS 的主要组件.
3. **学习** OS 底层的 **机制 (mechanism)** 与 **策略 (policy)**, 以及由此产生的设计选择的含义 (implications of resulting design choices).

**定义 5.1 (机制 (mechanism))**: 系统**能做什么**, 以及**用什么原语 (primitive) 做**. 例: 「用一个硬件定时器 (timer) 中断把 CPU 抢回来」是机制.

**定义 5.2 (策略 (policy))**: 在机制之上**如何选择**. 例: 「时间片 (time slice) 给 10 ms 还是 100 ms」「下一个跑哪个进程」是策略.

**定义 5.3 (设计取舍 (design trade-off))**: 两个目标不能同时最优, 必须按场景放弃一部分. 本课的贯穿例子: 效率 (efficiency) 与 保护 (protection) 的取舍; 简单 (simplicity) 与 通用 (generality) 的取舍.

**三者的关系 (证明思路)**: 机制提供**原语集合** $M$, 策略是在 $M$ 上的**选择函数** $P$; 不同的 $P$ 在同一 $M$ 上产生不同的性能与保护水平, 于是「选哪个 $P$」就是 trade-off. 若把 $P$ 并入 $M$, 原语集合会随场景膨胀, 失去复用; 若没有 $M$, $P$ 无从执行. 所以三者是「底座 - 决策 - 评价」的依赖链, 不可互相替代. $\blacksquare$

### 命题 5.1 (自拟) — 机制与策略必须分离, 否则无法「换策略不改机制」

- **假设**: 同一机制 (如定时器中断) 需要支持多种策略 (如轮转 (round robin), 多级反馈队列 (multi-level feedback queue)).
- **结论**: 若策略硬编码在机制内部, 每换一种策略就要改机制代码; 分离后机制不变, 只替换决策函数.
- **证明**: 把系统看作函数 `run(mechanism, policy)`. 若 `policy` 写在 `mechanism` 内部, 则任意两次不同策略的运行对应两份不同的机制代码, 改策略 $\Rightarrow$ 改机制. 若二者分离, 机制只负责「在何时提供决策点, 如何执行决定」, 策略只负责「在决策点返回哪个选择」; 换策略只改后者的返回值, 前者的代码与正确性证明不变. 因此分离把「改一个」变成「改一个, 且另一个的既有验证仍有效」. $\blacksquare$
- **代价 (必须一起说)**: 分离多一层**间接调用 (indirect call)**, 有微小开销; 且策略需要的上下文 (如每进程的历史 CPU 用量) 要由机制负责收集. 这正是「取舍」.
- **课程位置**: 后续每一讲几乎都是「先给机制, 再比较策略」: Lec05 受限直接执行 (mechanism) + Lec06 调度 (policy); Lec11 分页 (mechanism) + Lec13 页替换 (policy).

### 5.1 p.8–9 的「Daily life problem」

这两页在 PDF 里**只有图片, 文本层为空** (逐页提取无任何文字), 是课堂口头讨论用的引子. 因此本讲义**不臆造图中细节**, 只说明它在课程结构里的作用:

- 用日常生活中的**资源争用**场景, 让学生先凭直觉回答「谁先用, 用多久, 排不上怎么办」.
- 这三问正对应 OS 的 **resource manager** 角色: 资源有限, 请求冲突, 必须有一套规则.
- 把这套规则形式化, 就是本讲的 **mechanism / policy** 区分, 以及后面进程调度, 内存分配, 磁盘调度里的具体算法.

**复习建议**: 这一页不需要背; 要能自己举一个「日常排队 $\leftrightarrow$ 调度策略」的类比, 并说清类比的哪一部分对应机制, 哪一部分对应策略.

### 5.2 命题 5.2 (自拟) — 三条课程目标覆盖了 ILO 的全部四个层次

- **假设**: 目标 1 是「介绍 + 细节」, 目标 2 是「理解组件」, 目标 3 是「机制/策略 + 取舍」; ILO1–ILO4 见 §6.
- **结论**: 目标 1 对应 ILO1 (Fundamentals, 认识结构), 目标 2 对应 ILO2 (Principles, 解释原理), 目标 3 同时对应 ILO3 (Performance, 评估算法) 与 ILO4 (Practicability, 会用工具).
- **证明**: 逐条比对关键词. 「介绍结构与核心功能」$\leftrightarrow$ ILO1 的 "discuss the characteristics of different structures ... identify the core functions"; 「理解组件」$\leftrightarrow$ ILO2 的 "explain the principles behind the core functions"; 「机制/策略与设计取舍的含义」$\leftrightarrow$ ILO3 的 "analyze and evaluate the algorithms ... explain the major performance issues" (取舍就是性能权衡), 而「学机制」的落地形态就是用线程, 系统调用, 信号量写程序 $\leftrightarrow$ ILO4. 四个 ILO 都被覆盖, 且没有多余目标. $\blacksquare$

---

## 6. 预期学习成果 (Intended Learning Outcomes, ILO) (p.10–11)

### 6.1 ILO1 与 ILO2 (p.10)

**[ILO1 – Fundamentals]** 讨论不同 **OS 结构 (structure)** 的特征 (如 **微内核 (microkernel)**, **分层 (layered)**, **虚拟化 (virtualization)** 等), 并识别 OS 的**核心功能 (core functions)**.

**[ILO2 – Principles]** 解释核心功能背后的原理, 并比较核心功能所依赖的**算法 (algorithm)**.

| 子项 | 主题 | 关键词 |
|---|---|---|
| ILO 2a | 管理**进程 (process)** / **线程 (thread)**, 共享 **CPU** 资源 | 调度, 上下文切换 (context switch) |
| ILO 2b | 有效管理与分配**内存 (memory)** 资源 | 地址空间 (address space), 分页 (paging) |
| ILO 2c | 支持**并发 (concurrency)** 与进程/线程间的**同步 (synchronization)** | 锁 (lock), 条件变量 (condition variable), 信号量 (semaphore) |
| ILO 2d | 管理与分配**持久数据存储 (persistent data storage)** | 文件系统 (file system), 磁盘布局 |

### 6.2 ILO3 与 ILO4 (p.11)

**[ILO3 – Performance]** 分析并评估 OS 核心功能的算法, 解释核心功能相关的**主要性能问题 (major performance issues)**.

**[ILO4 – Practicability]** 展示运用现代 OS 中可用的**系统软件与工具** (如线程, **系统调用 (system call)**, 信号量等) 进行软件开发的知识.

### 6.3 命题 6.1 (自拟) — ILO2 的四个子项与后续讲次一一对应

- **假设**: 课程讲次按 `docs/文件结构参考.md` 编排为 Lec01–Lec14.
- **结论**: ILO2a $\to$ Lec04–Lec07 (进程, 虚拟化 CPU, 调度, 线程); ILO2b $\to$ Lec10–Lec13 (地址空间, 分段/分页, TLB/多级页表, 页框分配与替换); ILO2c $\to$ Lec07–Lec09 (线程, 同步, 死锁); ILO2d $\to$ Lec14 (文件与目录).
- **证明**: 按主题核对, 每个子项都能在讲次列表里找到唯一的主题块, 且四个块合起来覆盖 Lec04–Lec14 全部技术讲次 (Lec01–Lec03 是导论与工具, 不属 ILO2 的任何子项). 逐项: 2a 的关键词是「进程/线程 + CPU 共享」, 由 Lec04–Lec07 讨论; 2b 的关键词是「内存」, 只有 Lec10–Lec13 讨论; 2c 的关键词是「并发/同步」, 由 Lec07–Lec09 讨论 (Lec07 线程是并发的前提); 2d 的关键词是「持久存储」, 只有 Lec14 讨论. 因此对应关系存在且唯一. $\blacksquare$
- **注**: 2a 与 2c 在 **Lec07** 上**重叠**, 这不是矛盾: 线程既是 CPU 共享的单位 (2a), 也是并发正确性的载体 (2c). 做题时按**问题问的是「谁跑」还是「跑得对不对」**来区分.

### 6.4 ILO3 与 ILO4 的差别 (易混)

| 维度 | ILO3 (Performance) | ILO4 (Practicability) |
|---|---|---|
| 动作 | **分析, 评估** (analyze, evaluate) | **运用, 开发** (apply, develop) |
| 产物 | 复杂度, 开销分析, 性能结论 | 能编译运行的程序 |
| 典型题 | 「Clock 与 LRU 的缺页次数比较」 | 「用 `pthread_mutex` 修好这段竞态代码」 |
| 对应评估 | Final 的计算/比较题 | Lab, PA |

**结论 (自拟)**: 同一知识点可以考成 ILO3 或 ILO4, 取决于题目要「算/评」还是「写」.

**证明思路**: 以锁为例. 问「自旋锁 (spin lock) 在单核上的问题」是评估 (ILO3); 问「把 `counter++` 放进临界区」是运用 (ILO4). 两者共享同一份机制知识, 只是要求的输出形态不同. $\blacksquare$

---

## 7. 教材与参考书 (p.12)

### 7.1 必读在线教材

**OSTEP** = *Operating Systems: Three Easy Pieces*, 作者 Remzi H. Arpaci-Dusseau 与 Andrea C. Arpaci-Dusseau, 免费在线: http://pages.cs.wisc.edu/~remzi/OSTEP/

**定义 7.1 (OSTEP 的三大主题 (three easy pieces))**: 全书按三条主线组织 — **虚拟化 (virtualization)** (CPU 与内存), **并发 (concurrency)**, **持久化 (persistence)** (I/O 设备与文件系统). 这三条与本课 ILO2a–2d 大体对应, 但**不完全等同**: OSTEP 把进程与 CPU 调度都放在 virtualization 下, 本课则把进程单列 (Lec04).

### 7.2 其他参考书 (p.12)

| 书 | 版次 / 出版 | 在本课中的用途 |
|---|---|---|
| Deitel et al., *Operating Systems* | 3rd, Prentice Hall | Lec03 指定读 §1.10–1.13 (架构部分) |
| Silberschatz et al., *Operating System Concepts* | 10th, John Wiley | 经典教材, 概念定义齐全 (恐龙书) |
| William Stallings, *Operating Systems: Internals and Design Principles* | 9th, Prentice Hall | 结构与设计视角 |
| Bovet et al., *Understanding the Linux Kernel* | 3rd, O'Reilly | 看 Linux 实现细节 |
| Russinovich et al., *Windows Internals* | 7th, Microsoft Press | Lec03 p.31 的 Windows 架构图出处 |
| 其他在线资源 | — | Moodle 的 Web references |

**结论 (自拟)**: 考试以 **slides + OSTEP** 为准; 其他书用于「同一个概念换个说法」时对照.

**证明思路**: slides 明确把 OSTEP 标为 required, 把其余标为 other references; 且 Lec03 的 required readings 直接给 OSTEP Ch.2 链接. 在开卷考试的时间压力下, 只有平时熟悉的表述才能快速定位, 因此主攻材料必须是 slides 与 OSTEP. $\blacksquare$

---

## 8. 考核结构 (p.13)

### 8.1 权重表

| 类别 | 权重 | 细分 | 次数 |
|---|---|---|---|
| 连续评估 (Continuous Assessment) | **50%** | 实验 (take-home lab exercises) | 4 次, 共 4% |
| | | 问题集 (problem-set assignments, PS) | 3 次, 共 18% |
| | | 编程作业 (programming assignments, PA) | 2 次, 共 28% |
| 期中 (midterm quiz) | **0%** | **无** | 0 |
| 期末 (final examination) | **50%** | 3 小时, **开卷** | 1 |

### 命题 8.1 — 权重恰好归一到 100%

- **假设**: 各分项权重如 p.13 所列, 且不做四舍五入.
- **结论**: $4\%+18\%+28\%=50\%$, 再加 Final $50\%$ 恰为 $100\%$.
- **证明**: 直接算术: $4+18=22$, $22+28=50$, $50+50=100$. $\blacksquare$
- **推论**: 连续评估与期末**各占一半**, 没有任何一项可以放弃; 且**没有期中**意味着连续评估的 50% 是学期中唯一的反馈来源.

### 命题 8.2 (自拟) — 及格线是一个线性约束

- **假设**: 连续评估得分率为 $c\in[0,1]$, 期末得分率为 $f\in[0,1]$; 总分按权重线性加权; 及格线为 50 分 (满分 100).
- **结论**: 及格 $\iff c+f\ge 1$. 等价地 $f\ge 1-c$.
- **证明**: 总分 $T=50c+50f=50(c+f)$. 要求 $T\ge 50$ $\iff$ $50(c+f)\ge 50$ $\iff$ $c+f\ge 1$ (两边同除以正数 50). $\blacksquare$
- **代入几个点**:

| 连续评估得分率 $c$ | 期末至少需要 $f$ | 含义 |
|---|---|---|
| $1.0$ | $0$ | 平时满分, Final 交白卷也及格 (但不可能拿高分) |
| $0.8$ | $0.2$ | 平时很强, Final 只要 20% |
| $0.7$ | $0.3$ | 常见目标线 |
| $0.5$ | $0.5$ | 两边都不能失手 |
| $0.2$ | $0.8$ | 平时几乎放弃, Final 要 80% |
| $0$ | $1.0$ | 只有满分才能及格 — 实际上不可能 |

- **为什么这张表重要 (证明思路)**: 由 $f\ge 1-c$ 直接看出 **$c$ 每提高 0.1, Final 的压力就降 0.1** (即 10 个百分点). 而 $c$ 由 lab 4%, PS 18%, PA 28% 组成, 其中 PA 占 28% — 所以「把 PA 做好」在数学上等价于「把 Final 的及格压力降掉一大半」. 这不是励志话, 是权重算术的结果. $\blacksquare$

### 命题 8.3 (自拟) — 每个小项的「单位权重」

- **假设**: 4 次 lab 均分 4%; 3 次 PS 均分 18%; PA1 与 PA2 分别为 15% 与 13% (见 p.16).
- **结论**: 单次 lab 值 $1$ 个百分点; 单次 PS 值 $6$ 个百分点; PA1 值 $15$ 个百分点; PA2 值 $13$ 个百分点.
- **证明**: lab: $4/4=1$; PS: $18/3=6$; PA 由 p.16 直接给出 $15$ 与 $13$; 校验 $15+13=28$ 与 p.13 的 28% 一致. $\blacksquare$
- **推论 (取舍)**: 一次 PS 的分量等于 **6 次 lab**; 一次 PA 的分量等于 **2.5 次 PS**. 若时间冲突, 按此比例分配精力.

### 8.2 期末是开卷 (open-book) 的含义

**定义 8.1 (开卷考试 (open-book examination))**: 允许携带教材, 讲义, 笔记等纸质或 (按考场规定) 电子资料进入考场的考试形式. 它降低**记忆**负担, 不降低**理解与速度**负担.

**结论 (自拟, 附证明思路)**: 开卷把考察重心从「记住定义」移到「在有限时间内找到并套用正确机制/算法」, 因此**索引能力**与**手算熟练度**才是决定分数的因素.

**证明思路**: 考试时长固定 3 小时, 题量与分值固定. 若某题需要「回忆定义」, 开卷可把这一步从分钟级降到秒级, 于是时间预算主要花在**计算与推理**上; 反过来, 若平时没做过手算 (如页替换, 银行家算法), 开卷也来不及现场推导. 所以开卷 **不改变**「必须练过」这一约束. $\blacksquare$
- **实践**: 讲义里凡有「算到底」的例子 (如后续页替换, 页表位数), 都要自己手算一遍; 只读不算等于没准备.

---

## 9. Slip day (迟交宽限) 政策 (p.14)

政策页: https://moodle.hku.hk/course/section.php?id=1603507

### 9.1 规则原文要点

| 规则 | 内容 |
|---|---|
| 适用范围 | **只**适用于 problem-set (PS) 与 programming assignment (PA) |
| 不适用 | **labs 不适用** |
| 总额度 | 每位学生 **5** 个 slip days |
| 用法 | 1 个 slip day = 把某个作业的截止日期**推迟 1 天** |
| 单次上限 | 同一作业最多推迟 **3 天** |
| 超额惩罚 | 额度用完后, 迟交仍会被批改, 但**每 1 个未被覆盖的迟交日罚 20%** |

**定义 9.1 (slip day)**: 预先分配给学生的「合法迟交天数」, 用来抵消迟交惩罚. 它不增加作业总分, 只把「迟交 $\to$ 扣分」的触发点往后推.

### 命题 9.1 (自拟) — 5 天额度不可能在 1 个作业上用完

- **假设**: 总额度 5 天, 单次最多 3 天.
- **结论**: 要用完 5 天, 至少需要 **2** 个作业; 若只用 2 个作业, 用满的方式是 $(3,2)$ 或 $(2,3)$.
- **证明**: 反设只用 1 个作业就用完 5 天, 则该作业被推迟 $5$ 天, 与「单次最多 3 天」矛盾 ($5>3$). 故至少 2 个作业. 两个作业时, 设分别为 $x,y$ 天, $x+y=5$ 且 $x,y\le 3$; 整数解只有 $(3,2)$ 与 $(2,3)$. $\blacksquare$
- **推论**: 5 天额度**天然是跨作业的**. 只想「留到最后一次大作业再用」在规则上做不到 (最多 3 天).

### 命题 9.2 (自拟) — 单次迟交超过 3 天时, 必然有未覆盖的天数

- **假设**: 某作业迟交 $d$ 天, 学生额度充足, 单次上限 3 天.
- **结论**: 被罚的天数为 $\max(0,\ d-3)$, 惩罚比例为 $0.2\max(0,d-3)$.
- **证明**: 额度最多覆盖 $\min(d,3)$ 天. 未覆盖天数 $=d-\min(d,3)=\max(0,d-3)$. 每天罚 20%, 故比例 $0.2\max(0,d-3)$. $\blacksquare$
- **代入**: $d=3$ 罚 0; $d=4$ 罚 20%; $d=5$ 罚 40%; $d=8$ 罚 100% (得 0 分).

### 命题 9.3 (自拟) — 额度应优先给「分值高」的作业 (交换论证)

- **假设**: 若某作业原可得 $s$ 分, 迟交 $d$ 天且无额度覆盖, 实得 $s(1-0.2d)$ (设 $0.2d\le 1$); 额度共 $K$ 天, 各作业迟交天数之和超过 $K$, 需要决定覆盖哪些天.
- **结论**: 最优策略是按作业**分值 $s$ 从大到小**分配额度; 即每一「额度天」都应换回尽可能大的 $0.2s$.
- **证明 (交换论证)**: 设方案 A 把某一天额度给了分值为 $s_1$ 的作业, 却让分值为 $s_2>s_1$ 的作业有一天未被覆盖. 交换这两天的归属, 得到方案 B. A 的总损失含 $0.2s_2$ (高分作业被罚) 而不含 $0.2s_1$; B 的总损失含 $0.2s_1$ 而不含 $0.2s_2$. 两方案其余部分相同, 故
  $$
  \text{损失}(A)-\text{损失}(B)=0.2s_2-0.2s_1=0.2(s_2-s_1)>0.
  $$
  即 B 严格更优. 反复交换即可消除所有「低分先覆盖」的逆序, 得到按 $s$ 降序的方案, 且每步都不变差. $\blacksquare$
- **注**: 这假设损失可加且只看分值; 现实中还要考虑「迟交天数是否超过 3 天上限」等约束, 但排序原则不变.

### 命题 9.4 (自拟) — 20% 的惩罚是「乘法」而不是「减法」

- **假设**: 作业满分 $W$ 分 (占总评), 学生原始得分率 $r$, 未覆盖迟交 $d$ 天.
- **结论**: 该作业对总评的贡献从 $rW$ 变为 $rW(1-0.2d)$; 损失为 $0.2\,d\,rW$, 与 $r$ 成正比.
- **证明**: 「罚 20%」按 slides 的措辞 graded but with a heavy penalty of 20% per uncovered day, 即分数乘以 $(1-0.2d)$ (在 $d\le5$ 时非负). 于是贡献 $rW\mapsto rW(1-0.2d)$, 差值 $rW-rW(1-0.2d)=0.2drW$. 因为 $r$ 是乘数, 原本得分越高, 绝对损失越大. $\blacksquare$
- **例 (算到底)**: 某 PS 权重 $W=6$ 分 (18% 的三分之一), 学生原本能拿满 $r=1$, 迟交 2 天且无额度:
  $$
  \text{实得}=6\times(1-0.2\times2)=6\times0.6=3.6\ \text{分},\qquad \text{损失}=2.4\ \text{分}.
  $$
  若他有 2 天额度并用了, 实得仍为 6 分, 损失 0. 所以「用额度」相对「被罚」严格更优 (相差 $2.4$ 分).

### 课堂练习 9.1 (自拟) — 额度分配算到底

- **题面**: 某学生 3 次 PS 各迟交 2 天, 共 6 个迟交日; 他有 5 个 slip days; 每次 PS 权重 6 分, 且他三次都能拿满. 问他最多能拿多少 PS 分? 最优怎么分配?
- **解**:
  1. 迟交总量 $2+2+2=6$ 天, 额度 5 天, 故恰有 **1 天**未被覆盖.
  2. 单次迟交 2 天 $\le 3$ 天, 不触发单次上限.
  3. 被罚的那次 PS: $6\times(1-0.2\times1)=6\times0.8=4.8$ 分; 另两次各 6 分.
  4. 合计 $6+6+4.8=16.8$ 分 (满分 18).
- **最优分配**: 三次权重相同, 任选一次留 1 天不覆盖即可; 若权重不同, 按命题 9.3 把未覆盖的那天留给**权重最低**的作业.
- **易错**: 以为「5 天额度能覆盖 6 天」; 或以为「每天罚 20 分」而不是「罚 20%」.

### 课堂练习 9.2 (自拟) — 单次上限的陷阱

- **题面**: 某学生把 PA1 (15 分) 迟交 5 天, 他有 5 天额度且尚未使用. 他实得多少 (设原本满分)?
- **解**: 单次最多覆盖 3 天, 未覆盖 $5-3=2$ 天, 惩罚 $0.2\times2=0.4$, 实得 $15\times(1-0.4)=15\times0.6=9$ 分, 损失 6 分. 剩余额度 $5-3=2$ 天.
- **要点**: 「有额度」不等于「额度能用在这 5 天上」; 单次上限是**独立约束**.

---

## 10. Teaching plan 与课程节奏 (p.15)

- p.15 只给了一个链接: https://moodle.hku.hk/pluginfile.php/6546718/mod_resource/content/3/C3230B-Teaching%20Plan.html
- 该页是 HTML 资源, **不是 PDF 内容**, 所以本文不复制周次表, 避免与 Moodle 上的最新版本不一致.
- `docs/文件结构参考.md` 给出的讲次骨架 (与技术主题的对应) 是:

| 讲次 | 主题 | 对应 ILO |
|---|---|---|
| Lec01 | Course overview | — |
| Lec02 | C programming | ILO4 预备 |
| Lec03 | Introduction | ILO1 |
| Lec04 | Process abstraction | ILO2a |
| Lec05 | Virtualize CPU | ILO2a, ILO3 |
| Lec06 | Scheduling | ILO2a, ILO3 |
| Lec07 | Thread concept | ILO2a, ILO2c |
| Lec08 | Synchronization | ILO2c |
| Lec09 | Deadlock | ILO2c |
| Lec10 | Process address space | ILO2b |
| Lec11 | Segmentation paging | ILO2b |
| Lec12 | Improve paging (TLB, multi-level) | ILO2b, ILO3 |
| Lec13 | Finding free page frame | ILO2b, ILO3 |
| Lec14 | Files and directories | ILO2d |

**结论 (自拟)**: 学期节奏是「两周工具与导论 $\to$ 四周 CPU 与并发 $\to$ 四周内存 $\to$ 一周文件 $\to$ 一周收尾」.

**证明思路**: 按上表把 14 讲按主题分块: Lec01–Lec03 是导论/工具; Lec04–Lec06 是进程与 CPU; Lec07–Lec09 是线程与并发; Lec10–Lec13 是内存; Lec14 是文件. 每块内部有依赖 (先抽象, 再机制, 再策略), 块间也有依赖 (没有进程抽象就无法讲地址空间). 所以顺序不是任意的, 而是依赖图的拓扑序. $\blacksquare$

**实践含义**: 若某周掉队, 优先补**块内前置** (如 Lec04 之于 Lec05–Lec06), 因为后续讲次默认你已掌握前置.

---

## 11. 两个编程作业 (p.16)

### 11.1 Ass 1 — Job Submission program (15%)

slides 的描述:

- 亲手实践设计并开发一个 **类 shell 的作业提交程序 (shell-like Job Submission program)**.
- 涉及**多个进程 (process)** 的执行与管理.
- 涉及**进程执行统计 (process execution statistics)** 的收集.

**定义 11.1 (shell)**: 读入用户输入的命令行, 创建子进程执行命令, 并等待其结束的交互式程序. 它本身不是内核的一部分, 而是**普通用户态程序** — 这一点常被误解.

**定义 11.2 (作业提交 (job submission))**: 把一组命令 (作业) 交给系统执行, 并跟踪每个作业的状态与资源用量的过程.

**为什么 shell 必须是用户态程序 (证明思路)**: shell 的功能是「读命令行, `fork`, `exec`, `wait`」, 这些全部是**系统调用**能完成的操作; 它不需要任何特权指令. 反过来, 若 shell 在内核态运行, 它解析用户输入时的任何 bug (缓冲区溢出, 空指针) 都会直接破坏内核, 违反 Lec03 的 protection 目标. 因此把 shell 放在用户态, 用系统调用边界隔离, 是保护与灵活的取舍结果. $\blacksquare$

**这个作业需要的能力 (与讲次的对应)**:

| 能力 | 需要的接口 | 对应讲次 |
|---|---|---|
| 创建子进程 | `fork` | Lec04 |
| 装入并运行另一个程序 | `exec` 族 | Lec04 |
| 等待子进程结束并取状态 | `wait` / `waitpid` | Lec04 |
| 统计执行时间 | `clock_gettime` / `times` / `wait4` 的 `rusage` | Lec05 (时间片与计时) |
| 处理 Ctrl-C 等信号 | `signal` / `sigaction` | Lec03 的 code example, Lec05 |

**下面是一个最小可运行的「外壳骨架」**, 它已经具备 Ass1 的核心三步 (fork $\to$ exec $\to$ wait) 与计时:

```c
#define _POSIX_C_SOURCE 200809L

#include <stdio.h>
#include <stdlib.h>
#include <sys/wait.h>
#include <time.h>
#include <unistd.h>

int main(int argc, char *argv[])
{
    struct timespec start;
    struct timespec end;
    pid_t pid;
    int status;

    if (argc < 2) {
        fprintf(stderr, "Usage: %s program [args...]\n", argv[0]);
        return EXIT_FAILURE;
    }

    clock_gettime(CLOCK_MONOTONIC, &start);   /* 计时起点: 单调时钟, 不受系统时间调整影响 */

    pid = fork();                             /* 复制出子进程 */
    if (pid < 0) {
        perror("fork");
        return EXIT_FAILURE;
    }
    if (pid == 0) {                           /* 子进程分支: fork 返回 0 */
        execvp(argv[1], &argv[1]);            /* 用新程序替换子进程映像; 成功则不返回 */
        perror("execvp");                     /* 走到这里说明 exec 失败 */
        _exit(127);                           /* 用 _exit 而不是 exit: 不刷父进程的 stdio 缓冲 */
    }

    if (waitpid(pid, &status, 0) < 0) {       /* 父进程阻塞, 直到子进程状态改变 */
        perror("waitpid");
        return EXIT_FAILURE;
    }

    clock_gettime(CLOCK_MONOTONIC, &end);
    double elapsed = (double)(end.tv_sec - start.tv_sec) +
                     (double)(end.tv_nsec - start.tv_nsec) / 1e9;

    printf("command : %s\n", argv[1]);
    printf("walltime: %.6f s\n", elapsed);
    if (WIFEXITED(status)) {                  /* 正常退出: 取低 8 位退出码 */
        printf("exit    : %d\n", WEXITSTATUS(status));
    } else if (WIFSIGNALED(status)) {         /* 被信号杀死 */
        printf("signal  : %d\n", WTERMSIG(status));
    }
    return EXIT_SUCCESS;
}
```

**参数与返回值**:

| 接口 | 参数 | 返回值 / 语义 |
|---|---|---|
| `fork()` | 无 | 父进程得子进程 PID ($>0$); 子进程得 $0$; 失败得 $-1$ 并设 `errno` |
| `execvp(file, argv)` | `file` 在 `PATH` 中查找; `argv` 以 `NULL` 结尾 | 成功**不返回**; 失败返回 $-1$ |
| `waitpid(pid, &status, 0)` | `pid` 为要等的子进程; `0` 表示无特殊选项 | 返回被回收的子进程 PID; 失败 $-1$ |
| `WIFEXITED` / `WEXITSTATUS` | `status` | 判断是否正常退出 / 取退出码 |
| `WIFSIGNALED` / `WTERMSIG` | `status` | 判断是否被信号终止 / 取信号号 |

**与考点的对应**: 这段代码同时是 Lec03 (系统调用, 模式切换), Lec04 (进程创建与 `fork` 返回值), Lec05 (`exec` 之后 PID 不变但映像变了) 的公共骨架. Ass1 在这三步之外要加的, 是**多个**作业的并发管理 (多个子进程, 非阻塞等待, 记录状态) 与统计汇总.

**运行例**:

```text
jobsh /bin/sleep 1
command : /bin/sleep
walltime: 1.002134 s
exit    : 0
```

### 11.2 Ass 2 — Compute-intensive multithread program (13%)

slides 的描述:

- 用 **Pthread** 库设计并开发**多线程 (multithread)** 程序, 获得动手经验.
- 涉及线程间的**同步 (synchronization)** 与**协调 (coordination)**.

**定义 11.3 (Pthread)**: POSIX Threads, IEEE 1003.1c 定义的线程 API, 在 Linux 上由 `libpthread` (现代 glibc 已并入 libc) 实现, 编译时加 `-pthread`.

**与后面讲次的对应**: Lec07 线程概念 (线程与进程的区别, 共享地址空间), Lec08 同步 (互斥锁, 条件变量, 信号量), Lec09 死锁 (锁顺序, 银行家算法). 本讲的 Lec02 §16 会给出 `threads.c` 与 `threads_mutex.c` 的完整对照, 那就是 Ass2 的最小原型.

**结论 (自拟)**: Ass1 考「进程 + 系统调用」, Ass2 考「线程 + 同步」, 两个作业恰好覆盖 ILO2a 与 ILO2c.

**证明思路**: Ass1 的需求 (执行并管理多个进程, 收集统计) 只能用进程创建/等待类接口实现; Ass2 的需求 (计算密集型 + 线程间协调) 只能用线程库与同步原语实现. 两者的接口集合不相交 (进程 API vs 线程 API), 因此分别对应两个 ILO 子项. $\blacksquare$

### 命题 11.1 (自拟) — 为什么 Ass1 的「统计」必须由父进程收集

- **假设**: 子进程执行任意程序, 父进程不修改该程序.
- **结论**: 父进程只能通过 `wait` 系列返回的 `status` 与 `rusage`, 或独立计时来获得子进程的执行信息; 不能要求子进程「自己上报」.
- **证明**: 被执行的程序是任意的 (`exec` 可以装入任何可执行文件), 它不会配合父进程写统计. 因此信息来源只剩两类: (i) 内核在子进程终止时交给父进程的状态 (`status`, `rusage`); (ii) 父进程自己在 `fork` 前与 `wait` 后读时钟. 除此之外没有第三方通道. $\blacksquare$
- **注**: 这也解释了为什么「作业提交程序」本质上是一个**围绕 `fork`/`exec`/`wait` 的状态机**.

---

## 12. 学术诚信 (Plagiarism) (p.17)

slides 的要点:

1. 抄袭 (plagiarism) 是**违纪 (disciplinary offense)**, 会招致纪律处分.
2. 会用**软件工具**对提交的作业查重.
3. 发现可疑个案会**约谈**要求解释.
4. 按**院系 (departmental) 指引**处理.

**定义 12.1 (抄袭 (plagiarism))**: 把他人的作品 (代码, 文字, 思路的具体表达) 当作自己的提交, 或未按要求标明来源的复用.

**结论 (自拟, 附证明思路)**: 「改改变量名, 换个循环写法」不能规避查重, 因为查重比对的是**结构**而不是**字面**.

**证明思路**: 代码相似度检测通常先做词法/语法归一化 (去掉注释, 空白, 重命名标识符), 再比较 token 序列或抽象语法树 (abstract syntax tree, AST) 的结构. 变量重命名与等价改写在这两步之后几乎不改变结构, 所以相似度仍然很高. 反之, 独立写出的代码即使功能相同, 结构也会因个人习惯而不同. 因此「洗稿式改写」在结构化比对下仍会被识别. $\blacksquare$
- **实践**: 讨论思路可以, 共享代码不行; 引用他人代码必须标明来源, 且课程作业通常**不允许**直接复用他人实现.

---

## 13. 如何达成学习目标 (p.18–19)

### 13.1 阅读与时间投入 (p.18)

slides 的要点:

- 多数主题讨论 mechanism 与 policy, 材料**技术性强, 含底层细节**, 需要投入时间理解.
- 课程提供 **reading list**; 课前**预习 (preview)** 对应章节效果最好.
- 建议每周**指定 6 到 7 小时**读讲义与指定阅读.
- 「Learn by exploring more about the OS systems」— 动手玩系统.

### 命题 13.1 (自拟) — 每周 6–7 小时在学期尺度上意味着什么

- **假设**: 一学期按 **13 个教学周**计; 每周投入 $6$ 到 $7$ 小时用于阅读讲义与指定章节; 课程共 14 个讲次 (见 §10).
- **结论**: 全学期阅读投入为 $78$ 到 $91$ 小时, 平均每讲约 $5.6$ 到 $6.5$ 小时.
- **证明**: 下界 $6\times13=78$; 上界 $7\times13=91$. 每讲平均: $78/14\approx5.57$, $91/14=6.5$. $\blacksquare$
- **推论**: 若每周只花 2 小时, 总量约 $26$ 小时, 不到建议值的三分之一; 这通常表现为「看得懂 slides, 但做不出手算题」. 时间投入不是道德要求, 而是**覆盖率的算术**.

### 13.2 课堂与作业习惯 (p.19)

slides 的要点:

- 课上**主动参与**, 有助理解就问; 课后也可以问.
- 作业与考试题**不会总是**直接对应你见过的例子 — 学习目标之一就是**把概念与原理用到新的/没见过的情况**.
- 作业**尽早开始**; 给自己留规划时间; 不要无效地「空转 (spinning your wheels)」; 卡住就问.
- 有效利用 **discussion forum** 做信息共享.

### 命题 13.2 (自拟) — 「题目不直接映射例题」使死记硬背失效

- **假设**: 考试题可能与课堂例题在情境, 数字, 组合方式上不同; 评分按「是否正确使用原理」给分.
- **结论**: 只记住例题的解题步骤 (而不理解每一步为何成立) 无法保证得分.
- **证明 (反证)**: 假设死记例题步骤 $S$ 足以得分. 若考题换了情境但原理相同, 仍可用 $S$ 的**原理层**迁移; 但死记者只掌握**字面层** $S$, 一旦输入结构改变 (例如页大小从 $2^{12}$ 改为 $2^{10}$), $S$ 的每一步就不再对应, 无法继续. 而 slides 明言题目不直接映射, 故存在这样的考题. 矛盾. 所以必须掌握原理层. $\blacksquare$
- **实践含义**: 每学一个算法, 自问三件事: 它的**输入输出**是什么, **每一步为什么正确**, **换个数字还能不能算**. 这正是本讲义在每个定义后附证明的原因.

---

## 14. 计算平台 (p.20)

| 选项 | 说明 | 适用 |
|---|---|---|
| Ubuntu 22.04 / 24.04 | 推荐的本机 Linux 发行版 (distribution) | 有 Linux 机器或双系统 |
| Department's Linux Servers | 系里的 Linux 服务器, 用 CS account 登录 | 不想装系统; 交作业 |
| **WSL 2** (Windows Subsystem for Linux version 2) | Windows 上的 Linux 子系统, 第 2 代 | Windows 用户 |
| Course's Docker Ubuntu image | 课程提供的 Docker 镜像, Windows 与 Apple 都能跑 | macOS 用户, 或想环境完全一致 |

详情页: https://moodle.hku.hk/course/section.php?id=1689298

**定义 14.1 (WSL 2)**: Windows 上运行**真实 Linux 内核**的轻量虚拟机 (virtual machine) 方案, 与 Windows 共享文件系统与网络, 但系统调用由真正的 Linux 内核处理.

**定义 14.2 (Docker 镜像 (image))**: 一个打包好的只读文件系统 + 启动配置; 运行它得到容器 (container), 其中环境与打包时完全一致.

### 命题 14.1 (自拟) — 本课代码要求「真 Linux 内核」, WSL 1 不够

- **假设**: 课程代码使用 `fork`, `exec`, `waitpid`, `pthread`, 信号, `/proc` 等 Linux/POSIX 接口; WSL 1 用**系统调用翻译层**把 Linux 调用转成 Windows 调用; WSL 2 跑真实 Linux 内核.
- **结论**: WSL 1 上可能出现「某些调用未实现或语义不同」的问题; WSL 2 与原生 Linux 行为一致.
- **证明思路**: 系统调用的语义由内核实现. WSL 1 必须为每个系统调用写一条到 Windows 的映射; 任何未映射或映射不精确的调用 (例如部分 `ioctl`, 信号语义, `fork` 的写时复制细节) 都会表现出差异. WSL 2 的内核就是 Linux, 因此这些语义由同一份内核代码保证. 由此, 只有 WSL 2 能保证与课程服务器一致. $\blacksquare$

### 14.1 环境自检 (在终端逐条运行)

```bash
uname -a                 # 内核名与版本; 应出现 Linux
gcc --version            # 编译器; 课程用 gcc
ldd --version            # C 库版本; Ubuntu 22.04/24.04 上是 glibc 2.35/2.39
nproc                    # 可用 CPU 核数, 影响 threads 示例的争用程度
getconf PAGE_SIZE        # 页大小, 通常是 4096, 与 Lec11 的分页计算直接相关
```

**参数与输出说明**:

| 命令 | 输出含义 | 为什么本课关心 |
|---|---|---|
| `uname -a` | 内核与架构 | 确认不是 macOS/Windows 原生, 否则 `fork` 示例行为不同 |
| `gcc --version` | 编译器版本 | C99 特性 (for 内声明) 是否默认可用的依据 |
| `ldd --version` | glibc 版本 | 决定 `_POSIX_C_SOURCE` 下哪些接口可见 |
| `nproc` | 逻辑核数 | 多线程示例是否真的并行, 还是只并发 |
| `getconf PAGE_SIZE` | 页大小 (字节) | 后续地址翻译题的数字来源 |

---

## 15. 获取 CS account (p.21)

slides 的说明: 新生 (new CS), 非 CS 学生, 交换生 (exchange student) 都要自行申请:

https://intranet.cs.hku.hk/csintranet/newstudent.jsp

**定义 15.1 (CS account)**: 计算机科学系分配的账号, 用于登录系里的 Linux 服务器, 访问课程资源, 提交作业.

**为什么必须申请 (证明思路)**: 课程明确列出 Department's Linux Servers 作为计算平台之一, 而登录服务器需要系账号; Moodle 账号是全校账号, 不能替代. 因此「有 Moodle 账号」不等于「能上机」. 若你的作业只在本地 Docker 里跑, 也应申请账号, 以便在服务器上验证「环境一致」这一假设. $\blacksquare$

**行动清单**:

1. 打开上面的链接, 按身份 (new CS / non-CS / exchange) 选择入口.
2. 记下用户名与初始密码, 首次登录后立即改密码.
3. 用 `ssh 用户名@服务器` 验证能登录 (服务器地址以 Moodle 公告为准).
4. 在服务器上跑一次 `gcc --version` 与 `uname -a`, 与 §14.1 的本地输出对照.

---

## 16. 综合自测 (自拟, Final 风格)

### 16.1 题 1: 权重与及格线

- **题面**: 某学生连续评估得分率 $c=0.62$. 若及格线 50 分, 他期末至少需要多少得分率 $f$? 若他期末实际 $f=0.45$, 总分多少?
- **解**: 由命题 8.2, $c+f\ge1$ $\Rightarrow$ $f\ge 1-0.62=0.38$. 实际总分 $T=50\times0.62+50\times0.45=31+22.5=53.5$ 分, 及格.
- **要点**: 先算「差多少」再算「总分」, 两步都用同一个线性式.

### 16.2 题 2: slip day 与单次上限

- **题面**: 学生有 5 个 slip days. PA1 (15 分) 迟 4 天, PS3 (6 分) 迟 1 天, 其余按时. 他最多能拿多少 (设都原本满分)? 最优分配是什么?
- **解**:
  1. PA1 迟 4 天, 单次最多覆盖 3 天 $\Rightarrow$ 必罚 1 天, 且用掉 3 个额度. 剩余额度 $5-3=2$.
  2. PS3 迟 1 天, 用 1 个额度覆盖, 不罚; 剩余 1 个额度.
  3. PA1 实得 $15\times0.8=12$ 分; PS3 得 6 分.
  4. 合计 $12+6=18$ 分 (两项满分合计 21 分).
- **最优性**: PA1 的 4 天中最多只能覆盖 3 天, 已用满; PS3 只需 1 天即可免罚, 值得用. 剩余 1 天无处可省 (没有别的迟交), 故这是最优.
- **易错**: 把 PA1 的 4 天全算成可用额度 (忽略单次上限), 得到「不罚」的错误结论.

### 16.3 题 3: 概念辨析

- **题面**: 判断: 「机制是『谁先跑』, 策略是『怎么切换』.」对还是错?
- **解**: **错**. 机制是「能做什么/用什么原语做」(如定时器中断 + 上下文切换的实现); 策略是「如何选择」(如谁先跑, 跑多久). 题干把两者对调了.
- **要点**: 记住 §5 的定义 5.1 与 5.2, 并各配一个例子.

### 16.4 题 4: 平台与工具

- **题面**: 为什么课程推荐 WSL 2 而不是 WSL 1? 用一句话回答并给出一个术语.
- **解**: 因为 WSL 2 运行**真实 Linux 内核**, 系统调用语义与课程服务器一致; WSL 1 依赖**系统调用翻译**, 部分接口缺失或语义不同.

---

## 17. 与后续讲次的接口

| 下一讲 | 本讲留下的接口 |
|---|---|
| Lec02 C programming | 课程要求会用 C 读 `fork` / `pthread` 代码; 本讲 Ass1/Ass2 的描述就是动机 |
| Lec03 Introduction | ILO1 的正式定义; OS 的两大功能 (资源管理器 + 接口) 在这里只是标题, 在 Lec03 展开 |
| Lec04–Lec09 | ILO2a/2c; Ass1 与 Ass2 分别对应进程与线程两条线 |
| Lec10–Lec13 | ILO2b; `getconf PAGE_SIZE` 得到的 4096 是所有分页计算的起点 |
| Lec14 | ILO2d; Ass1 的「统计」可能要用文件 I/O 记录结果 |

---

## 18. 常见错误

1. **把 lab 也算进 slip day**: 政策只覆盖 PS 与 PA, labs 迟交没有 slip day.
2. **以为 5 个 slip days 可以全用在一次作业上**: 单次最多 3 天 (命题 9.1).
3. **把「罚 20%」理解成「扣 20 分」**: 是分数乘以 $(1-0.2d)$, 与原始得分成正比 (命题 9.4).
4. **以为没有期中就可以前松后紧**: 连续评估已占 50%, 且它是 Final 压力的唯一缓冲 (命题 8.2).
5. **把 mechanism 与 policy 说反**: 机制 = 能做什么, 策略 = 如何选择.
6. **以为 shell 是内核的一部分**: shell 是用户态程序, 靠系统调用请内核做事.
7. **以为有 Moodle 账号就能上机**: 系里的 Linux 服务器要 CS account.
8. **把 WSL 1 与 WSL 2 混为一谈**: 只有 WSL 2 有真实 Linux 内核.
9. **忽视「by appointment」**: office hour 需要预约, 不是随时可去.
10. **把「开卷」理解成「不用练手算」**: 开卷只省记忆, 不省计算时间 ( §8.2).

---

## 19. 自检清单

- [ ] 能说出课程代码, 分班, 教师邮箱, 办公室, office hour 的完整信息.
- [ ] 能背出 50/50 的评估结构与 4 lab, 3 PS, 2 PA 的权重, 并算出 $c+f\ge1$ 的及格线.
- [ ] 能复述 slip day 的四条规则, 并算出一个「跨作业 + 单次上限」的例子.
- [ ] 能用一句话区分 mechanism 与 policy, 并各举一个 OS 例子.
- [ ] 能说出 ILO1–ILO4 的关键词, 以及 ILO2a–2d 各自对应哪些讲次.
- [ ] 能说出 OSTEP 的三条主线, 以及它在本课是 required 还是 optional.
- [ ] 能解释为什么 Ass1 偏进程, Ass2 偏线程, 并说出各自需要的核心接口.
- [ ] 能说明 WSL 2 与 WSL 1 的关键差别, 并列出 5 条环境自检命令.
- [ ] 能说出 CS account 的申请入口与用途.
- [ ] 能解释「题目不直接映射例题」对复习方式的影响.
