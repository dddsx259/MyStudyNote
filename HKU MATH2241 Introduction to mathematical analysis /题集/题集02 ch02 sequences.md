# 题集 — Chapter 2 Sequences

> 对齐: `Lec/Lec05 chapter2 sequences part1 讲义.md`, `Lec/Lec06 chapter2 sequences part2 讲义.md`, `Lec/Lec07 chapter2 sequences part3 讲义.md`.
> 含: (1) 练习题 (A2 / A3 / 讲义 / Bartle §3 sequences / Bartle §9 series / Test1 2026) (2) 课件证明.
> Bartle §3 (Sequences) 与 §9 (Infinite Series) extra exercises 的官方 Suggested Solutions 已并入 (38–72), 按 3.1→3.5, 3.7, 9.1→9.3 分块. 注: Bartle 第 9 章是**无穷级数**, 在本课属 Ch2 Part 3 (`Lec07`), 故不归 Ch5 积分.

## 课件证明

### P1. 定理 1.6 (极限唯一性, Uniqueness of limit)

- **陈述**: **假设** $(x_n)$ 收敛; **结论** 极限唯一.
- **证明**:
  1. 设 $x_n\to x'$ 且 $x_n\to x''$. 若 $x'\neq x''$, 取 $\varepsilon=|x'-x''|/2>0$.
  2. 存在 $N$ 使 $n>N$ 时 $|x_n-x'|<\varepsilon$ 且 $|x_n-x''|<\varepsilon$.
  3. 三角不等式: $|x'-x''|\le|x'-x_n|+|x_n-x''|<2\varepsilon=|x'-x''|$, 矛盾. 故极限唯一.
- **来源**: `Lec/Lec05 chapter2 sequences part1 讲义.md` §1

### P2. 定理 2.2 (收敛 $\Rightarrow$ 有界)

- **陈述**: **假设** $(x_n)\to x$; **结论** $(x_n)$ 有界.
- **证明**:
  1. 取 $\varepsilon=1$, 存在 $N$ 使 $n>N$ 时 $|x_n-x|<1$, 即 $x-1<x_n<x+1$.
  2. 令 $M=\max\{|x_1|,\ldots,|x_N|,|x|+1\}$. 则对一切 $n$, $|x_n|\le M$.
- **来源**: 同上 §2

### P3. 定理 3.6 (夹逼, Squeeze theorem)

- **陈述**: **假设** $x_n\le y_n\le z_n$, $\lim x_n=\lim z_n=w$; **结论** $\lim y_n=w$.
- **证明**:
  1. 固定 $\varepsilon>0$. 存在 $N$ 使 $n>N$ 时 $|x_n-w|<\varepsilon$ 且 $|z_n-w|<\varepsilon$.
  2. 于是 $w-\varepsilon<x_n\le y_n\le z_n<w+\varepsilon$, 故 $|y_n-w|<\varepsilon$.
- **来源**: 同上 §3

### P4. 定理 4.3 (单调收敛定理, MCT)

- **陈述**: **假设** $(x_n)$ 单调; **结论** $(x_n)$ 收敛 $\iff$ 有界.
- **证明**:
  1. (递增有界 $\Rightarrow$ 收敛) 令 $s=\sup\{x_n\}$. 对 $\varepsilon>0$, 存在 $N$ 使 $x_N>s-\varepsilon$. 因递增, $n>N$ 时 $s-\varepsilon<x_n\le s$, 故 $|x_n-s|<\varepsilon$.
  2. (递减有界) 对偶论证, 极限为 $\inf\{x_n\}$.
  3. (收敛 $\Rightarrow$ 有界) 由 Thm 2.2.
- **来源**: 同上 §4

### P5. 定理 5.1 (几何序列 $r^n$)

- **陈述**: **结论** $0<r<1\Rightarrow r^n\to0$; $r>1\Rightarrow r^n$ 发散.
- **证明**:
  1. 若 $0<r<1$: $(r^n)$ 递减且下有界 $0$, 由 MCT 收敛到某 $L\ge 0$. 则 $L=\lim r^{n+1}=rL$, 故 $L(1-r)=0\Rightarrow L=0$.
  2. 若 $r>1$: 若 $r^n\to L$, 则同样 $L=rL\Rightarrow L=0$. 但 $r^n\ge r>1$, 不可能趋于 $0$. 故发散.
- **来源**: 同上 §5

### P6. 定理 5.2 ($n^{1/n}\to1$)

- **陈述**: **结论** $\lim_{n\to\infty} n^{1/n}=1$.
- **证明**:
  1. 令 $x_n=n^{1/n}-1\ge 0$ ($n\ge 1$). 目标证 $x_n\to 0$.
  2. 二项式: $(1+x_n)^n=n\ge \binom{n}{2}x_n^2=\frac{n(n-1)}{2}x_n^2$ (对 $n\ge 2$).
  3. 故 $x_n^2\le\frac{2}{n-1}\to 0$, 从而 $x_n\to 0$, 即 $n^{1/n}\to 1$.
- **来源**: 同上 §5

### P7. 定理 1.6 Part2 (子列同极限)

- **陈述**: **假设** $x_n\to x$; **结论** 任意子列 $(x_{n_k})\to x$.
- **证明**:
  1. 固定 $\varepsilon>0$, 取 $N$ 使 $n>N$ 时 $|x_n-x|<\varepsilon$.
  2. 因 $n_k\ge k$, 当 $k>N$ 时 $n_k>N$, 故 $|x_{n_k}-x|<\varepsilon$.
- **来源**: `Lec/Lec06 chapter2 sequences part2 讲义.md` §1

### P8. 命题 1.10 (两子列不同极限 $\Rightarrow$ 发散)

- **陈述**: **假设** 两子列极限 $L_1\neq L_2$; **结论** $(x_n)$ 发散.
- **证明**:
  1. 反证: 设 $x_n\to x$.
  2. 由 P7, 两子列皆应趋于 $x$, 故 $L_1=L_2=x$, 矛盾.
- **来源**: 同上 §1

### P9. 定理 2.1 (单调子列定理)

- **陈述**: **结论** 任意实数列有单调子列.
- **证明**:
  1. 称 $n$ 为峰, 若对一切 $m>n$ 有 $x_n\ge x_m$.
  2. 若有无穷多峰 $n_1<n_2<\cdots$, 则 $(x_{n_k})$ 递减.
  3. 若只有有限多峰, 取过最后一峰后的指标 $m_1$; 再归纳取 $m_{k+1}>m_k$ 使 $x_{m_{k+1}}>x_{m_k}$ (因 $m_k$ 非峰), 得严格递增子列.
- **来源**: 同上 §2

### P10. 定理 2.4 (Bolzano–Weierstrass)

- **陈述**: **假设** $(x_n)$ 有界; **结论** 存在收敛子列.
- **证明**:
  1. 由 Thm 2.1, 存在单调子列 $(x_{n_k})$.
  2. 该子列仍有界, 由 MCT 收敛.
- **来源**: 同上 §2

### P11. 定理 3.4 (收敛 $\Rightarrow$ Cauchy)

- **陈述**: **假设** $x_n\to x$; **结论** $(x_n)$ 为 Cauchy 列.
- **证明**:
  1. 固定 $\varepsilon>0$, 取 $N$ 使 $n>N$ 时 $|x_n-x|<\varepsilon/2$.
  2. 若 $n,m>N$, 则 $|x_n-x_m|\le|x_n-x|+|x-x_m|<\varepsilon$.
- **来源**: 同上 §3

### P12. 引理 3.5 (Cauchy $\Rightarrow$ 有界)

- **陈述**: **假设** $(x_n)$ Cauchy; **结论** $(x_n)$ 有界.
- **证明**:
  1. 取 $\varepsilon=1$, 存在 $N$ 使 $n,m>N$ 时 $|x_n-x_m|<1$. 特取 $m=N+1$: $n>N$ 时 $|x_n-x_{N+1}|<1$.
  2. 令 $M=\max\{|x_1|,\ldots,|x_N|,|x_{N+1}|+1\}$. 则对一切 $n$, $|x_n|\le M$.
- **来源**: 同上 §3

### P13. 定理 3.6 (Cauchy $\Rightarrow$ 收敛, 完备性)

- **陈述**: **假设** $(x_n)$ Cauchy in $\mathbb{R}$; **结论** $(x_n)$ 收敛.
- **证明**:
  1. 由 Lem 3.5, $(x_n)$ 有界; 由 BW 存在收敛子列 $x_{n_k}\to x^*$.
  2. 固定 $\varepsilon>0$. 取 $N$ 使 $n,m>N$ 时 $|x_n-x_m|<\varepsilon/2$, 且取 $k$ 使 $n_k>N$ 且 $|x_{n_k}-x^*|<\varepsilon/2$.
  3. 对 $n>N$: $|x_n-x^*|\le|x_n-x_{n_k}|+|x_{n_k}-x^*|<\varepsilon$. 故 $x_n\to x^*$.
- **来源**: 同上 §3

### P14. 定理 3.1 (极限代数, 概要)

- **陈述**: **假设** $\lim x_n=x$, $\lim y_n=y$; **结论** 和/差/积/常数倍极限为相应代数组合; 若 $x\ne0$ 则 $1/x_n\to1/x$.
- **证明**:
  1. (和) 用 $\varepsilon/2$ 拆分 $| (x_n+y_n)-(x+y) |$.
  2. (积) 先由收敛得 $(x_n)$ 有界 $|x_n|\le M$; 再估 $|x_ny_n-xy|\le M|y_n-y|+|y||x_n-x|$.
  3. (倒数) 因 $x\neq 0$, 尾段有 $|x_n|\ge|x|/2$, 故 $\bigl|\frac{1}{x_n}-\frac{1}{x}\bigr|=\frac{|x_n-x|}{|x_n||x|}\le\frac{2}{|x|^2}|x_n-x|$.
- **来源**: `Lec/Lec05 chapter2 sequences part1 讲义.md` §3

### P15. 定理 5.4 ($e$ 存在)

- **陈述**: **结论** $x_n=(1+1/n)^n$ 收敛 (记极限为 $e$).
- **证明**:
  1. 二项式:
     $$
     x_n=\sum_{k=0}^n\binom{n}{k}n^{-k}=2+\sum_{k=2}^n\frac{1}{k!}\prod_{j=1}^{k-1}\Bigl(1-\frac{j}{n}\Bigr)
     $$
     (约定 $k=0,1$ 两项分别为 $1$ 与 $1$). 同理
     $$
     x_{n+1}=2+\sum_{k=2}^{n+1}\frac{1}{k!}\prod_{j=1}^{k-1}\Bigl(1-\frac{j}{n+1}\Bigr).
     $$
  2. (递增) 对每个固定的 $2\le k\le n$ 及 $1\le j\le k-1$, 有 $1-j/(n+1)>1-j/n$, 故 $x_{n+1}$ 中对应 $k$ 的项严格大于 $x_n$ 中的项; 又 $x_{n+1}$ 多一项 $k=n+1$ 且为正. 因此 $x_{n+1}>x_n$.
  3. (上界) $0<1-j/n\le 1$, 故
     $$
     0<\frac{1}{k!}\prod_{j=1}^{k-1}\Bigl(1-\frac{j}{n}\Bigr)\le\frac{1}{k!}\le\frac{1}{2^{k-1}}\quad(k\ge 2).
     $$
     (因 $k!=2\cdot 3\cdots k\ge 2^{k-1}$.) 于是
     $$
     x_n\le 2+\sum_{k=2}^n\frac{1}{2^{k-1}}=2+\sum_{m=1}^{n-1}\frac{1}{2^m}<2+1=3.
     $$
  4. 由 MCT, 递增且有上界 $\Rightarrow$ $(x_n)$ 收敛. 记极限为 $e$.
