# Assignment 4 — 解答

- **来源**: `assignment/Assignment04.pdf`
- **课程**: MATH3900, Lexiao Lai
- **说明**: 按小问给出中文说明与可提交英文答案. 交稿前请自行核对.

---

## 1. True / False

### (a)

**说明**: $\phi'>0$ 时, 新平稳式是原 $\nabla f$ 乘以正因子 $\phi'(f(x))$, 乘子同比缩放即可; 可行与互补不变.

**Answer**: True. Let $\tilde f=\phi\circ f$. Then $\nabla\tilde f(x)=\phi'(f(x))\nabla f(x)$ with $\phi'(f(x))>0$. If $(x,\lambda,\nu)$ is KKT for the original problem, set $\tilde\lambda=\lambda/\phi'(f(x))$ and $\tilde\nu=\nu/\phi'(f(x))$ (inactive multipliers remain zero). Stationarity, primal feasibility, dual feasibility, and complementary slackness hold for $(\tilde f,g,h)$ at $(x,\tilde\lambda,\tilde\nu)$. Conversely, starting from a KKT point of the modified problem and multiplying multipliers by $\phi'(f(x))$ recovers a KKT triple for the original problem. Thus the sets of KKT points $x$ coincide (multipliers may change).

---

### (b)

**说明**: 可行集不变不代表仍存在点使**所有**不等式 (含新加的) 严格成立; 恒零冗余约束破坏 Slater.

**Answer**: False. Slater's condition requires a point that is strictly feasible for every inequality. One may add a redundant inequality that is never strict on the feasible set. Counterexample: take the convex problem $\min\{0:x\in\mathbb{R}\}$ subject to $g(x)=x\le 0$. Slater holds at $x=-1$. Add the differentiable convex inequality $k(x)=0$ (the zero function). Then $k(x)\le 0$ holds for every $x$, so the feasible set is unchanged, but $k(x)<0$ never occurs. Slater's condition fails for the enlarged constraint system.

---

### (c)

**说明**: 对偶最优只保证 $q(\lambda^\star,\nu^\star)=d^\star$; $L$ 的极小点不必原可行 (对偶间隙时尤然).

**Answer**: False. Dual optimality means $q(\lambda^\star,\nu^\star)=d^\star$, but minimizers of $L(\cdot,\lambda^\star,\nu^\star)$ need not be primal feasible. Counterexample: minimize $(x^2-1)^2$ subject to $x=0$. The unique feasible point is $x=0$ with $p^\star=1$. The dual function $q(\nu)=\inf_x\bigl((x^2-1)^2+\nu x\bigr)$ satisfies $q(\nu)\le -|\nu|$ and $q(0)=0$, so $d^\star=0$ with unique dual maximizer $\nu^\star=0$. Every global minimizer of $L(\cdot,0)=(x^2-1)^2$ is $x=\pm 1$, neither of which is primal feasible.

---

### (d)

**说明**: 可行点上 $L_\rho=f$; 若 $z$ 无约束极小化 $L_\rho$ 且 $h(z)=0$, 则对任意原可行 $x$ 有 $f(x)=L_\rho(x,\nu)\ge L_\rho(z,\nu)=f(z)$.

**Answer**: True. For every primal-feasible $x$ one has $h(x)=0$, hence $L_\rho(x,\nu)=f(x)$. If $z$ globally minimizes $L_\rho(\cdot,\nu)$ and $h(z)=0$, then for every feasible $x$,
$$
f(x)=L_\rho(x,\nu)\ge L_\rho(z,\nu)=f(z).
$$
No convexity was used. Thus $z$ is a global primal minimizer.

---

### (e)

**说明**: 若 $f$ 的无约束极小已在严格可行域内, 障碍路径可收敛到内部点, 不等式不必主动.

