# Lec03 Constrained 速查 (临时)

> 临时参阅稿, 不是课程根 `cheatsheet.md`. 用完可删.
> 来源: `Lec/Lec03 constrained slides.pdf` (53 页) 与 `Lec03 constrained slides 讲义.md`.
> 课件没有 Def/Thm 序号, 下面用页码 `p.k`. 证明不在这里, 见讲义对应小节.
> 范数是欧氏范数, 写成 $\lVert\cdot\rVert$.

符号: $C$ 可行集, $A(x)$ 主动不等式编号, $P_C$ 欧氏投影, $G_\alpha$ 梯度映射, $L$ Lagrangian, $q$ 对偶函数, $p^\star$ 原最优值, $d^\star$ 对偶最优值, $Q_\rho$ 二次惩罚, $L_\rho$ 增广 Lagrangian.

## 按类型回查

| 类型 | 页 |
|---|---|
| Definition | 2, 5, 7, 8, 14, 19, 22, 23, 24, 25, 33, 34, 35, 40, 41, 46 |
| Proposition | 8 |
| Lemma | 19, 31 |
| Theorem | 5, 6, 9, 10, 16, 17, 20, 22, 25, 32, 34, 35, 42, 49, 50 |
| 闭式 / 性质 | 11, 12, 13, 14, 18, 19, 36–38, 45, 46, 48 |
| Algorithm | 15, 26, 38, 41, 47 |
| 例 (课件给出结果) | 4, 21, 27–30, 33, 43–44, 51 |

---

## A. 可行方向, 投影, PGD (p.2–17)

### p.2 Definition — 一般约束问题 (general constrained problem)

**定义.**

$$
\min_{x\in\mathbb{R}^d} f(x)
\quad\text{s.t.}\quad
g_i(x)\le 0\ (i=1,\ldots,m),\quad
h_j(x)=0\ (j=1,\ldots,p).
$$

$g_i$ 是不等式约束 (inequality constraint), $h_j$ 是等式约束 (equality constraint). 可行集 (feasible set)

$$
C:=\{x: g(x)\le 0,\ h(x)=0\},
$$

向量不等式按坐标. 要的是可行点里最小的目标值.

### p.2 Definition — 主动约束 (active constraint)

**定义.** 在 $x$ 处, 某条约束以等式成立则主动 (active), 否则不主动 (inactive).

$$
A(x):=\{i: g_i(x)=0\}
$$

只收主动不等式的编号, 不把等式编进去. 可行点上每条等式都主动, 但不出现在 $A(x)$ 里; 不主动的不等式满足 $g_i(x)<0$.

### p.3 问题形式 — 硬间隔 SVM (hard-margin SVM)

**形式.** $a_i\in\mathbb{R}^d$, $y_i\in\{-1,1\}$,

$$
\min_x \frac12\lVert x\rVert^2
\quad\text{s.t.}\quad
y_i a_i^Tx\ge 1,\quad i=1,\ldots,n.
$$

即 $f(x)=\frac12\lVert x\rVert^2$, $g_i(x)=1-y_ia_i^Tx\le 0$, 无等式. 对偶在 p.36.

### p.4 例 — 为什么 $\nabla f=0$ 不够 (why a zero gradient is not enough)

**例子.** $\min x$ 在 $C=[0,\infty)$ 上. 唯一极小点 $x^\star=0$, 但 $f'(0)=1\neq 0$. 负梯度指向 $C$ 外面.

### p.5 Definition — 可行方向 (feasible direction)

**定义.** $x\in C$. 向量 $s$ 是 $x$ 处的可行方向, 若存在 $\bar t>0$, 使每个 $t\in[0,\bar t]$ 都有 $x+ts\in C$.

**注.** 要一整段短线段都留在 $C$ 里, 不是只要求某一个 $t$.

### p.5 Theorem — 可行方向一阶必要条件 (first-order necessary condition via feasible directions)

**假设.** $x^\star$ 是 $f$ 在 $C$ 上的局部极小, $f$ 在 $x^\star$ 可微.

**结论.** 对每个可行方向 $s$,

$$
\nabla f(x^\star)^Ts\ge 0.
$$

**注.** 若 $x^\star$ 是 $C$ 的内点, 则每个方向都可行, 从而 $\nabla f(x^\star)=0$. p.4 的例子里可行方向是 $s\ge 0$, 条件成立, 尽管导数不是 $0$.

### p.6 Theorem — 凸集上的一阶最优性 (first-order optimality over a convex set)

变分不等式 (variational inequality).

**假设.** $C\subseteq\mathbb{R}^d$ 非空凸, $f$ 可微, $x^\star\in C$.

**结论 (必要).** 若 $x^\star$ 是 $C$ 上的局部极小, 则

$$
\nabla f(x^\star)^T(v-x^\star)\ge 0\qquad\text{对一切 }v\in C.
$$

**结论 (充分).** 再设 $f$ 凸, 则上式也保证 $x^\star$ 是 $C$ 上的全局极小.

**注.** $C$ 凸用在必要性: $v-x^\star$ 自动是可行方向. $f$ 凸只用在充分性: 切平面是下界. 充分性的假设是 VI 本身, 不另外假设 $x^\star$ 已经是局部极小.

### p.7 Definition — 概率单纯形 (probability simplex)

**定义.**

$$
\Delta_d:=\Bigl\{x\in\mathbb{R}^d: x_j\ge 0,\ \sum_{j=1}^d x_j=1\Bigr\}.
$$

