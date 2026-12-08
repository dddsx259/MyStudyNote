# 题集 — Ch02 Random Variables & Limit Theorems

> 对齐: `Lec/Lec02 probability theory lecture notes Ch02 讲义.md`.
> 含: (1) 练习题 (2) 课件证明.

## 课件证明

> 编号沿用教材 (`Ch2 Prop 2.1.7` = Ch.2 Proposition 2.1.7); 教材未编号的整理项标 `(自拟)`.
> 完整叙述与逐步推导见 `Lec/Lec02 probability theory lecture notes Ch02 讲义.md`.

### P1. Ch2 Prop 2.1.7 — c.d.f. 的基本性质

- **陈述**: **假设** $F_X(x)=P(X\le x)$; **结论**
  (i) 非降; (ii) $\lim_{x\to-\infty}F_X=0$, $\lim_{x\to\infty}F_X=1$;
  (iii) 右连续; (iv) $F_X(x-)=P(X<x)$; (v) $P(X=x)=F_X(x)-F_X(x-)$.
- **证明 (分步)**:
  1. (i) $a\le b\Rightarrow\{X\le a\}\subseteq\{X\le b\}$, 由单调性 $F_X(a)\le F_X(b)$.
  2. (ii)(iii)(iv) 用**概率的连续性** (见 P22): $\{X\le x_n\}\downarrow$ 或 $\uparrow$ 相应事件, 取极限即得.
  3. (v) $\{X\le x\}=\{X<x\}\,\dot\cup\,\{X=x\}$, 两边取概率相减.
- **来源**: 讲义 §2.1.3

### P2. Ch2 Prop 2.1.7 推论 — 用 c.d.f. 表示区间概率

- **陈述**: **结论** $P(a<X\le b)=F_X(b)-F_X(a)$; $P(a\le X\le b)=F_X(b)-F_X(a-)$.
- **证明 (分步)**:
  1. $\{a<X\le b\}=\{X\le b\}\setminus\{X\le a\}$ 为包含差, 故概率相减.
  2. $\{a\le X\le b\}=\{X\le b\}\setminus\{X<a\}$, 再用 $P(X<a)=F_X(a-)$.
- **来源**: 讲义 §2.1.3

### P3. Ch2 Def 2.1.9 的性质 — p.m.f. 归一与 c.d.f. 表示

- **陈述**: **假设** $X$ 离散, 取值 $x_1,x_2,\ldots$; **结论** $p_X\ge0$, $\sum_ip_X(x_i)=1$, $F_X(b)=\sum_{x_i\le b}p_X(x_i)$.
- **证明 (分步)**:
  1. $\{X=x_i\}$ 两两不交且并为 $S$, 可数可加给出归一.
  2. $\{X\le b\}=\bigcup_{x_i\le b}\{X=x_i\}$ 为可数不交并, 可数可加给出 $F_X$ 的级数式.
- **来源**: 讲义 §2.1.4

### P4. Ch2 Prop 2.2.7 — 二项的泊松极限

- **陈述**: **假设** $X_n\sim\mathrm{Bin}(n,p_n)$, $np_n\to\lambda\in(0,\infty)$; **结论** $P(X_n=k)\to e^{-\lambda}\lambda^k/k!$ 对每个固定 $k$.
- **证明 (分步)**:
  1. 写 $P(X_n=k)=\frac{n(n-1)\cdots(n-k+1)}{n^k}\cdot\frac{\lambda^k}{k!}\cdot(1-\lambda/n)^n(1-\lambda/n)^{-k}$ (取 $p_n=\lambda/n$ 情形).
  2. 首因子 $\to1$, 末因子 $\to1$, $(1-\lambda/n)^n\to e^{-\lambda}$.
  3. 三极限相乘. 一般 $p_n$ 用 $(1-p_n)^n=\exp(n\log(1-p_n))$, $n\log(1-p_n)\to-\lambda$.
- **来源**: 讲义 §2.2.5

### P5. Ch2 Prop 2.3.2 — 密度的基本性质

- **陈述**: **假设** $F_X(x)=\int_{-\infty}^xf_X$; **结论** (i) $f_X\ge0$, $\int f_X=1$; (ii) $P(X=x)=0$; (iii) $P(a\le X\le b)=\int_a^bf_X$; (iv) $F_X'=f_X$ 于可微点.
- **证明 (分步)**:
  1. 归一: $F_X(b)\to1$ 当 $b\to\infty$.
  2. 点质量: $P(X=x)\le P(x-h<X\le x)=\int_{x-h}^{x}f_X\to0$ ($h\downarrow0$), 由积分的绝对连续性.
  3. 区间: $F_X(b)-F_X(a-)=\int_a^bf_X$ (微积分基本定理).
  4. 导数: $F_X(x+h)-F_X(x)=\int_x^{x+h}f_X\Rightarrow$ 导数即 $f_X(x)$.
