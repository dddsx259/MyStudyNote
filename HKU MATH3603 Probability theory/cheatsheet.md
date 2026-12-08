# MATH3603 Cheatsheet

> 词条 / 公式 / 定理速查; 对话中学到的内容会增量追加.
> **分区规则**: 一级分区按原 lecture notes 的**陈述类型** (Definition / Proposition / Lemma / Theorem / Corollary / Example); 各区内再按章分子节.
> **编号规则**: 每条标原文编号, 形式 `Ch2 Def 2.1.6` (即教材 Ch.2, Definition 2.1.6); 教材/讲义未单独编号而本表自行整理的条目标 `(自拟)`.
> **命名规则**: 优先讲义中文标题, 并附严谨英文全称; 自拟名必须标 `(自拟)`; 禁止只写缩写.
> **内容规则**: 定义 / 定理 / 命题 / 推论 / 带保证的公式一律写清 **假设** 与 **结论** (定义用 **定义**); 证明见对应 `Lec/*讲义.md`, 本表只留可考陈述.
> **勾选**: 顶层 `- [ ]` 标记是否已手写整理入 HandCS 或已决定省略; 本课闭卷无 CS, 勾选仅作本地进度标记. 新增词条默认未勾选.
> **范数记号**: 一律写 `\lVert\cdot\rVert`.

---

## Definitions / 定义

### Chapter 1

- [ ] **Ch1 Def 1.1.1 — 样本空间 (sample space)** $S$:
    + **假设**: 一次随机实验 (experiment) 已指定
    + **定义**: 该实验所有可能结果 (outcome) 的集合

- [ ] **Ch1 Def 1.1.5 — 事件 (event)**:
    + **假设**: 样本空间 $S$ 已给定
    + **定义**: 本讲义中事件就是 $S$ 的任一子集; 事件发生 $\iff\omega\in E$

- [ ] **Ch1 Def 1.1.8 — 概率 (probability)** $P$:
    + **假设**: 样本空间 $S$ 与事件类 $\mathcal{F}$
    + **定义**: 集合函数 $P:\mathcal{F}\to[0,1]$ 满足 (i) $0\le P(A)\le1$; (ii) $P(S)=1$; (iii) 互斥事件列 $A_1,A_2,\ldots$ 有 $P(\bigcup_{i\ge1}A_i)=\sum_{i\ge1}P(A_i)$ (可数可加性, countable additivity)
    + **注**: $P(2)$ 无意义; 须写 $P(\{2\})$

- [ ] **Ch1 Def 1.1.9 — 概率空间 (probability space)**:
    + **定义**: 三元组 $(S,\mathcal{F},P)$: 样本空间 / 事件类 / 概率函数

- [ ] **Ch1 Def 1.2.1 — 条件概率 (conditional probability)**:
    + **假设**: $P(B)>0$
    + **定义**: $P(A\mid B):=P(A\cap B)/P(B)$

- [ ] **Ch1 Def 1.2.3 — 划分 (partition)** $\{F_1,\ldots,F_n\}$:
    + **定义**: 两两互斥且 $\bigcup_j F_j=S$; 全概率公式中常再要求 $P(F_j)>0$

- [ ] **Ch1 Def 1.3.1 — 两事件独立 (independent events)**:
    + **假设**: 事件 $A,B$
    + **定义**: $P(A\cap B)=P(A)P(B)$
    + **注**: $P(B)>0$ 时等价于 $P(A\mid B)=P(A)$; 互斥且 $P(A),P(B)>0$ $\Rightarrow$ 不独立

- [ ] **Ch1 Def 1.3.3 — 相互独立 (mutual / joint independence)**:
    + **假设**: 事件 $A_1,\ldots,A_n$
    + **定义**: 对每个 $\varnothing\neq J\subseteq\{1,\ldots,n\}$, $|J|\ge2$, 有 $P(\bigcap_{j\in J}A_j)=\prod_{j\in J}P(A_j)$
    + **注**: 须验证**所有**子集 (不止两两); 两两独立 $\not\Rightarrow$ 相互独立

### Chapter 2

- [ ] **Ch2 Def 2.1.1 — 随机变量 (random variable)** $X$:
    + **假设**: 概率空间 $(S,\mathcal{F},P)$
    + **定义**: 函数 $X:S\to\mathbb{R}$; $\{X\in B\}=\{\omega:X(\omega)\in B\}$, $P(X=x)=P(\{\omega:X(\omega)=x\})$
    + **注**: 测度论需可测性 (Ch2 Rem 2.1.2); 本课略

- [ ] **Ch2 Def 2.1.6 — 累积分布函数 (cumulative distribution function, c.d.f.)** $F_X$:
    + **定义**: $F_X(x):=P(X\le x)$, $x\in\mathbb{R}$
    + **作用**: 决定所有区间概率: $P(a<X\le b)=F_X(b)-F_X(a)$

- [ ] **Ch2 Def 2.1.9 — 离散随机变量与概率质量函数 (discrete random variable and p.m.f.)**:
    + **定义**: 取值落在有限/可数集 $\Rightarrow$ 离散; $p_X(x):=P(X=x)$
    + **性质**: $p_X\ge0$, $\sum_i p_X(x_i)=1$, $F_X(b)=\sum_{x_i\le b}p_X(x_i)$; 反之 $p_X(x)=F_X(x)-F_X(x-)$

- [ ] **Ch2 Def 2.2.1 — 伯努利分布 (Bernoulli distribution)**:
    + **定义**: $P(X=1)=p$, $P(X=0)=1-p$; 记 $X\sim\mathrm{Bernoulli}(p)$
    + **归一**: $p+(1-p)=1$

- [ ] **Ch2 Def 2.2.2 — 指示随机变量 (indicator random variable)**:
    + **定义**: $\mathbf{1}_A(\omega)=1$ 若 $\omega\in A$, 否则 $0$
    + **结论**: $\mathbf{1}_A\sim\mathrm{Bernoulli}(P(A))$

- [ ] **Ch2 Def 2.2.3 — 二项分布 (binomial distribution)**:
    + **假设**: $n$ 次独立伯努利试验, 成功概率 $p$; $X=$ 成功数
    + **定义**: $X\sim\mathrm{Bin}(n,p)$; $P(X=k)=\binom{n}{k}p^k(1-p)^{n-k}$, $k=0,\ldots,n$
    + **归一**: 二项式定理

- [ ] **Ch2 Def 2.2.4 — 几何分布 (geometric distribution)**:
    + **定义**: $X=$ 首次成功所需试验次数 (从 $1$ 起); $P(X=k)=(1-p)^{k-1}p$, $k\ge1$; $EX=1/p$
    + **注**: 另一约定"失败次数"从 $0$ 起, PMF $=(1-p)^kp$; 勿混用

- [ ] **Ch2 Def 2.2.5 — 负二项分布 (negative binomial distribution)**:
    + **定义**: $X=$ 取得第 $r$ 次成功所需试验次数; $P(X=k)=\binom{k-1}{r-1}p^{r}(1-p)^{k-r}$, $k\ge r$
    + **结构**: $r$ 段独立几何等待之和

- [ ] **Ch2 Def 2.2.6 — 泊松分布 (Poisson distribution)**:
    + **定义**: $P(X=k)=e^{-\lambda}\lambda^{k}/k!$, $k\ge0$; 记 $X\sim\mathrm{Poisson}(\lambda)$
    + **归一**: $e^{-\lambda}e^{\lambda}=1$; 矩 $EX=\mathrm{Var}(X)=\lambda$

- [ ] **Ch2 Def 2.3.1 — 连续随机变量与概率密度函数 (continuous random variable and p.d.f.)**:
    + **假设**: 存在非负可积 $f_X$
    + **定义**: $F_X(x)=\int_{-\infty}^{x}f_X(u)\,du$; 密度**不是**概率
    + **公式**: $P(a<X\le b)=\int_a^bf_X$; $P(x<X\le x+\Delta x)\approx f_X(x)\Delta x$

- [ ] **Ch2 Def 2.3.3 — 均匀分布 (uniform distribution)**:
    + **定义**: $f_X(x)=\frac{1}{b-a}$ on $[a,b]$, 否则 $0$; $F_X(x)=\frac{x-a}{b-a}$ on $[a,b]$

- [ ] **Ch2 Def 2.3.5 — 指数分布 (exponential distribution)**:
    + **定义**: $f_X(x)=\lambda e^{-\lambda x}$ ($x\ge0$); $F_X(x)=1-e^{-\lambda x}$; 生存函数 $P(X>x)=e^{-\lambda x}$
    + **注**: 泊松过程首次事件等待时间 (Ch.5)

- [ ] **Ch2 Def 2.3.6 — 伽马分布 (gamma distribution)**:
    + **定义**: $f_X(x)=\frac{\lambda^{\alpha}}{\Gamma(\alpha)}x^{\alpha-1}e^{-\lambda x}$ ($x>0$), $\Gamma(\alpha)=\int_0^\infty e^{-u}u^{\alpha-1}du$
    + **性质**: $\Gamma(\alpha+1)=\alpha\Gamma(\alpha)$, $\Gamma(n)=(n-1)!$; $\alpha\in\mathbb{N}$ 时即第 $\alpha$ 次事件等待时间

- [ ] **Ch2 Def 2.3.7 — 正态分布 (normal distribution)**:
    + **定义**: $f_X(x)=\frac{1}{\sqrt{2\pi}\sigma}\exp\bigl(-\frac{(x-\mu)^2}{2\sigma^2}\bigr)$; 标准正态 $\varphi,\Phi$
    + **公式**: $f_X(x)=\frac{1}{\sigma}\varphi\bigl(\frac{x-\mu}{\sigma}\bigr)$

- [ ] **Ch2 Def 2.4.1 — 期望 (expectation)**:
    + **定义 (离散)**: $EX=\sum_x x\,p_X(x)$; **(连续)**: $EX=\int x\,f_X(x)dx$, 只要良定义 (绝对收敛)
    + **注**: $\int|x|f=\infty$ 时 $EX$ 未定义 (如柯西分布)

- [ ] **Ch2 Def 2.4.6 — 矩 (moments)**:
    + **定义**: 第 $k$ 阶矩 $E[X^{k}]$; 第 $k$ 阶中心矩 $E[(X-EX)^{k}]$

- [ ] **Ch2 Def 2.4.7 — 方差与标准差 (variance and standard deviation)**:
    + **定义**: $\mathrm{Var}(X)=E[(X-EX)^{2}]$; $\mathrm{SD}(X)=\sqrt{\mathrm{Var}(X)}$
    + **意义**: 围绕均值的离散程度; 与 $X$ 同量纲

- [ ] **Ch2 Def 2.5.1 — 随机向量 (random vector)**:
    + **定义**: $\mathbf{X}=(X_1,\ldots,X_d):S\to\mathbb{R}^{d}$, 同一概率空间上; 分量称**联合分布**

- [ ] **Ch2 Def 2.5.3 — 联合累积分布函数 (joint c.d.f.)**:
    + **定义**: $F_{X,Y}(x,y)=P(X\le x,Y\le y)$; 高维同理
    + **边缘**: $F_X(x)=\lim_{y\to\infty}F_{X,Y}(x,y)$; 反之不真 (边缘 $\not\Rightarrow$ 联合)

- [ ] **Ch2 Def 2.5.4 — 联合概率质量函数 (joint p.m.f.)**:
    + **定义**: $p_{X,Y}(x,y)=P(X=x,Y=y)$; 边缘 $p_X(x)=\sum_y p_{X,Y}(x,y)$
    + **公式**: $F_{X,Y}(x,y)=\sum_{u\le x}\sum_{v\le y}p_{X,Y}(u,v)$; 矩形概率用左极限

- [ ] **Ch2 Def 2.5.5 — 联合概率密度函数 (joint p.d.f.)**:
    + **定义**: $F_{X,Y}(x,y)=\int_{-\infty}^x\int_{-\infty}^y f_{X,Y}$; 边缘 $f_X(x)=\int f_{X,Y}(x,y)dy$
    + **公式**: $f_{X,Y}=\partial^2F_{X,Y}/\partial x\partial y$ (二阶可微时)

