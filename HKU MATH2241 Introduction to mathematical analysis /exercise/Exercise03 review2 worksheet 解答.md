# Exercise03 Review2 Worksheet — 解答

- **来源**: `exercise/Exercise03 review2 worksheet.pdf` (+ 官方 sol)
- **课程**: MATH2241; STA Review Session 2 (2026-11-16)
- **说明**: 完整解答稿, 交稿前自行核对. 范围对齐 Test 2 (Ch3 + Ch4 至 Darboux).

---

## 1.

**题意**: 证明或否定: 若 $f:[a,b]\to\mathbb{R}$ 取遍 $f(a)$ 与 $f(b)$ 之间的每一个值, 则 $f$ 在 $[a,b]$ 上连续.

**结论**: 假. 给出反例.

定义 $f:[0,1]\to\mathbb{R}$ 为
$$
f(x)=\begin{cases}
2x & x\in[0,1/2],\\
2x-1 & x\in(1/2,1].
\end{cases}
$$
则 $f(0)=0$, $f(1)=1$. 仅在 $[0,1/2]$ 上, $f(x)=2x$ 已取遍 $[0,1]$ 中一切值. 故 $f$ 取遍 $f(0)$ 与 $f(1)$ 之间的所有值.

但 $f$ 在 $x=1/2$ 不连续: $f(1/2)=1$, 而
$$
\lim_{x\to(1/2)^+}f(x)=2\cdot\frac12-1=0\neq 1.
$$
故假设成立但 $f$ 不连续. 原命题为假.

**结论**: 假 (上例即可).

---

## 2.

设 $f,g:\mathbb{R}\to\mathbb{R}$ 满足 $f(x+y)=f(x)+f(y)$ 与 $g(x+y)=g(x)g(y)$ 对一切 $x,y\in\mathbb{R}$.

### (a)

**目标**: 若 $f$ 在某点 $x_0$ 连续, 则 $f$ 处处连续.

**Step 1**: $f(0)=f(0+0)=f(0)+f(0)$, 故 $f(0)=0$.

**Step 2**: 对任意 $x,c\in\mathbb{R}$,
$$
f(x)=f((x-c)+c)=f(x-c)+f(c),
$$
即 $f(x)-f(c)=f(x-c)$.

**Step 3** (在 $0$ 连续): 当 $x\to 0$ 时 $x+x_0\to x_0$. 由可加性 $f(x+x_0)=f(x)+f(x_0)$, 故
$$
f(x)=f(x+x_0)-f(x_0).
$$
$f$ 在 $x_0$ 连续 $\Rightarrow$ $f(x+x_0)\to f(x_0)$, 从而 $f(x)\to 0=f(0)$. 故 $f$ 在 $0$ 连续.

**Step 4** (处处连续): 固定 $c\in\mathbb{R}$. 当 $x\to c$ 时 $x-c\to 0$. 由 Step 2 与 Step 3,
$$
f(x)-f(c)=f(x-c)\to f(0)=0,
$$
即 $f(x)\to f(c)$. 故 $f$ 处处连续.

**结论**: 得证.

### (b)

**目标**: 若 $g$ 在 $0$ 连续, 则 $g$ 处处连续.

先由 $g(0)=g(0+0)=g(0)^2$ 得 $g(0)(g(0)-1)=0$, 故 $g(0)\in\{0,1\}$.

若 $g(0)=0$, 则对任意 $x$, $g(x)=g(x+0)=g(x)g(0)=0$, 故 $g\equiv 0$, 处处连续.

若 $g(0)=1$, 固定 $c\in\mathbb{R}$. 由乘性
$$
g(x)=g((x-c)+c)=g(x-c)g(c),
$$
故
$$
g(x)-g(c)=g(c)\bigl(g(x-c)-1\bigr).
$$
当 $x\to c$ 时 $x-c\to 0$, 且 $g$ 在 $0$ 连续 $\Rightarrow$ $g(x-c)\to g(0)=1$. 从而 $g(x)-g(c)\to 0$, 即 $g(x)\to g(c)$.

