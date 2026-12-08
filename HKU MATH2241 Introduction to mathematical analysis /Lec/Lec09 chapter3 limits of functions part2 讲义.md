# Chapter 3 Limits and Continuity (Part 2): 讲义

- **来源**: `Lec/Lec09 chapter3 limits of functions part2.pdf` (14 页; Chan; Fall 2025 版式, 本学期沿用)
- **课程**: MATH2241 Introduction to Mathematical Analysis
- **前承**: `Lec08 chapter3 … part1` (聚点 / 函数极限 / 序列准则等)
- **范围**: 连续; 运算与复合; 闭区间上有界与最大最小值; Bolzano 介值; 一致连续, Lipschitz, 延拓
- **用法**: 下面每个 Example / Exercise 都按 PDF 顺序给出完整解析. 定理证明也写全, 以便例题直接引用.

记号: 课件的取整 $[[x]]$ 即下取整 $\lfloor x\rfloor$ (不超过 $x$ 的最大整数).

---

## 1. Continuous functions (连续函数)

### Definition 1.1

设 $A\subset\mathbb{R}$, $f:A\to\mathbb{R}$, $c\in A$.

1. **$f$ 在 $c$ 连续** (continuous at $c$): $\forall\varepsilon>0$, $\exists\delta>0$, 使得凡 $x\in A$ 且 $|x-c|<\delta$, 有 $|f(x)-f(c)|<\varepsilon$.
2. 若不连续则称在 $c$ **间断** (discontinuous at $c$).
3. 在子集 $B\subset A$ 上连续: 在 $B$ 的每一点连续.

### Remark 1.2

若 $c$ 是 $A$ 的聚点, 则在 $c$ 连续 $\Leftrightarrow$ $\lim_{x\to c}f(x)$ 存在且等于 $f(c)$.

差别只在极限定义排除 $x=c$, 而连续定义允许 $x=c$. 在 $x=c$ 时 $|f(c)-f(c)|=0$, 所以两边等价.

若 $c\in A$ 不是聚点, 则称 $c$ 为 $A$ 的**孤立点** (isolated point): 存在 $\delta>0$ 使 $(c-\delta,c+\delta)\cap A=\{c\}$. 孤立点自动连续, 见 Exercise 1.3.

### Exercise 1.3 (孤立点自动连续)

**题目.** $f:A\to\mathbb{R}$, $c\in A$ 为孤立点. 用 $\varepsilon$-$\delta$ 证明 $f$ 在 $c$ 连续.

**解析.**

因为 $c$ 孤立, 存在 $\delta_0>0$ 使
$$
(c-\delta_0,c+\delta_0)\cap A=\{c\}.
$$
任给 $\varepsilon>0$, 取 $\delta=\delta_0$. 若 $x\in A$ 且 $|x-c|<\delta$, 则 $x=c$, 故
$$
|f(x)-f(c)|=0<\varepsilon.
$$
$\delta$ 甚至不必依赖 $\varepsilon$. 因此 $f$ 在 $c$ 连续.

### Exercise 1.4 (连续的两分法)

**题目.** $f:A\to\mathbb{R}$, $c\in A$. 证明 $f$ 在 $c$ 连续当且仅当下列之一成立:

1. $c$ 是 $A$ 的聚点, 且 $\lim_{x\to c}f(x)=f(c)$;
2. $c$ 是 $A$ 的孤立点.

**解析.**

($\Rightarrow$) 设 $f$ 在 $c$ 连续.

- 若 $c$ 是聚点, 由 Remark 1.2, 极限存在且等于 $f(c)$.
- 若 $c$ 不是聚点, 则 $c$ 是孤立点, 即 (2).

($\Leftarrow$)

- 若 (1) 成立, 再由 Remark 1.2, $f$ 在 $c$ 连续.
- 若 (2) 成立, 由 Exercise 1.3, $f$ 在 $c$ 连续.

每个 $c\in A$ 恰好是聚点或孤立点之一, 所以这是连续的完整分类.

### Exercise 1.5 (序列准则, sequential criterion)

**题目.** $f:A\to\mathbb{R}$, $c\in A$. 证明: $f$ 在 $c$ 连续 $\Leftrightarrow$ 对 $A$ 中每个收敛到 $c$ 的序列 $(x_n)$, 都有 $f(x_n)\to f(c)$.

**解析.**

($\Rightarrow$) 设 $f$ 在 $c$ 连续, 且 $x_n\in A$, $x_n\to c$. 任给 $\varepsilon>0$, 取连续定义中的 $\delta>0$. 存在 $N$ 使 $n>N$ 时 $|x_n-c|<\delta$. 于是 $|f(x_n)-f(c)|<\varepsilon$. 故 $f(x_n)\to f(c)$.

($\Leftarrow$) 用反证. 设 $f$ 在 $c$ 不连续. 则存在 $\varepsilon_0>0$, 使得对每个 $n\in\mathbb{N}$, 取 $\delta=1/n$ 都找不到合适的邻域: 存在 $x_n\in A$ 满足
$$
|x_n-c|<\frac1n,\qquad |f(x_n)-f(c)|\ge\varepsilon_0.
$$
于是 $x_n\to c$, 但 $f(x_n)$ 与 $f(c)$ 的距离永远至少是 $\varepsilon_0$, 所以 $f(x_n)\not\to f(c)$. 与假设矛盾.

孤立点情形与此相容: $A$ 中收敛到孤立点 $c$ 的序列最终必等于 $c$, 因而 $f(x_n)\to f(c)$ 自动成立.

### Exercise 1.6 (间断的序列刻画)

**题目.** $f$ 在 $c$ 间断 $\Leftrightarrow$ 存在 $A$ 中的序列 $x_n\to c$, 使 $f(x_n)\not\to f(c)$.

**解析.** 这就是 Exercise 1.5 的否定. 右边包括两种失败: $(f(x_n))$ 不收敛, 或收敛到不等于 $f(c)$ 的数.

### Example 1.7 (常值函数与恒等函数)

**(1)** $f(x)=b$ (常数). 对任意 $c\in\mathbb{R}$ 与任意 $\varepsilon>0$, 取 $\delta=1$. 则
$$
|f(x)-f(c)|=|b-b|=0<\varepsilon.
$$
也可写 $\lim_{x\to c}f(x)=b=f(c)$. 故 $f$ 在每一点连续.

**(2)** $f(x)=x$. 对 $\varepsilon>0$ 取 $\delta=\varepsilon$. 则 $|x-c|<\delta$ 推出 $|f(x)-f(c)|=|x-c|<\varepsilon$. 故恒等函数在 $\mathbb{R}$ 上连续. 等价地 $\lim_{x\to c}x=c=f(c)$.

### Example 1.8 (Dirichlet 函数处处间断)

**题目.** 
$$
f(x)=\begin{cases}1,&x\in\mathbb{Q},\\0,&x\notin\mathbb{Q}.\end{cases}
$$
证明 $f$ 在 $\mathbb{R}$ 的每一点间断.

**解析.** 固定 $c\in\mathbb{R}$, 用 Exercise 1.6.

**(a)** $c\in\mathbb{Q}$. 令
$$
x_n=c+\frac{\sqrt2}{n}.
$$
则 $x_n\notin\mathbb{Q}$, $x_n\to c$, $f(x_n)=0$, 而 $f(c)=1$. 故 $f(x_n)\to 0\neq 1=f(c)$.

**(b)** $c\notin\mathbb{Q}$. 由有理数在 $\mathbb{R}$ 中稠密, 存在有理数列 $x_n\to c$. 则 $f(x_n)=1$, $f(c)=0$, 故 $f(x_n)\not\to f(c)$.

两种情形都间断. 因此 $f$ 处处间断.

### Exercise 1.9 (下取整)

**题目.** $\lfloor x\rfloor$ 为不超过 $x$ 的最大整数. 求下列函数的连续点:

1. $f(x)=\lfloor x\rfloor$
2. $f(x)=\lfloor\sin x\rfloor$

**解析.**

**(1)** 设 $n\in\mathbb{Z}$, 则在 $[n,n+1)$ 上 $f\equiv n$.