- [ ] **Ch2 Def 2.6.1 — 随机变量独立 (independence of two random variables)**:
    + **定义**: 对一切适当 $A,B$: $P(X\in A,Y\in B)=P(X\in A)P(Y\in B)$; 记 $X\perp\!\!\!\perp Y$
    + **等价**: $F_{X,Y}=F_XF_Y$ $\iff$ $p_{X,Y}=p_Xp_Y$ (离散) $\iff$ $f_{X,Y}=f_Xf_Y$ a.e. (连续)
    + **性质**: 不相交独立组的函数仍独立

- [ ] **Ch2 Def 2.6.3 — 协方差 (covariance)**:
    + **假设**: 二阶矩有限
    + **定义**: $\mathrm{Cov}(X,Y)=E[(X-EX)(Y-EY)]=E[XY]-EX\,EY$
    + **性质**: 对称; $\mathrm{Cov}(X,X)=\mathrm{Var}(X)$

- [ ] **Ch2 Def 2.6.5 — 不相关 (uncorrelated)**:
    + **定义**: $\mathrm{Cov}(X,Y)=0$
    + **注**: 独立 $\Rightarrow$ 不相关; 反之不真 (Ch2 Ex 2.6.6); 二元正态族内等价

- [ ] **Ch2 Def 2.7.1 — 矩母函数 (moment generating function, m.g.f.)**:
    + **定义**: $M_X(t)=E[e^{tX}]$, 对使期望有限的 $t$
    + **存在域**: 含 0 的区间 (可退化); $\mathrm{Exp}(\lambda)$ 仅 $t<\lambda$; 柯西对 $t\neq0$ 全无

- [ ] **Ch2 Def 2.8.3 — 依概率收敛 (convergence in probability)**:
    + **定义**: 对一切 $\varepsilon>0$, $P(|Z_n-Z|>\varepsilon)\to0$; 记 $Z_n\xrightarrow{P}Z$

- [ ] **Ch2 Def 2.8.6 — 依分布收敛 (convergence in distribution)**:
    + **定义**: $F_{Z_n}(x)\to F_Z(x)$ 在 $F_Z$ 的每个连续点; 记 $Z_n\xrightarrow{d}Z$
    + **注**: 比依概率收敛弱 ($\xrightarrow{P}\Rightarrow\xrightarrow{d}$)

### Chapter 3

- [ ] **Ch3 Def 3.1.1 — 离散情形的条件分布 (conditional distribution: discrete case)**:
    + **假设**: $X,Y$ 联合离散, $p_X(x)>0$
    + **定义**: $p_{Y\mid X}(y\mid x)=p_{X,Y}(x,y)/p_X(x)$; $F_{Y\mid X}(y\mid x)=P(Y\le y\mid X=x)$
    + **性质**: 对固定 $x$ 是普通分布 ($\sum_y p_{Y\mid X}=1$)

- [ ] **Ch3 Def 3.2.1 — 给定 $X=x$ 的条件期望 (conditional expectation given $X=x$)**:
    + **假设**: $p_X(x)>0$, 和式绝对收敛
    + **定义**: $E[Y\mid X=x]=\sum_y y\,p_{Y\mid X}(y\mid x)$; 记 $m(x)$

- [ ] **Ch3 Def 3.2.2 — 给定随机变量的条件期望 (conditional expectation given a random variable)**:
    + **定义**: $E[Y\mid X]:=m(X)$, 是**随机变量** ($X$ 的函数, 只含 $X$ 可读信息)
    + **注**: $E[Y\mid X=x]$ 是数; 一般事件 $E[Y\mid A]=\sum_y y\,P(Y=y\mid A)$

- [ ] **Ch3 Def 3.3.1 — 连续情形的条件 c.d.f. 与 p.d.f.**:
    + **假设**: $(X,Y)$ 联合连续, $f_X(x)>0$
    + **定义**: $f_{Y\mid X}(y\mid x)=f_{X,Y}(x,y)/f_X(x)$; $F_{Y\mid X}(y\mid x)=\int_{-\infty}^yf_{Y\mid X}$
    + **公式**: $P(Y\in A\mid X=x)=\int_Af_{Y\mid X}(y\mid x)dy$ ($A$ 可依赖 $x$)

- [ ] **Ch3 Def 3.3.2 — 连续情形的条件期望 (conditional expectation: continuous case)**:
    + **假设**: $f_X(x)>0$
    + **定义**: $E[Y\mid X=x]=\int y\,f_{Y\mid X}(y\mid x)dy$; $E[Y\mid X]=m(X)$

- [ ] **Ch3 Def 3.3.3 — 二元正态密度 (bivariate normal density)**:
    + **假设**: $\mu_X,\mu_Y\in\mathbb{R}$; $\sigma_X,\sigma_Y>0$; $-1<\rho<1$; 记 $u=\frac{x-\mu_X}{\sigma_X}$, $v=\frac{y-\mu_Y}{\sigma_Y}$
    + **定义**: $f_{X,Y}(x,y)=\dfrac{1}{2\pi\sigma_X\sigma_Y\sqrt{1-\rho^{2}}}\exp\Bigl\{-\dfrac{u^{2}-2\rho uv+v^{2}}{2(1-\rho^{2})}\Bigr\}$
    + **边缘**: $X\sim N(\mu_X,\sigma_X^2)$, $Y\sim N(\mu_Y,\sigma_Y^2)$; 族内 $\rho=0\iff$ 独立; 配方 $u^2-2\rho uv+v^2=(u-\rho v)^2+v^2(1-\rho^2)$

### Chapter 4

- [ ] **Ch4 Def 4.1.1 — 随机过程 (stochastic process)**:
    + **假设**: 概率空间 $(\Omega,\mathcal F,P)$, 状态空间 $S$, 指标集 $T$
    + **定义**: 一族随机变量 $\{X_t:t\in T\}$, $X_t:\Omega\to S$; $T$ 称指标集/时间域
    + **注**: $T$ 离散/连续 = 离散/连续时间; $S$ 有限或可数 = 离散状态; 本章 $T=\mathbb N_0$, $S$ 有限或可数

- [ ] **Ch4 Def 4.1.2 — 马尔可夫链 (Markov chain)**:
    + **假设**: 离散时间过程 $\{X_n\}_{n\ge0}$, 条件事件概率为正
    + **定义**: $P(X_{n+1}=j\mid X_n=i,X_{n-1}=i_{n-1},\ldots,X_0=i_0)=P(X_{n+1}=j\mid X_n=i)$ 对一切 $n$ 与状态成立
    + **注**: 等价于 $X_{n+1}\perp\!\!\!\perp(X_0,\ldots,X_{n-1})\mid X_n$; 可推出整段未来与过去条件独立

- [ ] **Ch4 Def 4.1.3 — 时齐链与一步转移概率 (time-homogeneous chain, one-step transition probabilities)**:
    + **假设**: 马尔可夫链
    + **定义**: $P(X_{n+1}=j\mid X_n=i)$ 不依赖 $n$ 时称时齐, 记 $p_{ij}$ 为一步转移概率
    + **注**: 本章默认时齐; 对每个 $i$, $p_{ij}\ge0$ 且 $\sum_jp_{ij}=1$

- [ ] **Ch4 Def 4.2.1 — 转移矩阵 (transition matrix)** $P$:
    + **假设**: 有限状态空间 $S=\{0,\ldots,m-1\}$
    + **定义**: $P=(p_{ij})$ 称转移矩阵, 是行随机矩阵: $p_{ij}\ge0$, 每行和 $\sum_jp_{ij}=1$

- [ ] **Ch4 Def 4.2.3 — $n$ 步转移概率 (n-step transition probabilities)**:
    + **定义**: $p_{ij}^{(n)}=P(X_{m+n}=j\mid X_m=i)$ (时齐保证与 $m$ 无关); 约定 $p_{ij}^{(0)}=1_{\{i=j\}}$
    + **注**: 上标 $(n)$ 是步数, 不是 $p_{ij}$ 的 $n$ 次幂; 矩阵形式 $p_{ij}^{(n)}=(P^n)_{ij}$

- [ ] **Ch4 Def 4.3.1 — 可达 (accessibility)** $i\to j$:
    + **定义**: 存在 $n\ge0$ 使 $p_{ij}^{(n)}>0$ (即存在正概率有限步路径)

- [ ] **Ch4 Def 4.3.2 — 互通 (communication)** $i\leftrightarrow j$:
    + **定义**: $i\to j$ 且 $j\to i$

- [ ] **Ch4 Def 4.3.4 — 不可约链 (irreducible chain)**:
    + **定义**: 状态空间只有一个互通类; 等价地任意两状态互达

- [ ] **Ch4 Def 4.4.1 — 常返与暂态 (recurrent and transient states)**:
    + **假设**: $T_i^+=\inf\{n\ge1:X_n=i\}$, $f_{ii}=P_i(T_i^+<\infty)$
    + **定义**: 常返 $f_{ii}=1$; 暂态 $f_{ii}<1$
    + **注**: 常返只要求返回概率 $1$, 不要求期望有限 (零常返)

- [ ] **Ch4 Def 4.6.1 — 平稳分布 (stationary distribution)**:
    + **假设**: 转移矩阵 $P$
    + **定义**: 概率向量 $\pi$ 满足 $\pi=\pi P$, $\pi_j\ge0$, $\sum_j\pi_j=1$
    + **注**: 若 $X_0\sim\pi$ 则 $X_n\sim\pi$ 对一切 $n$ ($\pi P^n=\pi$); 有限时 $\pi^{\top}$ 是 $P^{\top}$ 的特征向量

- [ ] **Ch4 Def 4.6.2 — 极限分布 (limiting distribution)**:
    + **定义**: 概率向量 $\pi$ 使 $\lim_np_{ij}^{(n)}=\pi_j$ 对一切 $i,j$ 成立 (极限与起点 $i$ 无关)
    + **注**: 极限存在 $\Rightarrow$ 极限必平稳; 反之不成立 (需不可约 + 正常返 + 非周期)

- [ ] **Ch4 Def 4.6.3 — 周期 (period)** $d(i)$:
    + **假设**: $i$ 常返, $D_i=\{n\ge1:p_{ii}^{(n)}>0\}$
    + **定义**: $d(i)=\gcd D_i$; $d(i)=1$ 称非周期 (aperiodic)
    + **注**: $p_{ii}>0\Rightarrow1\in D_i\Rightarrow$ 非周期; 有两个互素返回时间也非周期

- [ ] **Ch4 Def 4.6.5 — 正通常返 / 零常返 (positive / null recurrence)**:
    + **假设**: $i$ 常返, $m_i=E_iT_i^+$
    + **定义**: 正通常返 $m_i<\infty$; 零常返 $m_i=\infty$
    + **注**: 正通常返是类性质; 有限状态链的常返状态都正通常返

- [ ] **Ch4 Def 4.6.6 — 遍历状态与遍历链 (ergodic state and ergodic chain)**:
    + **定义**: 正通常返 + 非周期 = 遍历状态; 不可约且所有状态遍历 = 遍历链

- [ ] **Ch4 Def 4.10.1 — 概率生成函数 (probability generating function, PGF)**:
    + **假设**: $X$ 非负整值, $p_X(k)=P(X=k)$
    + **定义**: $G_X(s)=E[s^X]=\sum_{k\ge0}p_X(k)s^k$, $0\le s\le1$
    + **注**: $p_X(k)=G_X^{(k)}(0)/k!$; $M_X(t)=G_X(e^t)$; PGF 在 $[0,1]$ 上唯一确定分布

- [ ] **首次返回时间 (自拟) (first return time)**:
    + **假设**: 马尔可夫链从状态 $i$ 出发
    + **定义**: $T_i^+=\inf\{n\ge1:X_n=i\}$; 其分布生成函数为 $F_{ii}(s)=E_i[s^{T_i^+};T_i^+<\infty]$ (缺损 PGF)
    + **注**: 讲义 Ch4 §4.12; 原材料未单独编号

---

## Propositions / 命题

### Chapter 1

