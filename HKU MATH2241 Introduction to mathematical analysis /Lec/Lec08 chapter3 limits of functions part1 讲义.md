# Lec08 — Chapter 3 Limits of Functions (Part 1)

- **源 (slides)**: `Lec/Lec08 chapter3 limits of functions part1 slides.pdf` (手写, 31 页) — 本讲义按 slides 顺序复查
- **源 (typed)**: `Lec/Lec08 chapter3 limits of functions part1.pdf` (typed notes, 7 页; 同课同节, 公式更清晰, 作校对)
- **范围**: 聚点, 函数极限, 序列准则, 发散准则, 有界性, 四则与夹逼, 单侧 / 无穷极限 / 趋向无穷
- **注**: Test1 **不考** Ch3; 考后阅读

---

## 1. Cluster points (聚点)

### Definition 1.1 — Cluster point / 聚点

设 $A\subseteq\mathbb{R}$. 称 $c\in\mathbb{R}$ 是 $A$ 的**聚点** (cluster point), 若对每个 $\delta>0$, 存在 $x\in A$ 使 $x\neq c$ 且 $|x-c|<\delta$.

### Remark — 等价刻画 (slides)

以下等价:

1. $c$ 是 $A$ 的聚点
2. 对每个 $\delta>0$, 存在 $x\in A$ 使 $0<|x-c|<\delta$
3. 对每个 $\delta>0$, $(c-\delta,c+\delta)\cap(A\setminus\{c\})\neq\emptyset$

### Examples (slides)

**(1)** $A=[1,3]$. 聚点集 $=A$.

**证明思路**: 若 $c\in A$, 任意 $\delta>0$ 时空心邻域与 $A$ 仍相交 (端点取内侧半邻域). 若 $c\notin A$, 取 $\delta$ 为到闭区间的距离 (如 $c<1$ 取 $\delta=1-c$), 则 $(c-\delta,c+\delta)\cap A=\emptyset$.

**(2)** $A=\{3,3.1,6,7\}$. 聚点集 $=\emptyset$.

**证明思路**: 对任意候选 $c$, 取 $\delta$ 小于 $c$ 到 $A$ 中异于 $c$ 的点的最短距离 (有限集上为正), 则空心邻域不交 $A$.

**(3)** $A=\{1/n:n\in\mathbb{N}\}$. 聚点集 $=\{0\}$.

**证明思路**:

- $0$ 是聚点: 对 $\delta>0$, 由 Archimedean 存在 $n$ 使 $1/n<\delta$, 故 $1/n\in(A\setminus\{0\})\cap(-\delta,\delta)$.
- 其他点不是: 若 $c\neq 0$ 且 $c\notin A$, 可取 $\delta$ 避开 $0$ 与有限个近旁点; 若 $c=1/n_0\in A$, 取 $\delta$ 小于到其余点与 $0$ 的距离, 使空心邻域内无 $A$ 中其他点.

#### Exercise (slides / typed Ex 1.4)

题意: $A\subset\mathbb{R}$ 有限 $\Rightarrow$ 聚点集为空.

**解答**: 同例 (2): 任意 $c$, 令 $\delta=\inf\{|c-a|:a\in A,\,a\neq c\}$ (有限非空则 $>0$; 若 $A=\{c\}$ 则取任意 $\delta>0$ 已使空心邻域不交 $A$). 故无聚点.

### Theorem 1.5 — Sequential criterion for cluster points / 聚点的序列刻画

**假设**: $A\subseteq\mathbb{R}$, $c\in\mathbb{R}$.

**结论**: $c$ 是 $A$ 的聚点 $\Leftrightarrow$ 存在序列 $(a_n)$ 满足 $a_n\in A$, $a_n\neq c$ 对一切 $n$, 且 $a_n\to c$.

**证明**

- ($\Rightarrow$) 对每个 $n$, 由聚点定义取 $a_n\in A$ 使 $0<|a_n-c|<1/n$. 夹逼得 $|a_n-c|\to 0$, 故 $a_n\to c$.
- ($\Leftarrow$) 任意 $\delta>0$, 由收敛存在 $N$ 使 $n>N\Rightarrow |a_n-c|<\delta$; 取 $a_{N+1}\neq c$ 即得空心邻域交 $A$ 非空.

---

## 2. Limit of a function (函数极限)

### Definition 1.6

