# Chapter 5 Integration（Riemann 积分）: 中文讲义

- **来源**: `Lec/Lec11 chapter5 integration.pdf`（14 页；K.Y. Chan；Fall 2026）
- **课程**: MATH2241 Introduction to Mathematical Analysis
- **前承**: Ch3 连续 / 一致连续 / 闭区间极值定理；Ch4 导数、Rolle / MVT、Darboux 介值性
- **范围**: Riemann 积分的定义与例子；可积函数的基本性质（有界性、代数运算、区间可加）；可积函数类（Squeeze / 阶梯 / 连续 / 单调）；微积分基本定理两形式；(Optional) Lebesgue 可积性准则
- **用法**: 按 PDF 顺序覆盖每个 Definition / Theorem / Example / Exercise，并补出证明与“为什么这样定义”的解释。带 **补充** 的内容是课程未讲但自学时值得知道的延伸，不增加课程要求。
- **配套**: [题集05 ch05 integration](<../题集/题集05 ch05 integration.md>)（练习）；[cheatsheet](../cheatsheet.md)（Ch5 条目速查）。

---

## 导读：这一章在讲什么

本章只回答三个问题：

1. **什么叫“曲线下的面积”**？——把面积定义成一个极限：所有足够细的 Riemann 和都靠近同一个数 $L$（Def 1.5）。
2. **哪些函数有这个极限**？——先证可积函数必有界、可线性运算、可分段；再证明阶梯函数、连续函数、单调函数都可积（§2–§3）。
3. **怎么算这个极限**？——不必每次回到 $\varepsilon$-$\delta$：用微积分基本定理，把积分转化为原函数求值（§4）。

**逻辑主线**：

1. 划分 + 标签 + 网距 $\lVert\dot P\rVert$（§1.2）；
2. Riemann 和 $S(f,\dot P)=\sum_{i=1}^n f(t_i)(x_i-x_{i-1})$（§1.2）；
3. 可积：所有足够细的划分，$S(f,\dot P)$ 都趋于同一个 $L$（§1.3）；
4. 基本性质：有界、线性、区间可加（§2）；
5. 可积函数类：阶梯 $\Rightarrow$ 连续 $\Rightarrow$ 单调（§3，用 Squeeze）；
6. FTC：$\displaystyle\int_a^b f=F(b)-F(a)$（§4）。

自学建议：

- **第一遍**：读 §1.2–§1.3，把 Def 1.5 的量化结构（$\forall\varepsilon\exists\delta\forall\dot P$）抄一遍，确认“$\delta$ 只依赖 $\varepsilon$，不依赖划分”。
- **第二遍**：读 §2–§3，重点掌握“用阶梯函数夹逼”这一招；这是本章所有可积性证明的共同骨架。
- **第三遍**：读 §4，把 FTC 两个形式的条件逐条对照反例（Ex 4.5、Ex 4.14、Ex 4.15）。
- §5 是 Optional：重点掌握零测集定义、准则的用法和几个例子；证明思路了解即可。

**PDF 页码对应**：§1 在 p.1–5；§2 在 p.5–7；§3 在 p.7–10；§4 在 p.10–13；§5 在 p.13–14。

---

## 0. 本章目标（Goals）

1. Riemann 积分与例子（Riemann integrals and examples）
2. Riemann 可积函数的基本性质：代数运算与有界性（algebraic operations and boundedness）
3. Riemann 可积函数类（classes of Riemann integrable functions）
4. 微积分基本定理（Fundamental Theorems of Calculus；课件注 “if time permits”，但本 PDF 已写全两形式）

参考书：

- R. G. Bartle, D. R. Sherbert, *Introduction to Real Analysis*, 4th ed., Chapter 7.
- K. A. Ross, *Elementary Analysis: The Theory of Calculus*, 2nd ed., Chapter 6（§32–34）.

**记号约定**：本章统一用 $\mathcal R[a,b]$ 表示 $[a,b]$ 上 Riemann 可积函数的全体（课件写作 $R[a,b]$）；$\dot P$ 表示带标签划分；$\lVert\dot P\rVert$ 表示其网距；$S(f,\dot P)$ 表示 Riemann 和。

---

## 1. Riemann Integrals（Riemann 积分）

### 1.1 动机

设 $y=f(x)$ 连续，$a<b$，且 $f(x)>0$。积分记号

$$
\int_a^b f,\qquad \int_a^b f(x)\,dx,\qquad \int_a^b f\,dx
$$

都表示曲线 $y=f(x)$ 与 $x$ 轴之间、从 $a$ 到 $b$ 的面积。Riemann 积分的想法很朴素：**用一族矩形面积去逼近这块面积**，矩形越细，逼近越好。

但“越细越好”不是定义。定义必须说清楚：**无论怎样取矩形的高度（标签），只要矩形足够细，面积和都靠近同一个数**。这就是 §1.3 的 $\varepsilon$-$\delta$ 定义。先要把“划分”“标签”“细”这些词量化。

### 1.2 划分与 Riemann 和

#### Definition 1.1（划分 / 网距 / 带标签划分 / Riemann 和）

设 $I=[a,b]$ 为闭有界区间。

**(1) 划分（partition）**：$[a,b]$ 的一个划分是有限有序集 $\{x_0,x_1,\ldots,x_n\}$，满足

$$
a=x_0<x_1<\cdots<x_{n-1}<x_n=b.
$$

由此得到子区间

$$
I_1:=[x_0,x_1],\quad I_2:=[x_1,x_2],\quad\ldots,\quad I_n:=[x_{n-1},x_n].
$$

也常把划分写成 $P=\{[x_{i-1},x_i]\}_{i=1}^n$。

**(2) 网距（norm）**：

$$
\lVert P\rVert:=\max\{x_1-x_0,\ x_2-x_1,\ \ldots,\ x_n-x_{n-1}\}.
$$

注意：$\lVert P\rVert$ 是**最长子区间的长度**，不是区间个数，也不是“平均长度”。

**(3) 标签（tags）与带标签划分**：对每个 $i=1,\ldots,n$，任取 $t_i\in I_i$。称 $t_i$ 为子区间 $I_i$ 的标签。有序对集合

$$
\dot P:=\bigl\{([x_{i-1},x_i],t_i)\bigr\}_{i=1}^n
$$

称为 $[a,b]$ 的一个**带标签划分**（tagged partition），并规定

$$
\lVert\dot P\rVert:=\lVert P\rVert.
$$

**(4) Riemann 和**：设 $f:I\to\mathbb R$。对应 $\dot P$ 的 Riemann 和为

$$
S(f,\dot P):=\sum_{i=1}^n f(t_i)\,(x_i-x_{i-1}).
$$

**读法**：第 $i$ 个矩形的宽是 $x_i-x_{i-1}$，高是 $f(t_i)$；带符号的面积相加。$f$ 取负值时“高”为负，对应 $x$ 轴下方的面积。

#### Exercise 1.2（Riemann 和的几何意义）

**题目.** 画图解释 $S(f,\dot P)$ 的含义。

**解答.** 在 $[x_{i-1},x_i]$ 上以 $f(t_i)$ 为高作矩形，面积 $f(t_i)(x_i-x_{i-1})$。把这些矩形并排，$S(f,\dot P)$ 就是它们的**带符号面积之和**：

- 若 $f\ge0$，它是曲线下面积的矩形逼近；
- 若 $f$ 变号，$x$ 轴上方的矩形计正、下方计负。

网距 $\lVert\dot P\rVert$ 越小，矩形越细；但**标签**仍可任取，所以同一个划分可以对应很多不同的 Riemann 和。

#### Example 1.3（网距的计算）

设 $I=[0,5]$。

(a) $P_1=\{[0,1],[1,3],[3,5]\}$：

$$
\lVert P_1\rVert=\max\{1,\ 2,\ 2\}=2.
$$

(b) $P_2=\{[0,1.5],[1.5,5]\}$：

$$
\lVert P_2\rVert=\max\{1.5,\ 3.5\}=3.5.
$$

**注意**：$P_2$ 的区间更少，但网距更大。可积性要求的是网距 $\to0$，不是区间数 $\to\infty$。

#### Example 1.4（Riemann 和的计算）

设 $I=[0,5]$，$f(x)=x^2$。

(a) $\dot P=\{([0,1],0.5),\ ([1,3],2),\ ([3,5],4)\}$：

$$
S(f,\dot P)=(0.5)^2(1-0)+2^2(3-1)+4^2(5-3)
=0.25+8+32=40.25.
$$

(b) $\dot P=\{([0,3],3),\ ([3,5],3)\}$：

$$
S(f,\dot P)=3^2(3-0)+3^2(5-3)=27+18=45.
$$

同一个 $f$、同一个区间，不同的划分/标签给出不同的 Riemann 和。可积性要求：**当划分足够细时，这些和都靠近同一个数**。

### 1.3 Riemann 可积

#### Definition 1.5（Riemann 可积）

称 $f:[a,b]\to\mathbb R$ 在 $[a,b]$ 上 **Riemann 可积**，若存在 $L\in\mathbb R$，使得：

$$
\forall\varepsilon>0,\ \exists\delta>0,\ \text{凡带标签划分 }\dot P\text{ 满足 }\lVert\dot P\rVert<\delta,\ \text{都有 }
|S(f,\dot P)-L|<\varepsilon.
$$

此时记

$$
L=\int_a^b f=\int_a^b f(x)\,dx.
$$

$[a,b]$ 上 Riemann 可积函数的全体记为 $\mathcal R[a,b]$。

**量化结构要看清**：

- $\delta$ 只依赖 $\varepsilon$，**不依赖** $\dot P$；
- 要求对**所有**带标签划分（所有分点、所有标签）成立，而不只是对某一列特殊划分；
- $L$ 必须存在且唯一（唯一性见 Ex 1.9）。

**为什么定义这么强？** 因为“面积”不应依赖我们怎样切分、在哪里取高度。若存在两种越来越细的切法给出不同极限，面积就没有定义——Dirichlet 函数正是这样（Ex 1.14）。

#### Example 1.6（常值函数可积）

设 $f(x)=k$ 为常值。对任意带标签划分 $\dot P$，

$$
S(f,\dot P)=\sum_{i=1}^n k(x_i-x_{i-1})=k\sum_{i=1}^n(x_i-x_{i-1})=k(b-a).
$$

取 $L=k(b-a)$。对任意 $\varepsilon>0$，任取 $\delta>0$（例如 $\delta=1$），凡 $\lVert\dot P\rVert<\delta$，

$$
|S(f,\dot P)-L|=|k(b-a)-k(b-a)|=0<\varepsilon.
$$

故 $f\in\mathcal R[a,b]$ 且

$$
\int_a^b k\,dx=k(b-a).
$$

#### Exercise 1.7（单点改值）

**题目.** 设 $c\in[a,b]$，$k\ne0$，

$$
f(x)=\begin{cases}k,&x\ne c,\\0,&x=c.\end{cases}
$$

你预期 $\displaystyle\int_a^b f$ 等于什么？

**解答.** 预期 $\displaystyle\int_a^b f=k(b-a)$：单点没有长度，改一个点的值不应改变面积。

