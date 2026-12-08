# Assignment 4 题目理解: 符号函数极限与 Thomae 型函数

- **来源**: `assignment/Assignment04.pdf` (空白题面)
- **本地草稿**: `assignment/Assignment04-Dai Yuxuan-3036292116.pdf` (平板批注稿; 题面与空白版相同, 2026-10-29 自课程根 `Assignment04(1).pdf` 归位改名)
- **课程**: MATH2241 Introduction to Mathematical Analysis, Fall 2026
- **Due**: 2026-10-30 (Fri) 22:00; Moodle 提交
- **参考**: Ch3 函数极限 / 连续性; 序列刻画; squeeze; Thomae 函数标准论证
- **格式**: 封面写姓名 / UID / Faculty; **内页 (Page 3 起) 勿写身份信息** (匿名评分); AI-use disclosure 按课程要求

---

## 总览

| 题 | 内容 | 预期结论 / 工具 |
|---|---|---|
| Q1(a) | $f(x)=\mathrm{sgn}\bigl(x\cos(1/x)\bigr)$ 在 $\mathbb{R}\setminus\{0\}$; $\lim_{x\to 0}f(x)$? | **不存在**; 沿两列符号分别 $\to\pm 1$ |
| Q1(b) | $\lim_{x\to 0}\bigl(x f(x)\bigr)$? | **存在且为 $0$**; squeeze ($|xf|\le|x|$) |
| Q2(a) | Thomae 型 $f$ 在每个有理点不连续 | 有理点 $f>0$, 附近无理点 $f=0$ |
| Q2(b) | 在每个无理点连续 | $\varepsilon$-邻域内「$f\ge\varepsilon$」的有理点有限 |

---

## 总目标

1. 用符号函数与 $\cos(1/x)$ 的振荡判断 $x\to 0$ 时 $f$ 与 $xf$ 的极限是否存在.
2. 对 $[0,1]$ 上的 Thomae 型函数, 分别证明: 有理点处处不连续, 无理点处处连续.

---

## 第 1 题 — $\mathrm{sgn}\bigl(x\cos(1/x)\bigr)$

**设定**:
$$
\mathrm{sgn}(t)=\begin{cases}
1,& t>0,\\
0,& t=0,\\
-1,& t<0.
\end{cases}
\qquad
f(x)=\mathrm{sgn}\Bigl(x\cos\frac1x\Bigr),\quad x\in\mathbb{R}\setminus\{0\}.
$$

### (a) $\lim_{x\to 0}f(x)$ 是否存在?

**要求**: 判断极限是否存在; 若存在则求值.

**理解要点**:

- 当 $\cos(1/x)\ne 0$ 时, $f(x)=\mathrm{sgn}(x)\cdot\mathrm{sgn}\bigl(\cos(1/x)\bigr)$.
- $\cos(1/x)$ 在 $0$ 附近在 $\pm 1$ 之间剧烈振荡: 取
  $$
  x_n=\frac{1}{2\pi n},\qquad
  y_n=\frac{1}{(2n+1)\pi}\quad(n\to\infty),
  $$
  则 $x_n,y_n\to 0$, 且 $\cos(1/x_n)=1$, $\cos(1/y_n)=-1$, 从而 $f(x_n)=1$, $f(y_n)=-1$.
- 两列极限不同 $\Rightarrow$ $\lim_{x\to 0}f(x)$ **不存在** (序列刻画 / 极限唯一性).

### (b) $\lim_{x\to 0}\bigl(x f(x)\bigr)$ 是否存在?

**要求**: 判断; 若存在则求值.

**理解要点**:

- $|f(x)|\le 1$ (sgn 只取 $-1,0,1$), 故 $|x f(x)|\le|x|$.
- $-|x|\le x f(x)\le|x|$, 且 $|x|\to 0$ $\Rightarrow$ 由 squeeze 得 $x f(x)\to 0$.
- 与 (a) 对照: $f$ 本身振荡, 乘以 $x$ 后被压灭.

---

## 第 2 题 — Thomae 型函数

**设定**: $f:[0,1]\to\mathbb{R}$,
$$
f(x)=\begin{cases}
0,& x\notin\mathbb{Q},\\
\dfrac1n,& x\in\mathbb{Q},
\end{cases}
$$
其中对有理 $x$, $n$ 是使 $nx\in\mathbb{Z}$ 的**最小正整数** (即 $x=p/n$ 既约时的分母 $n$).

### (a) 在每个有理点不连续

**要求**: 证明 $f$ 在 $[0,1]\cap\mathbb{Q}$ 的每一点不连续.

**理解要点**:

- 设 $c=p/q\in[0,1]\cap\mathbb{Q}$ (既约), 则 $f(c)=1/q>0$.
- 任一邻域含无理点, 且无理点处 $f=0$. 取无理序列 $x_k\to c$, 则 $f(x_k)=0\to 0\ne f(c)$.
- 或: $\varepsilon=f(c)/2>0$ 时, 任何 $\delta$-邻域内都有点满足 $|f(x)-f(c)|\ge\varepsilon$.

### (b) 在每个无理点连续

**要求**: 证明 $f$ 在 $[0,1]$ 的每个无理点连续.

**理解要点**:

- 设 $a\in[0,1]\setminus\mathbb{Q}$, 则 $f(a)=0$. 需证: $\forall\varepsilon>0$, $\exists\delta>0$ 使 $|x-a|<\delta$, $x\in[0,1]$ $\Rightarrow$ $|f(x)|<\varepsilon$.
- 关键 $f(x)\ge\varepsilon$ 则 $x$ 有理且 $n\le 1/\varepsilon$; 对每个固定 $n$, $[0,1]$ 中分母为 $n$ 的有理点有限.
- 故 $\{x\in[0,1]: f(x)\ge\varepsilon\}$ 有限, 且不含 $a$; 取 $\delta$ 为到这些点的最小距离即可.

---

## 提交提醒

- Q1(a)(b) + Q2(a)(b) 均必交; 证明须完整.
- 内页勿写姓名/UID; 封面单独填身份.
- AI disclosure: 工具与用途, 并声明可自行讲解论证.
