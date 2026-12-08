# Assignment 6 — 解答 (一致有界导数与 Taylor 级数; $(\int f^n)^{1/n}$ 的极限)

- **来源**: `assignment/Assignment06.pdf` (7 页; 封面标题 *Assignment 6*, 内页页眉误印 *Assignment 5*)
- **课程**: MATH2241 Introduction to Mathematical Analysis, Fall 2026
- **Due**: 2026-12-01 (Tue) 22:00; Moodle 提交
- **格式**: 封面写 Name / UID / Faculty; **内页 (Page 3 起) 勿写姓名、UID、Faculty 或任何身份标记** (匿名评分). 用官方模板提交即表示同意 AI 辅助反馈试点条款.
- **说明**: 完整解答稿. **中文 = 说明** (思路 / 为什么这样证 / 易错); **English = Answer** (可直接粘贴或改写进交稿). 一问多解均列出; 标注「课程外」的另解仅供理解, **交稿建议用每题的「主解 / Answer A」**. 交稿前自行核对.

---

## 0. 题目结构与依赖

| 题 | 目标 | 主要工具 (本课编号) |
|---|---|---|
| Q1(a) | 在整段 $(-r,r)$ 上 $f(x)=\sum a_nx^n$ | Taylor 定理 + Lagrange 余项 (Ch4 Thm 7.2); 阶乘压过指数 |
| Q1(b) | $r\lim\lvert a_n\rvert^{1/n}\le 1$ | (a) + 通项趋零 / 根值检验 (Ch2 P3 Thm 3.16); 反证 |
| Q1(c) | $f'(x)=\sum_{n\ge1}\frac{f^{(n)}(0)}{(n-1)!}x^{n-1}$ | 把 (a) 用于 $g=f'$ (**主解**); 或由 $\lvert a_n\rvert\le M/n!$ + 逐项求导 (课程外) |
| Q2 | $\lim_{n\to\infty}\bigl(\int_a^b f^n\bigr)^{1/n}=\sup f$ | 最大最小值定理 (Ch3 P2 Thm 5.4) + 保序性 (Ch5 Thm 2.4) + 连续性夹逼 |

**一句话主线**: Q1 的唯一信息是「各阶导数被同一个 $M$ 控制」, 它使 Taylor 余项有一致估计 $Mr^n/n!\to0$; 于是 (a) 成立, (b) 是 (a) 的定量推论 (收敛半径 $\ge r$), (c) 是把 (a) 原封不动用在 $f'$ 上. Q2 是 $L^n$ 范数收敛到 $L^\infty$ 范数的初等版本: 上界靠 $f\le S$, 下界靠 $f$ 在最大点附近有一个长度为正、函数值 $\ge S-\varepsilon$ 的小区间.

---

## 1. Question 1 — 设定与记号

设 $r>0$, $f:(-r,r)\to\mathbb{R}$; 对每个 $n\ge0$, $f^{(n)}$ 在 $(-r,r)$ 上可微; 存在 $M>0$ 使
$$
\bigl|f^{(n)}(x)\bigr|<M\qquad\text{对所有 }x\in(-r,r),\ n\ge0 .
$$
记
$$
a_n=\frac{f^{(n)}(0)}{n!},\qquad n\ge0 .
$$

**先把假设读透** (这三点决定了全题写法):

1. 「$f^{(n)}$ 对一切 $n$ 可微」等价于 $f\in C^\infty(-r,r)$. 可微 $\Rightarrow$ 连续, 故 $f,f',f'',\ldots$ 全都连续; 于是 Ch4 Thm 7.2 (Taylor 定理, Lagrange 余项) 对**任意阶** $n$ 都可用, 且展开点取 $x_0=0$ 合法 (因 $0\in(-r,r)$).
2. 界 $M$ **不依赖 $x$, 也不依赖 $n$**. 若界只对每个 $x$ 单独成立 (即 $M=M(x,n)$), 余项估计就失效; 全题正是靠这个**一致**界.
3. 只给了 $(-r,r)$ 上的信息. 端点 $\pm r$ 处的行为、级数在端点是否收敛, 题目都没说, 也不需要用.

