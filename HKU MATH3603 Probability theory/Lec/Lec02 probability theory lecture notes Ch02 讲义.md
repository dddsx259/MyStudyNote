# Chapter 2: 随机变量 (random variables), 分布 (distributions) 与极限定理 (limit theorems)

- **来源**: `Lec/Lec01 probability theory lecture notes.pdf` Chapter 2 (p.21–43), 含 `Chapter 2 Summary of Key Formulas`
- **课程**: MATH3603 Probability Theory, Zhigang Bao
- **教材**: S. M. Ross, *Introduction to Probability Models*, 9th ed., Ch.1–5 + 本 lecture notes
- **前置**: Ch.1 概率公理 (probability axioms), 条件概率 (conditional probability), 独立性 (independence)
- **本章目标**: 随机变量 (RV) / 累积分布函数 (CDF) / 概率质量函数 (PMF) / 概率密度函数 (PDF); 常用离散与连续分布族; 期望 (expectation), 矩 (moment), 方差 (variance); 随机向量 (random vector) 与联合分布 (joint distribution); 独立性, 协方差 (covariance), 和的分布 (convolution); 矩母函数 (MGF, moment generating function); 马尔可夫不等式 (Markov's inequality), 切比雪夫不等式 (Chebyshev's inequality), 弱大数定律 (WLLN), 中心极限定理 (CLT)

---

## 阅读说明

1. **编号完全沿用教材**. 本讲义每一条目都带教材原编号:
   - `Def 2.x.y` = Definition, `Prop` = Proposition, `Thm` = Theorem, `Ex` = Example, `Rem` = Remark.
   - 教材本章**没有**独立编号的 `Exercise` 环境; 课堂练习与可考题就是各条 **Example** (Ex 2.1.3, 2.4.2, 2.5.9, 2.6.6, 2.7.5 …). 本讲义把**每一条 Example 都按原文位置展开为「题目 + 解答」**, 因此不存在"漏讲的练习题".
   - 章末另有 **配套练习索引** (Tutorial / Homework 题号 → 本章小节) 与 **拓展练习 (自拟)**.
2. 凡**非纯定义**的陈述均紧跟 `**证明**` 或 `**证明思路**`; 纯定义标 `**定义, 无需证明**`.
3. 教材未编号但证明中被反复使用的工具 (如概率的连续性) 标 **引理 (自拟)**.
4. 英文专有名词首次出现标注中文 (English); 同一文件内后续不再重复标注.
5. 拓展内容 (教材本章未写、为衔接 Ch.4/Ch.5 或作业) 一律标 **拓展**.

---

## 2.1 随机变量与分布函数 (Random Variables and Distribution Functions)

### 2.1.1 随机变量作为结果的数值刻画

#### Def 2.1.1 随机变量 (random variable)

设 $(S,\mathcal{F},P)$ 为概率空间. 本讲义中**实值随机变量**就是一个函数
$$X:S\longrightarrow\mathbb{R}.$$
即给每个结果 (outcome) $\omega\in S$ 赋一个实数 $X(\omega)$.

**定义, 无需证明**.

#### Rem 2.1.2 可测性注记 (measurability)

在测度论概率 (measure-theoretic probability) 中, 还需对 $X$ 加额外限制 (可测性: 要求 $\{X\le x\}\in\mathcal{F}$ 对一切 $x$ 成立), 才能把 $X$ 当作随机变量. 本课取上述简化定义.

**说明**: 本课出现的函数 (示性函数, 连续函数, 分段单调函数等) 都可测, 故简化定义不影响计算; 但写证明时"$\{X\in B\}$ 是事件"这一点必须成立, 否则 $P(X\in B)$ 无意义.

**因为** $\omega$ 不确定, $X(\omega)$ 也不确定; 随机变量把"样本空间上的概率"搬运到"实数轴上的概率".

**事件记号** (教材 p.21): 对任意 $B\subseteq\mathbb{R}$,
$$\{X\in B\}:=\{\omega\in S: X(\omega)\in B\},$$
它是原样本空间中的事件. 特别地
$$P(X=x)=P\bigl(\{\omega:X(\omega)=x\}\bigr).$$

#### Ex 2.1.3 两次抛硬币的正面数 (number of heads in two tosses)

**题目**: 两次公平抛硬币, $S=\{HH,HT,TH,TT\}$. 令 $X$ 为正面 (heads) 个数. 求 $X$ 在各结果上的取值与值域.

**解答**: $X(HH)=2$, $X(HT)=X(TH)=1$, $X(TT)=0$. 故 $X\in\{0,1,2\}$. 四结果等概率 $1/4$, 于是
$$P(X=2)=\tfrac14,\qquad P(X=1)=\tfrac12,\qquad P(X=0)=\tfrac14.$$
这里 $X$ 把 4 个结果压成 3 个数值: 概率"按原像聚合". 一般地 $P(X=k)=\sum_{\omega:X(\omega)=k}P(\{\omega\})$.

#### Ex 2.1.4 剪绳 (cutting a rope)

**题目**: 长 1 的绳在均匀选取的点 $\omega\in[0,1]$ 处剪断. 定义 $X(\omega)=\omega$, $L(\omega)=\min\{\omega,1-\omega\}$. 说明二者的随机变量含义.

**解答**: $\omega$ 连续均匀, 故
$$P(X=x)=0\quad\text{对每个固定 }x\in[0,1],$$
但区间概率有信息: $P(a<X\le b)=b-a$ ($0\le a<b\le 1$).

$L$ 是"较短一段的长度": 值域 $[0,1/2]$. 剪点靠近端点 ($\omega\approx0$ 或 $1$) 时 $L\approx0$; 靠近中点时 $L\approx1/2$. 对 $0\le t\le 1/2$,
$$P(L>t)=P(t<\omega<1-t)=1-2t,$$
故 $F_L(t)=P(L\le t)=2t$ ($0\le t\le1/2$), 密度 $f_L(t)=2$ on $[0,1/2]$. 即 $L\sim\mathrm{Unif}[0,1/2]$.

**要点**: $L=g(X)$ 是 $X$ 的函数 (即 $L$ 也是随机变量); "求 $g(X)$ 的分布"是 §3.5 的主题.

### 2.1.2 离散与连续行为

#### Ex 2.1.5 两颗公平骰子 (two fair dice)

**题目**: 掷两颗公平骰子, $X$ 为点数和, $Y$ 为显示 3 的骰子个数. 求 $P(X=2)$, $P(Y=2)$, $P(Y=0)$.

**解答**: 36 个等可能有序对.

- $X=2$ 只有 $(1,1)$: $P(X=2)=P(\{(1,1)\})=1/36$.
- $Y=2$ 只有 $(3,3)$: $P(Y=2)=1/36$.
- $Y=0$: 两颗都不是 3, 每颗 5 种, 故 $P(Y=0)=(5/6)^2=25/36$.

**关键对照 (教材的用意)**: 对连续型随机变量, 单点概率通常为 0. 例如剪点 $X\sim\mathrm{Unif}[0,1]$ 时 $P(X=x)=0$ 对每个固定 $x$ 成立. 但**这不意味着"没有信息"**: 单点概率为 0 只说明"哪一点"不重要, 分布信息在区间或更一般的集合上:
$$P(a<X\le b),\qquad P(X\in[a,b]),\qquad P(X\le b).$$

### 2.1.3 累积分布函数 (cumulative distribution functions)

#### Def 2.1.6 累积分布函数 (cumulative distribution function, c.d.f.)

随机变量 $X$ 的累积分布函数定义为
$$F_X(x):=P(X\le x),\qquad x\in\mathbb{R}.$$

**定义, 无需证明**.

**作用**: $F_X$ 记录了每个左半直线 $(-\infty,x]$ 的概率, 因而决定所有区间概率. 若 $a<b$,
$$P(a<X\le b)=P(X\le b)-P(X\le a)=F_X(b)-F_X(a).$$

#### Prop 2.1.7 累积分布函数的基本性质 (basic properties of a c.d.f.)

设 $F_X$ 为某随机变量的 c.d.f., 则

(i) $F_X$ 非降 (nondecreasing);
(ii) $\lim_{x\to-\infty}F_X(x)=0$, $\lim_{x\to\infty}F_X(x)=1$;
(iii) $F_X$ 右连续 (right-continuous): $F_X(x)=\lim_{h\downarrow0}F_X(x+h)$;
(iv) 左极限 $F_X(x-):=\lim_{h\downarrow0}F_X(x-h)=P(X<x)$ 对每个 $x$ 存在;
(v) c.d.f. 在 $x$ 处的跳跃 (jump) 等于该点的点质量 (point mass):
$$P(X=x)=F_X(x)-F_X(x-).$$

**证明**:

(i) 若 $a\le b$, 则 $\{X\le a\}\subseteq\{X\le b\}$, 由 Ch.1 概率的单调性 (Prop 1.1.10(4)) 得 $F_X(a)\le F_X(b)$.

(ii)(iii)(iv) 由**概率的连续性** (见下方引理) 作用于单调事件列得到:
令 $x_n\downarrow-\infty$, 则 $\{X\le x_n\}\downarrow\varnothing$, 故 $F_X(x_n)\to P(\varnothing)=0$;
令 $y_n\uparrow\infty$, 则 $\{X\le y_n\}\uparrow S$, 故 $F_X(y_n)\to P(S)=1$;
令 $h_n\downarrow0$, 则 $\{X\le x+h_n\}\downarrow\{X\le x\}$, 故 $F_X(x+h_n)\to F_X(x)$ (右连续);
令 $h_n\downarrow0$, 则 $\{X\le x-h_n\}\uparrow\{X<x\}$, 故 $F_X(x-h_n)\to P(X<x)$ (左极限存在且等于 $P(X<x)$).

(v) 因 $\{X\le x\}=\{X<x\}\,\dot\cup\,\{X=x\}$ (不交并), 两边取概率并相减:
$$P(X=x)=P(X\le x)-P(X<x)=F_X(x)-F_X(x-).$$

**引理 (自拟) 概率的连续性 (continuity of probability).** 若 $A_n\uparrow A$ (即 $A_1\subseteq A_2\subseteq\cdots$, $\bigcup_n A_n=A$), 则 $P(A_n)\to P(A)$; 若 $A_n\downarrow A$, 则 $P(A_n)\to P(A)$.

**证明**: 递增情形令
$$B_1=A_1,\qquad B_k=A_k\setminus A_{k-1}\ (k\ge2).$$
则 $B_k$ 两两不交, 且 $\bigcup_{k=1}^{n}B_k=A_n$, $\bigcup_{k=1}^{\infty}B_k=A$. 由可数可加性 (countable additivity),
$$P(A)=\sum_{k=1}^{\infty}P(B_k)=\lim_{n\to\infty}\sum_{k=1}^{n}P(B_k)=\lim_{n\to\infty}P(A_n).$$
递减情形对补集用递增情形: $A_n^c\uparrow A^c$, 故 $P(A_n^c)\to P(A^c)$, 即 $1-P(A_n)\to1-P(A)$, 亦即 $P(A_n)\to P(A)$. $\square$

**推论 (常用)**: 若 $a<b$,
$$P(a\le X\le b)=F_X(b)-F_X(a-).$$
**证明**: $\{a\le X\le b\}=\{X\le b\}\setminus\{X<a\}$, 两者有包含关系, 故概率相减:
$$P(a\le X\le b)=F_X(b)-P(X<a)=F_X(b)-F_X(a-).\qquad\square$$

#### Ex 2.1.8 两次抛硬币正面数的 c.d.f.

**题目**: $X$ 为两次公平抛硬币的正面数, $P(X=0)=1/4$, $P(X=1)=1/2$, $P(X=2)=1/4$. 写出 $F_X$ 并说明跳跃.

**解答**:
$$F_X(x)=\begin{cases}0,& x<0,\\[2pt] \tfrac14,& 0\le x<1,\\[2pt] \tfrac34,& 1\le x<2,\\[2pt] 1,& x\ge2.\end{cases}$$

**验证与要点**:

- 右连续: 在跳跃点取右端值, 如 $F_X(1)=\tfrac34=\lim_{h\downarrow0}F_X(1+h)$.
- 跳跃高度: $F_X(k)-F_X(k-)=P(X=k)$. 如 $k=1$: $\tfrac34-\tfrac14=\tfrac12=P(X=1)$ ✓.
- 阶梯函数 (step function) 的跳跃点即点质量所在; 连续段内部无质量.

### 2.1.4 概率质量函数 (probability mass functions)

#### Def 2.1.9 离散随机变量与概率质量函数 (discrete random variable and p.m.f.)

若随机变量 $X$ 的取值集合为有限集或可数无限集, 称 $X$ **离散 (discrete)**. 其**概率质量函数** (p.m.f.) 为
$$p_X(x):=P(X=x).$$

**定义, 无需证明**.

若可能取值为 $x_1,x_2,\ldots$, 则以下三条成立:
$$p_X(x_i)\ge0,\qquad \sum_i p_X(x_i)=1,\qquad F_X(b)=\sum_{x_i\le b}p_X(x_i).$$
反之 (由点质量恢复 c.d.f. 的跳跃):
$$p_X(x)=F_X(x)-F_X(x-).$$

**证明**:

- **非负**: $p_X(x_i)=P(\{X=x_i\})\ge0$ 由概率的非负性.
- **归一**: 事件 $\{X=x_i\}$ 两两不交 (取值不同), 且 $\bigcup_i\{X=x_i\}=S$ (因 $X$ 在 $\{x_i\}$ 中取值), 故由可数可加性
  $$\sum_i p_X(x_i)=P\Bigl(\bigcup_i\{X=x_i\}\Bigr)=P(S)=1.$$
- **c.d.f. 表示**: $\{X\le b\}=\bigcup_{x_i\le b}\{X=x_i\}$ 为可数不交并, 故
  $$F_X(b)=P(X\le b)=\sum_{x_i\le b}p_X(x_i).$$
- **反推**: 由 Prop 2.1.7(v) 即得. $\square$

---

## 2.2 重要的离散分布 (Important Discrete Distributions)

### 2.2.1 伯努利试验与指示变量

**伯努利试验 (Bernoulli trial)**: 只有两个指定结果——成功 (success) 与失败 (failure)——的试验, 设 $P(\text{成功})=p$, $P(\text{失败})=1-p$.

#### Def 2.2.1 伯努利分布 (Bernoulli distribution)

若
$$P(X=1)=p,\qquad P(X=0)=1-p,$$
则称 $X$ 服从参数为 $p$ 的伯努利分布, 记 $X\sim\mathrm{Bernoulli}(p)$. 此处 $X$ 记录"一次伯努利试验是否成功".

**定义, 无需证明**. **归一化**: $p+(1-p)=1$, 显然.

#### Def 2.2.2 指示随机变量 (indicator random variable)

对事件 $A$, 其指示函数 (indicator) 为
$$\mathbf{1}_A(\omega)=\begin{cases}1,& \omega\in A,\\ 0,& \omega\notin A.\end{cases}$$

**定义, 无需证明**.

**结论**: $\mathbf{1}_A\sim\mathrm{Bernoulli}(P(A))$.

**证明**: $P(\mathbf{1}_A=1)=P(A)$, $P(\mathbf{1}_A=0)=P(A^c)=1-P(A)$, 与 Def 2.2.1 对照即得. $\square$

