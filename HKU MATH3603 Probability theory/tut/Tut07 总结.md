# Tut07 总结

- **来源**: `tut/Tut07.pdf` (Tutorial 7; 2026/10/27) + **官方 outline sol** `tut/Tut07 sol.pdf`
- **课程**: MATH3603 Probability Theory
- **对齐**: 条件期望 / 协方差; 条件期望线性与独立性; Poisson 可加; 停时期望 (Ch3 + Ch2 可加性)

---

## 1. Covariance and linear conditional mean

### (a) $\mathrm{Cov}(X,Y)=\mathrm{Cov}(X,E[Y|X])$

**思路**:
$$
\begin{aligned}
\mathrm{Cov}(X,Y)
&=E[XY]-E[X]E[Y]\\
&=E\bigl[E[XY|X]\bigr]-E[X]\,E\bigl[E[Y|X]\bigr]\\
&=E\bigl[X\,E[Y|X]\bigr]-E[X]\,E[E[Y|X]]
=\mathrm{Cov}\bigl(X,E[Y|X]\bigr),
\end{aligned}
$$
其中用了 $E[XY|X]=X\,E[Y|X]$ 与全期望 $EY=E[E[Y|X]]$.

### (b) 若 $E[Y|X]=a+bX$, 则 $b=\mathrm{Cov}(X,Y)/\mathrm{Var}(X)$

**思路**: 由 (a),
$$
\mathrm{Cov}(X,Y)=\mathrm{Cov}(X,a+bX)=b\,\mathrm{Var}(X)
$$
(常数与 $X$ 不相关). 若 $\mathrm{Var}(X)>0$, 得
$$
b=\frac{\mathrm{Cov}(X,Y)}{\mathrm{Var}(X)}.
$$
(这正是简单线性回归总体斜率.)

---

## 2. Linearity of conditional expectation; independence

$X,Y,Z$ 离散.

### (a) $E(aY+bZ|X)=aE(Y|X)+bE(Z|X)$

**思路**: 对每个固定 $x$ (使 $P(X=x)>0$),
$$
\begin{aligned}
E(aY+bZ|X=x)
&=\sum_{y,z}(ay+bz)\,P(Y=y,Z=z|X=x)\\
&=a\sum y\,P(Y=y|X=x)+b\sum z\,P(Z=z|X=x)\\
&=aE(Y|X=x)+bE(Z|X=x).
\end{aligned}
$$
写成随机变量即得结论. (连续情形用条件密度同理.)

### (b) $X\perp Y$ $\Rightarrow$ $E(Y|X)=E(Y)$

**思路**: 独立 $\Rightarrow$ $P(Y=y|X=x)=P(Y=y)$, 故
$$
E(Y|X=x)=\sum_y y\,P(Y=y)=E(Y).
$$
因此作为 $X$ 的函数, $E(Y|X)$ 是常数 $E(Y)$.

---

## 3. Sum of independent Poissons is Poisson

$X_i\sim\mathrm{Poisson}(\lambda_i)$ 独立, $Y=\sum_{i=1}^n X_i$. 证 $Y\sim\mathrm{Poisson}(\sum\lambda_i)$.

**思路** (任选其一):

1. **PGF**: $G_{X_i}(s)=e^{\lambda_i(s-1)}$; 独立则 $G_Y=\prod G_{X_i}=e^{(\sum\lambda_i)(s-1)}$.
2. **卷积**: 对 $n=2$,
   $$
   P(X_1+X_2=k)=\sum_{j=0}^k e^{-\lambda_1}\frac{\lambda_1^j}{j!}\,e^{-\lambda_2}\frac{\lambda_2^{k-j}}{(k-j)!}
   =e^{-(\lambda_1+\lambda_2)}\frac{(\lambda_1+\lambda_2)^k}{k!};
   $$
   再归纳.
3. **MGF**: $M_{X_i}(t)=\exp(\lambda_i(e^t-1))$, 乘积同理.

(与 Tut06 Q3(a) 同一结论; 本 tut 要求正式写出证明.)

---

## 4. Coin flips until 2 of the most recent 3 are heads

公平/偏币: 每次 $P(H)=p$. 连续抛直到 "最近三次中至少两次正面"; 若前两次为 $HH$ 则 $N=2$. 求 $E[N]$.

**思路 (Markov / 剩余期望)**: 用与停止相关的后缀作状态, 令 $e_s=$ 从状态 $s$ 起还需要的期望抛掷次数, $e_{\mathrm{Stop}}=0$.

| 状态 | 含义 (未停止时的后缀) |
|---|---|
| $0$ | 尚未抛 |
| $H$ | 仅抛出首个 $H$ |
| $T$ | 当前后缀为单 $T$ (或等价地以 $T$ 结尾的安全历史) |
| $HT$, $TH$, $TT$ | 最近两掷 |

转移 (每次先计 $1$ 次):
$$
\begin{aligned}
e_0&=1+p\,e_H+(1-p)\,e_T,\\
e_H&=1+p\cdot 0+(1-p)\,e_{HT},\\
e_T&=1+p\,e_{TH}+(1-p)\,e_{TT},\\
e_{HT}&=1+p\cdot 0+(1-p)\,e_{TT},\\
e_{TH}&=1+p\cdot 0+(1-p)\,e_{HT},\\
e_{TT}&=1+p\,e_{TH}+(1-p)\,e_{TT}.
\end{aligned}
$$
(从 $HT$/$TH$ 再出 $H$ 时, 最近三次恰有两或三个 $H$, 进入 Stop.)

解得 (令 $q=1-p$):
$$
e_{TT}=\frac{1+p(1+q)}{p^2(1+q)}=\frac{1+2p-p^2}{p^2(2-p)},
$$
并最终
$$
E[N]=e_0=\frac{1+2p-p^2}{p^2(2-p)}=\frac{\frac1p+2-p}{1-(1-p)^2}.
$$
特款: $p=1$ $\Rightarrow$ $E[N]=2$; $p=\frac12$ $\Rightarrow$ $E[N]=\frac{14}{3}$.

**备注**: 往年同题 Tut sol 用 "首次正面位置 + 再条件后面两掷" 得到同一闭式; 中间叙述略绕, 马尔可夫状态法更稳.

---

## 做题顺序

Q2 定义题最快 → Q1 协方差 + 线性条件均值 → Q3 写清 PGF/卷积 → Q4 列状态方程解 $E[N]$.

**scope (todo)**: `[scope: Ch3 条件期望 / Ch2 Poisson 可加]`
