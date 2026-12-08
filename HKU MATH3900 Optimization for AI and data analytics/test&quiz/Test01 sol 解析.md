# Test 1 — 官方解答解析

- **来源**: `test&quiz/Test01 sol.pdf` (4 页; 官方 sol)
- **课程**: MATH3900, Prof. Lexiao Lai, 2026–27 S1
- **考试**: Midterm Test 1; 50 pts; 50 min; 闭卷 + 1×A4 cheat sheet; 可计算器
- **说明**: 中文为点评/易错; 官方英文结论已压缩整理. 页 1 给出 Armijo 回溯下降法伪代码供后文引用.

---

## Q1. True or False (16 pts)

### (a) [4] 连续 + 某子水平集非空紧 ⇒ 全局极小

**判定**: True.

**要点**: Weierstrass: 连续函数在非空紧集 $S=\{x:f(x)\le a\}$ 上取到最小值 $x^\star\in S$. 对 $x\notin S$ 有 $f(x)>a\ge f(x^\star)$, 故 $x^\star$ 全局极小.

**易错**: 只说「紧集上连续取极值」却不说明子水平集外更大, 扣分点常在「全局」一步.

### (b) [4] $\nabla^2 f(x)\preceq I$ $\forall x$ ⇒ $\nabla f$ 是 1-Lipschitz

**判定**: False.

**反例**: $d=1$, $f(t)=-t^2$. 则 $f''(t)=-2\le 1$, 但 $|f'(u)-f'(v)|=2|u-v|>|u-v|$.

**易错**: 把「Hessian 上界」当成「$L$-smooth 的充分条件」时, 需要的是 $\nabla^2 f\preceq LI$ **且常隐含**对负方向也有控制; 仅 $\preceq I$ 不排除负曲率过大. $L$-smooth 标准充分条件是 $-LI\preceq\nabla^2 f\preceq LI$ (或等价 $\|\nabla^2 f\|\le L$).

### (c) [4] 可微凸 + $\nabla f(x)^Tp\ge 0$ ⇒ 沿射线 $f(x+tp)\ge f(x)$ ($t\ge 0$)

**判定**: True.

**要点**: 一阶凸性: $f(x+tp)\ge f(x)+t\nabla f(x)^Tp\ge f(x)$.

### (d) [4] Armijo 对 $c_A$ 成立 ⇒ 对一切更大的 $\tilde c_A\in(c_A,1)$ 也成立

**判定**: False.

**反例**: $f(t)=t^2/2$, $x=1$, $p=-1$, $\alpha=1$. 则 $\nabla f(x)^Tp=-1$, Armijo 要求 $f(x+\alpha p)\le f(x)+c_A\alpha\nabla f^Tp$, 即 $0\le 1/2-c_A$. 对 $c_A=1/4$ 成立, 对 $\tilde c_A=3/4$ 不成立.

**直觉**: $c_A$ 越大, 要求的充分下降越强, 同一试步更难通过.

---

## Q2. 最优性与线搜索 (19 pts)

$$
f(x_1,x_2)=\frac{4x_1^2}{1+x_1^2}+(x_1-x_2)^2.
$$

### (a) [8] $\nabla f$, $\nabla^2 f$; 驻点与二阶分类

$$
\nabla f(x)=\begin{pmatrix}\dfrac{8x_1}{(1+x_1^2)^2}+2(x_1-x_2)\\ 2(x_2-x_1)\end{pmatrix},
\quad
\nabla^2 f(x)=\begin{pmatrix}\dfrac{8(1-3x_1^2)}{(1+x_1^2)^3}+2 & -2\\ -2 & 2\end{pmatrix}.
$$

由第二分量得 $x_2=x_1$; 代入第一分量得 $x_1=0$. 唯一驻点 $x^\star=(0,0)^T$.

在 $x^\star$: 顺序主子式 $10$ 与 $16$, Hessian PD ⇒ 严格局部极小.

### (b) [2] 唯一全局极小与最优值

两项均非负, 同时为 0 仅当 $x_1=x_2=0$. 故全局最小值为 $0$, 唯一在 $x^\star$.