严格证明：设 $g\equiv k$。对任意带标签划分 $\dot P$，

$$
S(f,\dot P)-S(g,\dot P)=\sum_{i=1}^n\bigl(f(t_i)-k\bigr)(x_i-x_{i-1}).
$$

只有当 $t_i=c$ 时括号才非零，此时 $f(c)-k=-k$。含 $c$ 的子区间至多两个（$c$ 是内点时一个，是分点时两个），每个长度 $<\lVert\dot P\rVert$，所以这些区间总长度 $<2\lVert\dot P\rVert$。于是

$$
|S(f,\dot P)-k(b-a)|\le |k|\cdot 2\lVert\dot P\rVert.
$$

给定 $\varepsilon>0$，取 $\delta=\varepsilon/(2|k|)$。凡 $\lVert\dot P\rVert<\delta$，上式 $<\varepsilon$。故 $f\in\mathcal R[a,b]$ 且积分仍为 $k(b-a)$。

（更一般地，**有限个点改值不影响可积性与积分值**，见 Ex 2.5。）

#### Exercise 1.8（序列准则）

**题目.**

(1) $f$ Riemann 可积且 $\displaystyle\int_a^b f=L$，当且仅当：对任意带标签划分序列 $(\dot P_n)$，只要 $\lVert\dot P_n\rVert\to0$，就有 $S(f,\dot P_n)\to L$。

(2) 若存在两列带标签划分 $(\dot P_n),(\dot Q_n)$，满足 $\lVert\dot P_n\rVert\to0$、$\lVert\dot Q_n\rVert\to0$，但 $\lim S(f,\dot P_n)\ne\lim S(f,\dot Q_n)$，则 $f$ 不可积。

**证明.**

(1) **($\Rightarrow$)** 设 $f$ 可积、积分为 $L$。给定 $\varepsilon>0$，由定义取 $\delta>0$：凡 $\lVert\dot P\rVert<\delta$ 有 $|S(f,\dot P)-L|<\varepsilon$。因 $\lVert\dot P_n\rVert\to0$，存在 $N$，当 $n\ge N$ 时 $\lVert\dot P_n\rVert<\delta$，故 $|S(f,\dot P_n)-L|<\varepsilon$。所以 $S(f,\dot P_n)\to L$。

**($\Leftarrow$)** 用逆否。设 $f$ 不可积（或可积但积分不是 $L$）。则存在 $\varepsilon_0>0$，使得对每个 $\delta>0$，都有某个带标签划分 $\dot P$ 满足 $\lVert\dot P\rVert<\delta$ 但 $|S(f,\dot P)-L|\ge\varepsilon_0$。取 $\delta=1/n$，得 $\dot P_n$ 满足 $\lVert\dot P_n\rVert<1/n$ 且 $|S(f,\dot P_n)-L|\ge\varepsilon_0$。于是 $\lVert\dot P_n\rVert\to0$ 但 $S(f,\dot P_n)\not\to L$，与假设矛盾。

(2) 若 $f$ 可积，设积分为 $L$。由 (1)，两列都应收敛到 $L$，与极限不同矛盾。故不可积。

**用途**：这是本章最常用的“证明可积”和“证明不可积”的工具。

- **证可积**：任取一列 $\lVert\dot P_n\rVert\to0$，证明 $S(f,\dot P_n)$ 收敛（且极限与取法无关）。
- **证不可积**：构造两列网距 $\to0$ 的划分，使 Riemann 和趋于不同值。

#### Exercise 1.9（积分值唯一）

**题目.** Definition 1.5 中的 $L$ 唯一。

**证明.** 设 $L,L'$ 都满足定义。取任意一列 $\dot P_n$ 满足 $\lVert\dot P_n\rVert\to0$。则

$$
|L-L'|\le |L-S(f,\dot P_n)|+|S(f,\dot P_n)-L'|.
$$

令 $n\to\infty$，右边两项都 $\to0$，故 $|L-L'|=0$，即 $L=L'$。$\square$

（也可直接用 $\varepsilon$-$\delta$：对同一 $\varepsilon$ 取足够细的 $\dot P$，得 $|L-L'|<2\varepsilon$。）

### 1.4 更多例子

#### Example 1.10（$x^2$ 在 $[0,1]$ 上）

设 $f(x)=x^2$。我们暂时**假定** $f\in\mathcal R[0,1]$（连续函数可积见 Thm 3.7），来求积分。

取 $n$ 等分，$x_i=i/n$，在 $[x_{i-1},x_i]$ 上取右端点 $t_i=i/n$。则 $\lVert\dot P_n\rVert=1/n\to0$，且

$$
S(f,\dot P_n)=\sum_{i=1}^n\Bigl(\frac{i}{n}\Bigr)^2\frac1n
=\frac{1}{n^3}\sum_{i=1}^n i^2
=\frac{1}{n^3}\cdot\frac{n(n+1)(2n+1)}{6}.
$$

由序列准则，

$$
\int_0^1 x^2\,dx=\lim_{n\to\infty}\frac{n(n+1)(2n+1)}{6n^3}=\frac13.
$$

#### Exercise 1.11（$\sin x$ 在 $[0,\pi]$ 上）

**题目.** 对 $f(x)=\sin x$，$[0,\pi]$，重复上例。

**解答.** $f$ 连续，故可积（Thm 3.7），可用序列准则。取 $n$ 等分，$x_i=i\pi/n$，右端点 $t_i=i\pi/n$，$\Delta x=\pi/n$：

$$
S(f,\dot P_n)=\frac{\pi}{n}\sum_{i=1}^n\sin\frac{i\pi}{n}.
$$

用恒等式（$\theta=\pi/n$）

$$
2\sin\frac{\theta}{2}\sum_{k=1}^n\sin(k\theta)
=\sum_{k=1}^n\Bigl[\cos\Bigl(k-\frac12\Bigr)\theta-\cos\Bigl(k+\frac12\Bigr)\theta\Bigr]
=\cos\frac{\theta}{2}-\cos\Bigl(n+\frac12\Bigr)\theta,
$$

得

$$
\sum_{k=1}^n\sin\frac{k\pi}{n}
=\frac{\sin\frac{n\theta}{2}\sin\frac{(n+1)\theta}{2}}{\sin\frac{\theta}{2}}
=\cot\frac{\pi}{2n}.
$$

于是

$$
S(f,\dot P_n)=\frac{\pi}{n}\cot\frac{\pi}{2n}
=\frac{\pi}{n}\cdot\frac{\cos\frac{\pi}{2n}}{\sin\frac{\pi}{2n}}
\longrightarrow \pi\cdot\frac{1}{\pi/2}=2.
$$

故

$$
\int_0^\pi\sin x\,dx=2.
$$

（用 FTC 验证：$-\cos\pi-(-\cos0)=2$。）

#### Example 1.12（稀疏取值的函数，积分为 $0$）

设

$$
f(x)=\begin{cases}\dfrac1n,&x=\dfrac1n\ (n\in\mathbb N),\\0,&\text{否则},\end{cases}
\qquad x\in[0,1].
$$

**目标**：证明 $f\in\mathcal R[0,1]$ 且 $\displaystyle\int_0^1 f=0$。

给定 $\varepsilon>0$，令

$$
E=\Bigl\{x\in[0,1]:f(x)\ge\frac{\varepsilon}{2}\Bigr\}.
$$

**为什么 $E$ 有限？** $f(1/n)=1/n\ge\varepsilon/2\iff n\le2/\varepsilon$，所以 $E$ 只含有限多个点 $1/n$。设 $p=|E|$。

取

$$
\delta=\frac{\varepsilon}{4p}
$$

（若 $p=0$，则 $f<\varepsilon/2$ 处处，任取 $\delta=1$ 即可；下设 $p\ge1$）。

要证：凡 $\lVert\dot P\rVert<\delta$，有 $|S(f,\dot P)|<\varepsilon$。证明拆成 Ex 1.13。

#### Exercise 1.13（完成 Example 1.12）

**题目.** 设 $\dot P_0$ 是 $\dot P$ 中标签 $t_i\notin E$ 的那些项，$\dot P_1$ 是标签 $t_i\in E$ 的那些项。

(a) 含 $E$ 中某点的子区间最多有多少个？

(b) 证明 $|S(f,\dot P_1)|<(2p)\delta$。

(c) 证明 $|S(f,\dot P_0)|<\varepsilon/2$。

(d) 由此证明 $|S(f,\dot P)|<\varepsilon$。

**解答.**

(a) $E$ 有 $p$ 个点。每个点至多落在两个子区间上（内点落在一个，分点落在两个），故含 $E$ 中点的子区间至多 $2p$ 个。

(b) 对 $\dot P_1$ 中的项，$|f(t_i)|\le1$（因为 $f$ 的取值不超过 $1$），且这些区间总长度 $<2p\delta$。故

$$
|S(f,\dot P_1)|\le\sum_{\dot P_1}|f(t_i)|(x_i-x_{i-1})
<1\cdot 2p\delta=\frac{\varepsilon}{2}.
$$

(c) 对 $\dot P_0$ 中的项，$t_i\notin E$，故 $f(t_i)<\varepsilon/2$。又总长度 $\le1$，故

$$
|S(f,\dot P_0)|\le\sum_{\dot P_0}f(t_i)(x_i-x_{i-1})
<\frac{\varepsilon}{2}\sum_{\dot P_0}(x_i-x_{i-1})\le\frac{\varepsilon}{2}.
$$

(d) 三角不等式：

$$
|S(f,\dot P)|\le|S(f,\dot P_0)|+|S(f,\dot P_1)|
<\frac{\varepsilon}{2}+\frac{\varepsilon}{2}=\varepsilon.
$$

故 $f\in\mathcal R[0,1]$ 且 $\displaystyle\int_0^1 f=0$。$\square$

**方法总结**：这是“**把坏点（少数大值点）与好点分开**”的标准模板。坏点个数有限 $\Rightarrow$ 覆盖它们的区间总长可任意小；好点上函数值已经小。Ex 1.7、Ex 2.5 都用同一招；Thm 2.1 的证明也用了“只改一个坏区间”的想法。

#### Exercise 1.14（Dirichlet 函数不可积）

**题目.** 设

$$
f(x)=\begin{cases}1,&x\in\mathbb Q,\\0,&x\notin\mathbb Q,\end{cases}
\qquad x\in[0,1].
$$

判断 $f$ 是否 Riemann 可积。

**解答.** **不可积。**

取 $n$ 等分。每个子区间 $[x_{i-1},x_i]$ 内既有有理数也有无理数（有理数与无理数都在 $\mathbb R$ 中稠密）。

- 取所有标签 $t_i\in\mathbb Q$，得 $\lVert\dot P_n\rVert=1/n\to0$，且 $S(f,\dot P_n)=1$。
- 取所有标签 $t_i\notin\mathbb Q$，得 $\lVert\dot Q_n\rVert=1/n\to0$，且 $S(f,\dot Q_n)=0$。

两列网距都 $\to0$，但 Riemann 和极限不同（$1\ne0$），由 Exercise 1.8(2)，$f$ 不可积。$\square$

