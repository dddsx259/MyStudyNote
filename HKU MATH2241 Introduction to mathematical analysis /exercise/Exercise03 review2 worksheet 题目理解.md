# Exercise03 Review2 Worksheet — 题目理解

- **来源**: `exercise/Exercise03 review2 worksheet.pdf`
- **课程**: MATH2241; STA Review Session 2 (2026-11-16)
- **用途**: Test 2 前复习卷 (Ch3 + Ch4 至 Darboux; 无 Taylor)
- **配套**: 官方 sol; 完整解答见 `Exercise03 review2 worksheet 解答.md`; 大纲见 `exam-review/Review06 Test2 revision slides 总结.md`

---

## Problem 1 — IVT 之逆?

**题**: $f:[a,b]\to\mathbb{R}$ 取遍 $f(a)$ 与 $f(b)$ 之间一切值 $\Rightarrow$ $f$ 连续?

**思路**: **否**. 构造在半段已扫满值域, 但在某点跳跃/不连续的例子 (如折线在 $1/2$ 跳).

---

## Problem 2 — 函数方程 + 一点连续 $\Rightarrow$ 处处

$f(x+y)=f(x)+f(y)$; $g(x+y)=g(x)g(y)$.

- (a) $f$ 在某 $x_0$ 连续 $\Rightarrow$ 处处连续. **关键**: $f(0)=0$; $f(x)-f(c)=f(x-c)$; 先推到 $0$ 再平移.
- (b) $g$ 在 $0$ 连续 $\Rightarrow$ 处处. 先得 $g(0)\in\{0,1\}$; $0$ 则恒零; $1$ 则用 $g(x)-g(c)=g(c)(g(x-c)-1)$.

---

## Problem 3 — Dirichlet 能否是导数?

$g=1$ 有理, $0$ 无理. 是否存在可微 $f$ 使 $f'=g$?

**思路**: **否**. Darboux: $f'$ 有介值性, 但 $g$ 只取 $\{0,1\}$, 取不到 $1/2$.

---

## Problem 4 — 两端 $f'<0$ $\Rightarrow$ 两个临界点

$f(0)=f(1)=2025$, $f'(0)<0$, $f'(1)<0$. 证存在互异 $c_1,c_2\in(0,1)$ 使 $f'=0$.

**思路**: $f'(0)<0$ $\Rightarrow$ 近 $0$ 有 $f(a)<2025$; $f'(1)<0$ $\Rightarrow$ 近 $1$ 有 $f(b)>2025$. EVT 得内点绝对最小/最大, Interior Extremum $\Rightarrow$ $f'=0$.

---

## Problem 5 — $f'>g'>0$ 是否保证 $f>g$?

| | 设定 | 结论 |
|---|---|---|
| (a) | 区间 $[a,b]$, $f(a)=g(a)$ | **真**: $h=f-g$, $h(a)=0$, $h'>0$, MVT |
| (b) | 全 $\mathbb{R}$, 无锚点 | **假**: 如 $g=x$, $f=x-e^{-x}$ ($f<g$ 处处) |

---

## Problem 6 — 积 / 复合可微性 (三句皆假)

| | 断言 | 反例要点 |
|---|---|---|
| (a) | $f$ 可微, $g$ 在 $c$ 不可微 $\Rightarrow$ $fg$ 在 $c$ 不可微 | $f\equiv0$, $g=|x-c|$ |
| (b) | 两函数在 $c$ 皆不可微 $\Rightarrow$ 积不可微 | $|x-c|$ 与 $-|x-c|$, 积 $=-(x-c)^2$ |
| (c) | $f$ 在 $c$ 可微, $g$ 在 $f(c)$ 不可微 $\Rightarrow$ $g\circ f$ 不可微 | $f\equiv0$, $g=|y|$ |

---

## Problem 7 — 一点可微 $\Rightarrow$ 邻域可微?

**否**. $f(x)=x^2$ (有理) / $0$ (无理): 仅在 $0$ 可微 ($f'(0)=0$), 别处不连续故不可微.

---

## Problem 8 — $f'g\neq fg'$ $\Rightarrow$ $f$ 的根隔离 $g$ 的根

两根 $a<b$ of $f$. 无公共根; 若 $(a,b)$ 无 $g$ 根则 $h=f/g$ 满足 Rolle $\Rightarrow$ 某处 $f'g=fg'$, 矛盾.

---

## Problem 9 — Lipschitz $\Leftrightarrow$ $f'$ 有界

(a) Lip + 可微 $\Rightarrow$ 差商 $\le M$ $\Rightarrow$ $|f'|\le M$.

(b) $|f'|\le M$ + MVT $\Rightarrow$ Lip.

---

## Bonus — 可微但导数不连续

经典: $f(x)=x^2\sin(1/x)$ ($f(0)=0$). $f'(0)=0$, 但 $f'(x)=2x\sin(1/x)-\cos(1/x)$ 在 $0$ 不连续 (取 $x_n=1/(2n\pi)$).

---

## 与 Test2 关系

覆盖 Ch3 极限/连续/一致连续 + Ch4 到 Darboux. 建议与 Review06 slides, Tut 相关题及 Test2 sample 交错做.
