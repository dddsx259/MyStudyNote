# 题集 — Lec03 Constrained

> 对齐: `Lec/Lec03 constrained slides 讲义.md`.
> 含: (1) 课件证明要点 (2) Tut / HW 练习索引.
> 更新: 2026-11-12 (讲义重写后, 课件证明改为分步)

## 课件证明

### P1. 凸集 VI 必要与充分

- **陈述**: $C$ 非空凸, $f$ 可微. 局部极小 $\Rightarrow\nabla f(x^\star)^T(v-x^\star)\ge 0\ \forall v\in C$; $f$ 凸时充分为全局极小.
- **证明**:
  1. 必要性. $v\in C$ 时线段 $x^\star+t(v-x^\star)$ 留在 $C$ 里, $s=v-x^\star$ 是可行方向. 可行方向一阶必要给出 $\nabla f(x^\star)^Ts\ge 0$.
  2. 充分性. $f$ 凸可微 $\Rightarrow f(v)\ge f(x^\star)+\nabla f(x^\star)^T(v-x^\star)\ge f(x^\star)$.
- **来源**: Lec03 §A.5 / 讲义

### P2. 投影刻画与非扩张

- **陈述**: $z=P_C(u)\Leftrightarrow(u-z)^T(v-z)\le 0\ \forall v\in C$; $\lVert P_C(u)-P_C(v)\rVert\le\lVert u-v\rVert$.
- **证明**:
  1. $\varphi(x)=\frac12\lVert x-u\rVert^2$ 凸, $\nabla\varphi(z)=z-u$. $z$ 极小 $\varphi$ 于凸 $C$ $\Leftrightarrow$ $(z-u)^T(v-z)\ge 0$ $\Leftrightarrow$ $(u-z)^T(v-z)\le 0$.
  2. 记 $p=P_C(u)$, $q=P_C(v)$. 两式 VI: $(u-p)^T(q-p)\le 0$, $(v-q)^T(p-q)\le 0$. 相加得 $\lVert p-q\rVert^2\le(u-v)^T(p-q)\le\lVert u-v\rVert\,\lVert p-q\rVert$.
- **来源**: Lec03 §A.8–A.9 / 讲义

### P3. PGD 下降引理

- **陈述**: $L$-光滑 + 闭凸 $C$, $z=P_C(x-\alpha\nabla f(x))$ 时有 $f(z)\le f(x)-(\frac1\alpha-\frac L2)\lVert z-x\rVert^2$. $\alpha=1/L$ 时右端等价于 $\frac1{2L}\lVert G_{1/L}(x)\rVert^2$.
- **证明**:
  1. 下降引理: $f(z)\le f(x)+\nabla f(x)^T(z-x)+\frac L2\lVert z-x\rVert^2$.
  2. 投影刻画取 $v=x$: $\lVert x-z\rVert^2\le\alpha\nabla f(x)^T(x-z)$, 即 $\nabla f(x)^T(z-x)\le-\frac1\alpha\lVert z-x\rVert^2$.
  3. 代回得系数 $\frac1\alpha-\frac L2$. $\alpha=1/L$ 时 $\lVert z-x\rVert=\lVert G\rVert/L$, 故下降量是 $\frac1{2L}\lVert G\rVert^2$.
- **来源**: Lec03 §A.15 / 讲义

### P4. KKT 凸充分性

- **陈述**: $f,g_i$ 凸可微, $h$ 仿射, KKT $\Rightarrow$ 全局极小. 不需要 LICQ.
- **证明**:
  1. $L(\cdot,\lambda^\star,\nu^\star)$ 对 $x$ 凸, 且 $\nabla_x L(x^\star)=0$, 故 $x^\star$ 无约束极小化 $L(\cdot,\lambda^\star,\nu^\star)$.
  2. 互补与 $h(x^\star)=0$ 给出 $L(x^\star,\lambda^\star,\nu^\star)=f(x^\star)$.
  3. 原可行 $x$: $\lambda^{\star T}g(x)\le 0$, $h(x)=0$, 所以 $f(x)\ge L(x,\lambda^\star,\nu^\star)\ge f(x^\star)$.