**问题.** $d$ 个模型的预测为 $A\in\mathbb{R}^{n\times d}$ 的列, 观测 $y\in\mathbb{R}^n$,

$$
\min_{x\in\Delta_d} f(x),\qquad f(x):=\frac12\lVert Ax-y\rVert^2.
$$

一步梯度 $x-\alpha\nabla f(x)$ 可能离开非负或离开 $\mathbf{1}^Tx=1$. 梯度在 p.15 给出: $\nabla f(x)=A^T(Ax-y)$.

### p.8 Definition — 欧氏投影 (Euclidean projection)

**假设.** $C\subseteq\mathbb{R}^d$ 非空, 闭, 凸.

**定义.**

$$
P_C(u):=\arg\min_{x\in C}\frac12\lVert x-u\rVert^2.
$$

几何上是 $C$ 里离 $u$ 最近的点.

### p.8 Proposition — 投影存在且唯一 (existence and uniqueness of the Euclidean projection)

**假设.** $C$ 非空闭凸.

**结论.** $P_C(u)$ 存在且是一个点. 若 $u\in C$, 则 $P_C(u)=u$.

### p.9 Theorem — 投影的变分刻画 (variational characterization of the Euclidean projection)

**假设.** $C$ 非空闭凸, $u\in\mathbb{R}^d$, $z\in C$.

**结论.**

$$
z=P_C(u)\quad\Longleftrightarrow\quad (u-z)^T(v-z)\le 0\quad\text{对一切 }v\in C.
$$

**注.** $u-z$ 与每条 $v-z$ 的夹角是直角或钝角.

### p.10 Theorem — 投影非扩张 (nonexpansiveness of the Euclidean projection)

**假设.** $C$ 非空闭凸, $u,v\in\mathbb{R}^d$.

**结论.**

$$
\lVert P_C(u)-P_C(v)\rVert\le\lVert u-v\rVert.
$$

输入扰动 $\varepsilon$, 投影的变化不超过 $\varepsilon$.

### p.11 闭式 — 子空间上的投影 (projection onto a linear subspace)

**假设.** $C_1=\mathrm{span}\{q_1,\ldots,q_r\}$, $Q=[q_1\ \cdots\ q_r]$ 列正交, $Q^TQ=I_r$.

**公式.**

$$
P_{C_1}(u)=\sum_{i=1}^r (q_i^Tu)\,q_i=QQ^Tu.
$$

### p.11 闭式 — 欧氏单位球上的投影 (projection onto the Euclidean unit ball)

**假设.** $C_2=\{x: \lVert x\rVert\le 1\}$.

**公式.**

$$
P_{C_2}(u)=
\begin{cases}
u, & \lVert u\rVert\le 1,\\
u/\lVert u\rVert, & \lVert u\rVert>1.
\end{cases}
$$

### p.12 闭式 — 概率单纯形上的投影 (projection onto the probability simplex)

**公式.**

$$
\bigl(P_{\Delta_d}(u)\bigr)_i=\max\{u_i-\tau,0\},
\qquad
\sum_{i=1}^d\max\{u_i-\tau,0\}=1.
$$

**怎么定 $\tau$.** 排成 $u_{(1)}\ge\cdots\ge u_{(d)}$. 投影后恰有 $r\in\{1,\ldots,d\}$ 个正坐标时,

$$
\tau=\frac{\sum_{i=1}^r u_{(i)}-1}{r},
\qquad
u_{(r)}>\tau\ge u_{(r+1)}.
$$

$r=d$ 时略去 $\tau\ge u_{(r+1)}$. 这里的 $r$ 个正坐标是投影之后的坐标, 它们对应 $u$ 的前 $r$ 个最大分量; $u_{(i)}$ 本身可以是负的.

### p.13 性质 — 投影步极小化局部二次模型 (projected gradient step minimizes the local quadratic model)

**假设.** $C$ 非空闭凸, $\alpha>0$, $f$ 在 $x_k$ 可微.

**更新.**

$$
x_{k+1}=P_C\bigl(x_k-\alpha\nabla f(x_k)\bigr).
$$

**结论.** 同一点也是

$$
x_{k+1}\in\arg\min_{x\in C}
\Bigl(
f(x_k)+\nabla f(x_k)^T(x-x_k)+\frac1{2\alpha}\lVert x-x_k\rVert^2
\Bigr).
$$

### p.14 Definition — 梯度映射 (gradient mapping)

**假设.** $x\in C$, $\alpha>0$, $C$ 非空闭凸, $f$ 在 $x$ 可微.

**定义.**

$$
G_\alpha(x):=\frac1\alpha\Bigl(x-P_C\bigl(x-\alpha\nabla f(x)\bigr)\Bigr).
$$

### p.14 性质 — 梯度映射与一阶最优 (equivalence of a vanishing gradient mapping and the variational inequality)

**结论.**

1. $C=\mathbb{R}^d$ 时 $G_\alpha(x)=\nabla f(x)$.
2. $G_\alpha(x)=0$ 当且仅当 $\nabla f(x)^T(v-x)\ge 0$ 对一切 $v\in C$.
3. 再设 $f$ 凸, 则这等价于 $x$ 是 $C$ 上的全局极小.

$\lVert G_\alpha(x)\rVert$ 当作约束平稳残差 (stationarity residual).

### p.15 Algorithm — 投影梯度法 (projected gradient descent, PGD)

**输入.** 非空闭凸 $C$, $x_0\in C$, $\alpha>0$, $\varepsilon\ge 0$.

