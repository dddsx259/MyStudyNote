# MATH3900 Test 2 全考点手册 (Constrained)

> **这份文件是什么**: Test 2 范围 (constrained optimization; 假定 unconstrained 可用) 的**系统手册** —— 逐条给「假设 + 结论 + 用途 + 易错」, 外加概念辨析、解题 playbook、代数变形库、公式卡、自测题.
>
> **与 `Review02 Test2 constrained 考前复习.md` 的分工**: 那一份是**考前 2 小时的速览** (一级陈述 / 二级结论 / 题型索引 / 50 分钟策略); 本文件是**打地基用的完整版**, 可以提前一周开始读, 也可以当查漏清单.
>
> **考试信息**: Test 2 — 2026-11-17 (Tue) 09:00–09:50 @ KK101; 50 分钟; 闭卷; 允许 **1×A4** cheat sheet; 允许计算器; 无手机电脑. Scope: `constrained.pdf` + Tutorials **4–8** + Assignments **2–3**; unconstrained 的知识**假定掌握**并可能用到.
>
> **记号**: $\lVert\cdot\rVert$ 为欧氏范数 (向量) 与诱导算子 2-范数 (矩阵); $g_i$ 为不等式 ($g_i\le0$), $h_j$ 为等式; 不等式乘子 $\lambda\ge0$, 等式乘子 $\nu$ 自由; 主动集 $\mathcal A(x)=\{i:g_i(x)=0\}$; $C$ 为可行集.
>
> **范围说明**: 非光滑 (Lec04: subgradient / prox / ISTA) **不在** Test 2 范围内, 本手册不展开, 只在 §11 给 Final 衔接的一句提示.
>
> **日期备注**: 官方公告的 Test 2 为 2026-11-17 (见 `课程信息.md`). 若你此刻准备的是 **Final (12-16) 的约束部分**, 本手册 §2–§9 完全适用, 只需另补 Lec04/05.

---

## 0. 怎么用这份手册 (三轮法)

| 轮次 | 做什么 | 用时 |
|---|---|---|
| 第 1 轮: 打地基 | 通读 §2–§4, 每条定理在纸上默写「假设 + 结论」, 卡住的回讲义对应节 | 3–4 h |
| 第 2 轮: 上题型 | 过 §5 辨析 (遮住右列自测) + §6 playbook (每类题只读"第一步 + 易错") | 2 h |
| 第 3 轮: 进考场 | 把 §8 公式卡抄进 A4, 再过 §9 易错清单 + §10 自测 (限时) | 1.5 h |

**A4 抄写策略** (只抄三样东西):

1. **§8 公式卡** (投影五式、KKT 四条件、对偶、惩罚/ALM、收敛率) —— 这是"记不住就完蛋"的部分;
2. **§5 辨析表里被标 ✗ 的行** —— 这些正是判断题的陷阱;
3. **§6 每类题的第一步** (例如"算投影先判 $u\in C$"; "KKT 先列主动集") —— 考场省时间的开关.

**不要抄**: 定理的完整证明、讲义页码、例子数值. A4 的空间要留给"会忘的公式"和"容易搞混的判别", 不是留给"能推出来的东西".

---

## 1. 考点地图

| 模块 | 考场上必须会做的动作 | 对应材料 | 本手册 |
|---|---|---|---|
| 凸性 / 强凸 / 光滑 | 判凸、判强凸、写海森、读条件数 | Lec01–02, Tut1–3 | §2.4, §3.2 |
| 无约束最优性 | 驻点 → 二阶 → 凸性三选一 | Lec02, HW2, Tut4 | §3.1 |
| 收敛率 | 下降引理 + 求和 / 归纳 | Lec02, Tut4, HW2 | §3.3 |
| 线搜索 | Armijo 判步、回溯有限终止 | Lec02, HW2 Q4 | §3.5 |
| 可行方向 / VI | 写可行方向不等式、验证 VI | Lec03-A, Tut5 | §4.1 |
| 投影 | 5 类闭式 + 用 VI 验证 | Lec03-A, Tut5, HW3 Q4 | §4.2 |
| PGD / 梯度映射 | 手算 1–2 步、写下降引理、$O(1/N)$ | Lec03-A, Tut6, HW3 Q4 | §4.3 |
| KKT / LICQ | 列主动集、解乘子、验 CQ | Lec03-B, Tut6–7, HW3 Q2–Q3 | §4.4 |
| 二阶条件 | 切空间上验 $s^TH_Ls$; 判"KKT 非局部极小" | Lec03-B, Tut6 Q3, HW3 Q3(c) | §4.5 |
| 对偶 | 配方求 $q(\lambda,\nu)$、写对偶问题、判强对偶 | Lec03-C, Tut7–8 | §4.6 |
| 惩罚 / ALM / 精确惩罚 | 一步数值、条件数、$\rho$ 阈值 | Lec03-D, Tut8, HW4 | §4.7 |
| Projected Newton | 模型极小 / VI 刻画 / 误差界 | Lec03-A, HW3 Q5 | §4.8 |

---

## 2. 基础工具 (每天都用)

### 2.1 范数与内积恒等式

| 恒等式 | 用途 |
|---|---|
| $\lVert a\pm b\rVert^2=\lVert a\rVert^2\pm2a^Tb+\lVert b\rVert^2$ | 一切"展开平方"的起点 |
| $2a^Tb\le\lVert a\rVert^2+\lVert b\rVert^2$ (Young, $\varepsilon=1$) | 把交叉项吸收进平方 |
| $a^Tb\le\dfrac{\lVert a\rVert^2}{2\varepsilon}+\dfrac{\varepsilon\lVert b\rVert^2}{2}$ | 需要留系数时用 |
| $\lvert a^Tb\rvert\le\lVert a\rVert\,\lVert b\rVert$ (Cauchy–Schwarz) | 取上界、除以范数 |
| $a^Tb=\tfrac14\bigl(\lVert a+b\rVert^2-\lVert a-b\rVert^2\bigr)$ (极化恒等式) | 把内积换回范数 |
| $2(x-z)^T(z-y)=\lVert x-y\rVert^2-\lVert x-z\rVert^2-\lVert z-y\rVert^2$ | Tut6 的 $O(1/k)$ 求和 (平方步长相消) |
| $\lVert u-v\rVert^2=\lVert u-P_C(u)\rVert^2+\lVert P_C(u)-v\rVert^2+2(u-P_C(u))^T(P_C(u)-v)$ | 投影分解; 末项 $\ge0$ 当 $v\in C$ |

**投影的两个"距离"事实** ($C$ 非空闭凸):

- $\lVert u-P_C(u)\rVert=\operatorname{dist}(u,C)$ (到集合的距离);
- 对 $v\in C$: $\lVert u-v\rVert^2\ge\lVert u-P_C(u)\rVert^2+\lVert P_C(u)-v\rVert^2$ —— **从投影点出发的分解**, 常用于"为什么再投一次不动".

### 2.2 矩阵速算

| 事项 | 公式 / 判据 |
|---|---|
| $2\times2$ 逆 | $\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}=\dfrac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$ |
| $2\times2$ 特征值 | $\lambda=\dfrac{\operatorname{tr}\pm\sqrt{\operatorname{tr}^2-4\det}}{2}$ |
| 正定判定 | 顺序主子式全 $>0$; 或特征值全 $>0$; 或配方成平方和 |
| 半正定 | **全部主子式** $\ge0$ 或特征值 $\ge0$ (只看顺序主子式**不够**) |
| 谱范数 | $\lVert A\rVert=\sqrt{\lambda_{\max}(A^TA)}$; $A$ 对称时 $=\max\lvert\lambda_i\rvert$ |
| 逆的范数 | $H\succ0$: $\lVert H^{-1}\rVert=1/\lambda_{\min}(H)$ |
| 夹逼 | $\lambda_{\min}I\preceq H\preceq\lambda_{\max}I$ |
| 条件数 | $\kappa=\lambda_{\max}/\lambda_{\min}$ (对称正定) |
| 秩一更新 | $(A+uv^T)^{-1}=A^{-1}-\dfrac{A^{-1}uv^TA^{-1}}{1+v^TA^{-1}u}$ (Sherman–Morrison) |

**三个高频小结论**:

- $H\succ0\Rightarrow z^THz\ge\lambda_{\min}\lVert z\rVert^2\ge0$, 且 $z^THz\le\lambda_{\max}\lVert z\rVert^2$;
- $H$ 对称正定 $\Rightarrow$ 二次函数 $\tfrac12z^THz+c^Tz$ 的极小点 $z^\star=-H^{-1}c$, 值 $-\tfrac12c^TH^{-1}c$;
- 惩罚/ALM 里 $\nabla^2(f+\tfrac\rho2\lVert h\rVert^2)=\nabla^2f+\rho J_h^TJ_h$: 沿法向特征值 $\sim\rho$, 切向不动 $\Rightarrow$ 条件数 $\sim\rho$ (见 §4.7).

### 2.3 微分与展开

| 工具 | 公式 | 备注 |
|---|---|---|
| 链式法则 | $\nabla(g\circ h)(x)=J_h(x)^T\nabla g(h(x))$ | 一切"复合目标"的梯度 |
| 二次型 | $\nabla(x^TQx)=(Q+Q^T)x$; $Q$ 对称时 $2Qx$ | $\nabla(\tfrac12x^TQx)=Qx$ |
| 线性+二次 | $\nabla(\tfrac12x^TQx+b^Tx)=Qx+b$ | $Q$ 对称 |
| 平方距离 | $\nabla\bigl(\tfrac12\lVert x-a\rVert^2\bigr)=x-a$ | 投影的起点 |
| FTC 沿线段 | $f(v)-f(u)=\displaystyle\int_0^1\nabla f\bigl(u+t(v-u)\bigr)^T(v-u)\,dt$ | 所有"误差界"的源头 |
| 一阶 Taylor | $f(x+s)=f(x)+\nabla f(x)^Ts+o(\lVert s\rVert)$ | 方向导数 |
| 二阶 Taylor | $f(x+s)=f(x)+\nabla f(x)^Ts+\tfrac12s^T\nabla^2f(x)s+o(\lVert s\rVert^2)$ | 二阶条件 |
| 海森差商极限 | $v^T\nabla^2f(x)v=\lim_{t\to0}\dfrac{\bigl(\nabla f(x+tv)-\nabla f(x)\bigr)^Tv}{t}$ | 证"凸 $\Rightarrow\nabla^2f\succeq0$" |
| 梯度 Lipschitz | $\lVert\nabla f(u)-\nabla f(v)\rVert\le L\lVert u-v\rVert$ | $L$-光滑 |
| 海森 Lipschitz | $\lVert\nabla^2f(u)-\nabla^2f(v)\rVert\le\rho\lVert u-v\rVert$ | 牛顿二次收敛 |