- [ ] **Ch1 Prop 1.1.10 — 概率公理的直接推论 (basic consequences of the probability axioms)**:
    + **假设**: $(S,\mathcal{F},P)$ 为概率空间
    + **结论**: (1) $P(\varnothing)=0$; (2) 有限互斥族 $A_1,\ldots,A_n$ 有 $P(\bigcup_{i\le n}A_i)=\sum_{i\le n}P(A_i)$ (有限可加); (3) $P(A^c)=1-P(A)$; (4) $A\subseteq B\Rightarrow P(A)\le P(B)$ (单调性)
    + **注**: 证明见 Ch1 讲义; 概率的**连续性** (单调事件列取极限) 不在本命题内, 见 Lemmas 区 (自拟)

- [ ] **Ch1 Prop 1.2.2 — 条件概率本身是概率 (conditional probability is itself a probability)**:
    + **假设**: 固定事件 $B$, $P(B)>0$
    + **结论**: $Q_B(A):=P(A\mid B)$ 在事件类上是概率函数 (满足三条公理)
    + **注**: 因此 Ch.1–Ch.3 一切概率结论可用于条件分布

- [ ] **Ch1 Prop 1.3.2 — 独立性的条件概率刻画 (independence via conditional probability)**:
    + **假设**: $P(B)>0$ (或 $P(A)>0$)
    + **结论**: $A,B$ 独立 $\iff$ $P(A\mid B)=P(A)$; 对称地 $\iff$ $P(B\mid A)=P(B)$

### Chapter 2

- [ ] **Ch2 Prop 2.1.7 — 累积分布函数的基本性质 (basic properties of a c.d.f.)**:
    + **假设**: $F_X$ 为某随机变量的 c.d.f.
    + **结论**: (i) 非降; (ii) $\lim_{x\to-\infty}F_X=0$, $\lim_{x\to\infty}F_X=1$; (iii) 右连续; (iv) $F_X(x-)=P(X<x)$ 存在; (v) 跳跃 $P(X=x)=F_X(x)-F_X(x-)$
    + **推论**: $P(a\le X\le b)=F_X(b)-F_X(a-)$

- [ ] **Ch2 Prop 2.2.7 — 二项的泊松极限 (Poisson limit)**:
    + **假设**: $X_n\sim\mathrm{Bin}(n,p_n)$, $np_n\to\lambda\in(0,\infty)$
    + **结论**: 对每个固定 $k$, $P(X_n=k)\to e^{-\lambda}\lambda^k/k!$; 即 $X_n\xrightarrow{d}\mathrm{Poisson}(\lambda)$

- [ ] **Ch2 Prop 2.3.2 — 密度的基本性质 (basic properties of a density)**:
    + **假设**: $X$ 的 p.d.f. 为 $f_X$
    + **结论**: (i) $f_X\ge0$, $\int f_X=1$; (ii) $P(X=x)=0$ 对每个固定 $x$; (iii) $P(a\le X\le b)=\int_a^bf_X$; (iv) 对充分正则 $B$, $P(X\in B)=\int_Bf_X$; 又 $F_X'=f_X$ (可微处)

- [ ] **Ch2 Prop 2.3.4 — 逆变换采样 (inverse transform sampling)**:
    + **假设**: $U\sim\mathrm{Unif}[0,1]$; $F$ 连续且严格递增
    + **结论**: $X=F^{-1}(U)$ 的 c.d.f. 为 $F$
    + **拓展**: 一般 c.d.f. 用广义逆 $F^{-1}(u)=\inf\{x:F(x)\ge u\}$ 亦成立 (Tut4 Q3)

- [ ] **Ch2 Prop 2.3.8 — 高斯密度已归一 (the Gaussian density is normalized)**:
    + **假设**: $\varphi(x)=\frac{1}{\sqrt{2\pi}}e^{-x^2/2}$
    + **结论**: $\int_{-\infty}^\infty\varphi(x)dx=1$, 即 $\int_{-\infty}^{\infty}e^{-x^{2}/2}dx=\sqrt{2\pi}$
    + **证法**: 令 $I=\int e^{-x^{2}/2}dx$, 平方后用极坐标: $I^{2}=\int_{0}^{2\pi}\!\!\int_{0}^{\infty}e^{-r^{2}/2}r\,dr\,d\theta=2\pi$, 故 $I=\sqrt{2\pi}$
    + **衍生**: 令 $x=\sqrt2 v$ 得 $\int e^{-v^{2}}dv=\sqrt\pi$; 伸缩/平移得 $\int e^{-a(x-b)^{2}}dx=\sqrt{\pi/a}$ — 汇总见 (自拟) 补充整理「标准高斯积分族」

- [ ] **Ch2 Prop 2.3.9 — 正态的仿射变换 (affine transformations of a normal variable)**:
    + **假设**: $X\sim N(\mu,\sigma^2)$, $Y=aX+b$, $a\neq0$
    + **结论**: $Y\sim N(a\mu+b,a^2\sigma^2)$; 特别 $\mu+\sigma Z\sim N(\mu,\sigma^2)$ 当 $Z\sim N(0,1)$

- [ ] **Ch2 Prop 2.4.5 — 无意识统计员定律 (law of the unconscious statistician, LOTUS)**:
    + **假设**: $X$ 有已知分布; $E|g(X)|<\infty$ (或 $g\ge0$)
    + **结论**: 离散 $E[g(X)]=\sum_xg(x)p_X(x)$; 连续 $E[g(X)]=\int g(x)f_X(x)dx$; 不必先求 $g(X)$ 的分布

- [ ] **Ch2 Prop 2.4.8 — 方差计算公式 (computational formula for variance)**:
    + **假设**: 二阶矩有限
    + **结论**: $\mathrm{Var}(X)=E[X^2]-(EX)^2$

- [ ] **Ch2 Prop 2.4.9 — 仿射下的方差 (variance under affine transformations)**:
    + **假设**: 方差存在, $a,b\in\mathbb{R}$
    + **结论**: $\mathrm{Var}(aX+b)=a^2\mathrm{Var}(X)$

- [ ] **Ch2 Prop 2.5.7 — 联合 LOTUS (joint LOTUS)**:
    + **假设**: $g:\mathbb{R}^2\to\mathbb{R}$; 和/积分良定义
    + **结论**: 离散 $E[g(X,Y)]=\sum_x\sum_yg\,p_{X,Y}$; 连续 $E[g(X,Y)]=\iint g\,f_{X,Y}$
    + **特例**: $g(x,y)=x+y$ 得 $E(X+Y)=EX+EY$

- [ ] **Ch2 Prop 2.5.8 — 期望的线性性 (linearity of expectation)**:
    + **假设**: 期望存在; 常数 $a_1,\ldots,a_n$
    + **结论**: $E[\sum_i a_iX_i]=\sum_i a_iEX_i$
    + **注**: **不需要独立性**

- [ ] **Ch2 Prop 2.6.2 — 期望的因子化 (factorization of expectation)**:
    + **假设**: $X\perp\!\!\!\perp Y$; 期望存在
    + **结论**: $E[g(X)h(Y)]=E[g(X)]E[h(Y)]$; 特别 $E[XY]=EX\,EY$

- [ ] **Ch2 Prop 2.6.4 — 和的方差 (variance of a sum)**:
    + **假设**: 各 $X_i$ 二阶矩有限
    + **结论**: $\mathrm{Var}(\sum_iX_i)=\sum_i\mathrm{Var}(X_i)+2\sum_{i<j}\mathrm{Cov}(X_i,X_j)$
    + **独立时**: 交叉项为 0, $\mathrm{Var}(\sum_iX_i)=\sum_i\mathrm{Var}(X_i)$

- [ ] **Ch2 Prop 2.7.2 — 独立和的 m.g.f. (m.g.f. of an independent sum)**:
    + **假设**: $X\perp\!\!\!\perp Y$, 两侧有限
    + **结论**: $M_{X+Y}(t)=M_X(t)M_Y(t)$; 独立 $X_1,\ldots,X_n$ 时 $M_{\sum_iX_i}=\prod_iM_{X_i}$

- [ ] **Ch2 Prop 2.7.4 — 由 m.g.f. 求矩 (moments via the m.g.f.)**:
    + **假设**: 可在期望号下求导 (如存在 $\delta>0$ 使 $E[|X|^ke^{\delta|X|}]<\infty$)
    + **结论**: $M_X^{(k)}(0)=E[X^k]$; $M_X(t)=1+tEX+\frac{t^2}{2}E[X^2]+\cdots$

### Chapter 3

- [ ] **Ch3 Prop 3.1.2 — 独立性与条件分布 (independence and conditional distributions)**:
    + **假设**: $X\perp\!\!\!\perp Y$, $p_X(x)>0$
    + **结论**: $p_{Y\mid X}(y\mid x)=p_Y(y)$; $F_{Y\mid X}(y\mid x)=F_Y(y)$

- [ ] **Ch3 Prop 3.2.4 — 均方最优预测 (mean-square prediction)**:
    + **假设**: $EY^2<\infty$; $h$ 平方可积; $m(X)=E[Y\mid X]$
    + **结论**: $E[(Y-h(X))^2]=E[(Y-m(X))^2]+E[(m(X)-h(X))^2]$, 故 $E[Y\mid X]$ 最小化均方误差, 等号 $\iff h(X)=m(X)$ a.s.

- [ ] **Ch3 Prop 3.2.8 — 随机和的期望 (expectation of a random sum)**:
    + **假设**: $N$ 非负整值与 i.i.d. $X_i$ 独立; $EN<\infty$, $E|X_1|<\infty$
    + **结论**: $E[\sum_{i=1}^NX_i]=(EN)(EX_1)$ (空和取 0)
    + **拓展**: 方差版 $\mathrm{Var}(S_N)=EN\,\mathrm{Var}(X_1)+\mathrm{Var}(N)(EX_1)^2$ (需二阶矩)

- [ ] **Ch3 Prop 3.3.4 — 二元正态的条件分布 (conditional distribution in a bivariate normal model)**:
    + **假设**: $(X,Y)$ 二元正态, 参数 $\mu_X,\mu_Y,\sigma_X,\sigma_Y,\rho$, $|\rho|<1$
    + **结论**: $X\mid(Y=y)\sim N\bigl(\mu_X+\rho\frac{\sigma_X}{\sigma_Y}(y-\mu_Y),\ \sigma_X^2(1-\rho^2)\bigr)$; 故 $E[X\mid Y]=\mu_X+\rho\frac{\sigma_X}{\sigma_Y}(Y-\mu_Y)$
    + **注**: 条件方差与 $y$ 无关 (同方差); $\rho\to\pm1$ 时趋于线性确定性关系

- [ ] **Ch3 Prop 3.5.2 — 一维变量替换 (one-dimensional change of variables)**:
    + **假设**: $Y=g(X)$, $g$ 在 $X$ 支撑上严格单调可微, $g^{-1}$ 可微
    + **结论**: $f_Y(y)=f_X(g^{-1}(y))\bigl|\frac{d}{dy}g^{-1}(y)\bigr|$ ($y\in$ 值域), 否则 0

### Chapter 4

- [ ] **Ch4 Prop 4.3.3 — 互通是等价关系 (communication is an equivalence relation)**:
    + **假设**: 可达/互通按 Def 4.3.1–4.3.2 定义
    + **结论**: $\leftrightarrow$ 自反、对称、传递, 因而状态空间被划分为互不相交的互通类
    + **证明工具**: 传递性用 C-K 下界 $p_{ik}^{(m+n)}\ge p_{ij}^{(m)}p_{jk}^{(n)}>0$

- [ ] **Ch4 Prop 4.4.2 — 暂态的访问次数 (visits to a transient state)**:
    + **假设**: $j$ 暂态 ($f_{jj}<1$), $N_j=\sum_{n\ge0}1_{\{X_n=j\}}$
    + **结论**: $P_j(N_j=n)=f_{jj}^{n-1}(1-f_{jj})$ ($n\ge1$); $E_jN_j=1/(1-f_{jj})$; 若 $i\ne j$ 则 $E_iN_j=f_{ij}/(1-f_{jj})$
    + **注**: 关键恒等式 $E_iN_j=\sum_{n\ge0}p_{ij}^{(n)}$; 几何性来自强马氏性 (每次返回后重新开始)

