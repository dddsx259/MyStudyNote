# 题集05 — Chapter 5 Integration

> 来源: `Lec/Lec11 chapter5 integration 讲义`; Review2 / Test2 Sample 不在本章 scope (属 Ch3–Ch4).
> 最后更新: 2026-11-18

---

## 练习题

### E5.1 (讲义 Ex 1.8) 序列准则

**题目.** 陈述并用定义证明: $f\in R[a,b]$ 且 $\int_a^b f=L$ 当且仅当凡 $\|\dot P_n\|\to 0$ 都有 $S(f,\dot P_n)\to L$.

**思路.** $\Rightarrow$ 直接用 $\varepsilon$-$\delta$ 定义. $\Leftarrow$ 反设非可积, 取 $\varepsilon$ 使任意 $\delta=1/n$ 都有坏标签划分, 得 $\|\dot P_n\|\to 0$ 但 $S$ 不趋于 $L$.

**来源:** Lec11 Ex 1.8

### E5.2 (讲义 Ex 1.14) Dirichlet

**题目.** $f=1_{\mathbb{Q}}$ 在 $[0,1]$ 上不可积.

**思路.** 任意划分上取有理/无理标签分别得 Riemann 和 $1$ 与 $0$.

**来源:** Lec11 Ex 1.14

### E5.3 (讲义 Ex 4.16) 积分中值

**题目.** $f$ 在 $[a,b]$ 连续 $\Rightarrow$ 存在 $c$ 使 $\int_a^b f=f(c)(b-a)$.

**思路.** EVT 得 $m\le f\le M$; 积分夹在 $m(b-a)$ 与 $M(b-a)$; IVT.

**来源:** Lec11 Ex 4.16

---

## 课件证明

### P5.1 Thm 2.1 — 可积 ⇒ 有界

**假设.** $f\in R[a,b]$.

**结论.** $f$ 在 $[a,b]$ 有界.

**证明.**

1. 取 $\varepsilon=1$, 得 $\delta>0$ 使凡 $\|\dot P\|<\delta$ 有 $|S(f,\dot P)-L|<1$.
2. 固定一个 $\|\dot P\|<\delta$ 的带标签划分. 若 $f$ 无界, 则某子区间 $I_j$ 上 $|f|$ 无界.
3. 只改动 $I_j$ 的标签可使 $S$ 任意大, 与 $|S-L|<1$ 矛盾.

### P5.2 Thm 3.7 — 连续 ⇒ 可积

**假设.** $f:[a,b]\to\mathbb{R}$ 连续.

**结论.** $f\in R[a,b]$.

**证明思路.** 闭有界上连续 ⇒ 一致连续. 用上和/下和 (或挤压: 阶梯函数夹逼) 使上下积分差任意小; 详见讲义 Ex 3.8 大纲.

### P5.3 Thm 4.1 — FTC 第一形式

**假设.** $F$ 在 $[a,b]$ 连续; 除去有限集外 $F'=f$; $f$ 有界 (且最终 $f\in R[a,b]$ 的设定见讲义).

**结论.** $\int_a^b f=F(b)-F(a)$.

**证明思路.** 对带标签划分写望远镜和 $\sum(F(x_i)-F(x_{i-1}))$, 在可微点用 MVT / 差商逼近 $f(t_i)$; 有限坏点贡献用网距控制. 详见讲义 Ex 4.4.

### P5.4 Thm 4.10 — FTC 第二形式

**假设.** $f\in R[a,b]$, $F(z)=\int_a^z f$, 且 $f$ 在 $c$ 连续.

**结论.** $F'(c)=f(c)$.

**证明思路.** 差商 $=\frac1h\int_c^{c+h}f$. 连续性给出 $|f(x)-f(c)|<\varepsilon$ 于邻域, 故差商与 $f(c)$ 之差 $<\varepsilon$. 详见讲义 Ex 4.11.
