# Part04 Ch04 离散时间马尔可夫链 题解思路

> 生成: final-review skill | 课程: MATH3603 | 单元: Part04 (Ch04 Discrete-Time Markov Chains) | 源: `Lec/Lec01 probability theory lecture notes.pdf` Ch4 (页脚 57–85 = 物理 PDF 第 58–86 页); `Lec/Lec04 probability theory lecture notes Ch04 讲义.md`; `tut/Tut09.pdf`–`Tut11.pdf` (+ `Tut09 sol.pdf`–`Tut11 sol.pdf`); `assignment/Homework04.pdf` Q2–Q7 + `Homework04 official solution.pdf`; `assignment/Homework05.pdf` + `Homework05 解答.md`; `docs/archives/previous/test&quiz/Test02 with solution.pdf` Q1; `final-review/PP01 2019-12-09 Final 中文解析.md` Q4–Q5; `final-review/PP02 2021-12-09 Final 中文解析.md` Q4(b)/Q5/Q6; `final-review/PP03 2022-12-15 Final 中文解析.md` Q4/Q7/Q9; `final-review/PP04 2023-12-11 Final 中文解析.md` Q7
> 交叉核对: `cheatsheet.md` Ch4; `题集/题集04 ch04 markov chains.md` (只作覆盖对照, 不重复抄录)
> 最后更新: 2026-12-06
> 覆盖: 技巧 / 题型 A1–A13 (每个配一道完整例题) + 证明 P1–P11; 附录逐题索引
> 性质说明: 本文是**技巧库 + 完整例题集**: 每个 `A{k}` = 一个可迁移技巧 + 一道完整例题 (识别信号 / 技巧要点 / 核心步骤 / 题目原文 / 中文翻译 / 逐步解析 / 为什么用这个技巧), 解析可照着写进答卷; 同型题只在「变体」登记题号与一句话差异, 不重复解答. 需要其余同型题的官方解答时看 `tut/* sol.pdf`, `assignment/Homework0* official solution.pdf`, 或对应 PP 文档.
> 考试范围: Ch1–Ch4; **Ch5 Poisson 过程 `[范围外]`**, 本卷所有 Ch5 提法只作边界说明

**编号约定**: `A{k}` = 一个技巧 / 题型条目, 每条 = 识别信号 + 技巧要点 + 核心步骤 + 一道完整例题; 同型题全部进 `变体`, 不重复解答. `P{k}` = 证明 archetype. `知识点 §x Dn` / `知识点 §x Tn` 指配套知识点文档 [Part04 Ch04 离散时间马尔可夫链 知识点](<Part04 Ch04 离散时间马尔可夫链 知识点.md>) 的定义 / 定理编号 (该文档把原文 `Def 4.1.1` 依次编为 `D1`…`D15`, `Thm / Prop` 编为 `T1`…`T29`, **并已不再设技巧节**: 原 `K1`…`K13` 全部并入本文 `A1`…`A13`, 映射见附录 B); `Def 4.x.y` / `Prop 4.x.y` / `Thm 4.x.y` / `Cor 4.12.2` / `Ex 4.x.y` 是源 PDF 原文编号. 源题 ID 统一写成 `Tut09 Q1` / `HW04 Q5` / `Test02 Q1(c)` / `Ex 4.8.2` / `PP01 Q4(a)`.

**为什么按 archetype 而不是按题号**: 本章(final)的出题结构只有两种形态 —— (i) **一个转移矩阵 / 转移图连出 4–6 小问** (写 $P$ → 分类 → 平稳 → 首达 → 期望占用), Test02 Q1 与 PP01 Q4/Q5、PP02 Q5/Q6、PP03 Q4/Q9、PP04 Q7 都是这种; (ii) **一个定理直接考** (常返判据、赌徒破产公式、基本矩阵、灭绝概率). 把 51 道源题 (83 个小问) 压成 13 + 11 个套路后, 考场上只剩一件事: 认出这一问属于哪个 archetype, 照完整例题的第一步动笔.

**与知识点文档的分工**: 知识点文档负责"是什么 / 为什么" (定义、定理、证明思路、易错), 并已**整节删除技巧**; 本文负责"看到题先做什么", 每个 A{k} 详写一道**完整例题** (题目原文 + 中文翻译 + 逐步解析 + 为什么用这个技巧), 其余同型题全部进「变体」; 定理的**完整推导**归 P{k}. 两文的 `D/T` 与 `A/P` 编号可互查 (附录 C); 原 K1–K13 与 A1–A13 的对应见附录 B.

---

## 0. 使用方法

### 0.1 三条读法

1. **先看「识别信号」, 再限时做完整例题**. 每个 A{k} 的「完整例题」是唯一需要完整手算到答案的题 (题目原文 + 中文翻译 + 逐步解析 + 为什么用这个技巧), 就是这种题的答卷模板; 变体只扫题号与"关键第一步", 不重复做同类.
2. **证明题只走 `P{k}`**. 讲义给了完整证明的 (Thm 4.2.4 / Prop 4.3.3 / 4.4.2 / Thm 4.4.3 补全 / Thm 4.5.1 / Thm 4.6.4 / Thm 4.8.1 / Prop 4.8.3 / Prop 4.9.2 / Thm 4.11.2 / 4.11.3 / Thm 4.12.1) 按「关键步骤」复述; 讲义只给骨架的 (Thm 4.6.7 遍历定理、Thm 4.6.11 遍历平均、Pólya 的 $d=2,3$ 渐近阶) 标 `[拓展]` 或"讲义未给证明".
3. **组合题先拆成 2–4 个 archetype** (见 §0.4), 拆完再动笔; 不要从第一问的矩阵开始一路"顺便"往下算.

### 0.2 题干信号 → archetype 速查

| 题干出现 | 先想 | 去 |
|---|---|---|
| "write the one-step transition probability matrix", 给图 / 权重 $w_{ij}$ / 文字规则 | 状态空间 + 行归一 $p_{ij}=w_{ij}/\sum_kw_{ik}$ | A1 |
| "after $n$ steps", $P(X_n=j\mid X_0=i)$, $P^n$, "$E[X_n]$" | 矩阵幂 / 结构分解 / $\mu_n=\mu_0P^n$ | A2 |
| "specify the classes", "irreducible?", 给矩阵 | 只画 $p_{ij}>0$ 的箭头, 求 SCC | A3 |
| "transient or recurrent", "closed class" | 有限闭类 / 有出无回 / 级数判据 | A4 |
| "stationary distribution", "long-run proportion", "limiting", $xP=x$ | 解 $\pi=\pi P$ + 归一化 (+ 遍历性验证) | A5 |
| "period", "aperiodic", "does $\lim P^n$ exist" | $\gcd\{n:p_{ii}^{(n)}>0\}$; 层函数 | A6 |
| "probability of reaching $N$ before 0", "expected number of games", "until absorption" | 首步分析 $h_i=\sum_jp_{ij}h_j$ (+1 若期望) | A7 |
| "expected number of visits to $j$", $s_{ij}$, 有限链 + 吸收态 | $Q=(p_{ij})_{T}$, $G=(I-Q)^{-1}$ | A8 |
| "offspring", "extinction probability", "branching process" | 子代 PGF $G(s)$ + $\mu=G'(1-)$ | A9 |
| "random sum", "Poisson thinning", "generating function", 求 PMF | $G_N\circ G_Y$, 乘积, 唯一性 | A10 |
| "first return", "return probabilities", 一维最近邻 | $P_0=1+P_0F_0$, 中心二项级数 | A11 |
| 需要"最近两步" / 问"$\{(X_{n-1},X_n)\}$ 是否 Markov" | 状态增广 | A12 |
| 给一串**观测**, 问隐藏状态后验 / 下一个观测 | 枚举路径 + Bayes 加权 | A13 |
| "prove that ..." 出现 C-K / 等价关系 / 传播 / 周期不变 / 遍历 | 对应 `P{k}` | P1–P6 |
| "derive / show that $u_i$ satisfies ..." 赌徒破产 / 基本矩阵 / 矩 / PGF | 对应 `P{k}` | P7–P10 |
| "show that $\{X_n\}$ is a Markov chain" / "given the whole future ..." | 用定义 + 对历史求和 | P11 |

### 0.3 与知识点文档、Part01–03 的分工

| 内容 | 本文 | 主文档 |
|---|---|---|
| 转移矩阵 / 多步 / C-K / 类 / 常返 / 平稳 / 周期 / 基本矩阵 / 分支 / PGF / 返回时间 | A1–A11, P1–P10 | 本文 + 知识点 Ch4 |
| 状态增广、二元组链、链上观测 (HMM) | A12, A13 | 本文 |
| 条件概率、全概率、Bayes、独立性、反例构造 | 只引用 (A13 的归一化、HW04 Q2(b) 的反例) | **Part01** |
| 离散 / 连续分布的期望、方差、随机和、PGF 与 MGF 的关系 | 只引用 (A9 的方差、A10 的 PGF 定义) | **Part02** |
| 全期望 / 全方差 / 条件期望、"重新开始"的严格含义 | 只引用 (A7、P9 的方程来源) | **Part03** |

### 0.4 真题都是组合题: 先拆再写

| 真题 | 拆成 | 备注 |
|---|---|---|
| Test02 Q1 | A1 (a) → A5 (b) → A8 (c)(d) → A5 拓展 (e) | 加权图上的链; (e) 是 Metropolis 型构造 `[拓展]` |
| PP01 Q4 | A7 (a)(b)(c) → A2 (d) → A7 (e) → A8 (f) | 模式 $h,t,h,t$ 的状态机; (d) 是子随机矩阵迭代 |
| PP01 Q5 | A13 (a) → A13 (b) → A13 (c) | 两状态链 + 观测; 主计算是 Bayes 加权 |
| PP02 Q4 | (a) cross-ref Part01/Part02 → A8 (b)i → A7 (b)ii | (a) 是二项 + Ballot; 范围内只有 (b) 的两问 (0–4 赌徒破产) |
| PP02 Q5 | A1 (a) → A5 + A6 (b) | Ehrenfest 与例 4.1.6 逐字同型; "long run" 要补"周期 2"一句 |
| PP02 Q6 | A2 (a)(b) → A5 (c) → A12 (d) | 两状态链 + 每日消息; (d) 是"观测过程是否 Markov"的判别题 |
| PP03 Q4 | A1 (a) → A5 (b) | 图上访问者; $\pi_i\propto N_i^2$ 靠对称的 $\min$ |
| PP03 Q7 | A7 (a)(b)(c) → A7 + P7 (d) | 双向无限游走的命中概率; 平移不变 + $\beta_2=\beta_1^2$ + 选根 |
| PP03 Q9 | A13 (a)(b)(c) | 两状态隐链 + 三次阴性观测; 前向 Bayes |
| PP04 Q7 | A1 (a)i → P4/P6 (a)ii → A5 (a)iii; A1 (b)i → A2 (b)ii → A8 (b)iii | 七点树上的游走 + 迷宫老鼠; 两问都是"写矩阵 + 一类计算" |
| HW04 Q5 / HW05 Q1 | A3 → A4 (前者); A6 (后者) | **同一组三个矩阵**, 一个问类与常返, 一个问周期 |
| HW05 Q6 | A8 → (用 A7 的首步方程互检) | $s_{ij}$ 与 $f_{ij}$ 同一题两问 |
| HW05 Q7 | A9 → (P9 的最小不动点) | 三种子代分布, 三套根 |

---

## 1. 技巧与题型 (每个技巧一道完整例题)

### A1. 转移矩阵与状态设计 (transition matrix and state design)

- **技巧要点**: 拿到"给一段文字规则 / 给一张图 / 给一组权重 $w_{ij}$"的题, 先**把状态空间写死**再填矩阵 —— 状态是否合格只有一条标准: 给定 $X_n$ 后, 下一步的分布是否完全确定 (即状态有没有编码"预测下一步所需的全部历史"). 填表只有一条约定: **行 = 从, 列 = 到**, 权重型一律 $p_{ij}=w_{ij}/\sum_kw_{ik}$ 逐行归一, 每行写完立刻用行和 $=1$ 自检. 矩阵一旦写成, 马上**只画 $p_{ij}>0$ 的箭头**看图形状 (自环 / 单向边 / 几个强连通分量 / 是否二部), 因为后面所有分类、常返、周期、平稳分布的题都从这张图出发, 数值大小只在算平稳分布时才用.
- **识别信号**: "write the one-step transition probability matrix"; 给转移图 / 权重 $w_{ij}$ / 一段文字规则 ("每步均匀移一个球", "以 $1/2$ 从前门出发"); 或问"选什么状态".
- **第一步**: **先把状态空间写死** (编号、有限 / 可数), 再按"**行 = 从, 列 = 到**"填矩阵. 状态选得对不对的标准只有一条: 给定 $X_n$ 后, 下一步的分布是否完全确定 (§1 D2 的"状态必须编码全部必要历史").
- **核心步骤**:
  1. 列状态, 定顺序 (与后续分块、平稳向量顺序一致, 中途不改).
  2. 逐行填: 第 $i$ 行只放 $i$ 的**一步**去向; 权重型用 $p_{ij}=w_{ij}/\sum_kw_{ik}$.
  3. **行和检查**: 每行和为 $1$; 若某个元素难算, 用 $1$ 减同行其余项 (考场防漏项的最快自检).
  4. 文字题把"规则"译成"每行有几个非零元、各是多少"; 吸收边界写 $p_{00}=1$ 这类行.
- **完整例题** (`Test02 Q1(a)`):
  - **题目** (原文): Consider the graph in Figure 1 where each node represents a city and each edge $(i,j)$ is associated with a weight $w_{ij}$. Person A initially resides in city 1 (node 1) and moves from one city to another in the following manner. If this month the person resides in city $i$, then the next month he will reside in one of its neighbor city $j$ with probability proportional to $w_{ij}$. In other words, the one-step transition probability from $i$ to $j$ is given by
    $$P_{ij}=\frac{w_{ij}}{\sum_k w_{ik}}$$
    where $w_{ij}=0$ if $(i,j)$ is not an edge. Figure 1: $w_{12}=w_{21}=3$, $w_{23}=w_{32}=3$, $w_{14}=w_{41}=2$, $w_{34}=w_{43}=6$, $w_{24}=w_{42}=3$, $w_{13}=w_{31}=1$.
    (a) Let $X_n=i$ if person A resides in city $i$ during month $n$. Write the one-step transition probability matrix $P$ for the Markov chain $\{X_n,\ n\ge0\}$.
  - **中文翻译**: 考虑图 1, 其中每个节点代表一座城市, 每条边 $(i,j)$ 带一个权重 $w_{ij}$. 人物 A 初始住在城市 1 (节点 1), 并按如下方式在城市间移动: 若本月此人住在城市 $i$, 则下个月他以正比于 $w_{ij}$ 的概率住到它的某个邻城 $j$. 换言之, 从 $i$ 到 $j$ 的一步转移概率为 $P_{ij}=w_{ij}\big/\sum_k w_{ik}$, 其中当 $(i,j)$ 不是边时 $w_{ij}=0$. 图 1 给出: $w_{12}=w_{21}=3$, $w_{23}=w_{32}=3$, $w_{14}=w_{41}=2$, $w_{34}=w_{43}=6$, $w_{24}=w_{42}=3$, $w_{13}=w_{31}=1$. (a) 令 $X_n=i$ 表示人物 A 在第 $n$ 个月住在城市 $i$. 写出马尔可夫链 $\{X_n,\ n\ge0\}$ 的一步转移概率矩阵 $P$.
  - **解析**:
    1. **定状态与顺序**: 状态空间 $S=\{1,2,3,4\}$, 行、列都按 $1,2,3,4$ 排列 (后面 (b) 解 $xP=x$ 时 (c)(d) 的分块都沿用这个顺序, 中途不能改). 由题面 $w_{ii}=0$ (图上没有自环), 故 $p_{ii}=0$ 对四个状态都成立.
    2. **先算每行权数和** (就是归一化因子, 也是 (b)(e) 里反复出现的"度"):
       $$w_1=\sum_k w_{1k}=0+3+1+2=6,\quad w_2=3+0+3+3=9,\quad w_3=1+3+0+6=10,\quad w_4=2+3+6+0=11 .$$
    3. **逐行归一** ($p_{ij}=w_{ij}/w_i$; 第 $i$ 行只放 $i$ 的一步去向):
       - 第 1 行: $w_{11}=0$, $w_{12}=3$, $w_{13}=1$, $w_{14}=2$ ⇒ $\bigl(0,\ \tfrac{3}{6},\ \tfrac{1}{6},\ \tfrac{2}{6}\bigr)=\bigl(0,\ \tfrac12,\ \tfrac16,\ \tfrac13\bigr)$.
       - 第 2 行: $w_{21}=3$, $w_{22}=0$, $w_{23}=3$, $w_{24}=3$ ⇒ $\bigl(\tfrac13,\ 0,\ \tfrac13,\ \tfrac13\bigr)$.
       - 第 3 行: $w_{31}=1$, $w_{32}=3$, $w_{33}=0$, $w_{34}=6$ ⇒ $\bigl(\tfrac1{10},\ \tfrac3{10},\ 0,\ \tfrac6{10}\bigr)=\bigl(\tfrac1{10},\ \tfrac3{10},\ 0,\ \tfrac35\bigr)$.
       - 第 4 行: $w_{41}=2$, $w_{42}=3$, $w_{43}=6$, $w_{44}=0$ ⇒ $\bigl(\tfrac2{11},\ \tfrac3{11},\ \tfrac6{11},\ 0\bigr)$.
       合起来
       $$P=\begin{pmatrix}
       0&\tfrac12&\tfrac16&\tfrac13\\[1mm]
       \tfrac13&0&\tfrac13&\tfrac13\\[1mm]
       \tfrac1{10}&\tfrac3{10}&0&\tfrac35\\[1mm]
       \tfrac2{11}&\tfrac3{11}&\tfrac6{11}&0
       \end{pmatrix}.$$
    4. **行和自检**: $0+\tfrac12+\tfrac16+\tfrac13=1$; $\tfrac13+\tfrac13+\tfrac13=1$; $\tfrac1{10}+\tfrac3{10}+\tfrac35=1$; $\tfrac2{11}+\tfrac3{11}+\tfrac6{11}=1$ ✓ (四个分母 $6,9,10,11$ 就是第 2 步的 $w_i$).
    5. **读图 (为后续小问铺路)**: 四个状态两两有边 ($w_{ij}>0$ 对所有 $i\ne j$), 故图是完全图 $K_4$, **不可约**; 每行对角为 $0$; 但存在三角形 $1\to2\to3\to1$, 返回步数 $2$ (来回) 与 $3$ (三角) 互素 ⇒ 周期 $1$, **非周期**; 有限 + 不可约 + 非周期 ⇒ 遍历, 极限分布存在且等于平稳分布.
    6. **注意 $P$ 不对称**: 权重对称 $w_{ij}=w_{ji}$, 但 $p_{ij}=w_{ij}/w_i$ 用了**各自的行和**, 所以 $p_{13}=\tfrac16$ 而 $p_{31}=\tfrac1{10}$, $p_{14}=\tfrac13$ 而 $p_{41}=\tfrac2{11}$. 因此 $P$ 不是对称矩阵, 平稳分布**不是**均匀分布 —— 这正是 `Test02 Q1(b)(e)` 的题眼: 可观测的量是"度" $\sum_kw_{ik}$, 不是 $w_{ij}$ 本身 (详见 A5).
    - 答案: $\boxed{P=\begin{pmatrix}0&\frac12&\frac16&\frac13\\[0.5mm]\frac13&0&\frac13&\frac13\\[0.5mm]\frac1{10}&\frac3{10}&0&\frac35\\[0.5mm]\frac2{11}&\frac3{11}&\frac6{11}&0\end{pmatrix}}$
  - **为什么用这个技巧**: 这一问的全部难度只有两件事 —— "行归一用的是**本行**权数和"与"权重对称不等于 $P$ 对称"; 把这两点写对, (b) 的 $xP=x$、(c) 的暂态子矩阵、(d) 的行和、(e) 的 $\min$ 构造就都只是在这张 $P$ 上做机械运算, 一次写对等于省下后面四问的时间.
- **变体**:
  - `Ex 4.1.4`: 一般随机游走 $X_n=X_0+\sum_{k\le n}\xi_k$, $p_{ij}=q(j-i)$; 一步转移只依赖差 $j-i$, 这是"增量独立 ⇒ 马氏性"的最短例子.
  - `Ex 4.2.2`: 两状态手机模型 $P=\begin{pmatrix}\alpha&1-\alpha\\ \beta&1-\beta\end{pmatrix}$; $\beta$ 是"Android → iPhone", 落在 (第 2 行, 第 1 列).
  - `Ex 4.1.6`: Ehrenfest, $p_{k,k+1}=(r-k)/r$, $p_{k,k-1}=k/r$ (其余 $0$).
  - `Ex 4.1.5`: 分支过程, $p_{ij}=P\bigl(\sum_{m=1}^{i}\xi_{n,m}=j\bigr)$ (空和 $0$); $0$ 吸收.
  - `Ex 4.2.6` / `Ex 4.2.7`: 无限最近邻 / 加吸收边界 ($p_{00}=p_{NN}=1$) 的同一族链; 无限时不能写成有限矩阵.
  - `HW04 Q4`: 两硬币, $P=\begin{pmatrix}0.7&0.3\\0.6&0.4\end{pmatrix}$ (第 1 行 = 今天用硬币 1).
  - `HW05 Q3`: **状态 = 上次抽到的球的颜色** (不是"瓮的颜色"); 三行就是三个瓮的颜色比例.
  - `HW05 Q4`: **状态 = 前门处的鞋对数** $A_n\in\{0,\dots,k\}$; 内部 $p_{a,a}=1/2$, $p_{a,a\pm1}=1/4$; 边界 $p_{0,0}=3/4$, $p_{0,1}=1/4$, $p_{k,k}=3/4$, $p_{k,k-1}=1/4$.
  - `PP02 Q5(a)`: 计数型 Ehrenfest —— $X_n$ = 香港人数, $p_{i,i-1}=i/m$, $p_{i,i+1}=(m-i)/m$; 状态选"人数"就够 (与具体是哪 $i$ 个人无关).
  - `PP03 Q4(a)`: 图上访问者 —— $P_{ij}=\frac{\min(N_i,N_j)}{N_i^2}$ ($j\sim i$), 对角用 $1-\sum$ 补齐; 这一写法天然满足行和 $\le1$, 且让 (b) 的细致平衡一眼成立 (见 A5).
  - `PP04 Q7(a)(i)`: 七点树上的简单随机游走, $p_{ij}=1/d_i$ ($i\sim j$), 度 $d=(3,2,1,2,1,2,1)$.
  - `PP04 Q7(b)(i)`: 迷宫老鼠的非对称链 —— room $0$ 均分 $1/3$; 奇数号房 $3/4$ 远离 $0$、$1/4$ 回 $0$; 偶数号房只有一个邻居 ⇒ 概率 $1$.
- **易错**:
  - 行列方向写反 ("从 $i$ 到 $j$" 是第 $i$ 行第 $j$ 列); 行随机不是列随机.
  - 状态不够细 ⇒ 后面证马尔可夫性时崩 (HW05 Q3 若取"瓮的颜色"就错; `HW04 Q6` 取"已见种类数"恰好够). 经典反例: "最近两次掷硬币中正面的个数"不是马氏链 (给定它还需知道上一次结果), 补上辅助量、把状态改成 $(X_n,\text{上一次结果})$ 才是 (Tut11 Q2 的二元组链是同一思想, 见 A12).
  - 把"权重的对称性"当成"$P$ 的对称性" (Test02 Q1 的 $P$ 不对称).
  - 无限状态 / 吸收边界仍按有限矩阵处理, 漏掉"缺失质量".
- **关联**: `§1 D2–D4`; A3 (画图分类), A5 (解平稳), A12 (状态增广).

### A2. 多步转移、矩阵幂与 Chapman–Kolmogorov (multi-step transitions)