**要点**: 示性函数是本章最重要的技巧——把"是否发生"变成 $0/1$ 随机变量, 从而可用**期望的线性性** (Prop 2.5.8) 求"发生次数"的期望, 且**不需要独立性**.

### 2.2.2 二项分布 (binomial distribution)

#### Def 2.2.3 二项分布

进行 $n$ 次相互独立的伯努利试验, 每次成功概率为 $p$. 令 $X$ 为成功次数, 则
$$X\sim\mathrm{Bin}(n,p),\qquad P(X=k)=\binom{n}{k}p^k(1-p)^{n-k},\quad k=0,1,\ldots,n.$$

**定义, 无需证明**.

**PMF 推导**: 在 $n$ 个位置中选 $k$ 个放"成功", 有 $\binom{n}{k}$ 种; 每种指定的成功–失败模式 (pattern) 概率为 $p^k(1-p)^{n-k}$ (独立性使概率相乘); 各模式互不交, 相加即得.

**归一化验证**:
$$\sum_{k=0}^{n}\binom{n}{k}p^k(1-p)^{n-k}=(p+(1-p))^n=1$$
(二项式定理, binomial theorem).

### 2.2.3 几何分布与负二项分布

#### Def 2.2.4 几何分布 (geometric distribution)

令 $X$ 为"首次成功所需的伯努利试验次数", 则
$$X\sim\mathrm{Geom}(p),\qquad P(X=k)=(1-p)^{k-1}p,\quad k=1,2,\ldots$$

**定义, 无需证明**.

**推导**: 前 $k-1$ 次全失败、第 $k$ 次成功, 独立性使概率为 $(1-p)^{k-1}p$.

**归一化验证**: 记 $q=1-p$, 当 $0<p\le1$ 时
$$\sum_{k=1}^{\infty}q^{k-1}p=p\sum_{k=0}^{\infty}q^k=\frac{p}{1-q}=1.$$

**约定提醒**: 本课几何分布**从 $k=1$ 起** (计"试验次数"). 另一常见约定是"首次成功前的失败次数"(从 0 起, PMF 为 $q^kp$), 两者差 1; 做题必须看题面约定, 混用是高频错误.

#### Def 2.2.5 负二项分布 (negative binomial distribution)

令 $X$ 为"取得第 $r$ 次成功所需的伯努利试验次数", 则
$$X\sim\mathrm{NegBin}(r,p),\qquad X\in\{r,r+1,\ldots\},$$
$$P(X=k)=\binom{k-1}{r-1}p^{r}(1-p)^{k-r},\quad k=r,r+1,\ldots$$

**定义, 无需证明**.

**推导**: 第 $k$ 次必须是第 $r$ 次成功; 前 $k-1$ 次中恰有 $r-1$ 次成功, 位置选法 $\binom{k-1}{r-1}$; 每个模式概率 $p^{r}(1-p)^{k-r}$. 故上式.

**归一化验证**: 用负二项式级数 (negative binomial series)
$$\sum_{k=r}^{\infty}\binom{k-1}{r-1}x^{k-r}=\frac{1}{(1-x)^r},\qquad |x|<1.$$
取 $x=1-p$ 得 $\sum_k P(X=k)=p^r\cdot\frac{1}{p^r}=1$.

**证明 (级数恒等式)**: 由 $\frac{1}{(1-x)^r}=(1-x)^{-r}$ 的 Taylor 展开, 第 $m$ 项系数为
$$\frac{(-r)(-r-1)\cdots(-r-m+1)}{m!}(-x)^m=\binom{r+m-1}{m}x^m.$$
令 $m=k-r$ 即 $\binom{k-1}{k-r}=\binom{k-1}{r-1}$, 得证. $\square$

**结构解释 (与几何的关系)**: 第 $r$ 次成功可拆成 $r$ 段独立几何等待 (第 1 次成功, 再到第 2 次, …, 再到第 $r$ 次), 这是 §2.5.6 与 Ch.5 反复使用的"分段等待"技巧.

### 2.2.4 泊松分布 (Poisson distribution)

#### Def 2.2.6 泊松分布

对 $\lambda>0$, 若
$$P(X=k)=e^{-\lambda}\frac{\lambda^k}{k!},\qquad k=0,1,2,\ldots,$$
则称 $X$ 服从参数为 $\lambda$ 的泊松分布, 记 $X\sim\mathrm{Poisson}(\lambda)$.

**定义, 无需证明**.

**归一化验证**:
$$\sum_{k=0}^{\infty}e^{-\lambda}\frac{\lambda^k}{k!}=e^{-\lambda}\sum_{k=0}^{\infty}\frac{\lambda^k}{k!}=e^{-\lambda}e^{\lambda}=1.$$

**应用背景**: 泊松随机变量常用于刻画**固定时间区间或固定区域内"稀有事件"的计数**, 如一页纸上的印刷错误数、给定期间的事故数.

### 2.2.5 泊松逼近二项律 (Poisson approximation to the binomial law)

当试验次数很大、单次成功概率很小, 而二者乘积适中时, 二项律的极限给出泊松律.

#### Prop 2.2.7 泊松极限 (Poisson limit)

设 $X_n\sim\mathrm{Bin}(n,p_n)$ 且
$$np_n\longrightarrow\lambda\in(0,\infty).$$
则对每个固定 $k\ge0$,
$$P(X_n=k)\longrightarrow e^{-\lambda}\frac{\lambda^k}{k!}.$$
即 $X_n$ 依分布收敛 (converges in distribution) 到 $\mathrm{Poisson}(\lambda)$.

**证明**: 只需考虑 $p_n=\lambda/n$ 的情形, 一般情形同理. 对固定 $k$,
$$
\begin{aligned}
P(X_n=k)
&=\binom{n}{k}\Bigl(\frac{\lambda}{n}\Bigr)^{k}\Bigl(1-\frac{\lambda}{n}\Bigr)^{n-k}\\
&=\frac{n(n-1)\cdots(n-k+1)}{n^{k}}\cdot\frac{\lambda^{k}}{k!}\cdot\Bigl(1-\frac{\lambda}{n}\Bigr)^{n}\Bigl(1-\frac{\lambda}{n}\Bigr)^{-k}.
\end{aligned}
$$
第一因子 (共 $k$ 个因子除以 $n^k$) 趋于 $1$; 最后因子趋于 $1$ (因 $\lambda/n\to0$); 而
$$\Bigl(1-\frac{\lambda}{n}\Bigr)^{n}\longrightarrow e^{-\lambda}.$$
三个极限相乘即得 $e^{-\lambda}\lambda^k/k!$. $\square$

**一般 $p_n$ 的处理**: 由 $np_n\to\lambda$ 得 $p_n\to0$ 且 $np_n=\lambda+o(1)$, 于是 $(np_n)^k\to\lambda^k$, 而
$$(1-p_n)^n=\exp\bigl(n\log(1-p_n)\bigr),\qquad n\log(1-p_n)=n\bigl(-p_n+O(p_n^2)\bigr)=-np_n+nO(p_n^2)\to-\lambda,$$
故 $(1-p_n)^n\to e^{-\lambda}$; 再乘上 $\prod_{j=0}^{k-1}(1-j/n)\to1$ 与 $(1-p_n)^{-k}\to1$, 结论同.

**直觉**: 二项律描述"有限 $n$ 次、每次概率 $p$"; 泊松律是"$n\to\infty$, $p\to0$, $np\to\lambda$"的极限计数律. 例: 一本书 500 页, 每页印刷错误数 $\sim\mathrm{Poisson}(0.2)$ 近似于"500 页 × 每页平均 0.2 个错误"的稀疏计数.

**常用矩 (此处先给结论, 证明见 §2.4 与 §2.7)**:
$$EX=\lambda,\qquad \mathrm{Var}(X)=\lambda.$$

---

## 2.3 连续随机变量 (Continuous Random Variables)

### 2.3.1 概率密度函数 (probability density functions)

#### Def 2.3.1 连续随机变量与概率密度函数 (continuous random variable and p.d.f.)

若存在非负可积函数 $f_X:\mathbb{R}\to[0,\infty)$ 使
$$F_X(x)=P(X\le x)=\int_{-\infty}^{x}f_X(u)\,du,$$
则本讲义称 $X$ **连续 (continuous)**, 并称 $f_X$ 为 $X$ 的**概率密度函数** (p.d.f.).

**定义, 无需证明**.

**密度不是概率**. 概率由积分得到:
$$P(a<X\le b)=\int_{a}^{b}f_X(u)\,du.$$
若 $f_X$ 在 $x$ 处连续, 小区间近似为
$$P(x<X\le x+\Delta x)=\int_{x}^{x+\Delta x}f_X(u)\,du\approx f_X(x)\,\Delta x.$$

#### Prop 2.3.2 密度的基本性质 (basic properties of a density)

若 $X$ 的 p.d.f. 为 $f_X$, 则

(i) $f_X(x)\ge0$ 且 $\int_{-\infty}^{\infty}f_X(x)\,dx=1$;
(ii) 对每个固定 $x$, $P(X=x)=0$;
(iii) 对每个区间 $[a,b]$, $\displaystyle P(a\le X\le b)=\int_{a}^{b}f_X(x)\,dx$;
(iv) 更一般地, 对充分正则 (sufficiently regular) 的集合 $B\subseteq\mathbb{R}$, $\displaystyle P(X\in B)=\int_{B}f_X(x)\,dx$.

又, 凡 $F_X$ 在 $x$ 处可微, 就有 $F_X'(x)=f_X(x)$.

**证明**:

(i) 非负性是定义的一部分; 归一性由 $F_X(\infty)=1$ 得
$$\int_{-\infty}^{\infty}f_X(x)\,dx=\lim_{b\to\infty}\int_{-\infty}^{b}f_X(u)\,du=\lim_{b\to\infty}F_X(b)=1.$$

(ii) 对 $h>0$, $\{X=x\}\subseteq\{x-h<X\le x\}$, 故
$$P(X=x)\le P(x-h<X\le x)=\int_{x-h}^{x}f_X(u)\,du\le\int_{x-h}^{x}\bigl(f_X(u)\bigr)\,du\longrightarrow0\quad(h\downarrow0),$$
最后一步因为可积函数的积分对区间长度绝对连续 (absolute continuity of the integral). 故 $P(X=x)=0$.

(iii) 设 $a\le b$, 由 c.d.f. 与微积分基本定理 (fundamental theorem of calculus):
$$P(a\le X\le b)=F_X(b)-F_X(a-)=\int_{-\infty}^{b}f_X-\int_{-\infty}^{a}f_X=\int_{a}^{b}f_X.$$
(此处 $F_X(a-)=F_X(a)$ 由 (ii) 得; 端点的点质量为零.)

(iv) 由 (iii) 与测度论的标准延拓 (从区间到 Borel 集), 或用简单函数逼近示性函数再取极限.

**$F_X'=f_X$**: 若 $F_X$ 在 $x$ 可微, 由 $F_X(x+h)-F_X(x)=\int_x^{x+h}f_X$ 与 $h\to0$ 得导数即 $f_X(x)$. $\square$

### 2.3.2 均匀分布 (uniform distribution)

#### Def 2.3.3 均匀分布

若 $a<b$ 且
$$f_X(x)=\begin{cases}\dfrac{1}{b-a},& a\le x\le b,\\[4pt] 0,&\text{otherwise},\end{cases}$$
则称 $X$ 在 $[a,b]$ 上均匀, 记 $X\sim\mathrm{Unif}[a,b]$. 其 c.d.f. 为
$$F_X(x)=\begin{cases}0,& x<a,\\[3pt] \dfrac{x-a}{b-a},& a\le x\le b,\\[3pt] 1,& x>b.\end{cases}$$

**定义, 无需证明**.

**验证**: $\int_a^b\frac{1}{b-a}\,dx=1$; 对 $a\le x\le b$, $F_X(x)=\int_a^x\frac{du}{b-a}=\frac{x-a}{b-a}$. 故区间概率只依赖长度: $P(c<X\le d)=\frac{d-c}{b-a}$. $\square$

### 2.3.3 逆变换采样 (inverse transform sampling)

c.d.f. 可用来**生成**指定分布的随机变量 (这是 Monte Carlo 的基础).

#### Prop 2.3.4 连续可逆情形的逆变换 (inverse transform in the continuous invertible case)

设 $U\sim\mathrm{Unif}[0,1]$, $F$ 为连续、严格递增的 c.d.f., 定义
$$X=F^{-1}(U).$$
则 $X$ 的 c.d.f. 为 $F$.

**证明**: 对每个 $x$,
$$P(X\le x)=P\bigl(F^{-1}(U)\le x\bigr)=P\bigl(U\le F(x)\bigr)=F(x),$$
最后一步用了 $P(U\le t)=t$ 对 $0\le t\le1$ 成立, 以及 $F(x)\in[0,1]$. (严格递增保证 $F^{-1}(U)\le x\iff U\le F(x)$.) $\square$

**拓展 (Tut4 Q3, 一般 c.d.f.)**: 对任意 c.d.f. $F$, 取广义逆 (generalized inverse)
$$F^{-1}(u):=\inf\{x\in\mathbb{R}: F(x)\ge u\},\qquad 0<u<1.$$
则同样有 $F^{-1}(U)\stackrel{d}{=}X$ 且 $F^{-1}(U)$ 的 c.d.f. 为 $F$.

**证明思路**: 关键是等价关系
$$F^{-1}(u)\le x\iff u\le F(x),$$
它只用到 $F$ 非降且右连续. 于是 $P(F^{-1}(U)\le x)=P(U\le F(x))=F(x)$ (当 $F(x)\in[0,1]$; 端点情形单独验证). $\square$

### 2.3.4 指数分布与伽马分布

#### Def 2.3.5 指数分布 (exponential distribution)

对 $\lambda>0$, 若
$$f_X(x)=\lambda e^{-\lambda x},\qquad x\ge0,$$
则称 $X$ 服从速率 (rate) 为 $\lambda$ 的指数分布, 记 $X\sim\mathrm{Exp}(\lambda)$. 其 c.d.f. 为
$$F_X(x)=\begin{cases}0,& x<0,\\ 1-e^{-\lambda x},& x\ge0.\end{cases}$$

**定义, 无需证明**.

**验证**: $\int_0^\infty\lambda e^{-\lambda x}dx=\bigl[-e^{-\lambda x}\bigr]_0^\infty=1$; 对 $x\ge0$, $F_X(x)=1-e^{-\lambda x}$. 故**生存函数 (survival function)** $P(X>x)=e^{-\lambda x}$.

**意义**: 指数分布刻画泊松过程 (Poisson process) 中**首次事件**的等待时间, 正如几何分布刻画首次成功所需的伯努利试验次数 (离散 ↔ 连续对照).

#### Def 2.3.6 伽马分布 (gamma distribution)

对形状参数 (shape) $\alpha>0$ 与速率参数 (rate) $\lambda>0$, 若
$$f_X(x)=\frac{\lambda^{\alpha}}{\Gamma(\alpha)}x^{\alpha-1}e^{-\lambda x},\qquad x>0,$$
则记 $X\sim\mathrm{Gamma}(\alpha,\lambda)$, 其中伽马函数 (gamma function)
$$\Gamma(\alpha)=\int_{0}^{\infty}e^{-u}u^{\alpha-1}\,du.$$

