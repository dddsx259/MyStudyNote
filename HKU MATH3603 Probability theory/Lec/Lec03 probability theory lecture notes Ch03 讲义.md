# Chapter 3: 条件分布 (conditional distributions), 条件期望 (conditional expectation) 与变换 (transformations)

- **来源**: `Lec/Lec01 probability theory lecture notes.pdf` Chapter 3 (p.44–56), 含 `Chapter 3 Summary of Key Formulas`
- **课程**: MATH3603 Probability Theory, Zhigang Bao
- **前置**: Ch.2 联合分布 (joint distribution), LOTUS, 独立性 (independence), 期望/方差, MGF
- **本章目标**: 条件分布 (离散与连续) 与密度比公式; 条件期望的性质与**全期望定律 (law of total expectation)**; 均方最优预测 (mean-square prediction); 矿工问题与随机和 (random sum); 二元正态 (bivariate normal) 的条件律; 最佳奖品问题 (best-prize problem) 的最优停时 (optimal stopping); 随机变量变换 (原像法 / 单调变换 / 二维 Jacobian); 分布作为前推测度 (pushforward measure)

---

## 阅读说明

1. **编号完全沿用教材**: `Def 3.x.y` / `Prop` / `Thm` / `Ex` / `Rem`, 原文编号逐条对应 (便于与 Ch.2 讲义、`cheatsheet.md`、`题集03` 交叉检索).
2. 教材本章**没有**独立编号的 `Exercise` 环境; 课堂练习即可考题是各条 **Example** (Ex 3.1.3, 3.2.3, 3.2.5, 3.2.7, 3.5.1, 3.5.3, 3.5.4, 3.5.6). 本讲义**按原文顺序**把每一条 Example 展开为「题目 + 解答」.
3. 凡非纯定义的陈述均紧跟 `**证明**` 或 `**证明思路**`; 纯定义标 `**定义, 无需证明**`. 教材中只有结论、未给证明的条目 (如 Prop 3.1.2, Prop 3.3.4 的配方) 由本讲义补全或补思路.
4. 教材未编号但反复使用的工具/结论标 **拓展**, 并注明出处 (如全方差公式、随机和的方差).
5. 英文专有名词首次出现标 中文 (English); 同一文件内后续不再重复.

---

## 3.1 离散情形的条件分布 (Conditional Distributions in the Discrete Case)

### 3.1.1 从条件概率到条件分布

回顾: 对事件 $A,B$ 且 $P(B)>0$,
$$P(A\mid B)=\frac{P(A\cap B)}{P(B)}.$$
条件分布把同一想法用于**条件事件形如 $\{X=x\}$** 的情形.

#### Def 3.1.1 离散情形的条件分布 (conditional distribution: discrete case)

设 $X$ 与 $Y$ 联合离散. 对任一满足 $p_X(x)=P(X=x)>0$ 的取值 $x$, $Y$ 在给定 $X=x$ 下的**条件分布 (conditional distribution)** 是概率规则
$$A\longmapsto P(Y\in A\mid X=x)=\frac{P(Y\in A,\;X=x)}{P(X=x)}.$$
**条件 c.d.f.**:
$$F_{Y\mid X}(y\mid x):=P(Y\le y\mid X=x).$$
对每个固定的容许 $x$, 它作为 $y$ 的函数是**普通 c.d.f.**.

**条件 p.m.f.**:
$$p_{Y\mid X}(y\mid x):=P(Y=y\mid X=x)=\frac{p_{X,Y}(x,y)}{p_X(x)}.$$

**定义, 无需证明**.

**基本性质** (对每个固定 $x$):

1. $p_{Y\mid X}(y\mid x)\ge0$ 且 $\displaystyle\sum_y p_{Y\mid X}(y\mid x)=1$;
2. $\displaystyle F_{Y\mid X}(y\mid x)=\sum_{v\le y}p_{Y\mid X}(v\mid x)$;
3. 反之, 在 $y$ 属于支撑 (support) 时 $\displaystyle p_{Y\mid X}(y\mid x)=F_{Y\mid X}(y\mid x)-F_{Y\mid X}(y-\mid x)$.

**证明**:

1. 非负性来自 $P\ge0$; 归一化:
   $$\sum_y p_{Y\mid X}(y\mid x)=\frac{1}{p_X(x)}\sum_y p_{X,Y}(x,y)=\frac{1}{p_X(x)}p_X(x)=1,$$
   其中用了边缘化 $p_X(x)=\sum_y p_{X,Y}(x,y)$ (Def 2.5.4).
2. $\{Y\le y\}=\bigcup_{v\le y}\{Y=v\}$ 为可数不交并, 条件概率作为概率测度满足可数可加性 (见下方注), 故求和.
3. 与 Prop 2.1.7(v) 同理: 对固定 $x$, $F_{Y\mid X}(\cdot\mid x)$ 是 c.d.f., 其跳跃即条件点质量. $\square$

**注 (条件概率本身是概率)**: 固定 $B$ 后, $Q(A):=P(A\mid B)$ 满足三条概率公理 (Ch.1 Prop 1.2.2), 因此 Ch.1–Ch.2 的一切结论 (可数可加、连续性、c.d.f. 性质) 都可逐一搬到条件分布上. 这就是"对固定 $x$, 条件律是普通分布"的含义.

#### Prop 3.1.2 独立性与条件分布 (independence and conditional distributions)

若 $X\perp\!\!\!\perp Y$, 则凡 $p_X(x)>0$ 处,
$$p_{Y\mid X}(y\mid x)=p_Y(y),\qquad F_{Y\mid X}(y\mid x)=F_Y(y).$$
即"知道 $X$ 的取值不改变 $Y$ 的分布".

**证明**: 由独立性 (Def 2.6.1) 的 p.m.f. 分解 $p_{X,Y}(x,y)=p_X(x)p_Y(y)$, 代入 Def 3.1.1:
$$p_{Y\mid X}(y\mid x)=\frac{p_X(x)p_Y(y)}{p_X(x)}=p_Y(y).$$
对 $y$ 求和即得 c.d.f. 版本. $\square$

### 3.1.2 一个泊松条件恒等式 (a Poisson conditioning identity)

#### Ex 3.1.3 两个独立泊松变量在已知和下的条件分布 (two independent Poisson variables conditioned on their sum)

**题目**: 设
$$X\sim\mathrm{Poisson}(\lambda_1),\qquad Y\sim\mathrm{Poisson}(\lambda_2),\qquad X\perp\!\!\!\perp Y.$$
对 $0\le k\le n$, 求 $P(X=k\mid X+Y=n)$.

**解答**: 先由 §2.7 (Ex 2.7.6) 知 $X+Y\sim\mathrm{Poisson}(\lambda_1+\lambda_2)$. 于是对 $0\le k\le n$,
$$
\begin{aligned}
p_{X\mid X+Y}(k\mid n)
&=P(X=k\mid X+Y=n)
=\frac{P(X=k,\;Y=n-k)}{P(X+Y=n)}\\
&=\frac{e^{-\lambda_1}\lambda_1^{k}/k!\;\cdot\;e^{-\lambda_2}\lambda_2^{n-k}/(n-k)!}{e^{-(\lambda_1+\lambda_2)}(\lambda_1+\lambda_2)^{n}/n!}\\
&=\frac{n!}{k!\,(n-k)!}\cdot\frac{\lambda_1^{k}\lambda_2^{n-k}}{(\lambda_1+\lambda_2)^{n}}
=\binom{n}{k}\Bigl(\frac{\lambda_1}{\lambda_1+\lambda_2}\Bigr)^{k}\Bigl(\frac{\lambda_2}{\lambda_1+\lambda_2}\Bigr)^{n-k}.
\end{aligned}
$$
因此
$$X\mid(X+Y=n)\sim\mathrm{Bin}\Bigl(n,\;\frac{\lambda_1}{\lambda_1+\lambda_2}\Bigr).$$

**验算 (归一)**: $\sum_{k=0}^{n}\binom{n}{k}p^{k}(1-p)^{n-k}=1$, $p=\lambda_1/(\lambda_1+\lambda_2)$. ✓

**直觉 (与 Ch.5 叠加一致)**: 两独立泊松过程叠加后, 在已知总和为 $n$ 的条件下, "每个事件来自源 1" 独立地以概率
$$p=\frac{\lambda_1}{\lambda_1+\lambda_2}$$
发生. 泊松可加性给出"总数", 均匀标记 (thinning) 给出"来源比例".

