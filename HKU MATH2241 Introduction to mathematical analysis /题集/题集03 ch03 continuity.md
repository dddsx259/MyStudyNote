# 题集 — Chapter 3 Part 2 连续与一致连续

> 对齐: `Lec/Lec08 chapter3 limits of functions part1 讲义.md` (§4 部分), `Lec/Lec09 chapter3 limits of functions part2 讲义.md` (连续与一致连续).
> 完整逐步解析在讲义里. 这里只留可复习的证明骨架和每题结论.
> Bartle §4 (Limits of Functions) 与 §5 (Continuous Functions) extra exercises 的官方 Suggested Solutions 已并入 (14–36): 14–22 对 §4 (Lec08), 23–36 对 §5 (Lec09).
> 未登记: Bartle §5.4 Ex 3(a) ($x^2$ 在 $[0,\infty)$ 不一致连续) 与 Ex 3(b) ($\sin(1/x)$ 在 $(0,\infty)$ 不一致连续) 已由讲义 `Example 6.4(2)` / `Example 6.19(1)` 覆盖 (本题集第 11、13 条), 不重复登记.

## 课件证明

### P1. Thm 2.1 连续函数的代数

- **陈述**: $f,g$ 在 $c$ 连续 $\Rightarrow$ $f\pm g$, $bf$, $fg$ 在 $c$ 连续; $g(c)\neq 0$ 时附近 $g\neq 0$ 且 $f/g$ 在 $c$ 连续.
- **证明**: 孤立点自动连续. 聚点用极限四则. 商: 取 $\varepsilon=|g(c)|/2$, 得到 $|g(x)|>|g(c)|/2$.
- **来源**: Lec09 Thm 2.1

### P2. Thm 2.3 复合

- **陈述**: $f(A)\subset B$, $f$ 在 $c$ 连续, $g$ 在 $f(c)$ 连续 $\Rightarrow$ $g\circ f$ 在 $c$ 连续.
- **证明**: 序列: $x_n\to c\Rightarrow f(x_n)\to f(c)\Rightarrow g(f(x_n))\to g(f(c))$. $\varepsilon$-$\delta$: 先对 $g$ 取 $\delta_1$, 再对 $f$ 取 $\delta$ 使 $|f(x)-f(c)|<\delta_1$.
- **来源**: Lec09 Thm 2.3, Ex 2.4

### P3. Thm 4.3 闭有界区间上有界

- **陈述**: $f:[a,b]\to\mathbb{R}$ 连续 $\Rightarrow$ 有界.
- **证明**: 若无界, $|f(x_n)|>n$. BW 得 $x_{n_k}\to x^*\in[a,b]$. 连续使 $f(x_{n_k})$ 收敛因而有界, 与 $|f(x_{n_k})|>n_k\to\infty$ 矛盾.
- **来源**: Lec09 Thm 4.3

### P4. Thm 5.4 最大最小值

- **陈述**: 闭有界区间上连续函数取到最大与最小.
- **证明**: $s^*=\sup f$. 取 $s^*-1/n<f(x_n)\le s^*$. 子列极限 $x^*\in I$, 夹逼加连续得 $f(x^*)=s^*$. 最小对 $-f$.
- **来源**: Lec09 Thm 5.4

### P5. Thm 5.6–5.7 根与介值

- **陈述**: 闭区间上连续且两端异号则有根. 区间上连续则取到两端函数值之间的一切值.
- **证明**: 二分保持异号, 长度对半, 两端单调收敛到同一 $c$, $f(c)\le 0$ 且 $f(c)\ge 0$. 介值: 对 $f-k$ 用根定理.
- **来源**: Lec09 Thm 5.6, 5.7

### P6. Cor 5.11 像是区间

- **陈述**: 连续函数把区间映成区间.
- **证明**: $\alpha<\gamma<\beta$ 且 $\alpha,\beta$ 在像中, 介值定理给出 $\gamma$ 也在像中.
- **来源**: Lec09 Cor 5.11

### P7. Thm 6.8 紧区间上一致连续

- **陈述**: $[a,b]$ 上连续 $\Rightarrow$ 一致连续.
- **证明**: 否则有 $x_n-y_n\to 0$ 但 $|f(x_n)-f(y_n)|\ge\varepsilon_0$. 子列 $x_{n_k}\to z\in[a,b]$, 从而 $y_{n_k}\to z$. 连续使函数差趋于 $0$, 矛盾.
- **来源**: Lec09 Thm 6.8

### P8. Thm 6.16 / 6.18 / 6.20

- **Lipschitz $\Rightarrow$ 一致连续**: $\delta=\varepsilon/K$.
- **一致连续保持 Cauchy**: $|x_n-x_m|<\delta\Rightarrow|f(x_n)-f(x_m)|<\varepsilon$.
- **$(a,b)$ 上连续**: 一致连续 $\Leftrightarrow$ 两端单侧有限极限存在. 有极限则延拓到 $[a,b]$ 再用 P7. 反之 Cauchy 列的像收敛, 且任意两条逼近端点的序列函数值极限相同.
- **来源**: Lec09 Thm 6.16, 6.18, 6.20

## 练习题

### 1. Ex 1.3 孤立点

- **题目**: 孤立点处用 $\varepsilon$-$\delta$ 证明连续.
- **思路**: 邻域与 $A$ 只交于该点, $|f(x)-f(c)|=0$.
- **来源**: Lec09 Ex 1.3

### 2. Ex 1.4–1.6

- **题目**: 连续 $\Leftrightarrow$ 聚点且极限等于函数值, 或孤立点. 序列准则及其否定.
- **思路**: 孤立点用上一题. 序列准则正向把 $\delta$ 用到尾项; 反向对 $\delta=1/n$ 取坏点.
- **来源**: Lec09 Ex 1.4–1.6

### 3. Ex 1.7–1.8

- **题目**: 常值与 $f(x)=x$ 连续. Dirichlet 函数处处间断.
- **思路**: 常值差为 $0$; 恒等取 $\delta=\varepsilon$. Dirichlet: 有理点用 $c+\sqrt2/n$, 无理点用有理数列.
- **来源**: Lec09 Ex 1.7, 1.8

### 4. Ex 1.9 取整

- **题目**: $\lfloor x\rfloor$ 与 $\lfloor\sin x\rfloor$ 的连续点.
- **思路**: $\lfloor x\rfloor$ 只在非整数连续. $\lfloor\sin x\rfloor$ 在 $\sin x\in\{0,1\}$ 间断, 在 $\sin x=-1$ 连续 (附近下取整仍是 $-1$).
- **来源**: Lec09 Ex 1.9