- **来源**: Lec03 §B.11 / 讲义

### P5. 弱对偶

- **陈述**: 原可行 $x$, $\lambda\ge 0$ $\Rightarrow q(\lambda,\nu)\le d^\star\le p^\star\le f(x)$. 不需要凸.
- **证明**:
  1. 原可行时 $h(x)=0$, $\lambda\ge 0$, $g(x)\le 0$, 故 $L(x,\lambda,\nu)\le f(x)$.
  2. $q=\inf_x L\le L(x,\lambda,\nu)\le f(x)$.
  3. 对乘子取 $\sup$ 得 $d^\star\le f(x)$; 再对可行 $x$ 取 $\inf$ 得 $d^\star\le p^\star$.
- **来源**: Lec03 §C.2 / 讲义

### P6. 嵌套 / 射线投影 (HW3)

- **陈述**: (i) $z=P_C(u)\Rightarrow P_C\bigl(z+t(u-z)\bigr)=z$ 对一切 $t\ge 0$; $t>0$ 时逆亦真. (ii) **嵌套不真**: $A\subseteq B$ 非空闭凸**不**蕴含 $P_A\circ P_B=P_A$, 只有幂等 $P_A\circ P_A=P_A$; 仅当 $u\in B$ 或 $P_B(u)\in A$ 时嵌套等式成立.
- **反例**: $A=\{(t,t):t\ge0\}\subseteq B=\{x_2\ge0\}$, $u=(2,-1)$: $P_B(u)=(2,0)$, $P_A(u)=(1/2,1/2)$, 而 $P_A(P_B(u))=(1,1)$.
- **证明**: (i) 投影 VI 关于 $u-z$ 一次齐次; (ii) 嵌套只给「$\lVert u-a\rVert^2\ge\lVert u-z\rVert^2+\lVert z-a\rVert^2$」型下界, 两个下界不可比较 (原稿曾误判为真).
- **来源**: Assignment03 Q1; 详见 `assignment/Assignment03 解析.md` §1

### P7. 精确 ALM / 绝对值惩罚 (Tut08, HW4)

- **陈述**: (i) $z\in\arg\min L_\rho(\cdot,\nu)$ 且 $h(z)=0$ $\Rightarrow$ 全局原极小 (无需凸). (ii) $\rho>\lVert\nu^\star\rVert_\infty$ 时 $P_\rho=f+\rho\sum|h_j|$ 精确.
- **证明**: 可行点上 $L_\rho=f$; 对偶下界 + $\lVert\nu^\star\rVert_\infty$ 控制线性项.
- **来源**: Tut08 Q2–Q3 / Assignment04 Q1(d)

### P8. 梯度映射平均率 (HW3)

- **陈述**: $L$-光滑, $0<\alpha<2/L$, PGD $\Rightarrow\min_{k<N}\lVert G_\alpha(x_k)\rVert^2\le B/N$.
- **证明**: 充分下降 $F(x^+)\le F(x)-\alpha(1-\alpha L/2)\lVert G\rVert^2$ + 望远镜.
- **来源**: Assignment03 Q4(c)

### P9. Lagrange 乘子规则

- **陈述**: 等式约束局部极小且 $\mathrm{rank}(J_h(x^\star))=p$ $\Rightarrow$ 存在 $\nu^\star$ 使 $\nabla f(x^\star)+J_h(x^\star)^T\nu^\star=0$.
- **证明**:
  1. 秩条件 + 隐函数定理: 每个 $s\in\ker J_h(x^\star)$ 是某条可行曲线的初速度.
  2. $f$ 沿该曲线在 $t=0$ 取局部极小, 故 $\nabla f(x^\star)^Ts=0$.
  3. $\nabla f(x^\star)\perp\ker J_h$, 所以 $\nabla f(x^\star)$ 在 $J_h$ 的行空间里.
- **来源**: Lec03 §B.3 / 讲义

### P10. 等式二阶条件