**定义, 无需证明**.

**归一化验证**: 令 $u=\lambda x$ (故 $dx=du/\lambda$),
$$\int_0^\infty\frac{\lambda^\alpha}{\Gamma(\alpha)}x^{\alpha-1}e^{-\lambda x}dx=\frac{1}{\Gamma(\alpha)}\int_0^\infty u^{\alpha-1}e^{-u}\,du=1.$$

**性质补充** (证明见 Ch.5, 或由定义直接算):

- $\Gamma(\alpha+1)=\alpha\Gamma(\alpha)$ (分部积分), 特别 $\Gamma(n)=(n-1)!$ 对正整数 $n$.
- $\alpha=1$ 时 $\mathrm{Gamma}(1,\lambda)=\mathrm{Exp}(\lambda)$.
- $\alpha$ 为正整数时, 伽马律描述泊松过程中**第 $\alpha$ 次事件**的等待时间 (Ch.5 §5.3 用"$\alpha$ 个独立指数之和"证明).

**证明 ($\Gamma(\alpha+1)=\alpha\Gamma(\alpha)$)**:
$$\Gamma(\alpha+1)=\int_0^\infty u^{\alpha}e^{-u}du=\bigl[-u^{\alpha}e^{-u}\bigr]_0^\infty+\alpha\int_0^\infty u^{\alpha-1}e^{-u}du=\alpha\Gamma(\alpha).\qquad\square$$

**拓展 (无记忆性, memorylessness; 教材 Ch.5 §5.1.2)**: $X\sim\mathrm{Exp}(\lambda)$ 满足
$$P(X>s+t\mid X>s)=P(X>t),\qquad s,t\ge0.$$

**证明**: $P(X>s)=e^{-\lambda s}$, 故
$$P(X>s+t\mid X>s)=\frac{P(X>s+t)}{P(X>s)}=\frac{e^{-\lambda(s+t)}}{e^{-\lambda s}}=e^{-\lambda t}=P(X>t).\qquad\square$$

**注**: 指数分布是唯一具有该性质的**连续**分布 (几何分布是离散版的唯一者). 该性质是 Ch.5 泊松过程的"无记忆"直观来源.

### 2.3.5 高斯分布或正态分布 (Gaussian or normal distribution)

#### Def 2.3.7 正态分布 (normal distribution)

若
$$f_X(x)=\frac{1}{\sqrt{2\pi}\,\sigma}\exp\Bigl(-\frac{(x-\mu)^2}{2\sigma^2}\Bigr),\qquad x\in\mathbb{R},$$
则称 $X$ 服从均值为 $\mu$、方差参数为 $\sigma^2>0$ 的正态分布, 记 $X\sim N(\mu,\sigma^2)$.

对**标准正态 (standard normal)** $Z\sim N(0,1)$, 记
$$\varphi(x)=\frac{1}{\sqrt{2\pi}}e^{-x^2/2},\qquad \Phi(x)=\int_{-\infty}^{x}\varphi(u)\,du.$$

**定义, 无需证明**.

一般正态密度由平移与缩放得到:
$$f_X(x)=\frac{1}{\sigma}\varphi\Bigl(\frac{x-\mu}{\sigma}\Bigr).$$

#### Prop 2.3.8 高斯密度已归一 (the Gaussian density is normalized)

$$\int_{-\infty}^{\infty}\varphi(x)\,dx=1.$$

**证明**: 令
$$I=\int_{-\infty}^{\infty}e^{-x^2/2}\,dx.$$
则 (用 Fubini 把一维积分的乘积写成二重积分)
$$I^{2}=\int_{\mathbb{R}^2}e^{-(x^{2}+y^{2})/2}\,dx\,dy.$$
换极坐标 $x=r\cos\theta$, $y=r\sin\theta$, $dx\,dy=r\,dr\,d\theta$:
$$I^{2}=\int_{0}^{2\pi}\!\!\int_{0}^{\infty}e^{-r^{2}/2}r\,dr\,d\theta=2\pi\Bigl[-e^{-r^2/2}\Bigr]_0^\infty=2\pi.$$
故 $I=\sqrt{2\pi}$, 即 $\int\varphi=1$. $\square$

#### Prop 2.3.9 正态变量的仿射变换 (affine transformations of a normal variable)

若 $X\sim N(\mu,\sigma^{2})$, $Y=aX+b$ 且 $a\neq0$, 则
$$Y\sim N(a\mu+b,\;a^{2}\sigma^{2}).$$
特别地, 若 $Z\sim N(0,1)$, 则 $\mu+\sigma Z\sim N(\mu,\sigma^{2})$.

**证明**: 设 $a>0$. 则
$$F_Y(y)=P(aX+b\le y)=F_X\Bigl(\frac{y-b}{a}\Bigr).$$
求导 (链式法则):
$$f_Y(y)=\frac{1}{a}f_X\Bigl(\frac{y-b}{a}\Bigr)=\frac{1}{a\sigma}\varphi\Bigl(\frac{(y-b)/a-\mu}{\sigma}\Bigr)=\frac{1}{a\sigma}\varphi\Bigl(\frac{y-(a\mu+b)}{a\sigma}\Bigr),$$
这正是 $N(a\mu+b,a^2\sigma^2)$ 的密度.

$a<0$ 时不等式反向: $F_Y(y)=P(X\ge\frac{y-b}{a})=1-F_X(\frac{y-b}{a})+P(X=\frac{y-b}{a})=1-F_X(\frac{y-b}{a})$, 求导得
$$f_Y(y)=-\frac{1}{a}f_X\Bigl(\frac{y-b}{a}\Bigr)=\frac{1}{|a|}f_X\Bigl(\frac{y-b}{a}\Bigr),$$
即密度变换中的 $a$ 换成 $|a|$, 结论相同 (方差 $a^2\sigma^2$ 只看 $|a|$). $\square$

**另一证法 (MGF, 见 §2.7)**: $M_Y(t)=e^{bt}M_X(at)=\exp\bigl((a\mu+b)t+\tfrac12a^2\sigma^2t^2\bigr)$, 由 MGF 唯一性 (Thm 2.7.3) 即得.

---

## 2.4 期望, 矩与方差 (Expectation, Moments, and Variance)

### 2.4.1 期望作为理论平均

设 $X_1,\ldots,X_N$ 为同一实验反复进行的数值结果, 经验平均 (empirical average) 为
$$\bar X_N=\frac{1}{N}\sum_{i=1}^{N}X_i.$$
若离散值 $x$ 出现的频数接近 $Np_X(x)$, 则形式上有
$$\bar X_N\approx\sum_{x}x\,p_X(x).$$
这正是期望定义的动机 (严格的版本是 WLLN, Thm 2.8.4).

#### Def 2.4.1 期望 (expectation)

若 $X$ 离散、p.m.f. 为 $p_X$, 则
$$EX=\sum_{x}x\,p_X(x),$$
只要该和式良定义 (well-defined, 即绝对收敛). 若 $X$ 连续、p.d.f. 为 $f_X$, 则
$$EX=\int_{-\infty}^{\infty}x\,f_X(x)\,dx,$$
只要该积分良定义.

**定义, 无需证明**.

**注 (良定义的含义)**: 若 $\sum_x|x|p_X(x)=\infty$ 或 $\int|x|f_X(x)dx=\infty$, 则 $EX$ 不存在 (不是 $+\infty$, 而是"未定义"). 例见下方柯西分布.

#### Ex 2.4.2 伯努利均值 (Bernoulli mean)

**题目**: $X\sim\mathrm{Bernoulli}(p)$, 求 $EX$.

**解答**: 只有 $0,1$ 两个取值:
$$EX=1\cdot p+0\cdot(1-p)=p.$$

#### Ex 2.4.3 直接求和求二项均值 (binomial mean by direct summation)

**题目**: $X\sim\mathrm{Bin}(n,p)$, 用 p.m.f. 直接求和求 $EX$.

**解答**:
$$
\begin{aligned}
EX&=\sum_{k=0}^{n}k\binom{n}{k}p^{k}(1-p)^{n-k}
=np\sum_{k=1}^{n}\binom{n-1}{k-1}p^{k-1}(1-p)^{(n-1)-(k-1)}\\
&=np\sum_{j=0}^{n-1}\binom{n-1}{j}p^{j}(1-p)^{(n-1)-j}=np\cdot(p+(1-p))^{n-1}=np,
\end{aligned}
$$
其中第二行用了 $k\binom{n}{k}=n\binom{n-1}{k-1}$ 与二项式定理.

**证明 ($k\binom{n}{k}=n\binom{n-1}{k-1}$)**:
$$k\binom{n}{k}=k\cdot\frac{n!}{k!\,(n-k)!}=\frac{n!}{(k-1)!\,(n-k)!}=n\cdot\frac{(n-1)!}{(k-1)!\,((n-1)-(k-1))!}=n\binom{n-1}{k-1}.\qquad\square$$

#### Ex 2.4.4 正态均值 (mean of a normal variable)

**题目**: $X\sim N(\mu,\sigma^2)$, 求 $EX$.

**解答**: 作替换 $y=x-\mu$ (即 $x=y+\mu$):
$$EX=\int_{-\infty}^{\infty}x\frac{1}{\sigma}\varphi\Bigl(\frac{x-\mu}{\sigma}\Bigr)dx=\int_{-\infty}^{\infty}(y+\mu)\frac{1}{\sigma}\varphi\Bigl(\frac{y}{\sigma}\Bigr)dy=\underbrace{\int_{-\infty}^{\infty}y\frac{1}{\sigma}\varphi\Bigl(\frac{y}{\sigma}\Bigr)dy}_{=0\text{ (奇函数)}}+\mu\underbrace{\int_{-\infty}^{\infty}\frac{1}{\sigma}\varphi\Bigl(\frac{y}{\sigma}\Bigr)dy}_{=1}.$$
第一项为 0 因为 $y\mapsto y\varphi(y/\sigma)$ 是奇函数 (odd function), 在对称区间上积分为 0. 故 $EX=\mu$. $\square$

**注**: 也可用 MGF 一阶导: $M_X'(0)=EX$ (Prop 2.7.4).

### 2.4.2 函数的期望: LOTUS

设 $g:\mathbb{R}\to\mathbb{R}$. 要算 $E[g(X)]$, **不必先求 $g(X)$ 的分布** (这是 LOTUS 的威力).

#### Prop 2.4.5 无意识统计员定律 (law of the unconscious statistician, LOTUS)

若 $X$ 离散, 则
$$E[g(X)]=\sum_{x}g(x)\,p_X(x).$$
若 $X$ 连续, 则
$$E[g(X)]=\int_{-\infty}^{\infty}g(x)\,f_X(x)\,dx.$$
(只要相应和式/积分绝对收敛.)

**证明 (离散情形)**: 令 $Y=g(X)$. 把使 $g(x)$ 取同一值 $y$ 的那些 $x$ 归为一组, 则
$$EY=\sum_{y}y\,P(Y=y)=\sum_{y}y\sum_{x:g(x)=y}p_X(x)=\sum_{x}g(x)\,p_X(x).$$
第一步是 $EY$ 的定义; 第二步用 $P(Y=y)=\sum_{x:g(x)=y}P(X=x)$ (不交并); 第三步合并同类项 (每项都是 $g(x)p_X(x)$). $\square$

**证明思路 (连续情形)**: 先对简单函数 $g=\sum_j c_j\mathbf{1}_{B_j}$ 验证:
$$E[g(X)]=\sum_j c_jP(X\in B_j)=\sum_j c_j\int_{B_j}f_X=\int g\,f_X.$$
再对一般 $g$ 用非负简单函数单调逼近 (含正负部分分解), 取极限即得 (Tonelli 定理). $\square$

**自检**: LOTUS 说"在 $X$ 的分布上积分", 而不是"在 $g(X)$ 的分布上积分". 如 $E[X^{2}]=\int x^{2}f_X(x)dx$, 不必先求 $X^2$ 的密度.

### 2.4.3 矩, 方差与标准差

#### Def 2.4.6 矩 (moments)

$X$ 的**第 $k$ 阶矩 (kth moment)** 为
$$E[X^{k}].$$
**第 $k$ 阶中心矩 (kth central moment)** 为
$$E\bigl[(X-EX)^{k}\bigr].$$

**定义, 无需证明**.

#### Def 2.4.7 方差与标准差 (variance and standard deviation)

$$ \mathrm{Var}(X):=E\bigl[(X-EX)^{2}\bigr],\qquad \mathrm{SD}(X):=\sqrt{\mathrm{Var}(X)}. $$

**定义, 无需证明**.

**意义**: 方差度量 $X$ 围绕均值的**离散程度 (dispersion)**. 与 $X$ 同量纲的是标准差.

#### Prop 2.4.8 方差的计算公式 (computational formula for variance)

只要二阶矩有限,
$$\mathrm{Var}(X)=E[X^{2}]-(EX)^{2}.$$

**证明**: 记 $\mu=EX$, 展开平方 (期望的线性性, Prop 2.5.8, 此处已可无条件使用):
$$
\mathrm{Var}(X)=E\bigl[X^{2}-2X\mu+\mu^{2}\bigr]=E[X^{2}]-2\mu E X+\mu^{2}=E[X^{2}]-2\mu^{2}+\mu^{2}=E[X^{2}]-(EX)^{2}.\qquad\square
$$

#### Prop 2.4.9 仿射变换下的方差 (variance under affine transformations)

对 $a,b\in\mathbb{R}$,
$$\mathrm{Var}(aX+b)=a^{2}\mathrm{Var}(X).$$

**证明**: 先算均值 $E(aX+b)=a\mu+b$, 故
$$\mathrm{Var}(aX+b)=E\bigl[(aX+b-(a\mu+b))^{2}\bigr]=E\bigl[a^{2}(X-\mu)^{2}\bigr]=a^{2}\mathrm{Var}(X).\qquad\square$$

**要点**: 平移不改变离散程度; 缩放 $a$ 使方差乘 $a^2$ (故标准差乘 $|a|$).

#### Ex 2.4.10 正态方差 (variance of a normal variable)

**题目**: $X\sim N(\mu,\sigma^{2})$, 求 $\mathrm{Var}(X)$.

**解答**: 作替换 $y=x-\mu$, 再令 $t=y/\sigma$:
$$
\mathrm{Var}(X)=\int_{-\infty}^{\infty}(x-\mu)^{2}\frac{1}{\sigma}\varphi\Bigl(\frac{x-\mu}{\sigma}\Bigr)dx
=\sigma^{2}\int_{-\infty}^{\infty}t^{2}\varphi(t)\,dt=\sigma^{2}.
$$
最后一个积分等于 $1$, 例如用分部积分 (integration by parts).

**证明 ($\int t^{2}\varphi(t)dt=1$)**: 注意 $\varphi'(t)=-t\varphi(t)$, 故 $t^{2}\varphi(t)=-t\varphi'(t)$. 于是
$$\int_{-\infty}^{\infty}t^{2}\varphi(t)\,dt=\Bigl[-t\varphi(t)\Bigr]_{-\infty}^{\infty}+\int_{-\infty}^{\infty}\varphi(t)\,dt=0+1=1,$$
边界项为 0 因为 $t\varphi(t)\to0$ ($|t|\to\infty$). $\square$