**注**：$f$ 有界（$0\le f\le1$），所以“有界”远不足以保证可积。可积性还要求函数不能“处处剧烈振荡”。

### 1.5 方法小结：证明可积的三套模板

到目前，证明 $f\in\mathcal R[a,b]$ 有三条路：

1. **直接 $\varepsilon$-$\delta$**：给定 $\varepsilon$，构造 $\delta$，把 $|S(f,\dot P)-L|$ 拆成“坏项 + 好项”估计。适合函数只在有限个点“异常”（Ex 1.7、Ex 1.12、Ex 2.5）。
2. **序列准则 + 显式求和**：取一列特殊的等分划分，算出 $S(f,\dot P_n)$ 的封闭形式，再求极限。适合能求和的计算题（Ex 1.10、Ex 1.11、Ex 3.11）。
3. **夹逼（Squeeze）**：找阶梯函数 $\alpha_n\le f\le\omega_n$，使 $\int(\omega_n-\alpha_n)\to0$。适合证明一整类函数可积（连续、单调，§3）。这是本章最有威力的方法。

---

## 2. 可积函数的基本性质

### 2.1 有界性

#### Theorem 2.1（可积 $\Rightarrow$ 有界）

设 $f\in\mathcal R[a,b]$。则 $f$ 在 $[a,b]$ 上有界。

**证明.** 反设 $f$ 无界。设 $L=\int_a^b f$。取 $\varepsilon=1$，由可积性得 $\delta>0$：

$$
\lVert\dot P\rVert<\delta\ \Longrightarrow\ |S(f,\dot P)-L|<1. \qquad (2.1)
$$

固定一个带标签划分 $\dot P_0$，满足 $\lVert\dot P_0\rVert<\delta$。$f$ 在 $[a,b]$ 上无界，而 $[a,b]$ 被有限个子区间覆盖，故 $f$ 在某个子区间 $I_j=[x_{j-1},x_j]$ 上无界。

现在只改 $I_j$ 的标签，其余标签不动。设其余项之和为 $S_0$，则

$$
S(f,\dot P)=S_0+f(t_j)(x_j-x_{j-1}),\qquad t_j\in I_j.
$$

因 $f$ 在 $I_j$ 上无界，可取 $t_j$ 使 $|f(t_j)|$ 任意大，从而 $|S(f,\dot P)|$ 任意大。但这些 $\dot P$ 仍满足 $\lVert\dot P\rVert=\lVert\dot P_0\rVert<\delta$，与 (2.1) 矛盾。故 $f$ 有界。$\square$

**逆否**：无界 $\Rightarrow$ 不可积。

#### Example 2.2（$\tan x$ 无界）

$$
f(x)=\begin{cases}\tan x,&x\ne\pi/2,\\0,&x=\pi/2,\end{cases}
\qquad x\in\Bigl[0,\frac{\pi}{2}\Bigr].
$$

$f$ 无界，故 $f\notin\mathcal R[0,\pi/2]$。

#### Example 2.3（$1/\sqrt x$ 无界，但“面积有限”）

$$
g(x)=\begin{cases}1/\sqrt x,&x\ne0,\\0,&x=0,\end{cases}
\qquad x\in[0,1].
$$

$g$ 无界，故 $g\notin\mathcal R[0,1]$。

**注意**：反常积分（improper integral）

$$
\int_0^1\frac{dx}{\sqrt x}=\lim_{\epsilon\to0^+}\int_\epsilon^1\frac{dx}{\sqrt x}=2
$$

存在且有限，但这**不是** Riemann 积分。Riemann 积分要求函数在闭区间上有界；反常积分是另一种推广。考试中若问“Riemann 可积”，先检查有界性。

### 2.2 代数运算

#### Theorem 2.4（线性与保序）

设 $f,g\in\mathcal R[a,b]$。则

(a) 对任意 $k\in\mathbb R$，$kf\in\mathcal R[a,b]$，且 $\displaystyle\int_a^b kf=k\int_a^b f$；

(b) $f+g\in\mathcal R[a,b]$，且 $\displaystyle\int_a^b(f+g)=\int_a^b f+\int_a^b g$；

(c) 若 $f(x)\le g(x)$ 对一切 $x\in[a,b]$，则 $\displaystyle\int_a^b f\le\int_a^b g$。

**证明.** 取任意一列带标签划分 $\dot P_n$ 满足 $\lVert\dot P_n\rVert\to0$。由 Riemann 和的线性与单调性：

$$
S(kf,\dot P_n)=kS(f,\dot P_n),\qquad
S(f+g,\dot P_n)=S(f,\dot P_n)+S(g,\dot P_n),\qquad
f\le g\Rightarrow S(f,\dot P_n)\le S(g,\dot P_n).
$$

令 $n\to\infty$，用 $S(f,\dot P_n)\to\int f$、$S(g,\dot P_n)\to\int g$ 以及极限的线性/保序，得 (a)(b)(c) 的积分等式/不等式。再对 $kf$ 和 $f+g$ 用序列准则：**任意**一列 $\lVert\dot P_n\rVert\to0$ 的 Riemann 和都收敛到上述值，故 $kf,f+g\in\mathcal R[a,b]$。$\square$

**注**：这里先假设 $f,g$ 可积，再用序列准则证明 $kf,f+g$ 可积；由于对任意序列都成立，序列准则的“任意性”正好满足。

#### Exercise 2.5（有限支撑 / 有限点改值）

**题目.**

(a) 设 $f:[a,b]\to\mathbb R$ 只在有限个点非零。证明 $f\in\mathcal R[a,b]$ 且 $\displaystyle\int_a^b f=0$。

(b) 设 $f\in\mathcal R[a,b]$，$g:[a,b]\to\mathbb R$。若 $f(x)=g(x)$ 除有限个点外处处成立，则 $g\in\mathcal R[a,b]$ 且 $\displaystyle\int_a^b f=\int_a^b g$。

**解答.**

(a) 设非零点为 $c_1,\ldots,c_m$，$M=\max|f|$。若 $M=0$，$f\equiv0$，显然。否则给定 $\varepsilon>0$，取

$$
\delta=\frac{\varepsilon}{2mM}.
$$

凡 $\lVert\dot P\rVert<\delta$，含某个 $c_j$ 的子区间至多 $2m$ 个，总长度 $<2m\delta$，这些项贡献 $\le M\cdot2m\delta=\varepsilon$；其余项 $f(t_i)=0$。故 $|S(f,\dot P)|<\varepsilon$。所以 $f\in\mathcal R[a,b]$ 且积分为 $0$。

(b) 令 $h=g-f$。则 $h$ 只在有限个点非零，由 (a)，$h\in\mathcal R[a,b]$ 且 $\int h=0$。由 Thm 2.4(b)，$g=f+h\in\mathcal R[a,b]$，且

$$
\int_a^b g=\int_a^b f+\int_a^b h=\int_a^b f.
$$

$\square$

**推论**：改变有限个点的值，不改变可积性与积分值。但注意：它可能改变不定积分在那些点的**导数**（Ex 4.15）。

### 2.3 区间可加性与粘合

#### Theorem 2.6（可积 $\Rightarrow$ 限制可积，且积分可加）

设 $f:[a,b]\to\mathbb R$，$c\in(a,b)$。若 $f\in\mathcal R[a,b]$，则

$$
f|_{[a,c]}\in\mathcal R[a,c],\qquad f|_{[c,b]}\in\mathcal R[c,b],
$$

且

$$
\int_a^b f=\int_a^c f+\int_c^b f. \qquad (2.2)
$$

#### Exercise 2.7（Thm 2.6 的证明大纲）

**题目.** 设 $(\dot P_n)$ 是 $[a,c]$ 上 $\lVert\dot P_n\rVert\to0$ 的带标签划分，$(\dot Q_n)$ 是 $[c,b]$ 上类似的划分。

(i) 若 $S(f,\dot P_{n_k})$ 与 $S(f,\dot Q_{m_k})$ 都收敛，证明

$$
\lim_{k\to\infty}\bigl(S(f,\dot P_{n_k})+S(f,\dot Q_{m_k})\bigr)=\int_a^b f.
$$

(ii) 说明为何存在收敛子列 $S(f,\dot P_{n_k})$ 与 $S(f,\dot Q_{m_k})$。

(iii) 由此证明 $\lim_{n\to\infty}S(f,\dot P_n)$ 存在。

(iv) 同理 $\lim S(f,\dot Q_n)$ 存在，并完成 Thm 2.6。

**解答.**

(i) 把 $\dot P_{n_k}$ 与 $\dot Q_{m_k}$ 在 $c$ 处拼接：$[a,c]$ 的最后一个分点是 $c$，$[c,b]$ 的第一个分点也是 $c$，合起来得到 $[a,b]$ 上的带标签划分 $\dot R_k$。则

$$
\lVert\dot R_k\rVert=\max\{\lVert\dot P_{n_k}\rVert,\lVert\dot Q_{m_k}\rVert\}\to0,
$$

且

$$
S(f,\dot R_k)=S(f,\dot P_{n_k})+S(f,\dot Q_{m_k}).
$$

由 $f\in\mathcal R[a,b]$ 与序列准则，$S(f,\dot R_k)\to\int_a^b f$。

(ii) $f\in\mathcal R[a,b]$ $\Rightarrow$ $f$ 有界（Thm 2.1）。故 $|S(f,\dot P_n)|\le M(c-a)$，$|S(f,\dot Q_n)|\le M(b-c)$，两列都有界。有界实数列有收敛子列（Bolzano–Weierstrass）。

(iii) 设 $S(f,\dot P_n)$ 有两个子列极限 $A_1,A_2$。取 $S(f,\dot Q_n)$ 的一个收敛子列，极限为 $B$。由 (i)，

$$
A_1+B=\int_a^b f=A_2+B,
$$

故 $A_1=A_2$。有界数列若所有收敛子列的极限都相同，则整个数列收敛（否则可取两个子列趋于不同的上下极限，矛盾）。设

$$
\lim_{n\to\infty}S(f,\dot P_n)=A.
$$

不同序列给出的极限相同：若另一列 $\dot P'_n$ 给出 $A'$，与同一收敛子列 $\dot Q_{m_k}$（极限 $B$）拼接得 $A'+B=\int_a^b f=A+B$，故 $A'=A$。

(iv) 同理 $\lim S(f,\dot Q_n)=B$ 存在，且由 (i) 的拼接（取整列）得 $A+B=\int_a^b f$。由序列准则，$f|_{[a,c]}\in\mathcal R[a,c]$、$f|_{[c,b]}\in\mathcal R[c,b]$，且积分分别为 $A,B$。于是 (2.2) 成立。$\square$

**要点**：拼接后的 Riemann 和**恰好**等于两段之和，这是证明的关键；有界性提供收敛子列。

#### Exercise 2.8（限制到任意子区间）

**题目.** 设 $f\in\mathcal R[a,b]$，$c,d\in(a,b)$，$c<d$。证明 $f|_{[c,d]}\in\mathcal R[c,d]$。

**解答.** 由 Thm 2.6，$f|_{[a,d]}\in\mathcal R[a,d]$。再对区间 $[a,d]$ 在 $c$ 处用一次 Thm 2.6，得 $f|_{[c,d]}\in\mathcal R[c,d]$。$\square$