### 2.4 凸性: 定义、判别、运算

**定义**. $f$ 在凸集上凸: $f(\theta u+(1-\theta)v)\le\theta f(u)+(1-\theta)f(v)$; 严格凸: 对 $u\ne v$, $\theta\in(0,1)$ 严格不等; $\mu$-强凸: $f(v)\ge f(u)+\nabla f(u)^T(v-u)+\frac\mu2\lVert v-u\rVert^2$.

**三个判别 (按可微性升级)**:

| 假设 | 判别 |
|---|---|
| 定义 | 弦在图像上方 |
| $f$ 可微 (开凸集) | $f$ 凸 $\iff f(v)\ge f(u)+\nabla f(u)^T(v-u)\ \forall u,v$ $\iff$ $\nabla f$ 单调 |
| $f\in C^2$ | $f$ 凸 $\iff\nabla^2f(x)\succeq0\ \forall x$; $\mu$-强凸 $\iff\nabla^2f\succeq\mu I$ |

**保持凸性的运算** (证明凸性时按这张表拆):

1. 非负加权和 $\sum\alpha_if_i$ ($\alpha_i\ge0$);
2. 仿射复合 $x\mapsto f(Ax+b)$;
3. 逐点最大 $\max_i f_i$ (乃至 $\sup_t$);
4. 部分最小化: $g(x)=\inf_y f(x,y)$ 对 $x$ 凸 ($f$ 联合凸);
5. 凸非减复合: $f$ 凸, $\phi$ 凸且非减 $\Rightarrow\phi\circ f$ 凸;
6. 范数、$\ell_1$、$\ell_2$、$\max\{0,t\}$、$\log\sum e^{x_i}$ (log-sum-exp) 都凸.

**严格凸 / 强凸的分界 (爱考判断题)**:

- $\mu$-强凸 ($\mu>0$) $\Rightarrow$ 严格凸 $\Rightarrow$ 凸; 逆命题均**不成立**;
- $e^t$ 严格凸但**不**强凸 ($f''=e^t\to0$);
- $t^4$ 严格凸但**不**强凸 ($f''(0)=0$);
- $x^TQx$ ($Q\succ0$) 是 $\lambda_{\min}$-强凸;
- 严格凸只保证"极小**至多一个**", 不保证存在 (如 $e^t$ 在 $\mathbb R$).

### 2.5 最优性的三级语言 (本课的主线)

| 语言 | 陈述 | 什么时候用 |
|---|---|---|
| 几何 (可行方向) | 局部极小 $\Rightarrow\nabla f(x^\star)^Ts\ge0$ 对一切可行方向 $s$ | 只有一条曲线/一个方向时最省事 |
| 变分 (VI) | $\nabla f(x^\star)^T(v-x^\star)\ge0\ \forall v\in C$ | $C$ 凸时万能; $f$ 凸则充分 |
| 代数 (KKT) | 平稳 + 可行 + $\lambda\ge0$ + 互补 | 要**算**出点, 或要**证书** (对偶) 时 |

三者关系: 凸集上 VI $\iff$ 投影不动点 $\iff$ "梯度映射为 0"; 有 CQ 时 VI $\iff$ KKT. **考试选择顺序**: 能参数化就用几何; $C$ 凸且只要"验证"就用 VI; 要"求解"就用 KKT.

---

## 3. 无约束 (假定掌握, 但每次都会用到)

### 3.1 四个最优性条件

| 条件 | 假设 | 结论 | 用途 |
|---|---|---|---|
| 一阶必要 (FONC) | $f$ 在 $x^\star$ 可微, 局部极小 | $\nabla f(x^\star)=0$ | 找候选 |
| 二阶必要 (SONC) | $f\in C^2$ 邻域, 局部极小 | $\nabla f=0$ 且 $\nabla^2f\succeq0$ | 排除鞍点 |
| 二阶充分 (SOSC) | $f\in C^2$, $\nabla f=0$, $\nabla^2f\succ0$ | 严格局部极小 | 确认 |
| 凸的充要 | $f$ 可微凸 | $\nabla f(x^\star)=0\iff$ 全局极小 | 凸问题一步到位 |

**考试写法**: "先解 $\nabla f=0$ 得候选; 再用二阶/凸性判断; 若定义域无界且 $f$ 强制 (coercive), 极小存在."

### 3.2 凸 / 强凸工具箱

| 结果 | 假设 | 结论 |
|---|---|---|
| 强凸等价 | $f$ 可微 | $\mu$-强凸 $\iff x\mapsto f(x)-\frac\mu2\lVert x\rVert^2$ 凸 |
| 海森夹逼 | $f\in C^2$ | $\mu I\preceq\nabla^2f\preceq LI$ $\iff$ $\mu$-强凸且 $L$-光滑 |
| 间隙界 | $\mu$-强凸, $x^\star$ 全局极小 | $f(x)-f^\star\le\dfrac{1}{2\mu}\lVert\nabla f(x)\rVert^2$ |
| 梯度下界 | 同上 | $\lVert\nabla f(x)\rVert\ge\mu\lVert x-x^\star\rVert$ |
| 唯一性 | 严格凸 + 极小存在 | 极小唯一 |
| 条件数 | $\mu$-强凸且 $L$-光滑 | $\kappa=L/\mu\ge1$ |

**间隙界的证明思路** (考场可直接引): 强凸给 $f(x^\star)\ge f(x)+\nabla f(x)^T(x^\star-x)+\frac\mu2\lVert x^\star-x\rVert^2$; 用 $x^\star-x=-\frac1\mu\nabla f(x)$ 代入并配平方.

### 3.3 $L$-光滑与 GD 速率

**下降引理 (descent lemma)**, 双边:

$$
f(u)+\nabla f(u)^T(v-u)-\tfrac L2\lVert v-u\rVert^2\ \le\ f(v)\ \le\ f(u)+\nabla f(u)^T(v-u)+\tfrac L2\lVert v-u\rVert^2 .
$$

**GD 下降** ($x_{k+1}=x_k-\alpha\nabla f(x_k)$, $0<\alpha<2/L$):

$$
f(x_{k+1})\le f(x_k)-\alpha\Bigl(1-\frac{L\alpha}{2}\Bigr)\lVert\nabla f(x_k)\rVert^2 ;
$$

$\alpha=1/L$ 时右边系数 $=\frac1{2L}$.

**三条速率** (全部取 $\alpha=1/L$):

| 假设 | 结论 | 步数 |
|---|---|---|
| 有下界 + $L$-光滑 | $\min_{j<k}\lVert\nabla f(x_j)\rVert^2\le\dfrac{2L(f(x_0)-f^\star)}{k}$ | $O(1/\varepsilon^2)$ |
| 再 + 凸 | $f(x_k)-f^\star\le\dfrac{L\lVert x_0-x^\star\rVert^2}{2k}$ | $O(1/\varepsilon)$ |
| 再 + $\mu$-强凸 | $f(x_k)-f^\star\le\bigl(1-\frac\mu L\bigr)^k\bigl(f(x_0)-f^\star\bigr)$ | $O(\kappa\log\frac1\varepsilon)$ |

**证明的两块砖**: (i) 一步下降 $\ge\frac1{2L}\lVert\nabla f\rVert^2$; (ii) 强凸时用间隙界把 $\lVert\nabla f\rVert^2$ 换成 $f-f^\star$, 得 $f_{k+1}-f^\star\le(1-\mu/L)(f_k-f^\star)$.

### 3.4 牛顿法

| 结果 | 假设 | 结论 |
|---|---|---|
| 牛顿步 | $H_k=\nabla^2f(x_k)\succ0$ | $H_kp_k=-\nabla f(x_k)$; $p_k$ 是二阶模型的唯一极小 |
| 二次型一步 | $f=\tfrac12x^TQx-b^Tx$, $Q\succ0$ | 任意起点一步到 $x^\star=Q^{-1}b$ |
| 局部二次 | $\nabla^2f(x^\star)\succ0$, 海森 $\rho$-Lipschitz, 起点够近 | $\lVert e_{k+1}\rVert\le\dfrac{\rho}{2\mu}\lVert e_k\rVert^2$ |
| 吸引半径 | 同上 | $\lVert e_0\rVert\le\mu/\rho$ 保证 $\lVert e_{k+1}\rVert\le\frac12\lVert e_k\rVert$ |

**注意**: 二次收敛是**局部**的; 远处满步可能发散 (例: $f=\sqrt{1+t^2}$, 满步 $t_+=-t^3$, 从 $\lvert t_0\rvert>1$ 发散).

### 3.5 线搜索

**Armijo 条件**: 固定 $c_A\in(0,1)$, 方向 $p$ 满足 $\nabla f(x)^Tp<0$; $\alpha>0$ 可接受 $\iff$

$$
f(x+\alpha p)\le f(x)+c_A\alpha\,\nabla f(x)^Tp .
$$

**回溯**: 从 $\bar\alpha$ 起, 不满足就 $\alpha\leftarrow\eta\alpha$ ($\eta\in(0,1)$), 典型 $\bar\alpha=1,\eta=1/2$.

| 结果 | 假设 | 结论 |
|---|---|---|
| 有限终止 | $p$ 下降, $c_A\in(0,1)$, $\eta\in(0,1)$ | 存在 $\alpha_0>0$, 一切 $\alpha\le\alpha_0$ 满足 Armijo; 几何缩小必有限步停 |
| 全局收敛 | $f$ 有下界且 $L$-光滑; $\nabla f^Tp_k\le-\sigma\lVert\nabla f\rVert^2$, $\lVert p_k\rVert\le\beta\lVert\nabla f\rVert$ | 接受步长有与 $k$ 无关的下界 $\alpha=\min\{\bar\alpha,\frac{2\eta(1-c_A)\sigma}{L\beta^2}\}$; $\lVert\nabla f(x_k)\rVert\to0$ |
| 牛顿方向合格 | $f$ $\mu$-强凸且 $L$-光滑 | $\nabla f^Tp\le-\frac1L\lVert g\rVert^2$, $\lVert p\rVert\le\frac1\mu\lVert g\rVert$ (取 $\sigma=1/L,\beta=1/\mu$) |
| 牛顿+回溯 | 同上 | 全局收敛; $\bar\alpha=1$, $c_A<1/2$, 海森局部 Lipschitz $\Rightarrow$ 最终接受满步, 恢复二次收敛 |

