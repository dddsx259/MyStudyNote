# Tut07 总结

- **来源**: `tut/Tut07.pdf`; 官方解答 `tut/Tut07 sol.pdf` (4 页)
- **课程**: MATH3900 Optimization for AI and data analytics
- **主题**: 非线性不等式 KKT (主动集); 对偶函数推导与弱对偶认证; 对偶凹但在最优处不可微 / 对偶间隙
- **范围**: `Lec03-B/C` (KKT + Lagrangian dual)
- **日期**: 2026-10-30

---

## 1. 非线性不等式的 KKT

$$
\min_{x\in\mathbb{R}^2} f(x)=x_2-3x_1
\quad\text{s.t.}\quad
g_1=x_1^2-x_2\le 0,\ 
g_2=x_1+x_2-2\le 0.
$$

### (a) Lagrangian 与 KKT

$$
L=x_2-3x_1+\lambda_1(x_1^2-x_2)+\lambda_2(x_1+x_2-2),\qquad\lambda\ge 0.
$$
平稳: $-3+2\lambda_1 x_1+\lambda_2=0$, $1-\lambda_1+\lambda_2=0$; 再加原可行 / 对偶可行 / 互补.

### (b) 主动集穷举

| 主动集 | 结果 |
|---|---|
| 空 | $\lambda=0$ 与平稳矛盾 |
| 仅 $g_1$ | 得 $(3/2,9/4)$, 但 $g_2>0$ |
| 仅 $g_2$ | 平稳要求 $\lambda_2=3$ 与 $\lambda_2=-1$ |
| 两者 | 交点 $(1,1)$, $(-2,4)$; 仅 $(1,1)$ 给出 $\lambda=(4/3,1/3)\ge 0$ |

唯一 KKT 点: $x^\star=(1,1)^T$, $\lambda^\star=(4/3,1/3)^T$.

### (c) 全局极小

可行 $\Rightarrow -2\le x_1\le 1$, 且
$$
f(x)+2=(x_2-x_1^2)+(x_1-1)(x_1+2)\ge 0,
$$
等号仅当 $x=(1,1)^T$. 故全局最小值为 $-2$, 唯一极小点 $(1,1)^T$.

---

## 2. 对偶函数

$$
\min\ \tfrac12(x_1-2)^2+x_2
\quad\text{s.t.}\quad 3-x_1-x_2\le 0,\ x_1-x_2\le 0.
$$
乘子 $\lambda,\mu\ge 0$.

### (a) $q(\lambda,\mu)$

配平方后, 对 $x_2$ 的线性项系数 $1-\lambda-\mu$ 非零则 $q=-\infty$. 有限当且仅当 $\lambda+\mu=1$, 此时
$$
q(\lambda,\mu)=2+3\lambda-\tfrac12(2+\lambda-\mu)^2.
$$

### (b) 对偶问题

在 $\lambda+\mu=1$, $\lambda\in[0,1]$ 上最大化, 得唯一
$(\lambda^\star,\mu^\star)=(1/4,3/4)$, $d^\star=13/8$.

### (c) 内层极小与原问题

在最优乘子处, $L$ 的极小集为 $\{(3/2,t)^T:t\in\mathbb{R}\}$. 其中原可行且达到 $f=13/8$ 的只有 $x^\star=(3/2,3/2)^T$. 弱对偶认证全局最优; 严格互补强制唯一性.

---

## 3. 对偶凹但不可微; 对偶间隙

$$
\min_x (x^2-1)^2\quad\text{s.t.}\quad x=0;\qquad
q(\nu)=\inf_x\bigl((x^2-1)^2+\nu x\bigr).
$$

### (a)

四次多项式 $|x|\to\infty$ 时 $\to+\infty$ ⇒ $q(\nu)$ 处处有限. $q(0)=0$; 在 $x=\pm 1$ 赋值得 $q(\nu)\le -|\nu|$.

### (b)

$p^\star=1$, $d^\star=0$, 唯一对偶极大 $\nu^\star=0$, 间隙 $p^\star-d^\star=1$.

### (c)

课堂保证 $q$ 凹. 由 $q(t)/t\le -1$ ($t>0$) 与 $q(t)/t\ge 1$ ($t<0$), 若 $q'(0)$ 存在则矛盾. 故 $q$ 在 $\nu=0$ 不可微.

---

## 提要

- KKT 主动集要逐案检验可行性与乘子符号.
- 对偶函数可能只在乘子的低维子集上有限.
- 弱对偶可认证原最优; 无强对偶时 $L$ 的极小点不必原可行, 对偶可在最优处不可微.
