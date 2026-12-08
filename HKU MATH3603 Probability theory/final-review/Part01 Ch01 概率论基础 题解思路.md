# Part01 Ch01 概率论基础 题解思路

> 生成: final-review skill | 课程: MATH3603 | 单元: Part01 (Ch01 Foundations of Probability) | 源: `tut/Tut01.pdf`, `tut/Tut01 sol.pdf`, `tut/Tut02.pdf`, `tut/Tut02 sol.pdf`; `assignment/Homework01.pdf`, `assignment/Homework01 official solution.pdf`; `test&quiz/Test01 past paper.pdf`; `docs/archives/previous/test&quiz/Test01 with solution.pdf`; `Lec/Lec01 probability theory lecture notes.pdf` Ch1 (印刷页 6–20 = 物理页 7–21); `final-review/PP01 2019-12-09 Final 中文解析.md` Q1
> 交叉核对: `final-review/Part01 Ch01 概率论基础 知识点.md` (节号 `§1 D*` / `§2 T*` 以它为准; 原知识点 §3 K1–K9 已并入本文 A1–A8, 见附录 B); `cheatsheet.md` Ch1; `题集/题集01 ch01 foundations.md` (只作覆盖对照, 不新增结论)
> 最后更新: 2026-12-06
> 覆盖: 技巧 / 题型 A1–A9 (每个配一道完整例题) + 证明 P1–P8; 附录逐题索引
> 考试范围: final 只考 Ch1–Ch4; 第 5 章泊松过程 `[范围外]`. 本文只写 Ch1, 凡属 Ch2–Ch4 的步骤只给 cross-ref, 不在此求解
> 性质说明: 本文是**技巧库 + 完整例题集**: 每个 A 条目 = 一个可迁移技巧 + 一道完整例题 (题目原文 / 中文翻译 / 逐步解析 / 为什么用这个技巧), 可以照着写进答卷; 同型题只在「变体」登记题号与一句话差异. 需要其余同型题的官方解答时看 `tut/* sol.pdf`, `assignment/Homework01 official solution.pdf`, 或 [PP01 2019-12-09 Final 中文解析](<PP01 2019-12-09 Final 中文解析.md>)

**编号约定**: `A{k}` = 一个技巧 / 题型条目, 每条 = 识别信号 + 技巧要点 + 核心步骤 + 一道完整例题; 同型题全部进 `变体`, 不重复解答. `P{k}` = 证明 archetype. 源题 ID 用 `Tut01 Q2(b)` / `HW1 Q4(ii)` / `Ex 1.3.5` / `PP01 Q1(c)` 的写法, 与附录一一对应.

## 0. 使用方法

1. **先定位, 再动笔**: 读题后先在 §1 / §2 的「识别信号」里找关键词, 30 秒内决定用哪个 A 或 P; 确定后再回头精读该条. 直接从头做题会掉进「每题都像新题」的错觉.
2. **每个 A 先读「技巧要点」, 再把「完整例题」限时做一遍**: 完整例题含题目原文、中文翻译、逐步解析与「为什么用这个技巧」, 是这种题的答卷模板; 同型的其余题只在「变体」里给出题号与一句话差异, 用于确认「我认得出它」, 不必逐题重算.
3. **证明题看 P, 计算题看 A**: Ch1 的证明题几乎都能在 P1–P8 里找到骨架; 若题目要求「证明某恒等式」, 优先考虑 A9 的逐点验证.
4. **与知识点文档的对应** (知识点文档已不设技巧节, 所有技巧只在本文件 §1):
   - A1–A3, A9 ← `§1 D1–D5`, `§2 T1–T4, T13`
   - A4–A5 ← `§1 D6–D7`, `§2 T6–T8`
   - A6 ← `§1 D8–D11`, `§2 T9–T12`
   - A7 ← `§1 D1–D3`
   - A8 ← `§2 T6`
   - P1–P8 ← `§2 T1, T3–T6, T10, T13`; 每条 P 的「来源」行给出讲义 / HW / Test 出处
5. **范围提示**: Ch1 在 final 里通常只占 5–10 分 (PP01 Q1(a)(b)(c) 共 9%), 但它是 Ch2–Ch4 的隐含前提. 复习优先级: A4 / A5 / A6 (计算主力) > P6 / P4 (证明主力) > A1–A3, A7–A9 (识别型).
6. **本 Part 计数**: 9 个技巧 / 题型条目 (每个配一道完整例题), 8 个证明 archetype, 30 道范围内源题 (43 个小问), 另 7 条 Ch2–Ch4 题作 cross-ref 登记.

---

## 1. 技巧与题型 (每个技巧一道完整例题)

### A1. 补事件 / 至少一个 (complement, "at least one")

- **技巧要点**: 题面出现「至少一个」「存在」「不全是」「没人」「一次都没」, 或正向枚举的情形数远多于反向时, 先算补事件. 用 De Morgan 把「至少一个发生」写成「全部不发生」的交, 在独立结构 (乘积空间 / 独立重复 / 有放回) 下直接乘出 $P(A^c)$, 最后取 $1-P(A^c)$; 若不独立, 转 A3 容斥或 A4 划分.
- **识别信号**: 题面出现「至少一个」「存在」「不全是」「一个都没有」「没人拿到」「靶被命中」「min / max」; 或正向枚举情形数远超反向.
- **第一步**: 用日常语言写出目标事件的**否定**, 再用 De Morgan 写成事件的交 / 并. 中文的否定范围先划清, 再动笔算.
- **核心步骤**:
  1. 设目标 $A$, 写 $A^c$; 用 $(\bigcup_iA_i)^c=\bigcap_iA_i^c$ 或 $(E\cup F)^c=E^c\cap F^c$ 把 $A^c$ 化成「全部不发生」.
  2. 算 $P(A^c)$: 若各块**独立** (乘积空间 / 有放回 / 独立重复), 直接乘; 若不独立, 转 A3 (容斥) 或 A4 (划分).
  3. 取 $P(A)=1-P(A^c)$, 并用端点 (令参数 $\to0$ 或 $\to1$) 与 $0\le P\le1$ 自查.
- **完整例题** (`Tut02 Q1(a)(b)`):
  - **题目** (原文): Bill and George go target shooting together. Both shoot at a target at the same time. Suppose Bill hits the target with probability $0.6$, where as George, independently, hits the target with probability $0.3$. (a) Given that exactly one shot hit the target, what is the probability that it's George's shot? (b) Given that the target is hit, what is the probability that George hit it?
  - **中文翻译**: Bill 与 George 一起去打靶, 两人同时各打一发. Bill 命中靶的概率是 $0.6$; George 独立地以概率 $0.3$ 命中. (a) 已知恰好一发命中靶, 这一发是 George 打中的概率是多少? (b) 已知靶被命中, George 打中它的概率是多少?
  - **解析**:
    1. 设 $B=\{$Bill 命中$\}$, $G=\{$George 命中$\}$. 题给 $P(B)=0.6$, $P(G)=0.3$, 且 $B\perp\!\!\!\perp G$. 于是四个交全部可算:
       $$P(B\cap G)=0.6\times0.3=0.18,\quad P(B\cap G^c)=0.6\times0.7=0.42,\quad P(B^c\cap G)=0.4\times0.3=0.12,\quad P(B^c\cap G^c)=0.4\times0.7=0.28 .$$
       四者之和 $=0.18+0.42+0.12+0.28=1$, 自查通过.
    2. (a): 「恰好一发命中」$=S_1=(B\cap G^c)\cup(B^c\cap G)$, 两块**互斥**, 故
       $$P(S_1)=0.42+0.12=0.54 .$$
       分子 $P(G\cap S_1)=P(G\cap B^c)=0.12$, 于是
       $$P(G\mid S_1)=\frac{0.12}{0.54}=\frac{2}{9}\approx0.222 .$$
    3. (b): 「靶被命中」$=S_1\cup S_2=B\cup G$, 其中 $S_2=\{$两发都中$\}$. 分母是**并**, 用补事件 + 独立 (这就是 A1 的核心一步):
       $$P(B\cup G)=1-P\bigl((B\cup G)^c\bigr)=1-P(B^c\cap G^c)=1-P(B^c)P(G^c)=1-0.4\times0.7=1-0.28=0.72 .$$
       (若走容斥: $P(B\cup G)=0.6+0.3-0.18=0.72$, 结果相同但要先算交.)
    4. 分子: 由 $G\subseteq B\cup G$ 得 $G\cap(B\cup G)=G$, 故
       $$P\bigl(G\cap(B\cup G)\bigr)=P(G)=0.3 ,$$
       这一步用单调性把分子直接读出来, 省掉一次容斥.
    5. 相除:
       $$P(G\mid B\cup G)=\frac{P(G)}{P(B\cup G)}=\frac{0.3}{0.72}=\frac{30}{72}=\frac{5}{12}\approx0.4167 .$$
    6. 对照 (a) 与 (b): 两问的分子都是 $P(G)=0.3$, 差别全在分母 —— (a) 的分母是「恰好一个」, 两块互斥直接相加 ($0.54$), 无需取补; (b) 的分母是「至少一个」, 是并, 要么取补要么容斥. **分母结构决定要不要用 A1**.
    7. 校验: $\frac{5}{12}\approx0.417>0.3=P(G)$ —— 「靶被命中」排除了「两人都脱靶」这一对 $G$ 不利的情形, 条件概率应被抬高, 方向合理; 且 $\frac{5}{12}\le1$.
    - 答案: (a) $\boxed{\frac{2}{9}}$; (b) $\boxed{\frac{5}{12}}$
  - **为什么用这个技巧**: (b) 的分母「靶被命中」是「至少一人命中」, 正向要分「恰好一发」与「两发都中」两类互斥情形再相加; 取补以后只剩「两人都脱靶」一种情形, 且由独立性直接乘出, 一步到位.
- **变体**:
  - `PP01 Q1(d)`: $X=\min(U_1,U_2)$, $\{X\ge s\}=\{U_1\ge s\}\cap\{U_2\ge s\}$, 由独立得 $(1-s)^2$, 故 $P(X<s)=2s-s^2$. 典型「min 取补, max 直接」. 本题 Ch1 侧只用到补事件 + 独立, 连续型的密度 / 分布计算 cross-ref Part02 `§2.3`.
  - `Tut02 Q3(b)`: 条件版本 —— 在给定 $B$ 的世界里取补: $P(\text{至少一石}\mid B)=1-\dfrac{P(A^c\cap B)}{P(B)}$, 得 $1-\frac{1001}{3876}=\frac{2875}{3876}\approx0.742$ (组合数见 A7).
  - `Tut01 Q4(a)(b)`: 「无人拿对」$=1-P(\bigcup_iA_i)$, 主解法在 A3.
  - `Ex 1.2.8`: 极端情形 —— 学到「答案在 $\{b,c,d\}$ 中」后 $P(\{a\}\mid\{b,c,d\})=0$, 说明信息可以把概率压到 0.
  - 生日问题 (经典同型, 无源题): $P(\text{至少两人同生日})=1-P(\text{全不同})=1-\prod_{i=0}^{n-1}\dfrac{365-i}{365}$; 与帽子问题一样, 是「至少一个」取补的标准例, 不必展开容斥.
- **易错**:
  - 「至少一个」的补是「**零个**」, 不是「恰好一个」; 「不全发生」的补是「全发生」.
  - 条件概率里取补只能对**被条件的那一侧**做: $P(A^c\mid B)=1-P(A\mid B)$ 对; $P(A\mid B)+P(A\mid B^c)\ne1$ (`§2 T5`).
  - 不独立时不能把 $P(\bigcap_iA_i^c)$ 拆成乘积, 必须转容斥或划分.
  - min / max 别混: $P(\min<s)$ 用补, $P(\max<t)$ 直接乘.
  - 中文的否定范围要先划清再动笔: 「不全是」= 「至少一个不是」, 不是「全都不是」; 「没人拿到」= 「零个人拿到」, 不是「不是人人拿到」.
- **关联**: `§2 T1(3)`, `T10`; PP01 Q1(d).

### A2. 互斥化 (disjointification)

- **技巧要点**: 要把「并」的概率写成「和」(证不等式, 或公理只对互斥列给可加性), 或把「重复直到某事件首次发生」按首次发生的时刻分块时用. 令 $F_1=E_1$, $F_i=E_i\cap\bigl(\bigcup_{j<i}E_j\bigr)^c$, 验证三件事 (两两互斥、并相同、$F_i\subseteq E_i$), 再用可数可加得等式、用单调性放大成 $\le\sum P(E_i)$.
- **识别信号**: 要把**并**的概率写成**和** (证不等式 / 公理只对互斥列给可加性); 「重复实验直到某事件首次发生」; 需要可数可加; 事件天然按「首次发生的时刻」分块.
- **第一步**: 给「并」中每个事件剪掉前面已发生的部分; 或者按「第 $n$ 次才发生」把目标事件切成互斥的块.
- **核心步骤**:
  1. 两种写法任选: (i) $F_1=E_1$, $F_i=E_i\cap\bigl(\bigcup_{j<i}E_j\bigr)^c$; (ii) 按时间 $F_n=O^{\,n-1}E$ ($O$ = 「本轮什么也没发生」).
  2. 验证三件事: $F_i$ 两两互斥; $\bigcup_iF_i=\bigcup_iE_i$ (两个方向都要证); $F_i\subseteq E_i$.
  3. 用可数 / 有限可加得 $P(\bigcup)=\sum P(F_i)$; 要不等式时再用 $F_i\subseteq E_i$ 换成 $\le\sum P(E_i)$.
