# Test02 2026 Sample — 题目理解

- **标签**: **今年** (Fall 2026 Moodle); 非 PP
- **来源**: `test&quiz/Test02 2026 sample.pdf`
- **官方解答**: `test&quiz/Test02 2026 sample sol.pdf` (extract: `cache/scan-extract-20261118/Test02_sample_sol.txt`)
- **课程**: MATH2241 Fall 2026; **TEST 2 (SAMPLE)**
- **范围标签**: 以 Ch3 (连续 / 一致连续 / EVT) 与 Ch4 (导数 / EVT / 临界点) 为主; 极限序列刻画属 Ch3 入口
- **说明**: 下列为题意 + 考点 + 易错点; MCQ 选项 A–H 同卷: A=仅(I), B=仅(II), C=仅(III), D=(I)(II), E=(I)(III), F=(II)(III), G=全对, H=都不

---

## Q1 Multiple Choice — `[Ch3]` `[Ch4]`

### (a) 极限的序列刻画 `[Ch3]`

- **意图**: 判断「$\lim_{x\to c}f(x)=L$」与「沿序列 $x_n\to c$ 的 $f(x_n)$」之间哪些蕴含成立.
- **判定**: (I) 对 (极限 $\Rightarrow$ 所有逼近序列像收敛到同一 $L$); (II) 对 (一切逼近序列的像都收敛 $\Rightarrow$ 极限存在, 且各序列极限必相同); (III) 错 (单条序列不够).
- **答案**: **D**
- **陷阱**: 把 (II) 想成「每条序列收敛到**同一个**事先给定的 $L$」才够 — 题干只要求「convergent」, 再由交错子列论证极限唯一; 也常误把 (III) 当成充分条件.

### (b) 连续 / 一致连续 / Lipschitz / 有界 `[Ch3]`

- **意图**: 紧区间上连续 $\Rightarrow$ UC; UC 是否推出有界; Lipschitz $\Rightarrow$ UC.
- **判定**: (I) 对 ($[0,1]$ 紧); (II) 错 (反例 $f(x)=x$ 在 $\mathbb{R}$ 上 Lipschitz 故 UC, 但无界); (III) 对 (Lipschitz $\Rightarrow$ UC, 域写 $[0,\infty)$).
- **答案**: **E**
- **陷阱**: 把「UC $\Rightarrow$ 有界」当成真 (只在有界定义域或额外条件时才可能); 混淆 continuous 与 uniformly continuous 的定义域假设.

### (c) 在 $0$ 处可微性 `[Ch4]` (振荡例子)

- **意图**: 比较 $\sin(1/x)$, $x\sin(1/x)$, $x^2\sin(1/x)$ 在 $0$ 的可微性.
- **判定**: (I) 甚至不连续于 $0$, 不可微; (II) 连续于 $0$, 但差商 $=\sin(1/x)$ 极限不存在, **不可微**; (III) 差商 $=x\sin(1/x)\to 0$, **可微**且 $f_3'(0)=0$.
- **答案**: **C**
- **陷阱**: 记混「$x\sin(1/x)$ 可微」— 那是错的; 可微的经典是 $x^2\sin(1/x)$ (或 $|x|^\alpha\sin(1/x)$ 且 $\alpha>1$).

---

## Q2 Bisection 定位哪个根 — `[Ch3]` (IVT / 数值)

- **意图**: $f(x)=(x-1)(x-2)(x-3)(x-4)(x-5)$, 从 $[0,7]$ 做二分法, 跟踪符号决定留下哪一半, 最终收敛到哪个根.
- **结论**: 收敛到根 **$1$** (几步后区间变为含唯一根 $1$ 的 $[0.875,1.75]$).
- **陷阱**: 以为二分法「可能」落到 $3$ 或中间根; 实际每步由 $f(m)$ 符号唯一决定子区间. 注意奇数个负因子时 $f(0)<0$, $f(7)>0$.

---

## Q3 陈述 Extreme Value / Maximum-Minimum Theorem — `[Ch3]`

- **意图**: 准确默写闭区间连续函数的最值定理 (假设 + 结论).
- **要点**: 定义域须是 **闭且有界** $[a,b]$; $f$ **连续**; 结论是 **达到** 绝对最大与绝对最小 (存在 $c,d\in[a,b]$ 使 $f(c)\le f(x)\le f(d)$).
- **陷阱**: 漏写 closed/bounded; 写成「有上确界」却不说 **attained**; 把开区间也写进去.

---

## Q4 $f(0)=f(1)=2026$, $f'(0)<0$, $f'(1)<0$ $\Rightarrow$ 两相异临界点 — `[Ch4]`

- **意图**: 由端点导数符号推出内部存在严格低于 / 高于端点值的点, 再由 EVT 得内点最值点, 从而 $f'=0$ 至少两处且相异. (与 Review worksheet P4 同型.)
- **关键步骤**: $f'(0)<0\Rightarrow$ 右侧附近 $f<f(0)$; $f'(1)<0\Rightarrow$ 左侧附近 $f>f(1)$ (注意 $x-1<0$ 时不等式反向); 绝对最小不能在端点 $\Rightarrow$ 内点 $c_1$ 且 $f'(c_1)=0$; 绝对最大同理得 $c_2$; 由 $f(c_1)<2026<f(c_2)$ 得 $c_1\neq c_2$.
- **陷阱**: $f'(1)<0$ 时差商分母 $x-1<0$, 易推反「附近 $f$ 更大还是更小」; 误用 Rolle 只得到一个零点; 忘记说明最值点在内部故可用 $f'=0$.

---

## Q5 $[0,\infty)$ 连续且 $\lim_{x\to\infty}f$ 存在 $\Rightarrow$ 一致连续 — `[Ch3]`

- **意图**: 「尾端趋于极限 + 有限闭区间上 UC」拼出整条半线上的 UC.
- **关键步骤**: $\varepsilon/2$ 取 $A$ 使 $x\ge A$ 时 $|f(x)-L|<\varepsilon/2$, 从而 $x,y\ge A$ 时 $|f(x)-f(y)|<\varepsilon$; 再在紧区间 $[0,A+1]$ 上用连续 $\Rightarrow$ UC 得 $\delta_0$; 取 $\delta=\min\{\delta_0,1\}$, 分「两点都 $\ge A$」与「至少一点 $<A$」(此时两者都落在 $[0,A+1]$) 两情形.
- **陷阱**: 只用「连续」不够 (如 $x^2$ 在 $[0,\infty)$); $\delta$ 忘记与 $1$ 取 min 导致跨出 $[0,A+1]$; 漏掉「两都在尾部」情形单独用极限控制.

---

## 备考用法

1. 先闭卷限时做 Q1–Q5, 再对 `Test02 2026 sample 解答.md`.
2. Q1(a)(c), Q4, Q5 与 Review / Tut 中序列极限, 振荡例子, EVT 应用, 半线 UC 证明交叉查缺.
3. Q3 默写务必带齐 closed bounded + attains max and min.
