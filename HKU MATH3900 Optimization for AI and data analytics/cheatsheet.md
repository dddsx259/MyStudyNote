# MATH3900 Cheatsheet

> 词条/公式/定理速查; 对话中学到的内容会增量追加.
> 约定: **定义 / 定理 / 引理 / 命题 / 推论 / 性质** (及带保证的公式) 一律写清 **假设** 与 **结论**; 证明见对应讲义.
> 命名: 优先讲义标题; **必须**附严谨英文全称; 讲义未命名而自行整理的名称须标 `(自拟)`.
> 同步: 讲义中出现的引理/性质/等价刻画/证明中可复用的界, 须全部入库 (见 course-learning skill).
> 勾选: 每条顶层词条前的 `- [ ]` 用于标记是否已手写整理入 HandCS, 或已决定省略; `[x]` = 已处理.
> LaTeX: 范数一律写 `\lVert · \rVert` (勿用 `\|`, 易被 Markdown/编辑器剥掉导致渲染错误).

---

## 名词 (定义)

- [x] **Optimization problem** / **优化问题**:
  - **形式**: $\min_{x\in C} f(x)$ (最大化: $\max f=\min(-f)$)
  - **决策变量 (decision variable)** $x$: $x\in\mathbb{R}^d$
  - **目标函数 (objective)** $f$: $f:\mathbb{R}^d\to\mathbb{R}$
  - **可行域 (feasible set)** $C$: $C\subseteq\mathbb{R}^d$; $x\in C$ 可行
  - **无约束**: $C=\mathbb{R}^d$

- [x] **Global / local minimizer** / **全局/局部极小点**:
  - **全局**: $f(x^\star)\le f(x)$ 对一切 $x\in C$
  - **局部**: 存在邻域 $N$, 使 $f(x^\star)\le f(x)$ 对一切 $x\in C\cap N$
  - **$\arg\min$**: 全体全局极小点的集合
  - **最优值** $f^\star:=\inf_{x\in C}f(x)$ (未必被某可行点达到)

- [x] **Compact set** / **紧集** ($\mathbb{R}^d$, Heine–Borel):
  - **定义**: 闭且有界 (closed and bounded)
  - **有界**: $\exists M$, $\lVert x\rVert\le M\ \forall x\in C$
  - **闭**: 含全部极限点

- [x] **Directional derivative / gradient / Hessian** / **方向导数/梯度/海森**:
  - **方向导数**: $f'(x;v)=\lim_{t\downarrow 0}\bigl(f(x+tv)-f(x)\bigr)/t$
  - **可微时**: $f'(x;v)=\nabla f(x)^Tv$
  - **海森**: $\nabla^2 f(x)$ (二阶偏导矩阵; $C^2$ 时对称)

- [x] **Stationary point** / **驻点**:
  - **假设**: $f$ 在 $x^\star$ 可微
  - **定义**: $\nabla f(x^\star)=0$
  - **注**: 局部极小 $\Rightarrow$ 驻点; 驻点不必是极小

- [x] **PSD / PD / Loewner order** / **正半定/正定/Löwner 序**:
  - **假设**: $Q=Q^T$
  - **$Q\succeq 0$ (PSD)**: $\forall z$, $z^TQz\ge 0$ ($\Leftrightarrow$ 全体特征值 $\ge 0$)
  - **$Q\succ 0$ (PD)**: $\forall z\neq 0$, $z^TQz>0$ ($\Leftrightarrow$ 全体特征值 $>0$)
  - **$P\preceq Q$**: $Q-P\succeq 0$
  - **事实**: $\lambda_{\min}(Q)I\preceq Q\preceq\lambda_{\max}(Q)I$

- [x] **Descent / steepest descent direction** / **下降/最速下降方向**:
  - **下降方向**: $\nabla f(x_k)^Tp_k<0$ (充分小步长下 $f$ 下降)
  - **最速下降** (单位球上): $p=-\nabla f/\lVert\nabla f\rVert$; 常用方向取 $-\nabla f$

- [x] **L-Lipschitz / L-smooth** / **$L$-利普希茨/$L$-光滑**:
  - **映射 $G$ 为 $L$-Lipschitz**: $\lVert G(u)-G(v)\rVert\le L\lVert u-v\rVert$
  - **$f$ 为 $L$-光滑**: $\nabla f$ 为 $L$-Lipschitz

- [x] **Convex set / convex function** / **凸集/凸函数**:
  - **凸集**: $u,v\in C$, $\theta\in[0,1]$ $\Rightarrow$ $\theta u+(1-\theta)v\in C$
  - **凸函数**: $f(\theta u+(1-\theta)v)\le\theta f(u)+(1-\theta)f(v)$ (对一切 $u\neq v$, $\theta\in(0,1)$ 亦同; 允许弦上相等)
  - **保持凸性**: 非负线性组合; 仿射复合 $x\mapsto g(Mx+q)$; 逐点最大

- [x] **Strict convexity** / **严格凸**:
  - **定义**: $f$ 在凸集 $C$ 上**严格凸 (strictly convex)** 指: 对一切 $u,v\in C$ 且 $u\neq v$, 以及一切 $\theta\in(0,1)$,
  $$f\bigl(\theta u+(1-\theta)v\bigr)<\theta f(u)+(1-\theta)f(v)$$
  (弦严格在图像上方; 比凸多「严格不等式」)
  - **与凸 / 强凸**: $\mu$-强凸 ($\mu>0$) $\Rightarrow$ 严格凸 $\Rightarrow$ 凸; 逆命题一般不成立
  - **充分条件 ($C^2$)**: 若 $\nabla^2 f(x)\succ 0$ 对一切 $x\in C$ (开凸), 则 $f$ 严格凸 (Tut2 逻辑回归例); 注意 $\nabla^2 f\succeq 0$ 只保证凸, 不够严格凸
  - **极小唯一性**: 若 $f$ 严格凸且存在全局极小, 则全局极小**唯一**; 可微时, $\nabla f(x^\star)=0$ $\Rightarrow$ $x^\star$ 为唯一全局极小 (Tut2 Q1(a))
  - **注**: 严格凸**不**保证极小存在 (无界域上可 $\inf$ 不可达, 如 Tut2 逻辑损失沿射线); 也不等价于强凸

- [x] **Strong convexity / condition number** / **强凸/条件数**:
  - **$\mu$-强凸** ($\mu>0$): $f(v)\ge f(u)+\nabla f(u)^T(v-u)+\frac\mu2\lVert v-u\rVert^2$
  - **等价**: $\mu$-强凸 $\Leftrightarrow$ $x\mapsto f(x)-\frac\mu2\lVert x\rVert^2$ 凸 (可微时)
  - **条件数**: 若同时 $L$-光滑, $\kappa:=L/\mu\ge 1$

- [x] **Hessian $\rho$-Lipschitz** / **海森 $\rho$-利普希茨**:
  - $\lVert\nabla^2 f(u)-\nabla^2 f(v)\rVert\le\rho\lVert u-v\rVert$ (矩阵 2-范数)

- [x] **Line search / Armijo / backtracking** / **线搜索/Armijo/回溯** (Lec02 slides p.36–37):
  - **线搜索 (line search)**: 选定方向 $p_k$ 后取 $x_{k+1}=x_k+\alpha_k p_k$ (精确或非精确)
  - **Armijo 条件 / 充分下降 (Armijo condition – sufficient decrease)**:
    - **假设**: 固定 $c_A\in(0,1)$; 通常取下降方向 $\nabla f(x_k)^Tp_k<0$
    - **结论 (可接受步长)**: $\alpha>0$ 可接受当且仅当
    $$f(x_k+\alpha p_k)\le f(x_k)+c_A\alpha\nabla f(x_k)^Tp_k$$
    - **直觉**: 真实下降至少为线性模型预测下降的 $c_A$ 倍; 下降方向下右边 $<f(x_k)$
    - **典型取值**: $c_A=10^{-4}$ (slides)
  - **回溯线搜索 (backtracking line search)**: 从试探 $\bar\alpha>0$ 起, 不满足 Armijo 则 $\alpha\leftarrow\eta\alpha$ ($\eta\in(0,1)$), 直至接受; 典型 $\bar\alpha=1$, $\eta=1/2$

---



## 公式 / 算法

- [x] **典型模型**:
  - 线性回归: $\min_x\frac1{2n}\lVert Ax-y\rVert^2$
  - 逻辑回归: $\min_x\frac1n\sum_i\log(1+e^{-y_ia_i^Tx})$
  - 硬间隔 SVM: $\min_x\frac12\lVert x\rVert^2$ s.t. $y_ia_i^Tx\ge 1$
  - Lasso: $\min_x\frac1{2n}\lVert Ax-y\rVert^2+\lambda\lVert x\rVert_1$

- [x] **链式法则 (chain rule)**:
  - **假设**: $F=g\circ h$, $h:\mathbb{R}^d\to\mathbb{R}^m$ 可微, $g$ 可微
  - **结论**: $\nabla F(x)=J_h(x)^T\nabla g(h(x))$

- [x] **线性回归梯度 (linear regression gradient)**:
  - **假设**: $F(x)=\frac1{2n}\lVert Ax-y\rVert^2$
  - **结论**: $\nabla F(x)=\frac1n A^T(Ax-y)$; 满秩时正规方程 $x^\star=(A^TA)^{-1}A^Ty$

- [x] **沿直线的微积分基本定理 (fundamental theorem of calculus along a line segment)**:
  - **假设**: $f$ 可微
  - **结论**: $f(v)-f(u)=\int_0^1\nabla f\bigl(u+t(v-u)\bigr)^T(v-u)dt$

- [x] **泰勒展开 (Taylor expansion)**:
  - 一阶泰勒展开 (first-order Taylor expansion; 可微): $f(x+s)=f(x)+\nabla f(x)^Ts+o(\lVert s\rVert)$
  - 二阶泰勒展开 (second-order Taylor expansion; $C^2$): $f(x+s)=f(x)+\nabla f(x)^Ts+\frac12 s^T\nabla^2 f(x)s+o(\lVert s\rVert^2)$

- [x] **海森二次型的方向极限 (directional limit form of the Hessian quadratic form)**:
  - **假设**: $\nabla f$ 在 $x$ 可微 (故 $f\in C^1$ 且梯度可微; 常设 $f\in C^2$), $v\in\mathbb{R}^d$
  - **公式**:
  $$v^T\nabla^2 f(x)v=\lim_{t\to 0}\frac{\bigl(\nabla f(x+tv)-\nabla f(x)\bigr)^Tv}{t}$$
  - **由来**: $\nabla f(x+tv)=\nabla f(x)+t\nabla^2 f(x)v+o(t)$; 两边减 $\nabla f(x)$, 再与 $v$ 内积并除以 $t$, 取 $t\to 0$
  - **用途**: Hessian 凸性判别 ($\Rightarrow$) 中, 由梯度单调得差商 $\ge 0$, 取极限得 $v^T\nabla^2 f(x)v\ge 0$ (Tut2)

- [x] **二次型梯度 (自拟) (gradient of a quadratic form)**:
  - **一般 $A$**: $\nabla_x(x^TAx)=(A+A^T)x$
  - **$A$ 对称**: $\nabla_x(x^TAx)=2Ax$; 故 $\nabla(\tfrac12 x^THx)=Hx$

- [x] **梯度下降 (gradient descent, GD)**:
  - $x_{k+1}=x_k-\alpha_k\nabla f(x_k)$; 常取 $\alpha=1/L$; 停机如 $\lVert\nabla f\rVert\le\varepsilon$

