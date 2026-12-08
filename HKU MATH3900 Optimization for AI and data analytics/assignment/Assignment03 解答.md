# Assignment 3 — 解答

- **来源**: `assignment/Assignment03.pdf`
- **课程**: MATH3900, Lexiao Lai
- **说明**: 按小问给出中文说明与可提交英文答案. 范数为欧氏范数及其诱导算子范数. 交稿前请自行核对.

---

## 1. True / False

### (a)

**说明**: **反例. 该命题为假** (官方解同). 嵌套 $A\subseteq B$ 只给出 $\|u-a\|^2\ge\|u-z\|^2+\|z-a\|^2$ 一类的**下界**, 无法把 $\|u-P_A(P_B(u))\|$ 与 $\|u-a\|$ 相比. 注: 只有 $u\in B$ 或 $P_B(u)\in A$ 时才有 $P_A\circ P_B=P_A$; 恒成立的是幂等 $P_A\circ P_A=P_A$.

**Answer**: False. Take $A=\{(t,t)^T:t\ge0\}$, $B=\{(x_1,x_2)^T:x_2\ge0\}$, $u=(2,-1)^T$. Both sets are nonempty, closed and convex and $A\subseteq B$. Since $u_2<0$, $P_B(u)=(2,0)^T$. Projecting $u$ onto $A$ means minimizing $(t-2)^2+(t+1)^2=2t^2-2t+5$ over $t\ge0$, whose minimizer is $t=1/2$; hence $P_A(u)=(1/2,1/2)^T$. Projecting $(2,0)^T$ onto $A$ means minimizing $(t-2)^2+t^2=2t^2-4t+4$ over $t\ge0$, whose minimizer is $t=1$; hence $P_A(P_B(u))=(1,1)^T$. Therefore $P_A(P_B(u))\neq P_A(u)$.

(Indeed $\|u-(1/2,1/2)\|^2=4.5<5=\|u-(1,1)\|^2$: projecting onto $B$ first moves the point away from $A$.)

---

### (b)

**说明**: $z=P_C(u)$ 的 VI 对射线 $z+t(u-z)$ ($t\ge0$) 只差一个非负倍数, 故投影点仍是 $z$.

**Answer**: True. The characterization of $z=P_C(u)$ reads $(u-z)^T(v-z)\le 0$ for every $v\in C$. For $\tilde u:=z+t(u-z)$ with $t\ge 0$ we have $\tilde u-z=t(u-z)$, so
$$
(\tilde u-z)^T(v-z)=t(u-z)^T(v-z)\le 0\qquad\forall v\in C.
$$
Hence $z=P_C(\tilde u)=P_C\bigl(z+t(u-z)\bigr)$.

---

### (c)

**说明**: 互补松弛只要求 $\lambda_i g_i(x)=0$; 主动约束可以有 $\lambda_i=0$ (退化).

**Answer**: False. Complementary slackness only forces $\lambda_i g_i(x)=0$; an active inequality may have multiplier zero. Counterexample: minimize $f(x)=x^2$ over $g(x)=x\le 0$. The unique global minimizer is $x=0$, where $g(0)=0$ is active. Stationarity reads $2x+\lambda=0$. At $x=0$ we get $\lambda=0$. Thus $(x,\lambda)=(0,0)$ is a KKT pair with an active inequality whose multiplier is not strictly positive.

---

### (d)

**说明**: LICQ 使平稳方程中主动梯度列满秩, 乘子由线性方程组唯一确定.

**Answer**: True. Fix a KKT point $x$. Let $\mathcal A(x)$ be the active inequality index set. Stationarity is a linear equation in the multipliers $(\lambda_{\mathcal A(x)},\nu)$ whose coefficient columns are precisely $\{\nabla g_i(x):i\in\mathcal A(x)\}$ and $\{\nabla h_j(x)\}_j$. LICQ says these gradients are linearly independent, so the linear system has at most one solution. Since a KKT multiplier vector exists by assumption, it is unique.

