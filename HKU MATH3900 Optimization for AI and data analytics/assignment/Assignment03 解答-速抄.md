# Assignment 3 — hand-copy solution (EN)

---

## Q1

**(a) False.** Counterexample: $A=\{(t,t):t\ge0\}$, $B=\{x_2\ge0\}$, $u=(2,-1)$.
$P_B(u)=(2,0)$; $P_A(u)=(1/2,1/2)$ (min $(t-2)^2+(t+1)^2$); $P_A(P_B(u))=(1,1)$ (min $(t-2)^2+t^2$). Hence $P_A(P_B(u))\neq P_A(u)$.
(Nested identity has only lower bounds; it holds when $u\in B$ or $P_B(u)\in A$.)

**(b) True.** $(u-z)^T(v-z)\le0$ $\forall v\in C$. Let $\tilde u=z+t(u-z)$, $t\ge0$. Then
$(\tilde u-z)^T(v-z)=t(u-z)^T(v-z)\le0$, so $P_C(\tilde u)=z$.

**(c) False.** Comp. slackness only needs $\lambda_i g_i=0$; active $\lambda_i$ may be $0$.
Ex: $\min x^2$ s.t. $x\le0$. At $x=0$: $2x+\lambda=0\Rightarrow\lambda=0$. Active but $\lambda=0$.

**(d) True.** At a KKT point $x$, stationarity is linear in active $\lambda$ and $\nu$.
LICQ $\Rightarrow$ active gradients lin. ind. $\Rightarrow$ unique multipliers.

**(e) False.** $g^3\le0\Leftrightarrow g\le0$ (same feasible set), but $\nabla(g^3)=3g^2\nabla g$.
Ex: $\min -x$ s.t. $x\le0$: KKT $x=0,\lambda=1$. For $x^3\le0$: $-1+\lambda\cdot3x^2=0$ fails at $x=0$.

---

## Q2

**(a)** $C=[0,1]^2$ convex (product of intervals).
$$
\nabla f=\begin{pmatrix}2x_1+x_2-3\\x_1+2x_2+1\end{pmatrix},\quad
\nabla^2f=\begin{pmatrix}2&1\\1&2\end{pmatrix}\succ0
$$
(evals $1,3$). Strictly convex; unique min on compact $C$.
Unconstrained crit. pt: $(7/3,-5/3)\notin C$.
On $C$: $\partial_2f=x_1+2x_2+1\ge1>0$ $\Rightarrow$ min on $x_2=0$.
On $x_2=0$: $\phi=x_1^2-3x_1$, $\phi'=2x_1-3<0$ on $[0,1]$ $\Rightarrow$ $x_1=1$.
At $x^\star=(1,0)$: $\nabla f=(-1,2)$, VI: $-(v_1-1)+2v_2\ge0$ $\forall v\in C$. OK.
Unique global min $x^\star=(1,0)$, $f^\star=-2$.

**(b)** Write $g=(-x_1,x_1-1,-x_2,x_2-1)\le0$. Stationarity:
$$
2x_1+x_2-3-\mu_1+\mu_2=0,\quad x_1+2x_2+1-\mu_3+\mu_4=0.
$$
At $(1,0)$: active $g_2,g_3$ $\Rightarrow$ $\mu=(0,1,2,0)$.
Convex + LICQ $\Rightarrow$ KKT $\Leftrightarrow$ global min. Unique KKT: $x=(1,0)$, $\mu=(0,1,2,0)$.

**(c)** VI on $[0,1]^d$ $\Leftrightarrow$ for each $i$:
$x_i\in(0,1)\Rightarrow\partial_iF=0$; $x_i=0\Rightarrow\partial_iF\ge0$; $x_i=1\Rightarrow\partial_iF\le0$.
KKT: $\partial_iF-\lambda_i+\mu_i=0$, $\lambda_ix_i=\mu_i(x_i-1)=0$.
$\Rightarrow$: check cases. $\Leftarrow$: take $\lambda_i=\max\{\partial_iF,0\}$, $\mu_i=\max\{-\partial_iF,0\}$.

---

## Q3

**(a)** Feasible: $x_3=x_1$, $x_1^2+x_2^2=2$ (compact).
$\nabla h_1=(2x_1,2x_2,0)$, $\nabla h_2=(-1,0,1)$ lin. ind. on circle $\Rightarrow$ LICQ.
On feas. set: $\nabla f=\bigl(\frac{20x_1}{(1+x_1^2)^2},2x_2,0\bigr)$.
Lagrange: $\nu_2=0$, $x_2(1+\nu_1)=0$.
- $x_2=0$: $x_1=\pm\sqrt2$, $\nu_1=-10/9$, $f=20/3$.
- $\nu_1=-1$: need $x_1^2=\sqrt{10}-1>2$ infeas.; else $x_1=0$, $x_2=\pm\sqrt2$, $f=2$.
Global min $f=2$ at $(0,\pm\sqrt2,0)$.

