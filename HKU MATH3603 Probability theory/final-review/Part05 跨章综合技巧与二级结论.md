# Part05 跨章综合技巧与二级结论

> 生成: final-review skill | 课程: MATH3603 | 单元: Part05 (跨章综合) | 源: `final-review/Part01–Part04 … 知识点.md`, `final-review/PP01–PP04 … 中文解析.md`, `cheatsheet.md`, `题集/题集01–04`, `exam-review/定义定理摘录.md`
> 最后更新: 2026-12-06
> 覆盖: 10 个跨章技巧簇 (C1–C10) + 23 条二级结论 (B1–B23) + PP01–PP04 范围内 22 题 / 79 小问的技巧映射 + 覆盖附录
> 考试范围: Ch1–Ch4; Ch5 Poisson 过程 `[范围外]`, 只在 §6 登记, 不展开

**本文与四份知识点文档的分工**: 知识点文档 (Part01–Part04) 按**章**组织, 回答"这一章有什么"; 本文按**技巧**重排, 回答"看到这句话该动哪一步". 因此本文只写: 识别信号 + 可复现的骨架 + 一条校验 + 陷阱; 完整的定义 / 定理陈述、完整证明、完整解答一律回原文档 (逐条 cross-ref). 本文**不重复**知识点 / 题解 / PP 正文, 也不写第二份题解.

---

## 0. 怎么用这篇

### 0.1 定位

- **考前 3 天**: 只读 §1 总表 + §3 二级结论速查表, 用来自测"默写得出吗".
- **考前 1 天**: 读 §2 的 C1–C10 的「识别信号」与「易错」两栏, 再按 §4 的映射表挑 3 道 PP 原题限时重做.
- **考场上**: 只可能用到 §1 总表的最后两列 (动作 / 主力公式) 与 C10 的时间盒; 其余都是平时练出来的.

### 0.2 三条使用纪律

1. **先判簇, 再动笔**: 每题读完先在本表里点一个 C 编号, 想清第一步再写; 点不出 C 编号说明还没读懂题.
2. **不为技巧而技巧**: 二级结论是"验算 + 省时间"的工具, 不是"必须用"的路线; 当结论的假设 (独立 / i.i.d. / 有限状态 / 正概率) 不成立时, 退回定义.
3. **每个答案留一条校验**: 归一化、支撑、$F(\infty)=1$、行和为 1、$\sum\pi=1$、全期望回代. 校验是 final 里最便宜的 3–5 分.

### 0.3 引用约定

| 写法 | 含义 |
|---|---|
| `Part0k §n Tn` / `Dn` | 对应知识点文档的**本文编号** (如 `Part02 §2 T11` = 期望线性性) |
| `Part0k §1 A{k}` | 对应题解思路文档的**技巧 / 题型**条目 (每条的完整例题就在该 A 条目内) |
| `A{k}` / `P{k}` | 对应题解思路文档的 archetype 编号 |
| `PP0k Qn(x)` | past paper 解析文档的小问 |
| `Tut0k Qn` / `HW0k Qn` / `Test0k Qn` / `Quiz2 Qn` | 课程题源 |
| `[拓展]` / `(自拟)` | 沿用知识点文档约定: 前者是讲义未单列的背景, 后者是原文有内容但未编号或本文补的推导 |

> **`[拓展]` 不等于不考**. 它只表示"讲义没有单列这一条"; 是否要会, 以课程范围 + HW / Tut 是否出现为准.

---

## 1. 技巧总表 (C1–C10)

| 编号 | 技巧簇 | 一句话识别信号 | 主力公式 / 动作 | 首先出处 |
|---|---|---|---|---|
| C1 | 指示变量 + 线性性 (indicator + linearity) | 目标量是"计数": 多少个 / 几次 / 匹配数 / 种类数 | $X=\sum_i I_i$ ⇒ $EX=\sum_i P(A_i)$, 方差再加协方差项 | `Part02 §1 A6–A7, A14`, `Part01 A9` |
| C2 | 条件化三件套 (conditioning) | 有随机参数 / 随机个数 / 已知和 / 两阶段 | 全概率、全期望、全方差 | `Part03 §1 A4–A6, A13` |
| C3 | 对称与次序统计量 (symmetry, order statistics) | min / max / 第 $k$ 小 / 随机排列 / 均匀先验 | $F_{\max}=F^n$, $F_{\min}=1-(1-F)^n$, 秩对称 | `Part02 §1 A3, A16` |
| C4 | 递推与首步分析 (recursion, first step) | "从 $i$ 出发", 首次命中 / 期望时间 / 模式等待 / 失败重来 | $h_i=c+\sum_j p_{ij}h_j$ + 边界 | `Part04 §1 A7` |
| C5 | 生成函数 (PGF / MGF) | "和的分布" / 复合和 / 灭绝概率 / 求矩 | $M_{X+Y}=M_XM_Y$, $G_{S_N}=G_N\circ G_Y$ | `Part02 §1 A11`, `Part04 §1 A9–A10` |
| C6 | 变换 (CDF / Jacobian) | 求 $g(X)$ 或 $(g,h)(X,Y)$ 的分布 | CDF 法 / 单调公式 / 二维 Jacobian | `Part03 §1 A1–A2, A11–A12, A14` |
| C7 | 不等式与极限定理 (inequalities, limit theorems) | "估计 / 上界 / 至少需要多少次 / 近似" | Markov → Chebyshev → 乘积放缩 → CLT | `Part02 §1 A12–A13` |
| C8 | 耦合与平稳性 (coupling, stationarity) | 长期比例 / 极限 / 不变分布 / "对一切 $n$" | $\pi P=\pi$, 细致平衡, 耦合不等式 | `Part04 §1 A5`, `§2 T11` |
| C9 | 常用代数技巧 (algebra) | 求和卡住 / 积分卡住 / 组合系数化简 | 望远镜、几何级数、二项恒等式、尾和、高斯积分 | 本文 §2 C9 |
| C10 | Ch1–Ch4 应试策略 (exam strategy) | 拿到整卷 | 扫描 → 分档 → 时间盒 → 校验 | 本文 §2 C10 |

---

## 2. 技巧簇详解

### C1. 指示变量 + 线性性 (indicator variables + linearity of expectation)

- **识别信号**:
  - 目标量数得出来: 匹配数、重复对数、不同类型数、得分、命中次数、访问次数、出现的次数.
  - 题面出现 "expected number of ..." 而该"个数"可以逐个对象数.
  - 求方差, 而目标量本身分布难写 (如 $X=\sum_{i<j}Y_{ij}$).
- **骨架**:
  1. 选"最小的可数单位" (一对券、一个人、一个种类、一次访问), 定义 $I_i=\mathbf{1}_{A_i}$.
  2. 写 $X=\sum_{i=1}^{m}I_i$; $m$ 可以很大 ($\binom{30}2=435$), 不影响线性性.
  3. 期望: $EX=\sum_iP(A_i)$ —— **不需要任何独立性**.
  4. 方差: 用 $I_i^2=I_i$ 得 $\mathrm{Var}(I_i)=p_i(1-p_i)$, 再
     $$\mathrm{Var}(X)=\sum_{i}p_i(1-p_i)+2\sum_{i<j}\bigl(P(A_i\cap A_j)-p_ip_j\bigr).$$
     只需一阶与二阶**联合**概率, 不必求 $X$ 的分布.
- **模型例** (`PP01` Q2): 30 张券、365 种, $X=\#\{\text{重复对}\}=\sum_{n<m}Y_{n,m}$, $p=1/365$, 共 435 项. 全题唯一的弯是"共用一张券的两对是否相关": 因
  $$P(\text{三张同型})=365\cdot(1/365)^3=1/365^2=P(Y_{n,m}=1)P(Y_{n,l}=1),$$
  所有协方差**恰为 0**, 于是 $\mathrm{Var}(X)=435p(1-p)$ —— 与二项同形, 但 $X$ 不是二项.
- **变体**: hat check $EM=1,\ \mathrm{Var}M=1$ (`Tut06` Q1); 生日 (`HW02` Q4); 骰子得分 (`Test01` Q3, 见 `good idea.md` §1); 不同种类数 (`Ex 2.5.9`); $S_n=2W_n-n$ (`PP02` Q4(a)(i)); 首达前访问次数 (`PP04` Q7(b)(iii)); 各种 coupon 变体 (`Part02 §1 A14`).
- **易错**:
  - 以为线性性要求独立 (不要; 这是本簇存在的理由).
  - 方差条件反射写成 $\sum\mathrm{Var}$ 而不查协方差 (差的正是 $2\sum\mathrm{Cov}$).
  - 忘了 $I^2=I$, 于是把 $\mathrm{Var}(I)$ 算成 $p-p^2$ 之外的东西.
  - 用"协方差为 0 ⇒ 独立"来解释 (方向错; 只需要"不相关").
- **cross-ref**: `Part02 §2 T11` (线性性)、`§2 T14` (和的方差)、`§1 A6–A7, A14`; `Part01 A9`; `Part03 §1 A3`.

### C2. 条件化: 全概率 / 全期望 / 全方差 (the three workhorses)

- **识别信号**:
  - 分布本身随机: "先抽 $p$, 再按 $p$ 抽" (`PP02` Q3, `PP04` Q4).
  - 个数随机: $S=\sum_{i=1}^{N}X_i$ (`Test02` Q2).
  - 已知和 / 已知总数: $X\mid X+Y=n$ (`Ex 3.1.3`).
  - 题面给"分阶段 / 可重启 / 失败后回到原点".
- **骨架**:
  1. **选条件变量** $Z$: 给定 $Z$ 后, 问题要么变成一维, 要么变成已知分布.
  2. 写**条件分布** (离散: 相除; 连续: 密度比 $f_{X,Y}/f_Y$, 见 `Part03 §1 A1–A2, A14`).
  3. 三件套之一:
     $$P(A)=E\bigl[P(A\mid Z)\bigr],\qquad EY=E\bigl[E[Y\mid Z]\bigr],\qquad \mathrm{Var}(Y)=E\bigl[\mathrm{Var}(Y\mid Z)\bigr]+\mathrm{Var}\bigl(E[Y\mid Z]\bigr).$$
  4. 验算: 条件期望两边再取期望应回到 $EY$; 条件密度对 $y$ 积分应为 1.
- **选条件变量的四问** (按出现频率):

  | 题面特征 | 条件于 | 之后变成 |
  |---|---|---|
  | 参数随机 ($p\sim\mathrm{Unif}$) | 参数 | 熟悉的 $\mathrm{Bin}(n,p)$, 再对 $p$ 积分 |
  | 个数随机 ($N$) | $N$ | 固定项的独立和 |
  | 已知和 / 已知总数 | 该和 | 降一维的条件分布 (常是二项 / 均匀) |
  | 分阶段 / 首步 | 第一阶段结果 | 同型子问题 (接 C4) |

- **模型例**:
  - `Test01` Q4: $Y\sim\mathrm{Unif}(0,1)$, $X\mid Y=y\sim\mathrm{Unif}(0,y)$. 则 $E[X\mid Y]=Y/2$、$\mathrm{Var}(X\mid Y)=Y^2/12$, 故 $EX=1/4$, $\mathrm{Var}(X)=\frac1{36}+\frac1{48}=\frac7{144}$.
  - `PP03` Q3: $X=\sum_{j=1}^{n}\mathbf{1}_{\{X_j<U\}}$, 给定 $U=u$ 后 $X\sim\mathrm{Bin}(n,u)$, 对 $u$ 积分得 $P(X=i)=1/(n+1)$ (所有 $i$ 等概率, 见 B6 的秩对称解释).
- **变体**: `PP02` Q1/Q3、`PP03` Q1/Q2/Q9、`PP04` Q3/Q4、`HW03` Q5、`Quiz2` Q1; archetype 见 `Part03 A1–A9`.
- **易错**:
  - 把 $E[Y\mid X]$ 写成常数 ($E[Y\mid X=x]$ 才是数).
  - 连续情形写 $P(Y\le y\mid X=x)=\frac{P(Y\le y,\,X=x)}{P(X=x)}$ (分母为 0; 必须走密度比或短区间极限, 见 `Part03 A14`).
  - 全方差漏第二项 $\mathrm{Var}(E[Y\mid X])$, 或把两项的顺序写反.
  - 一次计算里对两个变量反复条件化而不写清层次.
- **cross-ref**: `Part03 §2 T5, T9, T11`, `§1 A4–A6, A13`; `Part02 §2 T12` (coupon 的两条也靠条件化).

### C3. 对称性与次序统计量 (symmetry & order statistics)

- **识别信号**:
  - $\min$ / $\max$ / 第 $k$ 小 / "至少一个超过" / "全部小于".
  - i.i.d. 连续变量 ⇒ 次序统计量、秩、无 ties.
  - 随机排列 / 随机顺序 / 均匀先验 ("$p$ 在单纯形上均匀") ⇒ 下标地位相同.
  - 分布关于某点对称 ⇒ 奇函数的期望为 0 (`PP03` Q1 的 $E[X\mid Y]=0$).
- **骨架 (三层, 别混)**:
  1. **位置对称 (次序统计量)**: 用尾部事件把 $\max$/$\min$ 化成交集:
     $$F_{\max}(x)=F(x)^n,\qquad F_{\min}(x)=1-\bigl(1-F(x)\bigr)^n,$$
     求导得 $f_{\max}=nF^{n-1}f$, $f_{\min}=n(1-F)^{n-1}f$.
  2. **标签对称 (随机排列)**: 每个下标 / 每个位置的边际相同 ⇒ "某事件在每个位置的概率相等", 于是"总数 = 位置数 × 单点概率"或"概率 = 1/位置数". 秘书问题、coupon 末张、hat check 都靠这一步.
  3. **秩对称 (连续 i.i.d.)**: $n$ 个 i.i.d. 连续变量的秩是 $\{1,\ldots,n\}$ 上的均匀排列. 于是"$X_j<U$ 的个数" = "$U$ 的秩减 1", 直接均匀分布在 $\{0,\ldots,n\}$.