> **记号对齐**: 课件 Ch4 §7 的 $R_n(x)=f(x)-T_{n-1}(x)$ 是「$n-1$ 次 Taylor 多项式之后的余项」, 对应 $n$ 阶导数. 下面的 $n$ 一律按这个意义使用: 先展开到 $x^{n-1}$, 余项含 $f^{(n)}(\xi)x^n/n!$.

---

## 2. Question 1 (a) — Taylor 级数在 $(-r,r)$ 上等于 $f$

### (a)

**说明**:

目标不是「证明级数收敛」, 而是「证明级数的和**就是** $f(x)$」. 最直接的路线是把 $f$ 写成「$n-1$ 次 Taylor 多项式 $+$ 余项」, 再证余项 $\to0$:

**第 1 步 (Taylor 展开)**. 对固定 $x\in(-r,r)$, 用 Ch4 Thm 7.2 于 $x_0=0$: 存在 $\xi_n$ 介于 $0$ 与 $x$ 之间, 使
$$
f(x)=\sum_{k=0}^{n-1}a_kx^k+\frac{f^{(n)}(\xi_n)}{n!}x^n .
$$
**第 2 步 (一致余项估计)**. 因 $\xi_n$ 介于 $0$ 与 $x$ 之间, 有 $|\xi_n|<|x|<r$, 故 $|f^{(n)}(\xi_n)|<M$. 于是
$$
\bigl|f(x)-T_{n-1}(x)\bigr|\le \frac{M}{n!}|x|^n\le\frac{M}{n!}r^n .
$$
**第 3 步 (夹逼)**. $\dfrac{r^n}{n!}\to0$ (阶乘增长快于任何指数; 也可由 $\sum r^n/n!=e^r$ 收敛得通项趋零), 夹逼即得 $T_{n-1}(x)\to f(x)$.

**为什么必须用一致界**: 上面的 $\xi_n$ 同时依赖 $x$ 与 $n$, 无法直接控制; 但 $M$ 控制整个区间, 所以估计对**所有** $x$ 同时成立 — 这不仅证出逐点收敛, 还免费得到**在 $(-r,r)$ 上一致收敛**, 因为右端与 $x$ 无关.

**易错点**:

- 只证「$\sum a_nx^n$ 收敛」不够: 收敛只说明有和 $S(x)$, 必须另证 $S(x)=f(x)$ (这正是余项估计的作用). 历史上 $e^{-1/x^2}$ 型平坦函数就是「级数收敛但和不是 $f$」的反例 (Ch4 Ex 7.11), 本题的一致界恰好排除了它.
- 不要试图对 $f$ 直接「展开再展开」或用中值定理反复套; 一步 Taylor 就够.
- 端点 $x=\pm r$ 不在定义域内, 不要讨论.

**Answer**:

> Fix $x\in(-r,r)$; for $x=0$ the identity is immediate since both sides equal $f(0)=a_0$. Assume $x\ne0$ and fix $n\ge1$. Since $f$ is $C^\infty$ on $(-r,r)$, Taylor's theorem with Lagrange remainder (applied at $x_0=0$) gives a point $\xi_n$ between $0$ and $x$ such that
> $$
> f(x)=\sum_{k=0}^{n-1}\frac{f^{(k)}(0)}{k!}x^k+\frac{f^{(n)}(\xi_n)}{n!}x^n
> =\sum_{k=0}^{n-1}a_kx^k+\frac{f^{(n)}(\xi_n)}{n!}x^n .
> $$
> Because $|\xi_n|<|x|<r$, the hypothesis yields $|f^{(n)}(\xi_n)|<M$, hence
> $$
> \left|f(x)-\sum_{k=0}^{n-1}a_kx^k\right|
> =\frac{|f^{(n)}(\xi_n)|}{n!}|x|^n
> \le\frac{M}{n!}|x|^n
> \le\frac{M}{n!}r^n .
> $$
> The right-hand side does not depend on $x$ and tends to $0$ as $n\to\infty$, since $\sum_{n\ge0}r^n/n!=e^r$ converges and therefore $r^n/n!\to0$. Consequently
> $$
> \lim_{n\to\infty}\sum_{k=0}^{n-1}a_kx^k=f(x),
> $$
> that is,
> $$
> f(x)=\sum_{n=0}^{\infty}a_nx^n=\sum_{n=0}^{\infty}\frac{f^{(n)}(0)}{n!}x^n
> \qquad\text{for all }x\in(-r,r).
> $$
> Moreover the estimate is uniform in $x$, so the Taylor series converges to $f$ uniformly on $(-r,r)$.

---

## 3. Question 1 (b) — 根值极限的上界 $r\lim\lvert a_n\rvert^{1/n}\le1$

### (b)

**说明**:

**直观**: 若 $L=\lim|a_n|^{1/n}$ 存在, 则 $R=1/L$ 是幂级数 $\sum a_nx^n$ 的收敛半径 (Cauchy–Hadamard). (a) 已证该级数在整段 $(-r,r)$ 上收敛, 所以「收敛半径至少是 $r$」, 即 $1/L\ge r$, 也就是 $rL\le1$. 本题就是把这句话写成严格证明.

**主解 (反证, 最短)**: 若 $rL>1$, 则 $\frac1L<r$, 可取 $x$ 满足 $\frac1L<|x|<r$. 对这个 $x$,
$$
|a_nx^n|^{1/n}=|x|\,|a_n|^{1/n}\longrightarrow L|x|>1 .
$$
取 $q$ 使 $1<q<L|x|$; 则当 $n$ 充分大时 $|a_nx^n|^{1/n}>q$, 即 $|a_nx^n|>q^n\to\infty$, 通项不趋于 $0$, 故 $\sum a_nx^n$ 发散. 但 (a) 说它在**每个** $x\in(-r,r)$ 都收敛 (收敛到 $f(x)$), 矛盾. 所以 $rL\le1$.

**另解 (部分和有界 / 上确界)**: 对每个 $|x|<r$, 级数收敛 $\Rightarrow$ 通项 $a_nx^n\to0$ $\Rightarrow$ 有界: $|a_nx^n|\le C_x$. 开 $n$ 次方: $|a_n|^{1/n}|x|\le C_x^{1/n}\to1$, 令 $n\to\infty$ 得 $L|x|\le1$. 这对一切 $|x|<r$ 成立, 取上确界:
$$
rL=\sup_{|x|<r}L|x|\le1 .
$$

**易错点**:

- **循环论证**: 不能写「因 $|x|<r$ 且 $r\le1/L$, 故 $L|x|<1$」— $r\le1/L$ 正是要证的结论. 必须走反证或上确界.
- 只能得到 $\le$: 根值检验在 $L|x|=1$ 时失效, 题面也只要求 $\le$.
- 若 $L=0$: 结论 $rL=0\le1$ 平凡, 反证时须先单独说明 (否则 $\frac1L$ 无意义).
- (b) 不保证级数在端点 $\pm r$ 收敛, 也不排除收敛半径严格大于 $r$; 它只说「不能小于 $r$」.

**可选 Remark (交稿不必写)**. 在 Q1 的假设下 $L$ 其实**必然为 $0$**: 由 $|f^{(n)}(0)|<M$ 得 $|a_n|<M/n!$, 故
$$
|a_n|^{1/n}\le\Bigl(\frac{M}{n!}\Bigr)^{1/n}\longrightarrow0\qquad(\text{因 }(n!)^{1/n}\to\infty).
$$
所以 (b) 在这个假设下是平凡的; 但上面的证明只用到 (a) 的结论「级数在 $(-r,r)$ 上收敛」, 因此对任何「Taylor 级数在 $(-r,r)$ 收敛到 $f$」的函数都成立 — 这才是 (b) 真正的内容 (收敛半径 $\ge r$).