- **来源**: `Lec/Lec05 chapter2 sequences part1 讲义.md` §5 (讲义为思路; 上为二项展开的完整写法)

### P16. 定理 2.1 Part3 (n-th 项检验)

- **陈述**: **假设** $\sum x_n$ 收敛; **结论** $x_n\to 0$.
- **证明**:
  1. 令 $s_n=\sum_{k=1}^n x_k\to s$, 并约定 $s_0=0$.
  2. 则 $x_n=s_n-s_{n-1}\to s-s=0$.
- **来源**: `Lec/Lec07 chapter2 sequences part3 讲义.md` §2

### P17. 定理 2.5 (非负项 $\Leftrightarrow$ 部分和有界)

- **陈述**: **假设** $x_n\ge 0$; **结论** $\sum x_n$ 收敛 $\Leftrightarrow$ $(s_n)$ 有界.
- **证明**:
  1. 因 $x_n\ge 0$, $(s_n)$ 递增.
  2. 由 MCT: $(s_n)$ 收敛 $\Leftrightarrow$ $(s_n)$ 有界. 而级数收敛即 $(s_n)$ 收敛.
- **来源**: 同上 §2

### P18. 定理 2.8 (比较检验)

- **陈述**: **假设** $0\le x_n\le y_n$; **结论** $\sum y$ 敛 $\Rightarrow$ $\sum x$ 敛; $\sum x$ 散 $\Rightarrow$ $\sum y$ 散.
- **证明**:
  1. 若 $\sum y_n$ 收敛, 则其部分和有界. 因 $0\le\sum_{k=1}^n x_k\le\sum_{k=1}^n y_k$, $(x$ 的部分和) 亦有界, 由 Thm 2.5 得 $\sum x_n$ 收敛.
  2. 第二断言是第一断言的逆否.
- **来源**: 同上 §2

### P19. 定理 2.11 (极限比较)

- **陈述**: **假设** $x_n,y_n>0$, $r=\lim x_n/y_n$; **结论** 见讲义 (a)(b).
- **证明**:
  1. 若 $r\in(0,\infty)$: 终有 $\frac{r}{2}y_n\le x_n\le 2r\,y_n$ (适当常数), 再由比较检验两者同敛散.
  2. 若 $r=0$ 且 $\sum y_n$ 收敛: 终有 $x_n\le y_n$, 故 $\sum x_n$ 收敛.
- **来源**: 同上 §2

### P20. 定理 3.3 (绝对 $\Rightarrow$ 收敛)

- **陈述**: **假设** $\sum |x_k|$ 收敛; **结论** $\sum x_k$ 收敛.
- **证明**:
  1. 注意 $0\le x_k+|x_k|\le 2|x_k|$, 故 $\sum(x_k+|x_k|)$ 收敛 (比较检验).
  2. 写 $x_k=(x_k+|x_k|)-|x_k|$, 两收敛级数之差仍收敛.
- **来源**: 同上 §3

### P21. 定理 3.7 (重排定理)

- **陈述**: **假设** 绝对收敛且和 $L$; **结论** 任意重排仍和为 $L$.
- **证明**:
  1. 绝对收敛 $\Rightarrow$ 尾部 $\sum_{k>m}|x_k|$ 可任意小.
  2. 对重排部分和 $t_n$, 取 $m$ 使原尾小, 再取 $N$ 使 $\{1,\ldots,m\}$ 的项都已出现在 $t_N$ 中.
  3. 对 $n>N$, $|t_n-L|$ 被原尾部控制, 故 $t_n\to L$.
- **来源**: 同上 §3

### P22. 定理 3.13 (交错级数判别)

- **陈述**: **假设** $x_n>0$ 递减 $\to 0$; **结论** $\sum (-1)^{n+1}x_n$ 收敛.
- **证明**:
  1. 偶部分和: $s_{2k}=(x_1-x_2)+\cdots+(x_{2k-1}-x_{2k})$ 递增 (因递减), 且 $s_{2k}\le x_1$, 故由 MCT 收敛到某 $s$.
  2. 奇部分和: $s_{2k+1}=s_{2k}+x_{2k+1}\to s+0=s$ (因 $x_n\to 0$).
  3. 故全体部分和 $\to s$.
- **来源**: 同上 §3

### P23. 定理 3.16–3.17 (Root / Ratio)

- **陈述**: **结论** $r<1$ 绝对收敛; $r>1$ 发散; $r=1$ 无效.
- **证明**:
  1. (Root, $r<1$) 取 $r_0\in(r,1)$. 终有 $\sqrt[n]{|x_n|}<r_0$, 即 $|x_n|<r_0^n$. 与几何级数比较得绝对收敛.
  2. (Root, $r>1$) 终有 $\sqrt[n]{|x_n|}>1$, 故 $|x_n|>1$, 从而 $x_n\not\to 0$, 级数发散.
  3. (Ratio) 类似: $r<1$ 时终有 $|x_{n+1}|\le r_0|x_n|$ 并与几何比较; $r>1$ 时 $|x_n|$ 最终递增故不趋于 $0$.
  4. $r=1$ 时调和级数与 $1/n^2$ 说明检验无效.
- **来源**: 同上 §4

## 练习题

### 1. 连分数子列收敛

- **题目**: $(a_n)\in\mathbb{N}$, $x_n=[a_1;\ldots,a_n]$. 证 $(x_{2n})$, $(x_{2n-1})$ 收敛.
- **思路**: $p_n,q_n$ 递推; 差 $x_n-x_{n-1}=(-1)^{n-1}/(q_n q_{n-1})$; 有界; MCT.
- **来源**: A2 Q1(a) / `assignment/Assignment02 解答.md`

### 2. 全 1 连分数与 $\varphi$

- **题目**: $a_n\equiv1$. $(x_n)$ 是否收敛? 极限?
- **思路**: $x_n=F_{n+1}/F_n\to(1+\sqrt5)/2$; 奇偶子列同极限.
- **来源**: A2 Q1(b)

### 3. 聚点 $\Leftrightarrow$ $1/n$ 邻域

- **题目**: $x$ 为 $A$ 聚点 $\Leftrightarrow$ $\exists(x_n)\subset A$, $|x_n-x|<1/n$.
- **思路**: 对角子列 / 直接 $1/n\to0$.
- **来源**: A2 Q2(a)

### 4. $\max M$ 存在

- **题目**: $A$ 非空有界, $M$=聚点集. 证 $\max M$ 存在.
- **思路**: $M$ 有界非空闭; $\sup M\in M$.
- **来源**: A2 Q2(b)

### 5. $\varepsilon$-$N$ 基础

- **题目**: 证 $\lim 1/n=0$, $\lim 2/(n^2+2)=0$; $(-1)^n$ 发散.
- **思路**: 取 $N>1/\varepsilon$; 振荡.
- **来源**: Lec Part1 例 1.7

### 6. 极限唯一

- **题目**: 收敛列极限唯一 (Thm 1.6).
- **思路**: 两极限差 $<2\varepsilon$ 矛盾.
- **来源**: Lec Part1 §1

### 7. 收敛 $\Rightarrow$ 有界

- **题目**: 证收敛 $\Rightarrow$ 有界; 逆不成立.
- **思路**: $\varepsilon=1$ 邻域 + 有限项; $(-1)^n$.
- **来源**: Lec Part1 §2

### 8. 极限代数与夹逼

- **题目**: 和/积/倒数极限; 夹逼; $\sqrt{n+1}-\sqrt n\to0$.
- **思路**: $\varepsilon/2$; 有界乘积; 有理化.
- **来源**: Lec Part1 §3

### 9. MCT 与反例

- **题目**: 单调有界 $\Leftrightarrow$ 收敛; 无单调反例 $x_1=3$, $x_n=2-1/n$.
- **思路**: 递增极限 $=\sup\{x_n\}$.
- **来源**: Lec Part1 §4

### 10. $x_{n+1}=1+\sqrt{x_n-1}$

- **题目**: $1<x_1<2$, 求 $\lim x_n$.
- **思路**: 单调有界; $(L-1)^2=L-1\Rightarrow L=2$.
- **来源**: Lec Part1 例 4.5

### 11. $r^n$, $n^{1/n}$, $(1+1/n)^n$

- **题目**: 证 $\lim r^n$ ($0<r<1$), $\lim n^{1/n}=1$, $(1+1/n)^n\to e$.
- **思路**: MCT; 二项估; 单调有界.
- **来源**: Lec Part1 §5

### 12. $\lim a^{1/n}=1$

- **题目**: $a>1$, 证 $\lim a^{1/n}=1$.
- **思路**: MCT; 子列 $x_{2n}^2=x_n$ 得 $x^2=x$, $x=1$.
- **来源**: Lec Part2 例 1.7

### 13. 子列逆命题与单调

- **题目**: (1.8) 子列同极限 $\not\Rightarrow$ 收敛; (1.9) 单调 + 一收敛子列 $\Rightarrow$ 全列收敛.
- **思路**: 枚举 $\mathbb{Q}\cap[0,1]$; MCT.
- **来源**: Lec Part2 §1

### 14. $\lim(-1)^n x_n$

- **题目**: $x_n\ge0$ 收敛. 何时 $(-1)^n x_n$ 收敛?
- **思路**:  iff $\lim x_n=0$.
- **来源**: Lec Part2 例 1.11

### 15. 单调子列定理

- **题目**: 证任意实列有单调子列; peak 练习 2.2, 2.3.
- **思路**: 无穷峰递减; 有限峰构造递增.
- **来源**: Lec Part2 Thm 2.1

### 16. Bolzano-Weierstrass

- **题目**: 有界列有收敛子列.
- **思路**: 单调子列 + MCT; 或嵌套区间.
- **来源**: Lec Part2 Thm 2.4

### 17. 多极限点例 2.5

- **题目**: 构造有界列, 不同子列不同极限.
- **思路**: $1,1/2,1,2/3,\ldots$ 型分块.
- **来源**: Lec Part2

### 18. Cauchy 例 3.3

- **题目**: $(1/n)$ Cauchy; $(n+(-1)^n/n)$ 非 Cauchy.
- **思路**: $N>2/\varepsilon$; $n=N+1,m=N+5$, $\varepsilon=1$.
- **来源**: Lec Part2

### 19. Cauchy $\Leftrightarrow$ 收敛

- **题目**: 在 $\mathbb{R}$ 证 Cauchy 列收敛 (Thm 3.6).
- **思路**: Cauchy $\Rightarrow$ 有界 $\Rightarrow$ BW 子列 $\Rightarrow$ 全列同极限.
- **来源**: Lec Part2 §3

### 20. 交错阶乘和

