# Assignment 5 — 解答

- **来源**: `assignment/Assignment05.pdf`
- **课程**: MATH2241 Introduction to Mathematical Analysis, Fall 2026
- **Due**: 2026-11-13 (Fri) 22:00
- **说明**: 完整解答稿. **中文 = 说明** (思路/易错); **English = Answer** (可粘贴交稿, 内页勿写身份). 交稿前自行核对. 一问若有多解均列出.

---

## Question 1 (a) — Sketch of $f$

设 $h:[0,1]\to\mathbb{R}$, $h(x)=x(1-x)$, $s_n=\sum_{k=1}^n\frac1k$. 对 $x\in[s_n,s_{n+1})$ ($n\in\mathbb{N}$),
$$
f(x)=h\bigl((n+1)(x-s_n)\bigr).
$$
定义域为 $[1,\infty)$ (因 $s_1=1$).

**说明**: 每段 $[s_n,s_{n+1})$ 长度 $1/(n+1)$. 自变量 $t=(n+1)(x-s_n)$ 把该段仿射映到 $[0,1)$. $f$ 在每段上是拱形 $t(1-t)$: 从 $0$ 升到峰值 $1/4$ (于 $t=1/2$, 即 $x=s_n+\frac{1}{2(n+1)}$), 再降回接近 $0$. 在结点 $s_{n+1}$ 处下一段从 $0$ 重新开始; 左极限亦为 $0$, 故 $f$ 连续. 草图应画出宽度递减、高度恒为 $1/4$ 的无穷多个拱.

**Answer**:

> For each $n\in\mathbb{N}$, the interval $[s_n,s_{n+1})$ has length $s_{n+1}-s_n=\frac1{n+1}$. The change of variable
> $$
> t=(n+1)(x-s_n)
> $$
> maps $[s_n,s_{n+1})$ onto $[0,1)$, and on this piece
> $$
> f(x)=h(t)=t(1-t).
> $$
> Thus the graph of $f$ on $[s_n,s_{n+1})$ is the standard parabolic arch of $h$: it starts at height $0$ when $x=s_n$, rises to the unique maximum value
> $$
> h\Bigl(\frac12\Bigr)=\frac14
> $$
> at
> $$
> x_n:=s_n+\frac{1}{2(n+1)},
> $$
> and returns toward height $0$ as $x\to s_{n+1}^-$. Since $h(1)=0$, we have $\lim_{x\to s_{n+1}^-}f(x)=0=f(s_{n+1})$ (the starting value of the next piece), so $f$ is continuous on $[1,\infty)$.
>
> **Sketch description**: on $[1,\infty)$, draw infinitely many successive arches of common height $\frac14$, supported on $[s_n,s_{n+1}]$, with widths $\frac1{n+1}$ decreasing to $0$ as $n\to\infty$. (A hand sketch with the first few arches labeled by $s_1,s_2,\ldots$ and peaks at height $1/4$ is expected.)

---

## Question 1 (b) — Uniform continuity of $f$

**说明**: $f$ **不是**一致连续. 关键: 峰点 $x_n$ 与结点 $s_n$ 的距离 $\to 0$, 但函数值差恒为 $1/4$. 这否定「$\forall\varepsilon\,\exists\delta$」中对 $\varepsilon=1/8$ 的 $\delta$.

**另解**: 若一致连续, 则把 Cauchy 列映成 Cauchy 列; 可构造 $a_n=s_n$, $b_n=x_n$ 使 $|a_n-b_n|\to 0$ 但 $|f(a_n)-f(b_n)|=1/4$.

**Answer** (主解: $\varepsilon$-$\delta$ 否定):

> The function $f$ is **not** uniformly continuous on $[1,\infty)$.
>
> Let
> $$
> x_n=s_n+\frac{1}{2(n+1)},\qquad n\in\mathbb{N}.
> $$
> Then $x_n\in(s_n,s_{n+1})$ and $f(x_n)=h(1/2)=\frac14$, while $f(s_n)=h(0)=0$. Moreover
> $$
> |x_n-s_n|=\frac{1}{2(n+1)}\to 0\quad(n\to\infty),
> $$
> but
> $$
> |f(x_n)-f(s_n)|=\frac14
> $$
> for every $n$.
>
> Suppose toward a contradiction that $f$ were uniformly continuous. Taking $\varepsilon=\frac18>0$, there would exist $\delta>0$ such that
> $$
> x,y\in[1,\infty),\quad |x-y|<\delta\quad\Longrightarrow\quad |f(x)-f(y)|<\frac18.
> $$
> Choose $N$ large enough that $\frac{1}{2(N+1)}<\delta$. Then $|x_N-s_N|<\delta$, whence $|f(x_N)-f(s_N)|<\frac18$. This contradicts $|f(x_N)-f(s_N)|=\frac14$. Therefore $f$ is not uniformly continuous on $[1,\infty)$.

**Answer** (另解: sequential criterion):

> The same pairs $(s_n,x_n)$ show that uniform continuity fails: $|s_n-x_n|\to 0$ but $|f(s_n)-f(x_n)|\not\to 0$. Equivalently, uniform continuity would map Cauchy sequences to Cauchy sequences, but interleaving $s_n$ and $x_n$ into a single Cauchy sequence whose $f$-image is not Cauchy yields the same contradiction.

---

## Question 2 (a) — Telescoping sum

设 $f:[0,1]\to\mathbb{R}$ 连续, $f(0)=f(1)$, $n\in\mathbb{N}$, 且
$$
g(x)=f\Bigl(x+\frac1n\Bigr)-f(x),\qquad x\in\Bigl[0,1-\frac1n\Bigr].
$$