- **模型例**:
  - `PP01` Q1 (两参数版): $U_1,U_2$ i.i.d. $\mathrm{Unif}(0,1)$, $X=\min$, $Y=\max$. $F_X(t)=1-(1-t)^2$; $(X,Y)$ 的联合密度在 $0<s<t<1$ 上是 $2$ (二对一映射, 两个原像, 见 C6).
  - `PP03` Q3: 不用算 Beta 积分, 一句话 —— $(U,X_1,\ldots,X_n)$ 是 $n+1$ 个 i.i.d. 连续变量, $U$ 的秩在 $\{1,\ldots,n+1\}$ 上均匀, 而 $X=$ 秩 $-1$, 故 $X$ 在 $\{0,\ldots,n\}$ 上均匀.
- **变体**: `HW02` Q3 ($F_{\max}=F^n$); `Tut05` Q2; `Tut08` Q3 (coupon 末张对称); `Part03 §2 T18` (秘书问题: 条件于最佳位置, 再用"前 $i-1$ 个中最优者位置均匀").
- **易错**:
  - 直接把密度相乘 (错; 用的是 CDF 或联合密度).
  - 非 i.i.d. 时仍写 $F^n$ (应为 $\prod_iF_i$).
  - 把"对称"当成"独立": 次序统计量之间强相关, 只是**边际**可用对称性.
  - 连续性的前提: 有原子 (离散 / 有 ties) 时"秩均匀"失效.
- **cross-ref**: `Part02 §1 A3, A16`; `Part03 §2 T18`、`A13`; `PP01 Q1` 全文.

### C4. 递推与首步分析 (recursion & first-step analysis)

- **识别信号**: "从 $i$ 出发…"; 首次命中 / 首次出现 / 期望等待 / 期望持续时间; "失败后回到原点"; 模式 (pattern) 等待.
- **四个模板** (先认模板, 再列方程):

  | 模板 | 状态怎么设 | 方程形态 | 代表 |
  |---|---|---|---|
  | 前缀状态机 | "已匹配目标的多长前缀" | 线性方程组 (无常数项) | `PP01` Q4, `Tut07` Q4 |
  | 差分方程 | 位置 $i$ (整数) | $h_i=ph_{i+1}+qh_{i-1}$ | `PP02` Q4(b), `PP03` Q7, `HW05` Q5 |
  | 自指 / 积分方程 | 连续位置 $x$ | $f(x)=1+\int_x^1f(y)dy$ ⇒ 微分方程 + 边值 | `Tut08` Q2 |
  | 带奖励的期望 | 状态 + "每访问一次 +1" | $u_i=\mathbf{1}_{\{i=\text{目标}\}}+\sum_jp_{ij}u_j$ | `PP04` Q7(b)(iii), `PP02` Q4(b)(i) |

- **统一骨架**:
  1. 设 $h(i)=$ 所求量 (概率 / 期望步数 / 期望次数), 写清边界 ($h=1$ 或 $0$ 于吸收 / 目标态).
  2. 对**第一步**用全概率 / 全期望: $h(i)=c+\sum_jp_{ij}h(j)$, 其中 $c=1$ 仅当在数"步数 / 次数".
  3. 解方程 (线性组 / 特征根 / 生成函数), 用边界定常数.
  4. 校验: 极端参数 (如 $p=1/2$ 的退化)、$h\in[0,1]$、单调性.
- **模型例** (`PP03` Q7): 平移不变 ⇒ "从 $i$ 首次到 $i-1$"的概率与 $i$ 无关, 记 $\beta_1$; 强马氏性 ⇒ $\beta_2=\beta_1^2$; 首步 ⇒ $\beta_1=(1-p)+p\beta_1^2$. 二次方程两根 $1$ 与 $(1-p)/p$; $p<1/2$ 时后者 $>1$, 只能取 $\beta_1=1$.
- **变体**: `PP01` Q4 (含尾概率递推 $P(T>15)$ 与"带奖励"的 $h,t,h,h$ 计数); `PP02` Q4(b) (有限状态直接用 $(I-Q)^{-1}$); `Part04 §2 T14–T18`.
- **易错**:
  - 期望方程漏掉常数 $1$ (概率方程不加, 时间 / 次数方程必须加).
  - 只写递推不写边界 ⇒ 无穷多解 (差一个齐次解).
  - 二次 / 高次方程取了大根 (正漂移时小根才对).
  - 平移型题目 (赢 $n$ 或输 $m$) 把两个数放反.
  - 用强马氏性时没说明"之后是独立的新副本".
- **cross-ref**: `Part04 §1 A7, A10–A11`; `Part03 §1 A10` (自指方程).

### C5. 生成函数: MGF 与 PGF (generating functions)

- **识别信号**: "和的分布"; "证明某变量服从某分布"; "复合和 / 随机和"; 分支过程的灭绝概率; 返回时间; 求高阶矩或阶乘矩.
- **两套工具的分工**:

  | 用途 | MGF $M_X(t)=E[e^{tX}]$ | PGF $G_X(s)=E[s^X]$ |
  |---|---|---|
  | 定义域 | 含 $0$ 的开区间 (可无穷) | $\lvert s\rvert\le1$ |
  | 独立和 | $M_{X+Y}=M_XM_Y$ | $G_{X+Y}=G_XG_Y$ |
  | 求矩 | $M^{(k)}(0)=E[X^k]$ | $G'(1^-)=EX$, $G''(1^-)=E[X(X-1)]$ |
  | 唯一性 | 需要开区间上有限 (否则只到特征函数) | 在 $[0,1]$ 上有限即可 |
  | 复合和 | 不直接 | $G_{S_N}(s)=G_N\bigl(G_Y(s)\bigr)$ |
  | 迭代 | — | $G_n=G^{\circ n}$, $\eta_{n+1}=G(\eta_n)$ |
  | 适用对象 | 连续 / 正态 / Gamma / 指数 | 非负整数 / 分支 / 返回时间 |

- **骨架**:
  1. 写 $M$ 或 $G$ (离散时直接从 PMF 逐点写, 见 `PP04` Q1(c)).
  2. 用可加性把独立和并成乘积 / 复合.
  3. 整理成已知分布的闭式, 引用**唯一性**断言分布.
  4. 需要矩就求导 (PGF 取 $s\to1^-$).
- **模型例**:
  - MGF 识别: $\mathrm{Poisson}(\lambda_1)+\mathrm{Poisson}(\lambda_2)$ 的 MGF 是 $\exp\{(\lambda_1+\lambda_2)(e^t-1)\}$ ⇒ $\mathrm{Poisson}(\lambda_1+\lambda_2)$ (`Ex 2.7.6`).
  - PGF 复合: $S=\sum_{i=1}^{N}Y_i$ 时 $G_S=G_N\circ G_Y$ ⇒ 由此一次得到 $ES=EN\cdot EY$ (`Part04 §1 D15`).
- **变体**: `Tut06` Q3 (Gamma 可加); `HW03` Q1 (两个几何之和为负二项); `HW05` Q7 (三种后代分布的灭绝概率); `Test02` Q2 (复合 Poisson); `Part04 §2 T28` (返回 GF).
- **易错**:
  - 忘写 / 写错存在域 ($\mathrm{Exp}(\lambda)$ 只在 $t<\lambda$; 柯西没有 MGF).
  - 对**不独立**的变量用 $M_{X+Y}=M_XM_Y$.
  - 复合和写反成 $G_Y(G_N(s))$.
  - PGF 求导直接代 $s=1$ 而不取左极限 (可能发散).
  - MGF 只在单点相等就断言同分布 (唯一性要求含 $0$ 的开区间).
- **cross-ref**: `Part02 §2 T17–T19`、`§1 A11`; `Part04 §2 T22–T26`、`§1 A9–A10`.

### C6. 变换: CDF 法 / 单调公式 / Jacobian (transformations)

- **识别信号**: "find the density / distribution of $g(X)$"; "joint density of $(g,h)(X,Y)$"; 出现平方、绝对值、比值、乘积、min/max.
- **选择树** (30 秒内定路线):

  ```
  g 严格单调?  ── 是 ── 一维单调公式 (乘 |(g^{-1})'|)
      │
      └─ 否 ── 非一一 (平方/绝对值/min/max) ── CDF 法 / 原像法 (把事件化回 x 的集合)
  (X,Y) 二维一一? ── 是 ── 反解 + |J_T| (或用逆 Jacobian, 两者互为倒数)
      │
      └─ 只需 E[g(X)]? ── 是 ── LOTUS, 不求分布
  ```
- **骨架**:
  1. 写 $F_Y(y)=P(g(X)\le y)$ 或 $F_{U,V}(u,v)=P((U,V)\in(-\infty,u]\times(-\infty,v])$.
  2. 把事件**翻译回** $x$ / $(x,y)$ 的集合 (这一步是唯一要动脑的; 画图或写不等式).
  3. 积分 / 求和; 求导得密度.
  4. **重写支撑**, 并用"总面积 × 密度常数 = 1"核对.
- **模型例**:
  - 非一一: `PP01` Q1(h) 的 $(\min,\max)$ 是二对一映射, 每个 $(s,t)$ ($s<t$) 有两个原像 $(s,t),(t,s)$, 故联合密度 $=2!\cdot 1 = 2$ (`Part03 §1 A2, A12` 支撑翻译).
  - 二维: `PP04` Q2(c) 的 $(U,V)=(XY,\,X/Y)$, 正向 Jacobian $\lvert J_T\rvert=\lvert\det\partial(u,v)/\partial(x,y)\rvert=2x/y$, 故 $f_{U,V}=f_{X,Y}\cdot y/(2x)$; 与逆 Jacobian 的 $\frac12$ 型核对 (`Part03 §1 A12`).
- **变体**: `PP02` Q2(b) (仿射 $aX+b$, 注意 $\lvert a\rvert$ 与 $a=0$ 退化); `HW04` Q1 ($U=XY$, $V=X/Y$, 支撑 $0<u<\min(v,1/v)$); `Ex 3.5.1` ($X^2$); `Ex 3.5.6` (正方形 → 菱形).
- **易错**:
  - 单调公式漏绝对值 ⇒ 减函数时密度为负.
  - 二维用了正向行列式却没取倒数 (差一个常数因子); 或正逆混用 (差平方).
  - 支撑没翻译 / 翻译错 (把菱形当矩形; 忘 $u,v$ 的符号).
  - 对非单调 $g$ 硬套一维公式.
  - 只需期望却花 15 分钟求密度 (该走 LOTUS).
- **cross-ref**: `Part03 §2 T14–T17`、`§1 A1–A2, A11–A12, A14`; `Part02 §1 A3` (CDF 法); `Part02 §2 T6` (正态仿射).

### C7. 不等式与极限定理 (inequalities & limit theorems)

- **识别信号**: "show that $P(\cdot)\le$ / $\ge$"; "how many trials are needed"; "approximate"; "upper bound"; 出现"至少 / 不超过"但分布不想算.
- **火力分级** (手上有什么, 就用什么):

  | 已知 | 工具 | 结论形态 | 出处 |
  |---|---|---|---|
  | 只知 $EX$ (且 $X\ge0$) | Markov | $P(X\ge a)\le EX/a$ | `Part02 §2 T20` |
  | 知 $EX,\mathrm{Var}$ | Chebyshev | $P(\lvert X-\mu\rvert\ge a)\le\sigma^2/a^2$; 取 $a=k\sigma$ 得 $1/k^2$ | `§2 T21` |
  | 知高阶矩 / 有乘积结构 | Markov 于 $g(X)$; 逐因子放缩 $1-x\le e^{-x}$ | 指数型上界 (常比 Chebyshev 紧得多) | `§1 A12–A13` |
  | 要数值 / 分布形状 | CLT | $\frac{\sum X_i-n\mu}{\sigma\sqrt n}\approx N(0,1)$ | `§2 T23` |
  | 要"平均收敛"的证明 | WLLN (Chebyshev 引擎) | $\bar X_n\xrightarrow{P}\mu$ | `§2 T22` |
- **区间概率下界的唯一正确姿势** (常考, 也最易错): 要 $P(a<Y<b)$ 的下界, 必须取
  $$c=\frac{a+b}{2}\ (\text{中点}),\qquad r=\frac{b-a}{2}\ (\text{半宽}),\qquad P(a<Y<b)=1-P\bigl((Y-c)^2\ge r^2\bigr)\ge1-\frac{E[(Y-c)^2]}{r^2},$$
  其中 $E[(Y-c)^2]=\mathrm{Var}(Y)+(EY-c)^2$. 只有"中点 + 半宽"时, $\{(Y-c)^2\ge r^2\}$ 才**恰好**是区间外的补集 (`PP02` Q2(c): $1-\frac{4.25}{2.7^2}=\frac{304}{729}\approx0.417$).
- **模型例 (同一问题, 三种精度)**: `PP01` Q2 的 $P(X=0)$.
  - Chebyshev (阈取 $\mu$): $\le\frac{364}{435}\approx0.837$ —— 合法但极松.
  - 乘积展开 + $1-x\le e^{-x}$: $\le e^{-435/365}\approx0.304$ —— 只高 3%.
  - 真值 $\prod_{k=0}^{29}(1-k/365)\approx0.294$.
  这说明"界"题拿分靠**方法对**, 不靠数值漂亮; 但同一题若给了 Hint ($1-x\le e^{-x}$), 必须用 Hint.