1. $z_k\leftarrow P_C(x_k-\alpha\nabla f(x_k))$
2. 若 $\lVert x_k-z_k\rVert/\alpha\le\varepsilon$, 返回 $x_k$
3. 否则 $x_{k+1}\leftarrow z_k$

停机就是 $\lVert G_\alpha(x_k)\rVert\le\varepsilon$. 容差是停止规则, 不是最优性条件本身.

单纯形上: $x_0=\mathbf{1}/d$,

$$
x_{k+1}=P_{\Delta_d}\bigl(x_k-\alpha A^T(Ax_k-y)\bigr).
$$

每步都落回单纯形.

### p.16 Theorem — 投影梯度下降引理 (descent lemma for projected gradient descent)

**假设.** $C$ 非空闭凸, $f$ 为 $L$-光滑, $L>0$, $x\in C$, $\alpha>0$, $z=P_C(x-\alpha\nabla f(x))$.

**结论.**

$$
f(z)\le f(x)-\Bigl(\frac1\alpha-\frac L2\Bigr)\lVert z-x\rVert^2.
$$

因此 $0<\alpha<2/L$ 时, 只要位移 $z-x\neq 0$, 函数值就严格下降. 这里的「步」是 $z-x$, 不是步长 $\alpha$.

**$\alpha=1/L$ 的残差形式.**

$$
f(x)-f(z)\ge\frac1{2L}\lVert G_{1/L}(x)\rVert^2.
$$

### p.17 Theorem — 投影梯度的 $O(1/k)$ (convergence rate of projected gradient descent)

**假设.** $C$ 非空闭凸, $f$ 凸且 $L$-光滑, $L>0$, 存在极小点 $x^\star\in C$. 从 $x_0\in C$ 出发, $\alpha=1/L$, $\varepsilon=0$.

**结论.** 对每个 $k\ge 1$,

$$
f(x_k)-f(x^\star)\le\frac{L\lVert x_0-x^\star\rVert^2}{2k}.
$$

若中途停下, 把序列冻在那个点, 不等式仍对每个 $k$ 成立. 速率与无约束梯度法的 $O(1/k)$ 相同.

### p.17 性质 — 非凸时只保证一阶平稳 (first-order stationarity for nonconvex projected gradient descent)

**假设.** $C$ 仍非空闭凸, $f$ 仍 $L$-光滑, 可以非凸, 但在 $C$ 上有下界. $\alpha=1/L$.

**结论.** slides 只点名: 保证的是一阶平稳, 不是函数间隙. 讲义补出的常数是

$$
\sum_{i=0}^{N-1}\lVert G_{1/L}(x_i)\rVert^2
\le 2L\Bigl(f(x_0)-\inf_C f\Bigr),
$$

所以前 $N$ 步里最小的残差平方是 $O(1/N)$.

### p.17 性质 — 强凸时线性收敛 (linear convergence of projected gradient descent under strong convexity)

**假设.** 在 p.17 的闭凸与 $L$-光滑之外, $f$ 再强凸.

**结论.** 收敛是线性的, 与无约束 GD 同一类. slides 不给收缩常数.

**注.** 每步一次梯度和一次投影. 两样都便宜时 PGD 才实用. 投影贵, 或 $C$ 不凸, 改用约束函数写最优性 (B 段).

---

## B. Lagrange 乘子与 KKT (p.18–32)

### p.18 例 — 一条线性等式 (Lagrange multiplier for one linear equality)

**问题.** $\min_{x\in\mathbb{R}^2} f(x)$, $f$ 可微, $h(x)=x_1+x_2-1=0$.

**结论.** 可行方向恰为 $s_1+s_2=0$. $\nabla h=(1,1)^T$ 是法向. 局部极小 $x^\star$ 处存在 $\nu^\star\in\mathbb{R}$ 使

$$
\nabla f(x^\star)+\nu^\star\nabla h(x^\star)=0.
$$

### p.19 性质 — 可行曲线的速度 (velocity of a differentiable feasible curve)

**假设.** $h$ 连续可微, $C=\{h=0\}$, $\gamma(t)\in C$, $\gamma(0)=x$, $\gamma$ 可微.

**结论.** $J_h(x)\gamma'(0)=0$, 即 $\gamma'(0)\in\ker J_h(x)$. $J_h(x)\in\mathbb{R}^{p\times d}$ 的每一行是一条约束的梯度.

非线性等式上, 非零直线方向往往立刻离开 $C$, 局部几何改由曲面上的曲线来记.

### p.19 Lemma — 正则水平集 (regular level set)

**假设.** $x\in C=\{h=0\}$, 且 $\mathrm{rank}(J_h(x))=p$.

**结论.** 对每个 $s\in\ker J_h(x)$, 存在 $\varepsilon>0$ 和 $C^1$ 曲线 $\gamma:(-\varepsilon,\varepsilon)\to C$, 使 $\gamma(0)=x$, $\gamma'(0)=s$.

### p.19 Definition — 切空间 (tangent space)

**定义.** 这些速度组成

$$
T_x:=\ker J_h(x).
$$

上一则引理是: 秩满时, 核里每个向量都真的是某条可行曲线的速度. 没有秩条件时, 曲线速度仍然只能落在核里, 但核里的向量未必实现得了.

### p.20 Theorem — Lagrange 乘子规则 (Lagrange multiplier rule)