- [ ] **Ch4 Prop 4.4.4 — 常返的传播 (propagation of recurrence)**:
    + **假设**: $i$ 常返且 $i\leftrightarrow j$
    + **结论**: $j$ 常返; 同一互通类中状态全常返或全暂态
    + **注**: 单向推论: 若 $i$ 常返且 $i\to j$, 则 $j\to i$ 且 $j$ 常返 ("常返类不能只进不出")

- [ ] **Ch4 Prop 4.8.3 — 由基本矩阵求命中概率 (hitting probability from the fundamental matrix)**:
    + **假设**: $i,j$ 暂态, $g_{ij}$ 为从 $i$ 出发访问 $j$ 的期望次数, $G_T=(I-Q)^{-1}$
    + **结论**: $f_{ij}=(g_{ij}-\delta_{ij})/g_{jj}$; 特别 $f_{ij}=g_{ij}/g_{jj}$ ($i\ne j$), $f_{ii}=1-1/g_{ii}$
    + **注**: 分解式 $g_{ij}=\delta_{ij}+f_{ij}g_{jj}$

- [ ] **Ch4 Prop 4.9.1 — 分支过程的马尔可夫与状态性质 (Markov and state properties)**:
    + **假设**: 子代 $\{\xi_{n,i}\}$ i.i.d., $p_k<1$ 对一切 $k$, $p_0>0$
    + **结论**: (i) $\{Z_n\}$ 是马尔可夫链; (ii) $0$ 吸收且常返; (iii) 每个 $i\ge1$ 暂态; (iv) 有限个正状态只被访问有限次 a.s.

- [ ] **Ch4 Prop 4.9.2 — 种群矩 (population moments)**:
    + **假设**: $Z_0=1$, 子代 i.i.d. 均值 $\mu$, 方差 $\sigma^2<\infty$
    + **结论**: $EZ_n=\mu^n$; $\operatorname{Var}(Z_n)=\sigma^2\mu^{n-1}(1-\mu^n)/(1-\mu)$ ($\mu\ne1$), $=n\sigma^2$ ($\mu=1$)
    + **证明工具**: 全期望 + 全方差 $ \operatorname{Var}(Z_n)=\sigma^2\mu^{n-1}+\mu^2\operatorname{Var}(Z_{n-1})$