- **来源**: 讲义 §2.3.1

### P6. Ch2 Prop 2.3.4 — 逆变换采样

- **陈述**: **假设** $U\sim\mathrm{Unif}[0,1]$, $F$ 连续严格递增, $X=F^{-1}(U)$; **结论** $X$ 的 c.d.f. 为 $F$.
- **证明 (分步)**:
  1. 严格递增使 $F^{-1}(U)\le x\iff U\le F(x)$.
  2. $P(U\le t)=t$ 对 $t\in[0,1]$, 且 $F(x)\in[0,1]$.
  3. 故 $P(X\le x)=P(U\le F(x))=F(x)$.
  4. 一般 c.d.f. 用广义逆 $F^{-1}(u)=\inf\{x:F(x)\ge u\}$ 同一逻辑 (Tut4 Q3).
- **来源**: 讲义 §2.3.3

### P7. Ch2 Prop 2.3.8 — 高斯密度归一

- **陈述**: **结论** $\int_{-\infty}^{\infty}\varphi(x)dx=1$.
- **证明 (分步)**:
  1. 令 $I=\int e^{-x^2/2}dx$, 则 $I^2=\iint_{\mathbb{R}^2}e^{-(x^2+y^2)/2}dxdy$ (乘积积分).
  2. 极坐标 $x=r\cos\theta$, $y=r\sin\theta$, $dxdy=rdrd\theta$: $I^2=\int_0^{2\pi}\int_0^\infty e^{-r^2/2}rdrd\theta$.
  3. 内层 $=1$, 故 $I^2=2\pi$, $I=\sqrt{2\pi}$.
- **来源**: 讲义 §2.3.5

### P8. Ch2 Prop 2.3.9 — 正态的仿射变换

- **陈述**: **假设** $X\sim N(\mu,\sigma^2)$, $a\neq0$; **结论** $aX+b\sim N(a\mu+b,a^2\sigma^2)$.
- **证明 (分步)**:
  1. $a>0$: $F_Y(y)=F_X((y-b)/a)$, 求导 $f_Y=\frac1af_X((y-b)/a)$, 配成 $N(a\mu+b,a^2\sigma^2)$ 的密度.
  2. $a<0$: 不等式反向, $F_Y=1-F_X((y-b)/a)$, 求导得 $-\frac1af_X$, 即 $\frac{1}{|a|}f_X$.
  3. 亦可由 MGF: $M_{aX+b}(t)=e^{bt}M_X(at)$ + 唯一性.
- **来源**: 讲义 §2.3.5

### P9. Ch2 Prop 2.4.5 — LOTUS

- **陈述**: **假设** $X$ 有已知分布, $E|g(X)|<\infty$; **结论** 离散 $E[g(X)]=\sum_xg(x)p_X(x)$; 连续 $E[g(X)]=\int g f_X$.
- **证明 (分步, 离散)**:
  1. 令 $Y=g(X)$, 把使 $g(x)=y$ 的 $x$ 归为一组.
  2. $EY=\sum_y yP(Y=y)=\sum_y y\sum_{x:g(x)=y}p_X(x)$.
  3. 合并同类项: 每项为 $g(x)p_X(x)$, 相加即得.
  4. 连续: 简单函数逼近 + Tonelli 取极限.
- **来源**: 讲义 §2.4.2

### P10. Ch2 Prop 2.4.8 / 2.4.9 — 方差公式与仿射

- **陈述**: **结论** $\mathrm{Var}(X)=E[X^2]-(EX)^2$; $\mathrm{Var}(aX+b)=a^2\mathrm{Var}(X)$.
- **证明 (分步)**:
  1. 记 $\mu=EX$, 展开 $(X-\mu)^2=X^2-2\mu X+\mu^2$ 并取期望.
  2. 仿射: $aX+b-(a\mu+b)=a(X-\mu)$, 平方取期望得 $a^2\mathrm{Var}(X)$.
- **来源**: 讲义 §2.4.3

### P11. Ch2 Prop 2.5.7 / 2.5.8 — 联合 LOTUS 与期望的线性性

