# Assignment 3 — hand copy

> ⚠️ **2026-12-01 更正**: 原稿 (a) 误答 True, 且证明有漏洞 (把两个**下界**当同一量比较). 官方解为 **False**, 反例: $A=\{(t,t):t\ge0\}\subseteq B=\{x_2\ge0\}$, $u=(2,-1)$. 下面 (a) 已换成反例版; 详细解析见 `Assignment03 解析.md` §1(a).

只抄 **English**. 每问下面的 **中文** 不要写进答卷.

对答案: Q1 F, T, F, T, F. Q2 唯一极小 $(1,0)$, $f=-2$, 乘子 $(0,1,2,0)$. Q3(a) 最小值 $2$, 点 $(0,\pm\sqrt2,0)$. Q3(b) KKT: $(1,1,1)$ 与 $(\sqrt2,0,\sqrt2)$. Q3(c) 最小值 $6$, 只有 $(1,1,1)$; 另一 KKT 不是局部极小. Q4 非凸, 极小 $(-1/3,4/3)$, $f=-2/3$; 迭代函数值 $-1/2$, $-21/32$, $-341/512$. Q5 $\tilde x_1=(1,1)$, $f=2$; $x_1=(1,2)$, $f=1$; 重复投影 Newton 步不收敛到极小. $K=\rho/(2\mu)$, $r=\mu/\rho$.

---

## 1

### (a) False

Take $A=\{(t,t)^T:t\ge0\}$, $B=\{(x_1,x_2)^T:x_2\ge0\}$ and $u=(2,-1)^T$. Both sets are nonempty, closed and convex, and $A\subseteq B$.
Since $u_2<0$, $P_B(u)=(2,0)^T$. Minimizing $\|u-(t,t)\|^2=(t-2)^2+(t+1)^2$ over $t\ge0$ gives $t=1/2$, so $P_A(u)=(1/2,1/2)^T$. Minimizing $\|(2,0)-(t,t)\|^2=(t-2)^2+t^2$ over $t\ge0$ gives $t=1$, so $P_A(P_B(u))=(1,1)^T$.
Hence $P_A(P_B(u))\neq P_A(u)$. (The nested identity only produces lower bounds; it is valid when $u\in B$ or $P_B(u)\in A$.)

**中文**: 嵌套关系只能给出 $\|u-a\|^2\ge\|u-z\|^2+\|z-a\|^2$ 这类**下界**, 两个下界之间不能比大小 -- 原稿正是在这里出错. 先投 $B$ 会把点推到 $A$ 的"错误一侧", 再投 $A$ 就滑到 $(1,1)$.

### (b) True

The inequality $(u-z)^T(v-z)\le 0$ holds for every $v\in C$. For $t\ge 0$ set $\tilde u=z+t(u-z)$. Then $\tilde u-z=t(u-z)$, so
$$
(\tilde u-z)^T(v-z)=t(u-z)^T(v-z)\le 0\qquad\forall v\in C.
$$
Thus $P_C(\tilde u)=z$.

**中文**: 从投影点沿着指向 $u$ 的射线往外走, 法向不变, 只多一个非负倍数 $t$. 变分不等式仍然成立, 投影点还是 $z$.

### (c) False

Complementary slackness only requires $\lambda_i g_i(x)=0$. An active constraint may have multiplier $0$.

Counterexample: minimize $x^2$ subject to $x\le 0$. The unique minimizer is $x=0$, and $g(0)=0$. Stationarity is $2x+\lambda=0$, so $\lambda=0$. Thus $(x,\lambda)=(0,0)$ is a KKT pair with an active inequality and $\lambda\not>0$.

**中文**: 互补松弛只要求乘积为 $0$, 不要求主动乘子严格正. 退化时主动约束的乘子可以是 $0$. 反例要代回平稳式验算.

### (d) True