### 5. Ex 1.10–1.11 填洞

- **题目**: 延拓 $x\sin(1/x)$ 与 $(x^2+x-12)/(x-3)$.
- **思路**: 夹逼得极限 $0$. 分子 $(x+4)(x-3)$, 延拓值 $7$, 即 $x+4$.
- **来源**: Lec09 Ex 1.10, 1.11

### 6. Ex 2.2, 3.2–3.5

- **题目**: 常数倍; $\sqrt{x+\sqrt{x}}$; $|x|$ 与 $|f|$; $\max(f,g)$; 处处间断但绝对值连续.
- **思路**: 常数函数乘 $f$. 根式复合 $x+\sqrt{x}$. $||x|-|c||\le|x-c|$. $\max=(f+g+|f-g|)/2$. 取有理点 $1$, 无理点 $-1$.
- **来源**: Lec09 Ex 2.2, 3.2–3.5

### 7. Ex 4.2–4.6 有界性反例

- **题目**: 无界则 $|f(x_n)|>n$. 闭无界, 有界不闭, 仅闭, 都可以连续但无界.
- **思路**: $x$ 在 $[a,\infty)$ 或 $\mathbb{R}$; $1/(x-a)$ 在 $(a,b]$.
- **来源**: Lec09 Ex 4.2–4.6

### 8. Ex 5.2–5.3, 5.5

- **题目**: $x^2$ 在 $[-1/2,1]$ 的最值; $\sin$ 的最值点. $(0,1)$ 上有界无最大; $[0,\infty)$ 上无最小. 闭区间上恒正连续则有正下界.
- **思路**: $x^2$ 最小在 $0$, 最大在 $1$. 反例 $f(x)=x$ 与 $e^{-x}$. 正下界是 EVT 取到的最小值.
- **来源**: Lec09 Ex 5.2, 5.3, 5.5

### 9. Ex 5.8–5.10

- **题目**: $x^6-10x+1$ 至少两实根. 奇次多项式有实根. 二分法在 $[0,7]$ 上对 $(x-1)\cdots(x-5)$ 找到哪个根.
- **思路**: $f(1)=-8$, $f(\pm 100)>0$. 奇次看 $\pm M$ 首项异号. 二分保持左负右正, 两步后区间进入 $[0,1.75]$, 只收敛到 $1$.
- **来源**: Lec09 Ex 5.8–5.10

### 10. Ex 5.12–5.13

- **题目**: $\sin$ 在 $\mathbb{R}$, $[0,\pi]$, $(0,\pi)$ 上的像. 闭有界的连续像是否闭有界; 开有界的像是否开有界.
- **思路**: 像分别是 $[-1,1]$, $[0,1]$, $(0,1]$. (1) 真, 等于 $[\min,\max]$. (2) 假, $(0,\pi)$ 上的 $\sin$ 像为 $(0,1]$.
- **来源**: Lec09 Ex 5.12, 5.13

### 11. Ex 6.2–6.7

- **题目**: 一致连续推出连续; uniform 的含义; $x$ 一致连续, $x^2$ 在 $\mathbb{R}$ 上不是; 和保持, 积不必; 三条不一致刻画等价.
- **思路**: 固定一个点. $x^2$ 用 $x=1/\delta$, $y=x+\delta/2$, 差 $>1$. 和用 $\varepsilon/2$. (2) 对 $\delta=1/n$ 取点即得序列.
- **来源**: Lec09 Ex 6.2–6.7

### 12. Ex 6.9–6.11, 6.13–6.17

- **题目**: 紧区间上的三个函数; $1/(1+x^2)$ 在 $[0,\infty)$; 连续周期函数; $\sqrt{x}$ 在 $[1,\infty)$ Lipschitz, 在 $[0,2]$ 不是但一致连续.
- **思路**: 紧区间直接用 Thm 6.8. $1/(1+x^2)$ 的差 $\le|x-y|$, 因为 $|t|/(1+t^2)\le 1/2$. 周期函数挪到 $[0,2T]$. $\sqrt{x}-\sqrt{y}$ 有理化; 在 $0$ 处令 $y=t\to 0$ 斜率爆炸.
- **来源**: Lec09 Ex 6.9–6.17

### 13. Ex 6.19–6.23

- **题目**: $\sin(1/x)$ 在 $(0,b]$ 不一致; $x\sin x$ 不一致; $x\sin(1/x)$ 在 $(0,b)$ 一致; $\tan$ 在 $[0,\pi/4]$ 一致, 在 $[\pi/4,\pi/2)$ 不一致; $1/(2+\cos x)$ 一致.
- **思路**: $\sin(1/x)$ 用峰值 $1$ 与 $-1$ 的两个零点序列, 左极限不存在, Thm 6.20 失败. $x\sin(1/x)$ 左极限为 $0$, 可以延拓. $\tan$ 在 $\pi/2$ 爆破. 最后一题连续且周期 $2\pi$.
- **来源**: Lec09 Ex 6.19–6.23

---

## Bartle §4 (Limits of Functions) extra exercises — 官方解答

### 14. Bartle §4.1 Ex 4 — 平移化极限 (translation of the limit)

- **题目**: 设 $f:\mathbb{R}\to\mathbb{R}$, $c\in\mathbb{R}$. 证明 $\lim_{x\to c}f(x)=L$ 当且仅当 $\lim_{y\to0}f(y+c)=L$.
- **解答**:
  1. ($\Rightarrow$) 设 $\lim_{x\to c}f(x)=L$. 任给 $\varepsilon>0$, 存在 $\delta>0$ 使 $0<|x-c|<\delta$ 时 $|f(x)-L|<\varepsilon$.
  2. 取 $y\in\mathbb{R}$ 满足 $0<|y|<\delta$, 令 $x:=y+c$. 则 $0<|x-c|=|y|<\delta$, 故 $|f(y+c)-L|=|f(x)-L|<\varepsilon$. 由 $\varepsilon$ 任意, $\lim_{y\to0}f(y+c)=L$.
  3. ($\Leftarrow$) 设 $\lim_{y\to0}f(y+c)=L$. 任给 $\varepsilon>0$, 存在 $\delta>0$ 使 $0<|y|<\delta$ 时 $|f(y+c)-L|<\varepsilon$.
  4. 取 $x\in\mathbb{R}$ 满足 $0<|x-c|<\delta$, 令 $y:=x-c$. 则 $0<|y|<\delta$, 故 $|f(x)-L|=|f(y+c)-L|<\varepsilon$. 故 $\lim_{x\to c}f(x)=L$.
  5. 两方向都只做了变量替换, 说明「极限只与 $x$ 到 $c$ 的距离有关」, 与 $c$ 的绝对位置无关.