- **技巧要点**: 一切"$n$ 步之后"的量都归到 $P^n$ 或 $\mu_n=\mu_0P^n$ (行向量**右乘**). 动笔前先看 $P$ 有没有可用的代数结构 —— $P=aI+bJ$ 型用 $J^k=m^{k-1}J$ + 二项式, 两状态用特征值 $1$ 与 $\alpha-\beta$, 只问某个期望时用仿射递推 $E[X_{n+1}]=AE[X_n]+B$; 都没有才硬算幂. 上标 $(n)$ 永远是步数, 不是幂; 分段概率用 C-K ($P^{m+n}=P^mP^n$) 拼接, 证"正概率"时只保留和式中的一项.
- **识别信号**: 求 $p_{ij}^{(n)}$ / $P^n$ / $P(X_n=j)$ / $E[X_n]$; "after $n$ time steps"; 或"给定 $n$ 步后的分布".
- **第一步**: 写出 $P$, 判断只需 $\mu_n=\mu_0P^n$ (行向量右乘) 还是要 $P^n$ 的**显式**; 再找 $P$ 的结构 (两状态 / $aI+bJ$ / 递推).
- **核心步骤**:
  1. **结构分解**: 若 $P=aI_m+bJ_m$ ($J$ 全 $1$ 矩阵), 用 $J^k=m^{k-1}J$ ($k\ge1$) + 二项式 (因 $I$ 与 $J$ 交换).
  2. **两状态**: 特征值 $1$ 与 $\alpha-\beta$, 得闭式 $P^n=\mathbf{1}\pi+(\alpha-\beta)^n(\cdots)$ (§2 T2 的 `[拓展]` 手算检验).
  3. **期望演化**: 若 $\sum_yyp_{xy}=Ax+B$, 则 $E[X_{n+1}]=AE[X_n]+B$, 解仿射递推.
  4. **分段拼接**: 用 C-K 把"前 $n-r$ 步 + 后 $r$ 步"接起来 (Tut09 Q3 的正性证明; 见 P1 的下界技巧).
  5. **非吸收质量迭代**: 若只保留"尚未吸收"的分量, 就是子随机矩阵迭代 (PP01 Q4(d)).
- **完整例题** (`Tut09 Q5`, 与 `HW05 Q2` 同题):
  - **题目** (原文): A DNA nucleotide can take one of the four values in $\{A,C,G,T\}$. A standard model for nucleotide mutational change is given by a Markov chain. Specifically, in each time step, each nucleotide does not change with probability $1-3\alpha$ for some $0<\alpha<1/3$, or it mutates to one of the other 3 values with equal probability. Find the probability that a given nucleotide is the same as its initial value after $n$ time steps.
  - **中文翻译**: 一个 DNA 核苷酸可以取 $\{A,C,G,T\}$ 四个值之一. 核苷酸突变的标准模型由一条马尔可夫链给出: 具体地, 每一步中每个核苷酸以概率 $1-3\alpha$ 保持不变, 其中 $0<\alpha<1/3$; 否则它等概率地突变成其余 3 个值之一. 求给定的核苷酸经过 $n$ 步后仍与它的初始值相同的概率.
  - **解析**:
    1. **定状态与矩阵**: 状态 = 四种碱基, 顺序 $(A,C,G,T)$ 固定. 一步转移: 不动 $1-3\alpha$; 变成其余三个各 $\alpha$ (因为"等概率地"把概率 $\alpha$ 均分给 $3$ 个目标, 故每个目标恰为 $\alpha$). 于是
       $$P=(1-4\alpha)I_4+\alpha J_4,\qquad J_4=\begin{pmatrix}1&1&1&1\\1&1&1&1\\1&1&1&1\\1&1&1&1\end{pmatrix}.$$
       **核对分解**: 对角元 $(1-4\alpha)+\alpha=1-3\alpha$ ✓; 非对角元 $\alpha$ ✓. (写成 $(1-3\alpha)I+\alpha J$ 就错了, 对角会变成 $1-2\alpha$.)
    2. **算 $J$ 的幂**: $J_4^2=4J_4$ (每行每列都是 $1$, 相乘得 $4$), 归纳得
       $$J_4^k=4^{k-1}J_4,\qquad k\ge1 .$$
       (注意是 $4^{k-1}$ 不是 $4^k$: $J^1=4^{0}J$ 必须成立.)
    3. **二项式展开**: $I_4$ 与 $J_4$ 可交换, 故
       $$P^n=\sum_{k=0}^{n}\binom nk(1-4\alpha)^{n-k}\alpha^kJ_4^k
       =(1-4\alpha)^nI_4+\sum_{k=1}^{n}\binom nk(1-4\alpha)^{n-k}\alpha^k4^{k-1}J_4 .$$
    4. **凑成二项和**: 把 $4^{k-1}=\tfrac14\cdot4^k$ 提出:
       $$P^n=(1-4\alpha)^nI_4+\frac14\Bigl[\sum_{k=1}^{n}\binom nk(1-4\alpha)^{n-k}(4\alpha)^k\Bigr]J_4
       =(1-4\alpha)^nI_4+\frac{1-(1-4\alpha)^n}{4}J_4,$$
       其中用了 $\sum_{k=0}^{n}\binom nk(1-4\alpha)^{n-k}(4\alpha)^k=\bigl[(1-4\alpha)+4\alpha\bigr]^n=1$, 再减去 $k=0$ 项 $(1-4\alpha)^n$.
    5. **取对角元** (题目只要"与初值相同", 即 $p_{ii}^{(n)}$):
       $$p_{ii}^{(n)}=\bigl(P^n\bigr)_{ii}=(1-4\alpha)^n+\frac{1-(1-4\alpha)^n}{4}=\frac14+\frac34(1-4\alpha)^n .$$
       (顺带: $p_{ij}^{(n)}=\tfrac14-\tfrac14(1-4\alpha)^n$ 对 $i\ne j$, 因为 $(P^n)_{ij}=\frac{1-(1-4\alpha)^n}{4}$; 固定 $i$ 时 $p_{ii}^{(n)}+3p_{ij}^{(n)}=1$, 行和自检 ✓.)
    6. **两条自检**: (i) $n=0$ 给 $\tfrac14+\tfrac34=1$ ✓; (ii) $n=1$ 给 $\tfrac14+\tfrac34(1-4\alpha)=\tfrac14+\tfrac34-\tfrac{12}{4}\alpha=1-3\alpha$ ✓.
    7. **长期行为** (接 `HW05 Q2(b)`): 由 $0<\alpha<1/3$ 得 $1-4\alpha\in(-1/3,1)$, 故 $\lvert1-4\alpha\rvert<1$, $(1-4\alpha)^n\to0$, 于是 $p_{ij}^{(n)}\to\tfrac14$ 对一切 $i,j$ —— 每步等概率落在四种碱基上, 与 $P$ 双随机 + 不可约 + $p_{ii}>0$ 非周期 (即遍历) 的结论完全一致.
    - 答案: $\boxed{p_{ii}^{(n)}=\dfrac14+\dfrac34(1-4\alpha)^n,\qquad n\ge0}$
  - **为什么用这个技巧**: $4\times4$ 的矩阵硬乘 $n$ 次不可能在卷面上写完; 一旦看出 $P$ 是"单位阵 + 秩一矩阵"的组合, $J^k=4^{k-1}J$ 就把 $P^n$ 压成两个标量的组合, 二项式再把它化成显式. 这条路线对一切 $P=aI+bJ$ 型矩阵 (DNA、完全图上的随机游走、含"以固定概率跳到均匀分布"的链) 都一样, 属于必背模板.
- **变体**:
  - `HW05 Q2(a)`: 与 `Tut09 Q5` 同题 (再求一次 $p_{11}^{(n)}$); `HW05 Q2(b)`: 长期比例 (A5).
  - `HW04 Q3`: 三状态 $P$, $p_3=p_0P^3$ 得 $\bigl(\tfrac{43}{96},\tfrac{11}{48},\tfrac{31}{96}\bigr)$, $E[X_3]=\tfrac78$.
  - `HW04 Q4`: $p_3=\bigl(\tfrac{1333}{2000},\tfrac{667}{2000}\bigr)$, 即第三天用硬币 1 的概率 $0.6665$.
  - `Ex 4.2.5`: 手机模型 $P^4$, $P^8$ 的数值 (两行趋同).
  - `Ex 4.2.2` + `§2 T2`: $\mu_4=\mu_0P^4$ 的数值演算.
  - `Tut10 Q4(c)`: Ehrenfest 的 $E[X_n]=\frac d2+\bigl(\frac{d-2}{d}\bigr)^n\bigl(E[X_0]-\frac d2\bigr)$.
  - `Tut11 Q2`: 二元组链 $(X_{n-1},X_n)$ 的转移矩阵是"第一分量钉死"的稀疏 $0$-$1$ 结构, 一般不靠幂算, 靠状态转移图 (A12).
  - `PP01 Q4(d)`: 四状态子随机矩阵迭代 15 步, 得 $P(T>15)=\frac{2710489}{4782969}\approx0.5667$.
  - `PP02 Q6(a)(b)`: 两状态链 $P=\begin{pmatrix}0.4&0.6\\0.2&0.8\end{pmatrix}$, 一步 / 四步后用 $P_{i,0}p_0+P_{i,1}p_1$ 加权; 特征值 $1,0.2$, $P^n=\Pi+0.2^{\,n-1}(P-\Pi)$ (**指数是 $n-1$**) —— 详见 A13 的观测层.
  - `PP04 Q7(b)(ii)`: 带禁区 $\mathcal{A}=\{2,4,5,6\}$ 的五步路径概率 —— 允许集只剩 $\{0,1,3\}$, 逐段相乘后 $4$ 条路径各 $\frac1{432}$, 合计 $\frac1{108}$.
- **易错**:
  - $p_{ij}^{(n)}\ne p_{ij}^{\,n}$ (上标是步数).
  - $J^k=m^{k-1}J$ 不是 $m^kJ$; 二项式漏掉 $k=0$ 项, 或把 $P=aI+bJ$ 的系数写成 $a=1-3\alpha$ (对角元会错).
  - 行向量必须**右乘** $P$; $\mu_0P^4$ 不是 $P^4\mu_0$.
  - 只保留"未吸收"质量时, 漏出部分**不能回灌** (PP01 Q4(d) 的头号错误).
  - 把 $E[X_n]$ 当成把 $P$ 的元素各自取 $n$ 次幂.
- **关联**: `§2 T1/T2`; P1 (C-K), A5 (极限), A13 (观测下的预测).

### A3. 互通类、闭类与不可约 (classes, closed classes, irreducibility)

- **技巧要点**: 分类题只看**支撑**, 不看数值: 把 $p_{ij}>0$ 的箭头画出来 (自环也是边), 互通类就是这张有向图的强连通分量, 只有一个分量就不可约. 闭类判定用一句话: 该类的**所有行支撑都落在类内** (无出边); 有出边但无回边的类不是闭类, 也就一定是暂态. 报告时按类写 (先列类、再给闭 / 非闭、最后一句总结常返 / 暂态), 不要按状态逐个念.
- **识别信号**: "specify the classes", "which states communicate", "irreducible?", "closed class"; 给矩阵或转移图.
- **第一步**: **只画 $p_{ij}>0$ 的箭头** (完全不看数值大小), 然后找强连通分量 (SCC).
- **核心步骤**:
  1. 自环也算路径: $p_{ii}>0$ ⇒ $i$ 与自己同类 (平凡).
  2. 每个 SCC 就是一个互通类; 只有一个 SCC ⇔ 不可约.
  3. 看类间箭头: 有出无回 ⇒ 该类**不是**闭类; 无出边 (封闭) ⇒ 有限闭类必常返 (A4 / P4).
  4. 报告格式: 先列类, 再逐步给"闭 / 非闭", 最后一句话总结常返 / 暂态.
- **完整例题** (`HW04 Q5`, 取 $P_3$):
  - **题目** (原文): Specify the classes of the following Markov chains (which states are in the same class), and determine for all states whether they are transient or recurrent:
    $$P_3=\begin{pmatrix}
    \tfrac12&0&\tfrac12&0&0\\
    \tfrac14&\tfrac12&\tfrac14&0&0\\
    \tfrac13&0&\tfrac23&0&0\\
    0&0&0&\tfrac23&\tfrac13\\
    0&0&0&\tfrac12&\tfrac12
    \end{pmatrix}.$$
    > 说明: 原题同时给出 $P_1,P_2,P_3$ 三个矩阵; 这里完整解 $P_3$ (类结构最复杂的一个, 状态 $1,\dots,5$), $P_1/P_2$ 的结论进「变体」.
  - **中文翻译**: 指出下列马尔可夫链的类 (哪些状态在同一个类里), 并判断所有状态是暂态还是常返; 其中第三个矩阵 $P_3$ 如上式 (状态 $1,\dots,5$ 对应第 $1$ 行到第 $5$ 行).
  - **解析**:
    1. **只画正箭头** (状态 $1$–$5$, 忽略具体数值, 只记"$>0$"):
       $$1\to1,\ 1\to3;\qquad 2\to1,\ 2\to2,\ 2\to3;\qquad 3\to1,\ 3\to3;\qquad 4\to4,\ 4\to5;\qquad 5\to4,\ 5\to5 .$$
       自环 $1,2,3,4,5$ 各一个, 故每个状态都能回到自己 (平凡).
    2. **求强连通分量**: $1\leftrightarrow3$ (由 $1\to3$ 与 $3\to1$); $2\to1,3$ 但 $1,3$ 都**不**指向 $2$ (第 $2$ 列只有 $2$ 自己是正的: 列向量为 $(0,\tfrac12,0,0,0)^{\top}$), 所以 $2$ 只能与自己同类; $4\leftrightarrow5$ (由 $4\to5$ 与 $5\to4$). 于是类划分为
       $$\text{类: }\{1,3\},\qquad \{2\},\qquad \{4,5\}.$$
    3. **判闭类** (看每类的行支撑是否全在类内): $\{1,3\}$ 的第 $1,3$ 行支撑是 $\{1,3\}$ ⊆ 自身 ⇒ **闭**; $\{4,5\}$ 的第 $4,5$ 行支撑是 $\{4,5\}$ ⇒ **闭**; $\{2\}$ 的第 $2$ 行支撑是 $\{1,2,3\}\not\subseteq\{2\}$ ⇒ **非闭** (有出无回).
    4. **判常返 / 暂态**: 有限闭类必常返 (P4 / T9), 故 $\{1,3\}$ 与 $\{4,5\}$ 都常返; 对 $\{2\}$: 从 $2$ 出发以 $p_{21}=\tfrac14$ 一步进入闭类 $\{1,3\}$ 后**再也回不到** $2$, 故 $f_{22}\le 1-\tfrac14=\tfrac34<1$, 即 $2$ 暂态.
    5. **结论按类写** (不按状态逐个念): $\{1,3\}$ 闭且常返; $\{4,5\}$ 闭且常返; $\{2\}$ 非闭, 暂态. 链条整体**可约** (三个类), 有限链最终必进入某个闭类.
    6. **自检**: 行和 $1$ ✓; 再看"闭类的下标集合"与"非零元所在的列"是否一致 —— 若某闭类有出边, 它就不是闭类, 这一步能立刻抓出漏看的非零元.
    - 答案: $\boxed{\{1,3\}\text{ 闭, 常返};\quad \{4,5\}\text{ 闭, 常返};\quad \{2\}\text{ 非闭, 暂态}}$
  - **为什么用这个技巧**: 这一问的答案只由"哪些元为正"决定, 与 $\tfrac12,\tfrac14,\tfrac23$ 各是多少毫无关系; 画箭头 + 求 SCC 把"分类"变成看图, 而"闭类"只需查一次行支撑. 同一张图后面还要用来判周期 (A6) 与常返 (A4), 所以箭头画一次就够了.
- **变体**:
  - `Tut09 Q4` $P_1$: 非对角全正 ⇒ 一个类, 不可约, 常返 (且 $p_{ii}^{(n)}=\frac13+\frac23(-\frac12)^n$).
  - `Tut09 Q4` $P_2$: $0,1\to3$; $3\to2$; $2\to0,1$ ⇒ 全互通, 不可约.
  - `Tut09 Q4` $P_3$: 两个闭类 $\{0,2\},\{3,4\}$ + 暂态 $\{1\}$.
  - `Tut09 Q4` $P_4$: 闭类 $\{0,1\}$ 与吸收态 $\{2\}$; $3,4$ 暂态.
  - `HW04 Q5` $P_1$: 非对角全正 ⇒ 一个类, 不可约; $P_2$: $1,2\to4\to3\to1$ ⇒ 不可约.
  - `Ex 4.3.5`: 大量 $0$ 但每对状态可经正概率路径互达 ⇒ 不可约 (逐条给路径).
  - `Ex 4.3.6`: 三个类之间可以只有单向箭头; 单向**不合并**.
  - `Test02 Q1(c)`: 把状态 $4$ 改成吸收后, $\{1,2,3\}$ 变成暂态集 (为 A8 铺路).
- **易错**:
  - 把单向可达当同类 (最常见).
  - 忘记自环也算路径; 忘记"$i\to i$ 恒成立"($n=0$).
  - 看到某类有出边就判"非闭", 但不检查是否有**回**边.
  - 有限闭类一定常返, 不必算级数; 反过来"有限"+"不可约"也给常返.
- **关联**: `§1 D6–D8`, `§2 T3`; A4 (常返判定), P3, P4.

### A4. 常返与暂态判定 (recurrence vs transience)

- **技巧要点**: 先做 A3 的类划分, 再**按类**判常返 —— 常返性、暂态性、周期性都是类性质, 一类只需判一个代表状态. 有限情形一句话: 有限闭类 (含有限不可约) 必常返且正常返, 不算级数; 判暂态最快的形状是"有出无回" (从 $i$ 以正概率一步或几步进入某个回不来的闭类, 于是 $f_{ii}\le1-p<1$). 只有状态无限时才动级数判据 $\sum_np_{ii}^{(n)}=\infty$, 那一步交给 Stirling / 局部 CLT 估阶.
- **识别信号**: "determine whether each class is transient or recurrent", "are all states recurrent"; 状态空间有限或可数.
- **第一步**: 先做 A3 的类划分; **分类之后**才对每个类判常返 —— 常返性、暂态性都是类性质 (P3).
- **核心步骤**:
  1. **有限 + 闭类** (含不可约) ⇒ 常返, 且正常返 (§1 D13, §2 T9). 一句话写完, 不算级数.
  2. **暂态**: 找一条"离开后以正概率永不回来"的路径. 常用: 从 $i$ 有正概率一步/几步进入某个**不回到 $i$** 的闭类, 于是 $f_{ii}\le1-p<1$.
  3. **无限状态**: 只能用级数判据 $\sum_np_{ii}^{(n)}=\infty$ (P2) 或 $f_{ii}=1$; 一维最近邻走 P5.
  4. 结论按类写, 不按状态写; 最后补一句"有限链不能永远停在暂态 ⇒ 最终进入闭类".
- **完整例题** (`Tut09 Q4`, 取 $P_4$):
  - **题目** (原文): Specify the classes of the Markov chains corresponding to the following probability transition matrices, and determine whether each class is transient or recurrent:
    $$P_4=\begin{pmatrix}
    \tfrac14&\tfrac34&0&0&0\\[0.5mm]
    \tfrac12&\tfrac12&0&0&0\\[0.5mm]
    0&0&1&0&0\\[0.5mm]
    0&0&\tfrac13&\tfrac23&0\\[0.5mm]
    1&0&0&0&0
    \end{pmatrix}.$$
    > 说明: 原题同时给出 $P_1$–$P_4$ 四个矩阵; 这里完整解 $P_4$ (状态 $0,\dots,4$), 其余三个的结论进「变体」.
  - **中文翻译**: 指出下列概率转移矩阵所对应的马尔可夫链的类, 并判断每个类是暂态还是常返; 其中第四个矩阵 $P_4$ 如上式 (状态 $0,1,2,3,4$ 对应第 $1$ 行到第 $5$ 行).
  - **解析**:
    1. **画正箭头** (状态 $0$–$4$): $0\to0,1$; $1\to0,1$; $2\to2$; $3\to2,3$; $4\to0$. 自环 $0,1,2,3$ 各一个.
    2. **类划分**: $0\leftrightarrow1$ (双向有正概率), 且它们的行支撑都在 $\{0,1\}$ 内 ⇒ $\{0,1\}$ 闭; $2\to2$ 吸收 ⇒ $\{2\}$ 闭; $3\to2$ 或 $3$, 而 $2$ 不指向 $3$ ⇒ $3$ 单点、非闭; $4\to0$, 而 $0,1$ 都不指向 $4$ ⇒ $4$ 单点、非闭. 故
       $$\text{类: }\{0,1\}\ (\text{闭}),\qquad \{2\}\ (\text{闭}),\qquad \{3\}\ (\text{非闭}),\qquad \{4\}\ (\text{非闭}).$$
    3. **判常返**: $\{0,1\}$ 与 $\{2\}$ 都是**有限闭类** ⇒ 常返 (且有限 ⇒ 正常返), 不必算级数.
    4. **判暂态 (有出无回)**: 从 $3$ 出发, 以 $p_{32}=\tfrac13$ 一步进入吸收态 $2$, 此后 $2$ 永远停在 $2$, 再回不到 $3$, 故
       $$f_{33}\le 1-p_{32}=\tfrac23<1\ \Longrightarrow\ 3\text{ 暂态}.$$
       从 $4$ 出发, $p_{40}=1$ 一步进入闭类 $\{0,1\}$, 而 $\{0,1\}$ 没有指向 $4$ 的边, 故 $f_{44}=0<1$ ⇒ $4$ 暂态.
    5. **补一句全局图像**: 有限链不可能永远留在暂态, 故从 $3$ 或 $4$ 出发最终以概率 $1$ 进入 $\{0,1\}$ 或 $\{2\}$; 这正是"有限链 = 暂态 + 闭类"的结构.
    6. **自检**: 常返类的行支撑必须全在类内 ($\{0,1\}$: 行支撑 $\{0,1\}$; $\{2\}$: $\{2\}$) ✓; 暂态类必须有一条"出而不回"的边 ($3\to2$, $4\to0$) ✓.
    - 答案: $\boxed{\{0,1\}\text{ 常返};\quad \{2\}\text{ 吸收, 常返};\quad \{3\}\text{ 暂态};\quad \{4\}\text{ 暂态}}$
  - **为什么用这个技巧**: 有限链的常返性根本不需要碰级数 —— 闭类就是答案; 而暂态只需找一条"出而不回"的边. 把"$f_{ii}<1$"翻译成"有正概率进入回不来的闭类", 是本章最短的暂态论证, 也是考试写起来最省行数的写法.
- **变体**:
  - `Tut09 Q4` $P_1,P_2$: 不可约 + 有限 ⇒ 全部常返.
  - `Tut09 Q4` $P_3$: 两个闭类常返 + 暂态 $1$ (有 $1/4$ 概率进 $\{0\}$ 类且回不来).
  - `HW04 Q5` 三个矩阵: $P_1,P_2$ 全互通 ⇒ 常返; $P_3$ 见 A3.
  - `HW04 Q7`: Ehrenfest 全体常返 —— **有限 + 不可约**, 不可约性由 $p_{\ell,\ell\pm1}>0$ 的逐格路径给出 (见 P4).
  - `§4.5.1` (T7/P5): 一维最近邻 $p_{00}^{(2n)}=\binom{2n}{n}(pq)^n\sim(4pq)^n/\sqrt{\pi n}$ ⇒ $p=\tfrac12$ 常返, $p\ne\tfrac12$ 暂态 —— 无限状态才需要的级数路线.
  - `§4.5.2` (T8/P5): $\mathbb{Z}^d$ 对称游走 $p_{00}^{(2n)}\asymp n^{-d/2}$ ⇒ $d=1,2$ 常返, $d\ge3$ 暂态.
  - `Ex 4.1.6` / `Thm 4.5.1`: 同一结论的模型版与定理版.
  - `Thm 4.4.3` (P2): 无限状态时的唯一判据.
- **易错**:
  - "有限 ⇒ 常返"忘了不可约 (有限链可以有吸收态 + 暂态).
  - 把"能到达吸收态"当成"常返"; 把"$p_{ii}>0$"当成常返.
  - 只看 $p_{ii}^{(n)}\to0$ 就判暂态 —— 二维对称游走也趋于 $0$ 却常返, 必须看**可和性**.
  - 对暂态用 $f_{ii}=1$; 对常返用 $\sum_np_{ii}^{(n)}<\infty$.
  - 只判一个状态就下结论 (必须先确认同类).
- **关联**: `§1 D9/D13`, `§2 T5/T6/T9`; P2, P3, P4, P5.

### A5. 平稳分布与极限分布 (stationary and limiting distributions)

- **技巧要点**: 解 $\pi=\pi P$ 只要 $m-1$ 个分量方程 + 归一化 $\sum_j\pi_j=1$, 第 $m$ 个方程是冗余的. 动笔前先找结构, 能省一半计算: 双随机 + 不可约 ⇒ 均匀; 有细致平衡 ($\pi_ip_{ij}=\pi_jp_{ji}$) ⇒ 直接猜比例; 两状态直接套 $\pi_0=\beta/(\beta+1-\alpha)$; 图上随机游走 $\pi_i\propto d_i$. 解完必须回答"这到底是极限还是时间平均": 不可约 + 正常返 + 非周期才有 $\lim_np_{ij}^{(n)}=\pi_j$, 周期链只有 Cesàro 平均收敛.
- **识别信号**: "stationary distribution", "long-run proportion of time", "limiting probabilities", "find $x$ with $xP=x$"; 或"求长期平均".
- **第一步**: 写 $\pi=\pi P$ 的**分量方程** (取前 $m-1$ 个即可, 第 $m$ 个冗余) + $\sum_j\pi_j=1$; 动笔前先看结构 (双随机 / 细致平衡 / 度比例 / 二项不变).
- **核心步骤**:
  1. **先化简**: 挑出"只含两个未知量"的方程先解 (如 HW05 Q3 的白方程), 再回代.
  2. **归一化** 得 $\pi$; 检查 $\pi_j>0$.
  3. **验证收敛条件**: 有限 + 不可约 + 非周期 ⇒ 遍历, $\lim_np_{ij}^{(n)}=\pi_j$ (Thm 4.6.7, P6); 周期链只有 Cesàro / 时间平均收敛 (Thm 4.6.11).
  4. **长期比例** 用遍历定理: $\frac1N\sum_{n=1}^Nr(X_n)\to\sum_jr(j)\pi_j$; 取 $r=\mathbf{1}_{\{j\}}$ 得 $\pi_j$.
  5. **平均返回**: $\pi_j=1/m_j$, $m_j=E_jT_j^+$ (A11).
