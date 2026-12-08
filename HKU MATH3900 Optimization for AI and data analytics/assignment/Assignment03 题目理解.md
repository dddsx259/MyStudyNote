# Assignment 3 — 题目理解

- **来源**: `assignment/Assignment03.pdf` (3 页)
- **课程**: MATH3900, Lexiao Lai
- **Due**: **2026-11-11 23:59** (Gradescope; 迟交不收; 已过 due, 完成态以 Gradescope 为准)
- **分值**: 100 pts; **必须**附 AI-use declaration (缺则扣 50)
- **对齐**: Lec03 constrained — 投影 / VI / KKT / LICQ / PGD / projected Newton

---

## 总览

| 题 | 主题 | 分 |
|---|---|---|
| 1 | T/F (嵌套投影, 射线投影, 主动乘子严格正?, LICQ⇒乘子唯一, $g^3$ 替换) | 20 |
| 2 | 方块 $[0,1]^2$ 上二次: 极小 / KKT / 盒约束 VI⇔KKT | 20 |
| 3 | 圆+线性等式 (再加不等式): 紧性 / Lagrange / LICQ / KKT 非局部极小 | 20 |
| 4 | 超平面上不定二次: PGD 两步 / 梯度映射 $O(1/N)$ | 20 |
| 5 | Projected Newton: 数值反例 / VI 刻画 / 误差与局部二次 | 20 |

---

## 分题要点

### 1. T/F (各 4)

| | 直觉 |
|---|---|
| (a) $A\subseteq B$ 闭凸 $\Rightarrow P_A\circ P_B=P_A$ | **假** (易误判): 嵌套只给下界; 反例 $A$ 射线 / $B$ 上半平面 / $u=(2,-1)$ |
| (b) $z=P_C(u)\Rightarrow P_C(z+t(u-z))=z$ ($t\ge0$) | 真: 同一半空间 VI |
| (c) 主动不等式乘子必 $>0$ | 假: 可退化 $\lambda_i=0$ |
| (d) 固定 KKT 点处 LICQ $\Rightarrow$ 乘子唯一 | 真: 主动梯度线性无关 |
| (e) $g\le0$ 换成 $g^3\le0$ 保持 KKT 点集 | 假: 边界处 $\nabla(g^3)=0$ |

### 2. 盒上二次

- $C=[0,1]^2$ 凸; $\nabla^2f=\begin{pmatrix}2&1\\1&2\end{pmatrix}\succ0$ 严格凸
- 无约束驻点在 $C$ 外; 全局极小在边界 (预期 $x_2$ 尽量小)
- 仿射不等式写盒约束; 求全部 KKT
- (c) 一般 $[0,1]^d$: VI $\Leftrightarrow$ 坐标符号条件 $\Leftrightarrow$ 界约束 KKT

### 3. 流形上优化

- $h_1=x_1^2+x_2^2-2$, $h_2=x_3-x_1$: 可行集为紧圆
- 目标含 $10x_1^2/(1+x_1^2)$ 与 $(x_1-x_3)^2$
- (b) 再加 $x_1\ge1$, $x_2\ge0$; 查 LICQ; 列出全部 KKT
- (c) 比较目标; 有的 KKT 可能不是局部极小

### 4. 投影梯度

- $C=\{x_1+x_2=1\}$; $f=2x_1^2-\frac12 x_2^2$ (Hessian 不定, 非凸)
- 在仿射集上限制后仍可有唯一极小; 写 $P_C(u)$
- $\alpha=1/2$ 做两步 PGD
- (c) $G_\alpha$ 梯度映射; $\alpha\in(0,2/L)$ 时 $\min_{k<N}\|G_\alpha(x_k)\|^2\le B/N$

### 5. Projected Newton

- 模型二次在 $C$ 上精确极小化 (非简单投影 Newton 步)
- (a) 数值: 比较 $\tilde x_1=P_C(x_0-H_0^{-1}\nabla f)$ 与真正 $x_1$; 重复投影 Newton 是否收敛
- (b)(c)(d) VI 刻画, 误差不等式, Hessian Lipschitz $\Rightarrow$ 局部二次; 半径 $r$ 用 $\mu,\rho$

---

## 提交检查

- [ ] Gradescope 单一 PDF
- [ ] AI declaration (Level 0–3; 缺扣 50)
- [ ] **今日 23:59 前**提交
- [ ] Q1 反例须验证; Q3/Q5 乘子与主动集写全
