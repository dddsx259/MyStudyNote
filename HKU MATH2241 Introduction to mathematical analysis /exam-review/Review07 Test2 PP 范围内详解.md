# Review07 — Test2 往年 PP 范围内详解

- **范围 (对齐 Review Session 2 / Study Guide 2025 / 今年 Sample)**:
  - **Ch3**: 聚点 / 极限 ($\varepsilon$-$\delta$ + 序列准则) / 连续 / EVT / IVT / 二分法 / 一致连续 / Lipschitz
  - **Ch4**: 导数定义与运算法则 / 可微$\Rightarrow$连续 / 内点极值 $\Rightarrow f'=0$ / Rolle / MVT / 单调 / **Darboux**
  - **不含**: Taylor; **不含** Ch2 级数 (比较判别 / 条件收敛等一律跳过)
- **今年 Sample**: 见 `test&quiz/Test02 2026 sample` (题目理解 + 解答); 本文 **不重复** Sample 全文, 仅作题型对照
- **材料**: `test&quiz/Test02 PP …` (命名约定见 `Test02 材料说明.md`)
- **用法**: 先看文首「可做一览」, 再按卷做范围内题; 每题含 **题意 / 题解 / 解析与易错 / 考点**

---

## 0. 可做一览 (做 / 跳过)

| 卷 | 做 | 跳过 (出范围) |
|---|---|---|
| **今年 Sample `Test02 2026 sample`** | Q1–Q5 **全做** (对照用) | — |
| **`Test02 PP 2025`** | Q1–Q4 **全做** | — |
| **`Test02 PP 2023-04-17`** | Q1, Q2, Q3, Q4; Q6 (极限改写, 可用) | **Q5** 级数极限比较 |
| **`Test02 PP 2022-11-25`** | Q1, Q2, Q3, Q6; Q7(ii); Q7(i) 可用指数衰减论证 | **Q4, Q5** 级数 |
| **`Test02 PP 2020-11-13`** | Q2, Q3, Q4; Q5(c) | **Q1**; **Q5(a)(b)** 级数 |
| **`Test02 PP sample`** (旧 Sample) | Q1; Q4; Q5(b)(c) | **Q2, Q3**; **Q5(a)** 级数 |
| **`Test02 PP 1718 second sol`** (仅有 sol) | Q2; Q3; Q4(b)(c)(d) | **Q1**; **Q4(a)** 级数 |
| **`Test02 PP 1819 first sol`** (仅有 sol) | Q1; Q2; Q4(b)(c)(d) | **Q3**; **Q4(a)** 级数 |
| **`Test02 PP study guide 2025`** | 大纲对照, 非题 | — |
| **`Test02 PP report`** | 分数报告, 不做 | — |

**与今年 Sample 的题型对应 (备考优先级)**:

| Sample 题型 | 同类 PP 题 |
|---|---|
| Q1(a) 序列刻画极限 | PP sample Q1; 2025 Q1; 1819 Q1(a) |
| Q1(b) UC / Lip / 有界 | 2022 Q6; 2023 Q2/Q4; 2020 Q3 |
| Q1(c) $x^\alpha\sin(1/x)$ 可微 | 1718 Q3(b); 1819 Q2(c) |
| Q2 二分 / IVT | 2025 Q3 (收缩到 0); 2023 Q1 不动点 |
| Q3 默写 EVT | 2025 Q2(a) 默写 MVT; 1819 Q1(b) 有界定理 |
| Q4 两端导数同号 $\Rightarrow$ 两临界点 | 2022 Q3(iv); 2025 Q2(b) / Q4(b) Darboux |
| Q5 半线极限 $\Rightarrow$ UC | **2023 Q2** (几乎同题) |

---

## 1. `Test02 PP 2025` (全卷可做)

### 1.1 Q1 — 陈述极限定义 `[Ch3]`

**题意**: $f:A\to\mathbb{R}$, $c$ 为 $A$ 的聚点. 写出 $\lim_{x\to c}f(x)=L$ 的定义.