#### Theorem 2.9（粘合可积函数）

设 $a<c<b$，$f\in\mathcal R[a,c]$，$g\in\mathcal R[c,b]$。定义

$$
h_+(x)=\begin{cases}f(x),&x\in[a,c),\\g(x),&x\in[c,b],\end{cases}
\qquad
h_-(x)=\begin{cases}f(x),&x\in[a,c],\\g(x),&x\in(c,b].\end{cases}
$$

则 $h_+,h_-\in\mathcal R[a,b]$。

**证明（补充；课件不要求）.** 只证 $h_+$，$h_-$ 类似。设 $M>0$ 使 $|f|,|g|\le M$。

给定 $\varepsilon>0$。由 $f\in\mathcal R[a,c]$，存在 $\delta_1>0$：$[a,c]$ 上任何范数 $<\delta_1$ 的带标签划分 $\dot P$ 满足

$$
\Bigl|S(f,\dot P)-\int_a^c f\Bigr|<\frac{\varepsilon}{2}.
$$

同理有 $\delta_2>0$ 对应 $g$ 在 $[c,b]$ 上。取 $\delta=\min\{\delta_1,\delta_2,\varepsilon/(4M)\}$。

设 $\dot P$ 是 $[a,b]$ 上范数 $<\delta$ 的带标签划分。若 $c$ 不是分点，把含 $c$ 的区间 $[x_{j-1},x_j]$ 在 $c$ 处切开；若 $c$ 是分点则直接切开。这样得到 $[a,c]$ 与 $[c,b]$ 上的带标签划分 $\dot P_L,\dot P_R$，范数都 $<\delta$。切开一个区间至多改变两个矩形项，每项误差 $\le2M$ 乘该区间长，故

$$
\bigl|S(h_+,\dot P)-S(f,\dot P_L)-S(g,\dot P_R)\bigr|
\le 4M\lVert\dot P\rVert
<4M\delta\le\varepsilon.
$$

于是

$$
\Bigl|S(h_+,\dot P)-\Bigl(\int_a^c f+\int_c^b g\Bigr)\Bigr|
<\varepsilon+\frac{\varepsilon}{2}+\frac{\varepsilon}{2}=2\varepsilon.
$$

$\varepsilon$ 任意，故 $h_+\in\mathcal R[a,b]$ 且积分为 $\displaystyle\int_a^c f+\int_c^b g$。$\square$

#### Exercise 2.10（Thm 2.6 的逆）

**题目.** 用 Thm 2.9 推出 Thm 2.6 的逆命题：若 $f|_{[a,c]}\in\mathcal R[a,c]$ 且 $f|_{[c,b]}\in\mathcal R[c,b]$，则 $f\in\mathcal R[a,b]$，且积分可加。

**解答.** 取 $g=f|_{[c,b]}$，构造 Thm 2.9 中的 $h_+$。此时 $g(c)=f(c)$，故 $h_+$ 与 $f$ 处处相同，直接得 $f\in\mathcal R[a,b]$。

更一般地，若左右两段在 $c$ 的取值不同，$h_+$ 与 $f$ 至多在 $c$ 一点不同，由 Ex 2.5(b)，$f\in\mathcal R[a,b]$ 且积分不变。再由 Thm 2.6（已证）得可加性。$\square$

**合起来**：$f\in\mathcal R[a,b]$ $\iff$ 两个限制都可积；且积分可加。

#### Example 2.11（地板函数可积）

设 $\lfloor x\rfloor$ 为不超过 $x$ 的最大整数。则 $\lfloor x\rfloor$ 在任意闭有界区间 $[a,b]$ 上属于 $\mathcal R[a,b]$。

**理由.** $[a,b]$ 只跨有限多个整数点，$\lfloor x\rfloor$ 在每两个相邻整数之间为常值，是阶梯函数（Def 3.3），由 Thm 3.5 可积。

---

## 3. 可积函数类

本节的目标：证明三大类函数可积——**阶梯函数、连续函数、单调函数**。统一工具是 Squeeze（挤压）定理。

### 3.1 挤压定理

#### Theorem 3.1（Squeeze Theorem）

设 $f:[a,b]\to\mathbb R$。若存在序列 $\alpha_n,\omega_n\in\mathcal R[a,b]$，使得

$$
\alpha_n(x)\le f(x)\le\omega_n(x)\qquad(\forall x\in[a,b],\ \forall n),
$$

且

$$
\lim_{n\to\infty}\int_a^b\alpha_n=\lim_{n\to\infty}\int_a^b\omega_n=:L,
$$

则 $f\in\mathcal R[a,b]$，且

$$
\int_a^b f=L.
$$

**证明.** （回忆：有界数列的 $\liminf$ 与 $\limsup$ 总存在；数列收敛 $\iff$ 二者相等。）取任意一列带标签划分 $\dot P_m$，满足 $\lVert\dot P_m\rVert\to0$。固定 $n$。由 $\alpha_n\le f\le\omega_n$，

$$
S(\alpha_n,\dot P_m)\le S(f,\dot P_m)\le S(\omega_n,\dot P_m).
$$

令 $m\to\infty$。因 $\alpha_n,\omega_n$ 可积，左右两端分别趋于 $\int\alpha_n,\int\omega_n$。对中间项取 $\liminf$ 与 $\limsup$：

$$
\int_a^b\alpha_n
\le\liminf_{m\to\infty}S(f,\dot P_m)
\le\limsup_{m\to\infty}S(f,\dot P_m)
\le\int_a^b\omega_n. \qquad (3.1)
$$

这对一切 $n$ 成立。令 $n\to\infty$，两端都趋于 $L$，故

$$
L\le\liminf_{m\to\infty}S(f,\dot P_m)
\le\limsup_{m\to\infty}S(f,\dot P_m)\le L.
$$

所以 $\lim_{m\to\infty}S(f,\dot P_m)=L$。由于 $(\dot P_m)$ 是任意的，由序列准则，$f\in\mathcal R[a,b]$ 且 $\int f=L$。$\square$

**重要变体（gap 版本，后面会反复用）.** 若只知

$$
\int_a^b(\omega_n-\alpha_n)\longrightarrow0
$$

（而不知道两个积分各自收敛），结论仍然成立：由 (3.1)，

$$
0\le\limsup S(f,\dot P_m)-\liminf S(f,\dot P_m)
\le\int_a^b(\omega_n-\alpha_n)\to0,
$$

故 $\liminf=\limsup$，Riemann 和收敛。**这就是“夹逼”的真正内容**：重要的不是两个积分有极限，而是它们的**差**趋于 $0$。

#### Example 3.2（几乎处处为 $1$ 的函数）

设

$$
f(x)=\begin{cases}0,&x=\dfrac1n\ (n\in\mathbb N),\\1,&\text{否则},\end{cases}
\qquad x\in[0,1].
$$

证明 $f\in\mathcal R[0,1]$ 且 $\displaystyle\int_0^1 f=1$。

**解答.** 令 $\omega\equiv1$，则 $\omega$ 可积且 $\int_0^1\omega=1$。对 $n\in\mathbb N$，定义

$$
\alpha_n(x)=\begin{cases}f(x),&x>\dfrac1n,\\0,&x\le\dfrac1n.\end{cases}
$$

**$\alpha_n$ 为什么可积？** 在 $(1/n,1]$ 上，$\alpha_n=f$，而 $f$ 与常值 $1$ 只差有限个点 $1/k$（$k\le n$，含 $1$）；在 $[0,1/n]$ 上 $\alpha_n=0$。用 Thm 2.9 把“常值 $0$”与“与 $1$ 差有限点的函数”粘起来，再用 Ex 2.5，得 $\alpha_n\in\mathcal R[0,1]$。

显然 $\alpha_n\le f\le\omega$，且

$$
\int_0^1\alpha_n=\int_{1/n}^1 1\,dx=1-\frac1n\longrightarrow1.
$$

（这里用了有限个点的改值不影响积分，Ex 2.5。）

由 Squeeze（或 gap 版本），$f\in\mathcal R[0,1]$ 且 $\int_0^1 f=1$。

**直观**：可数个点上的改值不影响积分；这正是 §5 Lebesgue 准则的雏形。

### 3.2 阶梯函数

#### Definition 3.3（阶梯函数）

称 $\varphi:[a,b]\to\mathbb R$ 为**阶梯函数**（step function），若存在有限个互不重叠的区间 $I_1,\ldots,I_r$（可以是开、闭或半开区间），使得 $\varphi$ 在每个 $I_k$ 上为常值。

**注意**：这些区间要覆盖 $[a,b]$（每点恰属一个 $I_k$，端点归属由定义指定），且只有有限段。

#### Example 3.4（一个阶梯函数）

$$
\varphi(x)=\begin{cases}
0,&3\le x<4,\\
5,&4\le x\le5,\\
-1,&5<x<5.5,\\
-3,&5.5\le x\le7.
\end{cases}
$$

#### Theorem 3.5（阶梯函数可积）

任意阶梯函数 $\varphi:[a,b]\to\mathbb R$ 属于 $\mathcal R[a,b]$。

**证明.** 对段数 $r$ 归纳。$r=1$ 时 $\varphi$ 为常值，由 Ex 1.6 可积。设 $r\ge2$，把 $[a,b]$ 在第一段的右端点 $c$ 处切开：左段除端点外为常值（可积），右段是 $r-1$ 段的阶梯函数（归纳假设可积）。由 Thm 2.9 粘合，$\varphi\in\mathcal R[a,b]$。$\square$

（也可写 $\varphi=\sum_{k=1}^r c_k\mathbf 1_{I_k}$，用 Thm 2.4 的线性。）

#### Example 3.6（阶梯函数的积分）

对 Example 3.4，

$$
\begin{aligned}
\int_3^7\varphi
&=\int_3^4 0\,dx+\int_4^5 5\,dx+\int_5^{5.5}(-1)\,dx+\int_{5.5}^7(-3)\,dx\\
&=0\cdot1+5\cdot1+(-1)\cdot0.5+(-3)\cdot1.5\\
&=5-0.5-4.5=0.
\end{aligned}
$$

### 3.3 连续函数

#### Theorem 3.7（连续 $\Rightarrow$ Riemann 可积）

若 $f:[a,b]\to\mathbb R$ 在 $[a,b]$ 上连续，则 $f\in\mathcal R[a,b]$。

证明用“一致连续 + 阶梯函数夹逼”。先做课件给出的 $[0,1]$ 版本。

#### Exercise 3.8（Thm 3.7 的证明大纲，$[0,1]$）

**题目.** 设 $f:[0,1]\to\mathbb R$ 连续。

(a) 对 $n\in\mathbb N$，证明存在 $m$，使得凡 $x,y\in[0,1]$ 且 $|x-y|\le1/m$，都有 $|f(x)-f(y)|<1/n$。

(b) 把 $[0,1]$ 分成 $m$ 等份，令

$$
p_i=\max_{x\in[(i-1)/m,\,i/m]}f(x),\qquad
q_i=\min_{x\in[(i-1)/m,\,i/m]}f(x).
$$

