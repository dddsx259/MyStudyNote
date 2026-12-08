# Chapter 4 Differentiation: 讲义

- **来源**: `Lec/Lec10 chapter4 differentiation.pdf` (14 页; Chan; Fall 2026)
- **课程**: MATH2241 Introduction to Mathematical Analysis
- **前承**: Ch3 连续 / 一致连续 / 闭区间极值与介值
- **范围**: 导数定义; 可微 ⇒ 连续; 四则与链式法则; 相对极值; Rolle / MVT; 单调; 一阶导数检验; Darboux; Taylor
- **用法**: 下面每个 Example / Exercise 都按 PDF 顺序给出完整解析. 非定义公式/定理均附 **证明** 或 **证明思路**.

---

## 0. 本章目标 (Goal)

1. 导数的定义 (Definition of derivatives)
2. 基本性质与链式法则 (Basic properties and Chain Rule)
3. 用导数刻画相对极值 (Relative extrema via derivatives)
4. 中值定理及其应用 (The Mean Value Theorem and applications)
5. Taylor 定理及其应用 (Taylor's Theorem and applications)

参考书: Bartle–Sherbert (4ed); Ross (2ed).

---

## 1. The Derivative (导数)

### 1.1 Definition of the derivative

### Definition 1.1

设 $I\subset\mathbb{R}$ 为区间, $f:I\to\mathbb{R}$, $c\in I$.

1. 称实数 $L$ 为 $f$ 在 $c$ 的**导数** (derivative of $f$ at $c$): 若对任意 $\varepsilon>0$, 存在 $\delta>0$, 使得凡 $x\in I$ 且 $0<|x-c|<\delta$, 有
   $$
   \Bigl|\frac{f(x)-f(c)}{x-c}-L\Bigr|<\varepsilon.
   $$
   此时称 $f$ 在 $x=c$ **可微** (differentiable at $c$), 记 $f'(c)=L$.
2. 等价地, $f$ 在 $c$ 的导数为 $L$ 当且仅当极限
   $$
   L=\lim_{x\to c}\frac{f(x)-f(c)}{x-c}
   $$
   存在 (有限).

(差商极限即导数; 定义要求 $c$ 是 $I$ 的聚点才有意义, 区间内点自动满足.)

### Exercise 1.2 (用极限定义求 $0$ 处导数)

**题目.** 用极限定义求下列函数在 $0$ 的导数:

1. $f(x)=x$
2. $f(x)=x^3$

**解析.**

(1)
$$
\lim_{x\to 0}\frac{f(x)-f(0)}{x-0}=\lim_{x\to 0}\frac{x}{x}=1.
$$
故 $f'(0)=1$.

(2)
$$
\lim_{x\to 0}\frac{x^3-0}{x}=\lim_{x\to 0}x^2=0.
$$
故 $f'(0)=0$.

### 1.2 Continuity of a differentiable function

### Theorem 1.3 (differentiable $\Rightarrow$ continuous / 可微 ⇒ 连续)

**假设.** $f:I\to\mathbb{R}$ 在 $c$ 可微.

**结论.** $f$ 在 $c$ 连续.

**证明.** 对 $x\in I$, $x\neq c$,
$$
f(x)=\frac{f(x)-f(c)}{x-c}\cdot(x-c)+f(c).
$$
右边三个极限 $\lim_{x\to c}\frac{f(x)-f(c)}{x-c}=f'(c)$, $\lim_{x\to c}(x-c)=0$, $\lim_{x\to c}f(c)=f(c)$ 都存在, 故
$$
\lim_{x\to c}f(x)=f'(c)\cdot 0+f(c)=f(c).
$$
因此 $f$ 在 $c$ 连续.

### Example 1.4 (间断 ⇒ 不可微)

设
$$
f(x)=\begin{cases}1,& x\ge 1,\\ 0,& x<1.\end{cases}
$$
$f$ 在 $x=1$ 不连续, 由 Theorem 1.3 的逆否, $f$ 在 $x=1$ 不可微.

### Example 1.5 (连续不必可微: $|x|$)

$f(x)=|x|$ 在 $\mathbb{R}$ 连续 (Ch3), 但
$$
\frac{f(x)-f(0)}{x}=\frac{|x|}{x}=\begin{cases}1,& x>0,\\ -1,& x<0,\end{cases}
$$
故 $\lim_{x\to 0}\frac{f(x)-f(0)}{x}$ 不存在, $f$ 在 $0$ 不可微.

### 1.3 Useful derivatives (常用导数, 课件直接引用)

以下导数在课件中作为已知使用 (不逐一严格证明可微性):

1. $f(x)=b$ (常数) $\Rightarrow$ $f'(x)=0$.
2. $f(x)=x^n$ ($n\in\mathbb{Z}$, $n\neq 0$) $\Rightarrow$ $f'(x)=nx^{n-1}$ (在有定义处). 有理幂见 Exercise 2.7.
3. $(\sin x)'=\cos x$.
4. $(\cos x)'=-\sin x$.
5. $(e^x)'=e^x$.
6. $f:(0,\infty)\to\mathbb{R}$, $f(x)=\ln x$ $\Rightarrow$ $f'(x)=1/x$.

### 1.4 More examples

### Exercise 1.6 (在 $0$ 处可微性)

**题目.** 判断下列函数在 $x=0$ 是否可微:

1. $f(x)=x|x|$
2. $f(x)=e^{|x|}$

**解析.**

(1) 当 $x\neq 0$,
$$
\frac{f(x)-f(0)}{x}=\frac{x|x|}{x}=|x|.
$$
故 $\lim_{x\to 0}\frac{f(x)-f(0)}{x}=\lim_{x\to 0}|x|=0$. 因此 $f'(0)=0$, 可微.

(也可写 $f(x)=x^2$ ($x\ge 0$), $f(x)=-x^2$ ($x<0$), 左右导数都是 $0$.)

(2)
$$
\frac{f(x)-f(0)}{x}=\frac{e^{|x|}-1}{x}.
$$
右极限: $x\to 0^+$ 时 $\frac{e^x-1}{x}\to 1$ (因 $(e^x)'|_{x=0}=e^0=1$).

左极限: $x\to 0^-$ 时令 $t=-x\to 0^+$,
$$
\frac{e^{|x|}-1}{x}=\frac{e^t-1}{-t}=-\frac{e^t-1}{t}\to -1.
$$
左右极限不等, 故不可微.

### Exercise 1.7 (有理/无理分段)

**题目.** 定义
$$
f(x)=\begin{cases}x^2,& x\in\mathbb{Q},\\ 0,& x\notin\mathbb{Q}.\end{cases}
$$
求 $f$ 的可微点; 若可微则求 $f'(c)$.

**解析.**

先看连续性 (可微的必要条件). 若 $c\neq 0$:

- 取有理列 $r_n\to c$, 则 $f(r_n)=r_n^2\to c^2$;
- 取无理列 $s_n\to c$, 则 $f(s_n)=0\to 0$.

若 $c\neq 0$ 则 $c^2\neq 0$, 故 $f$ 在 $c$ 不连续, 因而不可微.

若 $c=0$: 对任意 $x$, $|f(x)|\le x^2$, 故 $|f(x)-f(0)|\le x^2\to 0$, 连续. 且
$$
\Bigl|\frac{f(x)-f(0)}{x}\Bigr|=\Bigl|\frac{f(x)}{x}\Bigr|\le|x|\to 0,
$$
故 $f'(0)=0$.

**结论.** $f$ 仅在 $0$ 可微, 且 $f'(0)=0$.

---

## 2. Basic Properties of Differentiable Functions

### 2.1 Basic properties

### Theorem 2.1 (四则运算法则)

**假设.** $I\subset\mathbb{R}$ 为区间, $c\in I$, $f,g:I\to\mathbb{R}$ 在 $c$ 可微.

**结论.**

(a) 对 $\alpha\in\mathbb{R}$, $\alpha f$ 在 $c$ 可微, $(\alpha f)'(c)=\alpha f'(c)$.

(b) $f+g$ 在 $c$ 可微, $(f+g)'(c)=f'(c)+g'(c)$.

(c) $fg$ 在 $c$ 可微, $(fg)'(c)=f(c)g'(c)+f'(c)g(c)$ (**乘积法则** / product rule).

(d) 若 $g(c)\neq 0$, 则 $f/g$ 在 $c$ 可微, 且
$$
\Bigl(\frac{f}{g}\Bigr)'(c)=\frac{f'(c)g(c)-f(c)g'(c)}{g(c)^2}.
$$

**证明.**

(a)(b) 由定义直接验证差商极限即可 (线性).

(c) 拆差:
$$
\frac{f(x)g(x)-f(c)g(c)}{x-c}
=\frac{f(x)-f(c)}{x-c}\,g(x)+f(c)\,\frac{g(x)-g(c)}{x-c}.
$$
因 $g$ 可微故连续 (Thm 1.3), $g(x)\to g(c)$. 取极限得 $f'(c)g(c)+f(c)g'(c)$.

(课件写法把 $g(x)$ 放在第一项, 等价.)

(d)
$$
\frac{\frac{f(x)}{g(x)}-\frac{f(c)}{g(c)}}{x-c}
=\frac{f(x)g(c)-f(c)g(x)}{g(x)g(c)(x-c)}
=\frac{g(c)\frac{f(x)-f(c)}{x-c}-f(c)\frac{g(x)-g(c)}{x-c}}{g(x)g(c)}.
$$
$g$ 连续且 $g(c)\neq 0$ $\Rightarrow$ 分母 $\to g(c)^2\neq 0$. 取极限即得公式.

### Exercise 2.2 (Leibniz's formula / Leibniz 公式)

**题目.** 记 $f^{(2)}(c)=(f')'(c)$, 归纳定义 $f^{(n)}$. 设 $f^{(k)}(c)$, $g^{(k)}(c)$ 对 $k=1,\ldots,n$ 都存在. 证明 $(fg)^{(n)}(c)$ 存在且
$$
(fg)^{(n)}(c)=\sum_{i=0}^{n}\binom{n}{i}f^{(n-i)}(c)\,g^{(i)}(c).
$$

**证明思路.** 对 $n$ 归纳.

- $n=1$: 即乘积法则.
- 假设对 $n$ 成立. 则
  $$
  (fg)^{(n+1)}=\bigl((fg)^{(n)}\bigr)'=\sum_{i=0}^{n}\binom{n}{i}\bigl(f^{(n-i)}g^{(i)}\bigr)'.
  $$
  对每一项用乘积法则, 再合并系数: $\binom{n}{i}+\binom{n}{i-1}=\binom{n+1}{i}$, 得 $n+1$ 情形.

### 2.2 Composition — The Chain Rule

### Theorem 2.3 (Carathéodory's Theorem / Carathéodory 定理)

**假设.** $f:I\to\mathbb{R}$, $c\in I$.

**结论.** $f$ 在 $c$ 可微 $\Leftrightarrow$ 存在 $\varphi:I\to\mathbb{R}$ 在 $c$ 连续, 且
$$
f(x)-f(c)=\varphi(x)(x-c)\quad(\forall x\in I).
$$
此时必有 $\varphi(c)=f'(c)$.

**证明.**

($\Rightarrow$) 若 $f'(c)$ 存在, 定义
$$
\varphi(x)=\begin{cases}
\dfrac{f(x)-f(c)}{x-c},& x\neq c,\\
f'(c),& x=c.
\end{cases}
$$
则 $\lim_{x\to c}\varphi(x)=f'(c)=\varphi(c)$, 故 $\varphi$ 在 $c$ 连续, 且 $f(x)-f(c)=\varphi(x)(x-c)$.

($\Leftarrow$) 若这样的 $\varphi$ 存在, 则对 $x\neq c$, $\frac{f(x)-f(c)}{x-c}=\varphi(x)$. $\varphi$ 在 $c$ 连续 $\Rightarrow$ 差商极限存在且等于 $\varphi(c)$. 故可微, $f'(c)=\varphi(c)$.

### Example 2.4 (显式 $\varphi$)

1. $f(x)=x^3$: $\varphi(x)=x^2+cx+c^2$.
2. $f(x)=x^n$: $\varphi(x)=x^{n-1}+cx^{n-2}+\cdots+c^{n-1}$.

(因式分解 $x^n-c^n=(x-c)\varphi(x)$.)

### Theorem 2.5 (Chain Rule / 链式法则)

**假设.** $I,J$ 为区间, $f:I\to\mathbb{R}$, $g:J\to\mathbb{R}$, $f(I)\subset J$. $f$ 在 $c$ 可微, $g$ 在 $f(c)$ 可微.

**结论.** $g\circ f$ 在 $c$ 可微, 且
$$
(g\circ f)'(c)=g'(f(c))\,f'(c).
$$

**证明.** 由 Carathéodory: 存在 $\psi$ 在 $c$ 连续, $f(x)-f(c)=\psi(x)(x-c)$; 存在 $\varphi$ 在 $f(c)$ 连续, $g(y)-g(f(c))=\varphi(y)(y-f(c))$.

代入 $y=f(x)$:
$$
g(f(x))-g(f(c))=\varphi(f(x))\,\psi(x)\,(x-c).
$$
故
$$
\lim_{x\to c}\frac{g(f(x))-g(f(c))}{x-c}=\lim_{x\to c}\varphi(f(x))\psi(x)=\varphi(f(c))\psi(c)=g'(f(c))f'(c),
$$
其中用到 $f$ 连续 (Thm 1.3) 与 $\varphi,\psi$ 连续.

### Exercise 2.6 (朴素链式证明的漏洞)

**题目.** 指出下列「证明」的问题, 并参考例子 $f(x)=x^2\sin(1/x)$ ($x\neq 0$), $f(0)=0$, $g(x)=x$:
$$
\lim_{x\to c}\frac{(g\circ f)(x)-(g\circ f)(c)}{x-c}
=\lim_{x\to c}\frac{(g\circ f)(x)-(g\circ f)(c)}{f(x)-f(c)}\cdot\frac{f(x)-f(c)}{x-c}
=g'(f(c))\,f'(c).
$$

**解析.** 问题在于: 当 $f(x)=f(c)$ 时, 第一项分母为 $0$, 差商拆分不合法. 即使极限存在, 也不能在「$f(x)=f(c)$ 的点」上写那个商.

对例子: $f$ 在 $0$ 可微且 $f'(0)=0$ (见 Exercise 2.8(b) 同类论证), $g'=1$, 故 $(g\circ f)'(0)$ 应为 $0$. 但 $f$ 在任意 $0$ 邻域内反复取到 $0$ (例如 $x_n=1/(n\pi)$), 所以「$\frac{g(f(x))-g(f(0))}{f(x)-f(0)}$」在这些点无定义. 朴素拆分在这些子列上失败; Carathéodory 写法避免除以 $f(x)-f(c)$.

### 2.3 More examples

### Exercise 2.7 (反函数导数与有理幂)

**题目.**

1. 设 $g\circ f(x)=x$, 且 $f,g$ 可微. 证明 $g'(f(x))f'(x)=1$.
2. 对 $m\in\mathbb{N}$, $f(x)=x^{1/m}$, 推出 $f'(x)=\dfrac{1}{m}x^{1/m-1}$.
3. 对 $n,m\in\mathbb{N}$, $h(x)=x^{n/m}$, 写出 $h'(x)$.

**解析.**

(1) 对恒等函数用链式法则: $(g\circ f)'(x)=1=g'(f(x))f'(x)$.

(2) 令 $g(y)=y^m$, 则 $g(f(x))=x$. 由 (1): $m\bigl(f(x)\bigr)^{m-1}f'(x)=1$, 即
$$
f'(x)=\frac{1}{m}\bigl(x^{1/m}\bigr)^{1-m}=\frac{1}{m}x^{1/m-1}
$$
(在 $x>0$, 或按定义域允许处).

(3) $h(x)=(x^{1/m})^n$, 链式法则:
$$
h'(x)=n\bigl(x^{1/m}\bigr)^{n-1}\cdot\frac{1}{m}x^{1/m-1}=\frac{n}{m}x^{n/m-1}.
$$

### Exercise 2.8 ($x\sin(1/x)$ 与 $x^2\sin(1/x)$)

**题目.**

(a)
$$
f(x)=\begin{cases}x\sin(1/x),& x\neq 0,\\ 0,& x=0\end{cases}
$$
已知连续, 且 $c\neq 0$ 时可微. $f$ 在 $0$ 可微吗?

(b)
$$
g(x)=\begin{cases}x^2\sin(1/x),& x\neq 0,\\ 0,& x=0.\end{cases}
$$
讨论 $g'$ 的连续性.

**解析.**

(a)
$$
\Bigl|\frac{f(x)-f(0)}{x}\Bigr|=\bigl|\sin(1/x)\bigr|\le 1,
$$
但 $\sin(1/x)$ 在 $0$ 附近不趋于 $0$ (取 $x_n=1/(\pi/2+2n\pi)$ 得差商 $=1$). 故极限不存在, **不可微**.

(更精确: 差商 $=\sin(1/x)$, 极限不存在.)

(b)
$$
\Bigl|\frac{g(x)-0}{x}\Bigr|=|x\sin(1/x)|\le|x|\to 0,
$$
故 $g'(0)=0$. 对 $x\neq 0$,
$$
g'(x)=2x\sin(1/x)-\cos(1/x)
$$
(乘积/链式). 当 $x\to 0$ 时 $2x\sin(1/x)\to 0$, 但 $-\cos(1/x)$ 振荡不趋于 $0=g'(0)$. 故 **$g'$ 在 $0$ 不连续** (但处处存在).

---

## 3. Relative Extrema (相对极值)

### Definition 3.1

设 $f:I\to\mathbb{R}$, $c\in I$.

1. **相对极大** (relative maximum) 于 $c$: 存在 $\delta>0$ 使对所有 $x\in I\cap(c-\delta,c+\delta)$ 有 $f(x)\le f(c)$.
2. **相对极小** (relative minimum) 于 $c$: 存在 $\delta>0$ 使 $f(x)\ge f(c)$ 在该交上.
3. **相对极值** (relative extremum): 相对极大或相对极小.

### Exercise 3.2 (绝对极大 ⇒ 相对极大)

**题目.** 证明绝对极大必是相对极大.

**解析.** 若 $f(c)\ge f(x)$ 对一切 $x\in I$, 则对任意 $\delta>0$, 在 $I\cap(c-\delta,c+\delta)$ 上同样 $f(x)\le f(c)$. 故为相对极大. (绝对极小同理.)

### Example 3.3

(1) $f:[0,6]\to\mathbb{R}$, $f(x)=-x^2+4x+5$.

$f'(x)=-2x+4=0$ $\Rightarrow$ $x=2$. $f''=-2<0$ (或看开口向下), $x=2$ 为相对 (且绝对) 极大. 端点: $f(0)=5$, $f(6)=-6+24+5=23$? 等等:
$f(0)=5$, $f(2)=-4+8+5=9$, $f(6)=-36+24+5=-7$.

相对极大: $x=2$ (内点). 相对极小: 端点 $x=6$ (在邻域交定义域上, 右侧无点, 左侧 $f$ 更大? 在 $[0,6]\cap(6-\delta,6+\delta)=[6-\delta,6]$ 上, 因开口向下且顶点在 $2$, 在 $[2,6]$ 上递减, 故 $f(6)$ 是该右端邻域上的最小, 确为相对极小. 同理 $x=0$ 为相对极小? 在 $[0,\delta)$ 上 $f$ 从 $5$ 增到接近 $9$, 故 $f(0)$ 是局部最小. 所以相对极小在 $0$ 与 $6$, 相对极大在 $2$.

(2) $f(x)=\sin x$: 相对极大于 $x=\pi/2+2k\pi$, 相对极小于 $x=3\pi/2+2k\pi$ ($k\in\mathbb{Z}$).

### Exercise 3.4 ($x\sin x$ 无穷多相对极大, 无绝对极大)

**题目.** $f:[0,\infty)\to\mathbb{R}$, $f(x)=x\sin x$. 证明有无穷多相对极大, 但无绝对极大.

**解析.**

- 无绝对极大: 在 $x_k=\pi/2+2k\pi$ ($k\ge 0$), $f(x_k)=x_k\to+\infty$, 故无上界, 更无绝对极大.
- 无穷多相对极大: 见 Exercise 3.7 (在每个 $(2k\pi+\pi/2,2k\pi+\pi)$ 内有临界点且为一阶检验下的局部极大). 直观: $f$ 在正峰附近振幅增大但仍局部回落.

### Interior point (内点) (讲义未单独编号)

$c\in A$ 称为 $A$ 的**内点** (interior point): 存在 $\delta>0$ 使 $(c-\delta,c+\delta)\subset A$. 例: $[0,1]$ 的内点恰为 $(0,1)$.

### Theorem 3.5 (相对极值 ⇒ 导数为零 / Fermat)

**假设.** $f:I\to\mathbb{R}$ 在 $c$ 有相对极值; $c$ 为 $I$ 的内点; $f$ 在 $c$ 可微.

**结论.** $f'(c)=0$.

**证明.** 只证相对极大 (相对极小对 $-f$ 或对称论证).

若 $f'(c)>0$, 则存在 $\delta>0$ 使当 $0<|x-c|<\delta$ 时 $\frac{f(x)-f(c)}{x-c}>0$. 取 $x\in(c,c+\delta)$ 得 $f(x)>f(c)$, 与相对极大矛盾.

若 $f'(c)<0$, 取 $x\in(c-\delta,c)$ 则分母负、差商负 $\Rightarrow$ $f(x)-f(c)>0$, 仍矛盾.

故 $f'(c)=0$.

### Example 3.6

$f:[0,5]\to\mathbb{R}$, $f(x)=x^2-8x+5$. 内点相对极小在 $4$: $f'(4)=0$. 在端点 $0$ 有绝对 (从而相对) 极大, 但 $0$ 非内点, Theorem 3.5 不适用.

### Exercise 3.7 (定位 $x\sin x$ 的相对极值)

**题目.** 说明如何定位 Exercise 3.4 的相对极大; 证明相对极大落在某些 $(2k\pi+\pi/2,2k\pi+\pi)$ ($k\ge 0$) 内的点, 相对极小落在某些 $(2k\pi+3\pi/2,2k\pi+2\pi)$ 内.

**解析.** $f'(x)=\sin x+x\cos x$. 令 $f'(x)=0$ $\Leftrightarrow$ $\tan x=-x$ (在 $\cos x\neq 0$ 处).

在 $(2k\pi+\pi/2,2k\pi+\pi)$ 内 $\tan$ 从 $-\infty$ 到 $0$, 与 $-x<0$ 必有交点 $c_k$. 在该区间左侧靠近 $\pi/2$ 时 $f$ 仍接近大正值后因 $\sin$ 变负而下降, 可用一阶检验: 在 $c_k$ 左侧 $f'>0$ / 右侧 $f'<0$ (对充分大 $k$ 或直接分析符号), 得相对极大. 相对极小区间类似 (第三、四象限对应区间).

### Example 3.8 (逆命题假: $x^3$)

$f(x)=x^3$: $f'(0)=0$ 但 $f$ 严格增, 无相对极值. 需额外条件 (一阶/二阶检验).

### Exercise 3.9 (重述与不可微极值)

**题目.**

1. 重述 Thm 3.5: 若相对极值在 $c$, 则要么不可微, 要么 $f'(c)=0$, 要么 $c$ 非内点.
2. 给出在 $0$ 相对极大但不可微的例子.

**解析.**

(1) 逆否/穷尽: 若 $c$ 内点且可微, 则必 $f'(c)=0$; 故相对极值时三者必居其一.

(2) $f(x)=-|x|$: 在 $0$ 有相对 (绝对) 极大 $0$, 但不可微 (同 Example 1.5).

---

## 4. The Mean Value Theorem (中值定理)

### Remark 4.1

下述定理常假设 $f$ 在 $[a,b]$ 连续, 在 $(a,b)$ 可微. 端点不可微但内部可微的例子见 Exercise 2.8(a) 型 (如在闭区间上适当延拓).

### Theorem 4.2 (Rolle's Theorem / Rolle 定理)

**假设.** $f:[a,b]\to\mathbb{R}$ 在 $[a,b]$ 连续, 在 $(a,b)$ 可微, 且 $f(a)=f(b)=0$.

**结论.** 存在 $c\in(a,b)$ 使 $f'(c)=0$.

**证明.** 若 $f$ 常数, 则 $f'\equiv 0$.

若 $f$ 非常数且在 $(a,b)$ 取正值: 由最大最小值定理, 绝对极大在某 $c\in(a,b)$ (因端点值为 $0$). $c$ 内点且可微 $\Rightarrow$ $f'(c)=0$ (Thm 3.5).

若从不取正值: 则 $-f$ 取正值, 得 $(-f)'(c)=0$ $\Rightarrow$ $f'(c)=0$.

### Theorem 4.3 (Mean Value Theorem / 中值定理, MVT)

**假设.** $f:[a,b]\to\mathbb{R}$ 在 $[a,b]$ 连续, 在 $(a,b)$ 可微.

**结论.** 存在 $c\in(a,b)$ 使
$$
f(b)-f(a)=f'(c)(b-a).
$$

**证明.** 定义
$$
\psi(x)=f(x)-f(a)-\frac{f(b)-f(a)}{b-a}(x-a).
$$
则 $\psi(a)=\psi(b)=0$, $\psi$ 满足 Rolle 假设. 故存在 $c\in(a,b)$ 使 $\psi'(c)=0$, 即
$$
f'(c)=\frac{f(b)-f(a)}{b-a}.
$$

### Exercise 4.4 (几何解释)

**题目.** 把 $\frac{f(b)-f(a)}{b-a}$ 解释为割线斜率, $f'(c)$ 解释为切线斜率.

**解析.** MVT 说: 存在一点, 切线平行于连接 $(a,f(a))$ 与 $(b,f(b))$ 的割线.

### Exercise 4.5 (Rolle 是 MVT 特例)

**题目.** 说明 Rolle 是 MVT 的特例.

**解析.** 若 $f(a)=f(b)=0$, 则 MVT 给出 $0=f'(c)(b-a)$ $\Rightarrow$ $f'(c)=0$. (更一般 $f(a)=f(b)$ 亦可.)

### Exercise 4.6 (不等式应用)

**题目.**

1. 用 MVT 证: 对任意 $x,y\in\mathbb{R}$, $|\sin x-\sin y|\le|x-y|$.
2. 用 MVT 证: 对 $x\in(0,\pi/2)$, $1<\dfrac{\tan x}{x}$.

**解析.**

(1) 若 $x=y$ 显然. 否则对 $[\min(x,y),\max(x,y)]$ 用 MVT: $\sin x-\sin y=\cos c\cdot(x-y)$, 故 $|\sin x-\sin y|=|\cos c||x-y|\le|x-y|$.

(2) 考虑 $g(t)=\sin t-t\cos t$ 在 $(0,\pi/2)$, 或直接对 $\sin$ 在 $[0,x]$: $\sin x-\sin 0=\cos c\cdot x$, 且 $c\in(0,x)\subset(0,\pi/2)$ $\Rightarrow$ $\cos c<\cos 0=1$ 且 $\cos c>0$, 故 $\sin x=x\cos c<x$. 又 $\tan x=\sin x/\cos x$, 需 $\tan x>x$ $\Leftrightarrow$ $\sin x>x\cos x$ (因 $\cos x>0$).

令 $h(x)=\sin x-x\cos x$. 则 $h(0)=0$, $h'(x)=x\sin x>0$ 于 $(0,\pi/2)$, 故 $h(x)>0$, 即 $\tan x>x$.

### Theorem 4.7 (zero derivative $\Rightarrow$ constant / 导数为零 ⇒ 常数)

**假设.** $f:[a,b]\to\mathbb{R}$ 在 $[a,b]$ 连续, 在 $(a,b)$ 可微, 且 $f'\equiv 0$ 于 $(a,b)$.

**结论.** $f$ 在 $[a,b]$ 上为常数.

**证明.** 对任意 $x\in(a,b]$, 在 $[a,x]$ 上用 MVT: $f(x)-f(a)=f'(c)(x-a)=0$. 故 $f(x)=f(a)$.

### Corollary 4.8 (导数相等 ⇒ 差为常数)

**假设.** $f,g:[a,b]\to\mathbb{R}$ 连续于 $[a,b]$, 可微于 $(a,b)$, 且 $f'=g'$ 于 $(a,b)$.

**结论.** 存在常数 $C$ 使 $f(x)=g(x)+C$.

**证明.** 对 $f-g$ 用 Theorem 4.7: $(f-g)'=0$ $\Rightarrow$ $f-g$ 为常数.

---

## 5. More applications of the MVT (单调与极值)

### 5.1 Increasing and decreasing functions

**定义 (课件叙述).** $f:I\to\mathbb{R}$ **递增** (increasing): $x_1<x_2$ $\Rightarrow$ $f(x_1)\le f(x_2)$. **递减** (decreasing): $-f$ 递增. (即非严格单调.)

### Theorem 5.1 (导数符号与单调)

**假设.** $f:[a,b]\to\mathbb{R}$ 连续于 $[a,b]$, 可微于 $(a,b)$.

**结论.**

(a) $f$ 在 $[a,b]$ 递增 $\Leftrightarrow$ $f'(x)\ge 0$ 对一切 $x\in(a,b)$;

(b) $f$ 递减 $\Leftrightarrow$ $f'\le 0$ 于 $(a,b)$.

**证明.**

(a) ($\Leftarrow$) 设 $f'\ge 0$. 对 $x_1<x_2$, MVT 得 $f(x_2)-f(x_1)=f'(c)(x_2-x_1)\ge 0$.

($\Rightarrow$) 设 $f$ 递增. 对 $c\in(a,b)$ 与 $x\neq c$, 差商 $\frac{f(x)-f(c)}{x-c}\ge 0$. 取极限得 $f'(c)\ge 0$.

(b) 对 $-f$ 用 (a).

### Remark 5.2 ($f'(c)>0$ 不必局部递增)

人们或许期望: $f'(c)>0$ $\Rightarrow$ $f$ 在某邻域递增. **这是错的**. 反例必须在 $c$ 处导数不连续 (若 $f'$ 连续且 $f'(c)>0$, 则附近 $f'>0$, 由 Thm 5.1 局部递增).

反例:
$$
f(x)=\begin{cases}x+2x^2\sin(1/x),& x\neq 0,\\ 0,& x=0.\end{cases}
$$
可算 $f'(0)=1>0$, 但 $f'(x)=1+4x\sin(1/x)-2\cos(1/x)$ 在 $0$ 附近反复取负值, 故任一邻域内不单调.

### Example 5.3 (不等式)

用 Theorem 5.1 证明:

(a) 对 $x\ge 0$, $\sin x\le x$.

(b) 对 $x\in\mathbb{R}$, $e^x\ge 1+x$. (课件写 $e^x\le e^x$ 疑为 OCR/排版误; 标准结论为 $e^x\ge 1+x$.)

**解析.**

(a) 令 $g(x)=x-\sin x$ 于 $[0,\infty)$. $g(0)=0$, $g'(x)=1-\cos x\ge 0$, 故 $g$ 递增, $g(x)\ge 0$.

(b) 令 $h(x)=e^x-1-x$. $h(0)=0$, $h'(x)=e^x-1$, $h'(0)=0$, $h''(x)=e^x>0$. 或: $x\ge 0$ 时 $h'(x)\ge 0$; $x\le 0$ 时 $h'(x)\le 0$, 故 $h$ 在 $0$ 取最小 $0$, 即 $e^x\ge 1+x$.

### 5.2 First derivative test

### Theorem 5.4 (First derivative test / 一阶导数检验)

**假设.** $f:(a,b)\to\mathbb{R}$ 连续, $c\in(a,b)$.

(a) 若存在 $\delta>0$ 使 $f'\ge 0$ 于 $(c-\delta,c)$ 且 $f'\le 0$ 于 $(c,c+\delta)$, 则 $f$ 在 $c$ 有相对极大.

(b) 若左右导数符号相反 (左 $\le 0$, 右 $\ge 0$), 则相对极小.

**证明.** (a) 由 Thm 5.1, $f$ 在 $(c-\delta,c]$ 递增, 在 $[c,c+\delta)$ 递减, 故 $f(c)\ge f(x)$ 于邻域. (b) 类似.

### Example 5.5

$f(x)=x+1/x$ 于 $(-\infty,0)\cup(0,\infty)$. $f'(x)=1-1/x^2=0$ $\Rightarrow$ $x=\pm 1$.

- 在 $(0,\infty)$: $x<1$ 时 $f'<0$, $x>1$ 时 $f'>0$ $\Rightarrow$ $x=1$ 相对极小.
- 在 $(-\infty,0)$: $x=-1$ 为相对极大.

### Example 5.6 ($f'(c)$ 可不存在)

$f(x)=-|x|$: $f'(0)$ 不存在, 但左侧 $f'=+1>0$? 实际上 $f(x)=-x$ ($x>0$) 导数 $-1$, $f(x)=x$ ($x<0$) 导数 $1$: 左正右负, 符合相对极大的一阶图像, 尽管 $f'(0)$ 不存在. (定理叙述只要求两侧开区间上 $f'$ 的符号, 不要求 $f'(c)$ 存在.)

---

## 6. Darboux's Theorem (Darboux 定理)

### Exercise 6.1 (导数连续时的介值)

**题目.** 若 $f$ 在 $[a,b]$ 可微且 $f'$ 连续, $k$ 介于 $f'(a)$ 与 $f'(b)$ 之间, 则存在 $c$ 使 $f'(c)=k$.

**解析.** 对连续函数 $f'$ 直接用 Bolzano 介值定理. (但一般 $f'$ 不必连续, 见 Ex 2.8; 真正的导数介值是 Thm 6.3.)

### Lemma 6.2 (导数符号 ⇒ 局部单侧增)

**假设.** $f:[a,b]\to\mathbb{R}$ 在 $c$ 可微.

(a) 若 $f'(c)>0$ 且 $c\neq b$, 则存在 $\delta>0$ 使对 $x\in(c,c+\delta)$ 有 $f(x)>f(c)$.

(b) 若 $f'(c)<0$ 且 $c\neq a$, 则存在 $\delta>0$ 使对 $x\in(c-\delta,c)$ 有 $f(x)>f(c)$.

**证明思路.** 同 Thm 3.5: 差商与 $f'(c)$ 同号, 故单侧邻域内函数值严格大于 $f(c)$.

### Theorem 6.3 (Darboux / Intermediate Value Theorem for Derivatives)

**假设.** $f:[a,b]\to\mathbb{R}$ 可微 (在闭区间上, 端点用单侧导数理解). $k$ 介于 $f'(a)$ 与 $f'(b)$ 之间.

**结论.** 存在 $c\in(a,b)$ 使 $f'(c)=k$.

**证明.** 只证 $f'(a)<k<f'(b)$. 令 $g(x)=kx-f(x)$, 则 $g'(a)>0$, $g'(b)<0$. 由 Lemma 6.2, $g$ 不在 $a$ 达绝对极大, 也不在 $b$ 达绝对极大. 由最大最小值定理, 绝对极大在某内点 $c\in(a,b)$. 由 Thm 3.5, $g'(c)=0$ $\Rightarrow$ $f'(c)=k$.

### Example 6.4

$g(x)=x^2\sin(1/x)$ ($x\neq 0$), $g(0)=0$: $g'$ 在 $0$ 不连续, 但仍有介值性质 (Darboux).

### Example 6.5 (阶跃不是导数)

$$
g(x)=\begin{cases}1,& x\ge 0,\\ -1,& x<0.\end{cases}
$$
由 Darboux, 不存在可微 $f:\mathbb{R}\to\mathbb{R}$ 使 $f'=g$ (因 $g$ 取不到 $0$).

---

## 7. Taylor's Theorem and Taylor Series

### 7.1 Motivation

若 $f'$ 在 $c$ 可微, 记 $f''(c)=f^{(2)}(c)$; 归纳得 $f^{(n)}(c)$. 约定 $f^{(0)}=f$.

### Exercise 7.1 (Taylor 多项式匹配导数)

**题目.** 设 $f^{(k)}(c)$ 对 $k=0,\ldots,n$ 存在. 令
$$
P_n(x)=\sum_{k=0}^{n}\frac{f^{(k)}(c)}{k!}(x-c)^k.
$$

1. 证明对所有 $k=0,\ldots,n$, $P_n^{(k)}(c)=f^{(k)}(c)$.
2. 证明满足上述导数匹配条件的 $n$ 次多项式唯一.

**解析.**

(1) 对 $P_n$ 逐项求导 $k$ 次后令 $x=c$, 低于 $k$ 的项消失, 恰得 $f^{(k)}(c)$.

(2) 若 $Q$ 也是次数 $\le n$ 且 $Q^{(k)}(c)=f^{(k)}(c)$, 则 $R=P_n-Q$ 满足 $R^{(k)}(c)=0$ 对 $k\le n$. 写 $R(x)=\sum_{j=0}^{n}a_j(x-c)^j$, 归纳得 $a_j=0$.

### 7.2 Taylor's Theorem

### Theorem 7.2 (Taylor's Theorem / Taylor 定理, Lagrange 余项)

**假设.** $f:(a,b)\to\mathbb{R}$, 且 $f,f',\ldots,f^{(n)}$ 在 $(a,b)$ 上存在并连续. 固定 $x_0\in(a,b)$.

**结论.** 对任意 $x\in(a,b)$, 存在介于 $x$ 与 $x_0$ 之间的 $c$, 使
$$
f(x)=\sum_{k=0}^{n-1}\frac{f^{(k)}(x_0)}{k!}(x-x_0)^k+\frac{f^{(n)}(c)}{n!}(x-x_0)^n.
$$

### Exercise 7.3 (对 $n=1,2$ 的证明提纲)

**(a)** $n=1$: 即 MVT, 余项 $\frac{f'(c)}{1!}(x-x_0)$.

**(b)** $n=2$. 令
$$
g(t)=f(x_0)+f'(x_0)(t-x_0)+\frac{M}{2}(t-x_0)^2-f(t),
$$
其中选 $M$ 使 $g(x)=0$.

(i) $g'(t)=f'(x_0)+M(t-x_0)-f'(t)$, $g''(t)=M-f''(t)$.

(ii) $g(x)=0=g(x_0)$, 且 $g'(x_0)=0$.

(iii) 对 $g$ 在 $x_0$ 与 $x$ 之间用 Rolle 得某点 $g'=0$; 再对 $g'$ 用 Rolle 得 $g''(c)=0$ $\Rightarrow$ $M=f''(c)$.

(一般 $n$ 次: 构造使前 $n-1$ 阶在 $x_0$ 消失、在 $x$ 为零的辅助函数, 反复 Rolle.)

### Definition 7.4 (Taylor polynomial / remainder)

在 Thm 7.2 记号下, **$n-1$ 次 Taylor 多项式** (Taylor polynomial of degree $n-1$):
$$
T_{n-1}(x)=\sum_{k=0}^{n-1}\frac{f^{(k)}(x_0)}{k!}(x-x_0)^k.
$$
**第 $n$ 余项** (n-th remainder):
$$
R_n(x)=f(x)-T_{n-1}(x).
$$

### 7.3 Limit of the remainder and Taylor series

### Theorem 7.5 (余项趋于零的充分条件)

**假设.** $f:(a,b)\to\mathbb{R}$, 各阶导数存在; 存在 $M$ 使对所有 $k\ge 0$ 与所有 $x\in(a,b)$, $|f^{(k)}(x)|\le M$. 固定 $x_0\in(a,b)$.

**结论.** 对所有 $x\in(a,b)$, $\lim_{n\to\infty}R_n(x)=0$.

**证明.** 由 Taylor, $R_n(x)=\frac{f^{(n)}(c)}{n!}(x-x_0)^n$, 故
$$
|R_n(x)|\le\frac{M}{n!}|x-x_0|^n.
$$
而 $\frac{M}{n!}|x-x_0|^n\to 0$ (阶乘增长快于指数), 夹逼得 $R_n(x)\to 0$.

### Corollary 7.6 (Taylor 级数收敛到 $f$)

在 Theorem 7.5 假设下, 对所有 $x\in(a,b)$,
$$
f(x)=\sum_{k=0}^{\infty}\frac{f^{(k)}(x_0)}{k!}(x-x_0)^k.
$$

**证明.** $R_n(x)=f(x)-T_{n-1}(x)\to 0$ $\Rightarrow$ 部分和 $\to f(x)$.

### Definition 7.7 (Taylor series)

称
$$
\sum_{k=0}^{\infty}\frac{f^{(k)}(x_0)}{k!}(x-x_0)^k
$$
为 $f$ 关于 $x_0$ 的 **Taylor 级数** (Taylor series / Taylor series expansion).

### 7.4 Examples

### Example 7.8 (Exponential)

$f(x)=e^x$, $f^{(k)}=e^x$. 在任意 $[a,b]$ ($a<0<b$) 上 $|f^{(k)}|\le e^b$. 由 Cor 7.6 (关于 $0$),
$$
e^x=\sum_{k=0}^{\infty}\frac{x^k}{k!}.
$$

### Example 7.9 (Cosine)

$f(x)=\cos x$ 的各阶导数在 $\{\sin,\cos\}$ 间轮换, 在 $\mathbb{R}$ 上有界. 故
$$
\cos x=\sum_{k=0}^{\infty}\frac{(-1)^k}{(2k)!}x^{2k}.
$$

### Exercise 7.10 ($\ln(1+x)$)

**题目.** $f(x)=\ln(1+x)$.

(a) 求 $f^{(k)}(x)$.

(b) 求关于 $0$ 的 $T_n(x)$.

(c) 求 $R_n(x)$.

(d) 求 $\lim_{n\to\infty}R_n(1)$ (不能直接用 Thm 7.5).

(e) 由此证 $\ln 2=\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{n}$.

**解析.**

(a) $f'(x)=(1+x)^{-1}$, $f''(x)=(-1)(1+x)^{-2}$, 归纳
$$
f^{(k)}(x)=(-1)^{k-1}(k-1)!(1+x)^{-k}\quad(k\ge 1).
$$

(b) $f(0)=0$, $f^{(k)}(0)=(-1)^{k-1}(k-1)!$, 故
$$
T_n(x)=\sum_{k=1}^{n}\frac{(-1)^{k-1}}{k}x^k
$$
(按定义 $T_n$ 为到 $n$ 阶; 与课件 $T_{n-1}$ 编号差 1 时注意对齐. 这里按「到 $x^n$ 项」.)

(c) Lagrange: $R_n(x)=\frac{f^{(n)}(c)}{n!}x^n=(-1)^{n-1}\frac{x^n}{n(1+c)^n}$ (对适当形式; 或写 $R_{n+1}$). 更常见:
$$
R_n(x)=\frac{(-1)^{n-1}}{n}\frac{x^n}{(1+c)^n},\quad c\text{ 介于 }0,x.
$$

(d) $x=1$: $0<c<1$, $|R_n(1)|\le\frac{1}{n}\to 0$. 故 $\lim R_n(1)=0$. (Thm 7.5 的一致界 $M$ 在含 $0$ 的区间对任意阶不成立, 因为靠近 $-1$ 时导数爆炸; 但在 $[0,1]$ 上对每个固定 $n$ 的余项仍可控.)

(e) $f(1)=\ln 2=T_n(1)+R_n(1)$, 令 $n\to\infty$ 得级数.

### Exercise 7.11 (平坦函数: Taylor 级数不恢复 $f$)

**题目.**
$$
f(x)=\begin{cases}e^{-1/x^2},& x>0,\\ 0,& x\le 0.\end{cases}
$$
证明关于 $0$ 的 Taylor 级数恒为 $0$, 因而不等于 $f$.

**证明思路.** 归纳证明: 对所有 $k$, $f^{(k)}(0)=0$, 且对 $x>0$, $f^{(k)}(x)=p_k(1/x)\,e^{-1/x^2}$ (某有理函数/多项式型). 关键 $\lim_{x\to 0+}f^{(k)}(x)=0$ (指数衰减压过多项式增长). 故 Taylor 级数 $\sum 0=0$, 但当 $x>0$ 时 $f(x)>0$.

---

## 本章结构速览 (TOC)

1. 导数定义; 可微 ⇒ 连续; 常用导数; 分段/绝对值例子
2. 四则运算; Leibniz; Carathéodory; 链式法则; 有理幂; $x\sin(1/x)$ 族
3. 相对极值; 内点; Fermat ($f'=0$); 反例 $x^3$
4. Rolle; MVT; 不等式; 导数为零 ⇒ 常数
5. 单调刻画; 一阶检验; $f'(c)>0$ 的陷阱
6. Darboux (导数介值)
7. Taylor 多项式/余项/级数; $e^x$, $\cos x$, $\ln(1+x)$, 平坦函数