- **变体**: `Test01(sol)` Q2 (10 个 $\mathrm{Unif}$ 之和用 CLT: $1-\Phi(2.19)\approx0.0143$); `Part02 A12–A13`.
- **易错**:
  - 区间下界选错中心 (用 $\mu$ 而不是中点 ⇒ 事件不包含补集, 界"证错方向").
  - Markov 用在**有负值**的变量上; 或把 $a^2$ 写成 $a$.
  - CLT 标准化分母写成 $\sigma n$; 忘中心化.
  - 把 Chebyshev 的界当精确值, 或反过来要求"界必须接近真值".
  - CLT 用于远离中心的尾概率 (精度差, 应改用指数型界或精确计算).
- **cross-ref**: `Part02 §2 T20–T23`、`§1 A12–A13`; `P6–P8` (证明 archetypes).

### C8. 耦合与平稳性 (coupling & stationarity)

- **识别信号**: "long-run proportion of time"; "limiting distribution"; "stationary distribution"; "是否对一切 $n$ 成立"; "explain why the stationary distribution is unique **without** computing it".
- **平稳分布的四条用法** (按考场频率排序):
  1. **解固定点**: $\pi P=\pi$, $\sum_j\pi_j=1$ —— 解前 $m-1$ 个分量方程 + 归一化 (`Part04 §1 A5`).
  2. **验证而非求解**: 猜一个 $\pi$, 用**细致平衡** $\pi_ip_{ij}=\pi_jp_{ji}$ 一行验完, 比解方程组快得多 (Ehrenfest 的 $\pi_i\propto\binom mi$、图上游走的 $\pi_i\propto d_i$ 都是这样).
  3. **对一切 $n$ 成立**: 若 $X_0\sim\pi$, 则 $X_n\sim\pi$ 对每个 $n$ 都成立 (不需非周期). 反之, 极限存在才推出平稳.
  4. **长期比例**: 即使 $P^n$ 不收敛 (周期链), 遍历平均 / 时间比例仍收敛到 $\pi$ (`Thm 4.6.11`).
- **Kac 型事实** (课程级): 不可约正常返时
  $$\pi_j=\frac{1}{E_j[T_j^+]},$$
  即"长期待在 $j$ 的时间比例 = 平均返回时间的倒数". 用法: 已知 $\pi$ 求平均返回时间, 或反过来.
- **耦合的两个用途**:
  - **证收敛** (骨架, `Part04 §2 T11` 的证明): 有限 + 不可约 + 非周期 ⇒ 存在 $N_0$ 使 $P^{N_0}$ 全正 ⇒ 每 $N_0$ 步以 $\delta>0$ 相遇 ⇒ $\lvert p_{ij}^{(n)}-\pi_j\rvert\le2P(\tau_c>n)\to0$. 考试只要求会陈述这条主线.
  - **证不变分布** (构造性): Ehrenfest 链 —— 让 $d$ 个球各自独立地以概率 $1/2$ 在第一个 urn, 每步翻转被选中球的指示变量, 翻转后仍是 i.i.d. $\mathrm{Bernoulli}(1/2)$, 故 $X_n\sim\mathrm{Bin}(d,1/2)$ 对**一切** $n$ 成立 (`Tut10` Q3, 题集04).
- **模型例**: `PP04` Q7 —— (a)(ii) 只要"有限 + 不可约 ⇒ 正常返 ⇒ 平稳存在唯一", **不要求非周期**; (a)(iii) 无向图简单随机游走 $\pi_i=d_i/\sum_jd_j$, 用 $\pi_ip_{ij}=\frac{d_i}{12}\cdot\frac1{d_i}=\frac1{12}$ 一行验证.
- **变体**: `PP02` Q5(b) (Ehrenfest, 细致平衡 + 周期 2); `PP02` Q6(c) (遍历平均: 长期好消息比例 $=\sum_j\pi_jr(j)$); `PP03` Q4(b) (图上访问者, $\pi_i\propto N_i^2$); `HW05` Q4 (双随机 ⇒ 均匀).
- **易错**:
  - "有平稳分布 ⇒ $P^n$ 收敛" (交替链反例; 还需非周期).
  - "有限不可约 ⇒ 收敛" (只保证常返 + 正常返).
  - "双随机 ⇒ 均匀" 忘了**不可约**; 且这只说明均匀是平稳, 不说明极限存在.
  - 把 $\pi_j$ 与 $\lim_np_{ij}^{(n)}$ 混为一谈; 把平均返回 $E_jT_j^+$ 与期望首达 $E_iT_j$ 混为一谈.
  - 只写答案不验证 (10 分题要写 $\pi P=\pi$ 或细致平衡 + 归一化).
- **cross-ref**: `Part04 §2 T11–T13`、`§1 A5`; `Part04 §2 T16, T18` (基本矩阵, 见 B19).

### C9. 常用代数技巧 (algebraic tricks)

> 这一簇不产生新概率思想, 但 final 里"式子差一个因子"的失分几乎全在这里. 每条只写"公式 + 用在哪 + 坑".

#### C9.1 望远镜 (telescoping)

- 基本式: $\sum_{k=a}^{b}(f_k-f_{k+1})=f_a-f_{b+1}$.
- 二项版: $\sum_{k=r}^{n}\bigl[\binom nk-\binom n{k+1}\bigr]=\binom nr$, 约定 $\binom n{n+1}=0$.
- 用在哪: `PP02` Q4(a)(iii) —— 反射原理给的条件概率 $\frac{2(m+1)}{n+m+2}$ 乘上 $\binom nk$ 后正好是 $\binom nk-\binom n{k+1}$, 求和后只剩首项, 得 $\binom n{\lceil n/2\rceil}/2^n$.
- 坑: 指标范围 (下端从 $k=r$ 还是 $r+1$); 末项 $\binom n{n+1}=0$ 要说明; 交错和要注意 $(-1)^k$ 与 $-1$ 的配对.

#### C9.2 几何级数与负二项级数 (geometric & negative-binomial series)

- $\sum_{k\ge0}q^k=\frac1{1-q}$; $\sum_{k\ge1}kq^{k-1}=\frac1{(1-q)^2}$; $\sum_{k\ge1}k(k-1)q^{k-2}=\frac2{(1-q)^3}$.
- $\sum_{k\ge r}\binom{k-1}{r-1}x^{k-r}=(1-x)^{-r}$ (负二项归一 / 卷积).
- 用在哪: 几何分布的 $EX=1/p$ 与方差; 负二项归一; 分支过程 PGF 求 $\mu=G'(1^-)$; 一维游走返回 GF $P_0(s)=1/\sqrt{1-4pqs^2}$ 的展开.
- 坑: 起点 ($k\ge0$ 还是 $k\ge1$; 几何从 $1$ 起, 若按"失败次数"约定均值差 $1$); 求导后别忘乘回 $q$; 收敛要求 $\lvert q\rvert<1$.

#### C9.3 二项恒等式 (binomial identities)

- 吸收: $k\binom nk=n\binom{n-1}{k-1}$; 对称: $\binom nk=\binom n{n-k}$.
- Vandermonde: $\sum_k\binom ak\binom b{n-k}=\binom{a+b}n$ (二项 + 二项 = 二项的卷积证明).
- 行和: $\sum_k\binom nk=2^n$; 交错和 $\sum_k(-1)^k\binom nk=0$ ($n\ge1$).
- Ehrenfest 型: $\binom mi(m-i)=\binom m{i+1}(i+1)=\frac{m!}{i!\,(m-i-1)!}$ —— 这是"二项不变分布"的细致平衡能一行成立的原因.
- 用在哪: `HW03` Q1 (两个几何之和 → 负二项, 靠 $\sum\binom{k-1}{1}\cdots$); `PP02` Q5(b) (细致平衡); `Ex 2.5.9` (coupon 期望).
- 坑: 边界 $k=0$ 与 $k=n$ 单独看; $\binom nk$ 与 $\frac{n!}{(n-k)!}$ (排列) 混用; 把"指定的 $k$ 个"当成"某 $k$ 个".

#### C9.4 尾和公式与分部积分 (tail sum & integration by parts)

- 非负整数: $EX=\sum_{n\ge0}P(X>n)$.
- 非负连续: $EX=\int_0^\infty P(X>t)\,dt=\int_0^\infty\bigl(1-F(t)\bigr)dt$; 更一般 $E[X^k]=\int_0^\infty kt^{k-1}P(X>t)\,dt$.
- 分部积分版: $\int_0^\infty xf(x)dx=\bigl[-x(1-F(x))\bigr]_0^\infty+\int_0^\infty(1-F(x))dx$ (边界项需 $xP(X>x)\to0$).
- 用在哪: `Tut08` Q2 (首次下降的尾和); Gamma / 指数的高阶矩; 非负整数变量的期望 (比求和更快).
- 坑: 只对非负变量成立; 边界项不是自动为零 (要 $EX<\infty$); 离散与连续的"$>$ 与 $\ge$"差一项.

#### C9.5 高斯积分族与配方 (Gaussian integrals & completing the square)

- 基本: $\int_{-\infty}^{\infty}e^{-x^2/2}dx=\sqrt{2\pi}$; $\int e^{-x^2}dx=\sqrt\pi$.
- 一般 (伸缩 / 平移 / 线性项):
  $$\int_{-\infty}^{\infty}e^{-ax^2+bx+c}dx=\sqrt{\frac\pi a}\;e^{\,c+b^2/(4a)},\qquad a>0 .$$
- 配方: $u^2-2\rho uv+v^2=(u-\rho v)^2+(1-\rho^2)v^2$ (对 $u$ 配) 或 $=(v-\rho u)^2+(1-\rho^2)u^2$ (对 $v$ 配).
- 用在哪: 正态密度归一 (`Prop 2.3.8`); 卷积证独立正态之和 (`Thm 2.6.8`); 二元正态条件律 (`Prop 3.3.4` / `Part03 §1 D7`); 一切"$\exp(\text{二次型})$"的积分.
- 坑: $a>0$; 配方漏 $(1-\rho^2)$ 或把 $\rho$ 与 $\rho^2$ 混; 忘把 $u,v$ 还原成 $x,y$; 忘乘 $1/(\sqrt{2\pi}\sigma)$ 的常数.
- 核对: 结果对 $\rho=0$ 应退化为两个标准正态之积.

#### C9.6 指数放缩与 Stirling (exponential bounds & Stirling)

- $1-x\le e^{-x}$ ($x\ge0$); $1+x\le e^{x}$.
- $n!\sim\sqrt{2\pi n}\,(n/e)^n$; $\binom{2n}{n}\sim\frac{4^n}{\sqrt{\pi n}}$.
- 用在哪: `PP01` Q2(f) 的 $P(\text{全不同})\le e^{-EX}$; `Part04 §2 T7` 的一维游走 $p_{00}^{(2n)}\sim\frac{(4pq)^n}{\sqrt{\pi n}}$ (再由 $4pq\le1$ 判常返).
- 坑: 只有**上界**方向 (想要下界要用 $1-x\ge e^{-2x}$ 之类, 且需 $x$ 小); Stirling 只给阶, 判常返时"阶 + $p$-级数"就够, 不必求常数.

#### C9.7 Beta / Dirichlet 积分 `[拓展]`

- 整数版: $\int_0^1u^i(1-u)^{n-i}du=\frac{i!\,(n-i)!}{(n+1)!}$; 一般 $B(a,b)=\frac{\Gamma(a)\Gamma(b)}{\Gamma(a+b)}$.
- 用在哪: `PP03` Q3 (得 $P(X=i)=\binom ni\frac{i!(n-i)!}{(n+1)!}=\frac1{n+1}$); `PP02` Q3(b) ($\int_0^1p^k(1-p)^{n-k}dp$ 后认出 beta-binomial).
- 坑: 指数是 $i$ 与 $n-i$ 时, 分母是 $(n+1)!$ 而不是 $n!$; 别把 $\Gamma$ 的参数与幂次搞混.
- 更快的替代: 秩对称 (C3) 一句话给出同一答案 —— 考场上先想对称, 再用积分兜底.

---

### C10. Ch1–Ch4 应试策略 (exam strategy)

#### C10.1 四份卷子的结构事实

| 卷 | 题数 | 范围内分值 | 范围外 | 长题形态 |
|---|---|---|---|---|
| PP01 2019-12-09 | 5 | 100 | 0 | Q1 联合密度 28 分; Q4 模式等待 24 分 |
| PP02 2021-12-09 | 8 | 75 | Q7 15 + Q8 10 (Ch5) | Q1 联合密度 15; Q4 Ballot + 破产 15; Q6 链 + 观测 15 |
| PP03 2022-12-15 | 9 | 68 | Q5 10 + Q6 10 + Q8 12 (Ch5) | Q7 随机游走 16; Q9 HMM 12 |
| PP04 2023-12-11 | 7 | 72 | Q5 12 + Q6 16 (Ch5) | Q7 图上游走 30 |

**两条结构性结论**:

1. 后三份卷都有 25–32 分的 Ch5 题, **先划掉再开始做**, 于是实际可用时间对 68–75 分而言非常宽松 (约 2 min/分). 不要在 Ch5 题上花 1 分钟读题.
2. 每卷都有一道"联合密度 → 边缘 → 条件 → 条件期望"型标准题 (四份卷依次为 `PP01` Q1 的 min/max 版、`PP02` Q1、`PP03` Q1、`PP04` Q3, 10–28 分), 这是**必须全拿**的题; 也至少有一道 16–30 分的链 / 递推题, 这是**拉开差距**的题.

#### C10.2 时间盒 (以 150 min 为例)