**假设.** $\min f(x)$, $h_i(x)=0$ ($i=1,\ldots,p$), $f$ 与每个 $h_i$ 连续可微. $x^\star$ 是局部极小, 且 $\mathrm{rank}(J_h(x^\star))=p$.

**结论.** 存在 $\nu^\star\in\mathbb{R}^p$ 使

$$
\nabla f(x^\star)+J_h(x^\star)^T\nu^\star
=\nabla f(x^\star)+\sum_{i=1}^p\nu_i^\star\nabla h_i(x^\star)=0.
$$

等价地, $\nabla f(x^\star)$ 落在 $\nabla h_1(x^\star),\ldots,\nabla h_p(x^\star)$ 张成的行空间里.

**注.** $\mathrm{rank}(J_h(x))=p$ 当且仅当这些梯度线性无关. $J_h$ 的第 $i$ 行是 $\nabla h_i(x)^T$.

### p.21–22 例 — 圆上的线性函数 (linear objective on a circle)

**问题 (p.21).** $\min_{x\in\mathbb{R}^2} x_1+x_2$, $x_1^2+x_2^2-2=0$. 下面的数是讲义算完的结果.

**一阶候选.** 圆上 $\mathrm{rank}(J_h)=1$.

| 点 | $\nu$ | $f$ |
|---|---|---|
| $(1,1)^T$ | $-1/2$ | $2$ |
| $(-1,-1)^T$ | $1/2$ | $-2$ |

**二阶.** $H=\nabla^2 f+\nu\nabla^2 h=2\nu I$. 切空间是 $\{s: s_1+s_2=0\}$.

- $(-1,-1)^T$: $\nu=1/2$, $H=I$, $s^THs=\lVert s\rVert^2>0$ ($s\neq 0$), 二阶充分, 局部极小.
- $(1,1)^T$: $\nu=-1/2$, $H=-I$, $s^THs=-\lVert s\rVert^2<0$, 二阶必要失败, 不是局部极小.

圆周紧, 连续函数取到最值, 全局极小是 $(-1,-1)^T$, 全局极大是 $(1,1)^T$.

### p.22 Definition — 等式约束的 Lagrangian 与 Hessian (Lagrangian and Lagrangian Hessian for equalities)

**定义.**

$$
L(x,\nu)=f(x)+\sum_{i=1}^p\nu_i h_i(x),
$$

$$
H:=\nabla_{xx}^2 L(x^\star,\nu^\star)
=\nabla^2 f(x^\star)+\sum_{i=1}^p\nu_i^\star\nabla^2 h_i(x^\star).
$$

曲率只在切空间 $T_{x^\star}=\ker J_h(x^\star)$ 上用 $H$ 检验. $\nabla^2 f$ 自己在切空间上的符号不够, 约束的弯曲在 $\sum\nu_i\nabla^2 h_i$ 里.

### p.22 Theorem — 等式约束二阶条件 (second-order necessary and sufficient conditions for equality constraints)

**假设.** $f,h_1,\ldots,h_p$ 在 $x^\star$ 附近二阶连续可微, $h(x^\star)=0$, $\mathrm{rank}(J_h(x^\star))=p$, 且存在 $\nu^\star$ 使 $\nabla_x L(x^\star,\nu^\star)=0$.

**结论 (必要).** 若 $x^\star$ 是局部极小, 则 $s^THs\ge 0$ 对一切 $s\in T_{x^\star}$.

**结论 (充分).** 若 $s^THs>0$ 对一切非零 $s\in T_{x^\star}$, 则 $x^\star$ 是局部极小.

### p.23 Definition — 带不等式的 Lagrangian (Lagrangian with inequality constraints)

**定义.**

$$
L(x,\lambda,\nu):=f(x)+\lambda^Tg(x)+\nu^Th(x),
\qquad
\lambda\in\mathbb{R}^m,\ \nu\in\mathbb{R}^p.
$$

约定 $g_i(x)\le 0$, 所以 $\lambda_i\ge 0$; 等式乘子 $\nu_j$ 无符号限制.

$$
\nabla_x L(x,\lambda,\nu)
=\nabla f(x)+\sum_{i=1}^m\lambda_i\nabla g_i(x)+\sum_{j=1}^p\nu_j\nabla h_j(x).
$$

### p.24 Definition — KKT 条件 (Karush–Kuhn–Tucker conditions)

**假设.** $f,g_i,h_j$ 可微.

**定义.** $(x,\lambda,\nu)$ 满足 KKT, 若四条同时成立:

1. 平稳 (stationarity): $\nabla_x L(x,\lambda,\nu)=0$.
2. 可行性 (feasibility): $g_i(x)\le 0$, $h_j(x)=0$.
3. 不等式乘子非负: $\lambda_i\ge 0$. $\nu$ 无限制.
4. 互补松弛 (complementary slackness): $\lambda_i g_i(x)=0$.

$x$ 叫 KKT 点 (KKT point), 若存在 $\lambda,\nu$ 使三元组满足 KKT. KKT 点是局部极小的候选.

**注.** 互补允许某条主动约束的乘子为 $0$. 不要求主动乘子严格正. 不主动则必有 $\lambda_i=0$.

### p.25 Definition — 线性无关约束规格 (linear independence constraint qualification, LICQ)

**定义.** 可行点 $x$ 处 LICQ 成立, 若

$$
\{\nabla g_i(x): i\in A(x)\}\cup\{\nabla h_j(x): j=1,\ldots,p\}
$$

线性无关.

### p.25 Theorem — KKT 的必要性 (necessity of the KKT conditions under LICQ)

