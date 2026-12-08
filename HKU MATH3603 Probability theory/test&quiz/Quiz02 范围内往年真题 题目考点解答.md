# Quiz2 范围内往年真题 — 题目 / 考点 / 解答

- **本学期**: Quiz 2, 2026-11-11; scope **Ch2 §2.6–Ch3**; 闭卷无 cheat sheet
- **收录原则**: 只收落在上述范围内的往年真题; **不含** Ch4 Markov
- **来源**:
  1. `docs/archives/previous/test&quiz/Test02.heic` (扫描卷, 印 Quiz 2)
  2. `docs/archives/previous/test&quiz/Test02 with solution.pdf`
  3. `docs/archives/previous/test&quiz/Test01 with solution.pdf` (该卷中落在 Quiz2 范围的题)

> 刷题顺序与范围对照仍见 [`Quiz02 备考 往年Test02.md`](Quiz02%20备考%20往年Test02.md).

---

## 目录

| # | 来源 | 原题号 | 考点 | 讲义 |
|---|---|---|---|---|
| 1 | Test02.heic | Q1 | 条件期望四条性质 | Ch3 §3.2 |
| 2 | Test02.heic | Q3 | 二元正态条件密度与标准化 | Ch3 §3.3.3 |
| 3 | Test02 with sol | Q2 | 随机和期望/方差/复合 Poisson | Ch3 §3.2.4 |
| 4 | Test01 with sol | Q2 | CLT 估尾概率 | Ch2 §2.8 |
| 5 | Test01 with sol | Q4 | 条件均匀 → 全期望 / 方差 | Ch3 |
| 6 | Test01 with sol | Q5 | 条件均值方差迭代 | Ch3 |
| 7 | Test01 with sol | Q6 | 泊松混合: 均值 / $P(0)$ / 方差 | Ch2 泊松 + Ch3 |

---

# 题 1 — 条件期望性质