证明 $p_i-q_i<1/n$。

(c) 定义阶梯函数 $\omega_n,\alpha_n$（前 $m-1$ 段半开、最后一段闭）分别取值 $p_i,q_i$。证明

$$
\int_0^1(\omega_n-\alpha_n)\le\frac1n.
$$

(d) 用 Squeeze 证明 $f\in\mathcal R[0,1]$。

**解答.**

(a) $[0,1]$ 上连续 $\Rightarrow$ 一致连续（Ch3）。对 $\varepsilon=1/n$，存在 $\delta>0$，使 $|x-y|<\delta$ 时 $|f(x)-f(y)|<1/n$。取 $m>1/\delta$，则 $|x-y|\le1/m<\delta$ 即可。

(b) 在同一子区间上，任意 $x,y$ 的距离 $\le1/m$，故 $|f(x)-f(y)|<1/n$。由闭区间上连续函数取到最大最小值（EVT），$p_i=f(x_i^*)$、$q_i=f(y_i^*)$ 对某 $x_i^*,y_i^*$ 成立，故 $p_i-q_i=|f(x_i^*)-f(y_i^*)|<1/n$。

(c) 在每段上 $\omega_n-\alpha_n=p_i-q_i$，段长 $1/m$，故

$$
\int_0^1(\omega_n-\alpha_n)
=\sum_{i=1}^m(p_i-q_i)\frac1m
<\sum_{i=1}^m\frac1n\cdot\frac1m
=\frac1n.
$$

(d) 由构造，$\alpha_n\le f\le\omega_n$，且 $\alpha_n,\omega_n$ 是阶梯函数，故可积。又

$$
0\le\int_0^1(\omega_n-\alpha_n)\le\frac1n\longrightarrow0.
$$

由 Squeeze 的 gap 版本（§3.1），$f\in\mathcal R[0,1]$，且 $\int f$ 等于 $\int\alpha_n,\int\omega_n$ 的公共极限。$\square$

**一般 $[a,b]$**：把 $[0,1]$ 的证明中的 $1/m$ 换成 $(b-a)/m$，$\int_0^1$ 换成 $\int_a^b$，结论与证明完全一样。关键是**一致连续**：连续函数在闭有界区间上一致连续，才能取到与 $x$ 无关的 $m$。

#### Corollary 3.9（连续函数的 Riemann 和极限）

设 $f:[a,b]\to\mathbb R$ 连续，$(\dot P_n)$ 是任意一列带标签划分，$\lVert\dot P_n\rVert\to0$。则

$$
\int_a^b f=\lim_{n\to\infty}S(f,\dot P_n).
$$

**证明.** 由 Thm 3.7，$f\in\mathcal R[a,b]$；再由序列准则（Ex 1.8）即得。$\square$

**用途**：这给了我们**计算**积分的合法途径——只要函数连续，随便取一列细划分算 Riemann 和，极限就是积分。

#### Example 3.10（回顾）

Example 1.10 与 Exercise 1.11 中的 $x^2$、$\sin x$ 都连续，所以可以用 Cor 3.9 合法地取等分、右端点求极限。

#### Example 3.11（$e^x$ 的 Riemann 和）

用 Riemann 和求 $\displaystyle\int_0^1 e^x\,dx$。

**解答.** 取 $n$ 等分，$t_i=i/n$，$\Delta x=1/n$。由 Cor 3.9（$e^x$ 连续），

$$
S_n=\frac1n\sum_{i=1}^n e^{i/n}
=\frac1n\cdot e^{1/n}\frac{e-1}{e^{1/n}-1}
=(e-1)\cdot\frac{e^{1/n}}{n(e^{1/n}-1)}.
$$

令 $t=1/n\to0$。则 $e^t\to1$，且

$$
n(e^{1/n}-1)=\frac{e^t-1}{t}\longrightarrow1.
$$

故 $S_n\to e-1$，即

$$
\int_0^1 e^x\,dx=e-1.
$$

#### Example 3.12（连续但原函数难写）

$f(x)=\sin(x^2+2)$ 在 $[-1,1]$ 上连续，故 $f\in\mathcal R[-1,1]$。原则上可用 Riemann 和逼近：

$$
\int_{-1}^1\sin(x^2+2)\,dx
\approx\sum_{i=1}^{2n}\frac1n\sin\Bigl(\Bigl(-1+\frac{i}{n}\Bigr)^2+2\Bigr)
$$

（$n$ 很大时）。实践中交给计算机做数值积分更合适。

#### Example 3.13（$|f|$ 可积）

设 $f:[a,b]\to\mathbb R$ 连续。则 $h(x)=|f(x)|$ 也连续，故 $h\in\mathcal R[a,b]$。

**注**：更一般地，若 $f\in\mathcal R[a,b]$，则 $|f|\in\mathcal R[a,b]$（可用 §5 的 Lebesgue 准则，或上/下和论证）。课程只要求连续情形。

### 3.4 单调函数

#### Theorem 3.14（单调 $\Rightarrow$ Riemann 可积）

设 $f:[a,b]\to\mathbb R$ 单调。则 $f\in\mathcal R[a,b]$。

证明用“单调函数的上、下阶梯函数只差一个望远镜和”。

#### Exercise 3.17（Thm 3.14 的证明大纲，递增，$[0,1]$）

> **位置说明**：PDF 把本题排在 Ex 3.15–3.16 之后；这里提前，因为它是 Thm 3.14 的证明。

**题目.** 设 $f:[0,1]\to\mathbb R$ 递增。对 $x\in[(i-1)/n,\,i/n)$ 定义

$$
\omega_n(x)=f\Bigl(\frac{i}{n}\Bigr),\qquad
\alpha_n(x)=f\Bigl(\frac{i-1}{n}\Bigr),
$$

并令 $\omega_n(1)=\alpha_n(1)=f(1)$。

(i) 证明 $\displaystyle\int_0^1(\omega_n-\alpha_n)=\frac1n(f(1)-f(0))$。

(ii) 用 (i) 与 Squeeze 证明 $f\in\mathcal R[0,1]$。

**解答.**

(i) 在第 $i$ 段上，$\omega_n-\alpha_n=f(i/n)-f((i-1)/n)$ 为常数，段长 $1/n$，故

$$
\int_0^1(\omega_n-\alpha_n)
=\sum_{i=1}^n\Bigl[f\Bigl(\frac{i}{n}\Bigr)-f\Bigl(\frac{i-1}{n}\Bigr)\Bigr]\frac1n
=\frac1n\bigl(f(1)-f(0)\bigr),
$$

中间是望远镜和。

(ii) 因 $f$ 递增，$\alpha_n\le f\le\omega_n$。$\alpha_n,\omega_n$ 是阶梯函数，故可积。又

$$
\int_0^1(\omega_n-\alpha_n)=\frac{f(1)-f(0)}{n}\longrightarrow0.
$$

由 Squeeze 的 gap 版本，$f\in\mathcal R[0,1]$。$\square$

**一般 $[a,b]$**：段长换成 $(b-a)/n$，得 $\int(\omega_n-\alpha_n)=\frac{b-a}{n}(f(b)-f(a))\to0$。**递减**情形对 $-f$ 用递增结论，再由 Thm 2.4(a) 得 $f$ 可积。

#### Example 3.15（两个递增函数取 max）

设 $f,g:[a,b]\to\mathbb R$ 递增，$h(x)=\max\{f(x),g(x)\}$。则 $h$ 递增：若 $x<y$，则 $f(x)\le f(y)$、$g(x)\le g(y)$，故

$$
h(x)=\max\{f(x),g(x)\}\le\max\{f(y),g(y)\}=h(y).
$$

由 Thm 3.14，$h\in\mathcal R[a,b]$。

#### Example 3.16（running inf）

设 $f(x)=\sin x$，定义

$$
h(x)=\inf\{f(y):0\le y\le x\},\qquad x\in[0,2\pi].
$$

$h$ 递减（$x$ 增大，可取的值集合变大，下确界不增），故由 Thm 3.14，$h\in\mathcal R[0,2\pi]$。

**补充**：直接算得

$$
h(x)=\begin{cases}
0,&0\le x\le\pi,\\
\sin x,&\pi\le x\le\dfrac{3\pi}{2},\\
-1,&\dfrac{3\pi}{2}\le x\le2\pi,
\end{cases}
$$

它其实连续，也可用 Thm 3.7。

### 3.5 判定树：拿到一个函数先看什么

拿到 $f:[a,b]\to\mathbb R$，按下面顺序检查：

1. **有界？** 无界 $\Rightarrow$ 不可积（Thm 2.1）。（除非题目讨论反常积分。）
2. **连续？** 是 $\Rightarrow$ 可积（Thm 3.7）。
3. **单调？** 是 $\Rightarrow$ 可积（Thm 3.14）。
4. **阶梯？** 是 $\Rightarrow$ 可积（Thm 3.5）。
5. **有界且只有有限/可数多个间断点？** 是 $\Rightarrow$ 可积（Thm 5.4，optional）。
6. 都不适用 $\Rightarrow$ 回到定义 / 序列准则 / Squeeze。

**典型反例**：Dirichlet 函数有界、间断点不可数，不可积（Ex 1.14）。

---

## 4. 微积分基本定理（Fundamental Theorem）

目标：把积分与导数联系起来。为此先约定定向积分：若 $f\in\mathcal R[a,b]$ 且 $b<a$，定义

$$
\int_a^b f:=-\int_b^a f.
$$

这样 $\int_a^b f+\int_b^c f=\int_a^c f$ 对任意顺序的 $a,b,c$ 都成立。

### 4.1 第一形式：用原函数算积分

#### Theorem 4.1（FTC 第一形式）

设存在有限集 $E\subset[a,b]$ 与函数 $f,F:[a,b]\to\mathbb R$，满足

(i) $F$ 在 $[a,b]$ 上连续；

(ii) $F'(x)=f(x)$ 对一切 $x\in[a,b]\setminus E$；

(iii) $f\in\mathcal R[a,b]$。

则

$$
\int_a^b f=F(b)-F(a).
$$

这样的 $F$ 称为 $f$ 在 $[a,b]$ 上的**原函数 / 反导数**（antiderivative / primitive）。

**条件 (i)(iii) 都不能去掉**（Ex 4.5(b)(c)）；(ii) 是定理要用的关系。

#### Example 4.2（用求导算积分）

(1) $\displaystyle\int_2^7 x^2\,dx$。取 $F(x)=x^3/3$，$F'=x^2$，$F$ 连续，$f$ 连续故可积，$E=\varnothing$。由 Thm 4.1，

$$
\int_2^7 x^2\,dx=\frac{7^3}{3}-\frac{2^3}{3}=\frac{343-8}{3}=\frac{335}{3}.
$$

(2) $\displaystyle\int_1^9\frac{dx}{1+x^2}$。取 $F(x)=\arctan x$，$F'=1/(1+x^2)$，$F$ 连续，$f$ 连续。故

$$
\int_1^9\frac{dx}{1+x^2}=\arctan9-\arctan1=\arctan9-\frac{\pi}{4}.
$$

**使用检查表**：

