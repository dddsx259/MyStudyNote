# Tut06 总结

- **来源**: `tut/Tut06.pdf`; 官方解答 `tut/Tut06 sol.pdf` (9 页)
- **课程**: MATH3900 Optimization for AI and data analytics
- **主题**: 投影梯度 (步长 $1/L$) 不动点 / 下降 / $O(1/k)$; 单纯形型二次 KKT; 圆约束切空间与 Lagrange / LICQ
- **范围**: `Lec03-A/B` (PGD + KKT + Lagrange)
- **注**: Moodle 下的 `Tut06.pdf` 页眉误标为 Tutorial 5; 内容与解答均为 Tutorial 6 (解答 PDF 标题正确)

---

## 1. PGD, 步长 $1/L$

$C$ 非空闭凸; $f$ 可微凸且 $\nabla f$ 为 $L$-Lipschitz; $x^\star\in\arg\min_C f$ 存在.
$$
x_{k+1}=P_C\bigl(x_k-\tfrac1L\nabla f(x_k)\bigr),\qquad x_0\in C.
$$
可用投影刻画 (P), 凸下界 (C), 光滑上界 (S).

### (a) 不动点 $\Leftrightarrow$ 全局极小

$x=P_C(x-L^{-1}\nabla f(x))$ $\Leftrightarrow$ $\nabla f(x)^T(y-x)\ge0$ $\forall y\in C$.

- ($\Rightarrow$) 凸性 (C) ⇒ $f(y)\ge f(x)$, 故 $x$ 为 $C$ 上全局极小.
- ($\Leftarrow$) $x$ 极小 ⇒ 沿可行线段差商 $\ge0$, $t\downarrow0$ 得 VI; 再由 (P) 得不动点.

### (b) 下降不等式

对任意 $y\in C$, $k\ge0$:
$$
f(x_{k+1})-f(y)\le\frac L2\bigl(\|x_k-y\|^2-\|x_{k+1}-y\|^2\bigr).
$$
要点: 对 $z=x_{k+1}$ 用 (P) 得 $\nabla f(x_k)^T(z-y)\le L(x_k-z)^T(z-y)$; 再 (S)$-(C)$ 并展开
$2(x_k-z)^T(z-y)=\|x_k-y\|^2-\|z-y\|^2-\|x_k-z\|^2$, 平方步长相消.

### (c) 单调 + $O(1/k)$

- 取 $y=x_k$: $f(x_{k+1})\le f(x_k)$ (实际上还多一项 $-\frac L2\|x_{k+1}-x_k\|^2$).
- 取 $y=x^\star$, 对 $j=0,\ldots,k-1$ 求和得望远镜界; 再用单调性 $f(x_{j+1})\ge f(x_k)$:
$$
f(x_k)-f(x^\star)\le\frac{L\|x_0-x^\star\|^2}{2k},\qquad k\ge1.
$$

---

## 2. 单纯形型可行集上的二次目标

$$
\min_{x\in\mathbb R^3} f(x)=\tfrac12\bigl[(x_1-2)^2+2(x_2-1)^2+(x_3+1)^2\bigr]
$$
s.t. $x_1+x_2+x_3=1$, $x_i\ge0$. 不等式写成 $-x_i\le0$; 乘子 $\mu_i\ge0$, 等式乘子 $\nu\in\mathbb R$.

### (a) Lagrangian 与四组 KKT

$$
\mathcal L(x,\nu,\mu)=f(x)+\nu(x_1+x_2+x_3-1)-\mu_1x_1-\mu_2x_2-\mu_3x_3.
$$

| 组 | 条件 |
|---|---|
| Stationarity | $x_1-2+\nu-\mu_1=0$; $2(x_2-1)+\nu-\mu_2=0$; $x_3+1+\nu-\mu_3=0$ |
| Primal | $x_1+x_2+x_3=1$, $x_i\ge0$ |
| Dual | $\mu_i\ge0$ |
| Complementarity | $\mu_ix_i=0$ |

$\nu$ 无符号限制.

### (b) 求解

试主动集 $x_3=0$, $x_1,x_2>0$ ⇒ $\mu_1=\mu_2=0$. 得
$x_1=2-\nu$, $x_2=1-\nu/2$; 代入等式 ⇒ $\nu=4/3$; $\mu_3=7/3$.

$$
x^\star=\bigl(\tfrac23,\tfrac13,0\bigr)^T,\quad \nu^\star=\tfrac43,\quad \mu^\star=\bigl(0,0,\tfrac73\bigr)^T.
$$

仅 $-x_3\le0$ 主动; 该点乘子由 stationarity + CS 唯一确定.

### (c) $f^\star$ 与唯一性

$f(x^\star)=11/6$. $\nabla^2f=\mathrm{diag}(1,2,1)\succ0$ ⇒ $f$ 严格凸; 可行集仿射约束下凸 ⇒ 全局极小唯一.

直接展开: $\nabla f(x^\star)=(-4/3,-4/3,1)^T$, 对可行 $y$ 有
$f(y)-f(x^\star)=\frac73 y_3+\frac12[\cdots]\ge0$, 等号仅当 $y=x^\star$.

---

## 3. 圆约束 $C=\{x:\|x\|^2=1\}$

$f(x)=x_1+2x_2$, $h(x)=x_1^2+x_2^2-1=0$.

### (a) 直线可行方向 vs 切空间

若某 $\bar t>0$ 使整条线段 $x+ts\in C$ ($t\in[0,\bar t]$), 则由 $\|x+ts\|^2=1$ 得 $x^Ts=0$ 且 $\|s\|^2=0$ ⇒ **$s=0$** (圆上无非零直线可行方向).

切向量定义为光滑曲线 $\gamma\subset C$ 的 $\gamma'(0)$: $T_xC=\{s:x^Ts=0\}=\mathrm{span}\{(-x_2,x_1)^T\}$, 含非零向量 (例如旋转曲线 $\gamma_c(t)=\cos(ct)x+\sin(ct)w$). 曲线速度不必是直线可行方向.

### (b) Lagrange 驻点

$\nabla h(x)=2x\neq0$ 于 $C$ 上 (正则 / LICQ 成立).
$\nabla f+2\lambda x=0$, $\|x\|=1$ ⇒
$$
x=\pm\frac{(1,2)^T}{\sqrt5},\quad f=\pm\sqrt5
\quad\bigl(\lambda=\mp\sqrt5/2\bigr).
$$
Cauchy–Schwarz: $|f(x)|\le\sqrt5$; 两驻点分别取到全局最小 / 最大.

### (c) 平方约束破坏正则性

$\tilde h=(h)^2$: $\{\tilde h=0\}=\{h=0\}$, 可行集不变; 但 $\nabla\tilde h(x)=2h(x)\nabla h(x)=0$ 对一切可行 $x$.
于全局极小处 $\nabla f+\tilde\lambda\nabla\tilde h=\nabla f\neq0$, **不存在**乘子. Lagrange 乘子定理需要约束梯度非零 (LICQ); 平方写法抹掉一阶法向信息, 故定理结论失败而最优点仍存在.

---

## 与 Lec03 / todo

承接 Tut05 的投影 / 可行方向: 本 Tut 把 PGD 收敛率与 KKT / Lagrange 串起来. 优先在读完 `Lec03` (constrained: PGD + KKT) 后做.
