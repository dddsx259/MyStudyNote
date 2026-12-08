# 题集 — Ch03 Conditional & Transformations

> 对齐: `Lec/Lec03 probability theory lecture notes Ch03 讲义.md`.
> 含: (1) 练习题 (2) 课件证明.

## 课件证明

> 编号沿用教材 (`Ch3 Prop 3.2.4` = Ch.3 Proposition 3.2.4); 教材未编号的整理项标 `(自拟)`.
> 完整叙述与逐步推导见 `Lec/Lec03 probability theory lecture notes Ch03 讲义.md`.

### P1. Ch3 Prop 3.1.2 — 独立时条件分布等于边缘

- **陈述**: **假设** $X\perp\!\!\!\perp Y$, $p_X(x)>0$; **结论** $p_{Y\mid X}(y\mid x)=p_Y(y)$, 且 $F_{Y\mid X}(y\mid x)=F_Y(y)$.
- **证明 (分步)**:
  1. 独立性给 $p_{X,Y}(x,y)=p_X(x)p_Y(y)$.
  2. 代入条件密度比 $p_{Y\mid X}=p_{X,Y}/p_X$; 约去 $p_X(x)$.
  3. 对 $y$ 求和得 c.d.f. 版本.
- **来源**: 讲义 §3.1.1

### P2. Ch3 Def 3.1.1 的自洽性 + Ex 3.1.3 — 条件分布归一与泊松条件二项

- **陈述**: **结论** (a) $\sum_yp_{Y\mid X}(y\mid x)=1$; (b) $X\sim\mathrm{Poisson}(\lambda_1)$, $Y\sim\mathrm{Poisson}(\lambda_2)$ 独立 $\Rightarrow X\mid(X+Y=n)\sim\mathrm{Bin}(n,\lambda_1/(\lambda_1+\lambda_2))$.
- **证明 (分步)**:
  1. (a) $\sum_yp_{X,Y}(x,y)=p_X(x)$, 故比值求和为 1.
  2. (b) 分子 $P(X=k,Y=n-k)=e^{-\lambda_1}\lambda_1^k/k!\cdot e^{-\lambda_2}\lambda_2^{n-k}/(n-k)!$.
  3. 分母由可加性 $P(X+Y=n)=e^{-(\lambda_1+\lambda_2)}(\lambda_1+\lambda_2)^n/n!$.
  4. 相除化简为 $\binom nk p^k(1-p)^{n-k}$, $p=\lambda_1/(\lambda_1+\lambda_2)$.
- **来源**: 讲义 §3.1.1–3.1.2

### P3. Ch3 Def 3.2.1 / 3.2.2 + 基本恒等式