- **完整例题** (`Tut01 Q2(a)(b)`):
  - **题目** (原文): Let $E$ and $F$ be mutually exclusive events in the sample place of an experiment with at least one of $P(E)$ and $P(F)$ being nonzero. (a) Suppose that the experiment is repeated until either event $E$ or event $F$ occurs. What does the sample space of this new super experiment look like? (b) Now we do not stop the experiment even if $E$ or $F$ occurs, and repeat it for infinitely many times. Show that the probability that event $E$ occurs before event $F$ is $\dfrac{P(E)}{P(E)+P(F)}$. Hint: Argue that the probability that the original experiment is performed $n$ times and $E$ appears on the $n$-th time is $P(E)\times(1-P(E)-P(F))^{n-1}$.
  - **中文翻译**: 设 $E$ 与 $F$ 是某实验样本空间中的互斥事件, 且 $P(E)$ 与 $P(F)$ 至少有一个非零. (a) 若把实验反复做, 直到 $E$ 或 $F$ 发生为止, 这个「超级实验」的样本空间长什么样? (b) 现在即使 $E$ 或 $F$ 发生也不停, 无限次重复下去; 证明 $E$ 先于 $F$ 发生的概率是 $P(E)/(P(E)+P(F))$. 提示: 论证「原实验做了 $n$ 次且第 $n$ 次才出现 $E$」的概率为 $P(E)\times(1-P(E)-P(F))^{n-1}$.
  - **解析**:
    1. 记 $p=P(E)$, $q=P(F)$, $O=(E\cup F)^c$ = 「本轮既非 $E$ 也非 $F$」, 则 $P(O)=1-p-q$. 由 $E,F$ 互斥, $p+q\le1$; 题设 $p,q$ 至少一个非零, 故 $p+q>0$.
    2. 先做 (a): 由于首次命中 $E$ 或 $F$ 即停, 新样本空间是**被截断**的列
       $$S=\{E,\ F,\ OE,\ OF,\ OOE,\ OOF,\ \ldots\},$$
       其中每一项都以 $E$ 或 $F$ 结尾. 它**不是** $\{E,F,OE,OF,\ldots\}$ 的无限延续 (不存在无限长的 $O$ 串). 这一步常被漏, 但它正是「互斥 + 穷尽」的检查: 各项互斥, 且并起来的概率为
       $$\sum_{n\ge1}(1-p-q)^{n-1}(p+q)=\frac{p+q}{p+q}=1 .$$
    3. 做 (b): 关键是按「$E$ 首次出现的时刻」把目标事件切成互斥块
       $$\{E\ \text{先于}\ F\}=\bigcup_{n\ge1}\{O^{n-1}E\},$$
       其中 $O^{n-1}E$ 表示前 $n-1$ 轮都是 $O$、第 $n$ 轮是 $E$. 各块互斥 (首次出现的时刻唯一), 并恰为目标事件 —— 两个方向都对: 任一块发生则 $E$ 在第 $n$ 轮先出现; 反之若 $E$ 先于 $F$, 取它出现的轮次 $n$ 即落入第 $n$ 块.
    4. 每块用乘法法则 (独立重复实验, 各轮条件概率相同): 
       $$P(O^{n-1}E)=P(O)^{n-1}P(E)=(1-p-q)^{n-1}p ,$$
       这就是提示给的式子.
    5. 可数可加 + 几何级数:
       $$P(E\ \text{先于}\ F)=\sum_{n\ge1}(1-p-q)^{n-1}p=p\sum_{m\ge0}(1-p-q)^{m}=\frac{p}{1-(1-p-q)}=\frac{p}{p+q}=\frac{P(E)}{P(E)+P(F)} .$$
    6. 收敛性与端点: 由 $p+q>0$ 得 $0\le1-p-q<1$, 几何级数收敛. 若 $p+q=1$ 则公比 $0$, 级数只剩首项, 公式给 $p/1=p$ (第一轮必出 $E$ 或 $F$, 正确); 若 $p=0$ 则公式给 $0$ (此时 $q>0$, $E$ 永不先于 $F$, 正确).
    - 答案: (a) $\boxed{S=\{E,F,OE,OF,OOE,OOF,\ldots\},\ O=(E\cup F)^c}$; (b) $\boxed{\dfrac{P(E)}{P(E)+P(F)}}$
  - **为什么用这个技巧**: 「$E$ 先于 $F$」是无限多个时刻的并集, 而 $\{E$ 在第 $n$ 轮出现$\}_{n\ge1}$ 彼此并不互斥, 不能直接相加; 按「首次出现」剪成互斥块后, 每块是独立重复实验的一个乘积, 可数可加就把问题变成一个几何级数.
- **变体**:
  - `Tut01 Q3` (可数 Boole): 同一构造 $F_i=E_i\setminus\bigcup_{j<i}E_j$, 结论是不等式 $\le\sum P(E_i)$ —— 完整骨架见 P7.
  - `HW1 Q3` (有限 Boole): 同上, 有限版; hint 直接给的就是 $F_i=E_i\cap\bigl(\bigcap_{j<i}E_j^c\bigr)$.
  - `Tut01 Q4(b)`: 容斥里的「至少一个」也是把并拆成「恰好 $k$ 个同时发生」的对称块, 见 A3.
  - `HW1 Q1`: 归纳步里 $C\cap A_n=\bigcup_{i\le n-1}(A_i\cap A_n)$ 是分配律 + 分块, 见 P4.
- **易错**:
  - $F_i$ 必须相对**前面所有**事件取补, 不能只减 $E_{i-1}$.
  - $\bigcup_iF_i=\bigcup_iE_i$ 的两个方向都要写; 只用「显然」会被扣分 (官方解都写了两向).
  - 等比级数求和前先确认 $0\le1-p-q<1$; 若 $p+q=1$ 级数只剩首项, 公式仍对; 若 $p=q=0$, 公式成 $0/0$, 需单独说「该事件概率为 0」.
  - $F_i\subseteq E_i$ 是把等式换成不等式 $\le\sum P(E_i)$ 的**唯一**依据, 必须点明; 若只想说「$F_i$ 与 $E_i$ 差一个零概率集」, 那要单独论证.
- **关联**: `§2 T13`; `§2 T1(2)`.

### A3. 容斥 + 对称计数 (inclusion–exclusion with symmetric intersections)

- **技巧要点**: 「至少一个」且各事件**地位对称** (帽子 / 配对 / 生日 / 至少一对相同), 任意 $k$ 个事件同时发生的概率只依赖 $k$ 时用. 先算指定的 $k$ 个同时发生的概率 $p_k$, 再代入对称化容斥 $\sum_{k=1}^{n}(-1)^{k+1}\binom{n}{k}p_k$; 若要「一个都没有」就取补, 得 $\sum_{k=0}^{n}(-1)^{k}\binom{n}{k}p_k$ ($p_0=1$).
- **识别信号**: 「至少一个」且各事件**地位对称** (帽子 / 配对 / 生日 / 至少一对相同 / 至少一人拿到自己的东西); 任意 $k$ 个事件同时发生的概率只依赖 $k$.
- **第一步**: 定义 $A_i$ (第 $i$ 个对象「中招」), 并声明对称性: $p_k:=P(\text{指定的 }k\text{ 个 }A_i\text{ 同时发生})$ 与选哪 $k$ 个无关.
- **核心步骤**:
  1. 定义事件族 $A_1,\ldots,A_n$, 写清样本空间与等可能性.
  2. 算 $p_k$: 固定 $k$ 个后数剩下的自由排列 / 自由选取, 得 $p_k$ (本题 $=(n-k)!/n!$).
  3. 代入对称化容斥 $P\bigl(\bigcup_iA_i\bigr)=\sum_{k=1}^{n}(-1)^{k+1}\binom{n}{k}p_k$.
  4. 若要「一个都没有」, 取补: $P\bigl(\bigcap_iA_i^c\bigr)=\sum_{k=0}^{n}(-1)^k\binom{n}{k}p_k$ (约定 $p_0=1$).
  5. 用小 $n$ 校验: $n=1$ 应给 $p_1$; $n=2$ 应回到 $2p_1-p_2$.
- **完整例题** (`Tut01 Q4(a)(b)`):
  - **题目** (原文): There are $n$ people in a room and each of them owns a hat. Now each person throws his hat into the center of the room, and the hats are then randomly returned to the people so that each person receives one hat. Assume that all possible assignments of hats to people are equally likely. (a) If $n=2$, what is the probability that no person gets his own hat back? (b) For general $n$, what is the probability that no person gets his own hat back?
  - **中文翻译**: 房间里有 $n$ 个人, 每人有一顶帽子. 每人把帽子扔到房间中央, 然后随机把帽子发还, 使每人恰好得到一顶. 假设「帽子到人」的所有分配方式等可能. (a) $n=2$ 时, 无人拿回自己帽子的概率是多少? (b) 对一般的 $n$, 无人拿回自己帽子的概率是多少?
  - **解析**:
    1. 样本空间: 帽子到人的一一对应, 即 $n!$ 个排列, 全部等可能 (这就是 A7 的「有序可分辨」口径: 人有身份, 帽子有主人).
    2. (a) $n=2$: 只有两个排列 $(1,2)$ 与 $(2,1)$; 前者两人都拿对, 后者无人拿对. 等可能, 故
       $$P(\text{无人拿对})=\frac{1}{2} .$$
    3. (b) 令 $A_i=\{$第 $i$ 人拿到自己的帽子$\}$, $i=1,\ldots,n$. 目标事件是「一个都没发生」$=\bigl(\bigcup_{i=1}^{n}A_i\bigr)^c$.
    4. 算对称交: 固定 $k$ 个指定的人 $i_1<\cdots<i_k$ 都拿对后, 剩下 $n-k$ 顶帽子任意分给剩下 $n-k$ 人, 共 $(n-k)!$ 种, 故
       $$P(A_{i_1}\cap\cdots\cap A_{i_k})=\frac{(n-k)!}{n!},\qquad 1\le k\le n .$$
       这个值与「选哪 $k$ 个人」无关 —— 对称性成立, 记 $p_k=\dfrac{(n-k)!}{n!}$ (约定 $p_0=1$).
    5. 对称化容斥 (交集项共 $\binom{n}{k}$ 个, 每个同值):
       $$P\Bigl(\bigcup_{i=1}^{n}A_i\Bigr)=\sum_{k=1}^{n}(-1)^{k+1}\sum_{i_1<\cdots<i_k}P(A_{i_1}\cap\cdots\cap A_{i_k})=\sum_{k=1}^{n}(-1)^{k+1}\binom{n}{k}\frac{(n-k)!}{n!}=\sum_{k=1}^{n}\frac{(-1)^{k+1}}{k!},$$
       最后一步因为 $\binom{n}{k}\dfrac{(n-k)!}{n!}=\dfrac{n!}{k!(n-k)!}\cdot\dfrac{(n-k)!}{n!}=\dfrac{1}{k!}$.
    6. 取补:
       $$P(\text{无人拿对})=1-P\Bigl(\bigcup_{i=1}^{n}A_i\Bigr)=1-\sum_{k=1}^{n}\frac{(-1)^{k+1}}{k!}=\sum_{k=0}^{n}\frac{(-1)^{k}}{k!}\ \longrightarrow\ e^{-1}\approx0.368 .$$
    7. 小 $n$ 校验 (必须做, 符号与组合系数最容易错): $n=1$ 给 $1-1=0$; $n=2$ 给 $1-1+\frac12=\frac12$, 与 (a) 一致; $n=3$ 给 $1-1+\frac12-\frac16=\frac13$, 而 $3!=6$ 个排列中错排有 $2$ 个, $\frac26=\frac13$, 一致.
    8. 顺带 (官方解 Remark): 错排数 $D_n=n!\sum_{k=0}^{n}\dfrac{(-1)^k}{k!}$, 且 $D_n$ 是 $n!/e$ 最近的整数.
    - 答案: (a) $\boxed{\dfrac{1}{2}}$; (b) $\boxed{\displaystyle\sum_{k=0}^{n}\frac{(-1)^{k}}{k!}\ \to\ e^{-1}}$
  - **为什么用这个技巧**: 「无人拿对」是「至少一人拿对」的补, 而后者是 $n$ 个高度重叠事件的并, 直接把概率相加必然重复计数; 但这些事件完全对称 —— 任意 $k$ 个同时发生的概率只依赖 $k$, 于是容斥里 $\binom{n}{k}$ 个同值项塌缩成一项, 公式才可算.
- **变体**:
  - `HW1 Q1`: 一般容斥的**证明**, 见 P4 (归纳 + 指示变量两条路).
  - `Tut01 Q4(a)`: $n=2$ 的枚举版, 也是 (b) 的校验.
  - `Ex 1.3.4`: 三个事件的「对称化」退化为逐个查 4 条乘积 (两两 + 三重), 见 A6.
- **易错**:
  - 符号 $(-1)^{k+1}$; 组合系数是 $\binom{n}{k}$, 不是 $n!/(n-k)!$ (后者是「有序」, 会把同一组数多次).
  - $p_k$ 是「**指定**的 $k$ 个」, 不是「某 $k$ 个」; 后者已含 $\binom{n}{k}$.
  - 忘掉最后一步取补 (题目问「无人」, 容斥算的是「至少一人」).
  - 最终答案必须 $\in[0,1]$: 「无人拿对」$n=1$ 给 $1-1=0$, $n=2$ 给 $\frac12$, $n=3$ 给 $1-1+\frac12-\frac16=\frac13$, 都可心算校验.
- **关联**: `§2 T4`.

### A4. 选划分 + 全概率 (choose the right partition + total probability)

