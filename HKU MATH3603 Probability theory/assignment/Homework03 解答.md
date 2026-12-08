# Homework 3 — 解答

- **来源**: `assignment/Homework03.pdf`
- **课程**: MATH3603 Probability Theory
- **Due**: 2026-11-03
- **说明**: 完整解答稿; 中文=说明, English=Answer (可交). 交稿前自行核对.
- **约定**: $\mathrm{Geom}(p)$ 取 $P(X=k)=p(1-p)^{k-1}$, $k=1,2,\ldots$ (本课 / 讲义标准; 非 Ross 部分版本的从 $0$ 起).

---

## 1. PMF of $X+Y$ for independent geometrics

**说明**: $X\sim\mathrm{Geom}(\alpha)$, $Y\sim\mathrm{Geom}(\beta)$ 独立, 支撑从 $1$ 起. 对 $n\ge 2$ 做卷积. $\alpha=\beta$ 时识别为 $\mathrm{NegBin}(2,\alpha)$; $\alpha\neq\beta$ 时用几何级数闭式. (往年 outline 笔误写 "dependent", 应为 independent.)

**Answer**:
> We use the course convention
> $$
> P(X=k)=\alpha(1-\alpha)^{k-1},\qquad k=1,2,\ldots,
> $$
> and likewise for $Y$ with parameter $\beta$. Then $X+Y$ takes values in $\{2,3,\ldots\}$. For each integer $n\ge 2$,
> $$
> \begin{aligned}
> P(X+Y=n)
> &=\sum_{k=1}^{n-1}P(X=k)P(Y=n-k)\\
> &=\alpha\beta\sum_{k=1}^{n-1}(1-\alpha)^{k-1}(1-\beta)^{n-k-1}.
> \end{aligned}
> $$
>
> **Case $\alpha=\beta$.** The sum has $n-1$ identical terms $(1-\alpha)^{n-2}$, so
> $$
> P(X+Y=n)=(n-1)\alpha^2(1-\alpha)^{n-2},\qquad n=2,3,\ldots.
> $$
> This is the $\mathrm{NegBin}(2,\alpha)$ PMF (waiting time for the second success).
>
> **Case $\alpha\neq\beta$.** Let $a=1-\alpha$, $b=1-\beta$. Then
> $$
> \sum_{k=1}^{n-1}a^{k-1}b^{n-k-1}
> =b^{n-2}\sum_{j=0}^{n-2}\Bigl(\frac{a}{b}\Bigr)^{j}
> =\frac{a^{n-1}-b^{n-1}}{a-b},
> $$
> hence
> $$
> P(X+Y=n)
> =\alpha\beta\cdot\frac{(1-\alpha)^{n-1}-(1-\beta)^{n-1}}{(1-\alpha)-(1-\beta)}
> =\frac{\alpha\beta\bigl((1-\alpha)^{n-1}-(1-\beta)^{n-1}\bigr)}{\beta-\alpha}.
> $$
> (Equivalently one may write the denominator as $\alpha-\beta$ with a sign flip of the numerator.)

---

## 2. PDF of $X+Y$ for the given joint density

**说明**: 在区域 $\{x\ge 0,\,y\ge 0,\,x+y\le z\}$ 上积分得 CDF, 再求导. 目标密度为 $\frac{z^2}{2}e^{-z}$ ($z\ge 0$), 即 $\mathrm{Gamma}(3,1)$ (Erlang, 形状 $3$, 率 $1$).

**Answer**:
> Let $Z=X+Y$. For $z<0$, $F_Z(z)=0$. For $z\ge 0$,
> $$
> \begin{aligned}
> F_Z(z)
> &=P(X+Y\le z)
> =\frac12\int_0^z\int_0^{z-x}(x+y)e^{-(x+y)}\,dy\,dx.
> \end{aligned}
> $$
> Split $(x+y)e^{-(x+y)}=xe^{-x}e^{-y}+e^{-x}ye^{-y}$ and integrate in $y$:
> $$
> \int_0^{z-x}e^{-y}\,dy=1-e^{-(z-x)},
> \qquad
> \int_0^{z-x}ye^{-y}\,dy=1-e^{-(z-x)}-(z-x)e^{-(z-x)}.
> $$
> After collecting terms and integrating in $x$, one obtains
> $$
> F_Z(z)=1-e^{-z}-ze^{-z}-\frac{z^2}{2}e^{-z}.
> $$
> Differentiating yields, for $z\ge 0$,
> $$
> f_Z(z)=F_Z'(z)=\frac{z^2}{2}e^{-z},
> $$
> and $f_Z(z)=0$ for $z<0$. (This is the $\mathrm{Gamma}(3,1)$ density.)