- **题目**: $y_n=\sum_{k=1}^n(-1)^{k+1}/k!$, 证 Cauchy.
- **思路**: 尾部 $\le1/2^{n-1}$.
- **来源**: Lec Part2 例 3.7

### 21. 压缩列与 Fibonacci 比

- **题目**: 压缩列 $\Rightarrow$ Cauchy; $f_n/f_{n+1}\to(\sqrt5-1)/2$.
- **思路**: 几何级数估; $x_{n+1}=1/(1+x_n)$.
- **来源**: Lec Part2 Ex 3.9–3.10 (与 A2 Q1(b) 相关)

### 22. $[0,1]$ 有限开覆盖 (A3 Q1)

- **题目**: $[0,1]\subset\bigcup(x_n-\varepsilon_n,x_n+\varepsilon_n)$ $\Rightarrow$ 存在有限子覆盖.
- **思路**: 反证 + 二分嵌套 $I_j$ + Cauchy $(y_j)\to c$ + $I_N\subset$ 某开区间.
- **来源**: A3 Q1 / `assignment/Assignment03 解答.md`

### 23. 有理 Cauchy 不必收敛到有理 (A3 Q2)

- **题目**: 证或驳: 有理 Cauchy 列极限必有理.
- **思路**: 反例 $q_n=\lfloor 10^n\sqrt{2}\rfloor/10^n\to\sqrt{2}\notin\mathbb{Q}$.
- **来源**: A3 Q2

### 24. 几何级数与调和发散

- **题目**: $\sum r^k$ ($0<r<1$) 求和; 证 $\sum 1/n$ 发散.
- **思路**: 有限几何和; 分组 $s_{2^k-1}$.
- **来源**: Lec Part3 §1

### 25. n-th test 与逆命题

- **题目**: 收敛 $\Rightarrow x_n\to 0$; 逆不成立例.
- **思路**: $s_n-s_{n-1}$; 调和级数.
- **来源**: Lec Part3 Ex 2.3–2.4

### 26. 比较 / 极限比较

- **题目**: $\sum 1/(n^2+2n)$; $\sum 1/(n^3-n^2+1)$; Ex 2.9 望远镜.
- **思路**: 与 $1/n^2$, $1/n^3$ 比较; $1/(n(n-1))$ 裂项.
- **来源**: Lec Part3 §2

### 27. 绝对 / 条件 / AST

- **题目**: Ex 3.5, 3.14; 交错调和条件收敛; Ex 3.15 重排改和.
- **思路**: 绝对用比较; AST; 奇偶部分和.
- **来源**: Lec Part3 §3

### 28. Root / Ratio

- **题目**: $\sum (-1)^n/(2^n n)$; $\sum(1+1/n)^{n^2}$.
- **思路**: Ratio $\to 1/2$; Root $\to e>1$ 发散.
- **来源**: Lec Part3 Ex 3.19

### 29. Tut2 P1 — 求极限 (裂项 / 夹逼 / 多项和)

- **题目**: (a) $\sum_{k=1}^n 1/(k(k+1))\to1$; (b) $\sqrt[n]{1-1/n}\to1$; (c) $\sum_{k=0}^n 1/(n+k)^2\to0$; (d) $\sum_{k=1}^n 1/\sqrt{n^2+k}\to1$.
- **思路**: 望远镜; 夹逼; 项数×上下界. **(d) 官方 sol 误写极限 0, 正确为 1**.
- **来源**: `tut/Tut02` (+ sol)

### 30. Tut2 P2 — $\sqrt[n]{\sum a_i^n}\to\max a_i$

- **题目**: $a_i>0$ 时证极限为最大值.
- **思路**: $A\le\sqrt[n]{\sum a_i^n}\le A\sqrt[n]{m}$.
- **来源**: Tut2

### 31. Tut2 P3 — 零序列 × 有界; $L\neq0$ 时无结论

- **题目**: (a) $a_n\to0$ + $\{b_n\}$ 有界 $\Rightarrow a_nb_n\to0$; (b) $a_n\to L\neq0$ 时无法判定 $a_nb_n$ 收敛性.
- **思路**: $|a_nb_n|\le M|a_n|$; 常数与 $(-1)^n$ 反例.
- **来源**: Tut2

### 32. Tut2 P4 — 递推 $x_{n+1}=1/(x_n+2)$

- **题目**: $x_1=\sqrt2$; 证收敛并求极限 $\sqrt2-1$.
- **思路**: 奇偶子列 + MCT; 不动点 $L=1/(L+2)$.
- **来源**: Tut2

### 33. Tut2 P5–P6 — 比值判零; $\sum p!/n!$; $(n+1)^\alpha-n^\alpha$

- **题目**: $\frac{a_n}{a_{n+1}}\to l>1\Rightarrow a_n\to0$; $\frac{n^2}{3^n}\to0$; $\sum_{p=1}^n p!/n!\to1$; $0<\alpha<1$ 时 $(n+1)^\alpha-n^\alpha\to0$.
- **思路**: 几何衰减; 主导末项; 夹逼 $n^{\alpha-1}$.
- **来源**: Tut2


### 34. Tut3 Q1–Q2 — 子列极限集; 有界+唯一子列极限 ⇒ 收敛

- **题目**: $x_n=\cos(n\pi/2)+1/n$ 的子列极限; 有界且收敛子列皆 → $L$ ⇒ 全列 → $L$.
- **思路**: 模 4 残类; 反证 + BW.
- **来源**: `tut/Tut03 sol`

### 35. Tut3 Q3–Q6 — Cauchy vs 相邻差; 级数比较/AST/Ratio·Root

- **题目**: $\sum 1/k^2$ 型步长 ⇒ Cauchy; $\sqrt n$ 反例; 比较/通项; 条件收敛与加括号; Ratio inconclusive 但 Root 收敛.
- **思路**: 望远镜上界; AST+$p$-级数; 奇偶比值.
- **来源**: Tut3

### 36. Tut4 — 比较, 求和, 交错, 凝聚

- **题目**: (1) $\sum 1/n^{1+1/n}$ 发散; (2) 极限比较 (a–d); (3) $\sum (n+1)^2/n!=5e$; (4) $\sum a_n$ 收敛 $\Rightarrow\sum\cos a_n$ 发散, 绝对收敛 $\Rightarrow\sum\sin a_n$ 绝对收敛; (5) $1/(n+\sqrt n)$ 条件收敛, $n/(n+\sqrt n)$ 发散; (6) Cauchy 凝聚 $\Leftrightarrow$, 以及 $p$-级数 $\Leftrightarrow p>1$.
- **思路**: $2^n>n\Rightarrow n^{1/n}<2$, 再与 $1/(2n)$ 比较; 极限比较夹在两个正倍数之间; $(n+1)^2=n(n-1)+3n+1$ 拆成三个指数级数; $|\sin x|\le|x|$; 通项不趋于 $0$; 凝聚用 $2^{n-1}$ 长的递减块与部分和有界.
- **来源**: `tut/Tut04.pdf`; 完整证明见 `tut/Tut04 解答.md`

### 37. Review1 / Test01 practice — 备考卷

- **题目**: Review Session 1 P1–8; Practice Test MCQ+长题 (量词/有序域/sup(cS)/级数).
- **思路**: 见 `exercise/Exercise02 review1 worksheet 题目理解` 与 `test&quiz/Test01 practice 题目理解`.
- **来源**: 2026-10-02 入库

---

## Bartle §3 (Sequences) extra exercises — 官方解答

### 38. Bartle §3.1 Ex 2 — 由前几项写通项

- **题目**: 设下列数列按所示「自然规律」延续, 写出第 $n$ 项:
  (a) $5,7,9,11,\ldots$; (b) $\tfrac12,-\tfrac14,\tfrac18,-\tfrac1{16},\ldots$; (c) $\tfrac12,\tfrac23,\tfrac34,\tfrac45,\ldots$; (d) $1,4,9,16,\ldots$.
- **解答**:
  1. (a) 首项 $5$, 公差 $2$: $x_n=2n+3$.
  2. (b) 绝对值为 $1/2^n$, 符号正负交替 (首项为正): $x_n=\dfrac{(-1)^{n+1}}{2^n}$.
  3. (c) 第 $n$ 项分子 $n$、分母 $n+1$: $x_n=\dfrac{n}{n+1}$.
  4. (d) 完全平方: $x_n=n^2$.
- **来源**: `exercise/Exercise05 extra exercises bartle sec3 solutions.pdf` §3.1 Ex 2

### 39. Bartle §3.1 Ex 5 — 用定义证四个极限

- **题目**: 用 $\varepsilon$-$N$ 定义证明: (a) $\lim\dfrac{n}{n^2+1}=0$; (b) $\lim\dfrac{2n}{n+1}=2$; (c) $\lim\dfrac{3n+1}{2n+5}=\dfrac32$; (d) $\lim\dfrac{n^2-1}{2n^2+3}=\dfrac12$.
- **解答**:
  1. (a) 对 $n\in\mathbb{N}$, $\Bigl|\dfrac{n}{n^2+1}-0\Bigr|=\dfrac{n}{n^2+1}<\dfrac{n}{n^2}=\dfrac1n$. 任给 $\varepsilon>0$, 由 Archimedes 取 $K\in\mathbb{N}$, $K>1/\varepsilon$. 则 $n\ge K$ 时 $\Bigl|\dfrac{n}{n^2+1}\Bigr|<\dfrac1n\le\dfrac1K<\varepsilon$.
  2. (b) $\Bigl|\dfrac{2n}{n+1}-2\Bigr|=\Bigl|\dfrac{2n-2(n+1)}{n+1}\Bigr|=\dfrac{2}{n+1}<\dfrac2n$. 取 $K>2/\varepsilon$, 则 $n\ge K$ 时该式 $<\dfrac2n\le\dfrac2K<\varepsilon$.
  3. (c) $\Bigl|\dfrac{3n+1}{2n+5}-\dfrac32\Bigr|=\Bigl|\dfrac{2(3n+1)-3(2n+5)}{2(2n+5)}\Bigr|=\dfrac{13}{2(2n+5)}<\dfrac{13}{4n}$. 取 $K>13/(4\varepsilon)$, 则 $n\ge K$ 时该式 $<\dfrac{13}{4n}\le\dfrac{13}{4K}<\varepsilon$.
  4. (d) $\Bigl|\dfrac{n^2-1}{2n^2+3}-\dfrac12\Bigr|=\Bigl|\dfrac{2(n^2-1)-(2n^2+3)}{2(2n^2+3)}\Bigr|=\dfrac{5}{2(2n^2+3)}<\dfrac{5}{4n^2}\le\dfrac{5}{4n}$. 取 $K>5/(4\varepsilon)$, 则 $n\ge K$ 时该式 $<\varepsilon$.
  5. 四题同一套路: 先做代数化简把差压成 $C/n$, 再由 Archimedes 取 $K>C/\varepsilon$ (即 $N=\lceil C/\varepsilon\rceil$).
- **来源**: 同上 §3.1 Ex 5

### 40. Bartle §3.1 Ex 7 — $1/\ln(n+1)\to0$ 与具体的 $K(\varepsilon)$