**精确线搜索** (仅限"二次型 + GD 方向"): $f(x)=\tfrac12x^TQx$, $p=-g$ $\Rightarrow$ $\alpha^\star=\dfrac{g^Tg}{g^TQg}$.

---

## 4. 约束优化 (Lec03, 主体)

### 4.1 可行方向与变分不等式

**可行方向 (feasible direction)**: $s$ 是 $x\in C$ 处的可行方向, 若 $\exists\bar t>0$ 使 $x+ts\in C$ 对一切 $t\in[0,\bar t]$.

**一阶必要 (几何版)**: $x^\star$ 局部极小, $f$ 可微 $\Rightarrow$ $\nabla f(x^\star)^Ts\ge0$ 对每个可行方向 $s$. (否则 $f(x^\star+ts)<f(x^\star)$, 与局部极小矛盾.)

**凸集上的 VI**: $C$ 非空凸.

- **必要**: 局部极小 $\Rightarrow\nabla f(x^\star)^T(v-x^\star)\ge0\ \forall v\in C$;
- **充分**: 再加 $f$ 凸 $\Rightarrow$ 全局极小 (证明: $f(v)\ge f(x^\star)+\nabla f^T(v-x^\star)\ge f(x^\star)$);
- **等价形式**: $x^\star=P_C\bigl(x^\star-\alpha\nabla f(x^\star)\bigr)$ 对**任意** $\alpha>0$.

**易错 (Tut5)**:

- **切向量不一定是可行方向**: $C$ 为单位圆盘, $x$ 在边界, 切向 $t\perp x$: $\lVert x+st\rVert^2=1+s^2\lVert t\rVert^2>1$, 小步就越界. 可行方向要"指向内部或沿边界"的整段;
- **VI 缺凸性不充分**: $f=-x^2$, $C=[-1,1]$, $x=0$ 满足 VI ($\nabla f=0$), 但是**极大**点.

### 4.2 欧氏投影

**定义**: $P_C(u)=\arg\min_{x\in C}\tfrac12\lVert x-u\rVert^2$; $C$ 非空闭凸时存在且唯一.

**刻画 (充要, 最常用)**:

$$
z=P_C(u)\iff (u-z)^T(v-z)\le0\quad\forall v\in C .
$$

几何: $u-z\in N_C(z)$ (法锥); 等价于 $z=P_C(u)\iff$ $z\in C$ 且 $\langle u-z,\,v-z\rangle\le0$.

**非扩张 (nonexpansive)**: $\lVert P_C(u)-P_C(v)\rVert\le\lVert u-v\rVert$.
证明骨架: 两个 VI 分别取对方为测试点, 相加得 $\lVert p-q\rVert^2\le(u-v)^T(p-q)\le\lVert u-v\rVert\lVert p-q\rVert$, 再除.

**五个闭式** (先判 $u\in C$, 在内就不动):

| 集合 | $P_C(u)$ |
|---|---|
| 子空间 (列正交 $Q$) | $QQ^Tu$ |
| 单位球 $\lVert x\rVert\le1$ | $u$ ($\lVert u\rVert\le1$); $u/\lVert u\rVert$ (否则) |
| 半空间 $a^Tx\le b$ | $u$ ($a^Tu\le b$); $u-\frac{a^Tu-b}{\lVert a\rVert^2}a$ (否则) |
| 超平面 $a^Tx=b$ | $u-\frac{a^Tu-b}{\lVert a\rVert^2}a$ (必在边界) |
| 盒 $[\ell_i,r_i]$ | 逐坐标 $\min\{\max\{u_i,\ell_i\},r_i\}$ (截断) |
| 概率单纯形 $\Delta$ | $(u_i-\tau)_+$, $\tau=\bigl(\sum_{i\le r}u_{(i)}-1\bigr)/r$, 检查 $u_{(r)}>\tau\ge u_{(r+1)}$ |

**四个陷阱**:

1. **嵌套投影不成立** (HW3 Q1(a)): $A\subseteq B$ **不**蕴含 $P_A\circ P_B=P_A$; 反例 $A=\{(t,t):t\ge0\}\subseteq B=\{x_2\ge0\}$, $u=(2,-1)$: $P_A(u)=(1/2,1/2)$ 但 $P_A(P_B(u))=(1,1)$. 恒真的只有幂等 $P_A\circ P_A=P_A$;
2. **射线不变性**: $z=P_C(u)\Rightarrow P_C\bigl(z+t(u-z)\bigr)=z$ 对 $t\ge0$; $t>0$ 时逆亦真 ($t<0$ 反例: $C=[-1,1]$, $u=3$, $t=-1$);
3. **非扩张不保平均** (Tut5): $\frac12(P_C(u)+P_C(v))\ne P_C\bigl(\frac{u+v}{2}\bigr)$; 反例 $C=[0,1]$, $u=0$, $v=2$: 左 $=\frac12$, 右 $=P(1)=1$;
4. **投影点≠最近点的整段**: 投影是"点", 不是"集合上的最近面"; 一维仿射集上这没区别, 但对弯曲边界很关键.

### 4.3 PGD 与梯度映射

**定义**: $G_\alpha(x)=\dfrac1\alpha\bigl(x-P_C(x-\alpha\nabla f(x))\bigr)$, 于是 $x_{k+1}=x_k-\alpha G_\alpha(x_k)$.

**三个等价** (对任意 $\alpha>0$):

$$
G_\alpha(x)=0\iff x=P_C(x-\alpha\nabla f(x))\iff \nabla f(x)^T(v-x)\ge0\ \forall v\in C .
$$

**投影下降引理** (记 $z=P_C(x-\alpha\nabla f(x))$):

$$
f(z)\le f(x)-\Bigl(\frac1\alpha-\frac L2\Bigr)\lVert z-x\rVert^2
=f(x)-\alpha\Bigl(1-\frac{\alpha L}{2}\Bigr)\lVert G_\alpha(x)\rVert^2 .
$$

**梯度映射率** (只需 $L$-光滑 + 在 $D$ 上下有界): $0<\alpha<2/L$,

$$
\min_{0\le k<N}\lVert G_\alpha(x_k)\rVert^2\le\frac BN,\qquad
B=\frac{F(x_0)-\inf_DF}{\alpha(1-\alpha L/2)} .
$$

**凸时的可求和形式** (Tut6, 取 $\alpha=1/L$): 对任意 $y\in C$,

$$
f(x_{k+1})-f(y)\le\frac L2\bigl(\lVert x_k-y\rVert^2-\lVert x_{k+1}-y\rVert^2\bigr);
$$

取 $y=x_k$ 得单调下降; 取 $y=x^\star$ 求和得 $f(x_k)-f^\star\le\dfrac{L\lVert x_0-x^\star\rVert^2}{2k}$.

**四个判断**:

- $\alpha\ge2/L$ 时系数 $\le0$, **不能**声称下降;
- 非凸时只有 $\min_k\lVert G_\alpha\rVert=O(1/\sqrt N)$ 型结论, **不能**写 $f-f^\star=O(1/k)$;
- $G_\alpha=0$ 在凸时等价于全局极小, 非凸时只等价于 VI (候选);
- 手算 PGD 时按"梯度 → 试探点 → 投影 → 记录 $f$"四栏列表, 不会漏.

### 4.4 KKT 与约束规格

**标准形**: $\min f(x)$ s.t. $g_i(x)\le0$, $h_j(x)=0$; $L=f+\sum\lambda_ig_i+\sum\nu_jh_j$.

**KKT 四条件**:

$$
\nabla_xL=0;\qquad g_i(x)\le0,\ h_j(x)=0;\qquad \lambda_i\ge0;\qquad \lambda_ig_i(x)=0 .
$$

**三个方向性结论**:

| 结论 | 假设 | 备注 |
|---|---|---|
| 必要性 | 局部极小 + **CQ** (如 LICQ) | 无 CQ 可以失效 (HW3 Q1(e)) |
| 乘子唯一 | 该 KKT 点处 LICQ | 只证"至多一个"; 已有 KKT 前提 |
| 充分性 (全局) | $f,g_i$ 凸, $h$ 仿射, KKT 成立 | 不需要 LICQ |

**CQ (约束规格, constraint qualification)**: 保证"局部极小 $\Rightarrow$ 乘子存在"的一阶非退化条件.

| 名称 | 表述 | 强度 |
|---|---|---|
| 正则点 | 只有等式: $\operatorname{rank}J_h(x)=p$ | Lagrange 规则; $\dim T_C=d-p$ |
| LICQ | $\{\nabla g_i:i\in\mathcal A\}\cup\{\nabla h_j\}$ 线性无关 | 最强常用; 还给乘子唯一 |
| MFCQ | $\operatorname{rank}J_h=p$ 且 $\exists d:J_hd=0,\ \nabla g_i^Td<0\ (i\in\mathcal A)$ | 弱于 LICQ; 乘子存在且有界 |
| Slater | 凸, 仿射等式, 存在严格可行点 | 对偶侧; 强对偶 |

**CQ 失效的两个反例**: $\min(t-1)^2$ s.t. $t^3\le0$ ($\nabla g(0)=0$, KKT 点集为空); $\min -x_1$ s.t. $x_1^2\le0$ (凸问题也失效).

**盒约束的坐标型 KKT** (HW3 Q2(c), 高频): 在 $D=[0,1]^d$ 上,

$$
\partial_if(x)\ \ge0\ (x_i=0),\qquad =0\ (0<x_i<1),\qquad \le0\ (x_i=1),
$$

且这与 VI 等价, 也与"存在 $\lambda,\rho\ge0$ 满足 $x_i$ 两端约束的 KKT"等价. **不需要 $f$ 凸**.

**乘子的意义**: 对 $g(x)\le b$ 型扰动, $\lambda_i=-\partial p^\star/\partial b_i$ (影子价格); 互补松弛 $\lambda_i g_i=0$ 说"不紧的约束不收费"; 严格互补 (主动 $\Rightarrow\lambda_i>0$) 是**额外假设**, 不是 KKT 的一部分.

### 4.5 二阶条件与"KKT 非局部极小"

**临界锥 (critical cone)** 是"一阶看起来还能动"的方向集合:

$$
\mathcal C(x^\star)=\{s:\ J_h(x^\star)s=0,\ \nabla g_i(x^\star)^Ts\le0\ (i\in\mathcal A),\ \nabla g_i(x^\star)^Ts=0\ (i\in\mathcal A,\ \lambda_i^\star>0)\}.
$$

(只有等式时 $\mathcal C=\ker J_h=T_{x^\star}$; 主动但乘子为 $0$ 的不等式只要求 $\le0$.)

**拉格朗日海森**: $H_L=\nabla^2f(x^\star)+\sum_j\nu_j\nabla^2h_j(x^\star)+\sum_i\lambda_i\nabla^2g_i(x^\star)$.

| 条件 | 假设 | 结论 |
|---|---|---|
| 二阶必要 (SONC) | KKT 成立, LICQ, $s^TH_Ls\ge0$ 对一切 $s\in\mathcal C$ | 只是必要; 不满足 $\Rightarrow$ 不是局部极小 |
| 二阶充分 (SOSC) | KKT 成立, LICQ, $s^TH_Ls>0$ 对一切 $0\ne s\in\mathcal C$ | 严格局部极小 |

**只对 $\mathcal C$ 检验**: 法向分量被约束钉死, 对全空间验会误判 (例: 圆上的点, 径向二阶导为负也不算问题).

**判"某 KKT 点不是局部极小"的两条路** (考场上挑便宜的那条):

1. **沿可行曲线**: 参数化可行集 (弧/线), 把目标写成一元函数 $\phi(t)$, 看 $\phi'$ 与 $\phi''$ 在端点处的符号;
2. **构造更小值**: 直接给出一列趋于该点的可行点, 目标严格更小.

**HW3 Q3(c) 的完整模板**: 可行弧 $x(t)=(t,\sqrt{2-t^2},t)$, $t\in[1,\sqrt2]$; 目标 $\phi(t)=\dfrac{10t^2}{1+t^2}+2-t^2$; $\phi'(t)=2t\bigl(\frac{10}{(1+t^2)^2}-1\bigr)>0$, 故 $t<\sqrt2$ 时 $\phi(t)<\phi(\sqrt2)$ —— $(\sqrt2,0,\sqrt2)$ 是 KKT 但**不是**局部极小. 等价的二阶写法: 沿 $x_2$ 方向的约化二阶导 $=2\cdot\frac{df}{du}\big|_{u=0}=-\frac29<0$ (其中 $u=x_2^2$).

**另一个高频点 (Tut6 Q3)**: 约束 $x_1^2\le0$ 一类"平方约束"在最优点的梯度为零, LICQ 失效; 此时**不能**用 KKT 必要性, 只能直接分析 (可行集退化成一条线/一个点).

### 4.6 对偶

**拉格朗日对偶函数**: $q(\lambda,\nu)=\inf_x L(x,\lambda,\nu)=\inf_x\bigl\{f(x)+\lambda^Tg(x)+\nu^Th(x)\bigr\}$, $\lambda\ge0$.

**对偶问题**: $\max_{\lambda\ge0,\nu}q(\lambda,\nu)$; 记 $d^\star$ 为其最优值.

| 结论 | 假设 | 内容 |
|---|---|---|
| 凹性 | 无 | $q$ 是 $(\lambda,\nu)$ 的凹函数 (仿射族的逐点下确界); 但可在最优点不可微 |
| 弱对偶 | 原可行 $x$, $\lambda\ge0$ | $q(\lambda,\nu)\le d^\star\le p^\star\le f(x)$ |
| 强对偶 | 凸 + Slater (凸 $f,g_i$, 仿射 $h$, 严格可行点, $p^\star$ 有限) | $d^\star=p^\star$, 且对偶最优被某个 $(\lambda^\star,\nu^\star)$ 取到 |
| 互补 | 强对偶 + 最优对 | $\lambda_i^\star g_i(x^\star)=0$; KKT 成立 |

**求 $q$ 的三套动作** (按顺序试):

1. **配方** (目标二次 + 约束仿射): $L=\tfrac12x^THx+c(\lambda,\nu)^Tx+\text{const}$, $H\succ0$ $\Rightarrow$ $x^\star=-H^{-1}c$, $q=-\tfrac12c^TH^{-1}c+\text{const}$;
2. **逐坐标/分块**: $L$ 对 $x$ 可分时逐块求 $\inf$; 出现 $\inf_t\{at+b\}$ 时只有 $a=0$ 才有限;
3. **判断无界**: 若某方向上 $L\to-\infty$, 则 $q(\lambda,\nu)=-\infty$ —— 这类 $(\lambda,\nu)$ 在对偶问题里自动被淘汰 (常给出"$\lambda$ 必须满足某等式"的约束).

**对偶的三种用途**:

- **给下界**: 任取 $\lambda\ge0$, 算出的 $q$ 就是 $p^\star$ 的下界 (弱对偶, 不需要凸性);
- **证书**: 若 $q(\lambda,\nu)=f(x)$ 且 $x$ 可行, 则 $x$ 全局最优, $(\lambda,\nu)$ 对偶最优 —— **注意**: 四条件 KKT 本身只是把"$x$ 是 $L$ 的全局极小"写成有限条件; 凸性才保证"平稳 $\Rightarrow$ $L$ 全局极小". 非凸时 KKT 点可以很糟 (HW3 Q3(c));
- **灵敏度**: 凸 + 可微时 $\dfrac{\partial p^\star}{\partial b_i}=-\lambda_i^\star$ (把 $g_i\le b_i$ 看作参数), 即影子价格.

**间隙 (duality gap) 的两个层次**:

- **非凸**可以出现 $p^\star>d^\star$; 凸性不足以保证强对偶;
- **凸但 Slater 失效**也可能出问题 (值间隙的经典例子见 Boyd §5.1.4: $\min e^{-x}$ s.t. $x^2/y\le0$, $y>0$, 得 $p^\star=1$, $d^\star=0$); 课件不给数值反例, 考试只需会**验证 Slater**: $f,g_i$ 凸, $h$ 仿射, $p^\star$ 有限, 且存在 $\bar x$ 使**每条** $g_i(\bar x)<0$、$h(\bar x)=0$.

**SVM 作为对偶的样板** (Lec03 C.4):

$$
\text{原: }\min\tfrac12\lVert x\rVert^2\ \text{s.t. }y_ia_i^Tx\ge1
\quad\Longrightarrow\quad
\text{对偶: }\max_{\alpha\ge0}\ -\tfrac12\Bigl\lVert\sum_i\alpha_iy_ia_i\Bigr\rVert^2+\sum_i\alpha_i\ \text{s.t. }\sum_i\alpha_iy_i=0 .
$$

KKT 给出 $x^\star=\sum_i\alpha_i^\star y_ia_i$; 互补松弛 $\alpha_i^\star(y_ia_i^Tx^\star-1)=0$ $\Rightarrow$ $\alpha_i^\star>0$ 的样本就是**支持向量**.

### 4.7 惩罚, 障碍, 增广拉格朗日, 精确惩罚

**二次惩罚 (quadratic penalty)**: $Q_\rho(x)=f(x)+\dfrac\rho2\lVert h(x)\rVert^2$ (不等式用 $\frac\rho2\sum(\max\{0,g_i\})^2$).

| 事实 | 内容 |
|---|---|
| 极限 | $\rho_k\to\infty$, 子问题取到全局极小且迭代有界 $\Rightarrow$ $h(x_k)\to0$, $f(x_k)\to f^\star$ (不等式则 $\max\{0,g\}\to0$) |
| 不精确 | **有限** $\rho$ 一般不可行; 违反量 $\sim C/\rho$ |
| 病态 | $\nabla^2Q_\rho=\nabla^2f+\rho J_h^TJ_h$: 法向特征值 $\sim\rho$, 切向不动 $\Rightarrow$ $\kappa\sim\rho$ |
| 课程算例 | $f=\frac12((x_1-2)^2+x_2^2)$, $h=x_1$: $\nabla^2Q_\rho=\operatorname{diag}(1+\rho,1)$, $\kappa=1+\rho$, $\lvert h(x_\rho)\rvert=\dfrac{2}{1+\rho}$ |

**对数障碍 (logarithmic barrier)**: $B_\mu(x)=f(x)-\mu\sum_i\log(-g_i(x))$, $\mu\downarrow0$; 保持**严格内点**, 沿中心路径 (central path) 逼近; 屏障项让边界处梯度爆炸, 条件数同样随 $\mu\downarrow0$ 变坏; 只处理不等式 (等式仍用 Lagrange/ALM).

**增广拉格朗日 (ALM, augmented Lagrangian)**:

$$
L_\rho(x,\nu)=f(x)+\nu^Th(x)+\frac\rho2\lVert h(x)\rVert^2,\qquad
\nu_{k+1}=\nu_k+\rho\,h(x_{k+1}) .
$$

| 结论 | 假设 | 内容 |
|---|---|---|
| 精确性 (无凸性) | $z\in\arg\min_xL_\rho(\cdot,\nu)$ 且 $h(z)=0$ | $z$ 是原问题**全局**极小 (可行点上 $L_\rho=f$, 且 $L_\rho\ge L$) |
| 全局收敛 | $f$ 凸 $C^1$, $h(x)=Bx-c$, 存在 KKT 对, 内层精确 | $\lVert h(x_k)\rVert\to0$, $f(x_k)\to f^\star$ ($\rho$ 可固定) |
| 局部收敛 | LICQ + 二阶充分, $\rho$ 够大, $\nu_0$ 够近, 内层取靠近 $x^\star$ 的局部极小 | $(x_k,\nu_k)\to(x^\star,\nu^\star)$ |
| 停机 | 内层近似 | 同时看 $\lVert h\rVert$ (可行性) 与 $\lVert\nabla f+J_h^T\nu\rVert$ (平稳性); 内层精确时平稳自动为 0 |

**为什么 ALM 比纯惩罚好**: 乘子吸收掉 $1/\rho$ 的违反量, 使 $\rho$ 不必 $\to\infty$; 有限 $\rho$ 就能精确.

**绝对值精确惩罚 (exact $\ell_1$ penalty)**: $P_\rho(x)=f(x)+\rho\sum_j\lvert h_j(x)\rvert$.

- **假设**: 存在对偶最优 $\nu^\star$ 且 **无对偶间隙** ($q(\nu^\star)=f(x^\star)$); $\rho>\lVert\nu^\star\rVert_\infty$;
- **结论**: $\arg\min P_\rho=$ 原问题的全局极小集;
- **注**: $\rho=\lVert\nu^\star\rVert_\infty$ 一般**不够** (边界情形会漏掉); 无对偶间隙是非凸时也需要的假设.