**来源**: `Test02.heic` Q1 (20')  
**考点**: 条件期望线性性; 独立 ⇒ 条件期望退化; $E[X\mid X]=X$; 全期望定律 (Thm 3.2.6)  
**scope**: `[Ch3 §3.2]`

### 题目

Let $X,Y,Z$ be discrete random variables. Prove the following statements:

(a) $E(aY+bZ\mid X)=aE(Y\mid X)+bE(Z\mid X)$ for deterministic $a,b\in\mathbb{R}$.

(b) If $X$ and $Y$ are independent, then $E(Y\mid X)=E(Y)$.

(c) $E(X\mid X)=X$.

(d) The law of total expectation $E(Y)=E\bigl(E(Y\mid X)\bigr)$.

Hint: $\psi(x)=E(Y\mid X=x)$, and $E(Y\mid X)=\psi(X)$.

### 解答

记 $\psi(x)=E[Y\mid X=x]$, 则 $E[Y\mid X]=\psi(X)$. 以下均假定相关期望存在, 且 $P(X=x)>0$ 时再写条件于 $X=x$.

**(a)** 对固定 $x$,
$$
\begin{aligned}
E[aY+bZ\mid X=x]
&=\sum_{y,z}(ay+bz)\,P(Y=y,Z=z\mid X=x)\\
&=a\,E[Y\mid X=x]+b\,E[Z\mid X=x].
\end{aligned}
$$
换成随机变量: $E[aY+bZ\mid X]=aE[Y\mid X]+bE[Z\mid X]$.

**(b)** 若 $X\perp Y$, 则 $P(Y=y\mid X=x)=P(Y=y)$, 故
$$E[Y\mid X=x]=\sum_y y\,P(Y=y)=EY$$
对一切 $x$ 成立, 即 $E[Y\mid X]=EY$.

**(c)**
$$E[X\mid X=x]=\sum_{x'}x'\,P(X=x'\mid X=x)=x,$$
故 $E[X\mid X]=X$.

**(d)**
$$
\begin{aligned}
E\bigl[E[Y\mid X]\bigr]
&=\sum_x E[Y\mid X=x]\,P(X=x)\\
&=\sum_x\sum_y y\,P(Y=y\mid X=x)\,P(X=x)\\
&=\sum_y y\,P(Y=y)=EY.
\end{aligned}
$$

**易错**: (b) 要**独立**, 不相关不够.

---

# 题 2 — 二元正态

**来源**: `Test02.heic` Q3 (10')  
**考点**: 密度比 $f_{Y\mid X}=f_{X,Y}/f_X$; 二元正态配方; 条件正态; 线性变换得独立标准正态 (Prop 3.3.4)  
**scope**: `[Ch3 §3.3.3]`

### 题目

Let $X$ and $Y$ have bivariate normal density
$$
f(x,y)=\frac{1}{2\pi\sqrt{1-\rho^{2}}}
\exp\Bigl\{-\frac{1}{2(1-\rho^{2})}(x^{2}-2\rho xy+y^{2})\Bigr\}.
$$

(a) Compute the conditional pdf of $Y$ given $X=x$.

(b) Show that $X$ and $Z=(Y-\rho X)/\sqrt{1-\rho^{2}}$ are independent $N(0,1)$ variables.

### 解答

**(a)** 配方:
$$x^{2}-2\rho xy+y^{2}=(y-\rho x)^{2}+x^{2}(1-\rho^{2}).$$
于是
$$
f_{X,Y}(x,y)
=\frac{1}{\sqrt{2\pi}}e^{-x^{2}/2}
\cdot
\frac{1}{\sqrt{2\pi(1-\rho^{2})}}
\exp\Bigl(-\frac{(y-\rho x)^{2}}{2(1-\rho^{2})}\Bigr).
$$
故
$$
f_{Y\mid X}(y\mid x)
=\frac{1}{\sqrt{2\pi(1-\rho^{2})}}
\exp\Bigl(-\frac{(y-\rho x)^{2}}{2(1-\rho^{2})}\Bigr),
$$
即 $Y\mid(X=x)\sim N(\rho x,\,1-\rho^{2})$.

**(b)** 由 (a), 给定 $X=x$ 时
$$Z\Bigm|X=x=\frac{Y-\rho x}{\sqrt{1-\rho^{2}}}\sim N(0,1).$$
条件律不依赖 $x$ ⇒ $Z\perp X$ 且 $Z\sim N(0,1)$. 边缘 $X\sim N(0,1)$ 已由配方对 $y$ 积分得到.

**另证**: 变换 $(X,Y)\mapsto(X,Z)$, $y=\rho x+z\sqrt{1-\rho^{2}}$, Jacobian 绝对值 $\sqrt{1-\rho^{2}}$; 联合密度变为两个标准正态密度之积.

---

# 题 3 — 复合 Poisson 随机和

**来源**: `Test02 with solution.pdf` Q2  
**考点**: Prop 3.2.8 随机和期望; 全方差 ⇒ 随机和方差; 几何 PMF; 复合 Poisson 递推 (HW3 Q4 同族)  
**scope**: `[Ch3 §3.2.4]`  
**官方 sol**: 同 PDF

### 题目

Suppose that the number of accidents $N$ per week at an industrial plant is a Poisson random variable with mean 4. Denote by $Y_i$ the number of workers injured in the $i$th accident. Suppose that $\{Y_1,Y_2,\ldots\}$ are i.i.d. geometric random variables with mean 2, and are independent of $N$. Denote by $S$ the total number of workers injured in one week:
$$
S=\sum_{i=1}^{N}Y_i
$$
(Note that if $N=0$ then $S=0$.)

(a) What is $E[S]$?  
(b) What is $\mathrm{Var}(S)$?  
(c) What is $P(S=0)$?  
(d) What is $P(S=1)$?  
(e) What is $P(S=2)$?  
(f) What is $P(S=4)$?

### 解答

**约定**: 几何从 1 起, $P(Y=k)=(1-p)^{k-1}p$.  
$E[Y]=1/p=2\Rightarrow p=1/2$, 故 $P(Y=k)=(1/2)^k$, $\mathrm{Var}(Y)=2$.  
$N\sim\mathrm{Poisson}(4)$ ⇒ $EN=\mathrm{Var}(N)=4$.

**(a)** Prop 3.2.8:
$$E[S]=E[N]E[Y_1]=4\cdot 2=8.$$

**(b)** 随机和方差公式:
$$
\mathrm{Var}(S)=E[N]\,\mathrm{Var}(Y_1)+\mathrm{Var}(N)\,(E[Y_1])^{2}
=4\cdot 2+4\cdot 4=24.
$$

**(c)** $Y_i\ge 1$ ⇒ $S=0\Leftrightarrow N=0$:
$$P(S=0)=e^{-4}.$$

**(d)**
$$P(S=1)=P(N=1)P(Y_1=1)=e^{-4}\cdot 4\cdot\frac12=2e^{-4}.$$

**(e)(f)** 记 $\alpha_k=P(Y_1=k)=(1/2)^k$, $\lambda=4$. 复合 Poisson 递推:
$$
P(S=0)=e^{-\lambda},\qquad
P(S=n)=\frac{\lambda}{n}\sum_{k=1}^{n}k\,\alpha_k\,P(S=n-k)\quad(n\ge 1).
$$

$n=2$:
$$
P(S=2)=\frac{4}{2}\bigl(\alpha_1 P(S=1)+2\alpha_2 P(S=0)\bigr)
=P(S=1)+P(S=0)=3e^{-4}.
$$

$n=3$ (中间步):
$$P(S=3)=\frac{23}{6}e^{-4}.$$

$n=4$:
$$P(S=4)=\frac{53}{12}e^{-4}.$$

**易错**: 几何起算点决定 $P(Y=1)$ 与 $P(S=0)$ 的写法; 方差公式两项都要留.

---

# 题 4 — 中心极限定理

**来源**: `Test01 with solution.pdf` Q2  
**考点**: Unif 均值方差; CLT 标准化; $\Phi$ 表读尾概率 (Thm 2.8.x / §2.8)  
**scope**: `[Ch2 §2.8]`  
**官方 sol**: 同 PDF

### 题目

Let $X_i$, $i=1,2,\ldots$, be independent random variables, each being uniformly distributed over $(0,1)$. Estimate
$$P\Bigl(\sum_{i=1}^{10}X_i>7\Bigr).$$

### 解答

$\mu=E[X_i]=1/2$, $\sigma^{2}=\mathrm{Var}(X_i)=1/12$. 由 CLT,
$$
P\Bigl(\sum_{i=1}^{10}X_i>7\Bigr)
=P\Biggl(
\frac{\sum X_i-10\mu}{\sigma\sqrt{10}}
>
\frac{7-5}{\sqrt{10/12}}
\Biggr)
\approx 1-\Phi(2.19).
$$
(官方约 $1-0.98574$.)

---

# 题 5 — 条件均匀求矩

**来源**: `Test01 with solution.pdf` Q4  
**考点**: 条件密度; $E[X]=E[E[X\mid Y]]$; 可用全方差或直接 $E[(X-EX)^{2}\mid Y]$  
**scope**: `[Ch3 §3.2–3.3]`  
**官方 sol**: 同 PDF

### 题目

Suppose $Y$ is uniformly distributed on $(0,1)$, and that the conditional distribution of $X$ given that $Y=y$ is uniform on $(0,y)$. Find

(a) $E[X]$;  
(b) $\mathrm{Var}(X)$.

### 解答

**(a)** $E[X\mid Y=y]=y/2$, 故 $E[X\mid Y]=Y/2$. 全期望:
$$EX=E[Y/2]=\int_0^1\frac{y}{2}\,dy=\frac14.$$

**(b) 法一 (全方差, 推荐)**:  
$\mathrm{Var}(X\mid Y=y)=y^{2}/12$, $E[X\mid Y]=Y/2$,
$$
\mathrm{Var}(X)=E\Bigl[\frac{Y^{2}}{12}\Bigr]+\mathrm{Var}\Bigl(\frac{Y}{2}\Bigr)
=\frac{1}{12}\cdot\frac13+\frac14\cdot\frac{1}{12}
=\frac{1}{36}+\frac{1}{48}
=\frac{7}{144}.
$$

**(b) 法二 (官方)**: 直接算 $E[(X-1/4)^{2}\mid Y=y]$, 再对 $Y\sim\mathrm{Unif}(0,1)$ 积分, 得同样 $\mathrm{Var}(X)=7/144$.

---

# 题 6 — 条件矩迭代

**来源**: `Test01 with solution.pdf` Q5  
**考点**: 读条件均值/方差; 全期望; $E[X_n^{2}]=E[\mathrm{Var}(X_n\mid X_{n-1})]$ 递推  
**scope**: `[Ch3 §3.2]`  
**官方 sol**: 同 PDF

### 题目

An individual traveling on the real line is trying to reach the origin. However, the larger the desired step, the greater is the variance in the result of that step. Specifically, whenever the person is at location $x$, he next moves to a location having mean $0$ and variance $\beta x^{2}$. Let $X_n$ denote the position of the individual after having taken $n$ steps. Supposing that $X_0=x_0$, find

(a) $E[X_n\mid X_{n-1}]$ and $\mathrm{Var}(X_n\mid X_{n-1})$;  
(b) $E[X_n]$;  
(c) $\mathrm{Var}(X_n)$.

### 解答

**(a)** 由题意直接读出:
$$E[X_n\mid X_{n-1}]=0,\qquad \mathrm{Var}(X_n\mid X_{n-1})=\beta X_{n-1}^{2}.$$

**(b)**
$$E[X_n]=E\bigl[E[X_n\mid X_{n-1}]\bigr]=E[0]=0.$$

**(c)** 因 $EX_n=0$, $\mathrm{Var}(X_n)=E[X_n^{2}]$. 又
$$
E[X_n^{2}]=E\bigl[E[X_n^{2}\mid X_{n-1}]\bigr]
=E\bigl[\mathrm{Var}(X_n\mid X_{n-1})\bigr]
=\beta E[X_{n-1}^{2}].
$$
迭代:
$$E[X_n^{2}]=\beta^{n}E[X_0^{2}]=\beta^{n}x_0^{2},$$
故 $\mathrm{Var}(X_n)=\beta^{n}x_0^{2}$.

---

# 题 7 — 泊松混合

**来源**: `Test01 with solution.pdf` Q6  
**考点**: 全期望 / 全概率分层; 泊松 $P(X=0)=e^{-\lambda}$; 条件二阶矩 $E[X^{2}\mid\lambda]=\lambda^{2}+\lambda$  
**scope**: `[Ch2 泊松 + Ch3 条件矩]`  
**官方 sol**: 同 PDF

### 题目

Data indicate that the number of traffic accidents in Berkeley on a rainy day is a Poisson random variable with mean 9, whereas on a dry day it is a Poisson random variable with mean 3. Let $X$ denote the number of traffic accidents tomorrow. If it will rain tomorrow with probability 0.6, find

(a) $E[X]$;  
(b) $P(X=0)$;  
(c) $\mathrm{Var}(X)$.

### 解答

令 $Y=1$ 表示下雨, $P(Y=1)=0.6$, $P(Y=0)=0.4$.  
$X\mid(Y=1)\sim\mathrm{Poisson}(9)$, $X\mid(Y=0)\sim\mathrm{Poisson}(3)$.

**(a)**
$$EX=9\cdot 0.6+3\cdot 0.4=6.6.$$

**(b)**
$$P(X=0)=0.6e^{-9}+0.4e^{-3}.$$

**(c)** 泊松: $E[X^{2}\mid\lambda]=\mathrm{Var}+\mathrm{mean}^{2}=\lambda+\lambda^{2}$,
$$
E[X^{2}]=0.6\cdot(81+9)+0.4\cdot(9+3)=0.6\cdot 90+0.4\cdot 12=58.8,
$$
$$
\mathrm{Var}(X)=58.8-6.6^{2}=15.24.
$$

**另法**: 全方差
$\mathrm{Var}(X)=E[\mathrm{Var}(X\mid Y)]+\mathrm{Var}(E[X\mid Y])=E[\lambda_Y]+\mathrm{Var}(\lambda_Y)$,  
其中 $\lambda_Y\in\{9,3\}$, 得 $6.6+(9-6.6)^{2}\cdot 0.6+(3-6.6)^{2}\cdot 0.4=15.24$.

---

## 未收录 (Quiz2 范围外)

| 来源 | 题 | 原因 |
|---|---|---|
| Test02.heic Q2 | Markov 性质推广 | Ch4 |
| Test02 with sol Q1 | 加权图 Markov 链 | Ch4 |
| Test01 with sol Q1 | 密度归一 + CDF | Quiz1 / §2.3 |
| Test01 with sol Q3 | 抽球奇偶递推 | 非本次重点 |

---

## 自检清单 (做完 7 题应能默写)

1. $E[g(X)Y]=E[g(X)E[Y\mid X]]$ (pull-out + 全期望)  
2. 随机和: $E[S]=EN\cdot EY$, $\mathrm{Var}(S)=EN\cdot\mathrm{Var}(Y)+\mathrm{Var}(N)(EY)^{2}$  
3. 二元正态: $Y\mid X=x\sim N(\rho x,1-\rho^{2})$ (标准化均值 0 方差 1 时)  
4. CLT: $(\bar S_n-n\mu)/(\sigma\sqrt{n})\approx N(0,1)$  
5. 全方差: $\mathrm{Var}(X)=E[\mathrm{Var}(X\mid Y)]+\mathrm{Var}(E[X\mid Y])$
