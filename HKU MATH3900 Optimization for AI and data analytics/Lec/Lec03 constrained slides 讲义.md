# Constrained Optimization: 约束优化

- **来源**: `Lec/Lec03 constrained slides.pdf` (**44 页**; Moodle `_handout` = 原 slides; 2026-11 更新版)
- **对照**: `Lec/Lec03 constrained withnotes.pdf` (老师讲义+手写; 不另写一套讲义), `Lec/Lec03 constrained slides long.pdf` (168 帧动画分帧; 前 76 帧是 53 页旧版, 第 77 帧起是 44 页新版)
- **课程**: MATH3900, Prof. Lexiao Lai, 2026–27 S1
- **分段**: A p.2–17 / B p.18–29 / C p.30–34 / D p.35–44 (对齐 todo `Read:Constrained-*`)
- **版本说明**: 本讲义按 **44 页新版** 逐节核对. 新版删去四节内容加旧版小结, 仍保留在正文并标 **「旧版有、新版无」**, 供 Tut/HW 参考: B.5 等式二阶条件 (旧 p.22), B.10 Farkas 引理与 KKT 必要性证明 (旧 p.31), C.6 对偶无闭式 (旧 p.39), D.9 ALM 局部收敛 (旧 p.50), 以及旧 p.52–53 的收束. 新版新增/改写的地方已在对应小节标出.
- **说明**: 纯定义之外的公式都紧跟 **证明**. 范数是欧氏范数 $\|\cdot\|$. 证明里用到的 $L$-光滑下降引理见 Lec02.

---

## 这一讲在回答什么

无约束时, 可微局部极小点满足 $\nabla f(x^\star)=0$. 一旦只能在可行集 $C$ 里走, 负梯度可能指向 $C$ 外面, 这个条件就失效.

全讲按"约束怎么处理"分成四段, 后一段补前一段做不到的情形:

1. **A (p.2–17).** $C$ 是闭凸集, 而且投影好算. 用"走一步梯度, 再投回 $C$"得到投影梯度法 (projected gradient descent, PGD). 用梯度映射判断是不是已经满足一阶最优.
2. **B (p.18–29).** 约束写成 $g(x)\le 0$, $h(x)=0$, 投影未必好算. 用 Lagrange 乘子把最优性写成 KKT, 再用 LICQ 说明什么时候必要, 用凸性说明什么时候充分.
3. **C (p.30–34).** 乘子本身可以当变量. 对偶问题给出原问题的下界; 硬间隔 SVM 的对偶只剩非负约束, 可以再套 PGD.
4. **D (p.35–44).** 对偶函数没有闭式时, 把违反约束的代价加进目标: 二次惩罚要让罚参数 $\rho\to\infty$; 增广 Lagrange 方法 (augmented Lagrangian method, ALM) 可以固定 $\rho$, 改去更新乘子.

读的时候可以先看每小节开头的问题和加粗的定理, 证明紧跟在定理后面. 课件里的"求投影 / 把这道题算完"都在原位置算完了.

符号: $C$ 可行集, $A(x)$ 主动不等式编号, $P_C$ 欧氏投影, $G_\alpha$ 梯度映射, $L$ Lagrangian, $q$ 对偶函数, $p^\star$ 原最优值, $d^\star$ 对偶最优值, $Q_\rho$ 二次惩罚目标, $L_\rho$ 增广 Lagrangian.

---

## A. 可行方向, 凸集上的变分不等式, 投影与 PGD (p.2–17)

### A.1 一般约束形式 (p.2)

要解的是

$$
\min_{x\in\mathbb{R}^d} f(x)
\quad\text{subject to}\quad
g_i(x)\le 0\ (i=1,\ldots,m),\quad
h_j(x)=0\ (j=1,\ldots,p).
$$

$g_i$ 是不等式约束 (inequality constraint), $h_j$ 是等式约束 (equality constraint). 把它们叠成向量 $g(x)$, $h(x)$, 可行集 (feasible set) 是

$$
C:=\{x\in\mathbb{R}^d: g(x)\le 0,\ h(x)=0\},
$$

向量不等式按坐标理解. 我们要的是可行点里最小的目标值.

在任意一点 $x$, 某条约束若以等式成立, 就叫主动 (active), 否则叫不主动 (inactive). 可行点上, 每条等式都是主动的; 不主动的不等式满足 $g_i(x)<0$. 主动不等式的编号集是

$$
A(x):=\{i: g_i(x)=0\}.
$$

(定义, 无需证明.)

### A.2 硬间隔 SVM, 写成这个形式 (p.3)

特征 $a_i\in\mathbb{R}^d$, 标签 $y_i\in\{-1,1\}$, 用 $x$ 预测 $\hat y_i=\mathrm{sign}(a_i^Tx)$. 课件图上是分界线 $a^Tx=0$ 和两侧的间隔 $\rho$. 硬间隔 SVM (hard-margin SVM) 写成

$$
\min_x \frac12\|x\|^2
\quad\text{subject to}\quad
y_i a_i^Tx\ge 1,\quad i=1,\ldots,n.
$$

对照上一小节: $f(x)=\frac12\|x\|^2$, $g_i(x)=1-y_ia_i^Tx\le 0$, 一共 $m=n$ 条不等式, 没有等式. 后面 C 段把这道题改写成对偶再做.

### A.3 为什么 $\nabla f=0$ 不够 (p.4)

问的是: 局部极小点必须满足什么.

无约束时, 可微局部极小点满足 $\nabla f(x^\star)=0$. 约束之后这不必成立. 看

$$
\min f(x)=x \quad\text{在}\quad C=[0,\infty)\ \text{上}.
$$

唯一极小点是 $x^\star=0$, 但 $f'(0)=1\neq 0$. 负梯度 $-f'(0)=-1$ 指向 $C$ 的外面. 所以最优性只能约束"还被允许走的那些方向".

### A.4 可行方向与一阶必要条件 (p.5)

**定义 (可行方向, feasible direction).** $x\in C$. 向量 $s$ 是 $x$ 处的可行方向, 若存在 $\bar t>0$, 使得每个 $t\in[0,\bar t]$ 都有 $x+ts\in C$. (定义, 无需证明.)

它要求的是一整段短线段都留在 $C$ 里, 不是只要求某一个 $t$.

**定理 (可行方向一阶必要).** $f$ 在 $C$ 上的局部极小点 $x^\star$ 处可微. 则对每个可行方向 $s$,

$$
\nabla f(x^\star)^Ts\ge 0.
$$

**证明.** 反证. 若某个可行方向 $s$ 满足 $\nabla f(x^\star)^Ts<0$, 沿线段展开

$$
f(x^\star+ts)=f(x^\star)+t\nabla f(x^\star)^Ts+o(t).
$$

$t>0$ 足够小时, $t\nabla f(x^\star)^Ts+o(t)<0$, 于是 $f(x^\star+ts)<f(x^\star)$. 同时 $x^\star+ts\in C$, 与局部极小矛盾.

内点的情形可以收回无约束条件. 若 $x^\star$ 是 $C$ 的内点, 每个方向 $s$ 都是可行方向 (沿 $s$ 和沿 $-s$ 都能走一小段). 于是 $\nabla f(x^\star)^Ts\ge 0$ 对一切 $s$ 成立, 换成 $-s$ 得反号, 故 $\nabla f(x^\star)=0$.

p.4 的例子里, $x^\star=0$ 处可行方向是 $s\ge 0$, 而 $f'(0)\cdot s=s\ge 0$, 一阶条件成立, 尽管导数不是 $0$.

### A.5 凸集上的一阶最优: 变分不等式 (p.6)

可行方向要"一整段线段都在 $C$ 里". $C$ 凸的时候, 从 $x^\star$ 指向任意其他可行点 $v$ 的方向自动满足这件事, 条件可以写成一个对全体 $v\in C$ 的不等式.

**定理 (凸集上的变分不等式, variational inequality).** $C\subseteq\mathbb{R}^d$ 非空凸, $f$ 可微, $x^\star\in C$.

- 若 $x^\star$ 是 $C$ 上的局部极小, 则

$$
\nabla f(x^\star)^T(v-x^\star)\ge 0\qquad\text{对一切 }v\in C.
$$

- 若再假设 $f$ 凸, 则上面这条也是 $x^\star$ 为 $C$ 上全局极小的充分条件.

**证明.** 必要性. 任取 $v\in C$. 凸性给出线段 $x^\star+t(v-x^\star)\in C$ ($t\in[0,1]$), 所以 $s=v-x^\star$ 是可行方向. A.4 给出 $\nabla f(x^\star)^Ts\ge 0$.

充分性. $f$ 凸且可微时, 切平面是下界:

$$
f(v)\ge f(x^\star)+\nabla f(x^\star)^T(v-x^\star).
$$

右端第二项按变分不等式 $\ge 0$, 故 $f(v)\ge f(x^\star)$. $v\in C$ 任意, $x^\star$ 是全局极小.

这条还不能直接拿来迭代. 下面用投影把"走梯度"和"留在 $C$ 里"拆开.

### A.6 为什么需要投影: 单纯形上的模型平均 (p.7)

设有 $d$ 个已经训好的模型, 对 $n$ 个样本给出预测. 矩阵 $A\in\mathbb{R}^{n\times d}$ 的每一列是一个模型的预测, $y\in\mathbb{R}^n$ 是观测. 加权预测是 $\hat y=Ax$.

权重要做成凸组合: $x_j\ge 0$ 且 $\sum_j x_j=1$, 也就是概率单纯形 (probability simplex)

$$
\Delta_d:=\Bigl\{x\in\mathbb{R}^d: x_j\ge 0,\ \sum_{j=1}^d x_j=1\Bigr\}.
$$

选权重就是

$$
\min_{x\in\Delta_d} f(x),\qquad f(x):=\frac12\|Ax-y\|^2.
$$

记 $\mathbf{1}=(1,\ldots,1)^T$. 一步梯度 $x-\alpha\nabla f(x)$ 可能走出非负象限, 也可能不再满足 $\mathbf{1}^Tx=1$. 需要一个办法把试探点拉回 $C$.

### A.7 欧氏投影 (p.8)

**定义.** $C\subseteq\mathbb{R}^d$ 非空, 闭, 凸. $u\in\mathbb{R}^d$ 的欧氏投影 (Euclidean projection) 是

$$
P_C(u):=\arg\min_{x\in C}\frac12\|x-u\|^2.
$$

(定义, 无需证明. 下面的存在唯一是命题.)

**命题.** 这个最小值点存在且唯一, 所以 $P_C(u)$ 是一个点. 若 $u\in C$, 则 $P_C(u)=u$.

**证明.** 唯一. $\varphi(x)=\frac12\|x-u\|^2$ 严格凸 (Hessian 是 $I$). 严格凸函数在凸集上至多一个极小点: 若 $z_1\neq z_2$ 都是极小点, 中点的函数值严格小于两端的平均, 与极小矛盾.

存在. 设 $m=\inf_{x\in C}\varphi(x)$. 取 $x_n\in C$ 使 $\varphi(x_n)\to m$. $\{x_n\}$ 有界: 否则 $\|x_n-u\|\to\infty$, $\varphi(x_n)\to\infty$. 有界序列有收敛子列, 极限落在 $C$ 里 ($C$ 闭), 连续性给出极限的函数值等于 $m$.

最后, $u\in C$ 时 $\varphi(u)=0$, 而 $\varphi\ge 0$, 所以 $u$ 就是唯一极小点.

几何上, $P_C(u)$ 是 $C$ 里离 $u$ 最近的点.

### A.8 投影的变分刻画 (p.9)

**定理 (投影刻画).** $C$ 非空闭凸, $u\in\mathbb{R}^d$, $z\in C$. 则

$$
z=P_C(u)\quad\Longleftrightarrow\quad (u-z)^T(v-z)\le 0\quad\text{对一切 }v\in C.
$$

几何: 位移 $u-z$ 与每一条从 $z$ 指向 $C$ 内的位移 $v-z$ 夹角为直角或钝角.

**证明.** $\varphi(x)=\frac12\|x-u\|^2$ 可微且凸, $\nabla\varphi(x)=x-u$. 由 A.5, $z\in C$ 是 $\varphi$ 在 $C$ 上的全局极小, 当且仅当

$$
\nabla\varphi(z)^T(v-z)\ge 0\quad\forall v\in C,
$$

即 $(z-u)^T(v-z)\ge 0$, 也就是 $(u-z)^T(v-z)\le 0$. 而 $\varphi$ 在 $C$ 上的全局极小点正是 $P_C(u)$.

### A.9 投影不放大距离 (p.10)

**定理 (非扩张, nonexpansiveness).** $C$ 非空闭凸, $u,v\in\mathbb{R}^d$. 则