- 若 $c\notin\mathbb{Z}$, 则 $c\in(n,n+1)$ 对某个 $n$. 取 $\delta=\min(c-n,n+1-c)>0$. 在 $(c-\delta,c+\delta)$ 上 $f$ 恒为 $n$, 故 $|f(x)-f(c)|=0$. $f$ 在 $c$ 连续.
- 若 $c=n\in\mathbb{Z}$, 取 $x_k=n-1/k$. 则 $x_k\to n$, 且 $k\ge 2$ 时 $x_k\in[n-1,n)$, 所以 $f(x_k)=n-1\not\to n=f(n)$. 由 Exercise 1.6, $f$ 在每个整数间断.

右极限是 $n$, 左极限是 $n-1$, 函数值是 $n$: 跳跃间断.

结论: $f(x)=\lfloor x\rfloor$ 的连续点集是 $\mathbb{R}\setminus\mathbb{Z}$.

**(2)** $\sin x\in[-1,1]$, 所以 $\lfloor\sin x\rfloor$ 只取 $-1,0,1$:

| $\sin x$ 的范围 | $\lfloor\sin x\rfloor$ |
|---|---|
| $\sin x=1$ | $1$ |
| $\sin x\in[0,1)$ | $0$ |
| $\sin x\in[-1,0)$ | $-1$ |

$\sin$ 连续, 且 $\{\sin=0\}$ 与 $\{\sin=1\}$ 都是离散点集. 因此:

- 若 $\sin c\in(0,1)$, 则存在邻域使 $\sin x\in(0,1)$, 从而 $f\equiv 0$, 连续.
- 若 $\sin c\in[-1,0)$, 则存在邻域使 $\sin x\in[-1,0)$, 从而 $f\equiv -1$, 连续. 特别地在极小值点 $\sin c=-1$ (即 $c=-\pi/2+2\pi n$) 也连续: 附近 $\sin x$ 只是略大于 $-1$, 下取整仍是 $-1$.
- 若 $\sin c=1$, 即 $c=\pi/2+2\pi n$. 该点是孤立的极大值, 附近 $\sin x\in[0,1)$, 故附近 $f=0$, 而 $f(c)=1$. 间断.
- 若 $\sin c=0$, 即 $c=k\pi$. 函数值 $f(c)=0$. 在 $c$ 的一侧 $\sin$ 为负, 该侧 $f=-1$. 例如 $c=2n\pi$ 的左侧, 或 $c=(2n+1)\pi$ 的右侧. 于是存在序列 $x_m\to c$ 使 $f(x_m)=-1\not\to 0$. 间断.

结论: $\lfloor\sin x\rfloor$ 在 $\sin x\in\{0,1\}$ 时间断, 即间断点为
$$
k\pi\quad(k\in\mathbb{Z})\qquad\text{与}\qquad \frac\pi2+2\pi n\quad(n\in\mathbb{Z}).
$$
其余点连续.

### 1.3 把极限填成函数值

设 $f:A\to\mathbb{R}$ 连续, $c\notin A$ 是 $A$ 的聚点, 且 $\lim_{x\to c}f$ 存在. 定义
$$
\widetilde f(x)=\begin{cases}f(x),&x\in A,\\ \lim_{x\to c}f,&x=c.\end{cases}
$$
则 $\widetilde f:A\cup\{c\}\to\mathbb{R}$ 在 $c$ 连续 (在 $A$ 上与 $f$ 相同, 故原来的连续点仍连续).

### Example 1.10 ($x\sin(1/x)$ 可连续延拓)

**题目.** $f(x)=x\sin(1/x)$ 定义在 $x\neq 0$. 说明它可以连续延拓到 $0$.

**解析.** 对 $x\neq 0$, $|\sin(1/x)|\le 1$, 故
$$
-|x|\le x\sin\frac1x\le|x|.
$$
左右两边在 $x\to 0$ 时都趋于 $0$. 夹逼定理给出
$$
\lim_{x\to 0}x\sin\frac1x=0.
$$
定义
$$
\widetilde f(x)=\begin{cases}x\sin(1/x),&x\neq 0,\\0,&x=0.\end{cases}
$$
则 $\widetilde f$ 在 $0$ 连续. 在 $x\neq 0$ 处, $x$ 与 $\sin(1/x)$ 都连续 (后者是连续函数的复合, 见后面 Theorem 2.3 与 Example 3.1), 故 $\widetilde f$ 在 $\mathbb{R}$ 上连续.

### Exercise 1.11 (有理函数填洞)

**题目.** $f(x)=(x^2+x-12)/(x-3)$, $x\neq 3$. 把它延拓成在 $x=3$ 也有定义的函数.

**解析.** 因式分解:
$$
x^2+x-12=(x+4)(x-3).
$$
故 $x\neq 3$ 时 $f(x)=x+4$. 于是
$$
\lim_{x\to 3}f(x)=\lim_{x\to 3}(x+4)=7.
$$
定义
$$
\widetilde f(x)=\begin{cases}(x^2+x-12)/(x-3),&x\neq 3,\\7,&x=3,\end{cases}
$$
等价地 $\widetilde f(x)=x+4$ 对所有 $x$. 这是多项式, 在 $3$ 连续, 并且在 $x\neq 3$ 与 $f$ 一致.

---

## 2. Construction of continuous functions

### Theorem 2.1 (代数运算)

设 $c\in A$, $f,g:A\to\mathbb{R}$ 在 $c$ 连续, $b\in\mathbb{R}$. 则

1. $f+g$, $f-g$, $bf$, $fg$ 在 $c$ 连续;
2. 若 $g(c)\neq 0$, 则存在 $\delta>0$ 使 $x\in A\cap(c-\delta,c+\delta)$ 时 $g(x)\neq 0$, 并且 $f/g$ 在 $c$ 连续.

**证明.** 若 $c$ 是孤立点, Exercise 1.3 说明这些新函数在 $c$ 仍自动连续, 且 $g(c)\neq 0$ 时在只含 $c$ 的邻域里 $g\neq 0$. 下面设 $c$ 是聚点. 由 Remark 1.2 与函数极限的四则运算,
$$
\lim(f\pm g)=\lim f\pm\lim g=f(c)\pm g(c),
$$
$$
\lim(fg)=(\lim f)(\lim g)=f(c)g(c),
$$
$$
\lim(bf)=b\lim f=bf(c).
$$
再看商. 取 $\varepsilon=|g(c)|/2>0$. 存在 $\delta>0$ 使 $|x-c|<\delta$ 且 $x\in A$ 时
$$
|g(x)-g(c)|<\frac{|g(c)|}{2}.
$$
于是
$$
|g(x)|\ge|g(c)|-|g(x)-g(c)|>\frac{|g(c)|}{2}>0,
$$
故 $g(x)\neq 0$. 极限的商法则给出 $\lim(f/g)=f(c)/g(c)$.

### Exercise 2.2 (常数倍是乘积的特例)

**题目.** 由 "$fg$ 连续" 推出 "$bf$ 连续".

**解析.** 固定 $b\in\mathbb{R}$. 令 $g:A\to\mathbb{R}$ 为常值函数 $g(x)=b$. Example 1.7 说明 $g$ 在 $c$ 连续. 乘积 $fg$ 就是 $(bf)(x)=b\,f(x)$. 由 Theorem 2.1 的乘积部分, $bf$ 在 $c$ 连续.

(课件 Theorem 2.1 的叙述里已经单列了 $bf$. 这题的意思是: 即使只假定乘积封闭, 常数倍也不需要另证.)

### Theorem 2.3 (复合)

设 $f:A\to\mathbb{R}$, $g:B\to\mathbb{R}$, $f(A)\subset B$. 若 $f$ 在 $c\in A$ 连续, 且 $g$ 在 $f(c)$ 连续, 则 $g\circ f$ 在 $c$ 连续.

**证明 (序列准则).** 设 $x_n\in A$, $x_n\to c$. Exercise 1.5 给出 $f(x_n)\to f(c)$. 又 $f(x_n)\in B$, 且 $g$ 在 $f(c)$ 连续, 故 $g(f(x_n))\to g(f(c))$. 再由 Exercise 1.5, $g\circ f$ 在 $c$ 连续.

### Exercise 2.4 (复合的 $\varepsilon$-$\delta$ 证明)

**题目.** 用 $\varepsilon$-$\delta$ 重证 Theorem 2.3.