### 矩可能不存在 (moments need not exist)

概率密度可以有**重尾 (heavy tails)**. 对**标准柯西密度 (standard Cauchy density)**
$$f_X(x)=\frac{1}{\pi(1+x^{2})},\qquad x\in\mathbb{R},$$
有
$$E[X^{2}]=\int_{-\infty}^{\infty}\frac{x^{2}}{\pi(1+x^{2})}\,dx=\infty.$$
故并非每个随机变量都有有限均值或方差.

**证明 (二阶矩发散)**: 被积函数为 $\frac{x^2}{\pi(1+x^2)}\sim\frac{1}{\pi}$ ($|x|\to\infty$), 故
$$\int_{-\infty}^{\infty}\frac{x^{2}}{\pi(1+x^{2})}dx\ge\int_{|x|\ge1}\frac{x^{2}}{\pi\cdot2x^{2}}dx=\infty.$$
更精确地 $\int_{-R}^{R}\frac{x^2}{\pi(1+x^2)}dx=\frac{2}{\pi}(R-\arctan R)\to\infty$. $\square$

**一阶矩也不存在**: $\int_{-\infty}^{\infty}\frac{|x|}{\pi(1+x^{2})}dx=\frac{2}{\pi}\int_{0}^{\infty}\frac{x}{1+x^{2}}dx=\frac{1}{\pi}\bigl[\log(1+x^{2})\bigr]_0^\infty=\infty$, 故 $E|X|=\infty$, $EX$ 未定义 (不能写成 $\int x f=0$ 由对称性——绝对值积分发散时该积分不是 Lebesgue 可积的).

**注**: 柯西分布的 MGF 对任何 $t\neq0$ 都无穷大 (§2.7.1), 所以 MGF 工具对重尾分布失效, 需改用特征函数.

---

## 2.5 随机向量与联合分布 (Random Vectors and Joint Distributions)

### 2.5.1 随机向量 (random vectors)

同一结果的多个数值特征可以同时研究.

#### Def 2.5.1 随机向量 (random vector)

若 $X_1,\ldots,X_d$ 是同一概率空间上的随机变量, 则
$$\mathbf{X}=(X_1,\ldots,X_d):S\to\mathbb{R}^{d}$$
称为一个**随机向量**, 其分量称为**联合分布 (jointly distributed)** 的.

**定义, 无需证明**.

#### Ex 2.5.2 身高与体重 (height and weight)

**题目**: 从 5 名篮球候选人中均匀随机选 1 名.

| 候选人 | 身高 $H$ | 体重 $W$ |
|---|---|---|
| 1 | 180 | 69 |
| 2 | 182 | 75 |
| 3 | 175 | 65 |
| 4 | 174 | 70 |
| 5 | 170 | 68 |

求 $P(H\ge175)$, $P(W\ge70)$, $P(H\ge175,W\ge70)$.

**解答**:
$$P(H\ge175)=\frac{3}{5}\ (\text{候选 }1,2,3),\qquad P(W\ge70)=\frac{2}{5}\ (\text{候选 }2,4).$$
但只有候选 2 同时满足两条件, 故
$$P(H\ge175,\;W\ge70)=\frac{1}{5}.$$
**要点**: 两个边缘概率 (marginal probability) $3/5$ 与 $2/5$ 本身**不能决定**联合概率 $1/5$ (若独立则应为 $6/25$). 边缘分布 $\not\Rightarrow$ 联合分布.

### 2.5.2 联合累积分布函数与边缘分布

#### Def 2.5.3 联合 c.d.f. (joint c.d.f.)

$(X,Y)$ 的联合 c.d.f. 为
$$F_{X,Y}(x,y):=P(X\le x,\;Y\le y).$$
更一般地, 对 $\mathbf{X}=(X_1,\ldots,X_d)$,
$$F_{X_1,\ldots,X_d}(x_1,\ldots,x_d):=P(X_1\le x_1,\ldots,X_d\le x_d).$$

**定义, 无需证明**.

**边缘 c.d.f. (marginal c.d.f.)**: 令另一坐标趋于 $+\infty$ 即得
$$F_X(x)=\lim_{y\to\infty}F_{X,Y}(x,y),\qquad F_Y(y)=\lim_{x\to\infty}F_{X,Y}(x,y).$$

**证明 (边缘化)**: 事件列 $\{X\le x,\;Y\le n\}\uparrow\{X\le x\}$ ($n\to\infty$), 由概率的连续性得 $F_{X,Y}(x,n)\to P(X\le x)=F_X(x)$. 同理 $x\to\infty$. $\square$

**重要**: 反之不真——$F_X$ 与 $F_Y$ **不能**决定 $F_{X,Y}$ (见 Ex 2.5.2).

### 2.5.3 联合离散随机变量 (jointly discrete random variables)

#### Def 2.5.4 联合 p.m.f. (joint p.m.f.)

若 $(X,Y)$ 的取值落在 $\mathbb{R}^{2}$ 的有限或可数子集中, 其联合 p.m.f. 为
$$p_{X,Y}(x,y):=P(X=x,\;Y=y).$$

**定义, 无需证明**.

**边缘 p.m.f.**: 对另一变量求和
$$p_X(x)=\sum_{y}p_{X,Y}(x,y),\qquad p_Y(y)=\sum_{x}p_{X,Y}(x,y).$$
且
$$F_{X,Y}(x,y)=\sum_{u\le x}\sum_{v\le y}p_{X,Y}(u,v).$$

**证明 (边缘化)**: $\{X=x\}=\bigcup_y\{X=x,Y=y\}$ 为可数不交并, 故 $p_X(x)=\sum_y p_{X,Y}(x,y)$; c.d.f. 表示为同理的二维不交并求和. $\square$

**矩形概率 (边界点质量用左极限处理)**:
$$
P(x_1\le X\le x_2,\;y_1\le Y\le y_2)
=F_{X,Y}(x_2,y_2)-F_{X,Y}(x_1-,y_2)-F_{X,Y}(x_2,y_1-)+F_{X,Y}(x_1-,y_1-).
$$

**证明 (矩形容斥)**: 用 c.d.f. 表达四个"左下角"事件, 对 $\{X\le x_2,Y\le y_2\}$ 作两次"差集"分解并容斥; 或直接对 $p_{X,Y}$ 在矩形上求和, 边界项由 $F(x-)=F(x)-P(X=x)$ 补偿. 验算离散情形: 右端 $=\sum_{u\le x_2}\sum_{v\le y_2}p-\sum_{u<x_1}\sum_{v\le y_2}p-\sum_{u\le x_2}\sum_{v<y_1}p+\sum_{u<x_1}\sum_{v<y_1}p$, 逐项相消后恰剩 $x_1\le u\le x_2,\;y_1\le v\le y_2$ 的项. $\square$

### 2.5.4 联合连续随机变量 (jointly continuous random variables)

#### Def 2.5.5 联合 p.d.f. (joint p.d.f.)

若存在非负函数 $f_{X,Y}$ 使
$$F_{X,Y}(x,y)=\int_{-\infty}^{x}\!\!\int_{-\infty}^{y}f_{X,Y}(u,v)\,dv\,du,$$
则称 $X$ 与 $Y$ **联合连续 (jointly continuous)**, $f_{X,Y}$ 为联合 p.d.f.

**定义, 无需证明**.

对充分正则的区域 $B\subseteq\mathbb{R}^{2}$,
$$P\bigl((X,Y)\in B\bigr)=\iint_{B}f_{X,Y}(x,y)\,dx\,dy.$$
**边缘密度 (marginal densities)**:
$$f_X(x)=\int_{-\infty}^{\infty}f_{X,Y}(x,y)\,dy,\qquad f_Y(y)=\int_{-\infty}^{\infty}f_{X,Y}(x,y)\,dx.$$
当联合 c.d.f. 二阶可微时
$$f_{X,Y}(x,y)=\frac{\partial^{2}}{\partial x\,\partial y}F_{X,Y}(x,y).$$

**证明 (边缘密度)**: 由 $F_X(x)=\lim_{y\to\infty}F_{X,Y}(x,y)=\int_{-\infty}^{x}\bigl(\int_{-\infty}^{\infty}f_{X,Y}(u,v)dv\bigr)du$, 对照 $F_X(x)=\int_{-\infty}^{x}f_X(u)du$ 得 $f_X(x)=\int f_{X,Y}(x,v)dv$ (在连续点). $\square$

#### Rem 2.5.6 连续边缘不必给出联合密度 (continuous marginals need not give a joint density)

设 $X\sim\mathrm{Unif}[0,1]$ 且令 $Y=X$. 两个边缘分布都连续, 但 $(X,Y)$ 集中在对角线 $y=x$ 上——这是二维面积为零 (area zero) 的集合. 因此该对**没有**普通的二维密度.

**说明**: 若存在 $f_{X,Y}$, 则 $P(X=Y)=\iint_{\{x=y\}}f_{X,Y}=0$; 但此处 $P(X=Y)=1$, 矛盾. 故 $f_{X,Y}$ 不存在. (它的分布是"线测度", 需用 Dirac 型奇异测度描述.)

### 2.5.5 随机向量函数的期望 (expectation of functions of random vectors)

#### Prop 2.5.7 联合 LOTUS (joint LOTUS)

对函数 $g:\mathbb{R}^{2}\to\mathbb{R}$,
$$E[g(X,Y)]=\begin{cases}\displaystyle\sum_{x}\sum_{y}g(x,y)\,p_{X,Y}(x,y),&\text{jointly discrete},\\[8pt] \displaystyle\iint_{\mathbb{R}^{2}}g(x,y)\,f_{X,Y}(x,y)\,dx\,dy,&\text{jointly continuous},\end{cases}$$
只要和式或积分良定义.

**证明思路 (离散)**: 与 Prop 2.4.5 同样按 $g$ 的取值分组: 令 $Z=g(X,Y)$, 则
$$EZ=\sum_z z\,P(Z=z)=\sum_z z\!\!\sum_{(x,y):g(x,y)=z}\!\!p_{X,Y}(x,y)=\sum_{x}\sum_{y}g(x,y)p_{X,Y}(x,y).$$
连续情形同 Prop 2.4.5 的简单函数逼近 + Tonelli. $\square$

**特例**: 取 $g(x,y)=x+y$ 得
$$E(X+Y)=EX+EY.$$
更一般地, **期望是线性的, 无需任何独立性假设**.

#### Prop 2.5.8 期望的线性性 (linearity of expectation)

对随机变量 $X_1,\ldots,X_n$ 与常数 $a_1,\ldots,a_n$,
$$E\Bigl[\sum_{i=1}^{n}a_iX_i\Bigr]=\sum_{i=1}^{n}a_iEX_i.$$

**证明 (离散)**: 不妨设所有 $X_i$ 定义在同一可数样本空间上且联合分布为 $p$; 由联合 LOTUS 与有限和交换:
$$E\Bigl[\sum_{i=1}^{n}a_iX_i\Bigr]=\sum_{(x_1,\ldots,x_n)}\Bigl(\sum_{i=1}^{n}a_ix_i\Bigr)p(x_1,\ldots,x_n)=\sum_{i=1}^{n}a_i\sum_{(x_1,\ldots,x_n)}x_ip(x_1,\ldots,x_n)=\sum_{i=1}^{n}a_iEX_i.$$
**连续/一般情形**: 先取 $X_i\ge0$ 用 Tonelli (非负和可无条件交换), 再对正负部分分解; 或在联合分布的测度上积分, $\sum_i a_ix_i$ 对固定 $(x_1,\ldots,x_n)$ 是有限和, 故积分与和可交换. $\square$

**要点**: 线性性**不需要独立性**, 这是示性变量法 (indicator method) 成立的根本原因.

### 2.5.6 优惠券收集问题 (the coupon collector problem)

有 $N$ 种可能的卡片类型. 每次抽取独立且均匀地给出其中一种.

#### Ex 2.5.9 $n$ 次抽取后不同种类数的期望 (expected number of distinct types after $n$ draws)

**题目**: 令 $X$ 为前 $n$ 次抽取中出现的不同种类数. 求 $EX$.

**解答**: 对 $i=1,\ldots,N$ 令
$$I_i=\mathbf{1}_{\{\text{种类 }i\text{ 在前 }n\text{ 次抽取中出现}\}}.$$
则 $X=\sum_{i=1}^{N}I_i$, 且
$$EI_i=1-P(I_i=0)=1-\Bigl(1-\frac{1}{N}\Bigr)^{n}$$
(每次抽不到种类 $i$ 的概率为 $1-1/N$, 独立性给出 $n$ 次都不出现的概率). 由线性性 (Prop 2.5.8):
$$EX=N\Bigl(1-\Bigl(1-\frac{1}{N}\Bigr)^{n}\Bigr).$$

**要点**: 指示变量法把一个复杂的"不同种类数"分解为 $N$ 个简单示性函数之和; $I_i$ 之间**不独立**, 但线性性不需要独立性.

#### Ex 2.5.10 集齐全部种类的期望时间 (expected time to complete the collection)

**题目**: 令 $T$ 为首次见到全部 $N$ 种所需的抽取总次数. 求 $ET$.

**解答**: 在已出现 $i$ 种不同种类后, 下次抽到新种类的概率为
$$p_i=\frac{N-i}{N}.$$
令 $Y_i$ 为"从已见 $i$ 种到已见 $i+1$ 种"所需的额外抽取次数, 则 $Y_i$ 是成功概率 $p_i$ 的首次成功等待, 故
$$Y_i\sim\mathrm{Geom}\Bigl(\frac{N-i}{N}\Bigr),\qquad EY_i=\frac{1}{p_i}=\frac{N}{N-i},$$
并且
$$T=\sum_{i=0}^{N-1}Y_i.$$
因此 (线性性, 且 $Y_i$ 的独立性其实不必要)
$$ET=\sum_{i=0}^{N-1}\frac{N}{N-i}=N\sum_{j=1}^{N}\frac{1}{j}=N H_N,$$
其中 $H_N=\sum_{j=1}^N 1/j$ 是**调和数 (harmonic number)**.

**证明 ($EY_i=1/p_i$, 几何期望)**: 设 $Y\sim\mathrm{Geom}(p)$ (从 1 起). 则
$$EY=\sum_{k=1}^{\infty}k(1-p)^{k-1}p=p\sum_{k=1}^{\infty}kq^{k-1},\qquad q=1-p.$$
由 $\sum_{k\ge1}kq^{k-1}=\frac{1}{(1-q)^2}$, 得 $EY=p\cdot\frac{1}{p^2}=\frac{1}{p}$. $\square$

**渐近**: $H_N=\log N+\gamma+o(1)$ ($\gamma\approx0.5772$ 为 Euler 常数), 故 $ET\approx N\log N$——集齐 $N$ 种需要约 $N\log N$ 次抽取, 远大于 $N$.

---

## 2.6 独立性, 协方差与随机变量之和 (Independence, Covariance, and Sums)

### 2.6.1 随机变量的独立性

#### Def 2.6.1 两个随机变量的独立性 (independence of two random variables)

若对一切适当的 $A,B\subseteq\mathbb{R}$,
$$P(X\in A,\;Y\in B)=P(X\in A)P(Y\in B),$$
则称 $X$ 与 $Y$ **独立 (independent)**, 记 $X\perp\!\!\!\perp Y$.