- **来源**: `exercise/Exercise06 extra exercises bartle sec4 solutions.pdf` §4.1 Ex 4

### 15. Bartle §4.1 Ex 6 — Lipschitz 型控制给出极限

- **题目**: 设 $I$ 是区间, $c\in I$. 若存在常数 $K,L$ 使 $|f(x)-L|\le K|x-c|$ 对一切 $x\in I$ 成立, 证明 $\lim_{x\to c}f(x)=L$.
- **解答**:
  1. 若 $K=0$: 则 $|f(x)-L|\le0$ 对一切 $x\in I$, 故 $f(x)=L$ 恒成立, 极限自然是 $L$.
  2. 设 $K>0$. 任给 $\varepsilon>0$, 取 $\delta:=\varepsilon/K>0$.
  3. 则对 $x\in I$ 且 $0<|x-c|<\delta$,
     $$
     |f(x)-L|\le K|x-c|<K\delta=\varepsilon .
     $$
  4. 故 $\lim_{x\to c}f(x)=L$. (注意 $K$ 不必小; 只要 $K<+\infty$, $\delta$ 随 $\varepsilon$ 线性缩小即可.)
- **来源**: 同上 §4.1 Ex 6

### 16. Bartle §4.1 Ex 8 — $\lim_{x\to c}\sqrt x=\sqrt c$ ($c>0$)

- **题目**: 证明对任意 $c>0$, $\lim_{x\to c}\sqrt x=\sqrt c$ (定义域 $[0,\infty)$).
- **解答**:
  1. 对 $x\ge0$, 因 $\sqrt x\ge0$ 且 $\sqrt c>0$, 有 $\sqrt x+\sqrt c\ge\sqrt c>0$. 有理化:
     $$
     |\sqrt x-\sqrt c|=\frac{|(\sqrt x-\sqrt c)(\sqrt x+\sqrt c)|}{\sqrt x+\sqrt c}=\frac{|x-c|}{\sqrt x+\sqrt c}\le\frac{|x-c|}{\sqrt c}.
     $$
  2. 任给 $\varepsilon>0$, 取 $\delta:=\varepsilon\sqrt c>0$.
  3. 则对 $x\ge0$ 且 $0<|x-c|<\delta$,
     $$
     |\sqrt x-\sqrt c|\le\frac{|x-c|}{\sqrt c}<\frac{\delta}{\sqrt c}=\frac{\varepsilon\sqrt c}{\sqrt c}=\varepsilon .
     $$
  4. 故 $\lim_{x\to c}\sqrt x=\sqrt c$. 关键: 用 $\sqrt x+\sqrt c\ge\sqrt c$ 得到**与 $x$ 无关**的下界, 从而 $\delta$ 只依赖 $c$ 与 $\varepsilon$.
- **来源**: 同上 §4.1 Ex 8

### 17. Bartle §4.1 Ex 12(c) — $\lim_{x\to0}(x+\operatorname{sgn}x)$ 不存在

- **题目**: 证明 $\lim_{x\to0}\bigl(x+\operatorname{sgn}x\bigr)$ 不存在, 其中 $\operatorname{sgn}$ 为符号函数.
- **解答**:
  1. 令 $f(x):=x+\operatorname{sgn}x$, 取 $x_n:=1/n$, $y_n:=-1/n$. 两者都收敛到 $0$ 且每项非零.
  2. 因 $x_n>0$, $\operatorname{sgn}(x_n)=1$, 故 $f(x_n)=\dfrac1n+1\to1$.
  3. 因 $y_n<0$, $\operatorname{sgn}(y_n)=-1$, 故 $f(y_n)=-\dfrac1n-1\to-1$.
  4. 两序列都趋于 $0$ 但函数值极限不同 ($1\neq-1$), 由函数极限的序列准则 (Lec08 Thm 2.1 / Thm 2.3) $\lim_{x\to0}f(x)$ 不存在.
- **来源**: 同上 §4.1 Ex 12(c)

### 18. Bartle §4.2 Ex 11 — $\sin(1/x^2)$ 与 $x\sin(1/x^2)$ 在 $0$ 处

- **题目**: 判断下列极限在 $\mathbb{R}$ 中是否存在: (a) $\lim_{x\to0}\sin(1/x^2)$ ($x\neq0$); (b) $\lim_{x\to0}x\sin(1/x^2)$ ($x\neq0$).
- **解答**:
  1. (a) 不存在. 取
     $$
     x_n:=\frac1{\sqrt{2n\pi+\pi/2}},\qquad y_n:=\frac1{\sqrt{2n\pi+3\pi/2}} ,
     $$
     则 $x_n\to0$, $y_n\to0$.
  2. (a) 此时 $1/x_n^2=2n\pi+\pi/2$, 故 $\sin(1/x_n^2)=\sin\bigl(2n\pi+\frac\pi2\bigr)=1$ 对一切 $n$; 同理 $1/y_n^2=2n\pi+3\pi/2$, 故 $\sin(1/y_n^2)=-1$ 对一切 $n$.
  3. (a) 两个趋于 $0$ 的序列给出不同的函数值极限, 由序列准则极限不存在.
  4. (b) 存在且为 $0$. 因 $|\sin(1/x^2)|\le1$ 对一切 $x\neq0$, 故 $|x\sin(1/x^2)|\le|x|$.
  5. (b) 由 $\lim_{x\to0}|x|=0$ 与夹逼定理 (Lec08 Thm 4.6) 得 $\lim_{x\to0}x\sin(1/x^2)=0$.
  6. 对照: 多乘一个 $x$ 就把振荡压住了; 这与讲义 `Example 1.10` 的 $x\sin(1/x)$ 同一机制.
- **来源**: 同上 §4.2 Ex 11

### 19. Bartle §4.2 Ex 13 — 复合的极限 $\neq$ 极限的复合

- **题目**: 定义在 $\mathbb{R}$ 上: $f(x):=x+1$, $g(x):=2$ ($x\neq1$), $g(1):=0$.
  (a) 求 $\lim_{x\to0}g(f(x))$ 并与 $g\bigl(\lim_{x\to0}f(x)\bigr)$ 比较;
  (b) 求 $\lim_{x\to1}f(g(x))$ 并与 $f\bigl(\lim_{x\to1}g(x)\bigr)$ 比较.