At a KKT point, complementary slackness forces every inactive multiplier to be $0$. Stationarity is then a linear equation in the active multipliers $(\lambda_{\mathcal A(x)},\nu)$, whose columns are $\{\nabla g_i(x):i\in\mathcal A(x)\}$ and $\{\nabla h_j(x)\}$. LICQ says these gradients are linearly independent, so the system has at most one solution. A multiplier vector exists by assumption, hence it is unique.

**中文**: 非主动乘子已被互补松弛钉死为 $0$. 剩下的是主动梯度作列的线性方程组. LICQ = 这些列无关, 所以解至多一个; 又已知是 KKT 点, 所以恰好一个.

### (e) False

Since $t\mapsto t^3$ is strictly increasing, $g(x)^3\le 0$ iff $g(x)\le 0$: the feasible set is unchanged. But $\nabla(g^3)=3g^2\nabla g$, which vanishes on $\{g=0\}$.

Counterexample: minimize $-x$ subject to $x\le 0$. At $x=0$, stationarity $-1+\lambda=0$ gives $\lambda=1\ge 0$, so $x=0$ is a KKT point. For $x^3\le 0$, stationarity is $-1+\lambda\cdot 3x^2=0$. At $x=0$ this is $-1=0$, which is impossible. Thus $x=0$ is no longer a KKT point.

**中文**: 可行集没变, 但边界上新约束的梯度变成 $0$, 平稳式对不上. 原问题的 KKT 点可以不再是新问题的 KKT 点.

---

## 2

### (a)

The set $C=[0,1]^2$ is a product of convex sets, hence convex. It is compact.
$$
\nabla f(x)=\begin{pmatrix}2x_1+x_2-3\\ x_1+2x_2+1\end{pmatrix},\qquad
\nabla^2 f(x)=\begin{pmatrix}2&1\\1&2\end{pmatrix}.
$$
The leading minors are $2>0$ and $\det=3>0$, so $\nabla^2 f\succ 0$. Thus $f$ is strictly convex, and a minimizer over $C$ is unique. Existence follows from continuity on a compact set.

On $C$, $\partial_2 f=x_1+2x_2+1\ge 1>0$. If $x_2>0$, the feasible direction $(0,-1)$ has negative directional derivative, so no minimizer has $x_2>0$. On $x_2=0$, $x_1\in[0,1]$,
$$
\phi(x_1)=x_1^2-3x_1,\qquad \phi'(x_1)=2x_1-3<0.
$$
Hence the minimum on this edge is at $x_1=1$. At $x^\star=(1,0)^T$, $\nabla f(x^\star)=(-1,2)^T$, and for every $v\in C$
$$
\nabla f(x^\star)^T(v-x^\star)=-(v_1-1)+2v_2\ge 0,
$$
since $v_1\le 1$ and $v_2\ge 0$. Therefore $x^\star$ is the unique global minimizer, and $f(x^\star)=-2$.

**中文**: 海森用顺序主子式判定正定即可, 不必算特征值 (特征值是 $1$ 和 $3$). $\partial_2 f$ 在盒子上恒正, 所以最优必须贴在 $x_2=0$; 这条边上 $\phi'$ 恒负, 所以 $x_1$ 取到右端点. 最后用变分不等式确认这个点确实是极小, 严格凸给出唯一.

### (b)

Write $g_1=-x_1$, $g_2=x_1-1$, $g_3=-x_2$, $g_4=x_2-1$, and $\mu\ge 0$. Stationarity is
$$
2x_1+x_2-3-\mu_1+\mu_2=0,\qquad x_1+2x_2+1-\mu_3+\mu_4=0,
$$
together with feasibility and $\mu_i g_i(x)=0$.

At $x=(1,0)^T$, the active constraints are $g_2$ and $g_3$, so $\mu_1=\mu_4=0$. Stationarity gives $\mu_2=1$ and $\mu_3=2$. Thus $\mu=(0,1,2,0)$ is a KKT multiplier vector.