**ALM 三步算例** (讲义 D.10, 直接照抄就能拿分): $f=\frac12\bigl((x_1-2)^2+x_2^2\bigr)$, $h=x_1$, $\rho=1$, $\nu_0=0$:

$$
x_1=\Bigl(\frac{2-\nu_0}{1+\rho},0\Bigr)=(1,0),\ \nu_1=0+1\cdot1=1;\quad
x_2=\Bigl(\tfrac12,0\Bigr),\ \nu_2=\tfrac32;\quad
x_3=\Bigl(\tfrac14,0\Bigr),\ \nu_3=\tfrac74 .
$$

($x_k\to(0,0)$, $\nu_k\to2$ —— 后者正是约束 $x_1=0$ 的影子价格.)

### 4.8 Projected Newton

**更新**: $x_{k+1}=\arg\min_{z\in C}\bigl\{\nabla f(x_k)^T(z-x_k)+\tfrac12(z-x_k)^TH_k(z-x_k)\bigr\}$, $H_k=\nabla^2f(x_k)$.

| 结论 | 假设 | 内容 |
|---|---|---|
| 模型 VI | $H_k\succ0$, $C$ 闭凸 | $y=x_{k+1}\iff\bigl(\nabla f(x_k)+H_k(y-x_k)\bigr)^T(v-y)\ge0\ \forall v\in C$ |
| 不动点 | 同上, $f$ $\mu$-强凸 | $x_{k+1}=x_k\iff x_k=x^\star$ |
| 误差界 | $H_k\succeq\mu I$ | $\lVert e_{k+1}\rVert\le\lVert H_k^{-1}\rVert\,\lVert H_ke_k-\nabla f(x_k)+\nabla f(x^\star)\rVert$ |
| 二次收敛 | 再加海森 $\rho$-Lipschitz | $\lVert e_{k+1}\rVert\le\frac{\rho}{2\mu}\lVert e_k\rVert^2$; 半径 $r=\mu/\rho$ |

**两个必须记住的差别** (HW3 Q5(a)):

1. **模型极小 $\ne$ Newton 步再投影**: $P_C\bigl(x-H^{-1}\nabla f(x)\bigr)$ 可能停在一个**伪不动点** (例中卡在 $(1,1)$, 而真极小是 $(1,2)$);
2. **误差界里不能设 $\nabla f(x^\star)=0$**: $x^\star$ 可能在边界上 (例中 $\nabla f(1,2)=(-2,0)\ne0$).

---

### 4.9 三个完整例题 (照着背流程)

#### 例 1: 等式约束 + 二阶分类

$\min f=x_1+x_2$ s.t. $h=x_1^2+x_2^2-1=0$.

1. **LICQ**: $\nabla h=(2x_1,2x_2)\ne0$ 在圆上 $\Rightarrow$ 处处正则;
2. **Lagrange**: $(1,1)+\nu(2x_1,2x_2)=0$ $\Rightarrow$ $x_1=x_2=-\frac{1}{2\nu}$, 结合 $h=0$ 得 $x=\pm\bigl(\frac{1}{\sqrt2},\frac{1}{\sqrt2}\bigr)$, $\nu=\mp\frac{\sqrt2}{2}$;
3. **值**: $f=\pm\sqrt2$;
4. **二阶**: $H_L=2\nu I$, 切空间 $T=\{s:x^Ts=0\}=\operatorname{span}\{(1,-1)\}$;
   在 $x=\bigl(\frac{1}{\sqrt2},\frac{1}{\sqrt2}\bigr)$ 处 $\nu=-\frac{\sqrt2}{2}$, $s^TH_Ls=-\sqrt2<0$ $\Rightarrow$ 不是局部极小 (是最大值);
   在 $x=-\bigl(\frac{1}{\sqrt2},\frac{1}{\sqrt2}\bigr)$ 处 $s^TH_Ls=\sqrt2>0$ $\Rightarrow$ 严格局部极小;
5. **全局**: 可行集紧 + 只有两个临界点 $\Rightarrow$ 全局极小 $=-\bigl(\frac{1}{\sqrt2},\frac{1}{\sqrt2}\bigr)$, $f^\star=-\sqrt2$.

**要点**: 等式题的三件套 = Lagrange + 切空间二阶 + "紧集比较值".

#### 例 2: 对偶全流程 (QP)

$\min\frac12\lVert x\rVert^2$ s.t. $x_1+x_2\ge1$.

1. **写标准形**: $g=1-x_1-x_2\le0$; $L=\frac12\lVert x\rVert^2+\lambda(1-x_1-x_2)$, $\lambda\ge0$;
2. **求 $q$**: $\partial_{x_i}L=x_i-\lambda=0$ $\Rightarrow$ $x_i=\lambda$; 代回
   $$q(\lambda)=\tfrac12\cdot2\lambda^2+\lambda-2\lambda^2=\lambda-\lambda^2;$$
3. **对偶问题**: $\max_{\lambda\ge0}(\lambda-\lambda^2)$; 顶点 $\lambda^\star=\frac12$, $q^\star=\frac14$;
4. **强对偶**: $f,g$ 凸, $h$ 无, 取 $\bar x=(0,0)$: $g(\bar x)=1>0$ ✗ —— 换 $\bar x=(2,2)$: $g=-3<0$ ✓ 严格可行, Slater 成立 $\Rightarrow$ $d^\star=p^\star$;
5. **回代**: $x^\star=(\frac12,\frac12)$, $f^\star=\frac14=q^\star$ ✓
6. **灵敏度**: $x_1+x_2\ge b$ 时 $p^\star(b)=b^2/4$, $\frac{dp^\star}{db}=\frac b2\big|_{b=1}=\frac12=\lambda^\star$ ✓

**要点**: 配方 → $q$ → 对偶 → Slater → 回代 → 影子价格, 六步一条龙.

#### 例 3: 精确惩罚的 $\rho$ 阈值

$\min\frac12x^2$ s.t. $h=x-1=0$; 原解 $x^\star=1$, $f^\star=\frac12$, 乘子 $\nu^\star=f'(x^\star)/h'(x^\star)=1$.

精确 $\ell_1$ 惩罚 $P_\rho(x)=\frac12x^2+\rho\lvert x-1\rvert$:

- 若 $x<1$: $P_\rho=\frac12x^2+\rho(1-x)$, 驻点 $x=\rho$; 该驻点落在 $x<1$ 需 $\rho<1$;
- 若 $x\ge1$: $P_\rho=\frac12x^2+\rho(x-1)$, 驻点 $x=-\rho<0$ 不可行, 故最小在 $x=1$, 值 $\frac12$;
- 比较: $\rho<1$ 时 $P_\rho(\rho)=\rho-\frac{\rho^2}{2}<\frac12$ $\Rightarrow$ 最优是 $x=\rho\ne1$ (**不可行**), 惩罚不精确;
- $\rho>1$ 时 $\rho-\frac{\rho^2}{2}>\frac12$ $\Rightarrow$ 最优回到 $x=1$ ✓; $\rho=1$ 时驻点恰与可行点重合, 本例仍精确, 但**一般**定理只保证严格大于阈值 (取等时可能失效, 见 Tut8)

**要点**: 阈值 $\rho>\lVert\nu^\star\rVert_\infty=1$; 定理只保证**严格大于**阈值, 取等时需单独论证 (Tut8 有取等失效的例子).

---

## 5. 概念辨析 (判断/选择的高频陷阱)

| # | 容易混淆的一对 | 正确关系 | 反例 / 记号 |
|---|---|---|---|
| 1 | 驻点 vs 极小点 | 极小 $\Rightarrow$ 驻点; 逆不成立 | 鞍点 $f=x_1^2-x_2^2$ |
| 2 | 局部极小 vs 全局极小 | 全局 $\Rightarrow$ 局部; 逆不成立 | 双井 $f=t^4-t^2$ |
| 3 | KKT 必要 vs 充分 | 必要需 CQ; 充分需凸性; 两者都不是无条件 | Q3(c) 的 $x_B$ 是 KKT 非局部极小 |
| 4 | 凸 / 严格凸 / 强凸 | 强凸 $\Rightarrow$ 严格 $\Rightarrow$ 凸; 逆均不成立 | $e^t$ 严格不强; $t^4$ 严格不强 |
| 5 | $L$-光滑 vs 海森 Lipschitz | 后者 $\Rightarrow$ 前者; 反之不然 | $L$-光滑只控一阶 |
| 6 | VI vs KKT | 凸集上 VI $\iff$ 投影不动点; 加 CQ 才 $\iff$ KKT | 无 CQ 时 VI 有解但无乘子 |
| 7 | 可行方向 vs 切向量 | 切向量不必可行 (弯曲边界) | 单位圆盘边界上的切向 (Tut5) |
| 8 | 投影 vs prox | prox 是"函数 + 二次"的极小; 指示函数时退化为投影 | $\operatorname{prox}_{\alpha\delta_C}=P_C$ (Lec04) |
| 9 | 梯度映射 vs 梯度 | 无约束时 $G_\alpha=\nabla f$; 有约束时 $G_\alpha=0$ 才是 VI | $\lVert G_\alpha\rVert$ 是"约束版平稳残差" |
| 10 | 主动约束 vs 乘子 $>0$ | 主动 $\not\Rightarrow$ 乘子 $>0$; 严格互补是额外假设 | $\min t^2$ s.t. $t\ge0$ 在 $0$ 处 $\lambda=0$ |
| 11 | LICQ vs MFCQ vs Slater | LICQ $\Rightarrow$ MFCQ $\Rightarrow$ 乘子存在; Slater 走对偶 | Slater 不蕴含 LICQ, 反之亦然 |
| 12 | 弱对偶 vs 强对偶 | 弱对偶无条件; 强对偶要凸 + Slater | 非凸可出间隙 |
| 13 | 二次惩罚 vs 精确惩罚 | 前者 $\rho\to\infty$ 才可行; 后者有限 $\rho$ 即可 | $\rho>\lVert\nu^\star\rVert_\infty$ |
| 14 | 惩罚 vs 障碍 | 惩罚从外部逼近 (可不可行); 障碍从内部逼近 (必须严格可行) | 等式不适合障碍 |
| 15 | 对偶函数凹 vs 原问题凸 | 无关: $q$ 永远凹 | $q$ 在最优点可不可微 |
| 16 | 有限终止 vs 收敛 | Armijo 回溯**有限步**接受; 迭代本身是渐近收敛 | 别把"有限终止"写成"有限步到最优" |
| 17 | $O(1/k)$ / 线性 / 二次 | 依次需要: $L$-光滑+凸 / +强凸 / +海森 Lipschitz | 牛顿是局部二次, 不是全局 |
| 18 | 非扩张 vs 保平均 | 非扩张成立, 保平均**不**成立 | $C=[0,1]$, $u=0,v=2$ |
| 19 | 模型极小 vs Newton 步投影 | 二者不同; 后者可卡在非最优点 | HW3 Q5(a) |
| 20 | 互补松弛 vs 严格互补 | 前者是 KKT 的一部分; 后者是附加假设 | $\lambda_ig_i=0$ vs 主动 $\Rightarrow\lambda_i>0$ |