- **题目**: $x_n:=1/\ln(n+1)$, $n\in\mathbb{N}$. (a) 用极限定义证 $\lim(x_n)=0$; (b) 对 (i) $\varepsilon=1/2$, (ii) $\varepsilon=1/10$ 各给出一个具体的 $K(\varepsilon)$.
- **解答**:
  1. (a) 任给 $\varepsilon>0$, 要求 $\Bigl|\dfrac{1}{\ln(n+1)}-0\Bigr|<\varepsilon$, 即 $\ln(n+1)>1/\varepsilon$, 即 $n>e^{1/\varepsilon}-1$ (用 $e^t$ 严格递增).
  2. (a) 由 Archimedes 取 $K\in\mathbb{N}$ 使 $K>e^{1/\varepsilon}-1$. 则 $n\ge K$ 时 $n+1\ge K+1>e^{1/\varepsilon}$, 故 $\ln(n+1)>1/\varepsilon$, 从而 $\Bigl|\dfrac{1}{\ln(n+1)}\Bigr|<\varepsilon$. 故 $\lim(x_n)=0$.
  3. (b) 由上一步, 任何满足 $K>e^{1/\varepsilon}-1$ 的自然数 $K$ 都可用. (i) $\varepsilon=1/2$: $e^2-1\approx6.389$, 故 $K=7$ 可用. (ii) $\varepsilon=1/10$: $e^{10}-1\approx22025.5$, 故 $K=22026$ 可用.
- **来源**: 同上 §3.1 Ex 7

### 41. Bartle §3.1 Ex 8 — $\lim x_n=0\iff\lim|x_n|=0$

- **题目**: 证明 $\lim(x_n)=0$ 当且仅当 $\lim(|x_n|)=0$; 并举一例说明 $(|x_n|)$ 收敛不必推出 $(x_n)$ 收敛.
- **解答**:
  1. 对每个 $n$ 有 $\bigl||x_n|-0\bigr|=|x_n|=|x_n-0|$. 故对任意 $\varepsilon>0$ 与任意 $n$, $|x_n-0|<\varepsilon\iff\bigl||x_n|-0\bigr|<\varepsilon$.
  2. 因此同一个 $K(\varepsilon)$ 同时适用于两个极限的定义: $\lim(x_n)=0$ 与 $\lim(|x_n|)=0$ 等价. (这是「两个命题有相同的 $\varepsilon$-$N$ 条件」型论证.)
  3. 反例: $x_n=(-1)^n$. 则 $|x_n|=1$ 恒成立, 故 $(|x_n|)$ 收敛到 $1$; 但 $(x_n)$ 在 $-1$ 与 $1$ 间振荡, 偶子列 $\to1$、奇子列 $\to-1$, 由两子列不同极限知其发散.
  4. 注意: 若 $\lim|x_n|=L\neq0$ 则只能得 $x_n$ 的两个可能极限 $\pm L$, 一般不能定出 $(x_n)$.
- **来源**: 同上 §3.1 Ex 8

### 42. Bartle §3.2 Ex 2 — 两个发散列, 和/积收敛

- **题目**: 给出两个发散数列 $X=(x_n)$, $Y=(y_n)$ 使 (a) $X+Y$ 收敛; (b) $XY$ 收敛.
- **解答**:
  1. (a) 取 $x_n=(-1)^n$, $y_n=(-1)^{n+1}$. 两者都发散 (在 $\pm1$ 间振荡, 奇偶子列极限不同). 但 $x_n+y_n=(-1)^n+(-1)^{n+1}=0$ 对所有 $n$, 故 $X+Y$ 收敛 (到 $0$).
  2. (b) 取 $x_n=y_n=(-1)^n$. 两者都发散, 但 $x_ny_n=(-1)^{2n}=1$ 对所有 $n$, 故 $XY$ 收敛 (到 $1$).
  3. 说明极限代数定理的**逆**不成立: 由 $X+Y$ (或 $XY$) 收敛不能分别推出 $X$、$Y$ 收敛; 但若**已知其中一个**收敛, 则可以 (见下两题).
- **来源**: 同上 §3.2 Ex 2

### 43. Bartle §3.2 Ex 3 — $X$ 与 $X+Y$ 收敛 $\Rightarrow$ $Y$ 收敛

- **题目**: 设 $X$, $X+Y$ 都收敛. 证明 $Y$ 收敛.
- **解答**:
  1. 把 $Y$ 写成两个收敛列之差: $Y=(X+Y)-X$, 即 $y_n=(x_n+y_n)-x_n$.
  2. 由极限的差法则 (Thm 3.1), 两收敛列之差收敛, 且
     $$
     \lim(y_n)=\lim(x_n+y_n)-\lim(x_n).
     $$
  3. 故 $Y$ 收敛. (与上一题 (a) 对比: 这里**已知** $X$ 收敛, 结论才成立.)
- **来源**: 同上 §3.2 Ex 3

### 44. Bartle §3.2 Ex 4 — $X\to x\neq0$ 且 $XY$ 收敛 $\Rightarrow$ $Y$ 收敛

- **题目**: 设 $(x_n)$ 收敛到 $x\neq0$ 且 $(x_ny_n)$ 收敛. 证明 $(y_n)$ 收敛.
- **解答**:
  1. 取 $\varepsilon=|x|/2>0$. 由 $x_n\to x$ 存在 $N_0$ 使 $n\ge N_0$ 时 $|x_n-x|<|x|/2$. 由三角不等式 $|x_n|\ge|x|-|x_n-x|>|x|/2>0$, 故 $n\ge N_0$ 时 $x_n\neq0$.
  2. 对 $n\ge N_0$ 可写 $y_n=\dfrac{x_ny_n}{x_n}$.
  3. 记 $w=\lim(x_ny_n)$ (存在). 由 $x_n\to x\neq0$, $x_ny_n\to w$, 且 $n\ge N_0$ 时 $x_n\neq0$, 商法则给出
     $$
     \lim(y_n)=\lim\frac{x_ny_n}{x_n}=\frac{w}{x}.
     $$
  4. 故 $(y_n)$ 收敛到 $w/x$. 尾段以外的有限项不影响收敛性.
- **来源**: 同上 §3.2 Ex 4

### 45. Bartle §3.2 Ex 22 — 与收敛列逐项靠近的列也收敛

- **题目**: 设 $(x_n)$ 收敛, 且 $(y_n)$ 满足: 对任意 $\varepsilon>0$ 存在 $M$ 使 $n\ge M$ 时 $|x_n-y_n|<\varepsilon$. 问 $(y_n)$ 是否必收敛?
- **解答**:
  1. 是. 记 $x=\lim(x_n)$.
  2. 任给 $\varepsilon>0$. 对 $(y_n)$ 用假设 (取 $\varepsilon/2$), 得 $M_1$ 使 $n\ge M_1$ 时 $|x_n-y_n|<\varepsilon/2$.
  3. 由 $x_n\to x$ 存在 $M_2$ 使 $n\ge M_2$ 时 $|x_n-x|<\varepsilon/2$.
  4. 令 $M^*=\max\{M_1,M_2\}$. 则 $n\ge M^*$ 时
     $$
     |y_n-x|\le|y_n-x_n|+|x_n-x|<\frac\varepsilon2+\frac\varepsilon2=\varepsilon .
     $$
  5. 故 $(y_n)$ 收敛且 $\lim(y_n)=\lim(x_n)=x$. (注意假设只要求 $|x_n-y_n|$ **终归**任意小, 不要求 $y_n$ 本身有界或单调, 这已足够.)
- **来源**: 同上 §3.2 Ex 22

### 46. Bartle §3.3 Ex 5 — $y_{n+1}=\sqrt{p+y_n}$

- **题目**: 设 $p>0$, $y_1:=\sqrt p$, $y_{n+1}:=\sqrt{p+y_n}$. 证明 $(y_n)$ 收敛并求极限. (提示: $1+2\sqrt p$ 是一个上界.)
- **解答**:
  1. 令 $B:=1+2\sqrt p$. 先用归纳证 $0<y_n\le B$. $n=1$: $y_1=\sqrt p\le1+2\sqrt p=B$. 设 $y_n\le B$, 则
     $$
     y_{n+1}=\sqrt{p+y_n}\le\sqrt{p+B}=\sqrt{p+1+2\sqrt p}=\sqrt{(\sqrt p+1)^2}=\sqrt p+1\le1+2\sqrt p=B,
     $$
     末步用 $\sqrt p\ge0$. 又 $y_1>0$ 且 $y_{n+1}>0$ 显然. 故 $0<y_n\le B$ 对一切 $n$.
  2. 再证递增: $y_2=\sqrt{p+\sqrt p}>\sqrt p=y_1$ (因 $p>0$). 设 $y_n>y_{n-1}$, 则 $t\mapsto\sqrt{p+t}$ 在 $t>-p$ 上严格递增, 故 $y_{n+1}=\sqrt{p+y_n}>\sqrt{p+y_{n-1}}=y_n$. 由归纳, $(y_n)$ 严格递增.
  3. 递增且以 $B$ 为上界, 由单调收敛定理 (MCT) $(y_n)$ 收敛. 记 $L=\lim y_n$. 因 $y_n\ge y_1=\sqrt p>0$, 有 $L\ge\sqrt p>0$.
  4. 在递推式两边取极限 (根号连续): $L=\sqrt{p+L}$, 即 $L^2=p+L$, 或 $L^2-L-p=0$. 解得 $L=\dfrac{1\pm\sqrt{1+4p}}{2}$; 因 $L>0$ 取 $+$ 号:
     $$
     L=\frac{1+\sqrt{1+4p}}{2}.
     $$
- **来源**: 同上 §3.3 Ex 5

### 47. Bartle §3.3 Ex 9 — 用 $A$ 中递增列逼近 $\sup A$

- **题目**: 设 $A\subseteq\mathbb{R}$ 无限、有上界, $u:=\sup A$. 证明存在递增列 $(x_n)$, $x_n\in A$, 使 $u=\lim(x_n)$.
- **解答**:
  1. 因 $u=\sup A$, 对每个 $n$, $u-1/n$ 不是 $A$ 的上界, 故存在 $a_n\in A$ 使
     $$
     u-\frac1n<a_n\le u .
     $$
  2. 递归构造: 令 $x_1:=a_1$; 已选 $x_1,\ldots,x_{n-1}\in A$ 后令 $x_n:=\max\{x_{n-1},a_n\}$.
  3. $x_n\in A$: 因 $x_n$ 或等于 $x_{n-1}\in A$, 或等于 $a_n\in A$. 又 $x_n\ge x_{n-1}$, 故 $(x_n)$ 递增.
  4. 由 $x_n\ge a_n>u-1/n$ 与 $x_n\le u$ (每个 $A$ 的元素 $\le u$) 得
     $$
     u-\frac1n<x_n\le u\qquad(n\in\mathbb{N}).
     $$
  5. 由夹逼定理 (Thm 3.6) $\lim(x_n)=u$. (若 $A$ 只假定无限, 还需 $A$ 非空; 此处 $u=\sup A$ 已含非空.)
- **来源**: 同上 §3.3 Ex 9

### 48. Bartle §3.3 Ex 10 — $y_n=\dfrac1{n+1}+\cdots+\dfrac1{2n}$