- **完整例题** (`HW05 Q3`):
  - **题目** (原文): Consider three urns, one colored red, one white, and one blue. The red urn contains 1 red and 4 blue balls; the white urn contains 3 white balls, 2 red balls, and 2 blue balls; the blue urn contains 4 white balls, 3 red balls, and 2 blue balls. At the initial stage, a ball is randomly selected from the red urn and then returned to that urn. At every subsequent stage, a ball is randomly selected from the urn whose color is the same as that of the ball previously selected and is then returned to that urn. In the long run, what proportion of the selected balls are red? What proportion are white? What proportion are blue?
  - **中文翻译**: 考虑三个瓮, 分别染成红色、白色、蓝色. 红瓮里有 1 个红球和 4 个蓝球; 白瓮里有 3 个白球、2 个红球和 2 个蓝球; 蓝瓮里有 4 个白球、3 个红球和 2 个蓝球. 初始时刻从红瓮中随机取一个球, 然后放回该瓮. 此后每一步, 从"颜色与上一次取出的球相同"的那个瓮中随机取一个球, 再放回. 长期来看, 取出的球中红、白、蓝各占多大比例?
  - **解析**:
    1. **定状态**: 状态 = **上一次取出的球的颜色** (不是"瓮的颜色"也不算瓮的编号), $S=\{R,W,B\}$; 这一步是本题唯一的设计点 —— 给定上一次的颜色, 下一次从哪个瓮抽就定了, 故下一步分布只依赖它.
    2. **写转移矩阵** (第 $i$ 行 = 上次是颜色 $i$ 时, 这次抽到各色的比例, 即该色瓮内的颜色组成):
       - 上次红 ⇒ 从红瓮抽: $1$ 红 $+4$ 蓝, 共 $5$ ⇒ $p_{RR}=\tfrac15$, $p_{RW}=0$, $p_{RB}=\tfrac45$.
       - 上次白 ⇒ 从白瓮抽: $3$ 白 $+2$ 红 $+2$ 蓝, 共 $7$ ⇒ $p_{WR}=\tfrac27$, $p_{WW}=\tfrac37$, $p_{WB}=\tfrac27$.
       - 上次蓝 ⇒ 从蓝瓮抽: $4$ 白 $+3$ 红 $+2$ 蓝, 共 $9$ ⇒ $p_{BR}=\tfrac13$, $p_{BW}=\tfrac49$, $p_{BB}=\tfrac29$.
       $$P=\begin{pmatrix}
       \tfrac15&0&\tfrac45\\[1mm]
       \tfrac27&\tfrac37&\tfrac27\\[1mm]
       \tfrac13&\tfrac49&\tfrac29
       \end{pmatrix}.$$
       行和自检: $\tfrac15+\tfrac45=1$; $\tfrac27+\tfrac37+\tfrac27=1$; $\tfrac13+\tfrac49+\tfrac29=\tfrac39+\tfrac49+\tfrac29=1$ ✓.
    3. **写平稳方程** $\pi=\pi P$, 即 $\pi_j=\sum_i\pi_ip_{ij}$:
       $$\pi_R=\tfrac15\pi_R+\tfrac27\pi_W+\tfrac13\pi_B,\qquad
       \pi_W=\tfrac37\pi_W+\tfrac49\pi_B,\qquad
       \pi_B=\tfrac45\pi_R+\tfrac27\pi_W+\tfrac29\pi_B .$$
       (第三个方程冗余; 只要前两个 + 归一化.)
    4. **先解只含两个未知量的白方程**: $\pi_W-\tfrac37\pi_W=\tfrac49\pi_B$ ⇒ $\tfrac47\pi_W=\tfrac49\pi_B$ ⇒ $\pi_W=\tfrac79\pi_B$.
    5. **回代红方程**: $\pi_R-\tfrac15\pi_R=\tfrac27\pi_W+\tfrac13\pi_B$ ⇒
       $$\tfrac45\pi_R=\tfrac27\cdot\tfrac79\pi_B+\tfrac13\pi_B=\tfrac29\pi_B+\tfrac39\pi_B=\tfrac59\pi_B
       \ \Longrightarrow\ \pi_R=\tfrac54\cdot\tfrac59\pi_B=\tfrac{25}{36}\pi_B .$$
    6. **归一化**: $\pi_R+\pi_W+\pi_B=\bigl(\tfrac{25}{36}+\tfrac79+1\bigr)\pi_B=\bigl(\tfrac{25}{36}+\tfrac{28}{36}+\tfrac{36}{36}\bigr)\pi_B=\tfrac{89}{36}\pi_B=1$, 故
       $$\pi_B=\tfrac{36}{89},\qquad \pi_W=\tfrac79\cdot\tfrac{36}{89}=\tfrac{28}{89},\qquad \pi_R=\tfrac{25}{36}\cdot\tfrac{36}{89}=\tfrac{25}{89}.$$
    7. **逐方程验算**: 红方程右边 $=\tfrac15\cdot\tfrac{25}{89}+\tfrac27\cdot\tfrac{28}{89}+\tfrac13\cdot\tfrac{36}{89}=\tfrac{5+8+12}{89}=\tfrac{25}{89}$ ✓; 蓝方程右边 $=\tfrac45\cdot\tfrac{25}{89}+\tfrac27\cdot\tfrac{28}{89}+\tfrac29\cdot\tfrac{36}{89}=\tfrac{20+8+8}{89}=\tfrac{36}{89}$ ✓.
    8. **"长期比例"要补一句收敛条件**: 有限 + 不可约 (三步都能互达) + $p_{RR}=\tfrac15>0$ ⇒ 非周期 ⇒ 遍历, 故长期比例就是 $\pi$ (初始从红瓮抽只改变 $\mu_0$, 不改变极限). 若题目问的是 $\lim_nP(X_n=R)$ 也一样, 因为极限存在且与初值无关.
    - 答案: $\boxed{(\pi_R,\pi_W,\pi_B)=\Bigl(\dfrac{25}{89},\dfrac{28}{89},\dfrac{36}{89}\Bigr)\approx(0.281,0.315,0.404)}$
  - **为什么用这个技巧**: 三个方程的 $3\times3$ 线性系统直接消元也能做, 但"先找只含两个未知量的方程"把计算量砍到一行动一个除法; 而"长期比例"四个字背后必须补上"有限 + 不可约 + 非周期 ⇒ 极限 = 平稳"这一句, 否则周期链上同样的计算会给出错误结论.
- **变体**:
  - `Test02 Q1(b)`: 解 $xP=x$. 因 $w_{ij}=w_{ji}$ 且 $x_i\propto\sum_kw_{ik}$, 有 $x_ip_{ij}=x_iw_{ij}/w_i=w_{ij}/W=x_jp_{ji}$ (细致平衡), 故 $x=(6,9,10,11)/36=\bigl(\frac16,\frac14,\frac5{18},\frac{11}{36}\bigr)$.
  - `Tut11 Q1`: $\pi P=\pi\Rightarrow\pi P^k=\pi$ (概率解释: 平稳初值下 $k$ 步后仍平稳); 逆命题不成立.
  - `Tut10 Q3`: Ehrenfest 的 $\mathrm{Bin}(d,\frac12)$ 不变性 —— 分 $x=0$、$x=d$、$1\le x\le d-1$ 三种情形直接算 $P(X_1=x)$, 中间情形用 $x\binom dx+(d-x)\binom dx=d\binom dx$ 凑恒等式, 是"**不变分布**"最干净的验证.
  - `HW05 Q2(b)`: $P$ 双随机 + 不可约 + 非周期 ⇒ 均匀 $(1/4,\dots,1/4)$.
  - `HW05 Q4`: 跑鞋链对均匀分布满足细致平衡 ($p_{a,a+1}=p_{a+1,a}=1/4$) ⇒ $\pi_a=1/(k+1)$.
  - `Ex 4.6.9`: 两状态 $\pi_0=\frac{\beta}{\beta+1-\alpha}$, $\pi_1=\frac{1-\alpha}{\beta+1-\alpha}$; 数值 $(4/7,3/7)$.
  - `Ex 4.6.10`: 阶层流动 $\pi\approx(0.0624,0.6234,0.3142)$.
  - `Test02 Q1(e)` `[拓展]`: 取 $\alpha_{ij}=\min(x_i/x_j,1)$ 使长期四个城市等频率 (离散 Metropolis; 被拒绝则留在 $i$). 考试重点是"平稳方程 + 接受概率"的构造, 不是遍历性证明.
  - `PP02 Q5(b)`: Ehrenfest 的平稳分布 $\mathrm{Bin}(m,\frac12)$, 用细致平衡 $\binom mi(m-i)=\binom m{i+1}(i+1)$ 一行验证; **必须补一句"周期 2 ⇒ $\lim_nP(X_n=i)$ 不存在, 长期指平均比例"**.
  - `PP02 Q6(c)`: 长期 good 比例 $=\pi_0p_0+\pi_1p_1=\frac{p_0+3p_1}{4}$ (用平稳分布加权, 不是用某一天的分布).
  - `PP03 Q4(b)`: 猜 $\pi_i\propto N_i^2$, 用细致平衡 $\pi_iP_{ij}=\frac{\min(N_i,N_j)}{\sum_kN_k^2}=\pi_jP_{ji}$ 验证 —— 对称的 $\min$ 是题眼; 有周期也不影响"比例".
  - `PP04 Q7(a)(iii)`: 无向图简单游走的度数公式 $\pi_i=d_i/\sum_jd_j=(3,2,1,2,1,2,1)/12$, 并逐点验证 $(\pi P)_i=\sum_{j\sim i}\frac{d_j}{12}\cdot\frac1{d_j}=\frac{d_i}{12}$.
- **易错**:
  - 只解方程不归一化; 忘记检查 $\pi_j\ge0$.
  - 可约链直接求"一个"平稳分布 (应按闭类分别解, 一般不唯一).
  - "有平稳分布" ⇏ "$P^n$ 收敛" (交替链 $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ 有 $(1/2,1/2)$ 但 $P^n$ 振荡).
  - "双随机 ⇒ 均匀" 需要**不可约** (否则可在各闭类上分别均匀).
  - 题目问"long-run proportion"时, 周期链要答**时间平均**而不是 $\lim_np_{ij}^{(n)}$.
- **关联**: `§1 D10–D14`, `§2 T11–T13`; A11 ($m_j=1/\pi_j$), P6, A13 (后验 ≠ 平稳).

### A6. 周期判定 (periodicity)

- **技巧要点**: 周期是类性质, 每类只取一个状态算 $d(i)=\gcd\{n\ge1:p_{ii}^{(n)}>0\}$. 最快的一步: 有自环 ⇒ $1\in D_i$ ⇒ $d=1$; 想证 $d=1$, 只需找到两个**互素**的返回步数 (常用 $2$ 与 $3$) 并给出具体正概率回路. 想证 $d=k>1$ 必须两步: 构造**层函数** $\varphi:S\to\mathbb{Z}_k$ 使每条正转移都让 $\varphi$ 增加 $1\pmod k$ (于是返回步数全是 $k$ 的倍数, $k\mid d$), 再找一条长度恰为 $k$ 的返回 ($d\mid k$), 两边夹住才得 $d=k$; 只报"最短返回时间"是错的.
- **识别信号**: "determine the period of all states", "aperiodic?", "does $\lim_nP^n$ exist".
- **第一步**: 取**一个**状态 (周期是类性质, 每类只需一个), 列出所有可能的返回步数 $D_i=\{n\ge1:p_{ii}^{(n)}>0\}$.
- **核心步骤**:
  1. **有自环** ⇒ $1\in D_i$ ⇒ $d(i)=1$ (最快的一步).
  2. **证 $d=1$**: 找到两个**互素**的返回步数 (最常用 $2$ 与 $3$), 给出具体正概率路径 (用 C-K 下界, 只保留一条路径).
  3. **证 $d=k>1$**: 两步走 —— (i) 构造**层函数** $\varphi:S\to\mathbb{Z}_k$, 使每条正转移都让 $\varphi$ 增加 $1\pmod k$; 于是任意返回步数都是 $k$ 的倍数 ⇒ $k\mid d$; (ii) 找一条长度恰为 $k$ 的返回 ⇒ $d\mid k$; 合起来 $d=k$.
  4. 只报每个**类**的周期, 并注明暂态也可以有周期.
- **完整例题** (`HW05 Q1`, 取 $P_2$):
  - **题目** (原文): Determine the period of all states in all Markov chains below
    $$P_2=\begin{pmatrix}
    0&0&0&1\\
    0&0&0&1\\
    \tfrac13&\tfrac23&0&0\\
    0&0&1&0
    \end{pmatrix}.$$
    > 说明: 原题同时给出 $P_1,P_2,P_3$ 三个矩阵; 这里完整解 $P_2$ (周期 $\ne1$, 必须用层函数), $P_1/P_3$ 的结论进「变体」.
  - **中文翻译**: 求下列所有马尔可夫链中所有状态的周期; 其中第二个矩阵 $P_2$ 如上式 (状态 $1,2,3,4$ 对应第 $1$ 行到第 $4$ 行).
  - **解析**:
    1. **画正箭头**: $1\to4$; $2\to4$; $3\to1$, $3\to2$; $4\to3$. 图强连通 (从任一状态可绕回任一状态), 故**不可约**, 四个状态同周期 (T10), 只需算一个.
    2. **猜周期**: 没有自环; 箭头把状态分成两层循环 $\{1,2\}\to\{4\}\to\{3\}\to\{1,2\}$, 三步一循环 ⇒ 猜 $d=3$. 但"三步"只是**最短**返回长度, 必须证没有更短的组合.
    3. **构造层函数** $\varphi:\{1,2,3,4\}\to\mathbb{Z}_3$:
       $$\varphi(1)=\varphi(2)=0,\qquad \varphi(4)=1,\qquad \varphi(3)=2 .$$
       逐条验证每条正转移都让 $\varphi$ 加 $1\pmod 3$:
       $$1\to4:\ 0+1=1=\varphi(4)\ ✓;\qquad 2\to4:\ 0+1=1\ ✓;\qquad 4\to3:\ 1+1=2=\varphi(3)\ ✓;$$
       $$3\to1:\ 2+1=3\equiv0=\varphi(1)\ ✓;\qquad 3\to2:\ 2+1\equiv0=\varphi(2)\ ✓ .$$
    4. **由层函数得 $3\mid d$**: 从 $i$ 出发走 $n$ 步必落在层 $\varphi(i)+n\pmod 3$ (归纳: 每一步 $\varphi$ 加 $1$). 若 $n\in D_i$ (返回 $i$), 则 $\varphi(i)+n\equiv\varphi(i)$ ⇒ $n\equiv0\pmod 3$ ⇒ $D_i\subseteq\{3,6,9,\dots\}$ ⇒ $3\mid d(i)$.
    5. **再找长度恰为 $3$ 的返回**: 回路 $1\to4\to3\to1$ 的概率为 $1\cdot1\cdot\tfrac13=\tfrac13>0$, 故 $3\in D_1$ ⇒ $d(1)\mid 3$ (周期的定义是 $D_1$ 的最大公约数, 它整除 $D_1$ 中每个元素).
    6. **夹住**: $3\mid d(1)$ 且 $d(1)\mid 3$ ⇒ $d(1)=3$; 由类性质 (T10) 得四个状态周期都是 $3$.
    7. **直觉**: 链按 $\{1,2\}\to\{4\}\to\{3\}\to\{1,2\}$ 一层一步轮转, 故 $\lim_nP^n$ 不存在; 长期只能谈时间平均.
    - 答案: $\boxed{d(1)=d(2)=d(3)=d(4)=3}$
  - **为什么用这个技巧**: "状态按三层轮转"只是直觉, 卷面上要证"没有别的返回步数"必须靠层函数 —— 它把"每条边都加 1"翻译成"返回步数全是 $k$ 的倍数", 一行覆盖所有可能的路径; 再用一条长度恰为 $k$ 的回路反向夹住, 周期就唯一确定了.
- **变体**:
  - `HW05 Q1` $P_1$: 返回 $2$ 步 ($1\to2\to1$) 与 $3$ 步 ($1\to2\to3\to1$) 互素 ⇒ $d=1$.
  - `HW05 Q1` $P_3$: 每个状态都有正自环 ⇒ 全为 $1$; **暂态 $2$ 也有周期 $(=1)$**.
  - `Tut09 Q3`: 某 $r$ 使 $P^r$ 全正 ⇒ 对 $n\ge r$ 有 $P^n$ 全正 (C-K + 行和), 等价于"不可约 + 非周期"的矩阵判据.
  - 交替链 $P=\begin{pmatrix}0&1\\1&0\end{pmatrix}$: $D=\{2,4,6,\dots\}$ ⇒ $d=2$ (二部结构的极端例子).
  - `Ex 4.2.6`: 最近邻游走只在偶数步返回 ⇒ $d=2$ (二部结构).
  - `Ex 4.1.6`: Ehrenfest 每步换一球 ⇒ 奇偶层交替 ⇒ $d=2$.
  - `PP02 Q5`: 同一 Ehrenfest 链 (香港 / 上海) 周期 $2$ —— 回到 $i$ 必须偶数步, 故 $\lim_nP(X_n=i)$ 不存在, 只有 Cesàro 平均收敛.
  - `PP04 Q7(a)`: 七点树是二部图 (部集 $\{0,2,4,6\}$ 与 $\{1,3,5\}$) ⇒ 周期 $2$; 题目只问"长期比例", 所以仍然答 $\pi$.
- **易错**:
  - 把"最短返回时间"当周期 ($2$ 步返回不代表 $d=2$).
  - 由 $p_{ii}=0$ 断言"周期 $>1$" (还要看有没有互素的返回步数).
  - 层函数方向不一致 (有的边 $+1$ 有的 $-1$), 导致结论作废.
  - 只算一个状态却忘了先说明"周期是类性质" (跨类不能借用).
- **关联**: `§1 D12`, `§2 T10`; P3 (类性质证明), P6 (收敛条件), A5.

### A7. 首步分析、赌徒破产与命中概率 (first-step analysis)

- **技巧要点**: 一切"从 $i$ 出发"的量 (命中概率 / 吸收概率 / 期望吸收时间 / 期望局数) 都设成未知函数, 对**第一步**条件化: 概率方程 $h_i=\sum_jp_{ij}h_j$ **不加常数**, 期望方程 $m_i=1+\sum_jp_{ij}m_j$ **加 $1$** (已走一步), 再配边界条件, 缺边界就只差一个齐次解. 最近邻结构把方程化成增量等比 $d_{i+1}=(q/p)d_i$, 求和 + 边界定常数; $p=q$ 时退化为线性, 必须单独解. 变体先平移 / 换坐标到 $\{0,\dots,N\}$; 若题目给的是"已知最终结果"的条件概率, 再套一次 Bayes.
- **识别信号**: "probability of reaching $N$ before $0$", "probability of ever hitting $j$", "expected number of games / steps until absorption", 一切"从 $i$ 出发"的量.
- **第一步**: 设未知函数 ($h_i$ = 概率, $m_i$ = 期望), 对**第一步**条件化: 概率方程 $h_i=\sum_jp_{ij}h_j$ **不加常数**; 期望方程 $m_i=1+\sum_jp_{ij}m_j$ **加 $1$** (已走一步). 然后写边界.
- **核心步骤**:
  1. 定状态与边界 (吸收态处取值已知); 只有递推没有边界 ⇒ 差一个齐次解, 答案不唯一.
  2. 最近邻结构: 把 $p(h_{i+1}-h_i)=q(h_i-h_{i-1})$ 改成 $d_i=h_i-h_{i-1}$ 的**等比** $d_{i+1}=(q/p)d_i$.
  3. 求和 $h_i=\sum_{k=1}^{i}d_k$ + 边界定常数; $p=q$ 时二阶差分为 $0$ (线性), **必须单独解**.
  4. 变体先**平移 / 换坐标**到 $\{0,\dots,N\}$ (赢 $n$ 输 $m$ 是标准变形).
  5. 有"条件化于未来事件"的问法时用 Bayes: $P_i(A\mid W)=P_i(A)P_{X_1}(W)/P_i(W)$.
- **完整例题** (`HW05 Q5`):
  - **题目** (原文): Suppose that on each play of the game a gambler either wins 1 with probability $p$ or loses 1 with probability $1-p$. The gambler continues betting until she or he is either winning $n$ or losing $m$. What is the probability that the gambler quits a winner?
  - **中文翻译**: 假设每一次赌博, 赌徒以概率 $p$ 赢 1, 以概率 $1-p$ 输 1. 赌徒一直赌到"累计赢 $n$"或"累计输 $m$"为止. 求他以赢家身份离开的概率.
  - **解析**:
    1. **建模**: 令 $S_k$ 为前 $k$ 局的净收益, $S_0=0$; 停止时刻 $T=\inf\{k\ge0:S_k\in\{-m,n\}\}$. 所求为 $P(S_T=n)=P_0(\text{先到 }n\text{ 而非 }-m)$.
    2. **平移**: 令 $Y_k=S_k+m$, 则 $Y_0=m$, 状态空间 $\{0,1,\dots,N\}$, **上界 $N=m+n$**, 两端 $0$ 与 $N$ 吸收. 设 $u_i=P_i(Y\text{ 先到 }N)$, 则所求为 $u_m$.
    3. **首步分析** (概率方程, 不加常数): 从 $i$ ($1\le i\le N-1$) 出发, 下一步以概率 $p$ 到 $i+1$、以 $q=1-p$ 到 $i-1$, 由马氏性重新开始:
       $$u_i=pu_{i+1}+qu_{i-1},\qquad u_0=0,\quad u_N=1 .$$
    4. **化增量等比**: 移项 $pu_i-pu_{i+1}=qu_{i-1}-qu_i$, 即 $p(u_{i+1}-u_i)=q(u_i-u_{i-1})$. 令 $d_i=u_i-u_{i-1}$, 得 $d_{i+1}=\frac qp\,d_i$, 故 $d_i=(q/p)^{i-1}d_1$.
    5. **求和**: $u_i=\sum_{k=1}^{i}d_k=d_1\sum_{k=0}^{i-1}(q/p)^k=d_1\dfrac{1-(q/p)^i}{1-q/p}$ ($p\ne q$).
    6. **边界定常数**: $u_N=1$ ⇒ $d_1=\dfrac{1-q/p}{1-(q/p)^N}$, 代回
       $$u_i=\frac{1-(q/p)^i}{1-(q/p)^N},\qquad 1\le i\le N .$$
       所求
       $$\boxed{\ P(\text{赢着离场})=u_m=\frac{1-(q/p)^{m}}{1-(q/p)^{m+n}}\ }\qquad\Bigl(p\ne\tfrac12\Bigr).$$
    7. **$p=q=\tfrac12$ 单独解**: 此时 $d_{i+1}=d_i$, 所有增量相等 ⇒ $u_i=u_0+i\,d_1=i/N$ (线性), 边界 $u_N=1$ 给 $d_1=1/N$, 故
       $$\boxed{\ P(\text{赢着离场})=\frac{m}{m+n}\ }\qquad\Bigl(p=\tfrac12\Bigr).$$
    8. **补"$T<\infty$ a.s."**: 设 $0<p<1$. 任意连续 $N=m+n$ 局全部同向的概率 $\ge\min(p,q)^{N}>0$; 把时间按长度 $N$ 分块, 每块内"走满 $N$ 步同向"独立地以概率 $\ge\delta:=\min(p,q)^N$ 发生, 故
       $$P(T>kN)\le(1-\delta)^k\to0,$$
       即 $T<\infty$ a.s., 于是 $u_i$ 确实是真正的吸收概率 (不是"可能永不吸收"的缺损量).
    9. **两条自检**: (i) $m=n$ 时 $u_m=\frac{1-(q/p)^m}{1-(q/p)^{2m}}=\frac{1}{1+(q/p)^m}$, 对称性要求 $p\leftrightarrow q$ 时答案变 $1-u_m$ ✓; (ii) $p=\tfrac12$ 给 $m/(m+n)$, 与 $p\to\tfrac12$ 的极限一致 (洛必达) ✓.
    - 答案: $\boxed{u_m=\dfrac{1-(q/p)^{m}}{1-(q/p)^{m+n}}\ (p\ne\tfrac12);\qquad u_m=\dfrac{m}{m+n}\ (p=\tfrac12)}$
  - **为什么用这个技巧**: 题目只给"赢 $n$ 或输 $m$", 与标准赌徒破产差一个平移; 平移之后方程就是标准二阶递推, 而"概率方程不加常数、期望方程加 1"这一条决定了方程是齐次还是非齐次 —— 记错这一条, 后面的解全废.