**Answer**: False. Consider $\min_{x\in\mathbb{R}} x^2$ subject to $g(x)=x-1\le 0$. The unique unconstrained minimizer $0$ lies in $D=\{x:x<1\}$. The barrier $B_\tau(x)=x^2-\tau\log(1-x)$ on $D$ has a unique minimizer $z_\tau$ solving $2z_\tau+\tau/(1-z_\tau)=0$, so $z_\tau\to 0$ as $\tau\downarrow 0$. At the limit $z^\star=0$ one has $g(z^\star)=-1<0$, so no inequality is active.

---

## 2. Hard-margin SVM without intercept

### (a)

**说明**: 可行⇔存在超平面使所有 $b_i$ 在同一开半空间且与原点有正间隙⇔$0\notin K$. 投影 VI 给出 $v^Tb_i\ge\|v\|^2$.

**Answer**: If the primal is feasible, some $x$ satisfies $b_i^Tx\ge 1$ for all $i$, hence $y^Tx\ge 1>0$ for every $y\in K=\mathrm{conv}\{b_i\}$. In particular $0\notin K$. Conversely, assume $0\notin K$. Let $v=P_K(0)\neq 0$. The projection characterization $(0-v)^T(y-v)\le 0$ for all $y\in K$ rearranges to $v^Ty\ge\|v\|^2$ for every $y\in K$. Taking $y=b_i$ shows that $x:=v/\|v\|^2$ satisfies $b_i^Tx\ge 1$ for all $i$, so $x$ is primal feasible. Therefore feasibility holds if and only if $0\notin K$, and in that case $v/\|v\|^2$ is feasible.

---

### (b)

**说明**: 对任意可行 $x$, 由 $v^Ty\ge\|v\|^2$ ($y\in K$) 与表示 $v=B\alpha$ 得 $\|x\|\ge 1/\|v\|$; 等号在 $x^\star=v/\|v\|^2$ 达到.

**Answer**: Assume $0\notin K$ and set $x^\star=v/\|v\|^2$. Part (a) shows feasibility. For an arbitrary feasible $x$ and every $y\in K$ we have $y^Tx\ge 1$. In particular, since $v\in K$,
$$
v^Tx\ge 1\implies \|v\|\,\|x\|\ge 1\implies \|x\|\ge\frac1{\|v\|},
$$
with equality if and only if $x$ is a positive multiple of $v$ and $v^Tx=1$, i.e. $x=v/\|v\|^2$. Therefore $x^\star$ is the unique primal minimizer (the objective $\frac12\|x\|^2$ is strictly convex) and the optimal value is
$$
p^\star=\frac12\|x^\star\|^2=\frac1{2\|v\|^2}.
$$

---

### (c)

**说明**: 写不等式 $g_i(x)=1-b_i^Tx\le 0$; 用投影 VI 与 $\alpha$ 验证平稳, 对偶可行, 互补; 强对偶给出对偶最优值.

**Answer**: Rewrite the constraints as $g_i(x)=1-b_i^Tx\le 0$. The Lagrangian is $L(x,\lambda)=\frac12\|x\|^2+\lambda^T(1-B^Tx)$ for $\lambda\ge 0$. Let $\alpha\ge 0$ satisfy $1^T\alpha=1$ and $B\alpha=v$, and set $\lambda^\star=\alpha/\|v\|^2\ge 0$. For $x^\star=v/\|v\|^2$:

- Stationarity: $\nabla_x L(x^\star,\lambda^\star)=x^\star-B\lambda^\star=v/\|v\|^2-v/\|v\|^2=0$.
- Primal feasibility: part (a).
- Dual feasibility: $\lambda^\star\ge 0$.
- Complementary slackness: the projection VI gives $v^Ty\ge\|v\|^2$ for every $y\in K$. Since $v=\sum_i\alpha_i b_i$ with $\alpha\ge 0$ and $1^T\alpha=1$,
$$
\|v\|^2=v^Tv=\sum_i\alpha_i\,v^Tb_i\ge\sum_i\alpha_i\|v\|^2=\|v\|^2,
$$
so equality holds throughout. Therefore $\alpha_i>0$ implies $v^Tb_i=\|v\|^2$, i.e. $g_i(x^\star)=0$. Hence $\lambda_i^\star g_i(x^\star)=0$ for all $i$.

