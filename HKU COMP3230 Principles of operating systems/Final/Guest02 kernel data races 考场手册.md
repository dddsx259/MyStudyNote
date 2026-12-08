# Guest02 内核数据竞争 (finding data races in the Linux kernel) — 考场手册

- **来源**: `Lec/Guest02 kernel data races/Guest02 kernel data races.pdf` (31 页, advanced topic)
- **定位**: advanced topic; 不在 Q2–Q7 四主题主线内, 但**范围写的是 all Lectures** → 可能以 **T/F 或短简答**出现
- **对应真题**: 无往年原题; 与 Lec07 (竞态)、Lec08 (锁/CV)、Guest01 (共享状态) 接口
- **一句话**: **数据竞争 (data race)** 需要三条件同时成立; 检测它不只靠「输入」, 还要靠**调度 (schedule)**; DCIGSE 用 **syscall pair + MRP + 定向调度**在真实内核里找并确认.

---

## 0. 一页速览

### 0.1 概念链

两个线程访问**重叠内存** + **至少一个写** + **可并发** → **数据竞争 (data race)** → 结果依赖交错 → 检测需要**输入 (input)** 与**调度 (schedule)** 两个维度 → 用 **系统调用对 (syscall pair)** 制造并发路径 → 观察 **可能竞争对 (may-race pair, MRP)** → **变异 (mutation)** 生成新 pair → **重放 (replay)** 内核状态 → **定向调度 (targeted scheduling)** 确认 → 分类 **有害 / 良性 (harmful / benign)**.

### 0.2 必背清单

1. **data race 三条件**: ①不同线程; ②访问**重叠内存**; ③至少一个**写**; ④可并发 (无同步).
2. **race condition ≠ data race**: 前者是「结果依赖交错」的**正确性**问题; 后者是「无同步的并发访存」这一**具体缺陷**.
3. 只加锁能消除数据竞争, 但**锁的粒度**决定是否还有逻辑竞态.
4. 检测的两个维度: **输入** (哪些路径跑) × **调度** (访问如何交错); 缺一不可.
5. 同一输入重跑多次, 交错可能不同; 因此需要「**重放 + 定向调度**」.
6. **MRP**: 在时间阈值 $\tau$ 内观察到的冲突访问对 — 不同线程 + 重叠内存 + 至少一个写.
7. 新 MRP 按**两个访问点的代码位置**去重; 调用栈区分同一位置的变体.
8. **DCIGSE 两阶段**: 输入生成 (syscall pair 变异) + 定向调度确认.
9. 结果示例: 8 个模块 × 24 小时 → **187 个唯一 data race**, 其中 **59 个有害**, **128 个良性**.
10. 良性例子: 内核 `ctxt` 计数在 `/proc/stat` 与调度器之间读写 — 无同步但可接受.

### 0.3 判据 / 阈值 / 口径

| 概念 | 判据 |
|---|---|
| data race | 不同线程 + 重叠内存 + ≥1 写 + 可并发 |
| MRP | 上述条件 + 两次访问间隔 $<\tau$ |
| 新 MRP | 两个**代码位置**的组合第一次出现 |
| 有害 race | 能导致错误状态/崩溃/安全问题 |
| 良性 race | 结果可接受 (如统计计数) |
| 检测成本 | 输入数 × 重试次数 (例: 100 × 10 = 1000 次运行) |

### 0.4 3 秒判断

| 看到 | 就答 |
|---|---|
| 「两个线程读同一变量」 | 不是 data race (无写) |
| 「两个线程写不同变量」 | 不是 data race (不重叠) |
| 「有锁就一定没有 race」 | 锁消除 data race; 逻辑竞态仍可能 |
| 「同一输入跑一次就够」 | 不够; 交错可能不同 |
| 「fuzz 找到的就一定是 data race」 | 要看是否满足三条件 |
| 「MRP 就是 data race 吗」 | 是**观察到**的候选, 还要确认 |
| 「良性 race 可以忽略」 | 可接受但仍是 race; 需分类 |

---

## 1. 术语表 (中英)