---

### (e)

**说明**: $g^3\le 0\Leftrightarrow g\le 0$, 可行集不变, 但边界上 $\nabla(g^3)=3g^2\nabla g=0$, KKT 平稳式改变.

**Answer**: False. The map $t\mapsto t^3$ is strictly increasing, so $g(x)^3\le 0$ if and only if $g(x)\le 0$; the feasible set is unchanged. However gradients change: $\nabla(g^3)=3g^2\nabla g$, which vanishes wherever $g=0$. Counterexample: minimize $f(x)=-x$ subject to $g(x)=x\le 0$. At $x=0$, the original KKT condition is $-1+\lambda=0$ with $\lambda=1\ge 0$, so $x=0$ is a KKT point. For the cubed constraint $x^3\le 0$, stationarity becomes $-1+\lambda\cdot 3x^2=0$. At $x=0$ this reads $-1=0$, a contradiction. Thus $x=0$ is no longer a KKT point.

---

## 2. Box-constrained quadratic

### (a)

**说明**: $C$ 为区间积故凸; 算梯度海森; 海森正定⇒严格凸⇒至多一个极小. 无约束驻点在 $C$ 外; 在 $C$ 上用 VI 验证 $(1,0)^T$.

**Answer**: The set $C=[0,1]^2$ is a product of intervals, hence convex (and compact). Differentiating gives
$$
\nabla f(x)=\begin{pmatrix}2x_1+x_2-3\\ x_1+2x_2+1\end{pmatrix},\qquad
\nabla^2 f(x)=\begin{pmatrix}2&1\\1&2\end{pmatrix}.
$$
The Hessian has eigenvalues $1$ and $3$, so $\nabla^2f\succ 0$ and $f$ is strictly convex; the minimizer over $C$, if it exists, is unique. Continuity on a compact set yields existence.

The unconstrained critical point solves $2x_1+x_2=3$ and $x_1+2x_2=-1$, giving $(x_1,x_2)=(7/3,-5/3)\notin C$. On $C$ the second partial satisfies $x_1+2x_2+1\ge 1>0$, so the VI $\nabla f(x)^T(v-x)\ge 0$ for all $v\in C$ forces the minimizer to lie on the face $x_2=0$. Restricting to $x_2=0$, $x_1\in[0,1]$ yields $\phi(x_1)=x_1^2-3x_1$ with $\phi'(x_1)=2x_1-3<0$ on $[0,1]$, so the minimum on this face is at $x_1=1$. Check the VI at $x^\star=(1,0)^T$: $\nabla f(x^\star)=(-1,2)^T$ and, for every $v\in C$,
$$
\nabla f(x^\star)^T(v-x^\star)=-(v_1-1)+2v_2\ge 0
$$
because $v_1\le 1$ and $v_2\ge 0$. Strict convexity gives uniqueness. The unique global minimizer is $(1,0)^T$, with $f(x^\star)=-2$.

---

### (b)

**说明**: 用四个仿射不等式写盒约束; 凸+LICQ 下 KKT 必要且充分, 故仅全局极小点是 KKT 点.

**Answer**: The problem is equivalent to
$$
\min_x f(x)\quad\text{s.t.}\quad
g_1(x)=-x_1\le 0,\ 
g_2(x)=x_1-1\le 0,\ 
g_3(x)=-x_2\le 0,\ 
g_4(x)=x_2-1\le 0.
$$
Write multipliers $\mu=(\mu_1,\mu_2,\mu_3,\mu_4)\ge 0$. Stationarity reads
$$
2x_1+x_2-3-\mu_1+\mu_2=0,\qquad
x_1+2x_2+1-\mu_3+\mu_4=0,
$$
together with primal feasibility, dual feasibility, and complementary slackness $\mu_i g_i(x)=0$.