1. 找 $F$，使 $F'=f$ 除有限个点外成立；
2. 检查 $F$ 在 $[a,b]$ 上连续；
3. 检查 $f$ 在 $[a,b]$ 上可积（连续、单调、有界且间断点少等）；
4. 写 $F(b)-F(a)$。

#### Exercise 4.3（原函数唯一到常数）

**题目.** 设 $F_1,F_2$ 都是 $f$ 的原函数。证明 $F_1-F_2$ 为常值函数。

**解答.** 设 $F_1,F_2$ 的例外集之并为 $E$（仍有限）。在 $[a,b]\setminus E$ 上，

$$
(F_1-F_2)'=F_1'-F_2'=f-f=0.
$$

把 $[a,b]$ 按 $E$ 的点分成有限个小区间。在每个小区间内部，$F_1-F_2$ 的导数为 $0$，由 MVT（Ch4）知它在该小区间上为常数。再由 $F_1-F_2$ 在分点处连续，各段常数相同，故整体为常数。$\square$

#### Exercise 4.4（Thm 4.1 的证明大纲）

**题目.**

(a) 说明如何化归到 $E=\{a,b\}$。

(b) 对 $\varepsilon>0$，说明存在 $\delta>0$，使凡 $\lVert\dot P\rVert<\delta$ 有 $|S(f,\dot P)-\int_a^b f|<\varepsilon$。

(c) 设 $P$ 是范数 $<\delta$ 的划分，$[x_{i-1},x_i]$ 为其子区间。证明存在 $u_i\in(x_{i-1},x_i)$ 使

$$
F(x_i)-F(x_{i-1})=f(u_i)(x_i-x_{i-1}).
$$

(d) 令 $\dot P=\{([x_{i-1},x_i],u_i)\}$，证明 $F(b)-F(a)=S(f,\dot P)$。

(e) 由此证明 $\int_a^b f=F(b)-F(a)$。

**解答.**

(a) 设 $E=\{c_1<\cdots<c_m\}$。在每个子区间 $[c_j,c_{j+1}]$（$c_0=a$，$c_{m+1}=b$）上，例外点只可能在端点。若在这些子区间上已证公式，则

$$
F(b)-F(a)=\sum_j\bigl(F(c_{j+1})-F(c_j)\bigr)
=\sum_j\int_{c_j}^{c_{j+1}}f
=\int_a^b f,
$$

最后一步用区间可加性（Thm 2.6 的推广）。所以只需处理 $E=\{a,b\}$。

(b) 这正是 $f\in\mathcal R[a,b]$ 的定义（Def 1.5）。

(c) 在 $[x_{i-1},x_i]$ 上，$F$ 连续；在内部 $(x_{i-1},x_i)$ 上，因 $E=\{a,b\}$ 且 $x_{i-1},x_i$ 是内点，$F'=f$ 处处成立。由 MVT，存在 $u_i\in(x_{i-1},x_i)$ 使

$$
F(x_i)-F(x_{i-1})=F'(u_i)(x_i-x_{i-1})=f(u_i)(x_i-x_{i-1}).
$$

(d) 望远镜求和：

$$
S(f,\dot P)=\sum_{i=1}^n f(u_i)(x_i-x_{i-1})
=\sum_{i=1}^n\bigl(F(x_i)-F(x_{i-1})\bigr)
=F(b)-F(a).
$$

(e) 对任意 $\varepsilon>0$，取 (b) 中的 $\delta$。取任意划分 $P$ 满足 $\lVert P\rVert<\delta$，按 (c) 取标签得 $\dot P$，则 $\lVert\dot P\rVert=\lVert P\rVert<\delta$。由 (b) 与 (d)，

$$
\bigl|F(b)-F(a)-\textstyle\int_a^b f\bigr|
=\bigl|S(f,\dot P)-\textstyle\int_a^b f\bigr|
<\varepsilon.
$$

$\varepsilon$ 任意，故等式成立。$\square$

**证明的核心**：MVT 把一个“差”$F(x_i)-F(x_{i-1})$ 换成“$f(u_i)$ 乘区间长”，于是望远镜和恰好是一个 Riemann 和。**可积性**保证这个特殊的 Riemann 和靠近积分。

#### Exercise 4.5（三个条件的必要性）

**题目.**

(a) 若 $E=\varnothing$，说明为何条件 (i) 可去掉。

(b) 举例说明 (i) 不能去掉。可考虑

$$
f(x)=\begin{cases}1,&x\ne1/2,\\0,&x=1/2,\end{cases}
\qquad x\in[0,1].
$$

(c) 举例说明 (iii) 不能去掉。

**解答.**

(a) 若 $E=\varnothing$，则 $F$ 在 $[a,b]$ 上处处可微。可微 $\Rightarrow$ 连续（Ch4），故 (i) 自动成立。

(b) 取上面的 $f$。$f$ 只在一点与常值 $1$ 不同，故 $f\in\mathcal R[0,1]$ 且

$$
\int_0^1 f=1.
$$

定义

$$
F(x)=\begin{cases}x,&0\le x<\dfrac12,\\x+1,&\dfrac12\le x\le1.\end{cases}
$$

则 $F$ 在 $x\ne1/2$ 处可微，且 $F'(x)=1=f(x)$；所以 (ii)(iii) 成立。但 $F$ 在 $1/2$ 处不连续，(i) 不成立。并且

$$
F(1)-F(0)=2-0=2\ne1=\int_0^1 f.
$$

故没有 (i)，FTC 不成立。

(c) 取

$$
F(x)=\begin{cases}x^2\sin\dfrac{1}{x^2},&0<x\le1,\\0,&x=0.\end{cases}
$$

则 $F$ 在 $[0,1]$ 上连续（$|F(x)|\le x^2\to0$），在 $x=0$ 处

$$
F'(0)=\lim_{h\to0}\frac{h^2\sin(1/h^2)}{h}=\lim_{h\to0}h\sin\frac{1}{h^2}=0,
$$

在 $x\ne0$ 处

$$
F'(x)=2x\sin\frac{1}{x^2}-\frac{2}{x}\cos\frac{1}{x^2}.
$$

所以 $F$ 处处可微，(i)(ii) 成立（取 $E=\varnothing$，$f=F'$）。但 $f$ 在 $0$ 附近无界（第二项 $\frac2x\cos\frac1{x^2}$ 随 $x\to0$ 无界），故 $f\notin\mathcal R[0,1]$（Thm 2.1）。(iii) 不成立，FTC 的结论 $\int f=F(1)-F(0)$ 无从谈起。

**结论**：FTC 第一形式不是“随便找个反导数就行”，必须验证三个条件。

### 4.2 第二形式：不定积分是原函数

#### Definition 4.6（不定积分）

设 $f\in\mathcal R[a,b]$。函数

$$
F(z)=\int_a^z f,\qquad z\in[a,b],
$$

称为 $f$ 以 $a$ 为基点的**不定积分**（indefinite integral）。

#### Example 4.7（经典例子）

(1) $\displaystyle\int_a^z x^2\,dx=\frac{z^3}{3}-\frac{a^3}{3}$。

(2) $\displaystyle\int_a^z\sin x\,dx=-\cos z+\cos a$。

（这里被积函数连续，用 FTC 第一形式即可。）

#### Theorem 4.8（不定积分连续）

设 $f\in\mathcal R[a,b]$，$F(z)=\int_a^z f$。则 $F$ 在 $[a,b]$ 上连续。

#### Exercise 4.9（Thm 4.8 的证明大纲）

**题目.**

(a) 证明存在 $M>0$ 使 $|f(x)|\le M$ 对一切 $x\in[a,b]$。

(b) 设 $w<z$，证明

$$
-M(z-w)\le\int_w^z f\le M(z-w).
$$

(c) 证明 $|F(z)-F(w)|\le M|z-w|$。

(d) 证明 $F$ 连续。

**解答.**

(a) $f\in\mathcal R[a,b]$ $\Rightarrow$ $f$ 有界（Thm 2.1），取 $M=\sup_{[a,b]}|f|$（可加 $1$ 使 $M>0$）。

(b) 由 $-M\le f\le M$ 与保序性（Thm 2.4(c)），在 $[w,z]$ 上积分：

$$
-M(z-w)\le\int_w^z f\le M(z-w).
$$

(c) 对 $w<z$，$F(z)-F(w)=\int_w^z f$，故由 (b)，

$$
|F(z)-F(w)|\le M(z-w)=M|z-w|.
$$

$z<w$ 时交换角色，同样成立。

(d) 给定 $\varepsilon>0$，取 $\delta=\varepsilon/M$（$M>0$）。当 $|z-w|<\delta$ 时，

$$
|F(z)-F(w)|\le M|z-w|<\varepsilon.
$$

故 $F$ 连续（事实上是 Lipschitz 连续）。$\square$

#### Theorem 4.10（FTC 第二形式）

设 $f\in\mathcal R[a,b]$，且 $f$ 在点 $c\in[a,b]$ 连续。则不定积分

$$
F(z)=\int_a^z f
$$

在 $c$ 可微，且 $F'(c)=f(c)$。

#### Exercise 4.11（Thm 4.10 的证明大纲）

**题目.** 设 $c\in[a,b)$。用 $\varepsilon$-$\delta$ 证明右导数；再处理左导数。

(a) 说明存在 $\delta>0$，使凡 $|x-c|<\delta$ 有 $|f(x)-f(c)|<\varepsilon$。

(b) 证明对 $0<h<\delta$（且 $c+h\le b$），

$$
h\bigl(f(c)-\varepsilon\bigr)\le F(c+h)-F(c)\le h\bigl(f(c)+\varepsilon\bigr).
$$

(c) 由此证明 $\displaystyle\lim_{h\to0^+}\frac{F(c+h)-F(c)}{h}=f(c)$。

(d) 证明左极限也存在（$c>a$ 时）。

**解答.**

(a) 这是 $f$ 在 $c$ 连续的定义（取 $\varepsilon$ 即可；端点取单侧）。

(b) 对 $0<h<\delta$ 且 $c+h\le b$，

$$
F(c+h)-F(c)=\int_c^{c+h}f.
$$

在 $[c,c+h]$ 上，$f(c)-\varepsilon<f(x)<f(c)+\varepsilon$，积分得

$$
h(f(c)-\varepsilon)\le\int_c^{c+h}f\le h(f(c)+\varepsilon).
$$

(c) 除以 $h>0$：

$$
f(c)-\varepsilon\le\frac{F(c+h)-F(c)}{h}\le f(c)+\varepsilon.
$$

$\varepsilon$ 任意，故右导数为 $f(c)$。

(d) 对 $h<0$（$|h|$ 足够小），

$$
\frac{F(c+h)-F(c)}{h}
=\frac{1}{h}\int_c^{c+h}f
=\frac{1}{|h|}\int_{c-|h|}^c f,
$$

同样被 $f(c)\pm\varepsilon$ 夹住，故左导数也为 $f(c)$。$c=a$ 只需右导数，$c=b$ 只需左导数。$\square$

#### Corollary 4.12（连续 $\Rightarrow$ 不定积分是原函数）