| 中文 | English (缩写) | 一句话定义 | 易混 / 注意 |
|---|---|---|---|
| 数据竞争 | data race | 不同线程并发访问重叠内存且至少一个写 | 与逻辑竞态不同 |
| 竞态条件 | race condition | 结果依赖执行交错 | 可由 data race 引起 |
| 交错 | interleaving | 多线程指令的执行顺序组合 | 调度决定 |
| 临界区 | critical section | 访问共享数据的代码段 | 需互斥 |
| 锁 | lock | 提供互斥的同步原语 | 粒度影响逻辑竞态 |
| 重叠内存 | overlapping memory | 两次访问的地址范围有交集 | 判 race 的必要条件 |
| 系统调用对 | syscall pair | 两条并行执行的系统调用序列 | 用来制造并发路径 |
| 变异 | mutation | 改写 syscall pair 以探索新路径 | 语义要保持一致 |
| 可能竞争对 | may-race pair (MRP) | $\tau$ 内观察到的冲突访问对 | 候选, 非最终结论 |
| 时间阈值 | time threshold ($\tau$) | 判定「接近」的时间窗 | 可动态调整 |
| 重放 | replay | 恢复内核状态后重跑 | 状态可能不同 |
| 定向调度 | targeted scheduling | 控制两访问的交错以确认 | 确认阶段核心 |
| 有害竞争 | harmful race | 能导致错误/崩溃/安全问题 | 需报告修复 |
| 良性竞争 | benign race | 结果可接受 (如统计) | 仍应记录 |

---

## 2. 机制详解

### 2.1 数据竞争的定义与三条件

- **Crux**: 并发程序里, 两个访存「谁先谁后」会改变结果, 但编译器/CPU 不保证顺序.
- **定义**: 两个线程访问**重叠内存**, **至少一个写**, 且**可并发** (没有同步建立先后) → **data race**.
- **例子 (p.2)**: 两线程各执行 `counter++`; 都为 0 时读, 都写 1 → 最终 1 而不是 2.
- **代价**: 未定义行为 (C/C++ 内存模型), 结果不可复现.
- **边界**: 全是读 → 不是 race; 不重叠 → 不是 race; 有锁/原子 → 不是 race.

### 2.2 ALSA 内核实例

- **场景 (p.3–6)**: 应用通过 `write_audio()` 提交音频; 音频中断 `handle_underrun()` 把 `stream->state` 置 `XRUN`.
- **冲突**: `write_audio()` 先读 `state` 判断, 再决定 `recover` 或 `transfer`; 若在「读之后」中断把状态改成 `XRUN`, 则路径判断基于**过期状态** → 该 recover 时去 transfer, 或反之.
- **修复 (p.7–8)**: 两条路径取**同一把 `stream->lock`**, `write_audio()` 从状态检查一直持锁到 transfer 结束.
- **边界**: 加锁解决 data race; 但锁的持有范围 (粒度) 仍影响性能与逻辑.

### 2.3 检测的两个维度

| 维度 | 控制什么 | 例子 |
|---|---|---|
| **输入 (input)** | 哪些代码路径被执行 | 两条 syscall 序列并行: 一个读文件、一个写文件 |
| **调度 (schedule)** | 两条路径的访问如何交错 | 中断在「读 state 之后、transfer 之前」触发 |

- **难点**: 同一输入多次运行, 交错可能不同; 想复现竞争要**重放状态 + 定向调度**.
- **成本 (p.16)**: 100 个输入 × 10 次尝试 = 1000 次运行; 有些输入根本造不出冲突.
- **结论**: 只做「输入 fuzz」不够, 必须同时控制**调度**.

### 2.4 MRP (may-race pair)

- **定义**: 在时间阈值 $\tau$ 内观察到的**冲突访问对**: ①不同线程; ②内存范围重叠; ③至少一个写; ④两次访问间隔 $<\tau$.
- **记录字段**: 两个访问点的**代码位置** (code site)、线程、时间.
- **去重**: DCIGSE 按**两个访问点的代码位置**分组; 同一位置的变体用**调用栈**区分.
- **用途**: MRP 是**候选**; 是否真有害要靠后续确认与分类.
- **边界**: $\tau$ 太大 → 误报多; $\tau$ 太小 → 漏报; 可**动态调整** (队列积压时减小 $\tau$).

### 2.5 DCIGSE 两阶段

1. **输入生成阶段**:
   - 维护一个 **syscall pair 语料库 (corpus)**;
   - **变异**: 随机重组/插入/删除调用, 保留语义一致;
   - **LLM 辅助语义变异**: 让模型在保持语义的前提下改写两条序列;
   - 保留能产生**新 MRP** 的 pair.