两种情形下 $g$ 处处连续.

**结论**: 得证.

---

## 3.

设
$$
g(x)=\begin{cases}
1 & x\in\mathbb{Q},\\
0 & x\notin\mathbb{Q},
\end{cases}
\quad\text{于 }[0,1].
$$
问是否存在可微 $f:[0,1]\to\mathbb{R}$ 使 $f'=g$ 处处成立.

**结论**: 不存在. 用 Darboux 定理反证.

假设存在可微 $f$ 使 $f'=g$. 因 $\mathbb{Q}$ 与无理数在 $[0,1]$ 中均稠密, 可取无理 $a$ 与有理 $b$, 使
$$
f'(a)=g(a)=0,\qquad f'(b)=g(b)=1.
$$
由 Darboux 定理, 对介于 $f'(a)=0$ 与 $f'(b)=1$ 之间的任意 $k$ (特别取 $k=1/2$), 存在 $c$ 使 $f'(c)=1/2$.

但 $f'(c)=g(c)\in\{0,1\}$, 永不等于 $1/2$, 矛盾.

故不存在这样的 $f$.

(备注: 只取有限多个值且非常值的函数违反 Darboux 介值性, 故不能是导数.)

**结论**: 不存在.

---

## 4.

设 $f:[0,1]\to\mathbb{R}$ 可微, $f(0)=f(1)=2025$, 且 $f'(0)<0$, $f'(1)<0$. 证存在互异 $c_1,c_2\in(0,1)$ 使 $f'(c_1)=f'(c_2)=0$.

**Step 1**: 由
$$
f'(0)=\lim_{x\to 0^+}\frac{f(x)-f(0)}{x}<0,
$$
存在 $a\in(0,1)$ 使 $\frac{f(a)-f(0)}{a}<0$. 因 $a>0$, 得 $f(a)<f(0)=2025$.

**Step 2**: 同理
$$
f'(1)=\lim_{x\to 1^-}\frac{f(x)-f(1)}{x-1}<0,
$$
存在 $b\in(0,1)$ 使 $\frac{f(b)-f(1)}{b-1}<0$. 因 $b-1<0$, 得 $f(b)-f(1)>0$, 即 $f(b)>2025$.

**Step 3**: $f$ 可微故连续, 在闭有界区间 $[0,1]$ 上由 Maximum–Minimum Theorem 达绝对最小于某 $c_1$, 达绝对最大于某 $c_2$.

因 $f(a)<2025=f(0)=f(1)$, 最小值 $\le f(a)<f(0)$, 故不在端点取得, 即 $c_1\in(0,1)$.

因 $f(b)>2025=f(0)=f(1)$, 最大值 $\ge f(b)>f(0)$, 故不在端点取得, 即 $c_2\in(0,1)$.

且 $f(c_1)\le f(a)<2025<f(b)\le f(c_2)$, 故 $c_1\neq c_2$.

**Step 4**: $c_1,c_2$ 为内点相对极值点且 $f$ 可微, 由 Interior Extremum Theorem,
$$
f'(c_1)=0,\qquad f'(c_2)=0.
$$

**结论**: 存在互异 $c_1,c_2\in(0,1)$ 使 $f'(c_1)=f'(c_2)=0$.

---

## 5.

### (a)

**题意**: $f,g:[a,b]\to\mathbb{R}$ 可微, $f'(x)>g'(x)>0$ 对一切 $x\in(a,b)$, 且 $f(a)=g(a)$. 证明或否定: $f(x)>g(x)$ 对一切 $x\in(a,b)$.

**结论**: 真.

令 $h=f-g$. 则 $h(a)=0$, $h'(x)=f'(x)-g'(x)>0$ 于 $(a,b)$.