- [ ] **Ch4 Prop 4.10.2 — 由 PGF 求阶乘矩 (factorial moments from a PGF)**:
    + **假设**: 相应矩有限
    + **结论**: $EX=G_X'(1-)$; $E[X(X-1)\cdots(X-r+1)]=G_X^{(r)}(1-)$; $\operatorname{Var}(X)=G_X''(1-)+G_X'(1-)-[G_X'(1-)]^2$
    + **注**: $1-$ 表示左极限; 值可为 $+\infty$

- [ ] **Ch4 Prop 4.10.3 — 独立和的 PGF (PGF of an independent sum)**:
    + **假设**: $X\perp\!\!\!\perp Y$, 均非负整值
    + **结论**: $G_{X+Y}(s)=G_X(s)G_Y(s)$; 独立 $X_1,\ldots,X_n$ 时为各 PGF 之积

- [ ] **Ch4 Prop 4.10.5 — 复合和 PGF (compound-sum PGF)**:
    + **假设**: $S_N=\sum_{i=1}^NY_i$, $Y_i$ i.i.d. (公共 PGF $G_Y$), $N$ 独立于 $\{Y_i\}$ (PGF $G_N$), 空和为 $0$
    + **结论**: $G_{S_N}(s)=G_N\bigl(G_Y(s)\bigr)$

- [ ] **Ch4 Prop 4.11.1 — 子代 PGF 的迭代 (iteration of the offspring PGF)**:
    + **假设**: Galton–Watson 过程, 子代 PGF 为 $G$, $G_n(s)=E[s^{Z_n}]$
    + **结论**: $G_n=G_{n-1}\circ G=G^{\circ n}$; 更一般 $G_n=G_m\circ G_{n-m}$ ($0\le m\le n$); $\eta_{n+1}=G(\eta_n)$, $\eta_0=0$

### (自拟) 补充整理 — Chapter 4

- [ ] **赌徒破产的首步方程 (自拟) (first-step equation for gambler's ruin)**:
    + **假设**: 内部状态 $i\in\{1,\ldots,N-1\}$, 向上概率 $p$, 向下 $q=1-p$; $u_i=P_i(\text{先到 }N)$
    + **结论**: $u_0=0,u_N=1$, $u_i=pu_{i+1}+qu_{i-1}$; 解为 $\frac{1-(q/p)^i}{1-(q/p)^N}$ ($p\ne q$), $i/N$ ($p=q=1/2$)
    + **注**: 讲义 Ch4 §4.7; 还可推出 $\lim_{N\to\infty}u_i=1-(q/p)^i$ ($p>1/2$), $0$ ($p\le1/2$)

- [ ] **赌徒破产的期望持续时间 (自拟) (expected duration of gambler's ruin)**:
    + **假设**: 同上; $m_i=E_i\tau$, $\tau$ 为到达 $0$ 或 $N$ 的时间
    + **结论**: $m_0=m_N=0$, $m_i=1+pm_{i+1}+qm_{i-1}$; 解为 $\frac{i}{q-p}-\frac{N}{q-p}\frac{1-(q/p)^i}{1-(q/p)^N}$ ($p\ne q$), $i(N-i)$ ($p=q$)
    + **注**: 与基本矩阵行和一致: $m_i=\sum_{j\in T}g_{ij}$

- [ ] **Pólya 定理 (自拟) (Pólya's recurrence theorem for simple symmetric random walk)**:
    + **假设**: $\mathbb Z^d$ 上的简单对称最近邻随机游走
    + **结论**: $d=1,2$ 时常返; $d\ge3$ 时暂态
    + **注**: 讲义 §4.5.2; 证明用 $p_{00}^{(2n)}\asymp n^{-d/2}$ 与 $p$-级数, 本课只要求会用结论

- [ ] **两状态链 $P^n$ 的闭式 (自拟) (closed form of $P^n$ for a two-state chain)**:
    + **假设**: $P=\begin{pmatrix}\alpha&1-\alpha\\\beta&1-\beta\end{pmatrix}$, $\pi_0=\beta/(1-\alpha+\beta)$, $\pi_1=(1-\alpha)/(1-\alpha+\beta)$
    + **结论**: $P^n=\begin{pmatrix}\pi_0&\pi_1\\\pi_0&\pi_1\end{pmatrix}+(\alpha-\beta)^n\begin{pmatrix}\pi_1&-\pi_1\\-\pi_0&\pi_0\end{pmatrix}$
    + **注**: 特征值 $1,\alpha-\beta$; 收敛速度 $|\alpha-\beta|^n$; 讲义 §4.2 拓展

### Chapter 5

- [ ] **Ch5 Prop 5.1.3 — 指数等待时间无记忆 (exponential waiting times are memoryless)**:
    + **假设**: $X\sim\mathrm{Exp}(\lambda)$
    + **结论**: $P(X>s+t\mid X>t)=P(X>s)$ 对一切 $s,t\ge0$
    + **注**: 加"非退化连续型"后无记忆性反过来也强制指数分布 (自拟, 讲义 §5.1 拓展)

- [ ] **Ch5 Prop 5.1.4 — 常数短时速率刻画指数律 (constant short-time rate characterizes the exponential law)**:
    + **假设**: $X\ge0$, $P(X>0)=1$, 且对每个 $t\ge0$, $P(t<X\le t+h\mid X>t)=\lambda h+o(h)$ ($h\downarrow0$)
    + **结论**: $X\sim\mathrm{Exp}(\lambda)$, 即生存函数满足 $S'(t)=-\lambda S(t)$, $S(0)=1$
    + **注**: 条件概率是 $P(t<X\le t+h\mid X>t)$ 而非无条件概率

- [ ] **Ch5 Prop 5.3.3 — 到达时间的伽马律 (gamma law for arrival times)**:
    + **假设**: 齐次泊松过程速率 $\lambda$; $S_n$ 为第 $n$ 次到达时刻
    + **结论**: $S_n\sim\mathrm{Gamma}(n,\lambda)$; $P(S_n\le t)=1-e^{-\lambda t}\sum_{k=0}^{n-1}(\lambda t)^k/k!$; 密度 $\lambda^nt^{n-1}e^{-\lambda t}/(n-1)!$
    + **注**: 本课 $\mathrm{Gamma}(n,\lambda)$ 为"形状 $n$、速率 $\lambda$", 即 $n$ 个独立 $\mathrm{Exp}(\lambda)$ 之和

- [ ] **Ch5 Prop 5.4.3 — 齐次泊松过程的叠加 (superposition of homogeneous Poisson processes)**:
    + **假设**: $N_1,N_2$ 为独立泊松过程, 速率 $\lambda_1,\lambda_2$
    + **结论**: $N_1+N_2$ 是速率 $\lambda_1+\lambda_2$ 的泊松过程; 合并事件来自 $N_1$ 的概率 $\lambda_1/(\lambda_1+\lambda_2)$

- [ ] **Ch5 Prop 5.5.1 — 两个指数时钟 (two exponential clocks)**:
    + **假设**: $X_1\sim\mathrm{Exp}(\lambda_1)$, $X_2\sim\mathrm{Exp}(\lambda_2)$, 相互独立
    + **结论**: $P(X_1<X_2)=\lambda_1/(\lambda_1+\lambda_2)$; 且 $P(X_1=X_2)=0$

- [ ] **Ch5 Prop 5.5.2 — 最小与胜者时钟 (minimum and winning clock)**:
    + **假设**: $X_1,\ldots,X_m$ 独立, $X_i\sim\mathrm{Exp}(\lambda_i)$
    + **结论**: $\min_iX_i\sim\mathrm{Exp}(\sum_i\lambda_i)$; $P(\min_jX_j=X_i)=\lambda_i/\sum_j\lambda_j$
    + **注**: 更强地, 胜者事件 $\{\min_jX_j=X_i\}$ 与最小值 $\min_jX_j$ 独立 (自拟, 讲义 §5.5.3 拓展)

- [ ] **Ch5 Prop 5.6.1 — 一个条件到达时刻 (one conditional arrival)**:
    + **假设**: 齐次泊松过程, 条件于 $N(t)=1$, $0\le s\le t$
    + **结论**: 唯一到达时刻 $S_1\mid\{N(t)=1\}\sim\mathrm{Unif}[0,t]$
    + **注**: 结论与速率 $\lambda$ 无关

- [ ] **Ch5 Prop 5.6.3 — 全部次序统计量的联合密度 (joint density of all order statistics)**:
    + **假设**: $Y_1,\ldots,Y_n$ 独立同分布, 密度 $f$
    + **结论**: 在 $y_1<\cdots<y_n$ 上 $f_{Y_{(1)},\ldots,Y_{(n)}}(y)=n!\prod_{i=1}^nf(y_i)$, 否则为 $0$
    + **注**: 均匀 $\mathrm{Unif}[0,t]$ 时密度为 $n!/t^n$

- [ ] **Ch5 Prop 5.6.6 — 条件于 $S_n=t$ (conditioning on $S_n=t$)**:
    + **假设**: 齐次泊松过程, 在 $S_n$ 的密度处取正则条件分布
    + **结论**: 给定 $S_n=t$ 时 $(S_1,\ldots,S_{n-1})$ 同分布于 $n-1$ 个独立 $\mathrm{Unif}[0,t]$ 的次序统计量; 条件密度 $(n-1)!/t^{n-1}$ ($0<s_1<\cdots<s_{n-1}<t$)
    + **注**: $P(S_n=t)=0$, 不能用普通条件概率相除

- [ ] **Ch5 Prop 5.7.2 — 时变保留概率的稀疏 (thinning with a time-dependent retention probability)**:
    + **假设**: $\tilde N$ 为速率 $\Lambda$ 的齐次泊松过程; 时刻 $t$ 的事件独立地以概率 $p(t)$ 保留
    + **结论**: 保留过程是强度 $\Lambda p(t)$ 的 NHPP
    + **注**: 丢弃过程独立且为强度 $\Lambda(1-p(t))$ 的 NHPP (自拟补全, 讲义 §5.7.2 拓展)

- [ ] **Ch5 Prop 5.7.3 — 非齐次泊松过程的叠加 (superposition of NHPPs)**:
    + **假设**: $N,M$ 为独立 NHPP, 强度 $\lambda(t),\mu(t)$
    + **结论**: $N+M$ 是强度 $\lambda(t)+\mu(t)$ 的 NHPP; 合并事件在时刻 $t$ 来自 $N$ 的概率 $\lambda(t)/(\lambda(t)+\mu(t))$

- [ ] **Ch5 Prop 5.7.5 — 多个时变类型 (several time-dependent types)**:
    + **假设**: $N$ 为速率 $\Lambda$ 的齐次泊松过程; 事件时刻 $s$ 归为类型 $i$ 的概率 $p_i(s)\ge0$, $\sum_ip_i(s)=1$, 给定时刻后条件独立
    + **结论**: $N_1,\ldots,N_k$ 相互独立, 均为 NHPP, 强度 $\Lambda p_i(s)$; $N_i(t)\sim\mathrm{Poisson}(\Lambda\int_0^tp_i(s)ds)$
    + **注**: $p_i$ 为常数时回到齐次分裂 (Thm 5.4.1)

### (自拟) 补充整理 — Chapter 5

- [ ] **优惠券收集的 Poisson 化期望 (自拟) (expected draws to complete the collection via Poissonization)**:
    + **假设**: 每次抽到类型 $j$ 的概率 $p_j>0$, $\sum_{j=1}^mp_j=1$; $K$ 为集齐全部 $m$ 种所需次数
    + **结论**: $EK=\int_0^\infty\bigl[1-\prod_{j=1}^m(1-e^{-p_jt})\bigr]dt$; 等概率 $p_j=1/m$ 时 $EK=mH_m$
    + **注**: 讲义 §5.5.1; 证明见 `Lec/Lec05 … Ch05 讲义.md`

- [ ] **恰好出现一次的类型数 (自拟) (expected number of types appearing exactly once)**:
    + **假设**: 同上; $I_i$ 表示类型 $i$ 在集齐时恰好出现一次
    + **结论**: $P(I_i=1)=\int_0^\infty\bigl[\prod_{j\ne i}(1-e^{-p_jx})\bigr]p_i^2xe^{-p_ix}dx$; 故 $E\sum_iI_i=\sum_iP(I_i=1)$; 等概率时 $=H_m$
    + **注**: 讲义 §5.5.2

- [ ] **两个泊松过程谁先达标 (自拟) (race to a target between two Poisson processes)**:
    + **假设**: $N_1,N_2$ 独立, 速率 $\lambda_1,\lambda_2$; $p=\lambda_1/(\lambda_1+\lambda_2)$
    + **结论**: $P(S_n^{(1)}<S_m^{(2)})=\sum_{k=n}^{n+m-1}\binom{n+m-1}{k}p^k(1-p)^{n+m-1-k}=P\bigl(\mathrm{Bin}(n+m-1,p)\ge n\bigr)$
    + **注**: 讲义 §5.5.4; 只需看前 $n+m-1$ 个合并事件

- [ ] **给定总次数的子区间计数 (自拟) (conditional count in a subinterval)**:
    + **假设**: 齐次泊松过程, 条件 $N(t)=n$, $0<s<t$
    + **结论**: $N(s)\mid\{N(t)=n\}\sim\mathrm{Bin}(n,s/t)$
    + **注**: 讲义 §5.6 拓展; 与 Ch3 Ex 3.1.3 的"泊松条件于和"同源

- [ ] **给定总次数的到达位置期望 (自拟) (expected order statistics of conditional arrivals)**:
    + **假设**: 条件 $N(t)=n$; $S_k$ 为第 $k$ 个到达
    + **结论**: $E[S_k\mid N(t)=n]=kt/(n+1)$; 特别 $E[\max_iS_i\mid N(t)=n]=nt/(n+1)$
    + **注**: 讲义 §5.6 拓展

- [ ] **时间变换 (自拟) (time change of an NHPP)**:
    + **假设**: NHPP 强度 $\lambda(t)$, $m(t)=\int_0^t\lambda$ 严格递增且 $m(t)\to\infty$
    + **结论**: $M(u):=N(m^{-1}(u))$ 是速率 $1$ 的齐次泊松过程
    + **注**: 讲义 §5.7 拓展; 把非齐次时间"拉直"

- [ ] **NHPP 条件到达密度 (自拟) (conditional arrival density of an NHPP)**:
    + **假设**: NHPP, 条件 $N(t)=n$, $m(t)>0$
    + **结论**: 联合密度 $n!\prod_{i=1}^n\lambda(s_i)/m(t)$ ($0<s_1<\cdots<s_n<t$); 子区间 $A$ 内计数 $\sim\mathrm{Bin}(n,\int_A\lambda/m(t))$
    + **注**: 讲义 §5.7 拓展; 齐次时退化为均匀次序统计量

- [ ] **指数分布的唯一无记忆性 (自拟) (exponential law as the unique memoryless continuous law)**:
    + **假设**: $X\ge0$, $P(X>t)>0$ 对一切 $t\ge0$, 生存函数右连续, 且无记忆
    + **结论**: 存在 $\lambda\ge0$ 使 $P(X>t)=e^{-\lambda t}$
    + **注**: 证明用 Cauchy 型函数方程 $g(s+t)=g(s)g(t)$; 讲义 §5.1 拓展

- [ ] **最小值与胜者独立 (自拟) (independence of the minimum and the winning clock)**:
    + **假设**: $X_1,\ldots,X_m$ 独立, $X_i\sim\mathrm{Exp}(\lambda_i)$
    + **结论**: $\{X_{\min}=X_i\}$ 与 $X_{\min}$ 独立
    + **注**: 讲义 §5.5.3 拓展

---

## Lemmas / 引理

- [ ] **概率的连续性 (自拟) (continuity of probability)**:
    + **假设**: $A_n$ 为事件列
    + **结论**: 若 $A_n\uparrow A$ 则 $P(A_n)\to P(A)$; 若 $A_n\downarrow A$ 则 $P(A_n)\to P(A)$
    + **用途**: Prop 2.1.7 的全部极限/连续性叙述; 边缘 c.d.f. 的极限 (Def 2.5.3); 证明见 Ch2 讲义 §2.1.3
    + **注**: 教材 Ch.1 未单独编号, 属自拟整理 (由可数可加性 + 补集得)

- [ ] **指示变量和的方差 (自拟) (variance of an indicator sum via the second moment)**:
    + **假设**: $I_j\in\{0,1\}$, $S=\sum_jI_j$, $p_j=E I_j$
    + **结论**: $E[S^2]=\sum_jE[I_j]+\sum_{j\neq k}E[I_jI_k]$; 若 $j\neq k$ 时 $E[I_jI_k]=p_jp_k$, 则 $\mathrm{Var}(S)=\sum_jp_j(1-p_j)$
    + **注**: 只借线性性与 $E[S^2]-(ES)^2$, 不必先用协方差; 证明见 Ch2 讲义 §2.5

- [ ] **全方差公式 (自拟) (law of total variance)**:
    + **假设**: $EY^2<\infty$
    + **结论**: $\mathrm{Var}(Y)=E[\mathrm{Var}(Y\mid X)]+\mathrm{Var}(E[Y\mid X])$
    + **用途**: 随机和方差; 证明见 Ch3 讲义 §3.2.4

- [ ] **条件期望的正交性 (自拟) (orthogonality of conditional expectation)**:
    + **假设**: $E[Y\mid X]=m(X)$, $g(X)$ 可积
    + **结论**: $E[(Y-m(X))g(X)]=0$
    + **注**: 等价于"条件期望是 $L^2$ 投影"; HW3 Q5 的 $\psi(X)=E[Y\mid X]$ 由 $E[(\psi(X)-Y)g(X)]=0$ 刻画; 见 Ch3 讲义 §3.2.2

---

## Theorems / 定理

### Chapter 1

- [ ] **Ch1 Thm 1.1.11 — 两事件容斥 (two-event inclusion–exclusion)**:
    + **结论**: $P(A\cup B)=P(A)+P(B)-P(A\cap B)$; 若 $A\cap B=\varnothing$ 退化为有限可加

- [ ] **Ch1 Thm 1.1.12 — 一般容斥 (general inclusion–exclusion)**:
    + **假设**: 事件 $A_1,\ldots,A_n$
    + **结论**: $P(\bigcup_{i\le n}A_i)=\sum_iP(A_i)-\sum_{i<j}P(A_i\cap A_j)+\cdots+(-1)^{n+1}P(A_1\cap\cdots\cap A_n)$

- [ ] **Ch1 Thm 1.2.4 — 全概率公式 (law of total probability)**:
    + **假设**: $\{F_1,\ldots,F_n\}$ 为划分, $P(F_j)>0$
    + **结论**: $P(E)=\sum_jP(F_j)P(E\mid F_j)$

- [ ] **Ch1 Thm 1.2.5 — 贝叶斯定理 (Bayes' theorem)**:
    + **假设**: $\{F_j\}$ 划分, $P(F_j)>0$, $P(E)>0$
    + **结论**: $P(F_i\mid E)=\dfrac{P(F_i)P(E\mid F_i)}{\sum_jP(F_j)P(E\mid F_j)}$

### Chapter 2

- [ ] **Ch2 Thm 2.6.8 — 独立正态之和 (sums of independent normal variables)**:
    + **假设**: $X_i$ 独立, $X_i\sim N(\mu_i,\sigma_i^2)$
    + **结论**: $\sum_iX_i\sim N(\sum_i\mu_i,\sum_i\sigma_i^2)$

- [ ] **Ch2 Thm 2.7.3 — 矩母函数的唯一性 (uniqueness of the m.g.f.)**:
    + **假设**: $M_X,M_Y$ 都在含 0 的某**开区间**上有限且在该区间上相等
    + **结论**: $X$ 与 $Y$ 同分布
    + **注**: 证明借特征函数与 Lévy 连续性定理; 本课作识别分布的工具

- [ ] **Ch2 Thm 2.8.1 — 马尔可夫不等式 (Markov's inequality)**:
    + **假设**: $X\ge0$, $a>0$
    + **结论**: $P(X\ge a)\le EX/a$; 推论 $P(|X|\ge a)\le E|X|/a$; 递增非负 $g$ 时 $P(X\ge a)\le E[g(X)]/g(a)$

- [ ] **Ch2 Thm 2.8.2 — 切比雪夫不等式 (Chebyshev's inequality)**:
    + **假设**: 均值 $\mu$ 与方差有限, $a>0$
    + **结论**: $P(|X-\mu|\ge a)\le\mathrm{Var}(X)/a^2$; 取 $a=k\sigma$ 得 $P(|X-\mu|\ge k\sigma)\le1/k^2$

- [ ] **Ch2 Thm 2.8.4 — 弱大数定律 (weak law of large numbers, WLLN)**:
    + **假设**: $X_1,X_2,\ldots$ i.i.d., $EX_i=\mu$, $\mathrm{Var}(X_i)=\sigma^2<\infty$
    + **结论**: $\bar X_n=n^{-1}\sum_{i\le n}X_i\xrightarrow{P}\mu$
    + **证法**: $\mathrm{Var}(\bar X_n)=\sigma^2/n$ + 切比雪夫

- [ ] **Ch2 Thm 2.8.7 — 中心极限定理 (central limit theorem, CLT)**:
    + **假设**: $X_i$ i.i.d., $EX_i=\mu$, $\mathrm{Var}(X_i)=\sigma^2\in(0,\infty)$
    + **结论**: $\dfrac{1}{\sigma\sqrt{n}}\sum_{i\le n}(X_i-\mu)\xrightarrow{d}N(0,1)$; 等价 $\frac{1}{\sqrt n}\sum(X_i-\mu)\xrightarrow{d}N(0,\sigma^2)$
    + **注**: 教材证明另设 MGF 在 0 邻域存在 (Rem 2.8.8); 经典 CLT 只需有限方差

### Chapter 3

- [ ] **Ch3 Thm 3.2.6 — 全期望定律 (law of total expectation)**:
    + **假设**: 期望存在
    + **结论**: $EY=E[E[Y\mid X]]$; 离散形式 $EY=\sum_xE[Y\mid X=x]p_X(x)$; 连续形式 $EY=\int E[Y\mid X=x]f_X(x)dx$

### Chapter 4

- [ ] **Ch4 Thm 4.2.4 — 查普曼–柯尔莫哥洛夫方程 (Chapman–Kolmogorov equations)**:
    + **假设**: 时齐马尔可夫链, $m,n\ge0$
    + **结论**: $p_{ij}^{(m+n)}=\sum_kp_{ik}^{(m)}p_{kj}^{(n)}$; 有限时 $P^{m+n}=P^mP^n$, $p_{ij}^{(n)}=(P^n)_{ij}$

- [ ] **Ch4 Thm 4.4.3 — 常返判据 (recurrence criterion)**:
    + **假设**: 状态 $i$
    + **结论**: $i$ 常返 $\iff\sum_{n\ge0}p_{ii}^{(n)}=\infty$; $i$ 暂态 $\iff$ 该级数有限
    + **证明工具**: $E_iN_i=\sum_np_{ii}^{(n)}=1/(1-f_{ii})$

- [ ] **Ch4 Thm 4.5.1 — 有限不可约链常返 (finite irreducible chain is recurrent)**:
    + **假设**: 状态空间有限且链不可约
    + **结论**: 每个状态常返 (进而正通常返, 存在唯一平稳分布)
    + **证明要点**: 反证, 用 $\sum_jE_iN_j=\infty$ 与有限性矛盾

- [ ] **Ch4 Thm 4.6.4 — 周期性是类性质 (periodicity is a class property)**:
    + **假设**: $i\leftrightarrow j$ (常返)
    + **结论**: $d(i)=d(j)$; 不可约链所有状态同周期

- [ ] **Ch4 Thm 4.6.7 — 遍历链的极限概率 (limiting probabilities for an ergodic chain)**:
    + **假设**: 时齐链不可约、正通常返、非周期 (状态空间有限或可数)
    + **结论**: 存在唯一平稳分布 $\pi$, $\pi_j>0$; $\lim_np_{ij}^{(n)}=\pi_j$ 对一切 $i,j$; $\pi_j=1/m_j$
    + **注**: 有限链的证明可用 Cesàro 平均存在性 + Perron–Frobenius 唯一性 + 耦合证明收敛

- [ ] **Ch4 Thm 4.6.11 — 马尔可夫链遍历平均 (Markov-chain ergodic average)**:
    + **假设**: 链不可约正通常返 (平稳分布 $\pi$); $r$ 为**有界**函数
    + **结论**: $\frac1N\sum_{n=1}^Nr(X_n)\to\sum_jr(j)\pi_j$ a.s.; 取 $r=1_{\{j\}}$ 得长期时间比例 $\pi_j$
    + **注**: 不要求非周期; 时间平均对周期链也收敛

- [ ] **Ch4 Thm 4.8.1 — 暂态的基本矩阵 (fundamental matrix of the transient states)**:
    + **假设**: 有限暂态集 $T$, $Q=(p_{ij})_{i,j\in T}$ 为暂态子矩阵
    + **结论**: $G_T=I+QG_T=(I-Q)^{-1}=\sum_{n\ge0}Q^n$; $(G_T)_{ij}=g_{ij}$ 为从 $i$ 出发在 $j$ 的期望占用时间
    + **注**: $Q$ 次随机; $(Q^n)_{ij}$ 为"$n$ 步后到 $j$ 且始终留在 $T$"的概率

- [ ] **Ch4 Thm 4.11.2 — 灭绝概率的不动点刻画 (fixed-point characterization of extinction)**:
    + **假设**: Galton–Watson, 子代 PGF $G$, 灭绝概率 $\eta$
    + **结论**: $\eta$ 是 $s=G(s)$ 在 $[0,1]$ 中的最小解; 从 $m$ 个独立祖先出发灭绝概率为 $\eta^m$
    + **注**: $\eta=\lim_nG_n(0)$, 且 $\eta_n\uparrow\eta$

- [ ] **Ch4 Thm 4.11.3 — 灭绝的分类 (extinction classification)**:
    + **假设**: 子代均值 $\mu=E\xi$, 方差 $\sigma^2$, 非退化 ($p_k<1$ 对一切 $k$, $p_0>0$)
    + **结论**: $\mu<1\Rightarrow\eta=1$; $\mu>1\Rightarrow\eta<1$; $\mu=1,\sigma^2>0\Rightarrow\eta=1$; $\mu=1,\sigma^2=0\Rightarrow\eta=0$ (此时 $\xi\equiv1$)
    + **证明工具**: $G$ 凸、$G(1)=1$、$G'(1-)=\mu$; $\mu>1$ 时曲线在 $1$ 左侧与对角线相交, $\mu=1$ 非退化时严格凸

- [ ] **Ch4 Thm 4.12.1 — 返回与首次返回生成函数 (return and first-return generating functions)**:
    + **假设**: 一维最近邻随机游走, $P_0(s)=\sum_np_{00}^{(n)}s^n$, $F_0(s)=\sum_nf_{00}^{(n)}s^n$
    + **结论**: $P_0(s)=1+P_0(s)F_0(s)$; $P_0(s)=1/\sqrt{1-4pqs^2}$; $F_0(s)=1-\sqrt{1-4pqs^2}$

### Chapter 5

- [ ] **Ch5 Thm 5.2.6 — 泊松过程两定义等价 (equivalence of the two definitions)**:
    + **假设**: 计数过程满足增量分布定义 (Def 5.2.4) 或无穷小定义 (Def 5.2.5) 之一
    + **结论**: 两定义互相推出; 且 $P(N(t)=k)=e^{-\lambda t}(\lambda t)^k/k!$

- [ ] **Ch5 Thm 5.3.1 — 间隔时间表示 (interarrival-time representation)**:
    + **假设**: 齐次泊松过程速率 $\lambda$; $T_n=S_n-S_{n-1}$
    + **结论**: $T_1,T_2,\ldots$ i.i.d. $\sim\mathrm{Exp}(\lambda)$; 反之由 i.i.d. 指数间隔构造的过程是速率 $\lambda$ 的泊松过程

- [ ] **Ch5 Thm 5.4.1 — 泊松过程稀疏 (Poisson splitting)**:
    + **假设**: 齐次泊松过程速率 $\lambda$; 每个事件独立地以概率 $p$ 标记为类型 1
    + **结论**: 类型 1 与类型 2 子过程为**相互独立**的齐次泊松过程, 速率分别为 $\lambda p$ 与 $\lambda(1-p)$

- [ ] **Ch5 Thm 5.6.4 — 条件到达时刻即均匀次序统计量 (conditional arrival times are uniform order statistics)**:
    + **假设**: 齐次泊松过程; 条件于 $N(t)=n$
    + **结论**: $(S_1,\ldots,S_n)\stackrel{d}{=}(Y_{(1)},\ldots,Y_{(n)})$, $Y_i$ i.i.d. $\mathrm{Unif}[0,t]$; 条件密度 $n!/t^n$ on $0<s_1<\cdots<s_n<t$

- [ ] **Ch5 Thm 5.7.7 — 非齐次增量的分布 (distribution of nonhomogeneous increments)**:
    + **假设**: NHPP 强度 $\lambda(\cdot)$, $m(t)=\int_0^t\lambda$
    + **结论**: $N(t)-N(s)\sim\mathrm{Poisson}\bigl(m(t)-m(s)\bigr)$; $EN(t)=\operatorname{Var}(N(t))=m(t)$

---

## Corollaries / 推论

### Chapter 4

- [ ] **Ch4 Cor 4.12.2 — 常返与零常返 (recurrence and null recurrence)**:
    + **假设**: 一维最近邻随机游走, 增量 $\pm1$ 概率 $p,q=1-p$
    + **结论**: $f_{00}=F_0(1-)=1-\sqrt{1-4pq}=1-|p-q|$; 常返 $\iff p=q=1/2$; 对称时 $E_0T_0^+=F_0'(1-)=\infty$, 即零常返

### Chapter 5

- [ ] **Ch5 Cor 5.7.4 — 受控过程构造 (dominating-process construction)**:
    + **假设**: $N$ 为强度 $\lambda(t)$ 的 NHPP; $\lambda(t)\le\Lambda$ 对一切 $t$; $M$ 为与 $N$ 独立的 NHPP, 强度 $\Lambda-\lambda(t)$
    + **结论**: $N+M$ 是速率 $\Lambda$ 的齐次泊松过程; 从它按概率 $\lambda(t)/\Lambda$ 保留即得 $N$ (时变稀疏)

---

## Remarks / 注记 (有编号且可考)

- [ ] **Ch2 Rem 2.1.2 — 可测性 (measurability)**:
    + **结论**: 测度论要求 $\{X\le x\}\in\mathcal{F}$ 对一切 $x$; 本课取简化定义 $X:S\to\mathbb{R}$

- [ ] **Ch2 Rem 2.5.6 — 连续边缘不必给出联合密度 (continuous marginals need not give a joint density)**:
    + **例**: $X\sim\mathrm{Unif}[0,1]$, $Y=X$; 两边缘连续但 $(X,Y)$ 集中在对角线 (二维面积 0), 故无二维密度
    + **论证**: 若有密度则 $P(X=Y)=0$, 与 $P(X=Y)=1$ 矛盾

- [ ] **Ch2 Rem 2.8.5 — 独立性为何重要 (why independence matters)**:
    + **结论**: 若 $X_1=\cdots=X_n=X$, 则 $\bar X_n=X$, $\mathrm{Var}(\bar X_n)=\mathrm{Var}(X)$, 平均不降低随机性; WLLN 的 $\sigma^2/n$ 收缩依赖足够弱的相依性

- [ ] **Ch2 Rem 2.8.8 — 关于 CLT 的附加假设 (on the extra assumption)**:
    + **结论**: 经典 CLT 不要求 0 邻域的 m.g.f.; 教材证明是 m.g.f. 精简版, 一般证明用特征函数 + Lévy 连续性定理; 有限方差是本质条件, Lindeberg 条件推广到非同分布三角阵列

- [ ] **Ch3 Rem 3.5.5 — 标准高斯向量的正交变换 (orthogonal transformations of a standard Gaussian vector)**:
    + **假设**: $X_1,X_2$ i.i.d. $N(0,1)$; $O$ 为 $2\times2$ 正交矩阵; $(Z_1,Z_2)^{\top}=rO(X_1,X_2)^{\top}$
    + **结论**: $Z_1\perp\!\!\!\perp Z_2$, 各 $\sim N(0,r^2)$
    + **注**: 标准正态密度旋转不变; Ex 3.5.4 的和–差经重标度对应某正交矩阵


### Chapter 4

- [ ] **Ch4 Rem 4.6.8 — 平稳方程为什么必然出现 (why the stationary equation appears)**:
    + **假设**: $p_{ij}^{(n)}\to\pi_j$ 且极限与 $i$ 无关
    + **结论**: $\pi=\pi P$ (在全概率公式中取极限); 故任何极限分布必平稳
    + **用途**: 求极限分布时先解 $\pi=\pi P$, 再验证收敛条件

- [ ] **Ch4 Rem 4.8.2 — $Q^n$ 元素的概率意义 (probabilistic meaning of the entries of $Q^n$)**:
    + **结论**: $(Q^n)_{ij}=P_i(X_n=j,\ X_1,\ldots,X_n\in T)$; $G_T=\sum_nQ^n$ 是期望占用时间; 吸收态只通过行和缺失的质量进入


### Chapter 5

- [ ] **Ch5 Rem 5.1.5 — 风险率解释 (hazard-rate interpretation)**:
    + **假设**: 非负连续型 $X$, 密度 $f$, 生存函数 $\bar F>0$
    + **结论**: 风险率 $r(t)=f(t)/\bar F(t)$ 是"已活到 $t$ 后下一瞬间出事的速率"; $r\equiv\lambda$ 当且仅当指数分布; $\bar F(t)=\exp(-\int_0^tr(u)du)$

- [ ] **Ch5 Rem 5.6.5 — 有序与无序表述 (ordered and unordered formulations)**:
    + **假设**: $Y_1,\ldots,Y_n$ 独立同分布 $\mathrm{Unif}[0,t]$
    + **结论**: $(S_1,\ldots,S_n)\mid\{N(t)=n\}\overset{d}{=}(Y_{(1)},\ldots,Y_{(n)})$ (有序); 无序集合 $\{S_1,\ldots,S_n\}\mid\{N(t)=n\}\overset{d}{=}\{Y_1,\ldots,Y_n\}$

---

## Examples / 例 (有编号, 常直接当事实用)

### Chapter 2

- [ ] **Ch2 Ex 2.1.8 — 两次抛硬币正面数的 c.d.f.**:
    + **结论**: $F_X(x)=0,\frac14,\frac34,1$ 分别在 $x<0$, $0\le x<1$, $1\le x<2$, $x\ge2$; 右连续阶梯, 跳跃 $=$ 点质量

- [ ] **Ch2 Ex 2.4.2 / 2.4.3 / 2.4.4 — 伯努利 / 二项 / 正态的均值**:
    + **结论**: $\mathrm{Bernoulli}(p)$: $EX=p$; $\mathrm{Bin}(n,p)$: $EX=np$; $N(\mu,\sigma^2)$: $EX=\mu$
    + **技巧**: 二项用 $k\binom nk=n\binom{n-1}{k-1}$; 正态用对称性

- [ ] **Ch2 Ex 2.4.10 — 正态的方差**:
    + **结论**: $\mathrm{Var}(X)=\sigma^2\int t^2\varphi(t)dt=\sigma^2$ (用 $t^2\varphi=-t\varphi'$ 分部积分)

- [ ] **Ch2 Ex 2.5.2 — 身高体重 (height and weight)**:
    + **结论**: $P(H\ge175)=3/5$, $P(W\ge70)=2/5$, $P(H\ge175,W\ge70)=1/5\ne(3/5)(2/5)$
    + **教训**: 边缘分布不能决定联合分布

- [ ] **Ch2 Ex 2.5.9 — $n$ 次抽取的不同种类数期望**:
    + **结论**: $EX=N\bigl(1-(1-1/N)^n\bigr)$ (指示变量 + 线性性)

- [ ] **Ch2 Ex 2.5.10 — 集齐全部种类的期望时间**:
    + **结论**: $ET=N\sum_{j=1}^N1/j=NH_N\approx N\log N$ (分段几何等待之和)

- [ ] **Ch2 Ex 2.6.6 — 相关但不相关 (dependent but uncorrelated)**:
    + **结论**: $P(X=-1)=P(X=0)=P(X=1)=1/3$, $Y=\mathbf{1}_{\{X=0\}}$; $\mathrm{Cov}(X,Y)=0$ 但 $X,Y$ 不独立

- [ ] **Ch2 Ex 2.6.7 — 两独立 $\mathrm{Unif}[0,1]$ 之和**:
    + **结论**: $f_{X+Y}(z)=z$ ($0\le z\le1$), $2-z$ ($1<z\le2$), 否则 0 (三角密度)

- [ ] **Ch2 Ex 2.7.5 — 泊松的均值与方差 (经 m.g.f.)**:
    + **结论**: $M_X(t)=e^{\lambda(e^t-1)}$; $EX=\lambda$, $\mathrm{Var}(X)=M''(0)-[M'(0)]^2=\lambda$

- [ ] **Ch2 Ex 2.7.6 — 独立泊松之和**:
    + **结论**: $X+Y\sim\mathrm{Poisson}(\lambda+\mu)$ (MGF 相乘 + 唯一性)

- [ ] **Ch2 Ex 2.7.7 — 独立正态之和**:
    + **结论**: $\sum_iX_i\sim N(\sum_i\mu_i,\sum_i\sigma_i^2)$ (MGF 相乘)

### Chapter 3

- [ ] **Ch3 Ex 3.1.3 — 两独立泊松条件于和**:
    + **结论**: $X\mid(X+Y=n)\sim\mathrm{Bin}\bigl(n,\lambda_1/(\lambda_1+\lambda_2)\bigr)$

- [ ] **Ch3 Ex 3.2.3 — 泊松例再访 (条件期望)**:
    + **结论**: $E[X\mid X+Y=n]=n\lambda_1/(\lambda_1+\lambda_2)$; $E[X\mid X+Y]=\frac{\lambda_1}{\lambda_1+\lambda_2}(X+Y)$

- [ ] **Ch3 Ex 3.2.5 — 骰子与奇偶信息**:
    + **结论**: $EY=7/2$; $E[Y\mid X=1]=4$, $E[Y\mid X=0]=3$, 故 $E[Y\mid X]=3+X$

- [ ] **Ch3 Ex 3.2.7 — 矿工问题 (the miner problem)**:
    + **结论**: 三隧道 $3/5/7$ 小时, 等概率; $ET=\frac13(3+(5+ET)+(7+ET))\Rightarrow ET=15$

- [ ] **Ch3 Ex 3.5.1 — 标准正态的平方**:
    + **结论**: $F_Y(y)=2\Phi(\sqrt y)-1$ ($y\ge0$); $f_Y(y)=\frac{1}{\sqrt{2\pi y}}e^{-y/2}$, 即 $\chi^2_1$ 密度

- [ ] **Ch3 Ex 3.5.3 — 和与差 (sum and difference)**:
    + **结论**: $X_1=\frac{Y_1+Y_2}{2}$, $X_2=\frac{Y_1-Y_2}{2}$; 正向雅可比 $\det=-2$, 故 $f_{Y_1,Y_2}=\frac12f_{X_1,X_2}(\cdot)$

- [ ] **Ch3 Ex 3.5.4 — 两独立标准正态的和与差**:
    + **结论**: $f_{Y_1,Y_2}=\frac{1}{4\pi}e^{-(y_1^2+y_2^2)/4}$; $Y_1\perp\!\!\!\perp Y_2$, 各 $N(0,2)$

- [ ] **Ch3 Ex 3.5.6 — 均匀正方形映成菱形 (uniform square into a diamond)**:
    + **结论**: $f_{Y_1,Y_2}=\frac12$ 当 $0\le y_1+y_2\le2$, $0\le y_1-y_2\le2$; 支撑顶点 $(0,0),(1,1),(2,0),(1,-1)$


### Chapter 4

- [ ] **Ch4 Ex 4.1.4 — 一般随机游走 (a general random walk)**:
    + **结论**: $X_n=X_0+\sum_{k\le n}\xi_k$ ($\xi$ i.i.d., PMF $q$) 是马尔可夫链, $p_{ij}=q(j-i)$; 行和 $\sum_rq(r)=1$

- [ ] **Ch4 Ex 4.1.5 — 分支过程 (branching process)**:
    + **结论**: $X_{n+1}=\sum_{m=1}^{X_n}\xi_{n,m}$; $p_{ij}=P(\sum_{m=1}^i\xi_{n,m}=j)$; $0$ 吸收

- [ ] **Ch4 Ex 4.1.6 — Ehrenfest 两 urn 模型 (Ehrenfest chain)**:
    + **结论**: $p_{k,k+1}=(r-k)/r$, $p_{k,k-1}=k/r$, 其余为 $0$; 不可约, 周期 $2$

- [ ] **Ch4 Ex 4.2.2 — 两状态手机模型 (a two-state phone model)**:
    + **结论**: $P=\begin{pmatrix}\alpha&1-\alpha\\\beta&1-\beta\end{pmatrix}$; 数值 $\alpha=0.7,\beta=0.4$ 时 $P=\begin{pmatrix}0.7&0.3\\0.4&0.6\end{pmatrix}$

- [ ] **Ch4 Ex 4.2.5 — 手机模型的多步转移 (several steps in the phone model)**:
    + **结论**: $P^4=\begin{pmatrix}0.5749&0.4251\\0.5668&0.4332\end{pmatrix}$, $P^8\approx\begin{pmatrix}0.5714567&0.4285433\\0.5713911&0.4286089\end{pmatrix}$; 行趋同, 提示极限 $(4/7,3/7)$

- [ ] **Ch4 Ex 4.2.6 / Ex 4.2.7 — 最近邻随机游走与吸收边界 (nearest-neighbor walk and absorbing boundaries)**:
    + **结论**: 内部 $p_{i,i+1}=p$, $p_{i,i-1}=q$; 例 4.2.7 加 $p_{00}=p_{NN}=1$, $0,N$ 吸收, $1,\ldots,N-1$ 暂态

- [ ] **Ch4 Ex 4.3.5 / Ex 4.3.6 — 转移图与多个互通类 (transition graph and several classes)**:
    + **结论**: 例 4.3.5 的 $4\times4$ 矩阵虽多零元但不可约; 例 4.3.6 可有互通类 $\{0,1\},\{2\},\{3\}$, 单向箭头不合并

- [ ] **Ch4 Ex 4.6.9 — 两状态链的平稳分布 (stationary distribution of the two-state phone model)**:
    + **结论**: $\pi_0=\beta/(\beta+1-\alpha)$, $\pi_1=(1-\alpha)/(\beta+1-\alpha)$; $\alpha=0.7,\beta=0.4$ 时 $\pi=(4/7,3/7)\approx(0.5714,0.4286)$

- [ ] **Ch4 Ex 4.6.10 — 阶层流动模型 (a simple model of class mobility)**:
    + **结论**: $P$ 如讲义 §4.6; 解 $\pi=\pi P$ 得 $\pi\approx(0.0624,0.6234,0.3142)$

- [ ] **Ch4 Ex 4.10.4 — 独立 Poisson 之和 (sum of independent Poisson variables)**:
    + **结论**: $X\sim\mathrm{Poisson}(\lambda)$, $Y\sim\mathrm{Poisson}(\nu)$ 独立 $\Rightarrow$ $X+Y\sim\mathrm{Poisson}(\lambda+\nu)$ (PGF 相乘)

- [ ] **Ch4 Ex 4.10.6 — Poisson 稀疏 (Poisson thinning)**:
    + **结论**: $N\sim\mathrm{Poisson}(\lambda)$, 每对象独立以概率 $p$ 保留, 则保留数 $K\sim\mathrm{Poisson}(\lambda p)$; $G_K(s)=G_N(1-p+ps)$


### Chapter 5

- [ ] **Ch5 Ex 5.4.2 — 移民来源分类 (immigration classification)**:
    + **结论**: 速率 $10$/周, 每个移民独立以 $1/12$ 为英国后裔; $4$ 周内该类人数 $\sim\mathrm{Poisson}(10/3)$, 无该类到达概率 $e^{-10/3}$
    + **技巧**: 先稀疏得新速率 $10/12$, 再乘观察时长 $4$

- [ ] **Ch5 Ex 5.7.8 — 热狗摊顾客到达 (customer arrivals at a hot-dog stand)**:
    + **结论**: $\lambda(t)=5+5t$ ($0\le t\le3$), $20$ ($3<t\le5$), $20-2(t-5)$ ($5<t\le9$); 8:30–9:30 对应 $[1/2,3/2]$, 平均数为 $\int_{1/2}^{3/2}(5+5t)dt=10$, 故计数 $\sim\mathrm{Poisson}(10)$, 无顾客概率 $e^{-10}$
    + **注**: 变强度必须积分; 分段区间要逐段相加

---

## (自拟) 补充整理

- [ ] **Ch5 非齐次过程的累计强度 (自拟) (integrated intensity of an NHPP)**:
    + **假设**: NHPP 强度 $\lambda(t)\ge0$ 可积
    + **公式**: 区间 $(s,t]$ 计数参数为 $\int_s^t\lambda(u)du$; 零到达概率为 $\exp(-\int_s^t\lambda(u)du)$


- [ ] **常用分布的期望与方差 (means and variances of the common laws)**:
    + **离散**: $\mathrm{Bernoulli}(p)$: $p$, $p(1-p)$; $\mathrm{Bin}(n,p)$: $np$, $np(1-p)$; $\mathrm{Geom}(p)$: $1/p$, $(1-p)/p^2$; $\mathrm{Poisson}(\lambda)$: $\lambda$, $\lambda$
    + **连续**: $\mathrm{Unif}[a,b]$: $\frac{a+b}{2}$, $\frac{(b-a)^2}{12}$; $\mathrm{Exp}(\lambda)$: $1/\lambda$, $1/\lambda^2$; $\mathrm{Gamma}(\alpha,\lambda)$: $\alpha/\lambda$, $\alpha/\lambda^2$; $N(\mu,\sigma^2)$: $\mu$, $\sigma^2$
    + **注**: 几何分布按"从 $1$ 起"约定; 若用"失败次数"约定, 均值改为 $(1-p)/p$

- [ ] **常用分布的 m.g.f. (moment generating functions of the common laws)**:
    + **结论**: $\mathrm{Bernoulli}(p)$: $1-p+pe^t$; $\mathrm{Bin}(n,p)$: $(1-p+pe^t)^n$; $\mathrm{Poisson}(\lambda)$: $e^{\lambda(e^t-1)}$; $\mathrm{Exp}(\lambda)$: $\lambda/(\lambda-t)$ ($t<\lambda$); $\mathrm{Gamma}(\alpha,\lambda)$: $\bigl(\lambda/(\lambda-t)\bigr)^\alpha$ ($t<\lambda$); $N(\mu,\sigma^2)$: $e^{\mu t+\sigma^2t^2/2}$
    + **用途**: 独立和识别分布; 求矩 $M^{(k)}(0)$

- [ ] **几何分布期望的两种推导 (two derivations of the geometric mean)**:
    + **级数法**: $EX=p\sum_{k\ge1}kq^{k-1}=p/(1-q)^2=1/p$, $q=1-p$
    + **条件期望法**: $EX=p\cdot1+(1-p)(1+EX)\Rightarrow EX=1/p$ (首步分析, 与 Ch.4 同法)

- [ ] **Coupon collector 的双结论 (two coupon-collector conclusions)**:
    + **种类数**: $n$ 次抽取后不同种类数期望 $N\bigl(1-(1-1/N)^n\bigr)$
    + **集齐时间**: $ET=NH_N\approx N\log N$; $N$ 大时 $T/N$ 集中在 $\log N$ 附近

- [ ] **变换方法的选择树 (which transformation method to use)**:
    + $g$ **严格单调** $\Rightarrow$ 用 Prop 3.5.2 的密度公式 (乘 $|(g^{-1})'|$)
    + $g$ **非一一** (如平方, 绝对值) $\Rightarrow$ 用原像法 (Ex 3.5.1) 或分片求和
    + **多维一一** $\Rightarrow$ 用 Jacobian (正向 $1/|J_T|$ 或逆向 $|\det\partial(a,b)/\partial(u,v)|$)
    + **只需期望** $\Rightarrow$ 不必求分布, 直接用 LOTUS (Prop 2.4.5 / 2.5.7)

- [ ] **条件化的三条主力公式 (the three workhorses of conditioning)**:
    + **全期望**: $EY=E[E[Y\mid X]]$ (Thm 3.2.6)
    + **全概率**: $P(A)=E[P(A\mid X)]$ ($Y$ 离散求和 / 连续积分)
    + **全方差**: $\mathrm{Var}(Y)=E[\mathrm{Var}(Y\mid X)]+\mathrm{Var}(E[Y\mid X])$
    + **注**: 三者都是"先按 $X$ 分层, 再对 $X$ 加权平均"; 条件化经常把难题化为低维问题

- [ ] **随机游走与赌徒破产的关键公式 (random walk and gambler's ruin)**:
    + **上行概率 $p$, $q=1-p$**: 命中 $N$ 先于 $0$ 的概率 $u_i=\dfrac{1-(q/p)^i}{1-(q/p)^N}$ ($p\neq q$), $u_i=i/N$ ($p=q$)
    + **注**: $N\to\infty$ 时 $p>1/2$ 极限 $1-(q/p)^i$, $p\le1/2$ 极限 $0$; 见 Ch4 §4.7

- [ ] **乘法法则与链式法则 (multiplication rule and chain rule)**:
    + **假设**: 相应条件概率有定义 (如 $P(B)>0$, $P(A\cap B)>0$)
    + **公式**: $P(A\cap B)=P(A\mid B)P(B)=P(B\mid A)P(A)$; 链式 $P(A\cap B\cap C)=P(A)P(B\mid A)P(C\mid A\cap B)$

- [ ] **乘积概率空间 (product probability space)**:
    + **假设**: 两个独立实验 $(S_1,P_1)$, $(S_2,P_2)$
    + **公式**: $P(E_1\times E_2)=P_1(E_1)P_2(E_2)$; 实验重复 $n$ 次时概率为各次之积

- [ ] **常用离散分布的 p.m.f. 一览 (p.m.f. of the common discrete laws)**:
    + **结论**: $\mathrm{Bernoulli}(p)$: $p^k(1-p)^{1-k}$, $k\in\{0,1\}$; $\mathrm{Bin}(n,p)$: $\binom nk p^k(1-p)^{n-k}$; $\mathrm{Geom}(p)$: $(1-p)^{k-1}p$, $k\ge1$; $\mathrm{NegBin}(r,p)$: $\binom{k-1}{r-1}p^r(1-p)^{k-r}$, $k\ge r$; $\mathrm{Poisson}(\lambda)$: $e^{-\lambda}\lambda^k/k!$, $k\ge0$

- [ ] **常用连续分布的 p.d.f. 一览 (p.d.f. of the common continuous laws)**:
    + **结论**: $\mathrm{Unif}[a,b]$: $\frac{1}{b-a}\mathbf{1}_{[a,b]}$; $\mathrm{Exp}(\lambda)$: $\lambda e^{-\lambda x}\mathbf{1}_{[0,\infty)}$; $\mathrm{Gamma}(\alpha,\lambda)$: $\frac{\lambda^\alpha}{\Gamma(\alpha)}x^{\alpha-1}e^{-\lambda x}\mathbf{1}_{(0,\infty)}$; $N(\mu,\sigma^2)$: $\frac{1}{\sqrt{2\pi}\sigma}e^{-(x-\mu)^2/(2\sigma^2)}$
    + **c.d.f.**: $\mathrm{Unif}$: $\frac{x-a}{b-a}$; $\mathrm{Exp}$: $1-e^{-\lambda x}$; $N$: $\Phi\bigl(\frac{x-\mu}{\sigma}\bigr)$

- [ ] **标准高斯积分族 (自拟) (standard Gaussian integrals)**:
    + **假设**: $a>0$; $b,c\in\mathbb{R}$; 积分在 $\mathbb{R}$ 上绝对收敛
    + **公式 (基本)**: $\int_{-\infty}^{\infty}e^{-x^{2}/2}dx=\sqrt{2\pi}$; $\int_{-\infty}^{\infty}e^{-x^{2}}dx=\sqrt{\pi}$
    + **公式 (伸缩)**: $\int_{-\infty}^{\infty}e^{-ax^{2}}dx=\sqrt{\pi/a}$; 特别 $a=\frac{1}{2\sigma^{2}}$ 时 $=\sigma\sqrt{2\pi}$
    + **公式 (平移)**: $\int_{-\infty}^{\infty}e^{-a(x-b)^{2}}dx=\sqrt{\pi/a}$ (积分值与 $b$ 无关: 平移不变性)
    + **公式 (线性项, 配平方)**: $\int_{-\infty}^{\infty}e^{-ax^{2}+bx}dx=\sqrt{\pi/a}\;e^{b^{2}/(4a)}$; 一般 $\int e^{-ax^{2}+bx+c}dx=\sqrt{\pi/a}\;e^{c+b^{2}/(4a)}$
    + **注**: 来源为 Prop 2.3.8 (极坐标); 推导链 $\int e^{-x^{2}/2}=\sqrt{2\pi}\Rightarrow\int e^{-v^{2}}=\sqrt\pi\Rightarrow$ 伸缩/平移得一般式; 用于 Thm 2.6.8 卷积证明与 Prop 3.3.4 二元正态条件律; 原函数非初等, 只能查表或数值
- [ ] **几何级数与负二项级数 (geometric and negative-binomial series)**:
    + **公式**: $\sum_{k\ge0}q^k=\frac{1}{1-q}$ ($|q|<1$); $\sum_{k\ge1}kq^{k-1}=\frac{1}{(1-q)^2}$; $\sum_{k\ge r}\binom{k-1}{r-1}x^{k-r}=\frac{1}{(1-x)^r}$
    + **用途**: 几何/负二项/泊松的归一化与矩阵; 见 Ch2 §2.2

---

## 易错对照 (common traps)

- [ ] **$P(X=x)=0$ $\not\Rightarrow$ 无信息**:
    + **正确**: 连续分布的信息在区间/集合概率与密度; $P(a<X\le b)=\int_a^bf$
    + **常见错误**: 由 $P(X=x)=0$ 断言"$X$ 不可能取 $x$"

- [ ] **密度 vs 概率**:
    + **正确**: 密度可 $>1$ (如 $\mathrm{Unif}[0,1/2]$ 密度 $2$); 概率是积分
    + **常见错误**: 把 $f_X(x)$ 直接当概率, 或要求 $f\le1$

- [ ] **几何分布的起点**:
    + **正确**: 本课 $k=1,2,\ldots$, $EX=1/p$; "失败次数"约定从 $0$ 起, $EX=(1-p)/p$, 二者差 1
    + **常见错误**: 混用两种约定导致差 1

- [ ] **线性性 vs 方差可加**:
    + **正确**: $E[\sum a_iX_i]=\sum a_iEX_i$ **恒成立**; $\mathrm{Var}(\sum X_i)=\sum\mathrm{Var}(X_i)$ **仅当独立/零相关**
    + **常见错误**: 对方差条件反射地"可加", 忽略协方差项

- [ ] **不相关 $\neq$ 独立**:
    + **正确**: 独立 $\Rightarrow$ 零协方差; 反之不真 (Ch2 Ex 2.6.6); 二元正态族内等价
    + **常见错误**: 由 $\mathrm{Cov}=0$ 推出独立

- [ ] **$E[Y\mid X]$ vs $E[Y\mid X=x]$**:
    + **正确**: 前者是随机变量 $m(X)$, 后者是数
    + **常见错误**: 把条件期望写成常数, 或在全期望里把内外层对象搞混

- [ ] **连续条件律的分母**:
    + **正确**: $f_{Y\mid X}=f_{X,Y}/f_X$, 需 $f_X(x)>0$; 由短区间条件概率取极限得到
    + **常见错误**: 写 $P(Y\le y\mid X=x)=P(Y\le y,X=x)/P(X=x)$ (分母为 0)

- [ ] **单调变换漏绝对值**:
    + **正确**: $f_Y(y)=f_X(g^{-1}(y))|(g^{-1})'(y)|$
    + **常见错误**: 减函数时得负密度; 非单调时硬套公式

- [ ] **雅可比的正/逆**:
    + **正确**: $f_{U,V}=f_{X,Y}(T^{-1})\cdot|\det DT^{-1}|=f_{X,Y}/|J_T|$; 两者互为倒数
    + **常见错误**: 用了正向行列式却没取倒数 (结果差一个常数因子)

- [ ] **MGF 的存在域**:
    + **正确**: 只在含 0 的区间上讨论; $\mathrm{Exp}$ 仅 $t<\lambda$; 柯西无 m.g.f.
    + **常见错误**: 在 $t\ge\lambda$ 处套用 $\lambda/(\lambda-t)$

- [ ] **CLT 的标准化**:
    + **正确**: 分子 $\sum(X_i-\mu)$, 分母 $\sigma\sqrt n$
    + **常见错误**: 分母写 $\sigma n$; 忘记中心化

- [ ] **切比雪夫的量纲**:
    + **正确**: $P(|X-\mu|\ge a)\le\mathrm{Var}(X)/a^2$, $a$ 与 $X$ 同量纲; 取 $a=k\sigma$ 得 $1/k^2$
    + **常见错误**: 把 $\mathrm{Var}$ 与 $\mathrm{SD}$ 混用

---

## 问答沉淀

_(对话中解释过的知识点在此留档; 目前条目已并入上述分区, 新增对话内容按类型分区追加.)_