**解析.** 任给 $\varepsilon>0$. 因为 $g$ 在 $f(c)$ 连续, 存在 $\delta_1>0$, 使
$$
y\in B,\ |y-f(c)|<\delta_1\implies |g(y)-g(f(c))|<\varepsilon.
$$
因为 $f$ 在 $c$ 连续, 对这个 $\delta_1$ (当作 $f$ 的 $\varepsilon$) 存在 $\delta>0$, 使
$$
x\in A,\ |x-c|<\delta\implies |f(x)-f(c)|<\delta_1.
$$
此时 $f(x)\in B$, 故
$$
|(g\circ f)(x)-(g\circ f)(c)|=|g(f(x))-g(f(c))|<\varepsilon.
$$

顺序不能反: 先向 $g$ 要 $\delta_1$, 再向 $f$ 要能把 $f(x)$ 送进该 $\delta_1$-邻域的 $\delta$.

---

## 3. Examples of continuous functions

### Example 3.1

**(a) 多项式连续.** 从 Example 1.7 的 $f(x)=x$ 与常值函数出发, 反复用 Theorem 2.1 的加法, 乘法, 常数倍, 得到 $a_nx^n+\cdots+a_0$ 在 $\mathbb{R}$ 上连续.

**(b) 有理函数.** 设 $p,q$ 为多项式, $q(c)\neq 0$, $f=p/q$. 由 (a), $p,q$ 在 $c$ 连续. Theorem 2.1 给出 $f$ 在 $c$ 连续, 并且
$$
\lim_{x\to c}\frac{p(x)}{q(x)}=\frac{p(c)}{q(c)}.
$$
定义域是 $\{x:q(x)\neq 0\}$, 在该集合的每一点都连续.

**(c) $\sin$ 在 $\mathbb{R}$ 上连续.** 课件给出两条可直接用的事实:
$$
|\sin\theta|\le|\theta|,\qquad |\cos\theta|\le 1,
$$
以及和差化积
$$
\sin x-\sin y=2\sin\frac{x-y}{2}\cos\frac{x+y}{2}.
$$
于是
$$
\begin{align*}
|\sin x-\sin c|
&=2\left|\sin\frac{x-c}{2}\right|\left|\cos\frac{x+c}{2}\right|\\
&\le 2\cdot\left|\frac{x-c}{2}\right|\cdot 1\\
&=|x-c|.
\end{align*}
$$
夹逼: $0\le|\sin x-\sin c|\le|x-c|$, 而 $|x-c|\to 0$ 当 $x\to c$. 故 $\lim_{x\to c}\sin x=\sin c$.

**Remark (幂函数).** 对 $m,n\in\mathbb{N}$, $x^{m/n}$ 在其自然定义域上连续. 严格证明超出目前已建的工具 (需要根式的存在与连续性). 课件允许后面直接使用.

### Exercise 3.2

**题目.** $f(x)=\sqrt{x+\sqrt{x}}$, $x\ge 0$. 用 Theorem 2.1 与 2.3 说明 $f$ 在 $[0,\infty)$ 上连续.

**解析.** 按 Remark, $u(x)=\sqrt{x}=x^{1/2}$ 在 $[0,\infty)$ 上连续. 恒等函数 $v(x)=x$ 连续. Theorem 2.1 给出
$$
w(x)=x+\sqrt{x}=v(x)+u(x)
$$
在 $[0,\infty)$ 上连续. 而且 $w(x)\ge 0$, 所以 $w([0,\infty))\subset[0,\infty)$, 落在 $\sqrt{\,\cdot\,}$ 的定义域里. Theorem 2.3 给出
$$
f=\sqrt{\,\cdot\,}\circ w
$$
在 $[0,\infty)$ 上连续.

### Example 3.3 (绝对值)

**(1)** $f(x)=|x|$ 在 $\mathbb{R}$ 上连续.

**解析.** 倒三角不等式 $||x|-|c||\le|x-c|$. 对 $\varepsilon>0$ 取 $\delta=\varepsilon$, 则 $|x-c|<\delta$ 推出 $||x|-|c||<\varepsilon$.

**(2)** 若 $f:A\to\mathbb{R}$ 连续, 则 $|f|(x)=|f(x)|$ 连续.

**解析.** $|f|=|\cdot|\circ f$. (1) 说明绝对值函数连续, $f$ 在 $c$ 连续, Theorem 2.3 给出 $|f|$ 在 $c$ 连续.

### Exercise 3.4 (最大值函数)

**题目.** $f,g$ 连续. $h(x)=\sup\{f(x),g(x)\}$. 证明 $h$ 连续. 提示:
$$
h(x)=\frac{f(x)+g(x)}{2}+\frac{|f(x)-g(x)|}{2}.
$$

**解析.** 先核对恒等式. 设 $f(x)\ge g(x)$, 则右边等于
$$
\frac{f+g}{2}+\frac{f-g}{2}=f(x)=\max(f(x),g(x)).
$$
$g(x)>f(x)$ 时同理得到 $g(x)$. 两点集的 $\sup$ 就是 $\max$, 所以提示成立.

$f+g$ 与 $f-g$ 由 Theorem 2.1 连续. $|f-g|$ 由 Example 3.3(2) 连续. 再做常数倍 $1/2$ 与加法, $h$ 连续.

同样, $\min\{f,g\}=(f+g)/2-|f-g|/2$ 也连续.

### Exercise 3.5 (处处间断, 但绝对值连续)

**题目.** 找 $f:\mathbb{R}\to\mathbb{R}$, 在每一点间断, 但 $|f|$ 在每一点连续.

**解析.** Dirichlet 函数本身不行: 它的值是 $0$ 和 $1$, $|f|=f$, 绝对值一样处处间断.

改成符号版:
$$
f(x)=\begin{cases}1,&x\in\mathbb{Q},\\-1,&x\notin\mathbb{Q}.\end{cases}
$$
则 $|f(x)|=1$ 对所有 $x$, 常值函数连续.

$f$ 仍处处间断: 若 $c\in\mathbb{Q}$, 取无理数列 $x_n=c+\sqrt2/n\to c$, 则 $f(x_n)=-1\not\to 1=f(c)$. 若 $c\notin\mathbb{Q}$, 取有理数列 $x_n\to c$, 则 $f(x_n)=1\not\to -1=f(c)$. Exercise 1.6 适用.

这题说明: "$|f|$ 连续" 推不出 "$f$ 连续". 间断可以正负来回跳, 绝对值把跳动抹平.

---

## 4. Boundedness of continuous functions

### Definition 4.1

$f:A\to\mathbb{R}$ 在 $A$ 上**有界** (bounded): 存在 $M>0$ 使对所有 $x\in A$ 有 $|f(x)|<M$. 否则称**无界** (unbounded).

(用 $\le M$ 或 $<M$ 不影响 "是否有界". 下面造序列时用严格不等式, 以免和定义的 $<$ 卡住.)

### Exercise 4.2

**题目.** $f:A\to\mathbb{R}$ 无界. 证明存在 $A$ 中的序列 $(x_n)$ 使 $|f(x_n)|>n$.

**解析.** $f$ 无界意味着: 对每个 $n\in\mathbb{N}$, 不存在一个数把 $|f|$ 压在 $n+1$ 以下. 更直接地, 对 $M=n+1$, 存在 $x_n\in A$ 使 $|f(x_n)|\ge n+1>n$.

若定义采用 "$\forall M>0\,\exists x\,(|f(x)|\ge M)$", 取 $M=n+1$ 即可. 序列不必收敛.

### Theorem 4.3 (闭有界区间上连续则有界)

设 $I$ 为闭有界区间, $f:I\to\mathbb{R}$ 连续. 则 $f$ 在 $I$ 上有界.

**证明.** 反证. 设 $f$ 无界.

1. Exercise 4.2 给出 $x_n\in I$ 使 $|f(x_n)|>n$.
2. $(x_n)$ 在有界集 $I$ 里, 故有界. Bolzano-Weierstrass: 存在收敛子列 $x_{n_k}\to x^*$. $I$ 闭, 所以 $x^*\in I$.
3. $f$ 在 $x^*$ 连续, Exercise 1.5 给出 $f(x_{n_k})\to f(x^*)$. 收敛数列有界, 故存在 $M$ 使 $|f(x_{n_k})|<M$.
4. 但 $|f(x_{n_k})|>n_k$, 而 $n_k\to\infty$, 所以 $(f(x_{n_k}))$ 无界. 与 3 矛盾.