**定义, 无需证明**.

**只需检验左半直线**:
$$X\perp\!\!\!\perp Y\iff F_{X,Y}(x,y)=F_X(x)F_Y(y)\ \ \text{对一切 }x,y\in\mathbb{R}.$$

**证明思路**: "$\Rightarrow$" 取 $A=(-\infty,x]$, $B=(-\infty,y]$ 即得. "$\Leftarrow$" 左半直线族构成 $\pi$-系统 (对交封闭) 且生成 Borel $\sigma$-代数, 由测度唯一性定理 (Dynkin $\pi$–$\lambda$ 定理), 乘积等式从矩形延拓到一切 Borel 集. 本课可只记结论. $\square$

**离散与联合连续情形**: 分别等价于
$$X\perp\!\!\!\perp Y\iff p_{X,Y}(x,y)=p_X(x)p_Y(y)\ \ (\forall x,y),$$
$$X\perp\!\!\!\perp Y\iff f_{X,Y}(x,y)=f_X(x)f_Y(y)\ \ \text{a.e.}$$

**证明 (由 c.d.f. 分解得 p.m.f. 分解)**: 离散时对 $F_{X,Y}=F_XF_Y$ 取二维"跳跃":
$$p_{X,Y}(x,y)=F_{X,Y}(x,y)-F_{X,Y}(x-,y)-F_{X,Y}(x,y-)+F_{X,Y}(x-,y-),$$
代入乘积形式, 每项都是 $[F_X(x)-F_X(x-)]\,[F_Y(y)-F_Y(y-)]=p_X(x)p_Y(y)$. 连续时在密度存在时对 c.d.f. 求混合偏导 $\partial^2/\partial x\partial y$ 得 $f_{X,Y}=f_Xf_Y$; 反之由乘积密度积分还原矩形概率. $\square$

**多变量**: $X_1,\ldots,X_n$ 独立指其联合分布分解为边缘分布的乘积. **互不相交的独立组**的函数仍然独立: 若 $X_1,\ldots,X_n$ 独立, 则
$$g(X_1,\ldots,X_k)\perp\!\!\!\perp h(X_{k+1},\ldots,X_n),$$
只要函数良定义.

**证明思路**: 对任意 $A,B$, $\{g(X_1,\ldots,X_k)\in A\}=\{(X_1,\ldots,X_k)\in g^{-1}(A)\}$ 只依赖前 $k$ 个坐标; 由联合分布分解并对前 $k$ 个、后 $n-k$ 个坐标分别积分即得乘积形式. $\square$

### 2.6.2 协方差与和的方差

#### Prop 2.6.2 期望的因子化 (factorization of expectation)

若 $X\perp\!\!\!\perp Y$ 且期望存在, 则
$$E[g(X)h(Y)]=E[g(X)]\,E[h(Y)].$$
特别地 $E[XY]=EX\,EY$.

**证明 (离散)**: 由联合 p.m.f. 分解与二重和分离:
$$E[g(X)h(Y)]=\sum_{x}\sum_{y}g(x)h(y)p_X(x)p_Y(y)=\Bigl(\sum_{x}g(x)p_X(x)\Bigr)\Bigl(\sum_{y}h(y)p_Y(y)\Bigr).$$
**连续**: 同理由 $\iint g(x)h(y)f_X(x)f_Y(y)dxdy$ 与 Fubini 分离. **一般**: 由乘积测度上的 Fubini 定理. $\square$

#### Def 2.6.3 协方差 (covariance)

对二阶矩有限的随机变量,
$$\mathrm{Cov}(X,Y):=E\bigl[(X-EX)(Y-EY)\bigr]=E[XY]-EX\,EY.$$

**定义, 无需证明** (前者为定义, 后者为恒等式).

**性质**: 协方差对称, 且 $\mathrm{Cov}(X,X)=\mathrm{Var}(X)$.

**证明 (恒等式)**: 记 $\mu=EX$, $\nu=EY$:
$$
\begin{aligned}
E[(X-\mu)(Y-\nu)]&=E[XY-\mu Y-\nu X+\mu\nu]\\
&=E[XY]-\mu E Y-\nu E X+\mu\nu=E[XY]-\mu\nu.
\end{aligned}
$$
(用 Prop 2.5.8 的线性性.) 对称性显然; $\mathrm{Cov}(X,X)=E[(X-\mu)^2]=\mathrm{Var}(X)$. $\square$

#### Prop 2.6.4 和的方差 (variance of a sum)

对二阶矩有限的 $X_1,\ldots,X_n$,
$$\mathrm{Var}\Bigl(\sum_{i=1}^{n}X_i\Bigr)=\sum_{i=1}^{n}\mathrm{Var}(X_i)+2\sum_{1\le i<j\le n}\mathrm{Cov}(X_i,X_j).$$
若 $X_i$ 与 $X_j$ 独立, 则 $\mathrm{Cov}(X_i,X_j)=0$. 因此对独立随机变量,
$$\mathrm{Var}\Bigl(\sum_{i=1}^{n}X_i\Bigr)=\sum_{i=1}^{n}\mathrm{Var}(X_i).$$

**证明**: 记 $\mu_i=EX_i$, 则
$$
\begin{aligned}
\mathrm{Var}\Bigl(\sum_i X_i\Bigr)
&=E\Bigl[\Bigl(\sum_i(X_i-\mu_i)\Bigr)^{2}\Bigr]
=\sum_{i}\sum_{j}E\bigl[(X_i-\mu_i)(X_j-\mu_j)\bigr]\\
&=\sum_{i}\mathrm{Var}(X_i)+\sum_{i\neq j}\mathrm{Cov}(X_i,X_j)
=\sum_{i}\mathrm{Var}(X_i)+2\sum_{i<j}\mathrm{Cov}(X_i,X_j).
\end{aligned}
$$
(第二步把平方展开为二重和, 用线性性; 第三步合并 $i=j$ 与 $i\neq j$; 第四步用对称性 $\sum_{i\neq j}=\sum_{i<j}+\sum_{j<i}=2\sum_{i<j}$.)

若 $X_i\perp\!\!\!\perp X_j$, 由 Prop 2.6.2 得 $E[X_iX_j]=E X_iE X_j$, 故 $\mathrm{Cov}(X_i,X_j)=0$, 交叉项全消失. $\square$

### 2.6.3 不相关不蕴含独立 (uncorrelated does not imply independent)

#### Def 2.6.5 不相关 (uncorrelated random variables)

若 $\mathrm{Cov}(X,Y)=0$, 则称 $X$ 与 $Y$ **不相关 (uncorrelated)**.

**定义, 无需证明**.

**要点**: 二阶矩存在时独立 $\Rightarrow$ 协方差为零; 反之**不真**.

#### Ex 2.6.6 相关但不相关 (dependent but uncorrelated)

**题目**: 设
$$P(X=-1)=P(X=0)=P(X=1)=\frac{1}{3},\qquad Y=\mathbf{1}_{\{X=0\}}.$$
验证 $\mathrm{Cov}(X,Y)=0$ 但 $X,Y$ 不独立.

**解答**: 因 $X$ 关于 0 对称, $EX=0$; $EY=P(X=0)=\frac13$. 又 $XY\neq0$ 只在 $X=\pm1,Y=1$ 时, 但那时 $Y=0$, 故 $XY\equiv0$, 即 $E[XY]=0$. 于是
$$\mathrm{Cov}(X,Y)=E[XY]-EX\,EY=0.$$
但 $Y$ 是 $X$ 的确定性函数, 显然不独立. 具体地,
$$P(X=0,Y=0)=0\neq P(X=0)P(Y=0)=\frac13\cdot\frac23.$$
故 $X\not\perp\!\!\!\perp Y$ (尽管 $Y$ 只依赖 $X$ 的一个"中心化"特征). $\square$

**拓展 (何时"不相关 $\Rightarrow$ 独立")**: 在**二元正态**族内 $\rho=0\iff$ 独立 (见 §2.6.4 与 Ch.3 Prop 3.3.4). 一般情形不成立.

### 2.6.4 和的分布与卷积 (distribution of a sum and convolution)

令 $Z=X+Y$.

- **联合离散**: $p_Z(z)=\sum_{x}p_{X,Y}(x,z-x)$.
- **若 $X\perp\!\!\!\perp Y$**: 上式化为**离散卷积 (discrete convolution)**
  $$p_{X+Y}(z)=\sum_{x}p_X(x)\,p_Y(z-x).$$
- **有联合密度**: $\displaystyle f_{X+Y}(z)=\int_{-\infty}^{\infty}f_{X,Y}(z-y,y)\,dy$.
- **若独立**: $f_{X+Y}(z)=\int_{-\infty}^{\infty}f_X(z-y)f_Y(y)\,dy=(f_X*f_Y)(z)$.

**证明 (离散)**: $\{X+Y=z\}=\bigcup_x\{X=x,Y=z-x\}$ 为不交并, 故
$$P(X+Y=z)=\sum_x P(X=x,Y=z-x)=\sum_x p_{X,Y}(x,z-x).$$
独立时用 $p_{X,Y}=p_Xp_Y$.

**证明 (连续)**: 先求 c.d.f.
$$F_Z(z)=P(X+Y\le z)=\iint_{x+y\le z}f_{X,Y}(x,y)\,dx\,dy=\int_{-\infty}^{\infty}\!\!\Bigl(\int_{-\infty}^{z-x}f_{X,Y}(x,y)\,dy\Bigr)dx.$$
对 $z$ 求导 (微积分基本定理 + 控制收敛), 得
$$f_Z(z)=\int_{-\infty}^{\infty}f_{X,Y}(x,z-x)\,dx.$$
令 $x=z-y$ 即得教材形式 $\int f_{X,Y}(z-y,y)dy$. 独立时代入 $f_{X,Y}=f_Xf_Y$. $\square$

#### Ex 2.6.7 两个独立均匀变量之和 (sum of two independent uniform variables)

**题目**: $X\perp\!\!\!\perp Y$, $X,Y\sim\mathrm{Unif}[0,1]$. 求 $Z=X+Y$ 的密度.

**解答**: 因 $f_X=f_Y=\mathbf{1}_{[0,1]}$, 对 $0\le z\le2$,
$$
f_{X+Y}(z)=\int_{-\infty}^{\infty}\mathbf{1}_{[0,1]}(x)\,\mathbf{1}_{[0,1]}(z-x)\,dx
=\text{length}\bigl([0,1]\cap[z-1,z]\bigr)=\begin{cases}z,& 0\le z\le1,\\ 2-z,& 1<z\le2.\end{cases}
$$
$z\notin[0,2]$ 时为 0.

**验证**: $\int_0^1 z\,dz+\int_1^2(2-z)dz=\frac12+\frac12=1$; 密度为三角形 (triangular density), 峰值 $f(1)=1$. 这是一般结果 "Irwin–Hall 分布 $n=2$" 的情形.

#### Thm 2.6.8 独立正态变量之和 (sums of independent normal variables)

若 $X_1,\ldots,X_n$ 独立且 $X_i\sim N(\mu_i,\sigma_i^{2})$, 则
$$\sum_{i=1}^{n}X_i\sim N\Bigl(\sum_{i=1}^{n}\mu_i,\;\sum_{i=1}^{n}\sigma_i^{2}\Bigr).$$

**证明 (MGF 法, 教材 §2.7 给出)**: 由 Prop 2.7.2 与正态 MGF (表中)
$$M_{\sum_iX_i}(t)=\prod_{i=1}^{n}\exp\Bigl(\mu_it+\frac12\sigma_i^{2}t^{2}\Bigr)=\exp\Bigl(\Bigl(\sum_i\mu_i\Bigr)t+\frac12\Bigl(\sum_i\sigma_i^{2}\Bigr)t^{2}\Bigr),$$
这正是 $N(\sum\mu_i,\sum\sigma_i^2)$ 的 MGF, 由 Thm 2.7.3 (唯一性) 得结论. $\square$

**证明 (卷积法, $n=2$ 中心化情形, 逐步展开)**: 设 $\mu_i=0$. 由卷积公式
$$f_{X_1+X_2}(z)=\int_{-\infty}^{\infty}\frac{1}{\sqrt{2\pi}\sigma_1}e^{-(z-y)^{2}/(2\sigma_1^{2})}\cdot\frac{1}{\sqrt{2\pi}\sigma_2}e^{-y^{2}/(2\sigma_2^{2})}\,dy.$$
指数为 $-\frac{1}{2}\Bigl(\frac{(z-y)^{2}}{\sigma_1^{2}}+\frac{y^{2}}{\sigma_2^{2}}\Bigr)$. 记
$$s^{2}:=\sigma_1^{2}+\sigma_2^{2},\qquad A:=\frac{1}{\sigma_1^{2}}+\frac{1}{\sigma_2^{2}}=\frac{s^{2}}{\sigma_1^{2}\sigma_2^{2}}.$$

**第 1 步 (展开)**: 把括号里的二次式按 $y$ 整理:
$$\frac{(z-y)^{2}}{\sigma_1^{2}}+\frac{y^{2}}{\sigma_2^{2}}=A\,y^{2}-\frac{2z}{\sigma_1^{2}}\,y+\frac{z^{2}}{\sigma_1^{2}}.$$

**第 2 步 (对 $y$ 配平方)**: 配方中心为
$$y_0:=\frac{z}{\sigma_1^{2}A}=\frac{z}{\sigma_1^{2}}\cdot\frac{\sigma_1^{2}\sigma_2^{2}}{s^{2}}=\frac{\sigma_2^{2}}{s^{2}}z,$$
多退少补的常数项为
$$\frac{z^{2}}{\sigma_1^{2}}-\frac{z^{2}}{\sigma_1^{4}A}=\frac{z^{2}}{\sigma_1^{2}}-\frac{z^{2}\sigma_2^{2}}{\sigma_1^{2}s^{2}}=\frac{z^{2}}{\sigma_1^{2}}\Bigl(1-\frac{\sigma_2^{2}}{s^{2}}\Bigr)=\frac{z^{2}}{\sigma_1^{2}}\cdot\frac{\sigma_1^{2}}{s^{2}}=\frac{z^{2}}{s^{2}},$$
故
$$\frac{(z-y)^{2}}{\sigma_1^{2}}+\frac{y^{2}}{\sigma_2^{2}}=A\,(y-y_0)^{2}+\frac{z^{2}}{s^{2}}.$$
**关键**: 系数 $A$ **不含** $z$; $z$ 只出现在平移中心 $y_0$ 与常数项 $z^{2}/s^{2}$ 中.

**第 3 步 (拆出 $z$ 因子)**:
$$\exp\Bigl\{-\frac12\Bigl[\frac{(z-y)^{2}}{\sigma_1^{2}}+\frac{y^{2}}{\sigma_2^{2}}\Bigr]\Bigr\}=e^{-z^{2}/(2s^{2})}\cdot e^{-\frac{A}{2}(y-y_0)^{2}},$$
其中第一个因子与 $y$ 无关, 可提出积分号.