若 $f:[a,b]\to\mathbb R$ 连续，则 $F(z)=\int_a^z f$ 在 $[a,b]$ 上可微（端点处为单侧导数），且

$$
F'(z)=f(z)\qquad(\forall z\in[a,b]).
$$

**证明.** 连续 $\Rightarrow$ 每点连续，对每点用 Thm 4.10。$\square$

**意义**：这回答了“原函数从哪里来”。连续函数的原函数一定存在，就是不定积分。配合 FTC 第一形式，得到

$$
\int_a^b f=F(b)-F(a),\qquad F(z)=\int_a^z f.
$$

#### Example 4.13（变限积分求导）

设

$$
F(z)=\int_0^{z^2}\frac{dx}{1+x^3},\qquad
G(z)=\int_{z^2}^{z}\sqrt{1+x^2}\,dx,\qquad z\in[0,1].
$$

说明 $F,G$ 可微并求导。

**解答.** 被积函数连续。

对 $F$：令 $\Phi(u)=\int_0^u\frac{dx}{1+x^3}$，则 $\Phi'(u)=\frac{1}{1+u^3}$（Cor 4.12）。由链式法则，

$$
F'(z)=\Phi'(z^2)\cdot2z=\frac{2z}{1+z^6}.
$$

对 $G$：令 $\Psi(u)=\int_0^u\sqrt{1+x^2}\,dx$，则 $G(z)=\Psi(z)-\Psi(z^2)$，故

$$
G'(z)=\Psi'(z)-\Psi'(z^2)\cdot2z
=\sqrt{1+z^2}-2z\sqrt{1+z^4}.
$$

（这里 $0\le z\le1$，所以 $z^2\le z$，积分上下限顺序正常；若顺序反过来，用定向积分会多一个负号。）

#### Example 4.14（间断导致不定积分不可微）

设

$$
f(x)=\begin{cases}1,&x\in[0,1],\\2,&x\in(1,2].\end{cases}
$$

(i) 证明不存在可微函数 $F:[0,2]\to\mathbb R$ 使 $F'(x)=f(x)$ 对一切 $x$ 成立。

(ii) 找一个连续函数 $F$，使 $F'(x)=f(x)$ 对 $x\in[0,1)\cup(1,2]$ 成立。

**解答.**

(i) 反设这样的 $F$ 存在。在 $[0,1)$ 上 $F'=1$，故 $F(x)=x+C_1$；在 $(1,2]$ 上 $F'=2$，故 $F(x)=2x+C_2$。$F$ 可微故连续，特别在 $x=1$ 连续，但这只给出 $1+C_1=2+C_2$。看 $x=1$ 的左右导数：

$$
F'_-(1)=1,\qquad F'_+(1)=2,
$$

不相等，故 $F'(1)$ 不存在，矛盾。

（也可用 Darboux 定理：导数有介值性，而 $f$ 只取 $1,2$，不可能成为某个函数的导数。）

(ii) 取不定积分

$$
F(z)=\int_0^z f=\begin{cases}
z,&0\le z\le1,\\
1+2(z-1)=2z-1,&1<z\le2.
\end{cases}
$$

$F$ 连续，在 $z\ne1$ 处 $F'=f$；在 $z=1$ 处不可微（左右导数分别为 $1,2$）。

#### Exercise 4.15（$F'$ 存在但 $F'(c)\ne f(c)$）

**题目.** 举例：$f\in\mathcal R[a,b]$，$f$ 在某 $c$ 不连续，但 $F'(c)$ 存在且 $F'(c)\ne f(c)$。

**解答.** 取 $f:[-1,1]\to\mathbb R$，

$$
f(x)=\begin{cases}0,&x\ne0,\\1,&x=0.\end{cases}
$$

$f$ 只在一点非零，故 $f\in\mathcal R[-1,1]$ 且 $\int_{-1}^z f=0$ 对一切 $z$。于是

$$
F(z)=\int_{-1}^z f=0\qquad(\forall z),
$$

$F'(0)=0\ne1=f(0)$。$\square$

**教训**：FTC 第二形式要求 $f$ 在 $c$ **连续**；仅可积不够。$F$ 总是连续（Thm 4.8），但不一定可微；即使可微，$F'(c)$ 也可能不等于 $f(c)$。

#### Exercise 4.16（积分中值定理）

**题目.** 设 $f:[a,b]\to\mathbb R$ 连续。证明存在 $c\in(a,b)$ 使

$$
f(c)=\frac{1}{b-a}\int_a^b f\,dx.
$$

**证明.** 令 $F(z)=\int_a^z f$。由 Cor 4.12，$F$ 在 $[a,b]$ 上连续、在 $(a,b)$ 上可微，且 $F'=f$。对 $F$ 用 MVT（Ch4）：存在 $c\in(a,b)$ 使

$$
F(b)-F(a)=F'(c)(b-a)=f(c)(b-a).
$$

即 $\displaystyle\int_a^b f=f(c)(b-a)$。$\square$

**另一证明**：$f$ 连续，取最小值 $m$ 与最大值 $M$。则 $m(b-a)\le\int_a^b f\le M(b-a)$，故平均值 $\frac{1}{b-a}\int_a^b f\in[m,M]$；由介值定理，存在 $c$ 取到该值。

---

## 5. Lebesgue 可积性准则（Optional）

前面证明了连续函数可积。若 $f$ 只在一点不连续呢？不一定：$1/x$ 在 $0$ 无界，不可积（Ex 2.3）。若再加上**有界**呢？Lebesgue 准则给出完整答案：**有界函数可积 $\iff$ 间断点集是零测集**。

### 5.1 零测集

#### Definition 5.1（零测集 / null set）

称 $Z\subset\mathbb R$ 为**零测集**，若对每个 $\varepsilon>0$，存在可数个开区间 $\{(a_k,b_k)\}_{k=1}^\infty$，使得

(a) $\displaystyle Z\subset\bigcup_{k=1}^\infty(a_k,b_k)$；

(b) $\displaystyle\sum_{k=1}^\infty(b_k-a_k)<\varepsilon$。

**直观**：零测集是“总长度可以任意小”的集合。注意允许用**可数**多个区间，这比“有限个区间”强得多。

#### Example 5.2（有限集是零测集）

设 $Z=\{x_1,\ldots,x_N\}$，$\varepsilon>0$。对每个 $i$，取

$$
\Bigl(x_i-\frac{\varepsilon}{2(N+1)},\ x_i+\frac{\varepsilon}{2(N+1)}\Bigr).
$$

这些区间覆盖 $Z$，总长度

$$
N\cdot\frac{\varepsilon}{N+1}<\varepsilon.
$$

故 $Z$ 为零测集。

#### Exercise 5.3（可数集是零测集）

**题目.** 证明任意可数集是零测集。

**解答.** 设 $Z=\{x_1,x_2,\ldots\}$（有限时补空点即可）。对 $\varepsilon>0$，取

$$
\Bigl(x_k-\frac{\varepsilon}{2^{k+1}},\ x_k+\frac{\varepsilon}{2^{k+1}}\Bigr).
$$

覆盖 $Z$，总长度

$$
\sum_{k=1}^\infty\frac{\varepsilon}{2^k}=\frac{\varepsilon}{2}<\varepsilon.
$$

故 $Z$ 为零测集。$\square$

**推论**：$\mathbb Q\cap[a,b]$ 是可数集，故零测；但它在 $[a,b]$ 中稠密。**稠密不等于长度大**——这是 Lebesgue 测度与“个数”直觉的区别。

### 5.2 Lebesgue 可积性准则

#### Theorem 5.4（Lebesgue 准则）

设 $f:[a,b]\to\mathbb R$ 有界。则

$$
f\in\mathcal R[a,b]
\iff
\text{存在零测集 }Z\subset[a,b],\ \text{使 }f\text{ 在 }[a,b]\setminus Z\text{ 的每一点连续}.
$$

课件不证明。下面给出**证明思路**（不要求掌握细节，但值得看一遍，因为它解释了“为什么是零测集”）。

记划分 $P=\{I_i\}$ 上的上和、下和为

$$
U(f,P)=\sum_i M_i\Delta x_i,\qquad L(f,P)=\sum_i m_i\Delta x_i,
\qquad M_i=\sup_{I_i}f,\quad m_i=\inf_{I_i}f.
$$

**证明思路.** 对 $x\in[a,b]$，定义 $f$ 在 $x$ 的振幅（oscillation）

$$
\operatorname{osc}(f,x)=\inf_{\delta>0}\ \sup\bigl\{|f(y)-f(z)|:\ y,z\in(x-\delta,x+\delta)\cap[a,b]\bigr\}.
$$

则 $f$ 在 $x$ 连续 $\iff$ $\operatorname{osc}(f,x)=0$。令

$$
D=\{x:\operatorname{osc}(f,x)>0\}=\bigcup_{n=1}^\infty D_n,
\qquad
D_n=\Bigl\{x:\operatorname{osc}(f,x)\ge\frac1n\Bigr\}.
$$

$D$ 正是不连续点集。关键事实：**对每个 $n$，$D_n$ 是闭集**（振幅上半连续）；且闭集是零测集 $\iff$ 它可被总长度任意小的**有限**个区间覆盖（紧性）。

- **($\Rightarrow$)** 设 $f$ 可积。给定 $\varepsilon>0$，用可积性的上/下和等价刻画，取划分 $P$ 使 $U(f,P)-L(f,P)<\varepsilon/n$。若 $x\in D_n$ 落在某子区间 $I_i$ 的内部，则 $M_i-m_i\ge1/n$。于是这些子区间的总长度

$$
\sum_{I_i:\,M_i-m_i\ge1/n}\Delta x_i
\le\frac{U-L}{1/n}<\varepsilon.
$$

再加上有限个分点（用长度任意小的区间覆盖），得 $D_n$ 零测。故 $D=\cup_nD_n$ 零测（可数个零测集之并仍零测：第 $k$ 个集用总长 $\varepsilon/2^k$ 的区间覆盖）。

- **($\Leftarrow$)** 设 $D$ 零测，则每个 $D_n$ 零测。给定 $\varepsilon>0$，取 $n$ 大，用有限个开区间覆盖 $D_n$，总长度 $<\varepsilon/(4M)$（$M=\sup|f|$；若 $M=0$ 则 $f\equiv0$，结论显然，下设 $M>0$）。在剩下的紧集上，$f$ 连续（更准确：$\operatorname{osc}<1/n$），故可找到足够细的划分，使落在剩余部分内的子区间上 $M_i-m_i<1/n$。把这些区间与覆盖区间一起细化，得

$$
U(f,P)-L(f,P)\le 2M\cdot\frac{\varepsilon}{4M}+\frac1n\cdot(b-a)<\varepsilon.
$$

故 $f$ 可积。$\square$

**记忆**：**有界 + 间断点“很少”（零测）$\iff$ 可积**。

#### Example 5.5（$\sin(1/x)$）

$$
f(x)=\begin{cases}\sin\dfrac1x,&x\ne0,\\0,&x=0,\end{cases}
\qquad x\in[0,1].
$$

$f$ 有界（$|f|\le1$），且只在 $x=0$ 不连续。$\{0\}$ 是零测集，故 $f\in\mathcal R[0,1]$。