**(b)** Add $g_1=1-x_1\le0$, $g_2=-x_2\le0$. Arc: $x_1\in[1,\sqrt2]$, $x_2=\sqrt{2-x_1^2}$. LICQ OK.
$$
\frac{20x_1}{(1+x_1^2)^2}+2\nu_1x_1-\lambda_1=0,\quad 2x_2(1+\nu_1)-\lambda_2=0.
$$
- Interior: $\lambda=0\Rightarrow\nu_1=-1$, no sol.
- $(1,1,1)$: $\nu=(-1,0)$, $\lambda=(3,0)$.
- $(\sqrt2,0,\sqrt2)$: $\nu=(-10/9,0)$, $\lambda=(0,0)$.

**(c)** $\phi(t)=\frac{10t}{1+t}+2-t$, $t=x_1^2\in[1,2]$.
$\phi'(t)=\frac{10-(1+t)^2}{(1+t)^2}>0$ on $[1,2]$ ($9<10$). Increasing.
Unique global min $(1,1,1)$, $f=6$.
$(\sqrt2,0,\sqrt2)$ is arc max $\Rightarrow$ not a local min.

---

## Q4

**(a)** $H=\mathrm{diag}(4,-1)$ indefinite $\Rightarrow$ $f$ not convex.
On $C$: $x_2=1-x_1$, $\psi=\frac32 x_1^2+x_1-\frac12$, $\psi''=3>0$.
$x^\star=(-1/3,4/3)$, $f=-2/3$ unique.
$$
P_C(u)=u-\frac{u_1+u_2-1}{2}\begin{pmatrix}1\\1\end{pmatrix}.
$$

**(b)** $\nabla f=(4x_1,-x_2)$, $\alpha=1/2$.
$x_0=(0,1)$, $f=-1/2$
$\to$ $x_1=(-1/4,5/4)$, $f=-21/32$
$\to$ $x_2=(-5/16,21/16)$, $f=-341/512$.

**(c)** $G_\alpha(x)=\frac1\alpha\bigl(x-P_D(x-\alpha\nabla F)\bigr)$.
$L$-smooth + proj. VI $\Rightarrow$
$F(x^+)\le F(x)-\alpha(1-\alpha L/2)\|G_\alpha(x)\|^2$.
For $\alpha\in(0,2/L)$: $\gamma=\alpha(1-\alpha L/2)>0$.
Sum $k=0..N-1$: $\min_{k<N}\|G\|^2\le B/N$,
$$
B=\frac{F(x_0)-\inf_D F}{\alpha(1-\alpha L/2)}.
$$

---

## Q5

**(a)** $\nabla f=(4x_1+2x_2-10,\ 2x_1+2x_2-6)$,
$H=\begin{pmatrix}4&2\\2&2\end{pmatrix}$, $H^{-1}=\begin{pmatrix}1/2&-1/2\\-1/2&1\end{pmatrix}$.
$x_0=0$: $\nabla f=(-10,-6)$, $x_0-H^{-1}\nabla f=(2,1)$,
$\tilde x_1=P_C(2,1)=(1,1)$, $f=2$.
True proj. Newton: $x_1=(1,2)$, $f=1$ (= global min).
Repeating $P_C(x-H^{-1}\nabla f)$ stays at $(1,1)$: **does not** converge to the minimizer.

**(b)** Model strongly convex $\Rightarrow$ $y=x_{k+1}$ iff VI (2).
$x_{k+1}=x_k$ $\Leftrightarrow$ $\nabla f(x_k)^T(v-x_k)\ge0$ $\forall v\in C$ $\Leftrightarrow$ $x_k=x^\star$.

**(c)** Plug $v=x^\star$ into (2); add VI at $x^\star$; get
$e_{k+1}^T H_k e_{k+1}\le\|H_ke_k-\nabla f(x_k)+\nabla f(x^\star)\|\,\|e_{k+1}\|$.
Use $\lambda_{\min}(H_k)\ge1/\|H_k^{-1}\|$ $\Rightarrow$ (3).

**(d)** Integral remainder $\Rightarrow$ RHS $\le(\rho/2)\|e_k\|^2$; $\|H_k^{-1}\|\le1/\mu$.
Hence $\|e_{k+1}\|\le K\|e_k\|^2$, $K=\rho/(2\mu)$.
Take $r=2\mu/\rho$ so $Kr\le1$ $\Rightarrow$ local quadratic conv.

---

## AI declaration

AI use: Level 2. Tool(s): Cursor. Parts and purpose: drafting/checking Assignment 3. Checks: re-derived KKT, projections, iterates. I take responsibility for my submitted work.
