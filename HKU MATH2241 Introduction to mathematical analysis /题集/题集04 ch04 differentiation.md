# 题集 — Chapter 4 Differentiation

> 对齐: `Lec/Lec10 chapter4 differentiation 讲义.md`.
> 含: (1) 练习题: Bartle §6 (Differentiation) extra exercises 官方 Suggested Solutions (§6.1 导数与链式法则, §6.2 中值定理与应用).
> 说明: 本轮只并入 Bartle §6 的官方题解, 故暂无「课件证明」一节; 讲义中定理 (Fermat / Rolle / MVT / 链式法则 / 反函数定理) 的证明待后续按 Ch4 讲义补入.
> 最后更新: 2026-11-20

---

## 练习题 (Bartle §6 extra exercises, 官方解答)

### 1. Bartle §6.1 Ex 1 — 用定义求四个导数

- **题目**: 用导数定义求下列函数的导数: (a) $f(x):=x^3$ ($x\in\mathbb{R}$); (b) $g(x):=1/x$ ($x\neq0$); (c) $h(x):=\sqrt x$ ($x>0$); (d) $k(x):=1/\sqrt x$ ($x>0$).
- **解答**:
  1. (a) 对 $h\neq0$,
     $$
     \frac{f(x+h)-f(x)}{h}=\frac{(x+h)^3-x^3}{h}=\frac{3x^2h+3xh^2+h^3}{h}=3x^2+3xh+h^2\longrightarrow3x^2 .
     $$
     故 $f'(x)=3x^2$.
  2. (b) 设 $x\neq0$, $0<|h|<|x|$ (保证 $x+h\neq0$). 则
     $$
     \frac1h\Bigl(\frac1{x+h}-\frac1x\Bigr)=\frac1h\cdot\frac{x-(x+h)}{x(x+h)}=\frac{-1}{x(x+h)}\longrightarrow-\frac1{x^2} .
     $$
     故 $g'(x)=-1/x^2$.
  3. (c) 设 $x>0$, $0<|c|<x$. 分子有理化:
     $$
     \frac{\sqrt{x+c}-\sqrt x}{c}=\frac{(x+c)-x}{c\bigl(\sqrt{x+c}+\sqrt x\bigr)}=\frac1{\sqrt{x+c}+\sqrt x}\longrightarrow\frac1{2\sqrt x},
     $$
     用根号在 $x$ 处的连续性 (题集03 第 16 条). 故 $h'(x)=\dfrac1{2\sqrt x}$.
  4. (d) 设 $x>0$, $0<|h|<x$. 先通分再有理化:
     $$
     \frac1h\Bigl(\frac1{\sqrt{x+h}}-\frac1{\sqrt x}\Bigr)=\frac{\sqrt x-\sqrt{x+h}}{h\sqrt x\sqrt{x+h}}=\frac{x-(x+h)}{h\sqrt x\sqrt{x+h}\bigl(\sqrt x+\sqrt{x+h}\bigr)},
     $$
     约去 $h$ 得 $-\dfrac1{\sqrt x\sqrt{x+h}\bigl(\sqrt x+\sqrt{x+h}\bigr)}\to-\dfrac1{\sqrt x\cdot\sqrt x\cdot2\sqrt x}=-\dfrac1{2x\sqrt x}$.
  5. 故 $k'(x)=-\dfrac1{2x\sqrt x}$. 四个结果与讲义 §1.3 的常用导数表一致.
- **来源**: `exercise/Exercise08 extra exercises bartle sec6 solutions.pdf` §6.1 Ex 1

### 2. Bartle §6.1 Ex 2 — $x^{1/3}$ 在 $0$ 处不可微

