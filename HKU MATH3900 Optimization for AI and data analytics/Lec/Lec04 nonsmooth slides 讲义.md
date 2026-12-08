# Nonsmooth Optimization: 非光滑优化

- **来源**: `Lec/Lec04 nonsmooth slides.pdf` (**24 页**; Moodle `_handout` = 原 slides)
- **核对**: `Lec/Lec04 nonsmooth slides long.pdf` (91 帧; 动画分帧, 逐帧比对后与 slides 的 24 页内容一致, 没有额外知识点或习题)
- **课程**: MATH3900, Prof. Lexiao Lai, 2026–27 S1
- **位置**: 承接 Lec02 (光滑无约束) 与 Lec03 (约束); 本讲把「可微」这条前提去掉
- **说明**: 每个定理 / 命题 / 推论 / 带保证的公式后面紧跟 **证明** 或 **证明思路**. 除 $\lVert\cdot\rVert_1$ 外, 范数都是欧氏范数 (Euclidean norm) $\lVert\cdot\rVert$. 可手算的小例就地给出. 下降引理 (descent lemma), $L$-光滑 ($L$-smooth), 强凸 (strong convexity) 的原始陈述见 Lec02 与 cheatsheet.

---

## 这一讲在回答什么

Lec02 的一阶条件是 $\nabla f(x^\star)=0$, 前提是 $f$ 可微. Lasso (least absolute shrinkage and selection operator) 的目标

$$
F(x)=\frac1{2n}\lVert Ax-y\rVert^2+\lambda\lVert x\rVert_1
$$

在 $x_j=0$ 的地方有尖角, 梯度不存在, 可 Lec02 的整套机器 (下降引理, $\nabla f=0$, 二次收敛) 都建立在梯度上. 这一讲要补三件事:

1. **用什么替代梯度.** 在尖角处, 把「一条切线」换成「一族支撑超平面」, 得到次梯度 (subgradient) 与次微分 (subdifferential) $\partial F(x)$; 最优性条件从 $\nabla F=0$ 变成 $0\in\partial F(x^\star)$.
2. **能不能只用次梯度迭代.** 次梯度法 (subgradient method) 每步取一个次梯度当方向. 代价是: 负次梯度一般不是下降方向, 常步长会在最优点附近来回跳; 但取合适步长仍有 $O(1/\sqrt k)$ 的函数值保证.
3. **怎样每步都下降.** 把目标拆成 $F=f+r$ ($f$ 光滑, $r$ 凸可非光滑), 对 $f$ 做梯度步, 对 $r$ 做邻近步 (proximal step), 得到邻近梯度法 (proximal gradient). 对 Lasso, 邻近步就是软阈值 (soft-thresholding), 整个算法叫 ISTA. 目标强凸时收敛是线性的, 与 Lec02 的强凸 GD 同一量级.

一句话对照: Lec02 用「梯度 + 步长」, Lec03 用「梯度 + 投影」, 这一讲用「次梯度」或「梯度 + 邻近算子」.

符号: $F$ 目标, $f$ 光滑部分, $r$ 非光滑部分, $\partial F$ 次微分, $\operatorname{prox}_{\alpha r}$ 邻近算子, $G_\alpha$ 梯度映射, $\alpha$ 步长, $L$ 光滑常数, $\mu$ 强凸常数.

---

## 1. Lasso: 一个凸但不可微的问题 (p.2–3)

### 1.1 稀疏线性回归与 Lasso (p.2)

给定数据矩阵 $A\in\mathbb{R}^{n\times d}$ 与观测 $y\in\mathbb{R}^n$, 想要一个只用到少数特征的线性模型 (稀疏线性回归, sparse linear regression). Lasso 问题是

$$
\min_{x\in\mathbb{R}^d}\; F(x):=\underbrace{\frac1{2n}\lVert Ax-y\rVert^2}_{f(x):\ \text{数据拟合}}+\underbrace{\lambda\lVert x\rVert_1}_{r(x):\ \text{稀疏惩罚}},
\qquad
\lVert x\rVert_1:=\sum_{j=1}^d|x_j|,
$$

其中 $\lambda>0$ 平衡数据拟合 (data fit) 与稀疏性 (sparsity). 系数为 $0$ 的特征等于从模型里删掉.

三点观察, 后面反复用.

- $f$ 是二次型, $L$-光滑且凸, 梯度 $\nabla f(x)=\frac1nA^T(Ax-y)$, Hessian $\frac1nA^TA$.
- $r$ 凸但在 $x_j=0$ 不可微, 所以 $F$ 凸而不可微. 这是**无约束**的凸非光滑问题.
- 问题: 怎样刻画极小点, 怎样算出来.

### 1.2 非光滑问题的标准形式 (p.3)

一般地研究

$$
\min_{x\in\mathbb{R}^d}F(x),
\qquad F:\mathbb{R}^d\to\mathbb{R}\ \text{凸, 不必可微}.
$$

最重要的结构是复合形式 (composite form)

$$
F(x)=f(x)+r(x),
\qquad f\ \text{光滑且凸},\quad r\ \text{凸, 可能非光滑}.
$$

Lasso 就是 $f=\frac1{2n}\lVert Ax-y\rVert^2$, $r=\lambda\lVert\cdot\rVert_1$. 课件把路线写成三条:

1. 次梯度与最优性: 在尖角处替代梯度, 刻画极小点.
2. 次梯度法: 选步长, 理解它的收敛保证.
3. 邻近方法: 先看邻近点算法, 再利用 $F=f+r$ 做邻近梯度.

**为什么要拆成 $f+r$.** 因为两者的处理手段完全不同: $f$ 光滑, 可以用下降引理和梯度; $r$ 只凸, 但常常有便宜的邻近算子 (Lasso 的 $\ell_1$ 范数, 指示函数, 绝对值惩罚都是). 拆开之后每种结构只用自己擅长的那一半信息. 这一点在第 7 节会算清楚.

---

## 2. 次梯度: 用什么替代梯度 (p.4–8)

### 2.1 次梯度与次微分 (p.4)

可微凸 $F$ 的梯度给出全局下界:

$$
F(v)\ge F(u)+\nabla F(u)^T(v-u)\qquad\text{对一切 }v.
$$

几何上, 右边是过 $(u,F(u))$ 的一张支撑超平面 (supporting hyperplane), 图像整个在它上方. 尖角处这样的平面不止一张, 于是把「一张」换成「一族」.

**定义 (次梯度, 次微分).** $F:\mathbb{R}^d\to\mathbb{R}$ 凸, $u\in\mathbb{R}^d$. 向量 $s\in\mathbb{R}^d$ 是 $F$ 在 $u$ 的次梯度 (subgradient), 若

$$
F(v)\ge F(u)+s^T(v-u)\qquad\text{对一切 }v\in\mathbb{R}^d.
$$

全体这样的 $s$ 记作 $\partial F(u)$, 叫 $F$ 在 $u$ 的次微分 (subdifferential). (定义, 无需证明.)

可微点上 $\partial F(u)=\{\nabla F(u)\}$, 所以次微分是梯度的推广, 不是另立一套. 尖角处 (kink) 有多条有效斜率.

**定理 (次微分的基本性质).** $F:\mathbb{R}^d\to\mathbb{R}$ 凸. 则对每个 $u\in\mathbb{R}^d$:

- $\partial F(u)$ 非空, 凸, 紧.
- 若 $F$ 在 $u$ 可微, 则 $\partial F(u)=\{\nabla F(u)\}$.

**证明.** 分四步.

**第一步: 非空.** 用上镜图 (epigraph) $\mathrm{epi}\,F=\{(x,t): t\ge F(x)\}$. $F$ 凸 $\Leftrightarrow$ $\mathrm{epi}\,F$ 凸. $F$ 在 $\mathbb{R}^d$ 上取有限值, 所以 $(u,F(u)+1)$ 是 $\mathrm{epi}\,F$ 的内点, $\mathrm{epi}\,F$ 有非空内部. 点 $(u,F(u))$ 在边界上. 凸集的支撑超平面定理给出非零向量 $(a,\beta)$ 使

$$
a^Tx+\beta t\ge a^Tu+\beta F(u)\qquad\text{对一切 }(x,t)\in\mathrm{epi}\,F.
$$

$t$ 可以任意大, 故 $\beta\ge 0$. 若 $\beta=0$, 则 $a^T(x-u)\ge 0$ 对一切 $x\in\mathbb{R}^d$ 成立; 取 $x=u-a$ 得 $-\lVert a\rVert^2\ge 0$, 只能 $a=0$, 与 $(a,\beta)\neq 0$ 矛盾. 所以 $\beta>0$. 除以 $\beta$, 并把 $t=F(v)$ 代入:

$$
\Bigl(\frac a\beta\Bigr)^Tv+F(v)\ge\Bigl(\frac a\beta\Bigr)^Tu+F(u)
\quad\Longrightarrow\quad
F(v)\ge F(u)+s^T(v-u),\qquad s:=-\frac a\beta.
$$

所以 $s\in\partial F(u)$, 非空.

**第二步: 凸.** 每个 $v$ 给出一个闭半空间 $\{s: F(v)-F(u)-s^T(v-u)\ge 0\}$, 而

$$
\partial F(u)=\bigcap_{v\in\mathbb{R}^d}\{s: s^T(v-u)\le F(v)-F(u)\}.
$$

半空间凸且闭, 交仍凸且闭.

**第三步: 有界 (紧).** $F$ 凸且有限, 在每个点局部有界. 取 $\rho>0$ 与 $M$ 使 $\lVert e\rVert=1$ 时 $F(u+\rho e)\le M$. 对 $s\in\partial F(u)$ 用定义, 取 $v=u+\rho e$:

$$
M\ge F(u+\rho e)\ge F(u)+\rho s^Te
\quad\Longrightarrow\quad
s^Te\le\frac{M-F(u)}{\rho}.
$$

把 $e$ 换成 $-e$ 得 $s^Te\ge-\frac{M-F(u)}{\rho}$. 于是 $\lvert s^Te\rvert\le\frac{M-F(u)}{\rho}$ 对一切单位向量 $e$ 成立, 即

$$
\lVert s\rVert=\sup_{\lVert e\rVert=1}s^Te\le\frac{M-F(u)}{\rho}.
$$

