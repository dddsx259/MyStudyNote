# Test02 2026 Sample — 解答

- **标签**: **今年** (Fall 2026 Moodle); 非 PP
- **源**: `test&quiz/Test02 2026 sample sol.pdf` (官方解答)
- **题面**: `test&quiz/Test02 2026 sample.pdf` / 同目录 `Test02 2026 sample 题目理解.md`
- **可靠 extract**: `cache/scan-extract-20261118/Test02_sample_sol.txt`
- **说明**: 完整解答稿; MCQ 以官方填空为准, 并补判定理由; 长题对齐官方推理并略作展开

---

## Q1 Multiple Choice

官方答案: **(a) D**, **(b) E**, **(c) C**

选项约定: A=仅(I), B=仅(II), C=仅(III), D=(I)(II), E=(I)(III), F=(II)(III), G=全对, H=都不.

### (a) 极限与序列

**说明**: (I) 是极限存在的序列必要性; (II) 是「所有逼近序列的像都收敛」推出极限存在 (极限值必然相同); (III) 仅一条序列不够.

**(I) 正确.** 若 $\lim_{x\to c}f(x)=L$, 则对任意 $A\setminus\{c\}$ 中满足 $x_n\to c$ 的序列, 有 $f(x_n)\to L$. (此为极限的序列刻画之一方向.)

**(II) 正确.** 设对任意 $x_n\to c$ ($x_n\in A\setminus\{c\}$), 序列 $(f(x_n))$ 都收敛. 先证所有这种极限相同: 若 $x_n\to c$, $y_n\to c$ 且 $f(x_n)\to L_1$, $f(y_n)\to L_2$, 交错序列 $z_{2k-1}=x_k$, $z_{2k}=y_k$ 仍满足 $z_n\to c$, 故 $(f(z_n))$ 收敛, 从而 $L_1=L_2$. 记该公共极限为 $L$. 再证 $\lim_{x\to c}f(x)=L$: 若否, 则 $\exists\varepsilon>0$ 使任意 $n$ 都有 $x_n\in A\setminus\{c\}$ 满足 $|x_n-c|<1/n$ 且 $|f(x_n)-L|\ge\varepsilon$, 于是 $x_n\to c$ 但 $(f(x_n))$ 不趋于 $L$, 与上矛盾.

**(III) 错误.** 反例: 取 $A=\mathbb{R}$, $c=0$,
$$
f(x)=\begin{cases}1,&x\ge 0,\\0,&x<0.\end{cases}
$$
取 $x_n=1/n\to 0$, 则 $f(x_n)\to 1$, 但 $\lim_{x\to 0}f(x)$ 不存在.

**结论**: 仅 (I)(II) $\Rightarrow$ **D**.

### (b) 连续 / UC / Lipschitz / 有界

**说明**: 紧集上连续 $\Rightarrow$ UC; 全实线上 UC 不必有界; Lipschitz $\Rightarrow$ UC.

**(I) 正确.** $f:[0,1]\to\mathbb{R}$ 连续, $[0,1]$ 紧 (闭有界), 故 $f$ 在 $[0,1]$ 上一致连续.

**(II) 错误.** 反例: $f(x)=x$ 在 $\mathbb{R}$ 上满足 $|f(x)-f(y)|=|x-y|$, 故一致连续 (甚至 Lipschitz), 但无界.

**(III) 正确.** 若 $f:[0,\infty)\to\mathbb{R}$ 为 Lipschitz, 即 $\exists K\ge 0$ 使 $|f(x)-f(y)|\le K|x-y|$, 则对 $\varepsilon>0$ 取 $\delta=\varepsilon/(K+1)$ (或 $K=0$ 时任意 $\delta$), 即得一致连续.

**结论**: 仅 (I)(III) $\Rightarrow$ **E**.

### (c) 在 $0$ 处可微

**说明**: $\sin(1/x)$ 在 $0$ 不连续; $x\sin(1/x)$ 连续但差商不收敛; $x^2\sin(1/x)$ 在 $0$ 可微.

**(I) 不可微 (甚至不连续).** 取 $x_n=1/(\pi/2+2\pi n)$, $y_n=1/(3\pi/2+2\pi n)$, 则 $x_n,y_n\to 0$ 但 $f_1(x_n)=1$, $f_1(y_n)=-1$, 故 $\lim_{x\to 0}f_1(x)$ 不存在, 从而不可微.

**(II) 不可微.** $f_2$ 在 $0$ 连续 ($|f_2(x)|\le|x|$), 但
$$
\frac{f_2(h)-f_2(0)}{h}=\sin\frac1h,\qquad h\neq 0,
$$
当 $h\to 0$ 时极限不存在, 故 $f_2'(0)$ 不存在.

**(III) 可微.** 对 $h\neq 0$,
$$
\left|\frac{f_3(h)-f_3(0)}{h}\right|=\left|h\sin\frac1h\right|\le|h|\to 0,
$$
故 $f_3'(0)=0$.

**结论**: 仅 (III) $\Rightarrow$ **C**.

---

## Q2 Bisection method

**说明**: 从 $[0,7]$ 逐步取中点, 按 $f(m)$ 与端点的符号乘积选含根子区间; 几步后区间只含根 $1$.

设 $f(x)=(x-1)(x-2)(x-3)(x-4)(x-5)$. 根为 $1,2,3,4,5$.

$f(0)=(-1)(-2)(-3)(-4)(-5)<0$, $f(7)=(6)(5)(4)(3)(2)>0$, 故 $f(0)f(7)<0$, 可对 $[0,7]$ 做二分法.