- **题目**: 证明 $f(x):=x^{1/3}$ ($x\in\mathbb{R}$) 在 $x=0$ 处不可微.
- **解答**:
  1. 对 $h\neq0$,
     $$
     \frac{f(h)-f(0)}{h}=\frac{h^{1/3}}{h}=\frac1{h^{2/3}}=\frac1{\bigl(h^{1/3}\bigr)^2}>0 .
     $$
  2. 取 $h_n:=\dfrac1{n^3}\to0$. 则 $\dfrac{f(h_n)-f(0)}{h_n}=n^2$, 无界, 故不收敛.
  3. 由差商的序列准则, $\lim_{h\to0}\dfrac{f(h)-f(0)}{h}$ 不存在, 故 $f$ 在 $0$ 不可微.
  4. 几何上: $y=x^{1/3}$ 在 $0$ 处切线竖直, 斜率 $+\infty$; 这与 $|x|$ 在 $0$ 处 (左右斜率不同) 是两种不同的不可微.
- **来源**: 同上 §6.1 Ex 2

### 3. Bartle §6.1 Ex 4 — 有理/无理分段的函数在 $0$ 处可微

- **题目**: 定义 $f:\mathbb{R}\to\mathbb{R}$: $f(x):=x^2$ ($x\in\mathbb{Q}$), $f(x):=0$ ($x\notin\mathbb{Q}$). 证明 $f$ 在 $x=0$ 可微并求 $f'(0)$.
- **解答**:
  1. 因 $0\in\mathbb{Q}$, $f(0)=0^2=0$.
  2. 对任意 $h\in\mathbb{R}$, $f(h)$ 或为 $h^2$ 或为 $0$, 故 $0\le f(h)\le h^2$ (注意 $h^2\ge0$, 且 $f(h)\ge0$).
  3. 于是对 $h\neq0$,
     $$
     \Bigl|\frac{f(h)-f(0)}{h}-0\Bigr|=\frac{|f(h)|}{|h|}\le\frac{h^2}{|h|}=|h| .
     $$
  4. 任给 $\varepsilon>0$, 取 $\delta:=\varepsilon$. 则 $0<|h|<\delta$ 时上式 $\le|h|<\varepsilon$.
  5. 故 $\lim_{h\to0}\dfrac{f(h)-f(0)}{h}=0$, 即 $f$ 在 $0$ 可微且 $f'(0)=0$. (在其他点 $f$ 都不可微: 有理点处差商被无理点的 $0$ 拉偏.)
- **来源**: 同上 §6.1 Ex 4

### 4. Bartle §6.1 Ex 5(d) — 链式法则: $(\sin x^k)^m$

- **题目**: 求导并化简: $h(x):=\bigl(\sin x^k\bigr)^m$, $m,k\in\mathbb{N}$.
- **解答**:
  1. 分解为三段复合 $h=p\circ s\circ q$, 其中 $q(x):=x^k$, $s(y):=\sin y$, $p(z):=z^m$.
  2. 三段都可微, 且 $q'(x)=kx^{k-1}$, $s'(y)=\cos y$, $p'(z)=mz^{m-1}$.
  3. 用两次链式法则 (Thm 6.1.6):
     $$
     h'(x)=p'\bigl(s(q(x))\bigr)\cdot s'(q(x))\cdot q'(x)=m\bigl(\sin x^k\bigr)^{m-1}\cdot\cos\bigl(x^k\bigr)\cdot kx^{k-1}.
     $$
  4. 整理:
     $$
     h'(x)=mk\,x^{k-1}\bigl(\sin x^k\bigr)^{m-1}\cos\bigl(x^k\bigr).
     $$
     ($m=1$ 或 $k=1$ 时因子 $(\sin x^k)^0$ 或 $x^0$ 按 $1$ 理解.)
- **来源**: 同上 §6.1 Ex 5(d)

### 5. Bartle §6.1 Ex 6 — $f=x^n$ ($x\ge0$), $0$ ($x<0$) 的导数在 $0$ 处