---

## 3. Joint density $f=1/x$ on $0\le y\le x\le 1$

### (i) Marginal $f_X$

**说明**: 对 $x\in(0,1]$ 在 $y\in[0,x]$ 上积分 $1/x$, 得边缘密度恒为 $1$ (即 $X\sim\mathrm{Unif}(0,1)$).

**Answer**:
> For $x\notin(0,1]$, $f_X(x)=0$. For $x\in(0,1]$,
> $$
> f_X(x)=\int_0^x\frac1x\,dy=1.
> $$
> Thus $X\sim\mathrm{Uniform}(0,1)$.

### (ii) Conditional density $f_{Y|X}$

**说明**: 比值 $f_{X,Y}/f_X$; 条件于 $X=x$ 时 $Y\sim\mathrm{Unif}(0,x)$.

**Answer**:
> For $0<x\le 1$ and $0\le y\le x$,
> $$
> f_{Y|X}(y|x)=\frac{f_{X,Y}(x,y)}{f_X(x)}=\frac{1/x}{1}=\frac1x,
> $$
> and $f_{Y|X}(y|x)=0$ otherwise. Equivalently, $Y\mid X=x\sim\mathrm{Uniform}(0,x)$.

### (iii) $P(X^2+Y^2\le 1\mid X=x)$

**说明**: 在线段 $y\in[0,x]$ 上判圆盘. 若 $x\le 1/\sqrt2$, 则 $x^2+y^2\le 2x^2\le 1$, 概率为 $1$. 若 $1/\sqrt2<x\le 1$, 需 $y\le\sqrt{1-x^2}$, 条件均匀给出长度比 $\sqrt{1-x^2}/x$.

**Answer**:
> Fix $x\in(0,1]$. Since $0\le Y\le x$ almost surely given $X=x$:
>
> - If $0<x\le 1/\sqrt2$, then $X^2+Y^2\le 2x^2\le 1$, so
>   $$
>   P(X^2+Y^2\le 1\mid X=x)=1.
>   $$
> - If $1/\sqrt2<x\le 1$, then $X^2+Y^2\le 1$ iff $Y\le\sqrt{1-x^2}$. Hence
>   $$
>   P(X^2+Y^2\le 1\mid X=x)
>   =\int_0^{\sqrt{1-x^2}}\frac1x\,dy
>   =\frac{\sqrt{1-x^2}}{x}.
>   $$

### (iv) $P(X^2+Y^2\le 1)$

**说明**: 用全概率对 $f_X=1$ 积分 (iii). 第二段令 $x=\sin\theta$, 化成 $\csc$ / $\sin$ 积分, 得 $\ln(1+\sqrt2)$.

**Answer**:
> By the law of total probability and $f_X\equiv 1$ on $(0,1]$,
> $$
> \begin{aligned}
> P(X^2+Y^2\le 1)
> &=\int_0^1 P(X^2+Y^2\le 1\mid X=x)\,dx\\
> &=\int_0^{1/\sqrt2}1\,dx+\int_{1/\sqrt2}^1\frac{\sqrt{1-x^2}}{x}\,dx
> =\frac1{\sqrt2}+\int_{1/\sqrt2}^1\frac{\sqrt{1-x^2}}{x}\,dx.
> \end{aligned}
> $$
> Substitute $x=\sin\theta$ ($\theta:\pi/4\to\pi/2$):
> $$
> \int_{\pi/4}^{\pi/2}\frac{\cos^2\theta}{\sin\theta}\,d\theta
> =\int_{\pi/4}^{\pi/2}\bigl(\csc\theta-\sin\theta\bigr)\,d\theta
> =\Bigl[\ln|\csc\theta-\cot\theta|+\cos\theta\Bigr]_{\pi/4}^{\pi/2}.
> $$
> Evaluating gives
> $$
> \ln(\sqrt2+1)-\frac1{\sqrt2}.
> $$
> Adding the first piece $\frac1{\sqrt2}$ cancels the $-\frac1{\sqrt2}$ term, so
> $$
> P(X^2+Y^2\le 1)=\ln(1+\sqrt2).
> $$

---

## 4. Poisson identity and compound sum

### Part 1: $E(Ng(N))=\lambda E[g(N+1)]$

**说明**: 把 $k/k!$ 写成 $1/(k-1)!$, 提出 $\lambda$, 再换元 $k'=k-1$. 这是 Poisson 的 "size-bias / 向前一步" 恒等式.