**对比**：$\frac1x\sin\frac1x$ 在 $0$ 附近无界，不可积；有界性不可少。

#### Example 5.6（可数个间断点）

设 $f:[a,b]\to\mathbb R$ 有界，且除可数个点外连续。则可数个间断点构成零测集（Ex 5.3），故 $f\in\mathcal R[a,b]$。

#### Example 5.7（Thomae 型函数）

$$
f(x)=\begin{cases}\dfrac1{2^n},&x=\dfrac{p}{2^n}\ \text{（某 }n\ge0,\ \text{某奇整数 }p\ge0\text{）},\\0,&\text{否则},\end{cases}
\qquad x\in[0,1].
$$

则 $f\in\mathcal R[0,1]$。

**证明思路.** $f$ 有界（$0\le f\le1$）。间断点恰为二进有理点 $p/2^n$，这是可数集，故零测。

- 在非二进有理点 $x$ 处，$f(x)=0$。给定 $\varepsilon>0$，取 $N$ 使 $2^{-N}<\varepsilon$。满足 $n\le N$ 的二进有理点在 $[0,1]$ 中只有有限个；取 $x$ 的一个邻域避开这些点，则邻域内 $f<\varepsilon$。故 $f$ 在 $x$ 连续。
- 在二进有理点 $x=p/2^n$ 处，$f(x)=2^{-n}>0$，但任意邻域内有分母更大的二进有理点，其函数值 $\to0$，故 $f$ 不连续。

所以间断点集可数、零测，由 Thm 5.4，$f\in\mathcal R[0,1]$。积分值为 $0$（与 Ex 1.12 同理：给定 $\varepsilon$，只有有限个点使 $f\ge\varepsilon/2$）。$\square$

---

## 附录 A：证明模板速查

### A.1 证明 $f\in\mathcal R[a,b]$

| 场景 | 方法 | 代表 |
|---|---|---|
| 只在有限个点异常 | 直接 $\varepsilon$-$\delta$，坏项用总长度控制 | Ex 1.7, 1.12, 2.5 |
| 能显式求和 | 序列准则 + 等分划分 + 求和公式 | Ex 1.10, 1.11, 3.11 |
| 连续 / 单调 / 阶梯 | 构造阶梯函数 $\alpha_n\le f\le\omega_n$，使 $\int(\omega_n-\alpha_n)\to0$ | §3 |
| 有界 + 间断点零测 | Lebesgue 准则 | §5 |

### A.2 证明 $f\notin\mathcal R[a,b]$

1. **无界**：Thm 2.1（Ex 2.2, 2.3）。
2. **两列细划分的 Riemann 和极限不同**：Ex 1.8(2)（Dirichlet，Ex 1.14）。
3. **间断点集不是零测集**（有界时）：Lebesgue 准则的逆否。

### A.3 计算 $\int_a^b f$

1. **FTC 第一形式**：找 $F$，验证三条件，算 $F(b)-F(a)$（最常用）。
2. **FTC 第二形式 / 变限积分**：$F(z)=\int_a^z f$，求导或解方程。
3. **Riemann 和 + 序列准则**：适合理论题或 $F$ 难写时（Ex 3.11）。
4. **区间可加 + 对称性**：分段函数、偶/奇函数。

### A.4 证明与不定积分相关的结论

- 连续性：Thm 4.8（Lipschitz）。
- 可微性：Thm 4.10（需要 $f$ 在该点连续）。
- 变限求导：链式法则 + Cor 4.12。
- 积分中值：对 $F(z)=\int_a^z f$ 用 MVT。

---

## 附录 B：常用求和与极限

$$
\sum_{i=1}^n i=\frac{n(n+1)}2,\qquad
\sum_{i=1}^n i^2=\frac{n(n+1)(2n+1)}6,\qquad
\sum_{i=1}^n i^3=\Bigl(\frac{n(n+1)}2\Bigr)^2.
$$

$$
\sum_{i=0}^{n-1}r^i=\frac{1-r^n}{1-r}\ (r\ne1),\qquad
\sum_{i=1}^n r^i=\frac{r(1-r^n)}{1-r}.
$$

$$
\sum_{k=1}^n\sin(k\theta)=\frac{\sin\frac{n\theta}{2}\sin\frac{(n+1)\theta}{2}}{\sin\frac{\theta}{2}},\qquad
\sum_{k=1}^n\cos(k\theta)=\frac{\sin\frac{(2n+1)\theta}{2}-\sin\frac{\theta}{2}}{2\sin\frac{\theta}{2}}.
$$

常用极限：

$$
\lim_{n\to\infty}\frac{n(n+1)(2n+1)}{6n^3}=\frac13,\qquad
\lim_{n\to\infty}n(e^{1/n}-1)=1,\qquad
\lim_{n\to\infty}\frac{\sin(\pi/(2n))}{\pi/(2n)}=1.
$$

---

## 附录 C：易错点清单

1. **网距 $\lVert P\rVert\to0$ 不等于“区间数 $\to\infty$”**。定义要求的是**最长段长**趋于 $0$；区间数会随之增多，但“多”本身不是条件。
2. **可积不要求连续**。单调函数可以有跳跃，仍可积（Thm 3.14）；Dirichlet 函数有界但不可积（间断点太多）。
3. **无界 $\Rightarrow$ 不可积**（Riemann 意义）。$\int_0^1 x^{-1/2}dx$ 是反常积分，不是 Riemann 积分。
4. **有限点改值不改变积分**，但可能改变不定积分在该点的导数（Ex 4.15）。
5. **FTC 第一形式中，$F$ 连续与 $f$ 可积都不能去掉**（Ex 4.5b/c）；$F'=f$ 除有限点外成立是定理的前提关系，不是可选项。
6. **FTC 第二形式要求 $f$ 在 $c$ 连续**；仅可积时 $F'(c)$ 可能不存在或 $\ne f(c)$。
7. **Squeeze 中“两个积分之差 $\to0$”不自动推出两个积分各自收敛**；要用 $\liminf/\limsup$ 或 gap 版本（§3.1）。
8. **不要滥用 $\int|f|\le\int|g|$ 之类**：本章只证了 $f\le g\Rightarrow\int f\le\int g$；$|f|$ 的可积性在连续情形由 Thm 3.7 得到，一般情形需要额外论证。
9. **Dirichlet 不可积的证明**要构造两列**不同标签**的细划分，不能只说“有理数稠密”。
10. **零测集**允许可数覆盖；不要与“有限集”“空集”混淆。$\mathbb Q\cap[0,1]$ 零测但稠密。

---

## 附录 D：自测题（附提示）

**D1.** 用定义 / 序列准则（不用 FTC）证明 $\displaystyle\int_0^1 x\,dx=\frac12$。

> 提示：$n$ 等分，右端点标签，$S_n=\frac1{n^2}\sum_{i=1}^n i=\frac{n+1}{2n}\to\frac12$；$x$ 连续，故可积（Thm 3.7），用 Cor 3.9。

**D2.** $f(x)=1/\sqrt x$（$x>0$），$f(0)=0$。$f\in\mathcal R[0,1]$ 吗？

> 提示：不。$f$ 无界，Thm 2.1。虽然反常积分 $=2$。

**D3.** 若 $f\in\mathcal R[a,b]$，$f\ge0$，$\int_a^b f=0$，是否 $f\equiv0$？

> 提示：不。$f$ 可在有限个点取正值（Ex 1.7），积分仍为 $0$。若 $f$ **连续**且 $\ge0$，则 $f\equiv0$。

**D4.** 判断：若 $f$ 在 $[a,b]$ 上除可数点外连续且有界，则 $f\in\mathcal R[a,b]$。

> 提示：对。可数集零测（Ex 5.3），Lebesgue 准则（Thm 5.4）。

**D5.** 判断：若 $f\in\mathcal R[a,b]$，则 $F(z)=\int_a^z f$ 在 $[a,b]$ 上可微。

> 提示：错。$F$ 连续（Thm 4.8），但在 $f$ 的间断点可能不可微（Ex 4.14）。$f$ 连续时才保证 $F'=f$（Thm 4.10）。

**D6.** 设 $f$ 连续，$\int_a^b f=0$。是否一定存在 $c\in(a,b)$ 使 $f(c)=0$？

> 提示：是。积分中值定理（Ex 4.16）：$f(c)(b-a)=0$。若 $f>0$ 处处，则积分 $>0$。

**D7.** 举例：$F'=f$ 除一点外成立、$f$ 可积，但 $F$ 在该点不连续，且 $\displaystyle\int_a^b f\ne F(b)-F(a)$。

> 提示：Ex 4.5(b)：$f=1$（除 $1/2$ 外），$F$ 在 $1/2$ 跳跃；$F(1)-F(0)=2\ne1=\int_0^1 f$。

**D8.** 构造一个在 $[0,1]$ 上 Riemann 可积、但在一个稠密集合上不连续的函数。

> 提示：Thomae 型函数（Ex 5.7）：$f(x)=1/2^n$ 当 $x=p/2^n$（$p$ 为奇数），否则 $f(x)=0$。它在每个二进有理点不连续（二进有理点在 $[0,1]$ 中稠密），在其余点连续；间断点集可数、零测，故可积。

---

## 附录 E：与教材的对应

- **Bartle–Sherbert, 4th ed., Chapter 7**：§7.1 用 Riemann 和定义积分（与本章 §1 一致）；§7.2 基本性质与可积函数类；§7.3 微积分基本定理；§7.4 用上/下和（Darboux）重述积分，可补本章未展开的等价刻画。Lebesgue 准则不在第 7 章，属于本章 §5 的延伸阅读。
- **Ross, 2nd ed., Chapter 6（§32–34）**：Riemann 积分、性质、FTC。Ross 从有界函数与上/下和出发，可与本章的“Riemann 和 + 网距”对照阅读。
- 两本书对“可积性”的等价刻画（上/下和、Darboux 准则）与本章的 $\varepsilon$-$\delta$ 定义是同一件事的不同语言；考试以本章定义为准。

---

## 附录 F：本章定理依赖关系

1. **定义链**：Def 1.5（可积）$\Longrightarrow$ Ex 1.8（序列准则）$\Longrightarrow$ Thm 2.1（有界）、Thm 2.4（线性/保序）。
2. **分段**：Thm 2.6（区间可加）$\Longleftrightarrow$ Thm 2.9（粘合）。
3. **可积函数类**：Thm 3.1（Squeeze）$+$ Thm 3.5（阶梯）$\Longrightarrow$ Thm 3.7（连续）、Thm 3.14（单调）。
4. **FTC**：Ch4 的 MVT $\Longrightarrow$ Thm 4.1（第一形式）$\Longrightarrow$ Thm 4.8 / 4.10（不定积分）$\Longrightarrow$ Cor 4.12（连续函数的原函数）。
5. **精确刻画**：Thm 5.4（Lebesgue 准则）把 §3 的“充分条件”升级为“充要条件”。

**最后提醒**：本章的证明题，十有八九落在三个动作上——**分割区间、控制坏点、夹逼**。把这三种动作练熟，比背定理更重要。