- **题目**: 讨论 $y_n:=\dfrac1{n+1}+\dfrac1{n+2}+\cdots+\dfrac1{2n}$ 的收敛性.
- **解答**:
  1. 有界: $y_n$ 是 $n$ 项之和, 每项介于 $\dfrac1{2n}$ 与 $\dfrac1{n+1}$ 之间, 故
     $$
     \frac12=n\cdot\frac1{2n}\le y_n\le n\cdot\frac1{n+1}<1 .
     $$
  2. 单调: 直接相减, 中间项全部抵消,
     $$
     y_{n+1}-y_n=\frac1{2n+1}+\frac1{2n+2}-\frac1{n+1}=\frac1{2n+1}-\frac1{2n+2}=\frac1{(2n+1)(2n+2)}>0 .
     $$
     故 $(y_n)$ 严格递增.
  3. 递增且有上界 $1$, 由 MCT $(y_n)$ 收敛. (其极限为 $\ln2$, 需积分或调和级数渐近式, 超出本题要求.)
- **来源**: 同上 §3.3 Ex 10

### 49. Bartle §3.3 Ex 12(d) — $(1-1/n)^n\to1/e$

- **题目**: 证明 $\bigl(1-\tfrac1n\bigr)^n$ 收敛并求极限.
- **解答**:
  1. 对 $n\ge2$ 改写: $\Bigl(1-\dfrac1n\Bigr)^n=\Bigl(\dfrac{n-1}{n}\Bigr)^n=\dfrac{1}{\bigl(\frac{n}{n-1}\bigr)^n}=\dfrac{1}{\bigl(1+\frac1{n-1}\bigr)^n}$.
  2. 拆指数: $\bigl(1+\frac1{n-1}\bigr)^n=\bigl(1+\frac1{n-1}\bigr)^{n-1}\bigl(1+\frac1{n-1}\bigr)$.
  3. 当 $n\to\infty$ 时 $\bigl(1+\frac1{n-1}\bigr)^{n-1}\to e$ (把 $m=n-1$ 换成标准形式) 且 $\bigl(1+\frac1{n-1}\bigr)\to1$, 故由乘积法则
     $$
     \Bigl(1+\frac1{n-1}\Bigr)^n\to e\cdot1=e .
     $$
  4. 该极限非零, 由商法则
     $$
     \Bigl(1-\frac1n\Bigr)^n=\frac{1}{\bigl(1+\frac1{n-1}\bigr)^n}\longrightarrow\frac1e .
     $$
- **来源**: 同上 §3.3 Ex 12(d)

### 50. Bartle §3.4 Ex 1 — 无界列有收敛子列

- **题目**: 给出一个无界列, 它仍有收敛子列.
- **解答**:
  1. 定义
     $$
     x_n:=\begin{cases}n,&n\text{ 偶},\\[2pt] 1/n,&n\text{ 奇}.\end{cases}
     $$
  2. $(x_n)$ 无界: 偶子列 $(x_{2k})=(2k)\to\infty$, 故 $(x_n)$ 无界.
  3. 但奇子列 $(x_{2k-1})=\bigl(\tfrac1{2k-1}\bigr)\to0$ 收敛. 故这是所需例子.
  4. 与 BW 定理 (Thm 2.4) 对照: BW 的假设是**有界**, 无界列只能保证「可能」有收敛子列, 不保证.
- **来源**: 同上 §3.4 Ex 1

### 51. Bartle §3.4 Ex 2 — $0<c<1$ 时 $c^{1/n}\to1$

- **题目**: 仿 §3.4 例 3.4.3(b) 的方法证明: 若 $0<c<1$, 则 $\lim c^{1/n}=1$.
- **解答**:
  1. 令 $z_n:=c^{1/n}$. 因 $0<c<1$, 有 $0<z_n<1$ 对一切 $n$.
  2. 递增: $t\mapsto c^t$ 在 $\mathbb{R}$ 上严格递减 (底数 $0<c<1$), 而 $\dfrac1{n+1}<\dfrac1n$, 故 $z_{n+1}=c^{1/(n+1)}>c^{1/n}=z_n$. 于是 $(z_n)$ 递增且有上界 $1$.
  3. 由 MCT, $z:=\lim(z_n)$ 存在. 由「子列同极限」(Thm 3.4.2 / 题集 P7), $z=\lim(z_{2n})$.
  4. 关键关系 $z_{2n}=c^{1/(2n)}=\bigl(c^{1/n}\bigr)^{1/2}=z_n^{1/2}$. 由幂函数连续性 ($t\mapsto t^{1/2}$) 与极限代数,
     $$
     z=\lim(z_{2n})=\lim\bigl(z_n^{1/2}\bigr)=\bigl(\lim z_n\bigr)^{1/2}=z^{1/2}.
     $$
  5. 故 $z^2=z$, 即 $z=0$ 或 $z=1$. 排除 $0$: 因 $0<c<1$ 且 $1/n\le1$, 由 $t\mapsto c^t$ 递减得 $z_n=c^{1/n}\ge c^1=c>0$ 对一切 $n$, 极限保序给出 $z\ge c>0$. 故 $z=1$.
  6. 合并: $\lim c^{1/n}=1$ for $0<c<1$. 与第 12 题 ($a>1$ 时 $a^{1/n}\to1$) 合起来, 对一切 $a>0$ 有 $a^{1/n}\to1$.
- **来源**: 同上 §3.4 Ex 2

### 52. Bartle §3.4 Ex 4 — 用子列证明两个列发散

- **题目**: 证明下列列发散: (a) $\bigl(1-(-1)^n+1/n\bigr)$; (b) $\bigl(\sin(n\pi/4)\bigr)$.
- **解答**:
  1. (a) 令 $x_n=1-(-1)^n+1/n$. 取 $n=2k$: $(-1)^n=1$, 故 $x_{2k}=1-1+\dfrac1{2k}=\dfrac1{2k}\to0$.
  2. (a) 取 $n=2k-1$: $(-1)^n=-1$, 故 $x_{2k-1}=1+1+\dfrac1{2k-1}=2+\dfrac1{2k-1}\to2$.
  3. (a) 两个子列极限 $0\neq2$, 由「两子列不同极限 $\Rightarrow$ 发散」(命题 1.10 / 题集 P8), $(x_n)$ 发散.
  4. (b) 令 $x_n=\sin\dfrac{n\pi}{4}$. 取 $n=8k+2$: $x_{8k+2}=\sin\bigl(2k\pi+\frac\pi2\bigr)=\sin\frac\pi2=1$, 该子列恒为 $1$, 收敛到 $1$.
  5. (b) 取 $n=8k+4$: $x_{8k+4}=\sin(2k\pi+\pi)=\sin\pi=0$, 该子列恒为 $0$, 收敛到 $0$.
  6. (b) $1\neq0$, 故 $(x_n)$ 发散. (更一般: $(n\pi/4)$ 模 $2\pi$ 的四个残类给出 $\pm\frac{\sqrt2}2,\pm1,0$ 五个值.)
- **来源**: 同上 §3.4 Ex 4

### 53. Bartle §3.4 Ex 10 — 上极限的序列刻画

- **题目**: 设 $(x_n)$ 有界, 对每个 $n$ 令 $s_n:=\sup\{x_k:k\ge n\}$, $S:=\inf\{s_n\}$. 证明存在 $(x_n)$ 的子列收敛到 $S$.
- **解答**:
  1. 由 $(x_n)$ 有界, 每个集合 $\{x_k:k\ge n\}$ 有上界, 故 $s_n$ 有定义. $n$ 增大时集合缩小, 故 $(s_n)$ 递减; 又 $(x_n)$ 有下界给出 $(s_n)$ 有下界.
  2. 由 MCT (递减有下界), $s_n\to S=\inf\{s_n\}$.
  3. 递归构造. 因 $s_n\to S$, 存在 $m_1$ 使 $S\le s_{m_1}\le S+1$. 又 $s_{m_1}=\sup\{x_k:k\ge m_1\}$, 取 $k_1\ge m_1$ 使 $s_{m_1}-1\le x_{k_1}\le s_{m_1}$.
  4. 归纳步: 已选 $m_1<\cdots<m_{n-1}$ 与 $k_1<\cdots<k_{n-1}$, 取 $m_n>m_{n-1}$ 使 $S\le s_{m_n}<S+1/n$; 再取 $k_n\ge m_n$, $k_n>k_{n-1}$, 使 $s_{m_n}-1/n<x_{k_n}\le s_{m_n}$.
  5. 则 $(x_{k_n})$ 是子列, 且 $|x_{k_n}-S|\le\max\{1/n,\,s_{m_n}-S\}<2/n$. 故 $x_{k_n}\to S$.
  6. 这正是 $\limsup x_n=S$ 的构造性证明: $\limsup$ 是一个子列极限, 且是最大的聚点.
- **来源**: 同上 §3.4 Ex 10

### 54. Bartle §3.4 Ex 14 — $\sup$ 不是项时被子列逼近

- **题目**: 设 $(x_n)$ 有界, $s:=\sup\{x_n:n\in\mathbb{N}\}$. 若 $s\notin\{x_n:n\in\mathbb{N}\}$, 证明存在子列收敛到 $s$.
- **解答**:
  1. 先证: 对每个 $k\in\mathbb{N}$, 集合 $N_k:=\{n\in\mathbb{N}:x_n>s-1/k\}$ 无限.
  2. 反设某 $N_{k_0}$ 有限. 因 $s$ 不是任何 $x_n$, 每个 $x_n<s$; 有限集 $\{x_n:n\in N_{k_0}\}$ 有最大元 $m<s$. 对 $n\notin N_{k_0}$ 有 $x_n\le s-1/k_0<s$.
  3. 于是 $\sup\{x_n:n\in\mathbb{N}\}\le\max\{m,\,s-1/k_0\}<s$, 与 $s=\sup\{x_n\}$ 矛盾. 故每个 $N_k$ 无限.
  4. 递归取子列: $N_1$ 无限, 取 $n_1\in N_1$. 已取 $n_1<\cdots<n_{k-1}$ 后, 因 $N_k$ 无限, 可取 $n_k\in N_k$ 且 $n_k>n_{k-1}$ (无限子集必含任意大的指标).
  5. 则 $x_{n_k}>s-1/k$. 又 $s$ 是上界且 $s\notin\{x_n\}$, 故 $x_{n_k}<s$. 于是
     $$
     s-\frac1k<x_{n_k}<s ,
     $$
     由夹逼定理 $x_{n_k}\to s$.
  6. $n_1<n_2<\cdots$ 故 $(x_{n_k})$ 是子列. 结论: 上确界即使不取到, 也是某个子列的极限.
- **来源**: 同上 §3.4 Ex 14

### 55. Bartle §3.5 Ex 2 — 直接用定义验证 Cauchy 列