2. **定向调度与确认阶段**:
   - **重放内核状态** (重置 VM / 恢复最近历史);
   - **定位两个访问点**, 用调度器控制先后;
   - 同一语句可能被访问多次 → 记录尝试历史;
   - **优先尝试**更容易产生冲突的候选 (按历史结果分配尝试次数);
   - 确认后再分类 harmful/benign.

### 2.6 结果与分类

- **规模 (p.27–28)**: Linux 6.17, 8 个模块, 每模块 24 小时, 4 核 16 GB → **187 个唯一 data race**, **59 个有害**, **128 个良性**.
- **良性例 (p.29)**: `ctxt` 计数在调度器 (每 CPU) 与 `/proc/stat` 读者之间无同步; 读数可能略旧, 但语义可接受.
- **意义**: 不是所有 race 都要修; 但**必须分类**, 否则真 bug 被淹没.

---

## 3. 考点与辨析

### 3.1 考点清单

| 考点 | 题型 | 概率 | 答题落点 |
|---|---|---|---|
| data race 三条件 | T/F, 简答 | 中 | 重叠 + ≥1 写 + 并发 |
| data race vs race condition | 辨析 | 中 | 具体缺陷 vs 正确性问题 |
| 检测的两个维度 | 简答 | 中低 | input × schedule |
| MRP 定义 | 简答 | 低 | 冲突对 + 时间阈值 |
| 锁能否消除 race | T/F | 中 | 消除 data race; 逻辑竞态另说 |
| 良性 vs 有害 | 简答 | 低 | 分类, 不是所有都要修 |

### 3.2 辨析

1. **data race vs race condition**: data race 是「无同步的并发访存」这一具体缺陷; race condition 是更广的「结果依赖交错」. 有 data race 通常有竞态风险; 无 data race 也可能有逻辑竞态.
2. **锁 vs 原子操作**: 锁保护一段; 原子操作保护单个访存/更新. 二者都能消除 data race.
3. **MRP vs data race**: MRP 是**观察到**的候选 (还依赖 $\tau$), 不是最终判定.
4. **输入 fuzz vs 调度控制**: 前者决定「跑哪些路径」, 后者决定「如何交错」; 缺一不可.
5. **静态分析 vs 动态检测**: 静态看代码形状 (可能误报); 动态真跑 (受覆盖限制).
6. **良性 vs 有害**: 良性 race 结果可接受 (统计计数); 有害会导致错误/崩溃.
7. **检测 vs 确认**: 检测给候选; 确认要能**稳定复现**.
8. **ALSA 例的教训**: 检查与使用之间若被中断插入, 判断基于过期状态 → 锁要覆盖「检查 + 使用」.

### 3.3 常见错误

1. 认为两个线程读同一变量是 data race.
2. 认为访问不同变量也可能是 data race (不重叠就不是).
3. 认为加锁后一定没有逻辑竞态.
4. 认为同一输入跑一次就能发现 race.
5. 认为 MRP 就是已确认的 data race.
6. 认为 fuzz 找到的 bug 一定可复现.
7. 认为良性 race 不用记录.
8. 只做输入 fuzz, 不控制调度.
9. 把 $\tau$ 当成固定常量 (它可动态调整).
10. 认为静态分析可以替代动态确认.

---

## 4. 真题接口

### 4.1 映射

| 来源 | 关联点 | 本手册 |
|---|---|---|
| Lec07 | 竞态条件、`x++` 交错 | §2.1 |
| Lec08 | 锁、临界区、检查与使用 | §2.2 |
| Guest01 | 共享状态、错误路径与并发 | §2.6 |
| 2026 范围 | all Lectures → T/F 可能问 data race | §3.1 |

### 4.2 3 分钟答题模板 (race 分析)

1. 两个访问**是否不同线程**?
2. 地址范围**是否重叠**?
3. **是否至少一个写**?
4. **是否有同步**建立先后?
5. 若都满足 → data race; 再判**是否有害** + **如何修** (锁/原子/重排/复制).

### 4.3 英文答题句式

1. *A data race requires two threads to access overlapping memory, with at least one write and no synchronization.*
2. *Two reads, or accesses to disjoint objects, do not constitute a data race.*
3. *Detecting a data race requires controlling both the input and the thread schedule.*
4. *A may-race pair is a conflicting pair observed within a time threshold, so it is only a candidate.*
5. *Taking the same lock around the state check and the transfer eliminates the race on `stream->state`.*
6. *Not every race is harmful; benign races such as statistics counters may be acceptable, but they must still be classified.*