- **变体**:
  - `Tut11 Q4`: 同一模型的**期望局数** $m_i=1+pm_{i+1}+qm_{i-1}$, $m_0=m_N=0$; 解见 P7 ($p\ne q$ 与 $p=q$ 两支).
  - `Tut11 Q3`: 已知最终获胜时下一局赢的条件概率 $=pu_{i+1}/u_i$ ($p\ne\frac12$), $=\frac{i+1}{2i}$ ($p=\frac12$); 做法是 Bayes + 马尔可夫性 (P7 变体).
  - `Tut10 Q1`: 反向马氏性 —— 条件化于**未来**时同样只留相邻因子, 与本题的 Bayes 条件化同源 (P11).
  - `Tut10 Q4(a)(b)`: 一步条件期望给仿射递推 $E[X_{n+1}]=AE[X_n]+B$; 注意这里**没有** $+1$ 项, 因为求的是下一步的状态值而不是"已走步数" (矩阵幂路线见 A2).
  - `Ex 4.2.7` + `§4.7.3`: 有限 $N$ 的 $u_i$ 与 $N\to\infty$ 极限 ($p>\frac12$: $1-(q/p)^i$; $p\le\frac12$: $0$).
  - `§4.7.2`–`§4.7.3` (T14/T15): 标准赌徒破产的 $u_i$ 与期望时长 $m_i$ 两支公式的完整推导见 P7.
  - `§4.8.1` (T16): 基本矩阵的首步分解 $G=I+QG$ 就是同一个「对第一步条件化」动作在矩阵层面的写法 (见 A8 的解析第 1 步).
  - `PP01 Q4(a)(b)(c)` `[拓展]`: 模式 $h,t,h,t$ 的等待时间, 状态 = 已匹配前缀 ($\varnothing,h,ht,hth$), 首步方程给 $\frac92,\frac{33}{2},\frac{99}{4}$; 回退规则按"最长 border" (从 $ht$ 抛 $t$ 回 $\varnothing$, 从 $hth$ 抛 $h$ 回 $h$).
  - `PP01 Q4(e)`: $h,t,h$ 是 $h,t,h,t$ 的前缀 ⇒ 前者必严格先完成 ⇒ 概率 $1$ (不做容斥).
  - `PP03 Q7(a)(b)(c)`: 双向无限游走的命中概率 $\beta_i$ —— (a) $\beta_0=p\beta_1+(1-p)\beta_{-1}$; (b) 平移不变 ⇒ $\beta_2=\beta_1^2$ (先到 $1$ 再用强马氏性); (c) $\beta_1=(1-p)+p\beta_1^2$.
  - `PP02 Q4(b)(ii)`: $0$–$4$ 赌徒破产的期望时长, $m_i=i(4-i)$ ⇒ $m_1=3$ (公平情形套 A7/P7 的公式即可).
  - `PP02 Q4(a)(i)–(iii)`: 同一题的 (a) 是"二项 + Ballot / 反射原理"的**路径计数**, 主文档在 Part01 / Part02 (cross-ref, 本文不展开); 但它与 (b) 合起来说明一件事: 同一份卷子里"计数型"与"首步方程型"可以并列, 先认题型再选工具.
- **易错**:
  - 期望方程漏 $+1$; 概率方程多写 $+1$.
  - 边界方向写反 ("先到 $0$"的答案是 $1-u_i$).
  - $p=q$ 直接代 $\frac{1-(q/p)^i}{1-(q/p)^N}$ (分母 $0$).
  - 平移时把 $n,m$ 放反 (上界应是 $m+n$, 初值 $m$).
  - 只写递推不写边界条件 (无穷多解, 差一个齐次解).
  - 有条件化时把分子写成 $u_i$ 而不是 $u_{i+1}$; 或把条件概率写成无条件的 $p$ (忘了除以 $P_i(W)$).
  - 用强马氏性时不说清"从新位置重新开始", 方程就只是"猜"出来的, 不是推出来的.
- **关联**: `§2 T14/T15`; P7 (完整推导), A8 (期望占用的另一算法), Part03 (全期望).

### A8. 基本矩阵与首达 / 首回概率 (fundamental matrix)

- **技巧要点**: 有限链 + 吸收态 (或"直到进入集合 $A$") 的题, 一律先列暂态集 $T$, 取 $Q=(p_{ij})_{i,j\in T}$ —— **只含暂态到暂态**, 绝不能带吸收行 (否则 $I-Q$ 奇异). 然后 $G=(I-Q)^{-1}=\sum_nQ^n$: 元素 $g_{ij}$ 是"从 $i$ 出发在 $j$ 停留的期望次数 (含时刻 0)", 第 $i$ 行行和是期望吸收时间, 命中概率 $f_{ij}=(g_{ij}-\delta_{ij})/g_{jj}$, 即 $f_{ij}=g_{ij}/g_{jj}$ ($i\ne j$)、$f_{ii}=1-1/g_{ii}$. 算完用首步方程独立验算一两个 $f_{ij}$.
- **识别信号**: 有限链 + 吸收态; "expected number of visits to $j$", $s_{ij}$, "expected time until absorption", $f_{ij}$; 或"直到进入集合 $A$".
- **第一步**: 列**暂态集** $T$ (题目问"直到进入 $A$"时, 把 $A$ 整体当吸收, 只保留 $T$ 的行); 取 $Q=(p_{ij})_{i,j\in T}$ — **只含暂态到暂态**, 绝不能含吸收行.
- **核心步骤**:
  1. $G=(I-Q)^{-1}=\sum_{n\ge0}Q^n$ (或直接解 $G=I+QG$).
  2. 期望占用时间 $g_{ij}$; **期望吸收时间** = 第 $i$ 行之和.
  3. 命中概率 $f_{ij}=\dfrac{g_{ij}-\delta_{ij}}{g_{jj}}$, 即 $f_{ij}=g_{ij}/g_{jj}$ ($i\ne j$), $f_{ii}=1-1/g_{ii}$.
  4. **独立验算**: 用首步方程 (A7) 重算 $f_{ij}$; 或与期望时长的闭式 (P7) 对照.
- **完整例题** (`HW05 Q6`):
  - **题目** (原文): For the Markov chain with states $1,2,3,4$ whose transition probability matrix $P$ is as specified below find $f_{i3}$ and $s_{i3}$ for $i=1,2,3$.
    $$P=\begin{pmatrix}
    0.4&0.2&0.1&0.3\\
    0.1&0.5&0.2&0.2\\
    0.3&0.4&0.2&0.1\\
    0&0&0&1
    \end{pmatrix}.$$
  - **中文翻译**: 对状态为 $1,2,3,4$、转移概率矩阵如上式的马尔可夫链, 求 $f_{i3}$ 与 $s_{i3}$, $i=1,2,3$. 这里 $f_{ij}$ 是从 $i$ 出发曾访问 $j$ 的概率, $s_{ij}$ 是从 $i$ 出发在 $j$ 停留的期望次数 (含时刻 0).
  - **解析**:
    1. **定暂态集**: 第 $4$ 行为 $(0,0,0,1)$ ⇒ 状态 $4$ 吸收; 状态 $1,2,3$ 都能以正概率到达 $4$ 且从 $4$ 回不来 ⇒ 暂态. 故 $T=\{1,2,3\}$.
    2. **取暂态子矩阵** (只取 $1$–$3$ 的行列, 丢掉第 $4$ 行第 $4$ 列):
       $$Q=\begin{pmatrix}
       \tfrac25&\tfrac15&\tfrac1{10}\\[1mm]
       \tfrac1{10}&\tfrac12&\tfrac15\\[1mm]
       \tfrac3{10}&\tfrac25&\tfrac15
       \end{pmatrix},\qquad
       I-Q=\frac1{10}\underbrace{\begin{pmatrix}6&-2&-1\\-1&5&-2\\-3&-4&8\end{pmatrix}}_{=:B}.$$
       三行的行和分别是 $0.7,0.8,0.9$, 缺失的质量 $0.3,0.2,0.1$ 正是各自的吸收概率 $p_{i4}$ —— 这是"次随机"的自检.
    3. **算 $\det B$**: 按第一行展开
       $$\det B=6\begin{vmatrix}5&-2\\-4&8\end{vmatrix}-(-2)\begin{vmatrix}-1&-2\\-3&8\end{vmatrix}+(-1)\begin{vmatrix}-1&5\\-3&-4\end{vmatrix}
       =6(40-8)+2(-8-6)-(4+15)=192-28-19=145 .$$
    4. **余子式 + 转置得 $\operatorname{adj}B$**:
       $$C_{11}=32,\ C_{12}=14,\ C_{13}=19;\qquad C_{21}=20,\ C_{22}=45,\ C_{23}=30;\qquad C_{31}=9,\ C_{32}=13,\ C_{33}=28,$$
       $$\operatorname{adj}B=\begin{pmatrix}32&20&9\\14&45&13\\19&30&28\end{pmatrix}.$$
    5. **求逆并整理**:
       $$G=(I-Q)^{-1}=10\,B^{-1}=\frac{10}{145}\operatorname{adj}B=\frac{2}{29}\operatorname{adj}B=\frac1{29}\begin{pmatrix}64&40&18\\28&90&26\\38&60&56\end{pmatrix}.$$
       (检查: $G$ 的 $(3,3)$ 元 $\tfrac{56}{29}>1$ ✓, 因为 $g_{ii}$ 含时刻 $0$ 那一次访问.)
    6. **读 $s_{i3}$** (第 $3$ 列):
       $$s_{13}=\frac{18}{29},\qquad s_{23}=\frac{26}{29},\qquad s_{33}=\frac{56}{29}.$$
    7. **算 $f_{i3}$** 用 $f_{ij}=(g_{ij}-\delta_{ij})/g_{jj}$, 分母是 $g_{33}=\tfrac{56}{29}$:
       $$f_{13}=\frac{18/29}{56/29}=\frac{18}{56}=\frac9{28},\qquad
       f_{23}=\frac{26/29}{56/29}=\frac{26}{56}=\frac{13}{28},\qquad
       f_{33}=1-\frac{1}{56/29}=1-\frac{29}{56}=\frac{27}{56}.$$
    8. **首步方程独立验算** ($h_i:=f_{i3}$; $i\ne3$ 时方程里"直接落到 $3$"算命中, 不再乘 $h_3$):
       $$h_1=0.1+0.4h_1+0.2h_2,\qquad h_2=0.2+0.1h_1+0.5h_2 .$$
       第一式给 $0.6h_1-0.2h_2=0.1$, 第二式给 $-0.1h_1+0.5h_2=0.2$; 解得 $h_1=\tfrac9{28}$, $h_2=\tfrac{13}{28}$ ✓. 再由 $h_3=0.2+0.3h_1+0.4h_2=0.2+\tfrac{27}{280}+\tfrac{13}{70}=\tfrac{27}{56}$ ✓.
    9. **一致性自检**: $s_{33}=\dfrac{1}{1-f_{33}}$ (T18 的等价形式): $\dfrac{1}{1-27/56}=\dfrac{56}{29}$ ✓.
    - 答案: $\boxed{s_{13}=\dfrac{18}{29},\ s_{23}=\dfrac{26}{29},\ s_{33}=\dfrac{56}{29};\qquad f_{13}=\dfrac9{28},\ f_{23}=\dfrac{13}{28},\ f_{33}=\dfrac{27}{56}}$
  - **为什么用这个技巧**: 三个 $s_{i3}$ 一次求逆就全拿到, 而 $f_{i3}$ 只是同一列除以 $g_{33}$; 若改用首步方程逐个求, 需要解三次线性系统. 反向用首步方程验算又能立刻抓出"分母写成 $g_{ii}$ 而不是 $g_{jj}$"这类错误, 所以两条路线都要会.
- **变体**:
  - `Test02 Q1(c)`: 把 $4$ 改吸收后 $f_{12}=s_{12}/s_{22}\approx0.8049/1.4390\approx0.559$.
  - `Test02 Q1(d)`: $N=\min\{n\ge1:X_n>2\}$, $E[N]=G$ 在 $\{1,2\}$ 上的行和 $=1.2+0.6=1.8$ (占用时间之和恰等于步数, 因每步要么在暂态要么已进入 $\{3,4\}$).
  - `Ex 4.8.2`: 赌徒破产 $p=0.4$, $N=7$ 的占用时间, 第三行 $\frac1{2059}(2925,4875,6175,3610,1900,760)$, 行和 $\frac{20245}{2059}\approx9.832$ 与 P7 的公式一致; $f_{33}=1-\frac{2059}{6175}\approx0.667$.
  - `PP01 Q4(f)`: 带奖励的占用 —— 每次访问 $hth$ 有 $\frac13$ 概率得一个 $h,t,h,h$, 期望访问数 $\frac32$ ⇒ 答案 $\frac13\cdot\frac32=\frac12$.
  - `Ex 4.2.7`: 赌徒破产链作为 $T=\{1,\dots,N-1\}$ 的标准载体.
  - `PP02 Q4(b)(i)`: 起点 $1$、壁 $0$ 与 $4$, 求访问 $3$ 的期望次数 —— 带奖励的首步方程 $u_1=\frac12u_2$, $u_2=\frac12u_1+\frac12u_3$, $u_3=1+\frac12u_2$ ⇒ $u_1=\frac12$; 等价于 $g_{13}$ 的 $G=(I-Q)^{-1}$.
  - `PP04 Q7(b)(iii)`: 进入 $\mathcal{A}$ 前访问 room 1 的期望次数 —— 把 $\mathcal{A}$ 当吸收, 首步方程 $u_1=1+\frac14u_0$, $u_3=\frac14u_0$, $u_0=\frac13u_1+\frac13u_3$ ⇒ $u_0=\frac25$.
- **易错**:
  - $Q$ 取成含吸收行 (整行 $0$ 使 $I-Q$ 奇异).
  - 忘记 $g_{ii}\ge1$ (含时刻 $0$), 于是把 $f_{ii}$ 算成 $g_{ii}/g_{ii}=1$.
  - 对常返状态套 $f_{ij}$ 公式 (此时 $g_{jj}=\infty$).
  - 把"期望吸收时间"写成 $g_{ii}$ 而不是**行和**.
  - 题目定义"到达之后的访问次数"时不减 $1$.
- **关联**: `§2 T16–T18`; P8 (证明), A7 (首步互检).

### A9. 分支过程与灭绝概率 (branching process and extinction)

- **技巧要点**: 分支过程的题只有两步: 写子代 PGF $G(s)=\sum_kp_ks^k$ 并算 $\mu=G'(1-)$; **先判类型再解方程**. $\mu<1$ (非退化) ⇒ $\eta=1$, 用 Markov 不等式一句话; $\mu=1$ 时分 $\sigma^2>0$ ($\eta=1$) 与 $\xi\equiv1$ ($\eta=0$); 只有 $\mu>1$ 才需要解 $s=G(s)$ 并取 $[0,1)$ 的**最小**根 (另一个根通常是 $1$). 解完用 $\eta_{n+1}=G(\eta_n)$, $\eta_0=0$ 迭代几步, 单调上升的极限就是答案; $m$ 个独立祖先则取 $\eta^m$.
- **识别信号**: "offspring distribution", "branching process", "probability of ultimate extinction", "第 $n$ 代", "generations".
- **第一步**: 写子代 PGF $G(s)=\sum_kp_ks^k$ 与均值 $\mu=G'(1-)$; **先判类型再解方程**.
- **核心步骤**:
  1. $\mu<1$ (非退化) ⇒ $\eta=1$ (Markov 不等式 $P(Z_n\ge1)\le\mu^n\to0$); 不必解方程.
  2. $\mu>1$ ⇒ 解 $s=G(s)$, 取 $[0,1)$ 内的**最小**根; 另一个根通常是 $1$.
  3. $\mu=1$: $\sigma^2>0$ ⇒ $\eta=1$; $\sigma^2=0$ (即 $\xi\equiv1$) ⇒ $\eta=0$.
  4. 矩: $EZ_n=\mu^n$; $\operatorname{Var}(Z_n)$ 用全方差递推 (P9).
  5. $m$ 个独立祖先 ⇒ $\eta^m$.
- **完整例题** (`HW05 Q7`):
  - **题目** (原文): For a branching process, calculate the probability of ultimate extinction $\pi_0$ when (i) $P_0=1/4,\ P_2=3/4$; (ii) $P_0=1/4,\ P_1=1/2,\ P_2=1/4$; (iii) $P_0=1/6,\ P_1=1/2,\ P_3=1/3$, where $P_k$'s describe the probability mass function of $\xi_{n,i}$, the number of the offspring of an individual.
  - **中文翻译**: 对一个分支过程, 计算最终灭绝的概率 $\pi_0$, 其中子代分布为 (i) $P_0=1/4,\ P_2=3/4$; (ii) $P_0=1/4,\ P_1=1/2,\ P_2=1/4$; (iii) $P_0=1/6,\ P_1=1/2,\ P_3=1/3$; 这里 $P_k$ 描述个体子代数 $\xi_{n,i}$ 的概率质量函数.
  - **解析**:
    1. **通用框架**: 设子代 PGF $G(s)=\sum_kP_ks^k$, 灭绝概率 $\eta=\pi_0$ 是 $s=G(s)$ 在 $[0,1]$ 的**最小**解 (T26), 且 $\eta=\lim_n\eta_n$, $\eta_{n+1}=G(\eta_n)$, $\eta_0=0$ (T25). 每题先算 $\mu=G'(1-)$, 用它判类型 (T27).
    2. **(i)** $G(s)=\tfrac14+\tfrac34s^2$, $\mu=G'(1-)=\tfrac34\cdot2=\tfrac32>1$ ⇒ 超临界, 需求最小根:
       $$\tfrac14+\tfrac34s^2=s\iff3s^2-4s+1=0\iff(3s-1)(s-1)=0 .$$
       两根 $s=\tfrac13$ 与 $s=1$; $[0,1)$ 内只有 $\tfrac13$ ⇒ $\pi_0=\tfrac13$.
    3. **(ii)** $G(s)=\tfrac14+\tfrac12s+\tfrac14s^2=\tfrac14(1+s)^2$, $\mu=\tfrac12+\tfrac12=1$ ⇒ 临界, 先看方差: $\sigma^2=E\xi^2-\mu^2=\bigl(0\cdot\tfrac14+1\cdot\tfrac12+4\cdot\tfrac14\bigr)-1=\tfrac32-1=\tfrac12>0$ ⇒ 非退化 ⇒ $\eta=1$. 解方程验证:
       $$\tfrac14(1+s)^2=s\iff(1+s)^2=4s\iff s^2-2s+1=0\iff(s-1)^2=0,$$
       唯一根 $s=1$ (重根), 故 $\pi_0=1$.
    4. **(iii)** $G(s)=\tfrac16+\tfrac12s+\tfrac13s^3$, $\mu=\tfrac12+\tfrac13\cdot3=\tfrac32>1$ ⇒ 超临界. 解方程, 两边乘 $6$:
       $$1+3s+2s^3=6s\iff2s^3-3s+1=0\iff(s-1)(2s^2+2s-1)=0 .$$
       二次因子给 $s=\dfrac{-2\pm\sqrt{4+8}}{4}=\dfrac{-1\pm\sqrt3}{2}$, 即 $\dfrac{\sqrt3-1}{2}\approx0.366$ 与 $\dfrac{-1-\sqrt3}{2}\approx-1.366$. 后者不在 $[0,1]$, 故
       $$\pi_0=\frac{\sqrt3-1}{2}\approx0.366 .$$
    5. **迭代自检** (三题一起做, 也验证"最小不动点"): $\eta_0=0$, $\eta_{n+1}=G(\eta_n)$.
       - (i) $0,\ \tfrac14,\ \tfrac14+\tfrac34\cdot\tfrac1{16}=\tfrac{19}{64}\approx0.297,\ \dots\ \nearrow\tfrac13$;
       - (ii) $0,\ \tfrac14,\ \tfrac{25}{64}\approx0.391,\ \dots\ \nearrow1$;
       - (iii) $0,\ \tfrac16,\ \dots\ \nearrow\tfrac{\sqrt3-1}{2}$.
       三条都单调上升且从下方逼近答案 —— 若迭代收敛到 $1$ 而解析解给出 $<1$, 说明取错根了.
    6. **不要漏掉例外**: 若 $\mu=1$ 且 $\sigma^2=0$ (即 $\xi\equiv1$), 则 $G(s)=s$, 种群恒为 $1$, $\eta=0$; 本题 (ii) 的 $\sigma^2=\tfrac12>0$, 所以不属于这个例外.
    - 答案: $\boxed{\text{(i) }\pi_0=\tfrac13;\qquad \text{(ii) }\pi_0=1;\qquad \text{(iii) }\pi_0=\dfrac{\sqrt3-1}{2}}$
  - **为什么用这个技巧**: 三小题的后代分布不同, 但决定答案的只有 $\mu$ 与"最小根"两件事: 先算 $\mu$ 就能直接判掉 (ii), 只有超临界的 (i)(iii) 才需要因式分解, 而分解后取哪个根由"最小"和"落在 $[0,1)$"两条同时决定. 若不先判类型就解方程, 很容易把 (ii) 的 $1$ 当成"重根所以特殊", 也容易在 (iii) 里取错根.
- **变体**:
  - `Tut10 Q2`: 条件二阶矩 $E[X_{n+1}^2\mid X_n=x]=x\sigma^2+x^2\mu^2$ (交叉项 $\binom x2$ 乘 $2$ 得 $x(x-1)$).
  - `Ex 4.1.5`: 分支过程是马尔可夫链 ($p_{ij}=P(\sum_{m=1}^{i}\xi_m=j)$), $0$ 吸收.
  - `Prop 4.9.1`: $0$ 常返、$i\ge1$ 全暂态 ⇒ 链**不可约失效**; 讨论平稳分布只对 $\{0\}$ 有意义.
  - `Prop 4.9.2` + P9: $\operatorname{Var}(Z_n)=\sigma^2\mu^{n-1}\frac{1-\mu^n}{1-\mu}$ ($\mu\ne1$), $=n\sigma^2$ ($\mu=1$).
  - `§4.9.3` (§2 T21): $\mu<1$ 的 $\eta=1$ 用 Markov 不等式, 不解方程.
- **易错**:
  - 取了大根 $1$ (头号错误); 不先算 $\mu$ 就解方程.
  - 临界 $\sigma^2=0$ 的例外 ($\eta=0$, 种群恒为 $1$).
  - 交叉项写成 $x^2$; $E[\xi^2]$ 写成 $\sigma^2$.
  - 把"$0$ 常返"当成"整条链常返" (链可约).
- **关联**: `§2 T19–T21`, `§2 T25–T27`; A10 (PGF 工具), P9 (矩与灭绝的证明).

### A10. 概率生成函数: 独立和、复合和与迭代 (PGF)