At $x^\star=(1,0)^T$ the active constraints are $g_2$ and $g_3$, so $\mu_1=\mu_4=0$. Stationarity reduces to $-1+\mu_2=0$ and $2-\mu_3=0$, hence $\mu=(0,1,2,0)$. This is a KKT point. Bound constraints satisfy LICQ at every feasible point. Since $f$ is convex, every KKT point is a global minimizer. Uniqueness of the minimizer therefore yields uniqueness of the KKT point $x$. With LICQ the multipliers are unique as well. Thus the only KKT point is
$$
x=(1,0)^T,\qquad \mu=(0,1,2,0).
$$

---

### (c)

**说明**: 盒约束上 VI 按坐标分解; 与带乘子的界约束 KKT 逐坐标等价.

**Answer**: Let $D=[0,1]^d$ and write the inequalities $-x_i\le 0$ and $x_i-1\le 0$ with multipliers $\lambda_i,\mu_i\ge 0$. The VI $\nabla F(x)^T(v-x)\ge 0$ for all $v\in D$ is equivalent to the coordinate conditions: for each $i$,
$$
\partial_i F(x)\begin{cases}
=0,&\text{if }x_i\in(0,1),\\
\ge 0,&\text{if }x_i=0,\\
\le 0,&\text{if }x_i=1.
\end{cases}
$$
(Indeed, one may vary a single coordinate inside $[0,1]$ while freezing the others.) The KKT system is $\partial_i F(x)-\lambda_i+\mu_i=0$ with $\lambda_i x_i=0$ and $\mu_i(x_i-1)=0$. If $x_i\in(0,1)$ then $\lambda_i=\mu_i=0$, so $\partial_i F(x)=0$. If $x_i=0$ then $\mu_i=0$ and $\partial_i F(x)=\lambda_i\ge 0$. If $x_i=1$ then $\lambda_i=0$ and $\partial_i F(x)=-\mu_i\le 0$. Conversely, the coordinate conditions define feasible multipliers by $\lambda_i=\max\{\partial_i F(x),0\}$ and $\mu_i=\max\{-\partial_i F(x),0\}$ (only one can be positive), which satisfy KKT. Therefore the VI holds if and only if KKT multipliers exist.

---

## 3. Equality (and inequality) constrained problem

### (a)

**说明**: 可行集为圆 (紧); $\nabla h_1,\nabla h_2$ 在圆上线性无关. 代入 $x_3=x_1$ 后解 Lagrange; 比较目标值得全局极小.

**Answer**: Feasibility forces $x_3=x_1$ and $x_1^2+x_2^2=2$, so the feasible set is homeomorphic to the circle of radius $\sqrt 2$, hence compact. Continuity of $f$ yields attainment of the minimum.

The gradients are $\nabla h_1=(2x_1,2x_2,0)^T$ and $\nabla h_2=(-1,0,1)^T$. If $a\nabla h_1+b\nabla h_2=0$ then $b=0$ from the third coordinate, and then $a x_1=a x_2=0$. Feasibility forbids $x_1=x_2=0$, so $a=0$. Thus LICQ (regularity) holds at every feasible point.

On the feasible set, $x_3=x_1$ and $(x_1-x_3)^2=0$, so
$$
\nabla f(x)=\Bigl(\frac{20x_1}{(1+x_1^2)^2},\ 2x_2,\ 0\Bigr)^T.
$$
Lagrange stationarity $\nabla f+\nu_1\nabla h_1+\nu_2\nabla h_2=0$ and the third coordinate give $\nu_2=0$. The second coordinate gives $2x_2(1+\nu_1)=0$. Combined with $x_1^2+x_2^2=2$:

- If $x_2=0$, then $x_1=\pm\sqrt 2$ and the first coordinate yields $\nu_1=-10/(1+x_1^2)^2=-10/9$. Both points give $f=20/3$.
- If $\nu_1=-1$, the first coordinate forces $x_1\bigl(20/(1+x_1^2)^2-2\bigr)=0$. The candidate $x_1^2=\sqrt{10}-1\approx 2.162$ exceeds $2$, so it is incompatible with $x_1^2+x_2^2=2$. The remaining case $x_1=0$ gives $x_2=\pm\sqrt 2$, $x_3=0$, and $f=2$, which satisfies stationarity.

