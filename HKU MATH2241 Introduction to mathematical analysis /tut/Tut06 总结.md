# Tut06 — 总结

- **源**: `tut/Tut06.pdf`; 官方 sol: `tut/Tut06 sol.pdf`
- **范围**: Ch3 函数极限不存在; $(f)^2$ 极限与 $f$ 极限; $\sqrt{x}$ 连续; $|f|$ 连续; 连续保持不等式; 限制到开/闭区间的极限; Thomae 函数连续点

---

## 1. 极限不存在

- **(a)** $\lim_{x\to 0^+}1/x^2$: 发散到 $+\infty$, 有限极限不存在.
- **(b)** $\lim_{x\to 0^+}1/\sqrt{x}$: 同理 $\to+\infty$.
- **(c)** $x+\mathrm{sgn}(x)$: 右极限 $1$, 左极限 $-1$.
- **(d)** $\sin(1/x^2)$: 两列 $x_n=1/\sqrt{2n\pi}$, $y_n=1/\sqrt{\pi/2+2n\pi}$ 使函数值 $\to 0$ 与 $\to 1$.

## 2. $\lim(f)^2=L$ 与 $\lim f$

- **(a)** $L=0$: 由 $|(f)^2|<\varepsilon^2$ $\Rightarrow$ $|f|<\varepsilon$, 故 $\lim f=0$.
- **(b)** $L\neq 0$ 时 $f$ 极限可无: 反例 $\mathrm{sgn}$, $(\mathrm{sgn})^2\to 1$ 但 $\mathrm{sgn}$ 极限不存在.

## 3. $\sqrt{x}$ 在 $[0,\infty)$ 连续

- **$c>0$**: $|\sqrt{x}-\sqrt{c}|=|x-c|/(\sqrt{x}+\sqrt{c})\le|x-c|/\sqrt{c}$; 取 $\delta=\sqrt{c}\,\varepsilon$.
- **$c=0$**: $\sqrt{x}<\varepsilon$ $\Leftarrow$ $x<\varepsilon^2$; 取 $\delta=\varepsilon^2$.

## 4. $|f|$ 的极限与连续

- **(a)** $\bigl||f|-|L|\bigr|\le|f-L|$ $\Rightarrow$ $\lim f=L$ 推出 $\lim|f|=|L|$.
- **(b)** 连续 $\Rightarrow$ $|f|$ 连续 (逐点用 (a)).

## 5. 连续保持闭不等式

若 $f$ 在 $c$ 连续且 $x\neq c$ 时 $f(x)\le 1$, 则 $f(c)\le 1$. 反证: $f(c)>1$ 取 $\varepsilon=(f(c)-1)/2$ 得附近点 $>1$.

## 6. 限制到区间与极限

- **(a)** 开区间 $I\ni c$: 限制 $f|_I$ 与 $f$ 在 $c$ 的极限等价 (取 $\delta$ 小于到边界距离).
- **(b)** 闭区间: $f$ 有极限 $\Rightarrow$ 限制有同极限; 逆命题假. 反例: $J=[0,\infty)$, $f=0$ ($x\ge 0$), $f=1$ ($x<0$); $f|_J$ 在 $0$ 极限为 $0$, 但 $f$ 在 $0$ 极限不存在.

## 7. Thomae 函数 $R$

$R(p/q)=1/q$ (既约), 无理点 $0$, $R(0)=1$. **连续点恰为 $(0,1)$ 中的无理数的补集**, 即 $(0,1)\setminus\mathbb{Q}$.

- 无理点: 「分母 $\le N$」的有理点有限, 躲开它们后 $|R|<\varepsilon$.
- 有理点 / $0$ / $1$: 附近可用无理点使 $|R(x)-R(c)|$ 有正下界.