- **陈述**: **假设** $g$ 使期望存在; **结论** $E[g(X,Y)]=\sum_x\sum_yg\,p_{X,Y}$ 或 $\iint g\,f_{X,Y}$; 且 $E[\sum_ia_iX_i]=\sum_ia_iEX_i$ (无需独立).
- **证明 (分步)**:
  1. 联合 LOTUS: 对 $Z=g(X,Y)$ 的取值分组求和 (同 P9).
  2. 线性性: 取 $g(x,y)=a_1x+a_2y$, 由二重和的可交换性分离.
  3. 多变量对 $n$ 归纳; 连续情形用 Fubini/Tonelli.
- **来源**: 讲义 §2.5.5

### P12. Ch2 Ex 2.5.9 / 2.5.10 — coupon collector 双结论

- **陈述**: **结论** $n$ 次后不同种类数期望 $N\bigl(1-(1-1/N)^n\bigr)$; 集齐时间 $ET=N\sum_{j=1}^N1/j$.
- **证明 (分步)**:
  1. $X=\sum_{i=1}^NI_i$, $I_i=\mathbf{1}_{\{i\text{ 出现}\}}$; $EI_i=1-(1-1/N)^n$; 线性性.
  2. 集齐: $T=\sum_{i=0}^{N-1}Y_i$, $Y_i\sim\mathrm{Geom}((N-i)/N)$, $EY_i=N/(N-i)$.
  3. 线性性求和, 换指标 $j=N-i$ 得 $N H_N$.
- **来源**: 讲义 §2.5.6

### P13. Ch2 Prop 2.6.2 — 期望的因子化

- **陈述**: **假设** $X\perp\!\!\!\perp Y$, 期望存在; **结论** $E[g(X)h(Y)]=E[g(X)]E[h(Y)]$.
- **证明 (分步)**:
  1. 离散: $p_{X,Y}=p_Xp_Y$, 二重和分离为两个一重和之积.
  2. 连续: 同理用 Fubini 分离 $\iint g(x)h(y)f_X(x)f_Y(y)dxdy$.
- **来源**: 讲义 §2.6.2

### P14. Ch2 Def 2.6.3 / Prop 2.6.4 — 协方差与和的方差

- **陈述**: **结论** $\mathrm{Cov}(X,Y)=E[XY]-EX\,EY$; $\mathrm{Var}(\sum_iX_i)=\sum_i\mathrm{Var}(X_i)+2\sum_{i<j}\mathrm{Cov}(X_i,X_j)$.
- **证明 (分步)**:
  1. 展开 $E[(X-\mu)(Y-\nu)]$, 用线性性得 $E[XY]-\mu\nu$.
  2. 和的方差: 展开 $(\sum_i(X_i-\mu_i))^2$ 为二重和; $i=j$ 项为方差, $i\neq j$ 项成对出现为 $2\mathrm{Cov}$.
  3. 独立时 $\mathrm{Cov}=0$ (由 P13), 故方差可加.
- **来源**: 讲义 §2.6.2

### P15. Ch2 §2.6.4 — 卷积公式

- **陈述**: **假设** $Z=X+Y$; **结论** 离散 $p_Z(z)=\sum_xp_{X,Y}(x,z-x)$ (独立时 $\sum_xp_X(x)p_Y(z-x)$); 连续 $f_Z(z)=\int f_{X,Y}(z-y,y)dy$ (独立时 $\int f_X(z-y)f_Y(y)dy$).
- **证明 (分步)**:
  1. 离散: $\{Z=z\}=\bigcup_x\{X=x,Y=z-x\}$ 不交并, 求和.
  2. 连续: $F_Z(z)=\iint_{x+y\le z}f_{X,Y}$, 对 $z$ 求导 (微积分基本定理) 得密度.
  3. 独立时代入乘积分解.
- **来源**: 讲义 §2.6.4

### P16. Ch2 Thm 2.6.8 — 独立正态之和