**判断题的三条元规则**:

1. **看到"一定/必/等价"就想反例** (一维 + 一条约束通常够);
2. **看到"局部 $\Rightarrow$ 全局"就想凸性, 看到"KKT $\Rightarrow$ 极小"就想到边界/非凸**;
3. **看到"$\Rightarrow$"被反过来用** (如 LICQ 失效 $\Rightarrow$ 无乘子; 非扩张 $\Rightarrow$ 保平均) 基本都错.

## 6. 解题 playbook (12 类)

> 每类给「识别信号 → 标准步骤 → 模板句 → 易错」. 考场上先认题型, 再套步骤, 最后写一句模板句收尾.

### 6.1 判凸性 / 强凸性

**信号**: "is $f$ convex / strongly convex"; 或需要"凸 + KKT ⇒ 全局".

**步骤**:

1. 写 $\nabla f$, $\nabla^2f$; 若 $f$ 是分段/复合, 按 §2.4 的运算表拆;
2. 判 $\nabla^2f\succeq0$ (顺序主子式/特征值/配方); 判 $\succeq\mu I$ 就减 $\mu I$ 再判;
3. 反例优先: 找一条方向 $v$ 使 $v^T\nabla^2fv<0$, 或两点违反正割不等式.

**模板句**: "$\nabla^2f(x)=\dots$, 其顺序主子式为 $\dots>0$, 故 $\nabla^2f\succ0$, $f$ 严格凸 (且 $\lambda_{\min}$-强凸)."

**易错**: $\nabla^2f\succeq0$ 只给凸, 不给严格凸; 非凸也可在某个集合上限制后凸 (HW3 Q4).

### 6.2 求无约束极小

**信号**: "find the global minimizer", $C=\mathbb R^d$.

**步骤**: 解 $\nabla f=0$ → 对每个候选查二阶或凸性 → 用强制性/紧性说存在 → 若边界型 ($C$ 有界) 直接比较.

**模板句**: "$\nabla f(x^\star)=0$ 且 $\nabla^2f(x^\star)\succ0$, 故 $x^\star$ 是严格局部极小; 又 $f$ 凸 (或 $f$ 强制), 故它是唯一全局极小."

### 6.3 求投影 $P_C(u)$

**信号**: 给集合与点, 求投影或验证某点是投影.

**步骤**:

1. **先判 $u\in C$** —— 是则 $P_C(u)=u$, 结束;
2. 按形状选闭式 (§4.2 表); 单纯形要排序求 $\tau$; 盒是逐坐标截断;
3. 用 VI 验一次: $(u-z)^T(v-z)\le0$ 对所有 $v\in C$ (通常只需要"$u-z$ 是法向 + $z\in C$").

**模板句**: "Since $u\notin C$, write $z=u-ta$ and impose $a^Tz=b$: $t=(a^Tu-b)/\lVert a\rVert^2$, hence $P_C(u)=u-\frac{a^Tu-b}{\lVert a\rVert^2}a$."

**易错**: 超平面要单独判 $a^Tu=b$ (在面上则不动, 否则必落到面上; 别按半空间写"$\le$ 就不动"); 单纯形漏了"检查 $u_{(r)}>\tau\ge u_{(r+1)}$".

### 6.4 解 KKT (三种场景)

**信号**: "find all KKT points / solve".

**场景 A: 一般非线性不等式** — 枚举主动集 $2^m$ 支: 每支令 $g_i=0\ (i\in A)$、$\lambda_i=0\ (i\notin A)$, 解 $\nabla f+\sum_{i\in A}\lambda_i\nabla g_i=0$ + 等式; 回查可行性、$\lambda\ge0$、$g_i<0\ (i\notin A)$.

**场景 B: 盒约束** — 逐坐标三分 ($\partial_if\ge0/=0/\le0$), 或直接 VI 验证; 乘子取 $|\partial_if|$ 在端点.

**场景 C: 只有等式** — Lagrange: $\nabla f+J_h^T\nu=0$ + $h=0$; 乘子唯一由 LICQ 保证.

**模板句**: "Enumerating the active sets: (i) $A=\varnothing$: $\nabla f=0$ gives $\dots$, infeasible; (ii) $A=\{1\}$: $\dots$, $\lambda_1=\dots\ge0$; hence the only KKT point is $\dots$."

**易错**: 漏"空主动集"支; 把"不主动"写成 $g_i\le0$ (应为 $<0$); 忘了 $\lambda\ge0$ 的回查.

### 6.5 验证 LICQ / 判 CQ 失效

**信号**: "verify LICQ at every feasible point"; 或要用 KKT 必要性.

**步骤**:

1. 写全部 $\nabla g_i$ (主动的) 与 $\nabla h_j$;
2. 按主动集分类 (通常 2–3 类), 每类取一个可行点算秩;
3. 结论: 秩 = 约束个数 $\Rightarrow$ LICQ; 若某点两个梯度成比例或为零 $\Rightarrow$ 失效, 此时**只能**说"不能用 KKT 必要性", 不能推出"不是极小".

**模板句**: "At a feasible point with $A(x)=\{i\}$, the gradients $\nabla g_i,\nabla h_j$ are linearly independent (rank $=k$); since the inequalities cannot be simultaneously active, LICQ holds everywhere."

**易错**: 只验"全主动"或"全不主动"; 用"LICQ 失效"当"无乘子"的证明.

### 6.6 判 KKT 点是否 (局部) 极小

**信号**: "determine whether every KKT point is a local minimizer".

**步骤**:

1. 找一条**可行曲线**穿过该点 (弧/线段参数化);
2. 把目标写成一元 $\phi(t)$, 看 $\phi'$ 与 $\phi''$;
3. $\phi'$ 变号 (从负到正) $\Rightarrow$ 局部极小; $\phi''<0$ 且 $\phi'=0$ $\Rightarrow$ 不是; 或给"邻域内更小值"的点列.

**模板句**: "Along the feasible arc $x(t)=(t,\sqrt{2-t^2},t)$, $1\le t\le\sqrt2$, the objective is $\phi(t)=\dots$ with $\phi'(t)>0$; hence points with $t<\sqrt2$ arbitrarily close to $\sqrt2$ have strictly smaller values, so this KKT point is not a local minimizer."

**易错**: 只比较函数值 (要说明"任意近"); 忘了 KKT 点可以是**局部极大**或鞍点.

### 6.7 证收敛率

**信号**: "prove $O(1/N)$ / linear / quadratic".

**步骤** (固定套路):

1. 写出**一步下降**: 下降引理 (无约束) 或投影下降引理 (PGD);
2. 若是 $O(1/N)$: 对 $k$ 求和 (望远镜), 用下界 $F\ge F_{\inf}$, 再"最小值 $\le$ 平均";
3. 若是线性: 用强凸把 $\lVert\nabla f\rVert^2$ 换成 $f-f^\star$ (间隙界), 得 $f_{k+1}-f^\star\le(1-\mu/L)(f_k-f^\star)$, 归纳;
4. 若是二次: 两个 VI 夹出 $\lVert e_{k+1}\rVert\le\lVert H^{-1}\rVert\lVert H e_k-\nabla f+\nabla f^\star\rVert$, 再用 FTC + Hessian Lipschitz.

**模板句**: "Summing $F(x_k)-F(x_{k+1})\ge\alpha(1-\alpha L/2)\lVert G_\alpha(x_k)\rVert^2$ over $k<N$ and using $F\ge F_{\inf}$ gives $\min_{k<N}\lVert G_\alpha\rVert^2\le B/N$."

**易错**: 忘 $0<\alpha<2/L$ 的正性; 非凸时写 $f-f^\star$ 的率; 二次收敛忘了"$x^\star$ 可在边界".

### 6.8 求对偶函数 / 对偶问题

**信号**: "derive the dual function / dual problem".

**步骤**: 写 $L$ → 对 $x$ 求 $\inf$ (配方/逐坐标/判断 $-\infty$) → 得 $q(\lambda,\nu)$ → 写 $\max q$ s.t. $\lambda\ge0$ → (可选) 用 Slater 说强对偶.

**模板句**: "For fixed $\lambda\ge0$, $L(x,\lambda)=\dots$ is a convex quadratic in $x$ with minimizer $x(\lambda)=\dots$; substituting gives $q(\lambda)=\dots$, so the dual problem is $\max_{\lambda\ge0}q(\lambda)$."

**易错**: $q$ 的可行域包含"使 $q=-\infty$ 的乘子" (要排除); 把 $d^\star$ 与 $p^\star$ 混; 忘了 $q$ 永远凹.

### 6.9 Slater 验证 / 强对偶

**步骤**: 检查 $f,g_i$ 凸、$h$ 仿射 → 找一个 $\bar x$: 每条 $g_i(\bar x)<0$ **且** $h(\bar x)=0$ → 引 Slater 得 $d^\star=p^\star$ 且对偶可达.

**易错**: 用 $\le0$ 当严格可行; 只有一条约束也不必构造复杂点 (常取 $2\bar x$ 类缩放).

### 6.10 惩罚 / ALM 一步

**步骤**: 写 $L_\rho$ → 解 $\nabla_xL_\rho=0$ (二次就配方/直接求) → 更新 $\nu_+=\nu+\rho h(x_+)$ → 必要时迭代 2–3 步 → 报 $\lVert h\rVert$ 与 $f$.

**模板句**: "With $\rho=1$ and $\nu_0=0$, $\nabla_xL_\rho=0$ gives $x_1=(1,0)$; then $\nu_1=\nu_0+\rho h(x_1)=1$, and repeating gives $x_k\to(0,0)$, $\nu_k\to2$."