- **解答**:
  1. (a) 先算 $\lim_{x\to0}f(x)=\lim_{x\to0}(x+1)=1$.
  2. (a) 对 $x$ 靠近 $0$ 且 $x\neq0$, 有 $f(x)=x+1\neq1$ (因 $f(x)=1$ 只在 $x=0$, 而极限过程排除 $x=0$). 由 $g$ 在 $t\neq1$ 时取常值 $2$, 得 $g(f(x))=2$ 对这类 $x$ 恒成立, 故 $\lim_{x\to0}g(f(x))=2$.
  3. (a) 而 $g\bigl(\lim_{x\to0}f(x)\bigr)=g(1)=0$. 两者不等, 原因是 $g$ 在 $t=1$ 处不连续.
  4. (b) 对 $x$ 靠近 $1$ 且 $x\neq1$, 有 $g(x)=2$, 故 $f(g(x))=f(2)=3$, 于是 $\lim_{x\to1}f(g(x))=3$.
  5. (b) 又 $\lim_{x\to1}g(x)=2$ (因 $x\neq1$ 时 $g\equiv2$), 故 $f\bigl(\lim_{x\to1}g(x)\bigr)=f(2)=3$. 两者相等.
  6. 结论: 只有**外层函数在对应点连续**时才有 $g(\lim f)=\lim g(f)$; (a) 失效是因为 $g$ 在 $1$ 间断, (b) 成立是因为 $f$ 处处连续.
- **来源**: 同上 §4.2 Ex 13

### 20. Bartle §4.3 Ex 2 — 右极限存在而左极限不存在

- **题目**: 给出一个函数, 它在某点的右极限存在而左极限不存在.
- **解答**:
  1. 取
     $$
     f(x):=\begin{cases}\sin(1/x),&x<0,\\[2pt] 0,&x>0,\end{cases}
     $$
     考察 $c=0$.
  2. 右极限: 对一切 $x>0$ 有 $f(x)=0$, 故显然 $\lim_{x\to0+}f(x)=0$.
  3. 左极限不存在. 取
     $$
     x_n:=-\frac1{2n\pi+\pi/2},\qquad y_n:=-\frac1{2n\pi+3\pi/2}\qquad(n\in\mathbb{N}).
     $$
     两者都 $<0$ 且都 $\to0^-$.
  4. 计算: $\dfrac1{x_n}=-\bigl(2n\pi+\frac\pi2\bigr)$, 故
     $$
     f(x_n)=\sin\Bigl(-\bigl(2n\pi+\tfrac\pi2\bigr)\Bigr)=-\sin\bigl(2n\pi+\tfrac\pi2\bigr)=-1 ;
     $$
     同法 $\dfrac1{y_n}=-\bigl(2n\pi+\frac{3\pi}2\bigr)$, 故 $f(y_n)=-\sin\bigl(2n\pi+\frac{3\pi}2\bigr)=1$.
  5. 于是两条从左侧趋于 $0$ 的序列给出 $f$ 值极限 $-1\neq1$, 由序列准则 $\lim_{x\to0-}f(x)$ 不存在.
- **来源**: 同上 §4.3 Ex 2

### 21. Bartle §4.3 Ex 4 — $\lim f=\infty\iff\lim 1/f=0$

- **题目**: 设 $c\in\mathbb{R}$, $f$ 定义在 $(c,\infty)$ 上且 $f(x)>0$ 对一切 $x\in(c,\infty)$. 证明 $\lim_{x\to c}f(x)=\infty$ 当且仅当 $\lim_{x\to c}\frac1{f(x)}=0$.
- **解答**:
  1. ($\Rightarrow$) 设 $\lim_{x\to c}f(x)=\infty$. 任给 $\varepsilon>0$. 在「$\lim f=\infty$」的定义中取 $\alpha:=1/\varepsilon$, 存在 $\delta>0$ 使 $x\in(c,\infty)$ 且 $0<x-c<\delta$ 时 $f(x)>1/\varepsilon$.
  2. 因 $f(x)>0$, 上式给出 $0<\dfrac1{f(x)}<\varepsilon$, 即 $\Bigl|\dfrac1{f(x)}-0\Bigr|<\varepsilon$. 故 $\lim_{x\to c}\frac1{f(x)}=0$.
  3. ($\Leftarrow$) 设 $\lim_{x\to c}\frac1{f(x)}=0$. 任给 $\alpha>0$. 在极限定义中取 $\varepsilon:=1/\alpha$, 存在 $\delta>0$ 使 $x\in(c,\infty)$ 且 $0<x-c<\delta$ 时 $\Bigl|\dfrac1{f(x)}\Bigr|<1/\alpha$.
  4. 因 $f(x)>0$, 即 $0<\dfrac1{f(x)}<\dfrac1\alpha$, 取倒数得 $f(x)>\alpha$. 故 $\lim_{x\to c}f(x)=\infty$.
  5. 要点: 两边都是把 $\alpha$ 与 $1/\alpha$ 互换, 且必须用 $f>0$ 才能取倒数保序.
- **来源**: 同上 §4.3 Ex 4

### 22. Bartle §4.3 Ex 7 — $f\le g$ 保极限不等 (as $x\to\infty$)

- **题目**: 设 $f,g$ 在 $x\to\infty$ 时都有实极限, 且 $f(x)\le g(x)$ 对一切 $x\in(a,\infty)$. 证明 $\lim_{x\to\infty}f\le\lim_{x\to\infty}g$.
- **解答**:
  1. 记 $L_1:=\lim_{x\to\infty}f(x)$, $L_2:=\lim_{x\to\infty}g(x)$. 反设 $L_1>L_2$, 取 $\varepsilon:=\dfrac{L_1-L_2}{2}>0$.
  2. 由 $f\to L_1$, 存在 $K_1$ 使 $x>K_1$ 时 $|f(x)-L_1|<\varepsilon$, 故 $f(x)>L_1-\varepsilon=\dfrac{L_1+L_2}{2}$.
  3. 由 $g\to L_2$, 存在 $K_2$ 使 $x>K_2$ 时 $|g(x)-L_2|<\varepsilon$, 故 $g(x)<L_2+\varepsilon=\dfrac{L_1+L_2}{2}$.
  4. 取 $x_0>\max\{a,K_1,K_2\}$. 则
     $$
     f(x_0)>\frac{L_1+L_2}{2}>g(x_0),
     $$
     与 $f\le g$ 在 $(a,\infty)$ 上恒成立矛盾.
  5. 故 $L_1\le L_2$. (严格不等式 $f<g$ 也不能升级为 $L_1<L_2$: 反例 $f\equiv0$, $g(x)=1/x$ 在 $(0,\infty)$ 上.)