因此 $f$ 有界.

### Exercise 4.4 (闭但无界的区间)

**题目.** 找连续 $f:[a,\infty)\to\mathbb{R}$, 在 $[a,\infty)$ 上无界.

**解析.** 取 $f(x)=x$. 多项式连续. 对任意 $M>0$, 取 $x>\max(a,M)$, 则 $|f(x)|>M$. 所以无界.

闭性不够, 还需要有界 (紧).

### Exercise 4.5 (有界但不闭)

**题目.** 找 $a<b$ 与连续 $f:(a,b]\to\mathbb{R}$, 在 $(a,b]$ 上无界.

**解析.** 取 $f(x)=1/(x-a)$. 在 $(a,b]$ 上分母不为 $0$, 故 $f$ 连续 (Example 3.1(b)). 令 $x_n=a+(b-a)/n$. 当 $n$ 大时 $x_n\in(a,b]$, 且
$$
f(x_n)=\frac{n}{b-a}\to+\infty.
$$
故无界.

缺的是左端点. 极限 $\lim_{x\to a+}f(x)$ 不存在 (无穷), 所以也不能连续延拓到 $[a,b]$.

### Exercise 4.6 (闭区间仍可能无界)

**题目.** 找闭区间 $I$ 与连续 $f:I\to\mathbb{R}$, 使 $f$ 无界.

**解析.** $\mathbb{R}=(-\infty,\infty)$ 是闭区间. 取 $f(x)=x$, 连续且无界.

这与 Exercise 4.4 是同一现象: Theorem 4.3 的 "有界" 不能删. $[a,b]$ 同时闭且有界才行. 只闭不够, 只有界也不够 (Exercise 4.5).

---

## 5. Maximum-minimum theorem 与介值

### Definition 5.1

$f:A\to\mathbb{R}$ 在 $A$ 上有**绝对最大值** (absolute maximum): 存在 $x^*\in A$ 使对所有 $x\in A$, $f(x^*)\ge f(x)$.

**绝对最小值** (absolute minimum): 存在 $x^*\in A$ 使 $f(x^*)\le f(x)$.

"达到" 的意思是极值点在定义域里, 不只是上确界作为实数存在.

### Example 5.2

**(1)** $f:[-1/2,1]\to\mathbb{R}$, $f(x)=x^2$.

在 $[-1/2,1]$ 上, $x^2$ 在 $x=0$ 最小. 比较端点: $f(-1/2)=1/4$, $f(1)=1$, $f(0)=0$. 所以绝对最大在 $x=1$, 值 $1$; 绝对最小在 $x=0$, 值 $0$. 端点 $-1/2$ 既不是最大也不是最小.

**(2)** $f(x)=\sin x$ 在 $\mathbb{R}$ 上. 值域 $[-1,1]$.

- 绝对最大: $f=1$, 在 $x=\pi/2+2n\pi$, $n\in\mathbb{Z}$.
- 绝对最小: $f=-1$, 在 $x=-\pi/2+2n\pi$, $n\in\mathbb{Z}$.

定义域无界, 但函数有界并且极值都取到. 所以 "无界区间" 并不自动阻止最值; 阻止最值的反例要另造 (Exercise 5.3).

### Exercise 5.3 (最值可以不取到)

**(1)** 连续, 有界, $f:(0,1)\to\mathbb{R}$, 没有绝对最大值.

**解析.** 取 $f(x)=x$. 连续, 且 $0<f(x)<1$, 所以有界. $\sup f((0,1))=1$, 但没有任何 $x\in(0,1)$ 使 $f(x)=1$. 对任意 $c\in(0,1)$, $f((c+1)/2)>f(c)$, 所以 $c$ 不是最大点.

**(2)** 连续 $f:[0,\infty)\to\mathbb{R}$, 没有绝对最小值.

**解析.** 取 $f(x)=e^{-x}$. 连续, 恒正, $\inf=0$, 但 $e^{-x}$ 永远不到 $0$. 对任意 $c\ge 0$, $f(c+1)=e^{-(c+1)}<e^{-c}=f(c)$, 所以没有最小点.

(若取 $f(x)=x$, 则最小值为 $0$ 在 $x=0$ 取到, 不符合题意. 这题要的是最小值, 不是最大值.)

### Theorem 5.4 (Extreme value theorem, 最大最小值定理)

$I$ 为闭有界区间, $f:I\to\mathbb{R}$ 连续. 则 $f$ 在 $I$ 上取到绝对最大与绝对最小.

**证明 (最大值).** 最小值把 $f$ 换成 $-f$ 即可.

1. Theorem 4.3: $f(I)$ 有界. 令 $s^*=\sup f(I)\in\mathbb{R}$.
2. 对每个 $n\in\mathbb{N}$, $s^*-1/n$ 不是上界, 故存在 $x_n\in I$ 使
   $$
   s^*-\frac1n<f(x_n)\le s^*.
   $$
3. Bolzano-Weierstrass: 子列 $x_{n_k}\to x^*$. 设 $I=[a,b]$, 则 $a\le x_{n_k}\le b$, 取极限得 $a\le x^*\le b$, 所以 $x^*\in I$.
4. 夹逼: $s^*-1/n_k<f(x_{n_k})\le s^*$, 而 $s^*-1/n_k\to s^*$, 故 $f(x_{n_k})\to s^*$.
5. Exercise 1.5: $f(x_{n_k})\to f(x^*)$. 因此 $f(x^*)=s^*\ge f(x)$ 对所有 $x\in I$.

### Exercise 5.5 (正连续函数有正下界)

**题目.** $I=[a,b]$, $f:I\to\mathbb{R}$ 连续, 且 $f(x)>0$ 对所有 $x\in I$. 证明存在 $m>0$ 使 $f(x)\ge m$ 对所有 $x\in I$.

**解析.** Theorem 5.4: $f$ 取到绝对最小, 即存在 $x^*\in I$ 使 $f(x^*)\le f(x)$ 对所有 $x$. 令 $m=f(x^*)$. 题设 $f(x^*)>0$, 所以 $m>0$, 并且 $f(x)\ge m$.

不能把 $m$ 换成 $\inf$ 却不说明 $\inf$ 被取到: 在开区间上 $f(x)=x$ 于 $(0,1)$ 恒正, 但下确界是 $0$. 闭区间是这里的关键.

### Theorem 5.6 (Bolzano 根定理 / 二分法)

$I=[a,b]$, $f:I\to\mathbb{R}$ 连续. 若 $f(a)$ 与 $f(b)$ 异号, 则存在 $c\in I$ 使 $f(c)=0$.

**证明.** 只写 $f(a)<0<f(b)$. 另一情形对 $-f$ 用同一论证. 反证: 假设 $f$ 在 $I$ 上没有零点.

令 $a_1=a$, $b_1=b$. 中点 $m_1=(a_1+b_1)/2$. 由反证, $f(m_1)\neq 0$, 所以 $f(m_1)>0$ 或 $f(m_1)<0$.

- 若 $f(m_1)>0$, 令 $a_2=a_1$, $b_2=m_1$.
- 若 $f(m_1)<0$, 令 $a_2=m_1$, $b_2=b_1$.

两种选择都保持 $f(a_2)<0<f(b_2)$, 且 $b_2-a_2=(b_1-a_1)/2$.

归纳得到 $a_n\le a_{n+1}\le b_{n+1}\le b_n$, $f(a_n)<0<f(b_n)$, 以及
$$
b_n-a_n=\frac{b-a}{2^{n-1}}.
$$

$(a_n)$ 递增有上界, $(b_n)$ 递减有下界. 单调收敛定理给出两个极限. 又 $b_n-a_n\to 0$, 所以两极限相等. 记 $c=\lim a_n=\lim b_n$. 则 $c\in[a,b]$.

连续性: $f(a_n)\to f(c)$, $f(b_n)\to f(c)$. 因为 $f(a_n)<0$, 极限 $\le 0$. 因为 $f(b_n)>0$, 极限 $\ge 0$. 故 $f(c)=0$, 与反证假设矛盾.

(若某步中点已经是根, 算法直接停止, 结论更强, 不需要反证.)

### Theorem 5.7 (Bolzano 介值定理, intermediate value theorem)