Consequently $(x^\star,\lambda^\star)$ is a KKT point. The dual objective satisfies
$$
q(\lambda^\star)=1^T\lambda^\star-\frac12\|B\lambda^\star\|^2=\frac{1}{\|v\|^2}-\frac12\frac{\|v\|^2}{\|v\|^4}=\frac1{2\|v\|^2}=p^\star.
$$
Weak duality therefore certifies dual optimality of $\lambda^\star$ with dual optimal value $d^\star=1/(2\|v\|^2)$.

---

## 3. Equality / inequality exponential constraint

### (a)

**说明**: 可行点仅 $x_1=0$; $\nabla h\neq 0$. Lagrange 得 $(0,0)$ 与 $\nu=3$. 算 $\nabla^2 Q_\rho$ 得凸性当且仅当 $\rho\le 8$.

**Answer**: Feasibility forces $e^{x_1}=1$, i.e. $x_1=0$, while $x_2$ is unconstrained by $h$. At every such point, $\nabla h(x)=(e^{x_1},0)^T=(1,0)^T\neq 0$, so LICQ holds. The objective then forces $x_2=0$ at any minimizer.

The Lagrangian is $L(x,\nu)=\frac12((x_1-3)^2+x_2^2)+\nu(e^{x_1}-1)$. Stationarity and feasibility give $x_2=0$, $x_1=0$, and $(0-3)+\nu\cdot 1=0$, hence $\nu=3$. The unique global minimizer is $x^\star=(0,0)^T$ with multiplier $\nu^\star=3$ and value $p^\star=9/2$.

For $Q_\rho(x)=f(x)+(\rho/2)h(x)^2$, the Hessian is diagonal with
$$
\partial_{11}Q_\rho=1+\rho\bigl(2e^{2x_1}-e^{x_1}\bigr),\qquad \partial_{22}Q_\rho=1.
$$
Setting $u=e^{x_1}>0$, the map $u\mapsto 2u^2-u$ has minimum value $-1/8$ at $u=1/4$. Thus $\partial_{11}Q_\rho\ge 1-\rho/8$ for all $x$, with equality attained. Therefore $\nabla^2 Q_\rho\succeq 0$ everywhere if and only if $\rho\le 8$, and for $\rho>8$ the Hessian fails to be PSD at $x_1=\log(1/4)$. Hence $Q_\rho$ is convex on $\mathbb{R}^2$ if and only if $0<\rho\le 8$.

---

### (b)

**说明**: 强制 $x_2=0$ 后一元函数在 $(0,3)$ 有临界点; $\rho\to\infty$ 时 $t_\rho\to 0$, $\nu_\rho\to 3$; 条件数渐近 $\sim\rho$.

**Answer**: For each fixed $\rho>0$, $Q_\rho(x)\to+\infty$ as $\|x\|\to\infty$ because of the quadratic term in $x_2$ and the exponential penalty in $x_1$, so a global minimizer exists. Any minimizer satisfies $\partial_2 Q_\rho=x_2=0$, hence has the form $(t,0)^T$. The scalar function
$$
\phi(t)=\frac12(t-3)^2+\frac\rho2(e^t-1)^2
$$
obeys $\phi'(t)=(t-3)+\rho(e^t-1)e^t$. For $t\le 0$ one has $\phi'(t)<0$, while $\phi'(3)=\rho(e^3-1)e^3>0$. Thus every critical point lies in $(0,3)$. Moreover $\phi''(t)=1+\rho(2e^{2t}-e^t)$ and a direct check shows $\phi'$ has a unique zero $t_\rho\in(0,3)$ (strict increase of the second summand for $t>0$ together with the linear term). Every global minimizer of $Q_\rho$ is therefore $x_\rho=(t_\rho,0)^T$ with
$$
(t_\rho-3)+\rho(e^{t_\rho}-1)e^{t_\rho}=0.
$$