- **题目**: 设 $n\in\mathbb{N}$, $f:\mathbb{R}\to\mathbb{R}$ 定义为 $f(x):=x^n$ ($x\ge0$), $f(x):=0$ ($x<0$). 问哪些 $n$ 使 $f'$ 在 $0$ 连续? 哪些 $n$ 使 $f'$ 在 $0$ 可微?
- **解答**:
  1. 结论: $f'$ 在 $0$ 连续 $\iff n\ge2$; $f'$ 在 $0$ 可微 $\iff n\ge3$.
  2. 远离 $0$: $x>0$ 时 $f'(x)=nx^{n-1}$; $x<0$ 时 $f'(x)=0$.
  3. 在 $0$ 处: $f(0)=0$, 故
     $$
     \frac{f(h)-f(0)}{h}=\begin{cases}h^{n-1},&h>0,\\[2pt] 0,&h<0.\end{cases}
     $$
     左极限为 $0$; 右极限为 $\lim_{h\to0+}h^{n-1}$, 当 $n=1$ 时为 $1$, 当 $n\ge2$ 时为 $0$.
  4. $n=1$: 左右极限 $1\neq0$, 故 $f$ 在 $0$ 不可微, $f'(0)$ 不存在, 更谈不上 $f'$ 在 $0$ 连续或可微.
  5. $n\ge2$: $f'(0)=0$ 且
     $$
     f'(x)=\begin{cases}nx^{n-1},&x\ge0,\\[2pt] 0,&x<0.\end{cases}
     $$
     连续性: $x\to0+$ 时 $nx^{n-1}\to0$ (因 $n-1\ge1$), $x\to0-$ 时 $f'=0$, 故 $\lim_{x\to0}f'(x)=0=f'(0)$, $f'$ 在 $0$ 连续.
  6. $n\ge2$ 时 $f'$ 在 $0$ 的可微性: 对 $h\neq0$,
     $$
     \frac{f'(h)-f'(0)}{h}=\begin{cases}nh^{n-2},&h>0,\\[2pt] 0,&h<0.\end{cases}
     $$
     左极限 $0$. 若 $n=2$ 右极限为 $2\neq0$, 故 $f'$ 在 $0$ 不可微. 若 $n\ge3$, 右极限为 $0$, 故 $f'$ 在 $0$ 可微且 $f''(0)=0$.
- **来源**: 同上 §6.1 Ex 6

### 6. Bartle §6.1 Ex 8(d) — $|\sin x|$ 的可微性

- **题目**: 判断 $k(x):=|\sin x|$ 是否可微, 并求导数.
- **解答**:
  1. 结论: $k$ 在一切 $x\neq n\pi$ ($n\in\mathbb{Z}$) 处可微, 且
     $$
     k'(x)=\frac{\sin x}{|\sin x|}\cos x=\begin{cases}\cos x,&\sin x>0,\\[2pt] -\cos x,&\sin x<0,\end{cases}
     $$
     而在 $x=n\pi$ 处不可微.
  2. $\sin x_0\neq0$ 处: $y\mapsto|y|$ 在 $y\neq0$ 可微且导数为 $y/|y|$; $\sin$ 在 $x_0$ 可微. 由链式法则 (Thm 6.1.6), $k'(x_0)=\dfrac{\sin x_0}{|\sin x_0|}\cos x_0$.
  3. $x_0=n\pi$ 处: $k(n\pi)=0$, 且由加法公式 $\sin(n\pi+h)=\sin(n\pi)\cos h+\cos(n\pi)\sin h=(-1)^n\sin h$, 故 $k(n\pi+h)=|\sin h|$.
  4. 于是对 $h\neq0$,
     $$
     \frac{k(n\pi+h)-k(n\pi)}{h}=\frac{|\sin h|}{h}.
     $$
  5. 用 $\lim_{h\to0}\dfrac{\sin h}{h}=1$: 当 $0<h<\pi$ 时 $\sin h>0$, 该商 $=\dfrac{\sin h}{h}\to1$; 当 $-\pi<h<0$ 时 $\sin h<0$, 该商 $=-\dfrac{\sin h}{h}\to-1$.
  6. 左右极限不同 ($1\neq-1$), 故 $k$ 在 $n\pi$ 不可微. 图像在每个零点处出现尖角.