$\partial F(u)$ 有界且闭, 在 $\mathbb{R}^d$ 里就是紧集.

**第四步: 可微时只剩梯度.** $F$ 凸可微时 $\nabla F(u)\in\partial F(u)$ (这就是凸性的一阶刻画). 反过来设 $s\in\partial F(u)$. 任取方向 $h$, 对 $t>0$ 用定义并展开:

$$
F(u)+t\nabla F(u)^Th+o(t)=F(u+th)\ge F(u)+t\,s^Th.
$$

除以 $t$ 再令 $t\downarrow 0$ 得 $\nabla F(u)^Th\ge s^Th$. 把 $h$ 换成 $-h$ 得反向不等式, 故 $s^Th=\nabla F(u)^Th$ 对一切 $h$ 成立, $s=\nabla F(u)$.

**为什么要「紧」.** 紧性保证次梯度法每步都能选到一个 $s_j$, 而且 $\lVert s_j\rVert\le G$ 这样的界存在 (第 4 节的 $G$ 就是从这里来的).

### 2.2 例: $|t|$ 的次微分 (p.5)

$F(t)=|t|$. 逐点算.

$t>0$ 时 $F$ 在 $t$ 附近就是 $v\mapsto v$, 导数 $1$; 由 2.1 第四步 $\partial F(t)=\{1\}$. 直接验也可以: 定义要求 $|v|\ge t+s(v-t)$ 对一切 $v$. 取 $v=t+\varepsilon$ ($\varepsilon>0$) 得 $t+\varepsilon\ge t+s\varepsilon$, 即 $s\le 1$; 取 $v=t-\varepsilon$ 得 $t-\varepsilon\ge t-s\varepsilon$, 即 $s\ge 1$. 所以 $s=1$.

$t<0$ 对称, $\partial F(t)=\{-1\}$.

$t=0$ 时定义要求 $|v|\ge s v$ 对一切 $v\in\mathbb{R}$. 取 $v=1$ 得 $s\le 1$; 取 $v=-1$ 得 $s\ge -1$. 所以 $\partial F(0)=[-1,1]$. 这就是图上 $t=0$ 处那一整段支撑斜率.

合起来

$$
\partial F(t)=
\begin{cases}
\{1\}, & t>0,\\
[-1,1], & t=0,\\
\{-1\}, & t<0.
\end{cases}
$$

注意 $t=0$ 处得到一个区间而不是一个点: 尖角正好对应「斜率不唯一」.

### 2.3 次微分的运算: 和与正数倍 (p.6)

**定理 (次微分 calculus).** $f,r:\mathbb{R}^d\to\mathbb{R}$ 凸, $f$ 可微. 则对每个 $x\in\mathbb{R}^d$:

- **光滑加凸的和规则 (smooth-plus-convex sum rule).**

$$
\partial(f+r)(x)=\nabla f(x)+\partial r(x)=\{\nabla f(x)+s: s\in\partial r(x)\}.
$$

- **正数倍 (positive scaling).** $\lambda>0$ 时 $\partial(\lambda r)(x)=\lambda\,\partial r(x)$.

**证明.** 先证 $\supseteq$. 取 $s\in\partial r(x)$. 对任意 $v$:

$$
f(v)\ge f(x)+\nabla f(x)^T(v-x),\qquad
r(v)\ge r(x)+s^T(v-x).
$$

两式相加得 $(f+r)(v)\ge(f+r)(x)+(\nabla f(x)+s)^T(v-x)$, 故 $\nabla f(x)+s\in\partial(f+r)(x)$.

再证 $\subseteq$. 设 $w\in\partial(f+r)(x)$, 要证 $w-\nabla f(x)\in\partial r(x)$, 即对一切 $v$,

$$
r(v)\ge r(x)+(w-\nabla f(x))^T(v-x). \tag{$\ast$}
$$

定义 $g(v):=f(v)-f(x)-\nabla f(x)^T(v-x)$. $g$ 凸, $g\ge 0$, $g(x)=0$, 且 $\nabla g(x)=0$. 由 $w$ 的定义, 对一切 $v$

$$
g(v)+r(v)\ge r(x)+(w-\nabla f(x))^T(v-x).
$$

取 $v_t:=x+t(v-x)$, $t\in(0,1)$. 上式用在 $v_t$ 上, 再用 $r$ 的凸性 $r(v_t)\le(1-t)r(x)+tr(v)$:

$$
g(v_t)+(1-t)r(x)+tr(v)\ge r(x)+t(w-\nabla f(x))^T(v-x).
$$

移项并除以 $t$:

$$
r(v)-r(x)\ge(w-\nabla f(x))^T(v-x)-\frac{g(v_t)}{t}.
$$

$g$ 在 $x$ 可微且 $\nabla g(x)=0$, $g(x)=0$, 所以 $g(v_t)=o(\lVert v_t-x\rVert)=o(t)$, 即 $g(v_t)/t\to 0$. 令 $t\downarrow 0$ 得 $(\ast)$. 于是 $w-\nabla f(x)\in\partial r(x)$.

正数倍是定义直接改写: $s\in\partial(\lambda r)(x)$ 等价于

$$
\lambda r(v)\ge\lambda r(x)+s^T(v-x)
\iff
r(v)\ge r(x)+\Bigl(\frac s\lambda\Bigr)^T(v-x),
$$

即 $s/\lambda\in\partial r(x)$.

**注.** 定理按课件只假设 $f$ 可微, 这时上面的证明是初等的. 两个都不可微时, 包含 $\partial f(x)+\partial r(x)\subseteq\partial(f+r)(x)$ 仍然平凡 (两条不等式相加), 反向包含则需要额外论证: 对 $\mathbb{R}^d$ 上的有限凸函数, 因为两个定义域都是全空间, 等式其实总成立 (Moreau–Rockafellar 和规则); 允许取 $+\infty$ 的一般凸函数则要 $\mathrm{ri}\,\mathrm{dom}\,f\cap\mathrm{ri}\,\mathrm{dom}\,r\neq\varnothing$ 这类约束规范. 这一讲的应用都是「光滑 + 非光滑」, 不需要动用这些.

### 2.4 $\ell_1$ 范数的次微分 (p.7)

$\lVert x\rVert_1=\sum_j|x_j|$ 按坐标分离. 逐坐标用 2.2, 再加起来:

$$
s\in\partial\lVert x\rVert_1
\iff
s_j\in
\begin{cases}
\{\mathrm{sign}(x_j)\}, & x_j\neq 0,\\
[-1,1], & x_j=0,
\end{cases}
\qquad j=1,\ldots,d.
$$

**证明.** 记 $\varphi_j(t)=|t|$.

($\Leftarrow$) 设每个 $s_j\in\partial\varphi_j(x_j)$. 则对任意 $v$,

$$
\lVert v\rVert_1=\sum_j|v_j|\ge\sum_j\bigl(|x_j|+s_j(v_j-x_j)\bigr)=\lVert x\rVert_1+s^T(v-x),
$$

故 $s\in\partial\lVert x\rVert_1$.

($\Rightarrow$) 设 $s\in\partial\lVert x\rVert_1$. 固定 $j$, 只让第 $j$ 个坐标动: 取 $v$ 满足 $v_k=x_k$ ($k\neq j$), $v_j$ 任意. 这时 $\lVert v\rVert_1=\lVert x\rVert_1-|x_j|+|v_j|$, 定义式变成

$$
|x_j|+|v_j|\ge|x_j|+s_j(v_j-x_j)
\iff
|v_j|\ge|x_j|+s_j(v_j-x_j)\quad\text{对一切 }v_j.
$$

这正是 $s_j\in\partial\varphi_j(x_j)$. 由 2.2 得每个 $s_j$ 的取法.

**例.** 在 $x=(2,0,-1)^T$ 处,

$$
\partial\lVert x\rVert_1=\{(1,t,-1)^T: t\in[-1,1]\}.
$$

坐标为 $0$ 的位置允许一个区间的斜率. 这正是稀疏性的来源: 数据拟合项想把这个坐标推离 $0$, 惩罚项只要用区间里的某个斜率就能把它顶住, 于是最优解可以**正好**停在 $0$.

### 2.5 例: 一维 hinge loss (p.8)

正类样本, 记 $x\in\mathbb{R}$ 是我们要优化的预测分数. 正确符号是 $x>0$, 而间隔要求 $x\ge 1$. 铰链损失 (hinge loss)

$$
\ell(x)=\max\{0,\,1-x\}
$$

只要分数低于 $1$ 就收费, 即使符号已经预测对了. 它凸 (两个仿射函数取最大), 在 $x=1$ 有尖角.

**求 $\partial\ell$.** $x<1$ 时 $1-x>0$, 附近 $\ell=1-x$, 导数 $-1$. $x>1$ 时附近 $\ell=0$, 导数 $0$. $x=1$ 时定义要求

$$
\max\{0,1-v\}\ge s(v-1)\qquad\text{对一切 }v.
$$

取 $v>1$: 左边 $0$, 得 $s\le 0$. 取 $v<1$: 左边 $1-v=-(v-1)$, 得 $-1\le s$. 所以 $s\in[-1,0]$. 因此

$$
\partial\ell(x)=
\begin{cases}
\{-1\}, & x<1,\\
[-1,0], & x=1,\\
\{0\}, & x>1.
\end{cases}
$$

**手算小例.** 加上 $\ell_2$ 正则, 解 $\min_x \frac12x^2+2\ell(x)$. 目标凸, 用 $0\in\partial F(x)$.

- $x>1$: $\partial F=x+0=\{x\}$, 不可能含 $0$.
- $x<1$: $\partial F=x-2$, 零点 $x=2$, 不满足 $x<1$, 剔除.
- $x=1$: $\partial F=1+2[-1,0]=[-1,1]$, 含 $0$.

唯一极小 $x^\star=1$. 直观: 二次项把点往 $0$ 拉, hinge 在 $x<1$ 有斜率 $-2$ 把它往右推, 两边在 $x=1$ 的次微分区间里平衡.

---

## 3. 非光滑最优性条件与 Lasso (p.9)

### 3.1 定理: $0\in\partial F(x^\star)$