$I$ 是区间, $f:I\to\mathbb{R}$ 连续. 设 $a,b\in I$, $f(a)<f(b)$, $k\in(f(a),f(b))$. 则 $a$ 与 $b$ 之间存在 $c$ 使 $f(c)=k$.

**证明.** 令 $g(x)=f(x)-k$. $g$ 连续. 不妨 $a<b$ ($b<a$ 同样). 则 $g(a)<0<g(b)$. Theorem 5.6 给出 $c\in[a,b]$ 使 $g(c)=0$, 即 $f(c)=k$.

### Example 5.8 (至少两个实根)

**题目.** $f(x)=x^6-10x+1$. 证明至少有两个实根.

**解析.**
$$
f(1)=1-10+1=-8<0.
$$
$f(100)=100^6-1000+1>0$, $f(-100)=(-100)^6-10(-100)+1>0$.

Theorem 5.7 (或 5.6, 对 $f$ 本身):

- 在 $[-100,1]$ 上, $f(-100)>0>f(1)$, 存在 $c_2\in(-100,1)$ 使 $f(c_2)=0$.
- 在 $[1,100]$ 上, $f(1)<0<f(100)$, 存在 $c_1\in(1,100)$ 使 $f(c_1)=0$.

$f(1)\neq 0$, 所以 $c_1\neq c_2$. 至少两个不同实根.

(不必求出根. 介值定理只保证存在.)

### Exercise 5.9 (奇次多项式有实根)

**题目.** 用介值定理证明: 实系数奇次多项式至少有一个实根.

**解析.** 设
$$
p(x)=a_nx^n+\cdots+a_1x+a_0,\qquad n\text{ 奇数},\ a_n\neq 0.
$$
首项最终主导. 取 $M>0$ 足够大, 使
$$
|a_n|M^n>|a_{n-1}|M^{n-1}+\cdots+|a_1|M+|a_0|.
$$
(右边至多 $n$ 项, 每项与 $M^n$ 相比在 $M\to\infty$ 时趋于 $0$ 的倍数, 故这样的 $M$ 存在.) 于是 $p(M)$ 与 $a_n M^n$ 同号, $p(-M)$ 与 $a_n(-M)^n$ 同号.

$n$ 奇数, $(-M)^n=-M^n$, 所以 $p(M)$ 与 $p(-M)$ 异号. Theorem 5.6 给出 $c\in[-M,M]$ 使 $p(c)=0$.

### Exercise 5.10 (二分法落在哪一个根)

**题目.** $f(x)=(x-1)(x-2)(x-3)(x-4)(x-5)$. 在 $[0,7]$ 上用 Theorem 5.6 证明里的二分法. 它会定位哪些根?

**解析.** 根是 $1,2,3,4,5$. 算法保持 "$f(\text{左})<0<f(\text{右})$", 中点为正就砍掉右半, 中点为负就砍掉左半.

计算符号:
$$
f(0)=(-1)(-2)(-3)(-4)(-5)=-120<0,\qquad f(7)>0.
$$
所以初始括号合法.

| 步 | 区间 | 中点 | $f(\text{中点})$ 的符号 | 下一步区间 |
|---|---|---|---|---|
| 1 | $[0,7]$ | $3.5$ | 正 (两个负因子) | $[0,3.5]$ |
| 2 | $[0,3.5]$ | $1.75$ | 正 (四个负因子) | $[0,1.75]$ |
| 3 | $[0,1.75]$ | $0.875$ | 负 | $[0.875,1.75]$ |

从第 2 步起, 区间已经落在 $[0,1.75]$ 内, 其中唯一的根是 $1$: 在 $(0,1)$ 上 $f<0$, 在 $(1,2)$ 上 $f>0$. 之后每次都保留包含 $1$ 的那一半, 区间长度 $\to 0$, 所以
$$
a_n\to 1,\qquad b_n\to 1.
$$
$2,3,4,5$ 在第 1 或第 2 步就被丢掉, 这条二分序列不会指向它们.

若某中点恰好是根, 算法停止在该根. 这里中点 $3.5,1.75,0.875,\ldots$ 都不是整数根, 极限才是 $1$.

结论: 按课件的二分法, 在 $[0,7]$ 上定位到的根只有 $x=1$.

### Corollary 5.11 (连续函数把区间映成区间)

$I$ 是区间, $f:I\to\mathbb{R}$ 连续. 则 $f(I)$ 是区间.

**证明.** 区间的特征: 只要含有 $\alpha<\beta$, 就含有它们之间的一切点. 设 $\alpha,\beta\in f(I)$, $\alpha<\beta$. 则存在 $a,b\in I$ 使 $f(a)=\alpha$, $f(b)=\beta$. 对任意 $\gamma\in[\alpha,\beta]$, Theorem 5.7 给出 $c$ 在 $a$ 与 $b$ 之间, $f(c)=\gamma$. 因为 $I$ 是区间, $c\in I$. 故 $[\alpha,\beta]\subset f(I)$. 因此 $f(I)$ 是区间.

它不必闭, 也不必有界. 见 Example 5.12 与 Exercise 5.13.

### Example 5.12 ($\sin$ 的像)

$f(x)=\sin x$.

- $f(\mathbb{R})=[-1,1]$. $\sin$ 取到 $\pm 1$, 介值定理把中间值补满. 没有更大的值.
- $f([0,\pi])=[0,1]$. 在该区间上 $\sin\ge 0$, 最大 $1$ 在 $\pi/2$, 最小 $0$ 在端点.
- $f((0,\pi))=(0,1]$. 开区间去掉端点后 $\sin$ 仍能任意接近 $0$ (例如 $x\to 0+$), 但取不到 $0$; $1$ 仍在 $\pi/2$ 取到. 所以像是半开的.

第三个说明: 开区间的连续像可以不是开区间.

### Exercise 5.13 (像是否继承开闭)

**题目.** $I$ 是区间, $f:I\to\mathbb{R}$ 连续. 判断:

1. $I$ 闭且有界 $\Rightarrow$ $f(I)$ 闭且有界.
2. $I$ 开且有界 $\Rightarrow$ $f(I)$ 开且有界.

**解析.**

**(1) 真.** $I=[a,b]$. Theorem 4.3: $f(I)$ 有界. Theorem 5.4: 设最小值为 $m$, 最大值为 $M$, 都取到. Corollary 5.11: $f(I)$ 是区间, 又含 $m$ 与 $M$ 且没有更小或更大的值, 所以 $f(I)=[m,M]$, 闭且有界. (常值函数时退化成单点区间 $[m,m]$, 仍算闭有界区间.)

**(2) 假.** 反例 $f(x)=\sin x$ 在 $I=(0,\pi)$ 上, Example 5.12: $f(I)=(0,1]$, 有界但不是开区间.

另一个反例说明 "有界" 也会失败: $f(x)=\tan x$ 在 $(-\pi/2,\pi/2)$ 上连续, 像是 $\mathbb{R}$, 既不开且有界, 也不有界. 一个反例就够否定全称命题; $\sin$ 已经够用.

---

## 6. Uniform continuity (一致连续)

### Definition 6.1

$f:A\to\mathbb{R}$ **一致连续** (uniformly continuous): $\forall\varepsilon>0$, $\exists\delta>0$, 使得凡 $x,y\in A$ 且 $|x-y|<\delta$, 就有 $|f(x)-f(y)|<\varepsilon$.

与点态连续的差别: 这个 $\delta$ 只依赖 $\varepsilon$ (和函数, 定义域), 不依赖点.

### Exercise 6.2 (一致连续 $\Rightarrow$ 连续)

**题目.** 一致连续的 $f:A\to\mathbb{R}$ 在 $A$ 上连续.

**解析.** 固定 $c\in A$. 任给 $\varepsilon>0$, 取一致连续的 $\delta$. 若 $x\in A$ 且 $|x-c|<\delta$, 把定义里的一对点取成 $(x,c)$, 得到 $|f(x)-f(c)|<\varepsilon$. 这就是在 $c$ 连续. $c$ 任意, 故在 $A$ 上连续.

### Exercise 6.3 (为何叫 uniform)

**解析.** 点态连续是: $\forall c\,\forall\varepsilon\,\exists\delta(\varepsilon,c)$. $\delta$ 可以随点变, 陡的地方要更小的 $\delta$.