- **来源**: 同上 §6.1 Ex 8(d)

### 7. Bartle §6.1 Ex 16 — $\arctan$ 的导数

- **题目**: 已知 $\tan$ 限制在 $I:=\bigl(-\frac\pi2,\frac\pi2\bigr)$ 上严格递增且 $\tan(I)=\mathbb{R}$. 设 $\arctan:\mathbb{R}\to\mathbb{R}$ 为 $\tan|_I$ 的反函数. 证 $\arctan$ 在 $\mathbb{R}$ 可微且 $D\arctan(y)=(1+y^2)^{-1}$.
- **解答**:
  1. 在 $I$ 上 $\cos x>0$, 故 $\tan x=\dfrac{\sin x}{\cos x}$ 在 $I$ 上可微, 由商法则
     $$
     D\tan(x)=\frac{\cos x\cos x-\sin x(-\sin x)}{\cos^2x}=\frac{\cos^2x+\sin^2x}{\cos^2x}=\frac1{\cos^2x}=1+\tan^2x .
     $$
  2. 特别 $D\tan(x)\ge1>0$ 对一切 $x\in I$, 即导数处处非零.
  3. 于是 $\tan$ 在区间 $I$ 上严格递增、可微、导数非零, 且 $\tan(I)=\mathbb{R}$. 由反函数定理 (Thm 6.1.9), 反函数 $\arctan:\mathbb{R}\to I$ 在 $\mathbb{R}$ 上可微, 且
     $$
     D\arctan=\frac1{D\tan\circ\arctan}.
     $$
  4. 设 $y\in\mathbb{R}$, 令 $x:=\arctan y\in I$, 则 $\tan x=y$. 于是
     $$
     D\arctan(y)=\frac1{D\tan(x)}=\frac1{1+\tan^2x}=\frac1{1+y^2}.
     $$
  5. 要点: 反函数定理要求 (i) 区间上严格单调 (ii) 导数处处非零; 二者都由 $D\tan=1+\tan^2\ge1$ 保证.
- **来源**: 同上 §6.1 Ex 16

### 8. Bartle §6.2 Ex 2(d) — 单调区间与相对极值

- **题目**: 求 $k(x):=\dfrac{2x+1}{x^2}$ ($x\neq0$) 的相对极值点、递增区间与递减区间.
- **解答**:
  1. 对 $x\neq0$,
     $$
     k'(x)=\frac{2\cdot x^2-(2x+1)\cdot2x}{x^4}=\frac{2x^2-4x^2-2x}{x^4}=\frac{-2x(x+1)}{x^4}=-\,\frac{2(x+1)}{x^3}.
     $$
     等价写法: $k'(x)=2-\dfrac2{x^3}=\dfrac{2(x^3-1)}{x^3}$.
  2. 用后一写法判号: 若 $x<0$, 则 $x^3-1<0$ 且 $x^3<0$, 故 $k'(x)>0$; 若 $0<x<1$, 则 $x^3-1<0$ 且 $x^3>0$, 故 $k'(x)<0$; 若 $x>1$, 则 $x^3-1>0$ 且 $x^3>0$, 故 $k'(x)>0$.
  3. 故 $k$ 在 $(-\infty,0)$ 上递增, 在 $(0,1]$ 上递减, 在 $[1,\infty)$ 上递增. (端点的连续性允许把区间写成闭端.)
  4. 唯一临界点为 $x=1$ (在定义域内), $k'$ 在其左侧为负、右侧为正, 由一阶导数判别 $k$ 在 $x=1$ 取相对极小, 值 $k(1)=2+1=3$.
  5. 无其他相对极值: 定义域内 $k'\neq0$ 仅在 $x=1$; $k$ 在定义域内处处可微; $x=0$ 不在定义域内.
