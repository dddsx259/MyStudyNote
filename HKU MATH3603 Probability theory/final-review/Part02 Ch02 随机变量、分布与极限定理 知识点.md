# Part02 Ch02 随机变量、分布与极限定理 知识点

> 生成: final-review skill | 课程: MATH3603 | 单元: Part02 (Ch02 Random Variables, Distributions, and Limit Theorems) | 源: `Lec/Lec01 probability theory lecture notes.pdf` Ch2 (印刷页 21–43 = 物理 PDF 第 22–44 页; 页脚 "N of 104" 与印刷页一致)
> 交叉核对: `Lec/Lec02 probability theory lecture notes Ch02 讲义.md` (逐条同编号, 证明细节更全); `cheatsheet.md` Ch2 条目; `题集/题集02 ch02 random variables distributions.md` (仅覆盖对照)
> 最后更新: 2026-12-06
> 覆盖: §2.1–§2.8 全部编号条目 (27 Def + 15 Prop + 6 Thm + 16 Ex + 4 Rem) + 章末公式表; 编号保留原 PDF; 本文不写技巧, 技巧与完整例题见 [Part02 题解思路](<Part02 Ch02 随机变量、分布与极限定理 题解思路.md>) §1 A1–A17
> 页码冲突: `Lec/Lec01 probability theory lecture notes 目录索引.md` 写 "Ch1 p.6–25, Ch2 p.21–43", 二者在 21–25 重叠; 按 PDF 页脚实际值, Ch1 = 印刷页 6–20 (PDF 7–21), Ch2 = 印刷页 21–43 (PDF 22–44), Ch3 起于印刷页 44. 本文按 PDF 实际页.

**编号约定**: 本文条目编号 `D{n}` / `T{n}` 是本文自己的序号, 紧跟其后的 `Def 2.1.1` / `Prop 2.1.7` / `Thm 2.6.8` 等才是原文编号. 节号以源 PDF 为准. `(自拟)` = 原文有内容但未编号, 或本文补的; `[拓展]` = PDF 正文未单列 / 讲义补充 / 本文补充, **不等于不考**; 是否必考以课程范围 / HW / Tut 为准. `了解` = 超出本课工具范围, 只需知道结论与假设.

---

## 0. 本章地图

**本章在考试中的位置**

- Ch2 是 final 的**主体**: 2019 卷 Q1(d)–(h) 五问共 19 分 (其中 (f) 的条件密度属 Ch3 交叉); 2021 / 2022 / 2023 三卷的首题 (联合密度 → 边缘 / 条件) 与若干后续小问都落在本章; 本学期 Test01 的 Q2 (断棍) 与 Q3 (骰子得分) 更是纯 Ch2.
- 本章同时是 Ch3 (条件分布 / 条件期望 / 变换) 与 Ch4 (Markov 链) 的**语言层**: 联合密度、边缘、独立性、MGF 在后续章节反复用作工具.
- 闭卷可计算器, 但**不许 cheat sheet** (`课程信息.md`): 能靠背拿分的只有 §3 的三张表 (分布 / MGF / 恒等式) 与四条极限定理; 其余必须会推.

**四条主线**

1. **编码** (§2.1): 把 outcome 编码成数, 把"结果上的概率"搬运到实数轴. 三种载体: CDF 通用, PMF 管离散, PDF 管连续. 输出: CDF 五性质、区间公式.
2. **分布族** (§2.2–2.3): 五个离散族 (Bernoulli, Bin, Geom, NegBin, Poisson) + 五个连续族 (Unif, Exp, Gamma, Normal, 以及由逆变换生成的任意分布). 输出: support + 参数化 + 归一 + 记忆对象.
3. **数字特征与联合结构** (§2.4–2.6): 期望 → LOTUS → 矩/方差; 随机向量 → 联合/边缘; 独立 → 协方差 → 卷积. 输出: 线性性 (无条件)、Var 和公式 (有条件)、卷积.
4. **极限定理** (§2.7–2.8): MGF 是"识别分布"的机器; Markov/Chebyshev 把矩变成尾概率界; WLLN 说平均收敛到均值, CLT 说波动的尺度是 $\sqrt{n}$ 且极限是正态.

**与前后章关系**

| 关系 | 内容 |
|---|---|
| 前接 Ch1 | $P(X\in B)$ 定义回 Ch1 的事件概率; CDF 五性质全是概率连续性的推论 (`Part01` T14) |
| Ch3 | 条件分布/条件期望 = 本章联合分布 + 密度比; 变换 (Jacobian) = 本章 CDF 法的系统化; 全方差公式 = 本章 Var 的分解 |
| Ch4 | 转移概率是条件 PMF; 平稳分布是"$P$ 的左特征向量"; 分支过程的 PGF 与本章 MGF 同源 |
| Ch5 `[范围外]` | Poisson 过程把本章的 Exp/Gamma 解释为等待时间; 本次 final 不考, 只在本章作"动机"一句带过 |

**建议阅读顺序**

§0 → §1 D1–D3 → §2 T1 → §3 表 A 前四行 → §1 D4–D9 → §2 T2 → §1 D10–D14 → §2 T3–T6 → 题解 §1 A3, A17 → §1 D15–D17 → §2 T7–T9 → 题解 §1 A1–A2, A4–A7 → §1 D18–D21 → §2 T10–T15 → 题解 §1 A8, A10, A16 → §1 D22–D24 → §2 T16 → 题解 §1 A9 → §1 D25 → §2 T17–T19 → 题解 §1 A11 → §1 D26–D27 → §2 T20–T23 → 题解 §1 A12–A13 → §5.

- 技巧与完整例题: 见 [Part02 题解思路](<Part02 Ch02 随机变量、分布与极限定理 题解思路.md>) §1 A1–A17; 本文不写技巧.

**一句话**: 本章只做三件事 —— **把概率搬到数轴上** (CDF/PMF/PDF)、**算它的平均与波动** (LOTUS/方差/协方差)、**在 $n\to\infty$ 时看它稳定到哪** (WLLN/CLT). 分布族表与 MGF 表是唯一需要硬背的东西.

---

## 1. 定义

### D1. 随机变量 (random variable) — `Def 2.1.1`

- **定义**: 设 $(S,\mathcal{F},P)$ 为概率空间. 本讲义把**实值随机变量**直接定义为函数
  $$X:S\longrightarrow\mathbb{R},\qquad \omega\mapsto X(\omega).$$
  对任意 $B\subseteq\mathbb{R}$, 记事件
  $$\{X\in B\}:=\{\omega\in S: X(\omega)\in B\},\qquad P(X=x):=P\bigl(\{\omega:X(\omega)=x\}\bigr).$$
- **直觉**: $X$ 是"给每个可能世界贴一个数字标签"的规则. 概率本来住在 $S$ 上, $X$ 把它**前推 (push forward)** 到 $\mathbb{R}$ 上: 数值 $x$ 的概率 = 所有被贴上标签 $x$ 的结果的概率之和. 之后所有问题都变成实数轴上的问题.
- **原文例**: `Ex 2.1.3` 两次公平抛硬币, $S=\{HH,HT,TH,TT\}$, $X=$ 正面数: $X(HH)=2$, $X(HT)=X(TH)=1$, $X(TT)=0$. `Ex 2.1.4` 剪绳: $X(\omega)=\omega$ (剪点), $L(\omega)=\min\{\omega,1-\omega\}$ (较短段长). 两个不同的 $X$ 可以定义在同一 $S$ 上, 这个问题因此有意义: $L=g(X)$ 且 $L\sim\mathrm{Unif}[0,1/2]$ (讲义补算).
- **易错**:
  - **$X$ 是函数不是数**. 写 "let $X=2$" 是口语, 严格写法是 $\{X=2\}$ 这个事件.
  - $P(X=x)$ 在连续情形恒为 0, 故**不能用单点概率比较两个连续分布** (§2.1.2 的用意).
  - `Rem 2.1.2` `了解`: 测度论要求 $\{X\le x\}\in\mathcal{F}$ 对一切 $x$ 成立 (可测性). 本课省略, 但"$\{X\in B\}$ 是事件"这一步在写证明时必须成立, 否则 $P(X\in B)$ 无定义.
  - 同一个 $X$ 可以既不是离散也不是连续 (混合型), 本课主要考纯离散 / 纯连续两支.

### D2. 累积分布函数 (cumulative distribution function, c.d.f.) — `Def 2.1.6`

- **定义**:
  $$F_X(x):=P(X\le x),\qquad x\in\mathbb{R}.$$
- **直觉**: $F_X$ 是"累积到 $x$ 为止的概率质量". 它记录**每一个左半直线** $(-\infty,x]$ 的概率, 因而（由可数可加性）记录所有区间和 Borel 集的概率 —— 这是 CDF 成为"分布的完整身份证"的原因.
- **基本换算**:
  $$P(a<X\le b)=F_X(b)-F_X(a),\qquad P(a\le X\le b)=F_X(b)-F_X(a-),\qquad P(X=x)=F_X(x)-F_X(x-).$$
- **原文例**: `Ex 2.1.8` 两次抛硬币正面数: $P(X=0)=1/4$, $P(X=1)=1/2$, $P(X=2)=1/4$, 故
  $$F_X(x)=\begin{cases}0,&x<0,\\ \tfrac14,&0\le x<1,\\ \tfrac34,&1\le x<2,\\ 1,&x\ge2.\end{cases}$$
  右连续阶梯函数, 跳跃高度 = 点质量.
- **易错**:
  - 区间公式三种版本别混: 左闭右开用 $F(b-)-F(a-)$, 左开右闭用 $F(b)-F(a)$, 全闭用 $F(b)-F(a-)$.
  - CDF **不一定连续, 也不一定可微**: 离散型是阶梯, 连续型才连续; 混合型既有跳跃又有连续段.
  - $F_X$ 单调 ⇒ 至多可数个跳跃点, 故"几乎处处连续".

### D3. 离散随机变量与概率质量函数 (discrete random variable and p.m.f.) — `Def 2.1.9`

- **定义**: 若 $X$ 取值于有限集或可数无限集, 称 $X$ **离散 (discrete)**. 其**概率质量函数**为
  $$p_X(x):=P(X=x).$$
- **三条性质** (原文紧接定义列出): 若取值为 $x_1,x_2,\ldots$, 则
  $$p_X(x_i)\ge0,\qquad \sum_i p_X(x_i)=1,\qquad F_X(b)=\sum_{x_i\le b}p_X(x_i),$$
  反之 $p_X(x)=F_X(x)-F_X(x-)$.
- **原文例**: `Ex 2.1.5` 两颗公平骰子: $X=$ 点数和, $P(X=2)=P(\{(1,1)\})=1/36$; $Y=$ 显示 3 的骰子个数, $P(Y=2)=P(\{(3,3)\})=1/36$, $P(Y=0)=(5/6)^2=25/36$. 对照: 连续型 (如剪点 $X\sim\mathrm{Unif}[0,1]$) 有 $P(X=x)=0$ 对每个 $x$, 但信息在区间上, 见 `Ex 2.1.4` 与 §1 D10.
- **直觉**: 离散型的全部信息就是"每点多少质量". CDF 是它的**累加**, PMF 是 CDF 的**跳跃**; 二者一一对应.
- **易错**:
  - 求和范围是 **support** (支撑集), 写 $\sum_{x}$ 时若漏掉"$x$ 取哪些值"就会算错归一.
  - 无限 support 时 $\sum_i p_X(x_i)=1$ 是**级数收敛**的要求, 不是自动的.
  - PMF 可以大于 1 (如 $P(X=0)=0.9$), 概率本身仍 $\le1$; 混淆点来自"密度也常 $>1$".

### D4. 伯努利分布 (Bernoulli distribution) — `Def 2.2.1`

- **定义**: 参数 $p\in[0,1]$, 记 $X\sim\mathrm{Bernoulli}(p)$:
  $$P(X=1)=p,\qquad P(X=0)=1-p.$$
- **直觉**: 一次成败试验的指示. 它是本章所有离散分布的"原子".
- **原文例**: `Ex 2.4.2` $EX=1\cdot p+0\cdot(1-p)=p$; $\mathrm{Var}(X)=p(1-p)$ (本文补, 用 §2 T8).
- **矩**: $EX=p$, $\mathrm{Var}(X)=p(1-p)$ (与 D5 指示变量同一条).
- **易错**: 值域是 $\{0,1\}$ 而不是 $\{1,2\}$; 若题目用 $\{1,-1\}$ 编码, 期望与方差都要重算 (见 `Ex 2.6.6` 的 $X$).

### D5. 指示随机变量 (indicator random variable) — `Def 2.2.2`

- **定义**: 对事件 $A$,
  $$\mathbf{1}_A(\omega)=\begin{cases}1,&\omega\in A,\\ 0,&\omega\notin A.\end{cases}$$
  结论: $\mathbf{1}_A\sim\mathrm{Bernoulli}(P(A))$, 且 $E[\mathbf{1}_A]=P(A)$.
- **直觉**: 把"是否发生"这个逻辑问题翻译成 $0/1$ 数, 于是**计数 = 求和**, 期望 = 概率. 这是全章最高频的技巧 (题解 §1 A6, A7, A14).
- **矩**: $E[\mathbf{1}_A]=P(A)$, $\mathrm{Var}(\mathbf{1}_A)=P(A)(1-P(A))$ (即 Bernoulli$(P(A))$).
- **易错**: $\mathbf{1}_A$ 与 $A$ 是不同对象 ($A$ 是集合); $\mathbf{1}_{A\cap B}=\mathbf{1}_A\mathbf{1}_B$ 但 $\mathbf{1}_{A\cup B}\ne\mathbf{1}_A+\mathbf{1}_B$ (除非互斥). 该乘积恒等式是算 $E[XY]$ 的常用入口.

### D6. 二项分布 (binomial distribution) — `Def 2.2.3`

- **定义**: $n$ 次**独立**伯努利试验, 每次成功概率 $p$; $X=$ 成功次数. 记 $X\sim\mathrm{Bin}(n,p)$:
  $$P(X=k)=\binom{n}{k}p^k(1-p)^{n-k},\qquad k=0,1,\ldots,n.$$
- **结构**: 选 $k$ 个位置成功 ($\binom{n}{k}$ 种), 每个指定图案的概率都是 $p^k(1-p)^{n-k}$.
- **矩**: $EX=np$, $\mathrm{Var}(X)=np(1-p)$ (可写作 $X=\sum_{i=1}^n X_i$ 后用 T14; 也可直接二项式求和).
- **Poisson 极限**: 若 $np_n\to\lambda\in(0,\infty)$, 则 $P(X_n=k)\to e^{-\lambda}\lambda^k/k!$, 即 $X_n\Rightarrow\mathrm{Poisson}(\lambda)$; 证明见 §2 T2.
- **原文例**: `Ex 2.4.3` 直接求和证 $EX=np$: 提出 $np$, 把剩下的和凑成 $n-1$ 次二项全和 $=1$.
- **易错**: 独立性与"同一 $p$"缺一不可; $n$ 固定而 $k$ 变动时不要漏端点 $k=0,n$; Poisson 极限要求 $np_n\to\lambda$ 而不是 $p_n\to0$ 单独成立.