**题解**:
对任意 $\varepsilon>0$, 存在 $\delta>0$, 使得凡 $x\in A$ 且 $0<|x-c|<\delta$, 都有 $|f(x)-L|<\varepsilon$.

**解析**: 必须写 $0<|x-c|$ (去心) 与 $x\in A$. 不要写成序列版却声称是 $\varepsilon$-$\delta$ 定义.

**考点**: Ch3 Def 极限; 聚点设定.

---

### 1.2 Q2 — MVT 陈述 + $f'=0\Rightarrow$ 常数 `[Ch4]`

**(a) 题意**: 陈述中值定理.

**题解 (陈述)**:
设 $f:[a,b]\to\mathbb{R}$ 在 $[a,b]$ 连续, 在 $(a,b)$ 可微. 则存在 $\xi\in(a,b)$ 使
$$
f'(\xi)=\frac{f(b)-f(a)}{b-a}.
$$

**(b) 题意**: $f:[0,1]\to\mathbb{R}$ 可微且 $f'(x)=0$ 对一切 $x\in[0,1]$. 用 MVT 证 $f$ 为常数.

**题解**:
任取 $x,y\in[0,1]$, $x<y$. 对 $f$ 在 $[x,y]$ 用 MVT: 存在 $\xi\in(x,y)$ 使 $f(y)-f(x)=f'(\xi)(y-x)=0$. 故 $f(y)=f(x)$. $x,y$ 任意, $f$ 常数.

**解析**: (a) 漏写连续/可微假设会扣分. (b) 不要只对 $[0,1]$ 用一次 MVT (那只说明 $f(1)=f(0)$); 要对任意子区间.

**考点**: MVT; 导数恒零 $\Leftrightarrow$ 常数 (在区间上).

---

### 1.3 Q3 — 半绝对值收缩 $\Rightarrow$ 零点 `[Ch3]`

**题意**: $I=[a,b]$, $f:I\to\mathbb{R}$ 连续, 且对每个 $x\in I$ 存在 $y\in I$ 使 $|f(y)|\le\tfrac12|f(x)|$. 证存在 $c\in I$ 使 $f(c)=0$.

**题解**:
由 EVT, $|f|$ 在 $I$ 上达到最小值, 设在 $c$ 达到: $|f(c)|=\min_{x\in I}|f(x)|$.
由假设, 存在 $y\in I$ 使 $|f(y)|\le\tfrac12|f(c)|$. 但 $|f(c)|$ 已是最小, 故 $|f(c)|\le|f(y)|\le\tfrac12|f(c)|$, 从而 $\tfrac12|f(c)|\ge|f(c)|$, 得 $|f(c)|=0$, 即 $f(c)=0$.

**解析**: 关键是「最小值 + 严格收缩」. 不要一上来构造序列迭代 (也能做但更长: $x_{n+1}$ 满足 $|f(x_{n+1})|\le\tfrac12|f(x_n)|$, 再取收敛子列).

**考点**: EVT; 连续在紧集达最小.

---

### 1.4 Q4 — Dirichlet 型 $g$ 的连续点; 能否为导数 `[Ch3]` `[Ch4]`

$$
g(x)=\begin{cases}1,&x\in\mathbb{Q},\\0,&x\notin\mathbb{Q},\end{cases}\qquad x\in[0,1].
$$

**(a)** 求全部连续点.

**题解**:
**无连续点.** 任取 $c\in[0,1]$. 取有理序列 $x_n\to c$, $x_n\neq c$, 则 $g(x_n)=1\to 1$; 取无理序列 $y_n\to c$, 则 $g(y_n)=0\to 0$. 两极限不同, 由序列准则 $g$ 在 $c$ 不连续.

**(b)** 是否存在可微 $f:[0,1]\to\mathbb{R}$ 使 $f'=g$?