**Answer**:
> Let $N\sim\mathrm{Poisson}(\lambda)$. Assuming the expectations exist,
> $$
> \begin{aligned}
> E\bigl(Ng(N)\bigr)
> &=\sum_{k=0}^\infty k\,g(k)\,\frac{\lambda^k e^{-\lambda}}{k!}
> =\sum_{k=1}^\infty g(k)\,\frac{\lambda^k e^{-\lambda}}{(k-1)!}\\
> &=\lambda\sum_{k=1}^\infty g(k)\,\frac{\lambda^{k-1}e^{-\lambda}}{(k-1)!}
> =\lambda\sum_{k'=0}^\infty g(k'+1)\,\frac{\lambda^{k'}e^{-\lambda}}{k'!}\\
> &=\lambda\,E\bigl[g(N+1)\bigr].
> \end{aligned}
> $$

### Part 2: compound sum identity

**说明**: 先对 $N$ 取条件期望; 由 $X_r$ i.i.d. 把 $\sum_r X_r g(S)$ 写成 $N$ 倍同分布项; 再对 $N$ 用 Part 1, 相当于在和中多加一个独立同分布的 $X_0$.

**Answer**:
> Write $S=\sum_{r=1}^N X_r$ (with $S=0$ if $N=0$). Conditioning on $N$ and using i.i.d. symmetry,
> $$
> \begin{aligned}
> E\bigl(Sg(S)\bigr)
> &=E\Bigl[E\bigl(Sg(S)\mid N\bigr)\Bigr]
> =E\Biggl[E\Biggl(\sum_{r=1}^N X_r\,g\Biggl(\sum_{j=1}^N X_j\Biggr)\Bigm|N\Biggr)\Biggr]\\
> &=E\Biggl[N\,E\Biggl(X_1\,g\Biggl(\sum_{j=1}^N X_j\Biggr)\Bigm|N\Biggr)\Biggr].
> \end{aligned}
> $$
> Apply Part 1 to the outer Poisson average (with the measurable function of $N$ given by the inner conditional expectation): this replaces the factor $N$ by a size-biased step equivalent to adjoining one extra independent summand $X_0\sim X_1$, independent of $(N,X_1,X_2,\ldots)$, and yields
> $$
> E\bigl(Sg(S)\bigr)
> =\lambda\,E\bigl(X_0\,g(S+X_0)\bigr),
> $$
> where $X_0$ is independent of $S$ and of the same distribution as the $X_r$.

> More explicitly: given $N=n$,
> $$
> E\Bigl(X_1 g(X_1+\cdots+X_n)\Bigr)
> =E\Bigl(X_0 g(X_0+X_1'+\cdots+X_n')\Bigr)
> $$
> with fresh i.i.d. copies; after applying $E[N\,h(N)]=\lambda E[h(N+1)]$ one gets $\lambda E[X_0 g(S+X_0)]$.

---

## 5. Characterisation of $\psi(X)=E(Y|X)$

**说明**: 核心是 $g(X)$ 关于 $X$ 可测, 可从条件期望中提出: $E[Y g(X)|X]=g(X)E[Y|X]$. 再取全期望. 下面同时给出离散与连续的展开写法 (交其一即可).

**Answer**:
> Let $\psi(X)=E(Y|X)$. We claim $E[\psi(X)g(X)]=E[Y g(X)]$ whenever both sides exist.
>
> **Using the tower property.** Since $g(X)$ is a (Borel) function of $X$,
> $$
> E[Y g(X)\mid X]=g(X)\,E[Y\mid X]=g(X)\psi(X).
> $$
> Taking expectations and applying $E[E[\,\cdot\mid X]]=E[\,\cdot\,]$ gives
> $$
> E[Y g(X)]=E[\psi(X)g(X)].
> $$
>
> **Discrete case (expanded).** Assume $X,Y$ discrete. Then
> $$
> \begin{aligned}
> E[\psi(X)g(X)]
> &=\sum_x\Bigl(\sum_y y\,P(Y=y\mid X=x)\Bigr)g(x)P(X=x)\\
> &=\sum_x\sum_y y\,g(x)\,P(X=x,Y=y)
> =E[Y g(X)].
> \end{aligned}
> $$
>
> **Continuous case (expanded).** Assume a joint density $f_{X,Y}$. Then
> $$
> \begin{aligned}
> E[\psi(X)g(X)]
> &=\int\Bigl(\int y\,\frac{f_{X,Y}(x,y)}{f_X(x)}\,dy\Bigr)g(x)f_X(x)\,dx\\
> &=\iint y\,g(x)\,f_{X,Y}(x,y)\,dy\,dx
> =E[Y g(X)].
> \end{aligned}
> $$
