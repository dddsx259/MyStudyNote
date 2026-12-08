# Assignment 4 — 题目理解

- **来源**: `assignment/Assignment04.pdf` (5 页)
- **课程**: MATH3900, Lexiao Lai
- **Due**: 2026-12-01 23:59 (Gradescope; 迟交不收)
- **分值**: 100 pts; **必须**附 AI-use declaration (缺则扣 50)
- **对齐**: Lec03 — KKT / Slater / 对偶 / SVM / 惩罚与障碍 / ALM / 加权中位数

---

## 总览

| 题 | 主题 | 分 |
|---|---|---|
| 1 | T/F (单调复合保 KKT; 冗余不等式与 Slater; 对偶乘子下 Lagrangian 极小可行?; 精确 ALM; 障碍极限主动?) | 20 |
| 2 | Hard-margin SVM (无截距): $0\notin K$ 可行性; $x^\star=v/\|v\|^2$; 对偶 KKT | 20 |
| 3 | 指数等式: LICQ / 二次惩罚凸性与中心路径 / 对数障碍 | 20 |
| 4 | 两等式二次: ALM 显式迭代与闭式 | 20 |
| 5 | 加权绝对偏差 / 加权中位数; 稳健性 vs 最小二乘 | 20 |

---

## 分题要点

### 1. T/F

| | 直觉 |
|---|---|
| (a) $\phi'\!>\!0$ 时 $\phi\circ f$ 保 KKT 点 $x$ | 真: 乘子按 $\phi'(f(x))$ 缩放 |
| (b) 加不改变可行集的凸不等式仍保 Slater | 假: 可加恒为 $0$ 的冗余约束 |
| (c) 对偶最优乘子下, $L$ 的每个全局极小必原可行 | 假: 对偶间隙例子 (如 Tut07 Q3) |
| (d) $\arg\min L_\rho$ 且 $h(z)=0$ $\Rightarrow$ 全局原极小 (可非凸) | 真: 可行点上 $L_\rho=f$ |
| (e) 障碍路径极限点必有主动不等式 | 假: 无约束极小在严格内部时可不主动 |

### 2. SVM

- $K=\mathrm{conv}\{b_i\}$; $v=P_K(0)$
- 可行 $\Leftrightarrow 0\notin K$; 此时 $v/\|v\|^2$ 可行且最优
- $\lambda^\star=\alpha/\|v\|^2$ (任意 $B\alpha=v$, $1^T\alpha=1$, $\alpha\ge0$) 对偶最优

### 3. Penalty / barrier

- $h=e^{x_1}-1=0$; 唯一可行 $x_1=0$; 查 LICQ 与 $(x^\star,\nu)$
- $Q_\rho$ 凸性阈值 (海森); 中心路径 $t_\rho\in(0,3)$; $\kappa_\rho/\rho$ 极限
- 不等式版本 + $-\障碍 $B_\tau$

### 4. ALM on $Ax=b$

- $\rho=1$, $\nu^{(0)}=0$; 求 $x^\star,\nu^\star$
- 显式 $x^{(k+1)}(\nu^{(k)})$, $\nu^{(k+1)}=M\nu^{(k)}+c$
- $s_k=\nu_1+\nu_2+1$, $d_k=\nu_1-\nu_2-1$ 闭式; 可行性?

### 5. Weighted median

- $\partial F$ 用左右权重; 最优刻画 $W_\le W/2$
- $F_R$ vs $G_R$ 对异常值 $R\to\infty$
- 稀疏误差下绝对偏差恢复 $\beta$; 小例子残差支撑

---

## 提交检查

- [ ] Gradescope 单一 PDF
- [ ] AI declaration (Level 0–3; 缺扣 50)
- [ ] Q1 反例验证; Q4 矩阵 $M,c$ 与闭式一致
