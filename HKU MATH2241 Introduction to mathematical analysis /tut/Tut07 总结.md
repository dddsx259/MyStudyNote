# Tut07 — 总结

- **源**: `tut/Tut07.pdf`; 官方 sol: `tut/Tut07 sol.pdf`
- **官方编号**: Tutorial 7 (Moodle / 文件名曾为 TUT7; PDF 页眉误写 Tutorial 9)
- **范围**: 一致连续的运算 / 复合 / 有界性; Lipschitz 反例 $\sqrt{x}$ [scope: Ch3 P2]

---

## 1. $1/(1+x^2)$ 在 $\mathbb{R}$ 一致连续

用 $2|t|\le 1+t^2$ 得 $|f(x)-f(y)|\le|x-y|$. 取 $\delta=\varepsilon$.

## 2. 和保持一致连续

对 $\varepsilon/2$ 分别取 $\delta_f,\delta_g$, 令 $\delta=\min$. 三角不等式.

## 3. 积: 需双方有界

$|fg(x)-fg(y)|\le|f||g(x)-g(y)|+|g||f(x)-f(y)|$. 有界常数 $M$ 后对 $\varepsilon/(2M)$ 取 $\delta$.

## 4. $x$ 与 $\sin x$ 各自一致连续, 但 $x\sin x$ 否

- $|x-y|$ 与 $|\sin x-\sin y|\le|x-y|$ $\Rightarrow$ 各自一致连续.
- 反例列: $x_n=2\pi n$, $y_n=2\pi n+1/n$; $|x_n-y_n|\to 0$ 但 $|y_n\sin y_n-x_n\sin x_n|\to 2\pi$.

**要点**: 一致连续函数之积不必一致连续 (缺有界假设).

## 5. 复合 $f\circ g$

先对 $f$ 取 $\eta$, 再对 $g$ 取 $\delta$ 使 $|g(x)-g(y)|<\eta$.

## 6. $1/f$ (下界远离 $0$)

$|f|\ge k>0$ $\Rightarrow$ $\bigl|\frac1f(x)-\frac1f(y)\bigr|\le|f(x)-f(y)|/k^2$. 对 $k^2\varepsilon$ 取 $\delta$.

## 7. 有界集上一致连续 $\Rightarrow$ 有界

用 $\varepsilon=1$ 得 $\delta$; 把包住 $A$ 的区间分成长度 $<\delta$ 的有限段; 每段取代表点, $|f|$ 不超过 $1+\max|f(a_j)|$.

## 8. $\sqrt{x}$ 在 $[0,1]$: 一致连续但非 Lipschitz

- 若 $|\sqrt{x}|\le K|x|$, 取 $x=1/n^2$ 得 $n\le K$ 对一切 $n$, 矛盾.
- 一致连续: $|\sqrt{x}-\sqrt{y}|\le\sqrt{|x-y|}$, 取 $\delta=\varepsilon^2$.
- Lipschitz 会推出 $|\sqrt{x}|\le K|x|$, 矛盾.
