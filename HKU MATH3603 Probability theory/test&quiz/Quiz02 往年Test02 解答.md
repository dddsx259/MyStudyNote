# 往年 Test2 / Quiz2 扫描卷 — Quiz2 scope 内解答

- **本学期对照**: Quiz 2 scope = **Ch2 §2.6–Ch3**; Markov (Ch4) 题只列题意, **不写详解**
- **来源 A**: `docs/archives/previous/test&quiz/Test02.heic` (无官方 sol; 下为自写)
- **来源 B**: `docs/archives/previous/test&quiz/Test02 with solution.pdf` (Q2 对齐官方)
- 题型对标见 [`Quiz02 备考 往年Test02.md`](Quiz02%20备考%20往年Test02.md)

---

## A. `Test02.heic` — Q1 条件期望性质 [scope: Ch3 §3.2]

设 $X,Y,Z$ 离散, 相关期望存在. 记 $\psi(x)=E[Y\mid X=x]$, 则 $E[Y\mid X]=\psi(X)$.

### (a) 线性性

对固定 $x$ (假定 $P(X=x)>0$),
$$
\begin{aligned}
E[aY+bZ\mid X=x]
&=\sum_{y,z}(ay+bz)\,P(Y=y,Z=z\mid X=x)\\
&=a\sum_{y,z}y\,P(Y=y,Z=z\mid X=x)+b\sum_{y,z}z\,P(Y=y,Z=z\mid X=x)\\
&=a\,E[Y\mid X=x]+b\,E[Z\mid X=x].
\end{aligned}
$$
把 $x$ 换成 $X$, 得
$$E[aY+bZ\mid X]=aE[Y\mid X]+bE[Z\mid X].$$

### (b) 独立 ⇒ $E[Y\mid X]=EY$

若 $X\perp Y$, 则 $P(Y=y\mid X=x)=P(Y=y)$. 故
$$E[Y\mid X=x]=\sum_y y\,P(Y=y)=EY,$$
对一切 $x$ 成立, 即 $E[Y\mid X]=EY$ (常值随机变量).

### (c) $E[X\mid X]=X$