**假设.** $f,g_i,h_j$ 在局部极小点 $x^\star$ 附近连续可微, 且 $x^\star$ 处 LICQ 成立.

**结论.** 存在 $\lambda^\star,\nu^\star$ 满足全部 KKT 条件.

**注.** LICQ 是正则性够用的充分条件. LICQ 失败, 并不因此断定乘子不存在. 证明用 p.31 的 Farkas 引理.

### p.26 Algorithm — 解 KKT 系统 (solving a KKT system)

1. 写成标准形 $g_i(x)\le 0$. 例如 $a^Tx\ge\beta$ 写成 $\beta-a^Tx\le 0$.
2. $L=f+\lambda^Tg+\nu^Th$, $\lambda\ge 0$.
3. 枚举主动集. 候选集里的 $g_i(x)=0$, 其余 $\lambda_i=0$, 再和全部等式, 平稳一起解.
4. 检查可行性, 乘子符号, 互补. 宣布为不主动的不等式必须 $g_i(x)<0$.
5. 留下每个通过的点, 同一点不要数两次. 是不是极小, 另给理由 (凸性, 或二阶条件).

### p.27–30 例 — 分配预算 (budget allocation)

**问题.**

$$
\min_{x\in\mathbb{R}^2} e^{-x_1}+e^{-x_2}
\quad\text{s.t.}\quad
x_1+x_2\le 2,\quad x_1,x_2\ge 0.
$$

$g_1=x_1+x_2-2$, $g_2=-x_1$, $g_3=-x_2$. 任意两条梯度线性无关, 三角形上最多两条同时主动, 所以每个可行点都满足 LICQ.

**结论 (slides).** 八个主动集走完, 唯一 KKT 点是

$$
x^\star=(1,1)^T,\qquad \lambda^\star=(e^{-1},0,0)^T.
$$

**讲义补.** $f$ 凸 (Hessian 是正的对角阵), 三条约束仿射, 故由 p.32 这是全局极小.

### p.31 Lemma — 满行秩下的 Farkas 引理 (Farkas' lemma under full row rank)

**假设.** $A\in\mathbb{R}^{r\times d}$, $B\in\mathbb{R}^{p\times d}$, $c\in\mathbb{R}^d$. $A$ 与 $B$ 的行合在一起线性无关. 每个满足 $As\le 0$, $Bs=0$ 的 $s$ 都有 $c^Ts\ge 0$.

**结论.** 存在 $\lambda\in\mathbb{R}^r$, $\nu\in\mathbb{R}^p$ 使

$$
c+A^T\lambda+B^T\nu=0,\qquad \lambda\ge 0.
$$

### p.32 Theorem — KKT 保证全局极小 (sufficiency of the KKT conditions for a global minimizer)

**假设.** $f,g_1,\ldots,g_m$ 可微且凸, 每个 $h_j$ 仿射. $(x^\star,\lambda^\star,\nu^\star)$ 满足 KKT.

**结论.** $x^\star$ 是全局极小. 不需要 LICQ.

**同时成立的无约束说法.** $x^\star$ 是 $\min_x L(x,\lambda^\star,\nu^\star)$ 的解, 而且

$$
L(x^\star,\lambda^\star,\nu^\star)=f(x^\star).
$$

---

## C. 对偶与 SVM (p.33–39)

### p.33 Definition — Lagrange 对偶函数 (Lagrangian dual function)

**定义.**

$$
q(\lambda,\nu):=\inf_{x\in\mathbb{R}^d} L(x,\lambda,\nu),
\qquad
\lambda\ge 0,\ \nu\in\mathbb{R}^p,
$$

取值可以是 $-\infty$. slides 把不等式乘子的维数写成 $r$, 就是这里的 $m$.

### p.33 例 — 预算问题的对偶函数 (dual function of the budget problem)

记 $s_1:=\lambda_1-\lambda_2$, $s_2:=\lambda_1-\lambda_3$. 约定 $0\log 0=0$.

$$
q(\lambda)=
\begin{cases}
\sum_{i=1}^2(s_i-s_i\log s_i)-2\lambda_1, & s_1,s_2\ge 0,\\
-\infty, & \text{否则}.
\end{cases}
$$

### p.34 Definition — 对偶问题, 可行性, 对偶间隙 (dual problem, feasibility, and duality gap)

**定义.**

$$
p^\star:=\inf_{x\in C}f(x),
\qquad
d^\star:=\sup_{\lambda\ge 0,\,\nu} q(\lambda,\nu).
$$

- 原可行 (primal feasibility): $g(x)\le 0$, $h(x)=0$.
- 对偶可行 (dual feasibility): $\lambda\ge 0$, $\nu$ 自由.
- $p^\star,d^\star$ 都有限时, $p^\star-d^\star$ 是对偶间隙 (duality gap).
- 强对偶 (strong duality) 指 $d^\star=p^\star$. 定义本身不自动成立.

### p.34 Theorem — 弱对偶 (weak duality)

**假设.** $x$ 原可行, $\lambda\ge 0$, $\nu$ 任意. 不需要凸.

**结论.**

$$
q(\lambda,\nu)\le d^\star\le p^\star\le f(x).
$$

### p.35 Definition — 凹函数 (concave function)

**定义.** $C\subseteq\mathbb{R}^d$ 是凸集 (这里 $C$ 是定义域, 不是可行集). $f:C\to\mathbb{R}$ 凹, 若 $-f$ 凸.