- [x] **牛顿步 (Newton step)**:
  - 二阶模型 $m_k^{(2)}(p)=f(x_k)+\nabla f^Tp+\frac12 p^TH_kp$, $H_k=\nabla^2 f(x_k)$
  - 令 $\nabla_p m=0$: $H_kp_k=-\nabla f(x_k)$; 满步 $x_{k+1}=x_k+p_k$

- [x] **精确线搜索 (exact line search; quadratic objective with GD direction)**:
  - **假设**: $f(x)=\tfrac12 x^TQx$ ($Q\succ 0$) 或一般正定二次型; $g=\nabla f(x)$, $p=-g$
  - **结论**: $\alpha^\star=g^Tg/(g^TQg)$

---



## 定理 / 推论 / 命题

> 命名: 优先讲义标题; **必须**写严谨英文全称于括号内; 讲义未命名的自行整理名须标 `(自拟)`.



### Lec01: 存在性与基础

- [x] **魏尔斯特拉斯定理 (Weierstrass theorem)**:
  - **假设**: $C\subseteq\mathbb{R}^d$ 非空紧; $f$ 在 $C$ 上连续
  - **结论**: 存在全局极小点 $x^\star\in C$



### Lec02: 最优性条件

- [x] **一阶必要条件 (first-order necessary condition)**:
  - **假设**: $f$ 在 $x^\star$ 可微; $x^\star$ 为局部极小点
  - **结论**: $\nabla f(x^\star)=0$

- [x] **二阶必要条件 (second-order necessary condition)**:
  - **假设**: $f$ 在 $x^\star$ 附近 $C^2$; $x^\star$ 为局部极小
  - **结论**: $\nabla f(x^\star)=0$ 且 $\nabla^2 f(x^\star)\succeq 0$

- [x] **二阶充分条件 (second-order sufficient condition)**:
  - **假设**: $f$ 在 $x^\star$ 附近 $C^2$; $\nabla f(x^\star)=0$ 且 $\nabla^2 f(x^\star)\succ 0$
  - **结论**: $x^\star$ 为严格局部极小

- [x] **最速下降方向 (steepest descent direction)**:
  - **假设**: $\nabla f(x_k)\neq 0$; 在 $\lVert p\rVert=1$ 上极小化 $\nabla f^Tp$
  - **结论**: 最小值 $-\lVert\nabla f\rVert$, 在 $p=-\nabla f/\lVert\nabla f\rVert$ 达到

- [x] **一维 GD 步长反例 (自拟) (one-dimensional GD step-size counterexample)**:
  - **假设**: $f(x)=\tfrac12 x^2$; $x_{k+1}=x_k-\alpha f'(x_k)$
  - **结论**: $\alpha\in(0,2)$ 收敛; $\alpha=2$ 振荡; $\alpha>2$ 发散



### 光滑与 GD 速率

- [x] **下降引理 (descent lemma)**:
  - **假设**: $f$ 为 $L$-光滑
  - **结论**: $f(v)\le f(u)+\nabla f(u)^T(v-u)+\frac L2\lVert v-u\rVert^2$
  - **对称下界 (symmetric lower bound)**: $f(v)\ge f(u)+\nabla f(u)^T(v-u)-\frac L2\lVert v-u\rVert^2$

- [x] **推论: GD 步长保证下降 (自拟) (corollary: sufficient decrease of GD)**:
  - **假设**: $f$ 为 $L$-光滑; $x_{k+1}=x_k-\alpha\nabla f(x_k)$; $0<\alpha<2/L$
  - **结论**: $f(x_{k+1})\le f(x_k)-\alpha\bigl(1-\frac{L\alpha}{2}\bigr)\lVert\nabla f(x_k)\rVert^2$; 特别 $\alpha=1/L$ 时下降至少 $\frac1{2L}\lVert\nabla f\rVert^2$
  - **注**: 讲义仅称「推论」; 括号内描述为整理用副标题

- [x] **仅 $L$-光滑 + 有下界时的收敛 (convergence under $L$-smoothness and lower boundedness)**:
  - **假设**: $f$ 为 $L$-光滑; $f^\star:=\inf f>-\infty$; $\alpha_k=1/L$
  - **结论**: $\min_{0\le j<k}\lVert\nabla f(x_j)\rVert^2\le\frac{2L(f(x_0)-f^\star)}{k}=O(1/k)$
  - **注**: 非凸时不保证 $x_k$ 是极小 (可能鞍点)



### 凸性刻画与凸 GD

- [x] **一阶刻画 (first-order characterization of convexity)**:
  - **假设**: $f$ 可微; 定义域为开凸集
  - **结论**: $f$ 凸 $\Leftrightarrow$ $f(v)\ge f(u)+\nabla f(u)^T(v-u)$ $\forall u,v$
  - **预备 — 梯度单调 (gradient monotonicity)**: 凸 $\Rightarrow$ $(\nabla f(v)-\nabla f(u))^T(v-u)\ge 0$

- [x] **推论: 可微凸时驻点即全局极小 (自拟) (corollary: stationary point equals global minimizer for differentiable convex $f$)**:
  - **假设**: $f$ 可微凸
  - **结论**: $x^\star$ 全局极小 $\Leftrightarrow$ $\nabla f(x^\star)=0$
  - **注**: 讲义仅称「推论」; 描述性副标题为整理用

- [x] **二阶刻画 / 海森检验 (second-order characterization / Hessian test)**:
  - **假设**: $f\in C^2$; 定义域为开凸集
  - **结论**: $f$ 凸 $\Leftrightarrow$ $\nabla^2 f(x)\succeq 0$ $\forall x$
  - **特例**: $f(x)=\tfrac12 x^TQx-b^Tx$ 凸 $\Leftrightarrow$ $Q\succeq 0$
  - **注 ($\Rightarrow$ 关键步)**: 凸 $\Rightarrow$ 梯度单调 $\Rightarrow$ 差商 $\ge 0$ $\Rightarrow$ 用上条方向极限得 $v^T\nabla^2 fv\ge 0$

- [x] **逻辑回归目标凸 (自拟) (convexity of the logistic regression objective)**:
  - **假设**: $F(x)=\frac1n\sum_i\log(1+e^{-y_ia_i^Tx})$
  - **结论**: $\nabla^2 F(x)\succeq 0$, 故 $F$ 凸 (单样本海森 $w(1-w)aa^T\succeq 0$)

- [x] **凸 + $L$-光滑上的 GD (GD rate for convex $L$-smooth objectives)**:
  - **假设**: $f$ 凸且 $L$-光滑; 存在极小点 $x^\star$; $\alpha_k=1/L$
  - **结论**: $f(x_k)-f(x^\star)\le\frac{L\lVert x_0-x^\star\rVert^2}{2k}=O(1/k)$
  - **复杂度**: 间隙 $\le\delta$ 需 $O(1/\delta)$ 步



### 强凸

- [x] **海森夹逼 (自拟) (Hessian sandwich for $\mu$-strong convexity and $L$-smoothness)**:
  - **假设**: $f\in C^2$
  - **结论**: $\mu$-强凸且 $L$-光滑 $\Leftrightarrow$ $\mu I\preceq\nabla^2 f(x)\preceq LI$ $\forall x$
  - **注**: Lec02 §6; 讲义以等价刻画给出, 「海森夹逼」为整理用简称

- [x] **强凸函数间隙界 (自拟) (function-gap bound via gradient under strong convexity)**:
  - **假设**: $f$ 可微且 $\mu$-强凸; 存在全局极小 $x^\star$ (故 $\nabla f(x^\star)=0$)
  - **结论**: $f(x)-f^\star\le\frac1{2\mu}\lVert\nabla f(x)\rVert^2$
  - **注**: 讲义证明「强凸上的 GD」时给出; 未单独命名

- [x] **强凸梯度下界距离 (自拟) (gradient lower-bounds distance to minimizer under strong convexity)**:
  - **假设**: $f$ 可微且 $\mu$-强凸; $x^\star$ 为唯一全局极小
  - **结论**: $\lVert\nabla f(x)\rVert\ge\mu\lVert x-x^\star\rVert$
  - **注**: Lec02 §8 证明中使用; 未单独命名

- [x] **强凸上的 GD / 线性收敛 (linear convergence of GD under strong convexity)**:
  - **假设**: $f$ 为 $\mu$-强凸且 $L$-光滑; $\alpha_k=1/L$
  - **结论**: $f(x_k)-f^\star\le\bigl(1-\frac\mu L\bigr)^k\bigl(f(x_0)-f^\star\bigr)$
  - **复杂度**: 缩间隙因子约需 $O(\kappa\log(1/\delta))$ 步, $\kappa=L/\mu$
  - **注**: 证明用「一步下降 $\ge\frac1{2L}\lVert g\rVert^2$」+ 强凸函数间隙界



### 牛顿法

- [x] **牛顿步 (Newton step from the quadratic model)**:
  - **假设**: $H_k=\nabla^2 f(x_k)$ 可逆 (常需 $H_k\succ 0$)
  - **结论**: $H_kp_k=-\nabla f(x_k)$; 若 $H_k\succ 0$ 则该临界点是二阶模型唯一全局极小

- [x] **正定二次型上的牛顿 (自拟) (exact Newton step on a positive definite quadratic)**:
  - **假设**: $f(x)=\tfrac12 x^TQx-b^Tx$, $Q\succ 0$; 满步牛顿
  - **结论**: 从任意 $x_0$, 一步到达 $x^\star=Q^{-1}b$

