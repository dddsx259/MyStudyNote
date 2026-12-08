# Tut08 — 总结

- **源**: `tut/Tut08.pdf` + **官方 sol** `tut/Tut08 sol.pdf` (Moodle `TUT8-S.pdf` 归位)
- **范围**: 连续函数的平均值介值; $[a,+\infty)$ 上有极限 $\Rightarrow$ 有界与一致连续; 高阶导数计算; 复合二阶导; $|f|$ 在 $0$ 可微的条件
- **前置**: Ch3 介值/一致连续; Ch4 导数与链式法则 / Leibniz

---

## Problem 1 — 算术平均落在值域

$f$ 在 $[a,b]$ 连续, $x_1,\ldots,x_n\in[a,b]$. 证存在 $\xi$ 使
$$
f(\xi)=\frac1n\sum_{i=1}^n f(x_i).
$$

**官方要点**: 极值定理得 $m=\min f$, $M=\max f$; 平均值夹在 $m,M$ 之间; 介值定理得 $\xi$.

## Problem 2 — 半直线上极限存在

$f$ 在 $[a,+\infty)$ 连续, $\lim_{x\to+\infty}f(x)=A$ 存在 (有限).

- **(a) 有界**: $\varepsilon=1$ 得 $X>a$, 使 $x>X$ 时 $|f(x)|<1+|A|$; $[a,X]$ 上 EVT 有界; 合起来有界.
- **(b) 一致连续**: 先取 $X$ 使 $t>X$ 时 $|f(t)-A|<\varepsilon/2$, 于是 $x,y>X$ 时 $|f(x)-f(y)|<\varepsilon$. 再在紧区间 $[a,X+1]$ 上用 Thm 6.8 得 $\delta_1$; 取 $\delta=\min\{\delta_1,1\}$. 若 $|x-y|<\delta$ 且至少一端 $\le X$, 则两点都落入 $[a,X+1]$, 用紧区间一致连续.

## Problem 3 — 高阶导数 (计算)

1. $f(x)=x\ln x$ ($x>0$): $f'=\ln x+1$, $f''=1/x$.
2. $f(x)=e^{-x^2}$: $f'=-2xe^{-x^2}$, $f''=(4x^2-2)e^{-x^2}$, $f'''=(-8x^3+12x)e^{-x^2}$.
3. $f(x)=\ln(1+x)$: $f^{(5)}(x)=24/(1+x)^5$ (用 $(x^p)^{(n)}=p(p-1)\cdots(p-n+1)x^{p-n}$ 于 $(1+x)^{-1}$ 的四阶, 或直接递推).
4. $f(x)=x^3 e^x$: Leibniz
   $$
   f^{(10)}(x)=\sum_{k=0}^{3}\binom{10}{k}(x^3)^{(k)}e^x=(x^3+30x^2+270x+720)e^x.
   $$

## Problem 4 — 复合的二阶导

设 $f$ 二阶可微.

1. $y=f(\ln x)$: $y'=f'(\ln x)/x$, $y''=f''(\ln x)/x^2-f'(\ln x)/x^2$.
2. $y=f(x^n)$: $y'=nf'(x^n)x^{n-1}$, $y''=n^2 f''(x^n)x^{2(n-1)}+n(n-1)f'(x^n)x^{n-2}$.
3. $y=f(f(x))$: $y'=f'(f(x))f'(x)$, $y''=f''(f(x))(f'(x))^2+f'(f(x))f''(x)$.

## Problem 5 — $|f|$ 在 $0$ 可微

设 $f$ 在 $0$ 可微. $|f|$ 在 $0$ 可微 $\Leftrightarrow$ $f(0)\neq 0$ 或 $f'(0)=0$.

- $f(0)\neq 0$: 邻域保号, $|f|=\pm f$, 可微.
- $f(0)=0$: 差商为 $\bigl|\frac{f(x)}{x}\bigr|\operatorname{sgn}x$; 左右极限分别为 $|f'(0)|$ 与 $-|f'(0)|$, 相等 $\Leftrightarrow$ $f'(0)=0$ (此时极限为 $0$).