### p.35 Theorem — 对偶函数是凹的 (concavity of the Lagrangian dual function)

**假设.** $q$ 由 p.33 的逐点下确界定义. 不需要原问题凸.

**结论.** $q$ 对 $(\lambda,\nu)$ 是凹的 (某一侧为 $-\infty$ 时, 按扩展实数仍算凹).

**注.** 凹使对偶比直接处理非凸可行集整齐, 但不保证最好的下界等于 $p^\star$, 也不保证 $q$ 有闭式.

### p.35 Theorem — Slater 条件 (Slater's condition)

**假设.** $f,g_1,\ldots,g_m$ 凸, 每个 $h_j$ 仿射, $p^\star\in\mathbb{R}$ (有限). 存在 $\bar x$ 使 $g_i(\bar x)<0$ 对每个 $i$ 成立, 且 $h(\bar x)=0$.

**结论.** $d^\star=p^\star$, 而且对偶最优值被某个乘子取到.

**注.** 这是充分条件, 不是必要. 凸本身不保证强对偶. slides 不给数值反例.

### p.36–37 公式 — 硬间隔 SVM 的对偶 (dual of hard-margin SVM)

**假设.** $\lambda\ge 0$, 原问题是 p.3. Lagrangian 是

$$
L(x,\lambda)=\frac12\lVert x\rVert^2+\sum_{i=1}^n\lambda_i(1-y_ia_i^Tx).
$$

**公式.** 对 $x$ 的驻点与代回后的对偶函数:

$$
x(\lambda)=\sum_{i=1}^n\lambda_i y_i a_i,
$$

$$
q(\lambda)=\sum_{i=1}^n\lambda_i-\frac12\Bigl\lVert\sum_{i=1}^n\lambda_i y_i a_i\Bigr\rVert^2
=\mathbf{1}^T\lambda-\frac12\lambda^TQ\lambda.
$$

$Q_{ij}:=y_iy_ja_i^Ta_j$. $Q$ 半正定, 因为 $\lambda^TQ\lambda=\lVert\sum_i\lambda_i y_i a_i\rVert^2\ge 0$.

极大化 $q$ 等价于

$$
\min_{\lambda\ge 0}\varphi(\lambda),
\qquad
\varphi(\lambda):=\frac12\lambda^TQ\lambda-\mathbf{1}^T\lambda,
$$

$\varphi$ 凸. 对偶只有非负约束, 变量个数是样本数 $n$, 不是特征维数 $d$.

**强对偶.** 若 $\bar x$ 原可行, 则 $2\bar x$ 严格可行. 没有等式, Slater 给出 $\max_{\lambda\ge 0}q(\lambda)=p^\star$, 且极大点 $\lambda^\star$ 存在. 原解用 $x^\star=x(\lambda^\star)$ 收回.

### p.38 Algorithm — 在 SVM 对偶上做 PGD (projected gradient descent on the SVM dual)

**投影.** 非负象限上 $P_{\mathbb{R}_+^n}(v)=[v]_+$, $([v]_+)_i:=\max\{v_i,0\}$.

**更新.** $\nabla\varphi(\lambda)=Q\lambda-\mathbf{1}$, 从 $\lambda_0=0$,

$$
\lambda_{k+1}=\bigl[\lambda_k-\eta(Q\lambda_k-\mathbf{1})\bigr]_+.
$$

**步长.** $\eta=1/L_Q$, 其中 $L_Q\ge\lVert Q\rVert$ (算子范数) 且 $L_Q>0$. p.17 的收敛定理用在 $\varphi$ 上.

**注.** 约束变简单不等于总计算量变小: 对偶有 $n$ 个变量, 稠密 $Q$ 要存 $n^2$ 个数.

### p.39 注 — 对偶没有闭式时 (when the dual function has no closed form)

SVM 能写出 $q$, 是因为 $L$ 对 $x$ 的极小有显式解. 一般地, 计算一个 $q(\lambda,\nu)=\inf_x L(x,\lambda,\nu)$ 本身就是一次无约束极小化. 下一步改为改目标.

---

## D. 惩罚, 障碍, 增广 Lagrange (p.40–53)

### p.40 Definition — 三种附加项 (quadratic penalty, absolute-value penalty, and logarithmic barrier)

记 $[t]_+:=\max\{t,0\}$, $\rho,\tau>0$. 加到 $f$ 上:

| 选择 | 等式 $h(x)=0$ | 不等式 $g(x)\le 0$ |
|---|---|---|
| 二次惩罚 | $\frac\rho2\sum_j h_j(x)^2$ | $\frac\rho2\sum_i [g_i(x)]_+^2$ |
| 绝对值 / 正部惩罚 | $\rho\sum_j \lvert h_j(x)\rvert$ | $\rho\sum_i [g_i(x)]_+$ |
| 对数障碍 | 不用 | $-\tau\sum_i\log(-g_i(x))$ |

**性质.**

- 惩罚对违反收费, 允许点不可行. $\rho$ 加大, 可行性的权重加大.
- 障碍 (barrier) 只在每条 $g_i(x)<0$ 时有定义. $g_i(x)\uparrow 0$ 时 $-\log(-g_i(x))\to+\infty$. 权重 $\tau$ 往 $0$ 减小.

slides 后面只把等式上的二次惩罚和增广 Lagrange 算完. 绝对值惩罚和障碍只出现在这张表里.

### p.41 Definition — 等式的二次惩罚 (quadratic penalty for equalities)

**定义.** 只看 $\min f(x)$, $h(x)=0$,