$$
\|P_C(u)-P_C(v)\|\le\|u-v\|.
$$

把输入扰动 $\varepsilon$, 投影的变化不超过 $\varepsilon$.

**证明.** 记 $p=P_C(u)$, $q=P_C(v)$. A.8 分别对这两点使用, 并各自代入对方:

$$
(u-p)^T(q-p)\le 0,\qquad (v-q)^T(p-q)\le 0.
$$

相加:

$$
(u-p-(v-q))^T(q-p)\le 0,
$$

即 $(u-v-(p-q))^T(q-p)\le 0$, 所以

$$
\|p-q\|^2\le (u-v)^T(p-q)\le\|u-v\|\,\|p-q\|.
$$

$\|p-q\|=0$ 时结论直接成立. 否则两边除以 $\|p-q\|$.

### A.10 两个闭式投影 (p.11)

课件问: 给定 $u$, 下面两个集合上的投影是什么. 都用 A.8 来认.

**线性子空间.** $C_1=\mathrm{span}\{q_1,\ldots,q_r\}$, $Q=[q_1\ \cdots\ q_r]$ 列正交, $Q^TQ=I_r$. 则

$$
P_{C_1}(u)=\sum_{i=1}^r (q_i^Tu)\,q_i=QQ^Tu.
$$

**证明.** 记 $z=QQ^Tu\in C_1$. 对任意 $w=Qa\in C_1$,

$$
(u-z)^Tw=(u-QQ^Tu)^TQa=(Q^Tu-Q^Tu)^Ta=0.
$$

$C_1$ 是子空间, $v-z$ 跑遍 $C_1$, 所以 $(u-z)^T(v-z)=0$. A.8 的不等式以等式成立, $z=P_{C_1}(u)$.

**欧氏单位球.** $C_2=\{x:\|x\|\le 1\}$.

$$
P_{C_2}(u)=
\begin{cases}
u, & \|u\|\le 1,\\
u/\|u\|, & \|u\|>1.
\end{cases}
$$

**证明.** $\|u\|\le 1$ 时 $u\in C_2$, 由 A.7 得 $P_{C_2}(u)=u$.

$\|u\|>1$ 时令 $z=u/\|u\|$, 则 $\|z\|=1$, $z\in C_2$. 对任意 $\|v\|\le 1$,

$$
(u-z)^T(v-z)
=\Bigl(1-\frac1{\|u\|}\Bigr)u^Tv-\bigl(\|u\|-1\bigr).
$$

$u^Tv\le\|u\|\|v\|\le\|u\|$, 所以第一项 $\le (\|u\|-1)$. 两项相减 $\le 0$. A.8 给出 $z=P_{C_2}(u)$.

### A.11 概率单纯形上的投影 (p.12)

投影到 $\Delta_d$ 就是

$$
\min_x \frac12\|x-u\|^2
\quad\text{s.t.}\quad
x_i\ge 0,\quad \mathbf{1}^Tx=1.
$$

做法: 每个坐标减去同一个阈值 $\tau$, 负数截成 $0$, 并且让结果加起来等于 $1$,

$$
\bigl(P_{\Delta_d}(u)\bigr)_i=\max\{u_i-\tau,0\},
\qquad
\sum_{i=1}^d\max\{u_i-\tau,0\}=1.
$$

**为什么是这个形式.** 这是该投影问题的 KKT (完整的 KKT 在 B 段; 这里先把这个二次问题的驻点条件写出来, 用来认公式). Lagrangian 取

$$
\frac12\|x-u\|^2+\tau(\mathbf{1}^Tx-1)-\mu^Tx,
\quad \mu\ge 0
$$

($\tau$ 是等式 $\mathbf{1}^Tx=1$ 的乘子, $\mu$ 是 $-x\le 0$ 的乘子). 对 $x$ 求导:

$$
x-u+\tau\mathbf{1}-\mu=0,
$$

即 $x_i=u_i-\tau+\mu_i$. 互补 $\mu_i x_i=0$, $\mu_i\ge 0$, $x_i\ge 0$. 若 $x_i>0$ 则 $\mu_i=0$, 故 $x_i=u_i-\tau$. 若 $x_i=0$ 则 $\mu_i=\tau-u_i\ge 0$, 即 $u_i\le\tau$. 合在一起就是 $x_i=\max\{u_i-\tau,0\}$.

**怎么找 $\tau$.** 把 $u$ 排成 $u_{(1)}\ge\cdots\ge u_{(d)}$. 设投影后恰有 $r\in\{1,\ldots,d\}$ 个正坐标, 则这 $r$ 个是最大的那几个, 且

$$
\tau=\frac{\sum_{i=1}^r u_{(i)}-1}{r},
\qquad
u_{(r)}>\tau\ge u_{(r+1)}.
$$

$r=d$ 时右边的 $\tau\ge u_{(r+1)}$ 略去 (没有第 $r+1$ 个). 第一段等式是因为 $\sum_{i=1}^r(u_{(i)}-\tau)=1$. 第二段是"前 $r$ 个严格为正, 其余 $\le 0$".

### A.12 梯度步再投影, 它在极小化什么 (p.13)

解 $\min_{x\in C}f(x)$ 的一步是

$$
u_k=x_k-\alpha\nabla f(x_k),
\qquad
x_{k+1}=P_C(u_k),
\quad\alpha>0.
$$

先沿负梯度走出 $C$, 再投回来.

这一步同时是局部二次模型在 $C$ 上的极小点:

$$
x_{k+1}\in\arg\min_{x\in C}
\Bigl(
f(x_k)+\nabla f(x_k)^T(x-x_k)+\frac1{2\alpha}\|x-x_k\|^2
\Bigr).
$$

**证明.** 记 $g=\nabla f(x_k)$. 展开

$$
\frac1{2\alpha}\bigl\|x-(x_k-\alpha g)\bigr\|^2
=\frac1{2\alpha}\|x-x_k\|^2+g^T(x-x_k)+\frac\alpha2\|g\|^2.
$$

所以模型函数等于 $f(x_k)-\frac\alpha2\|g\|^2+\frac1{2\alpha}\|x-(x_k-\alpha g)\|^2$. 在 $C$ 上极小化它, 就是极小化 $\|x-(x_k-\alpha g)\|^2$, 极小点正是 $P_C(x_k-\alpha g)$.

### A.13 梯度映射: 约束版的梯度 (p.14)

**定义 (梯度映射, gradient mapping).** $x\in C$, $\alpha>0$,

$$
G_\alpha(x):=\frac1\alpha\Bigl(x-P_C\bigl(x-\alpha\nabla f(x)\bigr)\Bigr).
$$

(定义, 无需证明.)

三件马上能用的事:

1. 若 $C=\mathbb{R}^d$, 投影是恒等, $G_\alpha(x)=\nabla f(x)$.
2. $G_\alpha(x)=0$ 当且仅当凸集上的一阶最优条件成立:

$$
G_\alpha(x)=0
\quad\Longleftrightarrow\quad
\nabla f(x)^T(v-x)\ge 0\quad\text{对一切 }v\in C.
$$

3. $f$ 凸时, 由 A.5, 这等价于 $x$ 是 $C$ 上的全局极小. 因此用 $\|G_\alpha(x)\|$ 当约束平稳残差 (stationarity residual).

**第 2 条的证明.** 令 $z=P_C(x-\alpha\nabla f(x))$. $G_\alpha(x)=0$ 就是 $z=x$. 由 A.8,

$$
z=x
\Longleftrightarrow
\bigl(x-\alpha\nabla f(x)-x\bigr)^T(v-x)\le 0
\quad\forall v\in C
\Longleftrightarrow
\nabla f(x)^T(v-x)\ge 0
\quad\forall v\in C.
$$

### A.14 投影梯度法 (p.15)

**算法 (PGD).** 输入: 非空闭凸 $C$, $x_0\in C$, $\alpha>0$, $\varepsilon\ge 0$.

1. 对 $k=0,1,2,\ldots$:
2. $z_k\leftarrow P_C(x_k-\alpha\nabla f(x_k))$
3. 若 $\|x_k-z_k\|/\alpha\le\varepsilon$, 返回 $x_k$
4. 否则 $x_{k+1}\leftarrow z_k$

停机条件就是 $\|G_\alpha(x_k)\|\le\varepsilon$. 容差是停止规则, 不是最优性条件本身.

套回 A.6: $\nabla f(x)=A^T(Ax-y)$,

$$
x_{k+1}=P_{\Delta_d}\bigl(x_k-\alpha A^T(Ax_k-y)\bigr).
$$

从 $x_0=\mathbf{1}/d$ 出发, 每一步投影都落回单纯形, 所以每个迭代都是合法权重.

### A.15 PGD 的下降引理 (p.16)

**定理.** $C$ 非空闭凸, $f$ 为 $L$-光滑, $L>0$. 对 $x\in C$, $\alpha>0$, 令 $z=P_C(x-\alpha\nabla f(x))$. 则

$$
f(z)\le f(x)-\Bigl(\frac1\alpha-\frac L2\Bigr)\|z-x\|^2.
$$

因此 $0<\alpha<2/L$ 时, 只要这一步不是 $0$, 函数值严格下降. 取 $\alpha=1/L$ 可以写成残差的形式

$$
f(x)-f(z)\ge\frac1{2L}\bigl\|G_{1/L}(x)\bigr\|^2.
$$

**证明.** Lec02 的下降引理:

$$
f(z)\le f(x)+\nabla f(x)^T(z-x)+\frac L2\|z-x\|^2.
$$

再用投影刻画, 把 $v$ 取成当前的 $x\in C$:

$$
\bigl(x-\alpha\nabla f(x)-z\bigr)^T(x-z)\le 0,
$$

即 $\|x-z\|^2\le\alpha\nabla f(x)^T(x-z)$, 也就是

$$
\nabla f(x)^T(z-x)\le-\frac1\alpha\|z-x\|^2.
$$

代回下降引理, 得到定理里的系数 $\frac1\alpha-\frac L2$.

$\alpha=1/L$ 时系数为 $\frac L2$, 所以 $f(x)-f(z)\ge\frac L2\|z-x\|^2$. 又 $\|z-x\|=\alpha\|G_\alpha(x)\|=\|G_{1/L}(x)\|/L$, 故

$$
\frac L2\|z-x\|^2=\frac1{2L}\|G_{1/L}(x)\|^2.
$$

### A.16 凸且 $L$-光滑时的 $O(1/k)$ (p.17)

**定理.** $C$ 非空闭凸, $f$ 凸且 $L$-光滑, $L>0$, 存在极小点 $x^\star\in C$. 从 $x_0\in C$ 出发, 取 $\alpha=1/L$, $\varepsilon=0$. 则对每个 $k\ge 1$,

$$
f(x_k)-f(x^\star)\le\frac{L\|x_0-x^\star\|^2}{2k}.
$$

若算法中途停下, 就把序列用停住的那个点延拓下去, 上式仍然对每个 $k$ 写.

速率和无约束梯度法的 $O(1/k)$ 相同.

**证明.** 记 $g=\nabla f(x)$, $\alpha=1/L$, $z=P_C(x-\alpha g)$. 目标是一步不等式

$$
f(z)-f(x^\star)\le\frac L2\Bigl(\|x-x^\star\|^2-\|z-x^\star\|^2\Bigr).
$$

投影刻画取 $v=x^\star$:

$$
(x-\alpha g-z)^T(x^\star-z)\le 0.
$$

拆开就是 $(x-z)^T(x^\star-z)\le\alpha g^T(x^\star-z)$, 两边除以 $\alpha$ 并改号:

$$
g^T(z-x^\star)\le-\frac1\alpha(x-z)^T(x^\star-z).
$$

把 $x^\star-z=(x^\star-x)+(x-z)$ 代进去:

$$
g^T(z-x^\star)
\le-\frac1\alpha(x-z)^T(x^\star-x)-\frac1\alpha\|x-z\|^2.
$$

下降引理加凸性的切平面 $f(x)+g^T(x^\star-x)\le f(x^\star)$:

$$
f(z)
\le f(x)+g^T(z-x)+\frac L2\|z-x\|^2
\le f(x^\star)+g^T(z-x^\star)+\frac L2\|z-x\|^2.
$$

所以

$$
f(z)-f(x^\star)
\le -\frac1\alpha(x-z)^T(x^\star-x)-\frac1\alpha\|x-z\|^2+\frac L2\|x-z\|^2.
$$

$\alpha=1/L$ 时 $-\frac1\alpha+\frac L2=-\frac L2$, 上式变成

$$
f(z)-f(x^\star)
\le -L(x-z)^T(x^\star-x)-\frac L2\|x-z\|^2.
$$