**第 4 步 (算无穷积分: 平移 $\to$ 标准高斯积分)**:
$$
\int_{-\infty}^{\infty}e^{-\frac{A}{2}(y-y_0)^{2}}dy
\overset{u=y-y_{0}}{=}\int_{-\infty}^{\infty}e^{-\frac{A}{2}u^{2}}du
\overset{v=u\sqrt{A/2}}{=}\sqrt{\frac{2}{A}}\int_{-\infty}^{\infty}e^{-v^{2}}dv
=\sqrt{\frac{2}{A}}\cdot\sqrt{\pi}=\sqrt{\frac{2\pi}{A}},
$$
三处依据: (i) 平移不变性 ($du=dy$, 上下限不变, 故 $y_0$ 不影响积分值); (ii) 伸缩 $du=\sqrt{2/A}\,dv$; (iii) 标准高斯积分 $\int_{\mathbb R}e^{-v^{2}}dv=\sqrt\pi$ (Prop 2.3.8 令 $v=x/\sqrt2$ 即得). 代入 $A$:
$$\sqrt{\frac{2\pi}{A}}=\sqrt{2\pi}\,\frac{\sigma_1\sigma_2}{s}.$$

**第 5 步 (乘回前置常数)**:
$$
f_{X_1+X_2}(z)=\frac{1}{2\pi\sigma_1\sigma_2}\cdot e^{-z^{2}/(2s^{2})}\cdot\sqrt{2\pi}\,\frac{\sigma_1\sigma_2}{s}
=\frac{1}{\sqrt{2\pi}\,s}\,e^{-z^{2}/(2s^{2})},
$$
其中 $2\pi$ 与 $\sigma_1\sigma_2$ 恰好约掉. 此即 $N(0,\sigma_1^{2}+\sigma_2^{2})$ 的密度 (可自检 $\int f=1$).

**第 6 步 (推广)**: 一般均值由平移 (Prop 2.3.9) 得到; 多个变量用归纳: $S_n=S_{n-1}+X_n$, 且 $S_{n-1}\perp\!\!\!\perp X_n$ (不相交独立组的函数仍独立), 每步套 $n=2$ 情形. $\square$

**数值核对** ($\sigma_1=1$, $\sigma_2=2$, $z=0.5$): $A=0.625$, $y_0=0.4$, $\sqrt{2\pi}\sigma_1\sigma_2/s=2.241996$, 与数值积分 $\int f_1(z-y)f_2(y)dy=0.1740073935$ 和闭式 $\frac{1}{\sqrt{2\pi}\sqrt5}e^{-0.25/10}=0.1740073935$ 一致.

**与 Ch.3 的联系**: 同一套"配平方 + 提取与变量无关的因子"也是 Prop 3.3.4 (二元正态条件律) 的全部代数内容; 那里把 $u^{2}-2\rho uv+v^{2}$ 配成 $(u-\rho v)^{2}+v^{2}(1-\rho^{2})$.

**要点**: 正态族对独立求和**封闭** (更一般地, 对线性组合封闭), 这是它成为"极限分布"的根本原因 (CLT).

---

## 2.7 矩母函数 (Moment Generating Functions)

### 2.7.1 定义与存在域

#### Def 2.7.1 矩母函数 (moment generating function, m.g.f.)

随机变量 $X$ 的**矩母函数**为
$$M_X(t):=E\bigl[e^{tX}\bigr],$$
对使该期望有限 (finite) 的那些 $t\in\mathbb{R}$ 定义. 离散时
$$M_X(t)=\sum_{x}e^{tx}p_X(x);$$
连续时
$$M_X(t)=\int_{-\infty}^{\infty}e^{tx}f_X(x)\,dx.$$

**定义, 无需证明**.

**m.g.f. 可能只在 $t=0$ 附近存在**. 例如 $X\sim\mathrm{Exp}(\lambda)$ 时 $M_X(t)$ 仅对 $t<\lambda$ 有限; 而柯西分布对任何 $t\neq0$ 都没有有限的 m.g.f.

**证明 (指数分布)**: 对 $t<\lambda$,
$$\int_0^\infty e^{tx}\lambda e^{-\lambda x}dx=\lambda\int_0^\infty e^{-(\lambda-t)x}dx=\frac{\lambda}{\lambda-t}<∞;$$
$t\ge\lambda$ 时被积函数不衰减 (或增长), 积分发散. $\square$

**证明 (柯西分布无 m.g.f.)**: 对 $t>0$, 当 $x\to+\infty$ 时
$$\frac{e^{tx}}{\pi(1+x^{2})}\ge\frac{e^{tx}}{\pi\cdot2x^{2}}\to\infty,$$
故 $\int_0^\infty e^{tx}f(x)dx=\infty$; 对 $t<0$ 用 $x\to-\infty$ 一侧同理. 故仅 $t=0$ 有限. $\square$

**要点**: 存在域是**含 0 的区间** (可能退化为 $\{0\}$), 因为在 $t=0$ 处总有 $M_X(0)=1$.

### 2.7.2 独立和

#### Prop 2.7.2 独立和的 m.g.f. (m.g.f. of an independent sum)

若 $X\perp\!\!\!\perp Y$ 且两边都有限, 则
$$M_{X+Y}(t)=M_X(t)\,M_Y(t).$$
更一般地, 对独立的 $X_1,\ldots,X_n$,
$$M_{\sum_iX_i}(t)=\prod_{i=1}^{n}M_{X_i}(t).$$

**证明**: 由独立性与期望的因子化 (Prop 2.6.2):
$$M_{X+Y}(t)=E\bigl[e^{tX}e^{tY}\bigr]=E\bigl[e^{tX}\bigr]E\bigl[e^{tY}\bigr]=M_X(t)M_Y(t).$$
多变量情形对 $n$ 归纳. $\square$

### 2.7.3 m.g.f. 的唯一性

#### Thm 2.7.3 m.g.f. 的唯一性 (uniqueness of the m.g.f.)

**符号设定**. 设 $(\Omega,\mathcal{F},P)$ 为概率空间, $X,Y:\Omega\to\mathbb{R}$ 为随机变量. 记**存在域 (domain of existence)**
$$D_X:=\bigl\{t\in\mathbb{R}:\ E[e^{tX}]<\infty\bigr\},\qquad
M_X:D_X\to(0,\infty],\quad M_X(t)=E[e^{tX}],$$
以及**分布 (前推测度, pushforward measure)**
$$\mu_X:=P\circ X^{-1}\ \ \text{on}\ \bigl(\mathbb{R},\mathcal{B}(\mathbb{R})\bigr),\qquad F_X(x)=\mu_X\bigl((-\infty,x]\bigr).$$

**三个结构事实** (第 2 条由 Hölder 不等式; 第 3 条的 Exp / 柯西情形见 §2.7.1, 正态情形见 §2.7.5 的 MGF 表):

1. $0\in D_X$ 且 $M_X(0)=E[1]=1$;
2. $D_X$ 必是**区间**: 若 $t_1,t_2\in D_X$, $t=\alpha t_1+(1-\alpha)t_2$ ($\alpha\in[0,1]$), 则由 Hölder 不等式 $M_X(t)\le M_X(t_1)^{\alpha}M_X(t_2)^{1-\alpha}<\infty$;
3. $D_X$ 的端点可以有限: $X\sim\mathrm{Exp}(\lambda)\Rightarrow D_X=(-\infty,\lambda)$; $X\sim N(0,1)\Rightarrow D_X=\mathbb{R}$; 柯西分布 $\Rightarrow D_X=\{0\}$.

**定理 (符号形式)**:
$$
(\ast)\qquad
\Bigl[\ \exists\ \text{开区间 } I:\ 0\in I\subseteq D_X\cap D_Y,\ \ \forall t\in I:\ M_X(t)=M_Y(t)\ \Bigr]
\ \Longrightarrow\
\mu_X=\mu_Y .
$$
用限制算子写更紧凑 ($I\subseteq D_X\cap D_Y$ 为含 $0$ 的开区间):
$$M_X\big|_I=M_Y\big|_I\ \Longrightarrow\ \mu_X=\mu_Y .$$

**定理 (文字形式)**: 若两个随机变量的 m.g.f. 都在包含 $0$ 的某个**开区间**上有限, 且**在该区间上一致**, 则这两个随机变量**同分布 (have the same distribution)**.

**证明思路**: 分四步 (解析延拓 $\Rightarrow$ 恒等定理 $\Rightarrow$ 虚轴 $\Rightarrow$ Lévy 唯一性), 见下方「证明骨架」; 其中后两步超出本课范围.

##### 结论的等价形式 (四种说法)

$$
\mu_X=\mu_Y
\iff
F_X\equiv F_Y
\iff
\forall B\in\mathcal{B}(\mathbb{R}):\ \mu_X(B)=\mu_Y(B)
\iff
X\overset{d}{=}Y
\iff
\forall g\in C_b(\mathbb{R}):\ E[g(X)]=E[g(Y)] .
$$
注意: 结论**不是** $X=Y$. 随机变量作为函数通常不同, 相同的是其像测度 (分布).

##### 实用形式 (识别分布的逻辑)

$$\forall t\in I:\ M_Z(t)=M_Q(t)\quad\Longrightarrow\quad Z\sim Q .$$
即: 算出 $M_Z(t)$ 的闭式, 认出它是某个已知分布 $Q$ 的 m.g.f., 即可断言 $Z$ 的分布就是 $Q$——这正是 Ex 2.7.6 (泊松和)、Ex 2.7.7 (正态和) 与 Thm 2.6.8 (MGF 证法) 的用法.

**逆否形式** (说明"不同分布必有不同 m.g.f."):
$$\mu_X\neq\mu_Y\ \Longrightarrow\ \forall\ \text{含 }0\text{ 的开区间 } I,\ \exists t\in I:\ M_X(t)\neq M_Y(t).$$

##### 证明骨架 (符号化)

设 $(-\delta,\delta)\subseteq D_X\cap D_Y$ (取 $\delta>0$ 使 $I\supseteq(-\delta,\delta)$, 必要时把 $I$ 缩到该区间).

**Step 1 (解析延拓, analytic continuation)**. 映射 $z\mapsto e^{zX}$ 全纯; 当 $|\operatorname{Re}z|<\delta$ 时
$$|e^{zX}|=e^{(\operatorname{Re}z)X}\le e^{\delta|X|},\qquad
E\bigl[e^{\delta|X|}\bigr]\le M_X(\delta)+M_X(-\delta)<\infty$$
(把 $X\ge0$ 与 $X<0$ 两部分拆开). 由控制收敛定理,
$$\Phi_X(z):=E[e^{zX}]$$
在带状域 $S_\delta:=\{z\in\mathbb{C}:\ |\operatorname{Re}z|<\delta\}$ 上全纯, 且 $\Phi_X\big|_{(-\delta,\delta)}=M_X$.

**Step 2 (恒等定理, identity theorem)**. 假设给出 $\Phi_X\big|_I=\Phi_Y\big|_I$; $I\subseteq S_\delta$ 含聚点, 且 $S_\delta$ 连通, 故
$$\Phi_X=\Phi_Y\ \ \text{on}\ S_\delta .$$

**Step 3 (回到虚轴)**. 对 $t\in(-\delta,\delta)$,
$$\varphi_X(t):=E[e^{itX}]=\Phi_X(it)=\Phi_Y(it)=E[e^{itY}]=\varphi_Y(t),$$
即特征函数在 $0$ 的邻域上一致; 再用 Step 2 于 $\varphi$ 的解析延拓, 得 $\varphi_X\equiv\varphi_Y$ 于全 $\mathbb{R}$.