$$
Q_\rho(x):=f(x)+\frac\rho2\lVert h(x)\rVert^2,
\qquad\rho>0.
$$

可行点上附加项是 $0$, 别处为正. $\rho$ 越大, 违反越贵.

### p.41 Algorithm — 二次惩罚法 (quadratic penalty method)

**输入.** $\rho_0>0$, 放大因子 $\gamma>1$, 容差 $\varepsilon>0$.

1. $x_{k+1}\in\arg\min_x Q_{\rho_k}(x)$
2. 若 $\lVert h(x_{k+1})\rVert\le\varepsilon$, 返回 $x_{k+1}$
3. $\rho_{k+1}\leftarrow\gamma\rho_k$

返回的点只在容差 $\varepsilon$ 的意义下可行. 惩罚在两次无约束求解之间加大.

### p.42 Theorem — 二次惩罚法的收敛 (convergence of the quadratic penalty method)

**假设.** $f,h$ 连续. $\min_{h(x)=0}f(x)$ 有全局极小点 $x^\star$. $\rho_k>0$, $\rho_k\to\infty$, 且

$$
x_{k+1}\in\arg\min_x\Bigl(f(x)+\frac{\rho_k}{2}\lVert h(x)\rVert^2\Bigr).
$$

迭代有界: $\lVert x_k\rVert\le R$.

**结论.** $\lVert h(x_k)\rVert\to 0$, $f(x_k)\to f(x^\star)$. 若这个极小点唯一, 还有 $x_k\to x^\star$.

**注.** 这里不需要可微, 也不需要凸. 要的是连续, 子问题取到全局极小, $\rho_k\to\infty$, 以及迭代有界.

### p.43–44 例 — 二次惩罚的闭式与条件数 (conditioning of a quadratic penalty subproblem)

**问题.** $\min \frac12\bigl((x_1-2)^2+x_2^2\bigr)$, $x_1=0$. 解是 $x^\star=(0,0)^T$.

**公式.**

$$
x_\rho=\Bigl(\frac{2}{1+\rho},\ 0\Bigr)^T,
\qquad
\lvert h(x_\rho)\rvert=\frac{2}{1+\rho}>0.
$$

每个有限 $\rho$ 都不可行; $\rho\to\infty$ 时 $x_\rho\to x^\star$.

Hessian 是 $\mathrm{diag}(1+\rho,\ 1)$. 条件数 $\kappa=\lambda_{\max}/\lambda_{\min}=1+\rho$. 这是这个例子的比值, 不是对一切惩罚子问题都成立的公式.

| $\rho$ | 违反量 | $\kappa$ |
|---:|---:|---:|
| $1$ | $1$ | $2$ |
| $9$ | $1/5$ | $10$ |
| $99$ | $1/50$ | $100$ |

罚得越重, 违反越小, 这个子问题越病态.

### p.45 性质 — 有限惩罚在可行点够不到驻点 (a finite quadratic penalty misses a feasible minimizer)

**假设.** $f,h_1,\ldots,h_p$ 连续可微.

**公式.**

$$
\nabla Q_\rho(x)=\nabla f(x)+\rho J_h(x)^Th(x).
$$

**结论.** 在可行点 $x^\star$ 上 $h(x^\star)=0$, 故 $\nabla Q_\rho(x^\star)=\nabla f(x^\star)$. 只要 $\nabla f(x^\star)\neq 0$, $x^\star$ 就不是任何一个有限 $\rho$ 的 $Q_\rho$ 的驻点.

上一例 $\nabla f(0,0)=(-2,0)^T\neq 0$, 与 $x_\rho\neq x^\star$ 一致.

### p.46 Definition — 增广 Lagrangian (augmented Lagrangian)

**定义.** $\min f$, $h(x)=0$, $h:\mathbb{R}^d\to\mathbb{R}^p$,

$$
L_\rho(x,\nu)=f(x)+\nu^Th(x)+\frac\rho2\lVert h(x)\rVert^2,
\qquad
\nu\in\mathbb{R}^p,\ \rho>0.
$$

可行点上 $h=0$, 所以 $L_\rho(x,\nu)=f(x)$, 附加项不改变可行点的目标值.

### p.46 性质 — KKT 点是增广 Lagrangian 的驻点 (stationarity of a KKT point for the augmented Lagrangian)

**假设.** $(x^\star,\nu^\star)$ 是等式问题的 KKT 对, 即 $h(x^\star)=0$ 且 $\nabla f(x^\star)+J_h(x^\star)^T\nu^\star=0$.

**结论.** 对每一个有限的 $\rho>0$,

$$
\nabla_x L_\rho(x^\star,\nu^\star)=0.
$$

对照 p.45: 纯二次惩罚在可行点的梯度只剩 $\nabla f$; 把乘子放进目标之后, 有限 $\rho$ 就能在 KKT 对上配平.

### p.47 Algorithm — 增广 Lagrange 方法 (augmented Lagrangian method, ALM)

给定 $\nu_k$, 先解 $x_{k+1}\in\arg\min_x L_\rho(x,\nu_k)$. 精确内层的一阶条件是

$$
0=\nabla f(x_{k+1})+J_h(x_{k+1})^T\bigl(\nu_k+\rho h(x_{k+1})\bigr).
$$

括号里的量就是下一档乘子, 所以

$$
\nu_{k+1}=\nu_k+\rho h(x_{k+1}).
$$