一致连续是: $\forall\varepsilon\,\exists\delta(\varepsilon)\,\forall x,y$. 量词 $\exists\delta$ 提到了所有点的前面, 同一个 $\delta$ 对定义域里每一对点同时有效. Uniform 就是 "$\delta$ 对点是均匀的".

Example 6.4(2) 里 $x^2$ 在远处越来越陡, 任何固定的 $\delta$ 都会在足够远处产生超过 $\varepsilon$ 的函数差. 那就是不一致.

### Example 6.4

**(1)** $f(x)=x$ 在 $\mathbb{R}$ 上一致连续.

对 $\varepsilon>0$ 取 $\delta=\varepsilon$. 则 $|x-y|<\delta$ 推出 $|f(x)-f(y)|=|x-y|<\varepsilon$. $\delta$ 与点无关.

**(2)** $f(x)=x^2$ 在 $\mathbb{R}$ 上不一致连续.

用 Exercise 6.7 的精神直接否定定义. 取 $\varepsilon_0=1$. 对任意 $\delta>0$, 令
$$
x=\frac1\delta,\qquad y=\frac1\delta+\frac\delta2.
$$
则 $|x-y|=\delta/2<\delta$, 但是
$$
\begin{align*}
|f(x)-f(y)|
&=|x-y|\,|x+y|\\
&=\frac\delta2\left(\frac2\delta+\frac\delta2\right)\\
&=1+\frac{\delta^2}{4}>1.
\end{align*}
$$
每个 $\delta$ 都有一对点靠得很近, 函数值却相差超过 $1$. 故不一致连续.

(在每个闭有界区间上 $x^2$ 仍然一致连续, 见 Theorem 6.8 与 Example 6.9(a). 坏的是定义域无界而且斜率 unbounded.)

**(3)** 
$$
f(x)=\begin{cases}1,&x>0,\\-1,&x\le 0.\end{cases}
$$
$f$ 在 $0$ 间断 (左右极限 $1$ 与 $-1$). Exercise 6.2 的逆否: 不一致连续.

### Exercise 6.5 (把 $x^2$ 的失败画出来)

**解析.** 横轴上取相距 $\delta/2$ 的两点, 都放在 $1/\delta$ 附近. 那里切线斜率大约是 $2x=2/\delta$, 所以函数值的差大约是
$$
\text{斜率}\times\frac\delta2\approx\frac2\delta\cdot\frac\delta2=1,
$$
计算上还多出 $\delta^2/4$. 图像是开口向上的抛物线: 越往右, 同样的水平间距对应越长的竖直间距. 一致连续要求竖直间距能被一个只看 $\varepsilon$ 的水平 $\delta$ 压住; 抛物线做不到, 因为斜率没有全局上界.

### Exercise 6.6 (一致连续对加法封闭)

**题目.** $f,g:A\to\mathbb{R}$ 都一致连续. 证明 $f+g$ 一致连续.

**解析.** 任给 $\varepsilon>0$. 取 $\delta_1$ 使 $|x-y|<\delta_1$ 时 $|f(x)-f(y)|<\varepsilon/2$. 取 $\delta_2$ 使 $|x-y|<\delta_2$ 时 $|g(x)-g(y)|<\varepsilon/2$. 令 $\delta=\min(\delta_1,\delta_2)$. 则 $|x-y|<\delta$ 时
$$
|(f+g)(x)-(f+g)(y)|\le|f(x)-f(y)|+|g(x)-g(y)|<\varepsilon.
$$

课件紧接着指出: 乘积不必保持一致连续. Example 6.4(1)(2) 就是例子的前半 ($x$ 一致连续, $x\cdot x=x^2$ 不是). Example 6.19(2) 是 $x$ 与 $\sin x$ 的乘积.

### Exercise 6.7 (不一致连续的序列准则)

**题目.** 下列三者等价:

1. $f$ 在 $A$ 上不一致连续;
2. 存在 $\varepsilon_0>0$, 使对任意 $\delta>0$, 存在 $x_\delta,y_\delta\in A$, $|x_\delta-y_\delta|<\delta$ 且 $|f(x_\delta)-f(y_\delta)|\ge\varepsilon_0$;
3. 存在 $\varepsilon_0>0$ 与 $A$ 中序列 $(x_n),(y_n)$, 使 $x_n-y_n\to 0$, 但对所有 $n$ 有 $|f(x_n)-f(y_n)|\ge\varepsilon_0$.

**解析.**

**(1)$\Rightarrow$(2).** (2) 就是 Definition 6.1 的否定: 存在一个 $\varepsilon_0$, 没有任何 $\delta$ 能对所有接近的点对把函数差压到 $\varepsilon_0$ 以下.

**(2)$\Rightarrow$(3).** 对每个 $n$, 取 $\delta=1/n$, 得到 $x_n,y_n\in A$ 使 $|x_n-y_n|<1/n$ 且 $|f(x_n)-f(y_n)|\ge\varepsilon_0$. 于是 $x_n-y_n\to 0$.

**(3)$\Rightarrow$(1).** 反证: 若 $f$ 一致连续, 对 $\varepsilon_0$ 取 $\delta>0$. 因为 $x_n-y_n\to 0$, 存在 $N$ 使 $n>N$ 时 $|x_n-y_n|<\delta$, 从而 $|f(x_n)-f(y_n)|<\varepsilon_0$. 与 (3) 矛盾.

证 "不一致" 时优先造 (3) 的两条序列. Example 6.4(2) 就是对每个 $\delta$ 造一对点, 属于 (2).

### Theorem 6.8 (闭有界区间上连续 $\Rightarrow$ 一致连续)

$I$ 闭有界, $f:I\to\mathbb{R}$ 连续. 则 $f$ 在 $I$ 上一致连续.

**证明.** 反证. 设不一致连续. Exercise 6.7(3): 存在 $\varepsilon_0>0$ 与 $x_n,y_n\in I$ 使 $x_n-y_n\to 0$, 且 $|f(x_n)-f(y_n)|\ge\varepsilon_0$.

$(x_n)$ 有界, Bolzano-Weierstrass 给出 $x_{n_k}\to z$. $I$ 闭, 故 $z\in I$. 又
$$
|y_{n_k}-z|\le|y_{n_k}-x_{n_k}|+|x_{n_k}-z|\to 0,
$$
所以 $y_{n_k}\to z$.

$f$ 在 $z$ 连续: $f(x_{n_k})\to f(z)$, $f(y_{n_k})\to f(z)$, 因此 $|f(x_{n_k})-f(y_{n_k})|\to 0$. 这与差的绝对值始终 $\ge\varepsilon_0$ 矛盾.

### Example 6.9 (直接引用 Theorem 6.8)

下列函数的定义域都是闭有界区间, 且函数在其上连续, 故一致连续.

**(a)** $f:[1,2]\to\mathbb{R}$, $f(x)=x^2$. 多项式连续. 对比 Example 6.4(2): 同一个公式在 $\mathbb{R}$ 上不一致, 在 $[1,2]$ 上一致. 差别在定义域.

**(b)** $f:[0,100]\to\mathbb{R}$, $f(x)=\sin x/(x^2+1)$. 分子连续, 分母是永不为 $0$ 的多项式, Example 3.1 给出 $f$ 连续. Theorem 6.8 适用.

**(c)** $f:[2,10]\to\mathbb{R}$, $f(x)=\sin(1/x)$. 在 $[2,10]$ 上 $1/x$ 连续且值落在 $[1/10,1/2]$, $\sin$ 连续, 复合连续. 定义域闭有界, 故一致连续. 若把左端点改到 $0$, 结论会失败, 见 Example 6.19(1).

### Exercise 6.10 ($1/(1+x^2)$ 在无界区间上仍一致连续)

**题目.** $f:[0,\infty)\to\mathbb{R}$, $f(x)=1/(1+x^2)$. 证明一致连续.

**解析.** Theorem 6.8 不能直接用, 定义域不是有界的. 改证 Lipschitz (下面 Theorem 6.16 就会推出一致连续; 这里把 $\delta$ 写出来, 不必提前引用).