- [x] **局部二次收敛 (local quadratic convergence of Newton's method)**:
  - **假设**: $\nabla f(x^\star)=0$; $\nabla^2 f(x^\star)\succ 0$; 海森在 $x^\star$ 附近 $\rho$-Lipschitz; $x_0$ 足够靠近 $x^\star$; 满步牛顿
  - **结论**: 存在 $C$ 使 $\lVert x_{k+1}-x^\star\rVert\le C\lVert x_k-x^\star\rVert^2$
  - **注**: 保证是局部的; 远处满步可能失败



### 线搜索与全球化

- [x] **回溯线搜索有限终止 (自拟) (finite termination of backtracking line search)**:
  - **假设**: $p_k$ 为下降方向 ($\nabla f^Tp_k<0$); $c_A\in(0,1)$; $\eta\in(0,1)$
  - **结论**: 存在 $\alpha_0>0$ 使一切 $\alpha\in(0,\alpha_0]$ 满足 Armijo; 几何缩小必在有限步终止
  - **注**: 讲义「回溯线搜索」下的有限终止论证; 本条标题为整理用

- [x] **带回溯的全局收敛 (global convergence with backtracking line search)**:
  - **假设**: $f$ 有下界且 $L$-光滑; 方向一致满足 $\nabla f^Tp_k\le-\sigma\lVert\nabla f\rVert^2$ 且 $\lVert p_k\rVert\le\beta\lVert\nabla f\rVert$ ($\sigma,\beta>0$); Armijo 回溯参数 $c_A,\eta,\bar\alpha$
  - **结论**: 接受步长有与 $k$ 无关的下界 $\alpha=\min\{\bar\alpha,\, 2\eta(1-c_A)\sigma/(L\beta^2)\}$; 且
  $$\min_{0\le j<k}\lVert\nabla f(x_j)\rVert^2\le\frac{f(x_0)-f^\star}{c_A\sigma\alpha\cdot k},\qquad \lVert\nabla f(x_k)\rVert\to 0$$

- [x] **牛顿方向满足一致下降条件 (Newton direction satisfies uniform descent conditions)**:
  - **假设**: $f\in C^2$, $\mu$-强凸且 $L$-光滑; $g_k=\nabla f(x_k)$, $H_k=\nabla^2 f(x_k)$, $p_k=-H_k^{-1}g_k$
  - **结论**: $\nabla f^Tp_k\le-\frac1L\lVert g_k\rVert^2$ 且 $\lVert p_k\rVert\le\frac1\mu\lVert g_k\rVert$ (可取 $\sigma=1/L$, $\beta=1/\mu$)
  - **注**: Lec02 §8 证明 Step 1 标题

- [x] **牛顿 + 回溯 (Newton method with backtracking; global then local)**:
  - **假设**: $f\in C^2$, $\mu$-强凸且 $L$-光滑; 牛顿方向 + 回溯
  - **结论**: 从任意 $x_0$ 有 $x_k\to x^\star$ (唯一全局极小)
  - **加强假设**: $\bar\alpha=1$, $c_A<1/2$, 海森局部 Lipschitz
  - **加强结论**: 最终接受满步 $\alpha_k=1$ 并恢复局部二次收敛

---



## 速率速记 (GD, $\alpha=1/L$)


| 假设           | 结论                                             |
| ------------ | ---------------------------------------------- |
| 有下界 + $L$-光滑 | $\min_{j<k}\lVert\nabla f(x_j)\rVert^2=O(1/k)$ |
| 再 + 凸        | $f(x_k)-f^\star=O(1/k)$                        |
| 再 + $\mu$-强凸 | $(1-\mu/L)^k$ 线性收敛                             |



| 方法                    | 典型保证              |
| --------------------- | ----------------- |
| 正定二次型满步牛顿             | 1 步到解             |
| 海森 PD + Lipschitz, 靠近 | 二次收敛              |
| Armijo 回溯             | 下降方向下有限终止         |
| 强凸光滑 + 牛顿回溯           | 全局收敛; 靠近后常恢复满步二次率 |


---



## Constrained (Lec03)

- [ ] **Feasible direction / 可行方向**:
    + **定义**: 存在 $\bar t>0$ 使 $t\in[0,\bar t]\Rightarrow x+ts\in C$
    + **一阶必要**: 局部极小 + $f$ 可微 $\Rightarrow\nabla f(x^\star)^Ts\ge 0$ 对一切可行方向 $s$

- [ ] **VI on convex set / 凸集变分不等式**:
    + **假设**: $C$ 非空凸, $f$ 可微, $x^\star\in C$
    + **必要**: 局部极小 $\Rightarrow\nabla f(x^\star)^T(v-x^\star)\ge 0\ \forall v\in C$
    + **充分**: 再设 $f$ 凸 $\Rightarrow$ 全局极小

- [ ] **Euclidean projection $P_C$ / 欧氏投影**:
    + **定义**: $C$ 非空闭凸, $P_C(u)=\arg\min_{x\in C}\frac12\lVert x-u\rVert^2$
    + **刻画**: $z=P_C(u)\Leftrightarrow(u-z)^T(v-z)\le 0\ \forall v\in C$
    + **非扩张**: $\lVert P_C(u)-P_C(v)\rVert\le\lVert u-v\rVert$
    + **子空间**: 列正交 $Q$ 的列空间上 $P(u)=QQ^Tu$
    + **单位球**: $\|u\|\le 1$ 时为 $u$, 否则 $u/\|u\|$
    + **单纯形**: $(P_{\Delta_d}(u))_i=\max\{u_i-\tau,0\}$, $\tau$ 由排序后恰有 $r$ 个正坐标决定
    + **幂等**: $P_A(P_A(u))=P_A(u)$ (恒成立, 因为 $P_A(u)\in A$)
    + **嵌套投影不成立 (自拟) (no nested projection identity)**: $A\subseteq B$ 非空闭凸**不**蕴含 $P_A\circ P_B=P_A$; 反例 $A=\{(t,t):t\ge0\}$, $B=\{x_2\ge0\}$, $u=(2,-1)$: $P_A(u)=(1/2,1/2)$, $P_A(P_B(u))=(1,1)$. 仅当 $u\in B$ 或 $P_B(u)\in A$ 时成立 (HW3)
    + **射线投影 (自拟) (projection along the ray)**: $z=P_C(u)\Rightarrow P_C\bigl(z+t(u-z)\bigr)=z$ 对一切 $t\ge 0$; $t>0$ 时逆也成立 (HW3)

- [ ] **Gradient mapping / 梯度映射**:
    + **定义**: $G_\alpha(x)=\frac1\alpha(x-P_C(x-\alpha\nabla f(x)))$
    + **结论**: $G_\alpha(x)=0\Leftrightarrow$ 凸集 VI; 无约束时 $G_\alpha=\nabla f$
    + **PGD 映射率 (自拟) (gradient-mapping rate for PGD)**: $F$ 为 $L$-光滑且在闭凸 $D$ 上下有界, $0<\alpha<2/L$, $x_{k+1}=P_D(x_k-\alpha\nabla F(x_k))$ $\Rightarrow$
      $\min_{0\le k<N}\lVert G_\alpha(x_k)\rVert^2\le B/N$, 其中 $B=\bigl(F(x_0)-\inf_D F\bigr)/\bigl(\alpha(1-\alpha L/2)\bigr)$ (HW3)

- [ ] **PGD descent / convergence (自拟) (projected gradient descent guarantees)**:
    + **假设**: $C$ 非空闭凸, $f$ 为 $L$-光滑; 收敛定理再设 $f$ 凸且极小存在
    + **下降**: $z=P_C(x-\alpha\nabla f)$, $f(z)\le f(x)-(\frac1\alpha-\frac L2)\lVert z-x\rVert^2$
    + **率**: $\alpha=1/L$ 时 $f(x_k)-f^\star\le L\lVert x_0-x^\star\rVert^2/(2k)$

- [ ] **KKT conditions / KKT 条件**:
    + **四条**: 平稳 $\nabla_x L=0$; 原可行; $\lambda\ge 0$; 互补 $\lambda_i g_i=0$
    + **必要**: 局部极小 + LICQ $\Rightarrow$ 存在乘子
    + **充分 (凸)**: $f,g_i$ 凸可微, $h$ 仿射 + KKT $\Rightarrow$ 全局极小
    + **乘子唯一**: 固定 KKT 点处若 LICQ 成立, 则乘子唯一 (HW3)
    + **注**: 主动不等式不必有 $\lambda_i>0$ (可退化; 严格互补需另设); $g\mapsto g^3$ 保可行集但不保 KKT 点集 (边界梯度消失, LICQ 失效, 甚至 KKT 点集为空) (HW3)

- [ ] **盒约束 VI ⟺ 坐标符号条件 ⟺ KKT (自拟) (box VI and KKT)**:
    + **假设**: $F$ 连续可微, $D=[0,1]^d$ (或 $\prod_i[l_i,u_i]$), $x\in D$
    + **坐标条件**: $\partial_iF(x)\ge0$ ($x_i=0$); $=0$ ($0<x_i<1$); $\le0$ ($x_i=1$)
    + **结论**: VI $\nabla F(x)^T(v-x)\ge0\ \forall v\in D$ $\iff$ 坐标条件 $\iff$ 存在 $\lambda,\rho\ge0$ 使 $\nabla F(x)-\lambda+\rho=0$, $\lambda_ix_i=\rho_i(x_i-1)=0$
    + **注**: 不需要 $F$ 凸 (只等价一阶条件); 再设 $F$ 凸则为全局最优 (HW3)

- [ ] **Regular level set / 正则水平集**:
    + **假设**: $x\in\{h=0\}$, $\mathrm{rank}(J_h(x))=p$
    + **结论**: 每个 $s\in\ker J_h(x)$ 都是某条 $C^1$ 可行曲线在 $x$ 的速度; 切空间 $T_x=\ker J_h(x)$

- [ ] **Lagrange multiplier rule / Lagrange 乘子规则**:
    + **假设**: 等式约束局部极小, $\mathrm{rank}(J_h(x^\star))=p$, $f,h$ 为 $C^1$
    + **结论**: 存在 $\nu^\star$ 使 $\nabla f(x^\star)+J_h(x^\star)^T\nu^\star=0$

- [ ] **Second-order conditions for equalities / 等式约束二阶条件**:
    + **假设**: KKT (此处只有等式) 已成立, $\mathrm{rank}(J_h)=p$, $H=\nabla_{xx}^2 L(x^\star,\nu^\star)$
    + **必要**: 局部极小 $\Rightarrow s^THs\ge 0$ 对一切 $s\in T_{x^\star}$
    + **充分**: $s^THs>0$ 对一切非零切向量 $\Rightarrow$ 局部极小

- [ ] **Farkas lemma under full row rank / 满行秩 Farkas 引理**:
    + **假设**: $A,B$ 的行合在一起线性无关; $As\le 0$, $Bs=0$ $\Rightarrow$ $c^Ts\ge 0$
    + **结论**: 存在 $\lambda\ge 0$, $\nu$ 使 $c+A^T\lambda+B^T\nu=0$

- [ ] **Lec03 p.24 — LICQ / 线性无关约束规格 (linear independence constraint qualification)**:
    + **假设**: 可行点 $x$, 主动集 $A(x)=\{i:g_i(x)=0\}$
    + **定义**: $\{\nabla g_i(x):i\in A(x)\}\cup\{\nabla h_j(x)\}$ 线性无关
    + **结论**: KKT 必要性成立 (局部极小 $\Rightarrow$ 乘子存在); 且在该点乘子**唯一** (HW3 Q1(d)). 反之 LICQ 失效**不**排除乘子存在
    + **仿射约束**: 盒 / 多面体的约束梯度是常向量, 行无关即自动 LICQ (HW3 Q2)

- [ ] **Lec03 p.24 — 约束规格 / 正则条件 (constraint qualification, regularity condition)**:
    + **定义**: 可行点处保证「局部极小 $\Rightarrow$ 存在 KKT 乘子」的"一阶非退化"假设; 只管必要性方向, 不管 KKT 点是否极小
    + **几何 (自拟) (tangent cone equals linearized cone)**: $T_C(x)\subseteq L(x)$ 恒成立, 其中 $L(x)=\{s:J_h(x)s=0,\ \nabla g_i(x)^Ts\le0\ (i\in A(x))\}$; CQ 即 $T_C(x)=L(x)$ ("一阶近似不走样")
    + **层级**: 正则点 ($\operatorname{rank}J_h=p$) / LICQ $\Rightarrow$ MFCQ $\Rightarrow$ 乘子存在; Slater 是凸问题对偶侧的 CQ, 与 LICQ 不可互替
    + **失效反例**: $t^3\le0$ 或 $x_1^2\le0$: 极小点处 $\nabla g=0$, 平稳式无解, KKT 点集甚至为空 (HW3 Q1(e); Tut6 Q3)
    + **注**: 必须**逐点 + 逐主动集**验证; CQ 依赖约束写法 (单调重参数化可毁掉它); 冗余约束保可行集但毁 LICQ

- [ ] **KKT 的方向对照 (自拟) (necessity vs sufficiency of KKT)**:
    + **必要 (极小 $\Rightarrow$ KKT)**: 假设 $f,g_i,h_j$ 在 $x^\star$ 附近 $C^1$, 且 $x^\star$ 处有 CQ (LICQ / MFCQ; 凸问题可用 Slater); 结论: 存在乘子. **CQ 只需在 $x^\star$ 一点**成立, "处处成立"仅是便于验证的充分条件 (HW3 Q3)
    + **无 CQ 时不必要**: $\min (t-1)^2$ s.t. $t^3\le0$: 全局极小 $t=0$ 无乘子, KKT 点集为空 (HW3 Q1(e)); $\min -x_1$ s.t. $x_1^2\le0$: 凸问题同样失效; $\min t$ s.t. $t^2=0$: rank $J_h=0$
    + **充分 (KKT $\Rightarrow$ 全局极小)**: 仅当 $f,g_i$ 凸 + $h$ 仿射 (B.11). 一般 KKT 只给候选, 连局部极小都不必 (HW3 Q3(c) 的 $(\sqrt2,0,\sqrt2)$)
    + **充分 (KKT $\Rightarrow$ 局部极小)**: 二阶充分条件, 临界锥上 $s^THs>0$
    + **兜底 (拓展) (Fritz John conditions)**: 不需 CQ: 局部极小 $\Rightarrow$ $\exists(\lambda_0,\lambda,\nu)\ne0$, $\lambda_0,\lambda\ge0$: $\lambda_0\nabla f+\sum\lambda_i\nabla g_i+\sum\nu_j\nabla h_j=0$, $\lambda_ig_i=0$. CQ $\iff$ 可取 $\lambda_0=1$
    + **注**: 不可微时 KKT 无定义 (改用 $0\in\partial f(x)+N_C(x)$, Lec04); 无 minimizer (下确界不取到) 时该问题无意义

- [ ] **MFCQ (Mangasarian–Fromovitz constraint qualification)** (讲义未列, 标准名):
    + **假设**: $\operatorname{rank}J_h(x)=p$ 且 $\exists d:\ J_h(x)d=0,\ \nabla g_i(x)^Td<0\ \ \forall i\in A(x)$
    + **结论**: KKT 乘子集非空且**有界** (只保证存在, 不保证唯一); 比 LICQ 弱, 允许主动梯度线性相关
    + **判断**: 能否找到一个方向, 同时把每条主动不等式**严格**压下, 同时留在等式切空间内; 证明超本课

- [ ] **Weak / strong duality / 弱对偶与强对偶**:
    + **弱对偶**: $q(\lambda,\nu)\le d^\star\le p^\star\le f(x)$ (原可行 $x$; 无需凸)
    + **凹性**: $q$ 对 $(\lambda,\nu)$ 凹 (逐点 $\inf$ 保凹)
    + **Slater**: $f,g_i$ 凸, $h$ 仿射, $p^\star$ 有限, 存在严格可行点 $\Rightarrow d^\star=p^\star$ 且对偶可达
    + **注**: 对偶最优乘子下, $L(\cdot,\lambda^\star,\nu^\star)$ 的极小点不必原可行; 对偶函数凹但可在最优点不可微 (Tut07)
    + **冗余不等式**: 可行集不变不蕴含 Slater 保持 (可加恒为 $0$ 的约束) (HW4)

- [ ] **Quadratic penalty / ALM (自拟) (quadratic penalty and augmented Lagrangian)**:
    + **二次惩罚**: $Q_\rho=f+\frac\rho2\lVert h\rVert^2$; $\rho_k\to\infty$, 迭代有界, 子问题取到全局极小 $\Rightarrow\|h(x_k)\|\to 0$, $f(x_k)\to f(x^\star)$; 极小点唯一则 $x_k\to x^\star$
    + **有限 $\rho$**: 可行点处 $\nabla Q_\rho=\nabla f$; $\nabla f(x^\star)\neq 0$ 时该点不是 $Q_\rho$ 的驻点
    + **ALM**: $L_\rho=f+\nu^Th+\frac\rho2\lVert h\rVert^2$; $\nu\leftarrow\nu+\rho h(x)$; $\rho$ 可固定. KKT 对上 $\nabla_x L_\rho(x^\star,\nu^\star)=0$ 对每个有限 $\rho>0$ 成立
    + **全局收敛**: $f$ 凸 $C^1$, $h(x)=Bx-c$, 存在 KKT 对, 内层精确 $\Rightarrow\|h(x_k)\|\to 0$, $f(x_k)\to f(x^\star)$
    + **局部收敛**: LICQ + 二阶充分, $\rho$ 够大且 $\nu_0$ 够近, 内层取 $x^\star$ 附近的局部极小 $\Rightarrow(x_k,\nu_k)\to(x^\star,\nu^\star)$
    + **精确性**: 若 $z\in\arg\min_x L_\rho(x,\nu)$ 且 $h(z)=0$, 则 $z$ 为全局原极小 (无需凸) (HW4 / Tut08)
    + **绝对值精确惩罚 (自拟) (exact absolute-value penalty)**: $P_\rho=f+\rho\sum|h_j|$; 若 $q(\nu^\star)=f(x^\star)$ 且 $\rho>\lVert\nu^\star\rVert_\infty$, 则 $\arg\min P_\rho=$ 原全局极小集; $\rho=\lVert\nu^\star\rVert_\infty$ 一般不够 (Tut08)
    + **注**: 证明见 `Lec03 constrained slides 讲义` §B–D

- [ ] **Projected Newton (自拟) (projected Newton method)**:
    + **更新**: $x_{k+1}=\arg\min_{z\in C}\bigl\{\nabla f(x_k)^T(z-x_k)+\frac12(z-x_k)^T\nabla^2f(x_k)(z-x_k)\bigr\}$
    + **刻画**: $y=x_{k+1}\Leftrightarrow\bigl(\nabla f(x_k)+H_k(y-x_k)\bigr)^T(v-y)\ge 0\ \forall v\in C$; 不动点 $\Leftrightarrow$ 原极小
    + **误差界**: $\lVert e_{k+1}\rVert\le\lVert H_k^{-1}\rVert\,\lVert H_ke_k-\nabla f(x_k)+\nabla f(x^\star)\rVert$; 证明中**不可**设 $\nabla f(x^\star)=0$ (边界最优) (HW3)
    + **局部二次**: $f$ 为 $\mu$-强凸, Hessian $\rho$-Lipschitz $\Rightarrow\lVert e_{k+1}\rVert\le(\rho/(2\mu))\lVert e_k\rVert^2$; 半径 $r=\mu/\rho$ ($Kr=1/2$) (HW3)
    + **警告**: 简单投影步 $P_C(x-H^{-1}\nabla f)$ 一般 $\ne$ 模型极小, 可收敛到非最优点

- [ ] **Weighted median / 加权中位数** (HW4):
    + **目标**: $F(t)=\sum_i w_i|t-a_i|$ ($w_i>0$)
    + **次微分**: $\partial F(t)=[W_<-W_>-W_=,\ W_<-W_>+W_=]$
    + **最优**: $0\in\partial F(t)\Leftrightarrow W_<(t)\le W/2$ 且 $W_>(t)\le W/2$

---

## 易错点

1. 驻点 $\neq$ 极小; 需二阶 / 凸性
2. 小 $\nabla f$ alone 不保证最优 (非凸时)
3. 魏尔斯特拉斯需紧 + 连续
4. 精确线搜索是选 $\alpha$ 的方法, 方向可为 GD / 牛顿等; 闭式 $g^Tg/(g^TQg)$ 是「二次型 + $p=-g$」特例
5. 牛顿满步在远处可能失败 — 用回溯全球化
6. 病态 $\kappa\gg 1$ 时 GD 沿平坦方向极慢
7. Lasso 的 $\ell_1$ 在 $0$ 不可微; 逻辑回归损失是 NLL $\log(1+e^{-ya^Tx})$, 非指数损失
8. 约束极小不必 $\nabla f=0$; 用可行方向 / VI / KKT
9. Moodle `_handout`=原 slides, `_withnotes`=老师讲义+手写 (勿按字面反着归位)
10. 有限二次惩罚不一定恢复等式可行性; ALM 用乘子更新可固定 $\rho$

---



## 问答沉淀

- [ ] **紧集为何对 Weierstrass 重要**:
  - 保证连续 $f$ 在非空 $C$ 上必取到 global minimizer; 缺闭或缺有界都可能失败
- [ ] **几百页 optional textbook (如 Boyd)**:
  - 仅作参考存放, 不自动生成全文讲义; 需要时按章点名
- [ ] **$x^TAx$ 对 $x$ 的梯度**:
  - 一般 $(A+A^T)x$; $A$ 对称时 $2Ax$
- [ ] **精确线搜索 vs 牛顿方向**:
  - 线搜索选步长; 方向另定. 讲义闭式对应 GD 方向; 牛顿方向在正定二次型上精确线搜索常得 $\alpha=1$
- [ ] **Armijo 的 $c_A$**:
  - 固定超参 $\in(0,1)$; 要求真实下降至少为线性预测的 $c_A$ 倍; 实务常取很小 (如 $10^{-4}$)
- [ ] **Tutorial1 易错 (min 不保凸; 步长过大可升值)**:
  - **假设**: 讨论凸性保持运算, 或对 $L$-光滑 $f$ 做固定步长 GD
  - **结论**: 若干凸函数取 $\min$ **一般不**保持凸; GD 步长过大 (如 $\alpha\ge 2/L$) 时目标值可能上升甚至发散, 不可默认「沿负梯度必降」


---

## Nonsmooth (Lec04)

> 编号规则: slides 本身不编定理号, 条目用 **Lec04 p.{页码}** 标原文位置; 讲义小节号见 `Lec04 nonsmooth slides 讲义.md`.
> 类型分区: 定义 / 命题 / 定理 / 推论 / 算法与公式 / 例. 证明一律在讲义, 这里只留可考陈述.
> 范数: 除 $\lVert\cdot\rVert_1$ 外均为欧氏范数.

### 定义

- [ ] **Lec04 p.2 — Lasso (least absolute shrinkage and selection operator)**:
    + **假设**: $A\in\mathbb{R}^{n\times d}$, $y\in\mathbb{R}^n$, 正则参数 $\lambda>0$
    + **定义**: $F(x)=\dfrac1{2n}\lVert Ax-y\rVert^2+\lambda\lVert x\rVert_1$, $\lVert x\rVert_1=\sum_{j=1}^d|x_j|$; 第一项是数据拟合, 第二项是稀疏惩罚
    + **注**: 凸但不可微 ($x_j=0$ 处有尖角); $x_j=0$ 等于删掉第 $j$ 个特征

- [ ] **Lec04 p.3 — 非光滑与复合优化问题 (nonsmooth and composite optimization problem)**:
    + **设定**: $F:\mathbb{R}^d\to\mathbb{R}$ 凸, 不必可微
    + **复合形式**: $F=f+r$, $f$ 凸且 $L$-光滑, $r$ 凸 (可非光滑); Lasso 是 $f=\frac1{2n}\lVert Ax-y\rVert^2$, $r=\lambda\lVert\cdot\rVert_1$
    + **分工**: 光滑部分用 $\nabla f$ 与下降引理, 非光滑部分用 $\operatorname{prox}_r$

- [ ] **Lec04 p.4 — 次梯度与次微分 (subgradient and subdifferential)**:
    + **假设**: $F:\mathbb{R}^d\to\mathbb{R}$ 凸, $u\in\mathbb{R}^d$
    + **定义**: $s\in\partial F(u)$ $\iff$ $F(v)\ge F(u)+s^T(v-u)$ 对一切 $v\in\mathbb{R}^d$
    + **注**: 即「$s$ 给出 $F$ 的一张全局仿射下界 (支撑超平面)」; 可微点上 $\partial F(u)=\{\nabla F(u)\}$

- [ ] **Lec04 p.13 — 邻近算子 (proximal operator)**:
    + **假设**: $r:\mathbb{R}^d\to\mathbb{R}$ 凸, $z\in\mathbb{R}^d$, $\alpha>0$
    + **定义**: $\operatorname{prox}_{\alpha r}(z)=\arg\min_{x\in\mathbb{R}^d}\bigl\{r(x)+\frac1{2\alpha}\lVert x-z\rVert^2\bigr\}$
    + **注**: $\alpha$ 越小越靠近 $z$, 越大越靠近 $\arg\min r$; 极小点存在且唯一 (见下定理)

- [ ] **Lec04 p.13 — 指示函数 (indicator function)**:
    + **假设**: $C\subseteq\mathbb{R}^d$ 非空闭凸
    + **定义**: $\delta_C(x)=0$ ($x\in C$), $+\infty$ ($x\notin C$)
    + **结论**: $\operatorname{prox}_{\alpha\delta_C}(z)=P_C(z)$ 对一切 $\alpha>0$ (邻近算子退化为投影)

- [ ] **Lec04 p.19 — 邻近梯度步 (proximal-gradient step)**:
    + **假设**: $F=f+r$, $f$ 可微凸, $r$ 凸, $\alpha>0$
    + **定义**: $x^+=\arg\min_{u}Q_\alpha(u;x)=\operatorname{prox}_{\alpha r}\bigl(x-\alpha\nabla f(x)\bigr)$, 其中 $Q_\alpha(u;x)=f(x)+\nabla f(x)^T(u-x)+r(u)+\frac1{2\alpha}\lVert u-x\rVert^2$
    + **特例**: $r=0$ 退化为 GD; $r=\delta_C$ 退化为 PGD

- [ ] **Lec04 p.23 — 邻近梯度的梯度映射 (gradient mapping for proximal gradient)**:
    + **定义**: $G_\alpha(x)=\frac1\alpha\bigl(x-\operatorname{prox}_{\alpha r}(x-\alpha\nabla f(x))\bigr)$, 于是 $x^+=x-\alpha G_\alpha(x)$
    + **用途**: $\lVert G_\alpha(x)\rVert$ 是约束/非光滑平稳性残差, 停机判据 $\lVert G_\alpha(x)\rVert\le\varepsilon$

- [ ] **Lec04 p.20 — 软阈值算子 (soft-thresholding operator)**:
    + **定义**: $[S_\tau(z)]_j=\mathrm{sign}(z_j)\max\{\lvert z_j\rvert-\tau,0\}$, 约定 $\mathrm{sign}(0)=0$
    + **形状**: $\lvert z_j\rvert\le\tau$ 时输出 $0$, 否则向 $0$ 平移 $\tau$

### 命题

- [ ] **Lec04 p.6 — 次微分的和规则 (smooth-plus-convex sum rule)**:
    + **假设**: $f,r:\mathbb{R}^d\to\mathbb{R}$ 凸, $f$ 可微
    + **结论**: $\partial(f+r)(x)=\nabla f(x)+\partial r(x)=\{\nabla f(x)+s:s\in\partial r(x)\}$
    + **注**: 必须有一项可微; 两项都不可微时一般不成立

- [ ] **Lec04 p.6 — 次微分的正数倍 (positive scaling of the subdifferential)**:
    + **假设**: $r$ 凸, $\lambda>0$
    + **结论**: $\partial(\lambda r)(x)=\lambda\,\partial r(x)$

- [ ] **Lec04 p.7 — $\ell_1$ 范数的次微分 (subdifferential of the $\ell_1$ norm)**:
    + **假设**: $x\in\mathbb{R}^d$
    + **结论**: $s\in\partial\lVert x\rVert_1$ $\iff$ $s_j=\mathrm{sign}(x_j)$ ($x_j\neq0$), $s_j\in[-1,1]$ ($x_j=0$)
    + **注**: 坐标可分离; 零坐标给一个区间的斜率, 这是稀疏性的来源

- [ ] **Lec04 p.14 — 邻近点的刻画 (characterization of proximal points)**:
    + **假设**: $r$ 凸, $z\in\mathbb{R}^d$, $\alpha>0$, $u\in\mathbb{R}^d$
    + **结论**: $u=\operatorname{prox}_{\alpha r}(z)$ $\iff$ $\dfrac{z-u}{\alpha}\in\partial r(u)$
    + **注**: 缩放位移是 $r$ 在 $u$ 的一个次梯度

- [ ] **Lec04 p.14 — 标量绝对值的邻近算子 (proximal operator of a scalar absolute value)**:
    + **假设**: $r(t)=\lambda\lvert t\rvert$, $\lambda,\alpha>0$, $z\in\mathbb{R}$
    + **结论**: $\operatorname{prox}_{\alpha r}(z)=\mathrm{sign}(z)\max\{\lvert z\rvert-\alpha\lambda,0\}$

- [ ] **Lec04 p.18 — 复合目标的二次上界 (quadratic majorization of the composite objective)**:
    + **假设**: $f$ 凸且 $L$-光滑, $r$ 凸, $0<\alpha\le1/L$
    + **结论**: $F(u)\le Q_\alpha(u;x)$ 对一切 $u$; 且 $Q_\alpha(x;x)=F(x)$
    + **注**: 上界在 $u=x$ 处取等, 故极小化上界保证 $F$ 不增

- [ ] **Lec04 p.19 — 邻近梯度步的配平方 (completing the square for the proximal-gradient step)**:
    + **结论**: $\nabla f(x)^T(u-x)+\frac1{2\alpha}\lVert u-x\rVert^2=\frac1{2\alpha}\lVert u-(x-\alpha\nabla f(x))\rVert^2-\frac\alpha2\lVert\nabla f(x)\rVert^2$
    + **推论**: 对 $u$ 极小化 $Q_\alpha(\cdot;x)$ 等价于作用 $\operatorname{prox}_{\alpha r}$ 于 $x-\alpha\nabla f(x)$

- [ ] **Lec04 p.22 — 邻近梯度的不动点刻画 (fixed-point characterization of proximal-gradient steps)**:
    + **假设**: $F=f+r$, $f$ 可微凸, $r$ 凸, $\alpha>0$
    + **结论**: $x=\operatorname{prox}_{\alpha r}(x-\alpha\nabla f(x))$ $\iff$ $x\in\arg\min F$
    + **注**: $\varepsilon=0$ 时停机即认证全局极小

- [ ] **Lec04 p.17 — Lasso 的邻近点子问题无闭式 (自拟) (no closed form for the proximal point subproblem of Lasso)**:
    + **假设**: $F(u)=\frac1{2n}\lVert Au-y\rVert^2+\lambda\lVert u\rVert_1$, $A^TA$ 不是对角矩阵
    + **结论**: $\operatorname{prox}_{\alpha F}(x_k)$ 的最优性条件 $\frac1nA^T(Au-y)+\lambda\partial\lVert u\rVert_1+\frac1\alpha(u-x_k)\ni0$ 坐标耦合, 一般无闭式
    + **注**: 只有 $A^TA$ 对角时才能逐坐标软阈值; 这就是要拆 $F=f+r$ 的动机

### 定理

- [ ] **Lec04 p.4 — 次微分的基本性质 (basic properties of the subdifferential)**:
    + **假设**: $F:\mathbb{R}^d\to\mathbb{R}$ 凸
    + **结论**: 对每个 $u$, $\partial F(u)$ 非空, 凸, 紧; 若 $F$ 在 $u$ 可微, 则 $\partial F(u)=\{\nabla F(u)\}$
    + **注**: 紧性给出次梯度法的界 $\lVert s_j\rVert\le G$

- [ ] **Lec04 p.9 — 非光滑最优性条件 (nonsmooth first-order optimality condition)**:
    + **假设**: $F:\mathbb{R}^d\to\mathbb{R}$ 凸
    + **结论**: $x^\star\in\arg\min F$ $\iff$ $0\in\partial F(x^\star)$
    + **推论**: $F=f+r$, $f$ 可微凸, $r$ 凸 $\Rightarrow$ $-\nabla f(x^\star)\in\partial r(x^\star)$; 可微时退回 $\nabla F(x^\star)=0$

- [ ] **Lec04 p.12 — 次梯度法的收敛界 (convergence bound of the subgradient method)**:
    + **假设**: $F$ 凸, 有极小点 $x^\star$; 步长 $\alpha_j>0$; $\lVert x_0-x^\star\rVert\le R$, $\lVert s_j\rVert\le G$ ($j<k$)
    + **结论**: $F(x_k^{\text{best}})-F(x^\star)\le\dfrac{R^2+G^2\sum_{j=0}^{k-1}\alpha_j^2}{2\sum_{j=0}^{k-1}\alpha_j}$
    + **注**: 界是历史最好点的; 不需要下降性, 目标值可以震荡

- [ ] **Lec04 p.13 — 邻近极小点的存在唯一 (existence and uniqueness of the proximal minimizer)**:
    + **假设**: $r:\mathbb{R}^d\to\mathbb{R}$ 凸, $\alpha>0$, $z\in\mathbb{R}^d$
    + **结论**: $\min_x\{r(x)+\frac1{2\alpha}\lVert x-z\rVert^2\}$ 有唯一解
    + **注**: 存在性用 $r$ 在 $z$ 的次梯度证强制; 唯一性用 $\frac1\alpha$-强凸 (Tut09 Q2 给了初等证明)

- [ ] **Lec04 p.15 — 邻近点算法的收敛 (convergence of the proximal point algorithm)**:
    + **假设**: $F$ 凸, 有极小点 $x^\star$, 固定 $\alpha>0$, $x_{j+1}=\operatorname{prox}_{\alpha F}(x_j)$
    + **结论**: $F(x_{k+1})\le F(x_k)$, 且 $0\le F(x_k)-F(x^\star)\le\dfrac{\lVert x_0-x^\star\rVert^2}{2\alpha k}$
    + **注**: $O(1/k)$, 比次梯度 $O(1/\sqrt k)$ 好; 但每步是完整非光滑子问题

- [ ] **Lec04 p.20 — 软阈值定理 (soft-thresholding theorem)**:
    + **假设**: $r(x)=\lambda\lVert x\rVert_1$, $\lambda,\alpha>0$, $\tau=\alpha\lambda$
    + **结论**: $\operatorname{prox}_{\alpha r}(z)=S_{\alpha\lambda}(z)$, 逐坐标 $[S_\tau(z)]_j=\mathrm{sign}(z_j)\max\{\lvert z_j\rvert-\tau,0\}$
    + **注**: 原因是 $\ell_1$ 可分离; 代入邻近梯度即 ISTA

- [ ] **Lec04 p.23 — 邻近梯度的下降引理 (descent lemma for proximal gradient)**:
    + **假设**: $f$ 为 $L$-光滑, $r$ 凸, $F=f+r$, $u=x-\alpha G_\alpha(x)$
    + **结论**: $F(u)\le F(x)-\alpha\bigl(1-\frac{\alpha L}2\bigr)\lVert G_\alpha(x)\rVert^2$; $0<\alpha<2/L$ 且 $G_\alpha\neq0$ 时严格下降; $\alpha=1/L$ 时 $F(x)-F(u)\ge\frac1{2L}\lVert G_{1/L}(x)\rVert^2$
    + **注**: 证明用「光滑性给 $f(u)$ 上界 + 邻近刻画给 $r(u)$ 上界」

- [ ] **Lec04 p.24 — 邻近梯度的线性收敛 (linear convergence of proximal gradient)**:
    + **假设**: $f$ 为 $\mu$-强凸且 $L$-光滑 ($0<\mu\le L$), $r$ 凸, $F=f+r$, $x^\star$ 唯一极小, $\alpha=1/L$
    + **结论**: $F(x_k)-F(x^\star)\le\bigl(1-\frac\mu L\bigr)^k\bigl(F(x_0)-F(x^\star)\bigr)$
    + **注**: 与强凸 GD 同形式; 证明中在 $x\to x^\star$ 连线上取 $y=(1-\theta)x+\theta x^\star$, $\theta=\mu/L$ 消去距离项

- [ ] **Lec04 §9.4 拓展 — 凸复合目标的 $O(1/k)$ (自拟) (O(1/k) rate for convex composite objectives)**:
    + **假设**: $f$ 凸且 $L$-光滑, $r$ 凸, $F=f+r$, 取 $\alpha=1/L$, $x^\star$ 是极小点
    + **结论**: $F(x_k)-F(x^\star)\le\dfrac{L\lVert x_0-x^\star\rVert^2}{2k}$
    + **注**: slides 未印, 讲义 §9.4 末作拓展给出思路; 与 Lec03 的 PGD $O(1/k)$ 证明逐行对应

### 推论

- [ ] **Lec04 p.12 — 次梯度法的 $O(1/\sqrt k)$ 步长 (corollary: $O(1/\sqrt k)$ subgradient bound)**:
    + **假设**: 同上定理, 取常步长 $\alpha_j=R/(G\sqrt k)$
    + **结论**: $F(x_k^{\text{best}})-F(x^\star)\le RG/\sqrt k$
    + **注**: 常步长类里最优 (对 $\alpha$ 极小化界得 $\alpha=R/(G\sqrt k)$); 步长随预算 $k$ 变, 同一次运行内不变

- [ ] **Lec04 p.14 — 邻近算子不动点即极小点 (proximal fixed point iff minimizer)**:
    + **假设**: $r$ 凸, $\alpha>0$
    + **结论**: $x=\operatorname{prox}_{\alpha r}(x)$ $\iff$ $x\in\arg\min r$
    + **注**: 即 $0\in\partial r(x)$

### 算法与公式

- [ ] **Lec04 p.10 — 次梯度法 (subgradient method)**:
    + **更新**: 选 $s_j\in\partial F(x_j)$, $x_{j+1}=x_j-\alpha_j s_j$
    + **注**: 负次梯度**不必**是下降方向; 常步长一般只在最优点附近循环, 不收敛 (p.11 的 $|t|$ 例)

- [ ] **Lec04 p.15 — 邻近点算法 (proximal point algorithm, PPA)**:
    + **更新**: $x_{j+1}=\operatorname{prox}_{\alpha F}(x_j)=\arg\min_u\{F(u)+\frac1{2\alpha}\lVert u-x_j\rVert^2\}$
    + **保证**: 单调, $O(1/k)$; 代价是每步解完整非光滑子问题

- [ ] **Lec04 p.22 — 邻近梯度法 (proximal gradient method)**:
    + **假设**: $F=f+r$, $f$ 凸 $L$-光滑, $r$ 凸, $\alpha=1/L$, 容差 $\varepsilon\ge0$
    + **更新**: $u_k=\operatorname{prox}_{\alpha r}(x_k-\alpha\nabla f(x_k))$; 停机 $\lVert x_k-u_k\rVert/\alpha\le\varepsilon$; 否则 $x_{k+1}=u_k$
    + **保证**: 每步下降 (下降引理); 凸 $O(1/k)$ (拓展); $f$ 强凸时线性

- [ ] **Lec04 p.20 — ISTA 更新 (iterative shrinkage-thresholding algorithm)**:
    + **假设**: Lasso $F=\frac1{2n}\lVert Ax-y\rVert^2+\lambda\lVert x\rVert_1$, 步长 $\alpha$
    + **更新**: $x_{k+1}=S_{\alpha\lambda}\bigl(x_k-\frac\alpha nA^T(Ax_k-y)\bigr)$
    + **注**: 即 $\operatorname{prox}_{\alpha\lambda\lVert\cdot\rVert_1}$ 作用在梯度步上; 一步 $O(nd)$

- [ ] **Lec04 p.9 — Lasso 的最优性条件 (optimality conditions for Lasso)**:
    + **假设**: Lasso 目标, $f=\frac1{2n}\lVert Ax-y\rVert^2$, $\nabla f=\frac1nA^T(Ax-y)$
    + **结论**: $0\in\nabla f(x^\star)+\lambda\partial\lVert x^\star\rVert_1$ $\iff$ ($x^\star_j\neq0$ 时 $\nabla_jf(x^\star)=-\lambda\,\mathrm{sign}(x^\star_j)$; $x^\star_j=0$ 时 $\lvert\nabla_jf(x^\star)\rvert\le\lambda$)
    + **阈值**: $\lambda\ge\frac1n\lVert A^Ty\rVert_\infty$ 时 $x^\star=0$ 是最优

### 例

- [ ] **Lec04 p.5 — $|t|$ 的次微分 (subdifferential of the absolute value)**:
    + **结论**: $\partial|t|=\{1\}$ ($t>0$), $[-1,1]$ ($t=0$), $\{-1\}$ ($t<0$)
    + **注**: $t=0$ 是区间, 尖角对应斜率不唯一

- [ ] **Lec04 p.7 — $\ell_1$ 次微分的多点例 (subdifferential of $\ell_1$ at a point)**:
    + **结论**: 在 $x=(2,0,-1)^T$ 处 $\partial\lVert x\rVert_1=\{(1,t,-1)^T:t\in[-1,1]\}$

- [ ] **Lec04 p.8 — 一维 hinge loss 的次微分 (subdifferential of the one-dimensional hinge loss)**:
    + **结论**: $\ell(x)=\max\{0,1-x\}$; $\partial\ell=\{ -1\}$ ($x<1$), $[-1,0]$ ($x=1$), $\{0\}$ ($x>1$)

- [ ] **Lec04 p.11 — 次梯度法在 $|t|$ 上的常步长循环 (constant-step cycling of the subgradient method on $|t|$)**:
    + **结论**: $\alpha=0.5$ 从 $0.8$ 出发: $0.8\to0.3\to-0.2\to0.3\to\cdots$; $\alpha=0.2$ 从 $0.1$ 出发: $0.1\to-0.1\to0.1\to\cdots$
    + **注**: 一旦 $\lvert t_k\rvert<\alpha$ 就进入二周期 $\lvert t_{k+2}\rvert=\lvert t_k\rvert$; 减小常步长只缩小振幅

- [ ] **Lec04 p.16 — PPA 与次梯度法在 $|t|$ 上 (PPA versus subgradient on $|t|$)**:
    + **结论**: 同一 $\alpha=0.5$ 从 $0.8$ 出发, PPA 走 $0.8\to0.3\to0\to0$, 两步到零; 次梯度法持续震荡

- [ ] **Lec04 p.21 — ISTA 与次梯度法在 Lasso 上 (ISTA versus subgradient on Lasso)**:
    + **设定**: 常步长, 纵轴为历史最好目标间隙 (对数)
    + **结论**: ISTA 明显更快; 理论上是 $O(1/k)$ (强凸线性) 对 $O(1/\sqrt k)$

---

## Constrained 新版增补 (Lec03, 44 页版)

> 44 页新版把主要结论压得更紧, 下面补三条新版明确写出、旧版速查里没有单列的陈述. 编号用 Lec03 p.{页码}. 新版删去的 B.5 二阶条件, B.10 Farkas 证明, C.6 对偶无闭式, D.9 ALM 局部收敛已在讲义标「旧版有、新版无」, 需要时按讲义查阅, 速查不再重复.

- [ ] **Lec03 p.32 — Slater 条件 (Slater's condition)**:
    + **假设**: $f,g_1,\ldots,g_m$ 凸, 每个 $h_j$ 仿射, $p^\star\in\mathbb{R}$, 且存在严格可行点 $\bar x$: $g_i(\bar x)<0$ 对一切 $i$, $h(\bar x)=0$
    + **结论**: $d^\star=p^\star$, 且对偶最优值被某个 $(\lambda,\nu)$, $\lambda\ge0$ 取到 (强对偶成立)
    + **注**: 充分不必要; 仅凸性不足以保证强对偶; 无等式时 $2\bar x$ 这类构造常给出严格可行性

- [ ] **Lec03 p.39 — 二次惩罚子问题的条件数 (自拟) (conditioning of the quadratic penalty subproblem)**:
    + **假设**: $\min\frac12\lVert x-x_0\rVert_Q^2$ 型问题 $f=\frac12\bigl((x_1-2)^2+x_2^2\bigr)$, 约束 $x_1=0$, 二次惩罚 $Q_\rho$
    + **公式**: $\nabla^2Q_\rho=\mathrm{diag}(1+\rho,1)$, $\kappa=\lambda_{\max}/\lambda_{\min}=1+\rho$; 违反量 $|h(x_\rho)|=2/(1+\rho)$
    + **注**: $\rho\uparrow$ 时违反量按 $1/\rho$ 降, 条件数按 $\rho$ 升, 子问题越来越病态; 这正是要 ALM 的动机

- [ ] **Lec03 p.42 — ALM 的双残差停机 (自拟) (ALM stopping via feasibility and stationarity residuals)**:
    + **假设**: $\min f$, $h(x)=0$, ALM 内层近似求解
    + **结论**: 同时监控可行性 $\lVert h(x)\rVert$ 与平稳性 $\lVert\nabla f(x)+J_h(x)^T\nu\rVert$; 精确内层时 $\nu_{k+1}=\nu_k+\rho h(x_{k+1})$ 使平稳条件成立, 只剩可行性要追
    + **注**: 内层近似时只看 $\lVert h\rVert$ 会把「可行但非平稳」误判为收敛

---

## Stochastic optimization (Lec05)

> 编号规则: slides 本身不编定理号, 条目用 **Lec05 p.{页码}** 标原文位置; 讲义未命名而自行整理的性质标 `(自拟)`.
> 类型分区: 定义 / 命题 / 定理 / 推论 / 算法与公式 / 例. 证明一律在 `Lec/Lec05 stochastic slides 讲义.md`, 这里只留可考陈述.
> 设定: 有限和 $F(x)=\frac1n\sum_{i=1}^n\ell_i(x)$, batch 梯度 $g_k=\frac1b\sum_{i\in B_k}\nabla\ell_i(x_k)$; 范数为欧氏范数, 条件期望都相对第 $k$ 步的 batch. $L$ 光滑常数, $\mu$ 强凸常数, $\kappa=L/\mu$.

### 定义

- [ ] **Lec05 p.2 — 有限和优化问题 (finite-sum minimization)**:
    + **假设**: 样本 $i$ 上的损失 $\ell_i:\mathbb{R}^d\to\mathbb{R}$ 可微, 样本量 $n$
    + **定义**: $\min_{x\in\mathbb{R}^d}F(x)$, $F(x)=\frac1n\sum_{i=1}^n\ell_i(x)$; 神经网络里 $\ell_i(x)=L(h(a_i;x),y_i)$
    + **注**: 全梯度 GD 每步 $\Theta(nd)$ (一次全量遍历), 是 p.3 的瓶颈所在

- [ ] **Lec05 p.4 — mini-batch SGD (小批量随机梯度下降)**:
    + **假设**: $x_0\in\mathbb{R}^d$, batch 大小 $b\ge1$, 正步长 $\alpha_k$
    + **更新**: 抽 $B_k$ ($\lvert B_k\rvert=b$), $g_k=\frac1b\sum_{i\in B_k}\nabla\ell_i(x_k)$, $x_{k+1}=x_k-\alpha_kg_k$
    + **注**: batch 内所有梯度在同一点 $x_k$ 求值; 一步代价 $\Theta(bd)$; $b=1$ 为纯 SGD, $b=n$ 退回 GD

- [ ] **Lec05 p.5 — 三种抽样方案 (with / without replacement, random reshuffling)**:
    + **定义**: 有放回均匀 (逐下标独立抽, 批内可重复); 无放回均匀 (抽 $b$ 元子集); 随机重排 (每 epoch 打乱再切块, 一个 epoch 内每样本用一次)
    + **结论**: 前两个给每个下标期望权重 $1/n$, 故**条件**无偏; 随机重排只有**边际**无偏, epoch 内部不条件无偏
    + **注**: p.7 的定理假设的是条件无偏, 随机重排严格来说不满足

- [ ] **Lec05 p.6 — 单样本梯度方差 (mean squared error of one sampled gradient)**:
    + **定义**: $\sigma^2(x_k)=\dfrac1n\sum_{i=1}^n\lVert\nabla\ell_i(x_k)-\nabla F(x_k)\rVert^2$
    + **注**: 与 $b$ 无关; batch 梯度的均方根误差是 $\sigma(x_k)/\sqrt b$

- [ ] **Lec05 p.8 — 重球动量 (heavy-ball momentum)**:
    + **假设**: $x_{-1}=x_0$, $\alpha>0$, $0\le\beta<1$
    + **定义**: $x_{k+1}=x_k-\alpha\nabla F(x_k)+\beta(x_k-x_{k-1})$
    + **注**: 把上一步**位移**按比例 $\beta$ 前推; 沿谷方向累加、摆动方向相消

- [ ] **Lec05 p.9 — 前瞻点 (look-ahead point)**:
    + **定义**: $d_k=x_k-x_{k-1}$, $y_k=x_k+\beta d_k$
    + **两种动量**: 重球 $x_{k+1}=y_k-\alpha\nabla F(x_k)$ (当前点梯度); Nesterov $x_{k+1}=y_k-\alpha\nabla F(y_k)$ (前瞻点梯度)

- [ ] **Lec05 p.11 — 动量的 EMA 形式 (exponential moving average)**:
    + **定义**: $m_k=-\frac{1-\beta}{\alpha}(x_k-x_{k-1})$, 则 $m_{k+1}=\beta m_k+(1-\beta)g_k$, $x_{k+1}=x_k-\frac{\alpha}{1-\beta}m_{k+1}$
    + **注**: 等效步长是 $\alpha/(1-\beta)$ ($\beta=0.9$ 时 $10\alpha$); 权重和 $1-\beta^{k+1}$, 故 $m$ 有偏, 这正是 Adam 偏差修正的对象

- [ ] **Lec05 p.12 — 预条件 (preconditioning)**:
    + **定义**: 用 $d_k=-H_k^{-1}\nabla F(x_k)$ 当方向, $H_k\in\mathbb{R}^{d\times d}$ 估计 $x_k$ 处曲率; $x_{k+1}=x_k+\alpha d_k$
    + **特例**: $H_k=\nabla^2F(x_k)$ 即 Newton ($O(d^2)$ 存储 / $O(d^3)$ 求解); $H_k=\operatorname{diag}(h_k)$ 只 $O(d)$, 第 $j$ 坐标有效步长 $\alpha/h_{k,j}$

- [ ] **Lec05 p.13 — AdaGrad**:
    + **假设**: $x_0$, $v_0=0$, $\alpha>0$, $\varepsilon>0$
    + **更新**: $v_{k+1}=v_k+g_k\odot g_k$; $x_{k+1,j}=x_{k,j}-\dfrac{\alpha}{\sqrt{v_{k+1,j}}+\varepsilon}g_{k,j}$
    + **注**: 对角预条件 $h_{k,j}=\sqrt{v_{k+1,j}}+\varepsilon$; $v$ 累积平方故步长单调减; $\varepsilon$ 保证分母非零

- [ ] **Lec05 p.15 — Adam**:
    + **假设**: $x_0$, $m_0=v_0=0$, $\alpha_k>0$, $\beta_1,\beta_2\in[0,1)$, $\varepsilon>0$
    + **更新**: $m_{k+1}=\beta_1m_k+(1-\beta_1)g_k$; $v_{k+1}=\beta_2v_k+(1-\beta_2)(g_k\odot g_k)$; $\hat m=\frac{m_{k+1}}{1-\beta_1^{k+1}}$, $\hat v=\frac{v_{k+1}}{1-\beta_2^{k+1}}$; $x_{k+1}=x_k-\alpha_k\frac{\hat m}{\sqrt{\hat v}+\varepsilon}$
    + **注**: $v_k$ **非**单调增 (与 AdaGrad 的关键差别); 常用 $\beta_1=0.9$, $\beta_2=0.999$

- [ ] **Lec05 p.17 — weight decay (权重衰减)**:
    + **定义**: $x_{k+1}\leftarrow x_k-\lambda_kx_k=(1-\lambda_k)x_k$, $\lambda_k\ge0$; 惩罚大参数的正则化
    + **注**: 叠加在梯度步上时等价于 $\ell_2$ 惩罚 $\frac{\lambda}{2\alpha}\lVert x\rVert^2$ 的梯度步 (系数依赖 $\alpha$); 但它**不是** prox 步

- [ ] **Lec05 p.18 — 矩阵符号函数 (matrix sign, msign)**:
    + **假设**: $M_k=U_r\Sigma_rV_r^T$ 为紧 SVD, 秩 $r$
    + **定义**: $\operatorname{msign}(M_k)=U_rV_r^T$
    + **注**: 非零奇异值全为 $1$, 故 $\lVert W_{k+1}-W_k\rVert_{\mathrm{op}}=\alpha_k$; $1\times1$ 时退化为 $\operatorname{sign}$

### 命题

- [ ] **Lec05 p.5 — 两种均匀抽样的无偏性 (unbiasedness of uniform sampling)**:
    + **假设**: $x_k$ 给定; $B_k$ 为有放回均匀样本或均匀 $b$ 元子集
    + **结论**: $\mathbb{E}[g_k\mid x_k]=\nabla F(x_k)$
    + **注**: 无放回用「每个下标入选概率 $b/n$」; 随机重排只有边际无偏

- [ ] **Lec05 p.6 — mini-batch 梯度的方差 (variance of a mini-batch gradient)**:
    + **假设**: 给定 $x_k$, $b$ 个下标独立均匀**有放回**取自 $\{1,\dots,n\}$
    + **结论**: $\mathbb{E}[g_k\mid x_k]=\nabla F(x_k)$, $\mathbb{E}[\lVert g_k-\nabla F(x_k)\rVert^2\mid x_k]=\dfrac{\sigma^2(x_k)}{b}$
    + **注**: RMSE $=\sigma/\sqrt b$: 误差减半要 $b$ 乘 $4$

- [ ] **Lec05 p.6 — 无放回抽样的方差修正 (自拟) (finite population correction)**:
    + **假设**: 同上, 但 $B_k$ 为均匀 $b$ 元子集 ($b\le n$)
    + **结论**: 均方误差 $=\dfrac{\sigma^2}{b}\cdot\dfrac{n-b}{n-1}\le\dfrac{\sigma^2}{b}$; $b=n$ 时为 $0$
    + **注**: 证明用 $\sum_{j\neq l}\langle Z_j,Z_l\rangle=-n\sigma^2$ 得不同下标协方差 $-\sigma^2/(n-1)$

- [ ] **Lec05 p.11 — 动量即梯度的 EMA (momentum as an EMA of gradients)**:
    + **假设**: 重球更新, $m_k=-\frac{1-\beta}{\alpha}(x_k-x_{k-1})$, $m_0=0$
    + **结论**: $m_{k+1}=\beta m_k+(1-\beta)g_k$; $x_{k+1}=x_k-\frac{\alpha}{1-\beta}m_{k+1}$; 且 $m_{k+1}=(1-\beta)\sum_{j\le k}\beta^{k-j}g_j+\beta^{k+1}m_0$
    + **注**: 系数和 $1-\beta^{k+1}$ (有偏); 符号相反的梯度在平均里相消

- [ ] **Lec05 p.12 — 正定预条件给下降方向 (自拟) (positive-definite preconditioner yields descent)**:
    + **假设**: $H_k\succ0$, $\nabla F(x_k)\neq0$
    + **结论**: $\langle\nabla F(x_k),-H_k^{-1}\nabla F(x_k)\rangle=-\nabla F(x_k)^TH_k^{-1}\nabla F(x_k)<0$, 故 $d_k$ 是下降方向

- [ ] **Lec05 p.15 — 偏差修正消除 EMA 的偏 (bias correction)**:
    + **假设**: $m_{k+1}=\beta_1m_k+(1-\beta_1)g_k$, $m_0=0$, 各步 $\mathbb{E}g_j=\nabla F$
    + **结论**: $\mathbb{E}m_{k+1}=(1-\beta_1^{k+1})\nabla F$, 故 $\mathbb{E}\hat m_{k+1}=\nabla F$; $v$ 同理
    + **注**: $k=0$ 处最要紧: $\beta_1=0.9$ 时 $m_1=0.1g_0$; $\beta_2=0.999$ 时不修正的第一步是正确值的 $3.16$ 倍

- [ ] **Lec05 p.17 — weight decay 是 $\ell_2$ 惩罚的梯度步 (weight decay as a gradient step on $\ell_2$)**:
    + **假设**: $x_{k+1}=x_k-\alpha\nabla F(x_k)-\lambda x_k$
    + **结论**: 恰为 $G(x)=F(x)+\frac{\lambda}{2\alpha}\lVert x\rVert^2$ 的步长 $\alpha$ 的 GD
    + **注**: 与 $\operatorname{prox}_{\alpha\cdot\frac\lambda2\lVert\cdot\rVert^2}$ 的收缩因子 $1/(1+\alpha\lambda)$ 只一阶相同, 不是 prox

- [ ] **Lec05 p.17 — $\ell_2$ 版 Adam 与 AdamW 不等价 (自拟) (decoupled weight decay)**:
    + **假设**: 自适应方法; 单坐标 $x=1$, $\lambda=0.1$, $\alpha=0.1$, 稳态
    + **结论**: 把 $\lambda x$ 放进梯度的衰减量是 $\alpha\frac{\lambda x}{\lvert g\rvert+\lambda x}\propto1/\lvert g\rvert$; AdamW 的衰减量恒为 $\lambda x$
    + **注**: $\lvert g\rvert=100$ 时前者 $0.0001$、后者 $0.1$, 差 $1000$ 倍: 惩罚进梯度会被 $1/\sqrt{\hat v}$ 扭曲

### 定理

- [ ] **Lec05 p.7 — mini-batch SGD 的收敛 (convergence of mini-batch SGD)**:
    + **假设**: $F$ 为 $L$-光滑, 下界 $F_{\inf}$; $\alpha=1/(L\sqrt K)$; 条件无偏 $\mathbb{E}[g_k\mid x_k]=\nabla F(x_k)$, 方差 $\le\sigma^2/b$
    + **结论 (平稳性)**: 对可非凸的 $F$, $\dfrac1K\sum_{k=0}^{K-1}\mathbb{E}\lVert\nabla F(x_k)\rVert^2\le\dfrac{2L(F(x_0)-F_{\inf})+\sigma^2/b}{\sqrt K}$
    + **结论 (超额损失)**: 若 $F$ 凸, 极小点 $x^\star$, 则 $\mathbb{E}[F(\bar x_K)]-F(x^\star)\le\dfrac{L\lVert x_0-x^\star\rVert^2+\sigma^2/(Lb)}{2\sqrt K}$, $\bar x_K=\frac1K\sum_{k<K}x_k$
    + **注**: 两个界都 $O(1/\sqrt K)$; 噪声项 $1/b$ 不随 $K$ 消失; 第一式证明显式给出常数, 第二式常数略松 (见讲义 3.3)

- [ ] **Lec05 p.10 — 强凸下 Nesterov 的加速 (Nesterov acceleration under strong convexity)**:
    + **假设**: $F$ 为 $L$-光滑且 $\mu$-强凸, $0<\mu\le L$, $\kappa=L/\mu$; $x_{-1}=x_0$, $\alpha=1/L$, $\beta=\frac{\sqrt\kappa-1}{\sqrt\kappa+1}$
    + **结论**: $F(x_k)-F(x^\star)\le2\bigl(1-1/\sqrt\kappa\bigr)^k\bigl(F(x_0)-F(x^\star)\bigr)$
    + **注**: 同 $\alpha$ 的 GD 只有 $(1-1/\kappa)^k$; 减半需 $O(\sqrt\kappa)$ 对 $O(\kappa)$ 步; 界是函数值且为确定性 (全梯度)

- [ ] **Lec05 p.14 — AdaGrad 的收敛 (convergence of AdaGrad)**:
    + **假设**: $F$ 凸, 极小点 $x^\star$; 固定 $\alpha,\varepsilon>0$; $\mathbb{E}[g_k\mid x_k]=\nabla F(x_k)$; $\mathbb{E}\lVert g_k\rVert^2\le G^2$, $\lVert x_k-x^\star\rVert\le R$ 几乎必然
    + **结论**: $\mathbb{E}[F(\bar x_K)]-F(x^\star)\le\dfrac{C}{\sqrt K}$, $C$ 不依赖 $K$ (可依赖 $\alpha,\varepsilon,d,R,G$)
    + **注**: $\alpha$ 可固定不随 $K$ 衰减, 因为累积平方自动提供 $1/\sqrt K$ 的缩放; 代价是 $C$ 含 $\sqrt d$

- [ ] **Lec05 p.16 — Adam 的收敛 (convergence of Adam)**:
    + **假设**: $F$ 为 $L$-光滑且有下界; 条件无偏, $\lVert g_k\rVert\le G$ 几乎必然; 固定 $\varepsilon>0$, $\beta_2\in[0,1)$; 取 $\beta_1=1-1/\sqrt K$, $\alpha=\varepsilon/(2L\sqrt K)$
    + **结论**: $\dfrac1K\sum_{k=0}^{K-1}\mathbb{E}\lVert\nabla F(x_k)\rVert^2\le\dfrac{C}{\sqrt K}$, $C$ 不依赖 $K$
    + **注**: 与 SGD 同阶 (slides 自己指出仍有改进空间); 读法是「跑完随机抽一个 $x_k$」

- [ ] **Lec05 p.18 — msign 是谱范数单位球上的极大点 (msign as the dual of the spectral norm)**:
    + **假设**: $M=U_r\Sigma_rV_r^T$ 为紧 SVD, 奇异值 $\sigma_1\ge\cdots\ge\sigma_r>0$
    + **结论**: $\operatorname{msign}(M)=\arg\max_{\lVert X\rVert_{\mathrm{op}}\le1}\langle M,X\rangle$, 极大值 $=\lVert M\rVert_*=\sum_i\sigma_i$
    + **注**: 于是 Muon 一步 = 谱范数信赖域下的最速下降; 满秩时 $\operatorname{msign}(M)=\nabla\lVert M\rVert_*=UV^T$, 一般 $\in\partial\lVert M\rVert_*$ (与 Lec04 §2.2 的 $\partial\lvert t\rvert=\operatorname{sign}$ 平行)

- [ ] **Lec05 p.18 — Newton--Schulz 的标量收敛 (scalar Newton--Schulz)**:
    + **假设**: $x_{t+1}=\frac12x_t(3-x_t^2)$, $0<\lvert x_0\rvert<\sqrt3$
    + **结论**: $x_t\to\operatorname{sign}(x_0)$, 误差 $e_{t+1}=e_t^2+O(e_t^3)$ 平方收敛
    + **注**: 不动点 $0,\pm1$; $\lvert x_0\rvert>\sqrt3$ 会翻号 ($x_0=2\to-1$), 故矩阵情形先缩放 $X_0=M/\lVert M\rVert_F$

### 推论

- [ ] **Lec05 p.10 — 减半所需步数 (iterations to halve the gap)**:
    + **假设**: 同 p.10 定理
    + **结论**: GD 约 $\kappa\log2\approx0.69\kappa$ 步, Nesterov 约 $\sqrt\kappa\log4\approx1.39\sqrt\kappa$ 步
    + **注**: $\kappa=100$: GD $69$ 步, Nesterov $14$ 步

- [ ] **Lec05 p.7 — 无噪声时退回 Lec02 的 $O(1/K)$ (自拟)**:
    + **假设**: $\sigma=0$, $\alpha=1/L$
    + **结论**: 同一条证明给 $\frac1K\sum\lVert\nabla F(x_k)\rVert^2\le2L(F(x_0)-F_{\inf})/K$, 即 Lec02 的 GD 速率
    + **注**: $1/\sqrt K$ 的损失纯粹来自把步长压到 $1/(L\sqrt K)$, 不是 SGD 的固有速率

- [ ] **Lec05 p.18 — 向量情形的 msign 是归一化梯度 (自拟)**:
    + **假设**: $q=1$, $M=w\in\mathbb{R}^p$ (列向量)
    + **结论**: $\operatorname{msign}(w)=w/\lVert w\rVert$, 即 normalized GD; 故 Muon 是 sign-SGD 的矩阵推广

- [ ] **Lec05 p.18 — Newton--Schulz 的矩阵情形 (自拟)**:
    + **假设**: $X_0=M/\lVert M\rVert_F$ (所有奇异值落在 $(0,1]$)
    + **结论**: $X_t=U\Sigma_tV^T$ 逐奇异值做标量迭代, $t=O(\log\log(1/\text{精度}))$ 步得 $\operatorname{msign}(M)$
    + **注**: 不需 SVD, 只需几次矩阵乘法; 「逐奇异值解耦」是它便宜的原因

### 算法与公式

- [ ] **Lec05 p.3 — 全梯度步的代价 (cost of one full gradient step)**:
    + **数据**: FineWeb $>18.5$ 万亿 token / DeepSeek-V4-Pro 1.6 万亿参数; ResNet-50 $2560$ 万参数
    + **换算**: 输入 $74$ TB (4 B/token), 权重 $3.2$ TB (16 bit/参数), 一次过完的残差流 $\approx265$ PB
    + **注**: 梯度累积省显存但仍需全量遍历; 这才需要「用少量样本估梯度 + 更频繁更新」

- [ ] **Lec05 p.11 — 带动量的 mini-batch SGD (mini-batch SGD with momentum)**:
    + **更新**: 抽 $B_k$ 得 $g_k$; $x_{k+1}=x_k-\alpha g_k+\beta(x_k-x_{k-1})$, $x_{-1}=x_0$, $0\le\beta<1$
    + **注**: 与 EMA 写法等价; 噪声稳态幅度 $\propto\alpha\sigma/\sqrt{b(1-\beta^2)}$ (自拟), 故需配合更小步长

- [ ] **Lec05 p.13 — AdaGrad 累积器 (AdaGrad accumulator)**:
    + **公式**: $v_{k+1}=v_k+g_k\odot g_k$ (Hadamard 积 $(u\odot v)_j=u_jv_j$), $\;h_{k,j}=\sqrt{v_{k+1,j}}+\varepsilon$
    + **行为**: $v$ 单调增 $\Rightarrow$ 每坐标步长单调减; 步长上界 $\alpha/\varepsilon$

- [ ] **Lec05 p.15 — Adam 的两个 EMA (two EMAs of Adam)**:
    + **一阶**: $m_{k+1}=\beta_1m_k+(1-\beta_1)g_k$ (动量, 估梯度)
    + **二阶**: $v_{k+1}=\beta_2v_k+(1-\beta_2)(g_k\odot g_k)$ (预条件, 估平方)
    + **注**: $\varepsilon$ 加在分母**外面** ($\sqrt{\hat v}+\varepsilon$), 给步长上界 $\alpha/\varepsilon$

- [ ] **Lec05 p.17 — AdamW 更新 (AdamW update)**:
    + **更新**: 与 Adam 同算 $m,v,\hat m,\hat v$, 再 $x_{k+1}=x_k-\alpha_k\dfrac{\hat m_{k+1}}{\sqrt{\hat v_{k+1}}+\varepsilon}-\lambda_kx_k$
    + **注**: 衰减直接作用在权重上, 不经 $m,v$; slides 称其为训练 LLM 的默认优化器

- [ ] **Lec05 p.18 — Muon 更新 (Muon update)**:
    + **更新**: $M_k=\beta M_{k-1}+(1-\beta)G_k$, $W_{k+1}=W_k-\alpha_k\operatorname{msign}(M_k)$, $M_{-1}=0$
    + **注**: 用于矩阵形状的权重; $\operatorname{msign}$ 用 Newton--Schulz 近似

- [ ] **Lec05 p.18 — Newton--Schulz 迭代 (Newton--Schulz iteration)**:
    + **公式**: $X_{t+1}=\frac12X_t(3I-X_t^TX_t)$
    + **注**: $X_t$ 与 $M$ 同左右奇异向量, 各奇异值独立地做 $x\mapsto\frac12x(3-x^2)$

### 例

- [ ] **Lec05 p.6 — 四个样本的方差 (variance with four samples)**:
    + **设定**: $n=4$, 梯度 $1,1,-1,-1$ (一维), 故 $\nabla F=0$, $\sigma^2=1$; $b=2$
    + **结论**: 有放回 MSE $=1/2$ (RMSE $0.707$); 无放回 MSE $=2/3$

- [ ] **Lec05 p.8–10 — 二维二次型 $\kappa=100$ 上的三种方法 (three methods on an ill-conditioned quadratic)**:
    + **设定**: $f=\frac12(x_1^2+100x_2^2)$, $\mu=1$, $L=100$
    + **结论**: GD ($\alpha=1/L$) 减半 $69$ 步; 重球 ($\alpha=0.0331,\beta=0.6694$) 最坏谱半径 $\sqrt\beta=0.818$, 约 $4$ 步; Nesterov 保证 $14$ 步
    + **注**: 重球的优势只在**无噪二次型**上; 有噪声时动量放大噪声

- [ ] **Lec05 p.13 — AdaGrad 一维小例 (one-dimensional AdaGrad)**:
    + **设定**: $\alpha=0.1$, $\varepsilon=0$, $x_0=1$, $g\equiv2$
    + **结论**: $1\to0.9\to0.8293\to0.7716$; 位移按 $1/\sqrt{k+1}$ 衰减, 总位移 $\propto2\sqrt K$

- [ ] **Lec05 p.15 — 偏差修正的倍数 (size of the bias correction)**:
    + **设定**: $\beta_1=0.9$, $\beta_2=0.999$, $k=0$
    + **结论**: 未修正时 $m_1=0.1g_0$, $\sqrt{v_1}=0.0316\lvert g_0\rvert$, 第一步是正确值的 $3.16$ 倍

- [ ] **Lec05 p.17 — $\ell_2$ 衰减量随梯度变化 (decay strength under $\ell_2$ vs AdamW)**:
    + **设定**: 单坐标 $x=1$, $\lambda=0.1$, $\alpha=0.1$
    + **结论**: $\lvert g\rvert=0.001$ 时 $\ell_2$ 版衰减 $0.099$; $\lvert g\rvert=100$ 时 $0.0001$; AdamW 恒为 $0.1$

- [ ] **Lec05 p.18 — Newton--Schulz 手算 (hand iteration of Newton--Schulz)**:
    + **设定**: $x_0=0.5$
    + **结论**: $0.5\to0.6875\to0.8690\to0.9753\to0.99970$; $x_0=2$ 则 $x_1=-1$ (翻号)