Active bound gradients are distinct signed basis vectors, so LICQ holds at every feasible point. Since $f$ and the constraints are convex, every KKT point is a global minimizer. The minimizer is unique, so the primal KKT point is unique; LICQ makes the multipliers unique. The only KKT point is $x=(1,0)^T$, $\mu=(0,1,2,0)$.

**中文**: 四个仿射不等式就是盒子. $(1,0)$ 处主动的是 $x_1\le 1$ 和 $x_2\ge 0$. 凸问题的 KKT 点必是全局极小, 极小唯一, 再加 LICQ, 乘子也唯一. 所以不用再扫其他主动集.

### (c)

The variational inequality splits by coordinates: it holds iff, for each $i$,
$$
\partial_i F(x)=0 \ (x_i\in(0,1)),\quad
\partial_i F(x)\ge 0 \ (x_i=0),\quad
\partial_i F(x)\le 0 \ (x_i=1).
$$
(One coordinate may move in $[0,1]$ while the others stay fixed.)

KKT for $-x_i\le 0$ and $x_i-1\le 0$ is $\partial_i F-\lambda_i+\mu_i=0$ with $\lambda_i,\mu_i\ge 0$, $\lambda_i x_i=0$, and $\mu_i(x_i-1)=0$.

If $x_i\in(0,1)$, then $\lambda_i=\mu_i=0$, so $\partial_i F=0$. If $x_i=0$, then $\mu_i=0$ and $\partial_i F=\lambda_i\ge 0$. If $x_i=1$, then $\lambda_i=0$ and $\partial_i F=-\mu_i\le 0$.

Conversely, the coordinate conditions produce multipliers $\lambda_i=\max\{\partial_i F(x),0\}$ and $\mu_i=\max\{-\partial_i F(x),0\}$. At most one is positive, and they satisfy KKT. Thus the variational inequality holds iff such multipliers exist.

**中文**: 盒子是坐标可分离的, 变分不等式就是每个坐标的符号条件: 内部梯度为 $0$, 下边界梯度非负, 上边界梯度非正. 这和两条界约束的 KKT 逐坐标同一件事. 反方向用正部把梯度拆成 $\lambda_i$ 和 $\mu_i$.

---

## 3

### (a)

Feasibility forces $x_3=x_1$ and $x_1^2+x_2^2=2$. Then $\|x\|^2=2+x_1^2\le 4$, so the feasible set is closed and bounded, hence compact. A continuous $f$ attains its minimum.

Now $\nabla h_1=(2x_1,2x_2,0)^T$ and $\nabla h_2=(-1,0,1)^T$. If $a\nabla h_1+b\nabla h_2=0$, the third coordinate gives $b=0$, then $a x_1=a x_2=0$. Feasibility forbids $x_1=x_2=0$, so $a=0$. The constraint gradients are independent at every feasible point.

On the feasible set, $(x_1-x_3)^2=0$, so
$$
\nabla f(x)=\Bigl(\frac{20x_1}{(1+x_1^2)^2},\ 2x_2,\ 0\Bigr)^T.
$$
Lagrange's equation and the third coordinate give $\nu_2=0$. The second coordinate gives $x_2(1+\nu_1)=0$.

- If $x_2=0$, then $x_1=\pm\sqrt 2$ and $x_3=x_1$. The first coordinate gives $\nu_1=-10/9$. Both points have $f=20/3$.
- If $\nu_1=-1$, the first coordinate gives $x_1\bigl(20/(1+x_1^2)^2-2\bigr)=0$. Then $x_1=0$, or $x_1^2=\sqrt{10}-1$. Since $\sqrt{10}>3$, one has $\sqrt{10}-1>2$, which contradicts $x_1^2\le 2$. The remaining points are $(0,\pm\sqrt 2,0)^T$, both with $f=2$.