### D7. 几何分布 (geometric distribution) — `Def 2.2.4`

- **定义**: $X=$ 取得**首次成功**所需的试验次数 (从 1 起). 记 $X\sim\mathrm{Geom}(p)$:
  $$P(X=k)=(1-p)^{k-1}p,\qquad k=1,2,\ldots$$
- **矩**: $EX=1/p$, $\mathrm{Var}(X)=(1-p)/p^2$ (`Tut04` Q2; 几何级数求导或首步递推).
- **记忆**: 前 $k-1$ 次全失败, 第 $k$ 次成功.
- **无记忆性**: 对 $n,k\ge1$, $P(X=n+k\mid X>k)=P(X=n)$; 证明见 §2 T25.
- **原文例**: `Tut03` Q4 (无记忆性, 见上).
- **易错**: **约定冲突**是本条最大陷阱. 本课用"试验次数, 从 1 起"; 若改用"首次成功前的失败次数, 从 0 起", 则 PMF 为 $(1-p)^k p$, $EX=(1-p)/p$, 方差不变. 做题先看题目定义的是哪一个, 答案差 1.

### D8. 负二项分布 (negative binomial distribution) — `Def 2.2.5`

- **定义**: $X=$ 取得**第 $r$ 次成功**所需的试验次数. 记 $X\sim\mathrm{NegBin}(r,p)$, $X\in\{r,r+1,\ldots\}$:
  $$P(X=k)=\binom{k-1}{r-1}p^{r}(1-p)^{k-r},\qquad k\ge r.$$
- **结构**: 前 $k-1$ 次里恰有 $r-1$ 次成功 (位置任选), **第 $k$ 次必须是第 $r$ 次成功**. 等价地 $X=\sum_{j=1}^{r}G_j$, $G_j$ 独立同 $\mathrm{Geom}(p)$.
- **矩**: $EX=r/p$, $\mathrm{Var}(X)=r(1-p)/p^2$ (`Tut04` Q2).
- **可加性**: 独立 $\mathrm{NegBin}(r_i,p)$ 之和 $\sim\mathrm{NegBin}(\sum_i r_i,p)$ (由 $r$ 个独立 Geom 之和的表示).
- **原文例**: `Tut03` Q2 直接算 PMF; `HW03` Q1 求两个独立几何之和的 PMF (即 NegBin$(2,p)$ 的卷积验证).
- **易错**: 组合数写 $\binom{k-1}{r-1}$ 而不是 $\binom{k}{r}$; 指数是 $p^{r}(1-p)^{k-r}$; $k$ 的下界是 $r$ 不是 0.

### D9. 泊松分布 (Poisson distribution) — `Def 2.2.6`

- **定义**: 参数 $\lambda>0$, 记 $X\sim\mathrm{Poisson}(\lambda)$:
  $$P(X=k)=e^{-\lambda}\frac{\lambda^{k}}{k!},\qquad k=0,1,2,\ldots$$
- **直觉**: "固定时间 / 区域内稀有事件计数". 归一性来自 $e^{\lambda}=\sum_k\lambda^k/k!$.
- **矩**: $EX=\mathrm{Var}(X)=\lambda$ (原文 `Ex 2.7.5` 用 MGF 证; 也可用 $E[X(X-1)]=\lambda^2$).
- **可加性**: 独立 $X_i\sim\mathrm{Poisson}(\lambda_i)$ ⇒ $\sum_iX_i\sim\mathrm{Poisson}(\sum_i\lambda_i)$ (`Ex 2.7.6`).
- **Poisson 极限**: 是二项分布在 $n\to\infty$, $p\to0$, $np\to\lambda$ 下的极限 (结论见 §1 D6; 证明 §2 T2).
- **MGF**: $M_X(t)=\exp(\lambda(e^t-1))$ (`Ex 2.7.5`).
- **原文例**: `Ex 2.7.6` 独立 Poisson 之和仍 Poisson (参数相加); `Test01 with solution` Q6 的泊松混合.
- **易错**: $\lambda$ 既是均值又是方差, 不能只记一个; 求 $E[X(X-1)]$ 时用 $\lambda^2$ 比展开 $E[X^2]$ 快; 与二项的关系是**极限**不是等式 (§1 D6; 证明 §2 T2).

### D10. 连续随机变量与概率密度函数 (continuous random variable and p.d.f.) — `Def 2.3.1`

- **定义**: 若存在非负可积函数 $f_X:\mathbb{R}\to[0,\infty)$ 使
  $$F_X(x)=P(X\le x)=\int_{-\infty}^{x}f_X(u)\,du,$$
  则称 $X$ **连续**, $f_X$ 为**概率密度函数 (p.d.f.)**.
- **核心预警** (原文原话): **密度本身不是概率**. 概率由积分得到:
  $$P(a<X\le b)=\int_a^b f_X(u)\,du,\qquad P(x<X\le x+\Delta x)\approx f_X(x)\,\Delta x.$$
- **直觉**: $f_X(x)$ 是"单位长度上的概率密度", 量纲是 1/长度; 只有乘上长度才是概率. 所以 $f_X(x)=3$ 完全合法.
- **易错**:
  - $f_X$ 可以 $>1$, 可以无界, 可以不连续; 唯一硬约束是 $f\ge0$ 且 $\int f=1$ (`Prop 2.3.2`).
  - $P(X=x)=0$ 对每个固定 $x$ 成立, 故 $P(a<X<b)=P(a\le X\le b)$; 但**不能**由此说 $\{X=x\}$ 不可能 —— 它是零概率事件.
  - 写答案必须给 **support** (如 "$f_X(x)=\lambda e^{-\lambda x}$ for $x\ge0$, $0$ otherwise"), 漏 support 是常见扣分点.
  - $F_X'(x)=f_X(x)$ 只在 $F_X$ 可微点成立 (在跳跃点 / 尖点不成立).

### D11. 均匀分布 (uniform distribution) — `Def 2.3.3`

- **定义**: $a<b$, 记 $X\sim\mathrm{Unif}[a,b]$:
  $$f_X(x)=\begin{cases}\dfrac{1}{b-a},&a\le x\le b,\\[4pt] 0,&\text{otherwise},\end{cases}\qquad F_X(x)=\begin{cases}0,&x<a,\\[2pt]\dfrac{x-a}{b-a},&a\le x\le b,\\[4pt] 1,&x>b.\end{cases}$$
- **矩**: $EX=\frac{a+b}{2}$, $\mathrm{Var}(X)=\frac{(b-a)^2}{12}$ (`Tut04` Q2).
- **直觉**: "在 $[a,b]$ 上均匀" = 概率 = 长度比. 所有连续分布的构造 (逆变换采样) 都以 $\mathrm{Unif}[0,1]$ 为原料.
- **原文 / 讲义例**: `Ex 2.1.4` 剪绳中 $L\sim\mathrm{Unif}[0,1/2]$; `Ex 2.6.7` 两个独立 $\mathrm{Unif}[0,1]$ 之和给出三角密度; `Tut05` Q3 用 $[0,1]$ 上独立均匀造 $W=XY$.
- **易错**: 端点取不取不影响积分, 但写 CDF 时要保持右连续 (在 $x=a$ 取 0, $x=b$ 取 1); 不要把 $\mathrm{Unif}\{1,\ldots,N\}$ (离散) 与 $\mathrm{Unif}[a,b]$ (连续) 混用.

### D12. 指数分布 (exponential distribution) — `Def 2.3.5`

- **定义**: 速率 $\lambda>0$, 记 $X\sim\mathrm{Exp}(\lambda)$:
  $$f_X(x)=\lambda e^{-\lambda x}\ (x\ge0),\qquad F_X(x)=\begin{cases}0,&x<0,\\ 1-e^{-\lambda x},&x\ge0.\end{cases}$$
  生存函数 (survival function): $P(X>x)=e^{-\lambda x}$.
- **矩**: $EX=1/\lambda$, $\mathrm{Var}(X)=1/\lambda^2$ (`Tut04` Q2); MGF $M_X(t)=\lambda/(\lambda-t)$, $t<\lambda$.
- **无记忆性**: $P(X>s+t\mid X>s)=P(X>t)$ 对 $s,t\ge0$; 证明见 §2 T25.
- **可加性**: $n$ 个独立 $\mathrm{Exp}(\lambda)$ 之和 $\sim\mathrm{Gamma}(n,\lambda)$ (见 D13).
- **直觉**: 无记忆的连续等待时间; 是 $\mathrm{Gamma}(1,\lambda)$, 也是 Poisson 过程首次事件的等待时间 (`[范围外]` 的 Ch5 只作动机).
- **原文例**: `Tut03` Q4 (无记忆性, 见上).
- **易错**: $\lambda$ 是**速率 (rate)** 不是尺度; 有的书用均值 $\beta=1/\lambda$ 参数化, 公式差一个倒数. 本课一律 $\mathrm{Exp}(\lambda)$ = rate $\lambda$.

### D13. 伽马分布 (gamma distribution) — `Def 2.3.6`

- **定义**: 形状 $\alpha>0$, 速率 $\lambda>0$, 记 $X\sim\mathrm{Gamma}(\alpha,\lambda)$:
  $$f_X(x)=\frac{\lambda^{\alpha}}{\Gamma(\alpha)}x^{\alpha-1}e^{-\lambda x},\quad x>0,\qquad \Gamma(\alpha)=\int_0^\infty e^{-u}u^{\alpha-1}\,du.$$
- **性质** `[拓展]` (原文只给定义, 但计算必用): $\Gamma(\alpha+1)=\alpha\Gamma(\alpha)$, $\Gamma(n)=(n-1)!$, $\Gamma(1/2)=\sqrt{\pi}$.
- **矩**: $EX=\alpha/\lambda$, $\mathrm{Var}(X)=\alpha/\lambda^2$ (`Tut04` Q2).
- **可加性**: 独立 $\mathrm{Gamma}(\alpha_i,\lambda)$ 之和 $\sim\mathrm{Gamma}(\sum_i\alpha_i,\lambda)$; 特别 $\alpha\in\mathbb{N}$ 时 $X$ 是 $\alpha$ 个独立 $\mathrm{Exp}(\lambda)$ 之和 (Ch5 的 Poisson 过程把它解释为第 $\alpha$ 次事件的等待时间, `[范围外]`).
- **原文例**: `Tut06` Q3(b) $n$ 个 i.i.d. $\mathrm{Exp}(\lambda)$ 之和 $\sim\mathrm{Gamma}(n,\lambda)$, 可用密度卷积或 MGF $(\lambda/(\lambda-t))^n$ 证.
- **易错**: 归一常数是 $\lambda^\alpha/\Gamma(\alpha)$ 不是 $\lambda^\alpha\Gamma(\alpha)$; 指数是 $x^{\alpha-1}$; 参数顺序 "先 shape 后 rate".

### D14. 正态分布 (normal distribution) — `Def 2.3.7`

- **定义**: 均值 $\mu\in\mathbb{R}$, 方差参数 $\sigma^2>0$, 记 $X\sim N(\mu,\sigma^2)$:
  $$f_X(x)=\frac{1}{\sqrt{2\pi}\,\sigma}\exp\Bigl(-\frac{(x-\mu)^2}{2\sigma^2}\Bigr),\qquad x\in\mathbb{R}.$$
  标准正态 $Z\sim N(0,1)$ 记
  $$\varphi(x)=\frac{1}{\sqrt{2\pi}}e^{-x^2/2},\qquad \Phi(x)=\int_{-\infty}^{x}\varphi(u)\,du.$$
  缩放关系: $f_X(x)=\frac{1}{\sigma}\varphi\bigl(\frac{x-\mu}{\sigma}\bigr)$.
- **矩**: $EX=\mu$ (`Ex 2.4.4`), $\mathrm{Var}(X)=\sigma^2$ (`Ex 2.4.10`), MGF $e^{\mu t+\sigma^2t^2/2}$.
- **标准化 / 仿射**: $Z=(X-\mu)/\sigma\sim N(0,1)$; $aX+b\sim N(a\mu+b,a^2\sigma^2)$ (证明 §2 T6).
- **可加性**: 独立 $N(\mu_i,\sigma_i^2)$ 之和 $\sim N(\sum_i\mu_i,\sum_i\sigma_i^2)$ (证明 §2 T16).
- **归一化**: $\int_{\mathbb{R}}\varphi(x)\,dx=1$ (证明 §2 T5).
- **对称性** `[拓展]`: $\Phi(-x)=1-\Phi(x)$; 分位数 $z_{1-\alpha}=-z_\alpha$. 查表题几乎都要用.
- **原文例**: `Prop 2.3.8` 归一化 (高斯积分); `Prop 2.3.9` 仿射仍正态; `Thm 2.6.8` / `Ex 2.7.7` 独立和仍正态; `Tut05` Q4 $X+Y$ 与 $X-Y$ 独立 (同方差时).
- **易错**:
  - 第二个参数是**方差** $\sigma^2$, 不是标准差; 写 $N(\mu,\sigma)$ 是错的.
  - 正态没有初等 CDF, 只能写 $\Phi$; 但对称性可把负半轴化到正半轴.
  - "正态 + 不相关 ⇒ 独立" 只在**联合正态**下成立, 一般随机变量不成立 (题解 §1 A9).

### D15. 期望 (expectation) — `Def 2.4.1`

- **定义**: 离散时 $EX=\sum_x x\,p_X(x)$; 连续时 $EX=\int_{-\infty}^{\infty}x f_X(x)\,dx$; 要求"和 / 积分**良定义**" (即绝对收敛).
- **直觉**: 期望是"重复试验的经验平均"的极限对象: 若 $x$ 出现的频率 $\approx Np_X(x)$, 则 $\bar X_N\approx\sum_x x\,p_X(x)$ (原文 §2.4.1 的动机段).
- **良定义的含义**: $\int\lvert x\rvert f_X(x)\,dx<\infty$ 才叫 $EX$ 存在; 否则 $EX$ **未定义** (不是 $+\infty$, 也不是 0).
- **原文例**: `Ex 2.4.2` Bernoulli; `Ex 2.4.3` Binomial 直接求和; `Ex 2.4.4` Normal 用对称性.
- **反例** (§2.4 末 "Moments need not exist"): 标准 Cauchy 密度 $f_X(x)=\frac{1}{\pi(1+x^2)}$ 有 $\int x^2 f=\infty$, 且 $\int\lvert x\rvert f=\infty$, 故 $EX$ 与 $\mathrm{Var}(X)$ 都不存在. **不要写 $EX=0$** (虽然被积函数是奇函数).
- **易错**: $E[g(X)]\ne g(EX)$ (除非 $g$ 仿射); 期望存在性与"分布对称"是两件事, 对称 + 绝对可积才给 0.

### D16. 矩 (moments) — `Def 2.4.6`