- **陈述**: **假设** $X_i\sim N(\mu_i,\sigma_i^2)$ 独立; **结论** $\sum_iX_i\sim N(\sum_i\mu_i,\sum_i\sigma_i^2)$.
- **证明 (分步, 卷积 + 配方)**:
  1. 取 $n=2$, $\mu_i=0$: $f_{X_1+X_2}(z)=\int\frac{1}{\sqrt{2\pi}\sigma_1}e^{-(z-y)^2/(2\sigma_1^2)}\frac{1}{\sqrt{2\pi}\sigma_2}e^{-y^2/(2\sigma_2^2)}dy$.
  2. 指数配成 $\frac{s^2}{\sigma_1^2\sigma_2^2}(y-\frac{\sigma_2^2}{s^2}z)^2+\frac{z^2}{s^2}$, $s^2=\sigma_1^2+\sigma_2^2$.
  3. 对 $y$ 积掉高斯核, 得 $\frac{1}{\sqrt{2\pi}s}e^{-z^2/(2s^2)}$.
  4. 均值由平移, 多个由归纳; 或直接用 MGF (P17).
- **来源**: 讲义 §2.6.4

### P17. Ch2 Prop 2.7.2 / Prop 2.7.4 / Thm 2.7.3 — MGF 三件套

- **陈述**: **结论** (a) $X\perp\!\!\!\perp Y\Rightarrow M_{X+Y}=M_XM_Y$; (b) $M_X^{(k)}(0)=E[X^k]$ (可交换求导时); (c) 含 0 开区间上 MGF 相同 $\Rightarrow$ 同分布.
- **证明 (分步)**:
  1. (a) $E[e^{t(X+Y)}]=E[e^{tX}e^{tY}]=E[e^{tX}]E[e^{tY}]$ (P13).
  2. (b) 在积分号下求 $k$ 次 $\partial_t$, 得 $\int x^ke^{tx}f$; 令 $t=0$.
  3. (c) 超出本课证法范围: 借特征函数 $\varphi(t)=E[e^{itX}]$ 与 Lévy 连续性定理的唯一性; 本课作识别分布工具.
- **来源**: 讲义 §2.7

### P18. Ch2 Thm 2.8.1 / 2.8.2 — Markov 与 Chebyshev 不等式

- **陈述**: **结论** $X\ge0$, $a>0$ 时 $P(X\ge a)\le EX/a$; 均值 $\mu$ 方差有限时 $P(|X-\mu|\ge a)\le\mathrm{Var}(X)/a^2$.
- **证明 (分步)**:
  1. 逐点 $X\ge a\mathbf{1}_{\{X\ge a\}}$, 取期望得 Markov.
  2. 对 $(X-\mu)^2\ge0$ 用 Markov, 阈值 $a^2$, 即 Chebyshev.
- **来源**: 讲义 §2.8.1–2.8.2

### P19. Ch2 Thm 2.8.4 — 弱大数定律

- **陈述**: **假设** $X_i$ i.i.d., $EX_i=\mu$, $\mathrm{Var}(X_i)=\sigma^2<\infty$; **结论** $\bar X_n\xrightarrow{P}\mu$.
- **证明 (分步)**:
  1. 线性性给 $E\bar X_n=\mu$; 独立方差可加给 $\mathrm{Var}(\bar X_n)=\sigma^2/n$.
  2. 对 $\bar X_n$ 用 Chebyshev: $P(|\bar X_n-\mu|\ge\varepsilon)\le\sigma^2/(n\varepsilon^2)$.
  3. 右端 $\to0$ 对每个 $\varepsilon>0$, 故依概率收敛.
- **来源**: 讲义 §2.8.4

### P20. Ch2 Thm 2.8.7 — 中心极限定理 (MGF 版)

- **陈述**: **假设** $X_i$ i.i.d., 均值 $\mu$, 方差 $\sigma^2\in(0,\infty)$, 且 MGF 在 0 邻域存在; **结论** $\frac{1}{\sigma\sqrt n}\sum(X_i-\mu)\xrightarrow{d}N(0,1)$.
- **证明 (分步)**:
  1. 中心化标准化: $Y_i=(X_i-\mu)/\sigma$, $EY_i=0$, $EY_i^2=1$.
  2. $S_n=n^{-1/2}\sum_iY_i$ 的 MGF 为 $[M_Y(t/\sqrt n)]^n$ (独立性).
  3. Taylor: $M_Y(u)=1+u^2/2+o(u^2)$, 取 $u=t/\sqrt n$.
  4. $[1+t^2/(2n)+o(1/n)]^n\to e^{t^2/2}$, 即 $N(0,1)$ 的 MGF; 由唯一性得依分布收敛.
- **来源**: 讲义 §2.8.5

### P21. 指示变量和的方差 (自拟) (variance of an indicator sum via the second moment)