Every minimizer is a Lagrange point because regularity holds everywhere. Comparing values, the minimum is $2$, attained exactly at $(0,\sqrt 2,0)^T$ and $(0,-\sqrt 2,0)^T$.

**中文**: 可行集是半径 $\sqrt 2$ 的圆 ($x_3$ 被 $x_1$ 绑住), 紧. 两个约束梯度在圆上无关. 代入 $x_3=x_1$ 后第三分量强迫 $\nu_2=0$, 第二分量是 $x_2(1+\nu_1)=0$. $\nu_1=-1$ 且 $x_1\neq 0$ 会要求 $x_1^2=\sqrt{10}-1>2$, 不可行. 比较 $20/3$ 和 $2$, 最小值是 $2$.

### (b)

Add $g_1=1-x_1\le 0$ and $g_2=-x_2\le 0$. Feasible points satisfy $x_3=x_1$, $x_1\in[1,\sqrt 2]$, and $x_2=\sqrt{2-x_1^2}$.

The gradients $\nabla h_1,\nabla h_2$ stay independent. If $g_1$ is active then $x=(1,1,1)^T$, and $\{\nabla h_1,\nabla h_2,\nabla g_1\}$ are independent. If $g_2$ is active then $x=(\sqrt 2,0,\sqrt 2)^T$, and $\{\nabla h_1,\nabla h_2,\nabla g_2\}$ are independent. Both inequalities cannot be active, since $1^2+0^2\neq 2$. Thus LICQ holds at every feasible point.

With $x_3=x_1$, stationarity and $\nu_2=0$ reduce to
$$
\frac{20x_1}{(1+x_1^2)^2}+2\nu_1 x_1-\lambda_1=0,\qquad
2x_2(1+\nu_1)-\lambda_2=0,
$$
and $\lambda_1(1-x_1)=\lambda_2 x_2=0$, $\lambda\ge 0$.

- If $x_1\in(1,\sqrt 2)$, then $\lambda_1=\lambda_2=0$, so $\nu_1=-1$. As in (a), this has no solution on the arc.
- At $(1,1,1)^T$: $\lambda_2=0$ and $\nu_1=-1$ give $\lambda_1=20/4-2=3\ge 0$. So $\nu=(-1,0)$, $\lambda=(3,0)$.
- At $(\sqrt 2,0,\sqrt 2)^T$: $\lambda_1=0$, the second equation gives $\lambda_2=0$, and the first gives $\nu_1=-10/9$. So $\nu=(-10/9,0)$, $\lambda=(0,0)$.

These are the only KKT points.

**中文**: 不等式把圆裁成 $x_1$ 从 $1$ 到 $\sqrt 2$, $x_2\ge 0$ 的一段弧. 弧内部没有 KKT; 两个端点都是, 乘子如上. $(1,1,1)$ 处 $\lambda_1=5-2=3$. 两个不等式不能同时主动.

### (c)

On this arc, $f(x)=10x_1^2/(1+x_1^2)+2-x_1^2$. Set $t=x_1^2\in[1,2]$ and $\phi(t)=10t/(1+t)+2-t$. Then
$$
\phi'(t)=\frac{10-(1+t)^2}{(1+t)^2}.
$$
For $t\in[1,2]$, $(1+t)^2\le 9<10$, so $\phi'>0$ and $\phi$ is strictly increasing. The unique global minimizer is $(1,1,1)^T$, with value $\phi(1)=6$.

The other KKT point $(\sqrt 2,0,\sqrt 2)^T$ has $f=20/3>6$. It is the maximum of $f$ on the arc: every neighborhood contains feasible points with smaller $t$ and hence strictly smaller $f$. It is not a local minimizer. Therefore not every KKT point is a local minimizer.

**中文**: 弧上目标只取决于 $t=x_1^2$, 而且在 $[1,2]$ 上严格递增. 最小在左端点, 值 $6$. 右端点是这段弧的最大值, 往弧内走函数值下降, 所以那个 KKT 点不是局部极小. 问题非凸, KKT 不必是局部极小.