**定理.** $F:\mathbb{R}^d\to\mathbb{R}$ 凸. 对 $x^\star\in\mathbb{R}^d$,

$$
x^\star\in\arg\min F
\iff
0\in\partial F(x^\star).
$$

**证明.** ($\Leftarrow$) 设 $0\in\partial F(x^\star)$. 定义式取 $s=0$: $F(v)\ge F(x^\star)+0^T(v-x^\star)=F(x^\star)$ 对一切 $v$ 成立, 故 $x^\star$ 是全局极小.

($\Rightarrow$) 设 $x^\star$ 是全局极小. 则对一切 $v$, $F(v)\ge F(x^\star)=F(x^\star)+0^T(v-x^\star)$, 按定义 $0\in\partial F(x^\star)$.

**三句话的翻译.** 这条定理把 Lec02 的 $\nabla F=0$ 完整地推广了:

- $F$ 可微凸时, $\partial F(x^\star)=\{\nabla F(x^\star)\}$, 条件退回 $\nabla F(x^\star)=0$.
- $F=f+r$, $f$ 凸可微, $r$ 凸时, 用 2.3 的和规则, 条件变成

$$
0\in\nabla f(x^\star)+\partial r(x^\star)
\iff
-\nabla f(x^\star)\in\partial r(x^\star).
$$

- 不需要凸也可写一阶必要 ($0\in\partial F$ 仍必要), 但充分性要用凸.

**证明里哪个方向用了凸.** $(\Leftarrow)$ 只用了次梯度的定义, 其实就是「支撑超平面 $\Rightarrow$ 全局下界」, 而这条下界正是凸性. $(\Rightarrow)$ 是定义的重述. 所以两个方向都很短, 真正的工作量在「怎样验证 $0\in\partial F(x^\star)$」, 也就是算出 $\partial F$.

### 3.2 Lasso 的最优性条件

Lasso 里 $f(x)=\frac1{2n}\lVert Ax-y\rVert^2$, $r(x)=\lambda\lVert x\rVert_1$, $\nabla f(x)=\frac1nA^T(Ax-y)$. 最优性条件 $0\in\nabla f(x^\star)+\lambda\partial\lVert x^\star\rVert_1$ 按坐标写开, 用 2.4:

$$
\begin{cases}
\nabla_jf(x^\star)=-\lambda\,\mathrm{sign}(x^\star_j), & x^\star_j\neq 0,\\[2pt]
\lvert\nabla_jf(x^\star)\rvert\le\lambda, & x^\star_j=0.
\end{cases}
$$

**证明 (等价性).** $0\in\nabla f(x^\star)+\lambda\partial\lVert x^\star\rVert_1$ 等价于 $-\nabla f(x^\star)\in\lambda\partial\lVert x^\star\rVert_1$, 即每个坐标 $-\nabla_jf(x^\star)\in\lambda\,\partial|x^\star_j|$.

- $x^\star_j\neq 0$: $\partial|x^\star_j|=\{\mathrm{sign}(x^\star_j)\}$, 故 $-\nabla_jf=\lambda\,\mathrm{sign}(x^\star_j)$, 也就是 $\nabla_jf=-\lambda\,\mathrm{sign}(x^\star_j)$.
- $x^\star_j=0$: $\partial|x^\star_j|=[-1,1]$, 故 $-\nabla_jf\in[-\lambda,\lambda]$, 即 $\lvert\nabla_jf\rvert\le\lambda$.

反过来每一步都可逆, 所以等价. 整个条件组与 $0\in\partial F(x^\star)$ 等价, 由 3.1 就是全局极小.

**读法.** 非零坐标上, 数据拟合的梯度必须**正好**被惩罚项的斜率抵消; 零坐标上, 只要梯度的绝对值不超过 $\lambda$, 惩罚项就能把它按住. 所以 $\lambda$ 越大, 越容易满足第二行, 解越稀疏.

**手算小例 (一维, 可以完整算完).** 取 $n=2$, $d=1$, $A=(1,1)^T$, $y=(1,3)^T$. 则

$$
f(x)=\frac14\bigl((x-1)^2+(x-3)^2\bigr),
\qquad
\nabla f(x)=\frac12\bigl((x-1)+(x-3)\bigr)=x-2 .
$$

阈值: $\lvert\nabla f(0)\rvert=2$, 所以 $\lambda\ge 2$ 时 $x^\star=0$ 是最优.

$0<\lambda<2$ 时试 $x^\star=2-\lambda>0$. 检查第一行: $\nabla f(x^\star)=-\lambda=-\lambda\,\mathrm{sign}(x^\star)$. 成立. 目标凸, 由 3.1 这是全局极小.

取 $\lambda=1$: $x^\star=1$, $f(1)=\frac14(0+4)=1$, $F=1+1=2$. 代回原函数验算: 对 $x>0$, $F(x)=\frac14[(x-1)^2+(x-3)^2]+x$, $F'(x)=\frac12(2x-4)+1=x-1$, 在 $x=1$ 为零, 确实是极小.

**由这个例子读出的通用阈值.** $x^\star=0$ 的最优性条件是 $\lvert\nabla_jf(0)\rvert\le\lambda$ 对每个 $j$, 即

$$
\lambda\ \ge\ \frac1n\lVert A^Ty\rVert_\infty .
$$

本例 $\frac1n\lVert A^Ty\rVert_\infty=\frac{1+3}{2}=2$, 与上面一致. 这就是「$\lambda$ 大到多少时解全为零」的答案.

**课件接着问: 怎样找到一个满足这些条件的点.** 这是下面三节的内容. 先试最直接的: 把梯度换成次梯度.

---

## 4. 次梯度法 (p.10–12)

### 4.1 算法 (p.10)

**算法 (次梯度法, subgradient method).** 输入: $x_0\in\mathbb{R}^d$, 迭代数 $k\ge 1$, 步长 $\alpha_0,\ldots,\alpha_{k-1}>0$.

1. 对 $j=0,\ldots,k-1$:
2. 选一个 $s_j\in\partial F(x_j)$
3. $x_{j+1}\leftarrow x_j-\alpha_js_j$
4. 结束

和 GD 唯一的区别是「选一个次梯度」: 尖角处 $\partial F$ 是一个集合, 选取方式自由, 不同选法给出不同算法.

**关键警告.** 负次梯度**不必**是下降方向, 迭代中目标值可能上升. 这一点比光滑情形弱得多, 值得把话说准.

凸函数沿方向 $d$ 的单侧方向导数存在, 且

$$
F'(x;d)=\max_{s\in\partial F(x)}s^Td
$$

(差商 $t\mapsto\bigl(F(x+td)-F(x)\bigr)/t$ 单调, 极限等于 $\sup_{s\in\partial F(x)}s^Td$). 取 $d=-s_j$:

$$
F'(x_j;-s_j)=\max_{s\in\partial F(x_j)}(-s^Ts_j)=-\min_{s\in\partial F(x_j)}s^Ts_j .
$$

这个量**可以是正数**: 只要 $\partial F(x_j)$ 里还有一个次梯度 $s'$ 满足 $s'^Ts_j<0$. 例如 $F(t)=\lvert t\rvert$ 在 $t=0$, $\partial F(0)=[-1,1]$; 取 $s_j=1$, 则 $F'(0;-1)=\max_{s\in[-1,1]}(-s)=1>0$, 沿 $-s_j=-1$ 走是**上升**.

即使方向导数恰好为负, 也只保证**足够小**的步长下降. 凸性给的是下界

$$
F(v)\ge F(x_j)+s_j^T(v-x_j),
$$

要控制 $F(x_j-\alpha s_j)$ 需要的是**上界**, 而凸性给不出上界 (只有光滑性才能, 即下降引理). 步长固定为 $\alpha$ 时远端的行为没有约束, 目标值完全可以翻上去. 第 4.2 小节的例子会看到目标值在两个数之间来回.

### 4.2 例: $F(t)=\lvert t\rvert$ 上的常步长循环 (p.11)

取 $t_{k+1}=t_k-\alpha\,\mathrm{sign}(t_k)$, 常步长 $\alpha>0$.

**步长 $\alpha=0.5$.** 从 $t_0=0.2$ 出发 (课件图上的初值):

$$
0.2\ \to\ -0.3\ \to\ 0.2\ \to\ -0.3\ \to\cdots
$$

目标值 $0.2\to0.3\to0.2\to0.3\to\cdots$, 在两个数之间来回.

**步长 $\alpha=0.2$.** 从 $t_0=0.1$ 出发: $0.1\to-0.1\to0.1\to\cdots$, 目标值恒为 $0.1$.

**为什么一定循环.** 设 $\lvert t_k\rvert<\alpha$. 则 $t_{k+1}$ 与 $t_k$ 反号, 且

$$
\lvert t_{k+1}\rvert=\bigl\lvert t_k-\alpha\,\mathrm{sign}(t_k)\bigr\rvert=\alpha-\lvert t_k\rvert<\alpha .
$$

再走一步: $\lvert t_{k+2}\rvert=\alpha-\lvert t_{k+1}\rvert=\lvert t_k\rvert$. 所以一旦进入 $(-\alpha,\alpha)$, 模长就按 $a\mapsto\lvert\alpha-a\rvert$ 更新, 而它在 $[0,\alpha]$ 上恰好是二周期 (不动点 $a=\alpha/2$ 对应 $t$ 在两个反号点之间跳). 于是 $\lvert t_k\rvert$ 只在两个值之间切换, $F(t_k)=\lvert t_k\rvert$ 不趋于 $0$, 除非某一步**恰好**落在 $0$.

事实上 $t\mapsto t-\alpha\,\mathrm{sign}(t)$ 的 $2$-周期是成对出现的: 每个 $a\in(0,\alpha)$ 给出循环 $\{a,\,-(\alpha-a)\}$. 课件取的是 $a=0.2$ (循环 $0.2\leftrightarrow-0.3$); 若从 $0.8$ 出发 (第 6.2 小节比较 PPA 时用), 得到的是另一对 $0.3\leftrightarrow-0.2$, 结论相同.

**课件结论.** 减小常步长会让最终的振荡幅度变小 (从 $0.2\leftrightarrow0.3$ 变成 $0.1\leftrightarrow0.1$), 但更小的常步长一般**不能**让迭代收敛. 要收敛必须让步长趋于 $0$ (第 4.3 小节的推论) 或者换方法 (第 5 节).