$$
|f(x)-f(y)|=\frac{|x^2-y^2|}{(1+x^2)(1+y^2)}=\frac{|x-y|\,|x+y|}{(1+x^2)(1+y^2)}.
$$
由 $1+t^2\ge 2|t|$ (即 $(1-|t|)^2\ge 0$),
$$
\frac{|t|}{1+t^2}\le\frac12.
$$
因此
$$
\begin{align*}
\frac{|x+y|}{(1+x^2)(1+y^2)}
&\le\frac{|x|}{(1+x^2)(1+y^2)}+\frac{|y|}{(1+x^2)(1+y^2)}\\
&\le\frac{|x|}{1+x^2}+\frac{|y|}{1+y^2}\\
&\le\frac12+\frac12=1.
\end{align*}
$$
故 $|f(x)-f(y)|\le|x-y|$. 对 $\varepsilon>0$ 取 $\delta=\varepsilon$. 则 $|x-y|<\delta$ 推出 $|f(x)-f(y)|<\varepsilon$.

图像在远处变平, 斜率有全局上界, 所以无界定义域并不妨碍一致连续.

### Exercise 6.11 (连续周期函数一致连续)

**题目.** $f:\mathbb{R}\to\mathbb{R}$ 连续, 且存在 $T>0$ 使 $f(x+T)=f(x)$ 对所有 $x$. 证明 $f$ 一致连续.

**解析.** $f$ 在闭有界区间 $[0,2T]$ 上连续, Theorem 6.8 给出它在 $[0,2T]$ 上一致连续. 对 $\varepsilon>0$, 取该区间上的 $\delta$, 并且把 $\delta$ 缩小到 $\delta<T$ (若原来的 $\delta$ 已经 $<T$ 就不动).

设 $x,y\in\mathbb{R}$, $|x-y|<\delta$. 取整数 $n$ 使 $x'=x-nT\in[0,T)$. 令 $y'=y-nT$. 则 $|x'-y'|=|x-y|<\delta<T$, 所以
$$
y'\in(x'-T,x'+T)\subset(-T,2T).
$$

- 若 $y'\ge 0$, 则 $x',y'\in[0,2T)$.
- 若 $y'<0$, 改用 $x'':=x-(n-1)T=x'+T\in[T,2T)$ 与 $y'':=y-(n-1)T=y'+T\in(0,T)$. 仍有 $|x''-y''|=|x-y|<\delta$, 且两点都在 $[0,2T]$ 中.

周期性给出 $f(x)=f(x')$ (或 $f(x'')$), $f(y)=f(y')$ (或 $f(y'')$). $[0,2T]$ 上的一致连续因此推出 $|f(x)-f(y)|<\varepsilon$.

$\delta$ 不依赖 $x,y$. 故 $f$ 在 $\mathbb{R}$ 上一致连续.

($\sin$ 是特例: $|\sin x-\sin y|\le|x-y|$, 甚至是 Lipschitz. 这题不要求 Lipschitz, 只要求连续加周期.)

### Definition 6.12 (Lipschitz)

存在 $K>0$, 使对所有 $x,y\in A$,
$$
|f(x)-f(y)|\le K|x-y|.
$$
这样的 $f$ 称为 Lipschitz 函数, $K$ 是一个 Lipschitz 常数.

### Exercise 6.13 (斜率解释)

**解析.** $x\neq y$ 时
$$
\left|\frac{f(x)-f(y)}{x-y}\right|\le K.
$$
左边是图像上两点 $(x,f(x))$ 与 $(y,f(y))$ 连线的斜率绝对值. Lipschitz 就是: 所有弦的斜率都被同一个 $K$ 压住, 图像不能任意陡.

$\sqrt{x}$ 在 $0$ 附近的弦斜率 $1/\sqrt{x}$ 可以任意大, 所以在含 $0$ 的区间上不是 Lipschitz (Example 6.15), 尽管在 $[0,2]$ 上仍然一致连续 (Example 6.17).

### Example 6.14 ($\sqrt{x}$ 在 $[1,\infty)$ 上是 Lipschitz)

$f:[1,\infty)\to\mathbb{R}$, $f(x)=\sqrt{x}$. 对 $x,y\ge 1$,
$$
|\sqrt{x}-\sqrt{y}|=\frac{|x-y|}{\sqrt{x}+\sqrt{y}}.
$$
分母 $\ge 1+1=2$, 所以
$$
|\sqrt{x}-\sqrt{y}|\le\frac12|x-y|.
$$
Lipschitz 常数可取 $K=1/2$.

### Example 6.15 ($\sqrt{x}$ 在 $[0,2]$ 上不是 Lipschitz)

$g:[0,2]\to\mathbb{R}$, $g(x)=\sqrt{x}$. 反证: 若存在 $K>0$ 使对所有 $x,y\in[0,2]$ 有 $|\sqrt{x}-\sqrt{y}|\le K|x-y|$. 取 $x=0$, $y=t\in(0,2]$, 则 $\sqrt{t}\le Kt$, 即
$$
\frac1{\sqrt{t}}\le K.
$$
令 $t\to 0+$, 左边 $\to+\infty$, 不可能有上界 $K$. 故不是 Lipschitz.

### Theorem 6.16 (Lipschitz $\Rightarrow$ 一致连续)

$f:A\to\mathbb{R}$ 是 Lipschitz. 则 $f$ 一致连续.

**证明.** 存在 $K>0$ 使 $|f(x)-f(y)|\le K|x-y|$. 对 $\varepsilon>0$ 取 $\delta=\varepsilon/K$. 当 $|x-y|<\delta$ 时
$$
|f(x)-f(y)|\le K|x-y|<K\cdot\frac\varepsilon K=\varepsilon.
$$

### Example 6.17 (一致连续可以不是 Lipschitz)

$f:[0,2]\to\mathbb{R}$, $f(x)=\sqrt{x}$.

- 不是 Lipschitz: Example 6.15 的论证在 $[0,2]$ 上原样成立.
- 是一致连续: $[0,2]$ 闭有界, $\sqrt{x}=x^{1/2}$ 在其上连续 (课件 Remark), Theorem 6.8 适用.

因此 Lipschitz 是一致连续的充分条件, 不是必要条件.

### Theorem 6.18 (一致连续把 Cauchy 序列映成 Cauchy 序列)

$f:A\to\mathbb{R}$ 一致连续. 若 $(x_n)$ 是 $A$ 中的 Cauchy 序列, 则 $(f(x_n))$ 是 $\mathbb{R}$ 中的 Cauchy 序列.

**证明.** 任给 $\varepsilon>0$. 取一致连续的 $\delta>0$. $(x_n)$ 是 Cauchy, 故存在 $N$ 使 $n,m>N$ 时 $|x_n-x_m|<\delta$. 于是 $|f(x_n)-f(x_m)|<\varepsilon$.

点态连续不够: $f$ 在每个 $x_n$ 连续只给出依赖 $x_n$ 的 $\delta$, 不能同时控制所有靠得很近的下标对.

### Example 6.19

**(1)** $f(x)=\sin(1/x)$, $x\neq 0$. 对任意 $b>0$, $f$ 在 $(0,b]$ 上不一致连续.

**解析 (序列).** 取
$$
x_n=\frac{1}{\pi/2+2\pi n},\qquad y_n=\frac{1}{3\pi/2+2\pi n}.
$$
$n$ 足够大时两点都在 $(0,b]$ 中, 且 $x_n\to 0$, $y_n\to 0$, 所以 $x_n-y_n\to 0$. 但是 $f(x_n)=\sin(\pi/2+2\pi n)=1$, $f(y_n)=\sin(3\pi/2+2\pi n)=-1$, 差的绝对值恒为 $2$. Exercise 6.7(3) 说明不一致连续. $\varepsilon_0$ 可取 $2$ (或 $1$).

**(2)** $f(x)=x$, $g(x)=\sin x$. 证明乘积 $h(x)=x\sin x$ 在 $\mathbb{R}$ 上不一致连续.

**解析.** $f$ 一致连续 (Example 6.4(1)). $g$ 也一致连续: $|\sin x-\sin y|\le|x-y|$ (Example 3.1(c) 的同一估计), 所以是 Lipschitz, 再由 Theorem 6.16. 但乘积不是.