---

## 4

### (a)

The Hessian of $f$ is $\mathrm{diag}(4,-1)$, which is indefinite, so $f$ is not convex on $\mathbb{R}^2$.

On $C$, $x_2=1-x_1$ and
$$
\psi(x_1)=2x_1^2-\frac12(1-x_1)^2=\frac32 x_1^2+x_1-\frac12.
$$
Then $\psi''=3>0$, so $\psi$ is strictly convex and has a unique minimizer. Solving $\psi'=3x_1+1=0$ gives $x_1=-1/3$ and $x_2=4/3$. Thus
$$
x^\star=\Bigl(-\frac13,\frac43\Bigr)^T
$$
is the unique global minimizer of $f$ over $C$, and $f(x^\star)=-2/3$.

The set $C$ is the hyperplane with normal $(1,1)^T$. For any $u\in\mathbb{R}^2$,
$$
P_C(u)=u-\frac{u_1+u_2-1}{2}\begin{pmatrix}1\\1\end{pmatrix}.
$$

**中文**: 海森有负特征值, $f$ 在全平面非凸, 而且沿 $x_2$ 可以走到 $-\infty$. 限制到直线 $x_1+x_2=1$ 后变成严格凸的一元二次, 临界点唯一. 投影就是减去法向 $(1,1)$ 上的残差, 分母是 $\|n\|^2=2$.

### (b)

Here $\nabla f(x)=(4x_1,-x_2)^T$ and $\alpha=1/2$. Start at $x_0=(0,1)^T$, so $f(x_0)=-1/2$. Then
$$
x_0-\alpha\nabla f(x_0)=(0,3/2)^T,\qquad x_1=P_C(0,3/2)^T=(-1/4,5/4)^T,
$$
and $f(x_1)=2(1/16)-(1/2)(25/16)=-21/32$. Next,
$$
\nabla f(x_1)=(-1,-5/4)^T,\qquad x_1-\alpha\nabla f(x_1)=(1/4,15/8)^T,
$$
$$
x_2=P_C(1/4,15/8)^T=(-5/16,21/16)^T,
$$
and $f(x_2)=2(25/256)-(1/2)(441/256)=-341/512$.

**中文**: 每步先走梯度, 再投影回直线. 投影用 (a) 的公式: 两分量之和减去 $1$, 再除以 $2$, 从两个分量里减掉. 三个函数值分别是 $-1/2$, $-21/32$, $-341/512$.

### (c)

Define $G_\alpha(x)=\frac1\alpha\bigl(x-P_D(x-\alpha\nabla F(x))\bigr)$ and write $x^+=P_D(x-\alpha\nabla F(x))$, so $x^+-x=-\alpha G_\alpha(x)$. $L$-smoothness gives
$$
F(x^+)\le F(x)+\nabla F(x)^T(x^+-x)+\frac L2\|x^+-x\|^2.
$$
The projection inequality at $x^+$ with test point $x\in D$ rearranges to $\nabla F(x)^T(x^+-x)\le -\frac1\alpha\|x^+-x\|^2$. Substituting,
$$
F(x^+)\le F(x)-\alpha\Bigl(1-\frac{\alpha L}2\Bigr)\|G_\alpha(x)\|^2.
$$
For $0<\alpha<2/L$, the factor $\gamma:=\alpha(1-\alpha L/2)$ is positive. The iteration satisfies $F(x_{k+1})\le F(x_k)-\gamma\|G_\alpha(x_k)\|^2$. Summing from $k=0$ to $N-1$ and using $F\ge \inf_D F$ gives
$$
\min_{0\le k<N}\|G_\alpha(x_k)\|^2\le\frac B N,\qquad
B=\frac{F(x_0)-\inf_{y\in D}F(y)}{\alpha(1-\alpha L/2)}.
$$
The constant $B$ does not depend on $N$, and $B\ge 0$.