### 4.3 收敛定理 (p.12)

先定义「历史最好点」:

$$
x_k^{\text{best}}\in\arg\min_{x\in\{x_0,\ldots,x_k\}}F(x).
$$

**定理 (次梯度法的收敛界).** $F:\mathbb{R}^d\to\mathbb{R}$ 凸, 有极小点 $x^\star$. 固定 $k\ge 1$. 对正步长 $(\alpha_j)$ 的次梯度法, 设 $R,G>0$ 满足 $\lVert x_0-x^\star\rVert\le R$ 且 $\lVert s_j\rVert\le G$ ($j=0,\ldots,k-1$). 则

$$
F(x_k^{\text{best}})-F(x^\star)
\le
\frac{R^2+G^2\sum_{j=0}^{k-1}\alpha_j^2}{2\sum_{j=0}^{k-1}\alpha_j}.
$$

**证明.** 记 $d_j:=\lVert x_j-x^\star\rVert$. 展开一步:

$$
d_{j+1}^2=\lVert x_j-\alpha_js_j-x^\star\rVert^2
=d_j^2-2\alpha_js_j^T(x_j-x^\star)+\alpha_j^2\lVert s_j\rVert^2.
$$

次梯度定义用在 $x_j$ 上, 取 $v=x^\star$:

$$
F(x^\star)\ge F(x_j)+s_j^T(x^\star-x_j)
\Longrightarrow
s_j^T(x_j-x^\star)\ge F(x_j)-F(x^\star).
$$

代入并整理:

$$
d_{j+1}^2\le d_j^2-2\alpha_j\bigl(F(x_j)-F(x^\star)\bigr)+\alpha_j^2G^2,
$$

即

$$
2\alpha_j\bigl(F(x_j)-F(x^\star)\bigr)\le d_j^2-d_{j+1}^2+\alpha_j^2G^2 .
$$

对 $j=0,\ldots,k-1$ 求和, 左边是正权重和, 右边距离项折叠:

$$
2\sum_{j=0}^{k-1}\alpha_j\bigl(F(x_j)-F(x^\star)\bigr)
\le d_0^2-d_k^2+G^2\sum_{j=0}^{k-1}\alpha_j^2
\le R^2+G^2\sum_{j=0}^{k-1}\alpha_j^2 .
$$

令 $j_\star$ 是前 $k$ 步里 $F$ 最小的下标, 则 $F(x_j)-F(x^\star)\ge F(x_{j_\star})-F(x^\star)$ 对每个 $j$ 成立. 用它把左边放大:

$$
2\Bigl(\sum_{j=0}^{k-1}\alpha_j\Bigr)\bigl(F(x_{j_\star})-F(x^\star)\bigr)
\le R^2+G^2\sum_{j=0}^{k-1}\alpha_j^2 .
$$

除以 $2\sum\alpha_j$ 即得. (把 $j_\star$ 换成 $x_k^{\text{best}}$ 只会让左边更小, 不等式仍成立.)

**证明里三处要点.**

- 只用了「$s_j$ 是次梯度」这一条, 没有用下降; 这就是为什么目标值可以震荡但界仍成立.
- 界是**历史最好点**的, 不是当前点的. 单调性没有, 只能取 min.
- $G$ 的存在性来自 2.1 的紧性: $\partial F(x_j)$ 紧, 所以每个 $x_j$ 处的次梯度有界; 定理把「有界」提成假设, 是为了给出显式的 $G$.

### 4.4 推论: $O(1/\sqrt k)$ 与步长选择

**推论.** 同样假设下, 取 $\alpha_j=\dfrac{R}{G\sqrt k}$ ($j=0,\ldots,k-1$), 则

$$
F(x_k^{\text{best}})-F(x^\star)\le\frac{RG}{\sqrt k},
$$

即 $O(1/\sqrt k)$ 的目标值间隙.

**证明.** 这是常步长 $\alpha=R/(G\sqrt k)$. 代入:

$$
\sum_{j=0}^{k-1}\alpha_j=k\cdot\frac{R}{G\sqrt k}=\frac{R\sqrt k}{G},
\qquad
\sum_{j=0}^{k-1}\alpha_j^2=k\cdot\frac{R^2}{G^2k}=\frac{R^2}{G^2}.
$$

于是

$$
\frac{R^2+G^2\cdot R^2/G^2}{2R\sqrt k/G}
=\frac{2R^2}{2R\sqrt k/G}
=\frac{RG}{\sqrt k}.
$$

**为什么这个步长是「预算内最优」.** 固定预算 $k$, 只考虑常步长 $\alpha$, 界成了 $\alpha$ 的一元函数:

$$
B(\alpha)=\frac{R^2}{2k\alpha}+\frac{G^2\alpha}{2},
$$

对 $\alpha$ 求导 $\frac{dB}{d\alpha}=-\frac{R^2}{2k\alpha^2}+\frac{G^2}{2}=0$, 得 $\alpha=R/(G\sqrt k)$, 二阶导正, 是极小. 最小值 $B=RG/\sqrt k$. 所以推论不只是「能取到」, 而是在常步长类里最优.

**证明思路 (为什么不能更好).** 非光滑黑箱一阶方法的下界是 $\Omega(1/\sqrt k)$ (Nesterov 下界, Nesterov lower bound), 所以这个量级不能再改; 要 $O(1/k)$ 必须利用更多结构 (例如 $F=f+r$ 且知道 $\operatorname{prox}_r$), 这就是第 5–9 节.

**课件的两句注解.** 步长在同一次运行里是常数, 但随预算 $k$ 变大而变小: 预算翻四倍, 步长减半, 间隙减半. 课件接着问: 能不能设计一个**每步都下降**的方法? 这是邻近算子的入口.

---

## 5. 邻近算子 (p.13–14)

### 5.1 定义 (p.13)

**定义 (邻近算子, proximal operator).** $r:\mathbb{R}^d\to\mathbb{R}$ 凸, $z\in\mathbb{R}^d$, $\alpha>0$:

$$
\operatorname{prox}_{\alpha r}(z):=\arg\min_{x\in\mathbb{R}^d}\Bigl\{r(x)+\frac1{2\alpha}\lVert x-z\rVert^2\Bigr\}.
$$

(定义, 无需证明; 下面的存在唯一是定理.)

读法: 想最小化 $r$, 但又不想离 $z$ 太远, 二次项就是「别走太远」的罚. $\alpha$ 越小, 越保守 (越靠近 $z$); $\alpha$ 越大, 越敢动.

**定理 (存在唯一).** $r:\mathbb{R}^d\to\mathbb{R}$ 凸, $\alpha>0$. 则对每个 $z\in\mathbb{R}^d$, 上面的极小问题有唯一解.

**证明.** 记 $P(x):=r(x)+\frac1{2\alpha}\lVert x-z\rVert^2$.

**存在.** 取任意 $s\in\partial r(z)$ (由 2.1 存在). 次梯度定义给出 $r(x)\ge r(z)+s^T(x-z)$, 于是

$$
P(x)\ge r(z)+s^T(x-z)+\frac1{2\alpha}\lVert x-z\rVert^2
=r(z)-\frac\alpha2\lVert s\rVert^2+\frac1{2\alpha}\lVert x-z+\alpha s\rVert^2 .
$$

右端在 $\lVert x\rVert\to\infty$ 时趋于 $+\infty$, 所以 $P$ 强制 (coercive); 加上 $P$ 连续, 下确界被某点取到. (这条推理同时说明 $m:=\inf P$ 有限: 上面取 $x=z$ 得 $m\le P(z)=r(z)$.)

**唯一.** $P$ 是凸函数加 $\frac1{2\alpha}\lVert\cdot\rVert^2$, 后者 Hessian 为 $\frac1\alpha I\succ0$, 所以 $P$ 是 $\frac1\alpha$-强凸. 强凸函数严格凸, 严格凸函数的极小点至多一个 (若 $u\neq v$ 都是极小点, 中点函数值严格小于 $\frac{P(u)+P(v)}2$, 矛盾). 存在性加至多一个, 得唯一.

**另证 (不用强制性的初等写法, 也是 Tut09 Q2 的做法).** 强凸给出二次增长:

$$
P\Bigl(\frac{u+v}2\Bigr)\le\frac{P(u)+P(v)}2-\frac{\lVert u-v\rVert^2}{8\alpha} .
$$

取 $P(u_n)\le m+1/n$, 则 $m\le P(\text{中点})$, 故

$$
\lVert u_n-u_\ell\rVert^2\le4\alpha\Bigl(\frac1n+\frac1\ell\Bigr)\to0,
$$

$\{u_n\}$ 是 Cauchy 列, 极限 $\bar u$ 存在; 再用 $\bar u$ 处的次梯度把 $P(u_n)$ 压向 $P(\bar u)$, 得 $P(\bar u)=m$; 若 $u,v$ 都达到 $m$, 上式强迫 $u=v$. 完整计算见 `题集/题集04 nonsmooth.md` 的 Tut09 Q2.

### 5.2 投影与指示函数 (p.13)

非空闭凸集 $C\subseteq\mathbb{R}^d$ 上的投影是「找最近的可行点」:

$$
P_C(z)=\arg\min_{x\in C}\frac12\lVert x-z\rVert^2 .
$$

允许取值 $+\infty$, 定义指示函数 (indicator function)

$$
\delta_C(x):=
\begin{cases}
0, & x\in C,\\
+\infty, & x\notin C.
\end{cases}
$$

取 $r=\delta_C$, 同一个邻近公式给出

$$
\operatorname{prox}_{\alpha\delta_C}(z)=P_C(z)\qquad\text{对一切 }\alpha>0.
$$

**证明.** $r(x)+\frac1{2\alpha}\lVert x-z\rVert^2$ 在 $x\notin C$ 时为 $+\infty$, 在 $x\in C$ 时等于 $\frac1{2\alpha}\lVert x-z\rVert^2$. 所以全空间上的极小等价于 $\frac1{2\alpha}\lVert x-z\rVert^2$ 在 $C$ 上的极小, 而后者与 $\frac12\lVert x-z\rVert^2$ 同解. 极小点正是 $P_C(z)$. $\alpha$ 只影响目标值, 不影响极小点.