- **技巧要点**: 结果依赖「处在哪一类」而类别本身带概率, 或题目分两阶段 (随机选一个再抽) 时用. 先找**第一层随机性**写成划分, 验三件事 (互斥、穷尽、每块概率 $>0$), 再写 $P(E)=\sum_jP(F_j)P(E\mid F_j)$, 每一项在「缩小后的世界」里单独算.
- **识别信号**: 分层数据 —— 各来源的比例 (先验) + 各来源下结果的条件概率 (似然), 求结果的总概率; 「随机选一个 __ 再 __」; 结果依赖「处在哪一类」; 需要算 Bayes 的分母.
- **第一步**: 找**第一层随机性** (哪个瓮 / 哪台机器 / 哪一天 / 吃掉几颗), 写成划分, 并验三件事: 互斥、穷尽、每块概率 $>0$.
- **核心步骤**:
  1. 定划分 $F_1,\ldots,F_n$ (最常用 $\{B,B^c\}$).
  2. 写 $P(E)=\sum_{j=1}^{n}P(F_j)P(E\mid F_j)$.
  3. 每个 $P(E\mid F_j)$ 在「缩小后的世界」里单独算 (此时 $F_j$ 已发生, 其余信息照用).
  4. 自查: $0\le P(E)\le1$; 各项和若 $>1$ 说明块有交, 若 $<1$ 说明漏块; 能与直接枚举对上更好.
- **完整例题** (`Tut02 Q3(a)`):
  - **题目** (原文): A bowl contains twenty cherries, exactly fifteen of which have had their stones removed. A greedy pig eats five whole cherries, picked randomly, without any remarks on the presence or absence of the stones. Subsequently, a cherry is picked randomly from the remaining fifteen. (a) What is the probability that this cherry contains a stone?
  - **中文翻译**: 碗里有 20 颗樱桃, 其中恰好 15 颗已去核. 一头贪吃的猪随机挑 5 颗整颗吞下 (不管有没有核). 随后从剩下的 15 颗中随机取一颗. (a) 这颗带核的概率是多少?
  - **解析**:
    1. 找第一层随机性: 「猪吃到了几颗带核的」决定了剩下的球里带核的比例. 令 $A_i=\{$猪吃掉的 5 颗中有 $i$ 颗带核$\}$, $i=0,1,\ldots,5$.
    2. 验划分: $A_i$ 两两互斥 (吃到的带核颗数唯一), 并为全样本空间 (只会是 $0$–$5$ 之一), 每个 $P(A_i)>0$. 概率用超几何计数:
       $$P(A_i)=\frac{\dbinom{5}{i}\dbinom{15}{5-i}}{\dbinom{20}{5}},$$
       分子 = 「从 5 颗带核里选 $i$ 颗」$\times$「从 15 颗无核里选 $5-i$ 颗」, 分母 = 从 20 颗里选 5 颗.
    3. 每个条件概率在缩小后的世界里算: 猪吃掉 $i$ 颗带核后, 剩 15 颗中有 $5-i$ 颗带核, 故
       $$P(B\mid A_i)=\frac{5-i}{15},\qquad B=\{\text{取到的这颗带核}\}.$$
    4. 全概率:
       $$P(B)=\sum_{i=0}^{5}P(A_i)P(B\mid A_i)=\frac{1}{15}\sum_{i=0}^{5}(5-i)\frac{\dbinom{5}{i}\dbinom{15}{5-i}}{\dbinom{20}{5}} .$$
    5. 算这个和 (用 $i\dbinom{5}{i}=5\dbinom{4}{i-1}$ 与 Vandermonde $\sum_i\dbinom{5}{i}\dbinom{15}{5-i}=\dbinom{20}{5}$):
       $$\sum_{i=0}^{5}i\binom{5}{i}\binom{15}{5-i}=5\sum_{j=0}^{4}\binom{4}{j}\binom{15}{4-j}=5\binom{19}{4},$$
       故整个分子和 $=5\binom{20}{5}-5\binom{19}{4}=5\Bigl(\binom{20}{5}-\binom{19}{4}\Bigr)$. 代入
       $$P(B)=\frac{5}{15}\cdot\frac{\binom{20}{5}-\binom{19}{4}}{\binom{20}{5}}=\frac{1}{3}\Bigl(1-\frac{\binom{19}{4}}{\binom{20}{5}}\Bigr)=\frac{1}{3}\Bigl(1-\frac{1}{4}\Bigr)=\frac{1}{4},$$
       最后一步用 $\binom{20}{5}=\frac{20}{5}\binom{19}{4}=4\binom{19}{4}$.
    6. **更快的等价写法** (官方解 Alternative): 把 20 颗樱桃随机排成一列, 猪吃前 5 颗, 被抽的是第 6 颗. 由对称性, 每颗 (每个位置) 带核的概率都是 $\frac{5}{20}$, 故
       $$P(B)=\frac{5}{20}=\frac{1}{4} .$$
       两法同源: 「划分 + 全概率」本质是把「先吃后抽」换成「排队后看固定位置」, 对称性替你做完了求和.
    - 答案: (a) $\boxed{\dfrac{1}{4}}$
  - **为什么用这个技巧**: 取到的这颗带核与否, 强依赖「猪吃掉了多少颗带核的」, 而后者是随机的; 把「猪吃到 $i$ 颗」当划分, 每一块里剩余比例是确定的常数, 全概率再把各块按概率加权. 若直接算, 要对「哪些带核的还在」做组合求和 —— 那正是全概率在做的事.
- **变体**:
  - `HW1 Q4(i)`: 两厂尺子, $P(I)=\frac23$, $P(D\mid I)=\frac15$, $P(D\mid II)=\frac1{20}$; 划分 $\{I,II\}$ 给 $P(D)=\frac15\cdot\frac23+\frac1{20}\cdot\frac13=\frac{3}{20}$, 故合格率 $\frac{17}{20}$. 与 A5 的 (ii) 共用同一张表.
  - `Ex 1.2.7`: 两瓮取球的分母 $P(W)=P(H)P(W\mid H)+P(T)P(W\mid T)=\frac{67}{198}$, 是 Bayes 的「分母半张表」.
  - `Tut02 Q1(a)`: 「恰好一个命中」按互斥两块 $\{G\cap B^c\}$, $\{B\cap G^c\}$ 相加, 是划分的退化版 (每块概率直接乘积); 数值已在 A1 完整例题里算出 ($\frac{2}{9}$), 这里只登记它的划分结构.
  - `Tut02 Q3(b)`: 同题第二小问 —— 已知这颗带核, 反推「猪至少吃到一颗带核」; 属于「已知结果反推来源」的取补版, 归 A1 变体 (条件内取补) 与 A5 (后验), 数值 $\frac{2875}{3876}\approx0.742$ 见 A1 变体, 本例题不再展开.
  - `旧 Test01 Q3(a)` (`docs/archives/previous/test&quiz/Test01 with solution.pdf`): 有放回抽球, 令 $P_n=P(\text{第 }n\text{ 次为止白球数为偶})$. 按第 $n$ 次的奇偶划分得
    $$P_{n+1}=\frac{r}{w+r}P_n+\frac{w}{w+r}(1-P_n)=\alpha+(1-2\alpha)P_n,\qquad \alpha=\frac{w}{w+r}.$$
    这是「全概率 + 一步递推」的标准型; (b) 解等比得 $P_{n+1}=\frac12+\frac12(1-2\alpha)^{n+1}\to\frac12$. 递推求解只是代数, 建模部分完全在 Ch1; 若想用 Markov 链语言重述, cross-ref Part04 (`§4.2`).
- **易错**:
  - 划分**不互斥**: 例如按「甲中」「乙中」分块, 交集被算两遍, 和 $>1$.
  - **漏块**: 例如忘了「都没中」「第三类来源」, 和 $<1$.
  - 把 $P(E\mid F_j)$ (似然, 题目给) 与 $P(F_j\mid E)$ (后验, 待求) 混用.
  - 某块 $P(F_j)=0$ 时该项必须整项删掉, 不能写 $0\cdot P(E\mid F_j)$ (后者未定义).
  - 两阶段顺序搞反 (先选后抽 vs 先抽后猜).
- **关联**: `§1 D7`, `§2 T7`.

### A5. Bayes 表格 (Bayes table / posterior by table)

- **技巧要点**: 已知结果反推来源 (已知抽到次品 / 检测阳性 / 是白球 / 某人被处死, 问它来自哪一类), 且来源 $\ge2$ 或数据容易混时用. 列三列表: 行 = 来源, 列 = 先验 $P(F_j)$、似然 $P(E\mid F_j)$、乘积 $P(F_j)P(E\mid F_j)$; 乘积列之和就是 $P(E)$ (等于顺手做了一次 A4), 目标后验 = 所求行的乘积 / 分母.
- **识别信号**: 「已知结果, 反推来源」—— 已知抽到次品 / 已知检测阳性 / 已知是白球 / 已知某人被处死, 问它来自哪一类; 来源 ≥2 或数据容易混.
- **第一步**: 画三列表: 行 = 来源 $F_j$; 列 = 先验 $P(F_j)$、似然 $P(E\mid F_j)$、乘积 $P(F_j)P(E\mid F_j)$.
- **核心步骤**:
  1. 填表 (「先验 × 似然」一列是核心, 分母就是它的和).
  2. 分母 $=\sum_jP(F_j)P(E\mid F_j)=P(E)$ (这一步等于做了一次 A4).
  3. 目标 $=$ 所求那一行的乘积 $/$ 分母.
  4. 校验: 所有后验之和 $=1$; 每个后验 $\le1$; 与似然比较, 差得离谱就回查先验 (基率).
- **完整例题** (`HW1 Q4(i)(ii)`):
  - **题目** (原文): Only two factories produce rulers. $20$ percent of the rulers from factory I and $5$ percent from factory II are defective. Factory I produces twice as many rulers as factory II each week. (i): What is the probability that a ruler, randomly chosen from a week's production, is satisfactory? (ii): If the chosen ruler is defective, what is the probability that it came from factory I?
  - **中文翻译**: 只有两家工厂生产尺子. 工厂 I 的产品有 $20\%$ 不合格, 工厂 II 的产品有 $5\%$ 不合格. 每周工厂 I 的产量是工厂 II 的两倍. (i) 从一周的产量中随机取一把尺子, 它合格的概率是多少? (ii) 若取到的尺子不合格, 它来自工厂 I 的概率是多少?
  - **解析**:
    1. 定事件与先验: $F_1=\{$来自工厂 I$\}$, $F_2=\{$来自工厂 II$\}$, $D=\{$不合格$\}$. 「I 的产量是 II 的两倍」$\Rightarrow$
       $$P(F_1)=\frac{2}{3},\qquad P(F_2)=\frac{1}{3},$$
       $\{F_1,F_2\}$ 是划分 (互斥 + 穷尽 + 两块正概率).
    2. 题给的似然: $P(D\mid F_1)=20\%=\dfrac{1}{5}$, $P(D\mid F_2)=5\%=\dfrac{1}{20}$.
    3. 填表 (A5 的全部机械工作, 乘积列通分成 $/60$ 便于相加):

  | 来源 $F_j$ | 先验 $P(F_j)$ | 似然 $P(D\mid F_j)$ | 乘积 $P(F_j)P(D\mid F_j)$ |
  |---|---|---|---|
  | I | $2/3$ | $1/5$ | $2/15=8/60$ |
  | II | $1/3$ | $1/20$ | $1/60$ |
  | 合计 | $1$ | — | $9/60=3/20$ |

    4. 分母行 = 全概率 (T7): $P(D)=\dfrac{2}{15}+\dfrac{1}{60}=\dfrac{8+1}{60}=\dfrac{9}{60}=\dfrac{3}{20}$. 这就是 (i) 的补:
       $$P(\text{合格})=1-P(D)=1-\frac{3}{20}=\frac{17}{20},$$
       即 (i) 的答案 —— 它其实是 A4 的一次全概率, 这张表顺手做完了.
    5. (ii) 是后验: 取 I 行的乘积除以分母
       $$P(F_1\mid D)=\frac{P(F_1)P(D\mid F_1)}{P(D)}=\frac{2/15}{3/20}=\frac{2}{15}\cdot\frac{20}{3}=\frac{40}{45}=\frac{8}{9}.$$
    6. 校验: $P(F_2\mid D)=\dfrac{1/60}{3/20}=\dfrac{1}{60}\cdot\dfrac{20}{3}=\dfrac{1}{9}$; 两者和 $\dfrac89+\dfrac19=1$ ✓, 每个都 $\le1$ ✓.
    7. 读法 (为什么不是 $\frac45$): 若只比似然 $\frac15$ 与 $\frac1{20}$, 会得「次品里 I 占 $\frac45$」; 但 I 的产量还是 II 的两倍, 先验把这个比例进一步推到 $\frac89$. 忽略先验就是基率谬误.
    - 答案: (i) $\boxed{\dfrac{17}{20}}$; (ii) $\boxed{\dfrac{8}{9}}$
  - **为什么用这个技巧**: 题面给的是「先验 (产量比) + 似然 (各厂次品率)」, 求的是反向的「已知不合格, 来自哪厂」; 三列表把两类数据分开摆在两列, 乘积列之和自动等于全概率, 从结构上避免把 $P(D\mid F_1)=\frac15$ 与 $P(F_1\mid D)=\frac89$ 混起来.