**中文**: 下降引理加上投影不等式, 得到关于梯度映射的充分下降. $\alpha<2/L$ 时系数为正. 把 $N$ 步加起来, 最小的那一项不超过平均值, 所以是 $O(1/N)$. $B$ 的分子是初始间隙, 分母就是这一步的下降系数.

---

## 5

### (a)

Expanding gives $\nabla f(x)=(4x_1+2x_2-10,\ 2x_1+2x_2-6)^T$ and
$$
H_0=\nabla^2 f=\begin{pmatrix}4&2\\2&2\end{pmatrix},\qquad
H_0^{-1}=\begin{pmatrix}1/2&-1/2\\-1/2&1\end{pmatrix}.
$$
At $x_0=(0,0)^T$, $\nabla f(x_0)=(-10,-6)^T$ and $x_0-H_0^{-1}\nabla f(x_0)=(2,1)^T$. Since $C=\{x_1\le 1,\ x_2\le 2\}$,
$$
\tilde x_1=P_C(2,1)^T=(1,1)^T,\qquad f(\tilde x_1)=2.
$$
The quadratic model at $x_0$ is $m(z)=\nabla f(x_0)^T z+\frac12 z^T H_0 z$. Its unconstrained minimizer is $(2,1)\notin C$. At $y=(1,2)^T$,
$$
\nabla f(x_0)+H_0 y=(-2,0)^T,
$$
and $(-2)(v_1-1)\ge 0$ for every $v\in C$. The model is strongly convex, so $x_1=(1,2)^T$ is its unique minimizer on $C$, and $f(x_1)=1$.

Of the two points, only $x_1$ minimizes $f$ over $C$. In fact the same variational inequality for $f$, using $\nabla f(1,2)=(-2,0)^T$, shows that $(1,2)^T$ is the unique global minimizer ($H_0\succ 0$).

At $(1,1)^T$, $\nabla f=(-4,-2)^T$ and $(1,1)-H_0^{-1}\nabla f(1,1)=(2,1)^T$, whose projection is $(1,1)^T$. Repeating $x\mapsto P_C\bigl(x-\nabla^2f(x)^{-1}\nabla f(x)\bigr)$ stays at $(1,1)^T$. This point is not a minimizer, so the iteration does not converge to a minimizer of $f$ over $C$.

**中文**: 真正的 projected Newton 是在 $C$ 上极小化二次模型, 不是把 Newton 步再投影. 模型的无约束极小 $(2,1)$ 在 $C$ 外; 模型 (以及 $f$) 在 $C$ 上的极小是 $(1,2)$, 函数值 $1$. 投影 Newton 步把 $(2,1)$ 投成 $(1,1)$, 函数值 $2$, 而且 $(1,1)$ 是这个映射的不动点, 所以会卡在非最优点.

### (b)

The model $z\mapsto \nabla f(x_k)^T(z-x_k)+\frac12(z-x_k)^T H_k(z-x_k)$ is differentiable and strongly convex on $C$, because $H_k=\nabla^2 f(x_k)\succeq\mu I\succ 0$. Its unique minimizer is characterized by the model variational inequality. That inequality at $y$ is exactly (2). Hence $y=x_{k+1}$ iff (2) holds.

Setting $y=x_k$ in (2) gives $x_{k+1}=x_k$ iff $\nabla f(x_k)^T(v-x_k)\ge 0$ for every $v\in C$. For differentiable $\mu$-strongly convex $f$, this is the variational inequality for the unique minimizer of $f$ over $C$. Therefore $x_{k+1}=x_k$ iff $x_k=x^\star$.

**中文**: 模型强凸, 所以模型极小点等价于模型的变分不等式, 这就是 (2). 不动点 $x_{k+1}=x_k$ 把 (2) 收成原问题的变分不等式, 而强凸可微函数在闭凸集上的极小点由这个变分不等式唯一刻画.