- **来源**: 同上 §6.2 Ex 2(d)

### 9. Bartle §6.2 Ex 3(b)(c) — 指定区间上的相对极值

- **题目**: 求下列函数在指定区间上的相对极值点: (b) $g(x):=1-(x-1)^{2/3}$, $0\le x\le2$; (c) $h(x):=x|x^2-12|$, $-2\le x\le3$.
- **解答**:
  1. (b) 注意 $(x-1)^{2/3}=\bigl((x-1)^{1/3}\bigr)^2\ge0$, 仅在 $x=1$ 处为 $0$. 对 $x\neq1$,
     $$
     g'(x)=-\frac23(x-1)^{-1/3}.
     $$
  2. (b) 若 $0\le x<1$, 则 $(x-1)^{-1/3}<0$, 故 $g'(x)>0$; 若 $1<x\le2$, 则 $(x-1)^{-1/3}>0$, 故 $g'(x)<0$. 因为 $g$ 在 $[0,2]$ 连续, 故 $g$ 在 $[0,1]$ 递增、在 $[1,2]$ 递减.
  3. (b) 于是 $x=1$ 处取相对极大, $g(1)=1$ (此处 $g$ 不可微, 仍是临界点); $x=0$ 与 $x=2$ 处取相对极小, $g(0)=g(2)=1-1=0$ (在 $0$ 右侧递增、在 $2$ 左侧递减).
  4. (c) 对 $-2\le x\le3$ 有 $x^2\le9<12$, 故 $|x^2-12|=12-x^2$, 于是
     $$
     h(x)=x(12-x^2)=12x-x^3,\qquad h'(x)=12-3x^2=3(2-x)(2+x).
     $$
  5. (c) 在 $(-2,2)$ 上 $h'>0$, 在 $(2,3)$ 上 $h'<0$, 故 $h$ 在 $[-2,2]$ 递增、在 $[2,3]$ 递减. 端点值 $h(-2)=-16$, $h(2)=16$, $h(3)=9$.
  6. (c) 于是 $x=2$ 取相对极大 $h(2)=16$; $x=-2$ 取相对极小 $h(-2)=-16$; $x=3$ 取相对极小 $h(3)=9$ (因 $h$ 在 $[2,3]$ 递减, 右端点是最小).
- **来源**: 同上 §6.2 Ex 3(b)(c)

### 10. Bartle §6.2 Ex 7 — 用 MVT 夹 $\ln x$

- **题目**: 用中值定理证明对 $x>1$ 有 $\dfrac{x-1}{x}<\ln x<x-1$. (提示: $D\ln x=1/x$.)
- **解答**:
  1. 固定 $x>1$. $\ln$ 在 $[1,x]$ 连续、在 $(1,x)$ 可微且 $D\ln t=1/t$.
  2. 由 MVT (Thm 4.3), 存在 $c\in(1,x)$ 使
     $$
     \ln x-\ln1=\frac1c\,(x-1),\qquad\text{即}\qquad \ln x=\frac{x-1}{c},
     $$
     因 $\ln1=0$.
  3. 由 $1<c<x$ 得 $\dfrac1x<\dfrac1c<1$. 两边乘 $x-1>0$:
     $$
     \frac{x-1}{x}<\frac{x-1}{c}=\ln x<x-1 .
     $$
  4. 要点: 上界用 $\frac1c<1$, 下界用 $\frac1c>\frac1x$; 两个不等式都来自 $c$ 的位置, 无需任何估计技巧.
- **来源**: 同上 §6.2 Ex 7

### 11. Bartle §6.2 Ex 8 — $\lim_{x\to a}f'(x)=A$ 推出 $f'(a)=A$