### (c) [4] 在 $z=(1,1)^T$: Hessian, Newton 方向; 凸性? 下降方向?

$\nabla f(z)=(2,0)^T$, $\nabla^2 f(z)=\begin{pmatrix}0 & -2\\ -2 & 2\end{pmatrix}$, $\det=-4<0$ ⇒ 不定 ⇒ $f$ 在 $\mathbb{R}^2$ **非凸**.

Newton: $\nabla^2 f(z)\,p_N=-\nabla f(z)$ 得 $p_N=(1,1)^T$. 因 $\nabla f(z)^Tp_N=2>0$, **不是**下降方向.

### (d) [5] 从 $z$ 做一步 GD + Armijo ($\bar\alpha=1$, $\eta=1/2$, $c_A=1/4$)

$f(z)=2$, $p=-\nabla f(z)=(-2,0)^T$, $\nabla f^Tp=-4$. Armijo 上界: $2-\alpha$.

| $\alpha$ | $z+\alpha p$ | $f$ | 上界 | 决策 |
|---:|---|---:|---:|---|
| $1$ | $(-1,1)$ | $6$ | $1$ | 拒 |
| $1/2$ | $(0,1)$ | $1$ | $3/2$ | 受 |

接受步长 $\alpha=1/2$, 下一迭代 $(0,1)^T$.

---

## Q3. 梯度不等式下的收敛 (15 pts)

$f$ 有下界, $\nabla f$ 为 $L$-Lipschitz, $f^\star=\inf f$. GD 步长 $1/L$: $x_{k+1}=x_k-\nabla f(x_k)/L$.

假设在初始子水平集 $S=\{x:f(x)\le f(x_0)\}$ 上 $\|\nabla f(x)\|\ge c\bigl(f(x)-f^\star\bigr)^{3/4}$. 记 $e_k=f(x_k)-f^\star$, $\gamma=c^2/(2L)$.

### (a) [6] 迭代留在 $S$; $0\le e_{k+1}\le e_k-\gamma e_k^{3/2}$

下降引理: $f(x_{k+1})\le f(x_k)-\|\nabla f(x_k)\|^2/(2L)\le f(x_k)$ ⇒ $x_k\in S$. 间隙非负. 代入梯度不等式得
$$
0\le e_{k+1}\le e_k-\frac{1}{2L}\|\nabla f(x_k)\|^2\le e_k-\gamma e_k^{3/2}.
$$

### (b) [6] $e_{j+1}>0$ ⇒ $e_{j+1}^{-1/2}-e_j^{-1/2}\ge\gamma/2$

由 (a) 有 $e_j\ge e_{j+1}>0$. $h(t)=t^{-1/2}$ 在 $(0,\infty)$ 凸 ($h''>0$). 一阶凸性:
$$
h(e_{j+1})\ge h(e_j)+h'(e_j)(e_{j+1}-e_j)
$$
整理并结合 (a) 的下降量 $\ge\gamma e_j^{3/2}$ 得
$$
e_{j+1}^{-1/2}-e_j^{-1/2}\ge\frac{e_j-e_{j+1}}{2e_j^{3/2}}\ge\frac{\gamma}{2}.
$$

### (c) [3] $e_k\le e_0\big/(1+\frac{\gamma}{2}\sqrt{e_0}\,k\big)^2$

$k=0$ 或 $e_k=0$ 显然. 否则对 $0\le j<k$ 求和 (b):
$$
e_k^{-1/2}-e_0^{-1/2}\ge\frac{\gamma k}{2},
$$
两边取倒数再平方即得.

**率直觉**: 比标准 $O(1/k)$ 的光滑非凸/凸间隙界更强的一类「梯度不等式 ⇒ 多项式衰减」模板; 指数由不等式中的 $3/4$ 决定.

---

## 与课内材料对照

- Q1–Q2: `Lec01` / `Lec02` UC (Weierstrass, $L$-smooth, 凸一阶, Armijo, Newton, SOC)
- Q3: UC 下降引理 + 自定义梯度不等式推导收敛率 (Test1 scope 内技巧题)
- 备考笔记: `exam-review/Review01 Lec01-02 快速复习.md`
