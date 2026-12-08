# Assignment 3 — 逐题详细解析

- **来源**: `assignment/Assignment03.pdf` (3 页) + `assignment/Assignment03 official solution.pdf` (11 页)
- **课程**: MATH3900 Optimization for AI and Data Analytics, Lexiao Lai
- **Due**: 2026-11-11 23:59 (Gradescope); 100 pts; 必须附 AI-use declaration (缺则扣 50)
- **对应讲次**: Lec03 Constrained (投影 / VI / KKT / LICQ / PGD / projected Newton); 前置 Lec01–Lec02
- **分工**: `解答.md` = 可交的英文答案; **本文件 = 中文解析** (为什么这样做, 易错在哪, 可以怎么推广)
- **记号**: 范数一律 $\lVert\cdot\rVert$ 为欧氏范数 (向量) 与诱导算子范数 (矩阵); $\lambda$ 给不等式, $\nu$ 给等式; 主动集 $\mathcal A(x)=\{i:g_i(x)=0\}$

> **更正提示 (2026-12-01)**: 官方解 Q1(a) 为 **False** (反例见 §1(a)). 早期本地 `解答.md` / `手抄.md` / `cheatsheet.md` / `题集03 constrained.md` 把它写成 True 且证明有漏洞, 现已一并更正. 本文件以官方解为基准, 但每步都重新验算过, 并把官方解省略的细节补全.

---

## 0. 全卷地图

### 0.1 题目分布

| 题 | 主题 | 考点 | 对应讲义 | 分值 | 难度 |
|---|---|---|---|---|---|
| 1(a) | 嵌套投影 | 投影刻画 + 反例设计 | Lec03-A | 4 | 中 (易误判) |
| 1(b) | 射线上的投影 | VI 齐次性 | Lec03-A | 4 | 易 |
| 1(c) | 主动约束乘子 | 补松弛, 退化 | Lec03-B | 4 | 易 |
| 1(d) | LICQ ⇒ 乘子唯一 | 线性方程组 + 列满秩 | Lec03-B | 4 | 易 |
| 1(e) | $g\le0$ 换成 $g^3\le0$ | 可行集不变 ≠ KKT 点集不变 | Lec03-B | 4 | 中 |
| 2 | $[0,1]^2$ 上二次 | 强凸 / 边界 / KKT / 盒 VI | Lec03-A/B | 20 | 易–中 |
| 3(a) | 圆 + 线性等式 | 紧性 / Lagrange / 候选穷举 | Lec03-B | 8 | 中 |
| 3(b) | 再加不等式 | LICQ 分类 / KKT 全解 | Lec03-B | 8 | 中–难 |
| 3(c) | 全局 vs 局部 | KKT 只是候选 | Lec03-B | 4 | 中 |
| 4(a) | 非凸二次在超平面 | 限制后强凸 / 投影公式 | Lec03-A, Lec02 | 6 | 易 |
| 4(b) | PGD 两步 | 手算 + 投影 | Lec03-A | 6 | 易 |
| 4(c) | 梯度映射 $O(1/N)$ | 下降引理 + 望远镜求和 | Lec03-A | 8 | 中 |
| 5(a) | 投影 Newton 数值 | 模型极小 vs Newton 步投影 | Lec03-A | 6 | 中 (概念陷阱) |
| 5(b) | VI 刻画 | 模型凸 + FONC; 不动点 ⇔ 最优 | Lec03-A | 6 | 中 |
| 5(c) | 误差界 | 两个 VI 夹逼 + 算子范数 | Lec03-A | 4 | 中 |
| 5(d) | 局部二次收敛 | 积分余项 + Lipschitz Hessian | Lec02/03 | 4 | 难 |

### 0.2 全卷其实只用七个工具

1. **投影刻画** (projection characterization): $z=P_C(u)\iff (u-z)^T(v-z)\le0\ \forall v\in C$ (C 非空闭凸).
2. **凸集上的一阶 VI** (variational inequality): $x^\star$ 局部极小 $\Rightarrow\nabla f(x^\star)^T(v-x^\star)\ge0\ \forall v\in C$; 再加 $f$ 凸则为全局极小 (且充分).
3. **KKT 四条件**: 平稳 / 原可行 / $\lambda\ge0$ / 互补松弛; 局部极小 + LICQ $\Rightarrow$ 存在乘子.
4. **LICQ**: 主动不等式梯度 + 全部等式梯度线性无关.
5. **强凸** ($\mu$-strongly convex): $\nabla^2f\succeq\mu I$ 或 $f(v)\ge f(x)+\nabla f(x)^T(v-x)+\frac\mu2\lVert v-x\rVert^2$ $\Rightarrow$ 极小唯一, 且一阶条件即最优性.
6. **$L$-光滑下降引理** (descent lemma): $F(y)\le F(x)+\nabla F(x)^T(y-x)+\frac L2\lVert y-x\rVert^2$.
7. **二次模型的 VI 刻画**: $y=\arg\min_{z\in C}\{\nabla f(x)^T(z-x)+\frac12(z-x)^TH(z-x)\}$ $\iff$ $(\nabla f(x)+H(y-x))^T(v-y)\ge0\ \forall v\in C$.

第 1 题考 1–4 的**边界情形** (什么时候不能乱用), 第 2、3 题考 1–5 的**计算**, 第 4、5 题考 6–7 的**证明**.

### 0.3 三条贯穿全卷的"陷阱"

| 陷阱 | 表现 | 出现在 |
|---|---|---|
| 把"必要"当"充分" | KKT 点 $\ne$ 局部极小; 主动 $\ne$ 乘子 $>0$ | 1(c), 3(c) |
| 把"可行集相同"当"问题相同" | $g^3\le0$ 保可行集但毁掉 CQ | 1(e) |
| 把"投影/最优性"在错误的集合上使用 | $P_A\circ P_B\ne P_A$; $\nabla f(x^\star)\ne0$ | 1(a), 5(c) |

---

## 1. True / False

### 1(a) 嵌套投影 $P_A(P_B(u))=P_A(u)$ —— **False**

**命题**: $A\subseteq B\subseteq\mathbb R^d$ 非空闭凸, 则对一切 $u$ 有 $P_A(P_B(u))=P_A(u)$.

**判断**: 假.

#### 为什么极易误判为真

三个"看着很对"的直觉, 每一个都差半步:

1. "先投到 $B$ 已经很接近 $A$ 了, 再投到 $A$ 不该改变结果." — 但 $P_B(u)$ 只保证在 $B$ 中最近, 不保证在 $A$ 中最近; 它在 $A$ 里的最近点可能是另一个点.
2. "把 $B$ 的投影不等式用到 $A$ 上: $(u-z)^T(a-z)\le0$ 对 $a\in A$ 成立." — 这步没问题, 但由此只能得到 $\lVert u-a\rVert^2\ge\lVert u-z\rVert^2+\lVert z-a\rVert^2$, 是**下界**; 而 $\lVert u-P_A(P_B(u))\rVert^2$ 也有一个下界, 两个下界之间无法比较大小. 常见伪证明就是把这两个下界当成同一个量.
3. "投影是压缩的 (非扩张), 嵌套集合投影应该单调." — 非扩张是 $\lVert P_A(u)-P_A(v)\rVert\le\lVert u-v\rVert$, 对"复合"没有任何控制.

#### 反例 (官方解) 及逐步验证

取

$$
A=\{(t,t)^T:t\ge0\},\qquad B=\{(x_1,x_2)^T:x_2\ge0\},\qquad u=(2,-1)^T .
$$

**第一步: 可行性.** $A$ 是射线 (闭凸非空), $B$ 是上半平面 (闭凸非空), 且 $(t,t)\in B$ 对一切 $t\ge0$, 故 $A\subseteq B$ ✓

**第二步: $P_B(u)$.** 上半平面的投影只改第二坐标: 因为 $u_2=-1<0$, 所以

$$
P_B(u)=(2,0)^T .
$$

(检验: $u-P_B(u)=(0,-1)^T$, 是 $B$ 在 $(2,0)$ 处外法向 $-\mathbf e_2$ 的非负倍数, 满足 VI.)

**第三步: $P_A(u)$.** 对 $t\ge0$ 极小化

$$
\lVert u-(t,t)\rVert^2=(t-2)^2+(t+1)^2=2t^2-2t+5 .
$$

导数 $4t-2$, 驻点 $t=1/2\ge0$ (在约束内), 二阶导 $4>0$, 故

$$
P_A(u)=\Bigl(\tfrac12,\tfrac12\Bigr)^T .
$$

**第四步: $P_A(P_B(u))$.** 对 $t\ge0$ 极小化

$$
\lVert (2,0)-(t,t)\rVert^2=(t-2)^2+t^2=2t^2-4t+4 .
$$

导数 $4t-4$, 驻点 $t=1\ge0$, 故

$$
P_A(P_B(u))=(1,1)^T .
$$

**结论**: $(1/2,1/2)^T\ne(1,1)^T$, 命题为假 ✓ 顺带验证一下"离谁更近": $\lVert u-(1/2,1/2)\rVert^2=4.5<5=\lVert u-(1,1)\rVert^2$, 可见先投 $B$ 反而把点推**远**了.

#### 反例是怎么想出来的 (可复用的设计思路)

想让 $P_A\circ P_B\ne P_A$, 就要让"投到 $B$"把 $u$ 推向 $A$ 的**错误一侧**:

1. 取 $B$ 为半空间 (投影只压平一个坐标, 好算);
2. 取 $A$ 为 $B$ 边界上的一条射线 (一维, 投影化为一元二次, 好算);
3. 让 $u$ 落在 $B$ 外, 并且它在 $B$ 上的投影落在射线的"延长线一侧", 这样再投到 $A$ 会沿射线滑回原点方向.

一般地, 只要 $P_B(u)\notin A$, 且 $P_A$ 在 $P_B(u)$ 处"起作用", 就有机会失败.

#### 什么时候命题为真 (值得记住的三个充分条件)

| 条件 | 理由 |
|---|---|
| $u\in B$ | 此时 $P_B(u)=u$, 两边都等于 $P_A(u)$ |
| $P_B(u)\in A$ | $P_B(u)$ 是 $B$ 中离 $u$ 最近的点, 而 $A\subseteq B$, 故它也是 $A$ 中最近的; 于是 $P_A(u)=P_B(u)$, 且 $P_A(P_B(u))=P_B(u)$ |
| $A=B$ | 投影幂等 $P_A\circ P_A=P_A$ |

**真正恒成立的嵌套性质**只有**幂等**: $P_A(P_A(u))=P_A(u)$ (因为 $P_A(u)\in A$). 记这一条, 不要记错成 $P_A\circ P_B=P_A$.

#### 交稿要点 (English)

> False. Take $A=\{(t,t):t\ge0\}$, $B=\{x_2\ge0\}$, $u=(2,-1)$. Then $P_B(u)=(2,0)$, $P_A(P_B(u))=(1,1)$, but $P_A(u)=(1/2,1/2)$. The nested identity only gives lower bounds and cannot compare $\lVert u-a\rVert$ with $\lVert u-P_A(P_B(u))\rVert$.

---

### 1(b) 射线上的投影 $P_C(z+t(u-z))=z$ ($t\ge0$) —— **True**

**命题**: $C$ 非空闭凸, $z=P_C(u)$, 则对一切 $t\ge0$, $P_C\bigl(z+t(u-z)\bigr)=z$.

**判断**: 真.

**证明**: 由投影刻画, $z=P_C(u)$ 等价于

$$
(u-z)^T(v-z)\le0\qquad\forall v\in C . \tag{$\ast$}
$$

对 $t\ge0$ 令 $w=z+t(u-z)$. 则 $w-z=t(u-z)$, 于是对任意 $v\in C$,

$$
(w-z)^T(v-z)=t\,(u-z)^T(v-z)\le0 ,
$$

其中非负性用了 $t\ge0$, 不等式用了 $(\ast)$. 由刻画 (充分性) 得 $z=P_C(w)$ ✓

**几何解读**: $(\ast)$ 说明 $u-z$ 落在 $C$ 在 $z$ 处的**法锥** (normal cone) 里. 把 $u$ 沿这个法向继续往外推 ($t\ge1$) 或往回收 ($0\le t\le1$), 方向不变, 仍属于同一个法锥, 所以投影点不动. 等价说法: 投影在"法向射线"上是常值.

**为什么 $t\ge0$ 不能放宽**: 取 $C=[-1,1]$, $u=3$, 则 $z=P_C(u)=1$. 取 $t=-1$, $w=1-(3-1)=-1\in C$, 此时 $P_C(w)=-1\ne1$. 失败的原因正是上面的式子需要 $t\ge0$; $t<0$ 时 $w-z$ 掉进**相反**方向, 不再是法向.