$$E[X\mid X=x]=\sum_{x'}x'\,P(X=x'\mid X=x)=x,$$
故 $E[X\mid X]=X$.

### (d) 全期望定律 $EY=E[E[Y\mid X]]$

$$
\begin{aligned}
E\bigl[E[Y\mid X]\bigr]
&=\sum_x E[Y\mid X=x]\,P(X=x)\\
&=\sum_x\sum_y y\,P(Y=y\mid X=x)\,P(X=x)\\
&=\sum_y y\sum_x P(X=x,Y=y)=\sum_y y\,P(Y=y)=EY.
\end{aligned}
$$

**易错**: (b) 需要**独立**; 仅不相关不够. (d) 是把条件均值再按 $p_X$ 平均, 不是「$E[Y\mid X]$ 的某个取值」.

---

## A. `Test02.heic` — Q2 Markov [scope: Ch4; Quiz2 不考]

**(跳过详解.)** 题意: 由一步 Markov 性质推出

(a) 对过去集合 $A_{n-1},\ldots,A_0$,
$$P(X_{n+1}=x\mid X_n=x_n,\,X_{n-1}\in A_{n-1},\ldots,X_0\in A_0)=P(X_{n+1}=x\mid X_n=x_n);$$

(b)
$$P(X_{n+1}=x\mid X_{n-1}=x_{n-1},\ldots,X_0=x_0)=P(X_{n+1}=x\mid X_{n-1}=x_{n-1}).$$

Final / 日后 Ch4 再做; 工具是全概率把中间状态求和 + 定义中的一步条件.

---

## A. `Test02.heic` — Q3 二元正态 [scope: Ch3 §3.3.3]

给定
$$
f_{X,Y}(x,y)=\frac{1}{2\pi\sqrt{1-\rho^{2}}}
\exp\Bigl\{-\frac{x^{2}-2\rho xy+y^{2}}{2(1-\rho^{2})}\Bigr\},
\quad |\rho|<1.
$$
(即均值 $0$, 方差 $1$ 的标准二元正态.)

### (a) $f_{Y\mid X}(y\mid x)$

配方:
$$x^{2}-2\rho xy+y^{2}=(y-\rho x)^{2}+x^{2}(1-\rho^{2}).$$
故
$$
f_{X,Y}(x,y)
=\underbrace{\frac{1}{\sqrt{2\pi}}e^{-x^{2}/2}}_{f_X(x)}
\cdot
\frac{1}{\sqrt{2\pi(1-\rho^{2})}}
\exp\Bigl(-\frac{(y-\rho x)^{2}}{2(1-\rho^{2})}\Bigr).
$$
因此
$$
f_{Y\mid X}(y\mid x)
=\frac{f_{X,Y}(x,y)}{f_X(x)}
=\frac{1}{\sqrt{2\pi(1-\rho^{2})}}
\exp\Bigl(-\frac{(y-\rho x)^{2}}{2(1-\rho^{2})}\Bigr),
$$
即
$$Y\mid(X=x)\sim N\bigl(\rho x,\,1-\rho^{2}\bigr).$$

### (b) $X$ 与 $Z=(Y-\rho X)/\sqrt{1-\rho^{2}}$ 独立且皆 $N(0,1)$

由 (a), 给定 $X=x$ 时 $Y\sim N(\rho x,1-\rho^{2})$, 故
$$Z\Bigm|X=x=\frac{Y-\rho x}{\sqrt{1-\rho^{2}}}\sim N(0,1).$$
条件分布不依赖 $x$, 因此 $Z\perp X$, 且 $Z\sim N(0,1)$.  
又由边缘 $X\sim N(0,1)$ (对 $y$ 积分同上配方), 得证.

**另证 (联合密度 / Jacobian)**: $(X,Y)\mapsto(X,Z)$, $y=\rho x+z\sqrt{1-\rho^{2}}$, $|\partial(x,y)/\partial(x,z)|=\sqrt{1-\rho^{2}}$. 代入联合密度后指数变为 $-(x^{2}+z^{2})/2$, 密度分解为两个标准正态密度之积.

---

## B. `Test02 with solution.pdf` — Q1 Markov 加权图 [scope: Ch4; Quiz2 不考]

**(跳过详解; 仅录官方数值方便以后查.)**

- (a) 行规范化得转移阵 (行和 1):
$$
P=\begin{pmatrix}
0 & 1/2 & 1/6 & 1/3\\
1/3 & 0 & 1/3 & 1/3\\
1/10 & 3/10 & 0 & 3/5\\
2/11 & 3/11 & 6/11 & 0
\end{pmatrix}.
$$
- (b) 一组解 $(x_1,x_2,x_3,x_4)=(1/6,\,1/4,\,5/18,\,11/36)$ (与度/权重和成比例).
- (c) 先达 2 再达 4: 改 4 为吸收, $f_{12}=s_{12}/s_{22}\approx 0.559$.
- (d) $E[N]=1.8$ ($N$ 到首次进入 $\{3,4\}$ 的步数).
- (e) $\alpha_{ij}=\min(x_i/x_j,\,1)$ (Metropolis 型).

---

## B. `Test02 with solution.pdf` — Q2 随机和 [scope: Ch3 §3.2.4]

设定: $N\sim\mathrm{Poisson}(4)$; $\{Y_i\}$ i.i.d. 几何, **均值 2**, 与 $N$ 独立; $S=\sum_{i=1}^{N}Y_i$ ($N=0\Rightarrow S=0$).

**几何约定**: 从 1 起, $P(Y=k)=(1-p)^{k-1}p$, $k=1,2,\ldots$.  
$E[Y]=1/p=2\Rightarrow p=1/2$, 故 $P(Y=k)=(1/2)^k$, $\mathrm{Var}(Y)=(1-p)/p^{2}=2$.

### (a) $E[S]$

Prop 3.2.8:
$$E[S]=E[N]\,E[Y_1]=4\cdot 2=8.$$

### (b) $\mathrm{Var}(S)$

随机和方差公式 (全方差):
$$
\mathrm{Var}(S)=E[N]\,\mathrm{Var}(Y_1)+\mathrm{Var}(N)\,(E[Y_1])^{2}
=4\cdot 2+4\cdot 2^{2}=8+16=24.
$$
(官方: $\mathrm{Var}(Y_1)=2$, $\mathrm{Var}(N)=4$, 同结果.)

### (c) $P(S=0)$

$S=0\Leftrightarrow N=0$ (因 $Y_i\ge 1$):
$$P(S=0)=P(N=0)=e^{-4}.$$

### (d) $P(S=1)$

只能 $N=1$ 且 $Y_1=1$:
$$P(S=1)=P(N=1)P(Y_1=1)=e^{-4}\cdot 4\cdot\frac12=2e^{-4}.$$

### (e)(f) $P(S=2)$, $P(S=4)$ (复合 Poisson 递推)

记 $\alpha_k=P(Y_1=k)=(1/2)^k$. 对复合 Poisson $S=\sum_{i=1}^{N}Y_i$, $N\sim\mathrm{Poisson}(\lambda)$, $\lambda=4$, 有递推 (讲义/旧 Lecture Prop; 与 HW3 Q4 同族):
$$
P(S=0)=e^{-\lambda},\qquad
n\,P(S=n)=\lambda\sum_{k=1}^{n}k\,\alpha_k\,P(S=n-k)\quad(n\ge 1).
$$
等价写法 (官方 $\alpha$ 形式):
$$P(S=n)=\frac{\lambda}{n}\sum_{k=1}^{n}k\,\alpha_k\,P(S=n-k).$$

**$n=2$**: $\alpha_1=1/2$, $\alpha_2=1/4$,
$$
P(S=2)=\frac{4}{2}\Bigl(\alpha_1 P(S=1)+2\alpha_2 P(S=0)\Bigr)
=P(S=1)+P(S=0)=3e^{-4}.
$$
(官方数值 $\approx 0.0549$.)

**中间 $n=3$** (为算 $n=4$):
$$
P(S=3)=\frac{4}{3}\bigl(\alpha_1 P(S=2)+2\alpha_2 P(S=1)+3\alpha_3 P(S=0)\bigr)
=\frac{23}{6}e^{-4}.
$$

**$n=4$**:
$$
P(S=4)=\alpha_1 P(S=3)+2\alpha_2 P(S=2)+3\alpha_3 P(S=1)+4\alpha_4 P(S=0)
=\frac{53}{12}e^{-4}.
$$
(官方 $\approx 0.08089$.)

**易错**:

- 几何「均值 2」必须先定从 0 起还是从 1 起; 本题官方用 $P(Y=1)=1/2$, 是从 1 起.
- $P(S=0)=P(N=0)$ 依赖 $Y_i\ge 1$; 若几何从 0 起则 $S=0$ 还可来自 $N>0$ 且全为 0.
- 方差公式两项都要: $E[N]\mathrm{Var}(Y)+\mathrm{Var}(N)(EY)^{2}$, 不能只写 Poisson 方差或只写 $N$ 固定时的方差.

---

## C. 附录: `Test01 with solution` 中 Quiz2 高价值题速解 [scope: Ch2 §2.8 / Ch3]

完整官方在 PDF; 这里只记骨架, 方便今晚对照.

### Q2 CLT [Ch2 §2.8]

$X_i\stackrel{\mathrm{iid}}{\sim}\mathrm{Unif}(0,1)$, $\mu=1/2$, $\sigma^{2}=1/12$.  
$$P\Bigl(\sum_{i=1}^{10}X_i>7\Bigr)\approx 1-\Phi\Bigl(\frac{7-5}{\sqrt{10/12}}\Bigr)\approx 1-\Phi(2.19).$$

### Q4 条件均匀 [Ch3]

$Y\sim\mathrm{Unif}(0,1)$, $X\mid Y=y\sim\mathrm{Unif}(0,y)$.  
$E[X\mid Y]=Y/2\Rightarrow EX=E[Y/2]=1/4$.  
$\mathrm{Var}(X)=E[\mathrm{Var}(X\mid Y)]+\mathrm{Var}(E[X\mid Y])=E[Y^{2}/12]+\mathrm{Var}(Y/2)=7/144$ (与官方一致).

### Q5 条件矩迭代 [Ch3]

$E[X_n\mid X_{n-1}]=0$, $\mathrm{Var}(X_n\mid X_{n-1})=\beta X_{n-1}^{2}$.  
则 $EX_n=0$, $E[X_n^{2}]=\beta E[X_{n-1}^{2}]=\cdots=\beta^{n}x_0^{2}$, 故 $\mathrm{Var}(X_n)=\beta^{n}x_0^{2}$.

### Q6 泊松混合 [Ch2 泊松 + Ch3 二阶矩]

雨 0.6 → $\mathrm{Poisson}(9)$; 晴 0.4 → $\mathrm{Poisson}(3)$.  
$EX=6.6$, $P(X=0)=0.6e^{-9}+0.4e^{-3}$,  
$E[X^{2}]=0.6\cdot 90+0.4\cdot 12=58.8$, $\mathrm{Var}(X)=15.24$.