- **技巧要点**: 见到非负整值变量先认结构, 四选一: **独立和** ⇒ 乘 ($G_{X+Y}=G_XG_Y$); **随机和** ⇒ 复合 ($G_{S_N}(s)=G_N(G_Y(s))$, 前提 $N\perp\{Y_i\}$ 且 $Y_i$ iid); **迭代** ⇒ $G_n=G_{n-1}\circ G$; **求矩** ⇒ 逐项求导取 $1-$. 算完用唯一性**认出分布** (PGF 在 $[0,1]$ 上唯一决定非负整值分布), 这比反解 PMF 快得多. 与首返 / 更新方程的联系: 把 $p_{00}^{(n)}=\sum_kf_{00}^{(k)}p_{00}^{(n-k)}$ 乘 $s^n$ 求和, 就得到 $P_0=1+P_0F_0$ 型的母函数恒等式.
- **识别信号**: 非负整值变量; "generating function"; "random sum" / "random number of random variables"; "Poisson thinning"; 或要由 PGF 反推分布 / 求矩.
- **第一步**: 认结构 —— **独立和** (乘积) / **随机和** ($G_N\circ G_Y$) / **迭代** ($G_n=G\circ G_{n-1}$) / **求矩** (逐项求导) 四选一.
- **核心步骤**:
  1. 写各因子的 PGF: Bernoulli $1-p+ps$; Poisson $e^{\lambda(s-1)}$; 几何等 (Part02 的表).
  2. 套公式: 独立和 $G_{X+Y}=G_XG_Y$; 随机和 $G_{S_N}(s)=G_N(G_Y(s))$, 前提 $N\perp\{Y_i\}$ 且 $Y_i$ iid.
  3. 合并指数 / 用唯一性**识别分布** (PGF 在 $[0,1]$ 上唯一决定非负整值分布).
  4. 要矩: $EX=G'(1-)$, $E[X(X-1)]=G''(1-)$, $\operatorname{Var}=G''(1-)+G'(1-)-[G'(1-)]^2$.
  5. 首返 / 更新方程: 把卷积式乘 $s^n$ 求和 ⇒ $P_0=1+P_0F_0$ 型恒等式 (A11).
- **完整例题** (`Ex 4.10.6`):
  - **题目** (原文): Example 4.10.6 (Poisson thinning). Suppose $N\sim\mathrm{Poisson}(\lambda)$, and each of the $N$ objects is retained independently with probability $p$. Let $Y_i\sim\mathrm{Bernoulli}(p)$ be the indicator that object $i$ is retained, and let
    $$K=\sum_{i=1}^{N}Y_i .$$
    Show that the PGF of $K$ is $G_K(s)=e^{\lambda p(s-1)}$ and hence $K\sim\mathrm{Poisson}(\lambda p)$; also compute $EK$ and $\operatorname{Var}(K)$.
    > 说明: 原文 `Ex 4.10.6` 以"设定 + 推导"的形式给出 (推导即 $\to K\sim\mathrm{Poisson}(\lambda p)$); 题面取设定, 并把"要证的结论 + 求矩"写成任务, 推导步骤即下面的解析.
  - **中文翻译**: 例 4.10.6 (Poisson 稀疏). 设 $N\sim\mathrm{Poisson}(\lambda)$, 且 $N$ 个对象中的每一个都独立地以概率 $p$ 被保留. 令 $Y_i\sim\mathrm{Bernoulli}(p)$ 表示第 $i$ 个对象被保留的指示变量, 并令 $K=\sum_{i=1}^{N}Y_i$. 证明 $K$ 的 PGF 为 $G_K(s)=e^{\lambda p(s-1)}$, 从而 $K\sim\mathrm{Poisson}(\lambda p)$; 并求 $EK$ 与 $\operatorname{Var}(K)$.
  - **解析**:
    1. **认结构**: $K$ 是"随机个随机变量之和", 且 $N$ 与整列 $\{Y_i\}$ 独立 (每个对象是否被保留只掷自己的硬币, 与总数 $N$ 无关), $Y_i$ iid ⇒ 用复合和公式 (Prop 4.10.5): $G_K(s)=G_N\bigl(G_Y(s)\bigr)$.
    2. **写两个因子的 PGF**:
       $$G_N(s)=E[s^N]=\sum_{k\ge0}e^{-\lambda}\frac{\lambda^k}{k!}s^k=e^{-\lambda}e^{\lambda s}=e^{\lambda(s-1)};$$
       $$G_Y(s)=E[s^Y]=(1-p)s^0+p\,s^1=1-p+ps .$$
    3. **代入并合并指数**:
       $$G_K(s)=G_N\bigl(G_Y(s)\bigr)=\exp\Bigl\{\lambda\bigl[(1-p+ps)-1\bigr]\Bigr\}=\exp\bigl\{\lambda p(s-1)\bigr\} .$$
       这里能放心代入, 是因为 $0\le G_Y(s)\le1$ 落在 $G_N$ 的定义域 $[0,1]$ 内; 空和约定 $S_N=0$ (即 $N=0$ 时 $K=0$) 也已被 $G_N$ 的 $k=0$ 项吸收.
    4. **用唯一性识别分布**: $e^{\lambda p(s-1)}$ 正是 $\mathrm{Poisson}(\lambda p)$ 的 PGF, 而 PGF 在 $[0,1]$ 上唯一决定非负整值分布 ⇒ $K\sim\mathrm{Poisson}(\lambda p)$. 这一步不必反解 $P(K=k)$.
    5. **求矩** (用 $G_K$ 的两阶导数, 顺带验证与 Poisson 的已知矩一致):
       $$G_K'(s)=\lambda p\,e^{\lambda p(s-1)}\Rightarrow G_K'(1-)=\lambda p=EX;$$
       $$G_K''(s)=(\lambda p)^2e^{\lambda p(s-1)}\Rightarrow G_K''(1-)=(\lambda p)^2,$$
       $$\operatorname{Var}(K)=G_K''(1-)+G_K'(1-)-\bigl[G_K'(1-)\bigr]^2=(\lambda p)^2+\lambda p-(\lambda p)^2=\lambda p .$$
    6. **独立验算 (条件化 + 全期望 / 全方差)**: 给定 $N$ 时 $K\mid N\sim\mathrm{Bin}(N,p)$, 故 $E[K\mid N]=pN$, $\operatorname{Var}(K\mid N)=Np(1-p)$; 于是
       $$EK=E[pN]=p\lambda,\qquad \operatorname{Var}(K)=E\bigl[Np(1-p)\bigr]+\operatorname{Var}(pN)=p(1-p)\lambda+p^2\lambda=\lambda p\ ✓ .$$
    7. **结构含义 (Poisson 稀疏)**: "Poisson 个对象各自独立以概率 $p$ 保留"之后仍是 Poisson, 参数乘 $p$; 被丢弃的部分 $\sim\mathrm{Poisson}(\lambda(1-p))$, 且与保留部分独立 —— 这条性质在 Ch5 的 Poisson 过程里会以"稀疏"的形式再出现 `[范围外]`.
    - 答案: $\boxed{G_K(s)=e^{\lambda p(s-1)},\quad K\sim\mathrm{Poisson}(\lambda p),\quad EK=\operatorname{Var}(K)=\lambda p}$
  - **为什么用这个技巧**: 直接算 $P(K=k)=\sum_nP(N=n)P(\mathrm{Bin}(n,p)=k)$ 是一个双重求和, 还要处理 $n\ge k$ 的截断; 复合和公式把"随机和"一步化成两个 PGF 的复合, 指数函数一合并就结束. 认出结构 (随机和 + 独立) 是全部难点, 代数是自动的.
- **变体**:
  - `Ex 4.10.4`: 独立 Poisson 之和, $e^{\lambda(s-1)}e^{\nu(s-1)}=e^{(\lambda+\nu)(s-1)}$ ⇒ $\mathrm{Poisson}(\lambda+\nu)$.
  - `Prop 4.10.2` (P10): 阶乘矩 $E[X(X-1)\cdots(X-r+1)]=G^{(r)}(1-)$; 方差公式.
  - `Prop 4.11.1` + P9/P10: 分支过程的 $G_n=G^{\circ n}$, $\eta_{n+1}=G(\eta_n)$.
  - `Thm 4.12.1` (A11): 返回 GF $P_0=1/\sqrt{1-4pqs^2}$ 是"中心二项级数"版 PGF.
  - `Ex 4.1.5`: 分支过程用复合和得到 $G_n=G_{n-1}\circ G$.
- **易错**:
  - 忘掉 $N\perp\{Y_i\}$; 不独立时 $G_{S_N}\ne G_N\circ G_Y$.
  - 把 $G_N(G_Y(s))$ 写成 $G_Y(G_N(s))$.
  - PGF 只对非负整值变量定义 (连续变量用 MGF / 特征函数, Part02).
  - 求导后直接代 $s=1$ (应在 $1-$ 取极限, 可能发散).
- **关联**: `§1 D15`, `§2 T22–T25`; Part02 (MGF 与分布族), A9, A11, P10.

### A11. 返回时间与首返生成函数 (return times, first-return GF)

- **技巧要点**: 一维最近邻游走的"返回"问题要同时写两个母函数: $P_0(s)=\sum_np_{00}^{(n)}s^n$ (在 $0$ 的概率) 与 $F_0(s)=\sum_{n\ge1}f_{00}^{(n)}s^n$ (首次返回的概率). 关键一步是**首返分解** (强马氏性): $p_{00}^{(n)}=\sum_{k=1}^{n}f_{00}^{(k)}p_{00}^{(n-k)}$, 乘 $s^n$ 求和得 $P_0=1+P_0F_0$ (**不是** $1+F_0$). 再用中心二项级数得 $P_0=1/\sqrt{1-4pqs^2}$, 于是 $F_0=1-1/P_0$; $F_0(1-)$ 是最终返回概率, 常返时 $F_0'(1-)$ 是平均返回时间.
- **识别信号**: "first return time", "return probabilities", "is the walk recurrent / null recurrent", 一维最近邻游走; 或问"平均返回时间".
- **第一步**: 同时写出 $p_{00}^{(n)}$ (在 $0$ 的概率) 与 $f_{00}^{(n)}$ (首次返回的概率), 建两个母函数 $P_0,F_0$.
- **核心步骤**:
  1. **首次返回分解** (强马氏性): $p_{00}^{(n)}=\sum_{k=1}^{n}f_{00}^{(k)}p_{00}^{(n-k)}$.
  2. 乘 $s^n$ 求和 ⇒ $P_0(s)=1+P_0(s)F_0(s)$ (**不是** $1+F_0$).
  3. 用中心二项级数 $\sum_m\binom{2m}{m}x^m=(1-4x)^{-1/2}$ 得 $P_0(s)=1/\sqrt{1-4pqs^2}$, 故 $F_0=1-\sqrt{1-4pqs^2}$.
  4. $f_{00}=F_0(1-)=1-\lvert p-q\rvert$ ⇒ 常返 $\iff p=\frac12$; 常返时 $m_0=E_0T_0^+=F_0'(1-)$, 对称情形 $=\infty$ ⇒ **零常返**.
  5. 与 $\pi_j=1/m_j$ 对接: 由平稳分布算平均返回时间 (不必再求导).
- **完整例题** (`Thm 4.12.1` + `Cor 4.12.2`):
  - **题目** (原文): Theorem 4.12.1 (Return and first-return generating functions). Let $S_n=\sum_{i=1}^{n}Y_i$, $S_0=0$, where the increments are iid with $P(Y_i=1)=p$, $P(Y_i=-1)=q=1-p$; let $T_0^+=\inf\{n\ge1:S_n=0\}$, $p_{00}^{(n)}:=P(S_n=0)$, $f_{00}^{(n)}:=P(T_0^+=n)$, and for $0\le s<1$
    $$P_0(s):=\sum_{n=0}^{\infty}p_{00}^{(n)}s^n,\qquad F_0(s):=\sum_{n=1}^{\infty}f_{00}^{(n)}s^n .$$
    For the one-dimensional nearest-neighbor walk, $P_0(s)=1+P_0(s)F_0(s)$. Moreover
    $$P_0(s)=\frac{1}{\sqrt{1-4pqs^2}},\qquad F_0(s)=1-\sqrt{1-4pqs^2}.$$
    Corollary 4.12.2 (Recurrence and null recurrence). The eventual return probability is
    $$f_{00}:=P(T_0^+<\infty)=F_0(1-)=1-\sqrt{1-4pq}=1-\lvert p-q\rvert .$$
    Consequently, the walk is recurrent exactly when $p=q=1/2$. In the symmetric case, $E_0T_0^+=F_0'(1-)=\infty$, so the one-dimensional symmetric random walk is null recurrent.
    > 说明: 讲义 `§4.12` 以"定理 + 推论"的形式给出这两条结论 (定理含完整证明); 题面即两条陈述, 推导过程即下面的解析.
  - **中文翻译**: 定理 4.12.1 (返回与首次返回生成函数). 设 $S_n=\sum_{i=1}^{n}Y_i$, $S_0=0$, 增量 iid 且 $P(Y_i=1)=p$, $P(Y_i=-1)=q=1-p$; 令 $T_0^+=\inf\{n\ge1:S_n=0\}$, $p_{00}^{(n)}:=P(S_n=0)$, $f_{00}^{(n)}:=P(T_0^+=n)$, 并对 $0\le s<1$ 定义母函数 $P_0(s):=\sum_{n\ge0}p_{00}^{(n)}s^n$, $F_0(s):=\sum_{n\ge1}f_{00}^{(n)}s^n$. 则对一维最近邻游走有 $P_0(s)=1+P_0(s)F_0(s)$, 且 $P_0(s)=\frac{1}{\sqrt{1-4pqs^2}}$, $F_0(s)=1-\sqrt{1-4pqs^2}$. 推论 4.12.2 (常返与零常返). 最终返回概率为 $f_{00}=P(T_0^+<\infty)=F_0(1-)=1-\sqrt{1-4pq}=1-\lvert p-q\rvert$; 因此游走常返当且仅当 $p=q=1/2$; 对称情形下 $E_0T_0^+=F_0'(1-)=\infty$, 即一维对称随机游走是零常返的.
  - **解析**:
    1. **首返分解**: 对 $n\ge1$, 按**首次**返回 $0$ 的时刻 $k$ 分解 $\{S_n=0\}$:
       $$p_{00}^{(n)}=\sum_{k=1}^{n}P(T_0^+=k)\,P(S_n=0\mid T_0^+=k)=\sum_{k=1}^{n}f_{00}^{(k)}p_{00}^{(n-k)} .$$
       第二个等号用了强马氏性: 第 $k$ 步首次回到 $0$ 后, 过程从 $0$ "重新开始", 剩下 $n-k$ 步再从 $0$ 回到 $0$、概率 $p_{00}^{(n-k)}$, 与之前的路径无关.
    2. **乘 $s^n$ 求和**: 对 $n\ge1$ 乘 $s^n$ 并求和, 左边是 $P_0(s)-p_{00}^{(0)}=P_0(s)-1$; 右边交换求和次序 (非负项, 可交换):
       $$P_0(s)-1=\sum_{n\ge1}\sum_{k=1}^{n}f_{00}^{(k)}p_{00}^{(n-k)}s^n=\Bigl(\sum_{k\ge1}f_{00}^{(k)}s^k\Bigr)\Bigl(\sum_{m\ge0}p_{00}^{(m)}s^m\Bigr)=F_0(s)P_0(s).$$
       故 $P_0(s)=1+P_0(s)F_0(s)$ —— 是 $1+P_0F_0$ 而**不是** $1+F_0$, 因为首次返回之后还可以再返回.
    3. **算 $p_{00}^{(n)}$**: 回到原点只能在偶数步, 且 $2m$ 步里恰有 $m$ 步向右、$m$ 步向左:
       $$p_{00}^{(2m)}=\binom{2m}{m}(pq)^m,\qquad p_{00}^{(2m+1)}=0 .$$
    4. **用中心二项级数**: $\sum_{m\ge0}\binom{2m}{m}x^m=\dfrac{1}{\sqrt{1-4x}}$ (对 $\lvert x\rvert<1/4$), 取 $x=pqs^2$:
       $$P_0(s)=\sum_{m\ge0}\binom{2m}{m}(pq)^m s^{2m}=\frac{1}{\sqrt{1-4pqs^2}} .$$
    5. **解出 $F_0$**: 由 $P_0=1+P_0F_0$ 得 $F_0=1-\dfrac{1}{P_0}=1-\sqrt{1-4pqs^2}$.
    6. **取 $s\uparrow1$ 得最终返回概率**: 因 $p+q=1$,
       $$1-4pq=(p+q)^2-4pq=(p-q)^2\ \Longrightarrow\ \sqrt{1-4pq}=\lvert p-q\rvert,$$
       $$f_{00}=F_0(1-)=1-\sqrt{1-4pq}=1-\lvert p-q\rvert .$$
       故 $f_{00}=1\iff p=q=\tfrac12$ (常返); $p\ne\tfrac12$ 时 $f_{00}<1$ (暂态, 此时 $F_0$ 是**缺损 PGF**, $F_0(1-)<1$).
    7. **求平均返回时间**: 逐项求导 (在 $\lvert s\rvert$ 足够小时合法, 再用单调收敛取 $s\uparrow1$):
       $$F_0'(s)=\frac{4pqs}{\sqrt{1-4pqs^2}} .$$
       对称情形 $p=q=\tfrac12$ 时 $4pq=1$, 故
       $$F_0'(s)=\frac{s}{\sqrt{1-s^2}}\ \xrightarrow[s\uparrow1]{}\ \infty,$$
       即 $E_0T_0^+=F_0'(1-)=\infty$: 虽然以概率 $1$ 返回, 但平均返回时间无穷, 故**零常返**.
    8. **与 Stirling 路线互检** (P5): 那里由 $p_{00}^{(2n)}\sim(4pq)^n/\sqrt{\pi n}$ 得 $p=\tfrac12$ 常返、$p\ne\tfrac12$ 暂态, 与这里的 $f_{00}=1-\lvert p-q\rvert$ 完全一致; 两条路线互相独立, 是本章最好的自检.
    9. **与 $\pi_j=1/m_j$ 对接**: 有限不可约链上 $\pi_j=1/m_j$ 由遍历定理给出; 一维对称游走状态无限且零常返, $\pi$ 不存在 (所有 $\pi_j$ 只能为 $0$), 与 $m_0=\infty$ 自洽.
    - 答案: $\boxed{P_0(s)=\dfrac{1}{\sqrt{1-4pqs^2}},\quad F_0(s)=1-\sqrt{1-4pqs^2},\quad f_{00}=1-\lvert p-q\rvert,\quad E_0T_0^+=\infty\ (p=\tfrac12)}$
  - **为什么用这个技巧**: $p_{00}^{(n)}$ 与 $f_{00}^{(n)}$ 之间的关系是**卷积**, 卷积在母函数里变成乘法, 于是"分解 / 求逆"两步就得到闭式; 反过来若直接对 $f_{00}^{(n)}$ 做组合计数 (Catalan 路径), 计算量会大一个量级. 而"常返看 $F_0(1-)$、正常返看 $F_0'(1-)$"这个分工, 正是本章区分常返 / 零常返的标准动作.
- **变体**:
  - `Thm 4.12.1` (`§4.12`): 显式 $P_0,F_0$ 的完整推导 (P10 的母函数技巧 + 中心二项级数).
  - `§4.5.1` (§2 T7, P5): $p_{00}^{(2n)}=\binom{2n}{n}(pq)^n$ + Stirling 的级数路线.
  - `π_j=1/m_j` (Thm 4.6.7): 两状态 $m_0=(\beta+1-\alpha)/\beta$; 三色瓮 $m_R=89/25=3.56$; Test02 图 $m_i=1/x_i=36/w_i$, $w=(6,9,10,11)$ (如 $m_1=6$).
  - `Thm 4.6.11`: 长期频率 $=\pi_j=1/m_j$ 的"时间平均"版本 (对周期链也成立).
- **易错**:
  - 把 $P_0=1+P_0F_0$ 写成 $P_0=1+F_0$ (漏掉"返回后可再返回").
  - 忘记 $F_0$ 的常数项为 $0$ ($n\ge1$ 起); $P_0$ 常数项为 $1$.
  - 把 $F_0$ 当普通 PGF (暂态时是**缺损 PGF**, $F_0(1-)<1$).
  - 把"零常返"说成"非常返" (零常返仍是常返).
- **关联**: `§2 T28/T29`; P2, P5, P10, A5.

### A12. 状态增广与二元组链 (state augmentation, pair chain)

- **技巧要点**: 当"下一步"需要的不是当前状态而是**最近两步** (或某个辅助量) 时, 把状态换成携带足够信息的元组: 二元组链 $Y_n=(X_{n-1},X_n)$, 或 $(X_n,\text{辅助量})$. 新链的转移只有一条规则: **第一分量必须接上旧状态的第二分量**, $P_{(i,j)\to(k,\ell)}=p_{j\ell}$ 当 $k=j$、否则 $0$; 行和自动为 $1$. 极限分布是"相邻两状态的联合分布" $\pi_ip_{ij}$, 不是 $\pi_j$; 而"原链马尔可夫"正是新链马尔可夫的唯一理由, 答卷上必须写这一句.
- **识别信号**: "is $\{Y_n\}$ a Markov chain?"; 需要"最近两步"的信息; 或原过程不 Markov 而题目提示"考虑 $(X_{n-1},X_n)$".
- **第一步**: 把状态换成**携带足够信息**的元组: $Y_n=(X_{n-1},X_n)$, 或 $(X_n,\text{辅助量})$; 写清新状态空间 $S\times S$.
- **核心步骤**:
  1. 转移: $P\bigl((i,j)\to(k,\ell)\bigr)=p_{j\ell}$ 若 $k=j$, 否则 $0$ —— **第一分量被钉死**, 新状态只能接上旧状态的第二分量.
  2. 行和检查: 固定 $(i,j)$, 对 $\ell$ 求和得 $\sum_\ell p_{j\ell}=1$ ✓.
  3. 极限: $P(Y_n=(i,j))=P(X_{n-1}=i)\,p_{ij}\to\pi_ip_{ij}$ (用原链的遍历性), 不是 $\pi_j$.
  4. 若要新链的平稳分布, 就是 $\{\pi_ip_{ij}\}$; 可验证它满足 $\pi_ip_{ij}=\sum_{h}\pi_hp_{hi}p_{ij}$.
- **完整例题** (`Tut11 Q2`):
  - **题目** (原文): Let $\{X_n,\ n\ge0\}$ denote an ergodic Markov chain with limiting probabilities $\pi_i$. Define the process $\{Y_n,\ n\ge1\}$ by $Y_n=(X_{n-1},X_n)$. That is, $Y_n$ keeps track of the last two states of the original chain. Is $\{Y_n,\ n\ge1\}$ a Markov chain? If so, determine its transition probabilities and find $\lim_{n\to\infty}P(Y_n=(i,j))$.
  - **中文翻译**: 设 $\{X_n,\ n\ge0\}$ 是一条遍历的马尔可夫链, 极限概率为 $\pi_i$. 定义过程 $\{Y_n,\ n\ge1\}$ 为 $Y_n=(X_{n-1},X_n)$, 即 $Y_n$ 记录原链最近的两个状态. 问 $\{Y_n,\ n\ge1\}$ 是否为马尔可夫链? 若是, 求出它的转移概率, 并求 $\lim_{n\to\infty}P(Y_n=(i,j))$.
  - **解析**:
    1. **写新状态空间**: $Y_n$ 取值于 $S\times S$, 共 $\lvert S\rvert^2$ 个状态. 关键观察: 给定 $Y_n=(i,j)$ 后, 下一步 $Y_{n+1}=(X_n,X_{n+1})=(j,X_{n+1})$, 其**第一分量被钉死为 $j$**.
    2. **验证马氏性**: 需要说明 $X_{n+1}$ 在给定 $Y_1,\dots,Y_n$ 下的条件分布只依赖 $Y_n$. 由于 $\sigma(Y_1,\dots,Y_n)=\sigma(X_0,\dots,X_n)$, 条件"给定 $Y_n=(i,j)$ 与更早的 $Y$"就是"给定 $X_{n-1}=i$、$X_n=j$ 与 $X_0,\dots,X_{n-2}$". 由原链的马尔可夫性,
       $$P\bigl(X_{n+1}=\ell\mid X_n=j,\,X_0,\dots,X_{n-1}\bigr)=P(X_{n+1}=\ell\mid X_n=j)=p_{j\ell},$$
       与更早的历史、也与 $X_{n-1}=i$ 无关. 故 $\{Y_n\}$ 是马尔可夫链.
    3. **写转移概率**: 由第 1、2 步, $Y_{n+1}=(j,X_{n+1})$ 只可能落在第一分量为 $j$ 的状态上:
       $$P\bigl(Y_{n+1}=(k,\ell)\mid Y_n=(i,j)\bigr)=\begin{cases}p_{j\ell},&k=j,\\0,&k\ne j.\end{cases}$$
       即 $P_{(i,j),(k,\ell)}=p_{j\ell}\,1_{\{k=j\}}$.
    4. **行和检查**: 固定 $(i,j)$, 对所有 $(k,\ell)$ 求和: 由于 $k\ne j$ 的项全为 $0$, 只剩
       $$\sum_{\ell}p_{j\ell}=1\ ✓ .$$
       注意这与 $i$ 无关 —— 新链的转移只通过第二分量 $j$ 依赖旧状态.
    5. **求极限分布**: 用全概率与马尔可夫性把联合概率因子化:
       $$P(Y_n=(i,j))=P(X_{n-1}=i,\ X_n=j)=P(X_{n-1}=i)\,P(X_n=j\mid X_{n-1}=i)=P(X_{n-1}=i)\,p_{ij}.$$
       原链遍历 ⇒ $P(X_{n-1}=i)\to\pi_i$, 故
       $$\lim_{n\to\infty}P(Y_n=(i,j))=\pi_ip_{ij}\qquad\text{对一切 }(i,j)\in S\times S .$$
       这里得到的是**联合分布**, 不是 $\pi_j$; 对 $i$ 求和才回到 $\pi_j$: $\sum_i\pi_ip_{ij}=\pi_j$ (平稳方程).
    6. **自检: $\{\pi_ip_{ij}\}$ 确实是新链的平稳分布**: 记 $\nu(i,j)=\pi_ip_{ij}$, 则
       $$\sum_{(i,j)}\nu(i,j)P_{(i,j),(k,\ell)}=\sum_{i}\pi_ip_{ik}\,p_{k\ell}=\pi_kp_{k\ell}=\nu(k,\ell),$$
       其中倒数第二个等号用了 $\sum_i\pi_ip_{ik}=\pi_k$. 故 $\nu$ 平稳 —— 这与第 5 步「极限 $=\nu$」互相印证 (极限必平稳, 而这里独立验证了平稳性). 注意新链一般**可约** (第一分量只能沿原链的箭头移动), 不要反过来用「新链遍历」去证极限.
    - 答案: $\boxed{\{Y_n\}\text{ 是马氏链};\quad P_{(i,j),(k,\ell)}=p_{j\ell}\,1_{\{k=j\}};\quad \lim_nP(Y_n=(i,j))=\pi_ip_{ij}}$
  - **为什么用这个技巧**: "最近两步"这个信息在原链里没有编码, 于是一定要把状态增广; 而增广之后转移的第一分量必须接上, 这条规则把 $\lvert S\rvert^2$ 个状态里绝大多数转移直接判 $0$, 于是行和、极限分布都可以一行写出. 同样的增广思路也用于"给定观测的隐状态" (A13) 与"已匹配的前缀" (PP01 Q4).