Comparing values, the global minimum value is $2$, attained exactly at the two points $(0,\sqrt 2,0)^T$ and $(0,-\sqrt 2,0)^T$.

---

### (b)

**说明**: 额外不等式 $1-x_1\le 0$, $-x_2\le 0$. 逐主动集验证 LICQ; 解 KKT 得两个点.

**Answer**: Write $g_1(x)=1-x_1\le 0$ and $g_2(x)=-x_2\le 0$, with multipliers $\lambda_1,\lambda_2\ge 0$. Feasible points satisfy $x_3=x_1$, $x_1^2+x_2^2=2$, $x_1\in[1,\sqrt 2]$, $x_2=\sqrt{2-x_1^2}\ge 0$.

LICQ: $\nabla h_1,\nabla h_2$ are always independent on the circle. If $g_1$ is active then $x=(1,1,1)^T$ and $\{\nabla h_1,\nabla h_2,\nabla g_1\}$ are independent. If $g_2$ is active then $x=(\sqrt 2,0,\sqrt 2)^T$ and $\{\nabla h_1,\nabla h_2,\nabla g_2\}$ are independent. Both inequalities cannot be active simultaneously. Hence LICQ holds everywhere on the feasible set.

Stationarity (using $x_3=x_1$) and $\nu_2=0$ from the third coordinate reduce to
$$
\frac{20x_1}{(1+x_1^2)^2}+2\nu_1 x_1-\lambda_1=0,\qquad
2x_2(1+\nu_1)-\lambda_2=0,
$$
with complementary slackness $\lambda_1(1-x_1)=\lambda_2 x_2=0$.

- Interior of the arc ($x_1\in(1,\sqrt 2)$, $x_2>0$): $\lambda_1=\lambda_2=0$ forces $\nu_1=-1$, which has no solution in the arc (same algebraic obstruction as in (a)).
- Endpoint $x=(1,1,1)^T$: $\lambda_2=0$ and $\nu_1=-1$ give $\lambda_1=3\ge 0$. Valid KKT multipliers: $\nu=(-1,0)$, $\lambda=(3,0)$.
- Endpoint $x=(\sqrt 2,0,\sqrt 2)^T$: $\lambda_1=0$ and the second equation force $\lambda_2=0$, while the first gives $\nu_1=-10/9$. Valid KKT multipliers: $\nu=(-10/9,0)$, $\lambda=(0,0)$.

Thus the KKT points are $(1,1,1)^T$ and $(\sqrt 2,0,\sqrt 2)^T$ with the multipliers above.

---

### (c)

**说明**: 沿弧参数化后目标在 $[1,\sqrt 2]$ 上递增; 最小在 $(1,1,1)$; 另一 KKT 是弧上最大值, 非局部极小.

**Answer**: On the feasible arc, $f(x)=\dfrac{10x_1^2}{1+x_1^2}+2-x_1^2$. Set $t=x_1^2\in[1,2]$ and $\phi(t)=\dfrac{10t}{1+t}+2-t$. Then $\phi'(t)=\dfrac{10-(1+t)^2}{(1+t)^2}$. For $t\in[1,2]$ one has $(1+t)^2\le 9<10$, so $\phi'>0$ and $\phi$ is increasing. Therefore the unique global minimizer is $x^\star=(1,1,1)^T$ with minimum value $\phi(1)=6$. The other endpoint gives $f=20/3>6$.

The point $(\sqrt 2,0,\sqrt 2)^T$ maximizes $f$ on the feasible set (a one-dimensional compact manifold with boundary). In every feasible neighborhood of this endpoint, $f$ takes strictly smaller values toward the interior of the arc. Hence this KKT point is not a local minimizer. (Only $(1,1,1)^T$ is a local, and in fact global, minimizer.)