- **来源**: 同上 §4.3 Ex 7

---

## Bartle §5 (Continuous Functions) extra exercises — 官方解答

### 23. Bartle §5.1 Ex 4(d) — $k(x)=\lfloor 1/x\rfloor$ 的连续点

- **题目**: 记 $\lfloor x\rfloor$ 为不超过 $x$ 的最大整数 (下取整). 求 $k(x):=\lfloor 1/x\rfloor$ ($x\neq0$) 的连续点.
- **解答**:
  1. 断言: $k$ 在一切 $x_0\neq0$ 且 $1/x_0\notin\mathbb{Z}$ 处连续; 在 $x_0=1/n$ ($n\in\mathbb{Z}\setminus\{0\}$) 处间断.
  2. 连续性: 设 $x_0\neq0$, $1/x_0\notin\mathbb{Z}$. 映射 $g(x):=1/x$ 在 $x_0$ 连续; $t\mapsto\lfloor t\rfloor$ 在 $t_0=1/x_0$ 连续 (因 $t_0$ 不是整数, 下取整在 $t_0$ 附近是常值). 而 $k=\lfloor\cdot\rfloor\circ g$, 由复合连续 (Lec09 Thm 2.3) $k$ 在 $x_0$ 连续.
  3. 间断性: 固定 $n\neq0$, 令 $x_0=1/n$. 先设 $n>0$ ($n<0$ 对称). 因 $x\mapsto1/x$ 在 $(0,\infty)$ 严格递减:
  4. 当 $x\uparrow x_0$ (即 $x<1/n$) 时 $1/x>n$; $x$ 足够靠近 $x_0$ 时 $n<1/x<n+1$, 故 $k(x)=n$. 于是左极限为 $n$.
  5. 当 $x\downarrow x_0$ (即 $x>1/n$) 时 $1/x<n$; $x$ 足够靠近 $x_0$ 时 $n-1<1/x<n$, 故 $k(x)=n-1$. 于是右极限为 $n-1$.
  6. 左右极限 $n\neq n-1$, 故 $k$ 在 $x_0=1/n$ 没有极限, 从而间断. 结论: $k$ 的连续点集为 $\{x\neq0:1/x\notin\mathbb{Z}\}=\mathbb{R}\setminus\bigl(\{0\}\cup\{1/n:n\in\mathbb{Z}\setminus\{0\}\}\bigr)$.
- **来源**: `exercise/Exercise07 extra exercises bartle sec5 solutions.pdf` §5.1 Ex 4(d)

### 24. Bartle §5.1 Ex 8 — 连续函数的零点集是闭集

- **题目**: 设 $f:\mathbb{R}\to\mathbb{R}$ 在 $\mathbb{R}$ 上连续, $S:=\{x\in\mathbb{R}:f(x)=0\}$ 为其零点集. 若 $(x_n)\subseteq S$ 且 $x=\lim(x_n)$, 证明 $x\in S$.
- **解答**:
  1. $f$ 在 $\mathbb{R}$ 上连续, 故在 $x$ 处连续.
  2. $(x_n)$ 满足 $x_n\to x$, 由连续的序列准则 $f(x_n)\to f(x)$.
  3. 但 $x_n\in S$ 对每 $n$ 成立, 故 $f(x_n)=0$ 对每 $n$ 成立, 于是
     $$
     f(x)=\lim_{n\to\infty}f(x_n)=\lim_{n\to\infty}0=0 ,
     $$
     即 $x\in S$.
  4. 也就是说零点集对取极限封闭 (闭集); 同理 $\{x:f(x)=g(x)\}$ 对连续 $f,g$ 也闭 (见第 28 条).
- **来源**: 同上 §5.1 Ex 8

### 25. Bartle §5.1 Ex 9 — 限制函数保持连续, 反之不然

- **题目**: 设 $A\subseteq B\subseteq\mathbb{R}$, $f:B\to\mathbb{R}$, $g$ 为 $f$ 在 $A$ 上的限制 (即 $g(x)=f(x)$, $x\in A$).
  (a) 若 $f$ 在 $c\in A$ 连续, 证 $g$ 在 $c$ 连续;
  (b) 举例说明 $g$ 在 $c$ 连续不必推出 $f$ 在 $c$ 连续.
- **解答**:
  1. (a) 设 $f$ 在 $c\in A$ 连续. 任给 $\varepsilon>0$, 存在 $\delta>0$ 使 $x\in B$ 且 $|x-c|<\delta$ 时 $|f(x)-f(c)|<\varepsilon$.
  2. (a) 取 $x\in A$ 且 $|x-c|<\delta$. 因 $A\subseteq B$, 同一不等式适用: $|f(x)-f(c)|<\varepsilon$. 而 $g(x)=f(x)$ ($x\in A$)、$g(c)=f(c)$ (因 $c\in A$), 故 $|g(x)-g(c)|<\varepsilon$. 于是 $g$ 在 $c$ 连续.
  3. (b) 取 $B=\mathbb{R}$,
     $$
     f(x):=\begin{cases}1,&x\in\mathbb{Q},\\[2pt] 0,&x\notin\mathbb{Q},\end{cases}
     $$
     它在每一点都不连续 (任何实数都是有理列与无理列的极限).
  4. (b) 取 $A:=\mathbb{Q}\subseteq B$, $c\in A$ 任意. 则 $g=f|_A$ 是常值函数 $g\equiv1$, 在 $A$ 上每点连续, 特别在 $c$ 连续.
  5. (b) 但 $f$ 在 $c$ 不连续. 故 $g=f|_A$ 连续不蕴含 $f$ 连续. 关键: 限制把「坏点」(无理点) 从定义域里删掉了, 连续性只在**剩下的点**上要求.
- **来源**: 同上 §5.1 Ex 9

### 26. Bartle §5.1 Ex 12 — 有理点上为零的连续函数恒为零