As $\rho\to\infty$, the identity forces $e^{t_\rho}-1\to 0$, hence $t_\rho\to 0$. Then
$$
\nu_\rho:=\rho h(x_\rho)=\rho(e^{t_\rho}-1)=\frac{3-t_\rho}{e^{t_\rho}}\to 3.
$$
At $x_\rho$ the Hessian is $\mathrm{diag}\bigl(1+\rho(2e^{2t_\rho}-e^{t_\rho}),1\bigr)$, so its condition number is
$$
\kappa_\rho=1+\rho(2e^{2t_\rho}-e^{t_\rho}).
$$
From $t_\rho\to 0$ we obtain $2e^{2t_\rho}-e^{t_\rho}\to 1$, hence $\lim_{\rho\to\infty}\kappa_\rho/\rho=1$.

---

### (c)

**说明**: 障碍在 $x_1<0$ 上强制 $x_2=0$; 一阶条件给出 $s_\tau$; $\tau\downarrow 0$ 时 $s_\tau\to 0$, $\lambda_\tau\to 3$.

**Answer**: On $D=\{x:x_1<0\}$ the barrier $B_\tau(x)=f(x)-\tau\log(1-e^{x_1})$ tends to $+\infty$ as $x_1\uparrow 0$ or $\|x\|\to\infty$ inside $D$, so a global minimizer exists. Differentiating in $x_2$ forces $x_2=0$. The remaining scalar equation for $s_\tau<0$ is
$$
(s_\tau-3)+\frac{\tau e^{s_\tau}}{1-e^{s_\tau}}=0.
$$
(The left-hand side tends to $-3<0$ as $s\to-\infty$ and to $+\infty$ as $s\uparrow 0$, and it is strictly increasing, so a unique root $s_\tau<0$ exists.) As $\tau\downarrow 0$, necessarily $s_\tau\to 0^-$ (otherwise the second term would stay bounded while contradicting the equation for small $\tau$ along a subsequence bounded away from $0$). Then
$$
\lambda_\tau:=\frac{\tau}{1-e^{s_\tau}}=\frac{3-s_\tau}{e^{s_\tau}}\to 3.
$$
Thus $z_\tau=(s_\tau,0)^T$ with the stated limits.

---

## 4. Augmented Lagrangian on a linear system

### (a)

**说明**: $x=-A^T\nu$, $Ax=b$ 解 KKT; 得唯一极小与乘子.

**Answer**: Stationarity for $L(x,\nu)=\frac12\|x\|^2+\nu^T(Ax-b)$ reads $x+A^T\nu=0$, together with $Ax=b$. Substituting $x=-A^T\nu$ into $Ax=b$ yields $-(AA^T)\nu=b$. Here
$$
AA^T=\begin{pmatrix}2&1\\1&2\end{pmatrix},\qquad
\nu^\star=\begin{pmatrix}0\\-1\end{pmatrix},\qquad
x^\star=-A^T\nu^\star=\begin{pmatrix}0\\1\\1\end{pmatrix}.
$$
The objective is strongly convex and the constraints are affine, so $x^\star$ is the unique global minimizer with $p^\star=\frac12\|x^\star\|^2=1$ and associated multiplier $\nu^\star=(0,-1)^T$.

---

### (b)

**说明**: 对增广子问题求平稳点; 海森 $I+A^TA\succ 0$ 保证唯一全局极小; 整理乘子仿射更新.