**两个端点的直觉.** $\alpha\downarrow 0$: 二次项权重 $1/(2\alpha)\to\infty$, 邻近点被拉向 $z$, $\operatorname{prox}_{\alpha r}(z)\to z$. $\alpha\to\infty$: 二次项消失, 邻近点趋向 $\arg\min r$.

### 5.3 命题: 邻近点的刻画 (p.14)

**命题.** $r$ 凸, $z\in\mathbb{R}^d$, $\alpha>0$. 对 $u\in\mathbb{R}^d$,

$$
u=\operatorname{prox}_{\alpha r}(z)
\iff
\frac{z-u}{\alpha}\in\partial r(u).
$$

读法: 缩放后的位移 $\dfrac{z-u}{\alpha}$ 就是 $r$ 在 $u$ 的一个次梯度.

**证明.** $u$ 是 $P(x)=r(x)+\frac1{2\alpha}\lVert x-z\rVert^2$ 的极小点, $P$ 凸. 由 3.1, 这等价于 $0\in\partial P(u)$. 二次项可微, 其梯度是 $\frac1\alpha(u-z)$; 由 2.3 的和规则,

$$
\partial P(u)=\partial r(u)+\Bigl\{\frac{u-z}{\alpha}\Bigr\}.
$$

于是

$$
0\in\partial r(u)+\frac{u-z}{\alpha}
\iff
\frac{z-u}{\alpha}\in\partial r(u).
$$

### 5.4 例: $r(t)=\lambda\lvert t\rvert$ 的邻近算子

**命题.** $r(t)=\lambda\lvert t\rvert$, $\lambda>0$, $\alpha>0$, $z\in\mathbb{R}$. 则

$$
\operatorname{prox}_{\alpha r}(z)=\mathrm{sign}(z)\max\{\lvert z\rvert-\alpha\lambda,\,0\}.
$$

**证明 (用 5.3 的刻画).** 条件是

$$
\frac{z-u}{\alpha}\in\lambda\,\partial\lvert u\rvert
\iff
0\in\lambda\,\partial\lvert u\rvert+\frac{u-z}{\alpha}.
$$

分三种情形.

- $z>\alpha\lambda$: 猜 $u=z-\alpha\lambda>0$. 这时 $\partial\lvert u\rvert=\{1\}$, 条件成为 $0=\lambda+\frac{u-z}{\alpha}=\lambda-\lambda$, 成立. 由唯一性这就是答案.
- $z<-\alpha\lambda$: 猜 $u=z+\alpha\lambda<0$, $\partial\lvert u\rvert=\{-1\}$, 同理成立.
- $\lvert z\rvert\le\alpha\lambda$: 猜 $u=0$. 这时 $\partial\lvert u\rvert=[-1,1]$, 条件成为 $\frac{0-z}{\alpha}\in\lambda[-1,1]$, 即 $\lvert z\rvert\le\alpha\lambda$, 正是本情形.

三种情形的答案合起来正是 $\mathrm{sign}(z)\max\{\lvert z\rvert-\alpha\lambda,0\}$ (约定 $\mathrm{sign}(0)=0$).

**不用邻近刻画, 直接算 (同一个结果的另一种算法).** 极小化

$$
g(u)=\lambda\lvert u\rvert+\frac{(u-z)^2}{2\alpha}.
$$

$u>0$ 时 $g'=\lambda+\frac{u-z}{\alpha}$, 零点 $u=z-\alpha\lambda$, 只有它 $>0$ 即 $z>\alpha\lambda$ 时才在区域内. $u<0$ 时 $g'=-\lambda+\frac{u-z}{\alpha}$, 零点 $u=z+\alpha\lambda$, 只在 $z<-\alpha\lambda$ 时合法. $u=0$ 时看左右导数: 左 $-\lambda-\frac z\alpha$, 右 $\lambda-\frac z\alpha$; $0$ 是极小当且仅当左 $\le0\le$ 右, 即 $\lvert z\rvert\le\alpha\lambda$. 三种情形拼起来同上一节.

**手算小例.** $\alpha\lambda=0.5$.

| $z$ | $2$ | $-0.3$ | $0.4$ |
|---|---|---|---|
| $\operatorname{prox}_{\alpha r}(z)$ | $1.5$ | $0$ | $0$ |

第二个和第三个是「被压到 $0$」的情形: 只要 $\lvert z\rvert$ 不超过阈值, 邻近点直接取 $0$. 这就是软阈值把小的系数清零的机制.

### 5.5 推论: 不动点即极小点

**推论.** $r$ 凸, $\alpha>0$. 对 $x\in\mathbb{R}^d$,

$$
x=\operatorname{prox}_{\alpha r}(x)
\iff
x\in\arg\min_{u\in\mathbb{R}^d}r(u).
$$

**证明.** 由 5.3 取 $z=x$: 左边等价于 $\dfrac{x-x}{\alpha}=0\in\partial r(x)$, 由 3.1 这等价于 $x$ 是 $r$ 的全局极小.

**用处.** 邻近点算法 (下一节) 求 $r$ 的极小, 就是找 $\operatorname{prox}_{\alpha r}$ 的不动点. 这个观察在第 9 节会变成邻近梯度法的停机判据.

---

## 6. 邻近点算法 (p.15–17)

### 6.1 算法与收敛定理 (p.15)

把邻近算子反复用在**整个**目标 $F$ 上.

**算法 (邻近点算法, proximal point algorithm, PPA).** 输入: $x_0\in\mathbb{R}^d$, 步长 $\alpha>0$.

1. 对 $j=0,1,2,\ldots$:
2. $x_{j+1}\leftarrow\operatorname{prox}_{\alpha F}(x_j)=\arg\min_{u}\bigl\{F(u)+\frac1{2\alpha}\lVert u-x_j\rVert^2\bigr\}$

**定理 (收敛).** $F:\mathbb{R}^d\to\mathbb{R}$ 凸, 有极小点 $x^\star$. 对任意固定的 $\alpha>0$, PPA 迭代满足 $F(x_{k+1})\le F(x_k)$, 且对 $k\ge 1$,

$$
0\le F(x_k)-F(x^\star)\le\frac{\lVert x_0-x^\star\rVert^2}{2\alpha k}.
$$

**证明.** 由 5.3,

$$
s_j:=\frac{x_j-x_{j+1}}{\alpha}\in\partial F(x_{j+1}). \tag{6.1}
$$

**每步下降.** 次梯度定义用在 $x_{j+1}$, 取 $v=x_j$:

$$
F(x_j)\ge F(x_{j+1})+s_j^T(x_j-x_{j+1})
=F(x_{j+1})+\alpha\lVert s_j\rVert^2
=F(x_{j+1})+\frac{\lVert x_j-x_{j+1}\rVert^2}{\alpha}.
$$

所以 $F(x_{j+1})\le F(x_j)-\frac1\alpha\lVert x_j-x_{j+1}\rVert^2$.

**间隙按 $1/k$ 降.** 次梯度定义用在 $x_{j+1}$, 取 $v=x^\star$:

$$
F(x^\star)\ge F(x_{j+1})+s_j^T(x^\star-x_{j+1})
\Longrightarrow
F(x_{j+1})-F(x^\star)\le s_j^T(x_{j+1}-x^\star).
$$

把 (6.1) 代入, 并用恒等式

$$
\lVert x_j-x^\star\rVert^2-\lVert x_{j+1}-x^\star\rVert^2
=\lVert x_j-x_{j+1}\rVert^2+2(x_j-x_{j+1})^T(x_{j+1}-x^\star),
$$

得到

$$
F(x_{j+1})-F(x^\star)
\le\frac1\alpha(x_j-x_{j+1})^T(x_{j+1}-x^\star)
=\frac1{2\alpha}\Bigl(\lVert x_j-x^\star\rVert^2-\lVert x_{j+1}-x^\star\rVert^2-\lVert x_j-x_{j+1}\rVert^2\Bigr)
$$

$$
\le\frac1{2\alpha}\Bigl(\lVert x_j-x^\star\rVert^2-\lVert x_{j+1}-x^\star\rVert^2\Bigr). \tag{6.2}
$$

记 $\varepsilon_j:=F(x_j)-F(x^\star)\ge0$. 由下降性, $\varepsilon_j$ 随 $j$ 不增; 因此在 $\sum_{j=1}^k\varepsilon_j$ 里每一项都 $\ge\varepsilon_k$, 即 $k\varepsilon_k\le\sum_{j=1}^k\varepsilon_j$. 而 (6.2) 对 $j=0,\ldots,k-1$ 求和并折叠:

$$
\sum_{j=1}^{k}\varepsilon_j=\sum_{j=0}^{k-1}\bigl(F(x_{j+1})-F(x^\star)\bigr)
\le\frac{\lVert x_0-x^\star\rVert^2-\lVert x_k-x^\star\rVert^2}{2\alpha}
\le\frac{\lVert x_0-x^\star\rVert^2}{2\alpha}.
$$

两式合起来: $k\varepsilon_k\le\frac{\lVert x_0-x^\star\rVert^2}{2\alpha}$.

**对照次梯度法.** PPA 是 $O(1/k)$, 次梯度法是 $O(1/\sqrt k)$. 代价: PPA 每一步要极小化 $F$ 加一个二次项, 也就是**每一步都在解一个和原问题同难度的非光滑问题**. 这个代价在一般情况下不可接受, 第 7 节会把它拆开.

### 6.2 例: PPA 与次梯度法在 $\lvert t\rvert$ 上 (p.16)

$F(t)=\lvert t\rvert$, 两个方法都用 $\alpha=0.5$, 都从 $t_0=0.8$ 出发.

**PPA.** 由 5.4, $\operatorname{prox}_{\alpha F}(z)=\mathrm{sign}(z)\max\{\lvert z\rvert-\alpha,0\}$ (约定 $\mathrm{sign}(0)=0$):

$$
0.8\ \to\ 0.3\ \to\ 0\ \to\ 0\ \to\cdots
$$

两步到 $0$, 之后不动.