- **陈述**: 在 Lagrange 条件下, $H=\nabla_{xx}^2 L(x^\star,\nu^\star)$. 局部极小 $\Rightarrow s^THs\ge 0$ ($s\in T_{x^\star}$); 若对非零切向量严格大于 $0$, 则局部极小.
- **证明**:
  1. 沿切速度为 $s$ 的可行曲线, $f\circ\gamma$ 与 $\nu^T h\circ\gamma$ 的二阶导相加, 平稳条件消掉 $\gamma''(0)$, 留下 $s^THs$.
  2. 局部极小时这个二阶导 $\ge 0$.
  3. 充分性: 隐函数定理把可行集局部写成自由变量的图像, $s^THs$ 就是该无约束问题的 Hessian 二次型, 再用 Lec02 的二阶充分条件.
- **来源**: Lec03 §B.5 / 讲义

### P11. 满行秩 Farkas 与 KKT 必要

- **陈述**: $A,B$ 行合在一起无关, 且 $As\le 0$, $Bs=0\Rightarrow c^Ts\ge 0$, 则存在 $\lambda\ge 0,\nu$ 使 $c+A^T\lambda+B^T\nu=0$. LICQ 下局部极小是 KKT 点.
- **证明**:
  1. $K=\{A^T\lambda+B^T\nu:\lambda\ge 0\}$ 因行满秩而闭. $-c\notin K$ 时分离出 $s$, 使 $As\ge 0$, $Bs=0$, $c^Ts>0$, 与假设矛盾.
  2. 局部极小 + LICQ: 主动梯度与 $J_h$ 构成上面的 $A,B$, $c=\nabla f(x^\star)$. 严格线性化下降方向会被可行曲线否定; LICQ 把 $\le$ 放宽后仍有 $c^Ts\ge 0$.
  3. Farkas 给出主动乘子; 不主动的乘子取 $0$.
- **来源**: Lec03 §B.10 / 讲义

### P12. 对偶函数凹, 以及 $\alpha=1/L$ 的 $O(1/k)$