- **变体**:
  - `Ex 1.2.7`: 表行 $H,T$: 乘积 $\frac19=\frac{22}{198}$ 与 $\frac{5}{22}=\frac{45}{198}$, 分母 $\frac{67}{198}$, 故 $P(H\mid W)=\frac{22}{67}\approx0.328$; 而 $P(W\mid H)=\frac29\approx0.222$, 两者不同.
  - `Tut02 Q2` (三囚犯 / Monty 变体): 关键不是算术而是**狱卒的选择规则**: $P(J_B\mid A)=\frac12$ (A 死时狱卒可答 B 或 C), $P(J_B\mid C)=1$ (C 死时只能答 B), 故
    $$P(A\mid J_B)=\frac{\frac13\cdot\frac12}{\frac13\cdot\frac12+\frac13\cdot1}=\frac13=P(A).$$
    结论: 狱卒错. 漏掉「狱卒不能说自己」这条规则会算出 $\frac12$.
  - `Tut02 Q3(b)`: 后验 + 条件内取补, 见 A1 变体.
  - `Ex 1.2.6`: 「划分」退化成「已知信息」$F=\{$至少一男$\}$, 后验 $P(BB\mid F)=\frac{1/4}{3/4}=\frac13$ —— 用 A7 的有序样本空间才对.
  - `Ex 1.2.8`: 退化情形, 划分 $\{a\}$ 与 $\{b,c,d\}$, 后验直接为 $0$.
- **易错**:
  - 分母写成 $1$ 或只写 $P(E\mid F_i)$ (最常见).
  - 忘记先验 ⇒ 基率谬误.
  - 后验之和 $\ne1$ ⇒ 漏行 / 行有交.
  - 结果 $>1$ ⇒ 分子分母用了不同的事件.
  - 三囚犯 / Monty 类: 先写清「谁知道什么、能说什么」, 再套公式.
- **关联**: `§2 T8`.

### A6. 独立性判定 (test / disprove independence; conditional probability that hinges on independence)

- **技巧要点**: 问「是否独立」「求使独立的 $p$」「已知独立求概率」时, 首选定义 —— 分别算 $P(A\cap B)$ 与 $P(A)P(B)$ 再比较; 有结构时可直判 (独立重复 / 乘积空间 / 有放回 ⇒ 独立, 互斥且正概率 ⇒ **不**独立), 骰子类则看 $P(A\mid B=b)$ 是否恒等于 $P(A)$. 若要反驳「两两独立 ⇒ 相互独立」, 就构造反例: 取两个独立坐标让 $A,B$ 各依赖一个, $C$ 设为两坐标间的关系, 逐个验三对乘积再让三重乘积失败.
- **识别信号**: 「是否独立」「求使独立的 $p$」「已知独立求概率」; 或条件概率的分子**能不能拆成乘积** (条件事件与目标事件是否涉及同一变量 / 同一坐标).
- **第一步**: 选一条路: (i) 直接验定义 —— 算 $P(A\cap B)$ 与 $P(A)P(B)$; (ii) 用结构判 —— 独立重复 / 乘积空间 / 有放回 ⇒ 独立, 互斥且正概率 ⇒ 一定**不**独立.
- **核心步骤**:
  1. 写清样本空间与等可能性 (骰子用 36 个有序对, 硬币用 4 个).
  2. 分别算 $P(A)$, $P(B)$, $P(A\cap B)$ (常靠枚举).
  3. 比较两数: 相等 → 独立; 不等 → 给出两个具体数值即完成反驳.
  4. 若要「求参数使独立」: 列方程 $P(A\cap B)=P(A)P(B)$, 解出参数并检查落在合法范围.
  5. 结构法补充: 若 $P(A\mid B=b)$ 对每个 $b$ 都等于 $P(A)$, 则独立 (骰子类题最快的判据).
- **完整例题** (`Ex 1.3.5` + `Ex 1.3.6`):
  - **题目** (原文): Two fair dice are rolled, so the sample space consists of the 36 ordered pairs $(i,j)$, each with probability $1/36$. Example 1.3.5 (The sum is $6$ and the first die is $4$). Let $A_6=\{(1,5),(2,4),(3,3),(4,2),(5,1)\}$, $B=\{(4,1),(4,2),(4,3),(4,4),(4,5),(4,6)\}$. Then $A_6\cap B=\{(4,2)\}$, so $P(A_6\cap B)=1/36$, $P(A_6)P(B)=\frac{5}{36}\cdot\frac{1}{6}=\frac{5}{216}$. These quantities are different, so $A_6$ and $B$ are not independent. Example 1.3.6 (The sum is $7$ and the first die is $4$). Let $A_7=\{(1,6),(2,5),(3,4),(4,3),(5,2),(6,1)\}$. Then $A_7\cap B=\{(4,3)\}$ and $P(A_7\cap B)=1/36=\frac{1}{6}\cdot\frac{1}{6}=P(A_7)P(B)$. Therefore $A_7$ and $B$ are independent.
  - **中文翻译**: 掷两枚公平骰子, 样本空间是 36 个有序对 $(i,j)$, 每个概率 $1/36$. 例 1.3.5 (和为 $6$ 与第一枚为 $4$): 令 $A_6=\{(1,5),(2,4),(3,3),(4,2),(5,1)\}$, $B=\{(4,1),(4,2),(4,3),(4,4),(4,5),(4,6)\}$. 则 $A_6\cap B=\{(4,2)\}$, 故 $P(A_6\cap B)=1/36$, 而 $P(A_6)P(B)=\frac{5}{36}\cdot\frac16=\frac{5}{216}$; 两者不等, 所以 $A_6$ 与 $B$ 不独立. 例 1.3.6 (和为 $7$ 与第一枚为 $4$): 令 $A_7=\{(1,6),(2,5),(3,4),(4,3),(5,2),(6,1)\}$. 则 $A_7\cap B=\{(4,3)\}$, 且 $P(A_7\cap B)=1/36=\frac16\cdot\frac16=P(A_7)P(B)$, 所以 $A_7$ 与 $B$ 独立.
  - **解析**:
    1. 选口径 (A7): 骰子用 36 个**有序**对, 每点 $1/36$ 等可能; 事件写成点集后再计数, 分子分母同一口径.
    2. 数边缘概率: $|A_6|=5$ (和为 $6$ 的有序对: $(1,5)$ 到 $(5,1)$, 第二坐标 $6-i\in\{1,\ldots,5\}$), 故 $P(A_6)=\frac{5}{36}$; $|B|=6$ (第一坐标固定为 $4$), 故 $P(B)=\frac{6}{36}=\frac16$; 同理 $|A_7|=6$, $P(A_7)=\frac16$.
    3. 数交: 和为 $6$ 且第一枚为 $4$ $\Rightarrow$ 第二枚必须 $=6-4=2$, 故
       $$A_6\cap B=\{(4,2)\},\qquad P(A_6\cap B)=\frac{1}{36} .$$
    4. 比较乘积: $P(A_6)P(B)=\dfrac{5}{36}\cdot\dfrac16=\dfrac{5}{216}$, 而 $\dfrac{1}{36}=\dfrac{6}{216}$. 因为
       $$\frac{6}{216}\ne\frac{5}{216},$$
       故 $A_6$ 与 $B$ **不独立** (只给出这两个数即完成反驳).
    5. 同法处理 $A_7$: 和为 $7$ 且第一枚为 $4$ $\Rightarrow$ 第二枚 $=3$, 故 $A_7\cap B=\{(4,3)\}$, 
       $$P(A_7\cap B)=\frac{1}{36}=\frac{1}{6}\cdot\frac{1}{6}=P(A_7)P(B),$$
       故 $A_7$ 与 $B$ **独立**.
    6. 机制 (比验算更值钱): 对每个 $i=1,\ldots,6$, 「和为 $7$」要求第二枚 $=7-i$, 唯一且合法, 故
       $$P(\text{和}=7\mid\text{第一枚}=i)=\frac{1}{6}=P(\text{和}=7)\quad\text{对每个 } i \text{ 都成立},$$
       即条件概率不随条件变 ⇒ 与第一枚决定的任何事件独立. 而「和为 $6$」要求第二枚 $=6-i$: 当 $i\le5$ 时合法且概率 $\frac16$, 但 $i=6$ 时要求第二枚为 $0$, 不可能, 故
       $$P(\text{和}=6\mid\text{第一枚}=6)=0\ne\frac{1}{6}=P(\text{和}=6),$$
       条件概率随 $i$ 变 ⇒ 不独立. 一句话: **条件概率不随条件变 ⇒ 独立** (T9 的多点版本).
    7. 自查方向: 两个答案都 $\le1$; 且「不独立」的那个是 $A_6$ (和为 $6$ 只有 5 个点), 与「和为 $7$ 最均匀」的直觉一致.
    - 答案: `Ex 1.3.5` $\boxed{\text{不独立}}$ ($\frac{1}{36}\ne\frac{5}{216}$); `Ex 1.3.6` $\boxed{\text{独立}}$ ($\frac{1}{36}=\frac{1}{6}\cdot\frac{1}{6}$)
  - **为什么用这个技巧**: 独立性不能靠「看起来无关」判断, 必须验算 $P(A\cap B)$ 与 $P(A)P(B)$; 这两问的点集几乎相同, 差别只在「和为 $7$ 时第二枚被第一枚唯一确定, 且对每个 $i$ 都存在」, 先按定义验出可靠结论, 再用「条件概率是否随条件变」解释机制, 才能同时得到答案和判据.
- **变体**:
  - `Ex 1.3.4`: 两两独立 ≠ 相互独立. $A=\{$和 $7\}$, $B=\{$第一枚 $4\}$, $C=\{$第二枚 $3\}$; 三对交都是 $\{(4,3)\}$, 概率 $\frac1{36}=\frac16\cdot\frac16$ ⇒ 两两独立; 但 $P(A\cap B\cap C)=\frac1{36}\ne\frac1{216}$ ⇒ 不相互独立. 讲义另给「奇偶」构造: $A=\{$第一枚偶$\}$, $B=\{$第二枚偶$\}$, $C=\{$两枚同奇偶$\}$, 每对 $\frac14=\frac12\cdot\frac12$, 三交 $\frac14\ne\frac18$; 同样正确, 可作备用答案.
  - `Ex 1.3.7`: 乘积空间保证**跨实验**独立: $A=E_1\times S_2$, $B=S_1\times E_2$, $A\cap B=E_1\times E_2$, 故 $P(A\cap B)=P_1(E_1)P_2(E_2)=P(A)P(B)$.
  - `Ex 1.2.9`: 信息不改变概率 ⇒ 独立性的入口: $P(E\mid F)=\frac{1/4}{1/2}=\frac12=P(E)$.
  - `Lec Ch1 §1.3.6` (无放回, 一红三蓝): $P(\text{第二次红}\mid\text{第一次红})=0$ 而无条件 $P(\text{第二次红})=\frac14$ ⇒ 不独立; 深层原因: 色彩对的支撑不是整个 $S_1\times S_2$ (`(R,R)` 不可能), 故不构成乘积空间. 计算细节见 A8.
  - `PP01 Q1(b)(c)`: 成对对照. (b) 条件事件 $\{U_1>s\}$ 与目标 $\{U_2<t\}$ 分属两个独立变量 ⇒ 可拆, 答案 $t$ (与 $s$ 无关); (c) 条件事件与目标都含 $U_1$ ⇒ **不可拆**, 只能算区间 $\{s<U_1<t\}$, 答案 $\frac{t-s}{1-s}$. 两问答案不同是本题最大的陷阱.
  - `Test01 Q1(a)–(d)`, `HW1 Q5(i)–(iii)`: 已知独立, 证取补 / 分组 / 并之后仍独立 —— 证明骨架见 P6.
- **易错**:
  - 把**互斥**当独立 (互斥且正概率 ⇒ 必不独立).
  - 用「看起来无关」代替计算; 或用「看起来有关」断定相依.
  - 只算一个方向的条件概率就下结论 (对 $0<P(B)<1$ 一个方向够, 但要先说明 $P(B)>0$).
  - 自查: $A$ 与自身独立 $\iff P(A)\in\{0,1\}$; 若算出 $P(A)=0.5$ 却写 $A$ 与 $A$ 独立, 必错.
  - 两两独立不能当相互独立用 (§1 D9).
  - 构造反例后必须写清样本空间与每个事件包含哪些点, 再**逐个**验算三对乘积; 只说「直觉上不独立」或只验一对都不算证明.
- **关联**: `§2 T9`, `T10`, `T11`, `T12`.

### A7. 有序 vs 无序样本空间 (ordered vs unordered sample space)

- **技巧要点**: 古典概型且题面含「至少」「相同」「配对」「同花色」「随机选 / 随机排」时, 先选一个**所有结果等可能**的样本空间, 默认选**有序可分辨**的 (两枚骰子 36 点、两个孩子分长幼、两张牌有序). 事件必须用同一口径计数 (分子分母要么同有序要么同无序), 再取比值; 把无序集合当等可能, 是 $\frac12$ 与 $\frac13$ 这类错误的唯一来源.
- **识别信号**: 古典概型; 题面含「至少」「相同」「配对」「同花色」「随机选 / 随机排」; 算出的答案像 $\frac12$ 但心里觉得该是 $\frac13$ (或反之).
- **第一步**: 选一个**所有结果等可能**的样本空间, 默认选**有序可分辨**的 (两枚骰子 36 点、两个孩子分长幼、两张牌有序).
- **核心步骤**:
  1. 写有序样本空间 (骰子 $36$, 硬币 $2^n$, 帽子 $n!$, 樱桃排列 $20!$).
  2. 事件用**同一口径**计数 (分子分母要么都有序, 要么都无序).
  3. 取比值并约分.
  4. 若改用组合数: 先确认「每个组合等可能」—— 只在「随机选一个子集」时成立, 在「逐个随机放」时不成立.