- **题目**: 直接用定义证明下列是 Cauchy 列: (a) $\bigl(\dfrac{n+1}{n}\bigr)$; (b) $\bigl(1+\dfrac1{2!}+\cdots+\dfrac1{n!}\bigr)$.
- **解答**:
  1. (a) 令 $x_n=\dfrac{n+1}{n}=1+\dfrac1n$. 对 $n,m$: $|x_n-x_m|=\Bigl|\dfrac1n-\dfrac1m\Bigr|\le\dfrac1n+\dfrac1m$.
  2. (a) 任给 $\varepsilon>0$, 取 $K>2/\varepsilon$. 则 $n,m\ge K$ 时 $|x_n-x_m|\le\dfrac1n+\dfrac1m\le\dfrac2K<\varepsilon$. 故 $(x_n)$ 是 Cauchy 列.
  3. (b) 令 $x_n=1+\dfrac1{2!}+\cdots+\dfrac1{n!}$. 先证 $k!\ge2^{k-1}$ (归纳: $k=1$ 真; 若 $k!\ge2^{k-1}$ 则 $(k+1)!=(k+1)k!\ge2\cdot2^{k-1}=2^k$), 故 $\dfrac1{k!}\le\dfrac1{2^{k-1}}$.
  4. (b) 对 $m>n$,
     $$
     |x_m-x_n|=\sum_{j=n+1}^{m}\frac1{j!}\le\sum_{j=n+1}^{m}\frac1{2^{j-1}}<\sum_{j=n+1}^{\infty}\frac1{2^{j-1}}=\frac1{2^{n-1}} .
     $$
  5. (b) 任给 $\varepsilon>0$, 取 $K$ 使 $1/2^{K-1}<\varepsilon$. 则 $m>n\ge K$ 时 $|x_m-x_n|<\dfrac1{2^{n-1}}\le\dfrac1{2^{K-1}}<\varepsilon$; 由对称性 $n>m\ge K$ 同样成立, $n=m$ 时为 $0$. 故 $(x_n)$ 是 Cauchy 列 (极限为 $e$).
- **来源**: 同上 §3.5 Ex 2

### 56. Bartle §3.5 Ex 4 — Cauchy 列的和与积仍是 Cauchy 列

- **题目**: 直接用定义证明: 若 $(x_n)$, $(y_n)$ 是 Cauchy 列, 则 $(x_n+y_n)$ 与 $(x_ny_n)$ 也是 Cauchy 列.
- **解答**:
  1. 和: 任给 $\varepsilon>0$. 由 $(x_n)$ Cauchy 取 $N_1$ 使 $n,m\ge N_1$ 时 $|x_n-x_m|<\varepsilon/2$; 由 $(y_n)$ Cauchy 取 $N_2$ 使 $n,m\ge N_2$ 时 $|y_n-y_m|<\varepsilon/2$.
  2. 和: 令 $N=\max\{N_1,N_2\}$. 则 $n,m\ge N$ 时
     $$
     |(x_n+y_n)-(x_m+y_m)|\le|x_n-x_m|+|y_n-y_m|<\frac\varepsilon2+\frac\varepsilon2=\varepsilon .
     $$
     故 $(x_n+y_n)$ 是 Cauchy 列.
  3. 积: 先用「Cauchy 列必有界」(引理 3.5), 取 $M_1$ 使 $|x_n|\le M_1$, $M_2$ 使 $|y_n|\le M_2$ 对一切 $n$; 令 $M=\max\{M_1,M_2\}$ (若 $M=0$ 则两列恒为 $0$, 结论显然).
  4. 积: 取 $N_1$ 使 $n,m\ge N_1$ 时 $|x_n-x_m|<\varepsilon/(2M)$, $N_2$ 使 $n,m\ge N_2$ 时 $|y_n-y_m|<\varepsilon/(2M)$; 令 $N=\max\{N_1,N_2\}$.
  5. 积: 插入中间项
     $$
     |x_ny_n-x_my_m|=|x_n(y_n-y_m)+y_m(x_n-x_m)|\le|x_n||y_n-y_m|+|y_m||x_n-x_m|<M\cdot\frac\varepsilon{2M}+M\cdot\frac\varepsilon{2M}=\varepsilon .
     $$
     故 $(x_ny_n)$ 是 Cauchy 列.
  6. 对照: 若改用「收敛 $\Rightarrow$ Cauchy」再证, 需要先知道两列收敛 (即用完备性), 本题要求的是**纯定义**路径, 故积的估计必须先取有界性.
- **来源**: 同上 §3.5 Ex 4

### 57. Bartle §3.5 Ex 7 — 整数 Cauchy 列终归为常数

- **题目**: 设 $(x_n)$ 是 Cauchy 列且每个 $x_n$ 都是整数. 证明 $(x_n)$ 终归为常数 (ultimately constant).
- **解答**:
  1. 在 Cauchy 定义中取 $\varepsilon=1$: 存在 $N\in\mathbb{N}$ 使 $n,m\ge N$ 时 $|x_n-x_m|<1$.
  2. 对 $n,m\ge N$, $x_n-x_m$ 是整数且绝对值 $<1$, 故只能 $x_n-x_m=0$, 即 $x_n=x_m$.
  3. 特别地 $x_n=x_N$ 对一切 $n\ge N$. 故 $(x_n)$ 终归为常数 $x_N$.
  4. 推论: 整数 Cauchy 列必收敛, 极限是某个整数; 与「$\mathbb{Z}$ 在 $\mathbb{R}$ 中闭」一致.
- **来源**: 同上 §3.5 Ex 7

### 58. Bartle §3.7 Ex 3 — 部分分式与望远镜求和

- **题目**: 用部分分式证明: (a) $\sum_{n=0}^{\infty}\dfrac1{(n+1)(n+2)}=1$; (b) $\sum_{n=0}^{\infty}\dfrac1{(\alpha+n)(\alpha+n+1)}=\dfrac1\alpha$ ($\alpha>0$); (c) $\sum_{n=1}^{\infty}\dfrac1{n(n+1)(n+2)}=\dfrac14$.
- **解答**:
  1. (a) 部分分式: $\dfrac1{(n+1)(n+2)}=\dfrac1{n+1}-\dfrac1{n+2}$. 故
     $$
     \sum_{n=0}^{N}\frac1{(n+1)(n+2)}=\sum_{n=0}^{N}\Bigl(\frac1{n+1}-\frac1{n+2}\Bigr)=1-\frac1{N+2}\longrightarrow1 .
     $$
     相邻项抵消 (望远镜, telescoping), 只剩首项与末项.
  2. (b) 同理 $\dfrac1{(\alpha+n)(\alpha+n+1)}=\dfrac1{\alpha+n}-\dfrac1{\alpha+n+1}$, 故
     $$
     \sum_{n=0}^{N}\frac1{(\alpha+n)(\alpha+n+1)}=\frac1\alpha-\frac1{\alpha+N+1}\longrightarrow\frac1\alpha ,
     $$
     因 $\alpha>0$ 时 $\alpha+N+1\to\infty$, 故极限为正.
  3. (c) 令 $b_n:=\dfrac1{n(n+1)}$. 则
     $$
     b_n-b_{n+1}=\frac1{n(n+1)}-\frac1{(n+1)(n+2)}=\frac{(n+2)-n}{n(n+1)(n+2)}=\frac2{n(n+1)(n+2)} ,
     $$
     即 $\dfrac1{n(n+1)(n+2)}=\dfrac12(b_n-b_{n+1})$.
  4. (c) 于是部分和望远镜:
     $$
     \sum_{n=1}^{N}\frac1{n(n+1)(n+2)}=\frac12\sum_{n=1}^{N}(b_n-b_{n+1})=\frac12(b_1-b_{N+1})=\frac12\Bigl(\frac12-\frac1{(N+1)(N+2)}\Bigr)\longrightarrow\frac14 .
     $$
  5. 三题共同点: 通项是某个 $b_n-b_{n+1}$ 的常数倍, 部分和塌缩成首末两项; 这是级数求和里最可靠的手工方法.
- **来源**: 同上 §3.7 Ex 3

### 59. Bartle §3.7 Ex 9 — $\sum\cos n$ 发散, $\sum\cos n/n^2$ 收敛

- **题目**: (a) 证明 $\sum_{n=1}^{\infty}\cos n$ 发散; (b) 证明 $\sum_{n=1}^{\infty}\dfrac{\cos n}{n^2}$ 收敛.
- **解答**:
  1. (a) 由 $n$ 项检验 (题集 P16), 只需证 $\cos n\not\to0$.
  2. (a) 反设 $\cos n\to0$. 则子列 $(\cos 2n)$ 也应 $\to0$ (题集 P7). 但由倍角公式 $\cos(2n)=2\cos^2 n-1$, 连续性给出
     $$
     \cos(2n)\longrightarrow2\cdot0^2-1=-1,
     $$
     与 $\cos(2n)\to0$ 矛盾 ($-1\neq0$). 故 $\cos n\not\to0$, 级数 $\sum\cos n$ 发散.
  3. (b) 对一切 $n$, $\Bigl|\dfrac{\cos n}{n^2}\Bigr|\le\dfrac1{n^2}$, 而 $\sum\dfrac1{n^2}$ 收敛 ($p$-级数, $p=2>1$).
  4. (b) 由比较检验, $\sum\Bigl|\dfrac{\cos n}{n^2}\Bigr|$ 收敛, 即原级数绝对收敛; 再由「绝对 $\Rightarrow$ 收敛」(题集 P20) 得 $\sum\dfrac{\cos n}{n^2}$ 收敛.
- **来源**: 同上 §3.7 Ex 9

### 60. Bartle §3.7 Ex 12 — $\sum a_n$ 收敛 ($a_n>0$) 不推出 $\sum\sqrt{a_n}$ 收敛

- **题目**: 若 $\sum a_n$ ($a_n>0$) 收敛, 是否必有 $\sum\sqrt{a_n}$ 收敛? 证明或给反例.
- **解答**:
  1. 不一定. 反例: $a_n:=\dfrac1{n^2}>0$. 则 $\sum a_n=\sum\dfrac1{n^2}$ 收敛 ($p=2>1$).
  2. 但 $\sqrt{a_n}=\sqrt{1/n^2}=\dfrac1n$, 而 $\sum\dfrac1n$ 是调和级数, 发散.
  3. 故 $\sum a_n$ 收敛 (且 $a_n>0$) 不蕴含 $\sum\sqrt{a_n}$ 收敛.
  4. 对比: 反向的平方是成立的 —— 若 $a_n>0$ 且 $\sum a_n$ 收敛, 则 $a_n\to0$, 终有 $a_n<1$, 从而 $a_n^2<a_n$, 由比较检验 $\sum a_n^2$ 收敛 (Bartle §3.7 Ex 11). 关键差别是 $\sqrt{a_n}\gg a_n$ 而 $a_n^2\ll a_n$.
- **来源**: 同上 §3.7 Ex 12

---

## Bartle §9 (Infinite Series) extra exercises — 官方解答

> 注: Bartle 第 9 章讲**无穷级数** (9.1 绝对收敛, 9.2 绝对收敛判别, 9.3 非绝对收敛判别), 在本课对应 `Lec07 chapter2 sequences part3` (Ch2 Part 3), 故并入本章而非 Ch5.

### 61. Bartle §9.1 Ex 2 — 条件收敛 $\Rightarrow$ 正项部分与负项部分都发散