**说明**: 直接展开望远镜, 用 $f(1)=f(0)$.

**Answer**:

> We compute
> $$
> \sum_{i=0}^{n-1}g\Bigl(\frac{i}{n}\Bigr)
> =\sum_{i=0}^{n-1}\Biggl(f\Bigl(\frac{i+1}{n}\Bigr)-f\Bigl(\frac{i}{n}\Bigr)\Biggr)
> =f(1)-f(0)=0,
> $$
> where the last equality uses the hypothesis $f(0)=f(1)$. This is the required identity.

---

## Question 2 (b) — Existence of $c$ with $f(c+1/n)=f(c)$

**说明**: 由 (a), 离散值 $g(i/n)$ 之和为 $0$. 若全不为零则必有正有负; $g$ 连续, 介值得零点. 零点即所求 $c$.

**另解**: 令 $M=\max g$, $m=\min g$ (在紧区间上连续故达到). 由 (a) 的离散和为 $0$ 可推 $M\ge 0\ge m$ (否则和严格正或严格负). 再对 $g$ 在达到 $M$ 与 $m$ 的两点间用介值.

**Answer** (主解):

> From part (a),
> $$
> \sum_{i=0}^{n-1}g\Bigl(\frac{i}{n}\Bigr)=0.
> $$
> If $g(i_0/n)=0$ for some index $i_0\in\{0,\ldots,n-1\}$, set $c=i_0/n$. Then $c\in\bigl[0,1-1/n\bigr]$ and
> $$
> f\Bigl(c+\frac1n\Bigr)=f(c),
> $$
> as required.
>
> Now suppose $g(i/n)\neq 0$ for all $i$. Since the sum of these $n$ nonzero numbers is $0$, they cannot all have the same sign. Hence there exist indices $i,j$ such that
> $$
> g\Bigl(\frac{i}{n}\Bigr)>0>g\Bigl(\frac{j}{n}\Bigr)
> $$
> (or the opposite inequalities). The function $g$ is continuous on the compact interval $\bigl[0,1-1/n\bigr]$ (as a difference of continuous functions). By the Intermediate Value Theorem applied to $g$ on the interval with endpoints $i/n$ and $j/n$, there exists
> $$
> c\in\Bigl[0,1-\frac1n\Bigr]
> $$
> such that $g(c)=0$. Equivalently,
> $$
> f\Bigl(c+\frac1n\Bigr)=f(c).
> $$

**Answer** (另解: max/min):

> Since $g$ is continuous on the compact interval $\bigl[0,1-1/n\bigr]$, it attains its maximum $M$ and minimum $m$. The identity in (a) forces $M\ge 0$ and $m\le 0$: if (say) $M<0$, then every term $g(i/n)<0$, so the sum would be negative, a contradiction; similarly $m>0$ is impossible. If $M=0$ or $m=0$ we are done (a maximizer/minimizer is a root). If $M>0>m$, the Intermediate Value Theorem again yields a root of $g$.

---

## Question 3 — Differentiability of $f_n$ at $0$

定义
$$
f_n(x)=\begin{cases}
x^n\sin\bigl(1/x\bigr),& x\neq 0,\\
0,& x=0.
\end{cases}
$$
求所有 $n\in\mathbb{N}$ 使 $f_n$ 在 $0$ 可微. (本解答取 $\mathbb{N}=\{1,2,3,\ldots\}$, 与课件正整数用法一致.)

**说明**:

- 差商为 $x^{n-1}\sin(1/x)$.
- $n=1$: 化为 $\sin(1/x)$, 极限不存在 (两列分别 $\to 1$ 与 $\to 0$ 或 $-1$).
- $n\ge 2$: 用 $|x^{n-1}\sin(1/x)|\le|x|^{n-1}\to 0$.

若课程把 $0$ 算入 $\mathbb{N}$: $n=0$ 时 $f_0$ 在 $0$ 不连续 (从而不可微), 结论改为「全体 $n\ge 2$」不变.

**Answer**:

> We claim that $f_n$ is differentiable at $0$ if and only if $n\ge 2$. In that case $f_n'(0)=0$.
>
> For $x\neq 0$,
> $$
> \frac{f_n(x)-f_n(0)}{x-0}=x^{n-1}\sin\frac1x.
> $$
>
> **Case $n=1$.** The difference quotient equals $\sin(1/x)$. Let
> $$
> a_k=\frac{1}{\frac\pi2+2k\pi},\qquad b_k=\frac{1}{k\pi},\qquad k\in\mathbb{N}.
> $$
> Then $a_k\to 0$, $b_k\to 0$, while $\sin(1/a_k)=1$ and $\sin(1/b_k)=0$. Hence $\lim_{x\to 0}\sin(1/x)$ does not exist, so $f_1$ is not differentiable at $0$.
>
> **Case $n\ge 2$.** For every $x\neq 0$,
> $$
> \Biggl|x^{n-1}\sin\frac1x\Biggr|\le|x|^{n-1}.
> $$
> Since $n-1\ge 1$, we have $|x|^{n-1}\to 0$ as $x\to 0$. By the squeeze theorem,
> $$
> \lim_{x\to 0}\frac{f_n(x)-f_n(0)}{x}=0.
> $$
> Therefore $f_n$ is differentiable at $0$ and $f_n'(0)=0$.
>
> **Conclusion.** The function $f_n$ is differentiable at $0$ precisely for all integers $n\in\mathbb{N}$ with $n\ge 2$.

**Valid alternative for $n=1$ non-existence**: any two sequences $x_k\to 0$ along which $\sin(1/x)$ tends to different limits (e.g. $1$ and $-1$) work equally well.