| 题型 | 建议用时 | 依据 |
|---|---|---|
| 定义 / 默写型小问 (写 pdf、写 MGF、判断独立) | 2–4 min | `PP02` Q2(a)、`PP04` Q1 |
| 单问小计算 (一个概率 / 一个边缘) | 5–8 min | `PP01` Q1(a)–(c) |
| 联合密度三连 (边缘 + 条件密度 + 条件期望) | 15–18 min | `PP02` Q1, `PP03` Q1 |
| 一维 / 二维变换 | 8–15 min | `PP02` Q2(b), `PP04` Q2(c) |
| 首步方程 / 模式等待 | 10–15 min | `PP03` Q7, `PP01` Q4 |
| 平稳分布 + 长期比例 | 12–15 min | `PP02` Q5, `PP04` Q7(a) |
| 30 分大题 (图上链 / 多小问递推) | 35–40 min | `PP04` Q7 |
| **检查** | 12–15 min | 见 C10.4 |

#### C10.3 答题模板 (按问法)

- **求分布**: 先写 support, 再写 CDF 或密度, 最后写"$=0$ 其他"; 收尾验 $\int f=1$ / $\sum p=1$.
- **求期望 / 方差**: 先写"用线性性 / 用全期望"一句话; 方差写出 $\mathrm{Var}=E[X^2]-(EX)^2$ 或全方差两项; 收尾做量纲 / 极端参数检查.
- **条件题**: 明写"given $X=x$"与条件分布的支撑; 条件密度写成比值; 最后用全期望回代一行.
- **Markov 题**: 先写状态集与行列约定 (行 = 从, 列 = 到), 再写 $P$ 并检查行和; 平稳题写出 $\pi P=\pi$ 与 $\sum\pi=1$ 两条; 首步题写出边界.
- **证明题**: 第一句写"假设…"; 中间每步一行等式并注明依据 (定义 / 定理名); 最后写 "Therefore …".

#### C10.4 卡住时的 5 个 fallback (按顺序试)

1. **降维**: 能不能条件于某个变量, 把二维变一维 (C2)?
2. **换表示**: 目标量能不能写成指示变量之和 (C1), 或"$1-$ 补事件"?
3. **验算反推**: 平稳分布可以回代验证; 分布可以验归一; 概率可以验 $[0,1]$ 与极端参数.
4. **两种方法互验**: 首步 vs 基本矩阵; MGF vs 卷积; 全方差 vs 直接二阶矩. 两条路给出同一答案才敢写.
5. **写建模拿分**: 即使算不完, 把"设 $h_i$ = …; 首步得 $h_i=\cdots$; 边界 $h_0=0,h_N=1$"写清, 通常已有过半的步骤分.

#### C10.5 交卷前 5 分钟检查表

- [ ] 每个密度 / PMF 的 support 写了吗; 归一了吗.
- [ ] 条件概率的分母是否明确 ($P(B)>0$); 有没有把 $P(A\mid B)$ 与 $P(B\mid A)$ 写反.
- [ ] 方差题有没有漏协方差项; 独立性假设写了吗.
- [ ] 变换题有没有漏 $\lvert a\rvert$ / Jacobian 的倒数.
- [ ] Markov: $P$ 行和为 1; $\sum\pi=1$; 是否混淆"平稳"与"极限".
- [ ] 不等式题: 方向对不对; 中心 / 半宽选对了吗.
- [ ] 有没有把 Ch5 的题当真做了 (白花时间).

---

## 3. 二级结论 (B1–B23)

> 使用说明: 每条给「什么时候用 / 结论 / 推导思路 / 来源 / 陷阱」. 推导只给 2–4 行骨架, 完整证明回 cross-ref 的章节. 标 `[拓展]` 的是讲义未单列的结论, 但多数在 Tut / HW / PP 里出现过, **建议会**.

### 3.0 速查表

| 编号 | 名称 | 一句话结论 | 章 |
|---|---|---|---|
| B1 | Poisson 三件套 | 可加; 条件于和 → 二项; 二项极限 | Ch2/Ch3 |
| B2 | Gamma 可加 | 同 rate 相加, 形状参数相加 | Ch2 |
| B3 | 正态可加与线性组合 | 独立正态的线性组合仍正态 | Ch2 |
| B4 | Bernoulli / 几何之和 | 二项 = 伯努利和; 负二项 = 几何和 | Ch2 |
| B5 | min / max 的 CDF | $F^n$ 与 $1-(1-F)^n$ | Ch2 |
| B6 | 次序统计量与秩对称 | $EU_{(k)}=k/(n+1)$; 秩均匀 | Ch2/Ch3 |
| B7 | coupon collector 双结论 | $N(1-(1-\frac1N)^n)$; $NH_N$ | Ch2 |
| B8 | 生日 / 占据的乘积与指数界 | $\prod(1-\frac kN)\le e^{-n(n-1)/(2N)}$ | Ch1/Ch2 |
| B9 | 随机和的矩 | $EN\,EY$; $EN\,\mathrm{Var}Y+\mathrm{Var}N(EY)^2$ | Ch3 |
| B10 | 条件期望四条恒等式 | 提出 / 塔 / 正交 / $E[X\mid X]=X$ | Ch3 |
| B11 | 二元正态条件律 | 条件仍正态, 方差 $\sigma_X^2(1-\rho^2)$ | Ch3 |
| B12 | 无记忆性 | 几何 / 指数 | Ch2 |
| B13 | Poisson 恒等式 | $E[Ng(N)]=\lambda E[g(N+1)]$ | Ch2/Ch3 |
| B14 | 变换四公式 | 单调 / 原像 / Jacobian / 前推 | Ch3 |
| B15 | 平稳 / 极限 / Kac | $\pi P=\pi$; $\pi_j=1/E_jT_j^+$ | Ch4 |
| B16 | 细致平衡 | $\pi_ip_{ij}=\pi_jp_{ji}$ ⇒ 平稳 | Ch4 |
| B17 | 图上随机游走 | $\pi_i\propto d_i$ (或加权度) | Ch4 |
| B18 | 赌徒破产 | $u_i$ 与 $m_i$ 的闭式 | Ch4 |
| B19 | 基本矩阵 | $(I-Q)^{-1}$: 占用时间 / 命中概率 | Ch4 |
| B20 | 分支过程灭绝 | 最小不动点; $\mu\le1$ ⇒ 灭绝 | Ch4 |
| B21 | 首返 GF 与一维游走 | $F_0=1-\sqrt{1-4pqs^2}$; $f_{00}=1-\lvert p-q\rvert$ | Ch4 |
| B22 | 反射原理 / Ballot | 非负概率 $=\binom n{\lceil n/2\rceil}/2^n$ | Ch1/Ch2 |
| B23 | 模式等待的 border 公式 `[拓展]` | $ET_w=\sum_{b}\frac1{P(b)}$ | Ch4 |

---

### 3.1 分布族与和的分布 (Ch2)

#### B1. Poisson 三件套 (Poisson additivity, conditional binomial, Poisson limit)

- **什么时候用**: 题目出现"独立 Poisson 之和"; "已知总数 $=$ 某值, 求其中一个的分布"; "每次成功概率很小、次数很多".
- **结论**:
  1. $X\sim\mathrm{Poisson}(\lambda_1)$, $Y\sim\mathrm{Poisson}(\lambda_2)$ 独立 ⇒ $X+Y\sim\mathrm{Poisson}(\lambda_1+\lambda_2)$.
  2. $X\mid (X+Y=n)\sim\mathrm{Bin}\bigl(n,\frac{\lambda_1}{\lambda_1+\lambda_2}\bigr)$.
  3. $\mathrm{Bin}(n,\lambda/n)\to\mathrm{Poisson}(\lambda)$ (依分布, `Prop 2.2.7`).
- **推导思路**:
  1. MGF 相乘: $e^{\lambda_1(e^t-1)}e^{\lambda_2(e^t-1)}=e^{(\lambda_1+\lambda_2)(e^t-1)}$, 由唯一性认出 Poisson.
  2. 直接相除: $\frac{P(X=k)P(Y=n-k)}{P(X+Y=n)}=\binom nk\Bigl(\frac{\lambda_1}{\lambda_1+\lambda_2}\Bigr)^k\Bigl(\frac{\lambda_2}{\lambda_1+\lambda_2}\Bigr)^{n-k}$.
  3. 取 $p=\lambda/n$: $\binom nk p^k(1-p)^{n-k}=\frac{n(n-1)\cdots(n-k+1)}{n^k}\cdot\frac{\lambda^k}{k!}\Bigl(1-\frac\lambda n\Bigr)^{n-k}\to\frac{\lambda^k}{k!}e^{-\lambda}$.
- **来源 / cross-ref**: `Part02 §2 T2, T17`; `Ex 2.7.6`; `Ex 3.1.3`; `Part03 §2 E1`; `Tut07` Q3.
- **陷阱**:
  - 第 2 条是"条件于**和**", 不是"条件于 $X+Y\ge n$" (后者不二项).
  - 两个 Poisson 必须独立; 不独立时第 1、2 条都不成立.
  - 第 3 条是**依分布收敛**, 不是"$n$ 大时二项就是泊松"; 期望 $np\to\lambda$ 的写法要说清.
  - 求 $P(X=k\mid X+Y=n)$ 时别忘了 $Y=n-k\ge0$ 的支撑.

#### B2. 独立 Gamma 之和 (additivity of Gamma)

- **什么时候用**: "$\alpha_1,\alpha_2$ 个独立指数之和"; "Gamma 的和"; 顺序统计量的分布.
- **结论**: $X\sim\mathrm{Gamma}(\alpha_1,\lambda)$, $Y\sim\mathrm{Gamma}(\alpha_2,\lambda)$ 独立 ⇒ $X+Y\sim\mathrm{Gamma}(\alpha_1+\alpha_2,\lambda)$.
- **推导思路**: $M_{X+Y}=\bigl(\frac{\lambda}{\lambda-t}\bigr)^{\alpha_1+\alpha_2}$ ($t<\lambda$), 由唯一性认出. 也可用卷积 + Beta 积分.
- **来源 / cross-ref**: `Part02 §1 A11`、`Tut06` Q3、`Part02 §2 T17`.
- **陷阱**: **rate 必须相同**; $\mathrm{Gamma}(\alpha_1,\lambda_1)+\mathrm{Gamma}(\alpha_2,\lambda_2)$ 在 $\lambda_1\ne\lambda_2$ 时一般不是 Gamma (仅整数 $\alpha$ 可用卷积勉强算). 注意本课 Gamma 以 $\lambda$ 为 rate (`Def 2.3.6`), 别与 scale 混.

#### B3. 独立正态之和与线性组合 (sums of independent normals)

- **什么时候用**: "正态的线性组合"; "证 $X+Y$ 与 $X-Y$ 独立"; "CLT 收尾".
- **结论**: $X_i\perp\!\!\!\perp$, $X_i\sim N(\mu_i,\sigma_i^2)$ ⇒
  $$\sum_i a_iX_i+b\ \sim\ N\Bigl(\sum_i a_i\mu_i+b,\ \sum_i a_i^2\sigma_i^2\Bigr).$$
- **推导思路**: MGF 乘积 $\prod\exp(a_i\mu_it+\frac12a_i^2\sigma_i^2t^2)$, 合并指数即得; 或用卷积配方.
- **来源 / cross-ref**: `Part02 §2 T16` (`Thm 2.6.8`)、`§1 A11`、`Tut05` Q4、`Part03 §1 D7`.
- **陷阱**:
  - 结论对**独立**正态成立; 只知"各自正态、联合不正态"时, 和可能不正态.
  - $(X,Y)$ 联合正态但不独立时, 和仍正态, 方差要加 $2\mathrm{Cov}(X,Y)$.
  - $a=0$ 时退化 (无密度).
  - 方差不含交叉项的前提是独立 (或至少不相关).

#### B4. Bernoulli / 几何之和 (Bernoulli and geometric sums)

- **什么时候用**: "把二项拆成 $n$ 个伯努利"; "等到第 $r$ 次成功"; 二项 / 负二项的期望方差.
- **结论**:
  $$\sum_{i=1}^{n}\mathrm{Bernoulli}(p)\sim\mathrm{Bin}(n,p),\qquad \sum_{i=1}^{r}\mathrm{Geom}(p)\sim\mathrm{NegBin}(r,p),$$
  (几何从 $1$ 起, 负二项数"总试验次数", 支撑 $\{r,r+1,\ldots\}$).
- **推导思路**: 二项 = 数 $n$ 次里的成功次数; 负二项 = 数第 $r$ 次成功发生时的总试验次数; 两者都可由 MGF / PGF 的乘积验证.
- **来源 / cross-ref**: `Part02 §1 A11`、`HW03` Q1 (两个几何之和的卷积)、`Part04 §2 T23` (PGF 版).
- **陷阱**: 两个"起点"约定 (几何从 $1$ / 从 $0$; 负二项数总次数 / 数失败次数) 混用会差 $r$; 独立是必需的.

#### B5. min / max 的 CDF 与密度 (distribution of the minimum and maximum)

- **什么时候用**: "最大值小于"; "至少有一个超过"; "系统由 $n$ 个部件串联 / 并联".
- **结论** (i.i.d., 共同 CDF $F$, 密度 $f$):
  $$F_{\max}=F^n,\quad f_{\max}=nF^{n-1}f;\qquad F_{\min}=1-(1-F)^n,\quad f_{\min}=n(1-F)^{n-1}f.$$