- **题目**: 设 $f:\mathbb{R}\to\mathbb{R}$ 在 $\mathbb{R}$ 上连续, 且对每个有理数 $r$ 有 $f(r)=0$. 证明 $f(x)=0$ 对一切 $x\in\mathbb{R}$.
- **解答**:
  1. 任取 $x\in\mathbb{R}$. 因 $\mathbb{Q}$ 在 $\mathbb{R}$ 中稠密, 存在有理数列 $(r_n)$ 使 $r_n\to x$.
  2. $f$ 在 $x$ 连续, 由序列准则 $f(r_n)\to f(x)$.
  3. 但每个 $r_n$ 有理, 故 $f(r_n)=0$ 对一切 $n$, 于是
     $$
     f(x)=\lim_{n\to\infty}f(r_n)=\lim_{n\to\infty}0=0 .
     $$
  4. 由 $x$ 任意, $f\equiv0$. (推论: 两个连续函数若在 $\mathbb{Q}$ 上相同, 则处处相同 —— 考察差.)
- **来源**: 同上 §5.1 Ex 12

### 27. Bartle §5.2 Ex 5 — $g\circ f$ 的极限与 $(g\circ f)(0)$ 不等

- **题目**: 设 $g(1):=0$, $g(x):=2$ ($x\neq1$), $f(x):=x+1$. 证明 $\lim_{x\to0}(g\circ f)(x)\neq(g\circ f)(0)$, 并解释为何不违反 Theorem 5.2.6 (复合的极限).
- **解答**:
  1. 对一切 $x$, $f(x)=x+1$, 而 $f(x)=1$ 当且仅当 $x=0$. 故
     $$
     (g\circ f)(x)=g(x+1)=\begin{cases}0,&x=0,\\[2pt] 2,&x\neq0.\end{cases}
     $$
  2. 特别 $(g\circ f)(0)=0$.
  3. 而 $x\to0$ 只涉及 $x\neq0$ 的点, 对这些点 $(g\circ f)(x)=2$, 故 $\lim_{x\to0}(g\circ f)(x)=2\neq0=(g\circ f)(0)$.
  4. 不矛盾的原因: Theorem 5.2.6 要求 $g$ 在 $b=f(0)=1$ 处**连续**. 但 $g$ 在 $1$ 处不连续: $\lim_{y\to1}g(y)=2\neq0=g(1)$.
  5. 即该定理的假设未满足, 结论自然可以失效. 若 $g$ 在 $f(0)$ 连续, 则 $g\circ f$ 在 $0$ 连续, 三值相等.
- **来源**: 同上 §5.2 Ex 5

### 28. Bartle §5.3 Ex 2 — $\{x\in I:f(x)=g(x)\}$ 对取极限封闭

- **题目**: 设 $I=[a,b]$, $f,g:I\to\mathbb{R}$ 在 $I$ 上连续. 证明 $E:=\{x\in I:f(x)=g(x)\}$ 具有性质: 若 $(x_n)\subseteq E$ 且 $x_n\to x_0$, 则 $x_0\in E$.
- **解答**:
  1. 先证 $x_0\in I$: 因 $a\le x_n\le b$ 对一切 $n$, 取极限 (保序) 得 $a\le x_0\le b$.
  2. 令 $h:=f-g$. 则 $h$ 在 $I$ 上连续 (连续函数之差), 且 $E=\{x\in I:h(x)=0\}$.
  3. 因 $x_n\in E$, 有 $h(x_n)=0$ 对每 $n$. 由 $h$ 在 $x_0\in I$ 连续的序列准则,
     $$
     h(x_0)=\lim_{n\to\infty}h(x_n)=\lim_{n\to\infty}0=0 .
     $$
  4. 故 $f(x_0)=g(x_0)$, 即 $x_0\in E$; 也就是 $E$ 是 $I$ 中的闭集 (相对闭).
- **来源**: 同上 §5.3 Ex 2

### 29. Bartle §5.3 Ex 6 — 对跖点同温 (antipodal points)

- **题目**: 设 $f$ 在 $[0,1]$ 上连续到 $\mathbb{R}$ 且 $f(0)=f(1)$. 证明存在 $c\in[0,\frac12]$ 使 $f(c)=f\bigl(c+\frac12\bigr)$. 并由此推出: 任何时刻地球赤道上存在温度相同的对跖点.
- **解答**:
  1. 定义 $g:\bigl[0,\frac12\bigr]\to\mathbb{R}$, $g(x):=f(x)-f\bigl(x+\tfrac12\bigr)$.
  2. 对 $x\in\bigl[0,\frac12\bigr]$ 有 $x+\frac12\in\bigl[\frac12,1\bigr]\subseteq[0,1]$, 故 $g$ 定义良好, 且作为两个连续函数之差在 $\bigl[0,\frac12\bigr]$ 上连续.
  3. 计算端点:
     $$
     g(0)=f(0)-f\bigl(\tfrac12\bigr),\qquad g\bigl(\tfrac12\bigr)=f\bigl(\tfrac12\bigr)-f(1)=f\bigl(\tfrac12\bigr)-f(0)=-g(0),
     $$
     末步用 $f(0)=f(1)$.
  4. 若 $g(0)=0$: 取 $c:=0$, 则 $f(0)=f\bigl(\frac12\bigr)$, 结论成立.
  5. 若 $g(0)\neq0$: 则 $g(0)$ 与 $g\bigl(\frac12\bigr)=-g(0)$ 异号, 即 $g(0)\,g\bigl(\frac12\bigr)<0$. 由根的存在定理 (Thm 5.3.5) 存在 $c\in\bigl(0,\frac12\bigr)$ 使 $g(c)=0$, 即 $f(c)=f\bigl(c+\frac12\bigr)$.
  6. 应用: 固定时刻, 用参数 $t\in[0,1]$ 表示赤道上经度 $2\pi t$ 的点, 令 $f(t)$ 为该点温度. 假设温度随时间连续分布, 则 $f$ 在 $[0,1]$ 连续且 $t=0$ 与 $t=1$ 是同一点故 $f(0)=f(1)$. 对跖点参数为 $t+\frac12$. 由上述结论, 存在 $c$ 使 $f(c)=f\bigl(c+\frac12\bigr)$, 即这两个对跖点温度相同.
- **来源**: 同上 §5.3 Ex 6

### 30. Bartle §5.3 Ex 11 — 用 $\sup$ 证根的存在 (sup 论证)

