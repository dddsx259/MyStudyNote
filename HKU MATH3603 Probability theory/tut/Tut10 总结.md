# Tut10 总结

- **来源**: `tut/Tut10.pdf` (Tutorial 10, 2026/11/17) + **官方解答** `tut/Tut10 sol.pdf` (4 题全解)
- **课程**: MATH3603 Probability Theory
- **对齐**: 反向马氏性; 分支过程条件二阶矩; Ehrenfest 链的二项不变分布; 条件期望的仿射一步递推 [scope: Ch4 §4.1, §4.6, §4.9]
- **交叉核对**: 往年 `docs/archives/previous/Tut12 sol 2026-04.pdf` 是同一组题 (旧编号), 已用于核对数值
- **记号**: $p_{ij}=P(X_{n+1}=j\mid X_n=i)$; $P_i(\cdot)=P(\cdot\mid X_0=i)$; $p_{ij}^{(n)}=P_i(X_n=j)$

---

## 1. 给定整段未来时, $X_0$ 只依赖 $X_1$

**题意**: 设 $\{X_n\}_{n\ge0}$ 是时齐马尔可夫链 (time-homogeneous Markov chain). 对任意 $x_0,x_1,\ldots,x_n$, 证明
$$
P(X_0=x_0\mid X_1=x_1,X_2=x_2,\ldots,X_n=x_n)=P(X_0=x_0\mid X_1=x_1),
$$
条件概率有定义 (即 $P(X_1=x_1,\ldots,X_n=x_n)>0$) 时成立.

**思路**: 两边都是条件概率, 写成"联合概率之比"后分别用链式法则 (chain rule) 与马氏性展开成路径概率的乘积. 展开后分子分母都含公因子 $\prod_{k=2}^n p_{x_{k-1}x_k}$, 约去即得. 这个结论有时称反向马氏性 (reverse Markov property): 把时间倒着看, 给定"下一步"后, "更远的未来"提供不了关于"当前"的额外信息.

**关键推导**:

分子用链式法则, 再对每个因子用马氏性:
$$
\begin{aligned}
&P(X_0=x_0,X_1=x_1,\ldots,X_n=x_n)\\
&\quad=P(X_0=x_0)\prod_{k=1}^{n}P(X_k=x_k\mid X_{k-1}=x_{k-1},\ldots,X_0=x_0)
=P(X_0=x_0)\prod_{k=1}^{n}p_{x_{k-1}x_k}.
\end{aligned}
$$

分母从时刻 $1$ 起同样展开:
$$
P(X_1=x_1,\ldots,X_n=x_n)=P(X_1=x_1)\prod_{k=2}^{n}P(X_k=x_k\mid X_{k-1}=x_{k-1},\ldots,X_1=x_1)
=P(X_1=x_1)\prod_{k=2}^{n}p_{x_{k-1}x_k}.
$$

两式相除, 公因子 $\prod_{k=2}^n p_{x_{k-1}x_k}$ 约去:
$$
P(X_0=x_0\mid X_1=x_1,\ldots,X_n=x_n)
=\frac{P(X_0=x_0)\,p_{x_0x_1}}{P(X_1=x_1)}.
$$

最后用 $P(X_0=x_0,X_1=x_1)=P(X_0=x_0)p_{x_0x_1}$:
$$
\frac{P(X_0=x_0)p_{x_0x_1}}{P(X_1=x_1)}
=\frac{P(X_0=x_0,X_1=x_1)}{P(X_1=x_1)}
=P(X_0=x_0\mid X_1=x_1).
$$

**约去的合法性**: 若 $P(X_1=x_1,\ldots,X_n=x_n)>0$, 则它分解出的每个因子都为正, 特别地 $P(X_1=x_1)>0$ 且 $p_{x_{k-1}x_k}>0$ ($k=2,\ldots,n$); 分子中同一些因子也非零, 故分母不为 $0$, 约去合法.

**易错点**:

1. 不要误以为这需要 $X_0$ 与 $(X_2,\ldots,X_n)$ 无条件独立; 结论只是"在给定 $X_1$ 下条件独立".
2. 展开分母时容易漏掉 $P(X_1=x_1)$ 这一因子, 或错误地从 $P(X_0=x_0)$ 起展开.
3. 分母为零时两边都没有定义, 不能写等号; 严格写法要先假设条件事件概率为正.
4. 结论的方向是"条件在整段未来 = 条件在紧邻的下一步". 若把未来换成过去, 对应的等式是 $P(X_n=x_n\mid X_{n-1}=x_{n-1},\ldots,X_0=x_0)=P(X_n=x_n\mid X_{n-1}=x_{n-1})$, 那就是马氏性本身; 两个方向不要混.

- **scope**: `[scope: Ch4 §4.1]`

---

## 2. 分支过程的条件二阶矩

**题意**: 设 $\{X_n\}_{n\ge0}$ 是 Galton–Watson 分支过程 (branching process), 每个个体的子代数 $\xi$ 满足 $E\xi=\mu$, $\operatorname{Var}(\xi)=\sigma^2$. 证明
$$
E[X_{n+1}^2\mid X_n=x]=x\sigma^2+x^2\mu^2.
$$

**思路**: 给定 $X_n=x$ 后, $X_{n+1}=\xi_1+\cdots+\xi_x$ 是 $x$ 个独立同分布 (i.i.d.) 随机变量之和, 且与更早的历史无关. 于是可用两种等价写法: (i) 把平方展开, 分成平方项与交叉项; (ii) 直接用"二阶矩 = 方差 + 均值平方". 两种写法本质相同, 都能一步得到结论.

**关键推导 (方法一: 展开平方)**:

记第 $n+1$ 代的子代数 $\xi_{n+1,1},\ldots,\xi_{n+1,x}$ 与 $X_n=x$ 独立, 且同分布于 $\xi$. 则
$$
E[X_{n+1}^2\mid X_n=x]
=E\Bigl[\Bigl(\sum_{i=1}^{x}\xi_{n+1,i}\Bigr)^2\Bigr]
=\sum_{i=1}^{x}E[\xi_{n+1,i}^2]+2\sum_{1\le i<j\le x}E[\xi_{n+1,i}\xi_{n+1,j}].
$$
独立性给 $E[\xi_{n+1,i}\xi_{n+1,j}]=\mu^2$ ($i\ne j$), 而 $E[\xi^2]=\sigma^2+\mu^2$. 交叉项共有 $\binom{x}{2}$ 个, 故
$$
E[X_{n+1}^2\mid X_n=x]=x(\sigma^2+\mu^2)+2\binom{x}{2}\mu^2
=x\sigma^2+x\mu^2+x(x-1)\mu^2=x\sigma^2+x^2\mu^2.
$$

**关键推导 (方法二: 方差 + 均值)**:

$x$ 个 i.i.d. 变量之和的方差是单个方差的 $x$ 倍, 均值是 $x\mu$, 所以
$$
\operatorname{Var}(X_{n+1}\mid X_n=x)=x\sigma^2,\qquad E[X_{n+1}\mid X_n=x]=x\mu,
$$
再由 $E[Y^2]=\operatorname{Var}(Y)+(EY)^2$ 得
$$
E[X_{n+1}^2\mid X_n=x]=x\sigma^2+x^2\mu^2.
$$

**推论 (接讲义 §4.9)**: 条件方差是 $x\sigma^2$, 只与 $x$ 成正比. 于是令 $V_n=\operatorname{Var}(X_n)$ ($X_0=1$), 全方差公式 (law of total variance) 给
$$
V_n=E\bigl[\operatorname{Var}(X_n\mid X_{n-1})\bigr]+\operatorname{Var}\bigl(E[X_n\mid X_{n-1}]\bigr)
=\sigma^2E[X_{n-1}]+\mu^2V_{n-1}
=\sigma^2\mu^{n-1}+\mu^2V_{n-1},
$$
与讲义中的方差递推一致. 注意这里第一步的 $\sigma^2E[X_{n-1}]$ 用的是 $E[X_{n-1}]=\mu^{n-1}$, 不是 $\mu^{n}$.

**易错点**:

1. 展开平方时漏掉交叉项, 直接把 $E[(\sum\xi_i)^2]$ 写成 $\sum E[\xi_i^2]$.
2. 把 $E[\xi^2]$ 误写成 $\sigma^2$; 正确关系是 $E[\xi^2]=\sigma^2+\mu^2$.
3. 交叉项个数是 $\binom{x}{2}=\frac{x(x-1)}{2}$, 再乘 $2$ 得 $x(x-1)$, 不是 $x^2$.
4. 题目要的是**条件**二阶矩 $E[X_{n+1}^2\mid X_n=x]$; 求无条件 $E[X_{n+1}^2]$ 还要对 $X_n$ 的分布再取一次期望.
5. 条件于 $X_n=x$ 后, 子代数与 $X_n$ 独立这一点要用到 (分支过程的定义), 不能省略.

- **scope**: `[scope: Ch4 §4.9]`

---

## 3. Ehrenfest 链: 初始二项分布经一步仍为二项分布

**题意**: 设 $\{X_n\}_{n\ge0}$ 是状态空间 $\{0,1,\ldots,d\}$ 上的 Ehrenfest 链 (Ehrenfest chain), 即 $d$ 个球分装两个 urn, 每步随机选一球移到另一 urn, $X_n$ 为第一个 urn 的球数. 若
$$
P(X_0=x)=\frac{\binom{d}{x}}{2^d},\qquad x=0,1,\ldots,d,
$$
即 $X_0\sim\mathrm{Binomial}(d,1/2)$, 求 $X_1$ 的分布.

**思路**: 转移概率是 $p_{x,x-1}=x/d$, $p_{x,x+1}=(d-x)/d$. 对 $X_1$ 的每个取值用全概率公式, 只可能来自 $x-1$ 与 $x+1$ 两个前驱. 中间情形是纯组合恒等式; 端点 $0$ 与 $d$ 只有一个前驱, 必须单独算. 算完发现分布不变: $\mathrm{Binomial}(d,1/2)$ 是该链的平稳分布 (stationary distribution).

**关键推导**:

转移概率:
$$
p_{x,x-1}=\frac{x}{d}\ (1\le x\le d),\qquad p_{x,x+1}=\frac{d-x}{d}\ (0\le x\le d-1),
$$
其余为 $0$.

端点 ($x=0$ 只能从 $1$ 下降, $x=d$ 只能从 $d-1$ 上升):
$$
P(X_1=0)=P(X_0=1)p_{1,0}=\frac{\binom{d}{1}}{2^d}\cdot\frac{1}{d}=\frac{1}{2^d}=\frac{\binom{d}{0}}{2^d},
$$
$$
P(X_1=d)=P(X_0=d-1)p_{d-1,d}=\frac{\binom{d}{d-1}}{2^d}\cdot\frac{1}{d}=\frac{1}{2^d}=\frac{\binom{d}{d}}{2^d}.
$$

中间情形 $1\le x\le d-1$:
$$
P(X_1=x)=P(X_0=x-1)p_{x-1,x}+P(X_0=x+1)p_{x+1,x}
=\frac{\binom{d}{x-1}}{2^d}\cdot\frac{d-x+1}{d}+\frac{\binom{d}{x+1}}{2^d}\cdot\frac{x+1}{d}.
$$

用两个组合恒等式:
$$
\binom{d}{x-1}(d-x+1)=\frac{d!}{(x-1)!(d-x+1)!}(d-x+1)=\frac{d!}{(x-1)!(d-x)!}=x\binom{d}{x},
$$
$$
\binom{d}{x+1}(x+1)=\frac{d!}{(x+1)!(d-x-1)!}(x+1)=\frac{d!}{x!(d-x-1)!}=(d-x)\binom{d}{x}.
$$
于是
$$
P(X_1=x)=\frac{x\binom{d}{x}+(d-x)\binom{d}{x}}{d\cdot 2^d}
=\frac{d\binom{d}{x}}{d\cdot 2^d}=\frac{\binom{d}{x}}{2^d}.
$$
结合端点, 得 $X_1\sim\mathrm{Binomial}(d,1/2)$, 与 $X_0$ 同分布.

**为什么必然如此 (耦合证明, 补充)**: 给 $d$ 个球编号. 设初始每个球独立地以概率 $1/2$ 在第一个 urn, 则 $X_0\sim\mathrm{Binomial}(d,1/2)$. 每步均匀选一球并把它移到另一 urn, 相当于把被选中球的指示变量"翻转". 由于被选中的球原本是 Bernoulli$(1/2)$, 翻转后仍是 Bernoulli$(1/2)$, 且与其余球独立; 未被选中的球分布不变. 于是每一时刻"各球是否在第一个 urn"都是 i.i.d. Bernoulli$(1/2)$, 从而 $X_n\sim\mathrm{Binomial}(d,1/2)$ 对一切 $n$ 成立. 这比只算 $X_1$ 更强: 整个链在 $\mathrm{Binomial}(d,1/2)$ 下平稳.