把 $\|x^\star-z\|^2=\|(x^\star-x)+(x-z)\|^2$ 展开, 得到

$$
2(x-z)^T(x^\star-x)=\|x^\star-z\|^2-\|x^\star-x\|^2-\|x-z\|^2.
$$

代进前一项:

$$
-L(x-z)^T(x^\star-x)
=\frac L2\|x-x^\star\|^2-\frac L2\|z-x^\star\|^2+\frac L2\|x-z\|^2.
$$

与 $-\frac L2\|x-z\|^2$ 相加, $\|x-z\|^2$ 抵消, 留下

$$
f(z)-f(x^\star)\le\frac L2\Bigl(\|x-x^\star\|^2-\|z-x^\star\|^2\Bigr).
$$

对 $x_0,\ldots,x_{k-1}$ 求和, 左边的距离项折叠:

$$
\sum_{i=0}^{k-1}\bigl(f(x_{i+1})-f(x^\star)\bigr)
\le\frac L2\|x_0-x^\star\|^2.
$$

$\alpha=1/L<2/L$, A.15 说 $\{f(x_i)\}$ 不增, 所以每一项 $f(x_{i+1})-f(x^\star)$ 都不小于 $f(x_k)-f(x^\star)$. 共 $k$ 项, 得到定理.

$\varepsilon=0$ 时若某步 $\|G_\alpha(x_k)\|=0$, 则 A.13 加 $f$ 凸给出 $x_k$ 已经是全局极小, 间隙是 $0$. 把序列冻在这一点, 不等式仍成立.

**课件另外点了两句, 不另印常数.**

- $C$ 仍闭凸, $f$ 仍 $L$-光滑, 但 $f$ 可以非凸, 只假设 $f$ 在 $C$ 上有下界. 这时保证的是一阶平稳, 不是函数间隙. 由 $\alpha=1/L$ 的下降引理加总 (常数是从 A.15 推出来的, 幻灯片没有印出来):

$$
\sum_{i=0}^{N-1}\bigl\|G_{1/L}(x_i)\bigr\|^2
\le 2L\Bigl(f(x_0)-\inf_C f\Bigr),
$$

因此前 $N$ 步里最小的残差平方是 $O(1/N)$.

- $f$ 再强凸时, 收敛是线性的, 和无约束 GD 同一类: 证明里把凸性下界换成强凸不等式, 距离会按比例收缩. 课件只点名线性收敛, 不给常数.

每一步要一次梯度和一次投影. 两样都便宜时 PGD 才实用. 投影贵, 或者 $C$ 不凸, 就改用定义约束的那些函数来写最优性, 这是 B 段.

---

## B. Lagrange 乘子与 KKT (p.18–29)

### B.1 一条直线: 线性等式 (p.18)

先看一个能用手算完的等式, 用来看出乘子从哪来. 问题是 $\min_{x\in\mathbb{R}^2} f(x)$, $f$ 可微, 约束

$$
h(x)=x_1+x_2-1=0.
$$

可行点处, $s$ 是可行方向当且仅当 $s_1+s_2=0$: 这时 $x+ts$ 对每个 $t$ 都留在直线上. 于是 $s=(1,-1)^T$ 和 $-s$ 都可行, 而 $\nabla h(x)=(1,1)^T$ 是这条直线的法向.

在局部极小点 $x^\star$ 上对 $s$ 和 $-s$ 用 A.4:

$$
\nabla f(x^\star)^Ts\ge 0,
\qquad
\nabla f(x^\star)^T(-s)\ge 0,
$$

所以 $\nabla f(x^\star)^Ts=0$. $\nabla f(x^\star)$ 垂直于直线, 也就是和 $\nabla h(x^\star)$ 平行:

$$
\nabla f(x^\star)+\nu^\star\nabla h(x^\star)=0
\quad\text{对某个 }\nu^\star\in\mathbb{R}.
$$

$\nu^\star$ 就是这条约束的 Lagrange 乘子. 下一步把"直线"换成"弯曲的曲面".

### B.2 非线性等式: 切空间 (p.19)

设 $h:\mathbb{R}^d\to\mathbb{R}^p$ 连续可微, $C=\{x: h(x)=0\}$. 约束一弯, 往往只剩 $s=0$ 这种平凡可行方向. 例如圆周上, 任何非零直线方向都会立刻离开圆周. 局部几何改由曲面上的曲线来记.

设 $\gamma(t)\in C$, $\gamma(0)=x$, $\gamma$ 可微. $h(\gamma(t))=0$ 在 $t=0$ 附近成立, 链式法则给出

$$
J_h(x)\gamma'(0)=0,
$$

即 $\gamma'(0)\in\ker J_h(x)$. $J_h(x)\in\mathbb{R}^{p\times d}$ 是 $h$ 的 Jacobian, 每一行是一条约束的梯度.

**引理 (正则水平集, regular level set).** $x\in C$ 且 $\mathrm{rank}(J_h(x))=p$. 则对每个 $s\in\ker J_h(x)$, 存在 $\varepsilon>0$ 和连续可微曲线 $\gamma:(-\varepsilon,\varepsilon)\to C$, 使 $\gamma(0)=x$, $\gamma'(0)=s$.

这些速度组成切空间 (tangent space) $T_x=\ker J_h(x)$.

**证明.** $\mathrm{rank}(J_h(x))=p$ 说明有 $p$ 个变量的偏导块可逆. 把坐标写成 $x=(y,z)$, $y\in\mathbb{R}^p$ 是这 $p$ 个变量, $z\in\mathbb{R}^{d-p}$ 是自由变量, 并且 $\partial h/\partial y$ 在该点可逆. 隐函数定理给出 $z^\star$ 附近的 $C^1$ 映射 $\varphi$, 满足 $h(\varphi(z),z)=0$, $\varphi(z^\star)=y^\star$.

$s=(s_y,s_z)\in\ker J_h(x)$ 意味着 $s_y=-(\partial h/\partial y)^{-1}(\partial h/\partial z)s_z$. 令

$$
\gamma(t)=\bigl(\varphi(z^\star+ts_z),\ z^\star+ts_z\bigr).
$$

则 $h(\gamma(t))=0$, $\gamma(0)=x$, $\gamma'(0)=s$.

### B.3 Lagrange 乘子规则 (p.20)

问题是 $\min f(x)$, $h_i(x)=0$ ($i=1,\ldots,p$), $f$ 和每个 $h_i$ 连续可微. Jacobian 的第 $i$ 行是 $\nabla h_i(x)^T$,

$$
J_h(x)=\begin{bmatrix}\nabla h_1(x)&\cdots&\nabla h_p(x)\end{bmatrix}^T\in\mathbb{R}^{p\times d}.
$$

$\mathrm{rank}(J_h(x))=p$ 当且仅当 $\nabla h_1(x),\ldots,\nabla h_p(x)$ 线性无关.

**定理 (Lagrange 乘子规则, Lagrange multiplier rule).** $x^\star$ 是局部极小, 且 $\mathrm{rank}(J_h(x^\star))=p$. 则存在 $\nu^\star\in\mathbb{R}^p$ 使

$$
\nabla f(x^\star)+J_h(x^\star)^T\nu^\star
=\nabla f(x^\star)+\sum_{i=1}^p\nu_i^\star\nabla h_i(x^\star)=0.
$$

等价写法: $\nabla f(x^\star)$ 落在 $\nabla h_1(x^\star),\ldots,\nabla h_p(x^\star)$ 张成的子空间里, 也就是 $\nabla f(x^\star)\in\mathrm{row}(J_h(x^\star))$.

**证明.** 任取 $s\in\ker J_h(x^\star)=T_{x^\star}$. 正则水平集引理给出曲线 $\gamma\subset C$, $\gamma(0)=x^\star$, $\gamma'(0)=s$. $t=0$ 是 $f(\gamma(t))$ 的局部极小, 所以

$$
\frac{d}{dt}f(\gamma(t))\Big|_{t=0}=\nabla f(x^\star)^Ts=0.
$$

于是 $\nabla f(x^\star)$ 垂直于 $\ker J_h(x^\star)$. 线性代数: $(\ker A)^\perp$ 等于 $A$ 的行空间, 故 $\nabla f(x^\star)=J_h(x^\star)^T\mu$ 对某个 $\mu$. 取 $\nu^\star=-\mu$ 即得定理的符号.

### B.4 例: 圆上的线性函数 (p.21)

课件只给出题目, 这里算完. 解

$$
\min_{x\in\mathbb{R}^2} x_1+x_2
\quad\text{subject to}\quad
x_1^2+x_2^2-2=0.
$$

$h(x)=x_1^2+x_2^2-2$, $\nabla f=(1,1)^T$, $\nabla h=(2x_1,2x_2)^T$. 圆上 $x\neq 0$, 所以 $\mathrm{rank}(J_h)=1$, 乘子规则可以用:

$$
1+2\nu x_1=0,\qquad 1+2\nu x_2=0.
$$

两式相减得 $x_1=x_2$. 代入圆: $2x_1^2=2$, $x_1=\pm 1$.

| 点 | $\nu$ | $f$ |
|---|---|---|
| $(1,1)^T$ | $-1/2$ | $2$ |
| $(-1,-1)^T$ | $1/2$ | $-2$ |

圆周紧, 连续函数取到最大最小值, 所以全局极小是 $(-1,-1)^T$, 全局极大是 $(1,1)^T$. 新版 slides 到这里就够: 圆周上只有这两个 KKT 点, 比较函数值即得全局极小. 想用乘子读曲率的话, 旧版二阶条件在 B.5 (新版已删).

**新版的位置.** 这一页在 44 页新版是 p.21, 只印题目, 不印解答; 上面的计算是讲义补完的, 也是 Tut06 的同类练习.

### B.5 等式约束的二阶条件 (旧版 p.22; **旧版有、新版无**)

> **版本说明.** 44 页新版删去了这一节 (旧版 53 页的 p.22). 下面的内容保留给 Tut/HW 与理解用, 新版 slides 不考. 新版在圆上例子里只要求用 KKT 加紧性比较函数值, 见 B.4.

等式约束问题的 Lagrangian 是

$$
L(x,\nu)=f(x)+\sum_{i=1}^p\nu_i h_i(x).
$$

曲率只在切空间 $T_{x^\star}=\ker J_h(x^\star)$ 上检验, 用的是 Lagrangian 对 $x$ 的 Hessian

$$
H:=\nabla_{xx}^2 L(x^\star,\nu^\star)
=\nabla^2 f(x^\star)+\sum_{i=1}^p\nu_i^\star\nabla^2 h_i(x^\star).
$$

**定理.** $f,h_1,\ldots,h_p$ 在 $x^\star$ 附近二阶连续可微, $h(x^\star)=0$, $\mathrm{rank}(J_h(x^\star))=p$, 且存在 $\nu^\star$ 使 $\nabla_x L(x^\star,\nu^\star)=0$.

- 必要: 若 $x^\star$ 是局部极小, 则 $s^THs\ge 0$ 对一切 $s\in T_{x^\star}$.
- 充分: 若 $s^THs>0$ 对一切非零 $s\in T_{x^\star}$, 则 $x^\star$ 是局部极小.

和无约束二阶条件同一句话, 只是 $s$ 限制在切方向上. $\nabla^2 f$ 本身在切空间上的符号不够, 约束的弯曲被 $\sum\nu_i\nabla^2 h_i$ 收进来了.

**证明.** 必要性. 取 $s\in T_{x^\star}$, 用 B.2 的曲线 $\gamma$, $\gamma(0)=x^\star$, $\gamma'(0)=s$, $h(\gamma(t))=0$. 直接求导:

$$
\frac{d^2}{dt^2}f(\gamma(t))\Big|_{0}
=\gamma'(0)^T\nabla^2 f(x^\star)\gamma'(0)+\nabla f(x^\star)^T\gamma''(0).
$$

每条 $h_i(\gamma(t))$ 恒为 $0$, 同样有

$$
\gamma'(0)^T\nabla^2 h_i(x^\star)\gamma'(0)+\nabla h_i(x^\star)^T\gamma''(0)=0.
$$

乘 $\nu_i^\star$ 再求和, 与 $f$ 的二阶导数相加. $\nabla f+J_h^T\nu^\star=0$ 把 $\gamma''(0)$ 的系数消掉, 留下

$$
\frac{d^2}{dt^2}f(\gamma(t))\Big|_{0}=s^THs.
$$

$t=0$ 是 $f\circ\gamma$ 的局部极小, 一阶导数已经是 $0$ (B.3), 二阶导数必须 $\ge 0$.