**Step 4 (Lévy 唯一性, Lévy's uniqueness theorem)**. $\varphi_X\equiv\varphi_Y\Rightarrow\mu_X=\mu_Y$. $\square$

**课程说明**: 本课把这条链当工具使用. Step 2 与 Step 4 超出本课范围 (需复分析恒等定理与 Lévy 连续性定理); 可考的是**假设是什么、结论是什么、怎么用它识别分布**.

##### 注记 1: 为什么必须是"开区间"而不是单点

因为 $M_X(0)=1=M_Y(0)$ **恒成立**. 若前提只要求"在某个点相等", 则前提永远为真, 定理退化为空话 (vacuous). 开区间提供 $0$ 作为**聚点 (accumulation point)**, 才能启动 Step 2 的恒等定理. 这也是原文不用"在某点相等"的原因.

##### 注记 2: 为什么不能只要"所有矩相等"

若 $M_X$ 在 $(-\delta,\delta)$ 有限, 则 $E|X|^{k}<\infty$ 对一切 $k\ge0$, 且
$$M_X(t)=\sum_{k\ge0}\frac{t^{k}}{k!}E[X^{k}]\qquad(|t|\ \text{充分小}),$$
于是"在 $I$ 上一致"$\Rightarrow$"$E[X^{k}]=E[Y^{k}]$ 对一切 $k$". **但反向不成立**:

- **对数正态反例 (log-normal)**: $X=e^{Z}$, $Z\sim N(0,1)$. 则 $E[X^{k}]=E[e^{kZ}]=e^{k^{2}/2}<\infty$ 对一切 $k$, 但 $M_X(t)=E[e^{te^{Z}}]=\infty$ 对所有 $t>0$ (因 $e^{te^{z}}$ 增长快于 $e^{-z^{2}/2}$ 的衰减), 即 $D_X=(-\infty,0]$.
- 更严重: 对数正态的矩**不唯一决定分布** (Heyde 反例: 存在与它同矩而不同分布的随机变量), 故"矩问题 (moment problem)"可以是不确定的 (indeterminate).

**结论**: "开区间上 m.g.f. 有限"是**实质假设**, 它排除的正是矩问题不确定的病态情形; 也解释了为什么定理证明必须走"解析延拓 + 特征函数", 而不能只走"矩相等".

##### 措辞注记: 原文为何用 agree 而不是 equal

原文: "...and those m.g.f.s **agree on that interval**, then the two random variables have the **same** distribution." 这不是修辞花活, 有三层原因.

1. **语义**: 数学英语中 $f$ 与 $g$ **agree on** $S$ 是固定搭配, 定义为
   $$f,g\ \text{agree on}\ S\ :\Longleftrightarrow\ \forall s\in S:\ f(s)=g(s)\ :\Longleftrightarrow\ f\big|_S=g\big|_S ,$$
   (同义: coincide on $S$; 亦见 "functions that agree on a dense set agree everywhere").
2. **逻辑**: 函数相等 $f=g$ 的严格含义是 $\operatorname{dom}f=\operatorname{dom}g$ 且逐点相等; 但此处 $D_X\neq D_Y$ 一般成立 (如 $D_{\mathrm{Exp}(\lambda)}=(-\infty,\lambda)\neq D_{N(0,1)}=\mathbb{R}$), 所以"$M_X=M_Y$"作为整体断言**无法写出来**, 必须先指明比较的集合. 而 "agree on $I$" 与 "equal as restrictions to $I$" **信息量相同**, 并不更弱.
3. **修辞**: "agree" 保持主语为两个函数 (彼此一致), 不断言它们是同一对象; "equal" 容易被读成 $M_X\equiv M_Y$ (定义域同一), 属**过度声称**. 同理结论说 "have the **same** distribution" 而不说 "$X=Y$": $X,Y$ 作为函数通常不同, 相等的只是 $\mu_X=\mu_Y$.

**中译建议**: agree on $I$ 译作"在 $I$ 上**逐点相等 / 取值一致 / 相合**"; 若用"相等", 必须保留"在 $I$ 上"这一定语. "have the same distribution" 译"**同分布**".

##### 本课用法

本课把 Thm 2.7.3 当作**识别分布**的工具: 独立和、和的可加性 (Ex 2.7.6, 2.7.7)、CLT 的 m.g.f. 证明 (Thm 2.8.7)、正态和封闭性 (Thm 2.6.8) 都靠它收尾.

### 2.7.4 由导数得矩

#### Prop 2.7.4 由 m.g.f. 求矩 (moments via the m.g.f.)

当可在期望号下求导 (differentiation under the expectation) 时,
$$M_X^{(k)}(0)=E[X^{k}],\qquad k\ge1.$$
于是 m.g.f. 在 0 附近的 Taylor 展开为
$$M_X(t)=1+t\,EX+\frac{t^{2}}{2}E[X^{2}]+\cdots$$

**证明思路**: 在 $M_X(t)=\int e^{tx}f_X(x)dx$ 中把 $\partial_t^{k}e^{tx}=x^{k}e^{tx}$ 移到积分号内:
$$M_X^{(k)}(t)=\int x^{k}e^{tx}f_X(x)\,dx,$$
再令 $t=0$ 得 $E[X^k]$. 交换 $\partial_t$ 与 $\int$ 的充分条件是存在 $\delta>0$ 使 $E\bigl[|X|^{k}e^{\delta|X|}\bigr]<\infty$ (控制收敛定理); 本课遇到的所有分布均满足 (指数分布取 $\delta<\lambda$). Taylor 展开即 $M_X(t)=\sum_k M_X^{(k)}(0)t^k/k!$. $\square$

### 2.7.5 例子与应用

| 分布 | 矩母函数 |
|---|---|
| $X\sim\mathrm{Bernoulli}(p)$ | $M_X(t)=1-p+pe^{t}$ |
| $X\sim\mathrm{Bin}(n,p)$ | $M_X(t)=(1-p+pe^{t})^{n}$ |
| $X\sim\mathrm{Poisson}(\lambda)$ | $M_X(t)=\exp\{\lambda(e^{t}-1)\}$ |
| $X\sim\mathrm{Exp}(\lambda)$ | $M_X(t)=\dfrac{\lambda}{\lambda-t}$ ($t<\lambda$) |
| $X\sim N(\mu,\sigma^{2})$ | $M_X(t)=\exp\{\mu t+\frac12\sigma^{2}t^{2}\}$ |

**逐行证明**:

- **伯努利**: $E[e^{tX}]=(1-p)e^{0}+pe^{t}=1-p+pe^{t}$.
- **二项**: $X=\sum_{i=1}^{n}X_i$ 为独立伯努利之和, 由 Prop 2.7.2 得 $(1-p+pe^{t})^{n}$.
- **泊松**:
  $$E[e^{tX}]=\sum_{k\ge0}e^{tk}e^{-\lambda}\frac{\lambda^{k}}{k!}=e^{-\lambda}\sum_{k\ge0}\frac{(\lambda e^{t})^{k}}{k!}=e^{-\lambda}e^{\lambda e^{t}}=\exp\{\lambda(e^{t}-1)\}.$$
- **指数**: 见 §2.7.1 的计算: $\lambda/(\lambda-t)$ ($t<\lambda$).
- **正态**: 先算标准正态. 配方:
  $$E[e^{tZ}]=\frac{1}{\sqrt{2\pi}}\int e^{tz-z^{2}/2}dz=\frac{1}{\sqrt{2\pi}}\int e^{-(z-t)^{2}/2}e^{t^{2}/2}dz=e^{t^{2}/2}.$$
  一般 $X=\mu+\sigma Z$: $M_X(t)=E[e^{t\mu}e^{t\sigma Z}]=e^{\mu t}M_Z(\sigma t)=\exp\{\mu t+\frac12\sigma^{2}t^{2}\}$. $\square$

#### Ex 2.7.5 泊松变量的均值与方差 (mean and variance of a Poisson variable)

**题目**: $X\sim\mathrm{Poisson}(\lambda)$, 用 m.g.f. 求 $EX$ 与 $\mathrm{Var}(X)$.

**解答**: $M_X(t)=e^{\lambda(e^{t}-1)}$. 求导:
$$M_X'(t)=M_X(t)\cdot\lambda e^{t},\qquad M_X''(t)=M_X(t)\bigl(\lambda e^{t}\bigr)^{2}+M_X(t)\lambda e^{t}.$$
令 $t=0$ ($M_X(0)=1$):
$$M_X'(0)=\lambda,\qquad M_X''(0)=\lambda^{2}+\lambda.$$
故
$$EX=\lambda,\qquad \mathrm{Var}(X)=M_X''(0)-\bigl[M_X'(0)\bigr]^{2}=(\lambda^{2}+\lambda)-\lambda^{2}=\lambda.$$

#### Ex 2.7.6 独立泊松变量之和 (addition of independent Poisson variables)

**题目**: $X\sim\mathrm{Poisson}(\lambda)$, $Y\sim\mathrm{Poisson}(\mu)$, $X\perp\!\!\!\perp Y$. 求 $X+Y$ 的分布.

**解答**:
$$M_{X+Y}(t)=e^{\lambda(e^{t}-1)}e^{\mu(e^{t}-1)}=e^{(\lambda+\mu)(e^{t}-1)}.$$
这是 $\mathrm{Poisson}(\lambda+\mu)$ 的 m.g.f.; 由唯一性 (Thm 2.7.3),
$$X+Y\sim\mathrm{Poisson}(\lambda+\mu).$$

**注**: 无需用卷积计算. 这个"可加性"是 Ch.5 泊松过程叠加定理的分布基础.

#### Ex 2.7.7 独立正态变量之和 (addition of independent normal variables)

**题目**: $X_i\sim N(\mu_i,\sigma_i^{2})$ 独立. 求 $\sum_iX_i$ 的分布.

**解答**:
$$
M_{\sum_iX_i}(t)=\prod_{i}\exp\Bigl(\mu_it+\frac12\sigma_i^{2}t^{2}\Bigr)
=\exp\Bigl(\Bigl(\sum_i\mu_i\Bigr)t+\frac12\Bigl(\sum_i\sigma_i^{2}\Bigr)t^{2}\Bigr),
$$
即 $N\bigl(\sum_i\mu_i,\sum_i\sigma_i^{2}\bigr)$ 的 m.g.f. 与 Thm 2.6.8 的陈述一致 (由唯一性得分布).

---

## 2.8 极限定理 (Limit Theorems)

前几节研究有限个随机变量与有限和; 现在让项数 $n\to\infty$, 问极限行为.

### 2.8.1 马尔可夫不等式 (Markov's inequality)

#### Thm 2.8.1 马尔可夫不等式

若 $X\ge0$ 且 $a>0$, 则
$$P(X\ge a)\le\frac{EX}{a}.$$

**证明**: 逐点 (pointwise) 有不等式
$$X\ge a\,\mathbf{1}_{\{X\ge a\}}$$
(在 $\{X\ge a\}$ 上成立, 在其余处右端为 0 而左端非负). 取期望 (单调性):
$$EX\ge a\,P(X\ge a).$$
两边除以 $a$ 即得. $\square$

**两个常用推论**:

1. $P(|X|\ge a)\le\dfrac{E|X|}{a}$ (对 $|X|\ge0$ 用不等式).
2. 若 $g$ 在 $[0,\infty)$ 上非负递增, 则对 $X\ge0$
   $$P(X\ge a)=P\bigl(g(X)\ge g(a)\bigr)\le\frac{E[g(X)]}{g(a)}.$$
   **证明**: $\{X\ge a\}\subseteq\{g(X)\ge g(a)\}$ (因 $g$ 递增且非负), 再对非负变量 $g(X)$ 用马尔可夫, 阈值 $g(a)>0$. $\square$

**要点**: 马尔可夫不等式只要求一阶矩, 不要求分布形式; 代价是界通常很松.

### 2.8.2 切比雪夫不等式 (Chebyshev's inequality)

#### Thm 2.8.2 切比雪夫不等式

若 $X$ 有有限均值 $\mu$ 与有限方差, 则对每个 $a>0$,
$$P(|X-\mu|\ge a)\le\frac{\mathrm{Var}(X)}{a^{2}}.$$

**证明**: 对非负随机变量 $(X-\mu)^{2}$ 用马尔可夫不等式 (Thm 2.8.1), 阈值取 $a^{2}$:
$$P(|X-\mu|\ge a)=P\bigl((X-\mu)^{2}\ge a^{2}\bigr)\le\frac{E[(X-\mu)^{2}]}{a^{2}}=\frac{\mathrm{Var}(X)}{a^{2}}.\qquad\square$$

**等价形式 (常用)**: 取 $a=k\sigma$ ($\sigma=\mathrm{SD}(X)$):
$$P(|X-\mu|\ge k\sigma)\le\frac{1}{k^{2}}.$$
即"偏离超过 $k$ 个标准差"的概率不超过 $1/k^{2}$ (例如 $k=3$ 时 $\le1/9$).

### 2.8.3 依概率收敛 (convergence in probability)

#### Def 2.8.3 依概率收敛

若对每个 $\varepsilon>0$,
$$P(|Z_n-Z|>\varepsilon)\longrightarrow0,$$
则称序列 $Z_n$ **依概率收敛 (converges in probability)** 到 $Z$, 记 $Z_n\xrightarrow{P}Z$.

**定义, 无需证明**.

**要点**: 依概率收敛说的是"$Z_n$ 与 $Z$ 有大偏差的概率趋于 0"; 它**不**保证对每个 $\omega$ 都有 $Z_n(\omega)\to Z(\omega)$ (那是几乎必然收敛, almost sure convergence, 本课不讨论).

### 2.8.4 弱大数定律 (weak law of large numbers)

#### Thm 2.8.4 弱大数定律

设 $X_1,X_2,\ldots$ 独立同分布 (i.i.d., independent and identically distributed) 且
$$EX_i=\mu,\qquad \mathrm{Var}(X_i)=\sigma^{2}<\infty.$$
则
$$\bar X_n:=\frac{1}{n}\sum_{i=1}^{n}X_i\ \xrightarrow{P}\ \mu.$$
等价地, 对每个 $\varepsilon>0$,
$$P\bigl(|\bar X_n-\mu|>\varepsilon\bigr)\longrightarrow0.$$

**证明**: 由独立性与 Prop 2.6.4,
$$\mathrm{Var}(\bar X_n)=\frac{1}{n^{2}}\sum_{i=1}^{n}\mathrm{Var}(X_i)=\frac{\sigma^{2}}{n}.$$
再由切比雪夫不等式 (Thm 2.8.2),
$$P\bigl(|\bar X_n-\mu|>\varepsilon\bigr)\le\frac{\mathrm{Var}(\bar X_n)}{\varepsilon^{2}}=\frac{\sigma^{2}}{n\varepsilon^{2}}\longrightarrow0.\qquad\square$$

**注 (与依定义的一致性)**: 定义用 "$>\varepsilon$", 用 "$\ge\varepsilon$" 亦可, 因为两者都趋于 0 (对 $\varepsilon/2$ 用定义即可).

#### Rem 2.8.5 独立性为何重要 (why independence matters)

若 $X_1=\cdots=X_n=X$ (完全相关), 则
$$\frac{1}{n}\sum_{i=1}^{n}X_i=X,\qquad \mathrm{Var}\Bigl(\frac{1}{n}\sum_{i=1}^{n}X_i\Bigr)=\mathrm{Var}(X),$$
平均**不降低**随机性, 因而不可能收敛到常数. 弱大数定律中的方差收缩 $\sigma^{2}/n$ 依赖**足够弱的相依性**, 在上述定理中是独立性.

**证明 (方差不变)**: $\bar X_n=\frac1n\cdot nX=X$, 故 $\mathrm{Var}(\bar X_n)=\mathrm{Var}(X)$; 与 $\sigma^2/n$ 对照可见独立性不可省. $\square$

### 2.8.5 中心极限定理 (central limit theorem)

#### Def 2.8.6 依分布收敛 (convergence in distribution)

若
$$F_{Z_n}(x)\longrightarrow F_Z(x)$$
对 $F_Z$ 的每个连续点 (continuity point) $x$ 成立, 则称 $Z_n$ **依分布收敛**到 $Z$, 记 $Z_n\xrightarrow{d}Z$.

**定义, 无需证明**.

**要点**: 依分布收敛只关心**分布函数**的收敛, 不要求 $Z_n$ 与 $Z$ 定义在同一概率空间上. 它比依概率收敛弱: $Z_n\xrightarrow{P}Z\Rightarrow Z_n\xrightarrow{d}Z$ (常值极限时等价).

#### Thm 2.8.7 中心极限定理

设 $X_1,X_2,\ldots$ 为 i.i.d., 且
$$EX_i=\mu,\qquad \mathrm{Var}(X_i)=\sigma^{2}\in(0,\infty).$$
则
$$\frac{1}{\sigma\sqrt{n}}\sum_{i=1}^{n}(X_i-\mu)\ \xrightarrow{d}\ N(0,1).$$
等价地,
$$\frac{1}{\sqrt{n}}\sum_{i=1}^{n}(X_i-\mu)\ \xrightarrow{d}\ N(0,\sigma^{2}).$$

**证明 (教材: 在附加"m.g.f. 在 0 邻域存在"假设下的 m.g.f. 草图)**:

设先 $\mu=0$, 并设 $M_{X_1}$ 在 0 附近存在. 因 $EX_1=0$, $EX_1^{2}=\sigma^{2}$, Taylor 展开 (Prop 2.7.4) 给出
$$M_{X_1}(u)=1+\frac{\sigma^{2}u^{2}}{2}+o(u^{2})\qquad(u\to0).$$
对
$$S_n=\frac{1}{\sqrt{n}}\sum_{i=1}^{n}X_i,$$
由独立性 (Prop 2.7.2) 得
$$M_{S_n}(t)=\Bigl[M_{X_1}\Bigl(\frac{t}{\sqrt{n}}\Bigr)\Bigr]^{n}=\Bigl(1+\frac{\sigma^{2}t^{2}}{2n}+o\Bigl(\frac{1}{n}\Bigr)\Bigr)^{n}\longrightarrow e^{\sigma^{2}t^{2}/2},$$
最后一步用 $\bigl(1+\frac{c}{n}+o(1/n)\bigr)^{n}\to e^{c}$ (取对数再用 $\log(1+x)=x+O(x^2)$). 极限正是 $N(0,\sigma^{2})$ 的 m.g.f.; 由唯一性 (Thm 2.7.3) 得 $S_n\xrightarrow{d}N(0,\sigma^{2})$.

一般 $\mu$ 由中心化处理: 令 $Y_i=X_i-\mu$, 则 $EY_i=0$, $EY_i^{2}=\sigma^{2}$, 且 $\frac{1}{\sigma\sqrt{n}}\sum(X_i-\mu)=\frac{1}{\sigma\sqrt{n}}\sum Y_i$, 归入上述情形. $\square$

**展开的细节 (为什么 $o(u^2)$ 足够)**: $M_{X_1}(u)=1+uEX_1+\frac{u^2}{2}E X_1^2+o(u^2)=1+\frac{\sigma^2u^2}{2}+o(u^2)$. 取 $u=t/\sqrt{n}$ 得 $1+\frac{\sigma^{2}t^{2}}{2n}+o(1/n)$; 取 $n$ 次方时误差 $o(1/n)$ 被放大 $n$ 倍仍为 $o(1)$, 故不影响极限.

#### Rem 2.8.8 关于附加假设

经典中心极限定理本身**不要求** m.g.f. 在 0 附近存在. 上面的论证是在该附加假设下精简化的 m.g.f. 证明. 一般证明用特征函数作同样的展开:
$$\varphi_{S_n}(t)=\Bigl[\varphi_{X_1}\Bigl(\frac{t}{\sqrt{n}}\Bigr)\Bigr]^{n}\longrightarrow e^{-\sigma^{2}t^{2}/2},$$
再引用 Lévy 连续性定理 (Lévy's continuity theorem). 有限方差是本质条件; Lindeberg 条件可把结论推广到非同分布的三角阵列 (triangular array).

---

## Chapter 2 Summary of Key Formulas (教材 §Chapter 2 Summary; 常用分布表补 Gamma 一行)

### CDF, PMF, PDF

$$F_X(x)=P(X\le x),\qquad P(a<X\le b)=F_X(b)-F_X(a).$$
左极限与点质量:
$$F_X(x-)=P(X<x),\qquad P(X=x)=F_X(x)-F_X(x-).$$
离散:
$$p_X(x)=P(X=x),\qquad F_X(b)=\sum_{x\le b}p_X(x).$$
连续:
$$F_X(x)=\int_{-\infty}^{x}f_X(u)\,du,\qquad P(a<X\le b)=\int_{a}^{b}f_X(x)\,dx.$$

### 常用分布

$$
\begin{aligned}
X\sim\mathrm{Bernoulli}(p)&: &&P(X=1)=p,\quad P(X=0)=1-p,\\
X\sim\mathrm{Bin}(n,p)&: &&P(X=k)=\binom{n}{k}p^{k}(1-p)^{n-k},\\
X\sim\mathrm{Geom}(p)&: &&P(X=k)=(1-p)^{k-1}p,\quad k\ge1,\\
X\sim\mathrm{Poisson}(\lambda)&: &&P(X=k)=e^{-\lambda}\frac{\lambda^{k}}{k!},\quad k\ge0,\\
X\sim\mathrm{Unif}[a,b]&: &&f_X(x)=\frac{1}{b-a}\mathbf{1}_{[a,b]}(x),\\
X\sim\mathrm{Exp}(\lambda)&: &&f_X(x)=\lambda e^{-\lambda x}\mathbf{1}_{[0,\infty)}(x),\\
X\sim\mathrm{Gamma}(\alpha,\lambda)&: &&f_X(x)=\frac{\lambda^{\alpha}}{\Gamma(\alpha)}x^{\alpha-1}e^{-\lambda x},\ x>0,\\
X\sim N(\mu,\sigma^{2})&: &&f_X(x)=\frac{1}{\sqrt{2\pi}\sigma}e^{-(x-\mu)^{2}/(2\sigma^{2})}.
\end{aligned}
$$

### 期望, 方差与协方差

$$E[g(X)]=\sum_{x}g(x)p_X(x)\quad\text{or}\quad E[g(X)]=\int_{-\infty}^{\infty}g(x)f_X(x)\,dx,$$
$$\mathrm{Var}(X)=E\bigl[(X-EX)^{2}\bigr]=E[X^{2}]-(EX)^{2},\qquad \mathrm{Var}(aX+b)=a^{2}\mathrm{Var}(X),$$
$$\mathrm{Cov}(X,Y)=E[XY]-EX\,EY,\qquad \mathrm{Var}\Bigl(\sum_iX_i\Bigr)=\sum_i\mathrm{Var}(X_i)+2\sum_{i<j}\mathrm{Cov}(X_i,X_j).$$
独立时所有交叉协方差项 (cross-covariance terms) 为零.

### 联合分布, 独立性与卷积

$$F_{X,Y}(x,y)=P(X\le x,\;Y\le y).$$
若 $X\perp\!\!\!\perp Y$, 则
$$F_{X,Y}(x,y)=F_X(x)F_Y(y),$$
且 p.m.f. / p.d.f. 有相应的乘积分解. 独立时
$$p_{X+Y}(z)=\sum_{x}p_X(x)p_Y(z-x),\qquad f_{X+Y}(z)=\int_{-\infty}^{\infty}f_X(z-y)f_Y(y)\,dy.$$

### 变换采样与高斯线性变换

若 $U\sim\mathrm{Unif}[0,1]$ 且 $F$ 连续严格递增, 则 $X=F^{-1}(U)$ 的 c.d.f. 为 $F$. 若 $X\sim N(\mu,\sigma^{2})$, 则
$$aX+b\sim N(a\mu+b,\;a^{2}\sigma^{2}).$$

### 矩母函数

$$M_X(t)=E\bigl[e^{tX}\bigr],\qquad X\perp\!\!\!\perp Y\Longrightarrow M_{X+Y}(t)=M_X(t)M_Y(t).$$
当求导可在期望号下进行时,
$$M_X^{(k)}(0)=E[X^{k}].$$
特别地
$$M_{\mathrm{Poisson}(\lambda)}(t)=e^{\lambda(e^{t}-1)},\qquad M_{N(\mu,\sigma^{2})}(t)=e^{\mu t+\sigma^{2}t^{2}/2}.$$

### 不等式与极限定理

对 $X\ge0$, $a>0$:
$$P(X\ge a)\le\frac{EX}{a}.$$
对 $\mu=EX$:
$$P(|X-\mu|\ge a)\le\frac{\mathrm{Var}(X)}{a^{2}}.$$
对 i.i.d.、均值 $\mu$、方差 $\sigma^{2}<\infty$:
$$\frac{1}{n}\sum_{i=1}^{n}X_i\xrightarrow{P}\mu,\qquad \frac{\sum_{i=1}^{n}(X_i-\mu)}{\sigma\sqrt{n}}\xrightarrow{d}N(0,1).$$

---

## 配套练习索引 (Tutorial / Homework)

> 教材本章无独立编号 Exercise; 下列为课程中与本章对应的题目, 完整题目与解答见 `题集/题集02 ch02 random variables distributions.md`、`tut/* 总结.md`、`assignment/* 解答.md`.

| 知识点 (对应小节) | 练习题 | 位置 |
|---|---|---|
| §2.1 CDF / 阶梯函数 | 两枚硬币正面数 CDF | 题集02 #1 |
| §2.2 二项尾概率 | Tut3 Q1 (四发 vs 两发飞机) | `tut/Tut03 总结` |
| §2.2 负二项 PMF | Tut3 Q2 | `tut/Tut03 总结` |
| §2.2 几何等待 / 容斥 | Tut3 Q3 (coupon $P(X>n)$) | `tut/Tut03 总结` |
| §2.3 无记忆性 | Tut3 Q4 (Geom / Exp) | `tut/Tut03 总结` |
| §2.3 密度混合 / 归一化 | Tut4 Q1 | `tut/Tut04 总结` |
| §2.4 常见分布矩 | Tut4 Q2 | `tut/Tut04 总结` |
| §2.3.3 逆变换采样 (一般 $F$) | Tut4 Q3 | `tut/Tut04 总结` |
| §2.5 联合质量 / 变换 | Tut5 Q1 ($U=X+Y$, $V=X-Y$) | `tut/Tut05` |
| §2.5 max / min 分布 | Tut5 Q2 | `tut/Tut05` |
| §2.5–2.6 联合概率计算 | Tut5 Q3 ($P(XY<Z^{2})=5/9$) | `tut/Tut05` |
| §2.6 正态和差独立 | Tut5 Q4 | `tut/Tut05` |
| §2.5.6 指示变量 / 方差 | Tut6 Q1 (hat check $E[M]$, $\mathrm{Var}(M)$) | `tut/Tut06` |
| §2.6 协方差 | Tut6 Q2 ($\mathrm{Cov}(\bar X,X_i-\bar X)$) | `tut/Tut06` |
| §2.7 可加性 | Tut6 Q3, Tut7 Q3 (独立 Poisson 之和) | `tut/Tut06`, `tut/Tut07` |
| §2.2 / §2.5 PMF 与离散变换 | HW2 Q1 (正反面差) | `assignment/Homework02 解答` |
| §2.3 密度归一化与矩 | HW2 Q2 | `assignment/Homework02 解答` |
| §2.5 max / min c.d.f. | HW2 Q3 | `assignment/Homework02 解答` |
| §2.5.6 示性 + 协方差 | HW2 Q4 (不同生日个数) | `assignment/Homework02 解答` |
| §2.5 联合密度 / 边缘 | HW2 Q5 (单位圆盘) | `assignment/Homework02 解答` |
| §2.6 卷积 (离散) | HW3 Q1 (独立几何之和) | `assignment/Homework03 解答` |
| §2.6 卷积 (连续) | HW3 Q2 ($\frac12(x+y)e^{-(x+y)}$) | `assignment/Homework03 解答` |

---

## 拓展练习 (自拟, 附解答)

> 以下 4 题为 (自拟), 用于补齐教材未设习题但考试常考的操作技能.

**T1. 由 c.d.f. 反推密度与概率.** 设 $X$ 的 c.d.f. 为 $F(x)=1-e^{-2x}$ ($x\ge0$), $F(x)=0$ ($x<0$). 求 $f_X$, $P(1<X\le2)$, $P(X=2)$, 以及 $0.5$-分位数.

**解答**: $f_X(x)=F'(x)=2e^{-2x}$ ($x>0$); 即 $X\sim\mathrm{Exp}(2)$. $P(1<X\le2)=F(2)-F(1)=e^{-2}-e^{-4}$. $P(X=2)=F(2)-F(2-)=0$ (连续). 分位数: $1-e^{-2q}=0.5\Rightarrow q=\frac{\ln2}{2}$.

**T2. 用 m.g.f. 求几何分布的均值与方差.** $X\sim\mathrm{Geom}(p)$ (从 1 起).

**解答**: 记 $q=1-p$.
$$M_X(t)=\sum_{k\ge1}e^{tk}q^{k-1}p=\frac{pe^{t}}{1-qe^{t}},\qquad t<-\ln q.$$
求导: $M'(t)=\frac{pe^t}{(1-qe^t)^2}$, 故 $M'(0)=\frac{p}{p^2}=\frac1p=EX$.
再求 $M''(0)$: 写 $M'(t)=\frac{pe^t}{(1-qe^t)^2}$, 则
$$M''(t)=\frac{pe^t(1-qe^t)^2+2pe^t\cdot qe^t(1-qe^t)}{(1-qe^t)^4}=\frac{pe^t(1-qe^t)+2pqe^{2t}}{(1-qe^t)^3}.$$
令 $t=0$: $M''(0)=\frac{p^2+2pq}{p^3}=\frac{p+2q}{p^2}=\frac{2-p}{p^2}$. 于是
$$\mathrm{Var}(X)=\frac{2-p}{p^{2}}-\frac{1}{p^{2}}=\frac{1-p}{p^{2}}=\frac{q}{p^{2}}.$$

**T3. 切比雪夫定样本量.** $X\sim\mathrm{Bin}(n,\frac12)$. 用切比雪夫不等式给出"$P\bigl(|X/n-\frac12|<0.05\bigr)\ge0.95$"的充分条件.

**解答**: $\bar X=X/n$ 是 $n$ 个 i.i.d. $\mathrm{Bernoulli}(1/2)$ 的平均, $E\bar X=1/2$, $\mathrm{Var}(\bar X)=\frac{1}{4n}$. 由切比雪夫,
$$P\Bigl(\Bigl|\bar X-\frac12\Bigr|\ge0.05\Bigr)\le\frac{1/(4n)}{0.0025}=\frac{100}{n}\le0.05\iff n\ge2000.$$
故 $n\ge2000$ 即够 (切比雪夫给出的界偏保守; 精确值用 CLT 约 $n\ge385$).

**T4. 两个独立指数变量之和.** $X,Y$ i.i.d. $\mathrm{Exp}(\lambda)$. 求 $X+Y$ 的密度.

**解答**: 卷积, 对 $z\ge0$,
$$f_{X+Y}(z)=\int_0^{z}\lambda e^{-\lambda x}\cdot\lambda e^{-\lambda(z-x)}dx=\lambda^{2}e^{-\lambda z}\int_0^{z}dx=\lambda^{2}z\,e^{-\lambda z},$$
即 $\mathrm{Gamma}(2,\lambda)$ (与 Def 2.3.6 对照: $\alpha=2$, $\Gamma(2)=1$). 这正是 Ch.5 "第 2 次到达时刻"的分布; 一般 $n$ 个独立 $\mathrm{Exp}(\lambda)$ 之和 $\sim\mathrm{Gamma}(n,\lambda)$.

---

## 易错点

1. **连续分布写 $P(X=x)=0$ 不等于"无信息"**: 信息在区间/集合概率与密度里.
2. **密度可以大于 1** (如 $\mathrm{Unif}[0,1/2]$ 的密度为 2); 概率是密度的**积分**.
3. **几何分布的起点约定**: 本课从 $k=1$ (试验次数); 若用"失败次数"则差 1, PMF 变 $q^kp$.
4. **期望线性性恒成立, 方差可加需要独立 (或至少零相关)**. 示性变量法只借线性性, 与独立性无关.
5. **不相关 $\neq$ 独立** (Ex 2.6.6); 仅在二元正态族内等价.
6. **LOTUS 是在 $X$ 的分布上积分**, 不必先求 $g(X)$ 的密度; 变换后的密度要用 §3.5 的方法.
7. **m.g.f. 存在域**: 指数分布仅 $t<\lambda$; 柯西分布除 $t=0$ 外全无. 用 MGF 前先确认区间存在.
8. **MGF 唯一性需要"含 0 的开区间"上有限**: 只看单个点或半线不足以识别分布.
9. **$\mathrm{Var}$ 与 $\mathrm{SD}$ 量纲**: 标准差与 $X$ 同量纲, 切比雪夫里的 $a$ 与 $X$ 同量纲.
10. **CLT 的标准化**: 分子是 $\sum(X_i-\mu)$, 分母是 $\sigma\sqrt{n}$ (不是 $\sigma n$); 忘记中心化会得到发散的结论.

---

## 与前后章关系

- **承 Ch.1**: 事件概率升级为随机变量上的分布; 独立性从事件扩展到随机变量; 概率公理 (Prop 1.1.10) 与容斥 (Thm 1.1.11–1.1.12) 在证明 CDF 性质、矩形概率、coupon $P(X>n)$ 时反复使用.
- **启 Ch.3**: 联合分布 $\to$ 条件分布 (conditional distribution) / 条件期望 (conditional expectation); 卷积 $\to$ 变换 (transformation) 与 Jacobian; 二元的独立性与协方差 $\to$ 二元正态的条件律.
- **启 Ch.4**: 指示变量 + 线性期望 + 全期望贯穿马尔可夫链 (Markov chain) 的转移、吸收概率、分支过程均值; 期望/方差可加用于多步转移的矩计算.
- **启 Ch.5**: 指数/伽马/泊松在泊松过程 (Poisson process) 中系统化; 几何 $\to$ 指数 (离散 $\to$ 连续的无记忆类比); 泊松可加性 (Ex 2.7.6) $\to$ 叠加定理; coupon 的 Poissonization.