设 $A\subseteq\mathbb{R}$, $c$ 是 $A$ 的聚点, $f:A\to\mathbb{R}$. 称 $\lim_{x\to c}f(x)=L$, 若
$$
\forall\varepsilon>0,\ \exists\delta>0,\quad
\bigl(x\in A,\ 0<|x-c|<\delta\bigr)\implies |f(x)-L|<\varepsilon.
$$

**定义, 无需证明.** $c$ **不必**属于 $A$; 只要求它是聚点.

#### Exercise (slides 画图; typed Ex 1.7)

题意: 画 $y=x^2$, 取 $c=1$, 在 $x$ 轴标 $(c-\delta,c+\delta)$, 在 $y$ 轴标 $(L-\varepsilon,L+\varepsilon)$, 理解 $\varepsilon$-$\delta$ 含义.

**要点**: $L$ 应取 $f(1)=1$ (若讨论 $\lim_{x\to 1}x^2$). $\delta$ 须保证: 只要 $x$ 落入空心 $\delta$-邻域, $f(x)$ 就落入 $\varepsilon$-邻域. 图上是「竖条限制横条」.

### Examples (slides)

**(常值)** $f(x)=b$. 则 $\lim_{x\to c}b=b$. 任取 $\delta>0$ (如 $\delta=1$): $|f(x)-b|=0<\varepsilon$.

**(改一点不改极限)** $f(x)=1$ ($x\neq 0$), $f(0)=0$. 则 $\lim_{x\to 0}f=1$. 任取 $\delta>0$: 当 $0<|x|<\delta$ 有 $|f(x)-1|=0<\varepsilon$.

**(有理/无理)** $f(x)=x$ (有理), $f(x)=0$ (无理). 则 $\lim_{x\to 0}f=0$.

**证明**: 取 $\delta=\varepsilon$. 若 $0<|x|<\delta$, 则有理时 $|f(x)|=|x|<\varepsilon$, 无理时 $|f(x)|=0<\varepsilon$.

#### Exercise (typed Ex 1.10; slides 有同类 $\varepsilon$-$\delta$ 计算)

题意: 用 $\varepsilon$-$\delta$ 求 $\lim_{x\to 1}\sqrt[3]{x}$.

**解答**: 猜 $L=1$. 需 $|\sqrt[3]{x}-1|<\varepsilon$. 因式分解
$$
|x-1|=|\sqrt[3]{x}-1|\,|\sqrt[3]{x}^2+\sqrt[3]{x}+1|.
$$
先限制 $|x-1|<1$ 使 $x\in(0,2)$, 则 $\sqrt[3]{x}\in(0,\sqrt[3]{2}]$, 分母因子有正下界 (例如 $\ge 1$), 从而可取
$$
\delta=\min\Bigl\{1,\ \varepsilon\cdot m\Bigr\}
$$
($m$ 为该下界). 细节依课堂上取的具体下界书写即可.

#### Exercise (typed Ex 1.11)

题意: 同上有理/无理 $f$, 求 $\lim_{x\to 0}f$ (若存在).

**解答**: 即上例, 极限为 $0$.

---

## 3. Sequential criterion (序列准则)

### Theorem 2.1 — Sequential criterion for functional limits

**假设**: $f:A\to\mathbb{R}$, $c$ 为 $A$ 的聚点.

**结论**: 以下等价:

1. $\lim_{x\to c}f(x)=L$
2. 对任意序列 $(x_n)$ 满足 $x_n\in A\setminus\{c\}$, $x_n\to c$, 都有 $f(x_n)\to L$

**证明**

- (1)$\Rightarrow$(2): 给定 $\varepsilon$, 由极限得 $\delta$; 由 $x_n\to c$ 得 $N$ 使 $n>N\Rightarrow 0<|x_n-c|<\delta$, 故 $|f(x_n)-L|<\varepsilon$.
- (2)$\Rightarrow$(1): 反证. 若 (1) 假, 则 $\exists\varepsilon>0$ 使对每个 $n$ 存在 $x_n\in A$ 满足 $0<|x_n-c|<1/n$ 且 $|f(x_n)-L|\ge\varepsilon$. 则 $x_n\to c$ 但 $f(x_n)\not\to L$, 与 (2) 矛盾.

### Theorem 2.2 — Uniqueness of limits / 极限唯一性

**假设**: $c$ 是 $A$ 的聚点, $f:A\to\mathbb{R}$.