- **定义**: 第 $k$ 阶**原点矩**: $E[X^{k}]$; 第 $k$ 阶**中心矩 (central moment)**: $E[(X-EX)^{k}]$.
- **常见**: $k=1$ 原点矩 = 均值; $k=2$ 中心矩 = 方差; $k=3$ 中心矩 = 偏度 (skewness) 的原料 `[拓展]`; $k=4$ = 峰度 `[拓展]`.
- **直觉**: 矩是分布的"指纹". 若 MGF 在 0 附近有限, 则全部矩有限且被 MGF 的 Taylor 系数决定 (`Prop 2.7.4`).
- **易错**: 高阶矩存在 ⇒ 低阶矩存在 (Lyapunov 不等式), 反之不然 (Cauchy 一阶都不存在); 混合矩 $E[XY]$ 是联合量, 不属于单变量矩.

### D17. 方差与标准差 (variance and standard deviation) — `Def 2.4.7`

- **定义**:
  $$\mathrm{Var}(X):=E\bigl[(X-EX)^2\bigr],\qquad \mathrm{SD}(X):=\sqrt{\mathrm{Var}(X)}.$$
- **直觉**: 围绕均值的平均平方偏离. 平方使正负偏离都计正, 且对大数据更敏感. SD 与 $X$ 同量纲, 故报"波动"时用 SD, 做代数时用 Var.
- **基本事实**: $\mathrm{Var}(X)\ge0$; $\mathrm{Var}(X)=0\iff X$ 几乎必然为常数.
- **原文例**: `Ex 2.4.10` 正态方差 $\sigma^2$; `Tut06` Q2 样本均值方差 $\sigma^2/n$; `Tut06` Q1 hat check 方差 $=1$.
- **易错**: 单位问题 —— $\mathrm{Var}(aX)=a^2\mathrm{Var}(X)$ 而不是 $a\mathrm{Var}(X)$; 标准差先开方再比较.

### D18. 随机向量 (random vector) — `Def 2.5.1`

- **定义**: 若 $X_1,\ldots,X_d$ 定义在**同一**概率空间上, 则
  $$\mathbf{X}=(X_1,\ldots,X_d):S\longrightarrow\mathbb{R}^{d}$$
  称为**随机向量**, 其分量称为**联合分布 (jointly distributed)** 的.
- **直觉**: 一次实验同时记录多个数值 (身高 + 体重). 关键点: 分量之间可以有任意依赖, "联合"比"各自边缘"信息更多.
- **原文例**: `Ex 2.5.2` 五名球员的身高体重表: $P(H\ge175)=3/5$, $P(W\ge70)=2/5$, 但 $P(H\ge175,W\ge70)=1/5$. **边缘概率不决定联合概率**.
- **易错**: 两个边缘分布相同不代表联合分布相同; 也不能只用两个边缘去算 $P(X+Y>c)$ 之类的联合事件.

### D19. 联合累积分布函数 (joint c.d.f.) 与边缘 c.d.f. — `Def 2.5.3`

- **定义**:
  $$F_{X,Y}(x,y):=P(X\le x,\ Y\le y);\qquad F_{X_1,\ldots,X_d}(x_1,\ldots,x_d):=P(X_1\le x_1,\ldots,X_d\le x_d).$$
- **边缘恢复**: 令另一坐标趋于 $+\infty$:
  $$F_X(x)=\lim_{y\to\infty}F_{X,Y}(x,y),\qquad F_Y(y)=\lim_{x\to\infty}F_{X,Y}(x,y).$$
- **直觉**: 联合 CDF 记录"左下矩形"的概率; 所有矩形的概率都可以由它加减得到.
- **易错**: **反向不成立** —— $F_X$ 与 $F_Y$ 不能唯一确定 $F_{X,Y}$ (原文明确; `Ex 2.5.2` 是数值反例). 考试若要求联合分布, 必须给联合信息 (联合密度 / 联合 PMF / 独立 + 边缘).

### D20. 联合 p.m.f. 与矩形公式 — `Def 2.5.4`

- **定义**: 若 $(X,Y)$ 取值于 $\mathbb{R}^2$ 的有限 / 可数子集, 则
  $$p_{X,Y}(x,y):=P(X=x,\ Y=y).$$
- **边缘**: $p_X(x)=\sum_y p_{X,Y}(x,y)$, $p_Y(y)=\sum_x p_{X,Y}(x,y)$; 且
  $$F_{X,Y}(x,y)=\sum_{u\le x}\sum_{v\le y}p_{X,Y}(u,v).$$
- **矩形公式** (点质量须用左极限):
  $$P(x_1\le X\le x_2,\ y_1\le Y\le y_2)=F_{X,Y}(x_2,y_2)-F_{X,Y}(x_1-,y_2)-F_{X,Y}(x_2,y_1-)+F_{X,Y}(x_1-,y_1-).$$
- **原文例**: `Tut05` Q1 用部分分式定常数 $C=2$, 再切片求 $U=X+Y$ 与 $V=X-Y$ 的 PMF.
- **易错**: 二维容斥符号是 $+-+-$; 忘记左极限会把"开边界"算重; 求和顺序 (先固定 $x$ 还是先固定 $u=x+y$) 影响可算性.

### D21. 联合 p.d.f. 与边缘密度 — `Def 2.5.5`

- **定义**: 若存在非负函数 $f_{X,Y}$ 使
  $$F_{X,Y}(x,y)=\int_{-\infty}^{x}\int_{-\infty}^{y}f_{X,Y}(u,v)\,dv\,du,$$
  则称 $X,Y$ **联合连续 (jointly continuous)**, $f_{X,Y}$ 为联合 p.d.f. 对充分正则的 $B\subseteq\mathbb{R}^2$:
  $$P\bigl((X,Y)\in B\bigr)=\iint_B f_{X,Y}(x,y)\,dx\,dy.$$
- **边缘密度**:
  $$f_X(x)=\int_{-\infty}^{\infty}f_{X,Y}(x,y)\,dy,\qquad f_Y(y)=\int_{-\infty}^{\infty}f_{X,Y}(x,y)\,dx;$$
  二阶可微时 $f_{X,Y}(x,y)=\dfrac{\partial^2}{\partial x\,\partial y}F_{X,Y}(x,y)$.
- **原文例**: `HW02` Q5 单位圆盘上均匀: 常数 $C=1/\pi$, 边缘 $f_X(x)=\frac{2}{\pi}\sqrt{1-x^2}$; `HW03` Q3 $f=1/x$ on $0\le y\le x\le1$ 的边缘.
- **`Rem 2.5.6` 连续边缘不给联合密度** `了解`: $X\sim\mathrm{Unif}[0,1]$, $Y=X$. 两个边缘都连续, 但 $(X,Y)$ 集中在对角线 (二维面积 0). 若存在联合密度, 则 $P(X=Y)=\iint_{\{x=y\}}f=0$, 而实际 $P(X=Y)=1$, 矛盾.
- **易错**: 边缘密度不是"把联合密度在另一个变量上取值"; 积分上下限由 support 决定 (圆盘题的关键); 联合连续 ⇒ 每个边缘连续, 但反之不成立 (上条).

### D22. 两个随机变量的独立性 (independence) — `Def 2.6.1`

- **定义**: 称 $X$ 与 $Y$ **独立**, 记 $X\perp\!\!\!\perp Y$, 若
  $$P(X\in A,\ Y\in B)=P(X\in A)\,P(Y\in B)$$
  对一切适当集合 $A,B\subseteq\mathbb{R}$ 成立.
- **充分判据**: 只需检验左半直线:
  $$X\perp\!\!\!\perp Y\iff F_{X,Y}(x,y)=F_X(x)F_Y(y)\ \ \text{对一切 }x,y\in\mathbb{R}.$$
  离散 / 联合连续时分别等价于
  $$p_{X,Y}(x,y)=p_X(x)p_Y(y),\qquad f_{X,Y}(x,y)=f_X(x)f_Y(y)\ \text{a.e.}$$
- **结构性质** (原文未证): 若 $X_1,\ldots,X_n$ 独立, 则对不交指标组
  $$g(X_1,\ldots,X_k)\perp\!\!\!\perp h(X_{k+1},\ldots,X_n)$$
  只要函数良定义. 更一般地, $X_1,\ldots,X_n$ **独立** 指联合分布 = 边缘之积 (所有子集族都要满足, 参见 `Part01` D9).
- **直觉**: 独立性 = "知道 $X$ 不改变 $Y$ 的概率". 数学上就是**联合分布因子化**.
- **易错**:
  - 判据要用**所有** $(x,y)$, 只验证几个点不算证明.
  - $f_{X,Y}=f_Xf_Y$ 只需 **a.e.** 成立 (改动零测集不影响分布).
  - 独立 ⇒ 不相关 (§2.6.2) 但反之不然; 相互独立 ≠ 两两独立 (`Part01` T11).
  - 独立性的乘积要求**联合**分布, 只有边缘无法判断.

### D23. 协方差 (covariance) — `Def 2.6.3`

- **定义**: 对二阶矩有限的 $X,Y$:
  $$\mathrm{Cov}(X,Y):=E\bigl[(X-EX)(Y-EY)\bigr]=E[XY]-EX\,EY.$$
- **性质**: 对称 $\mathrm{Cov}(X,Y)=\mathrm{Cov}(Y,X)$; $\mathrm{Cov}(X,X)=\mathrm{Var}(X)$; 双线性:
  $$\mathrm{Cov}(aX+b,\ cY+d)=ac\,\mathrm{Cov}(X,Y).$$
- **直觉**: 协方差度量"两个变量是否同向偏离均值". 正 = 同向, 负 = 反向, 0 = 线性无关 (仅此而已).
- **易错**: 协方差有量纲 ($X$ 与 $Y$ 的单位乘积), 故大小不可直接比较; 相关系数 $\rho=\mathrm{Cov}/(\sigma_X\sigma_Y)\in[-1,1]$ `[拓展]` 才是无量纲的.

### D24. 不相关 (uncorrelated) — `Def 2.6.5`

- **定义**: 若 $\mathrm{Cov}(X,Y)=0$, 称 $X,Y$ **不相关**.
- **逻辑关系**: 二阶矩存在时, 独立 ⇒ 不相关 (由 T13); **反之不成立**.
- **原文反例 `Ex 2.6.6`**: $P(X=-1)=P(X=0)=P(X=1)=1/3$, $Y=\mathbf{1}_{\{X=0\}}$. 则 $EX=0$, $EY=1/3$, $E[XY]=0$, 故 $\mathrm{Cov}(X,Y)=0$; 但 $Y$ 是 $X$ 的确定性函数, 且
  $$P(X=0,Y=0)=0\ne\tfrac13\cdot\tfrac23=P(X=0)P(Y=0).$$
- **直觉**: 协方差只探测**线性**关联. $Y=X^2$ 这类对称的非线性依赖协方差为 0, 但完全相依.
- **易错**: "不相关" 不能推出独立 (除联合正态等特例); 用 $E[XY]=EX\,EY$ 判独立是逻辑错误 —— 它只是独立的**必要条件**.

### D25. 矩母函数 (moment generating function, m.g.f.) — `Def 2.7.1`

- **定义**:
  $$M_X(t):=E[e^{tX}],$$
  只对那些使期望有限的 $t\in\mathbb{R}$ 有定义. 离散 / 连续分别写成
  $$M_X(t)=\sum_x e^{tx}p_X(x),\qquad M_X(t)=\int_{-\infty}^{\infty}e^{tx}f_X(x)\,dx.$$
- **存在域**: 必含 $t=0$ ($M_X(0)=1$), 且是区间. 可以很小: $X\sim\mathrm{Exp}(\lambda)$ 时仅 $t<\lambda$ 有限; Cauchy 分布对一切 $t\ne0$ 都无有限 MGF.
- **直觉**: $e^{tX}$ 把"求矩"变成"求导", 把"独立和"变成"乘". 是分布的 Fourier/Laplace 变换版本.
- **易错**:
  - MGF 在 $t=0$ 存在是**废话** (恒为 1), 唯一性定理要求**含 0 的开区间**上有限且一致 (§2 T18).
  - 存在域必须写出 (如 "$t<\lambda$"), 否则 $M_X$ 的表达式在域外无意义.
  - MGF 不存在 $\ne$ 分布不存在; 此时可用特征函数 `[拓展]`.

### D26. 依概率收敛 (convergence in probability) — `Def 2.8.3`

- **定义**: 称 $Z_n$ **依概率收敛**到 $Z$, 记 $Z_n\xrightarrow{P}Z$, 若对每个 $\varepsilon>0$,
  $$P(\lvert Z_n-Z\rvert>\varepsilon)\longrightarrow0.$$
- **直觉**: "犯大错的概率趋于 0". 不要求逐点收敛; 允许在越来越小的概率集合上出任意大的错.
- **原文例**: `Thm 2.8.4` WLLN: $\bar X_n\xrightarrow{P}\mu$.
- **易错**: 是 $>\varepsilon$ 还是 $\ge\varepsilon$ 不影响定义 (两者等价); 但**不能**写成 "$E\lvert Z_n-Z\rvert\to0$" (那是 $L^1$ 收敛, 更强).

### D27. 依分布收敛 (convergence in distribution) — `Def 2.8.6`

- **定义**: 称 $Z_n$ **依分布收敛**到 $Z$, 记 $Z_n\xrightarrow{d}Z$, 若
  $$F_{Z_n}(x)\longrightarrow F_Z(x)$$
  在 $F_Z$ 的**每个连续点** $x$ 成立.
- **直觉**: 只看"分布的形状"趋于什么, 不要求 $Z_n$ 与 $Z$ 定义在同一空间. 因此 $Z_n\xrightarrow{d}Z$ 不能推出 $Z_n-Z\to0$.
- **关系** `[拓展]` (标准结论): $Z_n\xrightarrow{P}Z\Rightarrow Z_n\xrightarrow{d}Z$; 若 $Z$ 为常数 $c$, 则反向也成立. 反之一般不成立.
- **易错**: 必须排除 $F_Z$ 的不连续点 (否则在跳跃点可能收敛到错值, 如 $Z_n=1/n$ 与 $Z=0$ 的退化例子); 依分布收敛**不能**对任意函数取期望 ($E[g(Z_n)]\not\to E[g(Z)]$ 除非 $g$ 有界连续).

### D28. 泊松极限的"收敛"含义 `(自拟)` — `Prop 2.2.7` 的注

- 原文在 `Prop 2.2.7` 末尾写 "In particular, $X_n$ converges in distribution to $\mathrm{Poisson}(\lambda)$". 依分布收敛由 CDF 定义，**不需要** $X_n$ 与极限变量定义在同一概率空间; 本课只需理解成**逐点 PMF 收敛**:
  $$P(X_n=k)\to e^{-\lambda}\lambda^k/k!\quad(\text{每个固定 }k).$$
- **易错**: 逐点 PMF 收敛 ⇒ 依分布收敛 (离散情形), 但反过来不要求逐点; 考试用逐点即可. 不要把"依分布收敛"误写成"需要公共概率空间"。

---

## 2. 定理 / 性质

### T1. c.d.f. 的基本性质 (basic properties of a c.d.f.) — `Prop 2.1.7`

