# Assignment 4 — 解答 (符号极限与 Thomae 型函数)

- **来源**: `assignment/Assignment04.pdf`
- **课程**: MATH2241 Introduction to Mathematical Analysis, Fall 2026
- **Due**: 2026-10-30 (Fri) 22:00
- **说明**: 完整解答稿. **中文 = 说明** (思路/易错); **English = Answer** (可粘贴交稿, 内页勿写身份). 交稿前自行核对.

---

## Question 1 (a) — $\lim_{x\to 0}f(x)$

设
$$
\mathrm{sgn}(t)=\begin{cases}
1,& t>0,\\
0,& t=0,\\
-1,& t<0,
\end{cases}
\qquad
f(x)=\mathrm{sgn}\Bigl(x\cos\frac1x\Bigr),\quad x\in\mathbb{R}\setminus\{0\}.
$$

**说明**: 极限不存在. 用两列 $x_n\to 0$, $y_n\to 0$ 使 $f(x_n)=1$, $f(y_n)=-1$. 取 $\cos=1$ 与 $\cos=-1$ 的点即可. 勿误写成「$f$ 在 $0$ 无定义所以极限不存在」— 定义域不含 $0$ 不影响 $x\to 0$ 的极限问题.

**Answer**:

> The limit $\lim_{x\to 0} f(x)$ does **not** exist.
>
> Let
> $$
> x_n=\frac{1}{2\pi n},\qquad
> y_n=\frac{1}{(2n+1)\pi},\qquad n\in\mathbb{N}.
> $$
> Then $x_n\to 0$, $y_n\to 0$, and $x_n,y_n\neq 0$. Moreover,
> $$
> \cos\frac{1}{x_n}=\cos(2\pi n)=1,\qquad
> \cos\frac{1}{y_n}=\cos\bigl((2n+1)\pi\bigr)=-1.
> $$
> Hence
> $$
> f(x_n)=\mathrm{sgn}(x_n\cdot 1)=\mathrm{sgn}(x_n)=1,
> $$
> $$
> f(y_n)=\mathrm{sgn}(y_n\cdot(-1))=\mathrm{sgn}(-y_n)=-1.
> $$
> Therefore $f(x_n)\to 1$ and $f(y_n)\to -1$. If $\lim_{x\to 0}f(x)$ existed and equalled $L$, then both subsequential limits would equal $L$, so $1=L=-1$, a contradiction. Thus the limit does not exist.

---

## Question 1 (b) — $\lim_{x\to 0}\bigl(x f(x)\bigr)$

**说明**: 极限存在且为 $0$. 用 $|f|\le 1$ 得 $|xf|\le|x|$, squeeze. 与 (a) 对照: 振荡被 $x$ 压掉.

**Answer**:

> The limit exists and equals $0$:
> $$
> \lim_{x\to 0}\bigl(x f(x)\bigr)=0.
> $$
>
> For every $x\neq 0$, $\mathrm{sgn}$ takes values in $\{-1,0,1\}$, so $|f(x)|\le 1$. Therefore
> $$
> \bigl|x f(x)\bigr|=|x|\,|f(x)|\le|x|.
> $$
> Equivalently,
> $$
> -|x|\le x f(x)\le|x|.
> $$
> Since $\lim_{x\to 0}|x|=0$, the squeeze (sandwich) theorem yields $\lim_{x\to 0} x f(x)=0$.

---

## Question 2 (a) — discontinuous at every rational

设 $f:[0,1]\to\mathbb{R}$ 由
$$
f(x)=\begin{cases}
0,& x\notin\mathbb{Q},\\
\dfrac1n,& x\in\mathbb{Q},
\end{cases}
$$
给出, 其中对有理 $x$, $n$ 是使 $nx\in\mathbb{Z}$ 的最小正整数.

**说明**: 有理点 $c$ 处 $f(c)=1/q>0$; 用无理序列逼近得 $f\to 0\ne f(c)$. 也可用 $\varepsilon$-$\delta$ 否定表述.

**Answer**:

> Let $c\in[0,1]\cap\mathbb{Q}$. Write $c=p/q$ in lowest terms with $q\in\mathbb{N}$, so that the smallest positive integer $n$ with $nc\in\mathbb{Z}$ is $n=q$. Thus $f(c)=1/q>0$.
>
> Since the irrationals are dense in $\mathbb{R}$, there exists a sequence $(x_k)_{k\ge 1}$ in $[0,1]\setminus\mathbb{Q}$ such that $x_k\to c$. For each $k$, $f(x_k)=0$, so $f(x_k)\to 0$. If $f$ were continuous at $c$, we would have $f(x_k)\to f(c)$, hence $f(c)=0$. This contradicts $f(c)=1/q>0$.
>
> Therefore $f$ is discontinuous at every point of $[0,1]\cap\mathbb{Q}$.

---

## Question 2 (b) — continuous at every irrational

**说明**: 无理点 $a$ 处 $f(a)=0$. 对给定 $\varepsilon>0$, 集合 $\{x: f(x)\ge\varepsilon\}$ 是有限个「分母 $\le 1/\varepsilon$」的有理点, 取 $\delta$ 躲开它们即可.

**Answer**:

> Let $a\in[0,1]\setminus\mathbb{Q}$. Then $f(a)=0$. Fix $\varepsilon>0$. We claim that the set
> $$
> S_\varepsilon:=\bigl\{x\in[0,1]: f(x)\ge\varepsilon\bigr\}
> $$
> is finite.
>
> Indeed, if $x\in S_\varepsilon$, then $x$ is rational (else $f(x)=0<\varepsilon$) and $f(x)=1/n\ge\varepsilon$, so $n\le 1/\varepsilon$. For each fixed positive integer $n\le 1/\varepsilon$, the set of $x\in[0,1]$ for which the smallest positive integer with $nx\in\mathbb{Z}$ equals $n$ is contained in
> $$
> \Bigl\{\frac{0}{n},\frac{1}{n},\ldots,\frac{n}{n}\Bigr\},
> $$
> which is finite. Hence $S_\varepsilon$ is a finite union of finite sets, so finite.
>
> Since $a$ is irrational, $a\notin S_\varepsilon$. If $S_\varepsilon=\emptyset$, take any $\delta>0$ (e.g. $\delta=1$). Otherwise set
> $$
> \delta:=\min\bigl\{|x-a|: x\in S_\varepsilon\bigr\}>0.
> $$
> Now suppose $x\in[0,1]$ and $|x-a|<\delta$. Then $x\notin S_\varepsilon$, so $f(x)<\varepsilon$. But $f(x)\ge 0$ for all $x$, hence
> $$
> |f(x)-f(a)|=f(x)<\varepsilon.
> $$
> Thus $f$ is continuous at $a$. Since $a$ was an arbitrary irrational in $[0,1]$, $f$ is continuous at every irrational point of $[0,1]$.