固定 $x\in(a,b)$. 对 $h$ 在 $[a,x]$ 上用 MVT, 存在 $c\in(a,x)$ 使
$$
h(x)-h(a)=h'(c)(x-a).
$$
因 $h'(c)>0$ 且 $x-a>0$, 得 $h(x)>0$, 即 $f(x)>g(x)$.

**结论**: 真.

### (b)

**题意**: 同上导数条件于全 $\mathbb{R}$, 但无锚点. 证明或否定: $f>g$ 处处.

**结论**: 假. 取
$$
g(x)=x,\qquad f(x)=x-e^{-x},\quad x\in\mathbb{R}.
$$
则 $g'=1$, $f'=1+e^{-x}$. 因 $e^{-x}>0$, 有
$$
f'(x)=1+e^{-x}>1=g'(x)>0\quad\forall x\in\mathbb{R}.
$$
但
$$
f(x)-g(x)=-e^{-x}<0\quad\forall x,
$$
即 $f(x)<g(x)$ 处处成立.

(备注: 无 $f(a)=g(a)$ 类锚点时, MVT 无法从零出发传播不等式. 此处 $h=f-g=-e^{-x}$ 仍严格增 ($h'>0$), 但恒负.)

**结论**: 假 (上例即可).

---

## 6.

设 $f,g:(a,b)\to\mathbb{R}$, $c\in(a,b)$.

### (a)

**断言**: $f$ 在 $(a,b)$ 可微且 $g$ 在 $c$ 不可微 $\Rightarrow$ $fg$ 在 $c$ 不可微.

**结论**: 假. 取 $f\equiv 0$ (处处可微), $g(x)=|x-c|$ (在 $c$ 不可微). 则 $(fg)(x)=0$, 在 $c$ 可微.

### (b)

**断言**: $f,g$ 互异且均在 $c$ 不可微 $\Rightarrow$ $fg$ 在 $c$ 不可微.

**结论**: 假. 取 $f(x)=|x-c|$, $g(x)=-|x-c|$. 二者互异且均在 $c$ 不可微, 但
$$
(fg)(x)=-|x-c|^2=-(x-c)^2
$$
在 $c$ 可微.

### (c)

**断言**: $g\circ f$ 有定义; $f$ 在 $c$ 可微且 $g$ 在 $f(c)$ 不可微 $\Rightarrow$ $g\circ f$ 在 $c$ 不可微.

**结论**: 假. 取 $f\equiv 0$ (则 $f(c)=0$), $g(y)=|y|$ (在 $0$ 不可微). 则 $(g\circ f)(x)=g(0)=0$, 在 $c$ 可微.

**结论**: (a)(b)(c) 皆假.

---

## 7.

**题意**: $f:\mathbb{R}\to\mathbb{R}$ 在 $0$ 可微. 证明或否定: 存在邻域 $(-\delta,\delta)$ 使 $f$ 在其上处处可微.

**结论**: 假. 定义
$$
f(x)=\begin{cases}
x^2 & x\in\mathbb{Q},\\
0 & x\notin\mathbb{Q}.
\end{cases}
$$

**在 $0$ 可微**: 对一切 $x$ 有 $|f(x)|\le x^2$, 故
$$
\Bigl|\frac{f(x)-f(0)}{x}\Bigr|\le |x|\to 0\quad(x\to 0).
$$
由 Squeeze 得 $f'(0)=0$.

**在任意 $c\neq 0$ 不可微**: 由 $\mathbb{Q}$ 与无理稠密, 可取 $x_n\to c$ (有理) 使 $f(x_n)\to c^2\neq 0$, 与 $y_n\to c$ (无理) 使 $f(y_n)\to 0$. 故 $f$ 在 $c$ 不连续, 从而不可微.

因此不存在邻域使 $f$ 处处可微.

**结论**: 假 (上例即可).

---

## 8.

设 $f,g:\mathbb{R}\to\mathbb{R}$ 可微, 且 $f'(x)g(x)\neq f(x)g'(x)$ 对一切 $x$. 证: $f$ 的任意两根之间必有 $g$ 的一根.

设 $a<b$ 为 $f$ 的两根, 即 $f(a)=f(b)=0$.

先证 $f,g$ 无公共根. 若 $f(x_0)=g(x_0)=0$, 则
$$
f'(x_0)g(x_0)-f(x_0)g'(x_0)=0,
$$
与假设矛盾. 特别地 $g(a)\neq 0$, $g(b)\neq 0$.

反设 $g$ 在 $(a,b)$ 无根. 则 $g\neq 0$ 于 $[a,b]$. 令 $h:=f/g$, 则 $h$ 在 $[a,b]$ 上可微, 且
$$
h(a)=\frac{f(a)}{g(a)}=0=\frac{f(b)}{g(b)}=h(b).
$$
由 Rolle 定理, 存在 $c\in(a,b)$ 使 $h'(c)=0$. 但
$$
h'(x)=\frac{f'(x)g(x)-f(x)g'(x)}{g(x)^2},
$$
故 $h'(c)=0$ 推出 $f'(c)g(c)=f(c)g'(c)$, 与假设矛盾.

因此 $g$ 在 $(a,b)$ 必有一根.

**结论**: 得证.

---

## 9.

回忆: $f:(a,b)\to\mathbb{R}$ 在 $(a,b)$ 上 Lipschitz, 若存在 $M>0$ 使 $|f(x)-f(y)|\le M|x-y|$ 对一切 $x,y\in(a,b)$.

### (a)

**目标**: Lip + 可微 $\Rightarrow$ $f'$ 有界.

对 $c\in(a,b)$ 与 $x\neq c$,
$$
\Bigl|\frac{f(x)-f(c)}{x-c}\Bigr|\le M.
$$
令 $x\to c$ 得 $|f'(c)|\le M$. 故 $f'$ 在 $(a,b)$ 上被 $M$ 界定.

**结论**: 得证.

### (b)

**目标**: 可微且 $|f'|\le M$ $\Rightarrow$ Lip.

对 $x\neq y$ 于 $(a,b)$, MVT 给出介于其间的 $c$ 使 $f(x)-f(y)=f'(c)(x-y)$. 故
$$
|f(x)-f(y)|=|f'(c)||x-y|\le M|x-y|.
$$
因此 $f$ 以常数 $M$ Lipschitz.

**结论**: 得证.

---

## Bonus.

**题意**: 找可微 $f:\mathbb{R}\to\mathbb{R}$ 使 $f'$ 在 $\mathbb{R}$ 上不连续, 并说明.

取
$$
f(x)=\begin{cases}
x^2\sin(1/x) & x\neq 0,\\
0 & x=0.
\end{cases}
$$

**在 $c\neq 0$**: $f$ 为可微函数的积与复合, 由积法则与 Chain Rule,
$$
f'(c)=2c\sin(1/c)-\cos(1/c).
$$

**在 $0$**:
$$
f'(0)=\lim_{x\to 0}\frac{x^2\sin(1/x)}{x}=\lim_{x\to 0}x\sin(1/x)=0,
$$
末式由 Squeeze: $-|x|\le x\sin(1/x)\le |x|$. 故 $f$ 处处可微且 $f'(0)=0$.

**$f'$ 在 $0$ 不连续**: 取 $x_n=1/(2n\pi)\to 0$. 则
$$
f'(x_n)=2x_n\sin(1/x_n)-\cos(1/x_n)=2x_n\sin(2n\pi)-\cos(2n\pi)=0-1=-1.
$$
故 $f'(x_n)\to -1\neq 0=f'(0)$. 由序列准则, $\lim_{x\to 0}f'(x)\neq f'(0)$, 即 $f'$ 在 $0$ 不连续.

**结论**: 上例即可 ($f$ 可微但 $f'$ 不连续).