- **题目**: 设 $f:[a,b]\to\mathbb{R}$ 在 $[a,b]$ 连续、在 $(a,b)$ 可微. 若 $\lim_{x\to a}f'(x)=A$ (有限), 证明 $f'(a)$ 存在且等于 $A$. (提示: 用 $f'(a)$ 的定义与 MVT.)
- **解答**:
  1. 任给 $\varepsilon>0$. 由 $\lim_{x\to a}f'(x)=A$, 存在 $\delta$ 且 $0<\delta\le b-a$, 使 $a<t<a+\delta$ 时 $|f'(t)-A|<\varepsilon$.
  2. 取 $x$ 满足 $a<x<a+\delta$. 则 $f$ 在 $[a,x]$ 连续、在 $(a,x)$ 可微. 由 MVT 存在 $c_x\in(a,x)$ 使
     $$
     \frac{f(x)-f(a)}{x-a}=f'(c_x).
     $$
  3. 因 $a<c_x<x<a+\delta$, 有 $|f'(c_x)-A|<\varepsilon$, 故
     $$
     \Bigl|\frac{f(x)-f(a)}{x-a}-A\Bigr|=|f'(c_x)-A|<\varepsilon .
     $$
  4. $\varepsilon$ 任意, 故 $\lim_{x\to a}\dfrac{f(x)-f(a)}{x-a}=A$, 即 $f'(a)$ 存在且 $f'(a)=A$.
  5. 结论: 端点处可以「补上」导数, 只要内部导数在端点有极限; 这说明 $f'$ 不可能有「可去型」间断 (对比: $f'$ 也不可能有跳跃型间断, 见 Darboux 定理 / 第 13 条).
- **来源**: 同上 §6.2 Ex 8

### 12. Bartle §6.2 Ex 13 — 导数恒正 $\Rightarrow$ 严格递增

- **题目**: 设 $I$ 是区间, $f:I\to\mathbb{R}$ 在 $I$ 上可微. 若 $f'$ 在 $I$ 上恒正, 证明 $f$ 在 $I$ 上严格递增.
- **解答**:
  1. 取 $x_1,x_2\in I$ 且 $x_1<x_2$. 因 $I$ 是区间, $[x_1,x_2]\subseteq I$, 故 $f$ 在 $[x_1,x_2]$ 上可微 (从而连续).
  2. 由 MVT 存在 $c\in(x_1,x_2)$ 使
     $$
     f(x_2)-f(x_1)=f'(c)\,(x_2-x_1).
     $$
  3. 因 $f'(c)>0$ 且 $x_2-x_1>0$, 得 $f(x_2)-f(x_1)>0$, 即 $f(x_1)<f(x_2)$.
  4. 由 $x_1<x_2$ 任意, $f$ 在 $I$ 上严格递增.
- **来源**: 同上 §6.2 Ex 13

### 13. Bartle §6.2 Ex 14 — 导数处处非零则符号恒定 (Darboux)

- **题目**: 设 $I$ 是区间, $f:I\to\mathbb{R}$ 在 $I$ 上可微. 若 $f'$ 在 $I$ 上处处不为 $0$, 证明要么 $f'(x)>0$ 对一切 $x\in I$, 要么 $f'(x)<0$ 对一切 $x\in I$.
- **解答**:
  1. 反设不然. 因 $f'$ 处处非零, 必存在 $x_1,x_2\in I$ 使 $f'(x_1)>0$ 且 $f'(x_2)<0$; 显然 $x_1\neq x_2$.
  2. 令 $\alpha:=\min\{x_1,x_2\}$, $\beta:=\max\{x_1,x_2\}$. 因 $I$ 是区间, $[\alpha,\beta]\subseteq I$, 故 $f$ 在 $[\alpha,\beta]$ 上可微.
  3. 数 $k:=0$ 严格介于 $f'(\alpha)$ 与 $f'(\beta)$ 之间.
  4. 由 Darboux 定理 (导数具有介值性质), 存在 $c\in(\alpha,\beta)\subseteq I$ 使 $f'(c)=0$, 与假设「$f'$ 处处非零」矛盾.
  5. 故 $f'$ 在 $I$ 上恒正或恒负.
  6. 注: $f'$ 不必连续, 不能用连续函数的介值定理; 必须用 Darboux 定理 (它只要求 $f$ 可微). 例: $f(x)=x^2\sin(1/x)$ 型构造给出不连续的导数.