**备注 (平稳性)**: 因为 $p_{x,x-1}>0$ 且 $p_{x,x+1}>0$ (对 $0<x<d$), 链不可约. 注意它**不是**非周期的: 每步都改变 $X_n$ 的奇偶性, 所以周期为 $2$; 因此 $p_{ij}^{(n)}$ 不收敛, 只有 $P^{2n}$ 收敛. 但有限不可约链的平稳分布仍唯一, 所以
$$
\pi_x=\frac{\binom{d}{x}}{2^d},\qquad x=0,\ldots,d
$$
就是唯一的平稳分布. 检验 $\pi=\pi P$ 的一步: 上式正是 $\pi_x=\sum_y\pi_y p_{yx}$.

**易错点**:

1. 端点 $x=0$ 与 $x=d$ 只有一个前驱, 忘记单独讨论会得到错误系数.
2. 组合恒等式方向: 要把 $\binom{d}{x-1}(d-x+1)$ 化成 $x\binom{d}{x}$, 而不是把系数留在外面.
3. 不要漏乘 $1/d$ (转移概率的分母), 否则会得到 $d\binom{d}{x}/2^d$.
4. 从"$X_1$ 与 $X_0$ 同分布"不能推出 $X_0=X_1$; 这里说的是分布相同, 不是几乎必然相等.
5. 若要说明"对一切 $n$ 都保持", 需要归纳或耦合论证, 只用一次全概率公式只得到 $X_1$.

- **scope**: `[scope: Ch4 §4.6]`

---

## 4. 一步条件期望的仿射递推

**题意**: 设 $\{X_n\}_{n\ge0}$ 是马尔可夫链, 状态空间 $S\subseteq\{0,1,2,\ldots\}$, 且存在常数 $A,B$ 使
$$
\sum_{y\in S}y\,p_{xy}=Ax+B,\qquad x\in S.
$$
(a) 证明 $E[X_{n+1}]=AE[X_n]+B$. (b) 若 $A\ne1$, 证明
$$
E[X_n]=\frac{B}{1-A}+A^n\Bigl(E[X_0]-\frac{B}{1-A}\Bigr).
$$
(c) 对状态空间 $\{0,1,\ldots,d\}$ 的 Ehrenfest 链计算 $E[X_n]$.

**思路**: (a) 用全概率公式先对 $X_{n+1}$ 取期望, 再按 $X_n$ 的取值分组; 逐项系数 $Ax+B$ 之和就是 $A E[X_n]+B$. (b) 把递推式减去不动点 $B/(1-A)$, 得到等比递推. (c) 先算 Ehrenfest 的一步条件期望, 发现它恰好是 $x$ 的仿射函数, 再套 (b).

**关键推导**:

**(a)** 由全概率公式,
$$
E[X_{n+1}]=\sum_{y\in S}y\,P(X_{n+1}=y)=\sum_{y\in S}y\sum_{x\in S}p_{xy}P(X_n=x).
$$
因 $y\ge0$ (状态非负), Tonelli 定理允许交换求和次序:
$$
E[X_{n+1}]=\sum_{x\in S}P(X_n=x)\sum_{y\in S}y\,p_{xy}=\sum_{x\in S}P(X_n=x)(Ax+B)=AE[X_n]+B.
$$
最后一步用 $\sum_xP(X_n=x)=1$ 与线性性.

**关于无穷和的说明**: 若 $A\ge0$, 即使 $E[X_n]=\infty$, 上式两边同为 $+\infty$, 结论仍成立 (允许取 $\infty$). 若 $A<0$, 则条件 $Ax+B\ge0$ 对一切 $x\in S$ 成立会迫使 $S$ 有界, 从而所有期望有限, 交换求和自动合法.