- **推导思路**: $\{\max\le x\}=\bigcap_i\{X_i\le x\}$、$\{\min>x\}=\bigcap_i\{X_i>x\}$, 独立才可因子化; 再求导.
- **来源 / cross-ref**: `Part02 §1 A3, A16`、`HW02` Q3、`PP01` Q1(d)(e).
- **陷阱**:
  - 不独立时 $F_{\max}\ne F^n$ (要用 $\prod F_i$ 或联合分布).
  - "至少一个 $>$"用 $1-F_{\max}$, 而不是 $1-F_{\min}$; 两者的对偶关系要写清.
  - 直接把密度相乘 (错; 必须走 CDF).
  - $\min$ 的密度是 $n(1-F)^{n-1}f$, 不是 $nF^{n-1}f$.

#### B6. 次序统计量与秩对称 (order statistics & rank symmetry)

- **什么时候用**: 第 $k$ 小 / 均匀次序统计量 / "比 $U$ 小的个数" / 分位数.
- **结论** (i.i.d. 连续, 密度 $f$, CDF $F$):
  1. 联合密度: $f_{(1),\ldots,(n)}(u_1,\ldots,u_n)=n!\prod_{i=1}^{n}f(u_i)$ 于 $u_1<\cdots<u_n$, 其他为 $0$.
  2. $f_{(k)}(u)=\frac{n!}{(k-1)!(n-k)!}F(u)^{k-1}\bigl(1-F(u)\bigr)^{n-k}f(u)$.
  3. 均匀情形 `[拓展]`: $U_{(k)}\sim\mathrm{Beta}(k,n-k+1)$; 由对称性 (或直接积分) 得
     $$E U_{(k)}=\frac{k}{n+1},\qquad E U_{(1)}=\frac1{n+1},\qquad E U_{(n)}=\frac{n}{n+1}.$$
  4. **秩对称**: $n$ 个 i.i.d. 连续变量的秩是 $\{1,\ldots,n\}$ 上的均匀排列; 故"小于 $U$ 的个数"在 $\{0,\ldots,n\}$ 上均匀 (`PP03` Q3 的一行解法).
  5. **同型的均匀混合**: $p\sim\mathrm{Unif}(0,1)$, $X\mid p\sim\mathrm{Bin}(n,p)$ ⇒ $P(X=k)=\frac{1}{n+1}$ 对一切 $k$. 这与第 4 条是同一个 Beta 积分, 只是入口不同 (`PP02` Q3(b) 用的就是这个入口).
- **推导思路**:
  1. 联合密度: $n!$ 个次序排列, 每个在 $u_1<\cdots<u_n$ 上密度为 $\prod f(u_i)$.
  2. 第 $k$ 个: 系数 $\frac{n!}{(k-1)!(n-k)!}$ (定出"哪个是第 $k$ 个", 其余 $n-1$ 个按大小分到左右两侧) × 左 $F^{k-1}$ × 右 $(1-F)^{n-k}$ × 该点密度 $f$.
  3. 均匀时对上式积分得 Beta 密度; 期望 $EU_{(k)}=\frac{k}{n+1}$.
  4. 另一条路 (更快): 令 $D_k=U_{(k)}-U_{(k-1)}$ ($U_{(0)}=0$, $U_{(n+1)}=1$), 则 $n+1$ 个间距可交换且和为 $1$, 故每个 $ED_k=\frac1{n+1}$, 累加得 $EU_{(k)}=\frac{k}{n+1}$.
- **来源 / cross-ref**: `Part02 §1 A3, A16`、`PP01` Q1、`PP02` Q3(b)、`PP03` Q3、`Part03 §1 A5, A13`; Beta 积分版本见 C9.7.
- **陷阱**:
  - 第 2 条的系数是 $\frac{n!}{(k-1)!(n-k)!}$, 不是 $\binom nk$.
  - 次序统计量之间**强相关**, 不能把边际相乘.
  - 秩对称要求连续 (无 ties); 离散时有原子, 结论失效.
  - 本课 Ch5 会用到"条件于 $N(t)=n$ 的到达时刻 = 均匀次序统计量" —— 那是 `[范围外]`, 但 B6 的结论本身在 Ch2/Ch3 可用.

#### B7. coupon collector 的双结论 (coupon collector)

- **什么时候用**: "集齐一套"; "出现了多少种"; "直到覆盖全部".
- **结论** ($N$ 种, 每次独立均匀):
  1. 前 $n$ 次出现的不同种类数: $E X=N\bigl(1-(1-\frac1N)^n\bigr)$.
  2. 集齐全部所需次数 $T$: $ET=N\sum_{j=1}^{N}\frac1j=NH_N\approx N\log N$.
- **推导思路**:
  1. 指示变量 $I_j=\mathbf{1}\{\text{种类 }j\text{ 出现过}\}$, $P(I_j=1)=1-(1-\frac1N)^n$, 用线性性 (C1).
  2. 把 $T$ 拆成"从 $i$ 种到 $i+1$ 种"的几何段 $Y_i\sim\mathrm{Geom}\bigl(\frac{N-i}{N}\bigr)$, $ET=\sum_{i=0}^{N-1}\frac{N}{N-i}$.
- **来源 / cross-ref**: `Part02 §2 T12` (`Ex 2.5.9`, `Ex 2.5.10`)、`§1 A14`、`PP01` Q2(a) 是结论 1 的直接应用.
- **陷阱**:
  - 段概率写成 $\frac iN$ (应为 $\frac{N-i}{N}$).
  - 以为段之间要独立才能用线性性 (不必).
  - 只算最后一段 (期望 $N$) 当作总期望.
  - 结论 1 的 $X$ 与结论 2 的 $T$ 是不同随机变量.

#### B8. 生日 / 占据问题与乘积指数界 (birthday, occupancy, product bound)

- **什么时候用**: "$n$ 次抽取全部不同"; "无碰撞"; "至少一对相同".
- **结论**:
  $$P(\text{全不同})=\prod_{k=0}^{n-1}\Bigl(1-\frac kN\Bigr)\ \le\ \exp\Bigl(-\frac{n(n-1)}{2N}\Bigr).$$
  当 $n\ll\sqrt N$ 时 $\approx\exp(-\frac{n(n-1)}{2N})$.
- **推导思路**: 逐个抽, 第 $k+1$ 个须避开已见的 $k$ 种, 条件概率 $1-k/N$ (链式法则); 再用 $1-x\le e^{-x}$ 逐因子放缩, 指数相加 $\sum_{k=0}^{n-1}k=\frac{n(n-1)}{2}$.
- **来源 / cross-ref**: `Part01 §1 A8` (链式)、`Part02 §1 A6–A7, A14`、`PP01` Q2(f) (本结论的 $N=365,n=30$ 版, 得 $e^{-435/365}$)、`HW02` Q4.
- **陷阱**:
  - $e^{-EX}$ 这个写法**不是**普遍不等式, 只在"乘积结构"下由逐因子放缩得到; 不能对任意 $X$ 写 $P(X=0)\le e^{-EX}$.
  - 因子是 $\prod_{k=0}^{n-1}$, 不是 $\prod_{k=1}^{n}$.
  - Chebyshev 与乘积放缩都可给上界, 但精度差一个量级 (`PP01` Q2: 0.837 vs 0.304); 题目给 Hint 就用 Hint.

### 3.2 条件、随机和与变换 (Ch2–Ch3)

#### B9. 随机和的矩 (moments of a random sum)

- **什么时候用**: $S=\sum_{i=1}^{N}X_i$, $N$ 随机, $\{X_i\}$ i.i.d. 且与 $N$ 独立.
- **结论**:
  $$ES=EN\cdot EX_1,\qquad \mathrm{Var}(S)=EN\cdot\mathrm{Var}(X_1)+\mathrm{Var}(N)\,(EX_1)^2 .$$
- **推导思路**:
  1. $E[S\mid N=n]=nEX_1$ ⇒ 全期望给 $ES$.
  2. $\mathrm{Var}(S\mid N=n)=n\mathrm{Var}(X_1)$ ⇒ 全方差给
     $\mathrm{Var}(S)=E[N\mathrm{Var}X_1]+\mathrm{Var}(NEX_1)=\mathrm{Var}(X_1)EN+(EX_1)^2\mathrm{Var}(N)$.
- **来源 / cross-ref**: `Part03 §2 T6, T10`、`§1 A7`、`Test02` Q2.
- **陷阱**:
  - 漏第二项 $\mathrm{Var}(N)(EX_1)^2$ (最常见的错).
  - 忘了 $N\perp\!\!\!\perp\{X_i\}$; 空和约定 $S_0=0$.
  - 把 $EN$ 与 $E[N^2]$ 混; 求 $P(S=k)$ 时要对 $N$ 全概率, 不能只代期望.

#### B10. 条件期望的四条恒等式 (four identities for conditional expectation)

- **什么时候用**: 证明题"用条件期望性质, 不许积分"; 化简要 $E[g(X)Y]$; 检验条件期望算对没有.
- **结论**:
  1. $E[X\mid X]=X$; $X\perp\!\!\!\perp Y\Rightarrow E[X\mid Y]=EX$ (反之不真).
  2. **提出已知量**: $E[g(Y)X\mid Y]=g(Y)E[X\mid Y]$, 故 $E[g(Y)X]=E\bigl[g(Y)E[X\mid Y]\bigr]$.
  3. **塔性质**: $E\bigl[E[X\mid Y]\bigr]=EX$; 更一般 $E\bigl[E[X\mid\mathcal{G}]\mid\mathcal{H}\bigr]=E[X\mid\mathcal{H}]$ ($\mathcal{H}\subseteq\mathcal{G}$).
  4. **正交性**: $E\bigl[(X-E[X\mid Y])\,g(Y)\bigr]=0$ —— 条件期望是 $L^2$ 投影; 等价刻画: $\psi(Y)=E[X\mid Y]$ 当且仅当对所有 $g$ 有 $E[\psi(Y)g(Y)]=E[Xg(Y)]$.
- **推导思路**: (2) 对 $Y$ 取条件, $g(Y)$ 在条件世界里是常数; (4) 对 $Y$ 取条件得 $g(Y)E[X-E[X\mid Y]\mid Y]=0$.
- **来源 / cross-ref**: `Part03 §2 T2, T7, T8`、`HW03` Q5、`Quiz2` Q1、`PP04` Q3(b) (用它避免积分).
- **陷阱**:
  - 把 $E[g(X)Y]$ 直接写成 $g(X)E[Y]$ (留下随机因子).
  - 提出 $g(X)$ 后忘记"再取期望".
  - 用 $E[XY]=EX\,EY$ 去证独立 (方向错; 那只是不相关).
  - 条件期望是**随机变量** $m(X)$, 不是数.

#### B11. 二元正态的条件律 (conditional law in a bivariate normal)

- **什么时候用**: 二元正态给 $\rho$; 求 $E[X\mid Y=y]$ / $\mathrm{Var}(X\mid Y)$; 证 $\rho=0$ 时独立.
- **结论**: 若 $(X,Y)$ 二元正态, 则
  $$X\mid (Y=y)\ \sim\ N\Bigl(\mu_X+\rho\frac{\sigma_X}{\sigma_Y}(y-\mu_Y),\ \sigma_X^2(1-\rho^2)\Bigr),$$
  条件方差与 $y$ 无关; 且 $X-\bigl(\mu_X+\rho\frac{\sigma_X}{\sigma_Y}(Y-\mu_Y)\bigr)\perp\!\!\!\perp Y$.
- **推导思路**: 把联合密度写成"$Y$ 的边缘 × 条件核"; 对 $u=(x-\mu_X)/\sigma_X$ 配方
  $u^2-2\rho uv+v^2=(u-\rho v)^2+(1-\rho^2)v^2$, 剩下的 $(u-\rho v)^2$ 就是条件密度的核.
- **来源 / cross-ref**: `Part03 §1 D7` (`Prop 3.3.4`)、`§1 A9`、`Quiz2` Q3、`C9.5`.
- **陷阱**:
  - 条件均值是 $y$ 的**线性**函数, 斜率 $\rho\sigma_X/\sigma_Y$ (不是 $\rho$).
  - 条件方差 $\sigma_X^2(1-\rho^2)$ 与 $y$ 无关, 但不等于 $\sigma_X^2-\rho\sigma_X\sigma_Y$.
  - $\rho=0$ + **联合**正态 ⇒ 独立; 缺"联合"二字不成立.
  - 不要把它当成"任何边缘正态都有条件正态" (需要联合正态).

#### B12. 几何与指数的无记忆性 (memorylessness)

- **什么时候用**: "已经等了 $m$ 次 / $m$ 小时, 再等"; "剩余时间与已过去无关"; 几何分解 (coupon、模式等待).
- **结论**:
  $$P(X>m+n\mid X>m)=P(X>n)\quad(\text{几何, 指数}).$$
- **推导思路**: 几何: $P(X>k)=q^k$ ⇒ 比值 $q^{m+n}/q^m=q^n$. 指数: $P(X>t)=e^{-\lambda t}$ ⇒ 同理. 连续情形也可由 $f(x+s)/P(X>s)=f(x)$ 看出.
- **来源 / cross-ref**: `Part02 §1 D7 / D12`、`Tut03` Q4、`Part02 A15`.
- **陷阱**:
  - **只有**几何与指数 (离散 / 连续) 有无记忆性; 均匀、Gamma ($\alpha\ne1$)、负二项都没有.
  - 几何的两种起点约定会影响 $P(X>k)$ 的表达式.
  - 无记忆性给的是"剩余时间同分布", 不是"剩余时间与过去独立"的完整陈述 (后者需要独立增量 / 强马氏性).

#### B13. Poisson 恒等式 (Poisson identity)