**另一视角 (反面提醒)**: 这里分子必须写成 $P(X=k,Y=n-k)$ 而非 $P(X=k)P(Y=n-k\mid X=k)$ 之类; 关键是**联合质量除以和的边缘质量**, 而和的边缘用卷积 (或 Poisson 可加性) 得到.

---

## 3.2 条件期望与全期望定律 (Conditional Expectation and the Law of Total Expectation)

### 3.2.1 条件于一个取值

#### Def 3.2.1 给定 $X=x$ 的条件期望: 离散情形 (conditional expectation given $X=x$)

设 $X,Y$ 联合离散, 且 $p_X(x)>0$. $Y$ 在给定 $X=x$ 下的**条件期望 (conditional expectation)** 为
$$E[Y\mid X=x]:=\sum_{y}y\,p_{Y\mid X}(y\mid x),$$
只要该和式绝对收敛.

**定义, 无需证明**.

当 $x$ 变化时, 条件期望是 $x$ 的函数. 记
$$m(x):=E[Y\mid X=x].$$

#### Def 3.2.2 给定随机变量的条件期望 (conditional expectation given a random variable)

$Y$ 在给定 $X$ 下的条件期望是**随机变量**
$$E[Y\mid X]:=m(X).$$
它是 $X$ 的函数, 因此只包含"能从 $X$ 读出的信息".

**定义, 无需证明**.

**记号纪律 (高频错误)**:

- $E[Y\mid X=x]$ 是一个**数** (对每个固定 $x$);
- $E[Y\mid X]$ 是一个**随机变量** (随 $X$ 变化);
- 二者由 $E[Y\mid X]=m(X)$ 联系.

**对一般事件的条件期望**: 若 $P(A)>0$, 同样的构造给出
$$E[Y\mid A]=\sum_y y\,P(Y=y\mid A)\qquad(\text{discrete case}).$$
本章最常用的情形是 $A=\{X=x\}$.

#### Ex 3.2.3 泊松例再访 (the Poisson example revisited)

**题目**: 承接 Ex 3.1.3, 求 $E[X\mid X+Y=n]$ 与 $E[X\mid X+Y]$.

**解答**: 由条件二项律 $X\mid(X+Y=n)\sim\mathrm{Bin}(n,p)$, $p=\lambda_1/(\lambda_1+\lambda_2)$. 二项均值 (Ex 2.4.3) 为 $np$, 故
$$E[X\mid X+Y=n]=n\,\frac{\lambda_1}{\lambda_1+\lambda_2}.$$
把常数 $n$ 换成随机变量 $X+Y$:
$$E[X\mid X+Y]=\frac{\lambda_1}{\lambda_1+\lambda_2}\,(X+Y).$$

**验算 (全期望自检)**: 取期望, $E[X]=\lambda_1$, 右端为 $\frac{\lambda_1}{\lambda_1+\lambda_2}(\lambda_1+\lambda_2)=\lambda_1$ ✓. 这是一个方便的"答案自检法".

### 3.2.2 条件期望作为最优预测 (conditional expectation as a best prediction)

**基本事实 (常值预测)**: 期望是均方意义下的最优**常数**预测. 对 $c\in\mathbb{R}$,
$$E\bigl[(Y-c)^{2}\bigr]=\mathrm{Var}(Y)+(EY-c)^{2},$$
故使右端最小的常数为 $c=EY$.

**证明**:
$$
E[(Y-c)^{2}]=E\bigl[(Y-EY+EY-c)^{2}\bigr]=E[(Y-EY)^{2}]+2(EY-c)\,\underbrace{E[Y-EY]}_{=0}+(EY-c)^{2}.\qquad\square
$$
右端只在 $(EY-c)^{2}$ 项依赖 $c$, 故 $c=EY$ 唯一最小, 最小值即 $\mathrm{Var}(Y)$.

**有 $X$ 的信息时**: 最优预测从常数 $EY$ 升级为条件期望 $E[Y\mid X]$ (下面的 Prop 3.2.4).

#### Prop 3.2.4 均方预测 (mean-square prediction)

设 $Y$ 平方可积 (square-integrable), 并令 $m(X)=E[Y\mid X]$. 则对每个平方可积函数 $h(X)$,
$$E\bigl[(Y-h(X))^{2}\bigr]=E\bigl[(Y-m(X))^{2}\bigr]+E\bigl[(m(X)-h(X))^{2}\bigr].$$
因而 $h(X)=E[Y\mid X]$ 在所有 $X$ 的函数中**最小化均方预测误差 (mean-square prediction error)**.

**证明**: 展开
$$Y-h(X)=\bigl(Y-m(X)\bigr)+\bigl(m(X)-h(X)\bigr).$$
平方后取期望, 交叉项为
$$
E\bigl[(Y-m(X))(m(X)-h(X))\bigr]
=E\Bigl[E\bigl[(Y-m(X))(m(X)-h(X))\bigm|X\bigr]\Bigr],
$$
其中用到全期望 (Thm 3.2.6). 给定 $X$ 时 $m(X)-h(X)$ 是"常数", 可提出条件期望, 而
$$E\bigl[Y-m(X)\mid X\bigr]=E[Y\mid X]-m(X)=0.$$
故交叉项为 0, 于是
$$E[(Y-h)^{2}]=E[(Y-m)^{2}]+E[(m-h)^{2}]\ge E[(Y-m)^{2}],$$
等号当且仅当 $E[(m(X)-h(X))^{2}]=0$, 即 $h(X)=m(X)$ 几乎必然 (a.s.). $\square$

**要点**: 这是"条件期望 = 投影 (projection)"的初等版本: $Y-m(X)$ 与一切 $X$ 的函数正交 (orthogonal), 即 $E[(Y-m(X))g(X)]=0$ 对任意 $g$ 成立. 该正交性在 Tut7 Q1/Q5 与回归 (regression) 中出现.

**推论 (正交性, 拓展)**: 对任意可积 $g(X)$,
$$E\bigl[\bigl(Y-E[Y\mid X]\bigr)g(X)\bigr]=0.$$

**证明**: 同上面的交叉项计算, 把 $m(X)-h(X)$ 换成任意 $g(X)$:
$E[(Y-m(X))g(X)]=E\bigl[g(X)E[Y-m(X)\mid X]\bigr]=0$. $\square$

#### Ex 3.2.5 掷骰子与部分信息 (a die roll and partial information)

**题目**: 掷一颗公平骰子. $Y$ 为点数, $X=\mathbf{1}_{\{Y\text{ 为偶数}\}}$. 求无信息时的最优常数预测, 以及 $E[Y\mid X=1]$, $E[Y\mid X=0]$, 并写出 $E[Y\mid X]$.

**解答**: 无额外信息时, 最优常数预测为
$$EY=\frac{1+2+3+4+5+6}{6}=\frac72.$$
若被告知奇偶性:
$$E[Y\mid X=1]=\frac{2+4+6}{3}=4,\qquad E[Y\mid X=0]=\frac{1+3+5}{3}=3.$$
因此
$$E[Y\mid X]=4\,\mathbf{1}_{\{X=1\}}+3\,\mathbf{1}_{\{X=0\}}=3+X.$$

**验算**: $E[3+X]=3+P(\text{偶数})=3+\frac12=\frac72=EY$ ✓ (全期望).

### 3.2.3 全期望定律 (the law of total expectation)

**两个直接恒等式**:

1. $E[X\mid X]=X$;
2. 若 $X\perp\!\!\!\perp Y$, 则 $E[X\mid Y]=EX$.

**证明**:

1. $E[X\mid X=x]=\sum_{x'}x'P(X=x'\mid X=x)=x$, 故 $E[X\mid X]=X$ (作为 $X$ 的函数等于 $X$ 自身).
2. 由 Prop 3.1.2, $p_{X\mid Y}(x\mid y)=p_X(x)$, 故 $E[X\mid Y=y]=\sum_x x\,p_X(x)=EX$ 对每个 $y$ 成立, 即 $E[X\mid Y]=EX$ (常值). $\square$

#### Thm 3.2.6 全期望定律 (law of total expectation)

只要期望存在,
$$EY=E\bigl[E[Y\mid X]\bigr].$$
离散情形:
$$EY=\sum_{x}E[Y\mid X=x]\,p_X(x).$$

**证明 (离散情形)**: 用 $p_{X,Y}(x,y)=p_{Y\mid X}(y\mid x)p_X(x)$,
$$
\sum_{x}E[Y\mid X=x]\,p_X(x)
=\sum_{x}\sum_{y}y\,p_{Y\mid X}(y\mid x)\,p_X(x)
=\sum_{y}y\sum_{x}p_{X,Y}(x,y)
=\sum_{y}y\,p_Y(y)
=EY.
$$
(第二步把 $p_{Y\mid X}p_X$ 合并为联合质量; 第三步交换有限/可数求和并边缘化.) $\square$

**记忆法**: "先按 $X$ 分层算平均, 再对各层按 $p_X$ 加权平均, 等于总体平均". 这是本章最常用的计算工具, 也是 Ch.4 马尔可夫链与 Ch.5 泊松过程的常规手段.

### 3.2.4 基于全期望的例子 (examples based on total expectation)

#### Ex 3.2.7 矿工问题 (the miner problem)

**题目**: 矿工被困于有三条隧道的矿井中, 每次均匀随机选一条隧道.

- 隧道 1: **3 小时**后安全脱险;
- 隧道 2: **5 小时**后回到起点;
- 隧道 3: **7 小时**后回到起点.

令 $T$ 为脱险所需总时间. 求 $ET$.

**解答**: 令 $J$ 为首次选择的隧道. 由"回到起点等于重新开始"的**重启结构 (restart structure)**:
$$E[T\mid J=1]=3,\qquad E[T\mid J=2]=5+ET,\qquad E[T\mid J=3]=7+ET.$$
由全期望定律 ($J$ 均匀, 各 $1/3$):
$$
ET=\frac13\Bigl(3+(5+ET)+(7+ET)\Bigr)\ \Longrightarrow\ ET=\frac{15+2ET}{3}\ \Longrightarrow\ 3ET=15+2ET\ \Longrightarrow\ ET=15.
$$
故 $ET=15$ 小时.

**要点**:

- "回到起点"意味着**条件期望里出现 $ET$ 自身**, 于是得到关于 $ET$ 的线性方程. 这是条件期望解递推的标准手法.
- 若把隧道 2、3 的延迟改为 $a,b$, 则 $ET=3^{-1}(3+a+b)/(1-2/3)=3+a+b$.
- 直觉核对: 每次"失败"平均浪费 $(5+7)/2=6$ 小时, 平均试 $3$ 次才成功, 故 $ET\approx 3+6\cdot ?$; 精确解 $15$ 与"成功一次 3 小时 + 前两次失败期望浪费 12 小时"一致.

#### Prop 3.2.8 随机和的期望 (expectation of a random sum)

设 $N$ 为非负整值随机变量, $X_1,X_2,\ldots$ 为 i.i.d. 随机变量. 假定 $N$ 与所有 $X_i$ 独立, 且
$$EN<\infty,\qquad E|X_1|<\infty.$$
记
$$S_N:=\sum_{i=1}^{N}X_i,\qquad S_0:=0.$$
则
$$E[S_N]=(EN)(EX_1).$$

**证明**: 条件于 $N$ 得
$$E[S_N\mid N=n]=E\Bigl[\sum_{i=1}^{n}X_i\Bigm|N=n\Bigr]=\sum_{i=1}^{n}EX_i=n\,EX_1,$$
其中第二步用"$N$ 与 $X_i$ 独立 $\Rightarrow$ 条件律不改变 $X_i$ 的分布". 于是
$$E[S_N]=E\bigl[E[S_N\mid N]\bigr]=E\bigl[N\,EX_1\bigr]=(EN)(EX_1).\qquad\square$$

**要点**: 结论形如"平均项数 × 单项均值". 与 Ex 2.5.10 (coupon 集齐时间 = 分段几何之和) 同类.

**拓展 (随机和的方差, 常考)**: 在 $EN<\infty$, $\mathrm{Var}(N)<\infty$, $E X_1^{2}<\infty$ 且 $N\perp\!\!\!\perp\{X_i\}$ 时,
$$\mathrm{Var}(S_N)=EN\cdot\mathrm{Var}(X_1)+\mathrm{Var}(N)\,(EX_1)^{2}.$$

**证明 (用全方差公式)**: 先算
$$E[S_N^{2}\mid N=n]=E\Bigl[\Bigl(\sum_{i=1}^{n}X_i\Bigr)^{2}\Bigr]=n\,\mathrm{Var}(X_1)+n^{2}(EX_1)^{2},$$
故 $\mathrm{Var}(S_N\mid N)=N\,\mathrm{Var}(X_1)$. 由**全方差公式 (law of total variance)**
$$\mathrm{Var}(S_N)=E\bigl[\mathrm{Var}(S_N\mid N)\bigr]+\mathrm{Var}\bigl(E[S_N\mid N]\bigr)=E\bigl[N\,\mathrm{Var}(X_1)\bigr]+\mathrm{Var}\bigl(N\,EX_1\bigr),$$
即得所证. $\square$

**全方差公式 (拓展)**: $\mathrm{Var}(Y)=E[\mathrm{Var}(Y\mid X)]+\mathrm{Var}(E[Y\mid X])$. **证明**: 右端 $=E\bigl[E[Y^{2}\mid X]-(E[Y\mid X])^{2}\bigr]+E\bigl[(E[Y\mid X])^{2}\bigr]-(E[E[Y\mid X]])^{2}=E[Y^{2}]-(EY)^{2}=\mathrm{Var}(Y)$. $\square$

---

## 3.3 连续情形的条件分布与条件期望

### 3.3.1 密度比公式 (the density-ratio formula)

设 $(X,Y)$ 联合连续, 联合 PDF 为 $f_{X,Y}$. 因 $P(X=x)=0$, 初等比值
$$\frac{P(Y\le y,\;X=x)}{P(X=x)}$$
**没有意义**. 我们改用"条件于短区间"来合法地定义. 对 $\Delta>0$,
$$
P(Y\le y\mid x\le X\le x+\Delta)
=\frac{\displaystyle\int_{x}^{x+\Delta}\!\!\int_{-\infty}^{y}f_{X,Y}(u,v)\,dv\,du}{\displaystyle\int_{x}^{x+\Delta}f_X(u)\,du}.
$$
当 $\Delta\downarrow0$ 时, 该比值趋于
$$\frac{\displaystyle\int_{-\infty}^{y}f_{X,Y}(x,v)\,dv}{f_X(x)},$$
只要 $f_X(x)>0$ 且相关函数足够正则.

**为什么极限是这个值**: 分子 $\approx\Delta\int_{-\infty}^{y}f_{X,Y}(x,v)dv$, 分母 $\approx\Delta f_X(x)$ (均由微积分中值定理 / 连续性), $\Delta$ 相消后取极限.

#### Def 3.3.1 连续情形的条件 c.d.f. 与 p.d.f. (conditional CDF and PDF: continuous case)

对满足 $f_X(x)>0$ 的 $x$, 定义
$$F_{Y\mid X}(y\mid x):=\int_{-\infty}^{y}\frac{f_{X,Y}(x,v)}{f_X(x)}\,dv,\qquad f_{Y\mid X}(y\mid x):=\frac{f_{X,Y}(x,y)}{f_X(x)}.$$

**定义, 无需证明** (上面的区间取极限给出动机; 下面是自洽性检查).

**自洽性 (归一)**: 对固定 $x$,
$$\int_{-\infty}^{\infty}f_{Y\mid X}(y\mid x)\,dy=\frac{1}{f_X(x)}\int_{-\infty}^{\infty}f_{X,Y}(x,y)\,dy=\frac{f_X(x)}{f_X(x)}=1,$$
且 $f_{Y\mid X}\ge0$. 故它确实是概率密度 (与 §2.5.4 的边缘化公式一致).

**对可测集 $A$**:
$$P(Y\in A\mid X=x)=\int_{A}f_{Y\mid X}(y\mid x)\,dy.$$
注意**集合 $A$ 可以依赖 $x$**. 例如若 $c>x^{2}$, 则
$$P(X^{2}+Y^{2}\le c\mid X=x)=\int_{-\sqrt{c-x^{2}}}^{\sqrt{c-x^{2}}}f_{Y\mid X}(y\mid x)\,dy.$$

**验证 (圆盘条件概率)**: 给定 $X=x$, 事件 $X^{2}+Y^{2}\le c$ 等价于 $|Y|\le\sqrt{c-x^{2}}$; 故按条件密度的定义在区间 $[-\sqrt{c-x^2},\sqrt{c-x^2}]$ 上积分. 再把该条件概率对 $f_X(x)$ 积分即回到无条件概率:
$$P(X^{2}+Y^{2}\le c)=\int_{\mathbb{R}}P\bigl(X^{2}+Y^{2}\le c\mid X=x\bigr)f_X(x)\,dx.$$

### 3.3.2 连续情形的条件期望

#### Def 3.3.2 条件期望: 连续情形 (conditional expectation: continuous case)

对 $f_X(x)>0$, 定义
$$E[Y\mid X=x]:=\int_{-\infty}^{\infty}y\,f_{Y\mid X}(y\mid x)\,dy.$$
若 $m(x)=E[Y\mid X=x]$, 则
$$E[Y\mid X]=m(X).$$

**定义, 无需证明**.

**全期望定律 (连续版)**:
$$EY=E\bigl[E[Y\mid X]\bigr]=\int_{-\infty}^{\infty}E[Y\mid X=x]\,f_X(x)\,dx.$$

**证明**:
$$
\int_{-\infty}^{\infty}m(x)f_X(x)\,dx
=\int_{-\infty}^{\infty}\!\!\int_{-\infty}^{\infty}y\,f_{Y\mid X}(y\mid x)f_X(x)\,dy\,dx
=\int_{-\infty}^{\infty}\!\!\int_{-\infty}^{\infty}y\,f_{X,Y}(x,y)\,dy\,dx
=EY,
$$
其中第二步用 $f_{Y\mid X}f_X=f_{X,Y}$, 最后一步用联合 LOTUS (Prop 2.5.7). $\square$

**用条件化算概率**: 若 $A$ 为事件而 $Y$ 离散, 则
$$P(A)=\sum_{y}P(A\mid Y=y)\,p_Y(y);$$
连续情形
$$P(A)=\int_{-\infty}^{\infty}P(A\mid Y=y)\,f_Y(y)\,dy.$$

**证明**: 取 $A$ 的示性函数 $\mathbf{1}_A$ 并用全期望定律: $P(A)=E[\mathbf{1}_A]=E\bigl[E[\mathbf{1}_A\mid Y]\bigr]=\int P(A\mid Y=y)f_Y(y)dy$. $\square$

**用条件化算方差**: 可用
$$\mathrm{Var}(X)=E\bigl[E[X^{2}\mid Y]\bigr]-\Bigl(E\bigl[E[X\mid Y]\bigr]\Bigr)^{2}.$$

**证明**: 这就是 $\mathrm{Var}(X)=E[X^{2}]-(EX)^{2}$ 加上全期望定律分别作用于 $X^{2}$ 与 $X$:
$E[X^{2}]=E\bigl[E[X^{2}\mid Y]\bigr]$, $EX=E\bigl[E[X\mid Y]\bigr]$. $\square$

### 3.3.3 二元正态分布 (the bivariate normal distribution)

#### Def 3.3.3 二元正态密度 (bivariate normal density)

称 $(X,Y)$ 为**二元正态 (bivariate normal)**, 均值为 $\mu_X,\mu_Y$, 标准差为 $\sigma_X,\sigma_Y>0$, **相关参数 (correlation parameter)** 为 $-1<\rho<1$, 若
$$
f_{X,Y}(x,y)=\frac{1}{2\pi\sigma_X\sigma_Y\sqrt{1-\rho^{2}}}
\exp\Bigl\{-\frac{1}{2(1-\rho^{2})}\Bigl[\Bigl(\frac{x-\mu_X}{\sigma_X}\Bigr)^{2}
-2\rho\Bigl(\frac{x-\mu_X}{\sigma_X}\Bigr)\Bigl(\frac{y-\mu_Y}{\sigma_Y}\Bigr)
+\Bigl(\frac{y-\mu_Y}{\sigma_Y}\Bigr)^{2}\Bigr]\Bigr\}.
$$

**定义, 无需证明**.

**边缘分布 (marginals)**:
$$X\sim N(\mu_X,\sigma_X^{2}),\qquad Y\sim N(\mu_Y,\sigma_Y^{2}).$$
在二元正态族内, $X$ 与 $Y$ 独立**当且仅当** $\rho=0$.

**证明 (边缘为正态)**: 记 $u=(x-\mu_X)/\sigma_X$, $v=(y-\mu_Y)/\sigma_Y$, 把指数配方:
$$u^{2}-2\rho uv+v^{2}=(u-\rho v)^{2}+v^{2}(1-\rho^{2}).$$
于是
$$f_{X,Y}=\frac{1}{2\pi\sigma_X\sigma_Y\sqrt{1-\rho^{2}}}\,e^{-v^{2}/2}\exp\Bigl(-\frac{(u-\rho v)^{2}}{2(1-\rho^{2})}\Bigr).$$
对 $x$ 积分 (即 $\sigma_X\int du$), 用 $\int e^{-(u-\rho v)^{2}/(2(1-\rho^{2}))}du=\sqrt{2\pi(1-\rho^{2})}$:
$$f_Y(y)=\frac{\sigma_X}{2\pi\sigma_X\sigma_Y\sqrt{1-\rho^{2}}}\,e^{-v^{2}/2}\sqrt{2\pi(1-\rho^{2})}=\frac{1}{\sqrt{2\pi}\sigma_Y}e^{-v^{2}/2},$$
即 $N(\mu_Y,\sigma_Y^{2})$; $X$ 同理. 又 $\rho=0$ 时指数分为 $(u^{2}+v^{2})/2$, 密度分解为 $\frac{1}{\sigma_X}\varphi(u)\cdot\frac{1}{\sigma_Y}\varphi(v)$, 故独立; 反之独立则 $\rho=0$ (由下面积分恒等式或协方差计算). $\square$

#### Prop 3.3.4 二元正态模型中的条件分布 (conditional distribution in a bivariate normal model)

对每个满足 $f_Y(y)>0$ 的 $y$,
$$X\mid(Y=y)\sim N\Bigl(\mu_X+\rho\frac{\sigma_X}{\sigma_Y}(y-\mu_Y),\;\sigma_X^{2}(1-\rho^{2})\Bigr).$$
从而
$$E[X\mid Y]=\mu_X+\rho\frac{\sigma_X}{\sigma_Y}(Y-\mu_Y).$$

**证明 (配方)**: 由上一步的分解,
$$f_{X,Y}(x,y)=f_Y(y)\cdot\frac{1}{\sqrt{2\pi(1-\rho^{2})}\,\sigma_X}\exp\Bigl(-\frac{\bigl(u-\rho v\bigr)^{2}}{2(1-\rho^{2})}\Bigr).$$
除以 $f_Y(y)$ 得
$$f_{X\mid Y}(x\mid y)=\frac{1}{\sqrt{2\pi(1-\rho^{2})}\,\sigma_X}\exp\Bigl(-\frac{(u-\rho v)^{2}}{2(1-\rho^{2})}\Bigr).$$
即 $u\mid v\sim N(\rho v,1-\rho^{2})$, 还原 $u=(x-\mu_X)/\sigma_X$:
$$X\mid(Y=y)\sim N\Bigl(\mu_X+\rho\sigma_X v,\;\sigma_X^{2}(1-\rho^{2})\Bigr),$$
$v=(y-\mu_Y)/\sigma_Y$. 正态均值为其位置参数, 故 $E[X\mid Y=y]=\mu_X+\rho\frac{\sigma_X}{\sigma_Y}(y-\mu_Y)$, 即 $E[X\mid Y]$ 的表达式. $\square$

**注**:

- **条件方差与 $y$ 无关**: $\mathrm{Var}(X\mid Y=y)=\sigma_X^{2}(1-\rho^{2})$ (同方差, homoscedastic), 这是二元正态的特有结构.
- $\rho\to\pm1$ 时条件方差 $\to0$, 条件均值趋于线性关系 $X\approx\mu_X\pm\frac{\sigma_X}{\sigma_Y}(Y-\mu_Y)$: 极限情形是"确定性线性关系" (退化正态).
- 条件均值是 $Y$ 的**线性**函数. 一般分布下 $E[X\mid Y]$ 未必线性; 但可以证明它是**最佳线性预测 (best linear predictor)** 的公式:
  $E[X\mid Y]$ 也是 $\mathrm{Cov}(X,Y)/\mathrm{Var}(Y)$ 给出的回归直线的斜率形式.

---

## 3.4 最优停时应用: 最佳奖品问题 (An Optimal-Stopping Application: The Best-Prize Problem)

设有 $n$ 个**互不相同**的奖品, 以**均匀随机顺序**逐个呈现. 只能接受一个奖品, 且**被拒绝的奖品不可召回 (cannot be recalled)**. 考虑策略:

1. 拒绝前 $k$ 个奖品;
2. 之后接受**第一个优于前 $k$ 个**的奖品.

令 $B$ 为"该策略选中全局最佳奖品"的事件, $I$ 为最佳奖品的真实位置.

**推导**:

- 顺序随机, 故
  $$P(I=i)=\frac1n,\qquad i=1,\ldots,n.$$
- 若 $i\le k$: 最佳奖品被拒绝, 故 $P(B\mid I=i)=0$.
- 若 $i>k$: 策略成功**当且仅当**前 $i-1$ 个中的最优者落在前 $k$ 个位置. 由对称性, 前 $i-1$ 个中的最优者等可能地落在位置 $1,\ldots,i-1$ 中任一处, 故
  $$P(B\mid I=i)=\frac{k}{i-1}.$$
- 对 $I$ 用全概率公式 (Ch.1 Thm 1.2.4 的连续化版本) 或全期望:
  $$P_k(B)=\sum_{i=k+1}^{n}\frac1n\cdot\frac{k}{i-1}=\frac{k}{n}\sum_{i=k+1}^{n}\frac{1}{i-1}=\frac{k}{n}\sum_{j=k}^{n-1}\frac1j.$$

**大 $n$ 渐近**: 和式用积分逼近
$$\sum_{j=k}^{n-1}\frac1j\approx\int_{k}^{n}\frac{dx}{x}=\log\frac{n}{k},$$
故
$$P_k(B)\approx\frac{k}{n}\log\frac{n}{k}.$$
令 $x=k/n$, 则近似为
$$f(x)=x\log\frac1x=-x\log x.$$
求极值:
$$f'(x)=-\log x-1=0\iff x=e^{-1}.$$
故**渐近最优策略**为
$$k\approx\frac{n}{e},$$
相应成功率约为
$$P\approx\frac1e\approx0.368.$$

**二阶核对**: $f''(x)=-1/x<0$, 故 $x=1/e$ 是最大值点, 最大值为 $f(1/e)=\frac1e\log e=\frac1e$ ✓.

**说明**:

- 该问题是经典**秘书问题 (secretary problem)** / 最佳选择问题 (best choice problem) 的一个版本.
- 关键技巧: **条件于最优位置 $I$** 用全概率公式, 把"策略成功"翻译为"次序统计量的相对位置"事件.
- 直觉: 前 $k$ 个只用来"定标尺", 之后见到超过标尺的就收; 太早收会错过更好者, 太晚会耗掉太多机会, 最优折中是 $k\approx n/e$.

---

## 3.5 随机变量的函数与变换 (Functions and Transformations of Random Variables)

Ch.2 讲了如何由 $X$ 的分布直接算 $E[g(X)]$ (LOTUS). 现在问**$g(X)$ 的完整分布**是什么, 以及更一般的随机向量变换.

### 3.5.1 原像法 (the preimage method)

对函数 $g:\mathbb{R}\to\mathbb{R}$ 与集合 $A\subseteq\mathbb{R}$, 定义**原像 (preimage)**
$$g^{-1}(A):=\{x\in\mathbb{R}: g(x)\in A\}.$$
若 $Y=g(X)$, 则
$$F_Y(y)=P\bigl(g(X)\le y\bigr)=P\bigl(X\in g^{-1}\bigl((-\infty,y]\bigr)\bigr).$$
当 $X$ 有 PDF $f_X$ 时,
$$F_Y(y)=\int_{g^{-1}((-\infty,y])}f_X(x)\,dx.$$

**要点**: 该方法在 $g$ **不是一一映射 (not one-to-one)** 时同样可用——只要把原像集合算清楚, 再对它积分.

#### Ex 3.5.1 标准正态变量的平方 (the square of a standard normal variable)

**题目**: $X\sim N(0,1)$, $Y=X^{2}$. 求 $F_Y$ 与 $f_Y$.

**解答**: $y<0$ 时 $F_Y(y)=0$ ($Y\ge0$). 对 $y\ge0$,
$$F_Y(y)=P\bigl(-\sqrt{y}\le X\le\sqrt{y}\bigr)=\Phi(\sqrt{y})-\Phi(-\sqrt{y})=2\Phi(\sqrt{y})-1,$$
其中用 $\Phi(-a)=1-\Phi(a)$. 求导 ($y>0$):
$$f_Y(y)=\varphi(\sqrt{y})\cdot\frac{1}{2\sqrt{y}}+\varphi(-\sqrt{y})\cdot\frac{1}{2\sqrt{y}}=\frac{1}{\sqrt{y}}\varphi(\sqrt{y})=\frac{1}{\sqrt{2\pi y}}e^{-y/2}.$$
这就是**自由度 1 的卡方分布 (chi-squared distribution with one degree of freedom)** $\chi^{2}_{1}$ 的密度.

**验算**: $\int_0^\infty\frac{1}{\sqrt{2\pi y}}e^{-y/2}dy$; 令 $u=\sqrt{y}$, $dy=2u\,du$, 得
$\frac{2}{\sqrt{2\pi}}\int_0^\infty e^{-u^{2}/2}du=2\cdot\frac12=1$ ✓ (用 $\int_0^\infty\varphi=1/2$).

### 3.5.2 严格单调变换 (a strictly monotone transformation)

#### Prop 3.5.2 一维变量替换 (one-dimensional change of variables)

设 $Y=g(X)$, 其中 $g$ 在包含 $X$ 支撑 (support) 的区间上**严格单调 (strictly monotone)** 且可微, 并设反函数 $g^{-1}$ 可微. 则对 $y$ 属于 $g$ 的值域,
$$f_Y(y)=f_X\bigl(g^{-1}(y)\bigr)\Bigl|\frac{d}{dy}g^{-1}(y)\Bigr|.$$
在 $g$ 的值域之外, $f_Y(y)=0$.

**证明**:

- 若 $g$ **严格增**: $g(X)\le y\iff X\le g^{-1}(y)$, 故
  $$F_Y(y)=P\bigl(X\le g^{-1}(y)\bigr)=F_X\bigl(g^{-1}(y)\bigr).$$
  由链式法则,
  $$f_Y(y)=F_X'\bigl(g^{-1}(y)\bigr)\cdot\frac{d}{dy}g^{-1}(y)=f_X\bigl(g^{-1}(y)\bigr)\frac{d}{dy}g^{-1}(y),$$
  且此处 $\frac{d}{dy}g^{-1}(y)>0$, 绝对值可去掉.
- 若 $g$ **严格减**: $g(X)\le y\iff X\ge g^{-1}(y)$, 故
  $$F_Y(y)=P\bigl(X\ge g^{-1}(y)\bigr)=1-F_X\bigl(g^{-1}(y)\bigr)+P\bigl(X=g^{-1}(y)\bigr).$$
  求导 (末项点质量对 $y$ 的导数几乎处处为 0),
  $$f_Y(y)=-f_X\bigl(g^{-1}(y)\bigr)\frac{d}{dy}g^{-1}(y)=f_X\bigl(g^{-1}(y)\bigr)\Bigl|\frac{d}{dy}g^{-1}(y)\Bigr|,$$
  因减函数反函数的导数为负, 取绝对值后统一. $\square$

**要点**:

- 绝对值**不可漏**: 忘记绝对值是本题型最常见错误.
- 与"密度**不是**概率"相呼应: 变量替换是**密度**变换, 需乘 Jacobian 因子 (即"体积伸缩").
- 若 $g$ 非单调 (如 Ex 3.5.1 的平方), 必须先分段或退回原像法.

### 3.5.3 二维变换与雅可比行列式 (two-dimensional transformations and Jacobians)

设 $(X,Y)$ 有联合 PDF $f_{X,Y}$, 定义
$$U=g(X,Y),\qquad V=h(X,Y).$$
假定变换在相关区域上**一一 (one-to-one)**, 故可逆:
$$X=a(U,V),\qquad Y=b(U,V),$$
且偏导数连续. 定义**正向雅可比 (forward Jacobian)**
$$J_{T}(x,y):=\det\begin{pmatrix}\dfrac{\partial g}{\partial x}&\dfrac{\partial g}{\partial y}\\[8pt] \dfrac{\partial h}{\partial x}&\dfrac{\partial h}{\partial y}\end{pmatrix}.$$
若 $J_T\neq0$, 则
$$f_{U,V}(u,v)=f_{X,Y}\bigl(a(u,v),b(u,v)\bigr)\frac{1}{\bigl|J_T\bigl(a(u,v),b(u,v)\bigr)\bigr|}.$$
等价地,
$$f_{U,V}(u,v)=f_{X,Y}\bigl(a(u,v),b(u,v)\bigr)\Bigl|\det\frac{\partial(a,b)}{\partial(u,v)}\Bigr|.$$

**证明思路**: 对可积检验函数 (test function) $\varphi$,
$$E[\varphi(U,V)]=\iint\varphi\bigl(g(x,y),h(x,y)\bigr)f_{X,Y}(x,y)\,dx\,dy.$$
换元 $(u,v)=(g(x,y),h(x,y))$, 由多变量微积分的换元公式 (change-of-variables formula),
$$dx\,dy=\Bigl|\det\frac{\partial(a,b)}{\partial(u,v)}\Bigr|\,du\,dv.$$
于是
$$E[\varphi(U,V)]=\iint\varphi(u,v)\,f_{X,Y}\bigl(a(u,v),b(u,v)\bigr)\Bigl|\det\frac{\partial(a,b)}{\partial(u,v)}\Bigr|\,du\,dv,$$
对一切 $\varphi$ 成立即得密度表达式. $\square$

**两式一致 (逆函数定理, inverse function theorem)**:
$$J_T(x,y)\cdot\det\frac{\partial(a,b)}{\partial(u,v)}=1\quad\text{在对应点处},$$
故 $\bigl|\det\partial(a,b)/\partial(u,v)\bigr|=1/|J_T|$.

**证明**: 在对应点处, 逆映射的 Jacobi 矩阵是原映射 Jacobi 矩阵的逆矩阵, 故行列式互为倒数 (行列式的乘法性质). $\square$

#### Ex 3.5.3 和与差 (sum and difference)

**题目**: 设
$$Y_1=X_1+X_2,\qquad Y_2=X_1-X_2.$$
写出逆变换与 $(Y_1,Y_2)$ 联合密度的雅可比因子.

**解答**: 逆变换
$$X_1=\frac{Y_1+Y_2}{2},\qquad X_2=\frac{Y_1-Y_2}{2}.$$
**正向**雅可比 (对 $(x_1,x_2)$ 求偏导):
$$\det\begin{pmatrix}1&1\\ 1&-1\end{pmatrix}=-2,\qquad |J_T|=2.$$
故
$$f_{Y_1,Y_2}(y_1,y_2)=\frac{1}{|J_T|}\,f_{X_1,X_2}\Bigl(\frac{y_1+y_2}{2},\frac{y_1-y_2}{2}\Bigr)=\frac12 f_{X_1,X_2}\Bigl(\frac{y_1+y_2}{2},\frac{y_1-y_2}{2}\Bigr).$$

**核对 (用逆变换的雅可比)**: $\det\partial(a,b)/\partial(u,v)=\det\begin{pmatrix}1/2&1/2\\ 1/2&-1/2\end{pmatrix}=-1/2$, 绝对值 $1/2$, 与 $1/|J_T|=1/2$ 一致 ✓.

#### Ex 3.5.4 两个独立标准正态的和与差 (sum and difference of two independent standard normals)

**题目**: $X_1,X_2$ 为独立 $N(0,1)$ 变量, 同上定义 $Y_1,Y_2$. 求 $f_{Y_1,Y_2}$ 并判断独立性.

**解答**: 代入 $f_{X_1,X_2}(x_1,x_2)=\frac{1}{2\pi}e^{-(x_1^{2}+x_2^{2})/2}$, 注意
$$x_1^{2}+x_2^{2}=\Bigl(\frac{y_1+y_2}{2}\Bigr)^{2}+\Bigl(\frac{y_1-y_2}{2}\Bigr)^{2}=\frac{y_1^{2}+y_2^{2}}{2}.$$
故
$$f_{Y_1,Y_2}(y_1,y_2)=\frac{1}{4\pi}\exp\Bigl(-\frac{y_1^{2}+y_2^{2}}{4}\Bigr)=\Bigl(\frac{1}{\sqrt{4\pi}}e^{-y_1^{2}/4}\Bigr)\Bigl(\frac{1}{\sqrt{4\pi}}e^{-y_2^{2}/4}\Bigr).$$
右端是**两个 $N(0,2)$ 密度的乘积**: 密度为 $\frac{1}{\sqrt{2\pi}\cdot\sqrt2}e^{-y^{2}/(2\cdot2)}=\frac{1}{\sqrt{4\pi}}e^{-y^{2}/4}$ ✓. 故
$$Y_1\perp\!\!\!\perp Y_2,\qquad Y_1,Y_2\sim N(0,2).$$

**要点**: 这里 $Y_1,Y_2$ 都是 $X_1,X_2$ 的线性组合, 二者**协方差为 0** ($\mathrm{Cov}=1-1=0$), 且联合正态 $\Rightarrow$ 独立. 与 Ex 2.6.6 (不相关但不独立) 对照: 一般分布下不成立, 正态族内成立.

#### Rem 3.5.5 标准高斯向量的正交变换 (orthogonal transformations of a standard Gaussian vector)

设 $X_1,X_2$ 为 i.i.d. $N(0,1)$, $O$ 为 $2\times2$ **正交矩阵 (orthogonal matrix)**, 并令
$$\begin{pmatrix}Z_1\\ Z_2\end{pmatrix}=r\,O\begin{pmatrix}X_1\\ X_2\end{pmatrix},\qquad r>0.$$
则 $Z_1$ 与 $Z_2$ 独立, 且各服从 $N(0,r^{2})$. Ex 3.5.4 的和–差例子 (经重标度) 对应某个特定的正交矩阵.

**证明**: 记 $\mathbf{X}=(X_1,X_2)^{\top}$, 其密度为 $\frac{1}{2\pi}e^{-\lVert\mathbf{x}\rVert^{2}/2}$. 映射 $\mathbf{x}\mapsto\mathbf{z}=rO\mathbf{x}$ 的 Jacobi 矩阵为 $rO$, 故
$$\Bigl|\det\frac{\partial \mathbf{z}}{\partial\mathbf{x}}\Bigr|=r^{2}|\det O|=r^{2}.$$
逆映射 $\mathbf{x}=\frac1rO^{\top}\mathbf{z}$ 的雅可比绝对值 $=1/r^{2}$. 又 $\lVert\mathbf{x}\rVert^{2}=\frac{1}{r^{2}}\lVert O^{\top}\mathbf{z}\rVert^{2}=\frac{1}{r^{2}}\lVert\mathbf{z}\rVert^{2}$ (正交性保持范数). 于是
$$f_{\mathbf{Z}}(\mathbf{z})=\frac{1}{2\pi}e^{-\lVert\mathbf{z}\rVert^{2}/(2r^{2})}\cdot\frac{1}{r^{2}}=\frac{1}{2\pi r^{2}}e^{-(z_1^{2}+z_2^{2})/(2r^{2})},$$
即两个 $N(0,r^{2})$ 密度的乘积. 故独立, 且各为 $N(0,r^{2})$. $\square$

**注 (正态的旋转不变性)**: 标准高斯向量在正交变换下"看起来完全一样", 这是 Ch.5 与数理统计中大量结论 (如 $\chi^2$ 分解、样本均值与残差独立) 的几何根源.

#### Ex 3.5.6 把均匀正方形变成菱形 (transforming a uniform square into a diamond)

**题目**: $X_1,X_2$ 为独立 $\mathrm{Unif}[0,1]$ 变量, 仍取 $Y_1=X_1+X_2$, $Y_2=X_1-X_2$. 求 $f_{Y_1,Y_2}$ 的非零区域.

**解答**: 因 $f_{X_1,X_2}=1$ 在单位正方形上、其余为 0, 由 Ex 3.5.3 的因子
$$f_{Y_1,Y_2}(y_1,y_2)=\frac12$$
当
$$0\le y_1+y_2\le2,\qquad 0\le y_1-y_2\le2,$$
其余处为 0.

**区域描述**: 该区域是顶点为
$$(0,0),\quad (1,1),\quad (2,0),\quad (1,-1)$$
的**菱形 (diamond)**——即单位正方形旋转 $45^{\circ}$ 并放大 $\sqrt2$ 倍的结果.

**验算 (面积为 1/2 的倒数)**:

- 面积: 对角线长 $2$ 与 $2$, 故面积 $=\frac12\cdot2\cdot2=2$;
- 密度 $1/2$, 故 $\iint f=\frac12\cdot2=1$ ✓.

**要点**: 若变换区域有多片 (非全局一一), 需对每片分别换元再相加 (混合分布); 本题在整块区域上一一, 故只有一片.

### 3.5.4 分布作为前推测度 (the distribution as a pushforward measure)

随机变量的分布可以**不借助 PMF 或 PDF** 来描述. 若
$$X:(S,\mathcal{F},P)\longrightarrow\mathbb{R}$$
为随机变量, 对 Borel 集 $B\subseteq\mathbb{R}$ 定义
$$\mu_X(B):=P(X\in B)=P\bigl(X^{-1}(B)\bigr).$$
则 $\mu_X=P\circ X^{-1}$ 称为 $X$ 的**分布 (distribution)**, 或**前推测度 (pushforward measure)**. 特别地
$$F_X(x)=\mu_X\bigl((-\infty,x]\bigr).$$

**该视角总结的关系**:
$$(S,\mathcal{F},P)\ \xrightarrow{\ X\ }\ \bigl(\mathbb{R},\mathcal{B}(\mathbb{R}),\mu_X\bigr).$$

**说明 (为何有用)**:

- 离散 $X$ $\Rightarrow$ $\mu_X$ 是**可数点质量之和**; 连续 $X$ $\Rightarrow$ $\mu_X$ 关于 Lebesgue 测度**绝对连续** (密度即 Radon–Nikodym 导数 $f_X$).
- 这与 Rem 2.5.6 一致: 混合情形 (如 $X$ 一半离散一半连续) 或奇异情形 (如 $Y=X$) 都能用 $\mu_X$ 描述, 而不必强行找 PMF/PDF.
- 变换的**前推测度**就是"把 $\mu_X$ 沿 $g$ 推过去": $\mu_{g(X)}=\mu_X\circ g^{-1}$, 这正是 §3.5.1–3.5.3 的统一说法.

---

## Chapter 3 Summary of Key Formulas (教材 §Chapter 3 Summary)

### 条件律: 离散情形

对 $p_X(x)>0$,
$$p_{Y\mid X}(y\mid x)=\frac{p_{X,Y}(x,y)}{p_X(x)},\qquad F_{Y\mid X}(y\mid x)=\sum_{v\le y}p_{Y\mid X}(v\mid x).$$
若 $X\perp\!\!\!\perp Y$, 则 $p_{Y\mid X}(y\mid x)=p_Y(y)$.
对独立 $X\sim\mathrm{Poisson}(\lambda_1)$, $Y\sim\mathrm{Poisson}(\lambda_2)$,
$$X\mid(X+Y=n)\sim\mathrm{Bin}\Bigl(n,\frac{\lambda_1}{\lambda_1+\lambda_2}\Bigr).$$

### 条件律: 连续情形

对 $f_X(x)>0$,
$$f_{Y\mid X}(y\mid x)=\frac{f_{X,Y}(x,y)}{f_X(x)},\qquad F_{Y\mid X}(y\mid x)=\int_{-\infty}^{y}f_{Y\mid X}(v\mid x)\,dv.$$
对可测集 $A$,
$$P(Y\in A\mid X=x)=\int_{A}f_{Y\mid X}(y\mid x)\,dy.$$

### 条件期望与条件化恒等式

$$E[Y\mid X=x]=\sum_{y}y\,p_{Y\mid X}(y\mid x)\quad\text{or}\quad E[Y\mid X=x]=\int y\,f_{Y\mid X}(y\mid x)\,dy.$$
若 $m(x)=E[Y\mid X=x]$, 则
$$E[Y\mid X]=m(X),\qquad EY=E\bigl[E[Y\mid X]\bigr].$$
又
$$E[X\mid X]=X,\qquad X\perp\!\!\!\perp Y\Longrightarrow E[X\mid Y]=EX.$$
对事件 $A$,
$$P(A)=\sum_{y}P(A\mid Y=y)p_Y(y)\quad\text{or}\quad P(A)=\int P(A\mid Y=y)f_Y(y)\,dy.$$

### 随机和与均方预测

若 $N$ 与 i.i.d. 的 $X_1,X_2,\ldots$ 独立, 则
$$E\Bigl[\sum_{i=1}^{N}X_i\Bigr]=(EN)(EX_1).$$
对任意平方可积函数 $h(X)$,
$$E\bigl[(Y-h(X))^{2}\bigr]=E\bigl[(Y-E[Y\mid X])^{2}\bigr]+E\bigl[(E[Y\mid X]-h(X))^{2}\bigr].$$
故 $E[Y\mid X]$ 是基于 $X$ 的**最佳均方预测 (best mean-square predictor)**.

### 二元正态的条件化

若 $(X,Y)$ 为二元正态, 相关参数为 $\rho$, 则
$$X\mid(Y=y)\sim N\Bigl(\mu_X+\rho\frac{\sigma_X}{\sigma_Y}(y-\mu_Y),\;\sigma_X^{2}(1-\rho^{2})\Bigr),$$
且
$$E[X\mid Y]=\mu_X+\rho\frac{\sigma_X}{\sigma_Y}(Y-\mu_Y).$$

### 变换

对 $Y=g(X)$,
$$F_Y(y)=P\bigl(X\in g^{-1}\bigl((-\infty,y]\bigr)\bigr).$$
若 $g$ 严格单调且可微,
$$f_Y(y)=f_X\bigl(g^{-1}(y)\bigr)\Bigl|\frac{d}{dy}g^{-1}(y)\Bigr|.$$
对一一变换 $(U,V)=T(X,Y)$,
$$f_{U,V}(u,v)=f_{X,Y}\bigl(T^{-1}(u,v)\bigr)\bigl|\det DT^{-1}(u,v)\bigr|.$$
$X$ 的分布作为测度为
$$\mu_X(B)=P\bigl(X^{-1}(B)\bigr)=(P\circ X^{-1})(B).$$

### 最佳奖品策略

若先拒绝 $n$ 个奖品中的前 $k$ 个, 并接受其后的第一个"记录", 则
$$P_k(\text{选中最佳})=\frac{k}{n}\sum_{i=k+1}^{n}\frac{1}{i-1}=\frac{k}{n}\sum_{j=k}^{n-1}\frac1j,$$
且渐近最优 $k\approx n/e$, 成功率 $\approx1/e$.

---

## 配套练习索引 (Tutorial / Homework)

> 教材本章无独立编号 Exercise; 下列为课程中与本章对应的题目, 完整题目与解答见 `题集/题集03 ch03 conditional transformations.md`、`tut/Tut07 总结.md`、`assignment/Homework03 解答.md`.

| 知识点 (对应小节) | 练习题 | 位置 |
|---|---|---|
| §3.2 条件期望的协方差恒等式 | Tut7 Q1 ($\mathrm{Cov}(X,Y)=\mathrm{Cov}(X,E[Y\mid X])$; 线性条件的斜率) | `tut/Tut07` |
| §3.2 条件期望的线性性与独立性 | Tut7 Q2 | `tut/Tut07` |
| §3.1 泊松条件分布 / 可加性 | Tut7 Q3 (独立 Poisson 之和) | `tut/Tut07` |
| §3.2 停时与条件期望 | Tut7 Q4 (最近三掷中两正即停, $E[N]$) | `tut/Tut07` |
| §3.3 条件密度 + 全概率 | HW3 Q3 (三角形 $1/x$: $f_X$, $f_{Y\mid X}$, 圆盘条件概率) | `assignment/Homework03 解答` |
| §3.2.4 随机和 | HW3 Q4 (Poisson 恒等式 $E[Ng(N)]=\lambda E[g(N+1)]$ 及复合和推广) | `assignment/Homework03 解答` |
| §3.2.2 最优预测 / 正交性 | HW3 Q5 ($\psi(X)=E[Y\mid X]$: $E[\psi(X)g(X)]=E[Yg(X)]$) | `assignment/Homework03 解答` |
| §3.5.3 二维变换 (和–差) | Tut5 Q4 (正态 $X\pm Y$ 独立) | `tut/Tut05` |
| §3.5.1 一般 c.d.f. 的原像 | Tut4 Q3 (广义逆 $F^{-1}$) | `tut/Tut04` |

---

## 拓展练习 (自拟, 附解答)

> 以下 4 题为 (自拟), 覆盖本章考纲内但教材未设习题的操作: 全方差公式、条件密度、非单调变换、二元正态条件矩.

**T1. 随机和的方差.** $N\sim\mathrm{Poisson}(\lambda)$, $X_i$ i.i.d. 且 $EX_1=\mu$, $\mathrm{Var}(X_1)=\sigma^{2}$, $N\perp\!\!\!\perp\{X_i\}$. 求 $\mathrm{Var}(S_N)$, $S_N=\sum_{i=1}^{N}X_i$.

**解答**: 由 Prop 3.2.8 的拓展 (全方差公式),
$$\mathrm{Var}(S_N)=EN\,\mathrm{Var}(X_1)+\mathrm{Var}(N)\,(EX_1)^{2}=\lambda\sigma^{2}+\lambda\mu^{2}=\lambda(\sigma^{2}+\mu^{2})=\lambda E[X_1^{2}].$$
**核对 (直接法)**: 对泊松 $N$, $E[S_N]=\lambda\mu$; 又 $E[S_N^{2}]=E[N]E[X^2]=\lambda E[X^2]$ (因 $E[S_N^2\mid N]=N\sigma^2+N^2\mu^2$, 再取期望并注意 $E[N^2]=\lambda+\lambda^2$: $E[S_N^2]=\lambda\sigma^2+(\lambda+\lambda^2)\mu^2=\lambda(\sigma^2+\mu^2)+\lambda^2\mu^2$). 故
$\mathrm{Var}(S_N)=\lambda(\sigma^2+\mu^2)+\lambda^2\mu^2-\lambda^2\mu^2=\lambda E[X^2]$ ✓.

**T2. 三角形上的条件密度.** $(X,Y)$ 在三角形 $\{0<x<y<1\}$ 上均匀. 求 $f_X$, $f_{Y\mid X}$, $E[Y\mid X]$.

**解答**: 三角形面积 $1/2$, 故 $f_{X,Y}=2$ 在三角形上. 对固定 $x\in(0,1)$,
$$f_X(x)=\int_{x}^{1}2\,dy=2(1-x).$$
故
$$f_{Y\mid X}(y\mid x)=\frac{2}{2(1-x)}=\frac{1}{1-x},\qquad x<y<1,$$
即 $Y\mid(X=x)\sim\mathrm{Unif}[x,1]$. 于是
$$E[Y\mid X=x]=\frac{x+1}{2}\ \Longrightarrow\ E[Y\mid X]=\frac{1+X}{2}.$$
**验算 (全期望)**: $EY=\frac{1+EX}{2}$; 由 $f_X$ 得 $EX=\int_0^1 2x(1-x)dx=\frac13$, 故 $EY=\frac23$. 直接算: $E[Y]=\iint y\cdot2\,dxdy=2\int_0^1 y\cdot y\,dy=\frac23$ ✓.

**T3. 非单调变换.** $X\sim\mathrm{Unif}[-1,1]$, $Y=X^{2}$. 求 $f_Y$.

**解答**: $f_X(x)=\frac12$ on $[-1,1]$. 对 $0\le y\le1$,
$$F_Y(y)=P(|X|\le\sqrt y)=P(-\sqrt y\le X\le\sqrt y)=\frac{2\sqrt y}{2}=\sqrt y,$$
故 $f_Y(y)=\frac{1}{2\sqrt y}$ on $(0,1)$, 其余为 0.
**验算**: $\int_0^1\frac{dy}{2\sqrt y}=\bigl[\sqrt y\bigr]_0^1=1$ ✓.
**要点**: 与 Ex 3.5.1 对照——同为平方变换, 但 $X$ 的密度不同, 结论不同; 非单调时用原像法分段, 不要套 Prop 3.5.2.

**T4. 二元正态的条件矩.** 设 $(X,Y)$ 二元正态, $\mu_X=0$, $\mu_Y=1$, $\sigma_X=2$, $\sigma_Y=1$, $\rho=\frac12$. 求 $E[X\mid Y=3]$ 与 $\mathrm{Var}(X\mid Y=3)$.

**解答**: 由 Prop 3.3.4,
$$E[X\mid Y]=\mu_X+\rho\frac{\sigma_X}{\sigma_Y}(Y-\mu_Y)=0+\frac12\cdot2\cdot(Y-1)=Y-1.$$
故 $E[X\mid Y=3]=3-1=2$. 条件方差与 $y$ 无关:
$$\mathrm{Var}(X\mid Y=3)=\sigma_X^{2}(1-\rho^{2})=4\Bigl(1-\frac14\Bigr)=3.$$

---

## 易错点

1. **连续条件律用密度比**, 不能写 $P(Y\le y,X=x)/P(X=x)$ (分母为 0). 必须用区间取极限或直接接受 Def 3.3.1.
2. **$E[Y\mid X]$ 是随机变量, $E[Y\mid X=x]$ 是数**. 写"$E[Y\mid X]=c$"当 $c$ 为常数时才等于"独立/无条件"情形.
3. **全期望是 $E[E[Y\mid X]]$**, 即"先条件、再对 $X$ 平均". 不要把内外层对象搞混 (如写成 $E[E[Y\mid X]\mid Y]$).
4. **均方最优预测需要平方可积**: Prop 3.2.4 的分解与"等号成立条件"都在 $EY^{2}<\infty$ 下.
5. **单调变换漏绝对值**: $f_Y(y)=f_X(g^{-1}(y))|(g^{-1})'(y)|$. 减函数时导数为负, 必须取绝对值.
6. **非一一变换不能用 Prop 3.5.2**, 要用原像法 (或分片求和). 二维同理: 若变换非全局一一, 每片分别换元再相加.
7. **雅可比用"正向还是逆向"要分清**: 只用逆变换的 $|\det\partial(a,b)/\partial(u,v)|$, 或正向的 $1/|J_T|$, 二者互为倒数; 两者混用会出现因子 $4$ 或 $1/4$ 的错误.
8. **二元正态外, 不相关 $\neq$ 独立**; 二元正态内 $\rho=0\iff$ 独立, 且 $E[X\mid Y]$ 关于 $Y$ **线性**.
9. **条件方差可以依赖 $y$**, 但二元正态的条件方差与 $y$ 无关 (同方差).
10. **随机和公式要求 $N$ 与 $X_i$ 独立**, 且 $EN<\infty$, $E|X_1|<\infty$; 方差版本还需二阶矩.

---

## 与前后章关系

- **承 Ch.2**: 联合 PMF/PDF、边缘化 (Def 2.5.4–2.5.5)、LOTUS 与联合 LOTUS (Prop 2.4.5, 2.5.7)、独立性 (Def 2.6.1)、MGF 可加性 (Prop 2.7.2) 是本章全部推导的零件.
- **启 Ch.4**: 全期望定律 (Thm 3.2.6) 是马尔可夫链 (Markov chain) 的**首步分析 (first-step analysis)**、吸收概率、期望吸收时间、分支过程均值与灭绝概率的核心工具; 条件期望即"给定当前状态后的平均".
- **启 Ch.5**: 泊松条件二项 (Ex 3.1.3) 与叠加 (thinning) 一致; 指数竞赛 (exponential race) 用独立指数的最小值/胜者概率 (Prop 5.5.1–5.5.2); 条件到达时刻 = 均匀次序统计量 (Thm 5.6.4) 是本章条件密度在连续时间下的版本; 非齐次泊松过程的稀疏 (Prop 5.7.2) 用本章的全概率公式.
- **与 §2.5.6 的联系**: coupon collector 的"分段几何等待"就是"条件于已集种类数, 再取期望", 是 Prop 3.2.8 之前的热身.