- **假设**: $F_X$ 是某随机变量 $X$ 的 c.d.f.
- **结论**:
  (i) $F_X$ 非降; (ii) $\lim_{x\to-\infty}F_X(x)=0$, $\lim_{x\to+\infty}F_X(x)=1$; (iii) $F_X$ 右连续: $F_X(x)=\lim_{h\downarrow0}F_X(x+h)$; (iv) 左极限 $F_X(x-):=\lim_{h\downarrow0}F_X(x-h)=P(X<x)$ 存在; (v) 跳跃 = 点质量: $P(X=x)=F_X(x)-F_X(x-)$.
- **证明思路**:
  1. (i) $a\le b\Rightarrow\{X\le a\}\subseteq\{X\le b\}$, 用概率单调性.
  2. (ii)(iii)(iv) 取单调事件列: $x_n\downarrow-\infty$ 时 $\{X\le x_n\}\downarrow\varnothing$; $y_n\uparrow\infty$ 时 $\{X\le y_n\}\uparrow S$; $h_n\downarrow0$ 时 $\{X\le x+h_n\}\downarrow\{X\le x\}$, $\{X\le x-h_n\}\uparrow\{X<x\}$.
  3. 对每个单调列用**概率的连续性** (`Part01` T14): $A_n\uparrow A\Rightarrow P(A_n)\to P(A)$, $A_n\downarrow A\Rightarrow P(A_n)\to P(A)$.
  4. (v) 不交分解 $\{X\le x\}=\{X<x\}\dot\cup\{X=x\}$, 相减.
- **用法 / 识别信号**: 题目给"$F$ 是某随机变量的 CDF, 求参数"时, 用 (ii) 的两个极限 + (iii) 右连续定常数; 题目给阶梯函数时, 用 (v) 读点质量.
- **反例 / 易错**: 非降 + 左右极限存在**不**保证右连续 (可构造左连续反例), 故 (iii) 是独立条件; $F_X(x-)\ne F_X(x)$ 恰在原子点.

### T2. 二项的泊松极限 (Poisson limit of the binomial law) — `Prop 2.2.7`

> 结论已写入 §1 D6 / D9; 本条只保留证明.

- **假设**: $X_n\sim\mathrm{Bin}(n,p_n)$, 且 $np_n\to\lambda\in(0,\infty)$.
- **结论**: 对每个固定 $k\ge0$,
  $$P(X_n=k)=\binom{n}{k}p_n^{k}(1-p_n)^{n-k}\longrightarrow e^{-\lambda}\frac{\lambda^{k}}{k!}.$$
  即 $X_n$ 依分布收敛到 $\mathrm{Poisson}(\lambda)$.
- **证明思路** (原文只做 $p_n=\lambda/n$, 并说一般情形同理):
  1. 写成 $P(X_n=k)=\dfrac{n(n-1)\cdots(n-k+1)}{n^{k}}\cdot\dfrac{\lambda^{k}}{k!}\cdot\Bigl(1-\dfrac{\lambda}{n}\Bigr)^{n}\cdot\Bigl(1-\dfrac{\lambda}{n}\Bigr)^{-k}$.
  2. 第一个因子 $\to1$ ($k$ 个因子, 每个 $\to1$).
  3. 第四个因子 $\to1$.
  4. 第三个因子 $\to e^{-\lambda}$ (标准极限).
  5. 相乘得 $e^{-\lambda}\lambda^k/k!$. 一般 $p_n$ 由 $np_n\to\lambda$ 把 $p_n$ 换成 $\lambda/n+o(1/n)$, 同样的四个因子仍成立.
- **用法 / 识别信号**: 题目出现"$n$ 很大, $p$ 很小, $np$ 适中" (事故数, 印刷错误数, 呼叫数) 就用 Poisson 近似; 反之若 $np_n\to0$ 或 $\to\infty$ 则极限退化.
- **反例 / 易错**: 条件 $np_n\to\lambda$ 不可换成 $p_n\to0$; 固定 $k$ 的收敛不能推出"一致"收敛, 但足以支撑依分布收敛; $\lambda$ 同时是极限的均值与方差.

### T3. 密度的基本性质 (basic properties of a density) — `Prop 2.3.2`

- **假设**: $X$ 有 p.d.f. $f_X$.
- **结论**:
  (i) $f_X(x)\ge0$ 且 $\int_{-\infty}^{\infty}f_X=1$;
  (ii) $P(X=x)=0$ 对每个固定 $x$;
  (iii) 对每个区间 $[a,b]$, $P(a\le X\le b)=\int_a^b f_X$;
  (iv) 对充分正则的 $B\subseteq\mathbb{R}$, $P(X\in B)=\int_B f_X$;
  且在 $F_X$ 可微处 $F_X'(x)=f_X(x)$.
- **证明思路**:
  1. (i) 由定义与非负性; 归一性令 $x\to\infty$ 用 T1(ii).
  2. (ii) $P(X=x)=F_X(x)-F_X(x-)$; 而 $F_X$ 由积分定义, 是连续函数, 故差为 0.
  3. (iii) 用 $\{X\le b\}=\{X\le a\}\dot\cup\{a<X\le b\}$ 与积分区间可加性.
  4. (iv) 用简单函数逼近指示函数, 再取极限 (标准测度论手续; 本课只要求会用).
  5. $F_X'=f_X$: 微积分基本定理, 在 $f_X$ 的连续点成立.
- **用法 / 识别信号**: 一切"求常数使 $f$ 成为密度"的题都用 (i); "连续型端点无所谓"用 (ii).
- **反例 / 易错**: 密度可以 $>1$ 甚至无界 (如 $\mathrm{Beta}(1/2,1/2)$ 类), 不要用"$f\le1$"当判据; (ii) 只说单点概率为 0, 不说单点不可能.

### T4. 连续可逆情形的逆变换采样 (inverse transform sampling) — `Prop 2.3.4`

- **假设**: $U\sim\mathrm{Unif}[0,1]$; $F$ 是连续且严格增的 c.d.f.; 令 $X=F^{-1}(U)$.
- **结论**: $X$ 的 c.d.f. 为 $F$, 即 $P(X\le x)=F(x)$.
- **证明思路**:
  1. 对任意 $x$: $P(X\le x)=P\bigl(F^{-1}(U)\le x\bigr)$.
  2. 因 $F$ 严格增, $F^{-1}(U)\le x\iff U\le F(x)$.
  3. 用 $P(U\le t)=t$ ($0\le t\le1$) 得 $=F(x)$. $\square$
- **`[拓展]` 广义逆 (Tut04 Q3)**: 若 $F$ 只右连续 (允许跳跃), 取 $F^{-1}(u)=\inf\{x: F(x)\ge u\}$, 则关键等价 $F^{-1}(u)\le x\iff u\le F(x)$ 仍成立, 证明一字不改. 故任意 c.d.f. 都可以由一个均匀变量生成.
- **用法 / 识别信号**: 题目问"如何用计算机生成某分布的随机数"或"证明 $F^{-1}(U)$ 与 $X$ 同分布", 先写 CDF, 再求反函数, 再套本命题.
- **反例 / 易错**: 必须确认 $F$ 连续严格增 (否则反函数多值 / 不存在); 注意 $P(U\le F(x))=F(x)$ 要求 $0\le F(x)\le1$, 这由 CDF 保证; 不能写成 $P(U\le x)$.

### T5. 高斯密度已归一 (the Gaussian density is normalized) — `Prop 2.3.8`

> 归一化事实已写入 §1 D14; 本条只保留证明.

- **假设**: $\varphi(x)=\frac{1}{\sqrt{2\pi}}e^{-x^2/2}$.
- **结论**: $\int_{-\infty}^{\infty}\varphi(x)\,dx=1$.
- **证明思路** (极坐标, 原文 5 步):
  1. 令 $I=\int_{-\infty}^{\infty}e^{-x^2/2}\,dx$; 只需证 $I=\sqrt{2\pi}$.
  2. 平方: $I^2=\iint_{\mathbb{R}^2}e^{-(x^2+y^2)/2}\,dx\,dy$.
  3. 换极坐标 $x=r\cos\theta$, $y=r\sin\theta$, $dx\,dy=r\,dr\,d\theta$.
  4. $I^2=\int_0^{2\pi}\int_0^\infty e^{-r^2/2}r\,dr\,d\theta=2\pi\bigl[-e^{-r^2/2}\bigr]_0^\infty=2\pi$.
  5. 故 $I=\sqrt{2\pi}$, 除以 $\sqrt{2\pi}$ 得 1.
- **用法 / 识别信号**: 一切正态归一化、正态矩、正态 MGF 的计算都以本积分为最后一步; 也用于"证明 $\int e^{-(ax^2+bx+c)}=1$ 型"题.
- **反例 / 易错**: $I^2$ 的二重积分必须能拆成两个独立一元积分 (Fubini); 忘记 Jacobian $r$ 会得到 $\pi\sqrt{2\pi}$ 而不是 $2\pi$.

### T6. 正态变量的仿射变换 (affine transformations of a normal variable) — `Prop 2.3.9`

> 仿射结论已写入 §1 D14; 本条只保留证明.

- **假设**: $X\sim N(\mu,\sigma^2)$, $Y=aX+b$ 且 $a\ne0$.
- **结论**: $Y\sim N(a\mu+b,\ a^2\sigma^2)$. 特别地, $Z\sim N(0,1)\Rightarrow \mu+\sigma Z\sim N(\mu,\sigma^2)$.
- **证明思路**:
  1. $a>0$ 时 $F_Y(y)=P(aX+b\le y)=F_X\bigl(\frac{y-b}{a}\bigr)$.
  2. 对 $y$ 求导: $f_Y(y)=\frac1a f_X\bigl(\frac{y-b}{a}\bigr)$.
  3. 代入 $f_X$ 并配方: 指数变为 $-\frac{(y-(a\mu+b))^2}{2a^2\sigma^2}$, 系数变为 $\frac{1}{\sqrt{2\pi}\lvert a\rvert\sigma}$.
  4. 认出这是 $N(a\mu+b,a^2\sigma^2)$ 的密度.
  5. $a<0$ 时令 $c=\frac{y-b}{a}$, 则 $F_Y(y)=P(X\ge c)=1-F_X(c-)$, 求导后出现 $\lvert a\rvert$.
- **用法 / 识别信号**: "标准化" $\frac{X-\mu}{\sigma}\sim N(0,1)$ 与"查表"都靠本命题; 线性组合 $\sum a_iX_i$ 的正态性也由它 + T16 得到.
- **反例 / 易错**: $a=0$ 时退化为常数, 不再是正态 (方差 0 的 $N(\cdot,0)$ 不是本课定义的概率分布); 系数是 $a^2\sigma^2$ 不是 $a\sigma^2$; 必须同时更新均值与方差.

### T7. 无意识统计员定律 (law of the unconscious statistician, LOTUS) — `Prop 2.4.5`

- **假设**: $g:\mathbb{R}\to\mathbb{R}$; $X$ 离散或连续.
- **结论**:
  $$E[g(X)]=\sum_x g(x)p_X(x)\quad(\text{离散}),\qquad E[g(X)]=\int_{-\infty}^{\infty}g(x)f_X(x)\,dx\quad(\text{连续}),$$
  只要和 / 积分良定义.
- **证明思路** (原文给离散版):
  1. 令 $Y=g(X)$; 先写 $EY=\sum_y y\,P(Y=y)$.
  2. 按 $g$ 的取值分组: $P(Y=y)=\sum_{x:\,g(x)=y}p_X(x)$.
  3. 代回并交换求和: $\sum_y y\sum_{x:g(x)=y}p_X(x)=\sum_x g(x)p_X(x)$.
  4. 连续版用简单函数逼近 $g$ + 单调收敛 (原文未写, 只需知道结论).
- **用法 / 识别信号**: **不要先求 $g(X)$ 的分布再算期望** —— 这是 LOTUS 的全部价值. 见 `Tut04` Q2 的矩表、`Ex 2.4.10` 的 $\int t^2\varphi(t)dt$.
- **反例 / 易错**: $E[g(X)]\ne g(EX)$; LOTUS 要求 $g$ 可测且期望存在 (如 $E[1/X]$ 在 $X$ 可取 0 时无定义); 离散版的分组要覆盖全部 support.

### T8. 方差的计算公式 (computational formula for variance) — `Prop 2.4.8`

- **假设**: $E[X^2]<\infty$.
- **结论**: $\mathrm{Var}(X)=E[X^2]-(EX)^2$.
- **证明思路**:
  1. 展开平方: $(X-EX)^2=X^2-2X\,EX+(EX)^2$.
  2. 逐项取期望 (线性性, $EX$ 是常数).
  3. $E[X^2]-2(EX)(EX)+(EX)^2=E[X^2]-(EX)^2$. $\square$
- **用法 / 识别信号**: 几乎所有方差计算都走"先算 $E[X^2]$, 再减均值平方"; 若题目已给 $E[X(X-1)]$ (Poisson), 用 $E[X^2]=E[X(X-1)]+EX$.
- **反例 / 易错**: 公式要求二阶矩有限 (Cauchy 等不适用); 常见笔误是把 $(EX)^2$ 写成 $E[X^2]$; 单位检查: 两项同量纲.

### T9. 仿射变换下的方差 (variance under affine transformations) — `Prop 2.4.9`

- **假设**: $a,b\in\mathbb{R}$, $\mathrm{Var}(X)<\infty$.
- **结论**: $\mathrm{Var}(aX+b)=a^2\mathrm{Var}(X)$, 故 $\mathrm{SD}(aX+b)=\lvert a\rvert\,\mathrm{SD}(X)$.
- **证明思路**:
  1. $E(aX+b)=aEX+b$ (线性性).
  2. $aX+b-E(aX+b)=a(X-EX)$.
  3. 平方取期望: $a^2E[(X-EX)^2]=a^2\mathrm{Var}(X)$. $\square$
- **用法 / 识别信号**: 标准化时 $\mathrm{Var}\bigl(\frac{X-\mu}{\sigma}\bigr)=1$; 单位换算 (摄氏→华氏) 时方差乘 $a^2$.
- **反例 / 易错**: 平移不改变方差 ($b$ 消失), 缩放要平方; 这条与 $E(aX+b)=aEX+b$ 一起构成"期望线性、方差不线性"的对照.

### T10. 联合 LOTUS (joint LOTUS) — `Prop 2.5.7`

- **假设**: $g:\mathbb{R}^2\to\mathbb{R}$; $(X,Y)$ 联合离散或联合连续.
- **结论**:
  $$E[g(X,Y)]=\begin{cases}\displaystyle\sum_x\sum_y g(x,y)p_{X,Y}(x,y),&\text{jointly discrete},\\[8pt] \displaystyle\iint_{\mathbb{R}^2}g(x,y)f_{X,Y}(x,y)\,dx\,dy,&\text{jointly continuous}.\end{cases}$$
  取 $g(x,y)=x+y$ 得 $E(X+Y)=EX+EY$.