**一个常用推论 (反向)**: 若存在 $t>0$ 使 $P_C(z+t(u-z))=z$, 则 $z=P_C(u)$. 因为把 $(\ast)$ 除以 $t>0$ 即可. 所以对 $t>0$, 这个条件是**充要**的; 只有 $t=0$ 是退化的 (任何 $z\in C$ 都满足).

#### 交稿要点 (English)

> True. The projection inequality $(u-z)^T(v-z)\le0$ is homogeneous of degree one in the direction $u-z$: for $w=z+t(u-z)$ with $t\ge0$, $(w-z)^T(v-z)=t(u-z)^T(v-z)\le0$. Hence $z=P_C(w)$ by the same characterization. Positivity of $t$ is essential.

---

### 1(c) 主动不等式乘子必 $>0$? —— **False**

**命题**: 在 KKT 三元组 $(x,\lambda,\nu)$ 处, 每个主动约束 $g_i(x)=0$ 都有 $\lambda_i>0$.

**判断**: 假.

**反例**: $\min t^2$ s.t. $g(t)=-t\le0$ (即 $t\ge0$). 最优点 $t^\star=0$, 约束主动 ($g(0)=0$).

Lagrange 函数 $L=t^2-\lambda t$, 平稳条件

$$
2t-\lambda=0\ \Longrightarrow\ \lambda=2t=0\quad(t=0).
$$

检验四条件: $g(0)=0\le0$ ✓; $\lambda=0\ge0$ ✓; $\lambda g(0)=0\cdot0=0$ ✓; 平稳 $2t-\lambda=0$ ✓. 所以 $(x,\lambda)=(0,0)$ 是合法 KKT 对, 但主动约束的乘子为 $0$ ✓