**次梯度法.** $t_{k+1}=t_k-\alpha\,\mathrm{sign}(t_k)$: $0.8\to0.3\to-0.2\to0.3\to-0.2\to\cdots$, 目标值在 $0.2$ 与 $0.3$ 之间来回 (第 4.2 小节).

**差别从哪来.** 次梯度步用的是 $-\alpha\,\mathrm{sign}(t_k)$, 步长固定, 冲过 $0$ 不会减速. PPA 的一步是

$$
t_{k+1}=\arg\min_u\Bigl\{\lvert u\rvert+\frac{(u-t_k)^2}{2\alpha}\Bigr\},
$$

它在 $\lvert t_k\rvert\le\alpha$ 时直接把 $t_{k+1}$ 设为 $0$: 二次项和 $\lvert u\rvert$ 的斜率在 $u=0$ 的次微分区间里已经平衡, 不需要再走. 课件说 PPA 两步到零, 次梯度法持续震荡.

### 6.3 把 PPA 用在 Lasso 上: 为什么不行 (p.17)

对 $A\in\mathbb{R}^{n\times d}$, $y\in\mathbb{R}^n$, $\lambda>0$, 目标

$$
F(u)=\frac1{2n}\lVert Au-y\rVert^2+\lambda\lVert u\rVert_1 .
$$

PPA 一步 ($\alpha>0$) 是

$$
x_{k+1}=\operatorname{prox}_{\alpha F}(x_k)=\arg\min_{u\in\mathbb{R}^d}\Bigl\{\frac1{2n}\lVert Au-y\rVert^2+\lambda\lVert u\rVert_1+\frac1{2\alpha}\lVert u-x_k\rVert^2\Bigr\}.
$$

**命题 (一般 $A$ 没有闭式).** 若 $A^TA$ 不是对角矩阵, 上式的解一般不能按坐标写出来.

**证明思路.** 子问题目标凸, 用 3.1: 极小点 $u$ 满足

$$
0\in\frac1nA^T(Au-y)+\lambda\,\partial\lVert u\rVert_1+\frac1\alpha(u-x_k). \tag{6.3}
$$

若 $A^TA$ 有非零非对角元, 则 (6.3) 的每个坐标方程里都出现别的坐标 $u_i$, 各坐标耦合在一起. 逐坐标软阈值只在 $A^TA$ 为对角时有效 (那时 $\frac1nA^TAu$ 的第 $j$ 个分量只依赖 $u_j$, 见第 8 节). 一般的 $A$ 没有这个性质, 所以 (6.3) 不能拆成一元方程, 也就没有闭式解.

**结论.** 每个 PPA 步仍然要解一个非光滑问题, PPA 对 Lasso 没有带来计算上的好处.

**课件的问题: 能不能利用 $F$ 两项各自的结构?** 能. 关键观察是: 只有 $\ell_1$ 那一项非光滑, 而它的邻近算子是闭式的; 二次项光滑, 用梯度就够了. 把两件事分开做, 就得到邻近梯度.

---

## 7. 拆开光滑与非光滑 (p.18–19)

### 7.1 复合目标与二次上界 (p.18)

Lasso 里只有 $\ell_1$ 惩罚非光滑, 写成

$$
F(x)=\underbrace{\frac1{2n}\lVert Ax-y\rVert^2}_{f(x):\ \text{光滑}}+\underbrace{\lambda\lVert x\rVert_1}_{r(x):\ \text{非光滑}}.
$$

推广这个拆法: $F=f+r$, 其中 $f:\mathbb{R}^d\to\mathbb{R}$ 凸且 $L$-光滑 ($L>0$), $r:\mathbb{R}^d\to\mathbb{R}$ 凸.

在点 $x$ 处的 PPA 子问题里, 把 $f$ **线性化**, 但**保留** $r$ 和二次距离罚:

$$
Q_\alpha(u;x):=f(x)+\nabla f(x)^T(u-x)+r(u)+\frac1{2\alpha}\lVert u-x\rVert^2 .
$$

**命题 (二次上界).** 若 $0<\alpha\le 1/L$, 则对每个 $u$,

$$
F(u)\le Q_\alpha(u;x).
$$

**证明.** $f$ 为 $L$-光滑, 下降引理 (Lec02) 给出

$$
f(u)\le f(x)+\nabla f(x)^T(u-x)+\frac L2\lVert u-x\rVert^2 .
$$

两边加 $r(u)$:

$$
F(u)\le f(x)+\nabla f(x)^T(u-x)+r(u)+\frac L2\lVert u-x\rVert^2 .
$$

与 $Q_\alpha$ 比较, 只差二次项的系数: 因为 $0<\alpha\le1/L$ 等价于 $L\le1/\alpha$, 所以 $\frac L2\le\frac1{2\alpha}$, 右端被 $Q_\alpha(u;x)$ 放大.

**为什么这叫 majorize-minimize.** $Q_\alpha(\cdot;x)$ 是 $F$ 的一个上界 (majorizer), 而且在 $u=x$ 处与 $F$ 相等: $Q_\alpha(x;x)=f(x)+0+r(x)=F(x)$. 于是「极小化上界」一定不会让 $F$ 变大:

$$
F\bigl(\arg\min Q_\alpha(\cdot;x)\bigr)\le Q_\alpha\bigl(\arg\min Q_\alpha(\cdot;x);x\bigr)\le Q_\alpha(x;x)=F(x).
$$

第二个不等号是因为 $u=x$ 是一个候选点. 这就给出了每步下降.

### 7.2 配平方: 梯度步接邻近步 (p.19)

把含 $u$ 的两项配成完全平方:

$$
\nabla f(x)^T(u-x)+\frac1{2\alpha}\lVert u-x\rVert^2
=\frac1{2\alpha}\bigl\lVert u-\bigl(x-\alpha\nabla f(x)\bigr)\bigr\rVert^2-\frac\alpha2\lVert\nabla f(x)\rVert^2 .
$$

**证明.** 展开右端:

$$
\frac1{2\alpha}\Bigl(\lVert u-x\rVert^2+2\alpha\nabla f(x)^T(u-x)+\alpha^2\lVert\nabla f(x)\rVert^2\Bigr)-\frac\alpha2\lVert\nabla f(x)\rVert^2
$$

$$
=\frac1{2\alpha}\lVert u-x\rVert^2+\nabla f(x)^T(u-x)+\frac\alpha2\lVert\nabla f(x)\rVert^2-\frac\alpha2\lVert\nabla f(x)\rVert^2
=\frac1{2\alpha}\lVert u-x\rVert^2+\nabla f(x)^T(u-x).
$$

**定义 (邻近梯度步, proximal-gradient step).** 对 $F=f+r$,

$$
x_{k+1}=\arg\min_{u\in\mathbb{R}^d}Q_{\alpha_k}(u;x_k)
=\operatorname{prox}_{\alpha_k r}\bigl(x_k-\alpha_k\nabla f(x_k)\bigr).
$$

**证明 (为什么等于邻近算子).** 由配平方,

$$
Q_\alpha(u;x)=f(x)-\frac\alpha2\lVert\nabla f(x)\rVert^2
+\Bigl[r(u)+\frac1{2\alpha}\bigl\lVert u-(x-\alpha\nabla f(x))\bigr\rVert^2\Bigr].
$$

前两项与 $u$ 无关, 所以对 $u$ 极小化 $Q_\alpha$ 等价于极小化方括号里的项, 而后者按 5.1 的定义正是 $\operatorname{prox}_{\alpha r}\bigl(x-\alpha\nabla f(x)\bigr)$.

读法: **先沿负梯度走一步** $x-\alpha\nabla f(x)$ (处理光滑部分), **再做邻近映射** (处理非光滑部分).

### 7.3 两个特例: GD 与 PGD

- $r=0$: $\operatorname{prox}_{\alpha\cdot 0}(z)=\arg\min_u\frac1{2\alpha}\lVert u-z\rVert^2=z$, 邻近映射是恒等, 更新退回梯度下降 $x_{k+1}=x_k-\alpha\nabla f(x_k)$.
- $r=\delta_C$: 由 5.2, 邻近映射就是投影, 更新是 $x_{k+1}=P_C(x_k-\alpha\nabla f(x_k))$, 正是 Lec03 的投影梯度法 (PGD).

所以邻近梯度是 GD 和 PGD 的共同推广: GD 是「没有非光滑部分」, PGD 是「非光滑部分是硬约束」, Lasso 是「非光滑部分是 $\ell_1$ 罚」.

**和 PPA 的关系.** PPA 的每一步极小化**完整**的 $F$ 加二次项, 因此每步都很难. 邻近梯度只对 $f$ 做线性化, 把非光滑留给便宜的邻近算子. 上界 $Q_\alpha\ge F$ 保证了「极小化上界」仍然下降, 但每步只花一次梯度和一次 $\operatorname{prox}_r$.

**课件的问题: Lasso 的邻近梯度步能实现吗?** 能, 因为 $\ell_1$ 的邻近算子是软阈值.

---

## 8. 软阈值与 ISTA (p.20–21)

### 8.1 定理: $\ell_1$ 的邻近算子是软阈值

**定理 (软阈值, soft-thresholding).** $r(x)=\lambda\lVert x\rVert_1$, $\lambda,\alpha>0$. 则

$$
\operatorname{prox}_{\alpha r}(z)=S_{\alpha\lambda}(z),
\qquad
[S_\tau(z)]_j=\mathrm{sign}(z_j)\max\{\lvert z_j\rvert-\tau,\,0\},
$$

其中 $\tau=\alpha\lambda$, 约定 $\mathrm{sign}(0)=0$.

**证明.** 目标按坐标分离: $\lambda\sum_j|u_j|+\frac1{2\alpha}\sum_j(u_j-z_j)^2$, 第 $j$ 项只含 $u_j$. 由 5.1 的唯一性, 全空间的极小点就是把每个一维问题的极小点拼起来 (逐个坐标取极小, 其它坐标固定, 这与 2.4 的分离论证同理). 每个一维问题是

$$
\min_{u_j}\ \alpha\lambda|u_j|+\frac12(u_j-z_j)^2,
$$

由 5.4 (把那里的步长 $\alpha$ 取成 $1$, 正则参数 $\lambda$ 取成 $\alpha\lambda$), 极小点是 $\mathrm{sign}(z_j)\max\{|z_j|-\alpha\lambda,0\}$. 拼起来即得.