- 中点 $m_1=\dfrac{0+7}{2}=3.5$. 因 $f(3.5)>0$, 且 $f(0)<0$, 下一区间为 $[0,3.5]$.
- 中点 $m_2=\dfrac{0+3.5}{2}=1.75$. 因 $f(1.75)>0$, 下一区间为 $[0,1.75]$.
- 中点 $m_3=\dfrac{0+1.75}{2}=0.875$. 因 $f(0.875)<0$, 而 $f(1.75)>0$, 下一区间为 $[0.875,1.75]$.

区间 $[0.875,1.75]$ 只含 $f$ 的一个根 $x=1$. 故二分法收敛到该根.

**答案**: 根 **$1$**.

---

## Q3 Maximum-Minimum / Extreme Value Theorem

**说明**: 写出闭有界区间上连续函数必达绝对最大与绝对最小.

**Maximum-Minimum Theorem (Extreme Value Theorem).**
设 $f:[a,b]\to\mathbb{R}$ 在闭有界区间 $[a,b]$ 上连续. 则 $f$ 在 $[a,b]$ 上达到绝对最大值与绝对最小值.

等价写法: 存在 $c,d\in[a,b]$ 使得对一切 $x\in[a,b]$,
$$
f(c)\le f(x)\le f(d).
$$

---

## Q4 两个相异临界点

**说明**: 由 $f'(0)<0$ 得右侧附近函数值低于 $2026$; 由 $f'(1)<0$ 得左侧附近函数值高于 $2026$; EVT 给出内点绝对最小/最大点, 从而两处 $f'=0$ 且相异.

设 $f:[0,1]\to\mathbb{R}$ 可微, $f(0)=f(1)=2026$, 且 $f'(0)<0$, $f'(1)<0$.

由于
$$
f'(0)=\lim_{x\to 0^+}\frac{f(x)-f(0)}{x}<0,
$$
存在 $\delta>0$ 使当 $0<x<\delta$ 时
$$
\frac{f(x)-f(0)}{x}<0.
$$
因 $x>0$, 得 $f(x)<f(0)=2026$. 故存在 $a\in(0,1)$ 使 $f(a)<2026$.

同理,
$$
f'(1)=\lim_{x\to 1^-}\frac{f(x)-f(1)}{x-1}<0,
$$
存在 $\delta>0$ 使当 $1-\delta<x<1$ 时
$$
\frac{f(x)-f(1)}{x-1}<0.
$$
此时 $x-1<0$, 两边同乘负数量后不等式反向, 得 $f(x)>f(1)=2026$. 故存在 $b\in(0,1)$ 使 $f(b)>2026$.

$f$ 在 $[0,1]$ 上连续, 由 Maximum-Minimum Theorem, $f$ 达到绝对最小与绝对最大.

因 $f(a)<2026=f(0)=f(1)$, 绝对最小值不能在 $0$ 或 $1$ 取得, 故在某内点 $c_1\in(0,1)$ 取得. 在内点最值处必有 $f'(c_1)=0$.

同理, 因 $f(b)>2026=f(0)=f(1)$, 绝对最大值在某内点 $c_2\in(0,1)$ 取得, 且 $f'(c_2)=0$.

又 $f(c_1)<2026$ 而 $f(c_2)>2026$, 故 $c_1\neq c_2$.

因此存在相异的 $c_1,c_2\in(0,1)$ 使 $f'(c_1)=f'(c_2)=0$.

---

## Q5 半线连续 + 无穷极限 $\Rightarrow$ 一致连续

**说明**: 用极限控制远处两点的差; 用紧区间 $[0,A+1]$ 上的 UC 控制近处; $\delta=\min\{\delta_0,1\}$ 保证跨界时仍落在该紧区间内.

设 $f:[0,\infty)\to\mathbb{R}$ 连续, 且 $\lim_{x\to\infty}f(x)=L$ 存在. 证 $f$ 在 $[0,\infty)$ 上一致连续.

任给 $\varepsilon>0$. 由 $f(x)\to L$ ($x\to\infty$), 存在 $A>0$ 使当 $x\ge A$ 时
$$
|f(x)-L|<\frac{\varepsilon}{2}.
$$
从而若 $x,y\ge A$, 则
$$
|f(x)-f(y)|\le|f(x)-L|+|f(y)-L|<\frac{\varepsilon}{2}+\frac{\varepsilon}{2}=\varepsilon.
$$

在闭有界区间 $[0,A+1]$ 上 $f$ 连续, 故一致连续: 存在 $\delta_0>0$, 使得当 $x,y\in[0,A+1]$ 且 $|x-y|<\delta_0$ 时 $|f(x)-f(y)|<\varepsilon$.

取 $\delta=\min\{\delta_0,1\}$. 设 $x,y\in[0,\infty)$ 满足 $|x-y|<\delta$.

**情形 1**: $x,y\ge A$. 则由上已有 $|f(x)-f(y)|<\varepsilon$.

**情形 2**: 至少有一个小于 $A$. 不妨设 $x<A$. 由 $|x-y|<\delta\le 1$ 得 $y<x+1<A+1$. 又 $x\ge 0$, 故 $x,y\in[0,A+1]$. 由 $[0,A+1]$ 上的一致连续性, $|f(x)-f(y)|<\varepsilon$.

综上, $f$ 在 $[0,\infty)$ 上一致连续.