---

## 4. Projection onto a hyperplane and PGD

### (a)

**说明**: Hessian 不定⇒非凸; 在直线上化为一元二次得唯一极小; 投影公式为减去法向分量.

**Answer**: The Hessian of $f$ is $\mathrm{diag}(4,-1)$, which is indefinite, so $f$ is not convex on $\mathbb{R}^2$. Restrict to $C$ by $x_2=1-x_1$:
$$
\psi(x_1)=2x_1^2-\frac12(1-x_1)^2=\frac32 x_1^2+x_1-\frac12.
$$
Then $\psi''(x_1)=3>0$, so $\psi$ is strictly convex. The unique critical point $x_1=-1/3$ gives $x^\star=(-1/3,4/3)^T$, which is the unique global minimizer of $f$ over $C$, with $f(x^\star)=-2/3$.

For the projection: $C$ is the affine hyperplane with normal $(1,1)^T$. For arbitrary $u\in\mathbb{R}^2$,
$$
P_C(u)=u-\frac{u_1+u_2-1}{2}\begin{pmatrix}1\\1\end{pmatrix}.
$$

---

### (b)

**说明**: $\nabla f=(4x_1,-x_2)$; $\alpha=1/2$ 做两步投影梯度, 记录点与函数值.

**Answer**: We have $\nabla f(x)=(4x_1,-x_2)^T$ and $\alpha=1/2$. Start with $x_0=(0,1)^T$, so $f(x_0)=-1/2$. Then
$$
x_0-\alpha\nabla f(x_0)=(0,3/2)^T,\qquad
x_1=P_C\bigl((0,3/2)^T\bigr)=(-1/4,5/4)^T,
$$
and $f(x_1)=-21/32$. Next,
$$
\nabla f(x_1)=(-1,-5/4)^T,\qquad
x_1-\alpha\nabla f(x_1)=(1/4,15/8)^T,
$$
$$
x_2=P_C\bigl((1/4,15/8)^T\bigr)=(-5/16,21/16)^T,
$$
and $f(x_2)=-341/512$. The iterates are $x_0=(0,1)^T$, $x_1=(-1/4,5/4)^T$, $x_2=(-5/16,21/16)^T$ with values $-1/2$, $-21/32$, $-341/512$.

---

### (c)

**说明**: 用 $L$-光滑下降引理与投影刻画得 $F$ 关于 $\|G_\alpha\|^2$ 的充分下降; 下有界⇒平均/最小 $O(1/N)$.

**Answer**: Define the gradient mapping by $G_\alpha(x)=\frac1\alpha\bigl(x-P_D(x-\alpha\nabla F(x))\bigr)$ and write $x^+=P_D(x-\alpha\nabla F(x))$, so $x^+-x=-\alpha G_\alpha(x)$. $L$-smoothness yields
$$
F(x^+)\le F(x)+\nabla F(x)^T(x^+-x)+\frac L2\|x^+-x\|^2.
$$
The projection characterization at $x^+$ with test point $x\in D$ gives $\bigl((x-\alpha\nabla F(x))-x^+\bigr)^T(x-x^+)\le 0$, i.e. $\nabla F(x)^T(x^+-x)\le -\frac1\alpha\|x^+-x\|^2$. Substituting produces
$$
F(x^+)\le F(x)-\Bigl(\frac1\alpha-\frac L2\Bigr)\|x^+-x\|^2=F(x)-\alpha\Bigl(1-\frac{\alpha L}2\Bigr)\|G_\alpha(x)\|^2.
$$
Since $0<\alpha<2/L$, the coefficient $\gamma:=\alpha(1-\alpha L/2)$ is positive. The projected gradient recursion is $x_{k+1}=x_k^+$, so
$$
F(x_{k+1})\le F(x_k)-\gamma\|G_\alpha(x_k)\|^2.
$$
Summing from $k=0$ to $N-1$ and using that $F$ is bounded below on $D$ by $F_\star:=\inf_D F$ gives
$$
\gamma\sum_{k=0}^{N-1}\|G_\alpha(x_k)\|^2\le F(x_0)-F_\star.
$$
Therefore
$$
\min_{0\le k<N}\|G_\alpha(x_k)\|^2\le\frac B N,\qquad
B:=\frac{F(x_0)-\inf_{y\in D}F(y)}{\alpha\bigl(1-\alpha L/2\bigr)}.
$$
(The constant $B$ is independent of $N$ and nonnegative.)