- **变体**:
  - `HW04 Q6`: "已见种类数" $X_n=\lvert\{\xi_1,\dots,\xi_n\}\rvert$ —— 这里**不需要**增广 ($X_n$ 本身够), 但要按定义证马氏性: 给 $X_n=i$, 新样本是新种类的概率 $(N-i)/N$; 转移 $p_{i,i}=i/N$, $p_{i,i+1}=1-i/N$. 证明细节走 P11.
  - `PP01 Q4` 的状态机 `[拓展]`: "已匹配的目标前缀"就是增广状态, 回退按最长 border.
  - `Tut11 Q2` 的极限 $\pi_ip_{ij}$ 也给出"相邻两状态"的联合分布 (A13 的静态版).
  - `PP02 Q6(d)`: **反例型** —— 观测 $Y_n$ (消息 good / bad) 一般**不是**马氏链: $P(Y_{n+1}=1\mid Y_n=1)=(0.2p_0+0.8p_1)+0.2(p_0-p_1)a_n$, 其中后验 $a_n=P(X_n=0\mid Y_n=1)$ 依赖 $n$ 与历史. 正确补丁是增广为 $\{(X_n,Y_n)\}$.
- **易错**:
  - 把转移写成 $p_{ik}$ (应是 $p_{j\ell}$, 第一分量必须接上).
  - 忘记新状态空间是 $S\times S$ (有限链的规模平方).
  - 极限写成 $\pi_j$ 或 $\pi_i$ 而不是 $\pi_ip_{ij}$.
  - 增广后忘记说明"原链的马尔可夫性保证新链的马尔可夫性".
- **关联**: A1 (状态设计), P11 (马尔可夫性证明), A13 (观测层).

### A13. 链 + 观测: 后验与一步预测 (hidden Markov / Bayes on a chain)

- **技巧要点**: 给一串观测问隐状态的题, 先写死三样东西: 转移矩阵 $P$、初始分布 $\pi_1$ (常是确定值)、发射概率 $b_s(o)=P(\text{观测 }o\mid\text{状态 }s)$. 观测序列短就**枚举隐藏路径**: 每条路径概率 = 转移之积 × 发射之积, 求和归一得 $P(\text{观测})$, 后验 = 含目标状态的路径之和 / 总和. 接着三问分别是 filtering ($P(s_n\mid o_{1:n})$)、prediction (再用一次转移)、predictive (再用一次发射混合), 顺序不能跳; 路径多时才用前向递推.
- **识别信号**: 给一串**观测** (词、信号、读数), 问"隐藏状态在第 $n$ 时刻的概率"、"下一时刻状态"、"下一个观测"; 状态本身看不见.
- **第一步**: 写三样东西 —— 转移矩阵 $P$、初始分布 $\pi_1$ (可能是确定值)、**发射概率** $b_s(o)=P(\text{观测 }o\mid\text{状态 }s)$.
- **核心步骤**:
  1. 观测序列短时**枚举隐藏路径**: 每条路径的概率 = 转移概率之积 × 发射概率之积.
  2. 求和归一化得 $P(\text{观测})$; 后验 = (含目标状态的那些路径之和) / 总和.
  3. **一步预测**: $P(s_{n+1}=j\mid o_{1:n})=\sum_sP(s_n=s\mid o_{1:n})p_{sj}$ (两项都要, 别漏反向转移).
  4. **下一个观测**: 先得 $P(s_{n+1}\mid o_{1:n})$, 再用发射概率混合 $\sum_sP(s_{n+1}=s\mid o_{1:n})b_s(o)$.
  5. 路径多时用前向递推 (forward algorithm) `[拓展]`: $\alpha_{n+1}(j)=b_j(o_{n+1})\sum_i\alpha_n(i)p_{ij}$.
- **完整例题** (`PP01 Q5`):
  - **题目** (原文): Suppose that two of your officemates are communicating in a foreign language. Although you do not fully understand, you listen to their conversations and keep trying to understand whether they are talking about work or holiday every minute. You only hear distinctively the words Python or Bear, and try to guess the context of the sentence. When they talk about work, they talk about Python 80% of the time, and talk about Bear 20% of the time. When they talk about holiday, they talk about Python 10% of the time, and talk about Bear 90% of the time. If they talk about work this minute, then the next minute they may change the topic to holiday with probability 0.5. If they talk about holiday this minute, then the next minute they may change the topic to work with probability 0.1. Suppose that they start with talking about work. Given that the successive words that you hear in the first three minutes are Python, Python, Bear,
    (a) (6%) What is the probability that they talk about work in the third minute?
    (b) (6%) What is the probability that they will talk about work in the fourth minute?
    (c) (6%) What is the probability that the next word you hear is Bear?
  - **中文翻译**: 假设你的两位同事正在用一种外语交谈. 虽然你听不太懂, 但你听他们的对话, 并一直试图判断他们每一分钟是在谈工作 (work) 还是在谈度假 (holiday). 你只能清楚地听到 Python 或 Bear 这两个词, 并据此猜测句子的语境. 当他们谈工作时, 有 80% 的时间说 Python, 20% 的时间说 Bear; 当他们谈度假时, 有 10% 的时间说 Python, 90% 的时间说 Bear. 如果这一分钟他们在谈工作, 下一分钟他们可能以概率 0.5 把话题换成度假; 如果这一分钟他们在谈度假, 下一分钟可能以概率 0.1 把话题换成工作. 假设他们一开始在谈工作. 已知你前三分钟依次听到的词是 Python, Python, Bear, (a) 他们在第三分钟谈工作的概率是多少? (b) 他们在第四分钟谈工作的概率是多少? (c) 你接下来听到的词是 Bear 的概率是多少?
  - **解析**:
    1. **写三样东西**: 状态 $s_n\in\{W,H\}$ (行 / 列顺序 $W,H$); 由题面
       $$P=\begin{pmatrix}1/2&1/2\\ 1/10&9/10\end{pmatrix}\quad(\text{行 }=\text{ 从, 列 }=\text{ 到}),\qquad \pi_1=(1,0)\ (\text{第一分钟确定为 }W);$$
       发射概率
       $$b_W(\mathrm{Py})=\frac45,\quad b_W(\mathrm B)=\frac15,\quad b_H(\mathrm Py)=\frac1{10},\quad b_H(\mathrm B)=\frac9{10}.$$
       观测 $o_1,o_2,o_3=\mathrm{Py},\mathrm{Py},\mathrm B$.
    2. **枚举隐藏路径**: $s_1=W$ 已定, 故 $s_2,s_3$ 只有 $2^2=4$ 种组合. 每条路径的概率 = 转移概率之积 (从 $s_1$ 开始) × 三次发射概率之积:
       $$\begin{array}{c|c|c|c}
       \text{路径 } s_1s_2s_3 & P(\text{路径}) & P(o_{1:3}\mid\text{路径}) & \text{联合}\\ \hline
       WWW & \tfrac12\cdot\tfrac12=\tfrac14 & \tfrac45\cdot\tfrac45\cdot\tfrac15=\tfrac{16}{125} & \tfrac{4}{125}\\[1mm]
       WWH & \tfrac12\cdot\tfrac12=\tfrac14 & \tfrac45\cdot\tfrac45\cdot\tfrac9{10}=\tfrac{72}{125} & \tfrac{18}{125}\\[1mm]
       WHW & \tfrac12\cdot\tfrac1{10}=\tfrac1{20} & \tfrac45\cdot\tfrac1{10}\cdot\tfrac15=\tfrac{2}{125} & \tfrac1{1250}\\[1mm]
       WHH & \tfrac12\cdot\tfrac9{10}=\tfrac9{20} & \tfrac45\cdot\tfrac1{10}\cdot\tfrac9{10}=\tfrac9{125} & \tfrac{81}{2500}
       \end{array}$$
       每行"联合 = $P(\text{路径})\times P(o_{1:3}\mid\text{路径})$", 例如第一行 $\tfrac14\cdot\tfrac{16}{125}=\tfrac{4}{125}$, 第四行 $\tfrac9{20}\cdot\tfrac9{125}=\tfrac{81}{2500}$ ✓.
    3. **归一化**: 通分到 $2500$,
       $$P(o_{1:3})=\frac{80+360+2+81}{2500}=\frac{523}{2500}\approx0.2092 .$$
       分母是**三条观测的联合似然**, 不是只乘最后一个.
    4. **(a) 后验 (filtering)**: 含 $s_3=W$ 的路径是 $WWW$ 与 $WHW$:
       $$P(s_3=W\mid o_{1:3})=\frac{\frac4{125}+\frac1{1250}}{\frac{523}{2500}}=\frac{\frac{80}{2500}+\frac2{2500}}{\frac{523}{2500}}=\frac{82}{523}\approx0.1568 .$$
       顺带 $P(s_3=H\mid o_{1:3})=1-\tfrac{82}{523}=\tfrac{441}{523}$.
    5. **(b) 一步预测 (prediction)**: 用全概率在 $s_3$ 上分解, 再走一步转移:
       $$P(s_4=W\mid o_{1:3})=P(s_3=W\mid o_{1:3})\cdot p_{WW}+P(s_3=H\mid o_{1:3})\cdot p_{HW}
       =\frac{82}{523}\cdot\frac12+\frac{441}{523}\cdot\frac1{10}=\frac{410+441}{5230}=\frac{851}{5230}\approx0.1627 .$$
       漏掉 $H\to W$ 那一项 ($\tfrac{441}{523}\cdot\tfrac1{10}$) 是这一问最常见的失分.
    6. **(c) 预测观测 (predictive)**: 先有 $P(s_4=W)=\tfrac{851}{5230}$, $P(s_4=H)=1-\tfrac{851}{5230}=\tfrac{4379}{5230}$; 再用发射概率混合:
       $$P(o_4=\mathrm B\mid o_{1:3})=\frac{851}{5230}\cdot\frac15+\frac{4379}{5230}\cdot\frac9{10}=\frac{851\cdot2+4379\cdot9}{52300}=\frac{1702+39411}{52300}=\frac{41113}{52300}\approx0.7860 .$$
    7. **前向递推自检** `[拓展]`: $\alpha_n(j)=P(o_{1:n},s_n=j)$, $\alpha_1=(\tfrac45,0)$;
       $$\alpha_2=\Bigl(\tfrac45\cdot\tfrac12\cdot\tfrac45,\ \tfrac45\cdot\tfrac12\cdot\tfrac1{10}\Bigr)=\Bigl(\tfrac8{25},\tfrac1{25}\Bigr);$$
       $$\alpha_3=\Bigl(\bigl(\tfrac8{25}\cdot\tfrac12+\tfrac1{25}\cdot\tfrac1{10}\bigr)\cdot\tfrac15,\ \bigl(\tfrac8{25}\cdot\tfrac12+\tfrac1{25}\cdot\tfrac9{10}\bigr)\cdot\tfrac9{10}\Bigr)=\Bigl(\tfrac{41}{1250},\tfrac{441}{2500}\Bigr),$$
       而 $\tfrac{41}{1250}+\tfrac{441}{2500}=\tfrac{82+441}{2500}=\tfrac{523}{2500}$ ✓, 且 $\alpha_3(W)/P(o_{1:3})=\tfrac{41/1250}{523/2500}=\tfrac{82}{523}$ ✓, 与 (a) 一致.
    8. **直觉**: 前两分钟的两个 Python 支持 work (似然 $0.8$ 对 $0.1$), 但第三个词 Bear 在 holiday 下概率 $0.9$、在 work 下只有 $0.2$, 似然比 $4.5:1$, 足以把后验从 $0.83$ 附近压到 $0.157$. 这类"证据反转"是 HMM 的典型现象, 可用来快速检查答案是否离谱.
    - 答案: $\boxed{\text{(a) }\dfrac{82}{523}\approx0.157;\qquad \text{(b) }\dfrac{851}{5230}\approx0.163;\qquad \text{(c) }\dfrac{41113}{52300}\approx0.786}$
  - **为什么用这个技巧**: 只有四个隐藏状态序列, 枚举比任何递推都稳, 而且四条路径的概率表一眼就能检查归一; 关键是要把"转移之积 × 发射之积"算全 (三次观测都要乘), 并且认清 (a)(b)(c) 是三个不同的条件概率 —— 后验、预测、预测观测, 每一层都要再做一次转移或发射.
- **变体**:
  - `Tut11 Q3`: 同型的"条件化于未来事件" (已知最终获胜 ⇒ 下一局条件胜率), 但主公式是赌徒破产 (A7/P7), 不放这里.
  - `Tut11 Q2`: 静态版"相邻两状态"的联合分布 $\pi_ip_{ij}$ (A12).
  - `§2 T2` + `Ex 4.2.2`: 无观测时的 $\mu_n=\mu_0P^n$ (A2).
  - `PP03 Q9(a)(b)(c)`: SARS-CoV-2 隐链 —— $P=\begin{pmatrix}0.8&0.2\\0.3&0.7\end{pmatrix}$, 发射 $b_I(N)=0.0949$, $b_U(N)=0.991$ (阳性对应 $0.9051$ / $0.009$); 三次阴性观测做前向 Bayes, 再一步预测与预测观测. 同一模板, 只是状态名换成 $I/U$.
- **易错**:
  - 只算最后一个观测的似然 (前两个观测也要乘).
  - (b) 漏掉 $H\to W$ 那一项.
  - (c) 直接用 $b_W(\mathrm B)=0.2$, 不按 $P(s_4\mid o_{1:3})$ 加权.
  - 忘记初始状态是确定的 ($s_1=W$ 概率 $1$), 误用平稳分布初始化.
  - 时间线错位: $o_1,o_2,o_3$ 对应第 1,2,3 分钟; "next word" 属第 4 分钟.
- **关联**: Part01 (Bayes / 全概率), Part03 (离散条件分布); `§2 T2`; A2, A12.

---

## 2. 证明 archetypes

### P1. Chapman–Kolmogorov 方程 (Chapman–Kolmogorov equations)

- **陈述**: 时齐链, $m,n\ge0$; 则 $p_{ij}^{(m+n)}=\sum_{k\in S}p_{ik}^{(m)}p_{kj}^{(n)}$; 有限状态时即 $P^{m+n}=P^mP^n$.
- **证明思路**: 在**中间时刻 $m$ 插入一次全概率分解**, 再用马尔可夫性删掉更早的历史.
- **关键步骤**:
  1. 全概率: $p_{ij}^{(m+n)}=\sum_kP(X_{m+n}=j,\,X_m=k\mid X_0=i)$.
  2. 乘法法则: $=\sum_kP(X_{m+n}=j\mid X_m=k,X_0=i)\,P(X_m=k\mid X_0=i)$.
  3. 马尔可夫性: 第一个因子 $=P(X_{m+n}=j\mid X_m=k)=p_{kj}^{(n)}$; 第二个 $=p_{ik}^{(m)}$.
  4. 相加; 有限时逐项就是"第 $i$ 行乘第 $j$ 列".
- **下界技巧 (本章最高频的第二步)**: 要证 $p_{ik}^{(m+n)}>0$, 只需在和式中**保留一项** $p_{ij}^{(m)}p_{jk}^{(n)}>0$. 用途: Prop 4.3.3 传递性、Prop 4.4.4 常返传播、Thm 4.6.4 周期相等、Tut09 Q3 的 $P^r>0$ 提升.
- **考法**: (i) 直接默写证明 (slides 完整证明, 属必背); (ii) 用它把"$r$ 步全正"提升为"$n\ge r$ 步全正" (`Tut09 Q3`); (iii) 用它作类性质证明的引擎 (`P3`); (iv) 用它把 $p_{ij}^{(n)}$ 解释成矩阵幂 (`A2`).
- **易错**: 把 $p_{ij}^{(m+n)}$ 写成 $p_{ij}^{(m)}p_{ij}^{(n)}$; 漏掉求和指标; 可数状态时要说明非负项可交换 (Tonelli).
- **来源**: `Thm 4.2.4`; 讲义 §4.2 完整证明; `Tut09 Q3` 的应用.

### P2. 常返判据 (recurrence criterion)

- **陈述**: 对每个状态 $i$, $i$ 常返 $\iff\sum_{n\ge0}p_{ii}^{(n)}=\infty$; $i$ 暂态 $\iff$ 该级数收敛.
- **证明思路**: 把级数解释成**期望访问次数** $E_iN_i$, 再用"每次返回是独立同分布的伯努利试验"得 $E_iN_i=1/(1-f_{ii})$.
- **关键步骤**:
  1. 占用恒等式 (线性性 + 单调收敛): $\sum_{n\ge0}p_{ii}^{(n)}=E_i\sum_{n\ge0}\mathbf{1}_{\{X_n=i\}}=E_iN_i$.
  2. 从 $i$ 出发, 时刻 $0$ 已访问一次; 每次返回后过程"重新开始" ⇒ 返回次数 $\sim$ 参数 $f_{ii}$ 的几何分布.
  3. 故 $P_i(N_i=n)=f_{ii}^{n-1}(1-f_{ii})$, $E_iN_i=1/(1-f_{ii})$.
  4. $f_{ii}=1$ ⇒ 期望 $=\infty$ ⇒ 级数发散; $f_{ii}<1$ ⇒ 期望有限 ⇒ 级数收敛.
- **考法**: 无限状态链的分类 (知识点 §2 T7 一维、T8 高维、`Cor 4.12.2` 的 GF 版); 也可反用: 已知级数发散 ⇒ 常返.
- **易错**: 只检查 $p_{ii}^{(n)}\to0$ (二维也趋于 $0$ 但常返, 必须看**可和性**); 级数从 $n=0$ 开始 (含 $1$, 不影响敛散); 把 $f_{ii}$ 与 $p_{ii}^{(n)}$ 混用.
- **来源**: `Thm 4.4.3` (讲义只给结论, 用 `Prop 4.4.2` 补全); 知识点 §2 T4/T5.

### P3. 类性质: 等价关系、常返传播、周期不变 (class properties)

- **陈述**:
  (i) 互通是等价关系 (`Prop 4.3.3`);
  (ii) $i$ 常返且 $i\leftrightarrow j$ ⇒ $j$ 常返; 更强: $i$ 常返且 $i\to j$ ⇒ $j\to i$ 且 $j$ 常返 (`Prop 4.4.4`);
  (iii) $i\leftrightarrow j$ ⇒ $d(i)=d(j)$ (`Thm 4.6.4`).
- **证明思路**: (i) 自反用 $p_{ii}^{(0)}=1$, 传递用 C-K 的**下界**; (ii) 用 C-K 夹一段"$j\to i\to\cdots\to i\to j$"; (iii) 整除论证: $d(j)$ 同时整除 $s+n+r$ 与 $s+r$, 故整除 $n$.
- **关键步骤**:
  1. (i) 取 $p_{ij}^{(m)}>0$, $p_{jk}^{(n)}>0$; 则 $p_{ik}^{(m+n)}\ge p_{ij}^{(m)}p_{jk}^{(n)}>0$; 反向同理.
  2. (ii) 取 $p_{ji}^{(m)}>0$, $p_{ij}^{(k)}>0$; 则 $p_{jj}^{(m+n+k)}\ge p_{ji}^{(m)}p_{ii}^{(n)}p_{ij}^{(k)}$; 对 $n$ 求和 ⇒ $\sum_rp_{jj}^{(r)}\ge p_{ji}^{(m)}p_{ij}^{(k)}\sum_np_{ii}^{(n)}=\infty$, 由 P2 得 $j$ 常返.
  3. (ii) 的单向版 (闭类): 设 $i$ 常返、$p_{ij}>0$ 但 $j\nrightarrow i$ (即 $f_{ji}=0$). 对首步展开 $f_{ii}$:
     $$f_{ii}=p_{ii}+\sum_{k\ne i}p_{ik}f_{ki}\le p_{ii}+\sum_{k\ne i,\,k\ne j}p_{ik}=1-p_{ij}<1,$$
     与 $f_{ii}=1$ 矛盾 ⇒ 常返类"只进不出".
  4. (iii) 取 $p_{ij}^{(r)}>0$, $p_{ji}^{(s)}>0$ ⇒ $s+r\in D_i\cap D_j$; 对 $n\in D_i$ 有 $s+n+r\in D_j$; 于是 $d(j)\mid(s+n+r)$ 且 $d(j)\mid(s+r)$ ⇒ $d(j)\mid n$ 对一切 $n\in D_i$ ⇒ $d(j)\mid d(i)$; 对称得 $d(i)\mid d(j)$ ⇒ 相等.
- **考法**: (i) 直接考"证明互通/常返/周期是类性质" (可能在 final 作为 5–8 分小问); (ii) 作为解题工具: 只需在每类中挑一个状态判常返 / 算周期 (`A4`, `A6`); (iii) 闭类论证 (`Tut09 Q2` 正是此条, 官方解答即上面的第 3 步).
- **易错**: 只证单向可达; 传递性写成等号 (那是 C-K 的等式, 这里只需要下界); 整除论证漏掉"$s+r\in D_j$"这一步就无法作差.
- **来源**: `Prop 4.3.3`, `Prop 4.4.4`, `Thm 4.6.4`; `Tut09 Q2` 官方解.

### P4. 有限不可约链常返 (every state of a finite irreducible chain is recurrent)

- **陈述**: 有限状态 + 不可约 ⇒ 每个状态常返 (结合 知识点 §1 D13 还是正常返).
- **证明思路 (官方)**: 反设全暂态; 用"有限个有限期望之和有限"与"每时刻必处于某状态 ⇒ 总访问次数 $=\infty$"矛盾.
- **关键步骤**:
  1. 由 P3(ii), 只需证**至少一个**状态常返.
  2. 反设全暂态. 固定初态, 对每个 $i$: $E[N_i]=\sum_np^{(n)}<\infty$ (`Prop 4.4.2`), 且 $E_jN_i\le E_iN_i$ (因 $E_jN_i=f_{ji}E_iN_i$).
  3. 状态数 $m<\infty$ ⇒ $E[N]=\sum_{i=1}^{m}E[N_i]<\infty$.
  4. 但 $N=\sum_iN_i=\sum_{n\ge0}1=\infty$ 对每条路径成立 (每时刻恰在一个状态) ⇒ $P(N>n)=1$ 对一切 $n$.
  5. 另一方面 $E[N]=\sum_{n\ge0}P(N>n)=\infty$, 矛盾. 故至少一态常返, 再由不可约 + P3 得全体常返.
- **等价路线**: 也可用"有限链至少有一个闭类, 闭类内的状态常返, 不可约 ⇒ 全部" (知识点 §2 T9 的反证版本); 两条路线都要写清"有限"用在哪里.
- **考法**: `Tut09 Q1` (原题, 必须能默写); `HW04 Q7` (先证 Ehrenfest 不可约: $p_{\ell,\ell\pm1}>0$ 给逐格路径, 再用本定理); `PP04 Q7(a)(ii)` ("不求出分布, 解释唯一平稳分布存在" —— 定性说理: 有限 + 不可约 ⇒ 正常返 ⇒ 存在且唯一); `A4` 中一切"有限 + 不可约 ⇒ 常返"的一句话结论.
- **易错**: 漏"有限" (无限带漂移游走每态暂态但总访问仍 $\infty$); 漏"不可约" (有限链可有吸收态 + 暂态); 把"至少一个常返"直接当"全部常返"而不引用类性质.
- **来源**: `Thm 4.5.1`; `Tut09 Q1` + 官方解; `HW04 Q7`.

### P5. 随机游走的常返性: Stirling 与 Pólya (recurrence of random walks)

- **陈述**: $\mathbb{Z}$ 上最近邻游走, 右移概率 $p$、左移 $q=1-p$; 则 $p_{00}^{(2n)}=\binom{2n}{n}(pq)^n$, 且
  $$p_{00}^{(2n)}\sim\frac{(4pq)^n}{\sqrt{\pi n}};\qquad
  p=\tfrac12:\ \text{常返},\quad p\ne\tfrac12:\ \text{暂态}.$$
  $\mathbb{Z}^d$ 对称: $p_{00}^{(2n)}\asymp n^{-d/2}$ ⇒ $d=1,2$ 常返, $d\ge3$ 暂态.