**Answer**: With $\rho=1$, the inner objective is $\frac12\|x\|^2+(\nu^{(k)})^T(Ax-b)+\frac12\|Ax-b\|^2$. Its Hessian equals $I+A^TA$. For every $z\neq 0$,
$$
z^T(I+A^TA)z=\|z\|^2+\|Az\|^2>0,
$$
so the Hessian is positive definite and the unique stationary point is the unique global minimizer:
$$
x^{(k+1)}=(I+A^TA)^{-1}A^T\bigl(b-\nu^{(k)}\bigr).
$$
Explicitly,
$$
I+A^TA=\begin{pmatrix}2&1&0\\1&3&1\\0&1&2\end{pmatrix}.
$$
The multiplier update $\nu^{(k+1)}=\nu^{(k)}+Ax^{(k+1)}-b$ is affine in $\nu^{(k)}$. Writing $G:=A(I+A^TA)^{-1}A^T$ one obtains
$$
\nu^{(k+1)}=(I-G)\nu^{(k)}+(Gb-b).
$$
Numerically,
$$
M=I-G=\begin{pmatrix}3/8&-1/8\\-1/8&3/8\end{pmatrix},\qquad
c=Gb-b=\begin{pmatrix}-1/8\\-5/8\end{pmatrix},
$$
so $\nu^{(k+1)}=M\nu^{(k)}+c$.

---

### (c)

**说明**: 从 $\nu^{(0)}=0$ 算两步.

**Answer**: With $\nu^{(0)}=(0,0)^T$,
$$
\begin{align*}
x^{(1)}&=\bigl(\tfrac18,\tfrac34,\tfrac58\bigr)^T,&
\nu^{(1)}&=\bigl(-\tfrac18,-\tfrac58\bigr)^T,&
Ax^{(1)}-b&=\bigl(-\tfrac18,-\tfrac58\bigr)^T,\\
x^{(2)}&=\bigl(\tfrac{3}{32},\tfrac{15}{16},\tfrac{27}{32}\bigr)^T,&
\nu^{(2)}&=\bigl(-\tfrac{3}{32},-\tfrac{27}{32}\bigr)^T,&
Ax^{(2)}-b&=\bigl(\tfrac{1}{32},-\tfrac{7}{32}\bigr)^T.
\end{align*}
$$

---

### (d)

**说明**: $s,d$ 解耦为 $s_{k+1}=s_k/4$, $d_{k+1}=d_k/2$; 反解 $\nu,x$; 极限为最优; 有限步残差非零.

**Answer**: Set $s_k=\nu^{(k)}_1+\nu^{(k)}_2+1$ and $d_k=\nu^{(k)}_1-\nu^{(k)}_2-1$. The update $\nu\mapsto M\nu+c$ implies the recurrences
$$
s_{k+1}=\frac14 s_k,\qquad d_{k+1}=\frac12 d_k.
$$
From $\nu^{(0)}=(0,0)^T$ one has $s_0=1$ and $d_0=-1$, hence
$$
s_k=4^{-k},\qquad d_k=-2^{-k}\qquad(k\ge 0).
$$
Solving for the multipliers,
$$
\nu^{(k)}_1=\frac{s_k+d_k}2=\frac{4^{-k}-2^{-k}}2,\qquad
\nu^{(k)}_2=\frac{s_k-d_k}2-1=\frac{4^{-k}+2^{-k}}2-1.
$$
For every $k\ge 1$, the inner stationarity identity $x^{(k)}+A^T\nu^{(k)}=0$ yields
$$
x^{(k)}=\bigl(-\nu^{(k)}_1,\ -(\nu^{(k)}_1+\nu^{(k)}_2),\ -\nu^{(k)}_2\bigr)^T.
$$
Therefore $\nu^{(k)}\to\nu^\star=(0,-1)^T$ and $x^{(k)}\to x^\star=(0,1,1)^T$. The residual satisfies $Ax^{(k)}-b=\nu^{(k)}-\nu^{(k-1)}$ for $k\ge 1$. Since $s_k$ and $d_k$ are never both zero for finite $k$, one has $Ax^{(k)}\neq b$ for every finite $k\ge 1$: no primal iterate is exactly feasible.

---

## 5. Weighted absolute deviation

### (a)

**说明**: 各 $|t-a_i|$ 凸⇒$F$ 凸. 在不可微点用次微分求和; 可微点梯度为左右权重差.