- **完整例题** (`Ex 1.2.6`):
  - **题目** (原文): Example 1.2.6 (A family with two children). Assume the ordered possibilities are equally likely: $S=\{(B,B),(B,G),(G,B),(G,G)\}$, where the first and second coordinates distinguish the two children. Let $E=\{(B,B)\}$ be the event that both children are boys, and let $F=\{(B,B),(B,G),(G,B)\}$ be the event that at least one child is a boy. Since $E\subseteq F$, $P(E\mid F)=\dfrac{P(E)}{P(F)}=\dfrac{1/4}{3/4}=\dfrac{1}{3}$.
  - **中文翻译**: 例 1.2.6 (两个孩子的家庭). 假设四种**有序**可能等可能: $S=\{(B,B),(B,G),(G,B),(G,G)\}$, 其中第一、第二坐标区分两个孩子. 令 $E=\{(B,B)\}$ 为「两个都是男孩」, $F=\{(B,B),(B,G),(G,B)\}$ 为「至少一个男孩」. 由于 $E\subseteq F$, 有 $P(E\mid F)=\dfrac{P(E)}{P(F)}=\dfrac{1/4}{3/4}=\dfrac{1}{3}$.
  - **解析**:
    1. 选样本空间 (A7 的关键决策): 两孩有长幼之分 ⇒ 用有序四元组 $S=\{BB,BG,GB,GG\}$, 四点各 $\frac14$ 等可能. 「有序」不是装饰: 它把「一男一女」的两种顺序拆成 $BG$ 与 $GB$ 两个点, 才使四点等可能.
    2. 写事件: $E=\{BB\}$ 含 1 个点; $F=\{$至少一男$\}=\{BB,BG,GB\}$ 含 3 个点, 且 $E\subseteq F$.
    3. 用条件概率定义 (缩减样本空间后重新归一):
       $$P(E\mid F)=\frac{P(E\cap F)}{P(F)}=\frac{P(E)}{P(F)}=\frac{1/4}{3/4}=\frac{1}{3}.$$
       等价的「数点」读法: 已知 $F$ 后世界只剩 3 个等可能点, 其中落在 $E$ 的只有 1 个, 故 $\frac13$.
    4. 为什么不是 $\frac12$: 若改用无序 $\{BB,BG,GG\}$ 并当作等可能, 则 $P(E)=\frac13$, $P(F)=\frac23$, 比值 $=\frac12$ —— 数值「像样」, 但前提错. 实际上
       $$P(BG)=P(\{BG,GB\})=\frac12,\qquad P(BB)=P(GG)=\frac14,$$
       无序集合**不等可能**, 所以不能在它上面数比例.
    5. 口径一致性检查: 分子分母都用同一个有序空间 (分子 1 个点, 分母 3 个点), 所以比值合法; 若一边有序一边无序, 结果必错.
    6. 另一条路 (用补): $P(F)=1-P(GG)=1-\frac14=\frac34$, 与数点一致.
    - 答案: $\boxed{\dfrac{1}{3}}$
  - **为什么用这个技巧**: 条件概率就是「在 $F$ 内部重新归一」, 只有样本空间的点**等可能**时才能用「数点之比」; 两孩问题的四种有序组合等可能, 三种无序组合不等可能, 选错口径是本题唯一的陷阱 —— 而它给出的错误答案 $\frac12$ 恰好「看起来对」.
- **变体**:
  - `Tut02 Q3(a)`: 组合口径 $\binom{5}{i}\binom{15}{5-i}/\binom{20}{5}$ —— 这里「随机选 5 颗」使组合等可能, 合法; 换排队口径 ($20!$ 个排列) 得同一答案, 是口径一致性的检验.
  - `Tut01 Q4(b)`: 排列口径 $(n-k)!/n!$ —— 帽子分配用排列而非组合, 因为每个人有身份.
  - `Ex 1.3.4`, `Ex 1.3.5`, `Ex 1.3.6`: 骰子用 36 个有序对, 事件写成点集后逐个计数.
  - `Ex 1.1.2`, `Ex 1.1.3`, `Ex 1.1.4`: 样本空间的三种写法 (单硬币 / 两硬币有序 / 区间 $[0,\infty)$) —— 只是口径示范, 无计算.
  - `Tut02 Q4`: 「随机选一个空座」是「逐个放」而非「随机选子集」, 故不能用 $\binom{n}{k}$ 直接数, 官方解用闭链计数.
- **易错**:
  - 分子分母口径混用 (最常见的隐性错误, 数值往往仍「像样」).
  - 把无序集合当等可能 (两孩 $1/2$、两骰子和为 $7$ 用 21 种组合都会错).
  - 有序时同一事件被数多次 (如「两张同花色」用有序对要乘 $2$).
  - 「随机选」与「随机排列」不是同一模型.
- **关联**: `§1 D1`, `§1 D3`.

### A8. 链式法则 / 序贯抽样 (chain rule for sequential sampling)

- **技巧要点**: 「依次」「无放回」「直到……为止」, 或事件形如「前 $k$ 步都满足某条件」时用. 把事件按时间排成 $E_1,\ldots,E_n$, 写 $P(E_1\cap\cdots\cap E_n)=P(E_1)P(E_2\mid E_1)\cdots P(E_n\mid E_1\cap\cdots\cap E_{n-1})$, 每一步在「前面都已发生」的世界里数比例 (剩余球 / 牌 / 座位); 条件必须一路累积, 有放回时各步独立、乘积退化为 $(K/N)^n$.
- **识别信号**: 「依次」「无放回」「直到……为止」; 事件形如「前 $k$ 步都满足某条件」; 有放回 / 无放回的对比题.
- **第一步**: 把事件按**时间顺序**排成 $E_1,E_2,\ldots,E_n$ (先发生的是 $E_1$).
- **核心步骤**:
  1. 写 $P(E_1\cap\cdots\cap E_n)=P(E_1)P(E_2\mid E_1)P(E_3\mid E_1\cap E_2)\cdots P(E_n\mid E_1\cap\cdots\cap E_{n-1})$.
  2. 每一步在「前面都已发生」的世界里数比例 (剩余球数 / 剩余牌数 / 剩余座位).
  3. 与有放回对比: 有放回各步独立, 乘积就是 $(K/N)^n$; 无放回每步分母减一, 一般不相等 ⇒ 不独立.
- **完整例题** (`Lec Ch1 §1.3.6`):
  - **题目** (原文): 1.3.6 A dependent experiment: sampling without replacement. Consider a bag containing one red ball and three blue balls. Draw one ball and, without replacing it, draw a second ball. Although each draw has the color labels $S_1=S_2=\{R,B\}$, the pair $(R,R)$ is impossible because the bag contains only one red ball. Thus the actual color-pair support is not the full Cartesian product $S_1\times S_2$. For example, $P(\text{second draw is red}\mid\text{first draw is red})=0$, whereas the unconditional probability that the second draw is red is $1/4$. Hence the two draws are not independent.
  - **中文翻译**: 1.3.6 一个相依的实验: 无放回抽样. 袋中有 1 颗红球与 3 颗蓝球. 取出一球, 不放回, 再取第二球. 虽然每次抽取的颜色标签集合都是 $S_1=S_2=\{R,B\}$, 但数对 $(R,R)$ 不可能 (袋中只有一颗红球), 所以实际的颜色对支撑集不是整个笛卡尔积 $S_1\times S_2$. 例如 $P(\text{第二次红}\mid\text{第一次红})=0$, 而第二次抽到红的无条件概率是 $1/4$; 因此两次抽取不独立.
  - **解析**:
    1. 按时间排事件: $R_1=\{$第一次红$\}$, $R_2=\{$第二次红$\}$. 「两次颜色是否独立」要比较 $P(R_2\mid R_1)$ 与 $P(R_2)$.
    2. 条件概率 (链式法则的第二因子): 第一次抽走唯一那颗红球后, 袋中只剩 3 颗蓝球, 故
       $$P(R_2\mid R_1)=\frac{0}{3}=0 .$$
    3. 无条件概率用全概率, 划分 $\{R_1,B_1\}$ (A4):
       $$P(R_2)=P(R_1)P(R_2\mid R_1)+P(B_1)P(R_2\mid B_1)=\frac{1}{4}\cdot0+\frac{3}{4}\cdot\frac{1}{3}=0+\frac{1}{4}=\frac{1}{4}.$$
       其中 $P(R_2\mid B_1)=\frac13$: 第一次抽走一颗蓝球后剩 1 红 2 蓝.
    4. 比较: $0\ne\frac14$ ⇒ 两次抽取**不独立**. 也可直接验乘积: $P(R_1\cap R_2)=0$ (两颗红不可能), 而 $P(R_1)P(R_2)=\frac14\cdot\frac14=\frac{1}{16}\ne0$; 用链式法则算前者: $P(R_1\cap R_2)=P(R_1)P(R_2\mid R_1)=\frac14\cdot0=0$.
    5. 一般化 ($N$ 颗含 $K$ 颗成功型, 无放回两次都成功):
       $$P(\text{两次都成功})=P(E_1)P(E_2\mid E_1)=\frac{K}{N}\cdot\frac{K-1}{N-1},$$
       而有放回时各步独立, 链式法则退化为
       $$P(\text{两次都成功})=\Bigl(\frac{K}{N}\Bigr)^{2}.$$
       两者相等 $\iff$ $K=0$ 或 $K=N$ (解 $K(K-1)N^2=K^2N(N-1)$ 得 $K=0$ 或 $K=N$), 此时两次必然同色, 概率都是 $0$ 或 $1$, 确实独立.
    6. 深层原因: 无放回的样本空间支撑不是乘积 $S_1\times S_2$ ($(R,R)$ 缺失), 所以不能套「独立实验 ⇒ 跨实验事件独立」(T12); 有放回才构成乘积空间.
    7. 端点自查: 本题 $N=4,K=1$ 给 $\frac14\cdot\frac{0}{3}=0$, 与第 2 步一致; $K=N$ 给 $\frac{N}{N}\cdot\frac{N-1}{N-1}=1$.
    - 答案: 两次抽取 $\boxed{\text{不独立}}$; $P(\text{第二次红}\mid\text{第一次红})=0\ne\dfrac{1}{4}=P(\text{第二次红})$
  - **为什么用这个技巧**: 「抽两次」的题几乎都是链式法则的实例 —— 把「两次都红」按时间拆成「第一次红」×「在此条件下第二次红」, 每一步在**剩余**球里数比例; 无条件概率再用一次划分. 两步一写, 「独立 / 不独立」就变成两个具体数值的比较.
- **变体**:
  - `HW1 Q2`: 链式法则本身的**证明** (每个条件概率写成商, 望远镜相消), 见 P8.
  - `Tut02 Q4` (飞机错座): 设 $B=\{$第一人坐错$\}$, $A=\{$最后一人座位空着$\}$; 官方解按「$1\to i_1\to\cdots\to i_k\to1$ 闭链」计数, 结论
    $$P(A\mid B)=\frac{n-2}{2(n-1)} .$$
    自查 ($n=3$ 手算): 第一人坐 2 或 3 各 $\frac12$; 坐到 3 则输, 坐到 2 则第二人随机坐 1 或 3, 一半能赢 ⇒ $P=\frac12\cdot\frac12=\frac14$, 与公式 $\frac{3-2}{2\cdot2}=\frac14$ 一致; 又 $P(A)=P(A\cap B)+P(A\cap B^c)=\frac{n-2}{2n}+\frac1n=\frac12$, 与经典结论 (无条件 $\frac12$) 吻合.
  - `Tut02 Q3(a)` 的「排队看第 6 颗」: 把序贯抽样换成固定位置, 是链式法则的对称替代.
  - `Tut01 Q2(b)`: $\{O^{n-1}E\}$ 的每一块都是链式乘积 $P(O)^{n-1}P(E)$.
- **易错**:
  - 条件不累积: 写成 $P(E_1)P(E_2\mid E_1)P(E_3\mid E_1)$ (第三步漏了 $E_2$).
  - 第二步忘了「已拿走一个」, 分母仍写 $N$.
  - 把条件概率当无条件概率 (「第二次红」与「已知第一次红时第二次红」是两个数).
  - 未声明 $P(B)>0$ 就写乘法公式; $P(B)=0$ 时只能得 $P(A\cap B)=0$ (`§2 T6` 易错).
  - 顺序可以换, 但每一步的条件必须「按题目给的顺序」可算; 换顺序后中间因子不同、乘积相同.
- **关联**: `§2 T6`.

### A9. 指示变量 / 逐点验证 (indicator variables & pointwise verification)

- **技巧要点**: 要证**集合恒等式**或容斥 / 计数恒等式, 且事件运算有多层并交补时用. 固定一个 $\omega$ (或元素 $x$), 把「事件发生」翻成 $0/1$ 代数 ($1_{A\cap B}=1_A1_B$, $1_{A^c}=1-1_A$, $1_{A\cup B}=1_A+1_B-1_A1_B$), 化简到同一表达式即得逐点恒等; 答卷上更稳的写法是**双向包含**的元素追踪, 指示变量只用来「看出」为什么成立.
- **识别信号**: 要证**集合恒等式**或容斥 / 计数恒等式; 事件运算复杂 (多层并交补); hint 里出现「disjoint」「first consider $n=2$」; 官方解答用「$x\in$ 左边 ⇒ $\cdots$」的元素追踪.
- **第一步**: 选逐点表述 —— 固定一个 $\omega$ (或 $x$), 把「事件发生」翻译成取值 $0/1$ 的代数式: $1_{A\cap B}=1_A1_B$, $1_{A^c}=1-1_A$, $1_{A\cup B}=1_A+1_B-1_A1_B$.
- **核心步骤**:
  1. 两边都写成指示变量的代数式 (或都写成「$x\in\cdots$」).
  2. 化简到同一表达式 (分配律 / 幂等 $1_A^2=1_A$ / $1_A(1-1_A)=0$).
  3. 逐点恒等 ⇒ 集合恒等; 若下一步要概率, 对两边取 $P$ (取期望的正式版本属 Ch2, cross-ref Part02 `§2.2` 指示随机变量).
  4. 双向包含的写法: 先证 $\supseteq$ 再证 $\subseteq$, 每向都从「假设 $x$ 属于左边」出发.
