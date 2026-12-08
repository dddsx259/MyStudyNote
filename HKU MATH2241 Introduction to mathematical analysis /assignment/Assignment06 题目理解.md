# Assignment 6 题目理解

- **来源**: `assignment/Assignment06.pdf` (7 页)
- **课程**: MATH2241 Introduction to Mathematical Analysis, Fall 2026
- **Due**: 2026-12-01 (Tue) 22:00; Moodle 提交
- **格式**: 封面写 Name / UID / Faculty; **内页 (Page 3 起) 勿写任何身份标记** (匿名评分). 注意 PDF 内页页眉误印 "MATH 2241 · Assignment 5", 题号以封面 "Assignment 6" 为准.
- **范围**: Ch4 §7 Taylor 定理 / Taylor 级数; Ch2 根值检验; Ch3 最大最小值定理; Ch5 积分性质与连续函数可积
- **配套**: [`Assignment06 解答.md`](<Assignment06 解答.md>) (完整中英对照解答)

---

## 总览

| 题 | 内容 | 预期结论 / 工具 |
|---|---|---|
| Q1 设定 | $f\in C^\infty(-r,r)$, 各阶导数被同一个 $M$ 控制; $a_n=f^{(n)}(0)/n!$ | 一致界是全题唯一定量信息 |
| Q1(a) | 证明 $f(x)=\sum_{n\ge0}a_nx^n$ 于 $(-r,r)$ | Taylor + Lagrange 余项: $\lvert R_n(x)\rvert\le Mr^n/n!\to0$; 且**一致**收敛 |
| Q1(b) | 设 $L=\lim\lvert a_n\rvert^{1/n}$ 存在, 证 $rL\le1$ | 反证: 若 $rL>1$, 取 $\frac1L<\lvert x\rvert<r$, 则通项 $a_nx^n\to\infty$, 与 (a) 矛盾 |
| Q1(c) | 证明 $f'(x)=\sum_{n\ge1}\frac{f^{(n)}(0)}{(n-1)!}x^{n-1}$ | **主解**: 对 $g=f'$ 直接用 (a); 另解: 逐项求导 (需 M-test + 导数极限定理, 课程外) |
| Q2 | $f\ge0$ 连续于 $[a,b]$, $M_n=(\int_a^bf^n)^{1/n}$, 证 $M_n\to\sup f$ | 双侧夹逼: 上界 $S(b-a)^{1/n}$; 下界 $(S-\varepsilon)\ell^{1/n}$ |

---

## 总目标

1. 掌握「一致有界导数 $\Rightarrow$ Taylor 余项一致趋零 $\Rightarrow$ Taylor 级数等于 $f$」这条推理链, 并理解它为什么排除了平坦函数 ($e^{-1/x^2}$) 那种反例.
2. 理解 $L=\lim\lvert a_n\rvert^{1/n}$ 与收敛半径 $R=1/L$ 的关系: (a) 给出 $R\ge r$, (b) 就是把这句话写成 $\le$ 形式.
3. 会用「把已知结论用在 $f'$ 上」这种**降阶/换函数**技巧, 避免逐项求导的合法性论证.
4. 掌握 $L^n$ 范数 $\to L^\infty$ 范数的初等夹逼证明: 最大值点附近的连续性给出长度为正的「平台」.

---

## 第 1 题 — 一致有界导数与 Taylor 级数

**设定**: $r>0$, $f:(-r,r)\to\mathbb{R}$; 对所有 $n\ge0$, $f^{(n)}$ 在 $(-r,r)$ 可微; 存在 $M>0$ 使
$$
\bigl|f^{(n)}(x)\bigr|<M\qquad(x\in(-r,r),\ n\ge0).
$$
记 $a_n=\dfrac{f^{(n)}(0)}{n!}$.

**读题要点**:

- 「$f^{(n)}$ 对一切 $n$ 可微」$=$ $f\in C^\infty(-r,r)$. 可微 $\Rightarrow$ 连续, 所以 Taylor 定理 (Ch4 Thm 7.2) 的条件自动满足, 且阶数可任意高.
- $M$ 与 $x,n$ 都无关, 这叫**一致界**. 若换成「对每个 $n$ 存在 $M_n$」, 余项估计就不够; 若换成「对每个 $x$ 存在 $M_x$」, 就只能逐点收敛而无法统一控制.
- 展开点取 $0$ (因 $0\in(-r,r)$), 定义域是开区间, 端点 $\pm r$ 不在其中.