**输入.** $\nu_0\in\mathbb{R}^p$, $\rho>0$, 可行性容差 $\varepsilon\ge 0$.

1. $x_{k+1}\in\arg\min_x L_\rho(x,\nu_k)$
2. $\nu_{k+1}\leftarrow\nu_k+\rho h(x_{k+1})$
3. 若 $\lVert h(x_{k+1})\rVert\le\varepsilon$, 返回 $(x_{k+1},\nu_{k+1})$

乘子在更新, $\rho$ 保持不动.

### p.48 性质 — 一步更新得到的残差 (feasibility and stationarity residuals after a multiplier update)

**假设.** 内层是精确极小.

**结论.** $(x_{k+1},\nu_{k+1})$ 满足

$$
\nabla f(x_{k+1})+J_h(x_{k+1})^T\nu_{k+1}=0.
$$

不动点同时满足等式约束 KKT 的两条: 平稳, 以及 $h(x)=0$.

数值内层 (梯度法或牛顿法) 只让平稳近似成立. 同时看

$$
\lVert h(x)\rVert,
\qquad
\Bigl\lVert\nabla f(x)+\sum_{j=1}^p\nu_j\nabla h_j(x)\Bigr\rVert.
$$

前一个是可行性, 后一个是平稳性.

### p.49 Theorem — ALM 的全局收敛 (global convergence of ALM for a convex objective and affine equalities)

**假设.** $\min f(x)$, $h(x)=Bx-c=0$. $f$ 连续可微且凸. 存在 KKT 对 $(x^\star,\nu^\star)$. 每个子问题都取到最小值. $\varepsilon=0$, 内层精确, $\nu_0$ 任意, $\rho>0$ 固定.

**结论.**

$$
\lVert h(x_k)\rVert\to 0,
\qquad
f(x_k)\to f(x^\star).
$$

罚参数可以停住. 定理不要求 $\nu_k\to\nu^\star$ (乘子未必唯一; 这句是讲义对 slides 的补充).

### p.50 Theorem — ALM 的局部收敛 (local convergence of ALM)

**假设.** $\min f(x)$, $h(x)=0$. $(x^\star,\nu^\star)$ 是 KKT 对, 满足 LICQ 和 p.22 的二阶充分条件. $f,h$ 在 $x^\star$ 附近二阶连续可微.

**结论.** 对一切足够大的固定 $\rho>0$, 以及一切离 $\nu^\star$ 足够近的 $\nu_0$: 以 $\varepsilon=0$ 跑 ALM, 内层精确并选取靠近 $x^\star$ 的局部极小, 则

$$
x_k\to x^\star,
\qquad
\nu_k\to\nu^\star.
$$

这条覆盖非线性等式和非凸目标. slides 不展开压缩估计.

### p.51 例 — 固定 $\rho=1$ 的三步 (three ALM steps with a fixed penalty)

回到 p.43 的问题, $h(x)=x_1$, $\rho=1$, $\nu_0=0$.

$$
x_{k+1}=\Bigl(\frac{2-\nu_k}{2},\ 0\Bigr)^T,
\qquad
\nu_{k+1}=\frac{\nu_k+2}{2}.
$$

| $k$ | $x_{k+1}$ | $\nu_{k+1}$ | 违反量 |
|---:|---|---:|---:|
| $0$ | $(1,0)^T$ | $1$ | $1$ |
| $1$ | $(1/2,0)^T$ | $3/2$ | $1/2$ |
| $2$ | $(1/4,0)^T$ | $7/4$ | $1/4$ |

违反量每次减半. 不动点 $\nu=2$, $x=(0,0)^T$, 且 $\nu_k\to 2$, $x_k\to(0,0)^T$.

**对照.** 同一个 $\rho=1$ 的纯二次惩罚停在 $x=(1,0)^T$, 违反量是 $1$, 不会再动. 这句对照来自讲义.

### p.52–53 总表 — 条件怎么用, 方法怎么选 (summary of conditions and methods)

五句, 都是前面定理的使用顺序, 没有新假设:

1. 局部极小不必 $\nabla f=0$. 先查可行方向; 等式弯曲时改查切速度.
2. LICQ 下, 每个局部极小都有 KKT 乘子. 只有等式时, 退回 Lagrange 乘子规则.
3. $f$ 和 $g_i$ 凸, $h_j$ 仿射时, KKT 本身保证全局极小, 不必再假设 LICQ.
4. 曲率只在切空间上测: 局部极小使 $s^THs\ge 0$; KKT 对上若每个非零切向量都 $s^THs>0$, 则是局部极小.
5. $\lambda\ge 0$ 时 $q(\lambda,\nu)$ 是原问题的下界. 凸问题加上 Slater 点, 得到强对偶, 而且对偶最优取到.

| 方法 | 什么时候用 | 看什么 |
|---|---|---|
| PGD | 闭凸集, 投影便宜 | $\lVert G_\alpha(x)\rVert$ |
| 二次惩罚 | 等式; 把 $\rho$ 加大来压违反 | 有限 $\rho$ 可能不可行; $\rho$ 大了子问题病态 |
| ALM | 等式; $\rho$ 固定, 更新乘子 | 可行性残差和平稳残差一起看 |
| 直接解 KKT | 主动集枚举得过来 | 像预算例子, 每个候选集检查完 |

SVM 对偶只剩非负约束, 投影是逐坐标截断. 在写出的假设下, ALM 对凸目标 + 仿射等式有全局收敛 (p.49), 对非线性等式有局部收敛 (p.50).
