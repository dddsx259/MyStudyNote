# Tut05 — 总结

- **源**: `tut/Tut05.pdf`; 官方 sol: `tut/Tut05 sol.pdf` (已入库)
- **解答**: [`Tut05 解答.md`](Tut05%20解答.md) (可与官方 sol 对照)
- **范围**: Ch2 级数比较 / 比值下界发散; Euler–Mascheroni; Ch3 $\varepsilon$-$\delta$ 与复合极限

---

## 1. 级数敛散

- **(a)** $\sum_{n=2}^\infty 1/\ln^2 n$: **发散**. 官方: 证 $\ln^2 n<n$ (看 $f(x)=\sqrt{x}-\ln x$, 最小值 $f(4)>0$) $\Rightarrow$ $1/\ln^2 n>1/n$.
- **(b)** $\sum_{n=1}^\infty (\ln n)/n^2$: **收敛**. 由 (a) 得 $\ln n<\sqrt{n}$ $\Rightarrow$ $(\ln n)/n^2<1/n^{3/2}$.

## 2. 比值下界 $\Rightarrow$ 发散

假设 $x_n>0$ 且 $x_{n+1}/x_n>1-1/n=(n-1)/n$.

- **官方要点**: $n\,x_{n+1}>(n-1)x_n$, 故 $(n-1)x_n$ 对 $n\ge 2$ 严格递增, 望远镜得 $n\,x_{n+1}>x_2$, 即 $x_{n+1}>x_2/n$; 与调和级数比较.

## 3. $H_n-\ln n$ 极限存在

给定 $\dfrac{1}{n+1}<\displaystyle\int_n^{n+1}\dfrac{dx}{x}<\dfrac{1}{n}$.

- **单调**: $x_{n+1}-x_n=\frac1{n+1}-\int_n^{n+1}\frac{dx}{x}<0$.
- **下界**: $x_n>\int_1^{n+1}\frac{dx}{x}-\int_1^n\frac{dx}{x}=\int_n^{n+1}\frac{dx}{x}>0$.
- **结论**: 单调有界 $\Rightarrow$ 极限存在 (Euler–Mascheroni 常数).

## 4. $\varepsilon$-$\delta$

- **(a)** $\lim_{x\to 2}x^3=8$: 限 $|x-2|<1$ 得 $|x^3-8|<19|x-2|$; $\delta=\min\{1,\varepsilon/19\}$.
- **(b)** $\lim_{x\to 4}\sqrt{x}=2$: $|\sqrt{x}-2|=|x-4|/(\sqrt{x}+2)\le\frac12|x-4|$ (在 $|x-4|<4$ 时); $\delta=\min\{4,2\varepsilon\}$.

## 5. 复合与反推

- **(a)** $a\ge 0$, $\lim_{t\to a}f(t)=A$ $\Rightarrow$ $\lim_{x\to\sqrt{a}}f(x^2)=A$. 控制 $|x^2-a|=|x-\sqrt{a}|\,|x+\sqrt{a}|$ (分 $a=0$ / $a>0$).
- **(b)** 若 $\lim_{x\to 0}f(x^2)=A$, 是否必有 $\lim_{x\to 0}f(x)=A$? **否**. 官方反例: $f=1$ ($x>0$), $f=0$ ($x<0$); 则 $f(x^2)\to 1$ 但 $\lim_{x\to 0}f$ 不存在.