- **陈述**: **结论** (a) $E[X\mid X]=X$; (b) $X\perp\!\!\!\perp Y\Rightarrow E[X\mid Y]=EX$.
- **证明 (分步)**:
  1. (a) $E[X\mid X=x]=\sum_{x'}x'P(X=x'\mid X=x)=x$ (只有 $x'=x$ 项非零).
  2. (b) 由 P1, $p_{X\mid Y}(x\mid y)=p_X(x)$, 故 $E[X\mid Y=y]=\sum_xxp_X(x)=EX$ 与 $y$ 无关.
  3. 于是 $E[X\mid Y]=EX$ 为常数随机变量.
- **来源**: 讲义 §3.2.3

### P4. Ch3 §3.2.2 — 期望是均方最优常数预测

- **陈述**: **结论** 对任意 $c\in\mathbb{R}$, $E[(Y-c)^2]=\mathrm{Var}(Y)+(EY-c)^2$; 故最优常数为 $c=EY$.
- **证明 (分步)**:
  1. 写 $Y-c=(Y-EY)+(EY-c)$.
  2. 平方取期望, 交叉项 $2(EY-c)E[Y-EY]=0$.
  3. 右端只有 $(EY-c)^2$ 依赖 $c$, 故 $c=EY$ 唯一最小.
- **来源**: 讲义 §3.2.2

### P5. Ch3 Prop 3.2.4 — 均方最优预测

- **陈述**: **假设** $EY^2<\infty$, $m(X)=E[Y\mid X]$; **结论** 对任意平方可积 $h(X)$,
  $E[(Y-h(X))^2]=E[(Y-m(X))^2]+E[(m(X)-h(X))^2]$.
- **证明 (分步)**:
  1. 展开 $Y-h=(Y-m)+(m-h)$.
  2. 交叉项 $2E[(Y-m)(m-h)]$; 对 $X$ 取条件期望 (全期望), 给定 $X$ 时 $m-h$ 可提出.
  3. $E[Y-m(X)\mid X]=E[Y\mid X]-m(X)=0$, 故交叉项为 0.
  4. 得分解式; 第二项非负且 $=0\iff h(X)=m(X)$ a.s.
- **来源**: 讲义 §3.2.2

### P6. Ch3 Thm 3.2.6 — 全期望定律 (离散证明)

- **陈述**: **结论** $EY=E[E[Y\mid X]]=\sum_xE[Y\mid X=x]p_X(x)$.
- **证明 (分步)**:
  1. 用 $p_{X,Y}(x,y)=p_{Y\mid X}(y\mid x)p_X(x)$.
  2. $\sum_x\sum_yy\,p_{Y\mid X}(y\mid x)p_X(x)=\sum_x\sum_yy\,p_{X,Y}(x,y)$.
  3. 交换求和并边缘化: $=\sum_yy\,p_Y(y)=EY$.
- **来源**: 讲义 §3.2.3

### P7. Ch3 Prop 3.2.8 — 随机和的期望

- **陈述**: **假设** $N$ 非负整值, 与 i.i.d. $X_i$ 独立, $EN<\infty$, $E|X_1|<\infty$; **结论** $E[\sum_{i=1}^NX_i]=(EN)(EX_1)$.
- **证明 (分步)**:
  1. 条件于 $N=n$: $E[S_N\mid N=n]=\sum_{i=1}^nEX_i=nEX_1$ (独立性使条件律不改变 $X_i$).
  2. 故 $E[S_N\mid N]=N\,EX_1$.
  3. 全期望: $E[S_N]=E[N\,EX_1]=(EN)(EX_1)$; $N=0$ 时空和为 0.
- **来源**: 讲义 §3.2.4

### P8. Ch3 Def 3.3.1 — 密度比公式的自洽性

- **陈述**: **假设** $(X,Y)$ 联合连续, $f_X(x)>0$; **结论** $f_{Y\mid X}(y\mid x)=f_{X,Y}(x,y)/f_X(x)$ 是密度 (非负且积分为 1).
- **证明 (分步)**:
  1. 非负性显然.
  2. $\int f_{Y\mid X}(y\mid x)dy=\frac{1}{f_X(x)}\int f_{X,Y}(x,y)dy=\frac{f_X(x)}{f_X(x)}=1$ (边缘化).
  3. 动机 (非证明): 对短区间取极限 $\Delta\downarrow0$ 的比值即得该式.
- **来源**: 讲义 §3.3.1

### P9. Ch3 Thm 3.2.6 — 全期望定律 (连续证明)

- **陈述**: **结论** $EY=\int E[Y\mid X=x]f_X(x)dx$.
- **证明 (分步)**:
  1. 令 $m(x)=E[Y\mid X=x]=\int yf_{Y\mid X}(y\mid x)dy$.
  2. 乘 $f_X$ 并二重积分: $\int m(x)f_X(x)dx=\iint yf_{Y\mid X}(y\mid x)f_X(x)dydx$.
  3. 用 $f_{Y\mid X}f_X=f_{X,Y}$ 与联合 LOTUS 得 $EY$.
- **来源**: 讲义 §3.3.2

### P10. Ch3 §3.3.2 — 用条件化求方差

- **陈述**: **结论** $\mathrm{Var}(X)=E[E[X^2\mid Y]]-\bigl(E[E[X\mid Y]]\bigr)^2$.
- **证明 (分步)**:
  1. 由 $\mathrm{Var}(X)=E[X^2]-(EX)^2$.
  2. 对 $X^2$ 用全期望: $E[X^2]=E[E[X^2\mid Y]]$.
  3. 对 $X$ 用全期望: $EX=E[E[X\mid Y]]$; 代入即得.
- **来源**: 讲义 §3.3.2

### P11. Ch3 Def 3.3.3 — 二元正态的两个边缘为正态

- **陈述**: **假设** $(X,Y)$ 二元正态; **结论** $X\sim N(\mu_X,\sigma_X^2)$, $Y\sim N(\mu_Y,\sigma_Y^2)$.
- **证明 (分步)**:
  1. 记 $u=(x-\mu_X)/\sigma_X$, $v=(y-\mu_Y)/\sigma_Y$; 配方 $u^2-2\rho uv+v^2=(u-\rho v)^2+v^2(1-\rho^2)$.
  2. 对 $x$ (即 $u$) 积分: $\int e^{-(u-\rho v)^2/(2(1-\rho^2))}du=\sqrt{2\pi(1-\rho^2)}$.
  3. 系数整理得 $f_Y(y)=\frac{1}{\sqrt{2\pi}\sigma_Y}e^{-v^2/2}$; $X$ 同理.
  4. $\rho=0$ 时指数分离, 密度分解 $\Rightarrow$ 独立.
- **来源**: 讲义 §3.3.3

### P12. Ch3 Prop 3.3.4 — 二元正态条件律

- **陈述**: **假设** $(X,Y)$ 二元正态, $|\rho|<1$; **结论** $X\mid(Y=y)\sim N\bigl(\mu_X+\rho\frac{\sigma_X}{\sigma_Y}(y-\mu_Y),\sigma_X^2(1-\rho^2)\bigr)$.
- **证明 (分步)**:
  1. 由 P11 的配方: $f_{X,Y}=f_Y(y)\cdot\frac{1}{\sqrt{2\pi(1-\rho^2)}\sigma_X}e^{-(u-\rho v)^2/(2(1-\rho^2))}$.
  2. 除以 $f_Y(y)$ 得条件密度, 其核为 $N(\rho v,1-\rho^2)$.
  3. 还原 $u=(x-\mu_X)/\sigma_X$, 得均值 $\mu_X+\rho\sigma_Xv$ 与方差 $\sigma_X^2(1-\rho^2)$.
  4. 正态均值即位置参数, 故 $E[X\mid Y]=\mu_X+\rho(\sigma_X/\sigma_Y)(Y-\mu_Y)$.
- **来源**: 讲义 §3.3.3

### P13. Ch3 §3.4 — 最佳奖品问题成功概率

- **陈述**: **结论** $P_k(B)=\frac{k}{n}\sum_{i=k+1}^{n}\frac{1}{i-1}=\frac{k}{n}\sum_{j=k}^{n-1}\frac1j$; 大 $n$ 时最优 $k\approx n/e$, $P\approx1/e$.
- **证明 (分步)**:
  1. $P(I=i)=1/n$ (随机顺序).
  2. $i\le k$ 时 $P(B\mid I=i)=0$; $i>k$ 时成功 $\iff$ 前 $i-1$ 中最大者落在前 $k$ 位, 概率 $k/(i-1)$.
  3. 全概率: 求和得 $P_k(B)=\frac kn\sum_{i=k+1}^n\frac{1}{i-1}$.
  4. 积分逼近 $\sum_{j=k}^{n-1}1/j\approx\log(n/k)$; 令 $x=k/n$, 最大化 $-x\log x$ 得 $x=1/e$.
- **来源**: 讲义 §3.4

### P14. Ch3 Ex 3.5.1 — $Y=X^2$, $X\sim N(0,1)$

- **陈述**: **结论** $F_Y(y)=2\Phi(\sqrt y)-1$ ($y\ge0$); $f_Y(y)=\frac{1}{\sqrt{2\pi y}}e^{-y/2}$.
- **证明 (分步)**:
  1. $y<0$ 时 $F_Y=0$; $y\ge0$ 时 $P(-\sqrt y\le X\le\sqrt y)=\Phi(\sqrt y)-\Phi(-\sqrt y)=2\Phi(\sqrt y)-1$.
  2. 求导: $\varphi(\sqrt y)\cdot\frac{1}{2\sqrt y}$ 两项相同, 相加得 $\frac{1}{\sqrt y}\varphi(\sqrt y)$.
  3. 化简即 $\chi^2_1$ 密度.
- **来源**: 讲义 §3.5.1

### P15. Ch3 Prop 3.5.2 — 严格单调变换的密度

- **陈述**: **假设** $Y=g(X)$, $g$ 严格单调可微, $g^{-1}$ 可微; **结论** $f_Y(y)=f_X(g^{-1}(y))|(g^{-1})'(y)|$.
- **证明 (分步)**:
  1. $g$ 增: $F_Y(y)=F_X(g^{-1}(y))$; 链式法则得 $f_Y=f_X(g^{-1})(g^{-1})'$ (导数为正).
  2. $g$ 减: $F_Y(y)=1-F_X(g^{-1}(y))+P(X=g^{-1}(y))$; 求导得 $-f_X(g^{-1})(g^{-1})'$.
  3. 取绝对值统一两种情形.
- **来源**: 讲义 §3.5.2

### P16. Ch3 §3.5.3 — 二维变换的 Jacobian 公式

- **陈述**: **假设** $(U,V)=T(X,Y)$ 一一, 逆 $(X,Y)=(a,b)(U,V)$, 偏导连续; **结论** $f_{U,V}(u,v)=f_{X,Y}(a,b)\bigl|\det\frac{\partial(a,b)}{\partial(u,v)}\bigr|$, 等价 $=f_{X,Y}/|J_T|$.
- **证明 (分步)**:
  1. 对检验函数 $\varphi$: $E[\varphi(U,V)]=\iint\varphi(T(x,y))f_{X,Y}dxdy$.
  2. 换元 $(u,v)=T(x,y)$: $dxdy=|\det\partial(a,b)/\partial(u,v)|\,dudv$.
  3. 对一切 $\varphi$ 成立 $\Rightarrow$ 密度表达式.
  4. 逆函数定理: $\det DT\cdot\det DT^{-1}=1$, 故 $|\det\partial(a,b)/\partial(u,v)|=1/|J_T|$.
- **来源**: 讲义 §3.5.3

### P17. Ch3 Ex 3.5.3 / 3.5.4 — 和差变换与独立正态

- **陈述**: **假设** $Y_1=X_1+X_2$, $Y_2=X_1-X_2$; **结论** $f_{Y_1,Y_2}=\frac12f_{X_1,X_2}\bigl(\frac{y_1+y_2}{2},\frac{y_1-y_2}{2}\bigr)$; 若 $X_i$ i.i.d. $N(0,1)$ 则 $Y_1\perp\!\!\!\perp Y_2$, 各 $N(0,2)$.
- **证明 (分步)**:
  1. 逆变换 $X_1=\frac{Y_1+Y_2}{2}$, $X_2=\frac{Y_1-Y_2}{2}$; 正向 Jacobian $\det\begin{pmatrix}1&1\\1&-1\end{pmatrix}=-2$.
  2. 因子 $1/|J_T|=1/2$.
  3. 代入 $f_{X_1,X_2}=\frac{1}{2\pi}e^{-(x_1^2+x_2^2)/2}$, 用 $x_1^2+x_2^2=\frac{y_1^2+y_2^2}{2}$.
  4. 得 $\frac{1}{4\pi}e^{-(y_1^2+y_2^2)/4}$, 分解为两个 $N(0,2)$ 密度之积.
- **来源**: 讲义 §3.5.3

### P18. Ch3 Rem 3.5.5 — 标准高斯向量的正交变换

- **陈述**: **假设** $X_1,X_2$ i.i.d. $N(0,1)$, $O$ 正交, $(Z_1,Z_2)^{\top}=rO(X_1,X_2)^{\top}$; **结论** $Z_1\perp\!\!\!\perp Z_2$, 各 $N(0,r^2)$.
- **证明 (分步)**:
  1. 变换 $\mathbf z=rO\mathbf x$ 的 Jacobian 绝对值为 $r^2|\det O|=r^2$; 逆映射为 $1/r^2$.
  2. 正交保持范数: $\lVert\mathbf x\rVert^2=\lVert O^{\top}\mathbf z\rVert^2/r^2=\lVert\mathbf z\rVert^2/r^2$.
  3. 联合密度 $=\frac{1}{2\pi r^2}e^{-\lVert\mathbf z\rVert^2/(2r^2)}$, 即两个 $N(0,r^2)$ 密度之积.
- **来源**: 讲义 §3.5.3

### P19. Ch3 Ex 3.5.6 — 均匀正方形映成菱形

- **陈述**: **结论** $X_1,X_2$ i.i.d. $\mathrm{Unif}[0,1]$, $Y_1=X_1+X_2$, $Y_2=X_1-X_2$ $\Rightarrow$ $f_{Y_1,Y_2}=\frac12$ 当 $0\le y_1+y_2\le2$, $0\le y_1-y_2\le2$.
- **证明 (分步)**:
  1. 由 P17, 因子 $1/2$; 原密度为 1 在单位正方形上.
  2. 原像条件 $0\le x_1,x_2\le1$ 翻译为 $0\le y_1+y_2\le2$ 且 $0\le y_1-y_2\le2$.
  3. 该区域为顶点 $(0,0),(1,1),(2,0),(1,-1)$ 的菱形, 面积 2; 密度 $1/2$ 使总积分 $=1$ ✓.
- **来源**: 讲义 §3.5.3

### P20. 全方差公式 (自拟) (law of total variance)

- **陈述**: **假设** $EY^2<\infty$; **结论** $\mathrm{Var}(Y)=E[\mathrm{Var}(Y\mid X)]+\mathrm{Var}(E[Y\mid X])$.
- **证明 (分步)**:
  1. 展开右端第一项: $E[E[Y^2\mid X]-(E[Y\mid X])^2]=E[Y^2]-E[(E[Y\mid X])^2]$.
  2. 第二项: $\mathrm{Var}(E[Y\mid X])=E[(E[Y\mid X])^2]-(E[E[Y\mid X]])^2$.
  3. 相加, 中间项相消, 得 $E[Y^2]-(EY)^2=\mathrm{Var}(Y)$.
- **来源**: 讲义 §3.2.4

### P21. 随机和的方差 (自拟) (variance of a random sum)

- **陈述**: **假设** $S_N=\sum_{i=1}^NX_i$, $N\perp\!\!\!\perp\{X_i\}$, $EN,\mathrm{Var}(N),EX_1^2$ 有限; **结论** $\mathrm{Var}(S_N)=EN\,\mathrm{Var}(X_1)+\mathrm{Var}(N)(EX_1)^2$.
- **证明 (分步)**:
  1. $E[S_N^2\mid N=n]=n\mathrm{Var}(X_1)+n^2(EX_1)^2$, 故 $\mathrm{Var}(S_N\mid N)=N\mathrm{Var}(X_1)$.
  2. $E[S_N\mid N]=N\,EX_1$.
  3. 用 P20: $\mathrm{Var}(S_N)=E[N\mathrm{Var}(X_1)]+\mathrm{Var}(N\,EX_1)$, 即得.
- **来源**: 讲义 §3.2.4

## 练习题

### 1. 泊松条件二项 (例 3.1.3)

- **题目**: $X\sim\mathrm{Poisson}(\lambda_1)$, $Y\sim\mathrm{Poisson}(\lambda_2)$ 独立. 求 $X\mid(X+Y=n)$.
- **思路**: 和仍 Poisson; 比概率得 $\mathrm{Bin}(n,\lambda_1/(\lambda_1+\lambda_2))$.
- **来源**: Lec Ch03 §3.1

### 2. $E[X\mid X+Y]$

- **题目**: 同上, 求 $E[X\mid X+Y]$.
- **思路**: 条件二项均值 $np(X+Y)$, $p=\lambda_1/(\lambda_1+\lambda_2)$.
- **来源**: Lec Ch03 例题要点

### 3. 矿工期望时间

- **题目**: 三隧道, 选错重启 (讲义数值). 求期望逃出时间 $ET$.
- **思路**: 全期望方程 $ET=\frac13(\cdots)+\frac13(\text{延迟}_1+ET)+\cdots$, 解得 $ET=15$.
- **来源**: Lec Ch03 §3.2

### 4. 随机和期望

- **题目**: $N$ 与 i.i.d. $X_i$ 独立, 有限一阶矩. 求 $E[\sum_{i=1}^N X_i]$.
- **思路**: 全期望, 条件于 $N=n$ 得 $n EX_1$.
- **来源**: Lec Ch03 §3.2

### 5. 秘书 / 最佳奖品

- **题目**: $n$ 奖品随机序; 拒前 $k$ 个后取第一个优于前 $k$. 求 $P_k(B)$ 与大 $n$ 最优策略.
- **思路**: 条件于最佳位置 $I$; $P_k(B)=\frac{k}{n}\sum_{j=k}^{n-1}1/j$; $k\approx n/e$, $P\approx 1/e$.
- **来源**: Lec Ch03 §3.4

### 6. $Y=X^2$, $X\sim N(0,1)$

- **题目**: 求 $Y$ 的分布 ($\chi^2_1$).
- **思路**: $F_Y(y)=P(-\sqrt y\le X\le\sqrt y)$; 求导.
- **来源**: Lec Ch03 §3.5

### 7. 骰子奇偶与预测

- **题目**: (讲义设定) 用 $X$ 信息得 $E[Y|X]=3+X$ 型结论.
- **思路**: 离散条件期望 / 均方最优预测.
- **来源**: Lec Ch03 例题要点

### 8. 和差变换 Jacobian

- **题目**: 二元和差变换求联合密度 (讲义 $|J|=2$ 情形).
- **思路**: 反解 + Jacobian 绝对值倒数.
- **来源**: Lec Ch03 例题要点

### 9. HW3 Q3 三角形联合密度

- **题目**: $f=1/x$ on $0\le y\le x\le 1$; 求 $f_X$, $f_{Y|X}$, $P(X^2+Y^2\le 1\mid X=x)$, $P(X^2+Y^2\le 1)$.
- **思路**: 边缘 $f_X=1$; 条件均匀; 分段 $x\le 1/\sqrt2$; 全概率 + $x=\sin\theta$.
- **来源**: `assignment/Homework03`

### 10. HW3 Q4–Q5 Poisson / 条件期望恒等式

- **题目**: $E(Ng(N))=\lambda Eg(N+1)$; 复合和推广; $E(\psi(X)g(X))=E(Yg(X))$ for $\psi=E(Y|X)$.
- **思路**: 级数重指标; 条件于 $N$ + 对称性; 提出 $g(X)$ 后用全期望.
- **来源**: `assignment/Homework03`

### 11. Tut7 Q1–Q2 条件期望与协方差

- **题目**: $\mathrm{Cov}(X,Y)=\mathrm{Cov}(X,E[Y|X])$; 线性条件均值斜率; 条件期望线性; 独立 $\Rightarrow E(Y|X)=EY$.
- **思路**: 全期望 + $E[XY|X]=XE[Y|X]$; 定义逐点验证.
- **来源**: `tut/Tut07`

### 12. Tut7 Q4 最近三掷两正

- **题目**: 抛至最近三次中至少两正 (前两次 $HH$ 则 $N=2$); 求 $E[N]$.
- **思路**: 后缀马尔可夫状态列方程; $E[N]=(1+2p-p^2)/(p^2(2-p))$.
- **来源**: `tut/Tut07`

### 13. HW4 Q1 — $U=XY$, $V=X/Y$

- **题目**: $X,Y$ i.i.d. $\mathrm{Unif}(0,1)$; 求 $f_{U,V}$ 及支撑.
- **思路**: 逆变换 $x=\sqrt{uv}$, $y=\sqrt{u/v}$; $|J|=2v$; 密度 $1/(2v)$, 支撑 $0<u<\min(v,1/v)$.
- **来源**: `assignment/Homework04.pdf`; 详解 `assignment/Homework04 解答.md`