- **证明思路**: 与 T7 同构 —— 令 $Z=g(X,Y)$, 按 $g$ 的取值分组, 把 $P(Z=z)$ 写成联合 PMF / 密度的和 / 积分, 再交换求和.
- **用法 / 识别信号**: 算 $E[XY]$、$E[(X+Y)^2]$、$E[\max(X,Y)]$、$E[\mathbf{1}_{\{X<Y\}}]=P(X<Y)$ (取 $g$ 为指示函数!) 都直接用联合 LOTUS.
- **反例 / 易错**: 不能把联合 LOTUS 与"边缘 LOTUS 相乘"混用 (那需要独立); 积分区域必须与 support 一致; $E[g(X,Y)]\ne g(EX,EY)$.

### T11. 期望的线性性 (linearity of expectation) — `Prop 2.5.8`

- **假设**: $X_1,\ldots,X_n$ 的期望存在; $a_1,\ldots,a_n\in\mathbb{R}$.
- **结论**:
  $$E\Bigl[\sum_{i=1}^{n}a_iX_i\Bigr]=\sum_{i=1}^{n}a_iEX_i.$$
  **不需要独立性**.
- **证明思路**: 用联合 LOTUS 与有限和交换 (对固定 $(x_1,\ldots,x_n)$, $\sum_i a_ix_i$ 是有限和); 连续 / 一般情形先对非负部分用 Tonelli, 再分解正负部.
- **用法 / 识别信号**: 一切"把复杂计数拆成指示变量之和"的题 (`Ex 2.5.9`, `HW02` Q4 生日, `Tut06` Q1 hat check, `Test01` Q3 骰子得分) 的**唯一**依据.
- **反例 / 易错**: 线性性对**积**不成立 ($E[XY]\ne EX\,EY$, 除非独立 / 不相关); 对无穷和需要额外条件 (Tonelli / 一致可积); 对 $\max$、$\min$、$1/X$ 等非线性函数不成立.

### T12. 优惠券收集问题的两个结论 (coupon collector) — `Ex 2.5.9` + `Ex 2.5.10`

- **设定**: $N$ 种类型, 每次独立均匀抽取.
- **结论 1** (`Ex 2.5.9`): 前 $n$ 次中出现的不同种类数 $X$ 满足
  $$EX=N\Bigl(1-\bigl(1-\tfrac1N\bigr)^{n}\Bigr).$$
- **结论 2** (`Ex 2.5.10`): 集齐全部 $N$ 种所需总次数 $T$ 满足
  $$ET=\sum_{i=0}^{N-1}\frac{N}{N-i}=N\sum_{j=1}^{N}\frac1j=NH_N.$$
- **证明思路 (结论 1)**:
  1. 令 $I_i=\mathbf{1}_{\{\text{种类 }i\text{ 在前 }n\text{ 次出现}\}}$, 则 $X=\sum_{i=1}^N I_i$.
  2. $EI_i=P(I_i=1)=1-P(\text{前 }n\text{ 次都没出现 }i)=1-(1-\frac1N)^n$.
  3. 用 T11 求和. $I_i$ 之间**不独立**, 但线性性不需要.
- **证明思路 (结论 2)**:
  1. 已见 $i$ 种时, 下次抽到新种类的概率 $p_i=\frac{N-i}{N}$.
  2. 令 $Y_i$ 为从 $i$ 种到 $i+1$ 种所需额外次数, 则 $Y_i\sim\mathrm{Geom}(p_i)$, $EY_i=N/(N-i)$ (几何期望 $1/p$).
  3. $T=\sum_{i=0}^{N-1}Y_i$, 用线性性得 $ET=\sum_i N/(N-i)=N H_N$.
- **用法 / 识别信号**: "集齐一套 / 集满 / 覆盖全部" 用结论 2; "出现了多少种" 用结论 1; 两者都靠指示变量或几何分解.
- **`[拓展]` 渐近**: $H_N=\log N+\gamma+o(1)$, 故 $ET\approx N\log N$ (讲义给出). 这说明"集齐"比"抽 $N$ 次"慢得多.
- **反例 / 易错**: 常见错误: 认为 $Y_i$ 必须独立才能用线性性 (不必); 只算最后一段 ($i=0$, 期望 $N$) 就当作总期望 (错, 要逐段求和); 结论 1 的 $X$ 与结论 2 的 $T$ 是两个不同随机变量.

### T13. 期望的因子化 (factorization of expectation) — `Prop 2.6.2`

- **假设**: $X\perp\!\!\!\perp Y$, $g(X)$ 与 $h(Y)$ 的期望都存在.
- **结论**:
  $$E[g(X)h(Y)]=E[g(X)]\,E[h(Y)].$$
  特别地 $E[XY]=EX\,EY$.
- **证明思路**:
  1. 先设 $g,h$ 为指示函数: $g=\mathbf{1}_A(X)$, $h=\mathbf{1}_B(Y)$, 则 $E[gh]=P(X\in A,Y\in B)=P(X\in A)P(Y\in B)$. 
  2. 用线性性推广到简单函数 (有限个指示的线性组合).
  3. 非负可测函数用单调收敛; 一般情形分解正负部.
- **用法 / 识别信号**: 计算独立变量的乘积矩、验证 $E[XY]=EX\,EY$、证明不相关 (独立 ⇒ 不相关).
- **反例 / 易错**: 前提是**独立**; 若只要 $E[XY]=EX\,EY$, 不相关 (二阶矩有限) 就够, 但对一般 $g,h$ 必须独立; $g,h$ 必须分别只依赖 $X$、$Y$ (混合项如 $E[X\cdot XY]$ 不适用).

### T14. 和的方差 (variance of a sum) — `Prop 2.6.4`

- **假设**: $X_1,\ldots,X_n$ 二阶矩有限.
- **结论**:
  $$\mathrm{Var}\Bigl(\sum_{i=1}^{n}X_i\Bigr)=\sum_{i=1}^{n}\mathrm{Var}(X_i)+2\sum_{1\le i<j\le n}\mathrm{Cov}(X_i,X_j).$$
  若 $X_i$ 两两独立 (或两两不相关), 交叉项全为 0, 故 $\mathrm{Var}(\sum X_i)=\sum\mathrm{Var}(X_i)$.
- **证明思路**:
  1. 中心化 $Y_i=X_i-EX_i$, 则 $\mathrm{Var}(\sum X_i)=E[(\sum Y_i)^2]$.
  2. 展开平方: $\sum_i E[Y_i^2]+2\sum_{i<j}E[Y_iY_j]$.
  3. 第一项是 $\sum\mathrm{Var}(X_i)$, 第二项是 $2\sum_{i<j}\mathrm{Cov}(X_i,X_j)$.
  4. 独立时由 T13 得 $E[Y_iY_j]=E[Y_i]E[Y_j]=0$.
- **用法 / 识别信号**: 二项方差 $np(1-p)$、样本均值方差 $\sigma^2/n$、`Tut06` Q2 的 $\mathrm{Cov}(\bar X,X_i-\bar X)=0$ 都靠它.
- **反例 / 易错**: 只有**两两不相关**才能丢交叉项; 独立必然不相关, 反之不然 (题解 §1 A9); 不要漏因子 2; $n=2$ 时是 $\mathrm{Var}(X)+\mathrm{Var}(Y)+2\mathrm{Cov}(X,Y)$.

### T15. 和的分布与卷积 (distribution of a sum and convolution) — `§2.6.4` (原文未编号)

- **假设**: $Z=X+Y$.
- **结论** (一般情形与独立情形):
  $$p_Z(z)=\sum_x p_{X,Y}(x,z-x);\qquad p_{X+Y}(z)=\sum_x p_X(x)p_Y(z-x)\ \ (X\perp\!\!\!\perp Y\ \text{离散});$$
  $$f_{X+Y}(z)=\int_{-\infty}^{\infty}f_{X,Y}(z-y,y)\,dy;\qquad f_{X+Y}(z)=\int_{-\infty}^{\infty}f_X(z-y)f_Y(y)\,dy=(f_X*f_Y)(z)\ \ (X\perp\!\!\!\perp Y).$$
- **证明思路** (连续独立情形):
  1. $F_Z(z)=P(X+Y\le z)=\iint_{\{x+y\le z\}}f_X(x)f_Y(y)\,dx\,dy$.
  2. 换元 $(x,y)\mapsto(s=x+y,\ y)$, Jacobian 为 1: $=\int_{-\infty}^{z}\Bigl(\int_{-\infty}^{\infty}f_X(s-y)f_Y(y)\,dy\Bigr)ds$.
  3. 对 $z$ 求导得被积函数 $f_{X+Y}(z)=\int f_X(z-y)f_Y(y)\,dy$.
  4. 离散版同理: $P(Z=z)=\sum_x P(X=x)P(Y=z-x)$.
- **原文例 `Ex 2.6.7`**: $X,Y$ i.i.d. $\mathrm{Unif}[0,1]$, $f_{X+Y}(z)=\mathrm{length}\bigl([0,1]\cap[z-1,z]\bigr)=z$ ($0\le z\le1$), $2-z$ ($1<z\le2$), 其余 0 (三角形密度).
- **用法 / 识别信号**: 求"两个独立变量之和"的分布一律先写卷积; 离散用求和、连续用积分, 关键是**support 的切片** (决定积分限).
- **反例 / 易错**: 不独立时必须用联合密度 $f_{X,Y}(z-y,y)$ (不能拆成边缘乘积); 积分限写错是最高频错误; 卷积结果要检查归一 ($\int f_{X+Y}=1$).

### T16. 独立正态变量之和 (sums of independent normal variables) — `Thm 2.6.8`

> 和的结论已写入 §1 D14; 本条只保留证明.

- **假设**: $X_1,\ldots,X_n$ 独立, $X_i\sim N(\mu_i,\sigma_i^2)$.
- **结论**:
  $$\sum_{i=1}^{n}X_i\sim N\Bigl(\sum_{i=1}^{n}\mu_i,\ \sum_{i=1}^{n}\sigma_i^2\Bigr).$$
- **证明思路 (原文给两条)**:
  - **卷积证法** (原文 sketch): 对两个中心化变量, 在 $\int\frac{1}{\sqrt{2\pi}\sigma_1}e^{-(z-y)^2/(2\sigma_1^2)}\frac{1}{\sqrt{2\pi}\sigma_2}e^{-y^2/(2\sigma_2^2)}dy$ 中配方, 得 $N(0,\sigma_1^2+\sigma_2^2)$ 的密度; 仿射平移给均值; 归纳给 $n$ 项.
  - **MGF 证法** (原文推荐, 更短): $M_{\sum X_i}(t)=\prod_i\exp(\mu_it+\frac12\sigma_i^2t^2)=\exp\bigl((\sum\mu_i)t+\frac12(\sum\sigma_i^2)t^2\bigr)$, 由唯一性 (T18) 认出正态.
- **用法 / 识别信号**: 正态的线性组合 (含差) 仍正态; `Tut05` Q4 用 $U=X+Y$, $V=X-Y$ 的联合 MGF 证独立 (同方差时 $\mathrm{Cov}(U,V)=0$).
- **反例 / 易错**: 结论对**独立**正态成立; 若 $(X,Y)$ **联合正态**但不独立, 和仍正态, 只是方差要加 $2\mathrm{Cov}(X,Y)$; 若 $X,Y$ 各自正态而联合不正态, 和可能不正态. 非正态变量的和一般不正态 (CLT 只说近似).

### T17. 独立和的 m.g.f. (m.g.f. of an independent sum) — `Prop 2.7.2`

- **假设**: $X\perp\!\!\!\perp Y$, 且 $M_X(t),M_Y(t)$ 在 $t$ 处有限.
- **结论**:
  $$M_{X+Y}(t)=M_X(t)M_Y(t);\qquad M_{\sum_{i=1}^nX_i}(t)=\prod_{i=1}^{n}M_{X_i}(t)\ \ (\text{独立}).$$
- **证明思路**:
  1. $M_{X+Y}(t)=E[e^{t(X+Y)}]=E[e^{tX}e^{tY}]$.
  2. 由独立与 T13 因子化: $=E[e^{tX}]E[e^{tY}]$.
  3. 归纳到 $n$ 项.
- **用法 / 识别信号**: 一切"和的分布"的可加性 (Poisson, 正态, Gamma, 二项) 都用它 + 唯一性 (T18) 收尾.
- **反例 / 易错**: 需要 $t$ 同时落在两个存在域内 (如两个 Exp 要 $t<\min(\lambda_1,\lambda_2)$); 不独立时**不成立** ($M_{X+Y}\ne M_XM_Y$).

### T18. m.g.f. 的唯一性 (uniqueness of the m.g.f.) — `Thm 2.7.3`

- **假设**: $X,Y$ 的 m.g.f. 都在某个**含 0 的开区间** $I$ 上有限, 且在该区间上**一致 (agree)**.
- **结论**: $X$ 与 $Y$ **同分布** (即 $F_X\equiv F_Y$, 等价地 $\mu_X=\mu_Y$).
- **证明思路**: 原文未给证明; 讲义给出四步骨架 (`了解`):
  1. **解析延拓**: $z\mapsto E[e^{zX}]$ 在带状域 $\{\lvert\mathrm{Re}\,z\rvert<\delta\}$ 上全纯 (控制收敛).
  2. **恒等定理**: 两函数在含聚点的开区间上相等 ⇒ 在整个连通带状域上相等.
  3. **回到虚轴**: 特征函数 $\varphi_X(t)=E[e^{itX}]$ 在 0 的邻域一致, 再延拓到全 $\mathbb{R}$.
  4. **Lévy 唯一性**: $\varphi_X\equiv\varphi_Y\Rightarrow\mu_X=\mu_Y$. 第 2、4 步超出本课范围.
- **为什么必须是开区间** `(自拟)`: $M_X(0)=1=M_Y(0)$ 恒成立, 只要求"某点相等"则前提永真、定理变成空话; 开区间提供 0 作为**聚点**, 才能启动恒等定理.
- **为什么不能只要求"所有矩相等"** `[拓展]` `了解`: "开区间上有限"是实质假设, 它排除矩问题不确定的病态情形; 反例: 对数正态 $X=e^{Z}$, $Z\sim N(0,1)$ 的所有矩有限, 但 $M_X(t)=\infty$ 对一切 $t>0$, 且存在与它同矩而不同分布的随机变量 (Heyde).
- **用法 / 识别信号**: 算出 $M_Z(t)$ 的闭式, 认出它是某已知分布 $Q$ 的 MGF, 即可断言 $Z\sim Q$ (`Ex 2.7.6` Poisson 和, `Ex 2.7.7` 正态和, T16, CLT 证明的收尾).
- **反例 / 易错**: "agree on $I$" 不是"作为函数相等" (定义域可能不同); 结论是**同分布**不是 $X=Y$; 只在单点相等的平凡情形无效.

### T19. 由 m.g.f. 的导数得矩 (moments via the m.g.f.) — `Prop 2.7.4`

- **假设**: 可在期望号下求导 (充分条件: 存在 $\delta>0$ 使 $E[\lvert X\rvert^{k}e^{\delta\lvert X\rvert}]<\infty$).
- **结论**:
  $$M_X^{(k)}(0)=E[X^{k}],\qquad k\ge1;$$
  等价地, 在 0 附近 $M_X(t)=1+t\,EX+\frac{t^2}{2}E[X^2]+\cdots$.