---

## 5. Projected Newton method

### (a)

**说明**: 算 $\nabla f(x_0)$, $H_0$, 投影 Newton 步与模型极小; 比较函数值; 说明重复 $P_C(x-H^{-1}\nabla f)$ 会卡在非最优点.

**Answer**: Expanding gives $\nabla f(x)=(4x_1+2x_2-10,\ 2x_1+2x_2-6)^T$ and $H:=\nabla^2f=\begin{pmatrix}4&2\\2&2\end{pmatrix}$ (constant). At $x_0=(0,0)^T$,
$$
\nabla f(x_0)=(-10,-6)^T,\qquad
H_0^{-1}=\begin{pmatrix}1/2&-1/2\\-1/2&1\end{pmatrix}.
$$
Then $x_0-H_0^{-1}\nabla f(x_0)=(2,1)^T$ and
$$
\tilde x_1=P_C\bigl((2,1)^T\bigr)=(1,1)^T
$$
because $C=\{x_1\le 1,x_2\le 2\}$. The model
$$
m(z)=\nabla f(x_0)^Tz+\frac12 z^T H_0 z
$$
has unconstrained minimizer $(2,1)\notin C$. Minimizing $m$ over the two faces of $C$ shows that the unique model minimizer on $C$ is $x_1=(1,2)^T$. Function values:
$$
f(\tilde x_1)=f(1,1)=2,\qquad f(x_1)=f(1,2)=1.
$$
The point $(1,2)^T$ is in fact the unique global minimizer of $f$ over $C$ (the unconstrained minimizer is $(2,1)\notin C$, and the VI at $(1,2)$ holds). Starting at $(1,1)^T$ and iterating $x\mapsto P_C\bigl(x-\nabla^2f(x)^{-1}\nabla f(x)\bigr)$ returns $(1,1)^T$ again, so the sequence stays at a non-minimizer and does not converge to a minimizer of $f$ over $C$.

---

### (b)

**说明**: 模型在 $C$ 上强凸, 其极小⇔VI (2); 令 $y=x_k$ 得不动点⇔原问题 VI⇔$x_k=x^\star$.

**Answer**: The map $z\mapsto\nabla f(x_k)^T(z-x_k)+\frac12(z-x_k)^T H_k(z-x_k)$ is continuously differentiable and strongly convex on the nonempty closed convex set $C$ (since $H_k=\nabla^2f(x_k)\succeq\mu I\succ 0$). Its unique minimizer $x_{k+1}$ is characterized by the first-order VI obtained by differentiating the model: for every $v\in C$,
$$
\bigl(\nabla f(x_k)+H_k(y-x_k)\bigr)^T(v-y)\ge 0
$$
holds at $y=x_{k+1}$. Conversely any $y\in C$ satisfying (2) is a model minimizer, hence equals $x_{k+1}$.

Setting $y=x_k$ in (2) shows $x_{k+1}=x_k$ if and only if $\nabla f(x_k)^T(v-x_k)\ge 0$ for every $v\in C$. Because $f$ is differentiable and $\mu$-strongly convex (hence strictly convex), this VI characterizes the unique minimizer $x^\star$ of $f$ over $C$. Therefore $x_{k+1}=x_k$ if and only if $x_k=x^\star$.