- **陈述**: $q(\lambda,\nu)=\inf_x L(x,\lambda,\nu)$ 凹. 凸 $L$-光滑, $\alpha=1/L$ 时 $f(x_k)-f(x^\star)\le L\lVert x_0-x^\star\rVert^2/(2k)$.
- **证明**:
  1. 凹: $\inf_x(\theta L+(1-\theta)L')\ge\theta\inf L+(1-\theta)\inf L'$.
  2. 速率: 投影 VI 取 $v=x^\star$, 加下降引理与凸性切平面, 得到 $f(z)-f^\star\le\frac L2(\lVert x-x^\star\rVert^2-\lVert z-x^\star\rVert^2)$. 折叠后用函数值单调, $k$ 项都 $\ge f(x_k)-f^\star$.
- **来源**: Lec03 §A.16, §C.3 / 讲义

### P13. 二次惩罚收敛与 ALM 全局收敛

- **陈述**: $\rho_k\to\infty$, 迭代有界, 子问题取到全局极小 $\Rightarrow\lVert h(x_k)\rVert\to 0$, $f(x_k)\to f(x^\star)$. 凸 $f$ + 仿射等式的 ALM 在 $\rho$ 固定, 内层精确时有同一结论.
- **证明**:
  1. 惩罚: $Q_{\rho_k}(x_{k+1})\le f(x^\star)$ 推出 $f(x_{k+1})\le f(x^\star)$ 且 $\lVert h\rVert^2=O(1/\rho_k)$. 有界序列的极限点可行且函数值等于 $f(x^\star)$.
  2. ALM: 精确内层给出 $\nabla f(x_{k+1})+B^T\nu_{k+1}=0$. 对可行点用凸性得 $f(x^\star)\ge f(x_{k+1})+\nu_{k+1}^Th(x_{k+1})$; 对真 KKT 乘子再用一次凸性. 两式推出 $\lVert\nu_{k+1}-\nu^\star\rVert^2\le\lVert\nu_k-\nu^\star\rVert^2-\rho^2\lVert h(x_{k+1})\rVert^2$, 故 $h\to 0$, 函数值被夹到 $f(x^\star)$.
- **来源**: Lec03 §D.2, §D.8 / 讲义

## 练习题

### 1. Tut5 — 可行方向 / 投影 / 非扩张

- **题目**: Tut05 Q1–Q4 (T/F; 多面体二次; 半空间投影; 扰动非扩张).
- **思路**: 对齐讲义 §A; 详见 `tut/Tut05 总结.md` / sol.
- **来源**: Tut5 → **Lec03-A**

### 2. Tut6 — PGD / 单纯形二次 KKT / 圆上 Lagrange

- **题目**: Tut06 Q1–Q3.
- **思路**: 详见 `tut/Tut06 总结.md`.
- **来源**: Tut6 → **Lec03-A/B**

### 3. Tut7 — KKT 主动集 / 对偶函数 / 对偶间隙

- **题目**: Tut07 Q1–Q3.
- **思路**: 非线性不等式穷举主动集; $q$ 仅在乘子仿射子空间有限; $q$ 凹但在最优处不可微.
- **详解**: `tut/Tut07 总结.md`
- **来源**: Tut7 → **Lec03-B/C**

### 4. Tut8 — Slater 强对偶 / 精确 ALM / 绝对值惩罚

- **题目**: Tut08 Q1–Q3.
- **思路**: 配平方写 $q$; 固定 $\rho$ 的 ALM 残差几何衰减; $\rho>\lVert\nu^\star\rVert_\infty$ 才精确.
- **详解**: `tut/Tut08 总结.md`
- **来源**: Tut8 → **Lec03-C/D**

### 5. Assignment03 — 投影 / 盒 KKT / Lagrange / PGD / projected Newton

- **题目**: HW3 Q1–Q5 (T/F; $[0,1]^2$ 二次; 圆约束; 超平面 PGD; projected Newton).
- **详解**: `assignment/Assignment03 题目理解.md`, `assignment/Assignment03 解答.md`
- **来源**: Assignment03 → **Lec03-A/B**

### 6. Assignment04 — 对偶 / SVM / 惩罚障碍 / ALM / 加权中位数

- **题目**: HW4 Q1–Q5.
- **详解**: `assignment/Assignment04 题目理解.md`, `assignment/Assignment04 解答.md`
- **来源**: Assignment04 → **Lec03-C/D**

### 7. 课件例 — 子空间, 单位球, 单纯形投影

- **题目**: 列正交 $Q$ 的列空间; 单位球; 概率单纯形. 写出 $P(u)$.
- **思路**: 子空间用垂直; 球外点落在射线上; 单纯形用阈值 $\tau$, 排序定 $r$. 推导见讲义 A.10–A.11.
- **来源**: Lec03 p.11–12

### 8. 课件例 — 圆上 $\min x_1+x_2$

- **题目**: $x_1^2+x_2^2=2$. 求 KKT 点, 并用 $s^THs$ 区分极小与极大.
- **思路**: $x_1=x_2=\pm 1$; $\nu=\mp 1/2$; $H=2\nu I$. 完整计算见讲义 B.4–B.5.
- **来源**: Lec03 p.21–22

### 9. 课件例 — 预算分配的 8 个主动集

- **题目**: $\min e^{-x_1}+e^{-x_2}$, $x_1+x_2\le 2$, $x\ge 0$. 求全部 KKT 点.
- **思路**: 预算不主动时指数迫使乘子为负; 唯一通过的是 $x=(1,1)^T$, $\lambda=(e^{-1},0,0)^T$. 见讲义 B.9.
- **来源**: Lec03 p.27–30

### 10. 课件例 — 二次惩罚与 ALM 三步

- **题目**: $\min\frac12((x_1-2)^2+x_2^2)$, $x_1=0$. 求 $x_\rho$; 再以 $\rho=1,\nu_0=0$ 做 ALM 前三步.
- **思路**: $x_\rho=(2/(1+\rho),0)^T$, $\kappa=1+\rho$. ALM: $x_{k+1}=((2-\nu_k)/2,0)^T$, 违反量 $1,1/2,1/4$, $\nu\to 2$. 见讲义 D.3, D.10.
- **来源**: Lec03 p.43–44, p.51