- **证明思路**:
  1. 从 $M_X(t)=\int e^{tx}f_X(x)dx$ 出发, 把 $\partial_t^k e^{tx}=x^k e^{tx}$ 移到积分号内.
  2. 得 $M_X^{(k)}(t)=\int x^k e^{tx}f_X(x)dx$.
  3. 令 $t=0$: $M_X^{(k)}(0)=\int x^k f_X=E[X^k]$.
  4. 交换号的条件由控制收敛给出 (本课遇到的分布都满足).
- **用法 / 识别信号**: 题目给 MGF 求 $EX,\mathrm{Var}(X)$ 时用: $EX=M_X'(0)$, $\mathrm{Var}(X)=M_X''(0)-[M_X'(0)]^2$. 见 `Ex 2.7.5`.
- **反例 / 易错**: 需要"可交换"条件, 不能无条件对级数逐项求导; 计算 $\mathrm{Var}$ 时忘记减去 $[M'(0)]^2$; 高阶矩存在不保证 MGF 存在 (§2 T18).

### T20. 马尔可夫不等式 (Markov's inequality) — `Thm 2.8.1`

- **假设**: $X\ge0$, $a>0$.
- **结论**:
  $$P(X\ge a)\le\frac{EX}{a}.$$
- **推论** (原文给出): $P(\lvert X\rvert\ge a)\le\dfrac{E\lvert X\rvert}{a}$; 对 $[0,\infty)$ 上非负增函数 $g$:
  $$P(X\ge a)=P(g(X)\ge g(a))\le\frac{E[g(X)]}{g(a)}.$$
- **证明思路**:
  1. 逐点不等式 $X\ge a\,\mathbf{1}_{\{X\ge a\}}$ (在 $\{X\ge a\}$ 上右边 $=a\le X$, 在补集上右边 $=0\le X$).
  2. 两边取期望: $EX\ge a\,P(X\ge a)$.
  3. 除以 $a>0$.
- **用法 / 识别信号**: 只知道均值、要估尾概率时用; Chebyshev 是它取 $g(x)=x^2$ 的特例; 也是 WLLN 证明的引擎.
- **反例 / 易错**: 要求 $X\ge0$ (或取 $\lvert X\rvert$); 界通常很松 (例: $X\sim\mathrm{Exp}(1)$, $P(X\ge10)\le0.1$ 而真值 $e^{-10}$); $a=0$ 无意义.

### T21. 切比雪夫不等式 (Chebyshev's inequality) — `Thm 2.8.2`

- **假设**: $EX=\mu$ 与 $\mathrm{Var}(X)$ 有限, $a>0$.
- **结论**:
  $$P(\lvert X-\mu\rvert\ge a)\le\frac{\mathrm{Var}(X)}{a^{2}}.$$
- **证明思路**:
  1. 对非负变量 $(X-\mu)^2$ 用 Markov (T20): $P\bigl((X-\mu)^2\ge a^2\bigr)\le\dfrac{E[(X-\mu)^2]}{a^2}$.
  2. 事件等价: $\{(X-\mu)^2\ge a^2\}=\{\lvert X-\mu\rvert\ge a\}$.
  3. 分子即 $\mathrm{Var}(X)$.
- **用法 / 识别信号**: 已知均值方差估"偏离"概率; 常写成 $P(\lvert X-\mu\rvert<\varepsilon)\ge1-\frac{\sigma^2}{\varepsilon^2}$; WLLN 中取 $X=\bar X_n$, $a=\varepsilon$.
- **反例 / 易错**: 需要有限方差 (Cauchy 不适用); $\ge$ 与 $<$ 的版本可以互换但常数不变; 界不是紧的, 不能当精确值; 三类典型误用: 忘记减 $\mu$、把 $a^2$ 写成 $a$、对无方差变量使用.

### T22. 弱大数定律 (weak law of large numbers) — `Thm 2.8.4`

- **假设**: $X_1,X_2,\ldots$ i.i.d., $EX_i=\mu$, $\mathrm{Var}(X_i)=\sigma^2<\infty$.
- **结论**: $\bar X_n:=\frac1n\sum_{i=1}^{n}X_i\xrightarrow{P}\mu$, 即对每个 $\varepsilon>0$,
  $$P(\lvert\bar X_n-\mu\rvert>\varepsilon)\longrightarrow0.$$
- **证明思路** (原文):
  1. $E\bar X_n=\mu$ (线性性).
  2. 独立性 + T14 给 $\mathrm{Var}(\bar X_n)=\frac{1}{n^2}\sum_i\mathrm{Var}(X_i)=\frac{\sigma^2}{n}$.
  3. 对 $\bar X_n$ 用 Chebyshev (T21): $P(\lvert\bar X_n-\mu\rvert>\varepsilon)\le\dfrac{\sigma^2}{n\varepsilon^{2}}\to0$.
- **`Rem 2.8.5` 独立性为何重要**: 若 $X_1=\cdots=X_n=X$, 则 $\bar X_n=X$, $\mathrm{Var}(\bar X_n)=\mathrm{Var}(X)$, 平均**不**降低随机性. 方差缩减依赖"足够弱的相依性", 定理中取独立.
- **用法 / 识别信号**: 题目问"用 Chebyshev 证明平均收敛"或"估计需要多大的 $n$"时, 反解 $\sigma^2/(n\varepsilon^2)\le\delta$.
- **反例 / 易错**: 结论是依概率收敛, **不是**几乎必然 (SLLN 需要另一套证明); 要求有限方差 (本课版本); WLLN 不告诉收敛速度的分布形状 (那要 CLT).

### T23. 中心极限定理 (central limit theorem) — `Thm 2.8.7`

- **假设**: $X_1,X_2,\ldots$ i.i.d., $EX_i=\mu$, $\mathrm{Var}(X_i)=\sigma^2\in(0,\infty)$.
- **结论**:
  $$\frac{1}{\sigma\sqrt{n}}\sum_{i=1}^{n}(X_i-\mu)\xrightarrow{d}N(0,1);\qquad\text{等价地}\quad \frac{1}{\sqrt{n}}\sum_{i=1}^{n}(X_i-\mu)\xrightarrow{d}N(0,\sigma^{2}).$$
  实用形式: $\bar X_n\approx N\bigl(\mu,\frac{\sigma^2}{n}\bigr)$, $\sum_{i=1}^{n}X_i\approx N(n\mu,n\sigma^{2})$.
- **证明思路** (原文给 m.g.f. sketch, 附加"0 附近 MGF 存在"的假设):
  1. 先设 $\mu=0$; 由 $EX_1=0$, $EX_1^2=\sigma^2$ 得 $M_{X_1}(u)=1+\frac{\sigma^2u^2}{2}+o(u^2)$.
  2. 令 $S_n=\frac{1}{\sqrt{n}}\sum X_i$; 独立性 + T17: $M_{S_n}(t)=\bigl[M_{X_1}(t/\sqrt n)\bigr]^{n}$.
  3. 代入: $=\Bigl[1+\frac{\sigma^2t^2}{2n}+o\bigl(\frac1n\bigr)\Bigr]^{n}\to e^{\sigma^2t^2/2}$.
  4. 认出 $e^{\sigma^2t^2/2}$ 是 $N(0,\sigma^2)$ 的 MGF, 由唯一性 (T18) 得结论. 一般 $\mu$ 先中心化.
- **`Rem 2.8.8`**: 经典 CLT **不要求** MGF 存在; 上述只是"多一个假设的简化证明". 考试若引用 CLT, 只写假设 (i.i.d. + 有限方差) 与结论即可.
- **用法 / 识别信号**: "估计 $P(\sum X_i>c)$"、"求 $n$ 使误差小于 ..."、"近似分布" —— 先标准化 $Z=\frac{\sum_{i\le n}X_i-n\mu}{\sigma\sqrt n}$, 再查 $\Phi$.
- **反例 / 易错**:
  - 标准化用 $\sigma\sqrt n$ 或 $\sigma/\sqrt n$ 的配套形式, 千万别混: $\frac{\bar X-\mu}{\sigma/\sqrt n}\approx N(0,1)$.
  - 要求 $\sigma^2\in(0,\infty)$ (退化或无穷方差时 CLT 失效).
  - CLT 是**近似**, 不是等式; 对尾概率 (远离中心) 精度差.
  - 依分布收敛**不**给出 $E[g(\bar X_n)]\to g(\mu)$ 的一般结论.

### T24. 常见分布速查 (索引) — 完整定义 / 矩见 §1 D4–D14

- **不再重复矩表**: Bernoulli → D4; indicator → D5; Binomial → D6; Geometric → D7; NegBin → D8; Poisson → D9; Uniform → D11; Exponential → D12; Gamma → D13; Normal → D14.
- **推导入口**: 各 D 条目的「矩」栏已给结果; 证明用 T7 / T8 / T9 / T11 / T14 或直接求和 / 积分.
- **来源**: `Tut04` Q2 (原矩表题); 现在结果写入各 D 条目, 本条目只做索引.

### T25. 几何与指数的无记忆性 (索引) — 结论见 §1 D7 / D12

- **结论**: Geom 与 Exp 的无记忆性已写入 §1 D7 / D12 的「无记忆性」栏; 这里只保留唯一性、反例与一行证明.
- **证明**: 直接代入 $P(X=n+k)/P(X>k)=(1-p)^{n+k-1}p/(1-p)^k=(1-p)^{n-1}p$; 指数版 $e^{-\lambda(s+t)}/e^{-\lambda s}=e^{-\lambda t}$.
- **唯一性**: 非负整数 / 非负连续分布中只有这两族具有无记忆性; Unif、Gamma ($\alpha\ne1$) 都没有.
- **反例 / 易错**: 几何"从 0 起"约定会改变公式形式; 无记忆 ≠ 独立.
- **来源**: `Tut03` Q4.

### T26. 密度的凸组合与乘积 `(自拟)` `[拓展]` — 依据 `Tut04` Q1

- **结论**:
  (i) 若 $f,g$ 是密度, $0\le\lambda\le1$, 则 $\lambda f+(1-\lambda)g$ 是密度 (**混合分布, mixture**);
  (ii) 乘积 $fg$ **一般不是**密度, 需重新归一化为 $fg/\int fg$.
- **证明思路**:
  1. (i) 非负显然; 积分 $=\lambda\cdot1+(1-\lambda)\cdot1=1$.
  2. (ii) 反例: $f=g=e^{-x}\mathbf{1}_{x>0}$ (即 $\mathrm{Exp}(1)$), 则 $\int fg=\int_0^\infty e^{-2x}dx=\frac12\ne1$.
  3. 两个标准正态密度的乘积 $\propto e^{-x^2}$, 积分也不是 1.
- **用法 / 识别信号**: 题目给"以概率 $\lambda$ 取 $f$, 以 $1-\lambda$ 取 $g$"时, 密度就是凸组合; 题目给"$f g$"时先检查是否需归一.
- **反例 / 易错**: 凸组合对应"先随机选分布再抽样", 不是"两个变量相乘"; 混合分布的矩是矩的凸组合 ($E=\lambda E_f+(1-\lambda)E_g$), 方差**不是**凸组合 (有额外的组间方差, 见 Ch3 全方差).

---

## 3. 必背公式表

### A. 分布表 (support, PMF/PDF, 均值, 方差)

| 分布 | support | PMF / PDF | $EX$ | $\mathrm{Var}(X)$ |
|---|---|---|---|---|
| $\mathrm{Bernoulli}(p)$ | $\{0,1\}$ | $p^k(1-p)^{1-k}$ | $p$ | $p(1-p)$ |
| $\mathrm{Bin}(n,p)$ | $\{0,\ldots,n\}$ | $\binom{n}{k}p^k(1-p)^{n-k}$ | $np$ | $np(1-p)$ |
| $\mathrm{Geom}(p)$ | $\{1,2,\ldots\}$ | $(1-p)^{k-1}p$ | $1/p$ | $(1-p)/p^2$ |
| $\mathrm{NegBin}(r,p)$ | $\{r,r+1,\ldots\}$ | $\binom{k-1}{r-1}p^{r}(1-p)^{k-r}$ | $r/p$ | $r(1-p)/p^2$ |
| $\mathrm{Poisson}(\lambda)$ | $\{0,1,\ldots\}$ | $e^{-\lambda}\lambda^k/k!$ | $\lambda$ | $\lambda$ |
| $\mathrm{Unif}[a,b]$ | $[a,b]$ | $\frac{1}{b-a}$ | $\frac{a+b}{2}$ | $\frac{(b-a)^2}{12}$ |
| $\mathrm{Exp}(\lambda)$ | $[0,\infty)$ | $\lambda e^{-\lambda x}$ | $1/\lambda$ | $1/\lambda^2$ |
| $\mathrm{Gamma}(\alpha,\lambda)$ | $(0,\infty)$ | $\frac{\lambda^\alpha}{\Gamma(\alpha)}x^{\alpha-1}e^{-\lambda x}$ | $\alpha/\lambda$ | $\alpha/\lambda^2$ |
| $N(\mu,\sigma^2)$ | $\mathbb{R}$ | $\frac{1}{\sqrt{2\pi}\sigma}e^{-(x-\mu)^2/(2\sigma^2)}$ | $\mu$ | $\sigma^2$ |

### B. MGF 表 (前 5 行原文 `§2.7.4` 表; 后 4 行 `[拓展]`)

| 分布 | $M_X(t)$ | 存在域 |
|---|---|---|
| $\mathrm{Bernoulli}(p)$ | $1-p+pe^{t}$ | $\mathbb{R}$ |
| $\mathrm{Bin}(n,p)$ | $(1-p+pe^{t})^{n}$ | $\mathbb{R}$ |
| $\mathrm{Poisson}(\lambda)$ | $\exp\{\lambda(e^{t}-1)\}$ | $\mathbb{R}$ |
| $\mathrm{Exp}(\lambda)$ | $\dfrac{\lambda}{\lambda-t}$ | $t<\lambda$ |
| $N(\mu,\sigma^2)$ | $\exp\{\mu t+\frac12\sigma^2t^2\}$ | $\mathbb{R}$ |
| $\mathrm{Geom}(p)$ | $\dfrac{pe^{t}}{1-(1-p)e^{t}}$ | $t<-\ln(1-p)$ |
| $\mathrm{Unif}[a,b]$ | $\dfrac{e^{tb}-e^{ta}}{t(b-a)}$ | $\mathbb{R}$ |
| $\mathrm{Gamma}(\alpha,\lambda)$ | $\Bigl(\dfrac{\lambda}{\lambda-t}\Bigr)^{\alpha}$ | $t<\lambda$ |
| $\mathrm{NegBin}(r,p)$ | $\Bigl(\dfrac{pe^{t}}{1-(1-p)e^{t}}\Bigr)^{r}$ | $t<-\ln(1-p)$ |

### C. 恒等式与不等式

| 名称 | 公式 | 适用条件 | 备注 |
|---|---|---|---|
| 区间概率 (右闭) | $P(a<X\le b)=F_X(b)-F_X(a)$ | 任意 | `T1` |
| 区间概率 (左闭) | $P(a\le X\le b)=F_X(b)-F_X(a-)$ | 任意 | `T1` |
| 跳跃 = 点质量 | $P(X=x)=F_X(x)-F_X(x-)$ | 任意 | `Prop 2.1.7(v)` |
| PMF 归一 | $\sum_i p_X(x_i)=1$ | 离散 | `Def 2.1.9` |
| PDF 归一 | $\int_{-\infty}^{\infty}f_X=1$ | 连续 | `Prop 2.3.2(i)` |
| $F'=f$ | $F_X'(x)=f_X(x)$ | $F_X$ 可微处 | `Prop 2.3.2` |
| LOTUS | $E[g(X)]=\int g f_X$ 或 $\sum g p_X$ | 期望存在 | `Prop 2.4.5` |
| 方差 | $\mathrm{Var}(X)=E[X^2]-(EX)^2$ | $E[X^2]<\infty$ | `Prop 2.4.8` |
| 仿射期望 | $E(aX+b)=aEX+b$ | 期望存在 | 线性性 |
| 仿射方差 | $\mathrm{Var}(aX+b)=a^2\mathrm{Var}(X)$ | 方差有限 | `Prop 2.4.9` |
| 协方差 | $\mathrm{Cov}(X,Y)=E[XY]-EX\,EY$ | 二阶矩有限 | `Def 2.6.3` |
| 和的方差 | $\mathrm{Var}(\sum X_i)=\sum\mathrm{Var}(X_i)+2\sum_{i<j}\mathrm{Cov}(X_i,X_j)$ | 二阶矩有限 | `Prop 2.6.4` |
| 独立可乘 | $E[XY]=EX\,EY$ | 独立 (或不相关) | `Prop 2.6.2` |
| 卷积 (离散) | $p_{X+Y}(z)=\sum_x p_X(x)p_Y(z-x)$ | 独立 | `§2.6.4` |
| 卷积 (连续) | $f_{X+Y}(z)=\int f_X(z-y)f_Y(y)dy$ | 独立 | `§2.6.4` |
| 正态仿射 | $aX+b\sim N(a\mu+b,a^2\sigma^2)$ | $a\ne0$ | `Prop 2.3.9` |
| MGF 求矩 | $M_X^{(k)}(0)=E[X^k]$ | 可交换 | `Prop 2.7.4` |
| 独立和 MGF | $M_{X+Y}=M_XM_Y$ | 独立 | `Prop 2.7.2` |
| Markov | $P(X\ge a)\le EX/a$ | $X\ge0,a>0$ | `Thm 2.8.1` |
| Chebyshev | $P(\lvert X-\mu\rvert\ge a)\le \mathrm{Var}(X)/a^2$ | 方差有限 | `Thm 2.8.2` |
| WLLN | $\bar X_n\xrightarrow{P}\mu$ | i.i.d., $\sigma^2<\infty$ | `Thm 2.8.4` |
| CLT | $\frac{\sqrt n(\bar X_n-\mu)}{\sigma}\xrightarrow{d}N(0,1)$ | i.i.d., $0<\sigma^2<\infty$ | `Thm 2.8.7` |
| Gamma 递推 | $\Gamma(\alpha+1)=\alpha\Gamma(\alpha)$, $\Gamma(n)=(n-1)!$ | $\alpha>0$ | `[拓展]` |

---

## 4. 与 past paper 的对应

**可用材料**: 4 份 final 解析均已生成: **PP01 = 2019-12-09**, **PP02 = 2021-12-09**, **PP03 = 2022-12-15**, **PP04 = 2023-12-11**. 本节只登记与本 Part (Ch2) 相关的题号与考点; 完整解答见各 PP 文档. 往年 Test 在 `docs/archives/previous/test&quiz/`, 本学期 Test 在 `test&quiz/`.

> PP01 正式文档: [PP01 2019-12-09 Final 中文解析](<PP01 2019-12-09 Final 中文解析.md>) (独立解答, 非官方). 本节只做考点索引, 不写解答.

| 来源 | 题号 | 考点 | 本文小节 |
|---|---|---|---|
| PP01 (2019-12-09) | Q1(d) | $P(X<s)$, $X=\min(U_1,U_2)$: 用"补事件 + 独立"算 min 的 CDF | 题解 §1 A16; §1 D22 |
| PP01 | Q1(e) | min 的 PDF: 对 CDF 求导 | 题解 §1 A16; §1 D10 |
| PP01 | Q1(g) | $P(\{X<s\}\cap\{Y<t\})$: 联合事件用单位正方形面积 / 联合密度 | §2 T10; 题解 §1 A8 |
| PP01 | Q1(h) | $(X,Y)=(\min,\max)$ 的联合 PDF: 二对一映射 ⇒ 三角形上密度 2 | §1 D21; §2 T10; 题解 §1 A8 |
| PP01 | Q1(f) | $P(Y<t\mid X=s)$: 条件密度 = 联合 / 边缘 | **cross-ref Part03** (§3.3.1); 本章只需 D21 + T15 |
| PP01 | Q2 | coupon collector: $E[D]$, $E[X]$, Chebyshev | 题解 §1 A14; §1 D4–D9 矩栏 |
| PP01 | Q3 | 365 类各一次概率 / 条件概率 | 题解 §1 A14; §1 D6 |
| 本学期 Test01 (`test&quiz/Test01 past paper.pdf`) | Q2(i) | 断棍 $X=\lvert2U-1\rvert$ 的分布 (CDF 法) | 题解 §1 A3 |
| 本学期 Test01 | Q2(ii) | $P(Y<1/8)$, $Y=U(1-U)$: 联合 / 变量替换 + 求根 | 题解 §1 A3; §2 T7 |
| 本学期 Test01 | Q2(iii) | $\mathrm{Var}(X)$, $\mathrm{Var}(Y)$: LOTUS + T8 | §2 T7, T8, T9 |
| 本学期 Test01 | Q3(i) | 骰子相同点数配对的得分: 指示变量 + 线性性 + 协方差 | 题解 §1 A6, A7; §2 T11, T14 |
| 本学期 Test01 | Q3(ii) | 重数计分 $\sum m_k k$: 指示变量 / 线性性 | 题解 §1 A6, A7; §2 T11 |
| 往年 Test01 (`Test01 with solution.pdf`) | Q1 | $f=c(1-x^2)$ on $(-1,1)$: 定 $c=3/4$, 写 CDF | 题解 §1 A1, A2; §1 D10, D2 |
| 往年 Test01 (sol) | Q2 | 10 个 i.i.d. $\mathrm{Unif}(0,1)$ 之和: CLT 估 $P(\sum X_i>7)$ | §2 T23; 题解 §1 A13 |
| 往年 Test01 (sol) | Q6 | 泊松混合 (雨天 9 / 晴天 3, 降雨概率 0.6): $EX=6.6$, $P(X=0)$, $\mathrm{Var}$ | §1 D9 矩栏; 方差部分 **cross-ref Part03** (全方差) |
| 往年 Test01 (sol) | Q3 | 有放回抽球, 白球数为偶数的递推 | **cross-ref Part01** (全概率 + 递推); 本章只用到独立性 |
| 2021-12-09 (`exambase_163277`) | Q1(a)(b) | 联合密度求两边缘密度 | §1 D21; 题解 §1 A8 |
| 2021-12-09 | Q1(c)(d) | 条件密度与条件期望 | **cross-ref Part03**; 本章只需 D21、T15 |
| 2021-12-09 | Q2(a)(b) | 标准正态 PDF; 仿射 $aX+b$ 的密度 | §1 D14 |
| 2022-12-15 (`exambase_164537`) | Q1 | 联合密度 → 条件密度 → $E[X\mid Y]$ | §1 D21; **cross-ref Part03** |
| 2022-12-15 | Q2(a) | 多项计数的边缘: $Y_i\sim\mathrm{Bin}(n,p_i)$, $EY_i=np_i$ | §1 D6 矩栏; 题解 §1 A5, A6 |
| 2023-12-11 (`exambase_165797`) | Q1(a)(b) | 分段常值 RV: range 与 $\{X<0\}$ 的概率 | §1 D1, D3 |
| 2023-12-11 | Q1(c) | 离散 RV 的 MGF | §1 D25; §2 T19 |
| 2023-12-11 | Q1(d) | $X$ 与指示变量 $\mathbf{1}_{(2,4)}$ 的独立性判定 | §1 D22; 题解 §1 A9 |
| 2023-12-11 | Q2 | $f=c\,x^{2}y\,\mathbf{1}_{(0,1)^2}(x,y)$ 型联合密度 (定常数 / 边缘 / 变换) | §1 D21; 题解 §1 A2, A8 |
| Tut03 | Q1 | 四发 vs 两发: 比较 $\mathrm{Bin}(4,p)$ 与 $\mathrm{Bin}(2,p)$ 的尾概率 | §1 D6; 题解 §1 A15 |
| Tut03 | Q2 | 负二项 PMF | §1 D8 |
| Tut03 | Q3 | coupon 等待 $P(X>n)$ (容斥) 与 $P(X=n)$ | 题解 §1 A14; `Part01` 容斥 |
| Tut03 | Q4 | 几何 / 指数的无记忆性 | §1 D7, D12 |
| Tut04 | Q1 | 密度的凸组合 vs 乘积 | §2 T26 |
| Tut04 | Q2 | 六个常见分布的 $E$ 与 $\mathrm{Var}$ | §1 D4–D14 矩栏 |
| Tut04 | Q3 | 逆变换采样 (广义逆) | §2 T4; 题解 §1 A17 |
| Tut05 | Q1 | 联合 PMF 定常数 $C=2$; $U=X+Y$, $V=X-Y$ 的 PMF | §1 D20; §2 T15 |
| Tut05 | Q2 | i.i.d. 的 $\max$ / $\min$ 的 CDF 与密度 | 题解 §1 A16 |
| Tut05 | Q3 | $W=XY$, $T=Z^2$ 的密度; $P(W<T)=5/9$ | §2 T7, T15; 题解 §1 A8 |
| Tut05 | Q4 | $X+Y$ 与 $X-Y$ 独立 (联合 MGF; 同方差正态) | §2 T16, T17; 题解 §1 A11, A9 |
| Tut06 | Q1 | hat check: $EM=1$, $\mathrm{Var}(M)=1$ | 题解 §1 A6, A7; §2 T14 |
| Tut06 | Q2 | 样本均值: $E\bar X=\mu$, $\mathrm{Var}(\bar X)=\sigma^2/n$, $\mathrm{Cov}(\bar X,X_i-\bar X)=0$ | §2 T11, T14; §1 D23 |
| Tut06 | Q3 | 独立 Poisson 之和 / i.i.d. Exp 之和的分布 | §2 T17, T18; §1 D13 |
| HW02 | Q1 | $X=2H-n$ 的取值与 PMF ($n=3$) | §1 D6; 题解 §1 A1, A15 |
| HW02 | Q2 | $f=c(4x-2x^2)$: 定 $c$, 区间概率, $E$, $\mathrm{Var}$ | 题解 §1 A2; §2 T7, T8 |
| HW02 | Q3 | $\max$ / $\min$ 的 CDF | 题解 §1 A16 |
| HW02 | Q4 | 100 人生日: 指示变量 + 线性性 + 方差 | 题解 §1 A6, A7; §2 T11, T14 |
| HW02 | Q5 | 单位圆盘均匀: 常数 $1/\pi$, 边缘 $f_X(x)=\frac{2}{\pi}\sqrt{1-x^2}$ | §1 D21; 题解 §1 A8 |
| HW03 | Q1 | 两个独立几何之和的 PMF (= NegBin$(2,p)$) | §2 T15; 题解 §1 A10 |
| HW03 | Q2 | 给联合密度求 $f_{X+Y}$ | §2 T15; 题解 §1 A10 |
| HW03 | Q3(i)(ii) | $f=1/x$ on $0\le y\le x\le1$: 边缘 $f_X$, 条件密度 | §1 D21; (iii)(iv) **cross-ref Part03** |
| HW03 | Q4 | Poisson 恒等式 $E[Ng(N)]=\lambda E[g(N+1)]$ | **cross-ref Part03** (条件期望); 本章只需 D9 |
| HW03 | Q5 | $\psi(X)=E[Y\mid X]$ 的刻画 | **cross-ref Part03** |
| Quiz1 (`test&quiz/Quiz01 备考 往年Test01.md`) | — | 与本节 Test01 Q2–Q3 同源 (断棍 / 骰子得分), 范围只到 §2.5 | 题解 §1 A3, A6, A16 |

**读法提示**: 本章在 final 中的典型出场方式是"**一个联合密度 / 一个离散计数 + 若干小问**": 前两问定常数与边缘 (§2.5), 中间问期望方差 (§2.4), 最后一问独立性或极限 (§2.6–2.8). PP01 Q1–Q3 与 2021/2022/2023 的 Q1–Q3 都是这个结构. 2021–2023 三卷的完整题号与分值见 PP02–PP04 文档; 本节只保留 Ch2 相关映射.

---

## 5. 自检清单

### 5.1 最容易失分的 12 个点

| # | 陷阱 | 正确做法 | 出处 |
|---|---|---|---|
| 1 | 把密度当概率 | 概率必须积分: $P(a<X\le b)=\int_a^b f$ | §1 D10 |
| 2 | 认为密度 $\le1$ | 密度可 $>1$; 只要求 $f\ge0,\int f=1$ | §2 T3 |
| 3 | 区间公式左右端点混用 | 右闭用 $F(b)-F(a)$, 左闭用 $F(b)-F(a-)$ | §2 T1 |
| 4 | 漏写 support | 每个 PMF / PDF 都写清 $x$ 的取值范围 | §1 D3, D10 |
| 5 | 几何分布约定混乱 | 本课从 1 起; 换约定则均值差 1 | §1 D7 |
| 6 | $E[g(X)]=g(EX)$ | 只有仿射 $g$ 成立; 其余用 LOTUS | §2 T7 |
| 7 | $\mathrm{Var}(aX)=a\mathrm{Var}(X)$ | 应为 $a^2$; 平移不改方差 | §2 T9 |
| 8 | 独立 ⇔ 不相关 | 只有"独立 ⇒ 不相关"; 反例 $Y=\mathbf{1}_{\{X=0\}}$ | §1 D24 |
| 9 | $E[XY]=EX\,EY$ 当独立用 | 它是独立的**必要**条件, 不能反推 | §2 T13; 题解 §1 A9 |
| 10 | 卷积积分限写死 | 积分限随 $z$ 分段 (三角密度的来源) | §2 T15; 题解 §1 A10 |
| 11 | MGF 唯一性条件记错 | 必须"含 0 的开区间上有限且一致"; 单点相等无效 | §2 T18 |
| 12 | CLT 标准化写错 | $\frac{\bar X-\mu}{\sigma/\sqrt n}\approx N(0,1)$ | §2 T23 |

### 5.2 自检清单

- [ ] 能默写 27 条编号定义 (+1 条自拟澄清 D28), 并说出每条的关键附加条件 (support、参数、$a<b$、$\sigma^2>0$、$\lambda>0$、$n\in\mathbb{N}$ 等).
- [ ] 能复述 `Prop 2.1.7` 五款, 并用概率连续性写出 (ii)(iii)(iv) 的证明.
- [ ] 能默写 §3 A 表全部 9 行的 PMF/PDF 与均值方差, 并各自给出一条推导入口.
- [ ] 能独立证明 `Prop 2.2.7` (四因子分解), `Prop 2.3.8` (极坐标), `Prop 2.3.9` ($a>0$ 与 $a<0$).
- [ ] 能用分组法证 `Prop 2.4.5`, 并说清"为什么不先求 $g(X)$ 的分布".
- [ ] 能用两层展开证明 `Prop 2.6.4`, 并说明"两两不相关"这个条件不可省.
- [ ] 能默写卷积两种形式, 并重做 `Ex 2.6.7` 的三角密度 (含 $z$ 的分段).
- [ ] 能用 MGF 证明 Poisson 与正态的可加性 (T16, T17, T18).
- [ ] 能写出 `Thm 2.7.3` 的假设, 并解释"为什么必须是开区间".
- [ ] 能用 Markov 证明 Chebyshev, 再用 Chebyshev 证明 WLLN (三步链条).
- [ ] 能写出 CLT 的两种等价陈述, 并解释 `Rem 2.8.8` 中"额外假设"是什么.
- [ ] 能识别 past paper 中对应题型 (PP01 Q1(d)(e)(g)(h); Test01 Q2–Q3; 2021 Q1–Q2).
- [ ] 能说出本章与 Ch3 的分界: 条件密度 / 条件期望 / Jacobian 属于 Ch3, 本章只到"联合→边缘"与卷积.

---

## 附录: 覆盖对照

### A. 源 PDF 逐条 (印刷页 → 本文小节)

| source | item | doc section | status |
|---|---|---|---|
| p.21 | 章首 Scope 段 (本章路线) | §0 | covered |
| p.21 | `Def 2.1.1` 随机变量 + 事件记号 $\{X\in B\}$ | §1 D1 | covered |
| p.21 | `Rem 2.1.2` 可测性注记 | §1 D1 易错 (`了解`) | covered |
| p.21 | `Ex 2.1.3` 两次抛硬币正面数 | §1 D1 | covered |
| p.21 | `Ex 2.1.4` 剪绳 ($X$, $L$) | §1 D1; §1 D11 | covered |
| p.22 | `Ex 2.1.5` 两颗骰子 ($X$ 和, $Y$ 为 3 的个数) | §1 D1 易错; §1 D3 | covered |
| p.22 | 离散 vs 连续行为 / 单点概率 0 | §1 D10; §2 T3(ii) | covered |
| p.22 | `Def 2.1.6` c.d.f. | §1 D2 | covered |
| p.22–23 | `Prop 2.1.7` (i)–(v) | §2 T1 | covered |
| p.23 | $P(a\le X\le b)=F(b)-F(a-)$ (推论) | §1 D2; §2 T1 | covered |
| p.23 | `Ex 2.1.8` 阶梯 CDF | §1 D2 | covered |
| p.23 | `Def 2.1.9` 离散 RV 与 p.m.f. | §1 D3 | covered |
| p.24 | p.m.f. 三性质 + 反推 $p_X=F_X-F_X(-)$ | §1 D3 | covered |
| p.24 | §2.2.1 Bernoulli trial 设定 | §1 D4 | covered |
| p.24 | `Def 2.2.1` Bernoulli | §1 D4 | covered |
| p.24 | `Def 2.2.2` 指示变量 + $\mathbf{1}_A\sim\mathrm{Bernoulli}(P(A))$ | §1 D5 | covered |
| p.24 | `Def 2.2.3` Binomial (+组合解释) | §1 D6 | covered |
| p.25 | `Def 2.2.4` Geometric | §1 D7 | covered |
| p.25 | `Def 2.2.5` Negative binomial (+组合解释) | §1 D8 | covered |
| p.25 | `Def 2.2.6` Poisson (+用途) | §1 D9 | covered |
| p.25 | `Prop 2.2.7` Poisson limit + "converges in distribution" | §1 D6 / D9; 证明 §2 T2; §1 D28 | covered |
| p.26 | `Prop 2.2.7` 证明 (四因子) | §2 T2 | covered |
| p.26 | `Def 2.3.1` 连续 RV 与 p.d.f. (+小间隔近似) | §1 D10 | covered |
| p.26 | `Prop 2.3.2` 密度四性质 + $F'=f$ | §2 T3 | covered |
| p.27 | `Def 2.3.3` Uniform (+CDF) | §1 D11 | covered |
| p.27 | `Prop 2.3.4` 逆变换采样 + 证明 | §2 T4; 题解 §1 A17 | covered |
| p.27 | `Def 2.3.5` Exponential (+CDF, 与几何类比) | §1 D12 | covered |
| p.28 | `Def 2.3.6` Gamma (+$\Gamma$ 函数, $\alpha\in\mathbb{N}$ 解释) | §1 D13 | covered |
| p.28 | `Def 2.3.7` Normal (+$\varphi,\Phi$, 缩放关系) | §1 D14 | covered |
| p.28 | `Prop 2.3.8` 高斯密度归一 + 极坐标证明 | §2 T5 | covered |
| p.29 | `Prop 2.3.9` 正态仿射 + 证明 | §1 D14; 证明 §2 T6 | covered |
| p.29 | §2.4.1 期望的经验平均动机 | §1 D15 | covered |
| p.29 | `Def 2.4.1` 期望 (离散 / 连续) | §1 D15 | covered |
| p.29 | `Ex 2.4.2` Bernoulli 均值 | §1 D4, D15 | covered |
| p.30 | `Ex 2.4.3` Binomial 均值 (直接求和) | §1 D6, D15 | covered |
| p.30 | `Ex 2.4.4` Normal 均值 (对称) | §1 D14, D15 | covered |
| p.30 | `Prop 2.4.5` LOTUS (+离散证明) | §2 T7 | covered |
| p.30 | `Def 2.4.6` 矩 | §1 D16 | covered |
| p.30 | `Def 2.4.7` 方差与标准差 | §1 D17 | covered |
| p.31 | `Prop 2.4.8` $\mathrm{Var}=E[X^2]-(EX)^2$ | §2 T8 | covered |
| p.31 | `Prop 2.4.9` $\mathrm{Var}(aX+b)=a^2\mathrm{Var}(X)$ | §2 T9 | covered |
| p.31 | `Ex 2.4.10` 正态方差 | §1 D14, D17 | covered |
| p.31 | "Moments need not exist" (Cauchy) | §1 D15 反例 | covered |
| p.31 | `Def 2.5.1` 随机向量 | §1 D18 | covered |
| p.31–32 | `Ex 2.5.2` 身高体重 (边缘 ≠ 联合) | §1 D18; §1 D19 | covered |
| p.32 | `Def 2.5.3` 联合 c.d.f. + 边缘极限 | §1 D19 | covered |
| p.32 | `Def 2.5.4` 联合 p.m.f. + 边缘 + 矩形公式 | §1 D20 | covered |
| p.33 | `Def 2.5.5` 联合 p.d.f. + 边缘密度 + 混合偏导 | §1 D21 | covered |
| p.33 | `Rem 2.5.6` 连续边缘不给联合密度 | §1 D21 | covered |
| p.33 | `Prop 2.5.7` 联合 LOTUS (+$E(X+Y)$ 特例) | §2 T10 | covered |
| p.33 | `Prop 2.5.8` 期望线性性 | §2 T11 | covered |
| p.34 | `Ex 2.5.9` coupon: 不同种类数期望 | §2 T12; 题解 §1 A6, A14 | covered |
| p.34 | `Ex 2.5.10` coupon: 集齐时间期望 | §2 T12; 题解 §1 A14 | covered |
| p.34 | `Def 2.6.1` 独立性 + CDF/PMF/PDF 判据 + 不交组函数独立 | §1 D22 | covered |
| p.35 | `Prop 2.6.2` 期望因子化 | §2 T13 | covered |
| p.35 | `Def 2.6.3` 协方差 (+对称, $\mathrm{Cov}(X,X)=\mathrm{Var}$) | §1 D23 | covered |
| p.35 | `Prop 2.6.4` 和的方差 | §2 T14 | covered |
| p.35 | `Def 2.6.5` 不相关 | §1 D24 | covered |
| p.36 | `Ex 2.6.6` 依赖但不相关 | §1 D24; 题解 §1 A9 | covered |
| p.36 | §2.6.4 卷积 (离散 / 连续 / 一般) | §2 T15 | covered |
| p.36 | `Ex 2.6.7` 两个均匀之和 (三角密度) | §2 T15 | covered |
| p.37 | `Thm 2.6.8` 独立正态之和 (+两条证明) | §2 T16 | covered |
| p.37 | `Def 2.7.1` m.g.f. + 存在域 (Exp / Cauchy) | §1 D25 | covered |
| p.38 | `Prop 2.7.2` 独立和 MGF + 证明 | §2 T17 | covered |
| p.38 | `Thm 2.7.3` MGF 唯一性 | §2 T18 | covered |
| p.38 | `Prop 2.7.4` $M^{(k)}(0)=E[X^k]$ + Taylor | §2 T19 | covered |
| p.38 | §2.7.4 MGF 表 (5 行) | §3 B 表 | covered |
| p.38 | `Ex 2.7.5` Poisson 的均值与方差 | §1 D9 矩栏; §2 T19 | covered |
| p.39 | `Ex 2.7.6` 独立 Poisson 之和 | §2 T17, T18; 题解 §1 A11 | covered |
| p.39 | `Ex 2.7.7` 独立正态之和 (MGF) | §2 T16, T17 | covered |
| p.39 | `Thm 2.8.1` Markov (+两条推论) | §2 T20 | covered |
| p.40 | `Thm 2.8.2` Chebyshev | §2 T21 | covered |
| p.40 | `Def 2.8.3` 依概率收敛 | §1 D26 | covered |
| p.40 | `Thm 2.8.4` WLLN + 证明 | §2 T22 | covered |
| p.40 | `Rem 2.8.5` 独立性为何重要 | §2 T22 | covered |
| p.41 | `Def 2.8.6` 依分布收敛 | §1 D27 | covered |
| p.41 | `Thm 2.8.7` CLT + m.g.f. sketch | §2 T23 | covered |
| p.41 | `Rem 2.8.8` CLT 不需要 MGF | §2 T23 | covered |
| p.42–43 | Chapter 2 Summary of Key Formulas (CDF/PMF/PDF, 分布, 期望方差协方差, 联合/独立/卷积, 变换采样, MGF, 不等式与极限) | §3 A/B/C 三表; §2 T1–T23 | covered |

> 说明: 原文未编号的小节 (`§2.1.2`, `§2.3.1` 正文段, `§2.4.1` 动机段, `§2.5.6`, `§2.6.4`, `§2.7.4` 的例子段) 均已并入相邻编号条目或独立成 T 条, 不另列行.

### B. 交叉核对

| source | 内容 | 结果 |
|---|---|---|
| `Lec/Lec02 ... Ch02 讲义.md` | 逐条同编号; 证明细节 (cdf 五性质、Poisson 四因子、LOTUS 分组、Var 和、卷积换元、WLLN、CLT sketch) | 已吸收; **无实质冲突**. 唯一差异见下两行 |
| 同上 §2.7 | 讲义把 `Thm 2.7.3` (唯一性) 单列为 §2.7.3, 于是其 §2.7.4 / §2.7.5 比 PDF 的 §2.7.3 / §2.7.4 **后移一节** | 本文按 **PDF** 小节号: §2.7.3 = 由导数得矩, §2.7.4 = 例子; 条目号 `Thm 2.7.3` / `Prop 2.7.4` 不受影响 |
| 同上 §2.6 | `Prop 2.6.2` 在 PDF 属 §2.6.1 末, 讲义放在 §2.6.2 标题之后 | 本文按 PDF; 内容一致 |
| `cheatsheet.md` Ch2 | 全部 Ch2 条目 (Def / Prop / Thm / Ex) 的编号与假设 | 一致 (含 Geom 从 1 起、Cauchy 无矩、两种收敛的强弱) |
| `题集/题集02 ...` | P1–P22 证明归档 + 22 道练习 | 本文条目可覆盖其全部知识点; 题集侧重证明归档, 本文侧重陈述、信号与陷阱 |
| `Lec/Lec01 ... 目录索引.md` | 写 Ch1 = p.6–25, Ch2 = p.21–43 | **页码冲突**: 两段在 21–25 重叠. 按页脚实际值 Ch1 = 6–20, Ch2 = 21–43; 本文按 PDF 实际页 |
| `exam-review/Review02 往年试卷考点分析.md` | 把 Test01(sol) Q2 (CLT) 标为"Quiz1 不考" | 那是 **Quiz1** 范围; **final 范围含 §2.8**, 故本文把 Q2 列为正式映射 (§4) |

### C. 本文自拟 / 拓展条目

| 条目 | 类型 | 依据 |
|---|---|---|
| §1 D28 泊松极限的"收敛"含义 | `(自拟)` | 澄清 `Prop 2.2.7` 末尾的依分布收敛措辞 |
| §1 D4–D14 分布卡 (定义 / 矩 / 性质) | `(自拟)` `[拓展]` | `Tut04` Q2; 矩与性质并入各 D 条目 |
| §1 D7 / D12 无记忆性 | `(自拟)` `[拓展]` | `Tut03` Q4 |
| §2 T26 密度的凸组合与乘积 | `(自拟)` `[拓展]` | `Tut04` Q1 |
| §2 T18 "为什么必须是开区间" | `(自拟)` | 由唯一性定理的假设推出 (讲义 §2.7 亦讨论) |
| §2 T18 对数正态 / Heyde 反例 | `[拓展]` `了解` | 讲义 §2.7 注记 2; 超出本课工具 |
| §2 T18 四步证明骨架 | `[拓展]` `了解` | 讲义 §2.7; 原文未给证明 |
| §1 D13 $\Gamma$ 函数性质 | `[拓展]` | 原文只给定义; 计算 Gamma 矩必用 |
| §1 D14 $\Phi(-x)=1-\Phi(x)$ | `[拓展]` | 正态对称性; 查表题必用 |
| §2 T4 广义逆变换 | `[拓展]` | `Tut04` Q3; 把 `Prop 2.3.4` 推广到任意 CDF |
| §2 T12 渐近 $ET\approx N\log N$ | `[拓展]` | 讲义 §2.5.6 ($H_N=\log N+\gamma+o(1)$) |
| §1 D23 相关系数 $\rho$ | `[拓展]` | 标准定义; 本课未编号 |
| §1 D27 依概率 ⇒ 依分布 | `[拓展]` | 标准结论; 用于理解两种收敛的强弱 |
| §3 B 表 Geom / Unif / Gamma / NegBin 的 MGF | `[拓展]` | 由 `§2.7.4` 表与 T17/T19 推得; 原文只列 5 行 |
| 技巧归纳 (原 K1–K12) | `(自拟)`, 已迁出 | 全部并入 [Part02 题解思路](<Part02 Ch02 随机变量、分布与极限定理 题解思路.md>) §1 A1–A17; 对照表见该文附录 B |