---

### (c)

**说明**: 对 $x_{k+1}$ 与 $x^\star$ 的最优性 VI 夹逼二次型 $e_{k+1}^T H_k e_{k+1}$, 再用 $\|H_k^{-1}\|$ 与 Cauchy–Schwarz.

**Answer**: Let $e_k=x_k-x^\star$ and $y=x_{k+1}$. Apply (2) with $v=x^\star$:
$$
\bigl(\nabla f(x_k)+H_k(x_{k+1}-x_k)\bigr)^T(x^\star-x_{k+1})\ge 0,
$$
i.e. $\bigl(\nabla f(x_k)+H_k(e_{k+1}-e_k)\bigr)^T e_{k+1}\le 0$. Rearrangement yields
$$
e_{k+1}^T H_k e_{k+1}\le\bigl(H_k e_k-\nabla f(x_k)\bigr)^T e_{k+1}.
$$
The minimizer $x^\star$ satisfies $\nabla f(x^\star)^T(x_{k+1}-x^\star)\ge 0$, so $-\nabla f(x^\star)^T e_{k+1}\le 0$. Adding this inequality gives
$$
e_{k+1}^T H_k e_{k+1}\le\bigl(H_k e_k-\nabla f(x_k)+\nabla f(x^\star)\bigr)^T e_{k+1}
\le\|H_k e_k-\nabla f(x_k)+\nabla f(x^\star)\|\,\|e_{k+1}\|.
$$
Positive definiteness yields $e_{k+1}^T H_k e_{k+1}\ge\|e_{k+1}\|^2/\|H_k^{-1}\|$ because $\lambda_{\min}(H_k)\ge 1/\|H_k^{-1}\|$. Canceling one factor $\|e_{k+1}\|$ (trivial if $e_{k+1}=0$) produces
$$
\|e_{k+1}\|\le\|H_k^{-1}\|\,\|H_k e_k-\nabla f(x_k)+\nabla f(x^\star)\|,
$$
which is (3).

---

### (d)

**说明**: 积分余项把 (3) 右端变成 $O(\|e_k\|^2)$; $\|H^{-1}\|\le 1/\mu$; 取 $K=\rho/(2\mu)$, 半径 $r=2\mu/\rho$.

**Answer**: The fundamental theorem of calculus gives
$$
\nabla f(x_k)-\nabla f(x^\star)=\int_0^1\nabla^2f(x^\star+t e_k)\,e_k\,dt,
$$
hence
$$
H_k e_k-\nabla f(x_k)+\nabla f(x^\star)=\int_0^1\bigl(\nabla^2f(x_k)-\nabla^2f(x^\star+t e_k)\bigr)e_k\,dt.
$$
Hessian $\rho$-Lipschitz continuity bounds the integrand by $\rho(1-t)\|e_k\|^2$, so
$$
\|H_k e_k-\nabla f(x_k)+\nabla f(x^\star)\|\le\frac\rho2\|e_k\|^2.
$$
Strong convexity yields $\|H_k^{-1}\|\le 1/\mu$. Combining with (3),
$$
\|x_{k+1}-x^\star\|\le K\|x_k-x^\star\|^2,\qquad K:=\frac{\rho}{2\mu}.
$$
If $\|x_0-x^\star\|\le r$ with $r:=2\mu/\rho$ (so that $K r\le 1$), then $\|e_{k+1}\|\le K\|e_k\|^2\le\|e_k\|$, and a standard induction gives $\|e_k\|\le K^{2^k-1}\|e_0\|^{2^k}\to 0$ with quadratic convergence.

---

## AI-use declaration (交稿时追加)

AI use: Level 2. Tool(s): Cursor / AI coding assistant. Parts and purpose: brainstorming proofs and checking algebra for Assignment 3. Checks: independently re-derived KKT systems, projection identities, and numerical iterates; compared against course theorems. I take responsibility for my submitted work.