- **完整例题** (`Tut01 Q1`):
  - **题目** (原文): Show that $E\cap(F\cup G)=(E\cap F)\cup(E\cap G)$.
  - **中文翻译**: 证明 $E\cap(F\cup G)=(E\cap F)\cup(E\cap G)$.
  - **解析**:
    1. 集合等式没有「算」的余地, 用**双向包含**: 先证 $\supseteq$, 再证 $\subseteq$, 每向都从「设 $x$ 属于左边 (或右边)」出发.
    2. 「$\supseteq$」: 因为 $F\subseteq F\cup G$, 所以 $E\cap F\subseteq E\cap(F\cup G)$; 同理 $E\cap G\subseteq E\cap(F\cup G)$. 两个子集都含于同一个集合, 故它们的并也含于它:
       $$(E\cap F)\cup(E\cap G)\subseteq E\cap(F\cup G).$$
    3. 「$\subseteq$」: 设 $x\in E\cap(F\cup G)$. 则 $x\in E$, 且 $x\in F\cup G$, 后者即「$x\in F$ 或 $x\in G$」. 分两种情形:
       - 若 $x\in F$: 由 $x\in E$ 得 $x\in E\cap F$, 故 $x\in(E\cap F)\cup(E\cap G)$;
       - 若 $x\in G$: 同理 $x\in E\cap G\subseteq(E\cap F)\cup(E\cap G)$.
       两种情形都把 $x$ 送进右边, 故
       $$E\cap(F\cup G)\subseteq(E\cap F)\cup(E\cap G).$$
    4. 两向合起来即得等号 $E\cap(F\cup G)=(E\cap F)\cup(E\cap G)$.
    5. 指示变量版 (一行, 用来「看出」为什么成立): 由 $1_{A\cap B}=1_A1_B$、$1_{A\cup B}=1_A+1_B-1_A1_B$ 与幂等 $1_F^2=1_F$,
       $$1_E\bigl(1_F+1_G-1_F1_G\bigr)=1_E1_F+1_E1_G-1_E1_F1_G,$$
       右边正是 $1_{(E\cap F)\cup(E\cap G)}$. 逐点恒等 ⇒ 集合恒等.
    6. 两法分工: 答卷写元素追踪 (不依赖任何测度论, 每步可核对, 也是官方解的做法); 指示变量版只用来快速看出机制 —— Ch1 里不要直接把「取期望」当推理步骤, 那是 Ch2 的线性性 (cross-ref Part02 `§2.2`).
    - 答案: $\boxed{E\cap(F\cup G)=(E\cap F)\cup(E\cap G)}$ (双向包含已证完)
  - **为什么用这个技巧**: 集合恒等式只能把「属于」翻译成「且 / 或 / 非」再分配; 固定一个 $x$ 逐点检查, 就把集合问题降成命题逻辑的真假讨论, 指示变量则是同一件事的代数写法 —— 这正是后面证容斥、Boole、分配律的统一工具.
- **变体**:
  - `HW1 Q1` 的第二条路: $1_{\cup_iA_i}=1-\prod_{i=1}^{n}\bigl(1-1_{A_i}\bigr)$, 展开后取期望即得一般容斥 (见 P4 路线 B).
  - `Ex 1.1.6`, `Ex 1.1.7`: 事件即子集 ($\{4\}$ 基本 / $\{2,4,6\}$ 复合), 是「事件 = 集合」语言的原料, 无独立解法.
  - `Ex 1.3.7` / `§2 T12`: 交事件写成矩形 $E_1\times E_2$, 也是「先化简集合再算概率」.
  - `Test01 Q1`: 用 $P(A)-P(A\cap B)$ 与 $1-P(\cdot)$ 把补集化回已知, 属于同一「代数化简」思路 (证明见 P6).
- **易错**:
  - 双向包含漏一向 (最常见: 只证 $\subseteq$).
  - Ch1 里指示变量只能做**逐点**恒等; 直接「取期望」要用线性性, 那是 Ch2 的工具, 写的时候要么标注要么改用元素追踪.
  - $1_A^2=1_A$ 只在 $0/1$ 取值下成立, 不能对一般函数用.
  - 用 De Morgan 时忘记对「并 / 交」同时取反.
- **关联**: `§1 D3`, `§2 T1`, `§2 T4`; Ch2 `§2.2` (指示随机变量, cross-ref Part02).

---

## 2. 证明 archetypes

> Ch1 的证明题集中在「公理 → 推论」「条件概率 → 三公式」「独立 → 补集封闭」三组. 每条的「关键步骤」都是可直接写进答卷的骨架; 完整字句见 `题集/题集01 ch01 foundations.md` 的 P1–P11 与对应官方解.

### P1. 概率公理的基本推论 (Prop 1.1.10 四款)

- **陈述**: 设 $(S,\mathcal{F},P)$ 为概率空间, $A,B,A_1,\ldots,A_n$ 为事件. 则 (1) $P(\varnothing)=0$; (2) 若 $A_1,\ldots,A_n$ 两两互斥, 则 $P\bigl(\bigcup_{i\le n}A_i\bigr)=\sum_{i\le n}P(A_i)$; (3) $P(A^c)=1-P(A)$; (4) 若 $A\subseteq B$ 则 $P(A)\le P(B)$.
- **证明思路**: 四款全部只从三条公理出发. (1) 用「全是 $\varnothing$」的列逼出 $c=0$; (2) 用 $\varnothing$ 补尾把有限变可数; (3) 用 $A$ 与 $A^c$ 互斥且并为 $S$; (4) 用 $B=A\cup(B\setminus A)$ 且两块互斥.
- **关键步骤**:
  1. (1) 取 $A_i=\varnothing$ ($i\ge1$), 则 $\bigcup_iA_i=\varnothing$. 可数可加给 $c=P(\varnothing)=\sum_{i\ge1}c$. 先说明 $c\le1$ (公理 (i)), 故右端收敛; 若 $c>0$ 则右端 $=+\infty$, 矛盾; 故 $c=0$.
  2. (2) 令 $A_{n+1}=A_{n+2}=\cdots=\varnothing$, 仍两两互斥; 可数可加 + (1) 去掉尾项.
  3. (3) $A\cap A^c=\varnothing$, $A\cup A^c=S$; 由 (2) 与公理 (ii): $1=P(S)=P(A)+P(A^c)$.
  4. (4) $B=A\cup(B\setminus A)$, $B\setminus A=B\cap A^c$ 与 $A$ 互斥; 由 (2) 与 $P\ge0$: $P(B)=P(A)+P(B\setminus A)\ge P(A)$.
- **考法**: 出现在「证明下列性质」型小问, 或作为容斥 / Boole / 全概率证明的**第一步引用**; 也可能要求「只用三条公理, 不得引用容斥」. 常见追问: 由 (3)(4) 导出差公式 $P(B\setminus A)=P(B)-P(A\cap B)$ 与交集下界 $P(A\cap B)\ge P(A)+P(B)-1$.
- **来源**: `Lec Ch1 Prop 1.1.10` (含完整证明); `题集01 P1`; 推论见 `§2 T1` 常用推论.

### P2. 有限可加性 (finite additivity, Prop 1.1.10(2))

- **陈述**: 若 $A_1,\ldots,A_n$ 两两互斥, 则 $P\bigl(\bigcup_{i=1}^{n}A_i\bigr)=\sum_{i=1}^{n}P(A_i)$.
- **证明思路**: 把 $n$ 项和补成无穷项和 (补 $\varnothing$), 用可数可加, 再用 $P(\varnothing)=0$ 去掉尾巴. 反向的「有限可加 ⇏ 可数可加」需反例, 见 `§2 T2` `[拓展]`.
- **关键步骤**:
  1. 定义 $A_i=\varnothing$ 对 $i>n$; 新列仍两两互斥, 且并集不变.
  2. 可数可加: $P\bigl(\bigcup_{i\ge1}A_i\bigr)=\sum_{i\ge1}P(A_i)$.
  3. 右端 $=\sum_{i\le n}P(A_i)+\sum_{i>n}P(\varnothing)=\sum_{i\le n}P(A_i)$ (用 P1(1)).
  4. 结论.
- **考法**: 它是后面**一切**「拆成互斥块再相加」的许可证: 容斥 (P3)、全概率 (A4)、Boole (P7) 都在用它. 也被单独问「为什么公理写成可数而不是有限」(答: 见 `§2 T2` 的有限-余有限代数反例). 使用时必须检查**互斥**前提.
- **来源**: `Prop 1.1.10(2)`; `题集01 P2`.

### P3. 两事件容斥 (Thm 1.1.11)

- **陈述**: 对任意事件 $A,B$: $P(A\cup B)=P(A)+P(B)-P(A\cap B)$.
- **证明思路**: 把 $A\cup B$ 拆成三块互斥; 再把 $A$、$B$ 各自写成两块互斥; 相加时 $A\cap B$ 被数两遍, 减一遍.
- **关键步骤**:
  1. $A\cup B=(A\setminus B)\cup(A\cap B)\cup(B\setminus A)$, 三块两两互斥.
  2. $A=(A\setminus B)\cup(A\cap B)$, $B=(B\setminus A)\cup(A\cap B)$, 各为互斥并.
  3. 由 P2: $P(A)=P(A\setminus B)+P(A\cap B)$, $P(B)=P(B\setminus A)+P(A\cap B)$.
  4. 两式相加, 减去多算的一份 $P(A\cap B)$; 或用 1. 的三块和验证等式两端相等.
  5. 注明退化情形 $A\cap B=\varnothing$ 时回到有限可加.
- **考法**: 计算题直接用; 反向用 $P(A\cap B)=P(A)+P(B)-P(A\cup B)$ 配合 $P(A\cup B)\le1$ 求**下界**; 也被当作归纳法证一般容斥的基例 (P4). 易错: 漏减交集 (结果 $>1$ 立刻暴露).
- **来源**: `Thm 1.1.11`; `题集01 P3`.

### P4. 一般容斥 (Thm 1.1.12)

- **陈述**: 对事件 $A_1,\ldots,A_n$,
  $$P\Bigl(\bigcup_{i=1}^{n}A_i\Bigr)=\sum_{i}P(A_i)-\sum_{i<j}P(A_i\cap A_j)+\sum_{i<j<k}P(A_i\cap A_j\cap A_k)-\cdots+(-1)^{n+1}P\Bigl(\bigcap_{i=1}^{n}A_i\Bigr).$$
- **证明思路**: 路线 A (归纳, 讲义与官方解都走这条): 对 $n$ 归纳, 把 $n$ 个并拆成 $(n-1)$ 个并 $\cup\,A_n$, 用 P3, 再对 $P(C)$ 与 $P(C\cap A_n)$ 分别用归纳假设, 最后核对含 $A_n$ 项的符号. 路线 B (指示变量): $1_{\cup_iA_i}=1-\prod_i(1-1_{A_i})$, 展开取期望.
- **关键步骤**:
  1. 基例 $n=1$ 平凡, $n=2$ 即 P3.
  2. 设对 $n-1$ 成立; 令 $C=\bigcup_{i\le n-1}A_i$, 由 P3: $P(C\cup A_n)=P(C)+P(A_n)-P(C\cap A_n)$.
  3. 分配律: $C\cap A_n=\bigcup_{i\le n-1}(A_i\cap A_n)$; 对 $P(C)$ 与 $P(C\cap A_n)$ 各用归纳假设展开.
  4. **符号核对** (全证明唯一易错处): 不含 $A_n$ 的项来自 $P(C)$, 对 $J\subseteq\{1,\ldots,n-1\}$ 系数 $(-1)^{\lvert J\rvert+1}$; 含 $A_n$ 的项只来自 $-P(C\cap A_n)$, 归纳给 $(-1)^{\lvert J\rvert+1}$, 乘负号得 $(-1)^{\lvert J\rvert+2}=(-1)^{\lvert J\cup\{n\}\rvert+1}$; $P(A_n)$ 对应 $J=\varnothing$, 也合规.
  5. 整理成交替和; 用 $n=2$ 回代自查.
- **考法**: `HW1 Q1` 原题 (题面直接给公式, 要求 induction). 变体: 要求用**指示变量** (路线 B, 讲义 §1.2), 或先证「对称化版本」$\sum_k(-1)^{k+1}\binom{n}{k}p_k$ 再用于帽子 / 配对 (A3). 易错: 只证 $n=2$ 就声称一般; 符号写反; 漏掉「交集项按 $k$ 分组」.
- **来源**: `Thm 1.1.12`; `HW1 Q1` + `Homework01 official solution.pdf`; `题集01 练习1`; 指示变量路线见 Ch2 §2.2.2.

### P5. 条件概率本身是概率 (Prop 1.2.2)

- **陈述**: 固定事件 $B$, $P(B)>0$, 定义 $Q_B(A):=P(A\mid B)$. 则 $Q_B$ 满足概率的三条公理, 因而是事件类上的概率函数.
- **证明思路**: 三条公理逐条验证, 每条都把 $Q_B$ 展开成 $P(\cdot\cap B)/P(B)$, 再用 $P$ 的对应性质.
- **关键步骤**:
  1. 非负与上界: $0\le P(A\cap B)\le P(B)$ (单调性, P1(4)) ⇒ $0\le Q_B(A)\le1$.
  2. 归一: $Q_B(S)=P(S\cap B)/P(B)=P(B)/P(B)=1$.
  3. 互斥保持: $A_i$ 两两互斥 ⇒ $A_i\cap B$ 两两互斥; 且 $(\bigcup_iA_i)\cap B=\bigcup_i(A_i\cap B)$ (分配律, A9).
  4. 对第 3 步的并集用 $P$ 的可数可加, 两边同除 $P(B)>0$: $Q_B(\bigcup_iA_i)=\sum_iQ_B(A_i)$.