充分性. 秩条件让隐函数定理把 $C$ 局部写成自由变量 $z$ 的图像 $y=\varphi(z)$. 约束问题在 $x^\star$ 附近就是无约束地极小化 $\psi(z)=f(\varphi(z),z)$. 上面的链式计算说明: $\nabla\psi(z^\star)=0$ 就是 Lagrange 条件, 而 $\nabla^2\psi(z^\star)$ 正定等价于 $s^THs>0$ 对所有非零切向量 (直线 $z^\star+ts_z$ 抬到曲面上, 初速度跑遍 $T_{x^\star}$). Lec02 的无约束二阶充分条件给出 $z^\star$ 是 $\psi$ 的局部极小, 也就是 $x^\star$ 是约束局部极小.

**回到圆上的例子.** $H=\nabla^2 f+\nu\nabla^2 h=2\nu I$. 切空间是与 $\nabla h$ 垂直的方向, 在两个驻点上都是 $\{s: s_1+s_2=0\}$.

- 在 $(-1,-1)^T$, $\nu=1/2$, $H=I$, $s^THs=\|s\|^2>0$ ($s\neq 0$). 二阶充分条件: 局部极小.
- 在 $(1,1)^T$, $\nu=-1/2$, $H=-I$, $s^THs=-\|s\|^2<0$. 二阶必要条件失败, 不是局部极小.

### B.6 带不等式的 Lagrangian 与 KKT (p.22–23)

一般约束问题的 Lagrangian 是

$$
L(x,\lambda,\nu):=f(x)+\lambda^Tg(x)+\nu^Th(x),
\qquad
\lambda\in\mathbb{R}^m,\ \nu\in\mathbb{R}^p.
$$

约定 $g_i(x)\le 0$, 所以不等式乘子用 $\lambda_i\ge 0$; 等式乘子 $\nu_j$ 没有符号限制. 只有等式时 $L(x,\nu)=f(x)+\nu^Th(x)$ (B.5 用的就是这一形式). 对决策变量求导:

$$
\nabla_x L(x,\lambda,\nu)
=\nabla f(x)+\sum_{i=1}^m\lambda_i\nabla g_i(x)+\sum_{j=1}^p\nu_j\nabla h_j(x).
$$

**定义 (KKT 条件, Karush–Kuhn–Tucker conditions).** $f,g_i,h_j$ 可微. 三元组 $(x,\lambda,\nu)$ 满足 KKT, 若下面四条同时成立:

1. 平稳 (stationarity): $\nabla_x L(x,\lambda,\nu)=0$.
2. 可行性 (feasibility): $g_i(x)\le 0$, $h_j(x)=0$.
3. 不等式乘子非负: $\lambda_i\ge 0$. $\nu$ 无限制.
4. 互补松弛 (complementary slackness): $\lambda_i g_i(x)=0$.

$x$ 叫 KKT 点, 若存在 $\lambda,\nu$ 使三元组满足 KKT. KKT 点是局部极小的候选. 互补允许某条主动约束的乘子为 $0$, 条件并不要求主动乘子严格正.

**新版的位置.** 新版 p.22 只讲 Lagrangian 的定义与乘子符号约定, p.23 讲 KKT 四条, 并把"KKT 点是候选, 不必是局部极小"写在页末. 两页合在这里, 顺序不变.

接着两个问题要分开: 什么时候极小点必须是 KKT 点 (必要性, 要约束规格); 什么时候 KKT 点一定是极小点 (充分性, 凸的时候不用约束规格).

### B.7 什么时候 KKT 是必要的 (p.24)

**定义 (线性无关约束规格, linear independence constraint qualification, LICQ).** 可行点 $x$ 处 LICQ 成立, 若主动约束的梯度

$$
\{\nabla g_i(x): i\in A(x)\}\cup\{\nabla h_j(x): j=1,\ldots,p\}
$$

线性无关.

**定理.** $f,g_i,h_j$ 在局部极小点 $x^\star$ 附近连续可微, 且 $x^\star$ 处 LICQ 成立. 则存在乘子 $\lambda^\star,\nu^\star$ 满足全部 KKT 条件.

LICQ 是"正则性够用"的充分条件. LICQ 失败, 并不因此断定乘子不存在.

**证明思路 (旧版 p.31; 新版不要求默写).** 三步.

1. 先管住严格可行的线性化方向. 若 $s$ 使每条主动不等式 $\nabla g_i(x^\star)^Ts<0$, 且 $J_h(x^\star)s=0$, 则沿正则水平集曲线走一小步仍在可行集内, 且目标下降, 与局部极小矛盾.
2. 把严格不等号放宽成 $\le$. LICQ 给出一个方向 $d$, 使每条主动约束 $\nabla g_i^Td=-1$ 且 $J_hd=0$; 若存在 $s$ 满足 $\nabla g_i^Ts\le0$, $J_hs=0$ 但 $\nabla f^Ts<0$, 则 $s+\varepsilon d$ 落回第 1 步的严格情形, 矛盾.
3. 于是 $As\le0$, $Bs=0$ $\Rightarrow$ $c^Ts\ge0$ ($A$ 的行是主动 $\nabla g_i$, $B=J_h(x^\star)$, $c=\nabla f(x^\star)$). 满行秩 Farkas 引理给出 $\lambda\ge0$, $\nu$ 使 $c+A^T\lambda+B^T\nu=0$; 不主动的乘子取 $0$.

完整证明见 B.10.

**新版的处理.** 44 页新版在这里只给定义和陈述 (p.24), **不给证明**, 也不再印 Farkas 引理. 旧版 (53 页) 的处理是: 证明放在旧 p.31, 用满行秩 Farkas 引理, 见下面 B.10 (标 **旧版有、新版无**). 新版把证明删去, 只要求会用 LICQ 判断"能不能直接写 KKT".

#### 补充 (拓展): 正则条件 / 约束规格 (regularity condition, constraint qualification)

**名字.** 课件与作业里说的 regularity condition, 就是文献里的**约束规格** (constraint qualification, CQ): 在可行点处对约束加的一个"一阶非退化"假设. 它只有一个用途 —— 让 **局部极小 $\Rightarrow$ 存在乘子** 这一步成立, 即让 KKT 成为必要条件. 它**不**管反方向 (KKT 点是不是极小), 那要靠凸性或二阶条件.

**为什么非要有它 (两个反例).**

- $\min (t-1)^2$ s.t. $t^3\le 0$: 可行集仍是 $t\le 0$, 最小点 $t=0$; 但 $\nabla(t^3)|_{t=0}=0$, 平稳式 $-2+\lambda\cdot 0=0$ 无解, 极小点**没有乘子** (HW3 Q1(e)).
- $\min -x_1$ s.t. $x_1^2\le 0$: 可行集退化成 $\{0\}$, 最小点 $0$; $\nabla g(0)=0$, 同样写不出乘子.

**几何内容 (拓展, 讲义自拟).** 记**切锥**与**线性化锥**

