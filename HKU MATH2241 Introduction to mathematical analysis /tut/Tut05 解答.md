# Tut05 — 解答

- **来源**: `tut/Tut05.pdf`
- **课程**: MATH2241 Introduction to Mathematical Analysis, Fall 2026
- **范围**: 级数比较; 比值条件发散; $H_n-\ln n$; $\varepsilon$-$\delta$; 复合极限
- **说明**: 完整自写解答. **中文 = 说明**; **English = Answer** (可作练习稿). 官方 sol 入库后可再对照.

---

## Problem 1 — 级数敛散

### (a) $\sum_{n=2}^\infty 1/\ln^2 n$

**说明**: 发散. 因 $\ln^2 n=o(n)$, 最终 $1/\ln^2 n>1/n$, 与调和级数比较.

**Answer**:

> The series $\sum_{n=2}^\infty \dfrac{1}{\ln^2 n}$ **diverges**.
>
> Since $\ln n\to\infty$ slower than any positive power of $n$, we have $\ln^2 n/n\to 0$. In particular, there exists $N\ge 3$ such that for all $n\ge N$,
> $$
> \ln^2 n<n\qquad\Rightarrow\qquad \frac{1}{\ln^2 n}>\frac{1}{n}.
> $$
> The harmonic series $\sum 1/n$ diverges, and the terms $1/\ln^2 n$ are positive. By the comparison test, $\sum_{n=2}^\infty 1/\ln^2 n$ diverges.

### (b) $\sum_{n=1}^\infty (\ln n)/n^2$

**说明**: 收敛. 用 $\ln n=o(n^{1/2})$ 把通项压到 $p$-级数 $p=3/2$.

**Answer**:

> The series $\sum_{n=1}^\infty \dfrac{\ln n}{n^2}$ **converges**.
>
> (For $n=1$, interpret $\ln 1=0$, so the first term is $0$.) We use that $\ln n/\sqrt n\to 0$ as $n\to\infty$. Hence there exists $N$ such that for all $n\ge N$,
> $$
> \frac{\ln n}{\sqrt n}<1\qquad\Rightarrow\qquad \frac{\ln n}{n^2}<\frac{1}{n^{3/2}}.
> $$
> The $p$-series $\sum 1/n^{3/2}$ converges ($p=3/2>1$). By the comparison test, $\sum (\ln n)/n^2$ converges.

---

## Problem 2 — $x_{n+1}/x_n>1-1/n$ $\Rightarrow$ $\sum x_n$ 发散

**说明**: 连乘望远镜得到 $x_{n+1}\ge c/n$. 注意从 $n=2$ 起 $1-1/n>0$, 正项得以保持.

**Answer**:

> Let $\{x_n\}$ be a sequence of positive terms with
> $$
> \frac{x_{n+1}}{x_n}>1-\frac{1}{n}=\frac{n-1}{n}\qquad\text{for all }n\ge 2
> $$
> (for $n=1$ the right-hand side is $0$, which is automatic for $x_2/x_1>0$). Then for every $n\ge 2$,
> $$
> x_{n+1}>\frac{n-1}{n}\,x_n>\frac{n-1}{n}\cdot\frac{n-2}{n-1}\,x_{n-1}>\cdots>\frac{1}{n}\,x_2.
> $$
> Thus $x_{n+1}>(x_2)/n$ for all $n\ge 2$. Since $x_2>0$ and $\sum_{n=2}^\infty 1/n$ diverges, the comparison test yields that $\sum_{n=1}^\infty x_n$ diverges.

---

## Problem 3 — $\lim(H_n-\ln n)$ 存在

给定
$$
\frac{1}{n+1}<\int_n^{n+1}\frac{1}{x}\,dx<\frac{1}{n}.
$$

**说明**: 记 $a_n=H_n-\ln n$. 右不等式 $\Rightarrow$ $a_n$ 严格递减; 积分与部分和比较 $\Rightarrow$ $a_n>0$. 单调有界则收敛.

**Answer**:

> Let $H_n=1+\dfrac12+\cdots+\dfrac1n$ and $a_n:=H_n-\ln n$. We show that $(a_n)$ is strictly decreasing and bounded below, hence convergent.
>
> From the given inequality,
> $$
> \ln(n+1)-\ln n=\int_n^{n+1}\frac{1}{x}\,dx<\frac{1}{n},
> $$
> and also
> $$
> \frac{1}{n+1}<\ln(n+1)-\ln n.
> $$
> Therefore
> $$
> a_{n+1}-a_n=\frac{1}{n+1}-\bigl(\ln(n+1)-\ln n\bigr)<0,
> $$
> so $a_{n+1}<a_n$: the sequence $(a_n)$ is strictly decreasing.
>
> For a lower bound, sum the right-hand inequality from $k=1$ to $n-1$ (or compare areas): for $n\ge 1$,
> $$
> \ln(n+1)=\int_1^{n+1}\frac{1}{x}\,dx<\sum_{k=1}^n\frac{1}{k}=H_n,
> $$
> because on each interval $[k,k+1]$ one has $1/x\le 1/k$, so $\int_k^{k+1}(1/x)\,dx\le 1/k$. (Equivalently, the left half of the given bound rearranged over $k=1,\ldots,n$ yields the same comparison after shifting indices.) Hence
> $$
> a_n=H_n-\ln n>\ln(n+1)-\ln n=\ln\Bigl(1+\frac{1}{n}\Bigr)>0.
> $$
> Thus $(a_n)$ is bounded below by $0$. A monotone bounded real sequence converges, so $\lim_{n\to\infty}(H_n-\ln n)$ exists.