- **什么时候用**: 出现 $E[Ng(N)]$ 或 $E[Nf(N)]$ 型 (如 $E[N(N-1)]$、$E[NS_N]$); 复合和的矩.
- **结论**: $N\sim\mathrm{Poisson}(\lambda)$, $g$ 使期望存在 ⇒
  $$E\bigl[N\,g(N)\bigr]=\lambda\,E\bigl[g(N+1)\bigr].$$
- **推导思路**: $E[Ng(N)]=\sum_{n\ge0}ng(n)e^{-\lambda}\lambda^n/n!=\lambda\sum_{n\ge1}g(n)e^{-\lambda}\lambda^{n-1}/(n-1)!$, 令 $m=n-1$ 即 $\lambda E[g(N+1)]$.
- **来源 / cross-ref**: `HW03` Q4、`Part03 §1 A7` 备注、`Part02 §2 T6` (随机和).
- **陷阱**:
  - 右边是 $g(N+1)$ 不是 $g(N)$.
  - 只对 Poisson 成立 (二项 / 负二项有各自的对应式).
  - 用于 $E[N^2]$ 时取 $g(n)=n$ 得 $E[N^2]=\lambda E[N+1]=\lambda(\lambda+1)$.

---

#### B14. 变换四公式 (four transformation formulas)

- **什么时候用**: 任何"求 $g(X)$ / $(g,h)(X,Y)$ 的分布".
- **结论**:
  1. **单调**: $g$ 严格单调可微 ⇒ $f_Y(y)=f_X\bigl(g^{-1}(y)\bigr)\bigl\lvert\frac{d}{dy}g^{-1}(y)\bigr\rvert$, 值域外为 $0$.
  2. **CDF / 原像法**: $F_Y(y)=P\bigl(X\in g^{-1}((-\infty,y])\bigr)$; 非一一时把原像写成区间并.
  3. **二维 Jacobian**: $(U,V)=T(X,Y)$ 一一、偏导连续、$J_T\ne0$ ⇒
     $$f_{U,V}(u,v)=f_{X,Y}(x,y)\Bigl\lvert\det\frac{\partial(x,y)}{\partial(u,v)}\Bigr\rvert=\frac{f_{X,Y}(x,y)}{\lvert J_T(x,y)\rvert}.$$
  4. **前推测度**: $\mu_{g(X)}=\mu_X\circ g^{-1}$, 即 $P(g(X)\in B)=P(X\in g^{-1}(B))$ —— 统一语言, 也是 (2) 的严格化.
- **推导思路**: (1) 从 $F_Y(y)=F_X(g^{-1}(y))$ 求导, 减函数时链式出负号, 取绝对值; (3) 从 $P((U,V)\in A)=\iint_{T^{-1}(A)}f_{X,Y}$ 换元, 雅可比即得.
- **来源 / cross-ref**: `Part03 §2 T14–T17`、`§1 A2, A11–A12`; `Part02 §1 A3`; `PP02` Q2(b).
- **陷阱**: 漏 $\lvert a\rvert$; 正向与逆 Jacobian 混用 (互为倒数); 支撑不翻译; 非一一硬套 (1); $J_T=0$ 的点要单独处理.

### 3.3 Markov 链 (Ch4)

#### B15. 平稳分布、极限与 Kac 公式 (stationarity, limit, Kac)

- **什么时候用**: "long-run proportion"; "limiting distribution"; 求平均返回时间.
- **结论** (链不可约):
  1. 平稳分布存在唯一 $\iff$ 正常返; 有限状态 + 不可约 ⇒ 一定成立.
  2. 再加非周期 ⇒ $\lim_np_{ij}^{(n)}=\pi_j$ (与 $i$ 无关).
  3. 遍历平均: $\frac1N\sum_{n=1}^{N}r(X_n)\to\sum_jr(j)\pi_j$ a.s. (不要求非周期).
  4. **Kac**: 不可约正常返时 $\pi_j=\dfrac{1}{E_j[T_j^+]}$, 其中 $T_j^+=\inf\{n\ge1:X_n=j\}$.
  5. 若 $X_0\sim\pi$, 则 $X_n\sim\pi$ 对**一切** $n$ (不需非周期).
- **推导思路**: (1) 有限 + 不可约 ⇒ 常返 + 正常返 (`Thm 4.5.1`), 再用 C-K 与紧性; (2) 用耦合 (`Part04 §2 T11` 证明骨架); (4) 对首返时刻用强马氏性 + 更新报酬.
- **来源 / cross-ref**: `Part04 §2 T11–T13`、`§1 A5`; `PP04` Q7(a)(ii)(iii).
- **陷阱**:
  - "有平稳 ⇒ 有极限" (需非周期; 交替链是反例).
  - "不可约 ⇒ 收敛" (一维对称游走不可约、常返、零常返, $p_{ij}^{(n)}\to0$).
  - 平均返回 $E_jT_j^+$ 与期望首达 $E_iT_j$ 不是一回事.
  - "极限 ⇒ 平稳" 是必背的一行证明; 反向不成立.

#### B16. 细致平衡 (detailed balance)

- **什么时候用**: 猜到了 $\pi$ 的形状 (二项 / 均匀 / 度分布), 想用一行验完而不解方程组.
- **结论**: 若概率向量 $\pi$ 满足 $\pi_ip_{ij}=\pi_jp_{ji}$ 对所有 $i,j$, 则 $\pi$ 是平稳分布.
- **推导思路**: 对 $i$ 求和: $\sum_i\pi_ip_{ij}=\sum_i\pi_jp_{ji}=\pi_j\sum_ip_{ji}=\pi_j$.
- **来源 / cross-ref**: `Part04 §1 A5`; `PP02` Q5(b) (Ehrenfest: $\binom mi(m-i)=\binom m{i+1}(i+1)$); `Tut10` Q3;
  `cheatsheet.md` Ch4 补充整理.
- **陷阱**:
  - 细致平衡是**充分**不必要; 有的链平稳但不满足细致平衡 (周期 3 的环).
  - 验证时两侧要真的相等, 不能只写"由对称性".
  - 归一化仍要做 ($\sum\pi=1$).
  - 只对无向 / 可逆结构容易成立; 有向图要先猜对 $\pi$.

#### B17. 图上的随机游走 (random walk on a graph)

- **什么时候用**: 题目给图 / 邻接关系, 问长期停留比例; "每步等可能走到邻居".
- **结论**: 无向连通图上的简单随机游走 ($p_{ij}=1/d_i$, $d_i$ 为度) 满足
  $$\pi_i=\frac{d_i}{\sum_jd_j};$$
  加权无向图 ($w_{ij}=w_{ji}$, $p_{ij}=w_{ij}/\sum_kw_{ik}$) 则 $\pi_i\propto\sum_jw_{ij}$.
- **推导思路**: 细致平衡: $\pi_ip_{ij}=\frac{d_i}{D}\cdot\frac1{d_i}=\frac1D=\frac{d_j}{D}\cdot\frac1{d_j}=\pi_jp_{ji}$; 加权版同理.
- **来源 / cross-ref**: `PP04` Q7(a)(iii) (度和 12, $\pi=(1/4,1/6,1/12,\ldots)$); `Test02` Q1(b) (`Part04 §5`); `Part04 §1 A5`.
- **陷阱**:
  - 这是**长期比例**, 不是 $\lim_nP^n$ (二部图周期 2, 极限不存在).
  - 必须验证 (写出 $\pi P=\pi$ 或细致平衡), 不能只凭直觉.
  - 有向图 / 非对称规则不适用; 自环要按定义计入度.

#### B18. 赌徒破产 (gambler's ruin)

- **什么时候用**: 两端吸收、内部最近邻; "先到 $N$ 还是先到 $0$"; 期望局数.
- **结论**: $p=P(\text{上移})$, $q=1-p$, 状态 $0,\ldots,N$, 吸收壁 $0,N$:
  $$u_i=P_i(\tau_N<\tau_0)=\begin{cases}\dfrac{1-(q/p)^i}{1-(q/p)^N},&p\ne q,\\[2mm] \dfrac iN,&p=q;\end{cases}$$
  $$m_i=E_i[\tau_0\wedge\tau_N]=\begin{cases}\dfrac{i}{q-p}-\dfrac{N}{q-p}\cdot\dfrac{1-(q/p)^i}{1-(q/p)^N},&p\ne q,\\[2mm] i(N-i),&p=q.\end{cases}$$
  固定 $i$ 令 $N\to\infty$: $u_i\to1-(q/p)^i$ ($p>1/2$), $\to0$ ($p\le1/2$).
- **推导思路**: 首步 $u_i=pu_{i+1}+qu_{i-1}$ ⇒ $p(u_{i+1}-u_i)=q(u_i-u_{i-1})$, 差分等比, 求和 + 边界. 期望版加常数 $1$, 同一手法.
- **来源 / cross-ref**: `Part04 §2 T14–T15`、`§1 A7`、`P7`、`PP02` Q4(b)、`PP03` Q7、`HW05` Q5.
- **陷阱**:
  - $p=q$ 直接代公式 (分母 $1-(q/p)^N=0$), 必须单独解; 此时 $m_i=i(N-i)$.
  - 平移型 ("赢 $n$ 或输 $m$") 的初值与上界: 初值 $m$, 上界 $m+n$.
  - 期望时长公式是 `[拓展]` 但常用, 建议记 $p=1/2$ 的 $i(N-i)$.
  - $u_i$ 是"先到 $N$"的概率, 不是"最终到 $N$".

#### B19. 基本矩阵与命中概率 (fundamental matrix)