- **证明思路**: 组合计数 (回到原点 = 恰走 $n$ 步右、$n$ 步左) + Stirling 估阶 + 与 $p$-级数比较 (P2).
- **关键步骤**:
  1. 不可约 ⇒ 只需分类状态 $0$ (P3).
  2. $2n$ 步回 $0$ 的路径数 $\binom{2n}{n}$, 每条概率 $p^nq^n$; 奇数步为 $0$.
  3. Stirling $\binom{2n}{n}\sim4^n/\sqrt{\pi n}$ ⇒ $p_{00}^{(2n)}\sim(4pq)^n/\sqrt{\pi n}$, 而 $4pq=1-(p-q)^2\le1$, 等号只在 $p=\frac12$.
  4. $p=\frac12$: 通项 $\asymp n^{-1/2}$, $\sum n^{-1/2}=\infty$ ⇒ 常返; $p\ne\frac12$: 指数衰减 ⇒ 级数收敛 ⇒ 暂态.
  5. $d=2$: $\asymp n^{-1}$ (对数发散, 临界); $d=3$: $\asymp n^{-3/2}$ (收敛). $d\ge3$ 的通式 $n^{-d/2}$ 只要求会用结论 `[拓展]`.
- **互检**: 与 `Cor 4.12.2` 的 GF 路线独立: 那里给 $f_{00}=1-\lvert p-q\rvert$, 同样得"常返 $\iff p=\frac12$". 考场若忘公式, 用 GF 路线重推 (P10/A11).
- **考法**: 分类题 ("is the walk recurrent?"), 或作为 `A4` 的无限状态分支; `§4.5.2` 的 $\mathbb{Z}^2/\mathbb{Z}^3$ 只需给阶与结论; `PP03 Q7(d)` 是它的"自指方程"版本: 解 $p\beta^2-\beta+(1-p)=0$ 得 $\beta=1$ 或 $\frac{1-p}{p}$, $p<\frac12$ 时后者 $>1$ 被排除 ⇒ $\beta_1=1$ ⇒ 以概率 $1$ 返回 (与 Stirling 结论一致).
- **易错**: 指数写成 $n$ 之外的量 (每条路径 $p^nq^n$, 指数是 $n$ 不是 $2n$); 把"趋于 $0$"当"暂态"; 忘记奇数步为 $0$ (影响周期判断, 不影响敛散).
- **来源**: `§4.5.1`, `§4.5.2` (知识点 §2 T7/T8); 讲义明说 $d\ge3$ 只要求结论.

### P6. 遍历定理与遍历平均 (ergodic theorem)

- **陈述**: 有限或可数状态、不可约、正常返、非周期 ⇒ 存在**唯一**平稳分布 $\pi$, $\pi_j>0$, 且对一切 $i,j$: $\lim_np_{ij}^{(n)}=\pi_j$, 并有 $\pi_j=1/m_j$ (`Thm 4.6.7`). 又: 不可约正常返 + $r$ 有界 ⇒ $\frac1N\sum_{n=1}^{N}r(X_n)\to\sum_jr(j)\pi_j$ a.s. (`Thm 4.6.11`, 不要求非周期).
- **证明思路**:
  (a) "**极限 ⇒ 平稳**" 是必背的短证明 (`Rem 4.6.8`); (b) 存在 / 唯一 / 收敛用 Cesàro 平均 + Perron–Frobenius + 耦合 (有限链骨架, 讲义未给完整证明); (c) $\pi_j=1/m_j$ 用再生 (强马氏性 + 大数定律).
- **关键步骤**:
  1. (a) 全概率: $P(X_{n+1}=j)=\sum_iP(X_n=i)p_{ij}$; 令 $n\to\infty$, 有限和可交换 ⇒ $\pi_j=\sum_i\pi_ip_{ij}$, 即 $\pi=\pi P$; 归一化由 $\sum_jp_{ij}^{(n)}=1$ 取极限得.
  2. (b) 存在: $\nu_N=\frac1N\sum_{n=0}^{N-1}\mu_0P^n$ 有收敛子列 $\to\pi$, 由 $\nu_NP-\nu_N=\frac1N(\mu_0P^N-\mu_0)\to0$ 得 $\pi P=\pi$.
  3. (b) 唯一: 有限不可约的特征值 $1$ 几何重数为 $1$ (PF); 或"两平稳分布之差的正部"极值论证.
  4. (b) 收敛: 不可约 + 非周期 ⇒ 存在 $N_0$ 使 $n\ge N_0$ 时 $P^n$ 全正; 构造耦合, 每 $N_0$ 步以 $\delta>0$ 相遇, $\tau_c<\infty$ a.s.; 耦合不等式 $\lvert p_{ij}^{(n)}-\pi_j\rvert\le2P(\tau_c>n)\to0$.
  5. (c) 每次返回 $j$ 后过程重新开始 ⇒ 返回间隔 iid、期望 $m_j$; 长期频率 $1/m_j$; 而该频率就是 $\pi_j$.
- **考法**: (i) 证明"极限分布必满足平稳方程" (5 分小问, 必背); (ii) 求极限前**验证三条件** (`HW05 Q2(b)`, `Test02 Q1(b)`, `Ex 4.6.9/4.6.10`); (iii) 用 $\pi_j=1/m_j$ 求平均返回时间; (iv) 求长期平均报酬 / 时间比例 (Thm 4.6.11).
- **易错**: 三条件缺一不可 (一维对称游走: 不可约 + 正常返失效 ⇒ $\lim=0$; 交替链: 缺非周期 ⇒ 极限不存在); 把"时间平均"与"步平均"混为一谈; 对可数状态无条件交换极限与求和.
- **来源**: `Thm 4.6.7`, `Rem 4.6.8`, `Thm 4.6.11`; 知识点 §2 T11–T13; 有限链骨架标 `[拓展]`.

### P7. 赌徒破产的两条公式 (gambler's ruin: derivation)

- **陈述**: 状态 $\{0,\dots,N\}$, 内部 $p_{i,i+1}=p$、$p_{i,i-1}=q$, $p_{00}=p_{NN}=1$. 则
  $$u_i=P_i(\text{先到 }N)=\begin{cases}\dfrac{1-(q/p)^i}{1-(q/p)^N},&p\ne q,\\[2mm]\dfrac iN,&p=q;\end{cases}\qquad
  m_i=E_i\tau=\begin{cases}\dfrac{i}{q-p}-\dfrac{N}{q-p}\cdot\dfrac{1-(q/p)^i}{1-(q/p)^N},&p\ne q,\\[2mm] i(N-i),&p=q.\end{cases}$$
- **证明思路**: 首步分析得二阶线性递推 (概率方程齐次, 期望方程非齐次); 用"增量等比"或"齐次 + 特解"解, 边界定常数; $p=q$ 时退化为线性 / 二阶差分为常数, 必须单独解.
- **关键步骤**:
  1. $u_i=pu_{i+1}+qu_{i-1}$, $u_0=0$, $u_N=1$; 改写 $p(u_{i+1}-u_i)=q(u_i-u_{i-1})$.
  2. 令 $d_i=u_i-u_{i-1}$ ⇒ $d_{i+1}=\frac qp d_i$ ⇒ $d_i=(q/p)^{i-1}d_1$; 求和 $u_i=d_1\frac{1-(q/p)^i}{1-q/p}$, 由 $u_N=1$ 定 $d_1$.
  3. $p=q$: $u_i=\frac12(u_{i+1}+u_{i-1})$ ⇒ 二阶差分 $0$ ⇒ 线性 ⇒ $u_i=i/N$ (也可用鞅 $X_{k\wedge\tau}$ 的 optional stopping).
  4. $m_i=1+pm_{i+1}+qm_{i-1}$, $m_0=m_N=0$; 特解 $m_i=ci$ 给 $c(p-q)=-1$ ⇒ $c=1/(q-p)$; 齐次 $A+Br^i$ ($r=q/p$); 边界定常数.
  5. $p=q$: 二阶差分 $-2$ ⇒ $m_i=i(N-i)$ (可验: $\Delta^2m=-2$, 且 $m_0=m_N=0$).
  6. 附"$T<\infty$ a.s."的块论证 (设 $0<p<1$; 每 $N$ 步同向概率 $\ge\min(p,q)^N>0$), 否则 $u_i$ 未必是真正的吸收概率.
- **考法**: `Tut11 Q4` (要求先写方程再解 — 正是 4–5 步); `HW05 Q5` (平移后套 $u_m$); `Tut11 Q3` (条件化: $P_i(\text{下一局赢}\mid A)=pu_{i+1}/u_i$); `§4.7.3` ($N\to\infty$ 的极限).
- **易错**: 期望方程漏 $+1$; 把 $u_i$ 的边界写反; $p=q$ 代含 $q/p$ 的商式; 忘记"$p<q$ 且 $N$ 有限时 $u_i>0$"; 未说明最终吸收概率为 $1$.
- **来源**: `§4.7.2`–`§4.7.3` (知识点 §2 T14/T15), `Tut11 Q4` + 官方解, `HW05 Q5`.

### P8. 基本矩阵与命中概率公式 (fundamental matrix)

- **陈述**: 有限暂态集 $T$, $Q=(p_{ij})_{T}$, $g_{ij}=E_i\sum_{n\ge0}\mathbf{1}_{\{X_n=j\}}$; 则 $G_T=I+QG_T=(I-Q)^{-1}=\sum_{n\ge0}Q^n$; 且对暂态 $i,j$: $f_{ij}=(g_{ij}-\delta_{ij})/g_{jj}$.
- **证明思路**: 首步分解得矩阵方程 $G=I+QG$; 由"暂态 ⇒ $Q^n\to0$"得级数收敛并求逆; 命中概率用强马氏性把 $g_{ij}$ 分成"命中前的 $0$ 次 + 命中后的 $g_{jj}$".
- **关键步骤**:
  1. $g_{ij}=\delta_{ij}+\sum_{k\in T}p_{ik}g_{kj}$ (第一步若离开 $T$, 以后回不来 ⇒ 只留 $\delta_{ij}$).
  2. 迭代 ⇒ $G=I+Q+Q^2+\cdots$; 因每态暂态, $Q^n\to0$ (元素意义), 级数绝对收敛.
  3. $(I-Q)\sum_{n=0}^{k}Q^n=I-Q^{k+1}\to I$ ⇒ $(I-Q)^{-1}=\sum_{n\ge0}Q^n=G$.
  4. 命中: $g_{ij}=f_{ij}(\delta_{ij}+g_{jj})+(1-f_{ij})\delta_{ij}=\delta_{ij}+f_{ij}g_{jj}$ ⇒ $f_{ij}=(g_{ij}-\delta_{ij})/g_{jj}$; 对角 $f_{ii}=1-1/g_{ii}$.
- **考法**: `HW05 Q6` (先算 $G$ 再代公式, 并用首步方程互检); `Test02 Q1(c)(d)` (改写吸收集后算 $f_{12}$ 与行和); `PP01 Q4(f)` (奖励版: 期望访问数 $\times$ 每次产出); `Ex 4.8.2` (占用时间的数值).
- **易错**: $Q$ 含吸收行; 忘记 $g_{ii}\ge1$; 用常返状态 (分母 $\infty$); 把行和当成"吸收概率" (行和是期望步数).
- **来源**: `Thm 4.8.1`, `Prop 4.8.3`, `Rem 4.8.2`; 知识点 §2 T16–T18.

### P9. 分支过程的矩与灭绝分类 (branching: moments and extinction)

- **陈述**: (i) 给定 $Z_{n-1}$: $E(Z_n\mid Z_{n-1})=\mu Z_{n-1}$, $\operatorname{Var}(Z_n\mid Z_{n-1})=\sigma^2Z_{n-1}$; 故 $EZ_n=\mu^n$, $\operatorname{Var}(Z_n)=\sigma^2\mu^{n-1}\frac{1-\mu^n}{1-\mu}$ ($\mu\ne1$), $=n\sigma^2$ ($\mu=1$). (ii) $\eta=P(\text{灭绝})$ 是 $s=G(s)$ 在 $[0,1]$ 的**最小**解; $m$ 个祖先 $\eta^m$. (iii) 分类: $\mu<1\Rightarrow\eta=1$; $\mu>1\Rightarrow\eta<1$; $\mu=1,\sigma^2>0\Rightarrow1$; $\mu=1,\sigma^2=0\Rightarrow0$.
- **证明思路**: (i) 以 $Z_{n-1}$ 为条件的独立同分布和 + 全方差; (ii) $\eta_n=G_n(0)\uparrow\eta$ 且 $G$ 连续 ⇒ $\eta=G(\eta)$; $G$ 单调 ⇒ 最小; (iii) 凸性 + $G'(1-)=\mu$ 的几何.
- **关键步骤**:
  1. 条件均值: $E(Z_n\mid Z_{n-1}=x)=x\mu$; 条件方差 $=x\sigma^2$ (独立和).
  2. 全方差: $\operatorname{Var}(Z_n)=\sigma^2EZ_{n-1}+\mu^2\operatorname{Var}(Z_{n-1})=\sigma^2\mu^{n-1}+\mu^2\operatorname{Var}(Z_{n-1})$, $\operatorname{Var}(Z_0)=0$; 迭代得闭式.
  3. 灭绝: $\{Z_n=0\}$ 单调增 ⇒ $\eta=\lim_nP(Z_n=0)=\lim_nG_n(0)$; 由 $G$ 连续得 $\eta=G(\eta)$.
  4. 最小性: 任一不动点 $r$, 由 $0\le r$ 与 $G$ 单调归纳得 $\eta_n\le r$ ⇒ $\eta\le r$.
  5. 分类: $\mu<1$ 用 Markov 不等式; $\mu>1$ 用 $G$ 凸、$G(1)=1$、$G'(1)>1$ ⇒ 在 $(0,1)$ 内有交点; $\mu=1$ 用严格凸 ($\sigma^2>0$) 或 $\xi\equiv1$.
- **考法**: `Tut10 Q2` (条件二阶矩, 只需第 1 步); `HW05 Q7` (第 2–5 步, 三种分布); `Prop 4.9.1` (0 常返 / $i\ge1$ 暂态, 说明链可约).
- **易错**: 交叉项数成 $x^2$; $E[\xi^2]$ 写成 $\sigma^2$; 取大根 $1$; 忘记 $\mu=1,\sigma^2=0$ 的例外; 把 "$0$ 常返" 推成 "链常返".
- **来源**: `Prop 4.9.2`, `Thm 4.11.2`, `Thm 4.11.3`, `§4.9.3`; `Tut10 Q2`; `HW05 Q7`.

### P10. PGF 的四条性质 (PGF: factorial moments, sums, iteration)