**结论**: $f$ 在 $c$ 至多有一个极限.

**证明**: 若 $L,L'$ 皆为极限, 取 $x_n\to c$, $x_n\neq c$ (聚点 $\Rightarrow$ 存在), 则 $f(x_n)\to L$ 且 $\to L'$, 由数列极限唯一得 $L=L'$.

---

## 4. Divergence criterion (发散准则)

### Theorem 2.3 — Divergence via two sequences

**假设**: $c$ 是 $A$ 的聚点, $f:A\to\mathbb{R}$.

**结论**: 若存在 $(x_n),(y_n)$ 在 $A\setminus\{c\}$ 中都 $\to c$, 且 $\lim f(x_n)$ 与 $\lim f(y_n)$ 都存在但不相等, 则 $\lim_{x\to c}f$ **不存在**.

**证明思路**: 若极限为某 $L$, 则由 Thm 2.1 两列函数值都应 $\to L$, 矛盾.

### Examples (slides)

**(符号函数)** $f(x)=1$ ($x\ge 0$), $f(x)=-1$ ($x<0$). 取 $x_n=1/n$, $y_n=-1/n$: $f(x_n)\to 1$, $f(y_n)\to -1$.

**(振荡)** $f(x)=\sin(1/x)$ ($x\neq 0$). 取
$$
x_n=\frac{1}{n\pi},\qquad
y_n=\frac{1}{2n\pi+\pi/2}.
$$
则 $x_n,y_n\to 0$, 且 $\sin(1/x_n)=\sin(n\pi)=0$, $\sin(1/y_n)=\sin(2n\pi+\pi/2)=1$.

#### Exercise (typed Ex 2.5; 与 slides 符号函数例同类)

题意: $f(x)=1$ ($x\ge 0$), $f(x)=-1$ ($x<0$), 证 $\lim_{x\to 0}f$ 不存在.

**解答**: 同上两序列论证.

---

## 5. Boundedness near the limit (极限邻域有界)

### Theorem 3.1 — Boundedness of a limit

**假设**: $\lim_{x\to c}f$ 存在.

**结论**: 存在 $\delta>0$ 使 $f$ 在 $A\cap(c-\delta,c+\delta)$ 上有界. (更精确: 在空心邻域 $0<|x-c|<\delta$ 上有界; 若还需含 $c$ 且 $c\in A$, 把 $|f(c)|$ 并入上界即可.)

**证明**: 设极限为 $L$, 取 $\varepsilon=1$ 得 $\delta$, 则 $|f(x)-L|<1\Rightarrow |f(x)|<|L|+1$.

### Examples (slides)

1. $f(x)=x^2$: 在 $c$ 的邻域上显然局部有界 (与极限存在一致).
2. $f(x)=1/x$ ($x\neq 0$): 对任意 $\delta>0$, 在 $(-\delta,\delta)\setminus\{0\}$ 无界 $\Rightarrow$ $\lim_{x\to 0}f$ 不存在 (Thm 3.1 的逆否).
3. **尖刺**: $f(1/n)=n$ ($n\in\mathbb{N}$), 其余点 $f=0$ ($x\neq 0$). 任意 $\delta$-邻域含无穷多尖刺, 无界 $\Rightarrow$ $\lim_{x\to 0}f$ 不存在.

#### Exercise (typed Ex 3.3)

题意: Thm 3.1 的逆命题是否成立?

**解答**: **否**. 局部有界不必有极限. 反例: 符号函数 (或 $\sin(1/x)$) 在 $0$ 的任意空心邻域上有界 (如 $|f|\le 1$), 但极限不存在.

---

## 6. Arithmetic of limits (极限四则)

### Definition 4.1 — Pointwise operations

对 $f,g:A\to\mathbb{R}$: 和, 差, 积, 常数倍; 若 $g(x)\neq 0$ 对一切 $x\in A$, 定义商 $f/g$.

### Theorem 4.2

**假设**: $\lim_{x\to c}f=L$, $\lim_{x\to c}g=M$.

**结论**:

1. $\lim(f+g)=L+M$
2. $\lim(f-g)=L-M$
3. $\lim(fg)=LM$
4. $\lim(bf)=bL$
5. 若 $g\neq 0$ 于 $A$ 且 $M\neq 0$, 则 $\lim(f/g)=L/M$

**证明**: 取 $x_n\to c$, $x_n\neq c$; 用数列四则 + Thm 2.1.