**为什么会误判**: 直觉是"约束在起作用, 所以有代价". 但乘子度量的是**约束的边际价格** $\partial p^\star/\partial b$; 当目标在最优点的梯度沿该约束方向已经开始"自己"变平时 (上例 $f'(0)=0$), 这个价格就是 $0$.

**术语**: 若主动约束的乘子全 $>0$, 称**严格互补** (strict complementarity) 成立; 否则称该点**退化** (degenerate). 严格互补是**额外假设**, 不是 KKT 的一部分. 课程里 (以及本题 3(b) 的 $(\sqrt2,0,\sqrt2)$ 处 $\lambda_2=0$) 都会遇到它.

**注意区分两件事**:
- 互补松弛 (complementary slackness): $\lambda_i g_i(x)=0$ —— 只说"非主动 $\Rightarrow\lambda_i=0$", 反方向不成立;
- 严格互补: 主动 $\Rightarrow\lambda_i>0$ —— 需要单独假设.

#### 交稿要点 (English)

> False. Minimize $t^2$ subject to $-t\le0$. At $t=0$ the constraint is active and stationarity $2t-\lambda=0$ forces $\lambda=0$. All KKT conditions hold, yet the active multiplier is not strictly positive: complementary slackness only forces $\lambda_i g_i=0$.

---

### 1(d) LICQ ⇒ 乘子唯一 —— **True**

**命题**: 目标与约束连续可微; 若在某个固定 KKT 点处 LICQ 成立, 则其 KKT 乘子唯一.

**判断**: 真.

**证明** (纯线性代数): 固定 $x$, 设 $(\lambda,\nu)$ 与 $(\tilde\lambda,\tilde\nu)$ 是两组乘子.

*第一步: 非主动乘子被互补松弛钉死.* 若 $g_i(x)<0$, 则 $\lambda_i=\tilde\lambda_i=0$. 所以只需比较主动集 $\mathcal A(x)$ 上的分量.

*第二步: 相减.* 平稳条件为

$$
\nabla f(x)+\sum_{i\in\mathcal A(x)}\lambda_i\nabla g_i(x)+\sum_j\nu_j\nabla h_j(x)=0 ,
$$

对方程同样成立. 两式相减:

$$
\sum_{i\in\mathcal A(x)}(\lambda_i-\tilde\lambda_i)\nabla g_i(x)+\sum_j(\nu_j-\tilde\nu_j)\nabla h_j(x)=0 . \tag{$\ast\ast$}
$$

*第三步: LICQ 收尾.* $(\ast\ast)$ 是这些梯度的一个线性组合等于 $0$, 而 LICQ 恰好说这组向量 (主动不等式梯度 + 全部等式梯度) 线性无关. 于是所有系数为零:

$$
\lambda_i=\tilde\lambda_i\ (i\in\mathcal A),\qquad \nu_j=\tilde\nu_j , \qquad \lambda_i=\tilde\lambda_i=0\ (i\notin\mathcal A).
$$

两组乘子完全相同 ✓

**要点提示**: 证的是"**至多一个**", 存在性来自"$x$ 已是 KKT 点"这一前提. 所以 LICQ 本身**不**保证乘子存在 (它只是让"乘子存在"从"可能"变成"唯一"), 也不保证 $x$ 是最优.

**反向不成立** (常见追问): "乘子唯一"推不出 LICQ, 二者不是等价关系; 但一个更好记的事实是 **LICQ 失效时乘子可能不唯一**, 例如

$$
\min t\quad\text{s.t.}\quad t\le0,\ 2t\le0 ,
$$

最优点 $t=0$ 处两条约束梯度都指向 $+1$ (线性相关, LICQ 失效), 平稳条件 $1+\lambda_1+2\lambda_2=0$ 有**无穷多**解 $\lambda_1=1-2\lambda_2$, $\lambda_2\in[0,1/2]$: 乘子不唯一.

#### 交稿要点 (English)

> True. Subtract the two stationarity equations: the difference is a linear combination of the active constraint gradients that vanishes. LICQ makes these gradients linearly independent, so every coefficient — and hence every multiplier — is zero, i.e. the two multiplier vectors coincide. Note the claim is uniqueness, not existence.

---

### 1(e) $g\le0$ 换成 $g^3\le0$ 保 KKT 点集? —— **False**

**命题**: 目标与约束连续可微; 把某个不等式 $g(x)\le0$ 换成 $g(x)^3\le0$, 其余不变, 则 KKT 点集不变.

**判断**: 假.

**第一层: 可行集确实不变.** $t\mapsto t^3$ 严格递增且保号, 所以

$$
g(x)^3\le0\iff g(x)\le0 .
$$

这正是陷阱所在: **可行集相同, 问题的最优解相同, 但"一阶条件"变了.**

**第二层: 梯度变了.** 链式法则

$$
\nabla\bigl(g^3\bigr)(x)=3g(x)^2\nabla g(x) ,
$$

在 $g(x)=0$ 处**等于零** (只要 $d\ge1$). 于是新问题在原来的边界点上根本没有能"顶住" $\nabla f$ 的方向.

**反例** (官方解): $\min (t-1)^2$ s.t. $t\le0$.

- 原问题: 最优点 $t=0$ (约束主动). $f'(t)=2(t-1)$, $f'(0)=-2$; $g'(t)=1$; 平稳 $-2+\lambda\cdot1=0\Rightarrow\lambda=2\ge0$. 四条件全满足, 故 $0$ 是 KKT 点.
- 新问题: 约束 $t^3\le0$. 在 $t=0$ 处 $g'(0)=3\cdot0^2=0$, 平稳变成 $-2+\lambda\cdot0=0$, 即 $-2=0$, 矛盾. 故 $0$ **不是**新问题的 KKT 点.

**更强的事实**: 新问题在整个可行域上**没有 KKT 点**. 验证: 若 $t<0$, 由互补松弛 $\lambda=0$, 平稳给 $-2(t-1)=0\Rightarrow t=1$, 不在 $t<0$; 若 $t=0$, 上面已排除. 所以 KKT 点集为空, 而极小点 $t=0$ 存在 —— 这说明 **KKT 必要性彻底失效**, 原因是新问题在 $t=0$ 处 LICQ 失效 ($\nabla g^3(0)=0$ 落在任何集合里都线性相关).

**教训 (可考的表述)**: KKT 点集依赖**约束的写法**, 不只依赖可行集; 一阶必要条件需要 CQ, 而"把约束做单调重参数化"可以**破坏** CQ. 反之, 若换成 $g+g^3\le0$ (梯度 $1+3g^2\ge1>0$), 零点不变且 $\nabla(g+g^3)|_{g=0}=\nabla g\ne0$, 则 KKT 点集**保持**, 只是乘子按 $\lambda\mapsto\lambda/(1+3g^2)$ 重标定 (在 $g=0$ 处即 $\lambda$ 不变).

#### 交稿要点 (English)

> False. Cubing preserves the feasible set, since $t\mapsto t^3$ is strictly increasing. But $\nabla(g^3)=3g^2\nabla g$ vanishes on $\{g=0\}$, so the stationarity equation degenerates on the boundary. Counterexample: minimize $(t-1)^2$ subject to $t\le0$ has the KKT point $t=0$ with $\lambda=2$; with $t^3\le0$ the stationarity at $t=0$ reads $-2+\lambda\cdot0=0$, impossible. Constraint qualification is a property of the constraint *representation*.

---

## 2. 盒约束二次规划 ($C=[0,1]^2$)

题目: $f(x)=x_1^2+x_1x_2+x_2^2-3x_1+x_2$, $C=[0,1]^2$.

### (a) 凸性 / 梯度与海森 / 唯一全局极小

#### 1. $C$ 凸

$C=[0,1]\times[0,1]$ 是两个区间的乘积. 任取 $x,y\in C$, $\theta\in[0,1]$: 每个坐标

$$
\theta x_i+(1-\theta)y_i\in[0,1]
$$

因为区间是凸的, 故凸组合仍在 $C$ 中. (也可说: $C$ 是四个半空间 $x_i\ge0$, $x_i\le1$ 之交, 半空间凸, 交凸; 且 $C$ 有界闭, 紧.)

#### 2. 梯度与海森

$$
\nabla f(x)=\begin{pmatrix}2x_1+x_2-3\\ x_1+2x_2+1\end{pmatrix},
\qquad
\nabla^2f(x)=\begin{pmatrix}2&1\\1&2\end{pmatrix}.
$$

海森是**常矩阵**. 判正定三种等价写法 (考试任选, 但要写全):

- 顺序主子式: $2>0$, $\det=4-1=3>0$ $\Rightarrow$ 正定;
- 特征值: $\lambda=2\pm1$, 即 $1$ 与 $3$, 全正;
- 配方: $2x_1^2+2x_1x_2+2x_2^2=2\bigl(x_1+\frac{x_2}{2}\bigr)^2+\frac32x_2^2$.

于是 $f$ 是 **$1$-强凸** ($\lambda_{\min}=1$), 也就严格凸.

#### 3. 极小点的存在唯一

- 存在: $f$ 连续, $C$ 紧 $\Rightarrow$ Weierstrass;
- 唯一: 强凸 $\Rightarrow$ 严格凸 $\Rightarrow$ 极小点至多一个.

#### 4. 找极小点

**第一步: 看无约束驻点.**

$$
\begin{cases}2x_1+x_2=3\\ x_1+2x_2=-1\end{cases}
\Longrightarrow x=\Bigl(\tfrac73,-\tfrac53\Bigr)\notin C .
$$

所以极小点必在边界上 (不含驻点).

**第二步: 一个非常省事的单调性论证.** 在**整个** $C$ 上有

$$
\partial_2f(x)=x_1+2x_2+1\ge1>0 .
$$

也就是说: 只要 $x_2>0$, 沿方向 $-\mathbf e_2$ (减小 $x_2$) 走一小步仍在 $C$ 内, 且方向导数 $=-\partial_2f<0$, 函数严格下降. 故极小点**必有** $x_2=0$.

**第三步: 降到边 $x_2=0$.** 此时

$$
f(x_1,0)=x_1^2-3x_1=:\phi(x_1),\qquad \phi'(x_1)=2x_1-3\le-1<0\ (x_1\in[0,1]).
$$

$\phi$ 在 $[0,1]$ 上严格递减, 故在这条边上极小在右端点 $x_1=1$. 候选: $x^\star=(1,0)^T$.

**第四步: 用 VI 确认 (这才是"证明").** $\nabla f(x^\star)=(-1,2)^T$, 对任意 $v\in C$:

$$
\nabla f(x^\star)^T(v-x^\star)=-1\cdot(v_1-1)+2\cdot(v_2-0)=(1-v_1)+2v_2\ \ge0 ,
$$

因为 $v_1\le1$, $v_2\ge0$ ✓ 由于 $f$ 凸, 该 VI 是全局最优的充分条件, 故 $x^\star$ 是全局极小. 强凸给出唯一.

**第五步: 函数值.**

$$
f(1,0)=1+0+0-3+0=-2 .
$$

$\boxed{x^\star=(1,0)^T,\ f^\star=-2}$, 且这是唯一的全局极小点.

> **另一种确认方式 (与 Q2(c) 呼应)**: 记 $\operatorname{clip}(y)_i=\min\{1,\max\{0,y_i\}\}$. 盒约束上 $x=P_C(x-\alpha\nabla f(x))$ 即"截断梯度"不动点; 在 $x^\star=(1,0)$ 处 $\nabla f=(-1,2)$, 取小 $\alpha$ 得 $x-\alpha\nabla f=(1+\alpha,-2\alpha)$, 截断后回到 $(1,0)$ ✓

#### 交稿要点 (English)

> $C$ is a product of intervals, hence convex (and compact). $\nabla f=(2x_1+x_2-3,\ x_1+2x_2+1)^T$, $\nabla^2f=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ with eigenvalues $1,3$, so $f$ is $1$-strongly convex and the minimizer is unique (and exists by compactness). The unconstrained stationary point $(7/3,-5/3)\notin C$. Since $\partial_2f\ge1>0$ on $C$, any minimizer has $x_2=0$; then $f(x_1,0)=x_1^2-3x_1$ is strictly decreasing on $[0,1]$, so $x_1=1$. At $x^\star=(1,0)^T$ we have $\nabla f(x^\star)=(-1,2)^T$ and $\nabla f(x^\star)^T(v-x^\star)=(1-v_1)+2v_2\ge0$ for all $v\in C$, which certifies global optimality. Hence $x^\star=(1,0)^T$, $f^\star=-2$.

### (b) 用仿射不等式改写, 求全部 KKT 点

#### 1. 改写

$$
\min\ f(x)\quad\text{s.t.}\quad g_1(x)=-x_1\le0,\ \ g_2(x)=x_1-1\le0,\ \ g_3(x)=-x_2\le0,\ \ g_4(x)=x_2-1\le0 .
$$

即 $g_{2i-1}(x)=-x_i\le0$, $g_{2i}(x)=x_i-1\le0$, $i=1,2$. 这是**四个仿射约束**, 且任意可行点处这四个梯度 $\pm\mathbf e_1,\pm\mathbf e_2$ 都线性无关 $\Rightarrow$ **LICQ 恒成立** $\Rightarrow$ 乘子唯一 (当存在时).

#### 2. KKT 系统 (用 $\lambda,\rho$ 更清楚)

对 $i=1,2$ 用乘子 $\lambda_i\ge0$ 配 $-x_i\le0$, $\rho_i\ge0$ 配 $x_i-1\le0$. 拉格朗日函数

$$
L=f-\lambda^Tx+\rho^T(x-\mathbf 1),
$$

KKT:

$$
\begin{cases}
\nabla f(x)-\lambda+\rho=0, & \text{(平稳)}\\
0\le x_i\le1, & \text{(原可行)}\\
\lambda_i,\rho_i\ge0, & \text{(对偶可行)}\\
\lambda_ix_i=0,\quad \rho_i(x_i-1)=0. & \text{(互补松弛)}
\end{cases}
$$

写成分量:

$$
\begin{cases}
2x_1+x_2-3-\lambda_1+\rho_1=0,\\
x_1+2x_2+1-\lambda_2+\rho_2=0.
\end{cases} \tag{2.1}
$$

#### 3. 解 KKT (单调性版, 推荐)

**第二分量**: 在整个 $C$ 上 $x_1+2x_2+1\ge1>0$.

- 若 $x_2>0$, 则 $\lambda_2=0$ (互补松弛), 于是 $(2.1)$ 第二式给出 $x_1+2x_2+1+\rho_2=0$, 左端 $\ge1+\rho_2>0$, **矛盾**;
- 故 $x_2=0$; 又 $x_2\ne1$, 故 $\rho_2=0$ (互补松弛). 代回第二式: $\lambda_2=x_1+2\cdot0+1=x_1+1>0$ ✓ 与 $\lambda_2x_2=0$ 相容.

**第一分量**: 若 $x_1<1$, 则 $\rho_1=0$, 第一式给出

$$
2x_1+x_2-3=\lambda_1\ge0\ \Longrightarrow\ 2x_1-3\ge0\ \Longrightarrow\ x_1\ge\tfrac32>1 ,
$$

矛盾. 故 $x_1=1$; 于是 $\lambda_1=0$ (互补松弛), 第一式给出 $\rho_1=3-2x_1-x_2=3-2-0=1>0$ ✓

**唯一 KKT 点与乘子**:

$$
x^\star=(1,0)^T,\qquad \lambda=(0,\,2)^T,\qquad \rho=(1,\,0)^T .
$$

(与 `解答.md` 里 $\mu=(0,1,2,0)$ 的写法一致: $\mu_2=\rho_1=1$, $\mu_3=\lambda_2=2$.)

#### 4. 交叉验证: 顶点 + 边枚举表

| 候选 | 位置 | $f$ | 是否 KKT |
|---|---|---:|---|
| $(0,0)$ | 顶点, $g_1,g_3$ 主动 | $0$ | 否 ($\lambda_1$ 需负) |
| $(1,0)$ | 顶点, $g_2,g_3$ 主动 | $\mathbf{-2}$ | **是** |
| $(0,1)$ | 顶点, $g_1,g_4$ 主动 | $2$ | 否 ($\lambda_1$ 需负) |
| $(1,1)$ | 顶点, $g_2,g_4$ 主动 | $1$ | 否 ($\rho_2$ 需负) |
| $x_2=0$, $0<x_1<1$ | 边内部 | $x_1^2-3x_1$ | 否 ($\partial_1f<0$) |
| $x_2=1$, $0<x_1<1$ | 边内部 | $x_1^2-2x_1+2$ | 否 |
| $x_1=0$, $0<x_2<1$ | 边内部 | $x_2^2+x_2$ | 否 ($\partial_2f>0$) |
| $x_1=1$, $0<x_2<1$ | 边内部 | $x_2^2+2x_2-2$ | 否 ($\partial_2f>0$) |
| 内部 | 驻点 | — | 驻点 $(7/3,-5/3)\notin C$ |

表与前文一致: **唯一的 KKT 点就是唯一极小点**. 这不是巧合: $f$ 凸 + 约束仿射 + LICQ $\Rightarrow$ KKT 是全局最优的**充分**条件; 而局部极小必是 KKT 点 (必要性), 强凸保证极小唯一, 故 KKT 点唯一.

#### 交稿要点 (English)

> Rewrite as $\min f$ subject to $-x_i\le0$ and $x_i-1\le0$ ($i=1,2$), with multipliers $\lambda_i,\rho_i\ge0$. KKT: $\nabla f-\lambda+\rho=0$, complementary slackness $\lambda_ix_i=\rho_i(x_i-1)=0$. Since $\partial_2f=x_1+2x_2+1>0$ on $C$, $x_2>0$ would force $\lambda_2=0$ and contradict stationarity; hence $x_2=0$, $\rho_2=0$, $\lambda_2=x_1+1$. If $x_1<1$ then $\rho_1=0$ and stationarity forces $2x_1-3\ge0$, impossible; hence $x_1=1$, $\lambda_1=0$, $\rho_1=1$. The only KKT point is $x=(1,0)^T$ with $\lambda=(0,2)^T$, $\rho=(1,0)^T$.

### (c) 盒上 VI ⟺ 坐标符号条件 ⟺ KKT

**命题**: $F:\mathbb R^d\to\mathbb R$ 连续可微, $D=[0,1]^d$. 对 $x\in D$, 以下两条等价:

$$
\text{(VI)}\quad \nabla F(x)^T(v-x)\ge0\quad\forall v\in D ;
$$

$$
\text{(KKT)}\quad \exists\lambda,\rho\ge0:\ \nabla F(x)-\lambda+\rho=0,\ \ \lambda_ix_i=0,\ \ \rho_i(x_i-1)=0 .
$$

**关键中间站 (坐标符号条件)**:

$$
\partial_iF(x)\begin{cases}
\ge0, & x_i=0,\\
=0, & 0<x_i<1,\\
\le0, & x_i=1.
\end{cases} \tag{2.2}
$$

#### 证明: (VI) $\Rightarrow$ (2.2) $\Rightarrow$ (KKT) $\Rightarrow$ (VI)

**(VI) $\Rightarrow$ (2.2).** 固定 $i$, 其余坐标冻结 (仍在 $D$ 中), 只动第 $i$ 个坐标:

- 若 $x_i=0$: 取 $v=x+s\mathbf e_i$, $s\in(0,1]$ (可行). VI 给 $s\,\partial_iF(x)\ge0$, 即 $\partial_iF(x)\ge0$.
- 若 $x_i=1$: 取 $v=x-s\mathbf e_i$, $s\in(0,1]$ (可行). VI 给 $-s\,\partial_iF(x)\ge0$, 即 $\partial_iF(x)\le0$.
- 若 $0<x_i<1$: 两个方向都可行, 得 $\partial_iF(x)\ge0$ 且 $\le0$, 故 $=0$.

这里"只动一个坐标"是合法的, 因为 $D$ 是**盒** (乘积集): 冻结其余坐标后, 第 $i$ 个方向上的可行集就是区间 $[0,1]$. 这一步如果用一般的凸集 $C$, 截线未必是区间.

**(2.2) $\Rightarrow$ (KKT). 显式构造乘子**:

$$
\lambda_i:=\begin{cases}\partial_iF(x), & x_i=0\\ 0,&\text{否则}\end{cases}
\qquad
\rho_i:=\begin{cases}-\partial_iF(x), & x_i=1\\ 0,&\text{否则}\end{cases}
$$

- 非负: 由 (2.2) 的符号条件;
- 平稳: 三种情形逐一验证 —— $x_i=0$ 时 $\partial_iF-\lambda_i+\rho_i=\partial_iF-\partial_iF+0=0$; $x_i=1$ 时 $\partial_iF-0+(-\partial_iF)=0$; 内部时 $0-0+0=0$;
- 互补松弛: $\lambda_i\ne0$ 只在 $x_i=0$, 故 $\lambda_ix_i=0$; $\rho_i\ne0$ 只在 $x_i=1$, 故 $\rho_i(x_i-1)=0$;
- 原可行: $x\in D$ 已知.

**(KKT) $\Rightarrow$ (VI).** 对任意 $v\in D$, 用平稳式 $\partial_iF=\lambda_i-\rho_i$:

$$
\nabla F(x)^T(v-x)=\sum_i(\lambda_i-\rho_i)(v_i-x_i)=\sum_i\lambda_iv_i+\sum_i\rho_i(1-v_i)\ \ge0 ,
$$

其中用了: 在 $\lambda_i\ne0$ 处 $x_i=0$ (故 $\lambda_i(v_i-x_i)=\lambda_iv_i$), 在 $\rho_i\ne0$ 处 $x_i=1$ (故 $-\rho_i(v_i-x_i)=\rho_i(1-v_i)$), 以及 $v_i\ge0$, $1-v_i\ge0$ ✓

#### 三点注解

1. **不需要 $F$ 凸.** 这是"一阶条件之间的等价", 不是"最优性". 若再加 $F$ 凸, 则两者都等价于全局最优 (这正是 Q2(b) 的情形: VI 在 $(1,0)$ 成立 $\Rightarrow$ 全局极小).
2. **几何**: (2.2) 说在盒的面上"梯度指向盒内" ($x_i=0$ 处梯度非负, 即指向 $+x_i$ 方向); 内部则梯度为零.
3. **推广**: 一般盒 $\prod_i[l_i,u_i]$ 同样成立, 只需把 $0,1$ 换成 $l_i,u_i$; 这也解释"截断梯度" $x\leftarrow\operatorname{clip}(x-\alpha\nabla F(x))$ 为什么是不动点条件 —— $G_\alpha(x)=0$ 就等价于 (VI).

#### 交稿要点 (English)

> Vary one coordinate at a time. At $x_i=0$ only increasing $v_i$ is feasible, giving $\partial_iF\ge0$; at $x_i=1$ only decreasing, giving $\partial_iF\le0$; in the interior both, giving $\partial_iF=0$. Define $\lambda_i=\partial_iF(x)$ when $x_i=0$ and $\rho_i=-\partial_iF(x)$ when $x_i=1$, zero otherwise; these are nonnegative, satisfy stationarity and complementary slackness, so KKT holds. Conversely, stationarity gives $\nabla F(x)^T(v-x)=\sum_i\lambda_iv_i+\sum_i\rho_i(1-v_i)\ge0$ for all $v\in D$. Convexity of $F$ is not needed for this equivalence of first-order conditions.

---

## 3. 圆 + 平面上的优化 (等式约束, 再加不等式)

$$
\min_{x\in\mathbb R^3}\ f(x)=\frac{10x_1^2}{1+x_1^2}+(x_1-x_3)^2+x_2^2
\quad\text{s.t.}\quad h_1(x)=x_1^2+x_2^2-2=0,\ \ h_2(x)=x_3-x_1=0 .
$$

### (a) 紧性 / 正则性 / Lagrange 求全局极小

#### 1. 可行集

$h_1=0$ 给圆柱面, $h_2=0$ 给平面 $x_3=x_1$; 交集是平面 $x_3=x_1$ 上半径为 $\sqrt2$ 的**圆**:

$$
\mathcal F=\{(x_1,x_2,x_1):x_1^2+x_2^2=2\}.
$$

- **非空**: $(0,\sqrt2,0)\in\mathcal F$;
- **闭**: 连续函数 $h_1,h_2$ 的零集之交;
- **有界**: $\lvert x_1\rvert\le\sqrt2$, $\lvert x_2\rvert\le\sqrt2$, $\lvert x_3\rvert=\lvert x_1\rvert\le\sqrt2$.

故紧, 且 $f$ 连续 $\Rightarrow$ 最小值**取到** (这一步不能省: 没有紧性就只知道"候选"而不知道"最小").

#### 2. 正则性 (LICQ for equalities: $\operatorname{rank}J_h=2$)

$$
\nabla h_1(x)=(2x_1,\,2x_2,\,0)^T,\qquad \nabla h_2(x)=(-1,\,0,\,1)^T .
$$

设 $a\nabla h_1+b\nabla h_2=0$. 第三坐标: $b\cdot1=0\Rightarrow b=0$. 于是 $a(2x_1,2x_2)=0$; 而可行点上 $x_1^2+x_2^2=2\ne0$, 故 $a=0$. 所以两梯度线性无关, 即可行集上处处 LICQ ✓ (直观: $\nabla h_2$ 有非零第三分量, 而 $\nabla h_1$ 没有.)

#### 3. Lagrange 条件

$L=f+\nu_1h_1+\nu_2h_2$. 平稳:

$$
\begin{cases}
\dfrac{20x_1}{(1+x_1^2)^2}+2(x_1-x_3)+2\nu_1x_1-\nu_2=0, & (1)\\[4pt]
2x_2(1+\nu_1)=0, & (2)\\[2pt]
-2(x_1-x_3)+\nu_2=0. & (3)
\end{cases}
$$

由可行性 $x_3=x_1$, $(3)$ 给出

$$
\nu_2=0 .
$$

于是 $(1)$ 化为 $2x_1\Bigl(\dfrac{10}{(1+x_1^2)^2}+\nu_1\Bigr)=0$, $(2)$ 化为 $x_2(1+\nu_1)=0$. 再结合 $x_1^2+x_2^2=2$ (故 $x_1,x_2$ 不同时为零).

#### 4. 分类讨论

**情形 A: $x_2=0$.** 则 $x_1=\pm\sqrt2$, $x_3=x_1$. 由 $(2)$ 无信息; $(1)$ 给

$$
2x_1\Bigl(\frac{10}{(1+2)^2}+\nu_1\Bigr)=0\ \Longrightarrow\ \nu_1=-\frac{10}{9}.
$$

值: $f=\dfrac{10\cdot2}{1+2}+0+0=\dfrac{20}{3}$.

**情形 B: $x_1=0$.** 则 $x_2=\pm\sqrt2$, $x_3=0$. 由 $(2)$: $1+\nu_1=0\Rightarrow\nu_1=-1$; $(1)$ 自动满足 ($x_1=0$ 且 $x_1-x_3=0$).

值: $f=0+0+2=2$.

**情形 C: $x_1\ne0$ 且 $x_2\ne0$.** 由 $(2)$ 得 $\nu_1=-1$; 由 $(1)$ 得 $\dfrac{10}{(1+x_1^2)^2}=1$, 即 $(1+x_1^2)^2=10$, $x_1^2=\sqrt{10}-1\approx2.162>2$, 与 $x_1^2\le2$ 矛盾. **无解.**

> 官方解用的是等价的不等式论证: $x_1^2\le2\Rightarrow(1+x_1^2)^2\le9\Rightarrow\dfrac{10}{(1+x_1^2)^2}\ge\dfrac{10}{9}>1$, 故不可能等于 $1$. 两种写法都可以.

#### 5. 结论

候选只有 $\nu=(-10/9,0)$ 的 $(\pm\sqrt2,0,\pm\sqrt2)$ (符号同取) 与 $\nu=(-1,0)$ 的 $(0,\pm\sqrt2,0)$. 比较值 $20/3$ 与 $2$:

$$
\boxed{\text{全局极小点 } (0,\sqrt2,0)^T\ \text{与}\ (0,-\sqrt2,0)^T,\qquad f^\star=2.}
$$

#### 6. 更快的"结构解" (强烈建议掌握, 也是检验答案的利器)

注意目标与约束里有大量结构: 在可行集上 $x_3=x_1$, 故 $(x_1-x_3)^2=0$; 又 $x_2^2=2-x_1^2$. 于是**目标只依赖 $s=x_1^2\in[0,2]$**:

$$
f=\frac{10s}{1+s}+2-s=:\psi(s),\qquad
\psi'(s)=\frac{10}{(1+s)^2}-1 .
$$

在 $[0,2]$ 上 $(1+s)^2\le9$, 故 $\psi'(s)\ge\dfrac{10}{9}-1=\dfrac19>0$: $\psi$ **严格递增**, 最小值在 $s=0$, 即 $x_1=0$, $f=2$ ✓

这个论证一步到位地给出全局最小 (无需枚举!), 并且顺带说明: 两个 Lagrange 候选 $20/3$ 是 $s=2$ 处的**最大值**. 考试时建议: 用结构解拿答案, 用 Lagrange 证明"没有漏掉候选" (因为紧集上的极小必是 Lagrange 点).

#### 交稿要点 (English)

> The feasible set is the circle $\{(x_1,x_2,x_1):x_1^2+x_2^2=2\}$, nonempty, closed and bounded, hence compact; $\nabla h_1=(2x_1,2x_2,0)^T$ and $\nabla h_2=(-1,0,1)^T$ are independent on it, so LICQ holds everywhere. Stationarity with $x_3=x_1$ gives $\nu_2=0$, $x_2(1+\nu_1)=0$ and $x_1(10/(1+x_1^2)^2+\nu_1)=0$. If $x_2=0$ then $x_1=\pm\sqrt2$, $\nu_1=-10/9$, $f=20/3$; if $x_1=0$ then $x_2=\pm\sqrt2$, $\nu_1=-1$, $f=2$; both nonzero would force $x_1^2=\sqrt{10}-1>2$, impossible. Hence the global minimizers are $(0,\pm\sqrt2,0)^T$ with minimum value $2$.

### (b) 加 $x_1\ge1$, $x_2\ge0$: LICQ 与全部 KKT 点

#### 1. 新可行集

写成 $g_1(x)=1-x_1\le0$, $g_2(x)=-x_2\le0$. 可行点满足 $x_3=x_1$ 且 $x_1^2+x_2^2=2$, 即**一段圆弧**:

$$
x_1\in[1,\sqrt2],\qquad x_2=\sqrt{2-x_1^2}\ge0,\qquad x_3=x_1 .
$$

端点: $x_1=1\Rightarrow(1,1,1)$; $x_1=\sqrt2\Rightarrow(\sqrt2,0,\sqrt2)$.

#### 2. LICQ 逐一检查 (按主动集分类)

- **两不等式都主动** 不可能: $x_1=1$ 且 $x_2=0$ 给 $h_1=1\ne2$ ✓
- **都不主动** ($x_1>1$, $x_2>0$): 只有等式, LICQ 由 (a) 已知 ✓
- **只有 $g_1$ 主动** ($x_1=1$, $x_2>0$): 可行性迫使 $x=(1,1,1)$, 三个梯度

$$
\nabla h_1=(2,2,0),\quad\nabla h_2=(-1,0,1),\quad\nabla g_1=(-1,0,0),
$$

  验证: 若 $a\nabla h_1+b\nabla h_2+c\nabla g_1=0$, 由第三分量得 $b=0$; 再由第二分量得 $2a=0\Rightarrow a=0$; 最后由第一分量得 $-c=0$. 故线性无关 ✓

- **只有 $g_2$ 主动** ($x_2=0$): 可行性 + $x_1\ge1$ 迫使 $x=(\sqrt2,0,\sqrt2)$, 梯度

$$
\nabla h_1=(2\sqrt2,0,0),\quad\nabla h_2=(-1,0,1),\quad\nabla g_2=(0,-1,0),
$$

  同样线性无关 ✓

故新可行集上处处 LICQ, 从而"局部极小 $\Rightarrow$ KKT" "KKT 乘子唯一" 都可用.

#### 3. KKT 系统

$L=f+\lambda_1(1-x_1)-\lambda_2x_2+\nu_1h_1+\nu_2h_2$, $\lambda_1,\lambda_2\ge0$:

$$
\begin{cases}
\dfrac{20x_1}{(1+x_1^2)^2}+2(x_1-x_3)+2\nu_1x_1-\nu_2-\lambda_1=0, & (1')\\[4pt]
2x_2(1+\nu_1)-\lambda_2=0, & (2')\\[2pt]
-2(x_1-x_3)+\nu_2=0\ \Rightarrow\ \nu_2=0, & (3')\\[2pt]
\lambda_1(1-x_1)=0,\ \ \lambda_2x_2=0. & (4')
\end{cases}
$$

#### 4. 三种情形

**情形 1: 都不主动** ($x_1>1$, $x_2>0$). 则 $\lambda_1=\lambda_2=0$, 系统退化为 (a) 的 Lagrange 系统. (a) 的候选只有 $(0,\pm\sqrt2,0)$ 与 $(\pm\sqrt2,0,\pm\sqrt2)$, 没有一个同时满足 $x_1>1$, $x_2>0$. **无 KKT 点.**

**情形 2: 只有 $g_1$ 主动**: $x=(1,1,1)$, $\lambda_2=0$.
$(2')$: $2(1+\nu_1)=0\Rightarrow\nu_1=-1$.
$(1')$: $\dfrac{20\cdot1}{4}+0+2(-1)(1)-0-\lambda_1=5-2-\lambda_1=0\Rightarrow\lambda_1=3\ge0$ ✓
$f=10/2+0+1=6$.

$$
\boxed{\lambda=(3,0)^T,\quad\nu=(-1,0)^T.}
$$

**情形 3: 只有 $g_2$ 主动**: $x=(\sqrt2,0,\sqrt2)$, $\lambda_1=0$.
$(2')$: $0-\lambda_2=0\Rightarrow\lambda_2=0$.
$(1')$: $\dfrac{20\sqrt2}{9}+0+2\nu_1\sqrt2-0-0=0\Rightarrow\nu_1=-\dfrac{10}{9}$.
$f=\dfrac{20}{3}$.

$$
\boxed{\lambda=(0,0)^T,\quad\nu=(-10/9,0)^T.}
$$

**全部 KKT 点**:

$$
x_A=(1,1,1)^T\ (\lambda=(3,0),\nu=(-1,0)),\qquad x_B=(\sqrt2,0,\sqrt2)^T\ (\lambda=(0,0),\nu=(-10/9,0)).
$$

**注意 $x_B$ 处 $\lambda_2=0$**, 而 $g_2$ ($x_2\ge0$) **是主动的** —— 这正是 Q1(c) 的实例: 主动 $\not\Rightarrow$ 乘子严格正. 原因是 $\partial_2f=2x_2=0$ 在该点也消失: 目标沿 $x_2$ 方向"一阶平坦", 约束在那里"没有价格".

#### 交稿要点 (English)

> With $g_1=1-x_1$, $g_2=-x_2$, the feasible set is the arc $x_1\in[1,\sqrt2]$, $x_2=\sqrt{2-x_1^2}$, $x_3=x_1$. The two inequalities cannot both be active; in each of the three possible active sets the active constraint gradients together with $\nabla h_1,\nabla h_2$ are linearly independent, so LICQ holds everywhere. Solving KKT: no interior point; at $x=(1,1,1)$ with $\lambda_2=0$ we get $\nu_1=-1$, $\lambda_1=3$; at $x=(\sqrt2,0,\sqrt2)$ with $\lambda_1=0$ we get $\nu_1=-10/9$, $\lambda_2=0$. These are all KKT points and multipliers.

### (c) 全局极小 / 局部极小? KKT 只是候选

#### 1. 全局极小

新可行集是 (a) 中紧集的闭子集, 非空 (含 $(1,1,1)$), 故全局极小存在; 又处处 LICQ, 故全局极小必在 (b) 的两个 KKT 点中. 比较:

$$
f(x_A)=6,\qquad f(x_B)=\frac{20}{3}\approx6.67 .
$$

故

$$
\boxed{\text{唯一全局极小点 } x^\star=(1,1,1)^T,\qquad f^\star=6.}
$$

(唯一性: 若有两个全局极小, 它们都是 KKT 点, 但两点函数值不同, 矛盾.)

#### 2. $x_B$ 不是局部极小

沿可行弧参数化:

$$
x(t)=\bigl(t,\ \sqrt{2-t^2},\ t\bigr)^T,\qquad 1\le t\le\sqrt2 ,
$$

则 $x(\sqrt2)=x_B$, 且

$$
f(x(t))=\frac{10t^2}{1+t^2}+0+(2-t^2)=:\phi(t)
$$

(因为 $(x_1-x_3)^2=0$, $x_2^2=2-t^2$). 求导:

$$
\phi'(t)=\frac{20t}{(1+t^2)^2}-2t=2t\Bigl(\frac{10}{(1+t^2)^2}-1\Bigr)>0\qquad(1\le t\le\sqrt2),
$$

因为 $(1+t^2)^2\le9<10$. 所以 $\phi$ 在 $[1,\sqrt2]$ 上**严格递增**: 对任意 $t<\sqrt2$,

$$
f(x(t))=\phi(t)<\phi(\sqrt2)=f(x_B).
$$

而 $x(t)\to x_B$ ($t\to\sqrt2^-$) 是可行点列. 故 $x_B$ 的任意邻域内都有目标值更小的可行点:

$$
\boxed{x_B=(\sqrt2,0,\sqrt2)^T \text{ 是 KKT 点, 但不是局部极小.}}
$$

#### 3. "KKT 只是候选"的三个层次 (本题的教学价值)

| 说法 | 是否成立 | 本题证据 |
|---|---|---|
| 局部极小 + CQ $\Rightarrow$ KKT | ✓ (必要) | 两个 KKT 点都由必要性给出 |
| KKT + 凸性 $\Rightarrow$ 全局极小 | 本题 $f$ 不凸 (含 $10x_1^2/(1+x_1^2)$ 与 $x_2^2$, 整体不凸) | 不能用 |
| KKT $\Rightarrow$ 局部极小 | ✗ | $x_B$ 反例 |

想从 KKT 升级到"局部极小", 需要**二阶充分条件** (SOC): 在临界锥上 $\nabla_{xx}^2L\succ0$. 这里可以用约化二阶导快速看出失败: 沿弧把 $f$ 写成 $u=x_2^2$ 的函数,

$$
f=\frac{10(2-u)}{3-u}+u\ \Longrightarrow\ \frac{df}{du}\Big|_{u=0}=1-\frac{10}{9}=-\frac19<0 ,
$$

即从 $x_B$ 出发增大 $x_2$ (沿弧) 目标**下降** (一阶导为 $0$, 因为 $\partial_2f=2x_2=0$); 而

$$
\frac{d^2}{dx_2^2}f\Big|_{x_B}=\frac{d}{dx_2}\Bigl[2x_2\frac{df}{du}\Bigr]\Big|_{x_2=0}=2\frac{df}{du}\Big|_{u=0}=-\frac29<0 ,
$$

故 SOC 失败 ✓ 这与 $\phi'>0$ 是同一件事的两种写法.

#### 交稿要点 (English)

> The feasible set is a nonempty closed subset of the compact set in (a), so a global minimizer exists and, by LICQ, must be one of the two KKT points. Values: $f(1,1,1)=6$ and $f(\sqrt2,0,\sqrt2)=20/3$, so the unique global minimizer is $(1,1,1)^T$ with value $6$. The other KKT point is not a local minimizer: along the feasible arc $x(t)=(t,\sqrt{2-t^2},t)$, $1\le t\le\sqrt2$, the objective is $\phi(t)=10t^2/(1+t^2)+2-t^2$ with $\phi'(t)=2t(10/(1+t^2)^2-1)>0$, so points with $t<\sqrt2$ arbitrarily close to $\sqrt2$ have strictly smaller values.

---

## 4. 超平面上的非凸二次 + PGD 的 $O(1/N)$

$C=\{x\in\mathbb R^2:x_1+x_2=1\}$, $f(x)=2x_1^2-\frac12x_2^2$.

### (a) 凸性 / 全局极小 / 投影公式

#### 1. $f$ 在 $\mathbb R^2$ 上不凸

$$
\nabla^2f=\begin{pmatrix}4&0\\0&-1\end{pmatrix}
$$

特征值 $4$ 与 $-1$ 异号 $\Rightarrow$ 不定 (indefinite) $\Rightarrow$ 不凸. 更强: 沿 $x_2$ 方向 $f\to-\infty$, 在 $\mathbb R^2$ 上**无下界**, 连极小都不存在. 这提醒: "非凸" 与 "在约束集上仍有唯一极小" 可以同时发生.

#### 2. 限制到 $C$ 上: 一维强凸二次

$C$ 上 $x_2=1-x_1$, 代得

$$
\psi(x_1)=f(x_1,1-x_1)=2x_1^2-\tfrac12(1-x_1)^2=\tfrac32x_1^2+x_1-\tfrac12 .
$$

$\psi''=3>0$, 严格凸; 顶点

$$
\psi'(x_1)=3x_1+1=0\ \Longrightarrow\ x_1=-\tfrac13,\qquad x_2=1+\tfrac13=\tfrac43 .
$$

值

$$
\psi\bigl(-\tfrac13\bigr)=\tfrac32\cdot\tfrac19-\tfrac13-\tfrac12=\tfrac16-\tfrac{5}{6}=-\tfrac23 .
$$

**唯一性**: $\psi$ 严格凸 $\Rightarrow$ 极小点唯一; 且 $C$ 是一维仿射集, 两个不同的极小点必对应不同的 $x_1$, 不可能. 故

$$
\boxed{x^\star=\bigl(-\tfrac13,\tfrac43\bigr)^T,\qquad f^\star=-\tfrac23.}
$$

> 值得记住的现象: $f$ 无下界 (非凸), 但**在一个仿射集上限制后**可以强凸. 第 4(b) 的 PGD 之所以收敛, 就是因为限制后强凸 (线性收敛, 远强于 $O(1/N)$).

#### 3. 投影公式 $P_C(u)$

$C$ 是法向 $a=(1,1)^T$ 的超平面 $\{a^Tx=1\}$. 对超平面有标准公式

$$
P_C(u)=u-\frac{a^Tu-1}{\lVert a\rVert^2}a=u-\frac{u_1+u_2-1}{2}\begin{pmatrix}1\\1\end{pmatrix}.
$$

**推导 (两条, 任选其一)**: 

*拉格朗日*: 极小化 $\frac12\lVert x-u\rVert^2$ s.t. $a^Tx=1$. 平稳: $x-u+\nu a=0\Rightarrow x=u-\nu a$; 代入约束 $a^Tu-2\nu=1\Rightarrow\nu=\frac{u_1+u_2-1}{2}$.

*正交分解*: $C$ 上的点 $=u$ 减去它在法向上的分量; 法向分量长度 $=\frac{a^Tu-1}{\lVert a\rVert}$.

**验证**: ① $P_C(u)\in C$: 两个坐标之和 $=(u_1-\nu)+(u_2-\nu)=u_1+u_2-2\nu=1$ ✓ ② $u-P_C(u)=\nu(1,1)^T\perp C$ ✓ 由投影刻画, 这两条就足够.

分量形式:

$$
P_C(u)=\Bigl(\frac{u_1-u_2+1}{2},\ \frac{-u_1+u_2+1}{2}\Bigr)^T .
$$

#### 交稿要点 (English)

> $\nabla^2f=\mathrm{diag}(4,-1)$ is indefinite, so $f$ is not convex on $\mathbb R^2$ (indeed unbounded below). On $C$, $x_2=1-x_1$ gives $\psi(x_1)=\frac32x_1^2+x_1-\frac12$, strictly convex with unique minimizer $x_1=-1/3$, hence $x^\star=(-1/3,4/3)^T$ and $f^\star=-2/3$. The projection onto the hyperplane $\{a^Tx=1\}$ with $a=(1,1)^T$ is $P_C(u)=u-\frac{u_1+u_2-1}{2}(1,1)^T$.

### (b) $\alpha=1/2$ 的两步 PGD

$\nabla f(x)=(4x_1,-x_2)^T$, $P_C(u)=u-\frac{u_1+u_2-1}{2}(1,1)^T$.

**第 0 步.** $x_0=(0,1)^T$, $f(x_0)=0-\frac12=-\frac12$.

**第 1 步.**

$$
\nabla f(x_0)=(0,-1)^T,\qquad u_0=x_0-\tfrac12\nabla f(x_0)=\bigl(0,\tfrac32\bigr)^T ,
$$

投影: $s=\frac{0+3/2-1}{2}=\frac14$, 故

$$
x_1=u_0-\tfrac14(1,1)^T=\Bigl(-\tfrac14,\tfrac54\Bigr)^T,\qquad
f(x_1)=2\cdot\tfrac1{16}-\tfrac12\cdot\tfrac{25}{16}=\tfrac18-\tfrac{25}{32}=-\tfrac{21}{32}.
$$

**第 2 步.**

$$
\nabla f(x_1)=\bigl(-1,-\tfrac54\bigr)^T,\qquad u_1=x_1-\tfrac12\nabla f(x_1)=\bigl(\tfrac14,\tfrac{15}{8}\bigr)^T ,
$$

投影: $s=\frac{1/4+15/8-1}{2}=\frac{9}{16}$, 故

$$
x_2=u_1-\tfrac{9}{16}(1,1)^T=\Bigl(-\tfrac{5}{16},\tfrac{21}{16}\Bigr)^T,\qquad
f(x_2)=2\cdot\tfrac{25}{256}-\tfrac12\cdot\tfrac{441}{256}=-\tfrac{341}{512}.
$$

#### 汇总表 (建议考试就用这张表)

| $k$ | $x_k$ | $\nabla f(x_k)$ | 试探点 $x_k-\frac12\nabla f(x_k)$ | $P_C(\cdot)$ | $f(x_k)$ |
|---|---|---|---|---|---|
| 0 | $(0,1)$ | $(0,-1)$ | $(0,3/2)$ | — | $-1/2=-0.5$ |
| 1 | $(-1/4,5/4)$ | $(-1,-5/4)$ | $(1/4,15/8)$ | $s=1/4$ | $-21/32\approx-0.65625$ |
| 2 | $(-5/16,21/16)$ | — | — | $s=9/16$ | $-341/512\approx-0.66602$ |

**数值走势**: $f$ 单调下降, 逼近 $f^\star=-2/3\approx-0.6667$; 点逼近 $(-1/3,4/3)=(-0.3333,1.3333)$. 两步已很接近.

#### 附: 收敛的精确结构 (不是题目要求, 但很值得看)

设 $x_k=(t_k,1-t_k)$, 把投影公式代入可得**线性递推**

$$
t_{k+1}=\frac14t_k-\frac14,\qquad\text{不动点 } t^\star=-\frac13 .
$$

误差 $e_k=t_k-t^\star$ 满足

$$
e_{k+1}=\frac14e_k\qquad\Longrightarrow\qquad e_k=\Bigl(\frac14\Bigr)^k e_0 ,
$$

即**每步误差缩小 4 倍**. 验证: $t_0=0$, $t_1=-1/4$, $t_2=-5/16=-0.3125$, 而 $t^\star=-1/3\approx-0.3333$: 误差 $1/3,\ 1/12,\ 1/48$, 公比 $1/4$ ✓

**为什么 $1/4$ 而不是 $1/2$**: 注意 PGD 与"先限制再在 $t$ 上做 GD"**不是**一回事. 后者的梯度是 $\psi'(t)=3t+1$, 步长 $1/2$ 给收缩 $|1-\frac32|=\frac12$; 而 PGD 用**完整梯度** $\nabla f$ 再投影, 等价于在 $C$ 上换了一个度量, 收缩变为 $1/4$. 这也说明: 讨论 PGD 的收敛率必须用 $\lVert G_\alpha\rVert$ (欧氏度量), 不能随手换成参数空间的导数.

#### 交稿要点 (English)

> $\nabla f=(4x_1,-x_2)^T$ and $\alpha=1/2$. From $x_0=(0,1)$: $x_0-\frac12\nabla f(x_0)=(0,3/2)$, so $x_1=P_C(0,3/2)=(-1/4,5/4)$ and $f(x_1)=-21/32$. Then $\nabla f(x_1)=(-1,-5/4)$, $x_1-\frac12\nabla f(x_1)=(1/4,15/8)$, so $x_2=P_C(1/4,15/8)=(-5/16,21/16)$ and $f(x_2)=-341/512$. The values are $f(x_0)=-1/2$, $f(x_1)=-21/32$, $f(x_2)=-341/512$.

### (c) 梯度映射的 $O(1/N)$ 界

**设定**: $D$ 非空闭凸, $F$ $L$-光滑 ($L>0$), 在 $D$ 上有下界; $0<\alpha<2/L$;

$$
x_{k+1}=P_D\bigl(x_k-\alpha\nabla F(x_k)\bigr),\qquad
G_\alpha(x):=\frac1\alpha\bigl(x-P_D(x-\alpha\nabla F(x))\bigr).
$$

**要证**:

$$
\min_{0\le k<N}\lVert G_\alpha(x_k)\rVert^2\le\frac BN,\qquad
B=\frac{F(x_0)-\inf_{D}F}{\alpha\bigl(1-\frac{\alpha L}{2}\bigr)}\ \ge0 .
$$

#### 引理 1 ($L$-光滑下降引理)

**断言**: 若 $F$ 在 $\mathbb R^d$ 上 $L$-光滑 (即 $\nabla F$ 是 $L$-Lipschitz), 则

$$
F(y)\le F(x)+\nabla F(x)^T(y-x)+\frac L2\lVert y-x\rVert^2\qquad\forall x,y .
$$

**证明**: 令 $g(t)=F(x+t(y-x))$, $t\in[0,1]$. 则 $g'(t)=\nabla F(x+t(y-x))^T(y-x)$, 且

$$
F(y)-F(x)-\nabla F(x)^T(y-x)=\int_0^1\bigl[\nabla F(x+t(y-x))-\nabla F(x)\bigr]^T(y-x)\,dt
$$

$$
\le\int_0^1\lVert\nabla F(x+t(y-x))-\nabla F(x)\rVert\,\lVert y-x\rVert\,dt
\le\int_0^1 Lt\lVert y-x\rVert^2dt=\frac L2\lVert y-x\rVert^2 . \ \blacksquare
$$

#### 引理 2 (投影不等式给出的"隐式下降")

记 $x^+=P_D(x-\alpha\nabla F(x))$, 则

$$
\nabla F(x)^T(x^+-x)\le-\frac1\alpha\lVert x^+-x\rVert^2 .
$$

**证明**: 投影刻画在 $x^+$ 处 (测试点取 $x\in D$):

$$
\bigl((x-\alpha\nabla F(x))-x^+\bigr)^T(x-x^+)\le0 .
$$

展开: $\lVert x-x^+\rVert^2-\alpha\nabla F(x)^T(x-x^+)\le0$, 即 $\nabla F(x)^T(x^+-x)\le-\frac1\alpha\lVert x^+-x\rVert^2$ $\blacksquare$

#### 主证明

由 $x^+-x=-\alpha G_\alpha(x)$, 把引理 2 代入引理 1:

$$
F(x^+)\le F(x)+\nabla F(x)^T(x^+-x)+\frac L2\lVert x^+-x\rVert^2
\le F(x)-\Bigl(\frac1\alpha-\frac L2\Bigr)\lVert x^+-x\rVert^2 .
$$

用 $\lVert x^+-x\rVert=\alpha\lVert G_\alpha(x)\rVert$ 与 $\frac1\alpha-\frac L2=\frac1\alpha\bigl(1-\frac{\alpha L}{2}\bigr)$:

$$
F(x_{k+1})\le F(x_k)-\alpha\Bigl(1-\frac{\alpha L}{2}\Bigr)\lVert G_\alpha(x_k)\rVert^2
= F(x_k)-\gamma\lVert G_\alpha(x_k)\rVert^2,\qquad \gamma:=\alpha\Bigl(1-\frac{\alpha L}{2}\Bigr)>0 .
$$

(正性 $\Leftarrow$ $0<\alpha<2/L$; 这一步不写会丢分.)

对 $k=0,\dots,N-1$ 求和 (望远镜):

$$
\gamma\sum_{k=0}^{N-1}\lVert G_\alpha(x_k)\rVert^2\le F(x_0)-F(x_N)\le F(x_0)-F_{\inf},\qquad F_{\inf}:=\inf_DF .
$$

故

$$
\frac1N\sum_{k=0}^{N-1}\lVert G_\alpha(x_k)\rVert^2\le\frac{F(x_0)-F_{\inf}}{\gamma N}
\qquad\Longrightarrow\qquad
\min_{0\le k<N}\lVert G_\alpha(x_k)\rVert^2\le\frac1N\sum_{k<N}\lVert G_\alpha(x_k)\rVert^2\le\frac BN .
$$

其中 $B=(F(x_0)-F_{\inf})/\gamma=\dfrac{F(x_0)-F_{\inf}}{\alpha(1-\alpha L/2)}\ge0$ (因为 $x_0\in D$ 且 $F_{\inf}$ 是下确界) ✓

#### 讨论 (理解这个率的关键)

1. **只控制"最好的那一步"**: 结论是 $\min_{k<N}$, 不能换成 $\lVert G_\alpha(x_N)\rVert$ 或"最后一步". 因为证明用的是"总下降量", 下降可能集中在少数几步, 其余步几乎不动.
2. **$B$ 对 $\alpha$ 的依赖**: $\alpha=1/L$ 时 $\gamma=\frac1{2L}$, $B=2L(F_0-F_{\inf})$ 最简洁; $\alpha\to2/L$ 时 $\gamma\to0$, $B\to\infty$ (步长太大, 单步下降虽大但系数退化); $\alpha\to0$ 时 $B\to\infty$ 也是 (步子太小). 最优常数在 $\alpha=1/L$ 附近, 这与无约束 GD 一致.
3. **不需要 $F$ 凸**: 只要 $L$-光滑 + 在 $D$ 上有下界. 这正是"梯度映射"作为最优性度量的好处: 凸时 $G_\alpha(x)=0\iff$ VI $\iff$ 全局极小; 非凸时它仍是一个合理的平稳性度量.
4. **与 Q4(b) 的关系**: 那里限制到 $C$ 后 $\psi''=3$, 取 $\alpha=1/2<2/3$; 由于限制后强凸, 得到的是**线性**收敛 (比率 $1/4$), 远好于 $O(1/N)$; $O(1/N)$ 是只有光滑性时的最坏情形.

#### 交稿要点 (English)

> Let $x^+=P_D(x-\alpha\nabla F(x))$, so $x^+-x=-\alpha G_\alpha(x)$. $L$-smoothness gives $F(x^+)\le F(x)+\nabla F(x)^T(x^+-x)+\frac L2\lVert x^+-x\rVert^2$, and the projection inequality with test point $x$ gives $\nabla F(x)^T(x^+-x)\le-\frac1\alpha\lVert x^+-x\rVert^2$. Hence $F(x^+)\le F(x)-\alpha(1-\frac{\alpha L}{2})\lVert G_\alpha(x)\rVert^2$, and the coefficient is positive since $\alpha<2/L$. Summing over $k=0,\dots,N-1$ yields $\alpha(1-\frac{\alpha L}{2})\sum_{k<N}\lVert G_\alpha(x_k)\rVert^2\le F(x_0)-F_{\inf}$, so the minimum is at most $B/N$ with $B=(F(x_0)-\inf_DF)/(\alpha(1-\alpha L/2))\ge0$.

---

## 5. Projected Newton 方法

**一般设定**: $C\subseteq\mathbb R^d$ 非空闭凸, $f\in C^2$, $\mu$-强凸 ($\mu>0$); $H_k=\nabla^2f(x_k)$;

$$
x_{k+1}=\arg\min_{z\in C}\Bigl\{\nabla f(x_k)^T(z-x_k)+\tfrac12(z-x_k)^TH_k(z-x_k)\Bigr\} . \tag{1}
$$

### (a) 数值算例: 模型极小 $\ne$ 投影的 Newton 点

数据: $f(x)=(x_1-2)^2+(x_1+x_2-3)^2$, $C=\{x_1\le1,\ x_2\le2\}$, $x_0=(0,0)^T$.

#### 1. 展开与梯度、海森

$$
f(x)=2x_1^2+2x_1x_2+x_2^2-10x_1-6x_2+13 ,
$$

$$
\nabla f(x)=\begin{pmatrix}4x_1+2x_2-10\\ 2x_1+2x_2-6\end{pmatrix},
\qquad
H=\nabla^2f=\begin{pmatrix}4&2\\2&2\end{pmatrix}\ (\text{常矩阵}).
$$

$H\succ0$: $4>0$, $\det=8-4=4>0$; 特征值 $3\pm\sqrt5>0$. 所以 $f$ 是(全局)强凸二次函数. 无约束极小: $\nabla f=0\Rightarrow x=(2,1)^T$, $f=0$.

#### 2. $\nabla f(x_0)$, $H_0$, $\tilde x_1$

$$
\nabla f(x_0)=(-10,-6)^T,\qquad H_0=H=\begin{pmatrix}4&2\\2&2\end{pmatrix},\qquad
H^{-1}=\frac14\begin{pmatrix}2&-2\\-2&4\end{pmatrix}=\begin{pmatrix}1/2&-1/2\\-1/2&1\end{pmatrix}.
$$

$$
p_0=-H^{-1}\nabla f(x_0)=-\begin{pmatrix}1/2&-1/2\\-1/2&1\end{pmatrix}\begin{pmatrix}-10\\-6\end{pmatrix}
=-\begin{pmatrix}-5+3\\5-6\end{pmatrix}=\begin{pmatrix}2\\1\end{pmatrix}.
$$

所以 Newton 点 $x_0+p_0=(2,1)^T\notin C$. 逐坐标截断 ($x_1\le1$, $x_2\le2$ 相互独立, 故 $P_C$ 是硬截断):

$$
\tilde x_1=P_C(2,1)=(1,1)^T,\qquad f(\tilde x_1)=(1-2)^2+(1+1-3)^2=1+1=2 .
$$

#### 3. 模型在 $C$ 上的精确极小 $x_1$

因为 $f$ 是二次函数, 模型**恰好等于** $f$ 加常数:

$$
q_0(z)=\nabla f(x_0)^Tz+\tfrac12z^TH_0z=-10z_1-6z_2+2z_1^2+2z_1z_2+z_2^2=f(z)-13 .
$$

所以 $\arg\min_{z\in C}q_0=\arg\min_{z\in C}f$. 模型顶点仍是 $(2,1)\notin C$, 需在边界上找.

**用 KKT 验证 $(1,2)^T$**: 乘子 $\lambda_1\ge0$ 配 $z_1-1\le0$, $\lambda_2\ge0$ 配 $z_2-2\le0$.

$$
\nabla q_0(z)=\begin{pmatrix}-10+4z_1+2z_2\\ -6+2z_1+2z_2\end{pmatrix},
\qquad
\nabla q_0(1,2)=\begin{pmatrix}-2\\0\end{pmatrix}.
$$

平稳: $(-2,0)^T+\lambda_1(1,0)^T+\lambda_2(0,1)^T=0\Rightarrow\lambda_1=2\ge0$, $\lambda_2=0\ge0$ ✓
互补: $z_1=1$ ($\lambda_1$ 可非零 ✓); $z_2=2$ (主动, $\lambda_2=0$ ✓ 允许)
凸 (H≻0) + KKT $\Rightarrow$ 全局极小; 正定 $\Rightarrow$ 唯一. 故

$$
x_1=(1,2)^T,\qquad f(x_1)=(1-2)^2+(1+2-3)^2=1 .
$$

**对照 $(1,1)^T$ 为什么不行**: $\nabla q_0(1,1)=(-4,-2)^T$, 平稳要求 $\lambda_1=4$, $\lambda_2=2$; 但 $z_2=1<2$ 强制 $\lambda_2=0$ (互补松弛), 矛盾. 所以 $(1,1)$ 不是模型极小.

#### 4. 谁最小? 重复会收敛吗?

$$
f(\tilde x_1)=f(1,1)=2>1=f(x_1).
$$

进一步, $(1,2)$ 是 $f$ 在 $C$ 上的**唯一全局极小**:

$$
\nabla f(1,2)=\begin{pmatrix}4+4-10\\2+4-6\end{pmatrix}=\begin{pmatrix}-2\\0\end{pmatrix},
\qquad
\nabla f(1,2)^T(v-(1,2)^T)=-2(v_1-1)\ge0\quad\forall v\in C\ (v_1\le1),
$$

由凸性, VI 即全局最优; 强凸给唯一 ✓

**重复 $x\mapsto P_C\bigl(x-\nabla^2f(x)^{-1}\nabla f(x)\bigr)$**: 由于 $f$ 是二次, 对任意起点 $x$,

$$
x-H^{-1}\nabla f(x)=x-\bigl(x-(2,1)^T\bigr)=(2,1)^T ,
$$

故一步之后必到 $P_C(2,1)=(1,1)$. 而从 $(1,1)$ 出发又回到 $(1,1)$: **序列停在 $(1,1)$, 停在 $f=2$ 的非最优点, 不收敛到极小点** ✓

**为什么会这样 (本题核心概念)**: "$P_C(x-H^{-1}\nabla f)$" 是"先不管约束走 Newton 步, 再硬拉回 $C$"; 拉回时**丢掉了沿边界的曲率信息**, 于是停在角点. 式 (1) 的模型极小则是在 $C$ 上**精确**平衡梯度与曲率, 一步就给出真正极小点. 这正是 (b) 要证明"模型 VI 刻画"的动机.

> 附带: $(1,1)$ 不是 $f$ 在 $C$ 上的平稳点 —— $\nabla f(1,1)=(-4,-2)$, 取 $v=(1,2)$ 得 $\nabla f^T(v-x)=-2<0$, 沿这个可行方向还能下降. 所以"停在 $(1,1)$"是一个典型的**伪不动点**.

#### 交稿要点 (English)

> $\nabla f=(4x_1+2x_2-10,\,2x_1+2x_2-6)^T$, $H_0=\begin{pmatrix}4&2\\2&2\end{pmatrix}$ positive definite. $\nabla f(x_0)=(-10,-6)^T$, and $H_0^{-1}\nabla f(x_0)=(-2,-1)^T$, so the Newton point is $(2,1)^T$ and $\tilde x_1=P_C(2,1)=(1,1)^T$ with $f(\tilde x_1)=2$. The model equals $f-13$; its minimizer over $C$ is $x_1=(1,2)^T$ (KKT with $\lambda=(2,0)$), with $f(x_1)=1$. Only $x_1$ minimizes $f$ over $C$ (VI: $\nabla f(1,2)=(-2,0)^T$). Repeating $x\mapsto P_C(x-\nabla^2f(x)^{-1}\nabla f(x))$ always lands at $(2,1)$ and then at $(1,1)$, a fixed point that is not a minimizer, so it does not converge.

### (b) 模型极小 $\iff$ VI (2); 不动点 $\iff$ 最优

#### 0. 预备: 模型存在唯一极小

$q_k(z):=\nabla f(x_k)^T(z-x_k)+\frac12(z-x_k)^TH_k(z-x_k)$. 因 $H_k\succeq\mu I$, $q_k$ 是 $\mu$-强凸二次函数, 从而**强制** (coercive): $q_k(z)\to+\infty$ 当 $\lVert z\rVert\to\infty$. 加上 $C$ 闭, 下确界在 $C$ 上取到; 强凸给唯一. 所以 (1) 中的 $\arg\min$ 是**单点集**, 用 "$=$" 合法.

#### 1. 第一步: $y=x_{k+1}\iff$ 式 (2)

**($\Rightarrow$)** 若 $y=x_{k+1}$ 是 $q_k$ 在 $C$ 上的极小点, 由凸集上的一阶必要条件 (注意 $\nabla q_k(y)=\nabla f(x_k)+H_k(y-x_k)$):

$$
\bigl(\nabla f(x_k)+H_k(y-x_k)\bigr)^T(v-y)\ge0\qquad\forall v\in C . \tag{2}
$$

**($\Leftarrow$)** 若 $y\in C$ 满足 (2), 则对任意 $v\in C$, 用二次展开:

$$
q_k(v)-q_k(y)=\bigl(\nabla f(x_k)+H_k(y-x_k)\bigr)^T(v-y)+\tfrac12(v-y)^TH_k(v-y)
\ge\frac\mu2\lVert v-y\rVert^2\ \ge0 ,
$$

第一处不等号用了 (2) 与 $H_k\succeq\mu I$. 且 $v\ne y$ 时严格 $>0$. 故 $y$ 是唯一的极小点, 即 $y=x_{k+1}$ ✓

> 这一步同时证明了"模型极小唯一 + VI 刻画", 注意两边都用了强凸性: 左边为了存在性/唯一性, 右边为了"VI 是充分的".

#### 2. 第二步: $x_{k+1}=x_k\iff x_k=x^\star$

先记两条事实:
(i) $f$ $\mu$-强凸 $\Rightarrow$ 严格凸 $\Rightarrow$ $f$ 在 $C$ 上的极小点**唯一** (存在性: 强凸 + $C$ 闭非空 $\Rightarrow$ 强制 $\Rightarrow$ 取到); 记作 $x^\star$.
(ii) 由强凸性, $f(v)\ge f(x^\star)+\frac\mu2\lVert v-x^\star\rVert^2$ 对 $v\in C$ (取 $\nabla f(x^\star)^T(v-x^\star)\ge0$ 后用).

**($\Rightarrow$)** 设 $x_{k+1}=x_k$. 在 (2) 中取 $y=x_k$ (此时 $H_k(y-x_k)=0$):

$$
\nabla f(x_k)^T(v-x_k)\ge0\qquad\forall v\in C .
$$

由 $f$ 凸, 这正是"$x_k$ 是 $f$ 在 $C$ 上全局极小"的充分条件; 唯一性给 $x_k=x^\star$ ✓

**($\Leftarrow$)** 设 $x_k=x^\star$. 在 (2) 中取 $y=x_k=x^\star$: 需要

$$
\nabla f(x^\star)^T(v-x^\star)\ge0\qquad\forall v\in C ,
$$

这正是 $x^\star$ 的最优性 VI, 成立 ✓ 于是 $y=x_k$ 满足 (2), 由第一步 $x_{k+1}=x_k$ ✓

**含义**: "停在某点"是**充分必要**的最优性判据 —— 这弥补了 (a) 中普通投影 Newton 的"伪不动点"缺陷. 式 (1) 的迭代不会卡在非最优点.

#### 交稿要点 (English)

> $H_k\succeq\mu I$ makes the model $\mu$-strongly convex, hence coercive with a unique minimizer on the closed convex set $C$. Since $\nabla q_k(y)=\nabla f(x_k)+H_k(y-x_k)$, the first-order condition over $C$ gives (2) at $y=x_{k+1}$; conversely, if (2) holds, then $q_k(v)-q_k(y)\ge\frac\mu2\lVert v-y\rVert^2\ge0$ for all $v\in C$, so $y=x_{k+1}$. For the fixed-point claim: if $x_{k+1}=x_k$ then (2) reduces to $\nabla f(x_k)^T(v-x_k)\ge0$ for all $v\in C$, which certifies global optimality, and uniqueness gives $x_k=x^\star$. Conversely, if $x_k=x^\star$, the optimality VI at $x^\star$ shows $y=x_k$ satisfies (2), hence $x_{k+1}=x_k$.

### (c) 误差界 $\lVert e_{k+1}\rVert\le\lVert H_k^{-1}\rVert\lVert H_ke_k-\nabla f(x_k)+\nabla f(x^\star)\rVert$

记 $e_k=x_k-x^\star$, $H_k=\nabla^2f(x_k)\succeq\mu I$ (对称正定, 可逆).

#### 证明: 用两个 VI 夹住 $e_{k+1}^TH_ke_{k+1}$

**上界 (来自模型的 VI).** 在 (2) 中取 $y=x_{k+1}$, $v=x^\star\in C$:

$$
\bigl(\nabla f(x_k)+H_k(x_{k+1}-x_k)\bigr)^T(x^\star-x_{k+1})\ge0 .
$$

用 $x_{k+1}-x_k=(x_{k+1}-x^\star)-(x_k-x^\star)=e_{k+1}-e_k$ 与 $x^\star-x_{k+1}=-e_{k+1}$:

$$
\bigl(\nabla f(x_k)+H_k(e_{k+1}-e_k)\bigr)^Te_{k+1}\le0
\ \Longrightarrow\
e_{k+1}^TH_ke_{k+1}\le\bigl(H_ke_k-\nabla f(x_k)\bigr)^Te_{k+1} . \tag{5.1}
$$

**再加一项 (来自原问题的 VI).** 在 $x^\star$ 的最优性条件中取 $v=x_{k+1}\in C$:

$$
\nabla f(x^\star)^T(x_{k+1}-x^\star)\ge0
\ \Longrightarrow\
-\nabla f(x^\star)^Te_{k+1}\le0 .
$$

把它加到 (5.1) 右边:

$$
e_{k+1}^TH_ke_{k+1}\le\bigl(H_ke_k-\nabla f(x_k)+\nabla f(x^\star)\bigr)^Te_{k+1}
\le\lVert H_ke_k-\nabla f(x_k)+\nabla f(x^\star)\rVert\,\lVert e_{k+1}\rVert . \tag{5.2}
$$

**下界 (来自正定性).** $H_k$ 对称正定, 最小特征值 $\lambda_{\min}(H_k)=1/\lVert H_k^{-1}\rVert$. 故

$$
e_{k+1}^TH_ke_{k+1}\ge\lambda_{\min}(H_k)\lVert e_{k+1}\rVert^2=\frac{\lVert e_{k+1}\rVert^2}{\lVert H_k^{-1}\rVert} . \tag{5.3}
$$

**合并.** 由 (5.3) 与 (5.2):

$$
\frac{\lVert e_{k+1}\rVert^2}{\lVert H_k^{-1}\rVert}\le\lVert H_ke_k-\nabla f(x_k)+\nabla f(x^\star)\rVert\,\lVert e_{k+1}\rVert .
$$

若 $e_{k+1}\ne0$, 除以 $\lVert e_{k+1}\rVert$ 并乘 $\lVert H_k^{-1}\rVert$ 即得 (3). 若 $e_{k+1}=0$, (3) 两边为 $0\le\lVert H_k^{-1}\rVert\cdot(\cdots)$, 显然成立 (右边需要不为负, 是范数) ✓

#### 三个值得写进答案的注释

1. **为什么夹的是 $e_{k+1}^TH_ke_{k+1}$ 而不是 $\lVert e_{k+1}\rVert^2$**: 两个 VI 只能直接控制模型给出的二次型 $e_{k+1}^TH_ke_{k+1}$; 而 $H_k\succeq\mu I$ 又把这个二次型夹在 $\lVert e_{k+1}\rVert^2/\lVert H_k^{-1}\rVert$ 与 $\lVert H_k\rVert\lVert e_{k+1}\rVert^2$ 之间, 于是才能换成范数. 这就是"先夹二次型, 再换范数"的两步走.
2. **为什么必须保留 $\nabla f(x^\star)$, 不能写 $=0$**: $x^\star$ 可能在 $C$ 的边界上, 此时 $\nabla f(x^\star)\ne0$ (本题 (a) 中 $\nabla f(1,2)=(-2,0)\ne0$). 官方解特意点出这一点; 如果误设 $\nabla f(x^\star)=0$, 证明就只对无约束情形有效.
3. **这里只用 VI, 没用可微性之外的二阶信息**: 所以 (3) 是"纯一阶 + 强凸"的结论, 真正把它变成 $O(\lVert e_k\rVert^2)$ 的是 (d) 的 Hessian Lipschitz.

#### 交稿要点 (English)

> Let $e_k=x_k-x^\star$. Applying (2) with $y=x_{k+1}$ and $v=x^\star$, then the optimality condition for $x^\star$ with test point $x_{k+1}$, and adding the resulting inequalities, gives $e_{k+1}^TH_ke_{k+1}\le(H_ke_k-\nabla f(x_k)+\nabla f(x^\star))^Te_{k+1}\le\lVert H_ke_k-\nabla f(x_k)+\nabla f(x^\star)\rVert\lVert e_{k+1}\rVert$. Since $H_k$ is symmetric positive definite, $e_{k+1}^TH_ke_{k+1}\ge\lVert e_{k+1}\rVert^2/\lVert H_k^{-1}\rVert$. Combining and cancelling $\lVert e_{k+1}\rVert$ (trivial when $e_{k+1}=0$) yields (3).

### (d) 局部二次收敛与收敛半径

**新假设**: $\lVert\nabla^2f(u)-\nabla^2f(v)\rVert\le\rho\lVert u-v\rVert$.

#### 1. 把 (3) 的右边变成 $O(\lVert e_k\rVert^2)$

由微积分基本定理 (沿线段 $x^\star\to x_k$):

$$
\nabla f(x_k)-\nabla f(x^\star)=\int_0^1\nabla^2f\bigl(x^\star+te_k\bigr)e_k\,dt .
$$

于是 ($H_k=\nabla^2f(x_k)$, 常数矩阵对 $t$ 积分给 $\int_0^1dt=1$):

$$
H_ke_k-\nabla f(x_k)+\nabla f(x^\star)
=\int_0^1\bigl[\nabla^2f(x_k)-\nabla^2f(x^\star+te_k)\bigr]e_k\,dt .
$$

取范数, 用 Lipschitz 与 $\lVert x_k-(x^\star+te_k)\rVert=(1-t)\lVert e_k\rVert$:

$$
\lVert H_ke_k-\nabla f(x_k)+\nabla f(x^\star)\rVert
\le\int_0^1\rho(1-t)\lVert e_k\rVert\cdot\lVert e_k\rVert\,dt
=\frac\rho2\lVert e_k\rVert^2 . \tag{5.4}
$$

#### 2. 合成

强凸给 $H_k\succeq\mu I$, 故 $\lVert H_k^{-1}\rVert=1/\lambda_{\min}(H_k)\le1/\mu$. 把 (5.4) 代入 (3):

$$
\lVert e_{k+1}\rVert\le\frac1\mu\cdot\frac\rho2\lVert e_k\rVert^2
=\frac{\rho}{2\mu}\lVert e_k\rVert^2 .
$$

$$
\boxed{K=\frac{\rho}{2\mu}\ \text{即可}.}
$$

#### 3. 收敛半径与二次收敛

取

$$
r=\frac{\mu}{\rho}\qquad\Longrightarrow\qquad Kr=\frac12 .
$$

若 $\lVert e_0\rVert\le r$, 则

$$
\lVert e_{k+1}\rVert\le K\lVert e_k\rVert^2\le Kr\lVert e_k\rVert=\tfrac12\lVert e_k\rVert\le\tfrac12r<r ,
$$

故 (归纳) 所有 $e_k$ 都留在半径 $r$ 的球内, 且 $\lVert e_k\rVert\le2^{-k}\lVert e_0\rVert\to0$.

进一步展开递推 (二次收敛的显式形式): 由 $K\lVert e_k\rVert\le\frac12$,

$$
K\lVert e_{k+1}\rVert\le(K\lVert e_k\rVert)^2
\ \Longrightarrow\
K\lVert e_k\rVert\le(K\lVert e_0\rVert)^{2^k}
\ \Longrightarrow\
\lVert e_k\rVert\le\frac1K\bigl(K\lVert e_0\rVert\bigr)^{2^k}=\frac{2\mu}{\rho}\Bigl(\frac{\rho}{2\mu}\lVert e_0\rVert\Bigr)^{2^k}.
$$

误差的指数**翻倍** (平方级), 且一旦 $\lVert e_k\rVert$ 很小, 收敛极快 ✓ 若某步 $e_k=0$, 由 (b) 知此后恒为 $x^\star$ (迭代停在最优点, 不会离开).

#### 4. 讨论: 半径为什么是 $O(\mu/\rho)$

- $Kr\le\frac12$ 是"收缩 + 留在球内"的充分条件; 取 $r=\mu/\rho$ 最干净.
- $r=2\mu/\rho$ 也**能**保证 $\lVert e_{k+1}\rVert\le K\lVert e_k\rVert^2\le\lVert e_k\rVert$ (不跑出球), 但只给"不增", 不给 $1/2$ 收缩; 要想继续得到收敛, 还需额外论证. 所以答案写 $r=\mu/\rho$ 更稳 (官方解即如此).
- 半径正比于 $\mu/\rho$: 条件数越差 (或 Hessian 变化越剧烈), 二次收敛的吸引域越小. 这与无约束 Newton 的经典结论一致 ($r$ 与 $\mu/\rho$ 同阶).
- $K=\rho/(2\mu)$ 中的 $1/2$ 来自 $\int_0^1(1-t)dt=1/2$; 若把积分区间写错 (例如漏掉 $(1-t)$), 常数会错成 $\rho/\mu$, 半径相应减半 —— 这是常见扣分点.

#### 交稿要点 (English)

> Since $\nabla f(x_k)-\nabla f(x^\star)=\int_0^1\nabla^2f(x^\star+te_k)e_k\,dt$ and $\lVert x_k-(x^\star+te_k)\rVert=(1-t)\lVert e_k\rVert$, the Hessian-Lipschitz property gives $\lVert H_ke_k-\nabla f(x_k)+\nabla f(x^\star)\rVert\le\frac\rho2\lVert e_k\rVert^2$. With $\lVert H_k^{-1}\rVert\le1/\mu$, inequality (3) yields $\lVert e_{k+1}\rVert\le K\lVert e_k\rVert^2$ with $K=\rho/(2\mu)$. Choosing $r=\mu/\rho$ gives $Kr=1/2$, so $\lVert e_0\rVert\le r$ implies $\lVert e_{k+1}\rVert\le\frac12\lVert e_k\rVert\le r$ for all $k$; hence $\lVert e_k\rVert\le2^{-k}\lVert e_0\rVert\to0$ and, in the quadratic form, $\lVert e_k\rVert\le\frac1K(K\lVert e_0\rVert)^{2^k}$.

---

## 6. 评分点与常见失分

| 小问 | 必须出现的句子 | 常见扣分 |
|---|---|---|
| 1(a) | "False" + 具体 $A,B,u$ + 三个投影都算出数值 | 判 True; 用"非扩张/嵌套"糊过去; 反例代回验证不全 |
| 1(b) | 引投影刻画 + $t\ge0$ 用在哪 | 漏写 $t\ge0$; 只写"显然" |
| 1(c) | 反例 + 代入四条件 | 举的例子在最优点约束**不主动**; 只写"互补松弛"不验算 |
| 1(d) | "线性组合为零 + LICQ ⇒ 系数为零" | 写成"LICQ ⇒ 乘子存在" (方向反了) |
| 1(e) | 可行集不变 + $\nabla(g^3)\vert_{g=0}=0$ + KKT 反例 | 只说"可行集不变所以 KKT 不变" |
| 2(a) | 凸性 + 海森正定 + 唯一性 + VI 验证 | 只算驻点; 忘了紧性给存在性; 忘证唯一 |
| 2(b) | 四约束写全 + 乘子 + 说明"只有这一个" | 漏乘子; 只报点不证唯一; 互补松弛漏写 |
| 2(c) | 两个方向都证 + 显式构造乘子 | 只证一个方向; 误称需要 $F$ 凸 |
| 3(a) | 紧性 + LICQ + 全部分类 + 比较值 | 漏"both nonzero"情形; 忘 $\nu_2=0$ 的理由 |
| 3(b) | 三个主动集分别验 LICQ + 全部 KKT + 乘子 | 漏端点; 不说明"都不主动时无解" |
| 3(c) | 全局极小 + 沿弧单调 + 非局部极小 | 只说"值更大"; 没说清 $x_B$ 邻域内可取更小值 |
| 4(a) | 不凸 (特征值) + 限制后严格凸 + 投影公式 + 唯一 | 用"$\psi''>0$"却不说明 $C$ 上的唯一性 |
| 4(b) | 每步的 $\nabla f$、试探点、$s$、投影点、$f$ | 投影公式代错符号; 只报点不报 $f$ |
| 4(c) | 下降引理 + 投影不等式 + 求和 + $B$ | 漏 $0<\alpha<2/L$ 的正性; $\min$ 直接当平均 |
| 5(a) | 两次更新都算 + 比较 $f$ + 说明"不收敛" | 把 $\tilde x_1$ 当 $x_1$; 只说"不收敛"不解释停在 $(1,1)$ |
| 5(b) | 两个方向 + 不动点双向 | 只证 $\Rightarrow$; 忘强凸给唯一极小 |
| 5(c) | 两个 VI + 上下界 + 处理 $e_{k+1}=0$ | 误设 $\nabla f(x^\star)=0$ |
| 5(d) | 积分恒等式 + $(1-t)$ + $K$ + $r$ + 归纳 | 常数错成 $\rho/\mu$; 半径没验 $Kr\le1/2$ |

---

## 7. 答案速查

| 题 | 结论 (中文) | 结论 (English one-liner) |
|---|---|---|
| 1(a) | **假**; $A$ 射线, $B$ 上半平面, $u=(2,-1)$: $(1/2,1/2)\ne(1,1)$ | False; counterexample gives $P_A(P_B(u))\ne P_A(u)$. |
| 1(b) | **真**; 法向射线上投影不变 | True; the projection inequality is homogeneous along the outward normal. |
| 1(c) | **假**; $\min t^2$ s.t. $t\ge0$ 在 $0$ 处 $\lambda=0$ | False; an active constraint may have zero multiplier. |
| 1(d) | **真**; 列满秩 ⇒ 解唯一 | True; LICQ gives a full-column-rank linear system, hence unique multipliers. |
| 1(e) | **假**; $\nabla(g^3)\vert_{g=0}=0$ 毁掉平稳式 | False; cubing keeps the feasible set but destroys KKT on the boundary. |
| 2(a) | $x^\star=(1,0)$, $f^\star=-2$, 唯一 | Unique minimizer $(1,0)^T$, $f^\star=-2$. |
| 2(b) | 唯一 KKT: $(1,0)$; $\lambda=(0,2)$, $\rho=(1,0)$ | Only KKT point $(1,0)^T$ with $\lambda=(0,2)^T$, $\rho=(1,0)^T$. |
| 2(c) | VI ⇔ 坐标符号条件 ⇔ KKT (无需凸) | Box VI $\iff$ coordinate sign conditions $\iff$ KKT. |
| 3(a) | $(0,\pm\sqrt2,0)$, $f^\star=2$ | Global minimizers $(0,\pm\sqrt2,0)^T$, minimum $2$. |
| 3(b) | $(1,1,1)$: $\lambda=(3,0),\nu=(-1,0)$; $(\sqrt2,0,\sqrt2)$: $\lambda=(0,0),\nu=(-10/9,0)$ | Two KKT points with multipliers $((3,0),(-1,0))$ and $((0,0),(-10/9,0))$. |
| 3(c) | 唯一全局极小 $(1,1,1)$, $f=6$; $(\sqrt2,0,\sqrt2)$ 不是局部极小 | Unique global minimizer $(1,1,1)^T$, value $6$; the other KKT point is not even a local minimizer. |
| 4(a) | 不凸; 极小 $(-1/3,4/3)$, $f=-2/3$; $P_C(u)=u-\frac{u_1+u_2-1}{2}(1,1)^T$ | Not convex; minimizer $(-1/3,4/3)^T$, $f=-2/3$; projection formula as above. |
| 4(b) | $f(x_0)=-1/2$, $f(x_1)=-21/32$, $f(x_2)=-341/512$ | Values $-1/2,\,-21/32,\,-341/512$. |
| 4(c) | $B=\dfrac{F(x_0)-\inf_DF}{\alpha(1-\alpha L/2)}$ | $B=(F(x_0)-\inf_DF)/(\alpha(1-\alpha L/2))$. |
| 5(a) | $\tilde x_1=(1,1)$, $f=2$; $x_1=(1,2)$, $f=1$ 最小; 重复不收敛 | $\tilde x_1=(1,1)^T$, $f=2$; $x_1=(1,2)^T$, $f=1$ (minimizer); iterating the naive rule stalls at $(1,1)$. |
| 5(b) | 模型 VI 刻画; 不动点 ⇔ $x_k=x^\star$ | Model VI characterization; a fixed point occurs iff $x_k=x^\star$. |
| 5(c) | $\lVert e_{k+1}\rVert\le\lVert H_k^{-1}\rVert\lVert H_ke_k-\nabla f(x_k)+\nabla f(x^\star)\rVert$ | The stated error bound (3). |
| 5(d) | $K=\rho/(2\mu)$, $r=\mu/\rho$ | $K=\rho/(2\mu)$, $r=\mu/\rho$. |

---

## 8. 与讲义的对接 & 复习建议

### 8.1 本题各问对应的讲义 / 速查条目

| 本题 | 讲义 | cheatsheet 条目 |
|---|---|---|
| 1(a)(b) | Lec03-A 投影与 VI | 欧氏投影 (刻画 / 嵌套 / 射线) |
| 1(c)(d)(e) | Lec03-B KKT / LICQ | KKT 条件; LICQ; 约束规格 / CQ; KKT 方向对照 |
| 2 | Lec03-A/B | 盒约束 VI ⟺ KKT; 强凸 |
| 3 | Lec03-B Lagrange | Lagrange 乘子规则; 二阶条件 |
| 4 | Lec03-A + Lec02 | PGD 下降 / 梯度映射率 |
| 5 | Lec03-A | Projected Newton; 牛顿法局部二次 |

### 8.2 三道变式 (自查是否真懂)

1. **改 1(a)**: 若把条件换成"$P_B(u)\in A$", 命题是否为真? (是: 此时 $P_A(u)=P_B(u)$, 且 $P_A$ 在 $P_B(u)\in A$ 上不再移动. 见 §1(a) 的真条件表.)
2. **改 2(a)**: 把 $f$ 换成 $f(x)=x_1^2+x_1x_2+x_2^2-3x_1+x_2-2x_1^3$ 会怎样? ($\nabla^2f=\begin{pmatrix}2-12x_1&1\\1&2\end{pmatrix}$, $\det=3-24x_1<0$ 当 $x_1>1/8$: $f$ 在 $C$ 上**不凸**, 强凸论证失效. 但约束仿射 $\Rightarrow$ LICQ 恒成立, KKT 仍是必要条件: 必须解出**全部** KKT 点再逐个比较函数值, 且"KKT $\Rightarrow$ 全局"不再可用, 可能出现多个局部极小.)
3. **改 5(a)**: 若 $C=\{x_1\le1\}$ (只剩一条约束), 重复 $P_C(x-H^{-1}\nabla f)$ 会收敛吗? (仍然**不会**: Newton 点恒为 $(2,1)$, 截断后恒为 $(1,1)$; 而真实极小仍是 $(1,2)$, 值 $1$ (固定 $x_1=1$ 时 $f=1+(x_2-2)^2$). 说明病根不在约束个数, 而在"先 Newton 后投影"这个顺序.)

### 8.3 一句话总结

第 1 题全是"必要性被误当充分性"的变体; 第 2、3 题是"KKT 解方程 + 用凸性/紧性把候选升格为答案"; 第 4、5 题是"用两个不等式 (下降引理 / 两个 VI) 夹出一个率". 把这三句话记住, 这一份作业的结构就清楚了.