- **题目**: 证明: 若 $\sum a_n$ 条件收敛, 则由其正项组成的级数发散, 由其负项组成的级数也发散.
- **解答**:
  1. 条件收敛即 $\sum a_n$ 收敛但 $\sum|a_n|$ 发散. 定义正部与负部
     $$
     p_n:=\max\{a_n,0\}\ge0,\qquad q_n:=\max\{-a_n,0\}\ge0 ,
     $$
     即 $p_n$ 在 $a_n\ge0$ 时等于 $a_n$、否则为 $0$; $q_n$ 在 $a_n\le0$ 时等于 $-a_n$、否则为 $0$. 则
     $$
     a_n=p_n-q_n,\qquad |a_n|=p_n+q_n .
     $$
  2. 反设 $\sum p_n$ 收敛. 因 $\sum a_n$ 收敛, 而 $q_n=p_n-a_n$, 故 $\sum q_n=\sum p_n-\sum a_n$ 作为两个收敛级数之差收敛.
  3. 于是 $\sum|a_n|=\sum(p_n+q_n)=\sum p_n+\sum q_n$ 收敛 (两个收敛级数之和), 与 $\sum|a_n|$ 发散矛盾. 故 $\sum p_n$ 发散.
  4. 对称地 (用 $p_n=q_n+a_n$): 若 $\sum q_n$ 收敛, 则 $\sum p_n=\sum q_n+\sum a_n$ 收敛, 同样推出 $\sum|a_n|$ 收敛, 矛盾. 故 $\sum q_n$ 也发散.
  5. 因 $p_n,q_n\ge0$, 两级数的部分和递增; 非负项级数若发散则部分和 $\to+\infty$. 故正项级数发散到 $+\infty$, 负项级数 $\sum(-q_n)=-\sum q_n$ 发散到 $-\infty$.
- **来源**: `exercise/Exercise09 extra exercises bartle sec9 solutions.pdf` §9.1 Ex 2

### 62. Bartle §9.1 Ex 8 — 收敛级数的平方项级数可发散

- **题目**: 给出一个收敛级数 $\sum a_n$ 使 $\sum a_n^2$ 不收敛 (与 §3.7 Ex 11 对比).
- **解答**:
  1. 取 $a_n:=\dfrac{(-1)^n}{\sqrt n}$.
  2. 因 $\dfrac1{\sqrt n}$ 单调递减趋于 $0$, 由交错级数判别 (题集 P22) $\sum\dfrac{(-1)^n}{\sqrt n}$ 收敛.
  3. 但 $a_n^2=\dfrac1n$, 而 $\sum\dfrac1n$ 是调和级数, 发散. 故 $\sum a_n$ 收敛而 $\sum a_n^2$ 不收敛.
  4. 之所以可能, 是因为 $a_n$ 允许变号; 若 $a_n>0$ 且 $\sum a_n$ 收敛, 则终有 $a_n<1$, 从而 $a_n^2<a_n$, 由比较检验 $\sum a_n^2$ 必收敛 (§3.7 Ex 11).
- **来源**: 同上 §9.1 Ex 8

### 63. Bartle §9.2 Ex 4 — 比值判别两例

- **题目**: 讨论通项为 (a) $2^ne^{-n}$; (e) $n!\,e^{-n}$ 的级数的敛散性.
- **解答**:
  1. (a) 令 $a_n=2^ne^{-n}=(2/e)^n$. 由比值判别,
     $$
     \lim_{n\to\infty}\frac{a_{n+1}}{a_n}=\lim_{n\to\infty}\frac2e=\frac2e<1 ,
     $$
     故 $\sum 2^ne^{-n}$ 收敛. (其实它就是公比 $2/e<1$ 的几何级数.)
  2. (e) 令 $a_n=n!\,e^{-n}$. 则
     $$
     \frac{a_{n+1}}{a_n}=\frac{(n+1)!\,e^{-(n+1)}}{n!\,e^{-n}}=\frac{n+1}{e}\longrightarrow+\infty .
     $$
  3. (e) 该比值对一切大 $n$ 都大于 $1$, 故 $(a_n)$ 最终递增, 不可能趋于 $0$ (实际上 $a_n\to\infty$); 由 $n$ 项检验 $\sum n!\,e^{-n}$ 发散.
- **来源**: 同上 §9.2 Ex 4

### 64. Bartle §9.2 Ex 6 — $\sum(an+b)^{-p}$ 的敛散性

- **题目**: 设 $a,b>0$. 证明 $\sum(an+b)^{-p}$ 在 $p>1$ 时收敛, 在 $p\le1$ 时发散.
- **解答**:
  1. 令 $c_n:=(an+b)^{-p}$, $d_n:=n^{-p}$ (即 $p$-级数 $\sum n^{-p}$ 的通项, 它在 $p>1$ 时收敛、$p\le1$ 时发散).
  2. 计算极限比较的比值:
     $$
     \lim_{n\to\infty}\frac{c_n}{d_n}=\lim_{n\to\infty}\frac{n^p}{(an+b)^p}=\lim_{n\to\infty}\Bigl(\frac{n}{an+b}\Bigr)^p=\lim_{n\to\infty}\Bigl(\frac1{a+b/n}\Bigr)^p=\Bigl(\frac1a\Bigr)^p ,
     $$
     因 $a>0$ 该值有限且严格为正.
  3. 由极限比较检验, $\sum c_n$ 与 $\sum d_n$ 同敛散.
  4. 故 $\sum(an+b)^{-p}$ 在 $p>1$ 收敛, 在 $p\le1$ 发散, 与 $p$-级数完全一致 (平移与缩放不影响敛散性).
- **来源**: 同上 §9.2 Ex 6

### 65. Bartle §9.2 Ex 8 — Root 可用而 Ratio 失效的例子

- **题目**: 设 $0<a<1$, 考虑级数 $a^2+a+a^4+a^3+\cdots+a^{2n}+a^{2n-1}+\cdots$. 证明 Root 判别适用而 Ratio 判别不适用.
- **解答**:
  1. 通项为
     $$
     c_n=\begin{cases}a^{n+1},&n\text{ 奇},\\[2pt] a^{n-1},&n\text{ 偶},\end{cases}
     $$
     于是 $c_1=a^2,c_2=a,c_3=a^4,c_4=a^3,\ldots$, 与原式一致.
  2. Root: $n$ 奇时 $c_n^{1/n}=a^{(n+1)/n}$; $n$ 偶时 $c_n^{1/n}=a^{(n-1)/n}$. 两种情形指数 $(n\pm1)/n\to1$, 而 $t\mapsto a^t$ 连续, 故两个子列都收敛到 $a^1=a$. 于是
     $$
     \lim_{n\to\infty}c_n^{1/n}=a<1 ,
     $$
     由 Root 判别 $\sum c_n$ 收敛.
  3. Ratio: $n$ 奇时 $\dfrac{c_{n+1}}{c_n}=\dfrac{a^{n}}{a^{n+1}}=a^{-1}=\dfrac1a$; $n$ 偶时 $\dfrac{c_{n+1}}{c_n}=\dfrac{a^{n+2}}{a^{n-1}}=a^3$.
  4. 因 $0<a<1$, 这两个值不相等 ($1/a>1$ 而 $a^3<1$), 故 $\dfrac{c_{n+1}}{c_n}$ 在 $\dfrac1a$ 与 $a^3$ 间振荡, 极限不存在.
  5. 因此 Ratio 判别**无法应用** (它的前提是比值极限存在); 由 $\limsup=1/a>1$、$\liminf=a^3<1$ 可见任何「比值型」判据都失效. 这说明 Root 判别严格强于 Ratio 判别.
- **来源**: 同上 §9.2 Ex 8

### 66. Bartle §9.3 Ex 1 — 交错级数的收敛与绝对收敛

- **题目**: 判断下列级数的收敛性与绝对收敛性: (a) $\sum_{n=1}^{\infty}\dfrac{(-1)^{n+1}}{n^2+1}$; (c) $\sum_{n=1}^{\infty}\dfrac{(-1)^{n+1}n}{n+2}$.
- **解答**:
  1. (a) 令 $b_n=\dfrac1{n^2+1}$. 因 $n^2+1$ 递增, $(b_n)$ 递减且 $b_n\to0$, 由交错级数判别 $\sum\dfrac{(-1)^{n+1}}{n^2+1}$ 收敛.
  2. (a) 又 $\Bigl|\dfrac{(-1)^{n+1}}{n^2+1}\Bigr|=\dfrac1{n^2+1}<\dfrac1{n^2}$, 而 $\sum\dfrac1{n^2}$ 收敛 ($p=2>1$), 由比较检验 $\sum\Bigl|\dfrac{(-1)^{n+1}}{n^2+1}\Bigr|$ 收敛.
  3. (a) 故该级数**绝对收敛** (从而收敛).
  4. (c) 令 $a_n=(-1)^{n+1}\dfrac{n}{n+2}$. 因 $\dfrac{n}{n+2}=\dfrac1{1+2/n}\to1\neq0$, 有 $|a_n|\to1$, 故 $a_n\not\to0$.
  5. (c) 由 $n$ 项检验 (题集 P16) $\sum\dfrac{(-1)^{n+1}n}{n+2}$ **发散**.
- **来源**: 同上 §9.3 Ex 1

### 67. Bartle §9.3 Ex 8 — 条件收敛与发散的较难例子

