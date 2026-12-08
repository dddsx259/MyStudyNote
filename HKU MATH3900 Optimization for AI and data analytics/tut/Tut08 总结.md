# Tut08 总结

- **来源**: `tut/Tut08.pdf`; 官方解答 `tut/Tut08 sol.pdf` (6 页)
- **课程**: MATH3900 Optimization for AI and data analytics
- **主题**: 二次规划强对偶 (Slater); 精确增广 Lagrangian 迭代; 精确绝对值惩罚
- **范围**: `Lec03-C/D` (duality + ALM / exact penalty)
- **日期**: 2026-11-06

---

## 1. 二次规划强对偶

$$
\min\ \tfrac12 x_1^2+x_2^2
\quad\text{s.t.}\quad
4-x_1-x_2\le 0,\ 
3-x_1\le 0,\ 
-x_2\le 0.
$$

### (a) Slater + 强对偶

$f$ 严格凸 ($\nabla^2f=\mathrm{diag}(1,2)$), 约束仿射. 严格可行点例: $\bar x=(4,2)^T$, $g(\bar x)<0$. 故 Slater 成立 ⇒ $d^\star=p^\star$ 且对偶可达. 又 $0\le p^\star\le f(\bar x)=12$.

### (b) 对偶函数

配平方得唯一内层极小
$$
x(\lambda)=\bigl(\lambda_1+\lambda_2,\ (\lambda_1+\lambda_3)/2\bigr)^T,
$$
$$
q(\lambda)=4\lambda_1+3\lambda_2-\tfrac12(\lambda_1+\lambda_2)^2-\tfrac14(\lambda_1+\lambda_3)^2
$$
($\lambda\ge 0$). 对偶: $\sup_{\lambda\ge 0} q(\lambda)$.

### (c) 对偶极大

恒等式
$$
\tfrac{11}2-q(\lambda)=\tfrac12(\lambda_1+\lambda_2-3)^2+\tfrac14(\lambda_1+\lambda_3-2)^2+\lambda_3
$$
在 $\lambda\ge 0$ 上非负, 等号当且仅当 $\lambda^\star=(2,1,0)^T$. 故 $d^\star=11/2$.

### (d) 恢复原最优

$x^\star=x(\lambda^\star)=(3,1)^T$ 可行, 互补成立, $f(x^\star)=q(\lambda^\star)$. 弱对偶 ⇒ 全局最优. 再由
$$
f(x)\ge L(x,\lambda^\star)=\tfrac{11}2+\tfrac12(x_1-3)^2+(x_2-1)^2
$$
得唯一性.

---

## 2. 精确 ALM 迭代

$$
\min\ \tfrac12(x_1-3)^2+(x_2-3)^2\quad\text{s.t.}\quad x_1+x_2=3.
$$
$\rho=2$, $\nu_0=0$; $x_{k+1}\in\arg\min L_2(\cdot,\nu_k)$, $\nu_{k+1}=\nu_k+2h(x_{k+1})$.

### (a)

KKT ⇒ 唯一 $x^\star=(1,2)^T$, $\nu^\star=2$, $p^\star=3$.

### (b)

内层海森 PD ⇒ 唯一极小. 显式
$$
x_{k+1}=\Bigl(\frac{6-\nu_k}4,\ \frac{18-\nu_k}8\Bigr)^T,\quad
h(x_{k+1})=\frac{3(2-\nu_k)}8,\quad
\nu_{k+1}=\frac{\nu_k+6}4.
$$
前三步: $(\nu_k,h)=(3/2,3/4)$, $(15/8,3/16)$, $(63/32,3/64)$.

### (c) 闭式

$\nu_k=2(1-4^{-k})$,
$$
x_k=\bigl(1+2\cdot 4^{-k},\ 2+4^{-k}\bigr)^T,\quad
h(x_k)=3\cdot 4^{-k}\ (k\ge 1).
$$
更新后的 $(x_k,\nu_k)$ 满足平稳但不满足可行性. 残差每步乘 $1/4$; $\rho$ 固定. 有限 $k$ 从无恰好可行.

---

## 3. 精确绝对值惩罚

$P_\rho(x)=f(x)+\rho\sum_j|h_j(x)|$, 设存在 $\nu^\star$ 使 $q(\nu^\star)=f(x^\star)$.

### (a)

由 $f(x^\star)=q(\nu^\star)\le f(x)+(\nu^\star)^Th(x)$ 与
$(\nu^\star)^Th\le\|\nu^\star\|_\infty\sum|h_j|$ 得
$$
P_\rho(x)\ge f(x^\star)+(\rho-\|\nu^\star\|_\infty)\sum|h_j(x)|.
$$
当 $\rho>\|\nu^\star\|_\infty$ 时, $P_\rho$ 的全局极小集 = 原约束问题的全局极小集.

### (b) 阈值 sharpness

$f(t)=-t$, $h(t)=t$: $\nu^\star=1$, $q(1)=0$. 对 $\rho=1=\|\nu^\star\|_\infty$,
$P_1(t)=-t+|t|$ 的极小集为 $[0,\infty)$, 含不可行点. 故 $\rho\ge\|\nu^\star\|_\infty$ **不够**.

### (c) 有限误差界

若 $P_\rho(\tilde x)\le f(x^\star)+\varepsilon$ 且 $\rho>\|\nu^\star\|_\infty$, 则
$$
\sum|h_j(\tilde x)|\le\frac{\varepsilon}{\rho-\|\nu^\star\|_\infty},
\qquad
-\frac{\|\nu^\star\|_\infty\varepsilon}{\rho-\|\nu^\star\|_\infty}\le f(\tilde x)-f(x^\star)\le\varepsilon.
$$

---

## 提要

- Slater + 凸 ⇒ 强对偶并对偶可达; 配平方常给出显式 $q$.
- 精确 ALM 可固定 $\rho$, 乘子几何收敛, 有限步一般不可行.
- 绝对值惩罚在 $\rho>\|\nu^\star\|_\infty$ 时精确; 等号阈值一般失败.