**题解**:
**不存在.** 若 $f'=g$, 则 $f'$ 在 $[0,1]$ 上取值只有 $0,1$. 取 $a,b\in[0,1]$ 使 $f'(a)=0$, $f'(b)=1$ (因有理无理都稠密, $f'$ 必取到两值). 由 **Darboux 定理**, $f'$ 在 $a,b$ 之间取遍 $[0,1]$ 中一切中间值, 例如 $\tfrac12$. 但 $g$ 从不取值 $\tfrac12$, 矛盾.

**解析**: (a) 是标准 Dirichlet. (b) 是 Darboux 的典型应用: **有跳跃的函数不能是导数**. 与 Review worksheet P3 同型.

**考点**: 序列准则否证连续; Darboux.

---

## 2. `Test02 PP 2023-04-17`

### 2.1 Q1 — 闭区间自映射有不动点 `[Ch3]` **做**

**题意**: $f:[a,b]\to\mathbb{R}$ 连续且 $f([a,b])\subseteq[a,b]$. 证存在 $x_0$ 使 $f(x_0)=x_0$.

**题解**:
若 $f(a)=a$ 或 $f(b)=b$ 则已证. 否则由值域落在 $[a,b]$ 得 $f(a)>a$, $f(b)<b$ (因 $f(a)\ge a$ 且 $\neq a$ 等).
令 $g(x)=f(x)-x$. 则 $g(a)>0$, $g(b)<0$, $g$ 连续. IVT 得 $x_0\in(a,b)$ 使 $g(x_0)=0$, 即 $f(x_0)=x_0$.

**考点**: IVT; 与 1718 Q4(d) / 1819 Q4(c) 同类.

---

### 2.2 Q2 — $[a,\infty)$ 连续 + $\lim_{x\to\infty}f$ 存在 $\Rightarrow$ UC `[Ch3]` **做**

**题意**: 与今年 Sample Q5 同型 (定义域写成 $[a,\infty)$).

**题解** (与 Sample / Tut08 Q2 同构):
设 $\lim_{x\to\infty}f(x)=L$. 对 $\varepsilon>0$, 取 $M>a$ 使 $x\ge M$ 时 $|f(x)-L|<\varepsilon/2$, 从而 $x,y\ge M$ 时 $|f(x)-f(y)|<\varepsilon$.
$f$ 在紧区间 $[a,M+1]$ 上连续 $\Rightarrow$ 一致连续, 得 $\delta_0$. 取 $\delta=\min\{\delta_0,1\}$.
若 $|x-y|<\delta$: (i) 若 $x,y\ge M$, 已得; (ii) 若至少一端 $<M$, 则两者都落入 $[a,M+1]$, 用紧区间 UC.

**考点**: Thm 6.8 (紧区间连续$\Rightarrow$UC) + 尾部用极限控制. **今年 Sample 必练题**.

---

### 2.3 Q3 — 连续单射的反函数连续 `[Ch3]` **做**

**题意**: $f:[a,b]\to\mathbb{R}$ 连续且一一. 设 $m=\min f$, $M=\max f$. 证 $f^{-1}:[m,M]\to[a,b]$ 连续.

**题解** (序列反证):
由 EVT+IVT, $f([a,b])=[m,M]$ (连续像是区间, 且达到端点), 故 $f^{-1}$ 有定义.
固定 $y'\in[m,M]$, $x'=f^{-1}(y')$. 设 $y_n\to y'$, $y_n\in[m,M]$, 令 $x_n=f^{-1}(y_n)$. 若 $x_n\not\to x'$, 则存在 $\varepsilon>0$ 与子列满足 $|x_{n_k}-x'|\ge\varepsilon$. 该子列有界, 再取收敛子列 $\hat x_j\to c\in[a,b]$, 且 $c\neq x'$. 由 $f$ 连续, $f(\hat x_j)\to f(c)$. 但 $f(\hat x_j)$ 是 $\{y_n\}$ 的子列, 故 $f(c)=y'=f(x')$, 与单射矛盾. 故 $x_n\to x'$, 即 $f^{-1}$ 在 $y'$ 连续.

**解析**: 关键靠「有界$\Rightarrow$子列 + 单射」. 不要默认 $f$ 严格单调再写 $\varepsilon$-$\delta$ (单调也成立, 但需先证单调).

**考点**: 序列准则; BW; 连续单射.

---

### 2.4 Q4 — $f'$ 有界 $\Rightarrow$ UC `[Ch4]` `[Ch3]` **做**

**题意**: $f'$ 在区间 $I$ 上存在且有界. 证 $f$ 在 $I$ 上一致连续.

**题解**:
设 $|f'|\le K$. 对 $x_1,x_2\in I$, $x_1\neq x_2$, MVT 得 $|f(x_1)-f(x_2)|=|f'(\xi)||x_1-x_2|\le K|x_1-x_2|$.
故 $f$ 为 Lipschitz ($K$), 从而一致连续 (取 $\delta=\varepsilon/K$; $K=0$ 则 $f$ 常数).

**考点**: MVT $\Rightarrow$ Lip; Lip $\Rightarrow$ UC. 对齐 Review P9 / Thm 6.16.

---

### 2.5 Q5 — 级数极限比较 **跳过** `[Ch2]`

### 2.6 Q6 — $\lim_{x\to 0^+}(\sin x)^x$ `[Ch3]` **可做**

**题解**:
对 $0<x<\pi$, $(\sin x)^x=\exp\bigl(x\ln\sin x\bigr)$. 只需证 $x\ln\sin x\to 0$.
因 $\sin x\sim x\to 0^+$, $\ln\sin x\to-\infty$, 写成
$$
x\ln\sin x=\frac{\ln\sin x}{1/x}.
$$
分子 $\to-\infty$, 分母 $\to+\infty$. 用洛必达 (或等价: $\ln\sin x=\ln x+\ln\frac{\sin x}{x}$, 而 $x\ln x\to 0$, $x\ln(\sin x/x)\to 0\cdot 0=0$):
$$
\lim_{x\to 0^+}x\ln\sin x=0.
$$
故原极限为 $e^0=1$.

**解析**: 若考场不愿写洛必达, 用 $\sin x/x\to 1$ 拆开 $x\ln\sin x=x\ln x+x\ln(\sin x/x)$ 更稳 (需知 $x\ln x\to 0$).

**考点**: 连续复合; 标准极限; 指数连续.

---

## 3. `Test02 PP 2022-11-25`

### 3.1 Q1 — $|g'|\le 1/2$ $\Rightarrow$ $x-g(x)$ 单射 `[Ch4]` **做**

**题解**:
设 $f(x)=x-g(x)$. 若 $x\neq y$, MVT: $f(x)-f(y)=(x-y)f'(\xi)=(x-y)(1-g'(\xi))$.
因 $|g'|\le 1/2$, 有 $1-g'(\xi)\ge 1/2>0$, 故 $f(x)\neq f(y)$.

**考点**: MVT; 导数有下界 $\Rightarrow$ 严格单调/单射.

---

### 3.2 Q2 — $|x|^{5/2}\cos(|x|^{3/2})$ 的 $C^1$ 与最小值 `[Ch4]` `[Ch3]` **做**

**(i)** 说明 $f(x)=|x|^{5/2}\cos(|x|^{3/2})$ 在 $[-1,1]$ 上连续可微 ($C^1$).

**题解要点**:
- $|x|^{3/2}$ 在 $0$ 可微 (差商 $|h|^{1/2}\operatorname{sgn}$ 型趋于 $0$), 且导数在 $0$ 连续; 复合 $\cos(|x|^{3/2})$ 同理 $C^1$.
- $|x|^{5/2}$ 在 $0$ 的导数为 $0$, 且导函数连续 (差商 $|h|^{3/2}\to 0$).
- 积的求导法则得 $f$ 处处可微且 $f'$ 连续.

**(ii)** 为何有最小值: $f$ 在紧区间 $[-1,1]$ 上连续 $\Rightarrow$ EVT 达到最小值.

**考点**: 幂函数在 $0$ 的可微性; EVT.

---

### 3.3 Q3 — 有理函数的导数与临界点 `[Ch4]` **做**

$$
f(x)=\frac{-x(x+1)(x-100)}{x^{44}+x^{34}+1},\quad x\in[0,100].
$$

**(i)** 为何 $C^\infty$: 分子分母多项式, 分母 $=x^{44}+x^{34}+1\ge 1>0$, 故商在 $\mathbb{R}$ 上无穷可微.

**(ii)** $f'(0)$: 商法则或写成 $f(x)=x\cdot h(x)$ 其中 $h(0)=\dfrac{-(1)(-100)}{1}=100$, 且 $h$ 在 $0$ 可微, 故 $f'(0)=h(0)=100$.

**(iii)** 存在 $\delta>0$ 使 $0<x<\delta$ 时 $f(x)>0$: 因 $f'(0)=100>0$ 且 $f'$ 连续, 附近 $f'>0$; 对 $x\in(0,\delta)$ 用 MVT, $f(x)-f(0)=xf'(\xi)>0$.

**(iv)** 存在 $x\in(0,100)$ 使 $f'(x)=0$: 注意 $f(0)=0=f(100)$, 对 $[0,100]$ 用 Rolle (或 MVT) 即得.

**考点**: 商法则; $f'(c)>0\Rightarrow$ 右侧局部增; Rolle. 与 Sample Q4「两端同高找临界点」同类.

---

### 3.4 Q4–Q5 级数 **跳过**

### 3.5 Q6 — UC 乘积; $e^x$ 是否 UC `[Ch3]` **做**

**(i)** 两 UC 函数乘积不必 UC.
**反例**: $f(x)=g(x)=x$ 在 $\mathbb{R}$ 上 UC (Lipschitz), 但 $fg=x^2$ 不一致连续 (标准: $x_n=n$, $y_n=n+1/n$).

**(ii)** $e^x$ 在 $\mathbb{R}$ 上 **不一致连续**.
反证: 若 UC, 取 $\varepsilon=1$ 得 $\delta>0$. 令 $a=\delta/2$. 因 $e^x(e^a-1)\to\infty$ ($x\to\infty$), 取 $x_0$ 使 $e^{x_0}(e^a-1)>1$, 令 $y_0=x_0+a$, 则 $|x_0-y_0|<\delta$ 但 $|e^{x_0}-e^{y_0}|>1$.

**考点**: UC 对乘法不封闭; 指数增长破坏 UC. 对齐 Sample Q1(b) 的反例意识.

---

### 3.6 Q7 — 两极限 `[Ch3]` **(i)可做 (ii)做**

**(i)** $\lim_{x\to 0}e^{-1/x^2}/x^3=0$ (约定 $x\neq 0$; 常补定义 $e^{-1/0^+}=0$).
**思路**: 令 $t=1/x^2\to+\infty$ ($x\to 0$). 需 $\lim_{t\to\infty}t^{3/2}e^{-t}=0$ (多项式增长 vs 指数衰减). 可用洛必达多次, 或已知标准极限 $t^n e^{-t}\to 0$.

**(ii)** $\lim_{x\to\infty}x\sin x$ **不存在**.
取 $x_n=\pi/2+2n\pi\to\infty$, 则 $x_n\sin x_n=x_n\to\infty$; 取 $y_n=n\pi$, 则 $y_n\sin y_n=0$. 两序列极限不同 (一发散一为 0), 故极限不存在.

**考点**: 序列否证; 振荡.

---

## 4. `Test02 PP 2020-11-13`

### 4.1 Q1 级数 **跳过**

### 4.2 Q2 — 有理/无理分段的连续点 `[Ch3]` **做**

$$
f(x)=\begin{cases}x^2-1,&x\in\mathbb{Q},\\[4pt]
-\dfrac{(x+1)(3x+1)}{x},&x\notin\mathbb{Q}.\end{cases}
$$

**题解**:
对任意 $a$, 有理逼近得极限候选 $a^2-1$; 无理逼近得候选 $-\dfrac{(a+1)(3a+1)}{a}$ ($a\neq 0$; $a=0$ 无理支在 $0$ 无界/发散).
连续要求两候选相等: $a^2-1=-\dfrac{(a+1)(3a+1)}{a}$ (整理后仅 $a=-1$ 可能).
在 $a=-1$: $f(-1)=0$ (有理公式). 用 $\varepsilon$-$\delta$ 分别估计有理支 $|x^2-1|$ 与无理支 (在 $-1$ 附近 $|x|$ 有下界), 可证连续.
故 **仅在 $a=-1$ 连续**.

**考点**: 稠密性 + 序列准则找候选; 一点连续的 $\varepsilon$-$\delta$.

---

### 4.3 Q3 — $g(x)=\dfrac{2x+1}{x^2+2}$ 在 $\mathbb{R}$ 上 UC `[Ch3]` **做**

**题解**:
直接估计差:
$$
|g(x)-g(y)|=\frac{|x-y|\,|2xy+x+y-4|}{(x^2+2)(y^2+2)}.
$$
利用 $\dfrac{|x|}{x^2+2}<\dfrac12$ 或更粗的 $\dfrac{|x|}{x^2+2}<1$, $\dfrac{1}{x^2+2}<1$, 得 $|g(x)-g(y)|<8|x-y|$ (官方取 $\delta=\varepsilon/8$). 故 Lipschitz $\Rightarrow$ UC.

**考点**: 显式 Lip 常数; 有理函数在分母永正时全局 UC.

---

### 4.4 Q4 — 「右侧任意近有同值」$\Rightarrow$ 常数 `[Ch3]` **做**

**题意**: $f:[a,b]\to\mathbb{R}$ 连续; 对任意 $x\in(a,b)$ 与任意 $\delta>0$, 存在 $y\in[a,b]\cap(x,x+\delta)$ 使 $f(y)=f(x)$. 证 $f$ 常数.

**题解**:
由 EVT, $f$ 达到最小值 $m$. 令 $S=\{x\in[a,b]:f(x)=m\}\neq\emptyset$. 证 $\sup S\in S$: 若否, $\sup S$ 为 $S$ 的极限点, 连续 $\Rightarrow f(\sup S)=m$, 矛盾. 再证 $\sup S=b$: 若 $\sup S<b$, 由题设在 $\sup S$ 右侧可找到同值点仍取 $m$, 与上确界矛盾. 故 $f(b)=m$.
对最大值同理得 $f(b)=M$. 从而 $m=M$, $f$ 常数.

**考点**: EVT; 上确界属于水平集; 与「局部常值」类题.

---

### 4.5 Q5(a)(b) 级数 **跳过**; Q5(c) **做**

**陈述**: 若 $\sum f(1/n)$ 收敛, 则 $\lim_{x\to 0}f(x)=0$?

**结论**: **假**.
反例: $f(n^{-1})=0$, 其余 $f=1$. 则 $\sum f(1/n)=0$ 收敛, 但沿 $\sqrt{2}/n\to 0$ 有 $f=1$, 沿 $1/n$ 有 $f=0$, 极限不存在 (更不是 $0$).

**考点**: 序列准则; 「沿特殊序列的信息推不出函数极限」.

---

## 5. `Test02 PP sample` (旧 Sample)

### 5.1 Q1 — 聚点 + $\varepsilon$-$\delta$ 求极限 `[Ch3]` **做**

$f(x)=x^2\sin(x^3+1/x)-1$ 于 $X=\mathbb{R}\setminus\{0\}$.

**(a)** $0$ 是极限点: 任意 $\delta>0$, $\delta/2\in(-\delta,\delta)\cap X$ 且 $\neq 0$.

**(b)** $\lim_{x\to 0}f(x)=-1$: $|f(x)-(-1)|=|x^2\sin(\cdots)|\le x^2$. 取 $\delta=\sqrt{\varepsilon}$.

**考点**: 聚点定义; Squeeze / 有界$\times$趋于 0.

---

### 5.2 Q2–Q3 级数 **跳过**

### 5.3 Q4 — $g(x)=\sup\{f(y):0\le y\le x\}$ 在 $(0,1)$ 连续 `[Ch3]` **做**

**题解要点** (对齐官方 sol):
$f$ 连续 $\Rightarrow$ 在 $[0,x]$ 上 EVT, $g(x)=\max_{[0,x]}f$. $g$ 递增且 $g\ge f$.
固定 $c\in(0,1)$, $\varepsilon>0$, 由 $f$ 连续取 $\delta$ 使 $|x-c|<\delta\Rightarrow|f(x)-f(c)|<\varepsilon/2$.
分 $x\le c$ 与 $x>c$: 若 $g$ 变化, 最大值点必落在 $(c-\delta,c]$ 或 $(c,c+\delta)$ 内, 用三角不等式压到 $<\varepsilon$.

**考点**: EVT 改写 $\sup$; 连续函数的「累积最大值」仍连续.

---

### 5.4 Q5(a) 级数 **跳过**; (b)(c) **做**

**(b)** 极限点 $\Rightarrow$ 任意邻域交 $X$ 有无穷多点: **真**. 反证若某邻域交有限, 去掉有限点后可取更小邻域只含 $a$ 或不含异点, 与极限点定义矛盾.

**(c)** $f\circ f$ UC $\Rightarrow$ $f$ 连续? **假**.
反例: $f(0)=f(1)=0$, 其余 $f=1$. 则 $f\circ f\equiv 0$ (UC), 但 $f$ 在 $0$ 不连续.

**考点**: 极限点; 复合不能推出原函数连续.

---

## 6. `Test02 PP 1718 second sol` (题干由解答还原)

### 6.1 Q1 级数 **跳过**

### 6.2 Q2 — $f(0)=0$, $f'(0)=L$ 的缩放极限 `[Ch4]` **做**

**(a)** 证 $\lim_{x\to 0}\dfrac{1}{x}f(x/n)=\dfrac{L}{n}$.
由 $f'(0)=L$ 得 $f(u)/u\to L$ ($u\to 0$). 令 $u=x/n$, 则
$$
\frac{1}{x}f\Bigl(\frac{x}{n}\Bigr)=\frac{1}{n}\cdot\frac{f(u)}{u}\to\frac{L}{n}.
$$

**(b)** 求和: $\lim_{x\to 0}\dfrac{1}{x}\sum_{k=1}^n f(x/k)=H_n L$.

**考点**: 导数定义的等价变形; 线性.

---

### 6.3 Q3 — $\lim f'=L$ $\Rightarrow$ $f'(c)=L$; 逆命题假 `[Ch4]` **做**

**(a)** 设 $f$ 在 $(a,b)$ 可微, $c\in(a,b)$, $\lim_{x\to c}f'(x)=L$. 对 $x\neq c$, MVT 在 $x$ 与 $c$ 之间得 $\dfrac{f(x)-f(c)}{x-c}=f'(\xi_x)$, 且 $\xi_x\to c$, 故差商 $\to L$, 即 $f'(c)=L$.

**(b)** 逆假: $f(x)=x^2\sin(1/x)$ ($f(0)=0$) 可微, $f'(0)=0$, 但 $f'(x)=2x\sin(1/x)-\cos(1/x)$ 在 $0$ 极限不存在.

**考点**: MVT 连接差商与导数; 经典反例 (Sample Q1(c) 的加强版).

---

### 6.4 Q4(a) 级数 **跳过**; (b)(c)(d) **做**

**(b)** 分段 $x^2$ (有理) / $8x-16$ (无理) 仅可能在解 $c^2=8c-16$ 即 $c=4$ 连续; 断言「在 $\mathbb{R}\setminus\{4\}$ 处处不连续」为 **真** (用两序列).

**(c)** 不存在连续双射 $(0,1)\to[0,1]$: **真** (IVT + 单射矛盾: 端点值在内部再取一次).

**(d)** 若 $[a,b]\subseteq f([a,b])$ 且 $f$ 连续, 则有不动点: **真** ($g=f-x$, 符号变化或端点已是不动点).

---

## 7. `Test02 PP 1819 first sol` (题干由解答还原)

### 7.1 Q1 — 连续的序列刻画; 有界定理 `[Ch3]` **做**

**(a)** $f$ 在 $[a,b]$ 的 $c$ 连续 $\Leftrightarrow$ 任意 $[a,b]$ 中 $x_n\to c$ 有 $f(x_n)\to f(c)$.

**(b)** 连续 $\Rightarrow$ 有界: 反证得 $|f(x_n)|>n$, BW 得子列 $x_{n_k}\to p\in[a,b]$, 连续 $\Rightarrow f(x_{n_k})$ 收敛故有界, 矛盾.

**考点**: 序列准则; BW. 与 EVT 证明前半相同.

---

### 7.2 Q2 — 刺点函数: 间断 / 在 0 连续 / 在 0 不可微 `[Ch3]` `[Ch4]` **做**

典型: $f(1/2^k)=1/2^{k+1}$, 其余 $0$.

**(a)** 在每个 $1/2^k$ 不连续 (无理/避开刺点的序列像 $\to 0\neq f(1/2^k)$).

**(b)** 在 $0$ 连续: $|f(x)|\le|x|/2$.

**(c)** 在 $0$ 不可微: 沿刺点差商 $\to 1/2$, 沿其它点差商 $\to 0$.

**考点**: 与 Sample Q1(c) 同类「差商沿不同序列」.

---

### 7.3 Q3 级数 **跳过**

### 7.4 Q4(a) 级数 **跳过**; (b)(c)(d) **做**

**(b)** 存在连续满射 $(0,1)\to[0,1]$? **真**. 例 $f(x)=|\sin(2\pi x)|$ (IVT 填满 $[0,1]$). 注意与 1718「双射」不同.

**(c)** $f:\mathbb{R}\to\mathbb{R}$ 连续有界 $\Rightarrow$ 有不动点: **真**. $|f|\le M$, 对 $g(x)=f(x)-x$ 在 $[-M,M]$ 用 IVT.

**(d)** $f:[0,1]$ 连续 $\Rightarrow$ 存在 $x_1,x_2$ 相差 $1/2$ 使
$$
f(x_2)-f(x_1)=\tfrac12\bigl(f(1)-f(0)\bigr).
$$
**真**. 令 $g(x)=f(x+1/2)-f(x)-\tfrac12(f(1)-f(0))$ 于 $[0,1/2]$, 则 $g(1/2)=-g(0)$, IVT.

**考点**: IVT 构造; 与 HW5「水平弦」同类.

---

## 8. 备考建议 (压缩)

1. **先做**: 今年 Sample 全卷 + **2025 全卷** + **2023 Q1–Q4** + **2022 Q1–Q3,Q6**.
2. **必会证明模板**: 半线 UC (Sample Q5 / 2023 Q2); Darboux 否决阶跃导数 (2025 Q4b); MVT$\Rightarrow$Lip$\Rightarrow$UC; 不动点 $f-x$.
3. **一律跳过**: 文件名带级数味道的题 (比较判别 / 条件收敛 / 子列级数).
4. **对照官方 sol 的卷**: 2020 (+sol), 旧 sample (+sol), 1718/1819 (仅 sol).

---

## 9. 材料路径速查

| 文件 | 角色 |
|---|---|
| `test&quiz/Test02 2026 sample*` | 今年 |
| `test&quiz/Test02 PP 2025.pdf` | PP, 全可做 |
| `test&quiz/Test02 PP 2023-04-17.pdf` | PP |
| `test&quiz/Test02 PP 2022-11-25.pdf` | PP (含页内简答草稿) |
| `test&quiz/Test02 PP 2020-11-13.pdf` + `sol` | PP |
| `test&quiz/Test02 PP sample.pdf` + `sol` | 旧 Sample PP |
| `test&quiz/Test02 PP 1718/1819 *sol.pdf` | 仅解答 |
| `exam-review/Review06 …` / `exercise/Exercise03 …` | 复习课 + worksheet |