**Answer**: Each map $t\mapsto w_i|t-a_i|$ is convex, and a sum of convex functions is convex, so $F$ is convex. If $t\notin\{a_1,\ldots,a_n\}$ then $F$ is differentiable with
$$
F'(t)=W_<(t)-W_>(t).
$$
At a sample value $t=a_j$, the subdifferential of $w_j|t-a_j|$ is $w_j[-1,1]$, while every other term contributes the corresponding signed weight. Summing yields
$$
\partial F(t)=\bigl[W_<(t)-W_>(t)-W_=(t),\ W_<(t)-W_>(t)+W_=(t)\bigr],
$$
as claimed (empty sums are zero).

---

### (b)

**说明**: $0\in\partial F(t)$ 当且仅当区间含 $0$, 即 $W_<$ 与 $W_>$ 均 $\le W/2$.

**Answer**: A convex function attains a global minimum at $t$ if and only if $0\in\partial F(t)$. Using $W_<+W_>+W_=W$, the condition $0\in\partial F(t)$ rearranges exactly to $W_<(t)\le W/2$ and $W_>(t)\le W/2$.

---

### (c)

**说明**: $F_R$ 为权重 $(1,2,1)$ 的绝对偏差, 加权中位数在 $0$; $G_R$ 为加权最小二乘, 均值随 $R\to\infty$ 发散.

**Answer**: For $F_R(t)=|t+2|+2|t|+|t-R|$ with $R>0$, the observations are $-2,0,0,R$ with weights $1,2,1$ and total weight $W=4$. By part (b), any minimizer $t$ must satisfy $W_<(t)\le 2$ and $W_>(t)\le 2$. For every $R>0$ the unique such point is $t=0$ (the weighted median). Thus $\arg\min F_R=\{0\}$ for all $R>0$.

For $G_R(t)=(t+2)^2+2t^2+(t-R)^2$, completing the square (or setting the derivative to zero) gives the unique minimizer
$$
t_R=\frac{R-2}{4}.
$$
As $R\to+\infty$, $t_R\to+\infty$, whereas the absolute-deviation estimator remains at $0$. The $\ell_1$ estimate is robust to the outlier $R$; the $\ell_2$ estimate is not.

---

### (d)

**说明**: 至多 $s<n/2$ 个非零误差时, $a_i=\beta$ 的个数 $>n/2$, 故 $\beta$ 是唯一满足 (b) 的点.

**Answer**: With $w_i=1$ one has $W=n$. Among the observations $a_i=\beta+e_i$, at most $s<n/2$ of the $e_i$ are nonzero, so at least $n-s>n/2$ indices satisfy $a_i=\beta$. For $t=\beta$,
$$
W_<(\beta)\le s<n/2,\qquad W_>(\beta)\le s<n/2,
$$
so $\beta$ is a minimizer by (b). If $t>\beta$ then $W_<(t)\ge n-s>n/2$, violating (b). If $t<\beta$ then $W_>(t)\ge n-s>n/2$, again violating (b). Therefore $\beta$ is the unique absolute-error minimizer.

---

### (e)

**说明**: 五点样本: 中位数为 $0$; 均值为 $2$; 比较残差非零个数.

**Answer**: For $a=(0,0,0,1,9)^T$ and $w_i=1$, the absolute-deviation minimizer is any median of the sample. The unique median is $t_{\ell_1}=0$ (three zeros already form a majority). The least-squares estimator is the mean $t_{\ell_2}=2$. The residual vectors are
$$
r(0)=(0,0,0,1,9)^T,\qquad r(2)=(-2,-2,-2,-1,7)^T.
$$
Thus $r(0)$ has $2$ nonzero entries, while $r(2)$ has $5$ nonzero entries. The $\ell_1$ fit produces a residual that is sparse on the inliers; the $\ell_2$ fit does not.

---

## AI-use declaration (交稿时追加)

AI use: Level 2. Tool(s): Cursor / AI coding assistant. Parts and purpose: developing proofs and checking algebra for Assignment 4. Checks: independently re-derived KKT/dual arguments, ALM recurrences, and median characterizations. I take responsibility for my submitted work.