---

## Problem 4 — $\varepsilon$-$\delta$

### (a) $\lim_{x\to 2}x^3=8$

**说明**: 因式分解后, 先用 $|x-2|<1$ 把二次因式定界, 再取 $\delta=\min\{1,\varepsilon/M\}$.

**Answer**:

> We prove $\lim_{x\to 2}x^3=8$ by the $\varepsilon$-$\delta$ definition. Fix $\varepsilon>0$. Note that
> $$
> |x^3-8|=|x-2|\,|x^2+2x+4|.
> $$
> If $|x-2|<1$, then $1<x<3$, so
> $$
> |x^2+2x+4|\le|x|^2+2|x|+4<9+6+4=19.
> $$
> Choose $\delta:=\min\bigl\{1,\varepsilon/19\bigr\}$. Whenever $0<|x-2|<\delta$, we have $|x-2|<1$ and
> $$
> |x^3-8|<19\cdot|x-2|<19\cdot\frac{\varepsilon}{19}=\varepsilon.
> $$
> Hence $\lim_{x\to 2}x^3=8$.

### (b) $\lim_{x\to 4}\sqrt x=2$

**说明**: 有理化; 限制 $|x-4|<1$ 保证 $x>0$ 且 $\sqrt x+2$ 有正下界.

**Answer**:

> We prove $\lim_{x\to 4}\sqrt x=2$. Fix $\varepsilon>0$. For $x\ge 0$ with $x\neq 4$,
> $$
> \bigl|\sqrt x-2\bigr|=\frac{|x-4|}{\sqrt x+2}.
> $$
> If $|x-4|<1$, then $x>3$, so $\sqrt x+2>\sqrt 3+2>3$. Thus
> $$
> \bigl|\sqrt x-2\bigr|<\frac{|x-4|}{3}.
> $$
> Choose $\delta:=\min\{1,3\varepsilon\}$. Whenever $0<|x-4|<\delta$ (which forces $x>0$), we obtain
> $$
> \bigl|\sqrt x-2\bigr|<\frac{|x-4|}{3}<\varepsilon.
> $$
> Hence $\lim_{x\to 4}\sqrt x=2$.

---

## Problem 5 — 复合极限

### (a) $\lim_{x\to a}f(x)=A$ $\Rightarrow$ $\lim_{x\to\sqrt a}f(x^2)=A$

**说明**: $a\ge 0$. 控制 $|x^2-a|$ 随 $|x-\sqrt a|$ 变小, 再调用 $f$ 在 $a$ 处的极限定义.

**Answer**:

> Assume $a\ge 0$ and $\lim_{x\to a}f(x)=A$. Let $t:=\sqrt a$ (so $t\ge 0$ and $t^2=a$). Fix $\varepsilon>0$. There exists $\delta_1>0$ such that
> $$
> 0<|y-a|<\delta_1\qquad\Rightarrow\qquad |f(y)-A|<\varepsilon.
> $$
> If $|x-t|<1$, then $|x|+|t|<2t+1$, and
> $$
> |x^2-a|=|x-t|\,|x+t|\le|x-t|\,(|x|+|t|)<|x-t|(2t+1).
> $$
> Choose
> $$
> \delta:=\min\Bigl\{1,\ \frac{\delta_1}{2t+1}\Bigr\}
> $$
> (if $t=0$, take $\delta:=\min\{1,\delta_1\}$ and use $|x^2|=|x|^2\le|x|$ when $|x|<1$). Whenever $0<|x-t|<\delta$, we have $0<|x^2-a|<\delta_1$, hence
> $$
> \bigl|f(x^2)-A\bigr|<\varepsilon.
> $$
> Therefore $\lim_{x\to\sqrt a}f(x^2)=A$.

### (b) $\lim_{x\to 0}f(x^2)=A$ 是否推出 $\lim_{x\to 0}f(x)=A$?

**说明**: 否. $x^2$ 只从非负方向逼近自变量; 负侧可另设值.

**Answer**:

> **No.** Counter-example: define
> $$
> f(x)=\begin{cases}
> 1,& x\ge 0,\\
> -1,& x<0.
> \end{cases}
> $$
> For every $x\neq 0$, $x^2>0$, so $f(x^2)=1$. Thus $\lim_{x\to 0}f(x^2)=1$. However $\lim_{x\to 0}f(x)$ does not exist, because the right-hand limit is $1$ and the left-hand limit is $-1$. In particular, it is not true that $\lim_{x\to 0}f(x)=1$.