### (a) 级数等于 $f$

**理解要点**:

1. 对固定 $x$, Taylor 定理: $f(x)=T_{n-1}(x)+\dfrac{f^{(n)}(\xi_n)}{n!}x^n$, $\xi_n$ 介于 $0,x$ 之间.
2. $|\xi_n|<r$ $\Rightarrow$ 余项 $\le\dfrac{M}{n!}|x|^n\le\dfrac{M}{n!}r^n$.
3. $\dfrac{r^n}{n!}\to0$ (阶乘压过指数) $\Rightarrow$ $T_{n-1}(x)\to f(x)$.

**为什么这是「证明」而不是「形式展开」**: 只写 $\sum a_nx^n$ 只是形式幂级数; 必须证部分和收敛到 $f(x)$. 本题的一致界让余项有与 $x$ 无关的上界, 所以连一致收敛都顺带得到.

**易错**:

- 把「级数收敛」当作已证 $\sum a_nx^n=f(x)$.
- 忘记说明 Taylor 定理的条件 (各阶导数连续).
- 把 $\xi_n$ 当成可以取极限的固定点; 它随 $x,n$ 变化, 只能靠 $M$ 控制.

### (b) $rL\le1$

**理解要点**:

**思路**. 令 $L=\lim\lvert a_n\rvert^{1/n}$. 若 $L>0$, 则幂级数的收敛半径 $R=\frac1L$ (Cauchy–Hadamard). (a) 说级数在**整个** $(-r,r)$ 上收敛 $\Rightarrow$ 半径不能小于 $r$ $\Rightarrow$ $\frac1L\ge r$ $\Rightarrow$ $rL\le1$.

**严格化 (反证)**. 若 $rL>1$, 则 $\frac1L<r$; 取 $x$ 使 $\frac1L<|x|<r$. 于是
$$
|a_nx^n|^{1/n}=|x|\lvert a_n\rvert^{1/n}\to L|x|>1,
$$
故 $|a_nx^n|\to\infty$, 通项不趋零, 级数在 $x$ 发散, 与 (a) 矛盾.

**等价写法**. 对 $|x|<r$ 级数收敛 $\Rightarrow$ 通项有界 $\Rightarrow$ $L|x|\le1$; 对 $|x|<r$ 取上确界得 $rL\le1$.

**有趣的事实**. 由 $|a_n|<M/n!$ 得 $|a_n|^{1/n}\le(M/n!)^{1/n}\to0$, 故 $L=0$ **自动成立**, (b) 在本假设下其实是平凡的; 但主证明只用 (a) 的「级数在 $(-r,r)$ 收敛」, 因此对一般「Taylor 级数收敛到 $f$」的函数也成立 — 这才是 (b) 的真正内容.

**易错**:

- 用 $r\le\frac1L$ 去证 $L|x|<1$ — 循环论证.
- 忘记 $L=0$ 的平凡情形 (此时 $\frac1L$ 无意义).
- 误以为 (b) 推出端点收敛; 它只是对的内部半径给下界.

### (c) $f'$ 的展开

**理解要点**:

**主解 (一步)**. $g=f'$ 满足同样的假设: $g^{(n)}=f^{(n+1)}$ 可微, 且 $|g^{(n)}|=|f^{(n+1)}|<M$. 把 (a) 用于 $g$:
$$
f'(x)=\sum_{n\ge0}\frac{f^{(n+1)}(0)}{n!}x^n,
$$
换指标 $m=n+1$ 即得 $\sum_{m\ge1}\frac{f^{(m)}(0)}{(m-1)!}x^{m-1}$.

**为什么好**. 完全不碰「幂级数逐项求导」的定理; 只用了已证的 (a). 这是本题最省事、最不容易被扣分的写法.

**另解 (逐项求导; 课程外工具)**. 由 $|a_n|\le M/n!$ 知 $\sum n|a_n|\rho^{n-1}$ 对任意 $\rho>0$ 收敛 (收敛半径 $\infty$); 在紧子区间 $[-\rho,\rho]$ ($\rho<r$) 上用 M-test 证逐项求导级数一致收敛, 再用「导数极限定理」得 $f'$ 等于逐项求导的结果. 需注意: 只有逐点收敛**不能**交换求导与求和.

**易错**:

- 直接写「幂级数可逐项求导」而不说明在哪里、为什么.
- 忘记换指标后系数是 $\frac{f^{(m)}(0)}{(m-1)!}$ 而不是 $\frac{f^{(m)}(0)}{m!}$.
- 把结论误写成在 $[-r,r]$ 上成立.

---

## 第 2 题 — $\bigl(\int_a^b f^n\bigr)^{1/n}$ 的极限

**设定**: $f$ 在 $[a,b]$ 连续, $f\ge0$; $M_n=\Bigl(\int_a^b f^n\Bigr)^{1/n}$. 证 $M_n\to S:=\sup_{[a,b]}f$.

**读题要点**:

- $f\ge0$ 是为了 $f^n\ge0$ 以及 $f^n\le S^n$ (否则负数的幂会变号).
- $S$ 由最大最小值定理 (Ch3 P2 Thm 5.4) 取到: 存在 $c$ 使 $f(c)=S$; 所以 $\sup$ 其实是 $\max$.
- $f^n$ 连续 $\Rightarrow$ 可积 (Ch5 Thm 3.7), 故 $M_n$ 有意义.
- 默认 $a<b$; 若 $a=b$ 命题不成立 ($M_n=0$ 但 $S=f(a)$ 可能 $>0$).

### 上界

$0\le f\le S$ $\Rightarrow$ $f^n\le S^n$ $\Rightarrow$
$$
M_n\le S(b-a)^{1/n}\xrightarrow[n\to\infty]{}S .
$$

### 下界 ($S>0$)

**第 1 步**. 取 $\varepsilon\in(0,S)$. $f$ 在 $c$ 连续 $\Rightarrow$ 存在 $\delta>0$, 当 $x\in[a,b]$ 且 $|x-c|<\delta$ 时 $f(x)>S-\varepsilon$.

**第 2 步**. 令 $I=[a,b]\cap(c-\delta,c+\delta)$, 长度 $\ell=\min\{b,c+\delta\}-\max\{a,c-\delta\}>0$ (若 $(c-\delta,c+\delta)\subset[a,b]$ 则 $\ell=2\delta$; 靠近端点时被 $[a,b]$ 截断, 仍有 $\ell\ge\min\{\delta,b-a\}>0$).

**第 3 步**. $I$ 上 $f^n\ge(S-\varepsilon)^n$, 故
$$
\int_a^bf^n\ge\int_If^n\ge(S-\varepsilon)^n\ell
\ \Longrightarrow\
M_n\ge(S-\varepsilon)\ell^{1/n}\to S-\varepsilon .
$$

**第 4 步**. $\varepsilon$ 任意 $\Rightarrow$ $\liminf M_n\ge S$.

### $S=0$

$f\ge0$ 且 $\max f=0$ $\Rightarrow$ $f\equiv0$ $\Rightarrow$ $M_n=0\to0$.

### 收口

$$
S\le\liminf M_n\le\limsup M_n\le S
\ \Longrightarrow\
\lim M_n=S .
$$

**易错**:

- 漏掉 $S=0$ 的情形.
- 只写「$f(c)=S$, 所以 $\int f^n\ge f(c)^n\cdot 0$」— 单点无长度, 积分为 $0$; 必须用连续性扩成一个正长度区间.
- 用 $M_n$ 的单调性代替夹逼; $M_n$ 一般**不**单调 ($b-a>1$, $f\equiv1$ 时 $M_n=(b-a)^{1/n}$ 递减), 本课也未证 $L^p$ 范数的单调性.
- 误认为 $M_n\le S$ 恒成立; 当 $S>0$, $b-a>1$ 且 $f\equiv S$ 时 $M_n=S(b-a)^{1/n}>S$ (甚至递减).

---

## 与课程材料的对应

| 题 | 课程位置 | 关键结果 |
|---|---|---|
| Q1(a) | Ch4 §7.2–7.3 | Taylor 定理 (Thm 7.2), 余项趋零 (Thm 7.5), Taylor 级数 (Cor 7.6) |
| Q1(b) | Ch2 P3 §4 + Ch4 §7 | 根值检验 (Thm 3.16); 收敛半径与系数增长率 |
| Q1(c) | Ch4 §7 | 对 $f'$ 重施 (a); 或幂级数逐项求导 |
| Q2 | Ch3 §5 + Ch5 §2–3 | 最大最小值定理 (Ch3 P2 Thm 5.4); 保序 (Ch5 Thm 2.4); 区间可加 (Thm 2.6); 连续可积 (Thm 3.7) |
