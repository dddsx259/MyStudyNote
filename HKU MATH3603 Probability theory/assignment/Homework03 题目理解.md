# Homework 3 题目理解: 和的分布 / 条件密度 / Poisson 恒等式 / 条件期望

- **来源**: `assignment/Homework03.pdf`
- **课程**: MATH3603 Probability Theory
- **Due**: 2026-11-03
- **参考**: Lecture notes Ch.2 (卷积 / 联合密度) + Ch.3 (条件分布 / 条件期望 / 随机和)
- **约定**: 几何分布取本课标准支撑 $k=1,2,\ldots$, $P(X=k)=\alpha(1-\alpha)^{k-1}$ (首次成功所需试验次数; 非从 0 起的失败次数版)

---

## 总目标

1. 独立 $\mathrm{Geom}(\alpha)$, $\mathrm{Geom}(\beta)$: 求 $X+Y$ 的 PMF (同参时为 $\mathrm{NegBin}(2,\alpha)$).
2. 给定联合密度 $f(x,y)=\frac12(x+y)e^{-(x+y)}$ ($x,y\ge 0$): 求 $X+Y$ 的 PDF.
3. 联合密度 $1/x$ 于三角形 $0\le y\le x\le 1$: 边缘, 条件密度, 圆盘条件概率与全概率.
4. Poisson 恒等式 $E(Ng(N))=\lambda E g(N+1)$; 推广到复合和 $S=\sum_{r=1}^N X_r$.
5. $\psi(X)=E(Y|X)$ 满足 $E(\psi(X)g(X))=E(Y g(X))$.

---

## 第 1 题 — 独立几何之和

**设定**: $X\sim\mathrm{Geom}(\alpha)$, $Y\sim\mathrm{Geom}(\beta)$ 独立.

**理解**:
- 支撑: $X,Y\ge 1$ $\Rightarrow$ $X+Y\ge 2$.
- 卷积: 对整数 $n\ge 2$,
  $$
  P(X+Y=n)=\sum_{k=1}^{n-1}P(X=k)P(Y=n-k).
  $$
- $\alpha=\beta$: 和为负二项 $\mathrm{NegBin}(2,\alpha)$, PMF $(n-1)\alpha^2(1-\alpha)^{n-2}$.
- $\alpha\neq\beta$: 几何级数求和, 得含 $(1-\alpha)^{n-1}-(1-\beta)^{n-1}$ 的闭式.

---

## 第 2 题 — 连续和的密度

**设定**:
$$
f(x,y)=\frac12(x+y)e^{-(x+y)},\qquad x,y\ge 0
$$
(否则 $0$).

**理解**: 令 $Z=X+Y$. 可先求 CDF $F_Z(z)=P(X+Y\le z)$ 在三角形 $\{x\ge 0,\,y\ge 0,\,x+y\le z\}$ 上积分再求导; 或作变换 $(Z,X)$ / 卷积型积分. 答案应落在 $z\ge 0$ 的 Gamma / Erlang 型密度.

---

## 第 3 题 — 三角形上的联合密度

**支撑**: $0\le y\le x\le 1$, $f_{X,Y}(x,y)=1/x$.

### (i) $f_X(x)$

对固定 $x\in(0,1]$, $y$ 从 $0$ 到 $x$ 积分.

### (ii) $f_{Y|X}(y|x)$

$f_{X,Y}/f_X$; 注意条件于 $X=x$ 时 $Y$ 在 $[0,x]$ 上均匀 (密度 $1/x$).

### (iii) $P(X^2+Y^2\le 1\mid X=x)$

几何: 在竖直线段 $y\in[0,x]$ 上, 落在圆盘 $x^2+y^2\le 1$ 的比例. 分 $x\le 1/\sqrt2$ (整段都在圆内) 与 $x>1/\sqrt2$ (截断于 $y=\sqrt{1-x^2}$).

### (iv) $P(X^2+Y^2\le 1)$

全概率: $\int P(\cdots\mid X=x)f_X(x)\,dx$; (iii) 分段积分, 可用 $x=\sin\theta$ 化简.

---

## 第 4 题 — Poisson 与复合和恒等式

### 第一部分

$N\sim\mathrm{Poisson}(\lambda)$. 证 $E(Ng(N))=\lambda E[g(N+1)]$ (期望存在时).

**理解**: 写级数 $\sum k g(k)\lambda^k e^{-\lambda}/k!$, 提出 $\lambda$, 重指标 $k'=k-1$.

### 第二部分 (更一般)

$S=\sum_{r=1}^N X_r$, $\{X_r:r\ge 0\}$ i.i.d. 非负整值, 且与 $N$ 独立. 证
$$
E(Sg(S))=\lambda E\bigl(X_0\,g(S+X_0)\bigr),
$$
其中 $X_0$ 与 $S$ 独立 (题面注明).

**理解**: 先条件于 $N$; 用对称性把 $\sum_r X_r g(S)$ 写成 $N$ 倍一项; 再对 $N$ 用第一部分恒等式 (相当于在和里多塞一个独立的 $X_0$).

---

## 第 5 题 — 条件期望的积分刻画

**设定**: $\psi(X)=E(Y|X)$. 证对任意使两边存在的 $g$,
$$
E\bigl(\psi(X)g(X)\bigr)=E\bigl(Y g(X)\bigr).
$$

**理解**: 这是 "$E[Y|X]$ 对 $X$-可测函数作内积等于 $Y$" 的形式. 离散 / 连续分别把 $\psi$ 写成条件期望定义再交换求和或积分; 或用 $E[E[Y g(X)|X]]=E[Y g(X)]$ 且 $g(X)$ 可提出条件期望.

---

## 提交提醒

- 第 1 题务必写清几何支撑从 $1$ 起, 并分 $\alpha=\beta$ / $\alpha\neq\beta$.
- 第 3 (iii)(iv) 分段点 $1/\sqrt2$ 是评分关键.
- 第 4 后半: 标明 $X_0$ 与 $S$ 独立, 与 $\{X_r\}$ 同分布.
- 第 5 题离散与连续两种写法均可; 也可写统一的条件期望论证.