### Example (slides / typed 4.3)

求 $\displaystyle\lim_{x\to c}\frac{4x^2-1}{2x-1}$ (对一切使式子有意义的 $c$; 注意 $c=1/2$ 时分母零).

**思路**:

- 若 $c\neq 1/2$: 分子分母在 $c$ 连续 (多项式), 由四则得商的极限 $=\dfrac{4c^2-1}{2c-1}$.
- 若讨论 $c=1/2$: 原式在 $x=1/2$ 无定义, 但可约分: 对 $x\neq 1/2$,
  $$
  \frac{4x^2-1}{2x-1}=\frac{(2x-1)(2x+1)}{2x-1}=2x+1,
  $$
  故极限为 $2\cdot\frac12+1=2$. (定义域挖去一点不改极限.)

### Theorem 4.6 — Squeeze theorem / 夹逼定理 (函数版)

**假设**: $f\le g\le h$ 于 $A\setminus\{c\}$, 且 $\lim_{x\to c}f=\lim_{x\to c}h=L$.

**结论**: $\lim_{x\to c}g=L$.

**证明**: 任意 $x_n\to c$, $x_n\neq c$, 则 $f(x_n)\le g(x_n)\le h(x_n)$; 数列夹逼 + Thm 2.1.

#### Exercise (slides (a); typed 4.6(1))

求 $\lim_{x\to 0}x^2\bigl(1+\sin(x^2+1)\bigr)$.

**解答**: $-1\le\sin(\cdot)\le 1\Rightarrow 0\le x^2(1+\sin(\cdot))\le 2x^2$. 又 $\lim x^2=\lim 2x^2=0$, 夹逼得极限 $0$.

(注: slides 写法含 $\sin(x^2+1)$; 与 $\sin(1/x^2)$ 同类, 关键是有界震荡乘 $x^2\to 0$.)

#### Exercise (slides (d); typed 4.6(2))

已知: $x>0$ 时 $x-\dfrac{1}{6}x^3\le\sin x\le x$; $x<0$ 时不等式反向. 求 $\lim_{x\to 0}\dfrac{\sin x}{x}$.

**解答**: 对 $x\neq 0$, 两边除以 $x$ (注意 $x<0$ 时不等号翻转两次后仍得)
$$
1-\frac{1}{6}x^2\le \frac{\sin x}{x}\le 1.
$$
因 $\lim_{x\to 0}(1-x^2/6)=1=\lim 1$, 夹逼得 $\lim\dfrac{\sin x}{x}=1$.

---

## 7. One-sided limits (单侧极限)

### Definition 5.1