- **考法**: 这条是**许可证**而不是新计算: 凡对 $P$ 成立的恒等式, 固定 $B$ 后对 $Q_B$ 也成立, 于是可以写
  $$P(A^c\mid B)=1-P(A\mid B),\qquad P(A\cup C\mid B)=P(A\mid B)+P(C\mid B)-P(A\cap C\mid B).$$
  考试常以「证明条件版本容斥 / 条件版本 Boole」出现, 直接用本命题, 不必重证. 易错: 把它误当成「$B$ 也可变」—— $P(A\mid B)+P(A\mid B^c)\ne1$ 一般成立.
- **来源**: `Prop 1.2.2`; `题集01 P7`.

### P6. 独立对取补 / 分组 / 并封闭 (independence is preserved under complements and Boolean combinations)

- **陈述**: (两事件) $A\perp B$ ⇒ $A^c\perp B$ 且 $A^c\perp B^c$. (多事件) 若 $A_1,\ldots,A_n$ 相互独立, 则把任意若干 $A_j$ 换成 $A_j^c$ 后仍相互独立; 特别地 $A_1^c,\ldots,A_n^c$ 相互独立. (推论) $A$ 与 $B\cap C$、$B\cup C$ 独立 (当三者相互独立).
- **证明思路**: 两事件用差公式 $P(A^c\cap B)=P(B)-P(A\cap B)$ 与容斥 $P(A^c\cap B^c)=1-P(A\cup B)$; 多事件对「取补的个数」归纳, 归纳步用两事件结论; 分组的两个推论把交 / 并写成容斥展开, 逐项提因子.
- **关键步骤**:
  1. $P(A^c\cap B)=P(B)-P(A\cap B)=P(B)-P(A)P(B)=P(A^c)P(B)$.
  2. $P(A^c\cap B^c)=1-P(A\cup B)=1-P(A)-P(B)+P(A)P(B)=P(A^c)P(B^c)$ (中间用 P3).
  3. 多事件: 固定 $J$ ($\lvert J\rvert\ge2$), 对 $J$ 中被取补的个数 $m$ 归纳. $m=0$ 由相互独立给出; 归纳步把其中一个因子换成补, 用第 1 步的两事件结论.
  4. 关键引理 (第 3 步需要): 相互独立时, $A_k$ 与「其余事件构成的任意布尔组合」独立. 证法: 把该组合用容斥写成若干交的线性组合, 逐项提出 $P(A_k)$.
  5. 三元算例 (Test01 Q1(c) 的考法):
     $$P(A^c\cap B^c\cap C)=P(C)-P\bigl((A\cup B)\cap C\bigr)=P(C)-\bigl[P(A\cap C)+P(B\cap C)-P(A\cap B\cap C)\bigr],$$
     代入 $P(A\cap C)=P(A)P(C)$ 等, 得 $P(C)(1-P(A))(1-P(B))=P(A^c)P(B^c)P(C)$.
  6. $A$ 与 $B\cap C$: $P(A\cap(B\cap C))=P(A)P(B)P(C)=P(A)\cdot P(B\cap C)$ (末步用 $B\perp C$, 即 $P(B\cap C)=P(B)P(C)$); $A$ 与 $B\cup C$: 容斥展开 $P(A\cap B)+P(A\cap C)-P(A\cap B\cap C)$ 后提 $P(A)$ 即得 $P(A)P(B\cup C)$. 两问的共同机制: 把 $B\cap C$、$B\cup C$ 用交 / 容斥展开成若干「$B$、$C$ 的交」的组合, 每一项都能提出 $P(A)$ —— 即第 4 步的引理「$A$ 与其余事件的任意布尔组合独立」.
- **考法**: `Test01 Q1(a)–(d)` 四小问正是 (a) $A^c\perp B$, (b) $A^c\perp B^c$, (c) $A^c,B^c,C$ 相互独立, (d) $A^c,B^c,C^c$ 相互独立; `HW1 Q5(i)–(iii)` 是 (i) $A\perp B^c$, (ii) $A\perp B\cap C$, (iii) $A\perp B\cup C$. 评分点: **必须逐个验算所需的乘积**, 不能只写「(a) 同理」就跳到三事件 —— 三事件要查 $3$ 对 $+1$ 个三重, 共 $4$ 条.
- **来源**: `Test01 Q1` (`test&quiz/Test01 past paper.pdf`); `HW1 Q5` + official solution; `Lec Ch1 讲义 §1.4` + PDF §1.3 (自拟命题); `题集01 P11`.

### P7. Boole 不等式 (Boole's inequality / union bound)

- **陈述**: 对有限或可数的事件列 $\{E_i\}$: $P\bigl(\bigcup_iE_i\bigr)\le\sum_iP(E_i)$ (右端发散时解释为 $+\infty$, 结论平凡).
- **证明思路**: 互斥化 (A2) 把并换成互斥列的和, 再用 $F_i\subseteq E_i$ 的单调性把和放大成 $\sum P(E_i)$.
- **关键步骤**:
  1. 令 $F_1=E_1$, $F_i=E_i\cap\bigl(\bigcup_{j<i}E_j\bigr)^c$ ($i\ge2$); 则 $F_i\subseteq E_i$.
  2. 互斥性: 若 $i<j$ 且 $x\in F_i$, 则 $x\in E_i\subseteq\bigcup_{k<j}E_k$, 故 $x\notin F_j$.
  3. 并相等: $\supseteq$ 由 $F_i\subseteq E_i$; $\subseteq$ 取「最小的 $j$ 使 $x\in E_j$」, 则 $x\notin\bigcup_{k<j}E_k$, 故 $x\in F_j$ (这一向必须写, 它用到了「最小下标」).
  4. 可数可加 + 单调: $P\bigl(\bigcup_iE_i\bigr)=\sum_iP(F_i)\le\sum_iP(E_i)$; 有限情形用 P2.
- **考法**: 只求**上界**时用 (「证明概率 $\le0.1$」「证明某事件以正概率不发生」的反向用法); 与容斥对照: 容斥是等式, Boole 是不等式, 仅当 $P(E_i\cap E_j)=0$ 对所有 $i\ne j$ 时取等. 易错: 写成等号; 忘记 $F_i\subseteq E_i$ 是取 $\le$ 的唯一依据.
- **来源**: `Tut01 Q3` (可数版), `HW1 Q3` (有限版, hint 直接给构造); `题集01 练习3, 练习8`.

### P8. 链式法则 (multiplication / chain rule)

- **陈述**: 对事件 $E_1,\ldots,E_n$, 当出现的条件概率都有定义时,
  $$P(E_1\cap E_2\cap\cdots\cap E_n)=P(E_1)\,P(E_2\mid E_1)\,P(E_3\mid E_1\cap E_2)\cdots P(E_n\mid E_1\cap\cdots\cap E_{n-1}).$$
- **证明思路**: 把每个条件概率写成商, 相邻项的分子分母**望远镜相消**; 或对 $n$ 归纳 (官方解走代入相消).
- **关键步骤**:
  1. 对 $2\le i\le n$ 写 $P\bigl(E_i\mid E_1\cap\cdots\cap E_{i-1}\bigr)=\dfrac{P(E_1\cap\cdots\cap E_i)}{P(E_1\cap\cdots\cap E_{i-1})}$.
  2. 把这些 $n-1$ 个等式代入右端, 得 $P(E_1)\cdot\dfrac{P(E_1\cap E_2)}{P(E_1)}\cdots\dfrac{P(E_1\cap\cdots\cap E_n)}{P(E_1\cap\cdots\cap E_{n-1})}$.
  3. 相消后只剩 $P(E_1\cap\cdots\cap E_n)$.
  4. 归纳版: $P(F\cap E_n)=P(F)P(E_n\mid F)$ ($F=E_1\cap\cdots\cap E_{n-1}$), 再展开 $P(F)$.
  5. 条件: 每个分母 $>0$; 若某个分母为 0, 结论 $P\bigl(\bigcap_{i\le n}E_i\bigr)=0$ 仍真 (由单调性), 但公式本身无意义, 需先声明 (`§2 T6` 易错).
- **考法**: `HW1 Q2` 原题 (直接要求 show); 应用面极广 (A8 的全部题都是它的实例); 也常与「无放回 vs 有放回」对比考. 易错: 条件不累积; 未声明正概率; 把顺序换掉后仍写原来的条件 (乘积相同但中间因子不同).
- **来源**: `HW1 Q2` + official solution; `Lec Ch1 讲义 §1.3` + PDF §1.2.3; `题集01 P4`, `练习2`.

---

## 3. 30 秒决策表

| 题面信号 | 先试 | 若卡住 |
|---|---|---|
| 「至少一个」「没人」「min」 | A1 (取补) | 事件不独立 → A3 容斥 |
| 「重复直到首次发生」「无限次」 | A2 (按时刻分块) | 级数不收敛 → 先查 $p+q$ |
| 对称的「至少一个」(帽子 / 配对) | A3 ($\binom{n}{k}p_k$) | 先算 $p_k$ 的计数 |
| 分层数据 / 先选再抽 / 总体合格率 | A4 (划分 + 全概率) | 检查互斥 + 穷尽 |
| 「已知是次品, 来自哪条线」 | A5 (三列表) | 分母 = 乘积列之和 |
| 「是否独立」「求使独立的 $p$」 | A6 (两边都算) | 结构判据: 乘积空间 / 互斥 |
| 古典概型, 答案可疑 ($\frac12$ vs $\frac13$) | A7 (改有序) | 检查组合是否等可能 |
| 「依次」「无放回」 | A8 (链式) | 每步分母减一 |
| 集合恒等式 / 容斥的「一行证明」 | A9 (逐点 / 指示) | 双向包含 |
| 「证明」+ 公理 / 容斥 / Boole / 链式 / 补集 | P1–P8 | 对上号直接写骨架 |

---

## 附录 A: 源题索引

> 规则: 每道范围内源题至少出现一次; 同一思路只详写一个**完整例题**, 其余在「变体」与下表; 属 Ch2–Ch4 的题只登记 + cross-ref, 不在本文求解. 表中「完整例题」= 该 archetype 的完整例题.

### A.1 Tut01 (2026/09/08)

| 来源 | 题号 | 主题 | archetype | 备注 |
|---|---|---|---|---|
| Tut01 | Q1 | 分配律 $E\cap(F\cup G)=(E\cap F)\cup(E\cap G)$ | **A9 完整例题** | 元素追踪两向 + 指示变量一行版 |
| Tut01 | Q2(a) | 「直到 $E$ 或 $F$」的新样本空间 | **A2 完整例题 (之一)** | 截断列 $\{E,F,GE,GF,\ldots\}$; 常被漏 |
| Tut01 | Q2(b) | $E$ 先于 $F$ 的概率 $=\frac{P(E)}{P(E)+P(F)}$ | **A2 完整例题 (之一)** | 互斥分块 + 几何级数 |
| Tut01 | Q3 | 可数 Boole 不等式 | A2 / **P7** | 互斥化; 证明骨架见 P7 |
| Tut01 | Q4(a) | $n=2$ 无人拿对 $=\frac12$ | **A3 完整例题 (之一)** | 枚举; 也是 (b) 的校验 |
| Tut01 | Q4(b) | 一般 $n$ 错排概率 $\sum_{k\le n}(-1)^k/k!$ | **A3 完整例题 (之一)** | 对称化容斥 + 错排数 |

### A.2 Tut02

| 来源 | 题号 | 主题 | archetype | 备注 |
|---|---|---|---|---|
| Tut02 | Q1(a) | 已知恰好一命中, 是 George 的 $\frac29$ | **A1 完整例题 (之一)** | 与 (b) 对照: 分母 = 两块互斥之和, 不取补 |
| Tut02 | Q1(b) | 已知靶被命中, George 命中 $\frac{5}{12}$ | **A1 完整例题 (之一)** | 分母取补 + 独立 |
| Tut02 | Q2 | 三囚犯: 狱卒错 | A5 变体 | 关键是狱卒选择规则; 后验仍 $\frac13$ |
| Tut02 | Q3(a) | 樱桃带核概率 $\frac14$ | **A4 完整例题** | 划分 + 全概率; 或「排队看第 6 颗」 |
| Tut02 | Q3(b) | 已知带核, 猪吃到至少一核 $\approx0.742$ | A1 / A5 变体 | 条件内取补 + 组合计数 |
| Tut02 | Q4 | 飞机错座 $P(A\mid B)=\frac{n-2}{2(n-1)}$ | A8 变体 | 官方解闭链计数; $n=3$ 手算 $\frac14$ |

### A.3 HW1

| 来源 | 题号 | 主题 | archetype | 备注 |
|---|---|---|---|---|
| HW1 | Q1 | 归纳证明一般容斥 | **P4** | 官方解走归纳; 指示变量是第二条路 |
| HW1 | Q2 | 链式法则 | **P8** | 代入相消 |
| HW1 | Q3 | 有限 Boole | **P7** | hint 给互斥化构造 |
| HW1 | Q4(i) | 两厂尺子: 合格率 $\frac{17}{20}$ | A4 变体 | 先算 $P(D)=\frac{3}{20}$; 同一张表也是 A5 完整例题的合计行 |
| HW1 | Q4(ii) | 已知次品来自 I: $\frac89$ | **A5 完整例题 (之一)** | 与 (i) 共用一张表 |
| HW1 | Q5(i) | $A\perp B^c$ | **P6** | 差公式 |
| HW1 | Q5(ii) | $A\perp B\cap C$ | **P6** | 三重交提因子 |
| HW1 | Q5(iii) | $A\perp B\cup C$ | **P6** | 容斥展开后提 $P(A)$ |