- **陈述**: **假设** $I_j\in\{0,1\}$, $S=\sum_jI_j$, $p_j=EI_j$; **结论** $E[S^2]=\sum_jE[I_j]+\sum_{j\neq k}E[I_jI_k]$; 若 $j\neq k$ 时 $E[I_jI_k]=p_jp_k$, 则 $\mathrm{Var}(S)=\sum_jp_j(1-p_j)$.
- **证明 (分步)**:
  1. $I_j^2=I_j$ 故 $E[S^2]=\sum_jE[I_j]+\sum_{j\neq k}E[I_jI_k]$.
  2. 用 $\mathrm{Var}(S)=E[S^2]-(ES)^2$ 与 $\sum_{j\neq k}p_jp_k=(\sum_jp_j)^2-\sum_jp_j^2$.
  3. 相消得 $\sum_jp_j-\sum_jp_j^2=\sum_jp_j(1-p_j)$.
- **来源**: 讲义 §2.5

### P22. 概率的连续性 (自拟) (continuity of probability)

- **陈述**: **结论** $A_n\uparrow A\Rightarrow P(A_n)\to P(A)$; $A_n\downarrow A\Rightarrow P(A_n)\to P(A)$.
- **证明 (分步)**:
  1. 递增情形令 $B_1=A_1$, $B_k=A_k\setminus A_{k-1}$: 两两不交, $\bigcup_{k\le n}B_k=A_n$, $\bigcup_kB_k=A$.
  2. 可数可加: $P(A)=\sum_kP(B_k)=\lim_n\sum_{k\le n}P(B_k)=\lim_nP(A_n)$.
  3. 递减情形对补集用递增情形.
- **来源**: 讲义 §2.1.3 (P1 的引理)

## 练习题

### 1. 两枚硬币头数 CDF

- **题目**: 两枚公平硬币, 正面数 $X$ 的 CDF (右连续).
- **思路**: $P(X=k)$ 为 $1/4,1/2,1/4$; 阶梯函数跳跃为点质量.
- **来源**: Lec Ch02 例题要点

### 2. 优惠券 — 种类数期望

- **题目**: $N$ 种卡, i.i.d. 均匀抽. $n$ 次后不同种类数期望.
- **思路**: 指示 $I_j$, $E[\sum I_j]=N(1-(1-1/N)^n)$.
- **来源**: Lec Ch02 coupon collector

### 3. 优惠券 — 集齐时间

- **题目**: 集齐 $N$ 种等待 $T$ 的期望.
- **思路**: $T_j\sim\mathrm{Geom}((N-j+1)/N)$; $ET=N\sum_{j=1}^N 1/j$.
- **来源**: Lec Ch02 coupon collector

### 4. 两 Unif[0,1] 之和

- **题目**: $X,Y$ i.i.d. $\mathrm{Unif}[0,1]$, 求 $X+Y$ 的 PDF.
- **思路**: 卷积; 三角密度 $z$ 与 $2-z$ 在 $[0,2]$.
- **来源**: Lec Ch02 例题要点

### 5. MGF 与泊松/正态可加

- **题目**: 用 MGF 说明独立泊松参数可加, 独立正态和仍正态.
- **思路**: $M_{X+Y}=M_X M_Y$; 识别指数型.
- **来源**: Lec Ch02 例题要点

### 6. 正反面差 PMF (HW2 Q1)

- **题目**: $X=\#$heads $-\#$tails, $n$ 次抛; $n=3$ 公平币 PMF.
- **思路**: $X=2H-n$; $H\sim\mathrm{Bin}(n,1/2)$.
- **来源**: HW2 Q1 / `assignment/Homework02 解答.md`

### 7. 二次密度归一化 (HW2 Q2)

- **题目**: $f=c(4x-2x^2)$ on $(0,2)$; 求 $c$, $P(1/2<X<3/2)$, $EX$, $\mathrm{Var}$.
- **思路**: 积分归一; $E(X^2)-(EX)^2$.
- **来源**: HW2 Q2

### 8. max / min 的 CDF (HW2 Q3)

- **题目**: i.i.d. 共同 $F$, 求 $F_{\max}$, $F_{\min}$.
- **思路**: $F^n$; $1-(1-F)^n$.
- **来源**: HW2 Q3

### 9. 不同生日个数 (HW2 Q4)

- **题目**: 100 人 / 365 天, $X=$ 不同生日数; $EX$, $\mathrm{Var}(X)$.
- **思路**: $X=\sum I_j$; $p=1-(364/365)^{100}$; 协方差用 $P(I_j=I_k=1)$.
- **来源**: HW2 Q4

### 10. 单位圆盘均匀 (HW2 Q5)