- **来源**: 同上 §6.2 Ex 14

### 14. Bartle §6.2 Ex 15 — 导数有界 $\Rightarrow$ Lipschitz

- **题目**: 设 $I$ 是区间, $f$ 在 $I$ 上可微且 $f'$ 在 $I$ 上有界. 证明 $f$ 在 $I$ 上 Lipschitz.
- **解答**:
  1. 由 $f'$ 有界, 存在 $K>0$ 使 $|f'(t)|\le K$ 对一切 $t\in I$.
  2. 取 $x,u\in I$. 若 $x=u$ 则无须证. 不妨设 $x<u$. 因 $I$ 是区间, $[x,u]\subseteq I$, 故 $f$ 在 $[x,u]$ 连续、在 $(x,u)$ 可微.
  3. 由 MVT 存在 $c\in(x,u)$ 使 $f(u)-f(x)=f'(c)(u-x)$. 于是
     $$
     |f(u)-f(x)|=|f'(c)|\,|u-x|\le K|u-x| .
     $$
  4. 故 $f$ 在 $I$ 上 Lipschitz, Lipschitz 常数为 $K$.
  5. 推论 (配合题集03 第 36 条 / Thm 6.16): $f$ 在 $I$ 上一致连续. 例: $|\sin'|\le1$ 给出 $\sin$ 一致连续.
- **来源**: 同上 §6.2 Ex 15

### 15. Bartle §6.2 Ex 19 — 一致可微 $\Rightarrow$ $f'$ 连续

- **题目**: 称可微函数 $f:I=[a,b]\to\mathbb{R}$ 在 $I$ 上**一致可微** (uniformly differentiable), 若对每个 $\varepsilon>0$ 存在 $\delta>0$, 使 $x,y\in I$、$0<|x-y|<\delta$ 时
  $$
  \Bigl|\frac{f(x)-f(y)}{x-y}-f'(x)\Bigr|<\varepsilon .
  $$
  证明: 若 $f$ 在 $I$ 上一致可微, 则 $f'$ 在 $I$ 上连续.
- **解答**:
  1. 取 $x_0\in I$ 与 $\varepsilon>0$. 对 $\varepsilon/2$ 用一致可微性, 得 $\delta>0$ 使
     $$
     x,y\in I,\ 0<|x-y|<\delta\ \Longrightarrow\ \Bigl|\frac{f(x)-f(y)}{x-y}-f'(x)\Bigr|<\frac\varepsilon2 .
     $$
  2. 取 $x\in I$ 且 $0<|x-x_0|<\delta$, 令 $Q:=\dfrac{f(x)-f(x_0)}{x-x_0}=\dfrac{f(x_0)-f(x)}{x_0-x}$ (同一差商).
  3. 对点对 $(x,x_0)$ 用上述条件得 $|Q-f'(x)|<\dfrac\varepsilon2$; 对点对 $(x_0,x)$ 用得 $|Q-f'(x_0)|<\dfrac\varepsilon2$.
  4. 由三角不等式
     $$
     |f'(x)-f'(x_0)|\le|f'(x)-Q|+|Q-f'(x_0)|<\frac\varepsilon2+\frac\varepsilon2=\varepsilon .
     $$
  5. 故 $f'$ 在 $x_0$ 连续; 由 $x_0\in I$ 任意, $f'$ 在 $I$ 上连续.
  6. 附注: 这里的 $\delta$ 不依赖 $x_0$, 所以论证实际给出 $f'$ 在 $I$ 上**一致**连续. 注意「一致可微」比「处处可微」强得多: 需同一 $\delta$ 对所有 $x$ 同时控制差商与 $f'(x)$ 的偏差.
- **来源**: 同上 §6.2 Ex 19