- **题目**: 设 $I=[a,b]$, $f:I\to\mathbb{R}$ 在 $I$ 上连续, $f(a)<0<f(b)$. 令 $W:=\{x\in I:f(x)<0\}$, $w:=\sup W$. 证明 $f(w)=0$.
- **解答**:
  1. 因 $f(a)<0$, 有 $a\in W$, 故 $W\neq\emptyset$; 又 $W\subseteq[a,b]$ 以 $b$ 为上界. 故 $w=\sup W$ 存在且 $a\le w\le b$, 即 $w\in I$.
  2. 先证 $f(w)\le0$. 对每 $n\in\mathbb{N}$, $w-\dfrac1n$ 不是 $W$ 的上界, 故存在 $x_n\in W$ 使 $w-\dfrac1n<x_n\le w$.
  3. 于是 $x_n\to w$, 且 $f(x_n)<0$ 对一切 $n$. 由 $f$ 在 $w$ 连续与极限保序 (第 22 条同理), $f(w)=\lim f(x_n)\le0$.
  4. 再证 $f(w)\ge0$. 反设 $f(w)<0$. 则 $w\neq b$ (因 $f(b)>0$), 故 $w<b$.
  5. 由 $f$ 在 $w$ 连续且 $f(w)<0$, 存在 $\delta>0$ 使 $x\in I$、$|x-w|<\delta$ 时 $f(x)<0$. 不妨设 $\delta<b-w$.
  6. 取 $x:=w+\dfrac\delta2\in(w,b)\subseteq I$, 则 $|x-w|<\delta$, 故 $f(x)<0$, 即 $x\in W$. 但 $x>w=\sup W$, 矛盾.
  7. 由 $f(w)\le0$ 与 $f(w)\ge0$ 得 $f(w)=0$. 这是根的存在定理的「上确界式」证明, 与二分法 (讲义 Thm 5.6) 并列.
- **来源**: 同上 §5.3 Ex 11

### 31. Bartle §5.3 Ex 13 — 两端极限为 $0$ 的连续函数

- **题目**: 设 $f:\mathbb{R}\to\mathbb{R}$ 连续, $\lim_{x\to-\infty}f=\lim_{x\to\infty}f=0$. 证明 $f$ 在 $\mathbb{R}$ 上有界, 且取到最大值或最小值; 并举一例说明最大值与最小值不必都取到.
- **解答**:
  1. 有界: 由两端极限为 $0$, 存在 $M>0$ 使 $|x|>M$ 时 $|f(x)|<1$. 在闭有界区间 $[-M,M]$ 上 $f$ 连续, 故有界: 存在 $K>0$ 使 $|f(x)|\le K$ ($x\in[-M,M]$).
  2. 于是 $|f(x)|\le\max\{1,K\}$ 对一切 $x\in\mathbb{R}$, 即 $f$ 在 $\mathbb{R}$ 上有界.
  3. 取到最大或最小: 若 $f\equiv0$ 则最大最小都取到 (都等于 $0$). 否则存在 $x_0$ 使 $f(x_0)\neq0$.
  4. 设 $f(x_0)>0$. 由两端极限为 $0$, 存在 $M>|x_0|$ 使 $|x|>M$ 时 $|f(x)|<f(x_0)$.
  5. 在闭区间 $[-M,M]$ 上 $f$ 连续, 由 EVT 存在 $x^*\in[-M,M]$ 使 $f(x^*)\ge f(x)$ 对一切 $x\in[-M,M]$. 因 $x_0\in[-M,M]$, 有 $f(x^*)\ge f(x_0)$.
  6. 对 $|x|>M$ 有 $f(x)<f(x_0)\le f(x^*)$. 故 $f(x^*)\ge f(x)$ 对一切 $x\in\mathbb{R}$, 即 $f$ 在 $x^*$ 取到最大值.
  7. 设 $f(x_0)<0$: 对 $-f$ 用上述论证 ($-f$ 连续、两端极限 $0$、$(-f)(x_0)>0$), 得 $-f$ 取到最大值, 即 $f$ 取到最小值.
  8. 例子: $f(x)=\dfrac1{1+x^2}$. 它连续且 $\lim_{x\to\pm\infty}f=0$. 因 $1+x^2\ge1$, 最大值 $f(0)=1$ 取到; 但 $f(x)>0$ 对一切 $x$ 而 $\inf f=0$, 故最小值取不到.
- **来源**: 同上 §5.3 Ex 13

### 32. Bartle §5.4 Ex 1 — $1/x$ 在 $[a,\infty)$ 上一致连续

- **题目**: 设 $a>0$. 证明 $f(x):=1/x$ 在 $A:=[a,\infty)$ 上一致连续.
- **解答**:
  1. 对 $x,u\in A$ 有 $x\ge a>0$, $u\ge a>0$, 故 $xu\ge a^2$, 于是
     $$
     \Bigl|\frac1x-\frac1u\Bigr|=\frac{|u-x|}{xu}\le\frac1{a^2}|x-u| .
     $$
  2. 这说明 $f$ 在 $A$ 上是 Lipschitz 的, 常数 $1/a^2$.
  3. 任给 $\varepsilon>0$, 取 $\delta:=a^2\varepsilon>0$. 则 $x,u\in A$ 且 $|x-u|<\delta$ 时
     $$
     |f(x)-f(u)|\le\frac1{a^2}|x-u|<\frac{\delta}{a^2}=\varepsilon .
     $$
  4. $\delta$ 只依赖 $\varepsilon$ (与 $a$ 固定), 不依赖 $x,u$, 故 $f$ 在 $A$ 上一致连续. 对照: $1/x$ 在 $(0,1]$ 上**不**一致连续 (端点 $0$ 处爆破).
- **来源**: 同上 §5.4 Ex 1

### 33. Bartle §5.4 Ex 2 — $1/x^2$ 在 $[1,\infty)$ 一致连续, 在 $(0,\infty)$ 不是

- **题目**: 证明 $f(x):=1/x^2$ 在 $A:=[1,\infty)$ 上一致连续, 但在 $B:=(0,\infty)$ 上不一致连续.
- **解答**:
  1. 在 $A$ 上: 对 $x,u\ge1$,
     $$
     \Bigl|\frac1{x^2}-\frac1{u^2}\Bigr|=\frac{|u-x|(u+x)}{x^2u^2}=|x-u|\Bigl(\frac1{xu^2}+\frac1{x^2u}\Bigr)\le2|x-u| ,
     $$
     因 $x,u\ge1$ 给出 $\dfrac1{xu^2}\le1$, $\dfrac1{x^2u}\le1$. 故 $f$ 在 $A$ 上 Lipschitz (常数 $2$).
  2. 任给 $\varepsilon>0$, 取 $\delta:=\varepsilon/2$. 则 $x,u\in A$、$|x-u|<\delta$ 时 $|f(x)-f(u)|\le2|x-u|<\varepsilon$. 故 $f$ 在 $A$ 上一致连续.
  3. 在 $B$ 上: 取 $x_n:=\dfrac1n$, $u_n:=\dfrac1{n+1}$, 两者都在 $B$. 则 $x_n-u_n=\dfrac1{n(n+1)}\to0$.
  4. 但
     $$
     |f(x_n)-f(u_n)|=|n^2-(n+1)^2|=2n+1\ge1
     $$
     对一切 $n$. 取 $\varepsilon_0=1$, 由非一致连续的序列判别 (Thm 5.4.2(iii) / 讲义 Exercise 6.7) $f$ 在 $B$ 上不一致连续.
  5. 机制: 在 $0$ 附近 $f'=-2/x^3$ 无界, 同样的水平间距对应越来越大的竖直落差; 把定义域切到 $[1,\infty)$ 后斜率有界, 故一致连续.