- **什么时候用**: 有限链 + 吸收集; 求期望占用时间、期望吸收时间、命中概率; "在进入 $\mathcal{A}$ 前访问 $j$ 的期望次数".
- **结论**: 暂态集 $T$, $Q=(p_{ij})_{i,j\in T}$, $G=(I-Q)^{-1}=\sum_{n\ge0}Q^n$. 则
  1. $g_{ij}=E_i[\#\{n\ge0:X_n=j\}]$ (含时刻 $0$);
  2. 期望吸收时间 $=E_i\tau=\sum_{j\in T}g_{ij}$ (行和);
  3. 命中概率 $f_{ij}=\dfrac{g_{ij}-\delta_{ij}}{g_{jj}}$, 特别 $f_{ii}=1-\dfrac{1}{g_{ii}}$.
- **推导思路**: 首步分解 $G=I+QG$ (第一次访问后重新开始), 解得 $(I-Q)^{-1}$; 命中概率由"每次到 $j$ 独立地以 $f_{ij}$ 成功"得 $g_{ij}=f_{ij}g_{jj}$ (含起点修正).
- **来源 / cross-ref**: `Part04 §2 T16–T18`、`§1 A8`、`Test02` Q1(c)(d)、`HW05` Q6、`PP02` Q4(b)(i).
- **陷阱**:
  - $Q$ 只能取"暂态 → 暂态"; 把吸收行放进 $Q$ 会导致 $I-Q$ 奇异.
  - $g_{ii}\ge1$ (含时刻 $0$); 若题目定义"到达之后的访问"要减 $1$.
  - 常返状态上 $g_{ii}=\infty$, 公式失效.
  - $f_{ij}$ 与 $p_{ij}^{(n)}$ 不是一回事 (前者"曾经", 后者"恰在第 $n$ 步").

#### B20. 分支过程的灭绝 (branching process extinction)

- **什么时候用**: 每个个体独立产生随机个后代; 求灭绝概率 / 种群矩 / 第 $n$ 代分布.
- **结论**: 后代分布 PGF $G(s)=\sum_kp_ks^k$, 均值 $\mu=G'(1^-)$, $Z_0=1$:
  1. $EZ_n=\mu^n$; $\mathrm{Var}(Z_n)=\sigma^2\mu^{n-1}\frac{1-\mu^n}{1-\mu}$ ($\mu\ne1$), $=n\sigma^2$ ($\mu=1$).
  2. $G_n=G^{\circ n}$; $\eta_n=P(Z_n=0)=G(\eta_{n-1})$, $\eta_0=0$.
  3. 灭绝概率 $\eta=\lim_n\eta_n$ 是 $s=G(s)$ 在 $[0,1]$ 的**最小**解; $\mu<1$ ⇒ $\eta=1$; $\mu>1$ ⇒ $\eta<1$; $\mu=1,\sigma^2>0$ ⇒ $1$; $\mu=1,\sigma^2=0$ ⇒ $0$.
  4. $m$ 个祖先 ⇒ $\eta^m$.
- **推导思路**: 对第一代条件化 $Z_n=\sum_{i=1}^{Z_1}Z_{n-1}^{(i)}$ ⇒ $G_n=G\circ G_{n-1}$; 单调收敛给 $\eta=G(\eta)$; 凸性 + $G'(1)=\mu$ 给"最小解"与分类.
- **来源 / cross-ref**: `Part04 §2 T19–T27`、`§1 A9–A10`、`P9`、`HW05` Q7、`Tut10` Q2.
- **陷阱**:
  - 取了大根 $1$ (应取 $[0,1)$ 内最小根).
  - 忘先算 $\mu$ 就解方程.
  - "$\mu\le1$ 必灭绝" 漏了 $\mu=1,\sigma^2=0$ (每个恰一个子代, 种群恒为 1, $\eta=0$).
  - $G'(1)$ 要取左极限; 方差公式分母 $1-\mu$ 在 $\mu=1$ 时不能用.

#### B21. 首返生成函数与一维游走 (first-return GF, 1D walk)

- **什么时候用**: 证明常返 / 暂态; 求平均返回时间; 一维最近邻游走.
- **结论**: 最近邻一维游走 ($p$, $q=1-p$), 设 $P_0(s)=\sum_np_{00}^{(n)}s^n$, $F_0(s)=\sum_nf_{00}^{(n)}s^n$:
  $$P_0(s)=\frac{1}{\sqrt{1-4pqs^2}},\qquad F_0(s)=1-\sqrt{1-4pqs^2},$$
  首返分解 $P_0=1+P_0F_0$; $f_{00}=F_0(1^-)=1-\lvert p-q\rvert$; $p=q$ 时常返但零常返 ($F_0'(1^-)=\infty$). 且
  $$p_{00}^{(2n)}=\binom{2n}{n}(pq)^n\sim\frac{(4pq)^n}{\sqrt{\pi n}}.$$
- **推导思路**: $p_{00}^{(2n)}=\binom{2n}{n}(pq)^n$ 由路径计数; 生成函数求和 (用 $\sum\binom{2n}{n}x^n=(1-4x)^{-1/2}$); 再由 $P_0=1+P_0F_0$ 解出 $F_0$.
- **来源 / cross-ref**: `Part04 §2 T28–T29`、`§1 A10–A11`、`T7`、`P5`.
- **陷阱**:
  - 把 $P_0=1+P_0F_0$ 写成 $P_0=1+F_0$.
  - 用 $p_{ii}^{(n)}\to0$ 判暂态 (二维也趋于 $0$ 但常返; 要判**可和性**).
  - $f_{00}=1-\lvert p-q\rvert$ 只对最近邻一维; 高维用 Pólya.

#### B22. 反射原理与 Ballot (reflection principle, ballot)

- **什么时候用**: "从未欠债 / 始终非负"; 路径计数; 条件于终点的非负概率; 首达时间分布.
- **结论** (简单对称游走 $S_n=\sum_{i\le n}\pm1$, 从 $0$ 出发; 第 1 条只数路径, 故对任意 $p$ 的条件概率同样成立):
  1. 条件版: 对 $m\ge0$, $k=\frac{n+m}{2}$,
     $$\#\{\text{始终}\ge0,\ S_n=m\}=\binom nk-\binom n{k+1},\qquad P(\text{始终}\ge0\mid S_n=m)=\frac{2(m+1)}{n+m+2}.$$
  2. 无条件版: $P(S_1\ge0,\ldots,S_n\ge0)=2^{-n}\binom n{\lceil n/2\rceil}$ (数值 $n=1,2,3,4$: $\frac12,\frac12,\frac38,\frac38$).
- **推导思路**: 从 $0$ 出发、终点 $m\ge0$、曾触到 $-1$ 的"坏路径"与"从 $-2$ 出发、终点 $m$"的路径一一对应 (首次触到 $-1$ 前那段关于水平线 $-1$ 反射); 坏路径数 $\binom n{k+1}$. 无条件版对 $m$ 求和, 中间项两两相消 (望远镜, C9.1).
- **来源 / cross-ref**: `PP02` Q4(a)(ii)(iii) (卷面 Hint "Ballot problem"); `Part01 §1 A8`; `Part04 §2 T7`.
- **陷阱**:
  - 弱非负 ($\ge0$) 与严格正 ($>0$) 的答案不同 (后者是经典 Ballot $\frac mn$).
  - $n+m$ 必须为偶数, 否则概率为 $0$.
  - 分母是"终点为 $m$ 的路径数" $\binom nk$, 不是全部 $2^n$ 条.
  - 反射的是**首次触到**那个时刻之前的部分.

#### B23. 模式等待的 border 公式 `[拓展]` (expected waiting time for a pattern)

- **什么时候用**: 反复抛掷, 等某个固定模式 (如 $h,t,h,t$) 首次出现; 想验算首步方程的结果.
- **结论**: 设模式 $w$ 的每个字母独立、概率 $P(\cdot)$, 则
  $$E[T_w]=\sum_{b\ \text{是}\ w\ \text{的 border}}\frac{1}{P(b)},$$
  其中 border 指"同时是 $w$ 的前缀与后缀"的串 (含 $w$ 自身, 不含空串).
- **推导思路**: 首步方程 / 鞅 (gambling team) 证明; 每个 border 对应一条"新开局恰好接上"的赌徒队伍, 其贡献是 $1/P(b)$.
- **来源 / cross-ref**: `PP01` Q4 (§4.2 第 2 条, 含验算: $h,t$ 得 $4.5$; $h,t,h$ 得 $27/2+3=16.5$; $h,t,h,t$ 得 $81/4+9/2=24.75$); 讲义无专节, 故标 `[拓展]`.
- **陷阱**:
  - 只有"无自重叠"模式才有 $E T=1/P(w)$; 有 border 时必须逐项加.
  - 只用于**独立同分布**的字母; 有记忆的源 (Markov) 不适用.
  - 公式给期望, **不给**尾概率 $P(T>n)$ (后者只能递推, 见 `PP01` Q4(d)).

---

## 4. Past paper 映射 (PP01–PP04, 仅范围内)

> **本节只做映射**: 题号 → 主题 → 技巧簇 → 二级结论 → 详见哪份 PP 文档的哪一节. 不给解答, 不重复 PP 正文. 范围外题只在 §6 登记.
> 计数: 范围内共 **22 题 / 79 小问**; 分值合计 PP01 100 + PP02 75 + PP03 68 + PP04 72.

### 4.1 PP01 2019-12-09 (5 题, 100 分, 无范围外题)

> 全文: [PP01 2019-12-09 Final 中文解析](<PP01 2019-12-09 Final 中文解析.md>)

| 题 (分) | 主题 (一句话) | 主簇 | 副簇 | 二级结论 | 详见 |
|---|---|---|---|---|---|
| Q1 (28) | 两个 i.i.d. $\mathrm{Unif}(0,1)$ 的 $\min$ / $\max$: 次序统计量 + 条件密度 + 联合密度 | C3 | C2, C6 | B5, B6, B14 | PP01 §1 |
| Q2 (20) | 30 张券的重复对数: 指示变量 + 方差零协方差 + Chebyshev + 乘积指数界 | C1 | C7, C9.6 | B7, B8 | PP01 §2 |
| Q3 (10) | 非均匀券: multinomial 占据 + 单纯形上的均匀先验 + 对称性预测 | C2 | C3, C9.7 | B6, B14 | PP01 §3 |
| Q4 (24) | 硬币模式等待: 前缀状态机 + 首步方程 + 尾概率递推 + 带奖励期望 | C4 | C9.2 | B23, B19 | PP01 §4 |
| Q5 (18) | work / holiday 隐状态: 转移矩阵 + 路径枚举 + 一步预测 | C2 | C8 | B16 | PP01 §5 |

- 本卷的**跨章缝合点**: Q1 把 Ch2 的 min/max 与 Ch3 的条件密度、二维变换缝在一起; Q4 把 Ch3 的全期望与 Ch4 的首达 / 基本矩阵缝在一起; Q5 把 Ch1 的 Bayes 与 Ch4 的一步转移缝在一起.
- 复习含义: 这是与 2026 范围**完全对口**的一份卷 (0 分范围外), 适合做全真模考.

### 4.2 PP02 2021-12-09 (8 题; 范围内 6 题 75 分)

> 全文: [PP02 2021-12-09 Final 中文解析](<PP02 2021-12-09 Final 中文解析.md>)

| 题 (分) | 主题 (一句话) | 主簇 | 副簇 | 二级结论 | 详见 |
|---|---|---|---|---|---|
| Q1 (15) | 三角形支撑 $x(y-x)e^{-y}$: 两个边缘 + 两个条件密度 + 两个条件期望 | C2 | C6, C9.5 | B14 | PP02 §1 |
| Q2 (10) | 标准正态 pdf + 仿射 $aX+b$ 的密度 + Markov 区间下界 | C7 | C6, C9.5 | B3, B14 | PP02 §2 |
| Q3 (10) | $2n$ 个 Bernoulli 奇偶分半: 固定 $p$ 的二项 + 随机 $p$ 的混合与 posterior | C2 | C1, C3, C9.7 | B1, B6 | PP02 §3 |
| Q4 (15) | 公平赌徒: 端点分布 + Ballot / 反射 + 赌徒破产 (访问次数与期望时长) | C4 | C1, C9.1 | B22, B18, B19 | PP02 §4 |
| Q5 (10) | 公司两地调动 = Ehrenfest 链: 转移 + 平稳 $\mathrm{Bin}(m,1/2)$ + 周期 2 | C8 | C9.3 | B15, B16 | PP02 §5 |
| Q6 (15) | 两状态链 + 每日消息: 一步 / 四步预测 + 长期好消息比例 + 观测是否 Markov | C8 | C2, C4 | B15, B10 | PP02 §6 |

- 本卷的**跨章缝合点**: Q3 是 Ch1 (条件概率) + Ch2 (二项) + Ch3 (随机参数) 的三层结构; Q4 是 Ch2 (二项) + Ch1 (路径计数) + Ch4 (破产) 的三层结构.
- 范围外: Q7 (15), Q8 (10) —— 见 §6.

### 4.3 PP03 2022-12-15 (9 题; 范围内 6 题 68 分)

> 全文: [PP03 2022-12-15 Final 中文解析](<PP03 2022-12-15 Final 中文解析.md>)

| 题 (分) | 主题 (一句话) | 主簇 | 副簇 | 二级结论 | 详见 |
|---|---|---|---|---|---|
| Q1 (10) | 联合密度 $\frac18(y^2-x^2)e^{-y}$: 条件密度 + 奇对称 ⇒ $E[X\mid Y]=0$ | C2 | C6, C3 | B14, B10 | PP03 §1 |
| Q2 (10) | 多项分布: $E[Y_1]$, $E[Y_1\mid Y_2=0]$, $E[Y_1\mid Y_2>0]$ (条件化降维) | C2 | C1 | B10, B11 | PP03 §2 |
| Q3 (10) | $X=\sum_j\mathbf{1}_{\{X_j<U\}}$: 条件于 $U$ + 秩对称 ⇒ 均匀 | C2 | C3, C9.7 | B6 | PP03 §3 |
| Q4 (10) | 图上访问者 Markov 链: 一步转移 + 长期比例 $\pi_i\propto N_i^2$ | C8 | C9.3 | B15, B16, B17 | PP03 §4 |
| Q7 (16) | 整数随机游走命中概率: 首步 + 平移 + 自指方程 + 根的选取 | C4 | C3 | B18, B22 | PP03 §7 |
| Q9 (12) | SARS-CoV-2: 两状态隐 Markov + Bayes 前向递推 + 一步预测 | C2 | C8 | B10, B15 | PP03 §9 |

- 本卷的**跨章缝合点**: Q9 把 Ch1 的 Bayes 与 Ch4 的转移矩阵合成"前向递推"; Q7 是 Ch4 内部的首步 + 强马氏性 + 二次方程选根.
- 范围外: Q5 (10), Q6 (10), Q8 (12) —— 见 §6.

### 4.4 PP04 2023-12-11 (7 题; 范围内 5 题 72 分)

> 全文: [PP04 2023-12-11 Final 中文解析](<PP04 2023-12-11 Final 中文解析.md>)

| 题 (分) | 主题 (一句话) | 主簇 | 副簇 | 二级结论 | 详见 |
|---|---|---|---|---|---|
| Q1 (9) | 概率空间上的分段 RV: 值域 + 原像 + MGF + 与指示变量是否独立 | C5 | C6, C1 | B10, B12 | PP04 §1 |
| Q2 (11) | 联合密度: 归一化 + 链式不等式区域概率 + $(XY,X/Y)$ 的二维变换 | C6 | C2, C9.5 | B14 | PP04 §2 |
| Q3 (10) | 联合密度 → 边缘 → 条件密度 → $E[Y\mid X]$; 再用性质不做积分求 $E[Y(X^2+2)]$ | C2 | C6 | B10, B14 | PP04 §3 |
| Q4 (12) | $X\sim B(1,e^{-Y})$, $Y\sim\mathrm{Exp}(\lambda)$: pmf + 条件 CDF $\mathrm{Exp}(\lambda+1)$ | C2 | C6 | B12, B14 | PP04 §4 |
| Q7 (30) | 图上游走: 转移 / 唯一平稳的理由 / 长程比例; 迷宫非对称链: 路径概率 + 首达前期望访问 | C8 | C4, C1 | B15, B16, B17, B19 | PP04 §7 |

- 本卷的**跨章缝合点**: Q1 用 Ch1 的概率空间语言重写 Ch2 的 RV / MGF / 独立性; Q7 把 Ch4 的平稳性 (含周期陷阱) 与首步 / 基本矩阵合成 30 分大题.
- 范围外: Q5 (12), Q6 (16) —— 见 §6.

### 4.5 反向索引 (簇 → 题目)

| 簇 | 出现于 (范围内) | 次数 |
|---|---|---|
| C1 指示 + 线性性 | PP01 Q2; PP02 Q3, Q4; PP03 Q2; PP04 Q1, Q7 | 6 |
| C2 条件化三件套 | PP01 Q1, Q3, Q5; PP02 Q1, Q3, Q6; PP03 Q1, Q2, Q3, Q9; PP04 Q2, Q3, Q4 | 13 |
| C3 对称与次序统计量 | PP01 Q1, Q3; PP02 Q3; PP03 Q1, Q3, Q7 | 6 |
| C4 递推 / 首步 | PP01 Q4; PP02 Q4; PP03 Q7; PP04 Q7 | 4 |
| C5 生成函数 | PP04 Q1 (MGF 定义 + 求矩) | 1 (+ Tut06 Q3, HW03 Q1, HW05 Q7 的生成函数题) |
| C6 变换 | PP01 Q1; PP02 Q1, Q2; PP03 Q1; PP04 Q1, Q2, Q3, Q4 | 8 |
| C7 不等式与极限 | PP01 Q2; PP02 Q2 | 2 |
| C8 耦合与平稳 | PP01 Q5; PP02 Q5, Q6; PP03 Q4, Q9; PP04 Q7 | 6 |
| C9 代数技巧 | PP01 Q4 (几何级数); PP02 Q4 (望远镜), Q5 (二项恒等式); PP03 Q3 (Beta 积分); PP04 Q2 (高斯积分) | 5 |
| C10 应试策略 | 全卷 | — |

**读法**: C2 与 C6 是绝对主力 (出现 13 / 8 次), 必须练到条件反射; C7 只有 2 次但每次 5 分且方法固定, 属于"低成本必拿"; C5 在 final 中频率低, 但它是 B1/B2/B3/B20 的证明工具, 且 `PP04` Q1(c) 直接考 MGF 定义, 不能弃.

### 4.6 频次统计与取舍

| 维度 | 结论 |
|---|---|
| 最高频结构 | "联合密度 → 边缘 → 条件密度 → 条件期望" (PP02 Q1, PP03 Q1, PP04 Q3), 3/4 份卷出现 |
| 最高频单点 | 指示变量 + 线性性 + 方差交叉项 (PP01 Q2, PP02 Q3/Q4, PP03 Q2) |
| 最容易被忽略 | 平稳 vs 极限的区别 (PP02 Q5, PP04 Q7(a)(ii)); 平均返回时间 ($\pi_j=1/m_j$) |
| 只在 1 份卷出现 | 非均匀 coupon / 单纯形先验 (PP01 Q3); 隐 Markov 观测 (PP02 Q6, PP03 Q9 各一次) |
| 分值最高的单题 | PP04 Q7 (30 分) —— 平稳性 + 首达前期望, 两个 C 簇各占一半 |
| 复习优先级 | C2 > C6 > C8 > C1 > C4 > C3 > C7 > C9 > C5 |

---

## 5. 附录 A: 覆盖对照 (technique → source / PP question)

### A.1 技巧簇

| 簇 | 知识点主源 | 题解 archetype | 课程题源 | PP 题号 | status |
|---|---|---|---|---|---|
| C1 | `Part02 §2 T11`; `Part01 §1 A1` (补事件对偶) | `Part01 A9`; `Part02 A6–A7`; `Part03 A3` | Tut06 Q1; HW02 Q4; Test01 Q3; `good idea.md` §1 | PP01 Q2; PP02 Q3, Q4; PP03 Q2; PP04 Q1, Q7 | covered |
| C2 | `Part03 §2 T5, T9, T11`; `§1 A4–A6, A13` | `Part03 A1–A9`; `Part02 A8` | Tut07 Q2, Q4; Tut08 Q1; HW03 Q3, Q5; Test01 Q4; Quiz2 Q1 | PP01 Q1, Q3, Q5; PP02 Q1, Q3, Q6; PP03 Q1, Q2, Q3, Q9; PP04 Q2, Q3, Q4 | covered |
| C3 | `Part02 §1 A3, A16`; `Part03 §2 T18` | `Part02 A16`; `Part03 A13` | HW02 Q3; Tut05 Q2; Tut08 Q3; `PP03` Q3 的秩对称 | PP01 Q1, Q3; PP02 Q3; PP03 Q1, Q3, Q7 | covered |
| C4 | `Part04 §1 A7, A10–A11`; `Part03 §1 A10` | `Part04 A7`; `Part03 A10` | Tut07 Q4; Tut08 Q2; Tut11 Q4; HW05 Q5 | PP01 Q4; PP02 Q4; PP03 Q7; PP04 Q7 | covered |
| C5 | `Part02 §2 T17–T19`; `Part04 §2 T22–T26` | `Part02 A11`; `Part04 A10` | Tut06 Q3; HW03 Q1; HW05 Q7; Test02 Q2 | PP04 Q1; PP02 Q6 | covered |
| C6 | `Part03 §2 T14–T17`; `Part02 §1 A3` | `Part03 A11–A12`; `Part02 A3` | HW02 Q3; HW04 Q1; `Ex 3.5.1/3.5.6` | PP01 Q1; PP02 Q1, Q2; PP03 Q1; PP04 Q1–Q4 | covered |
| C7 | `Part02 §2 T20–T23`; `§1 A12–A13` | `Part02 A12–A13`, `P6–P8` | Test01(sol) Q2; `PP01` Q2(e)(f) | PP01 Q2; PP02 Q2 | covered |
| C8 | `Part04 §2 T11–T13`; `§1 A5` | `Part04 A5`; `PP02` §5–§6 | Tut10 Q3; HW05 Q4; Test02 Q1(b)(e) | PP01 Q5; PP02 Q5, Q6; PP03 Q4, Q9; PP04 Q7 | covered |
| C9 | `cheatsheet.md` (自拟补充: 高斯积分族、几何级数); `Part02 §2 T15` 卷积推导 | 本文 §2 C9 | Tut08 Q2 (尾和); `PP02` Q4 (望远镜); `PP04` Q2 (高斯基) | PP01 Q4; PP02 Q4, Q5; PP03 Q3; PP04 Q2 | covered |
| C10 | 本文 §2 C10; `00 总览` §3 考点热度 | — | PP01–PP04 卷面结构 | 全卷 | covered |

### A.2 二级结论

| 结论 | 知识点主源 | 推导位置 | PP 使用 | status |
|---|---|---|---|---|
| B1 | `Part02 §2 T2, T17`; `Part03 §2 E1` | 本文 §3.1 | PP02 Q3; PP03 Q2 | covered |
| B2 | `Part02 §1 A11`; `Tut06` Q3 | 本文 §3.1 | — (课程题源) | covered |
| B3 | `Part02 §2 T16`; `Tut05` Q4 | 本文 §3.1 | PP02 Q2 | covered |
| B4 | `Part02 §2 T17`; `HW03` Q1 | 本文 §3.1 | — (课程题源) | covered |
| B5 | `Part02 §1 A3, A16` | 本文 §3.1 | PP01 Q1 | covered |
| B6 | `Part02 §1 A3, A16`; `Part03 §2 T18` | 本文 §3.1 | PP01 Q1; PP03 Q3 | covered |
| B7 | `Part02 §2 T12` | 本文 §3.1 | PP01 Q2 | covered |
| B8 | `Part01 §1 A8`; `PP01` Q2(f) | 本文 §3.1 | PP01 Q2 | covered |
| B9 | `Part03 §2 T6, T10` | 本文 §3.2 | Test02 Q2 (课程题源) | covered |
| B10 | `Part03 §2 T2, T7, T8` | 本文 §3.2 | PP04 Q3; PP03 Q1 | covered |
| B11 | `Part03 §1 D7` | 本文 §3.2 | Quiz2 Q3 (课程题源) | covered |
| B12 | `Part02 §1 D7 / D12` | 本文 §3.2 | PP04 Q4 | covered |
| B13 | `HW03` Q4; `Part03 §1 A7` | 本文 §3.2 | — (课程题源) | covered |
| B14 | `Part03 §2 T14–T17` | 本文 §3.2 | PP01 Q1; PP02 Q1, Q2; PP03 Q1; PP04 Q1–Q4 | covered |
| B15 | `Part04 §2 T11–T13` | 本文 §3.3 | PP02 Q6; PP03 Q4; PP04 Q7 | covered |
| B16 | `Part04 §1 A5`; `PP02` Q5(b) | 本文 §3.3 | PP02 Q5; PP03 Q4; PP04 Q7 | covered |
| B17 | `Part04 §1 A5`; `Test02` Q1(b) | 本文 §3.3 | PP04 Q7 | covered |
| B18 | `Part04 §2 T14–T15` | 本文 §3.3 | PP02 Q4; PP03 Q7 | covered |
| B19 | `Part04 §2 T16–T18` | 本文 §3.3 | PP02 Q4; PP04 Q7; PP01 Q4 | covered |
| B20 | `Part04 §2 T19–T27` | 本文 §3.3 | — (课程题源 HW05 Q7) | covered |
| B21 | `Part04 §2 T28–T29` | 本文 §3.3 | — (§4.5 判常返的理论背景) | covered |
| B22 | `PP02` Q4; `Part04 §2 T7` | 本文 §3.3 | PP02 Q4 | covered |
| B23 | `PP01` Q4 (§4.2 第 2 条) | 本文 §3.3 | PP01 Q4 | covered |

### A.3 无 orphan 声明

- 10 个技巧簇全部有 ≥1 个知识点源、≥1 个课程题源、≥1 处 PP 使用 (C10 除外, 它是应试策略, 对应"全卷").
- 23 条二级结论全部有出处 (知识点小节 / Tut / HW / PP), 不存在 orphan; 其中 4 条 (B2, B4, B13, B20) 未在四份 PP 中直接考, 但在 Tut / HW 中出现, 已在表中标注 "课程题源".
- 范围内 22 题全部出现在 §4.1–§4.4 的映射表中, 且每题的"主簇"在 §4.5 计数 ≥1.
- 范围外 8 题 (PP02 Q7/Q8; PP03 Q5/Q6/Q8; PP04 Q5/Q6) 全部在 §6 登记, 不占正文.

---

## 6. 附录 B: Ch5 `[范围外]` 登记

> 用户声明: 2026 final 只考 Ch1–Ch4. 以下题号只登记, 不展开, 不写解答.

| 卷 | 题号 | 分值 | 一句考点 | 处理 |
|---|---|---|---|---|
| PP02 | Q7 | 15 | 双服务器并行排队 (Poisson 到达 + 指数服务, 丢失制) | `[范围外]`, 跳过 |
| PP02 | Q8 | 10 | 水库水位 (常数消耗 + Poisson 降雨) | `[范围外]`, 跳过 |
| PP03 | Q5 | 10 | 银行 Poisson 到达条件于 $N(1)=2$ 的到达时刻 = 均匀次序统计量 | `[范围外]`, 跳过 |
| PP03 | Q6 | 10 | 两服务台 Poisson 到达 + 指数服务竞争 | `[范围外]`, 跳过 |
| PP03 | Q8 | 12 | 独立指数时钟 $M=\min(X,Y)$ 的条件期望 / 协方差 | `[范围外]`, 跳过 |
| PP04 | Q5 | 12 | 购物中心兑换柜台 (指数服务时间) | `[范围外]`, 跳过 |
| PP04 | Q6 | 16 | 湿地鸟类计数 (两种鸟的 Poisson 过程 + 条件二项) | `[范围外]`, 跳过 |
| PP01 | — | 0 | 本卷无 Ch5 题 | — |

**一句提醒**: Ch5 的"指数分布无记忆性 + min 的分布"与 Ch2 的 `Exp` 性质 (B12) 共享工具, 但 Poisson 过程的到达 / 稀疏 / 条件次序统计量属于 Ch5, 本次不复习. 若考场出现, 按 `[范围外]` 处理.

---

## 7. 附录 C: 自检清单

- [ ] 能默写 C1–C8 的"识别信号"各 2 条 (不看本文).
- [ ] 能手推 B1 (三条), B5, B7, B9, B18 (两式), B22 (两式) —— 这 6 条是 final 里最常"借用"的结论.
- [ ] 能说出 $\mathrm{Var}(S_N)$ 的两项分别来自"层内"还是"层间", 并解释为什么漏掉第二项会算出偏小的方差.
- [ ] 能在 30 秒内判断一道题该走 C2 还是 C6 (条件 vs 变换), 并说出第一步写什么.
- [ ] 能举出"有平稳分布但 $P^n$ 不收敛"的例子, 并说明补上哪个条件才收敛.
- [ ] 能写出 $\pi_j=1/E_jT_j^+$ 的两种用法 (已知 $\pi$ 求返回时间 / 已知返回时间求 $\pi$).
- [ ] 能解释为什么 $P(X=0)\le e^{-EX}$ 不是普遍不等式 (`PP01` Q2(f) 的推导靠乘积结构).
- [ ] 能默写赌徒破产的 $u_i$ ($p\ne q$ 与 $p=q$ 两种) 与 $m_i=i(N-i)$.
- [ ] 能说出反射原理里"反射的是哪一段路径", 以及弱非负与严格正答案的差别.
- [ ] 能在 §4 的映射表里给任意一题点出主簇与一个二级结论.

---

## 8. 附录 D: 开放问题 / 待复核

1. **B6 的 $\mathrm{Beta}(k,n-k+1)$ 表述**: 本课讲义只给了 min/max 的 CDF 与 (经 `PP01` Q1) 两参数联合密度, 未单列一般次序统计量的 Beta 分布. 本文已在 B6 第 3 条标 `[拓展]`; 若 reviewer 认为超纲, 可只保留 $EU_{(k)}=k/(n+1)$ 的对称性论证 (那条只用间距可交换, 完全在范围内).
2. **B23 (border 公式)**: 出自 `PP01` Q4 的考点解析, 讲义无专节, 已标 `[拓展]`; 考场上应先用首步方程, 公式只用于验算.
3. **B2 (Gamma 可加)**: `Tut06` Q3 是课程题源, 但四份 PP 未直接考; 本文按"应会"处理.
4. **B13 (Poisson 恒等式)**: 来自 `HW03` Q4, 属 Ch2/Ch3 交界; 若 final 不考 Ch2 §2.2 的 Poisson 矩技巧, 可降为"了解".
5. **`Part04 §5.2` 的旧说明已修复**: 该处已改为 PP01 Q4/Q5 covered、Q2/Q3 cross-ref Part02; 本文 §4.1 按 PP01 文档的实际映射写, 一致.
6. **`题集` 编号**: 本文引用课程题源一律用 `Tut` / `HW` / `Test` 编号, 未用 `题集` 的 P 编号, 因为 `题集01–04` 的 P 编号与 `Part0k` 的 P (证明 archetype) 编号会撞名.