取 $y_n=2\pi n$, $x_n=2\pi n+1/n$. 则 $x_n-y_n=1/n\to 0$, $h(y_n)=0$, 并且
$$
h(x_n)=x_n\sin\frac1n.
$$
$\sin(1/n)\sim 1/n$, $x_n\sim 2\pi n$, 所以
$$
h(x_n)=x_n\sin\frac1n\to 2\pi\neq 0.
$$
(严格地: $\sin\theta/\theta\to 1$ 当 $\theta\to 0$, 故 $n\sin(1/n)\to 1$, 从而 $x_n\sin(1/n)=(2\pi n+1/n)\sin(1/n)\to 2\pi$.) 因此对大 $n$, $|h(x_n)-h(y_n)|>1$. Exercise 6.7 适用, $\varepsilon_0=1$.

这就是 Exercise 6.6 后面那句警告的具体例子: 两个一致连续函数的乘积可以不一致连续.

### Theorem 6.20 (开区间上一致连续 $\Leftrightarrow$ 两端单侧极限存在)

$f:(a,b)\to\mathbb{R}$ 连续. 则 $f$ 在 $(a,b)$ 上一致连续 $\Leftrightarrow$ 两个单侧极限
$$
\lim_{x\to a+}f(x),\qquad\lim_{x\to b-}f(x)
$$
都存在 (有限).

**证明.**

($\Rightarrow$ 的逆, 即极限存在 $\Rightarrow$ 一致连续.) 设
$$
L_a=\lim_{x\to a+}f,\qquad L_b=\lim_{x\to b-}f.
$$
定义 $\widetilde f:[a,b]\to\mathbb{R}$,
$$
\widetilde f(a)=L_a,\quad \widetilde f(x)=f(x)\ (x\in(a,b)),\quad \widetilde f(b)=L_b.
$$
则 $\widetilde f$ 在 $[a,b]$ 上连续 (端点用单侧极限的定义, 内部用 $f$ 的连续). Theorem 6.8: $\widetilde f$ 在 $[a,b]$ 上一致连续. 限制到 $(a,b)$ 后, 同一个 $\delta$ 仍然可用, 故 $f$ 一致连续.

($\Rightarrow$) 设 $f$ 一致连续. 取 $(a,b)$ 中任意序列 $u_n\to a$. 收敛序列是 Cauchy, Theorem 6.18 给出 $(f(u_n))$ 是 Cauchy, 因而在 $\mathbb{R}$ 中收敛.

再取另一序列 $x_n\to a$, $x_n\in(a,b)$. 则 $x_n-u_n\to 0$. 一致连续推出 $f(x_n)-f(u_n)\to 0$ (对 $\varepsilon$ 取 $\delta$, 最终 $|x_n-u_n|<\delta$). 所以 $f(x_n)$ 与 $f(u_n)$ 有同一极限. 极限不依赖逼近 $a$ 的序列, 函数极限的序列准则给出 $\lim_{x\to a+}f$ 存在. $b$ 端同样.

### Exercise 6.21 (用 Theorem 6.20 重读 Example 6.19)

**解析.**

**(1)** $f(x)=\sin(1/x)$ 在 $(0,b]$ 上. 为套进 Theorem 6.20, 看成开区间 $(0,b)$ 再加右端点; 右端点处 $f$ 连续, 所以 $\lim_{x\to b-}f(x)=f(b)$ 存在. 左端 $\lim_{x\to 0+}\sin(1/x)$ 不存在: Example 6.19(1) 的两条序列都趋于 $0$, 函数值分别趋于 $1$ 和 $-1$. Theorem 6.20 的条件失败, 因此在 $(0,b)$ 上不一致连续, 在 $(0,b]$ 上也不一致连续 (否则限制到 $(0,b)$ 仍一致连续).

**(2)** $x\sin x$ 的定义域是 $\mathbb{R}$, 不是有限开区间 $(a,b)$. Theorem 6.20 **不能**用来判断它. Example 6.19(2) 必须用序列准则 Exercise 6.7. 这题的第二部分是在提醒: 6.20 的区间必须是有限开区间, 不能随便套到 $\mathbb{R}$ 上.

### Exercise 6.22 ($x\sin(1/x)$ 在 $(0,b)$ 上一致连续)

**题目.** $b>0$, $g(x)=x\sin(1/x)$, $x\in(0,b)$. 说明 $g$ 在 $(0,b)$ 上一致连续.

**解析.** 与 Example 1.10 相同的夹逼: $|g(x)|\le x$, 所以
$$
\lim_{x\to 0+}g(x)=0.
$$
右端 $g$ 在 $b$ 附近是连续函数的复合 ($\sin$ 与 $1/x$ 在 $x=b\neq 0$ 都没问题), 故
$$
\lim_{x\to b-}g(x)=b\sin\frac1b
$$
存在. Theorem 6.20 直接给出 $g$ 在 $(0,b)$ 上一致连续.

延拓写法 (与定理证明同一件事): 定义 $\widetilde g(0)=0$, $\widetilde g(b)=b\sin(1/b)$, 中间等于 $g$. 则 $\widetilde g$ 在 $[0,b]$ 上连续, Theorem 6.8 给出一致连续, 再限制回 $(0,b)$.

对比 Example 6.19(1): 多乘的因子 $x$ 把震荡振幅压到 $0$, 左极限出现了, 一致连续就恢复了.

### Exercise 6.23 (判断一致连续)

**题目.** 判断并简要说明:

1. $f:[0,\pi/4]\to\mathbb{R}$, $f(x)=\tan x$
2. $g:[\pi/4,\pi/2)\to\mathbb{R}$, $g(x)=\tan x$
3. $h:\mathbb{R}\to\mathbb{R}$, $h(x)=1/(2+\cos x)$

**解析.**

**(1) 是.** $[0,\pi/4]$ 闭有界. 在该区间上 $\cos x\ge\cos(\pi/4)=\sqrt2/2>0$, 所以 $\tan x=\sin x/\cos x$ 连续. Theorem 6.8.

**(2) 不是.** 定义域是半开的. 
$$
\lim_{x\to(\pi/2)-}\tan x=+\infty,
$$
有限极限不存在. 把区间写成 $(\pi/4,\pi/2)$ 再用 Theorem 6.20: 右端极限不存在, 故在 $(\pi/4,\pi/2)$ 上不一致连续. 若在更大的 $[\pi/4,\pi/2)$ 上一致连续, 限制后仍一致连续, 矛盾.

序列写法: 令 $x_n=\pi/2-1/n$, $y_n=\pi/2-2/n$. $n$ 大时两点都在 $[\pi/4,\pi/2)$ 中, $|x_n-y_n|=1/n\to 0$, 但 $\tan x_n-\tan y_n\to+\infty$.

**(3) 是.** $2+\cos x\ge 1>0$, 所以 $h$ 在 $\mathbb{R}$ 上连续. 又 $h(x+2\pi)=h(x)$, 周期 $2\pi$. Exercise 6.11 给出一致连续.

也可以不引用周期定理: $|\cos'|\le 1$, 商的导数有界, 所以 Lipschitz. 课件这条路径用周期更贴本节.

---

## 7. 对照: 连续 vs 一致连续

| 函数 | 定义域 | 连续 | 一致连续 | 依据 |
|---|---|---|---|---|
| $x$ | $\mathbb{R}$ | 是 | 是 | Example 6.4(1) |
| $x^2$ | $\mathbb{R}$ | 是 | 否 | Example 6.4(2) |
| $x^2$ | $[1,2]$ | 是 | 是 | Example 6.9(a) |
| $1/x$ | $(0,1]$ | 是 | 否 | 同 Exercise 4.5 的爆破; 0 处极限不存在, Theorem 6.20 |
| $\sin(1/x)$ | $(0,b]$ | 是 | 否 | Example 6.19(1) |
| $x\sin(1/x)$ | $(0,b)$ | 是 | 是 | Exercise 6.22 |
| $\sqrt{x}$ | $[0,2]$ | 是 | 是, 但非 Lipschitz | Example 6.17 |
| $\sqrt{x}$ | $[1,\infty)$ | 是 | 是, 且 Lipschitz | Example 6.14 |
| $\tan x$ | $[0,\pi/4]$ | 是 | 是 | Exercise 6.23(1) |
| $\tan x$ | $[\pi/4,\pi/2)$ | 是 | 否 | Exercise 6.23(2) |

Theorem 4.3 / 5.4 / 6.8 的共同假设是闭有界区间. 去掉闭或去掉有界, 三个结论都可以失败; 但一致连续本身不要求定义域有界 (周期函数, $1/(1+x^2)$).