- **陈述**: (i) $EX=G'(1-)$, $E[X(X-1)\cdots(X-r+1)]=G^{(r)}(1-)$, $\operatorname{Var}=G''(1-)+G'(1-)-[G'(1-)]^2$ (`Prop 4.10.2`); (ii) 独立 ⇒ $G_{X+Y}=G_XG_Y$ (`Prop 4.10.3`); (iii) $G_{S_N}=G_N\circ G_Y$ (`Prop 4.10.5`); (iv) $G_n=G^{\circ n}=G_{n-1}\circ G$, $\eta_{n+1}=G(\eta_n)$ (`Prop 4.11.1`).
- **证明思路**: 幂级数在 $[0,s]\subset[0,1)$ 上一致收敛可逐项求导, 再令 $s\uparrow1$ 用单调收敛; 独立和用 $s^{X+Y}=s^Xs^Y$; 复合和对 $N$ 条件化; 迭代由分支过程的"$Z_{n-1}$ 个 iid 子代之和" + 复合和公式.
- **关键步骤**:
  1. 求导: $G_X^{(r)}(s)=\sum_{k\ge r}k(k-1)\cdots(k-r+1)p_X(k)s^{k-r}$; 各项非负 ⇒ 令 $s\uparrow1$ 得阶乘矩 (可为 $+\infty$).
  2. $X^2=X(X-1)+X$ ⇒ $EX^2=G''(1-)+G'(1-)$ ⇒ 方差公式.
  3. 独立和: $E[s^{X+Y}]=E[s^X]E[s^Y]$; $n$ 个归纳.
  4. 复合和: $G_{S_N}(s)=E\bigl[E(s^{S_N}\mid N)\bigr]=E\bigl[(G_Y(s))^N\bigr]=G_N(G_Y(s))$ (用 $0\le G_Y\le1$ 保证可代入).
  5. 迭代: 给定 $Z_{n-1}$, 第 $n$ 代是 $Z_{n-1}$ 个 iid 子代之和且与 $Z_{n-1}$ 独立 ⇒ $G_n=G_{n-1}\circ G$; 令 $s=0$ 得 $\eta_n=G(\eta_{n-1})$.
- **考法**: `Ex 4.10.6` (复合和 + 唯一性 ⇒ Poisson 稀疏); `Ex 4.10.4` (独立和); `Prop 4.10.2` 的求矩 (给 PGF 求 $E$、$\mathrm{Var}$); 分支迭代 (`A9`).
- **易错**: 求导后直接代 $s=1$; 忘记独立性; 把 $G_N\circ G_Y$ 写成乘积; $G_n$ 是复合不是 $n$ 次幂; $\eta_0=0$ 不是 $G(0)$.
- **来源**: `Prop 4.10.2/4.10.3/4.10.5/4.11.1`; 知识点 §2 T22–T25.

### P11. 马尔可夫性与"历史无关"的证明 (Markov property and history-independence)

- **陈述**: 设 $\{X_n\}$ 是马尔可夫链, $n>k\ge0$. 则对任意与"$X_k=i$"相容的过去事件 $A\in\sigma(X_0,\dots,X_{k-1})$:
  $$P(X_n=j\mid X_k=i,\,A)=P(X_n=j\mid X_k=i)=p_{ij}^{(n-k)} .$$
  但把条件换成"$X_k\ne i$" (或任何形如 $\{X_k\in B\}$ 的**非单点**条件) 一般**不成立**.
- **证明思路**: 用条件概率的定义把"给定 $X_k=i$ 与过去"化成"对过去求和"的比值, 分子分母都含 $P(A\mid X_k=i)$ 这个公因子, 约去后只剩 $P(X_n=j\mid X_k=i)$; 再用时齐性写成 $p_{ij}^{(n-k)}$.
- **关键步骤**:
  1. 记 $I=\{$所有与 $i_0,\dots,i_{k-1}$ 相容的过去元组$\}$; 对 $a\in I$ 由定义有 $P(X_{n+1}=j\mid X_k=i,X^{[k-1]}=a)=P(X_{n+1}=j\mid X_k=i)$ (推广到 $n$ 步同理).
  2. 于是
     $$P(X_n=j\mid X_k=i,A)=\frac{\sum_{a\in I}P(X_n=j,\,X^{[k-1]}=a\mid X_k=i)}{\sum_{a\in I}P(X^{[k-1]}=a\mid X_k=i)}
     =\frac{P(X_n=j\mid X_k=i)\sum_aP(X^{[k-1]}=a\mid X_k=i)}{\sum_aP(X^{[k-1]}=a\mid X_k=i)} .$$
  3. 约分得 $P(X_n=j\mid X_k=i)=p_{ij}^{(n-k)}$ (时齐).
  4. **反例 (HW04 Q2(b))**: 取两闭类 $\{0\}$ 与 $\{1,\dots,\ell\}$ ($\ell\ge2$, 类内全正). $n=2,k=1$: 左式 $P(X_2=1\mid X_1\ne1,X_0=0)=0$ (因 $0\to0$), 右式 $P(X_1=1\mid X_0\ne1)\ne0$ ⇒ 不成立.
  5. **反向马氏性 (Tut10 Q1)**: $P(X_0=x_0\mid X_1=x_1,\dots,X_n=x_n)=\frac{P(X_0=x_0)p_{x_0x_1}\cdots}{P(X_1=x_1)p_{x_1x_2}\cdots}=\frac{P(X_0=x_0)p_{x_0x_1}}{P(X_1=x_1)}=P(X_0=x_0\mid X_1=x_1)$; 关键是链式法则展开后"中间因子全部约掉".
  6. **验证新过程 (HW04 Q6)**: 直接算 $P(X_{n+1}=j\mid X_n=i,\dots)=i/N$ 或 $1-i/N$, 与历史无关 ⇒ 转移概率 $p_{ii}=i/N$, $p_{i,i+1}=1-i/N$; 再对历史求和说明它确实是 $P(X_{n+1}=j\mid X_n=i)$.
- **考法**: `HW04 Q2(a)` (证明), `HW04 Q2(b)` (举反例), `Tut10 Q1` (反向马氏性), `HW04 Q6` (验证新过程); 也可能作为 `A12` 的前置小问.
- **易错**: 条件事件概率为 $0$ 时条件概率无定义 (定义里写着"只要条件事件概率为正"); 把"给定 $X_k=i$"换成"给定 $X_k\in B$"仍当成立; 反例要真的算出两边数值 (一为 $0$ 一非 $0$), 不能只说"显然不同".
- **来源**: `Def 4.1.2` 的定义用法; `HW04 Q2(a)(b)`; `Tut10 Q1`; `HW04 Q6`.

---

## 3. 自检清单

- [ ] 能在 60 秒内说出 $A1$–$A13$ 各对应哪类题干信号 (§0.2 的表能默写一半以上).
- [ ] 能不看笔记复述 11 个 P 的「关键步骤」, 特别是 P1 (C-K 的下界)、P2 (占用恒等式)、P3 (整除论证)、P8 (首步 + 级数 + 求逆)、P11 (约去公因子).
- [ ] 能独立写出赌徒破产的 $u_i$ 与 $m_i$ 两套公式 (含 $p=q$ 分支), 并说明为什么 $T<\infty$ a.s.
- [ ] 能构造 `HW05 Q1` $P_2$ 型矩阵的层函数, 证明周期 $=3$; 能说出"为什么暂态也有周期".
- [ ] 能算 $3\times3$ 或 $4\times4$ 的 $(I-Q)^{-1}$ (余子式 / 行和检查), 并用 $f_{ij}$ 公式与首步方程互检.
- [ ] 能默写 $\operatorname{Var}(Z_n)$ 的两支公式, 并用 $\eta_n=G(\eta_n)$ 迭代验证灭绝概率.
- [ ] 能写出 $P_0=1+P_0F_0$ 并推到 $F_0=1-\sqrt{1-4pqs^2}$.
- [ ] 能说出"平稳 / 极限 / 遍历平均"三者的条件差异 (P6), 并举出两个反例 (交替链、一维对称游走).
- [ ] 能解释 $A8$ 的 $g_{ij}$ 为什么含时刻 $0$, 以及 $N_j$ 与 $g_{ii}$ 的"减 1"陷阱.
- [ ] 能识别组合题 (Test02 Q1 / PP01 Q4 / PP01 Q5 / HW05 Q6 / PP04 Q7) 各拆成哪几段 (§0.4).
- [ ] 能在 30 秒内说出 PP02 Q4(b)/Q5/Q6, PP03 Q4/Q7/Q9, PP04 Q7 各考哪几个 archetype, 以及 PP02 Q5 / PP04 Q7 的"周期 2 但不影响长期比例"这一句该写在哪.
- [ ] 能指出本章 10 个最高频失分点: $p_{ij}^{(n)}\ne p_{ij}^n$; 行列方向; 平稳 ≠ 极限; 常返 ≠ 正常返; $f_{ij}$ ≠ $p_{ij}^{(n)}$; 有限 + 周期 2 不收敛; $G_T$ 用在常返状态; PGF 直接代 $s=1$; 灭绝取大根; $p=q$ 代赌徒破产公式.

---

## 附录 A: 源题索引

**登记规则**: 每道 Ch4 源题至少一行; 同一题的小问若落在不同 archetype, 拆行登记 (例如 `Test02 Q1` 拆成 5 行). 源题 ID 约定: `Tut09`/`Tut10`/`Tut11` 指 `tut/Tut{09,10,11}.pdf` (+ `… sol.pdf`); `HW04` 指 `assignment/Homework04.pdf` (Q1 是 Jacobian, 属 Part03, 不登记); `HW05` 指 `assignment/Homework05.pdf` (+ `Homework05 解答.md`); `Test02` 指 `docs/archives/previous/test&quiz/Test02 with solution.pdf`; `Ex 4.x.y` 指讲义 / PDF 的编号例子.

> **题号提示**: `tut/Tut11.pdf` 的页眉印的是 "Tutorial 10" (讲义排版笔误), 内容 (平稳幂 / 二元组 / 赌徒条件概率 / 平均时长) 与 `Tut11 sol.pdf` 一致, 按 **Tut11** 登记. 同理 `Tut09 sol.pdf` 页眉写 "Tutorial 11 Solution", 内容对应 Tut09, 按 Tut09 登记.

### A.1 讲义 slides 例 (`Lec/Lec04 … Ch04 讲义.md` / PDF Ch4)

| 来源 | 题号 | 主题 | archetype | 备注 |
|---|---|---|---|---|
| Lec notes Ch4 | `Ex 4.1.4` | 一般随机游走: $p_{ij}=q(j-i)$ | A1 | 马尔可夫性来自增量独立 |
| Lec notes Ch4 | `Ex 4.1.5` | 分支过程: $p_{ij}=P(\sum_{m=1}^i\xi_m=j)$ | A1, A9 | 复合和 / PGF 迭代见 A10 |
| Lec notes Ch4 | `Ex 4.1.6` | Ehrenfest: $p_{k,k\pm1}$ | A1, A6 | 周期 2; 常返见 A4 |
| Lec notes Ch4 | `Ex 4.2.2` | 两状态手机模型 $P$ | A1, A5 | 平稳 $(4/7,3/7)$ |
| Lec notes Ch4 | `Ex 4.2.5` | 手机模型 $P^4$, $P^8$ | A2 | 两行趋同 |
| Lec notes Ch4 | `Ex 4.2.6` | $\mathbb{Z}$ 上最近邻游走 | A1, A6 | 周期 2 |
| Lec notes Ch4 | `Ex 4.2.7` | 带吸收边界的游走 | A1, A7 | 赌徒破产的链模型 |
| Lec notes Ch4 | `Ex 4.3.5` | 一个不可约转移图 | A3 | 逐对给路径 |
| Lec notes Ch4 | `Ex 4.3.6` | 多个互通类 + 单向箭头 | A3 | 单向不合并 |
| Lec notes Ch4 | `Ex 4.6.9` | 两状态平稳 $\frac{\beta}{\beta+1-\alpha}$ | A5 | 与 $P^8$ 对照 |
| Lec notes Ch4 | `Ex 4.6.10` | 阶层流动 $\pi\approx(0.0624,0.6234,0.3142)$ | A5 | 三元方程 |
| Lec notes Ch4 | `Ex 4.8.2` | 赌徒破产占用时间 (数值) | A8 | 行和 $\frac{20245}{2059}\approx9.832$ |
| Lec notes Ch4 | `Ex 4.10.4` | 独立 Poisson 之和 | A10 | $e^{(\lambda+\nu)(s-1)}$ |
| Lec notes Ch4 | `Ex 4.10.6` | Poisson 稀疏 | A10 | 完整例题; $K\sim\mathrm{Poisson}(\lambda p)$ |

### A.2 Tutorials (Tut09–Tut11)

| 来源 | 题号 | 主题 | archetype | 备注 |
|---|---|---|---|---|
| Tut09 | Q1 | 有限不可约 ⇒ 每态常返 | P4 | 官方 $E[N]$ 反证 |
| Tut09 | Q2 | 常返 $i$ 与 $j$ 不通 ⇒ $p_{ij}=0$; 闭类 | P3 | 首步展开 $f_{ii}$ |
| Tut09 | Q3 | $P^r$ 全正 ⇒ $n\ge r$ 时 $P^n$ 全正 | A6, P1 | C-K 下界 + 行和 |
| Tut09 | Q4 | 四个矩阵的类划分与常返 / 暂态 | A3, A4 | 完整例题取 $P_4$ (见 A4) |
| Tut09 | Q5 | DNA 链 $p_{ii}^{(n)}$ | A2 | 完整例题; $=\frac14+\frac34(1-4\alpha)^n$ |
| Tut10 | Q1 | 给定整段未来, $X_0$ 只依赖 $X_1$ | P11 | 反向马氏性; 链式法则约分 |
| Tut10 | Q2 | 分支过程 $E[X_{n+1}^2\mid X_n=x]=x\sigma^2+x^2\mu^2$ | P9 | 条件二阶矩 |
| Tut10 | Q3 | Ehrenfest 的二项不变分布 | A5 | 直接算 $P(X_1=x)$ |
| Tut10 | Q4(a) | $E[X_{n+1}]=AE[X_n]+B$ | A2 | 一步条件期望 |
| Tut10 | Q4(b) | 仿射递推解 $E[X_n]$ | A2 | 迭代 |
| Tut10 | Q4(c) | Ehrenfest 的 $E[X_n]=\frac d2+(\frac{d-2}d)^n(E[X_0]-\frac d2)$ | A2 | 取 $A=\frac{d-2}d$, $B=1$ |
| Tut11 | Q1 | $\pi$ 也是 $P^k$ 的平稳分布 | A5 | 概率解释; 逆不成立 |
| Tut11 | Q2 | 二元组链 $(X_{n-1},X_n)$ | A12 | 完整例题; 极限 $\pi_ip_{ij}$ |
| Tut11 | Q3 | 已知最终获胜时下一局胜率 | A7, P7 | Bayes + $u_{i+1}/u_i$ |
| Tut11 | Q4 | 赌徒破产的平均局数 | P7 | 完整例题; $m_i$ 两支公式 |

### A.3 Homework (HW04 Q2–Q7, HW05 Q1–Q7)

| 来源 | 题号 | 主题 | archetype | 备注 |
|---|---|---|---|---|
| HW04 | Q2(a) | 条件里的等号: 未来 $=n-k$ 步转移 | P11 | 完整例题; 对过去求和约分 |
| HW04 | Q2(b) | 条件换成 $X_k\ne i$ 是否成立 | P11 | 反例: 左 $0$ 右非 $0$ |
| HW04 | Q3 | 三状态链 $E[X_3]$ | A2 | $p_3=p_0P^3$; $\frac78$ |
| HW04 | Q4 | 两硬币, 第 3 天仍用硬币 1 | A1, A2 | $0.6665$ |
| HW04 | Q5 | 三个矩阵的类与常返 | A3, A4 | 完整例题 $P_3$ (见 A3); 与 HW05 Q1 同矩阵 |
| HW04 | Q6 | 已见种类数 $X_n$ 是马氏链 | P11, A12 | $p_{i,i}=i/N$, $p_{i,i+1}=1-i/N$ |
| HW04 | Q7 | Ehrenfest 全体状态常返 | P4, A4 | 先证不可约, 再用有限不可约 |
| HW05 | Q1 | 三个矩阵的周期 | A6 | 完整例题 $P_2$ 周期 3; $P_1,P_3$ 为 1 |
| HW05 | Q2(a) | DNA 链 $p_{11}^{(n)}$ | A2 | 与 Tut09 Q5 同题 |
| HW05 | Q2(b) | DNA 链的长期比例 | A5, P6 | 均匀 $\frac14$; 双随机 |
| HW05 | Q3 | 三色瓮的长期比例 | A5 | 完整例题; $(\frac{25}{89},\frac{28}{89},\frac{36}{89})$ |
| HW05 | Q4 | 跑鞋问题的赤脚比例 | A5 | 细致平衡 ⇒ $\frac1{k+1}$; 状态设计见 A1 |
| HW05 | Q5 | 赢 $n$ 或输 $m$ 的最终赢概率 | A7 | 完整例题; 平移后套赌徒破产 |
| HW05 | Q6 | $f_{i3}$ 与 $s_{i3}$ | A8 | 完整例题; $\frac9{28},\frac{13}{28},\frac{27}{56}$ |
| HW05 | Q7 | 三种后代分布的灭绝概率 | A9 | 完整例题; $\frac13,1,\frac{\sqrt3-1}2$ |

### A.4 Test02 Q1 (加权图上的链, 5 小问)

| 来源 | 题号 | 主题 | archetype | 备注 |
|---|---|---|---|---|
| Test02 | Q1(a) | 写加权图的转移矩阵 | A1 | 完整例题; 行和 $6,9,10,11$ |
| Test02 | Q1(b) | 解 $xP=x$ | A5 | $x\propto(6,9,10,11)$, 即 $(\frac16,\frac14,\frac5{18},\frac{11}{36})$ |
| Test02 | Q1(c) | 先到 2 的概率 (4 变吸收) | A8 | $f_{12}=s_{12}/s_{22}\approx0.559$ |
| Test02 | Q1(d) | $E[N]$, $N=\min\{n\ge1:X_n>2\}$ | A8 | 行和 $1.2+0.6=1.8$ |
| Test02 | Q1(e) | 构造 $\alpha_{ij}$ 使长期均匀 | A5 (拓展) | Metropolis: $\alpha_{ij}=\min(x_i/x_j,1)$ |

### A.4b Quiz2 (Test02.heic) Q2 — 两步行 / 马氏性

| 来源 | 题号 | 主题 | archetype | 备注 |
|---|---|---|---|---|
| Quiz2 (Test02.heic) | Q2(a)(b) | 两步行下的马氏性 / 条件独立 | P11 | 由 Part03 cross-ref 回填; 原卷扫描件, 以既有解答为准 |

### A.5 PP01 (2019-12-09) 的 Ch4 题

| 来源 | 题号 | 主题 | archetype | 备注 |
|---|---|---|---|---|
| PP01 | Q4(a) | $\mathbb{E}[T_{h,t}]=\frac92$ | A7 | 两态前缀机 |
| PP01 | Q4(b) | $\mathbb{E}[T_{h,t,h}]=\frac{33}2$ | A7 | $ht\to\varnothing$ 回退 |
| PP01 | Q4(c) | $\mathbb{E}[T_{h,t,h,t}]=\frac{99}4$ | A7 | $hth\to h$ 回退 |
| PP01 | Q4(d) | $\mathbb{P}(T_{h,t,h,t}>15)\approx0.5667$ | A2 | 子随机矩阵迭代 (漏出质量丢弃) |
| PP01 | Q4(e) | $h,t,h$ 先于 $h,t,h,t$ 的概率 $=1$ | A7 | 前缀包含, 结构题 |
| PP01 | Q4(f) | $h,t,h,h$ 出现次数的期望 $=\frac12$ | A8 | 奖励 + 期望访问数 |
| PP01 | Q5(a) | 第三分钟谈工作的后验 $\frac{82}{523}$ | A13 | 4 条路径枚举 |
| PP01 | Q5(b) | 第四分钟谈工作 $\frac{851}{5230}$ | A13 | 一步预测 |
| PP01 | Q5(c) | 下一个词是 Bear $\frac{41113}{52300}$ | A13 | 发射概率混合 |

### A.6 PP02–PP04 的 Ch4 题

| 来源 | 题号 | 主题 | archetype | 备注 |
|---|---|---|---|---|
| PP02 | Q4(b)i | 起点 $1$、壁 $0,4$: 访问 $3$ 的期望次数 | A8 | $u_1=\frac12$; 带奖励首步 / $g_{13}$ |
| PP02 | Q4(b)ii | 同一链的期望时长 | A7, P7 | $m_i=i(4-i)$, $m_1=3$ |
| PP02 | Q5(a) | 公司两地调动 = Ehrenfest 链的转移概率 | A1 | $p_{i,i-1}=i/m$, $p_{i,i+1}=(m-i)/m$ |
| PP02 | Q5(b) | 长期员工人数分布 | A5, A6 | $\mathrm{Bin}(m,\frac12)$; 周期 $2$ 的表述陷阱 |
| PP02 | Q6(a) | 星期二发 good 的概率 | A2 | 一步: $\sum_jP_{0j}p_j$ |
| PP02 | Q6(b) | 星期五发 good 的概率 | A2 | 四步 $P^4$; $\lambda_2=0.2$ |
| PP02 | Q6(c) | good 的长期比例 | A5 | $\pi_0p_0+\pi_1p_1=\frac{p_0+3p_1}{4}$ |
| PP02 | Q6(d) | 观测过程 $\{Y_n\}$ 是否 Markov | A12 | **不是**; 增广 $(X_n,Y_n)$; 后验 $a_n$ 依赖 $n$ |
| PP03 | Q4(a) | 图上访问者的一步转移 | A1 | $P_{ij}=\frac{\min(N_i,N_j)}{N_i^2}$ |
| PP03 | Q4(b) | 长期停留比例 | A5 | $\pi_i\propto N_i^2$ (细致平衡) |
| PP03 | Q7(a) | $\beta_0=p\beta_1+(1-p)\beta_{-1}$ | A7 | 首步 + 马氏性 |
| PP03 | Q7(b) | 平移不变; $\beta_2=\beta_1^2$ | A7, P5 | 先到 $1$ + 强马氏性 |
| PP03 | Q7(c) | 自指方程 $\beta_1=(1-p)+p\beta_1^2$ | A7, P7 | 首次通过分解 |
| PP03 | Q7(d) | $p<\frac12$ ⇒ $\beta_1=1$ | P5, A7 | 二次方程选根 (排除 $\frac{1-p}{p}>1$) |
| PP03 | Q9(a) | 三次阴性后星期三的感染概率 | A13 | 前向 Bayes 归一化 |
| PP03 | Q9(b) | 星期四的感染概率 | A13 | 一步预测 |
| PP03 | Q9(c) | 星期四检测阳性的概率 | A13 | 预测观测 (发射概率混合) |
| PP04 | Q7(a)i | 七点树游走的转移矩阵 | A1 | $p_{ij}=1/d_i$ |
| PP04 | Q7(a)ii | 不求出分布, 说明平稳分布唯一 | P4, P6 | 有限 + 不可约 ⇒ 正常返 |
| PP04 | Q7(a)iii | 长期停留比例 | A5 | $\pi_i=d_i/12=(3,2,1,2,1,2,1)/12$ |
| PP04 | Q7(b)i | 迷宫老鼠的非对称转移矩阵 | A1 | $0$ 均分 $\frac13$; 奇数房 $\frac34$ 远离 |
| PP04 | Q7(b)ii | 带禁区 $\mathcal{A}$ 的五步路径概率 | A2 | 允许集 $\{0,1,3\}$; $\frac1{108}$ |
| PP04 | Q7(b)iii | 进入 $\mathcal{A}$ 前访问 room 1 的期望次数 | A8 | $u_0=\frac25$; 首步 / $(I-R)^{-1}$ |

### A.7 计数汇总

| 类别 | 题数 | 小问数 | 备注 |
|---|---|---|---|
| slides `Ex 4.x` | 14 | 14 | `Ex 4.1.4`–`Ex 4.10.6`, 与 PDF 编号一致 |
| Tut09–Tut11 | 13 | 15 | Tut09 5 + Tut10 4 (Q4 含 3 小问) + Tut11 4 |
| HW04 (Q2–Q7) | 6 | 7 | Q2 拆 (a)(b); Q1 是 Jacobian, 属 Part03 |
| HW05 (Q1–Q7) | 7 | 8 | Q2 拆 (a)(b) 两问 (其余六题各一问) |
| Test02 Q1 | 1 | 5 | (a)–(e); Q2 是随机和, 属 Part02/03 |
| PP01 Q4–Q5 | 2 | 9 | Q4 六小问 + Q5 三小问 |
| PP02–PP04 | 7 | 23 | PP02 3 题 8 问 (Q4 只计范围内 (b)i–ii) + PP03 3 题 9 问 + PP04 1 题 6 问 |
| **合计** | **51** | **83** | 与 §附录 A.1–A.6 逐行可核对 (A.4b Quiz2 Q2 两小问已回填). 注: Tut09 Q5 与 HW05 Q2 为同题, 去重后唯一题数 49 |

> 计数口径: "题数"按大题计 (Test02 Q1 只算 1 题, PP01 Q4/Q5 算 2 题, PP02 Q4 算 1 题但只登记范围内两小问); "小问数"按可独立作答的最小问计. Quiz02 / Test01 不在 Ch4, 不登记. PP02 Q4(a)(i)–(iii) 是二项 + Ballot (Ch2 / Part01), PP02 / PP03 / PP04 中带 `[范围外]` 的题 (全部属 Ch5 Poisson 过程) 均不登记. 四份 PP 的 Ch4 题号已在其各自解析文档的「考点统计」中核对, 本文按同一分组登记, 无 orphan.

---

## 附录 B: 技巧覆盖表

**说明**: 原知识点文档的 `K1`–`K13` 已整节删除, 全部并入本文 `A1`–`A13`; 每一行的「现 A」是该技巧落在的 A 条目, 「完整例题」是这些 A 条目的完整例题源 ID, 「变体数」是对应 A 的「变体」条目数 (多个 A 用 `+` 相加). 一个 K 可以拆进多个 A (如 K1 既在 A1 的"状态设计"里, 也在 A12 的"二元组链"里), 一个 A 也可以合并多个 K (如 A7 合并 K3+K9+K12).

| 原技巧 | 现 A | 完整例题 | 变体数 | 状态 |
|---|---|---|---|---|
| K1 三步验证马氏性 | A1, A12 | `Test02 Q1(a)`; `Tut11 Q2` | 12 (A1) + 4 (A12) | covered |
| K2 转移图 + SCC | A1, A3, A4 | `Test02 Q1(a)`; `HW04 Q5` ($P_3$); `Tut09 Q4` ($P_4$) | 12 + 8 + 8 | covered |
| K3 首步分析 | A7 | `HW05 Q5` | 12 | covered |
| K4 多步转移与矩阵幂 | A2 | `Tut09 Q5` (= `HW05 Q2`) | 10 | covered |
| K5 常返判据的级数估计 | A4 | `Tut09 Q4` ($P_4$); 无限状态的级数分支见「变体」的 `§4.5.1` / `§4.5.2` | 8 | covered |
| K6 解平稳分布 | A5 | `HW05 Q3` | 12 | covered |
| K7 周期判定 | A6 | `HW05 Q1` ($P_2$) | 8 | covered |
| K8 基本矩阵与命中概率 | A8 | `HW05 Q6` | 7 | covered |
| K9 赌徒破产的差分方程 | A7 | `HW05 Q5` | 12 | covered |
| K10 PGF 迭代与最小不动点 | A9, A10 | `HW05 Q7`; `Ex 4.10.6` | 5 (A9) + 5 (A10) | covered |
| K11 首返分解 / 更新方程 | A10, A11 | `Ex 4.10.6`; `Thm 4.12.1` + `Cor 4.12.2` | 5 + 4 | covered |
| K12 条件化 + Bayes 在链上 | A7 | `HW05 Q5` | 12 | covered |
| K13 二元组链 | A12 | `Tut11 Q2` | 4 | covered |

**覆盖审计**: 13 个 K 全部有归宿 (无 orphan); 13 个 A 全部配有完整例题 (题目原文 + 中文翻译 + 逐步解析 + 为什么用这个技巧); K1/K2 各拆两到三处、A7/A10/A12 各合并两到三个 K, 与「原技巧 → 现 A」的多对多关系一致. 每条 A 的「变体」吸收了原 K「例子」中的全部源题, 「易错」吸收了原 K「易错」的全部条目 (去重后).

---

## 附录 C: 覆盖对照与一致性

### C.1 source → 本文小节

| source | item | doc section | status |
|---|---|---|---|
| `Lec/Lec04 … Ch04 讲义.md` §4.1–4.2 | `Ex 4.1.4`–`Ex 4.2.7`, 转移矩阵 / 多步 / $\mu_n$ | A1, A2, A5 | covered |
| 同上 §4.3 | `Ex 4.3.5`, `Ex 4.3.6`, 互通等价 | A3, P3 | covered |
| 同上 §4.4–4.5 | 常返 / 暂态, 常返判据, 一维与 $\mathbb{Z}^d$ 游走, 有限不可约 | A4, P2, P3, P4, P5 | covered |
| 同上 §4.6 | 平稳 / 极限 / 周期 / 遍历 / 遍历平均 | A5, A6, P6 | covered |
| 同上 §4.7 | 赌徒破产 $u_i$, $N\to\infty$, 期望时长 | A7, P7 | covered |
| 同上 §4.8 | 基本矩阵, 占用时间, 命中概率 | A8, P8 | covered |
| 同上 §4.9–4.11 | 分支过程, 种群矩, 灭绝事件, PGF, 最小不动点, 分类 | A9, A10, P9, P10 | covered |
| 同上 §4.12 | 返回 / 首返 GF, 零常返 | A11, P10 | covered |
| `tut/Tut09.pdf` + sol | Q1–Q5 | P4, P3, A6+P1, A3+A4, A2 | covered |
| `tut/Tut10.pdf` + sol | Q1–Q4 | P11, P9, A5, A2 | covered |
| `tut/Tut11.pdf` + sol | Q1–Q4 | A5, A12, A7+P7, P7 | covered |
| `assignment/Homework04.pdf` Q2–Q7 + official solution | Q2(a), Q2(b), Q3, Q4, Q5, Q6, Q7 | P11, P11, A2, A1+A2, A3+A4, P11+A12, P4+A4 | covered |
| 同上 | Q1 (Jacobian) | — | cross-ref Part03 |
| `assignment/Homework05.pdf` + `Homework05 解答.md` | Q1–Q7 | A6, A2+A5+P6, A5, A5, A7, A8, A9 | covered |
| `…/Test02 with solution.pdf` | Q1(a)–(e) | A1, A5, A8, A8, A5 (拓展) | covered |
| 同上 | Q2 (随机和 / Poisson) | — | cross-ref Part02 / Part03 |
| `final-review/PP01 … 中文解析.md` | Q4(a)–(f), Q5(a)–(c) | A7, A7, A7, A2, A7, A8, A13, A13, A13 | covered |
| `final-review/PP01 … 中文解析.md` | Q1–Q3 | — | cross-ref Part01 / Part02 / Part03 |
| `final-review/PP02 … 中文解析.md` | Q4(b)i–ii, Q5(a)(b), Q6(a)–(d) | A8, A7+P7, A1, A5+A6, A2, A2, A5, A12 | covered |
| 同上 | Q4(a)(i)–(iii) (二项 + Ballot) | — | cross-ref Part01 / Part02 |
| `final-review/PP03 … 中文解析.md` | Q4(a)(b), Q7(a)–(d), Q9(a)–(c) | A1, A5, A7, A7+P5, A7+P7, P5+A7, A13 | covered |
| `final-review/PP04 … 中文解析.md` | Q7(a)i–iii, Q7(b)i–iii | A1, P4+P6, A5, A1, A2, A8 | covered |
| `cheatsheet.md` Ch4 | 全部 15 Def + 10 Prop + 10 Thm + 1 Cor | 交叉核对 A1–A13 / P1–P11 | covered (无冲突) |
| `题集/题集04 ch04 markov chains.md` | 证明 P1–P28 + 练习 1–28 | 交叉核对 (P1→P1, P16→A12, P17→P7, P20→A5, P21→P2, P22→P4, P23→P3, P24→P3, P28→A11) | covered (不重复抄录) |
| Ch5 Poisson | 全部 | — | range-out (`[范围外]`) |

### C.2 与知识点文档的一致性

- **编号互查**: 知识点的 `D1`–`D15`（原文 `Def 4.1.1`–`4.10.1`）对应本文 A1（D2–D4）、A3（D6–D8）、A4（D9）、A5（D10–D14）、A10（D15）、A11（D9 的 $f_{ij}$）、A6（D12）; 知识点的 `T1`–`T29`（`Thm 4.2.4`–`Cor 4.12.2`）对应 P1（T1）、P2（T5）、P3（T3/T6/T10）、P4（T9）、P5（T7/T8）、P6（T11–T13）、P7（T14/T15）、P8（T16–T18）、P9（T19–T21, T25–T27）、P10（T22–T25）、A11（T28/T29）; 原 K1–K13 已整节并入本文 A1–A13 (映射与完整例题见附录 B), 知识点文档不再设技巧节.
- **术语一致**: $p_{ij}^{(n)}$（步数, 非幂）; $f_{ij}=P_i(T_j^+<\infty)$; $N_j$ 与 $g_{ij}$ **含时刻 0**; $G_T=(I-Q)^{-1}$; `行 = 从, 列 = 到`; $\pi_j=1/m_j$. 两文对同一记号不再另立新义.
- **数值一致**: 三色瓮 $(\frac{25}{89},\frac{28}{89},\frac{36}{89})$, DNA $\frac14+\frac34(1-4\alpha)^n$, 跑鞋 $\frac1{k+1}$, HW05 Q6 的 $\frac9{28}/\frac{13}{28}/\frac{27}{56}$ 与 $\frac{18}{29}/\frac{26}{29}/\frac{56}{29}$, 赌徒破产 $m_3\approx9.832$, PP01 Q4 的 $\frac92/\frac{33}2/\frac{99}4$, PP01 Q5 的 $\frac{82}{523}/\frac{851}{5230}/\frac{41113}{52300}$, PP02 Q4(b) 的 $u_1=\frac12$ 与 $m_1=3$, PP02 Q5 的 $\mathrm{Bin}(m,\frac12)$, PP03 Q4 的 $\pi_i\propto N_i^2$, PP04 Q7(a) 的 $\pi_i=d_i/12$ 与 (b) 的 $\frac1{108}$、$u_0=\frac25$ —— 与知识点 §3 必背表、`cheatsheet.md`、`Homework05 解答.md`、PP01–PP04 解析全部一致.
- **边界**: Ch5 Poisson 相关的一切 (间隔 / 到达 / 稀疏 / NHPP) 在本文只作 `[范围外]` 提及; 测试范围按 **Ch1–Ch4**.