- **来源**: 同上 §5.4 Ex 2

### 34. Bartle §5.4 Ex 8 — 两个一致连续函数的复合仍一致连续

- **题目**: 设 $f,g$ 都在 $\mathbb{R}$ 上一致连续. 证明 $f\circ g$ 在 $\mathbb{R}$ 上一致连续.
- **解答**:
  1. 任给 $\varepsilon>0$. 因 $f$ 在 $\mathbb{R}$ 上一致连续, 存在 $\eta>0$ 使
     $$
     y,v\in\mathbb{R},\ |y-v|<\eta\ \Longrightarrow\ |f(y)-f(v)|<\varepsilon .
     $$
  2. 因 $g$ 在 $\mathbb{R}$ 上一致连续, 对这个 $\eta>0$ 存在 $\delta>0$ 使
     $$
     x,u\in\mathbb{R},\ |x-u|<\delta\ \Longrightarrow\ |g(x)-g(u)|<\eta .
     $$
  3. 取 $x,u\in\mathbb{R}$ 且 $|x-u|<\delta$. 则 $|g(x)-g(u)|<\eta$; 令 $y:=g(x)$, $v:=g(u)$, 由第 1 步
     $$
     |(f\circ g)(x)-(f\circ g)(u)|=|f(g(x))-f(g(u))|=|f(y)-f(v)|<\varepsilon .
     $$
  4. $\delta$ 只依赖 $\varepsilon$, 故 $f\circ g$ 在 $\mathbb{R}$ 上一致连续. (要点: 内层的 $\eta$ 由外层给定, 不能取成依赖点的 $\delta$.)
- **来源**: 同上 §5.4 Ex 8

### 35. Bartle §5.4 Ex 9 — $|f|\ge k>0$ 时 $1/f$ 一致连续

- **题目**: 设 $f$ 在 $A\subseteq\mathbb{R}$ 上一致连续, 且 $|f(x)|\ge k>0$ 对一切 $x\in A$. 证明 $1/f$ 在 $A$ 上一致连续.
- **解答**:
  1. 由 $|f(x)|\ge k>0$, $1/f$ 在 $A$ 上处处有定义. 对 $x,u\in A$,
     $$
     \Bigl|\frac1{f(x)}-\frac1{f(u)}\Bigr|=\frac{|f(u)-f(x)|}{|f(x)|\,|f(u)|}\le\frac1{k^2}|f(x)-f(u)| .
     $$
  2. 任给 $\varepsilon>0$. 由 $f$ 一致连续, 存在 $\delta>0$ 使 $x,u\in A$、$|x-u|<\delta$ 时 $|f(x)-f(u)|<k^2\varepsilon$.
  3. 对这种 $x,u$,
     $$
     \Bigl|\frac1{f(x)}-\frac1{f(u)}\Bigr|\le\frac1{k^2}|f(x)-f(u)|<\frac{k^2\varepsilon}{k^2}=\varepsilon .
     $$
  4. 故 $1/f$ 在 $A$ 上一致连续. (条件 $|f|\ge k$ 等价于 $f$ 有非零的一致下界, 排除了 $f$ 逼近 $0$ 导致倒数爆破.)
- **来源**: 同上 §5.4 Ex 9

### 36. Bartle §5.4 Ex 15 — Lipschitz 函数的和、积与平方

- **题目**: 设 $f,g$ 在 $A$ 上是 Lipschitz 函数. (a) 证 $f+g$ 在 $A$ 上 Lipschitz; (b) 若 $f,g$ 在 $A$ 上有界, 证 $fg$ 在 $A$ 上 Lipschitz; (c) 举例: $[0,\infty)$ 上的 Lipschitz 函数 $f$, 其平方 $f^2$ 不是 Lipschitz.
- **解答**:
  1. 设 $|f(x)-f(u)|\le K_1|x-u|$, $|g(x)-g(u)|\le K_2|x-u|$ 对一切 $x,u\in A$.
  2. (a) 由三角不等式
     $$
     |(f+g)(x)-(f+g)(u)|\le|f(x)-f(u)|+|g(x)-g(u)|\le(K_1+K_2)|x-u| ,
     $$
     故 $f+g$ 在 $A$ 上 Lipschitz, 常数 $K_1+K_2$.
  3. (b) 设 $|f(x)|\le M_1$, $|g(x)|\le M_2$ 对一切 $x\in A$. 插入中间项:
     $$
     f(x)g(x)-f(u)g(u)=f(x)\bigl(g(x)-g(u)\bigr)+g(u)\bigl(f(x)-f(u)\bigr),
     $$
     故
     $$
     |(fg)(x)-(fg)(u)|\le M_1K_2|x-u|+M_2K_1|x-u|=(M_1K_2+M_2K_1)|x-u| .
     $$
     即 $fg$ 在 $A$ 上 Lipschitz.
  4. (c) 取 $f(x):=x$ 在 $[0,\infty)$ 上. 则 $|f(x)-f(u)|=|x-u|$, 故 $f$ Lipschitz (常数 $1$).
  5. (c) 反设 $f^2(x)=x^2$ 在 $[0,\infty)$ 上 Lipschitz, 常数为 $K>0$. 取 $x:=K+1$, $u:=0$, 则
     $$
     (K+1)^2=|f^2(x)-f^2(0)|\le K|x-0|=K(K+1),
     $$
     约去 $K+1>0$ 得 $K+1\le K$, 矛盾. 故 $f^2$ 在 $[0,\infty)$ 上不是 Lipschitz.
  6. (c) 这不违反 (b): $f(x)=x$ 在 $[0,\infty)$ 上无界, 乘积 Lipschitz 性的充分条件未满足.
- **来源**: 同上 §5.4 Ex 15