**(b)** 设 $\bar x=\dfrac{B}{1-A}$ (由 $A\ne1$ 保证有定义, 它是映射 $x\mapsto Ax+B$ 的不动点). 由 (a),
$$
E[X_{n+1}]-\bar x=AE[X_n]+B-\frac{B}{1-A}
=AE[X_n]+\frac{B(1-A)-B}{1-A}
=AE[X_n]-\frac{AB}{1-A}
=A\Bigl(E[X_n]-\bar x\Bigr).
$$
对 $n$ 归纳: $E[X_n]-\bar x=A^n\bigl(E[X_0]-\bar x\bigr)$, 即
$$
E[X_n]=\frac{B}{1-A}+A^n\Bigl(E[X_0]-\frac{B}{1-A}\Bigr).
$$

**(c)** Ehrenfest 链 $p_{x,x-1}=x/d$, $p_{x,x+1}=(d-x)/d$, 所以
$$
\sum_{y}y\,p_{xy}=(x-1)\frac{x}{d}+(x+1)\frac{d-x}{d}
=\frac{x(x-1)+(x+1)(d-x)}{d}
=\frac{x^2-x+xd-x^2+d-x}{d}
=\frac{xd+d-2x}{d}
=\Bigl(1-\frac{2}{d}\Bigr)x+1.
$$
边界 $x=0$ 给 $1\cdot\frac{d}{d}=1$, $x=d$ 给 $(d-1)\cdot\frac{d}{d}=d-1$, 与 $(1-2/d)x+1$ 在 $x=0,d$ 的值一致, 故公式对所有 $x\in S$ 成立.

取 $A=\dfrac{d-2}{d}$, $B=1$, 则 $\dfrac{B}{1-A}=\dfrac{1}{2/d}=\dfrac d2$, 由 (b):
$$
E[X_n]=\frac{d}{2}+\Bigl(\frac{d-2}{d}\Bigr)^{n}\Bigl(E[X_0]-\frac{d}{2}\Bigr).
$$
特别地, 若 $X_0=x$ 给定, 则
$$
E[X_n]=\frac{d}{2}+\Bigl(\frac{d-2}{d}\Bigr)^{n}\Bigl(x-\frac{d}{2}\Bigr);
$$
官方解答写的正是这个 $X_0=x$ 版本. 若 $X_0\sim\mathrm{Binomial}(d,1/2)$ (第 3 题), 则 $E[X_0]=d/2$, 故 $E[X_n]=d/2$ 对一切 $n$ 成立, 与第 3 题的平稳性吻合.

**备注**: $|A|=|1-2/d|\le1$. $d=1$ 时 $A=-1$, 期望在 $x$ 与 $1-x$ 间振荡 (链在 $0,1$ 间确定性交替); $d=2$ 时 $A=0$, $n\ge1$ 后恒为 $d/2=1$; $d\ge3$ 时 $0<A<1$, 期望指数收敛到 $d/2$ (但 $X_n$ 的分布本身因周期 $2$ 不收敛).

**易错点**:

1. 交换求和次序需要理由 (这里状态非负, 用 Tonelli); 若无脑交换, 在 $E[X_n]=\infty$ 时可能出错.
2. 不动点是 $B/(1-A)$, 不是 $B/A$ 或 $-B/A$; 代回 $x=Ax+B$ 可快速检验.
3. (c) 中题目问 $E[X_n]$, 答案必须含 $E[X_0]$ (或写"若 $X_0=x$ 则为 ..."); 把 $x$ 与 $E[X_0]$ 混用是常见扣分点.
4. 需要 $A\ne1$ 才能解出不动点; $A=1$ 时递推是 $E[X_{n+1}]=E[X_n]+B$, 解为 $E[X_0]+nB$, 要单独处理.
5. Ehrenfest 在端点 $x=0,d$ 只有一个方向可走 ($p_{0,1}=1$, $p_{d,d-1}=1$); 逐项写 $\sum_y yp_{xy}$ 时不要漏掉这一点, 也不要凭空加上不存在的转移.

- **scope**: `[scope: Ch4 §4.2, §4.6]`

---

## 做题顺序

Q1 路径概率相消 (纯代数) $\to$ Q2 条件二阶矩 (展开或方差公式) $\to$ Q3 组合恒等式 (注意端点) $\to$ Q4 仿射递推 (先算一步条件期望).

**scope (todo)**: `[scope: Ch4 §4.1, §4.6, §4.9]`
