# Tut08 总结

- **来源**: `tut/Tut08.pdf` (Tutorial 8; 2026/11/03) + **官方 sol** `tut/Tut08 sol.pdf`
- **课程**: MATH3603 Probability Theory
- **对齐**: 全方差公式 / 随机和方差; 条件期望积分方程; coupon 末张对称 [scope: Ch3 §3.2–3.3 / coupon]

---

## 1. Law of total variance; random sum

### (a) $\mathrm{Var}(S)=E[\mathrm{Var}(S|N)]+\mathrm{Var}(E[S|N])$

**思路**: 先化简
$$
\mathrm{Var}(S|N)=E[S^2|N]-(E[S|N])^2
$$
($E[S|N]$ 是 $N$ 的函数, 可提出条件期望). 再取期望:
$$
E[\mathrm{Var}(S|N)]+\mathrm{Var}(E[S|N])
=E[S^2]-E[(E[S|N])^2]+E[(E[S|N])^2]-(E[S])^2
=\mathrm{Var}(S).
$$

### (b) $S=\sum_{i=1}^N X_i$, $X_i$ i.i.d. 均值 $\mu$ 方差 $\sigma^2$, 独立于 $N$

**思路**: $E[S|N=n]=n\mu$, $\mathrm{Var}(S|N=n)=n\sigma^2$. 故
$$
\mathrm{Var}(S)=\sigma^2 E[N]+\mu^2\mathrm{Var}(N).
$$

---

## 2. First descent of Unif$(0,1)$ sequence

$X_0=x$, $X_i\stackrel{\mathrm{iid}}{\sim}\mathrm{Unif}(0,1)$, $N=\min\{n:X_n<X_{n-1}\}$, $f(x)=E[N]$.

### (a)–(c) 积分方程 → 微分方程

条件于 $X_1=y$: $y<x$ 则 $N=1$; $y\ge x$ 则 $N=1+N'$ (从 $X_0=y$ 重新开始). 故
$$
f(x)=1+\int_x^1 f(y)\,dy.
$$
微分得 $f'(x)=-f(x)$; 边值 $f(1)=1$ ⇒ $f(x)=e^{1-x}$.

### (d)–(e) 尾和公式

$P(N>n)=(1-x)^n/n!$ (升序且全 $>x$). 非负整值:
$$
E[N]=\sum_{n\ge0}P(N>n)=\sum_n\frac{(1-x)^n}{n!}=e^{1-x}.
$$

---

## 3. Coupon collector 末张与 singleton

$n$ 种 coupon, 每次均匀独立.

### (a) 收集齐类型 $1,\ldots,k$ 时, 末张为类型 $i$ ($1\le i\le k$) 的概率 $=1/k$

对称性: 末张必为这 $k$ 类之一, 各类等可能.

### (b) 收齐全套后, 恰有一张 type-$i$ 的概率

令 $T=$ type-$i$ 首次出现前已出现的不同种类数. $P(T=j)=1/n$. 条件于 $T=j$, 用「序列与其反序等可能」得
$$
P(S_i=1|T=j)=\frac1{n-j}\quad(j\ge0;\ T=0\text{ 时为 }1/n).
$$
故
$$
P(S_i=1)=\frac1n\sum_{k=1}^n\frac1k.
$$

### (c) 恰出现一次的种类数期望 $=H_n=\sum_{k=1}^n 1/k$

线性性: $\sum_i P(S_i=1)=H_n$.

---

## 做题顺序

Q1 公式题 → Q2(a–c) 积分方程 → Q2(d–e) 尾和核对 → Q3 对称/反序 trick.

**scope (todo)**: `[scope: Ch3 §3.2–3.3 / coupon]`