### (c)

Let $e_k=x_k-x^\star$ and $y=x_{k+1}$. Use (2) at $v=x^\star$:
$$
\bigl(\nabla f(x_k)+H_k(e_{k+1}-e_k)\bigr)^T e_{k+1}\le 0,
$$
so $e_{k+1}^T H_k e_{k+1}\le \bigl(H_k e_k-\nabla f(x_k)\bigr)^T e_{k+1}$. Optimality of $x^\star$ gives $\nabla f(x^\star)^T e_{k+1}\ge 0$. Adding it,
$$
e_{k+1}^T H_k e_{k+1}
\le\bigl(H_k e_k-\nabla f(x_k)+\nabla f(x^\star)\bigr)^T e_{k+1}
\le\|H_k e_k-\nabla f(x_k)+\nabla f(x^\star)\|\,\|e_{k+1}\|.
$$
Since $H_k\succ 0$, $\lambda_{\min}(H_k)\ge 1/\|H_k^{-1}\|$, and the left side is at least $\|e_{k+1}\|^2/\|H_k^{-1}\|$. Cancel $\|e_{k+1}\|$ (the claim is immediate if it is zero) to obtain (3).

**中文**: 提示要的是二次型 $e_{k+1}^T H_k e_{k+1}$ 的上下界. 上界: (2) 取 $v=x^\star$, 再加上 $x^\star$ 自己的变分不等式, 然后 Cauchy--Schwarz. 下界: 最小特征值至少是 $1/\|H_k^{-1}\|$. 两边约掉一个 $\|e_{k+1}\|$ 就是 (3).

### (d)

By the fundamental theorem of calculus,
$$
H_k e_k-\nabla f(x_k)+\nabla f(x^\star)
=\int_0^1\bigl(\nabla^2 f(x_k)-\nabla^2 f(x^\star+t e_k)\bigr)e_k\,dt.
$$
Hessian $\rho$-Lipschitz continuity bounds the integrand by $\rho(1-t)\|e_k\|^2$, so the integral has norm at most $(\rho/2)\|e_k\|^2$. Strong convexity gives $\|H_k^{-1}\|\le 1/\mu$. Combined with (3),
$$
\|x_{k+1}-x^\star\|\le K\|x_k-x^\star\|^2,\qquad K:=\frac{\rho}{2\mu}.
$$
Take $r:=\mu/\rho$. If $\|x_0-x^\star\|\le r$, then $K\|e_0\|\le 1/2$, and
$$
\|e_k\|\le \frac1K\bigl(K\|e_0\|\bigr)^{2^k}\le \frac{2\mu}{\rho}\Bigl(\frac12\Bigr)^{2^k}\to 0.
$$
The inequality $\|e_{k+1}\|\le K\|e_k\|^2$ is quadratic convergence.

**中文**: 积分余项把 (3) 的右边收成 $O(\|e_k\|^2)$, 常数是 $\rho/2$; 再乘 $\|H^{-1}\|\le 1/\mu$, 得到 $K=\rho/(2\mu)$. 不要抄 $r=2\mu/\rho$: 那时 $Kr=1$, 误差上界只说明不增大, 等号时推不出趋于 $0$. 题面要的是 $\|x_0-x^\star\|\le r$ 就保证收敛, 所以取 $r=\mu/\rho$, 此时 $Kr\le 1/2$.

---

## AI-use declaration

AI use: Level 2. Tool(s): Cursor. Parts and purpose: developing proofs and checking algebra for Assignment 3. Checks: re-derived the KKT systems, projection formula, iterates, and the local radius. I take responsibility for my submitted work.

**中文**: 声明必须附在 PDF 末尾, 漏了扣 50. 若你实际只用 AI 查了概念或改语言, 把 Level 改成 1, 并改 Parts and purpose. 上面按「证明和计算都用 AI 对过」写成 Level 2.