### A.4 Test / Quiz

| 来源 | 题号 | 主题 | archetype | 备注 |
|---|---|---|---|---|
| Test01 past paper | Q1(a) | $A^c\perp B$ | **P6** | 差公式一步 |
| Test01 past paper | Q1(b) | $A^c\perp B^c$ | **P6** | 容斥 + 提因子 |
| Test01 past paper | Q1(c) | $A^c,B^c,C$ 相互独立 | **P6** | 三对 + 三重, 共 4 条 |
| Test01 past paper | Q1(d) | $A^c,B^c,C^c$ 相互独立 | **P6** | 目标独立 (whole family) |
| Test01 past paper | Q2 | 断棒: $X$ 的分布、$P(Y<\frac18)$、方差 | cross-ref Part02 | Ch2: 一维变换 + LOTUS + 方差 (`§2.3`, `§2.4`) |
| Test01 past paper | Q3 | 掷骰计分: 同值配对 / 重数计分的期望方差 | cross-ref Part02 | Ch2: 指示变量 + 期望方差 (`§2.2`, `§2.4`) |
| 旧 Test01 with sol | Q3(a) | 偶数白球概率的递推 $P_{n+1}=\alpha+(1-2\alpha)P_n$ | A4 变体 | 全概率建模在 Ch1; 解递推是代数 |
| 旧 Test01 with sol | Q3(b) | $P_{n+1}=\frac12+\frac12(1-2\alpha)^{n+1}\to\frac12$ | A4 变体 | 等比求和; Markov 视角 cross-ref Part04 `§4.2` |
| 旧 Test01 with sol | Q1 | 密度定常数 + CDF | cross-ref Part02 | Ch2 `§2.3` |
| 旧 Test01 with sol | Q2 | 用 CLT 估计 $P(\sum X_i>7)$ | cross-ref Part02 | Ch2 `§2.8` |
| 旧 Test01 with sol | Q4 | $Y\sim\mathrm{Unif}(0,1)$, $X\mid Y=y\sim\mathrm{Unif}(0,y)$, 求 $E[X]$、$\mathrm{Var}(X)$ | cross-ref Part03 | Ch3 `§3.3` + 全方差 `§3.2` |
| 旧 Test01 with sol | Q5 | $\mathrm{Var}(X_n)$ 的自指递推 | cross-ref Part03 | Ch3 全方差 `§3.2` |
| 旧 Test01 with sol | Q6 | 雨天 / 晴天泊松均值的混合 | cross-ref Part02 + Part03 | Ch2 泊松分布 `§2.2` + 全期望 / 全概率; 与 Ch5 泊松**过程**无关, 不属 `[范围外]` |

### A.5 Ch1 slides 例 (`Lec/Lec01 ... Ch01`)

| 来源 | 题号 | 主题 | archetype | 备注 |
|---|---|---|---|---|
| Lec Ch1 | Ex 1.1.2 | 单硬币 $S=\{H,T\}$ | A7 | 定义性示例, 无计算 |
| Lec Ch1 | Ex 1.1.3 | 两硬币有序 $S=\{HH,HT,TH,TT\}$ | A7 | 有序记录使「第一枚」可问 |
| Lec Ch1 | Ex 1.1.4 | 灯泡寿命 $S=[0,\infty)$ | A7 | 连续样本空间 |
| Lec Ch1 | Ex 1.1.6 | 掷骰: $\{4\}$ 基本 / $\{2,4,6\}$ 复合 | A9 | 定义性示例 (事件 = 子集) |
| Lec Ch1 | Ex 1.1.7 | 两硬币: $\{HH\}$ 基本 / $\{HH,HT\}$ 复合 | A9 | 同上 |
| Lec Ch1 | Ex 1.2.6 | 两孩: $P(BB\mid\text{至少一男})=\frac13$ | **A7 完整例题** | 有序 vs 无序的经典陷阱 |
| Lec Ch1 | Ex 1.2.7 | 两瓮: $P(H\mid W)=\frac{22}{67}$ | A5 变体 | 四结果不等可能; 基率谬误 |
| Lec Ch1 | Ex 1.2.8 | 信息把概率降到 $0$ | A5 变体 | 划分 $\{a\}$ / $\{b,c,d\}$ 的退化 Bayes |
| Lec Ch1 | Ex 1.2.9 | 信息不改变概率 $\Rightarrow$ 独立入口 | A6 变体 | $P(E\mid F)=\frac12=P(E)$ |
| Lec Ch1 | Ex 1.3.4 | 两两独立但不相互独立 | A6 变体 | 三对 $\frac1{36}$, 三重 $\frac1{36}\ne\frac1{216}$; 讲义另给「奇偶」版 (每对 $\frac14$, 三交 $\frac14\ne\frac18$) |
| Lec Ch1 | Ex 1.3.5 | 和 $6$ 与第一枚 $4$: 不独立 | **A6 完整例题 (之一)** | $\frac1{36}\ne\frac5{216}$ |
| Lec Ch1 | Ex 1.3.6 | 和 $7$ 与第一枚 $4$: 独立 | **A6 完整例题 (之一)** | 机制: 条件概率不随 $i$ 变 |
| Lec Ch1 | Ex 1.3.7 | 硬币 × 骰子乘积空间 | A6 变体 | 跨实验事件独立 |
| Lec Ch1 | §1.3.6 (无编号) | 一红三蓝无放回: 两次不独立 | **A8 完整例题** | $P(\text{二红}\mid\text{一红})=0$ vs $\frac14$ |

### A.6 Past paper (Ch1 部分)

| 来源 | 题号 | 主题 | archetype | 备注 |
|---|---|---|---|---|
| PP01 (2019-12-09) | Q1(a) | $P(U_1<t)=t$ | A1 (退化对照) | 目标事件是单个区间, 正向只有一块, 不需取补 —— 与 (d) 对照; 均匀分布计算 cross-ref Part02 |
| PP01 | Q1(b) | $P(U_2<t\mid U_1>s)=t$ | A6 变体 | 独立 ⇒ 条件事件不传信息 |
| PP01 | Q1(c) | $P(U_1<t\mid U_1>s)=\frac{t-s}{1-s}$ | A6 变体 | 同一变量 ⇒ 不可拆 |
| PP01 | Q1(d)–(h) | $\min/\max$ 的 cdf / pdf / 条件密度 / 联合密度 | cross-ref Part02 + Part03 | Ch2 `§2.3`, `§2.5`; Ch3 `§3.3.1`, `§3.5.3` |

### A.7 计数

| 类别 | 题数 | 小问 | 说明 |
|---|---|---|---|
| Tut01 | 4 | 6 | Q2、Q4 各 2 小问 |
| Tut02 | 4 | 6 | Q1、Q3 各 2 小问 |
| HW1 | 5 | 8 | Q4 (i)(ii) + Q5 (i)(ii)(iii) |
| Test01 past paper | 1 | 4 | Q1(a)–(d) |
| 旧 Test01 (with sol) | 1 | 2 | Q3(a)(b) |
| Ch1 slides 例 | 14 | 14 | 13 个编号 `Ex` + §1.3.6 无编号例 |
| PP01 Q1 (Ch1 部分) | 1 | 3 | (a)(b)(c); (d)–(h) 归 Ch2–Ch3 |
| **合计 (范围内)** | **30** | **43** | 无 orphan |
| cross-ref 登记 (不求解) | 7 | 16 | Test01 Q2 (3) + Q3 (2); 旧 Test01 Q1 (2), Q2 (1), Q4 (2), Q5 (3), Q6 (3) |
| cross-ref 登记 (PP01 同题剩余小问) | — | 5 | PP01 Q1(d)–(h), 归 Part02 / Part03, 已在 A.6 单列 |

---

## 附录 B: 技巧覆盖表

> 原知识点文档 §3 的 K1–K9 已整节删除, 技巧全部改写为本文 §1 的 A1–A9, 每个 A 配一道完整例题. 「变体数」= 该 A 的 `- **变体**:` 下的条目数 (同一 bullet 里并列的多个 source ID 记 1).

| 原技巧 | 现 A | 完整例题 | 变体数 | 状态 |
|---|---|---|---|---|
| K1 补事件 | A1 | `Tut02 Q1(a)(b)` | 5 | covered |
| K2 互斥化 | A2 | `Tut01 Q2(a)(b)` | 4 | covered |
| K3 容斥 + 对称计数 | A3 | `Tut01 Q4(a)(b)` | 3 | covered |
| K4 选划分 + 全概率 | A4 | `Tut02 Q3(a)` | 5 | covered |
| K5 Bayes 表格 | A5 | `HW1 Q4(i)(ii)` | 5 | covered |
| K6 有序 vs 无序样本空间 | A7 | `Ex 1.2.6` | 5 | covered |
| K7 独立性判定 | A6 | `Ex 1.3.5` + `Ex 1.3.6` | 6 | covered |
| K8 反例构造 | A6 (与 K7 合并为一条) | `Ex 1.3.4` (A6 变体; 另有讲义「奇偶」构造) | — | merged |
| K9 链式法则 | A8 | `Lec Ch1 §1.3.6` | 4 | covered |
| — (原无对应 K) | A9 | `Tut01 Q1` | 4 | covered (技巧要点自写) |

**读法**: K→A 为多对一时 (K7 + K8 → A6), 技巧要点合并写, 完整例题取能同时演示「判独立」与「构造反例」的成对题 `Ex 1.3.5` / `Ex 1.3.6`, 反例本身 (`Ex 1.3.4`) 放在变体并给出完整数值.

---

## 附录 C: 覆盖对照与自检

### C.1 源 → 本文

| source | item | doc section | status |
|---|---|---|---|
| `tut/Tut01.pdf` + sol | Q1–Q4 (6 小问) | A9, A2, P7, A3 | covered |
| `tut/Tut02.pdf` + sol | Q1–Q4 (6 小问) | A1, A5, A4, A8 | covered |
| `assignment/Homework01.pdf` + official sol | Q1–Q5 (8 小问) | P4, P8, P7, A4/A5, P6 | covered |
| `test&quiz/Test01 past paper.pdf` | Q1(a)–(d) | P6 | covered |
| 同上 | Q2, Q3 | — | cross-ref Part02 |
| `docs/archives/previous/test&quiz/Test01 with solution.pdf` | Q3(a)(b) | A4 变体 | covered |
| 同上 | Q1, Q2, Q4, Q5, Q6 | — | cross-ref Part02/Part03 |
| `Lec/Lec01 ... Ch01` | Ex 1.1.2–1.3.7 + §1.3.6 | A7, A9, A5, A6, A8 | covered |
| `final-review/PP01 ... 中文解析.md` | Q1(a)(b)(c) | A1, A6 | covered |
| 同上 | Q1(d)–(h) | — | cross-ref Part02/Part03 |
| `Part01 Ch01 ... 知识点.md` | §1 D1–D11, §2 T1–T14 (原 §3 K1–K9 已并入本文 A1–A8) | 全部由 A/P 反向引用 | covered |
| `cheatsheet.md` Ch1 | Def / Prop / Thm | 交叉核对, 无冲突 | n/a |
| `题集/题集01 ch01 foundations.md` | P1–P11, 练习 1–16 | 逐条对应本文 P1–P8 / A1–A9 | covered |

### C.2 与知识点文档的一致性

| 检查 | 结果 |
|---|---|
| 节号 (`§1 D*`, `§2 T*`) 是否与知识点文档一致 | 一致 (`D1–D11`, `T1–T14`); 原知识点 §3 K1–K9 已迁入本文 A1–A8 (见附录 B) |
| 结论数值是否一致 ($\frac13$, $\frac{22}{67}$, $\frac{2}{9}$, $\frac{5}{12}$, $\frac{8}{9}$, $\frac14$, $e^{-1}$) | 一致 |
| 「两两独立 ≠ 相互独立」所用构造 | 以原文 `Ex 1.3.4` 为准; 讲义「奇偶」版作备用, 已在 A6 变体注明 |
| Ch5 提法 | 只在文档头与附录 A.4 各一处声明「Ch5 泊松过程 `[范围外]`」, 并注明「泊松**分布**属 Ch2, 不是 `[范围外]`」; 正文无 Ch5 内容 |

### C.3 自检

- [x] 9 个 A 全部含「识别信号 / 技巧要点 / 核心步骤 / 完整例题 / 变体 / 易错 / 关联」; 每个完整例题都有题目原文 / 中文翻译 / 逐步解析 / `\boxed{}` 答案 / 为什么用这个技巧.
- [x] 8 个 P 全部含「陈述 / 证明思路 / 关键步骤 / 考法 / 来源」.
- [x] 每个 A 只有一个完整例题 (A6 的例题是成对对照题 `Ex 1.3.5` + `Ex 1.3.6`, 已注明).
- [x] 30 道范围内源题全部在附录 A 有行, 且都在某个「完整例题」或「变体」中出现; 无 orphan.
- [x] Ch2–Ch4 的 7 道题已标 cross-ref, 未在本文求解; 无 Ch5 内容.
- [x] 无编造: 所有数值均来自 `tut/* sol.pdf` / `HW01 official solution.pdf` / PPT 原文 / 直算; Tut02 Q4 的 $n=3$ 手算与 $\frac12$ 自查为独立校验 (已在 A8 注明).
- [x] 行内公式与独立公式块分隔符使用规范; 未使用范数双竖线记号; 全文无禁用竖线命令.
- [x] 未修改任何源文件或其他 final-review 文档.