- **题目**: 讨论通项为 (a) $(-1)^n\dfrac{n^n}{(n+1)^{n+1}}$; (c) $(-1)^n\dfrac{(n+1)^n}{n^n}$ 的级数.
- **解答**:
  1. (a) 令 $b_n=\dfrac{n^n}{(n+1)^{n+1}}=\dfrac1{n+1}\Bigl(\dfrac{n}{n+1}\Bigr)^n=\dfrac1{n+1}\Bigl(1-\dfrac1{n+1}\Bigr)^n$.
  2. (a) 求 $b_n$ 的极限: 因 $\Bigl(1-\dfrac1{n+1}\Bigr)^{n+1}\to e^{-1}$ 且 $\Bigl(1-\dfrac1{n+1}\Bigr)\to1$, 有
     $$
     \Bigl(1-\frac1{n+1}\Bigr)^n=\frac{\bigl(1-\frac1{n+1}\bigr)^{n+1}}{1-\frac1{n+1}}\longrightarrow e^{-1},
     $$
     故 $b_n=\dfrac1{n+1}\cdot(\to e^{-1})\to0$.
  3. (a) 单调性: 考虑 $f(x)=\dfrac{x^x}{(x+1)^{x+1}}$ ($x>0$). 则 $\ln f(x)=x\ln x-(x+1)\ln(x+1)$, 故
     $$
     \frac{f'(x)}{f(x)}=\ln x+1-\ln(x+1)-1=\ln\frac{x}{x+1}<0 ,
     $$
     即 $f$ 在 $(0,\infty)$ 严格递减, 于是 $(b_n)$ 严格递减. 由交错级数判别 $\sum(-1)^nb_n$ 收敛.
  4. (a) 绝对收敛性: 由极限比较 $\lim\dfrac{b_n}{1/n}=\dfrac1e\neq0$, 而 $\sum\dfrac1n$ 发散, 故 $\sum b_n$ 发散. 因此 $\sum(-1)^n\dfrac{n^n}{(n+1)^{n+1}}$ **条件收敛** (非绝对收敛).
  5. (c) 令 $c_n=\dfrac{(n+1)^n}{n^n}=\Bigl(1+\dfrac1n\Bigr)^n\to e$. 因 $c_n\to e\neq0$, 通项 $(-1)^nc_n$ 不趋于 $0$; 由 $n$ 项检验 $\sum(-1)^n\dfrac{(n+1)^n}{n^n}$ **发散**.
  6. 对照: (a) 的通项虽也形如 `比值', 但多一个 $1/(n+1)$ 因子, 使 $b_n\sim\dfrac1{en}$, 恰好落到发散边界的调和量级上, 靠交错才收敛.
- **来源**: 同上 §9.3 Ex 8

> **未登记**: Bartle §3.5 Ex 6 ($\sqrt n$ 满足 $|x_{n+p}-x_n|\to0$ 但非 Cauchy) 与本章第 35 条 (Tut3 Q3 的 $\sqrt n$ 反例) 是同一构造, 按要求不重复登记.

---

## Test 1 (Fall 2026) — 并入本课的题

### 68. Test 1 MCQ 1 — 绝对收敛 / 条件收敛

- **题目**: 判断:
  (I) 若级数绝对收敛, 则级数收敛;
  (II) $\sum_{n=1}^{\infty}\dfrac{(-1)^{n+1}n^2}{n^3+1}$ 条件收敛;
  (III) $\sum_{n=1}^{\infty}\dfrac{(-1)^n\sqrt n}{n+1}$ 条件收敛.
- **解答**:
  1. (I) 真. 若 $\sum|a_n|$ 收敛, 由 $0\le a_n+|a_n|\le2|a_n|$ 与比较检验得 $\sum(a_n+|a_n|)$ 收敛, 而 $a_n=(a_n+|a_n|)-|a_n|$ 是两个收敛级数之差, 故 $\sum a_n$ 收敛 (题集 P20).
  2. (II) 真. 令 $b_n=\dfrac{n^2}{n^3+1}$. 由 $f(x)=\dfrac{x^2}{x^3+1}$ 的导数
     $$
     f'(x)=\frac{2x(x^3+1)-x^2\cdot3x^2}{(x^3+1)^2}=\frac{x(2-x^3)}{(x^3+1)^2}<0\quad(x>2^{1/3}),
     $$
     故 $(b_n)$ 最终递减; 又 $b_n\to0$. 由交错级数判别级数收敛. 而 $b_n\sim\dfrac1n$, 由极限比较 $\sum b_n$ 发散 (调和级数). 故条件收敛.
  3. (III) 真. 令 $b_n=\dfrac{\sqrt n}{n+1}=\dfrac{1}{\sqrt n+1/\sqrt n}$. 仿上求导
     $$
     f(x)=\frac{x^{1/2}}{x+1}\ \Rightarrow\ f'(x)=\frac{\tfrac12x^{-1/2}(x+1)-x^{1/2}}{(x+1)^2}=\frac{x^{-1/2}(1-x)}{2(x+1)^2}<0\quad(x>1),
     $$
     故 $(b_n)$ 递减且 $b_n\to0$, 由交错级数判别收敛. 而 $b_n\sim\dfrac1{\sqrt n}$, 由极限比较 $\sum b_n$ 发散 ($p=1/2\le1$). 故条件收敛.
  4. 结论: (I)(II)(III) 全对, 选 **G**. (官方答案: 1 → G.)
- **来源**: `test&quiz/Test03 Test1 version A.pdf` Q1 (B 卷为 Q5) / `Test03 Test1 version A sol.pdf` (答案 G)

### 69. Test 1 MCQ 2 — Cauchy 列的定义与性质

- **题目**: 判断:
  (I) $(x_n)$ 是 Cauchy 列, 若对任意 $\epsilon>0$ 存在 $N\in\mathbb{N}$ 使 $n,m\ge N$ 时 $|x_n-x_m|<\epsilon$;
  (II) 每个收敛列都是 Cauchy 列;
  (III) 每个实数 Cauchy 列都收敛.
- **解答**:
  1. (I) 真. 这就是 Cauchy 列的定义 ($\forall\epsilon>0\ \exists N\ \forall n,m\ge N$).
  2. (II) 真. 设 $x_n\to x$. 任给 $\varepsilon>0$ 取 $N$ 使 $n\ge N$ 时 $|x_n-x|<\varepsilon/2$; 则 $n,m\ge N$ 时 $|x_n-x_m|\le|x_n-x|+|x-x_m|<\varepsilon$ (题集 P11).
  3. (III) 真. 这是 $\mathbb{R}$ 的完备性: Cauchy 列有界 (题集 P12), 由 BW 取收敛子列, 再用 Cauchy 条件把全列拉到同一极限 (题集 P13).
  4. 结论: 三项全对, 选 **G**. (官方答案: 2 → G.) 注意 (III) 是 $\mathbb{R}$ 的特权: 在 $\mathbb{Q}$ 中取 $\sqrt2$ 的十进制截断列, 它是 Cauchy 但在 $\mathbb{Q}$ 中不收敛 (题集第 23 条).
- **来源**: `test&quiz/Test03 Test1 version A.pdf` Q2 (B 卷为 Q1) / 同上 (答案 G)

### 70. Test 1 MCQ 3 — 有界 / 收敛 / 发散列的子列性质

- **题目**: 判断:
  (I) 任何有界列都有 Cauchy 子列;
  (II) 任何收敛列都有有界子列;
  (III) 任何发散列都有单调子列.
- **解答**:
  1. (I) 真. 有界列由 BW (题集 P10) 有收敛子列, 而收敛列是 Cauchy 列 (第 69 题 (II)), 故有 Cauchy 子列.
  2. (II) 真. 收敛列本身有界 (题集 P2), 其任何子列也有界; 特别地全列就是自己的一个有界子列.
  3. (III) 真. 单调子列定理 (题集 P9) 对**任意**实数列成立, 不要求收敛或有界: 峰指标无穷则取递减子列, 否则取严格递增子列.
  4. 结论: 三项全对, 选 **G**. (官方答案: 3 → G.) 易错点: (III) 常被误判, 因「发散」让人以为无结构; 但单调性只依赖项与项的比较, 与是否有极限无关.
- **来源**: `test&quiz/Test03 Test1 version A.pdf` Q3 (B 卷为 Q3) / 同上 (答案 G)

### 71. Test 1 Q6 — Newton 迭代 $x_{n+1}=\frac12(x_n+a/x_n)$

- **题目**: 设 $a>0$, $x_1=a$, $x_{n+1}=\dfrac12\Bigl(x_n+\dfrac{a}{x_n}\Bigr)$.
  (a) 证明 $x_n\ge\sqrt a$ 对一切 $n\ge2$;
  (b) 证明 $(x_n)$ 收敛并求其极限.
- **解答**:
  1. (a) $n=2$: 因 $x_1=a>0$, $x_2=\dfrac12\Bigl(a+\dfrac aa\Bigr)=\dfrac{a+1}{2}\ge\sqrt a$, 末步是 AM-GM (算术平均 $\ge$ 几何平均): $\dfrac{a+1}{2}\ge\sqrt{a\cdot1}=\sqrt a$.
  2. (a) 归纳步: 设 $x_n\ge\sqrt a>0$. 配方
     $$
     x_{n+1}=\frac12\Bigl(x_n+\frac{a}{x_n}\Bigr)=\frac12\Bigl(\sqrt{x_n}-\frac{\sqrt a}{\sqrt{x_n}}\Bigr)^2+\sqrt a\ \ge\ \sqrt a ,
     $$
     因平方项 $\ge0$. 由归纳, $x_n\ge\sqrt a>0$ 对一切 $n\ge2$.
  3. (b) 单调性: 对 $n\ge2$,
     $$
     x_{n+1}-x_n=\frac12\Bigl(x_n+\frac{a}{x_n}\Bigr)-x_n=\frac12\cdot\frac{a-x_n^2}{x_n}.
     $$
     由 (a) $x_n\ge\sqrt a$, 故 $a-x_n^2\le0$, 从而 $x_{n+1}-x_n\le0$: 数列从 $n=2$ 起递减.
  4. (b) 递减且以 $\sqrt a$ 为下界, 由 MCT $\lim_{n\to\infty}x_n=:L$ 存在.
  5. (b) 在递推式两边取极限 (注意 $x_n\ge\sqrt a>0$ 保证可除): $L=\dfrac12\Bigl(L+\dfrac aL\Bigr)$, 故 $2L^2=L^2+a$, 即 $L^2=a$. 又 $L\ge\sqrt a>0$, 故 $L=\sqrt a$.
  6. 注: 这就是求 $\sqrt a$ 的 Newton 法 (Babylonian method); 由 (a) 的配方还可读出误差递推 $x_{n+1}-\sqrt a=\dfrac{(x_n-\sqrt a)^2}{2x_n}$, 故收敛是二次的.
- **来源**: `test&quiz/Test03 Test1 version A.pdf` Q6 / `Test03 Test1 version A sol.pdf` (官方解答整理)

### 72. Test 1 Q7 — $(0,1)$ 不能由可数多个开区间覆盖出有限子覆盖

- **题目**: 设 $I_n=(a_n,b_n)$ ($n\in\mathbb{N}$) 为开区间, 且 $(0,1)\subseteq\bigcup_{n=1}^{\infty}I_n$. 证明或反驳: 存在有限个指标 $n_1,\ldots,n_k$ 使 $(0,1)\subseteq\bigcup_{i=1}^{k}I_{n_i}$.
- **解答**:
  1. 命题**为假** (即 $(0,1)$ 不是紧的). 反例:
     $$
     I_n=\Bigl(\frac1n,\,1\Bigr),\qquad n\in\mathbb{N}.
     $$
  2. 先验证它是覆盖: 任取 $x\in(0,1)$. 由 Archimedes 性质存在 $n\in\mathbb{N}$ 使 $\dfrac1n<x$. 于是 $x\in I_n$, 故 $x\in\bigcup_n I_n$. 即 $(0,1)\subseteq\bigcup_{n=1}^{\infty}I_n$.
  3. 再证无有限子覆盖: 反设有有限个 $n_1,\ldots,n_k$ 使 $(0,1)\subseteq\bigcup_{i=1}^k I_{n_i}$. 令 $M=\max\{n_1,\ldots,n_k\}$.
  4. 因每个 $n_i\le M$, 有 $\dfrac1{M+1}<\dfrac1{n_i}$, 即 $\dfrac1{M+1}\notin I_{n_i}=\Bigl(\dfrac1{n_i},1\Bigr)$ 对每个 $i$ 成立.
  5. 故 $\dfrac1{M+1}\notin\bigcup_{i=1}^k I_{n_i}$; 但 $\dfrac1{M+1}\in(0,1)$. 这与 $(0,1)\subseteq\bigcup_{i=1}^k I_{n_i}$ 矛盾.
  6. 故不存在有限子覆盖. 对照: 闭区间 $[0,1]$ **是**紧的 (A3 Q1 / 题集第 22 条), 差别就在端点 $0$: 有限覆盖论证需要把「靠近 $0$ 的点」也盖住, 而 $I_n$ 都漏掉 $0$ 附近的一小段.
- **来源**: `test&quiz/Test03 Test1 version A.pdf` Q7 / `Test03 Test1 version A sol.pdf` (官方解答整理)