$$
T_C(x)=\{s:\exists\,\gamma\in C^1,\ \gamma(0)=x,\ \gamma'(0)=s,\ \gamma(t)\in C\ (t\ge0)\},
\qquad
L(x)=\{s:\ J_h(x)s=0,\ \nabla g_i(x)^Ts\le0\ \ (i\in A(x))\}.
$$

**总有 $T_C(x)\subseteq L(x)$** (沿可行曲线一阶展开: 等式方向导数为 $0$, 主动不等式方向导数 $\le0$). CQ 要求反过来的包含:

$$
T_C(x)=L(x).
$$

这就是"**约束的一阶近似没有走样**": 每个线性化可行方向, 都真的是某条可行曲线的速度. 一旦有了这个等式, B.10 的 Farkas 论证就把"$\nabla f$ 在 $T_C$ 上非负"翻译成"$\nabla f$ 是约束梯度的非负组合", 乘子就出现了.

**证明思路 ($L(x)\subseteq T_C(x)$, 在 LICQ 下).** 任取 $s\in L(x)$. LICQ 保证可以取到 $d$, 使 $J_h(x)d=0$ 且每条主动约束 $\nabla g_i(x)^Td=-1$ (行满秩线性方程组有解). 于是 $s+\varepsilon d$ ($\varepsilon>0$) 满足严格不等式 $\nabla g_i^T(s+\varepsilon d)<0$; 由正则水平集引理 (B.2), 沿曲线走 $t>0$ 一小步仍在可行集内, 其初速度就是 $s+\varepsilon d$. 令 $\varepsilon\downarrow0$ 得到 $s$ 本身是切向量. 细节与 B.7 证明思路第 1–2 步一致.

**常用的 CQ (由强到弱, 外加凸问题那一条).**

| 名称 | 表述 | 给出什么 |
|---|---|---|
| 正则点 (regular point) | 只有等式时 $\operatorname{rank}J_h(x)=p$ | Lagrange 乘子规则 (B.3); $\dim T_C=d-p$ |
| LICQ | $\{\nabla g_i(x):i\in A(x)\}\cup\{\nabla h_j(x)\}$ 线性无关 | KKT 必要 (B.7); 乘子**唯一** |
| MFCQ | $\operatorname{rank}J_h(x)=p$ 且 $\exists d:\ J_h(x)d=0,\ \nabla g_i(x)^Td<0\ (i\in A(x))$ | 仍保证乘子**存在** (乘子集非空有界); 不必唯一 |
| Slater | 凸 $f,g_i$, 仿射 $h$, 存在严格可行点 | 强对偶 $d^\star=p^\star$ 且对偶可达 (C.3) |

关系: LICQ $\Rightarrow$ MFCQ $\Rightarrow$ (存在乘子). 仿射约束 (盒、多面体) 只要梯度行无关就**自动** LICQ, 所以 HW3 Q2 的盒问题 LICQ 恒成立. Slater 是"凸问题 + 对偶"一侧的 CQ, 与 LICQ 不能互相替代. MFCQ 的证明超出本课 (新版不讲), 只需记住它是更弱的替代品: 允许主动约束梯度线性相关, 只要求存在一个把所有主动不等式同时**严格**压下的方向.

**考场检查清单 (必须逐主动集).**

1. 写出全部 $\nabla h_j(x)$, $\nabla g_i(x)$;
2. 列出候选主动集 $A(x)=\{i:g_i(x)=0\}$;
3. 在该点算这组向量, 检查线性无关 (或算 rank);
4. 对**每个**可能的主动集分别做, 不能只查"全主动"或"全不主动";
5. 若发现某个梯度为零, 或两个梯度成比例, 先怀疑退化: 该点可能没有乘子, 也可能乘子不唯一, 此时 KKT 的结论要打折扣.

**HW3 Q3 的两个实例.**

- (a) 只有等式: $\nabla h_1=(2x_1,2x_2,0)^T$, $\nabla h_2=(-1,0,1)^T$. 第三坐标先给 $b=0$ ($\nabla h_1$ 第三分量为 $0$, $\nabla h_2$ 为 $1$), 再用可行点 $x_1^2+x_2^2=2$ 给 $a=0$: rank $=2$ 处处成立.
- (b) 加 $g_1=1-x_1\le0$, $g_2=-x_2\le0$: 两不等式不能同时主动 ($x_1=1,x_2=0$ 不满足 $h_1$); 三种主动集逐一验, 三个梯度都线性无关.

**四个误区.**

1. CQ 只保证"必要", 不把 KKT 点变成极小点.
2. LICQ 失效不等于没有乘子, 只是"可能没有, 也可能不唯一".
3. CQ 是**逐点**性质: 必须说清"在哪个点、主动集是什么".
4. CQ 依赖**约束的写法**: $g\le0$ 与 $g^3\le0$ 可行集相同, CQ 却一个成立一个失效 (HW3 Q1(e)); 冗余约束同理 (Tut6 Q3).

#### 补充 (拓展): 全局极小与 KKT 是两件事

**短答.** 不一定. 逻辑只有三层:

1. 全局极小 $\Rightarrow$ 局部极小 (定义);
2. 局部极小 + 在 $x^\star$ 处 CQ $\Rightarrow$ 是 KKT 点 (B.7 的定理);
3. 所以 **全局极小 + CQ $\Rightarrow$ KKT; 没有 CQ, 可以不是**.

"全局"这个前提本身**不提供任何乘子**: 它只是免费满足了"局部"这一条, 剩下的全靠 CQ.

**三个反例 (都不需要硬构造).**

- **CQ 失效, 且 KKT 点集为空**: $\min (t-1)^2$ s.t. $t^3\le0$. 可行集仍是 $t\le0$, 全局极小 $t=0$, 值 $1$; 但 $\nabla(t^3)|_0=0$, 平稳式 $-2+\lambda\cdot0=0$ 无解, $t=0$ 不是 KKT 点, 而整个问题也没有任何 KKT 点 (HW3 Q1(e)).
- **连凸问题也失效**: $\min -x_1$ s.t. $x_1^2\le0$. 可行集是 $\{0\}$, 全局极小即 $0$; $\nabla f=(-1,0)$, $\nabla g(0)=0$, 平稳式 $-1+\lambda\cdot0=0$ 无解. 这里 $f$ 线性 (凸), $g$ 也凸 —— 凸性只让 KKT **充分** (B.11), 从不保证必要.
- **等式版**: $\min t$ s.t. $t^2=0$. 全局极小 $t=0$, $\nabla h(0)=0$, $\operatorname{rank}J_h=0<1$, CQ 失效, 乘子不存在.

**两个前提性的坑.**

- **目标不可微时 KKT 无定义**: $\min|t|$ 的全局极小是 $0$, 但 $\nabla f(0)$ 不存在, "是不是 KKT"这个问题不成立; 正确工具是 Lec04 的次梯度条件 $0\in\partial f(x)+N_C(x)$.
- **最小值不存在时无从谈**: $\min_{t\in\mathbb R}e^t$ 的下确界 $0$ 取不到, 没有 minimizer, 也就没有"最优解是不是 KKT"的问题.

**"总是成立"的版本 (拓展, 课程未讲): Fritz John 条件.** 设 $f,g_i,h_j$ 在 $x^\star$ 附近 $C^1$, $x^\star$ 是局部极小. 则存在 $(\lambda_0,\lambda,\nu)\ne0$, $\lambda_0\ge0$, $\lambda\ge0$, 使

$$
\lambda_0\nabla f(x^\star)+\sum_i\lambda_i\nabla g_i(x^\star)+\sum_j\nu_j\nabla h_j(x^\star)=0,
\qquad \lambda_ig_i(x^\star)=0 .
$$

- 若 $\lambda_0>0$: 除以 $\lambda_0$ 即得 KKT;
- 若只能取 $\lambda_0=0$: 约束自身就能把 $\nabla f$ 抵消, 目标信息用不上 —— 这正是 CQ 失效的代数标志.

所以 CQ 的等价说法是: **Fritz John 乘子中的 $\lambda_0$ 可以取成 $>0$** (归一化后即 KKT 乘子). 它只要求 $C^1$ 与局部极小, 不需要任何 CQ; 代价是当 $\lambda_0=0$ 时结论退化, 什么也算不出来.

**反方向同样不通: KKT $\nRightarrow$ 极小.** HW3 Q3(c) 的 $x_B=(\sqrt2,0,\sqrt2)^T$ 是 KKT 点 ($\lambda=(0,0)$, $\nu=(-10/9,0)$), 但沿可行弧一步目标就下降, 它连局部极小都不是. 要升级需要:

- KKT $\Rightarrow$ 全局极小: $f,g_i$ 凸, $h$ 仿射 (B.11);
- KKT $\Rightarrow$ 局部极小: 二阶充分条件 (临界锥上 $s^THs>0$, 旧版 B.5).

**一张决策表.**

| 断言 | 一般成立? | 需要的额外条件 |
|---|---|---|
| 全局极小 $\Rightarrow$ 局部极小 | 是 | 定义 |
| 局部极小 $\Rightarrow$ KKT | 否 | $C^1$ + 在 $x^\star$ 处 CQ |
| 全局极小 $\Rightarrow$ KKT | 否 | $C^1$ + 在 $x^\star$ 处 CQ |
| KKT $\Rightarrow$ 局部极小 | 否 | 二阶充分条件 |
| KKT $\Rightarrow$ 全局极小 | 否 | $f,g_i$ 凸 + $h$ 仿射 |

**两点使用注意.**

1. **CQ 只需在最优解那一点成立**; "处处成立"只是最容易验证的充分条件, HW3 Q3 用的正是"处处 LICQ".
2. **凸问题还有另一条必要性路线**: 凸 + Slater $\Rightarrow$ 强对偶且对偶可达 (C.3), 于是最优解处必有乘子 —— 这条路不需要 LICQ, 但对非凸问题无效.

**考场模板句.**

- 正用: "可行集紧 + 目标连续 $\Rightarrow$ 全局极小存在; 可行集上处处 LICQ $\Rightarrow$ 全局极小必为 KKT 点; 故只需在 KKT 候选中比较函数值."
- 禁用: "KKT 点就是极小点"; 以及无条件的 "全局极小一定是 KKT 点".

下面先按课件的顺序把 KKT 系统解完.

### B.8 解 KKT 系统的步骤 (p.25)

1. 把约束写成标准形 $g_i(x)\le 0$. 例如 $a^Tx\ge\beta$ 写成 $\beta-a^Tx\le 0$.
2. 写出 $L=f+\lambda^Tg+\nu^Th$, 记住 $\lambda\ge 0$.
3. 枚举主动集. 对每一个候选的主动不等式集合: 这些 $g_i(x)=0$, 其余 $\lambda_i=0$, 再和全部等式, 平稳条件一起解.
4. 逐个检查: 可行性, 乘子符号, 互补. 被宣布为不主动的不等式, 在这个可行候选上必须 $g_i(x)<0$.
5. 留下每一个通过检查的点, 同一个点不要数两次. 它是不是极小, 还要另给理由 (凸性, 或二阶条件).

### B.9 例: 分配预算 (p.26–28)

两件任务各投入 $x_1,x_2\ge 0$, 任务 $i$ 剩下的损失是 $e^{-x_i}$, 总预算 $2$:

$$
\min_{x\in\mathbb{R}^2} e^{-x_1}+e^{-x_2}
\quad\text{s.t.}\quad
x_1+x_2\le 2,\quad x_1,x_2\ge 0.
$$

可行集是三角形. 三条不等式的梯度是

$$
\nabla g_1=(1,1)^T,\quad
\nabla g_2=(-1,0)^T,\quad
\nabla g_3=(0,-1)^T,
\qquad
g_1=x_1+x_2-2,\ g_2=-x_1,\ g_3=-x_2.
$$

任意两条都线性无关, 而三角形上最多两条同时主动, 所以每个可行点都满足 LICQ.

Lagrangian:

$$
L(x,\lambda)=e^{-x_1}+e^{-x_2}+\lambda_1(x_1+x_2-2)-\lambda_2 x_1-\lambda_3 x_2.
$$

平稳:

$$
-e^{-x_1}+\lambda_1-\lambda_2=0,
\qquad
-e^{-x_2}+\lambda_1-\lambda_3=0.
$$

还要 $x_1+x_2\le 2$, $x\ge 0$, $\lambda\ge 0$, 以及

$$
\lambda_1(x_1+x_2-2)=0,\quad \lambda_2 x_1=0,\quad \lambda_3 x_2=0.
$$

$2^3=8$ 个候选主动集. 按预算约束是否主动分成两组.

**预算不主动:** $x_1+x_2<2$, 互补强迫 $\lambda_1=0$. 平稳变成 $-e^{-x_1}=\lambda_2$, $-e^{-x_2}=\lambda_3$. 指数永远是正的, 所以这两式要求 $\lambda_2,\lambda_3<0$, 不可能 $\ge 0$. 四个含于 $\{2,3\}$ 的候选集都失败:

| 候选 $A(x)$ | 为什么失败 |
|---|---|
| $\emptyset$ | $\lambda_2=\lambda_3=0$ 要求 $e^{-x_1}=e^{-x_2}=0$ |
| $\{2\}$ | $x_1=0$, $\lambda_3=0$, 仍要 $e^{-x_2}=0$ |
| $\{3\}$ | 对称, 要 $e^{-x_1}=0$ |
| $\{2,3\}$ | $x=(0,0)^T$, $\lambda=(0,-1,-1)^T$, 乘子为负 |

**预算主动:** $x_1+x_2=2$. 不主动的乘子设为 $0$.

| 候选 $A(x)$ | $x^T$ | $\lambda^T$ | 检查 |
|---|---|---|---|
| $\{1\}$ | $(1,1)$ | $(e^{-1},0,0)$ | 四条 KKT 都过 |
| $\{1,2\}$ | $(0,2)$ | $(e^{-2},\,e^{-2}-1,\,0)$ | $\lambda_2<0$ |
| $\{1,3\}$ | $(2,0)$ | $(e^{-2},\,0,\,e^{-2}-1)$ | $\lambda_3<0$ |
| $\{1,2,3\}$ | 无解 | | $x_1=x_2=0$ 与 $x_1+x_2=2$ 矛盾 |

$\{1\}$ 这一行的算法: $\lambda_2=\lambda_3=0$, 平稳给出 $e^{-x_1}=e^{-x_2}=\lambda_1$, 加上 $x_1+x_2=2$ 得 $x_1=x_2=1$, $\lambda_1=e^{-1}>0$. 可行, 乘子非负, 互补成立.

八个情形走完, 唯一的 KKT 点是 $x^\star=(1,1)^T$, $\lambda^\star=(e^{-1},0,0)^T$. 目标 $e^{-x_1}+e^{-x_2}$ 凸, 不等式都是仿射, B.11 的充分性会说这个 KKT 点就是全局极小. 现在先把必要性的工具补上.

**新版的写法 (p.27–28).** 44 页新版把上面的推理压成两步: p.27 先用 $\lambda_1=0\Rightarrow\lambda_2=-e^{-x_1}<0$ 一句话排除"预算不主动"; p.28 只列"预算主动"的四行表 (就是上面第二张表), 并注明 $\{1,2,3\}$ 无解. 结论相同. 上面把 8 个集合逐个查完的版本更适合手算练习 (Tut07 就是这么做的).

### B.10 Farkas 引理, 以及 KKT 必要性的证明 (旧版 p.31; **旧版有、新版无**)

> **版本说明.** 44 页新版删去了这一节 (旧版 p.31). 新版 B.7 只陈述 LICQ 下的 KKT 必要性, 不证. 下面保留完整证明, 供 Tut/HW 与想弄清"为什么需要 LICQ"的读者用; 考试以新版陈述为准.

**引理 (满行秩下的 Farkas 引理).** $A\in\mathbb{R}^{r\times d}$, $B\in\mathbb{R}^{p\times d}$, $c\in\mathbb{R}^d$. 把 $A$ 和 $B$ 的行放在一起是线性无关的. 若每个满足 $As\le 0$, $Bs=0$ 的 $s$ 都有 $c^Ts\ge 0$, 则存在 $\lambda\in\mathbb{R}^r$, $\nu\in\mathbb{R}^p$ 使

$$
c+A^T\lambda+B^T\nu=0,
\qquad
\lambda\ge 0.
$$

**证明.** 记 $K=\{A^T\lambda+B^T\nu: \lambda\ge 0\}$. 要证 $-c\in K$.

$K$ 是闭的. 行满秩意味着 $(\lambda,\nu)\mapsto A^T\lambda+B^T\nu$ 是单射 (它的矩阵 $[A^T\ B^T]$ 列满秩). 若 $y_k=A^T\lambda_k+B^T\nu_k\to y$ 而 $\|(\lambda_k,\nu_k)\|\to\infty$, 令 $t_k=\|(\lambda_k,\nu_k)\|$, 则单位向量有极限 $(\hat\lambda,\hat\nu)\neq 0$, $\hat\lambda\ge 0$, 并且 $A^T\hat\lambda+B^T\hat\nu=0$. 单射强迫 $(\hat\lambda,\hat\nu)=0$, 矛盾. 所以乘子有界, 极限点给出 $y\in K$.

$K$ 是含 $0$ 的闭凸锥. 若 $-c\notin K$, 可以严格分离成: 存在 $s$ 使 $s^Ty\ge 0$ 对一切 $y\in K$, 且 $s^T(-c)<0$, 即 $c^Ts>0$. (锥保证分离超平面过原点: 若某个 $y_0\in K$ 使 $s^Ty_0<0$, 把 $y_0$ 放大就会破坏下界.) $y$ 里的 $\nu$ 自由, 所以 $Bs=0$; $y$ 里的 $\lambda\ge 0$ 任意, 所以 $As\ge 0$. 于是 $-s$ 满足 $A(-s)\le 0$, $B(-s)=0$, 但 $c^T(-s)<0$, 与引理假设矛盾. 故 $-c\in K$.

**KKT 必要性的证明** (B.7 的定理).

1. 严格可行的线性化方向先被一阶条件管住. 设 $s$ 满足 $\nabla g_i(x^\star)^Ts<0$ ($i\in A(x^\star)$) 且 $J_h(x^\star)s=0$. 正则水平集引理给出曲线 $\gamma$ 落在 $h=0$ 上, $\gamma(0)=x^\star$, $\gamma'(0)=s$. 主动不等式: $g_i(\gamma(t))=t\nabla g_i^Ts+o(t)$, $t>0$ 小时为负. 不主动的不等式在 $x^\star$ 已经 $<0$, 连续, 附近仍 $<0$. 所以 $t>0$ 小时 $\gamma(t)$ 可行. $f(\gamma(t))=f(x^\star)+t\nabla f^Ts+o(t)$, 局部极小强迫 $\nabla f(x^\star)^Ts\ge 0$.

2. 把严格不等号放宽到 $\le$. LICQ 给出一个方向 $d$, 使每条主动约束 $\nabla g_i^Td=-1$, 且 $J_h d=0$: 这是行满秩线性方程组, 有解. 若存在 $s$ 满足 $\nabla g_i^Ts\le 0$, $J_h s=0$, 但 $\nabla f^Ts<0$, 则 $s+\varepsilon d$ 在 $\varepsilon>0$ 很小时满足第 1 步的严格不等式, 并且 $\nabla f^T(s+\varepsilon d)<0$, 矛盾. 因此对一切 $As\le 0$, $Bs=0$ 有 $\nabla f^Ts\ge 0$. 这里 $A$ 的行是主动的 $\nabla g_i$, $B=J_h(x^\star)$.

3. LICQ 就是这个 $A,B$ 行放在一起无关. Farkas 给出主动乘子 $\lambda_i\ge 0$ 和 $\nu$, 使平稳条件成立. 不主动的 $\lambda_i$ 设为 $0$, 互补自动成立. $x^\star$ 本身可行.

### B.11 什么时候 KKT 保证全局极小 (p.29)

**定理.** $f,g_1,\ldots,g_m$ 可微且凸, 每个 $h_j$ 仿射. 若 $(x^\star,\lambda^\star,\nu^\star)$ 满足 KKT, 则 $x^\star$ 是全局极小.

这条充分性不需要 LICQ.

**证明.** 在本定理的凸性下, $L(\cdot,\lambda^\star,\nu^\star)$ 对 $x$ 凸: $f$ 凸, $\lambda_i^\star\ge 0$ 所以 $\lambda_i^\star g_i$ 凸, $\nu^{\star T}h$ 仿射. 平稳 $\nabla_x L(x^\star,\lambda^\star,\nu^\star)=0$ 说明 $x^\star$ 是这个无约束凸函数的全局极小点. 再看函数值: 互补和 $h(x^\star)=0$ 给出

$$
L(x^\star,\lambda^\star,\nu^\star)=f(x^\star).
$$

任意原可行的 $x$ 满足 $\lambda^{\star T}g(x)\le 0$ ($\lambda^\star\ge 0$, $g(x)\le 0$) 且 $h(x)=0$, 所以

$$
f(x)\ge f(x)+\lambda^{\star T}g(x)+\nu^{\star T}h(x)=L(x,\lambda^\star,\nu^\star)\ge L(x^\star,\lambda^\star,\nu^\star)=f(x^\star).
$$

因此: 若乘子 $(\lambda^\star,\nu^\star)$ 已知, $x^\star$ 就是无约束问题 $\min_x L(x,\lambda^\star,\nu^\star)$ 的解, 而且最优值等于 $f(x^\star)$. 下一节把这句话反过来用: 用一个关于乘子的优化问题去找最好的下界.

预算例子里 $f$ 凸 (Hessian 是正的对角阵), 三条约束都仿射, 唯一的 KKT 点 $(1,1)^T$ 就是全局极小.

---

## C. 对偶与 SVM (p.30–34)

### C.1 对偶函数 (p.30)

**定义.** 一般约束问题的 Lagrange 对偶函数 (Lagrangian dual function) 是

$$
q(\lambda,\nu):=\inf_{x\in\mathbb{R}^d} L(x,\lambda,\nu),
\qquad
\lambda\ge 0,\ \nu\in\mathbb{R}^p,
$$

取值可以是 $-\infty$. 课件把不等式乘子的维数写成 $r$, 就是这里的 $m$.

**预算问题的 $q$, 把课件的公式算出来.** 没有等式,

$$
L(x,\lambda)=e^{-x_1}+e^{-x_2}+(\lambda_1-\lambda_2)x_1+(\lambda_1-\lambda_3)x_2-2\lambda_1.
$$

记 $s_1:=\lambda_1-\lambda_2$, $s_2:=\lambda_1-\lambda_3$. 对每个坐标单独求 $\inf_x(e^{-x}+sx)$.

- $s>0$: 导数 $-e^{-x}+s=0$ 给出 $x=-\log s$, 二阶导 $e^{-x}>0$, 是极小. 函数值 $s+s(-\log s)=s-s\log s$.
- $s=0$: $e^{-x}>0$, $x\to+\infty$ 时下确界是 $0$. 约定 $0\log 0=0$, 则 $s-s\log s=0$, 和这个下确界一致.
- $s<0$: $x\to+\infty$ 时 $sx\to-\infty$, 下确界是 $-\infty$.

所以

$$
q(\lambda)=
\begin{cases}
\sum_{i=1}^2(s_i-s_i\log s_i)-2\lambda_1, & s_1,s_2\ge 0,\\
-\infty, & \text{否则},
\end{cases}
$$

其中 $0\log 0=0$.

### C.2 对偶问题与弱对偶 (p.31)

原问题 (primal) 的最优值是 $p^\star:=\inf_{x\in C}f(x)$. 对偶问题选最大的那个下界:

$$
d^\star:=\sup_{\lambda\ge 0,\,\nu} q(\lambda,\nu).
$$

沿用 KKT 的语言: 原可行是 $g(x)\le 0$, $h(x)=0$; 对偶可行是 $\lambda\ge 0$, $\nu$ 自由.

**定理 (弱对偶, weak duality).** 对每个原可行的 $x$, 以及任意 $\lambda\ge 0$, $\nu$,

$$
q(\lambda,\nu)\le d^\star\le p^\star\le f(x).
$$

不需要凸. $p^\star$ 和 $d^\star$ 都有限时, $p^\star-d^\star$ 叫对偶间隙 (duality gap).

**证明.** 原可行的 $x$ 满足 $h(x)=0$, $g(x)\le 0$. $\lambda\ge 0$ 时 $\lambda^Tg(x)\le 0$, 所以

$$
L(x,\lambda,\nu)=f(x)+\lambda^Tg(x)+\nu^Th(x)\le f(x).
$$

$q$ 是 $L$ 对 $x$ 的下确界, 故 $q(\lambda,\nu)\le L(x,\lambda,\nu)\le f(x)$. 对 $(\lambda,\nu)$ 取上确界得 $d^\star\le f(x)$. 再对原可行的 $x$ 取下确界得 $d^\star\le p^\star$. $q\le d^\star$ 是上确界的定义.

### C.3 对偶函数是凹的; Slater 条件 (p.32)

$C$ 是凸集时, $f:C\to\mathbb{R}$ 叫凹 (concave), 若 $-f$ 凸. (这里的 $C$ 是定义域, 不要和可行集混用.)

**定理.** 对偶函数 $q$ 是凹的.

**证明.** $(\lambda,\nu)\mapsto L(x,\lambda,\nu)$ 对每个固定的 $x$ 都是仿射的, 因而凹. 凹函数的逐点下确界仍凹: 对 $\theta\in[0,1]$,

$$
\begin{aligned}
q\bigl(\theta(\lambda,\nu)+(1-\theta)(\lambda',\nu')\bigr)
&=\inf_x\Bigl(\theta L(x,\lambda,\nu)+(1-\theta)L(x,\lambda',\nu')\Bigr)\\
&\ge \theta\inf_x L(x,\lambda,\nu)+(1-\theta)\inf_x L(x,\lambda',\nu')\\
&=\theta q(\lambda,\nu)+(1-\theta)q(\lambda',\nu').
\end{aligned}
$$

某一侧是 $-\infty$ 时, 扩展实数下这个不等号仍然是凹函数的定义.

因此对偶是在乘子空间 (凸集 $\mathbb{R}^m_+\times\mathbb{R}^p$) 上极大化一个凹函数, 等价于极小化一个凸函数, 是一个凸优化问题; 这比直接处理非凸可行集整齐. 凹本身还不保证最好的下界等于 $p^\star$, 也不保证 $q$ 有闭式. 强对偶 (strong duality) 指 $d^\star=p^\star$. 凸问题里, 严格可行给出一个够用的充分条件.

**定理 (Slater 条件).** $f,g_1,\ldots,g_m$ 凸, 每个 $h_j$ 仿射, 且 $p^\star\in\mathbb{R}$. 若存在 $\bar x$ 使 $g_i(\bar x)<0$ 对每个 $i$ 成立, 并且 $h(\bar x)=0$, 则 $d^\star=p^\star$, 而且对偶最优值被某个乘子取到.

Slater 条件是充分条件. 凸问题若缺少严格可行点, 强对偶可以失败, 对偶最优也可以达不到. 课件不给数值反例.

**证明里能直接算完的部分.** 作集合

$$
\mathcal{A}=\bigl\{(u,v,t): \exists\,x,\ g(x)\le u,\ h(x)=v,\ f(x)\le t\bigr\}.
$$

$f,g_i$ 凸, $h$ 仿射, 所以 $\mathcal{A}$ 凸. $t<p^\star$ 时 $(0,0,t)\notin\mathcal{A}$. 用凸集分离 (最优值取到时, 这是 $\mathcal{A}$ 在边界点 $(0,0,p^\star)$ 的支撑超平面; 没取到时, 对 $p^\star-\varepsilon$ 分离再令 $\varepsilon\downarrow 0$), 得到不全为零的 $(\lambda,\nu,\mu)$, 使每个 $(u,v,t)\in\mathcal{A}$ 满足

$$
\lambda^Tu+\nu^Tv+\mu t\ge \mu p^\star.
$$

$u$ 可以任意大, 所以 $\lambda\ge 0$; $t$ 可以任意大, 所以 $\mu\ge 0$. 每个 $x$ 都给出 $(g(x),h(x),f(x))\in\mathcal{A}$, 因此

$$
\inf_x\bigl(\mu f(x)+\lambda^Tg(x)+\nu^Th(x)\bigr)\ge\mu p^\star.
$$

若 $\mu>0$, 除以 $\mu$ 并记 $\lambda'=\lambda/\mu$, $\nu'=\nu/\mu$, 得到 $q(\lambda',\nu')\ge p^\star$. 弱对偶说 $q\le d^\star\le p^\star$, 所以 $q(\lambda',\nu')=d^\star=p^\star$, 对偶最优在 $(\lambda',\nu')$ 取到.

若 $\mu=0$, 严格可行点会把 $(\lambda,\nu)$ 压向 $0$, 与法向量非零矛盾. 等式 $h(x)=Bx-c$ 行满秩时, 这个矛盾可以直接写完: $\mu=0$ 推出对一切 $x$ 有 $\lambda^Tg(x)+\nu^Th(x)\ge 0$; Slater 点 $g(\bar x)<0$, $h(\bar x)=0$ 强迫 $\lambda=0$, 再强迫 $B^T\nu=0$, 行满秩得 $\nu=0$. 行不满秩时, 朴素分离可能贴着冗余等式的方向, 要用相对内点才能保证存在一条 $\mu>0$ 的分离超平面. 课件把 Slater 当作可直接引用的充分条件, 不要求默写相对内点. 使用时检查的是: 凸, 等式仿射, $p^\star$ 有限, 而且真有一个点把每条不等式都严格松开.

没有等式时 (例如下面的 SVM), $\mu>0$ 这一支已经闭合, 不需要相对内点.

### C.4 硬间隔 SVM 的对偶 (p.33)

可分数据上的硬间隔 SVM:

$$
\min_x \frac12\|x\|^2
\quad\text{subject to}\quad
y_ia_i^Tx\ge 1,\quad i=1,\ldots,n.
$$

$\lambda\ge 0$ 时

$$
L(x,\lambda)=\frac12\|x\|^2+\sum_{i=1}^n\lambda_i(1-y_ia_i^Tx).
$$

对 $x$ 这是严格凸二次. 梯度 $x-\sum_i\lambda_i y_i a_i=0$ 给出

$$
x(\lambda)=\sum_{i=1}^n\lambda_i y_i a_i.
$$

代回 $L$. 用 $x(\lambda)^Tx(\lambda)=\|x(\lambda)\|^2$ 消掉交叉项:

$$
q(\lambda)
=\sum_{i=1}^n\lambda_i-\frac12\Bigl\|\sum_{i=1}^n\lambda_i y_i a_i\Bigr\|^2.
$$

把内积收成矩阵 $Q\in\mathbb{R}^{n\times n}$, $Q_{ij}:=y_iy_ja_i^Ta_j$, $\mathbf{1}\in\mathbb{R}^n$ 是全 $1$ 向量. 则

$$
q(\lambda)=\mathbf{1}^T\lambda-\frac12\lambda^TQ\lambda.
$$

极大化 $q$ 等价于

$$
\min_{\lambda\ge 0}\varphi(\lambda),
\qquad
\varphi(\lambda):=\frac12\lambda^TQ\lambda-\mathbf{1}^T\lambda.
$$

$Q$ 半正定: $\lambda^TQ\lambda=\|\sum_i\lambda_i y_i a_i\|^2\ge 0$, 所以 $\varphi$ 凸. 对偶只有非负约束, 变量个数等于样本数 $n$, 不再是特征维数 $d$.

若 $\bar x$ 原可行, 则 $y_ia_i^T(2\bar x)\ge 2>1$, $g_i(2\bar x)<0$, $2\bar x$ 严格可行. 没有等式, Slater 给出

$$
\max_{\lambda\ge 0}q(\lambda)=p^\star,
$$

并且极大点 $\lambda^\star$ 存在. 原问题的解用 $x^\star=x(\lambda^\star)$ 收回.

### C.5 在 SVM 对偶上做 PGD (p.34)

$\nabla\varphi(\lambda)=Q\lambda-\mathbf{1}$. 可行集是非负象限, 投影是逐坐标截断

$$
P_{\mathbb{R}_+^n}(v)=[v]_+,
\qquad
([v]_+)_i:=\max\{v_i,0\}.
$$

从 $\lambda_0=0$ 做投影梯度:

$$
\lambda_{k+1}=\bigl[\lambda_k-\eta(Q\lambda_k-\mathbf{1})\bigr]_+.
$$

取 $\eta=1/L_Q$, 其中 $L_Q\ge\|Q\|$ (算子范数) 且 $L_Q>0$. A.16 的收敛定理用在 $\varphi$ 上. 每一步是一次矩阵向量乘法和逐坐标截断.

约束变简单, 不表示总计算量变小: 对偶有 $n$ 个变量, 稠密的 $Q$ 要存 $n^2$ 个数.

### C.6 对偶没有闭式的时候 (旧版 p.39; **旧版有、新版无**)

> **版本说明.** 44 页新版删去了这一节 (旧版 p.39), 直接从 p.34 的 SVM 对偶跳到 p.35 的惩罚/障碍总览. 下面保留原文, 用来解释"为什么下一节要换方法"; 它没有新的公式, 不考.

回到一般问题 $\min f(x)$, $g(x)\le 0$, $h(x)=0$. SVM 能写出 $q$, 是因为 $L$ 对 $x$ 的极小有显式解. 一般情形里, 光是算一个 $q(\lambda,\nu)=\inf_x L(x,\lambda,\nu)$ 就是一次无约束极小化.

下一节换一条路: 给目标加上惩罚违反约束的项, 或者加上把迭代挡在不等式内部的障碍项.

---

## D. 惩罚, 对数障碍, 增广 Lagrange (p.35–44)

### D.1 三种附加项 (p.35)

记 $[t]_+:=\max\{t,0\}$, $\rho,\tau>0$. 加到 $f(x)$ 上的项:

| 选择 | 等式 $h(x)=0$ | 不等式 $g(x)\le 0$ |
|---|---|---|
| 二次惩罚 | $\frac\rho2\sum_j h_j(x)^2$ | $\frac\rho2\sum_i [g_i(x)]_+^2$ |
| 绝对值 / 正部惩罚 | $\rho\sum_j |h_j(x)|$ | $\rho\sum_i [g_i(x)]_+$ |
| 对数障碍 | (不用) | $-\tau\sum_i\log(-g_i(x))$ |

惩罚对违反收费, 允许点不可行; 把 $\rho$ 加大, 可行性的权重就加大. 障碍 (barrier) 只在每条 $g_i(x)<0$ 的区域里有定义, $g_i(x)$ 升到 $0$ 时 $-\log(-g_i(x))\to+\infty$; 它的权重是往 $0$ 减小的. 下面把等式上的二次惩罚和增广 Lagrange 算清楚. 绝对值惩罚和障碍在这组 slides 里只出现在表里.

**符号 (新版的写法).** 44 页新版 p.35 把障碍权重也记成一个 $\rho$, 并注 "for the barrier, decrease $\rho$ toward zero". 同一个字母在两列里含义相反 (惩罚的 $\rho$ 增大, 障碍的 $\rho$ 减小), 读表时按列区分. 本讲义把障碍权重写成 $\tau$, 避免混淆.

### D.2 等式的二次惩罚 (p.36–37)

只看 $\min f(x)$, $h(x)=0$, 二次惩罚目标是

$$
Q_\rho(x):=f(x)+\frac\rho2\|h(x)\|^2,
\qquad\rho>0.
$$

可行点上这个附加项是 $0$, 别处为正. $\rho$ 越大, 违反约束越贵.

**算法 (二次惩罚法).** 输入 $\rho_0>0$, 放大因子 $\gamma>1$, 容差 $\varepsilon>0$.

1. 对 $k=0,1,2,\ldots$:
2. $x_{k+1}\in\arg\min_x Q_{\rho_k}(x)$
3. 若 $\|h(x_{k+1})\|\le\varepsilon$, 返回 $x_{k+1}$
4. $\rho_{k+1}\leftarrow\gamma\rho_k$

惩罚在两次无约束求解之间加大. 返回的点只是在容差 $\varepsilon$ 的意义下可行.

**定理.** $f,h$ 连续, $\min_{h(x)=0}f(x)$ 有全局极小点 $x^\star$. $\rho_k>0$, $\rho_k\to\infty$, 并且

$$
x_{k+1}\in\arg\min_x\Bigl(f(x)+\frac{\rho_k}{2}\|h(x)\|^2\Bigr),
$$

迭代有界: $\|x_k\|\le R$. 则 $\|h(x_k)\|\to 0$, $f(x_k)\to f(x^\star)$. 若这个极小点唯一, 还有 $x_k\to x^\star$.

**证明.** $x^\star$ 可行, 所以 $Q_{\rho_k}(x_{k+1})\le Q_{\rho_k}(x^\star)=f(x^\star)$, 即

$$
f(x_{k+1})+\frac{\rho_k}{2}\|h(x_{k+1})\|^2\le f(x^\star).
$$

于是 $f(x_{k+1})\le f(x^\star)$. $\{x_k\}$ 落在闭球里, $f$ 连续, 所以 $\{f(x_k)\}$ 有下界, $f(x^\star)-f(x_{k+1})$ 有上界. 上式就把 $\|h(x_{k+1})\|^2$ 压成 $O(1/\rho_k)\to 0$.

任意收敛子列的极限 $\bar x$ 满足 $h(\bar x)=0$, 且 $f(\bar x)\le f(x^\star)$. $\bar x$ 可行, $x^\star$ 又是可行集上的全局极小, 所以 $f(\bar x)=f(x^\star)$. 若整条序列的函数值不趋于 $f(x^\star)$, 有界性给出一条子列 $f(x_{k_j})\to L<f(x^\star)$, 再抽出收敛子列就得到可行极限且函数值等于 $L$, 矛盾. 故 $f(x_k)\to f(x^\star)$.

极小点唯一时, 每个极限点都是 $x^\star$. 有界序列若有两个不同的极限点, 就会矛盾, 所以 $x_k\to x^\star$.

有限的 $\rho$ 会不会把等式精确地钉住, 子问题好不好解, 看下一个例子.

### D.3 二次惩罚的例子与条件数 (p.38–39)

$$
\min_{x\in\mathbb{R}^2}\frac12\bigl((x_1-2)^2+x_2^2\bigr)
\quad\text{subject to}\quad
x_1=0.
$$

解是 $x^\star=(0,0)^T$. 惩罚子问题

$$
Q_\rho(x)=\frac12\bigl((x_1-2)^2+x_2^2\bigr)+\frac\rho2 x_1^2.
$$

梯度为零: $(x_1-2)+\rho x_1=0$, $x_2=0$, 所以

$$
x_\rho=\Bigl(\frac{2}{1+\rho},\ 0\Bigr)^T,
\qquad
|h(x_\rho)|=\frac{2}{1+\rho}>0.
$$

每个有限的 $\rho$ 都不可行; $\rho\to\infty$ 时 $x_\rho\to x^\star$.

同一例子的 Hessian 是 $\mathrm{diag}(1+\rho,\ 1)$, 条件数

$$
\kappa=\frac{\lambda_{\max}}{\lambda_{\min}}=1+\rho.
$$

可行性和条件数一起变:

| $\rho$ | 违反量 $\|h(x_\rho)\|$ | $\kappa$ |
|---:|---:|---:|
| $1$ | $1$ | $2$ |
| $9$ | $1/5$ | $10$ |
| $99$ | $1/50$ | $100$ |

罚得越重, 违反越小, 这个子问题越病态. 下面解释为什么不能靠一个固定的有限 $\rho$ 精确恢复可行, 以及怎样改目标才能让 $\rho$ 停住.

### D.4 有限惩罚为什么够不到可行点 (p.40)

设 $f,h_1,\ldots,h_p$ 连续可微. 二次惩罚的梯度是

$$
\nabla Q_\rho(x)=\nabla f(x)+\rho J_h(x)^Th(x).
$$

在可行点 $x^\star$ 上, $h(x^\star)=0$, 惩罚项的梯度是 $0$, 于是 $\nabla Q_\rho(x^\star)=\nabla f(x^\star)$. 只要 $\nabla f(x^\star)\neq 0$, $x^\star$ 就不是任何一个有限 $\rho$ 的 $Q_\rho$ 的驻点.

上一例里 $\nabla f(x)=(x_1-2,x_2)^T$, $\nabla f(0,0)=(-2,0)^T\neq 0$, 和 $x_\rho\neq x^\star$ 一致. 要让原问题的极小点在有限 $\rho$ 下就是惩罚目标的驻点, 需要把乘子放进目标, 这就是增广 Lagrangian.

### D.5 增广 Lagrangian (p.41)

KKT 对 $(x^\star,\nu^\star)$ 在可行点上把目标梯度和约束梯度配平:

$$
\nabla f(x^\star)+J_h(x^\star)^T\nu^\star=0.
$$

这正是普通 Lagrangian $L(x,\nu)=f(x)+\nu^Th(x)$ 的平稳条件.

**定义.** $\min f(x)$, $h(x)=0$, $h:\mathbb{R}^d\to\mathbb{R}^p$. 增广 Lagrangian 是

$$
L_\rho(x,\nu)=f(x)+\nu^Th(x)+\frac\rho2\|h(x)\|^2,
\qquad
\nu\in\mathbb{R}^p,\ \rho>0.
$$

可行点上 $h=0$, 所以 $L_\rho(x,\nu)=f(x)$, 附加项不改变可行点的目标值.

在 KKT 对上,

$$
\nabla_x L_\rho(x^\star,\nu^\star)
=\nabla f(x^\star)+J_h(x^\star)^T\nu^\star+\rho J_h(x^\star)^Th(x^\star)=0,
$$

因为前两项是 KKT 平稳, 最后一项里 $h(x^\star)=0$. 因此每个 KKT 点 $x^\star$, 配上它自己的乘子 $\nu^\star$, 对每一个有限的 $\rho>0$ 都是 $L_\rho(\cdot,\nu^\star)$ 的驻点.

### D.6 乘子怎么更新: ALM (p.42)

给定当前估计 $\nu_k$, 先解

$$
x_{k+1}\in\arg\min_x L_\rho(x,\nu_k).
$$

这次无约束极小的一阶条件是

$$
0=\nabla f(x_{k+1})+J_h(x_{k+1})^T\bigl(\nu_k+\rho h(x_{k+1})\bigr).
$$

括号里的量扮演的就是 KKT 乘子, 所以更新

$$
\nu_{k+1}=\nu_k+\rho h(x_{k+1}).
$$

更新后的一对 $(x_{k+1},\nu_{k+1})$ 满足平稳; 可行性还要继续追.

**算法 (ALM).** 输入 $\nu_0\in\mathbb{R}^p$, $\rho>0$, 可行性容差 $\varepsilon\ge 0$.

1. 对 $k=0,1,2,\ldots$:
2. $x_{k+1}\in\arg\min_x L_\rho(x,\nu_k)$
3. $\nu_{k+1}\leftarrow\nu_k+\rho h(x_{k+1})$
4. 若 $\|h(x_{k+1})\|\le\varepsilon$, 返回 $(x_{k+1},\nu_{k+1})$

乘子在更新, $\rho$ 保持不动.

**内层不精确时看什么 (新版 p.42 页末).** 内层用梯度法或牛顿法近似求解时, 平稳只是近似成立, 所以同时监控两个残差: 可行性 $\|h(x)\|$ 与平稳性

$$
\Bigl\|\nabla f(x)+J_h(x)^T\nu\Bigr\|.
$$

前者由外层的 $\nu$ 更新逐渐压下去, 后者由内层求解控制. 只看一个都可能在另一个还很差时误判收敛.

### D.7 这一步更新得到了什么 (旧版 p.48; 新版并入 D.6)

> **版本说明.** 44 页新版把这一节的内容并进 p.42: "更新后的一对 $(x_{k+1},\nu_{k+1})$ 满足平稳" 与 "内层近似时看两个残差" 都已经在 D.6 写了. 下面保留旧版的完整推导, 说明不动点到底满足什么.

内层是精确极小化时, $(x_{k+1},\nu_{k+1})$ 满足

$$
\nabla f(x_{k+1})+J_h(x_{k+1})^T\nu_{k+1}=0.
$$

不动点同时满足等式约束 KKT 的两条: 平稳, 以及 $h(x)=0$.

实际计算里内层是梯度法或牛顿法, 平稳只是近似成立. 所以同时看两个残差: 可行性 $\|h(x)\|$ 与平稳性 $\bigl\|\nabla f(x)+\sum_{j=1}^p\nu_j\nabla h_j(x)\bigr\|$ (展开式与 D.6 末尾的 $J_h^T\nu$ 是同一个量).

### D.8 凸目标, 仿射等式: $\rho$ 固定也能全局收敛 (p.43)

**定理.** $\min f(x)$, $h(x)=Bx-c=0$. $f$ 连续可微且凸, 存在 KKT 对 $(x^\star,\nu^\star)$, 每个 ALM 子问题都取到最小值. 取 $\varepsilon=0$, 内层精确极小, $\nu_0$ 任意, $\rho>0$ 固定. 则

$$
\|h(x_k)\|\to 0,
\qquad
f(x_k)\to f(x^\star).
$$

罚参数可以停住, 可行性仍然回来. 定理不要求 $\nu_k\to\nu^\star$ (乘子未必唯一). 若算法因 $\|h(x_{k+1})\|\le\varepsilon$ 停下 ($\varepsilon=0$ 时就是内层给出 $h=0$), 就把这一对 $(x,\nu)$ 固定为后续所有迭代的值, 上式仍对每个 $k$ 成立 (新版 p.43 的补充句).

**证明.** 精确内层给出 $\nabla f(x_{k+1})+B^T\nu_{k+1}=0$, 其中 $\nu_{k+1}=\nu_k+\rho h(x_{k+1})$, $h(x)=Bx-c$.

$f$ 凸, 所以对任意原可行的 $x$ ($Bx=c$),

$$
\begin{aligned}
f(x)
&\ge f(x_{k+1})+\nabla f(x_{k+1})^T(x-x_{k+1})\\
&=f(x_{k+1})-\nu_{k+1}^TB(x-x_{k+1})\\
&=f(x_{k+1})+\nu_{k+1}^Th(x_{k+1}).
\end{aligned}
$$

取 $x=x^\star$:

$$
f(x^\star)\ge f(x_{k+1})+\nu_{k+1}^Th(x_{k+1}). \tag{1}
$$

对真正的 KKT 对再用一次凸性: $\nabla f(x^\star)=-B^T\nu^\star$, $h(x^\star)=0$,

$$
f(x_{k+1})\ge f(x^\star)+\nabla f(x^\star)^T(x_{k+1}-x^\star)
=f(x^\star)-\nu^{\star T}h(x_{k+1}),
$$

即

$$
f(x^\star)\le f(x_{k+1})+\nu^{\star T}h(x_{k+1}). \tag{2}
$$

(1) 和 (2) 夹出 $(\nu_{k+1}-\nu^\star)^Th(x_{k+1})\le 0$. 展开距离:

$$
\|\nu_{k+1}-\nu^\star\|^2
=\|\nu_k-\nu^\star\|^2+2\rho(\nu_k-\nu^\star)^Th(x_{k+1})+\rho^2\|h(x_{k+1})\|^2.
$$

$\nu_k=\nu_{k+1}-\rho h(x_{k+1})$, 所以

$$
(\nu_k-\nu^\star)^Th(x_{k+1})
=(\nu_{k+1}-\nu^\star)^Th(x_{k+1})-\rho\|h\|^2
\le-\rho\|h(x_{k+1})\|^2.
$$

代回去:

$$
\|\nu_{k+1}-\nu^\star\|^2
\le\|\nu_k-\nu^\star\|^2-\rho^2\|h(x_{k+1})\|^2.
$$

$\|\nu_k-\nu^\star\|$ 不增, 因而 $\{\nu_k\}$ 有界, 并且 $\sum_k\|h(x_{k+1})\|^2<\infty$, 故 $h(x_k)\to 0$.

再把 (1)(2) 写成对 $f(x_{k+1})$ 的夹逼:

$$
f(x^\star)-\nu^{\star T}h(x_{k+1})
\le f(x_{k+1})
\le f(x^\star)-\nu_{k+1}^Th(x_{k+1}).
$$

$h\to 0$ 且 $\nu_k$ 有界, 两边都趋于 $f(x^\star)$, 所以 $f(x_{k+1})\to f(x^\star)$.

### D.9 局部收敛: 非线性等式, 非凸目标 (旧版 p.50; **旧版有、新版无**)

> **版本说明.** 44 页新版删去了这条局部收敛定理 (旧版 p.50), p.43 只保留凸目标 + 仿射等式的全局收敛 (D.8), p.44 直接进三步数值. 下面保留陈述与使用条件, 供理解 ALM 在非凸情形为什么还能用; 新版不考.

**定理.** $\min f(x)$, $h(x)=0$. $(x^\star,\nu^\star)$ 是 KKT 对, 满足 LICQ 和二阶充分条件, $f,h$ 在 $x^\star$ 附近二阶连续可微. 则对一切足够大的固定 $\rho>0$, 以及一切离 $\nu^\star$ 足够近的 $\nu_0$, 以 $\varepsilon=0$ 跑 ALM, 内层精确并选取靠近 $x^\star$ 的局部极小点, 就有

$$
x_k\to x^\star,
\qquad
\nu_k\to\nu^\star.
$$

这条覆盖非线性等式和非凸目标. 大的 $\rho$ 让增广项在法向上把局部极小钉住; LICQ 加二阶充分条件使 $(x^\star,\nu^\star)$ 成为这个局部问题的吸引点. 课件不展开压缩估计, 使用时记住假设: $\rho$ 要够大, $\nu_0$ 要够近, 内层要选到 $x^\star$ 附近的那个局部极小.

**证明思路 (课件未给, 旧版也未给).** 把 ALM 看成对 KKT 系统的一次近似牛顿迭代.

1. 在 $(x^\star,\nu^\star)$ 处线性化 KKT 系统 $\nabla f(x)+J_h(x)^T\nu=0$, $h(x)=0$; LICQ 保证约束雅可比行满秩, 二阶充分条件保证加增广项后的 KKT 矩阵非奇异.
2. 增广项 $\frac\rho2\lVert h\rVert^2$ 的 Hessian 在法向贡献 $\rho J_h^TJ_h$, 所以 $\rho$ 越大, 法向曲率越强, 内层局部极小越贴近 $h=0$ 的曲面.
3. 于是 $\lVert x_k-x^\star\rVert$ 与 $\lVert\nu_k-\nu^\star\rVert$ 每步乘一个小于 $1$ 的因子; $\nu_0$ 足够近保证迭代留在吸引域里.

课件只给陈述, 不要求推导.

### D.10 三步数值: 固定 $\rho=1$ (p.44)

回到 D.3 的问题, $h(x)=x_1$, 取 $\rho=1$, $\nu_0=0$.

$$
L_\rho(x,\nu)
=\frac12\bigl((x_1-2)^2+x_2^2\bigr)+\nu x_1+\frac\rho2 x_1^2.
$$

对 $x_1$ 求导: $(x_1-2)+\nu+\rho x_1=0$, 故 $x_1=(2-\nu)/(1+\rho)$. $\rho=1$ 时

$$
x_{k+1}=\Bigl(\frac{2-\nu_k}{2},\ 0\Bigr)^T,
\qquad
\nu_{k+1}=\nu_k+h(x_{k+1})=\nu_k+\frac{2-\nu_k}{2}=\frac{\nu_k+2}{2}.
$$

前三步:

| $k$ | $x_{k+1}$ | $\nu_{k+1}$ | 违反量 $\|h(x_{k+1})\|$ |
|---:|---|---:|---:|
| $0$ | $(1,0)^T$ | $1$ | $1$ |
| $1$ | $(1/2,0)^T$ | $3/2$ | $1/2$ |
| $2$ | $(1/4,0)^T$ | $7/4$ | $1/4$ |

违反量每次减半. 不动点满足 $\nu=(\nu+2)/2$, 即 $\nu=2$, 对应 $x=(0,0)^T$. 由 $\nu_{k+1}=(\nu_k+2)/2$ 得 $2-\nu_{k+1}=(2-\nu_k)/2$, 而违反量等于 $(2-\nu_k)/2$, 所以它确实每步减半, 并且 $\nu_k\to 2$, $x_k\to(0,0)^T$. 罚参数停在 $\rho=1$, 可行性仍然改进. 对照 D.3: 同一个 $\rho=1$ 的纯二次惩罚停在 $x=(1,0)^T$, 违反量是 $1$, 不会再动.

---

## 收束: 条件怎么用, 方法怎么选 (旧版 p.52–53; **旧版有、新版无**)

> **版本说明.** 44 页新版到 p.44 的三步数值就结束, 没有 summary 页. 下面的收束来自旧版 p.52–53, 保留作复习清单; 其中的第 4 条曲率判别在新版已删 (见 B.5).

最优性条件和弱对偶 / 强对偶, 按使用顺序是五句话.

1. 从可行集的几何出发. 局部极小不必 $\nabla f=0$. 先查可行方向; 等式是弯曲的时, 改查曲面上的曲线和切速度.
2. 再用约束函数把一阶条件写出来. LICQ 下, 每个局部极小都有 KKT 乘子. 只有等式时, KKT 退回 Lagrange 乘子规则.
3. 必要和充分分开. $f$ 和 $g_i$ 凸, $h_j$ 仿射时, KKT 本身就保证全局极小, 不必再假设 LICQ.
4. 曲率只在切空间上测 (旧版 p.22, 新版已删). 正则等式约束下, 局部极小使 $s^THs\ge 0$ 对一切切向量成立; 在 KKT 对上, 若每个非零切向量都有 $s^THs>0$, 则它是局部极小. 新版只要求会用凸性 (第 3 条) 或紧性 + 比较函数值来定全局极小.
5. 乘子可以拿来优化. $\lambda\ge 0$ 时, $q(\lambda,\nu)=\inf_x L$ 是原问题的下界, 对偶问题找最好的下界. 凸问题加上 Slater 点, 得到强对偶, 而且对偶最优取到.

方法按约束的形状选:

| 方法 | 约束怎么处理 |
|---|---|
| PGD | 每步梯度之后投影到闭凸集. 投影便宜时用, 停机看 $\|G_\alpha(x)\|$. |
| 二次惩罚 | 等式问题里加大 $\rho$ 来压违反量. 有限 $\rho$ 可能不可行, $\rho$ 大了子问题会病态. |
| ALM | 等式问题里 $\rho$ 固定, 更新乘子. 同时看可行性残差和平稳残差. |

主动集枚举得过来时, 直接解 KKT, 像预算例子那样把每个候选集检查完. 重新表述也可能把计算变简单: SVM 对偶只剩非负约束, 投影就是逐坐标截断. 在定理写出的假设下, ALM 对"凸目标 + 仿射等式"有全局收敛, 对非线性等式有局部收敛.

---

## 和后面 Tut / 作业的对应

- Tut05: 可行方向, 非扩张, 变分不等式, 投影. 对齐 **A**.
- Tut06: PGD, 单纯形上的二次, 圆上的 Lagrange. 对齐 **A–B**.
- Tut07: KKT 主动集, 对偶函数, 对偶间隙. 对齐 **B–C**.
- Tut08: Slater, ALM, 精确惩罚. 对齐 **C–D**.
- Assignment 3: 投影, 盒约束 KKT, Lagrange, PGD. 对齐 **A–B**.
- Assignment 4: 对偶, SVM, 惩罚与障碍, ALM. 对齐 **C–D**.
- Tut09 (绝对值损失 / 邻近极小点 / 步长): 属于 Lec04, 见 `Lec/Lec04 nonsmooth slides 讲义.md`.
- Tut10 (邻近点 / ISTA / 线性收敛): 属于 Lec04, 同上.