**易错**: 忘记 $\nu$ 是**向量**更新; 把 $\rho$ 固定当成"惩罚无效"; 混淆 $Q_\rho$ 与 $L_\rho$.

### 6.11 精确惩罚的 $\rho$ 阈值

**步骤**: 求对偶最优 $\nu^\star$ → 取 $\rho>\lVert\nu^\star\rVert_\infty$ → 引定理得 $\arg\min P_\rho=$ 原极小集; 若 $\rho=\lVert\nu^\star\rVert_\infty$, 说明"可能不够"并给反例/说明.

**易错**: 忘了"无对偶间隙"假设; 把 $\ell_1$ 的阈值写成 $\lVert\nu^\star\rVert_2$.

### 6.12 Projected Newton 数值 + 误差界

**步骤**: 算 $\nabla f(x_0)$, $H_0$, 解 $H_0p=-\nabla f(x_0)$ → 得 Newton 点 → 投影 $\tilde x_1$ → **再**解模型 (1) 得 $x_1$ → 比较 $f$ → 说"重复 $P_C(x-H^{-1}\nabla f)$ 会卡住"; 理论部分用 §4.8 的 VI/误差界.

**易错**: 把 $\tilde x_1$ 当 $x_1$; 模型极小当成"投影后的 Newton 点"; 误差界里设 $\nabla f(x^\star)=0$.

---

## 7. 代数变形技巧库

> 每条: 什么时候用 / 怎么变 / 一个例子. 这些是"看懂答案"和"自己写出答案"之间的桥.

**T1. 平方展开与分配.** $\lVert a\pm b\rVert^2=\lVert a\rVert^2\pm2a^Tb+\lVert b\rVert^2$. 用途: 一切误差界; 把 $2a^Tb$ 留在中间, 其余进范数.

**T2. 交叉项吸收 (Young).** $2a^Tb\le\varepsilon\lVert a\rVert^2+\frac1\varepsilon\lVert b\rVert^2$. 用途: 证非扩张、证稳定性、把"混合项"变成两个平方.

**T3. 配平方 (二次型).** $L=\tfrac12x^THx+c^Tx+\text{const}$ ($H\succ0$): $L=\tfrac12(x+H^{-1}c)^TH(x+H^{-1}c)-\tfrac12c^TH^{-1}c+\text{const}$. 用途: 对偶函数、模型极小、强凸下界.

**T4. $2\times2$ 逆与特征值.** 逆 $=\frac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$; $\lambda=\frac{\operatorname{tr}\pm\sqrt{\operatorname{tr}^2-4\det}}{2}$. 用途: 牛顿步、海森判定.

**T5. 补一个 $\frac\mu2\lVert x\rVert^2$.** 证强凸: 令 $g(x)=f(x)-\frac\mu2\lVert x\rVert^2$, 证 $g$ 凸 (即 $\nabla^2f\succeq\mu I$). 用途: 强凸判定的标准动作.

**T6. 望远镜求和.** $\sum_{k<N}(a_k-a_{k+1})=a_0-a_N\le a_0-\inf$. 用途: GD/PGD 的 $O(1/N)$; 只需"一步下降 + 下界".

**T7. 归纳法证线性收敛.** 由 $e_{k+1}\le\rho e_k$ 得 $e_k\le\rho^ke_0$; 若 $\rho=1-\mu/L$, 需 $\log(1/\rho)\approx\mu/L$. 用途: 强凸 GD.

**T8. 两个 VI 相加.** 非扩张/误差界的标准动作: 两个投影刻画各取对方为测试点, 相加后交叉项抵消. 用途: 非扩张、Projected Newton 的 $\lVert e_{k+1}\rVert$ 界.

**T9. 切空间消元.** 有等式时把方向限制在 $\ker J_h$: 参数化 $s=Zt$ ($Z$ 的列是核的基), 或直接用 $\nabla h_j^Ts=0$ 消去一个坐标. 用途: 二阶条件、Lagrange.

**T10. 互补分支枚举.** 每条不等式两支: $\lambda_i=0$ 或 $g_i=0$; $m$ 条最多 $2^m$ 支; 先丢不可行支, 再解线性/非线性方程, 最后查 $\lambda\ge0$. 用途: KKT 全解.

**T11. 盒坐标三分.** 在 $[0,1]^d$ 上: 下端 $\partial_if\ge0$, 上端 $\partial_if\le0$, 内部 $\partial_if=0$; 端点乘子 $=\lvert\partial_if\rvert$. 用途: HW3 Q2, 各种盒约束题.

**T12. 对偶逐坐标 $\inf$.** $L$ 对 $x$ 可分时, 逐坐标解 $\inf_{x_i}\{\cdot\}$; 一维 $\inf_t\{at+b\}$ 只在 $a=0$ 时有限, 否则 $-\infty$ (给出对偶约束). 用途: Lasso/SVM 类对偶.

**T13. 指示函数与 prox 位移.** $\operatorname{prox}_{\alpha\delta_C}(z)=P_C(z)$; 一般地 $x=\operatorname{prox}_{\alpha f}(z)\iff z\in x+\alpha\partial f(x)$ (即 $z-x\in\alpha\partial f(x)$). 用途: 非光滑 (Final) 与"投影是 prox 特例"的辨析.

**T14. 水位法 (simplex $\tau$).** 降序 $u_{(1)}\ge\cdots$, 试 $r$, $\tau=\bigl(\sum_{i\le r}u_{(i)}-1\bigr)/r$, 检查 $u_{(r)}>\tau\ge u_{(r+1)}$. 用途: 概率单纯形投影, 对偶的 $\alpha\ge0,\ 1^T\alpha=1$.

**T15. 反例构造三件套.** (i) **一维**: 一个变量 + 一条约束, 画图就能编; (ii) **退化**: 令 $\nabla g=0$ 或两约束梯度成比例; (iii) **非凸**: 取不定海森 (如 $\operatorname{diag}(1,-1)$) 或三次项.

**T16. 单调性替代求导.** 在整块区域上 $\partial_if>0$ ($<0$) $\Rightarrow$ 最优必贴下界 (上界); 例 HW3 Q2: $\partial_2f\ge1>0$ $\Rightarrow$ $x_2=0$. 用途: 免解 KKT 直接定主动集.

**T17. 约化二阶导.** 沿可行曲线 $x(t)$ 把 $f$ 写成 $\phi(t)$, 则 $\phi''=\dot x^TH_L\dot x$ (在 $t=0$ 处); 符号决定二阶条件. 用途: 判 KKT 非局部极小.

**T18. ALM 平稳自动清零.** 若 $x_+$ 精确极小化 $L_\rho(\cdot,\nu)$, 则 $\nabla f+J_h^T(\nu+\rho h)=0$; 令 $\nu_+=\nu+\rho h$ 即平稳成立, 只需追 $\lVert h\rVert$. 用途: 停机判据、证明里的"乘子更新"合法性.

---

## 8. 公式卡 (抄进 A4 的部分)

| 主题 | 必须写下的式子 |
|---|---|
| 投影刻画 | $z=P_C(u)\iff(u-z)^T(v-z)\le0\ \forall v\in C$ |
| 投影闭式 | 超平面/半空间: $u-\frac{a^Tu-b}{\lVert a\rVert^2}a$; 球: $u/\lVert u\rVert$; 盒: 截断; 单纯形: $(u-\tau)_+$ |
| 非扩张 | $\lVert P_C(u)-P_C(v)\rVert\le\lVert u-v\rVert$ |
| VI | 局部极小 $\Rightarrow\nabla f^T(v-x^\star)\ge0$; 凸时充分 |
| VI ⟺ 投影 | $x=P_C(x-\alpha\nabla f(x))\ \forall\alpha>0$ |
| 梯度映射 | $G_\alpha=\frac1\alpha(x-P_C(x-\alpha\nabla f))$, $x_{k+1}=x_k-\alpha G_\alpha$ |
| PGD 下降 | $f(x_{k+1})\le f(x_k)-\alpha(1-\frac{\alpha L}{2})\lVert G_\alpha\rVert^2$ |
| PGD 率 | $\min_{k<N}\lVert G_\alpha\rVert^2\le\frac{F(x_0)-F_{\inf}}{\alpha(1-\alpha L/2)N}$ |
| Tut6 求和 | $f(x_{k+1})-f(y)\le\frac L2(\lVert x_k-y\rVert^2-\lVert x_{k+1}-y\rVert^2)$, $\alpha=1/L$ |
| KKT | $\nabla f+\sum\lambda_i\nabla g_i+\sum\nu_j\nabla h_j=0$; $g\le0$; $h=0$; $\lambda\ge0$; $\lambda_ig_i=0$ |
| LICQ | $\{\nabla g_i\}_{i\in A}\cup\{\nabla h_j\}$ 线性无关 |
| 乘子唯一 | 固定 KKT 点 + LICQ $\Rightarrow$ 乘子唯一 |
| KKT 充分 | $f,g_i$ 凸, $h$ 仿射, KKT $\Rightarrow$ 全局极小 |
| 盒 KKT | $\partial_if\ge0$ (下端), $=0$ (内部), $\le0$ (上端) |
| 对偶 | $q=\inf_xL$; $q\le d^\star\le p^\star\le f(x)$ |
| Slater | 凸 + 仿射 $h$ + 严格可行点 $\Rightarrow$ $d^\star=p^\star$ 且可达 |
| 影子价格 | $\partial p^\star/\partial b_i=-\lambda_i^\star$ |
| 二次惩罚 | $Q_\rho=f+\frac\rho2\lVert h\rVert^2$; $\nabla^2Q_\rho=\nabla^2f+\rho J_h^TJ_h$; $\kappa\sim\rho$ |
| ALM | $L_\rho=f+\nu^Th+\frac\rho2\lVert h\rVert^2$; $\nu_+=\nu+\rho h$ |
| 精惩罚阈值 | $\rho>\lVert\nu^\star\rVert_\infty$ |
| 强凸间隙 | $f-f^\star\le\frac{1}{2\mu}\lVert\nabla f\rVert^2$; $\lVert\nabla f\rVert\ge\mu\lVert x-x^\star\rVert$ |
| GD 三率 | $O(1/k)$ (非凸 $\min\lVert\nabla f\rVert^2$); $O(1/k)$ 凸; $(1-\mu/L)^k$ 强凸 |
| 牛顿 | $Hp=-g$; 二次型一步; $\lVert e_{k+1}\rVert\le\frac{\rho}{2\mu}\lVert e_k\rVert^2$ |
| Armijo | $f(x+\alpha p)\le f(x)+c_A\alpha\nabla f^Tp$ |
| 精确线搜索 | $\alpha^\star=\frac{g^Tg}{g^TQg}$ (二次型 + GD) |
| Projected Newton | 模型 VI; $K=\rho/(2\mu)$; $r=\mu/\rho$; 误差界含 $\nabla f(x^\star)$ |