**另一种写法 (用 5.3 的刻画).** $u=\operatorname{prox}_{\alpha r}(z)$ 等价于 $\frac{z-u}{\alpha}\in\lambda\partial\lVert u\rVert_1$, 逐坐标就是 $\frac{z_j-u_j}{\alpha}\in\lambda\partial|u_j|$, 而 5.4 已经解过这个一维包含. 两条路给出同一个公式.

**形状.** $|z_j|\le\tau$ 时输出 $0$ (整段压平); $|z_j|>\tau$ 时输出 $z_j-\tau\,\mathrm{sign}(z_j)$ (整体向 $0$ 平移 $\tau$). 图上是「中间一段水平, 两边斜率 $1$」的折线.

**手算小例.** $\tau=1$: $z=(3,-0.5)^T$ 给出 $S_\tau(z)=(2,0)^T$; $z=(0.2,0.3)^T$ 给出 $(0,0)^T$. 这就是「小系数清零」.

**代入邻近梯度.** Lasso 的 $\nabla f(x)=\frac1nA^T(Ax-y)$, 所以

$$
x_{k+1}=S_{\alpha\lambda}\Bigl(x_k-\frac\alpha nA^T(Ax_k-y)\Bigr).
$$

这就是迭代收缩阈值算法 (iterative shrinkage-thresholding algorithm, ISTA). 每一步: 一次矩阵向量乘 (算梯度), 一次逐坐标软阈值.

### 8.2 ISTA 与次梯度法的对比 (p.21)

课件把 ISTA 和次梯度法都用在 Lasso 上, 常步长, 画「历史最好目标间隙」对迭代数 (对数纵轴).

- ISTA: $\alpha=1/L$ ($L$ 是 $f$ 的光滑常数, 对 $\frac1{2n}\lVert Ax-y\rVert^2$ 有 $L=\lVert A\rVert^2/n$).
- 次梯度法: $\alpha=1/\sqrt{50}$.

图上 ISTA 的曲线明显更陡, 说明同一步数下目标值小得多.

**为什么会有差距 (证明思路).** 两个方法的一步代价相近 (都是 $O(nd)$), 但信息量不同.

- 次梯度法只用了一个次梯度的**方向**, 且在尖角处这个方向可能几乎不含曲率信息; 它的最坏情形保证是 $O(1/\sqrt k)$, 而且第 4.2 小节的循环说明常步长下它可能根本不收敛.
- ISTA 用了两件事: $f$ 的**完整梯度** (含曲率信息) 和 $r$ 的**精确邻近算子**. 第 9.3 小节会证明它每步严格下降; 凸情形可以做到 $O(1/k)$, 强凸时还是线性 (第 9.4 小节). 课件只做数值对比, 不给常数.

**注意.** 曲线是「历史最好」的目标间隙, 不是当前点. 次梯度法不单调; ISTA 在 $\alpha=1/L$ 时由 9.3 单调, 所以对它来说当前点也是最好点.

---

## 9. 邻近梯度法 (p.22–24)

### 9.1 算法 (p.22)

研究复合目标

$$
\min_{x\in\mathbb{R}^d}F(x)=f(x)+r(x),
\qquad f,r:\mathbb{R}^d\to\mathbb{R}\ \text{凸},\ f\ \text{为 }L\text{-光滑}.
$$

**算法 (邻近梯度, proximal gradient).** 输入: $x_0\in\mathbb{R}^d$, $\alpha=1/L$, 容差 $\varepsilon\ge0$.

1. 对 $k=0,1,2,\ldots$:
2. $u_k\leftarrow\operatorname{prox}_{\alpha r}\bigl(x_k-\alpha\nabla f(x_k)\bigr)$
3. 若 $\lVert x_k-u_k\rVert/\alpha\le\varepsilon$, 返回 $x_k$
4. $x_{k+1}\leftarrow u_k$

第 3 行的量是 $\lVert G_\alpha(x_k)\rVert$ (第 9.3 小节的定义), 所以停机条件是「梯度映射的范数不超过 $\varepsilon$」.

### 9.2 命题: 不动点即全局极小

**命题.** 对 $x\in\mathbb{R}^d$,

$$
x=\operatorname{prox}_{\alpha r}\bigl(x-\alpha\nabla f(x)\bigr)
\iff
x\in\arg\min F .
$$

**证明.** 由 5.3, 取 $z=x-\alpha\nabla f(x)$ 与 $u=x$:

$$
x=\operatorname{prox}_{\alpha r}(z)
\iff
\frac{z-x}{\alpha}\in\partial r(x)
\iff
-\nabla f(x)\in\partial r(x)
\iff
0\in\nabla f(x)+\partial r(x).
$$

由 2.3 的和规则, $\partial F(x)=\nabla f(x)+\partial r(x)$; 由 3.1, $0\in\partial F(x)$ 等价于 $x$ 是 $F$ 的全局极小.

**为什么这条重要.** 它让 $\lVert x_k-u_k\rVert/\alpha$ 成为一个**可验证的**最优性证书: 停机时若 $\varepsilon=0$, 返回的点可以被证明是全局极小, 而不是「看起来收敛了」. 这正是次梯度法缺少的东西 (那里只有目标值的界, 没有点的最优性证书).

### 9.3 下降引理 (p.23)

**定义 (梯度映射, gradient mapping).** 对 $\alpha>0$,

$$
G_\alpha(x):=\frac1\alpha\Bigl(x-\operatorname{prox}_{\alpha r}\bigl(x-\alpha\nabla f(x)\bigr)\Bigr).
$$

于是邻近梯度步就是 $u=x-\alpha G_\alpha(x)$. (定义, 无需证明; 与 Lec03 的 $G_\alpha$ 一致, 只是把投影换成邻近算子.)

**定理 (邻近梯度的下降引理).** $f:\mathbb{R}^d\to\mathbb{R}$ 为 $L$-光滑 ($L>0$), $r:\mathbb{R}^d\to\mathbb{R}$ 凸, $F=f+r$. 对 $x\in\mathbb{R}^d$, $\alpha>0$, 令 $u=x-\alpha G_\alpha(x)$. 则

$$
F(u)\le F(x)-\alpha\Bigl(1-\frac{\alpha L}{2}\Bigr)\lVert G_\alpha(x)\rVert^2 .
$$

因此 $0<\alpha<2/L$ 时, 只要 $G_\alpha(x)\neq0$, 目标值严格下降. 取 $\alpha=1/L$ 得到

$$
F(x)-F(u)\ge\frac1{2L}\bigl\lVert G_{1/L}(x)\bigr\rVert^2 .
$$

**证明.** 记 $g=\nabla f(x)$, $z=x-\alpha g$, 于是 $u=\operatorname{prox}_{\alpha r}(z)$, 且 $\lVert u-x\rVert=\alpha\lVert G_\alpha(x)\rVert$.

**第一步: 用光滑性把 $f(u)$ 放大.**

$$
F(u)=f(u)+r(u)\le f(x)+g^T(u-x)+\frac L2\lVert u-x\rVert^2+r(u). \tag{9.1}
$$

**第二步: 用邻近刻画把 $r(u)$ 换成 $r(x)$.** 由 5.3, $\dfrac{z-u}{\alpha}\in\partial r(u)$. 次梯度定义取 $v=x$:

$$
r(x)\ge r(u)+\frac{(z-u)^T}{\alpha}(x-u)
\Longrightarrow
r(u)\le r(x)-\frac{(z-u)^T(x-u)}{\alpha}.
$$

**第三步: 合并.** 代入 (9.1):

$$
F(u)-F(x)\le g^T(u-x)+\frac L2\lVert u-x\rVert^2-\frac{(z-u)^T(x-u)}{\alpha}.
$$

现在 $z-u=(x-u)-\alpha g$, 所以

$$
-\frac{(z-u)^T(x-u)}{\alpha}
=-\frac{\lVert x-u\rVert^2}{\alpha}+g^T(x-u).
$$

与 $g^T(u-x)=-g^T(x-u)$ 抵消, 只剩

$$
F(u)-F(x)\le\Bigl(\frac L2-\frac1\alpha\Bigr)\lVert u-x\rVert^2
=-\Bigl(\frac1\alpha-\frac L2\Bigr)\alpha^2\lVert G_\alpha(x)\rVert^2
=-\alpha\Bigl(1-\frac{\alpha L}{2}\Bigr)\lVert G_\alpha(x)\rVert^2 .
$$

**第四步: 两个特值.** 系数 $\alpha(1-\alpha L/2)>0$ 当且仅当 $\alpha<2/L$. $\alpha=1/L$ 时 $\frac1\alpha-\frac L2=L-\frac L2=\frac L2$, 而 $\lVert u-x\rVert=\alpha\lVert G_\alpha\rVert=\lVert G_{1/L}\rVert/L$, 故

$$
F(x)-F(u)\ge\frac L2\cdot\frac{\lVert G_{1/L}(x)\rVert^2}{L^2}=\frac1{2L}\lVert G_{1/L}(x)\rVert^2 .
$$

**注.** 定理对每个 $\alpha>0$ 都成立 (证明没有用 $\alpha\le1/L$), 但只有 $\alpha<2/L$ 时才保证严格下降; 收敛性证明通常要求 $\alpha\le1/L$, 因为那时 $Q_\alpha$ 才是 $F$ 的上界 (7.1). ISTA 取 $\alpha=1/L$ 同时满足两者.

### 9.4 强凸下的线性收敛 (p.24)

**定理 (邻近梯度的线性收敛).** $f:\mathbb{R}^d\to\mathbb{R}$ 为 $\mu$-强凸且 $L$-光滑, $0<\mu\le L$; $r:\mathbb{R}^d\to\mathbb{R}$ 凸. 记 $F=f+r$, $x^\star$ 是它的唯一极小点. 从 $x_0\in\mathbb{R}^d$ 出发, 取 $\alpha=1/L$, $\varepsilon=0$. 则对每个 $k\ge1$,

$$
F(x_k)-F(x^\star)\le\Bigl(1-\frac\mu L\Bigr)^k\bigl(F(x_0)-F(x^\star)\bigr).
$$