- **右极限** $\lim_{x\to c^+}f=L$: $c$ 是 $A\cap(c,\infty)$ 的聚点; $\forall\varepsilon>0$, $\exists\delta>0$, 使 $x\in A$ 且 $0<x-c<\delta$ $\Rightarrow$ $|f(x)-L|<\varepsilon$.
- **左极限** $\lim_{x\to c^-}f=L`: $c$ 是 $A\cap(-\infty,c)$ 的聚点; 用 $0<c-x<\delta$.

### Theorem 5.2

**假设**: $c$ 同时是 $A\cap(c,\infty)$ 与 $A\cap(-\infty,c)$ 的聚点.

**结论**: $\lim_{x\to c}f=L$ $\Leftrightarrow$ $\lim_{x\to c^+}f=\lim_{x\to c^-}f=L$.

**证明思路**: 双边 $\Rightarrow$ 单侧显然 (条件更强). 反之, 对 $\varepsilon$ 取左右的 $\delta_+,\delta_-$, 令 $\delta=\min\{\delta_+,\delta_-\}$ 即得双边.

### Example (slides) — 符号函数

$$
\operatorname{sgn}(x)=\begin{cases}1&x>0\\0&x=0\\-1&x<0\end{cases}
$$
则 $\lim_{x\to 0^+}=1$, $\lim_{x\to 0^-}=-1$, 故双边极限不存在.

#### Exercise (slides / typed Ex 5.4)

题意: $f(x)=e^{1/x}$ ($x\neq 0$). 用 $x>0$ 时 $0<x<e^x$ 等不等式, 讨论左右极限与双边极限.

**解答要点**:

- **右**: $x\to 0^+$ 时 $1/x\to+\infty$, $e^{1/x}\to+\infty$. 更形式地: 对任意 $\alpha>0$, 需 $e^{1/x}>\alpha$. 由 $0<x<e^x$ ($x>0$) 可推对充分小的正 $x$ 有 $e^{1/x}$ 任意大 (或直接用 $\ln$: 取 $\delta=1/\ln\alpha$ 当 $\alpha>1$). 故右极限为 $+\infty$ (按 Def 5.5 的语言: 趋向 $+\infty$), **不是**有限极限.
- **左**: $x\to 0^-$ 时 $1/x\to-\infty$. 令 $t=-x>0$, 则 $e^{1/x}=e^{-1/t}$. 由 $0<t<e^{t}$ 得 $0<e^{-t}<1$ 等, 或直接: $0<e^{-1/t}<t$ (对充分小 $t$) 一类夹逼 $\Rightarrow$ $\lim_{x\to 0^-}e^{1/x}=0$.
- **双边**: 左右不一致 (一为 $+\infty$, 一为 $0$) $\Rightarrow$ 双边 (有限) 极限不存在.

---

## 8. Limits tending to infinity / at infinity

### Definition 5.5 — $\lim_{x\to c}f=\pm\infty$

$c$ 为聚点时:

1. $\lim_{x\to c}f=+\infty$: $\forall\alpha\in\mathbb{R}$, $\exists\delta>0$, 使 $0<|x-c|<\delta$, $x\in A$ $\Rightarrow$ $f(x)>\alpha$.
2. $\lim_{x\to c}f=-\infty$: 类似, $f(x)<\alpha$.

**注 (slides)**: 这时说 $f$ **趋向** $\pm\infty$, **不**说「极限存在」 (有限极限).

### Example (slides)

$f(x)=1/x^4$ ($x\neq 0$). 对 $\alpha>0$ 取 $\delta=1/\sqrt[4]{\alpha}$: 若 $0<|x|<\delta$ 则 $f(x)>\alpha$. 故 $\lim_{x\to 0}f=+\infty$.

### Definition 5.7 — Limit at $+\infty$

若 $(a,\infty)\subset A$, 称 $\lim_{x\to+\infty}f=L$ 若 $\forall\varepsilon>0$, $\exists K>0$, 使 $x>K$, $x\in A$ $\Rightarrow$ $|f(x)-L|<\varepsilon$.

#### Exercise (slides / typed Ex 5.8)

题意: 写出 $\lim_{x\to-\infty}f(x)=L$ 的定义.

**解答**: 若 $(-\infty,a)\subset A$, 则: $\forall\varepsilon>0$, $\exists K<0$ (或 $K\in\mathbb{R}$), 使 $x<K$, $x\in A$ $\Rightarrow$ $|f(x)-L|<\varepsilon$.

### Example (slides)

$f(x)=1/x$ ($x\neq 0$). $\lim_{x\to+\infty}f=0$: 对 $\varepsilon>0$ 取 $K=1/\varepsilon$; 则 $x>K\Rightarrow |1/x|<\varepsilon$.

#### Exercise (typed Ex 5.9 细节; slides 同例)

将上例写成完整 $\varepsilon$-$K$ 证明 (已如上).

#### Exercise (typed Ex 5.10; slides 提及序列类比)

题意: 证 $\lim_{x\to+\infty}f=L$ $\Leftrightarrow$ 对任意 $A$ 中序列 $x_n\to+\infty$, 有 $f(x_n)\to L$.

**证明思路**: 与 Thm 2.1 平行 — $(\Rightarrow)$ 直接; $(\Leftarrow)$ 反证取 $x_n>n$ 使 $|f(x_n)-L|\ge\varepsilon$.

---

## 自检

- 聚点 vs 内点 / 孤立点; 有限集无聚点; $\{1/n\}$ 的唯一聚点是 $0$
- 函数极限必须先确认 $c$ 是定义域的聚点; 改有限个点不改极限
- 证「极限不存在」: 两序列法 (Thm 2.3); 局部无界 $\Rightarrow$ 极限不存在 (Thm 3.1 逆否)
- 局部有界 **不** 推出极限存在 (符号函数 / $\sin(1/x)$)
- 夹逼: $x^2(1+\sin(\cdot))$ 与 $(\sin x)/x$
- 单侧一致才有双边有限极限; $e^{1/x}$ 左右性态不同
- $\to\pm\infty$ 不是「极限存在」; 另有 $x\to\pm\infty$ 的定义与序列准则