- **题目**: 求 $C$ 与边缘 $f_X$.
- **思路**: $C=1/\pi$; $f_X(x)=2\sqrt{1-x^2}/\pi$ ($|x|\le 1$).
- **来源**: HW2 Q5

### 11. 四发 vs 两发飞机 (Tut3 Q1)

- **题目**: 何时四发优于两发.
- **思路**: Binomial 尾概率; 化简得 $p\ge 2/3$.
- **来源**: Tut3 / `tut/Tut03 总结.md`

### 12. 负二项 PMF (Tut3 Q2)

- **题目**: 推导 $P(X=n)=\binom{n-1}{r-1}p^r(1-p)^{n-r}$.
- **思路**: 前 $n-1$ 次恰 $r-1$ 正面 + 第 $n$ 次正面.
- **来源**: Tut3 Q2

### 13. Coupon 等待 $P(X>n)$ (Tut3 Q3)

- **题目**: $m$ 类结果, 容斥写 $P(X>n)$, $P(X=n)$.
- **思路**: $A_i$ 未出现 $i$; HW1 容斥.
- **来源**: Tut3 Q3

### 14. Geom / Exp 无记忆 (Tut3 Q4)

- **题目**: 证 memoryless.
- **思路**: 条件概率比; Exp 用生存函数 $e^{-\lambda x}$.
- **来源**: Tut3 Q4

### 15. 密度混合与乘积 (Tut4 Q1)

- **题目**: $\lambda f+(1-\lambda)g$ 是否密度? $fg$?
- **思路**: 混合是; 乘积一般否 (需归一化).
- **来源**: Tut4 / `tut/Tut04 总结.md`

### 16. 常见分布矩 (Tut4 Q2)

- **题目**: Geom / NB / Poisson / Unif / Exp / Gamma 的 $E$, $\mathrm{Var}$.
- **思路**: 见 Tut4 总结表; 注意 Geom 支撑约定.
- **来源**: Tut4 Q2

### 17. 逆变换采样一般情形 (Tut4 Q3)

- **题目**: $F^{-1}(U)\stackrel{d}{=}X$, $F^{-1}(u)=\inf\{x:F(x)\ge u\}$.
- **思路**: $F^{-1}(u)\le x\iff u\le F(x)$.
- **来源**: Tut4 Q3


### 18. Tut5 Q1 — 联合质量 / $U=X+Y$ / $V=X-Y$

- **题目**: $f(x,y)=C/[(x+y-1)(x+y)(x+y+1)]$; 求 $C$, $U$, $V$ 的 PMF.
- **思路**: 按 $u=x+y$ 切片 + 部分分式; $C=2$, $P(U=u)=2/(u(u+1))$.
- **来源**: `tut/Tut05`

### 19. Tut5 Q2–Q4 — max/min; $XY$ 与 $Z^2$; 正态和差独立

- **题目**: i.i.d. 的 max/min 密度; Unif 下 $P(XY<Z^2)=5/9$; $N(\mu,\sigma^2)$ 的 $X\pm Y$ 独立 (MGF).
- **思路**: CDF 求导; $f_{XY}=-\log w$; 联合 MGF 因子化 / 联合正态+协方差 0.
- **来源**: Tut5

### 20. HW3 Q1 — 独立几何之和

- **题目**: $X\sim\mathrm{Geom}(\alpha)$, $Y\sim\mathrm{Geom}(\beta)$ 独立 (从 1 起); $P(X+Y=n)$.
- **思路**: 卷积; $\alpha=\beta$ 得 $\mathrm{NegBin}(2,\alpha)$; 异参用几何级数.
- **来源**: `assignment/Homework03`

### 21. HW3 Q2 — 联合密度下 $X+Y$ 的 PDF

- **题目**: $f(x,y)=\frac12(x+y)e^{-(x+y)}$ ($x,y\ge 0$); 求 $f_{X+Y}$.
- **思路**: 区域积分得 CDF 再求导; 得 $\frac{z^2}{2}e^{-z}$ ($z\ge 0$).
- **来源**: `assignment/Homework03`

### 22. Tut6/Tut7 — 独立 Poisson 之和

- **题目**: $X_i\sim\mathrm{Poisson}(\lambda_i)$ 独立; 证 $\sum X_i\sim\mathrm{Poisson}(\sum\lambda_i)$.
- **思路**: PGF 乘积 / 卷积归纳.
- **来源**: `tut/Tut06`, `tut/Tut07`