**证明.** 记 $x^+$ 是从 $x$ 走一步得到的点, $\alpha=1/L$.

**第一步: 对任意 $y$, 一步之后的目标值被 $y$ 处的一步模型控制.** 由 7.1, $F(x^+)\le Q_{1/L}(x^+;x)$; 由 $x^+$ 的定义, $Q_{1/L}(x^+;x)\le Q_{1/L}(y;x)$. 所以

$$
F(x^+)\le Q_{1/L}(y;x)=f(x)+\nabla f(x)^T(y-x)+r(y)+\frac L2\lVert y-x\rVert^2 .
$$

$f$ 为 $\mu$-强凸, 它的一阶下界是 $f(y)\ge f(x)+\nabla f(x)^T(y-x)+\frac\mu2\lVert y-x\rVert^2$, 即

$$
f(x)+\nabla f(x)^T(y-x)\le f(y)-\frac\mu2\lVert y-x\rVert^2 .
$$

代入:

$$
F(x^+)\le f(y)+r(y)+\frac{L-\mu}2\lVert y-x\rVert^2
=F(y)+\frac{L-\mu}2\lVert y-x\rVert^2 . \tag{9.2}
$$

**第二步: 在 $x$ 与 $x^\star$ 的连线上取 $y$.** 令 $\theta:=\mu/L\in(0,1]$,

$$
y=(1-\theta)x+\theta x^\star .
$$

$f$ 强凸, $r$ 凸, 所以 $F=f+r$ 是 $\mu$-强凸 (强凸性在和里保持). 强凸性给出

$$
F(y)\le(1-\theta)F(x)+\theta F(x^\star)-\frac\mu2\theta(1-\theta)\lVert x-x^\star\rVert^2 .
$$

又 $\lVert y-x\rVert^2=\theta^2\lVert x-x^\star\rVert^2$. 代入 (9.2) 并减去 $F(x^\star)$:

$$
F(x^+)-F(x^\star)\le(1-\theta)\bigl(F(x)-F(x^\star)\bigr)
+\Bigl[\frac{(L-\mu)\theta^2}{2}-\frac{\mu\theta(1-\theta)}2\Bigr]\lVert x-x^\star\rVert^2 .
$$

**第三步: 方括号为零.** 展开:

$$
\frac{(L-\mu)\theta^2-\mu\theta+\mu\theta^2}{2}
=\frac{L\theta^2-\mu\theta}{2}
=\frac{\theta(L\theta-\mu)}2
=0,
$$

最后一步用了 $\theta=\mu/L$. 于是

$$
F(x^+)-F(x^\star)\le\Bigl(1-\frac\mu L\Bigr)\bigl(F(x)-F(x^\star)\bigr).
$$

对 $k=1,\ldots$ 逐次代入即得定理.

**读法.** 收缩因子 $1-\mu/L=1-1/\kappa$, $\kappa=L/\mu$ 是条件数 (condition number); 与 Lec02 强凸 GD 的线性率同一形式. 关键一步是 (9.2): 它把「邻近梯度的一步」换成了「以 $y$ 为中心的一个二次上界」, 而 $y$ 沿 $x\to x^\star$ 的连线取, 剩下的距离项 $\lVert x-x^\star\rVert^2$ 的系数由 $\theta$ 控制. 若取 $\theta=1$ ($y=x^\star$), 系数是 $\frac{L-\mu}2$, 与强凸给出的 $-\frac\mu2$ 配不上; 取 $\theta=\mu/L$ 让两个系数正好抵消, 这才是内点的作用. 所以这里的论证不依赖 $r$ 可微, 也不需要 $x^\star$ 处的一阶条件.

**为什么 $x^\star$ 唯一.** $F$ 是 $\mu$-强凸, 强凸函数至多一个极小点; 而 $f$ 强凸, $r$ 凸保证 $F$ 强凸.

**拓展 (凸情形的 $O(1/k)$, 课件未印).** 若只假设 $f$ 凸且 $L$-光滑, $r$ 凸, 取 $\alpha=1/L$, 把 9.3 的下降引理与 9.2 的「$x^\star$ 处的一阶条件」结合, 可得

$$
F(x_k)-F(x^\star)\le\frac{L\lVert x_0-x^\star\rVert^2}{2k},
$$

与 Lec03 的 PGD 同一个 $O(1/k)$. 证明思路: 由 7.1 的二次上界与 $x^\star$ 处 $-\nabla f(x^\star)\in\partial r(x^\star)$, 得到一步不等式

$$
F(x^+)-F(x^\star)\le\frac L2\bigl(\lVert x-x^\star\rVert^2-\lVert x^+-x^\star\rVert^2\bigr),
$$

再对 $k$ 步求和并用 $F(x_k)$ 不增放大左边. 细节与 Lec03 §A.16 的 PGD 证明逐行对应, 只把投影刻画换成邻近刻画.

---

## 10. 全讲对照与小例汇总

### 10.1 五个方法一览

| 方法 | 每步做什么 | 假设 | 保证 |
|---|---|---|---|
| 次梯度法 | $x^+=x-\alpha s$, $s\in\partial F(x)$ | $F$ 凸, 次梯度有界 | 历史最好点 $O(1/\sqrt k)$; 常步长一般只震荡 |
| PPA | $x^+=\operatorname{prox}_{\alpha F}(x)$ | $F$ 凸 | 单调, $O(1/k)$; 每步是完整非光滑子问题 |
| 邻近梯度 / ISTA | $x^+=\operatorname{prox}_{\alpha r}(x-\alpha\nabla f(x))$ | $F=f+r$, $f$ 凸 $L$-光滑, $r$ 凸 | 每步下降; 凸 $O(1/k)$ (拓展); $f$ 强凸时线性 (课件) |
| GD | $r=0$ 的邻近梯度 | $f$ 光滑 | Lec02 |
| PGD | $r=\delta_C$ 的邻近梯度 | $C$ 闭凸 | Lec03 |

### 10.2 本讲的手算小例

1. $\partial|t|$: $t\neq0$ 是单点, $t=0$ 是 $[-1,1]$ (2.2).
2. 一维 hinge: $\partial\ell(1)=[-1,0]$; $\min\frac12x^2+2\ell(x)$ 的解 $x^\star=1$ (2.5).
3. $\partial\lVert x\rVert_1$ 在 $(2,0,-1)^T$ 处是 $\{(1,t,-1)^T:t\in[-1,1]\}$ (2.4).
4. Lasso 一维 ($A=(1,1)^T$, $y=(1,3)^T$): $\lambda\ge2$ 时 $x^\star=0$; $0<\lambda<2$ 时 $x^\star=2-\lambda$; $\lambda=1$ 时 $x^\star=1$, $F=2$ (3.2).
5. $\operatorname{prox}_{\alpha\lambda|\cdot|}$: $z=2$, 阈值 $0.5$, 输出 $1.5$; $z=-0.3$ 或 $0.4$, 输出 $0$ (5.4).
6. 次梯度法在 $|t|$ 上: $\alpha=0.5$, $0.2\to-0.3\to0.2\to\cdots$ (从 $0.8$ 出发则是 $0.3\leftrightarrow-0.2$); $\alpha=0.2$, $0.1\to-0.1\to0.1\to\cdots$ (4.2).
7. PPA 在 $|t|$ 上: $\alpha=0.5$, $0.8\to0.3\to0\to0$ (6.2).
8. PPA 在 $r(t)=\max\{-2t,t\}$ 上: $\prox$ 表为 $z<-2\alpha$ 时 $z+2\alpha$, $-2\alpha\le z\le\alpha$ 时 $0$, $z>\alpha$ 时 $z-\alpha$; $\alpha=1$, $t_0=-5$ 得 $-5\to-3\to-1\to0$ (Tut10 Q1; 见题集).
9. ISTA 两步: $f=\frac32x_1^2-x_1x_2+\frac32x_2^2-4x_2$, $\alpha=1/4$, $x^{(0)}=(-2,0)^T$ 得 $(-1/4,1/4)^T$, 再得 $(0,3/4)^T$ (Tut10 Q2; 见题集).

### 10.3 易错点

1. 负次梯度**不是**下降方向; 次梯度法的界是「历史最好点」的, 不是当前点.
2. 常步长次梯度法一般**不收敛**, 只是振荡幅度变小; 要收敛得让步长趋于 $0$.
3. $\partial F(u)$ 是**集合**; 等式 $\partial(f+r)=\nabla f+\partial r$ 要求 $f$ 可微.
4. 邻近算子的位移是 $\dfrac{z-u}{\alpha}$ 而不是 $z-u$; 阈值是 $\alpha\lambda$ 而不是 $\lambda$.
5. 邻近梯度用的是**上界** $Q_\alpha\ge F$ (需要 $\alpha\le1/L$), 不是 $F$ 本身; 所以每步下降是「极小化上界」给的.
6. ISTA 与次梯度法都用于 Lasso, 但前者用完整梯度加精确邻近算子, 后者只用一次梯度方向.
7. $\ell_1$ 的邻近算子按坐标分离, 是因为 $\ell_1$ **可分离**; 一般的 $A^TA$ 会耦合坐标, 所以 PPA 对 Lasso 没有闭式.

---

## 和 Tut / 作业的对应

- Tut09 Q1: 绝对值损失线性回归, 求全部平稳点. 对齐 **§3.1–3.2** (次梯度 + $0\in\partial F$), 并给出「折线法」.
- Tut09 Q2: 邻近极小点的存在唯一 ($m$ 有限, 中点不等式, Cauchy). 对齐 **§5.1**, 是那条定理的完整证明.
- Tut09 Q3: 步长与次梯度界 ($\Theta(\sqrt j)$, $\Theta(1/\sqrt j)$, 反例). 对齐 **§4.3–4.4**.
- Tut10 Q1: $r(t)=\max\{-2t,t\}$ 的邻近算子与 PPA 迭代. 对齐 **§5.3–5.4, §6.1**.
- Tut10 Q2: 两步 ISTA 与不动点 (强凸唯一性). 对齐 **§8.1, §9.2**.
- Tut10 Q3: 邻近梯度线性收敛的两步证明. 对齐 **§9.4**.

题面, 思路, 完整解答与「课件证明」见 `题集/题集04 nonsmooth.md`.