**Answer A** (contradiction; recommended):

> Let $L=\lim_{n\to\infty}|a_n|^{1/n}\ge0$. If $L=0$, then $rL=0\le1$ and there is nothing to prove. Assume $L>0$ and suppose, for contradiction, that $rL>1$. Then $1/L<r$, so we may fix $x$ with $1/L<|x|<r$. For this $x$,
> $$
> \lim_{n\to\infty}|a_nx^n|^{1/n}
> =|x|\lim_{n\to\infty}|a_n|^{1/n}
> =L|x|>1 .
> $$
> Choose $q$ with $1<q<L|x|$. By the definition of the limit there is $N$ such that $|a_nx^n|^{1/n}>q$ for all $n\ge N$, hence
> $$
> |a_nx^n|>q^n\ge q>0\qquad(n\ge N).
> $$
> Thus $a_nx^n\not\to0$, so the series $\sum_{n\ge0}a_nx^n$ diverges. This contradicts part (a), which states that this series converges (to $f(x)$) for every $x\in(-r,r)$. Therefore $rL\le1$.

**Answer B** (boundedness of the terms / supremum):

> For every $x$ with $|x|<r$, part (a) shows that $\sum_{n\ge0}a_nx^n$ converges, hence its terms are bounded: there is $C_x>0$ with $|a_nx^n|\le C_x$ for all $n\ge0$. Taking $n$-th roots,
> $$
> |a_n|^{1/n}|x|\le C_x^{1/n}\qquad(n\ge1),
> $$
> and $C_x^{1/n}\to1$ as $n\to\infty$. Passing to the limit gives $L|x|\le1$ for every $|x|<r$. Therefore
> $$
> rL=\sup_{|x|<r}L|x|\le1 .
> $$

---

## 4. Question 1 (c) — $f'$ 的幂级数展开

### (c)

**说明**:

**主解 (推荐, 一步)**: 目标式右端正是「把 (a) 用在 $f'$ 上」的结果. 检查 $g:=f'$ 是否满足 (a) 的全部假设:

- $g^{(n)}=(f')^{(n)}=f^{(n+1)}$: 由假设 $f^{(n+1)}$ 在 $(-r,r)$ 可微, 故 $g^{(n)}$ 可微, 对一切 $n\ge0$ 成立;
- $|g^{(n)}(x)|=|f^{(n+1)}(x)|<M$ 对所有 $x\in(-r,r)$, $n\ge0$.

所以 (a) 对 $g$ 成立 (同一个 $r$, 同一个 $M$):
$$
f'(x)=g(x)=\sum_{n=0}^{\infty}\frac{g^{(n)}(0)}{n!}x^n
=\sum_{n=0}^{\infty}\frac{f^{(n+1)}(0)}{n!}x^n .
$$
令 $m=n+1$, 注意 $n!=(m-1)!$, 即得
$$
f'(x)=\sum_{m=1}^{\infty}\frac{f^{(m)}(0)}{(m-1)!}x^{m-1} .
$$
**这条路线完全避开了「幂级数能否逐项求导」的合法性问题**, 是本题最稳的写法.

**另解 (逐项求导; 用到课程外的两个标准定理, 仅供理解)**: 先注意由 $|f^{(n)}(0)|<M$ 得 $|a_n|\le M/n!$, 于是对**任意** $\rho>0$,
$$
\bigl(n|a_n|\rho^{n-1}\bigr)^{1/n}\le\Bigl(\frac{nM\rho^{n-1}}{n!}\Bigr)^{1/n}\longrightarrow0,
$$
故 $\sum n|a_n|\rho^{n-1}<\infty$ (收敛半径 $\infty$, 与 (b) 的 $R\ge r$ 相容). 固定 $x\in(-r,r)$, 取 $\rho$ 使 $|x|<\rho<r$. 在 $[-\rho,\rho]$ 上:

1. (a) 的估计与 $t$ 无关, 故部分和 $P_N(t)=\sum_{k=0}^{N}a_kt^k$ 在 $[-\rho,\rho]$ 上一致收敛到 $f(t)$;
2. 由 $\sum n|a_n|\rho^{n-1}<\infty$ 及 Weierstrass 判别法, 逐项求导后的级数 $\sum_{n\ge1}na_nt^{n-1}$ 在 $[-\rho,\rho]$ 上一致收敛, 记和为 $g(t)$;
3. 用「导数极限定理」(由 MVT 证: 若 $P_N$ 在一点收敛且 $P_N'\to g$ 一致, 则 $P_N$ 一致收敛到可微函数且极限的导数 $=g$): $f'=g$.

于是
$$
f'(x)=\sum_{n\ge1}na_nx^{n-1}=\sum_{n\ge1}\frac{f^{(n)}(0)}{(n-1)!}x^{n-1}.
$$

**易错点**:

- 直接写「幂级数可以逐项求导」而不说明**在哪里**成立、为什么一致收敛, 是常见扣分点; 逐点收敛不足以保证求导与求和交换.
- 端点 $\pm r$ 不能保证可导, 只对 $|x|<r$ 断言.
- 本题不需要 $f'$ 连续 (虽然它确实连续); 需要的是 $f'$ 满足 (a) 的假设.

**附带推论** (可写进答案末尾, 非必需): 迭代 (a)/(c) 可得对每个 $k\ge0$,
$$
f^{(k)}(x)=\sum_{n=k}^{\infty}\frac{f^{(n)}(0)}{(n-k)!}x^{n-k},\qquad |x|<r,
$$
即 $f$ 在 $(-r,r)$ 上实解析, 且 Taylor 级数可任意次逐项求导.

**Answer A** (apply part (a) to $f'$; recommended):

> Let $g=f'$. For every $n\ge0$ we have $g^{(n)}=f^{(n+1)}$, which is differentiable on $(-r,r)$ by hypothesis, and
> $$
> |g^{(n)}(x)|=|f^{(n+1)}(x)|<M
> $$
> for all $x\in(-r,r)$ and all $n\ge0$. Thus $g$ satisfies exactly the hypotheses of part (a) (with the same $r$ and the same $M$). Applying part (a) to $g$, for every $x\in(-r,r)$,
> $$
> f'(x)=g(x)=\sum_{n=0}^{\infty}\frac{g^{(n)}(0)}{n!}x^n
> =\sum_{n=0}^{\infty}\frac{f^{(n+1)}(0)}{n!}x^n .
> $$
> Re-indexing by $m=n+1$ and using $n!=(m-1)!$ gives
> $$
> f'(x)=\sum_{m=1}^{\infty}\frac{f^{(m)}(0)}{(m-1)!}x^{m-1},
> $$
> which is the required identity (the series converges for every $x\in(-r,r)$).

**Answer B** (term-by-term differentiation):

> (This alternative uses two standard facts beyond the course: the Weierstrass M-test, and the theorem that a uniform limit of differentiable functions with uniformly convergent derivatives is differentiable, with the expected derivative.) Fix $x\in(-r,r)$ and choose $\rho$ with $|x|<\rho<r$. Since $|a_n|\le M/n!$, for every $\rho>0$,
> $$
> \bigl(n|a_n|\rho^{n-1}\bigr)^{1/n}\le\Bigl(\frac{nM\rho^{n-1}}{n!}\Bigr)^{1/n}\longrightarrow0,
> $$
> so the root test gives $\sum_{n\ge1}n|a_n|\rho^{n-1}<\infty$.
>
> (i) By part (a) and the estimate there (with $P_N(t)=\sum_{k=0}^{N}a_kt^k$),
> $$
> \sup_{|t|\le\rho}\bigl|f(t)-P_N(t)\bigr|\le\frac{M}{(N+1)!}\,r^{N+1}\longrightarrow0,
> $$
> so $P_N\to f$ uniformly on $[-\rho,\rho]$.
>
> (ii) By the estimate above and the Weierstrass M-test, the series $\sum_{n\ge1}na_nt^{n-1}$ converges uniformly on $[-\rho,\rho]$. Denote its sum by $g(t)$.
>
> (iii) We use the standard differentiation theorem (a consequence of the mean value theorem): if differentiable functions $P_N$ converge at one point of $[-\rho,\rho]$ and $P_N'\to g$ uniformly on $[-\rho,\rho]$, then $P_N$ converges uniformly to a differentiable function whose derivative is $g$. Here $P_N(0)=a_0$ for all $N$, and $P_N\to f$ by (i); hence $f$ is differentiable on $(-\rho,\rho)$ with $f'=g$.
>
> Therefore, at the given $x$,
> $$
> f'(x)=g(x)=\sum_{n=1}^{\infty}na_nx^{n-1}
> =\sum_{n=1}^{\infty}\frac{f^{(n)}(0)}{(n-1)!}x^{n-1}.
> $$

---

## 5. Question 2 — $\lim_{n\to\infty}\Bigl(\int_a^b f^n\Bigr)^{1/n}=\sup f$

### 5.1 题意与直觉

设 $f$ 在 $[a,b]$ 上连续, $f\ge0$ (默认 $a<b$, 否则积分区间退化, 命题不成立; 见末尾注), 记
$$
S:=\sup_{x\in[a,b]}f(x),\qquad M_n:=\Bigl(\int_a^b f^n\Bigr)^{1/n}.
$$
证明 $M_n\to S$.

**直觉**: $M_n$ 是 $f$ 的 $L^n$ 范数. 当 $n$ 很大时, $f^n$ 被 $f$ 接近最大值的地方**指数放大**, 其它地方贡献可忽略, 所以 $M_n$ 记住的是「最高的那块」, 即 $\max f$. 这就是 $L^n$ 范数 $\to L^\infty$ 范数.

**几何上的两面夹**:

- **上界**: $f\le S$ $\Rightarrow$ $f^n\le S^n$ $\Rightarrow$ $\int f^n\le S^n(b-a)$ $\Rightarrow$ $M_n\le S(b-a)^{1/n}$. 因 $(b-a)^{1/n}\to1$, 得 $\limsup M_n\le S$.
- **下界**: 在最大点 $c$ 附近, $f$ 不小于 $S-\varepsilon$; 这段区间长度 $\ell>0$ 固定, 于是 $\int f^n\ge(S-\varepsilon)^n\ell$, 从而 $M_n\ge(S-\varepsilon)\ell^{1/n}\to S-\varepsilon$. 由 $\varepsilon$ 任意, $\liminf M_n\ge S$.

两边合起来, 极限存在且等于 $S$.

### 5.2 关键细节 (为什么每一步都合法)

**① $S$ 是最大值而不只是上确界.** $[a,b]$ 闭有界, $f$ 连续, 由 Ch3 P2 Thm 5.4 (最大最小值定理) 存在 $c\in[a,b]$ 使 $f(c)=S$; 且 $S\ge0$ (因 $f\ge0$). 用「存在最大点」才能在下界论证中取到 $c$.

**② $\int_a^b f^n$ 存在.** $f$ 连续 $\Rightarrow$ $f^n$ 连续 $\Rightarrow$ $f^n\in\mathcal R[a,b]$ (Ch5 Thm 3.7). 这一步不能省, 否则 $M_n$ 无定义.

**③ 下界的区间长度 $\ell>0$.** 由 $f$ 在 $c$ 连续, 对 $\varepsilon>0$ 存在 $\delta>0$, 当 $x\in[a,b]$ 且 $|x-c|<\delta$ 时 $|f(x)-S|<\varepsilon$, 故 $f(x)>S-\varepsilon$. 令
$$
I=[a,b]\cap(c-\delta,c+\delta),
$$
则 $I$ 是长度
$$
\ell=\min\{b,c+\delta\}-\max\{a,c-\delta\}>0
$$
的区间: 若 $(c-\delta,c+\delta)\subset[a,b]$ 则 $\ell=2\delta$; 靠近端点时被 $[a,b]$ 截断, 但仍有 $\ell\ge\min\{\delta,b-a\}>0$. 所以端点情形不用另证.

**④ 从区间到整体的不等式.** 在 $I$ 上 $f\ge S-\varepsilon\ge0$, 故 $f^n\ge(S-\varepsilon)^n$; 又 $f^n\ge0$ 且 $I\subset[a,b]$, 由 Ch5 Thm 2.6 (区间可加) 与 Thm 2.4 (保序) 得
$$
\int_a^b f^n\ge\int_I f^n\ge(S-\varepsilon)^n\ell .
$$

**⑤ $S=0$ 的情形.** 此时 $f\ge0$ 且 $\max f=0$, 故 $f\equiv0$, $M_n=0\to0=S$. 下界论证里 $S-\varepsilon<0$ 会出问题, 所以必须单独处理.

### 5.3 易错点

- **忘记 $S=0$**: 此时不能取 $\varepsilon\in(0,S)$; 必须先排除.
- **只用 $f(c)=S$ 而不用连续性**: 单点上的值对积分没有贡献; 必须把「$f$ 在 $c$ 附近 $\ge S-\varepsilon$」翻译成一个**长度为正**的区间.
- **误用单调性**: $M_n$ 一般**不**单调. 例如 $b-a>1$, $f\equiv1$ 时 $M_n=(b-a)^{1/n}$ 严格递减. 所以「单调有界」这条路线走不通, 本题只能上下夹逼. (归一化的 $L^n$ 范数 $\bigl(\frac1{b-a}\int f^n\bigr)^{1/n}$ 才单调不减, 那需要 Jensen / Hölder, 本课未讲.)
- **$(b-a)^{1/n}\to1$ 的方向**: 若 $b-a<1$ 则 $(b-a)^{1/n}$ 从下方趋于 $1$; 若 $b-a>1$ 则从上方趋于 $1$. 两种情形都有 $M_n\le S(b-a)^{1/n}\to S$, 不要以为一定 $M_n\le S$.
- **退化区间**: 若 $a=b$, 则 $\int_a^b f^n=0$, $M_n=0$, 而 $S=f(a)$ 可能非零, 命题不成立. 题面按通常约定默认 $a<b$, 交稿时可加一句 "Assume $a<b$".

**Answer**:

> Assume $a<b$. Since $f$ is continuous on the closed bounded interval $[a,b]$, the extreme value theorem gives a point $c\in[a,b]$ with
> $$
> f(c)=S:=\max_{[a,b]}f=\sup_{[a,b]}f\ \ge0 .
> $$
> We prove that $M_n\to S$ by a two-sided estimate.
>
> **Upper bound.** Since $0\le f\le S$ on $[a,b]$, we have $0\le f^n\le S^n$ on $[a,b]$. By monotonicity of the integral,
> $$
> 0\le\int_a^b f^n\le S^n(b-a),
> $$
> hence
> $$
> M_n=\Bigl(\int_a^b f^n\Bigr)^{1/n}\le S\,(b-a)^{1/n}.
> $$
> As $b-a>0$ we have $(b-a)^{1/n}\to1$, so
> $$
> \limsup_{n\to\infty}M_n\le S .
> $$
>
> **Lower bound.** If $S=0$, then $f\equiv0$ and $M_n=0$ for all $n$, so $M_n\to0=S$. Now assume $S>0$, and fix $\varepsilon\in(0,S)$. Since $f$ is continuous at $c$, there is $\delta>0$ such that
> $$
> x\in[a,b],\ |x-c|<\delta\quad\Longrightarrow\quad|f(x)-S|<\varepsilon\quad\Longrightarrow\quad f(x)>S-\varepsilon .
> $$
> The set $I:=[a,b]\cap(c-\delta,c+\delta)$ is an interval of length
> $$
> \ell=\min\{b,c+\delta\}-\max\{a,c-\delta\}>0
> $$
> (it may be truncated by $[a,b]$, but it always contains $c$ and has positive length, since $\ell\ge\min\{\delta,b-a\}>0$). On $I$ we have $f\ge S-\varepsilon\ge0$, so $f^n\ge(S-\varepsilon)^n$ on $I$; and since $f^n\ge0$ on $[a,b]$, additivity and monotonicity of the integral give
> $$
> \int_a^b f^n\ge\int_I f^n\ge(S-\varepsilon)^n\,\ell .
> $$
> Taking $n$-th roots,
> $$
> M_n\ge(S-\varepsilon)\,\ell^{1/n}.
> $$
> Since $\ell^{1/n}\to1$, we get
> $$
> \liminf_{n\to\infty}M_n\ge S-\varepsilon .
> $$
> As $\varepsilon\in(0,S)$ is arbitrary, $\liminf_{n\to\infty}M_n\ge S$.
>
> Combining the two estimates,
> $$
> S\le\liminf_{n\to\infty}M_n\le\limsup_{n\to\infty}M_n\le S,
> $$
> so the limit exists and
> $$
> \lim_{n\to\infty}\Bigl(\int_a^b f^n\Bigr)^{1/n}=S=\sup_{x\in[a,b]}f(x).
> $$

**注 (可写可不写)**: 题面写 "$\sup$" 而非 "$\max$", 是因为对一般有界函数只能用上确界; 这里 $f$ 连续, 上确界由最大最小值定理取到, 故两者相等. 另: 当 $S>0$, $b-a>1$ 且 $f\equiv S$ 时 $M_n=S(b-a)^{1/n}>S$, 可见 $M_n$ 可能从**上方**逼近 $S$ (甚至递减, 如 $[0,2]$ 上 $f\equiv1$ 时 $M_n=2^{1/n}$); 所以 $M_n\le S$ 并不总成立, 上界估计中必须保留 $(b-a)^{1/n}$ 这个因子.

---

## 6. 交稿自检清单

- [ ] (a) 写清 Taylor 定理的**条件** (各阶导数连续, 故可用) 与**余项形式** (Lagrange), 并说明 $M$ 与 $x,n$ 无关 $\Rightarrow$ 余项一致趋于 $0$.
- [ ] (b) 先处理 $L=0$; 反证时明确取 $\frac1L<|x|<r$; 结论落到「与 (a) 的收敛性矛盾」.
- [ ] (c) 验证 $f'$ 满足 (a) 的假设 (可微性 + 同一个 $M$); 或逐项求导时补上一致收敛 / M-test / 导数极限定理.
- [ ] Q2 分开 $S=0$ 与 $S>0$; 下界给出长度 $\ell>0$ 的区间; 用 $\liminf/\limsup$ 收口.
- [ ] 内页不写姓名 / UID / Faculty; 只写题号与小问编号.
- [ ] 主证明只用课程已建立的结果 (Taylor, 根值检验, 最大最小值定理, 可积性/保序/区间可加); (c) 的「逐项求导」另解用到课程外的 Weierstrass M-test 与导数极限定理, 若交这个解须自己把这两步补全.