---

## 9. 易错清单 + 50 分钟策略

**20 条易错** (考前逐条自问"我会不会犯"):

1. 驻点当极小; 2. KKT 当极小; 3. 局部当全局; 4. 凸当强凸; 5. 非扩张当保平均;
6. 切向量当可行方向; 7. 投影忘判 $u\in C$; 8. 超平面投影忘"必在边界";
9. 盒 KKT 忘 $\ge0/\le0$ 方向; 10. 主动集漏"空集"支; 11. 乘子漏回查 $\lambda\ge0$;
12. 用 LICQ 失效推"无乘子"; 13. 忘 $\alpha<2/L$; 14. 非凸写 $f-f^\star=O(1/k)$;
15. 对偶忘 $q$ 的 $-\infty$ 情形; 16. Slater 用 $\le$ 当严格; 17. 有限 $\rho$ 声称可行;
18. 精确惩罚忘"无间隙"假设; 19. Projected Newton 把 $\tilde x_1$ 当 $x_1$;
20. 误差界里设 $\nabla f(x^\star)=0$.

**50 分钟分配**:

| 时段 | 做什么 |
|---|---|
| 0–5 min | 通读全卷, 标出"送分题" (投影/坐标 KKT/一步 PGD) 与"证明题" |
| 5–35 min | 先做会算的 (分值/时间比高); 证明题按 §6.7 的固定套路写"第一步 + 求和/归纳" |
| 35–45 min | 补证明细节; 每个 KKT 点回查可行性/乘子符号/互补 |
| 45–50 min | 检查: 是否每个结论都写了"为什么"; 是否漏了"所有 KKT 点"里的某个主动集 |

**A4 排版建议** (三栏):

- 左栏: 投影闭式 + VI + 梯度映射 + PGD;
- 中栏: KKT 四条件 + LICQ + 盒 KKT + 二阶;
- 右栏: 对偶 + 惩罚/ALM + 公式率表 + 三条判断元规则.

---

## 10. 自测 (限时 25 分钟)

> 先遮住答案. 每题想"我会怎么写", 而不是"我知道答案".

**Q1 (T/F ×6, 各 1 分)**:

(a) $A\subseteq B$ 闭凸 $\Rightarrow P_A(P_B(u))=P_A(u)$;
(b) 投影非扩张 $\Rightarrow$ 保平均;
(c) 主动约束的乘子必 $>0$;
(d) 凸问题中 KKT 点必是全局极小;
(e) PGD 取 $\alpha=2/L$ 仍严格下降;
(f) LICQ 失效 $\Rightarrow$ 不存在乘子.

**Q2 (3 分)**: 求 $u=(0.2,0.3,0.4)$ 到概率单纯形 $\Delta_3=\{x\ge0,\ 1^Tx=1\}$ 的投影.

**Q3 (4 分)**: 解 $\min x_1^2+x_2^2$ s.t. $x_1+x_2\ge1$, 并给出乘子.

**Q4 (4 分)**: 对 $\min\frac12x^2$ s.t. $x\ge1$, 求对偶函数 $q(\lambda)$、对偶最优 $\lambda^\star$, 验证强对偶.

**Q5 (3 分)**: $C=[0,1]$, $f(x)=(x-2)^2$, $x_0=0$, $\alpha=1/2$: 算 $x_1, x_2$; 是否收敛到极小?

**Q6 (4 分)**: 写出 PGD 的 $O(1/N)$ 界 (含 $B$ 的表达式) 与成立条件.

**Q7 (4 分)**: $f(t)=t^3-3t$, $C=[-2,2]$. 求全部 KKT 点; 判断哪些是局部极小.

**Q8 (4 分)**: $\min\frac12((x_1-2)^2+x_2^2)$ s.t. $x_1=0$: 取 $\rho=1,\nu_0=0$, 做一步 ALM, 给出 $x_1,\nu_1$.

---

**答案要点**:

**A1**: (a) **假** (HW3 反例: 射线/上半平面, $(1/2,1/2)\ne(1,1)$); (b) **假** ($C=[0,1],u=0,v=2$); (c) **假** ($\min t^2$ s.t. $t\ge0$ 在 $0$ 处 $\lambda=0$); (d) **真** (B.11: $f,g$ 凸, $h$ 仿射); (e) **假** (系数 $1-\alpha L/2=0$, 只能说不增); (f) **假** (只说明不能用必要性).

**A2**: 降序 $0.4\ge0.3\ge0.2$; $r=3$: $\tau=\frac{0.9-1}{3}=-\frac1{30}$; 三个坐标都 $>0$, 且 $u_{(3)}=0.2>-\frac1{30}$ ✓ 故 $x=(0.2+\frac1{30},\,0.3+\frac1{30},\,0.4+\frac1{30})\approx(0.2333,0.3333,0.4333)$.

**A3**: $g=1-x_1-x_2\le0$; KKT: $(2x_1,2x_2)+\lambda(-1,-1)=0\Rightarrow x_1=x_2=\frac\lambda2$; 主动 $x_1+x_2=1$ $\Rightarrow$ $x=(\frac12,\frac12)$, $\lambda=1\ge0$; $f^\star=\frac12$.

**A4**: $L=\frac12x^2+\lambda(1-x)$; $\inf_x$: $x=\lambda$, $q(\lambda)=\lambda-\frac12\lambda^2$; $\lambda^\star=1$, $q=1/2=p^\star$ ($x^\star=1$), 强对偶成立.

**A5**: $\nabla f(0)=-4$; $0-\frac12(-4)=2$; $P_C(2)=1$ $\Rightarrow$ $x_1=1$, $f=1$; 下一步 $\nabla f(1)=-2$, $1+1=2\to1$: **停在 $x=1$**, 而 $x=1$ 正是 $[0,1]$ 上的极小点 ($f'<0$ 在 $[0,1]$), 故收敛 (一步到位).

**A6**: 条件: $F$ $L$-光滑、在闭凸 $D$ 上有下界、$0<\alpha<2/L$; 结论 $\min_{k<N}\lVert G_\alpha(x_k)\rVert^2\le B/N$, $B=\frac{F(x_0)-\inf_DF}{\alpha(1-\alpha L/2)}$.

**A7**: $f'=3t^2-3$, 驻点 $t=\pm1$ (都在内部, $\lambda=0$, 故是 KKT). 边界: $t=2$ 处 $f'(2)=9$, 上界约束要求 $f'+\lambda=0\Rightarrow\lambda=-9<0$, **不是** KKT; $t=-2$ 处下界约束 $f'-\mu=0\Rightarrow\mu=f'(-2)=9\ge0$ ✓ 是 KKT. 故 KKT 点: $t=-2,-1,1$. 值: $f(-2)=-2$, $f(-1)=2$, $f(1)=-2$, $f(2)=2$. **局部极小**: $t=-2$ (端点, 且向左不可行、向右 $f$ 上升) 与 $t=1$ ($f''=6>0$); **不是局部极小**: $t=-1$ ($f''=-6<0$, 局部极大). 全局极小: $t=-2$ 与 $t=1$, 值 $-2$.

**A8**: $L_1=\frac12((x_1-2)^2+x_2^2)+\nu x_1+\frac12x_1^2$; $\partial_{x_1}$: $(x_1-2)+\nu+x_1=0\Rightarrow x_1=\frac{2-\nu}{2}=1$ ($\nu_0=0$); $x_2=0$; $\nu_1=\nu_0+\rho h(x_1)=0+1\cdot1=1$.

---

## 11. 真题索引与 Final 衔接

| 材料 | 题目 | 考点 | 本手册 |
|---|---|---|---|
| Tut5 | Q1 | 可行方向 / 非扩张 / VI 充分性 / 保平均 | §4.1–4.2, §5 |
| Tut5 | Q2 | 多面体二次: 主动集 / 可行方向 / FOC | §6.4 |
| Tut5 | Q3 | 半空间投影刻画 | §4.2, §6.3 |
| Tut5 | Q4 | 切向/法向扰动与非扩张 | §4.1, §4.2 |
| Tut6 | Q1 | PGD 不动点 / 下降 / $O(1/k)$ | §4.3 |
| Tut6 | Q2 | 单纯形二次 KKT / 唯一极小 | §4.4, §6.4 |
| Tut6 | Q3 | 圆约束切空间 / 平方约束破坏 LICQ | §4.5, §6.5 |
| Tut7 | Q1 | 非线性不等式 KKT / 全体主动集 | §6.4 |
| Tut7 | Q2 | 对偶函数推导 / 弱对偶认证 | §4.6, §6.8 |
| Tut8 | Q1 | 二次规划强对偶 / 恢复原解 | §4.6 |
| Tut8 | Q2 | exact ALM ($\rho=2$) | §4.7, §6.10 |
| HW2 | Q1–Q5 | Newton / Armijo / inexact Newton | §3.4–3.5 |
| HW3 | Q1 | T/F: 投影 / 乘子 / LICQ / $g^3$ | §4.2, §4.4, §5 |
| HW3 | Q2 | 盒 $[0,1]^2$ 二次 + 坐标 KKT | §4.4, §6.4 |
| HW3 | Q3 | 圆 + 等式 (+不等式) / Lagrange / 非局部极小 | §4.4–4.5, §6.6 |
| HW3 | Q4 | 超平面 PGD + 梯度映射 $O(1/N)$ | §4.3, §6.7 |
| HW3 | Q5 | Projected Newton | §4.8, §6.12 |
| Test1 | 全部 | 无约束 (Lec01–02) | §3 |

**Final 衔接 (12-16, 12:00–14:00 前后)**: Final 会再加 **nonsmooth** (Lec04: subgradient / subdifferential / prox / ISTA) 与 **stochastic** (Lec05: SGD / momentum / 自适应). 本手册的 §2 (范数/矩阵/微分), §3 (光滑与速率), §4.1–4.3 (VI/投影/梯度映射) 在非光滑里几乎原样复用 (把 $\nabla f$ 换成 $\partial f$, 投影换成 prox). 具体见 `Lec/Lec04 nonsmooth slides 讲义.md` 与 `题集/题集04 nonsmooth.md`.


