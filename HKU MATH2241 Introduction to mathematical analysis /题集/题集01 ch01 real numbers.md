# 题集 — Chapter 1 Real Numbers

> 对齐: `Lec/Lec02 chapter1 real numbers 讲义.md`.
> 含: (1) 练习题 (A1 / Tut1 / Bartle §2 / 讲义练习 / Test1 2026) (2) 课件证明.
> Bartle §2 (The Real Numbers) extra exercises 的官方 Suggested Solutions 已并入 (14–19, 29–30), 逐题照录并整理为多行推导.

## 课件证明

### P1. 正数平方比较 (Exercise 1.7(g))

- **陈述**: **假设** $0<a,b$; **结论** $a<b\iff a^2<b^2$.
- **证明**:
  1. ($\Rightarrow$) 由 $a<b$ 得 $b-a>0$; 又 $a,b>0$ 故 $a+b>0$. 于是 $b^2-a^2=(b-a)(b+a)>0$, 即 $a^2<b^2$.
  2. ($\Leftarrow$) 反证: 若 $a\ge b>0$, 则由 (1) 的反向 (或同理) 得 $a^2\ge b^2$, 与 $a^2<b^2$ 矛盾. 故必有 $a<b$.
- **来源**: `Lec/Lec02 chapter1 real numbers 讲义.md` §2

### P2. 定理 3.3 (上确界判别法, Supremum characterization)

- **陈述**: **假设** $S\subseteq\mathbb{R}$ 非空有上界, $u$ 为上界; **结论** $u=\sup S\iff \forall\varepsilon>0\ \exists x\in S$ 使 $u-x<\varepsilon$.
- **证明**:
  1. ($\Rightarrow$) 设 $u=\sup S$. 对任意 $\varepsilon>0$, $u-\varepsilon$ 不是上界, 故存在 $x\in S$ 使 $x>u-\varepsilon$, 即 $u-x<\varepsilon$.
  2. ($\Leftarrow$) 设对每个 $\varepsilon>0$ 都存在上述 $x$. 若另有上界 $v<u$, 取 $\varepsilon=u-v>0$, 则存在 $x\in S$ 使 $x>v$, 与 $v$ 为上界矛盾. 故 $u=\sup S$.
- **来源**: 同上 §4

### P3. 推论 4.6 ($\mathbb{Q}$ 稠密性, Density of rationals)

- **陈述**: **假设** $a<b\in\mathbb{R}$; **结论** 存在有理数 $r$ 使 $a<r<b$.
- **证明**:
  1. 由 Archimedes, 取 $n\in\mathbb{N}$ 使 $n(b-a)>1$, 即 $1/n<b-a$.
  2. 再取整数 $m$ 使 $m-1\le na<m$ (Archimedes / 整数存在性).
  3. 则 $a<m/n$ 且 $m/n\le a+1/n<a+(b-a)=b$. 取 $r=m/n\in\mathbb{Q}$ 即可.
- **来源**: 同上 §5

### P4. 定理 4.8 ($\sqrt2$ 非有理)

- **陈述**: **结论** 无有理数 $x$ 满足 $x^2=2$.
- **证明**:
  1. 反证: 设 $x=p/q$, 其中 $p,q\in\mathbb{Z}$, $q>0$, $\gcd(p,q)=1$, 且 $p^2=2q^2$.
  2. 则 $p^2$ 为偶数, 故 $p$ 为偶数. 写 $p=2r$, 代入得 $4r^2=2q^2$, 即 $q^2=2r^2$, 故 $q$ 亦偶.
  3. 这与 $\gcd(p,q)=1$ 矛盾. 故无这样的有理数.
- **来源**: 同上 §5

### P5. 定理 4.9 ($\sqrt2$ 存在且无理)

- **陈述**: **结论** $x=\sup\{y\ge0:y^2<2\}$ 满足 $x^2=2$ 且 $x\notin\mathbb{Q}$.
- **证明**:
  1. 令 $S=\{y\ge0:y^2<2\}$. $S$ 非空有上界, 由完备性取 $x=\sup S$.
  2. 若 $x^2<2$: 可取充分小 $h>0$ 使 $(x+h)^2<2$, 则 $x+h\in S$, 与 $x=\sup S$ 矛盾.
  3. 若 $x^2>2$: 可取充分小 $h>0$ 使 $(x-h)^2>2$, 则 $x-h$ 也是 $S$ 的上界且 $<x$, 矛盾.
  4. 故 $x^2=2$. 由 P4 知 $x\notin\mathbb{Q}$.
- **来源**: 同上 §5

### P6. 定理 5.8 ($[0,1]$ 不可数)

- **陈述**: **结论** $[0,1]$ 不可数.
- **证明**:
  1. 反证: 设 $[0,1]=\{x_n\}_{n=1}^\infty$, 写小数 $x_n=0.a_{n1}a_{n2}\ldots$ (约定避开无限 $9$).
  2. 构造 $y=0.b_1b_2\ldots\in[0,1]$, 使每个 $b_k\neq a_{kk}$ (例如 $a_{kk}\neq 4$ 则取 $b_k=4$, 否则取 $5$).
  3. 则对一切 $n$, $y$ 与 $x_n$ 在第 $n$ 位不同, 故 $y\neq x_n$. 矛盾. 因此 $[0,1]$ 不可数.
- **来源**: 同上 §6

### P7. 定理 5.5 (嵌套区间性质, Nested Interval Property)

- **陈述**: **假设** 闭区间 $[a_n,b_n]$ 嵌套; **结论** $\bigcap_{n=1}^\infty[a_n,b_n]\ne\emptyset$.
- **证明**:
  1. 令 $A=\{a_n:n\in\mathbb{N}\}$. 嵌套蕴含每个 $b_m$ 是 $A$ 的上界, 故 $A$ 有上界. 取 $c=\sup A$.
  2. 对任意固定 $n$: 由上确界定义 $a_n\le c$; 又对一切 $m$, $a_m\le b_n$ (嵌套), 故 $c\le b_n$.
  3. 于是 $c\in[a_n,b_n]$ 对一切 $n$, 即交非空.
- **来源**: 同上 §6

### P8. 命题 1.5 域推论 ($0a=0$ 等)

- **陈述**: 在域 $F$ 中, $0a=0$, $-(-a)=a$, $(-a)(-b)=ab$.
- **证明**:
  1. $0a=(0+0)a=0a+0a$. 两边加 $-(0a)$ 得 $0a=0$.
  2. 由加法逆唯一性, $-(-a)=a$.
  3. $(-a)(-b)+(-a)b=(-a)((-b)+b)=(-a)\cdot 0=0$, 故 $(-a)(-b)$ 是 $(-a)b$ 的加法逆, 而 $(-a)b=-(ab)$, 其逆为 $ab$. 故 $(-a)(-b)=ab$.
- **来源**: 同上 §1

### P9. $\mathbb{Q}(i)$ 不可有序

- **陈述**: **结论** $\mathbb{Q}(i)$ (故 $\mathbb{C}$) 不能成为有序域.
- **证明**:
  1. 在任何有序域中, 若 $a\neq 0$ 则 $a^2>0$ (由有序公理).
  2. 取 $a=i$: $i\neq 0$ 却 $i^2=-1$. 若 $-1>0$ 则与 $1>0$ 及加法相容矛盾.
  3. 故 $\mathbb{Q}(i)$ (及 $\mathbb{C}$) 不能成为有序域.
- **来源**: 同上 §2

### P10. $\mathbb{Q}$ 不完备

- **陈述**: **假设** $S=\{x\in\mathbb{Q}:x^2<2\}$; **结论** $S$ 在 $\mathbb{Q}$ 中无上确界.
- **证明**:
  1. 反证: 设有理数 $u=\sup_{\mathbb{Q}} S$.
  2. 由 P4 不能有 $u^2=2$.
  3. 若 $u^2<2$: 可取充分小正有理 $h$ 使 $(u+h)^2<2$, 则 $u+h\in S$ 且 $>u$, 矛盾.
  4. 若 $u^2>2$: 可取充分小正有理 $h$ 使 $(u-h)^2>2$, 则 $u-h$ 仍是 $S$ 的有理上界且 $<u$, 矛盾.
  5. 故 $S$ 在 $\mathbb{Q}$ 中无上确界.
- **来源**: 同上 §4

## 练习题

### 1. 有理 cut

- **题目**: 对每个 $r\in\mathbb{Q}$, 证 $\hat r=\{q\in\mathbb{Q}:q<r\}$ 是 Dedekind cut.
- **思路**: 非空/非全; 向下封闭; 无最大元 (取 $(x+r)/2$).
- **来源**: A1 Q1(a) / `assignment/Assignment01 dedekind cuts 解答.md`

### 2. 非有理 cut ($\sqrt2$)

- **题目**: 给出一个不等于任何 $\hat r$ 的 cut.
- **思路**: $\alpha=\{q:q\le0\}\cup\{q>0,q^2<2\}$; 反证 $\alpha=\hat r$ 得 $r^2=2$.
- **来源**: A1 Q1(b)

### 3. cut 加法良定义

- **题目**: $\alpha+\beta=\{a+b:a\in\alpha,b\in\beta\}$ 仍是 cut.
- **思路**: 非空; $A+B\notin\alpha+\beta$; 向下封闭; 无最大元.
- **来源**: A1 Q2 (必交)

### 4. (Optional) 非负 cut 乘法

- **题目**: $\alpha,\beta\ge\hat0$ 时题面乘积仍是 cut.
- **思路**: 负有理兜底; 上界不在积中; 无最大元.
- **来源**: A1 Q3 / `assignment/Assignment01 dedekind cuts 解答.md`

### 5. $u=\sup S$ 为并 cut

- **题目**: 非空有上界 $S\subseteq\mathbb{R}'$, $u=\bigcup_{\alpha\in S}\alpha$. 证 $u=\sup S$.
- **思路**: $\alpha\subseteq u$; 任一上界 $v$ 含各 $\alpha$ 故 $u\subseteq v$.
- **来源**: A1 Q4 (必交)

### 6. $a<b+\varepsilon$ $\forall\varepsilon>0$

- **题目**: 证 $a\le b$.
- **思路**: 反证 $a>b$, $\varepsilon=(a-b)/2$.
- **来源**: Tut1 Q1 / `tut/Tut01 总结.md`

### 7. 求 sup/inf (三集合)

- **题目**: (i) $S_1=\{x\neq0:1/x>2\}$; (ii) $S_2=\{1/k+2/m+3/n:k,m,n\in\mathbb{N}\}$; (iii) $S_3=\{3^x:x\in\mathbb{Z}\}$. 求 sup/inf, 判 max/min.
- **思路**: (i) $(0,1/2)$, sup=$1/2$ 非 max, inf=$0$ 非 min; (ii) inf=sup min=6, sup=$+\infty$; (iii) inf=$0$ 非 min, sup=$+\infty$.
- **来源**: Tut1 Q2

### 8. $\inf A=\sup A$

- **题目**: 非空有界 $A$, $\inf A=\sup A$ $\Rightarrow$ $A$ 单点.
- **思路**: 若两不同元则区间长度正.
- **来源**: Tut1 Q3

### 9. 子集确界

- **题目**: $A\subseteq B$ 非空有界 $\Rightarrow$ $\inf B\le\inf A\le\sup A\le\sup B$.
- **思路**: 上/下界定义.
- **来源**: Tut1 Q4

### 10. $A+B$, $AB$ 的 sup

- **题目**: (a) $\sup(A+B)=\sup A+\sup B$? (b) $\sup(AB)=(\sup A)(\sup B)$? 判真假.
- **思路**: (a) 通常证真; (b) 对符号/负元取反例.
- **来源**: Tut1 Q5

### 11. 序列逼近 sup

- **题目**: $w$ 上界, 且 $\forall n\ \exists a_n\in A$, $w-1/n\le a_n$. 证 $w=\sup A$.
- **思路**: 定理 3.3, $\varepsilon=1/n$.
- **来源**: Tut1 Q6

### 12. sup 有理/无理对调例子

- **题目**: 无理集 sup 为有理; 有理集 sup 为无理, 各举一例.
- **思路**: 如 $\{q\in\mathbb{Q}:q^2<2\}$ 在 $\mathbb{R}$ 中 sup=$\sqrt2$.
- **来源**: Tut1 Q7

### 13. 根式无理性

- **题目**: (a) $\sqrt[m]{n}$ 整数或无理; (b) $\sqrt n+\sqrt{n+1}$ 无理; (c) $\sqrt{n+\sqrt n}$ 无理.
- **思路**: 反证平方; 既约分数.
- **来源**: Tut1 Q8

### 14. Bartle §2.1 Ex 4 — 幂等元 (idempotent)

- **题目**: 设 $a\in\mathbb{R}$ 满足 $a\cdot a=a$. 证明 $a=0$ 或 $a=1$.
- **解答**:
  1. 若 $a=0$ 则结论已成立. 以下设 $a\neq 0$.
  2. 由域公理 $a\neq0$ 有乘法逆 $1/a\in\mathbb{R}$. 在等式 $a\cdot a=a$ 两边左乘 $1/a$:
     $$
     \Bigl(\frac1a\Bigr)(a\cdot a)=\Bigl(\frac1a\Bigr)a=1 .
     $$
  3. 左边用结合律改写: $\bigl(\frac1a\cdot a\bigr)a=1\cdot a$. 而 $\frac1a\cdot a=1$, 故 $1\cdot a=1$, 即 $a=1$.
  4. 因此 $a=0$ 或 $a=1$. (注意只用了「非零元有逆」与结合律, 与序无关.)
- **来源**: `exercise/Exercise04 extra exercises bartle sec2 solutions.pdf` §2.1 Ex 4 (官方解答整理)

### 15. Bartle §2.1 Ex 5 — 乘积的逆 (inverse of a product)

- **题目**: 设 $a\neq0$ 且 $b\neq0$. 证明 $1/(ab)=(1/a)(1/b)$.
- **解答**:
  1. 由 $a\neq0$, $b\neq0$ 及「域中无零因子」得 $ab\neq0$, 故 $1/(ab)$ 存在.
  2. 直接验证 $(1/a)(1/b)$ 是 $ab$ 的乘法逆:
     $$
     (ab)\Bigl(\frac1a\cdot\frac1b\Bigr)=\Bigl(a\cdot\frac1a\Bigr)\Bigl(b\cdot\frac1b\Bigr)=1\cdot1=1 ,
     $$
     第一步用了交换律与结合律.
  3. 域中乘法逆唯一 (若 $x,x'$ 都为 $c$ 的逆, 则 $x=x(cx')=(xc)x'=x'$). 故 $(1/a)(1/b)=1/(ab)$.
- **来源**: 同上 §2.1 Ex 5

### 16. Bartle §2.1 Ex 12 — 负数相乘的符号 (sign of products of negatives)

- **题目**: 设 $0<a<b$ 且 $c<d<0$. 各举一例使 (i) $ac<bd$; (ii) $bd<ac$.
- **解答**:
  1. 取 $a=1$, $b=2$, $c=-4$, $d=-1$. 则 $0<1<2$ 且 $-4<-1<0$, 且 $ac=-4<-2=bd$, 故 (i) 成立.
  2. 取 $a=1$, $b=4$, $c=-2$, $d=-1$. 则 $0<1<4$ 且 $-2<-1<0$, 且 $ac=-2>-4=bd$, 即 $bd<ac$, 故 (ii) 成立.
  3. 结论: $a<b$ 且 $c<d<0$ 时 $ac$ 与 $bd$ 的大小无固定关系, 因为乘负数要反向、而 $a<b$ 又要正向, 两者竞争; 只有 $a,b>0$ 且 $c<d$ 时才能断言 $ac<bd$ (需 $c\ge0$).
- **来源**: 同上 §2.1 Ex 12

### 17. Bartle §2.1 Ex 13 — 平方和为零 (vanishing sum of squares)

- **题目**: 对 $a,b\in\mathbb{R}$, 证明 $a^2+b^2=0$ 当且仅当 $a=0$ 且 $b=0$.
- **解答**:
  1. ($\Leftarrow$) 若 $a=b=0$, 则 $a^2+b^2=0+0=0$.
  2. ($\Rightarrow$) 设 $a^2+b^2=0$. 任意实数 $x$ 满足 $x^2\ge0$, 故 $a^2\ge0$, $b^2\ge0$.
  3. 若 $a\neq0$, 由有序公理 (非零元平方为正) 得 $a^2>0$, 于是 $b^2=-a^2<0$, 与 $b^2\ge0$ 矛盾. 故 $a=0$.
  4. 代入得 $b^2=0-a^2=0$. 由 $b^2=0$ 且 $b\neq0$ 会给出 $b^2>0$ 的矛盾, 故 $b=0$.
  5. 于是 $a=b=0$.
- **来源**: 同上 §2.1 Ex 13

### 18. Bartle §2.3 Ex 5, 10, 11 — 确界计算与集合运算 (sup/inf computations)

- **题目**:
  - (5) 求下列集合的 $\inf$ 与 $\sup$ (若存在), 并说明是否取到:
    (a) $A=\{x\in\mathbb{R}:2x+5>0\}$; (b) $B=\{x\in\mathbb{R}:x+1\ge x^2\}$;
    (c) $C=\{x\in\mathbb{R}:x<1/x\}$; (d) $D=\{x\in\mathbb{R}:x^2-2x-5<0\}$.
  - (10) 设 $A,B\subseteq\mathbb{R}$ 有界. 证 $A\cup B$ 有界, 且 $\sup(A\cup B)=\sup\{\sup A,\sup B\}$.
  - (11) 设 $S$ 有界, $S_0\subseteq S$ 非空. 证 $\inf S\le\inf S_0\le\sup S_0\le\sup S$.
- **解答**:
  1. (5)(a) $2x+5>0\iff x>-5/2$, 故 $A=(-5/2,\infty)$. 因此 $\inf A=-5/2$ 且不取到 (开端点), $A$ 无上界故 $\sup A$ 不存在, 更无最大元.
  2. (5)(b) $x+1\ge x^2\iff x^2-x-1\le0$. 方程 $x^2-x-1=0$ 的根为 $x=(1\pm\sqrt5)/2$, 抛物线开口向上, 故
     $$
     B=\Bigl[\frac{1-\sqrt5}{2},\ \frac{1+\sqrt5}{2}\Bigr].
     $$
     于是 $\inf B=(1-\sqrt5)/2$, $\sup B=(1+\sqrt5)/2$, 两者都取到 (即 $B$ 有最小、最大元).
  3. (5)(c) 解 $x<1/x$. 若 $x>0$, 两边乘 $x$ 得 $x^2<1$, 即 $-1<x<1$, 与 $x>0$ 合并得 $0<x<1$. 若 $x<0$, 乘 $x$ 反向, 得 $x^2>1$, 即 $x>1$ 或 $x<-1$, 与 $x<0$ 合并得 $x<-1$. 故
     $$
     C=(-\infty,-1)\cup(0,1).
     $$
     $C$ 无下界故 $\inf C$ 不存在; $\sup C=1$ 且不取到 (注意 $C$ 不含 $x=1$, 也不含 $(1,\infty)$ 内任何点).
  4. (5)(d) $x^2-2x-5<0$ 的根为 $x=\dfrac{2\pm\sqrt{4+20}}{2}=1\pm\sqrt6$, 开口向上, 故 $D=(1-\sqrt6,1+\sqrt6)$. 于是 $\inf D=1-\sqrt6$, $\sup D=1+\sqrt6$, 两者都不取到.
  5. (10) 有界: 存在 $M_1,M_2>0$ 使 $|x|\le M_1$ ($x\in A$), $|x|\le M_2$ ($x\in B$). 令 $M=\max\{M_1,M_2\}$. 若 $x\in A\cup B$, 则 $x\in A$ 给出 $|x|\le M_1\le M$, $x\in B$ 给出 $|x|\le M_2\le M$; 故 $A\cup B$ 有界.
  6. (10) 设 $A,B$ 非空, $u=\sup A$, $v=\sup B$, $w=\max\{u,v\}$. 上界性: $x\in A\cup B\Rightarrow x\le u\le w$ 或 $x\le v\le w$, 故 $x\le w$.
  7. (10) 最小性: 设 $w'<w$. 不妨 $w=u$ (另一情形对称). 由 $w'<u=\sup A$, $w'$ 不是 $A$ 的上界, 故存在 $a\in A$ 使 $a>w'$; 而 $a\in A\cup B$, 故 $w'$ 也不是 $A\cup B$ 的上界. 因此 $w=\sup(A\cup B)$.
  8. (11) $S_0\subseteq S$ 且 $S$ 有界, 故 $S_0$ 有界; $S_0$ 非空, 故 $\inf S_0,\sup S_0$ 存在, 且任取 $x_0\in S_0$ 得 $\inf S_0\le x_0\le\sup S_0$, 即 $\inf S_0\le\sup S_0$.
  9. (11) $\inf S\le\inf S_0$: $\inf S$ 是 $S$ 的下界, 故也是 $S_0$ 的下界; 而 $\inf S_0$ 是 $S_0$ 的最大下界, 故 $\inf S\le\inf S_0$.
  10. (11) $\sup S_0\le\sup S$: 同理, $\sup S$ 是 $S_0$ 的上界, 而 $\sup S_0$ 是最小上界, 故 $\sup S_0\le\sup S$. 三式合并即得.
- **来源**: 同上 §2.3 Ex 5, 10, 11

### 19. Bartle §2.4 Ex 2, 4, 19 — 确界的应用 (applications of supremum)

- **题目**:
  - (2) 设 $S=\{1/n-1/m:n,m\in\mathbb{N}\}$. 求 $\inf S$ 与 $\sup S$.
  - (4) 设 $S$ 非空有界, $aS=\{as:s\in S\}$, $bS=\{bs:s\in S\}$. 证 (a) $a>0$ 时 $\inf(aS)=a\inf S$, $\sup(aS)=a\sup S$; (b) $b<0$ 时 $\inf(bS)=b\sup S$, $\sup(bS)=b\inf S$.
  - (19) 设 $u>0$, $x<y$. 证存在有理数 $r$ 使 $x<ru<y$ (即 $\{ru:r\in\mathbb{Q}\}$ 在 $\mathbb{R}$ 中稠密).
- **解答**:
  1. (2) 断言 $\sup S=1$. 对一切 $n,m$ 有 $1/n\le1$ 且 $1/m>0$, 故 $1/n-1/m<1$, 即 $1$ 是上界. 任给 $\varepsilon>0$, 由 Archimedes 取 $m$ 使 $1/m<\varepsilon$, 取 $n=1$, 则 $1-1/m>1-\varepsilon$; 故任何小于 $1$ 的数都不是上界, $\sup S=1$.
  2. (2) $1$ 不取到 (因 $1/m>0$ 恒成立, 差恒严格小于 $1$). 由对称性 (交换 $n,m$ 的角色) 同理 $\inf S=-1$, 也不取到.
  3. (4) 记 $u=\sup S$, $w=\inf S$ (均存在). (a) 上界: $s\le u\Rightarrow as\le au$ ($a>0$), 故 $au$ 是 $aS$ 的上界. 最小性: 若 $v<au$, 则 $v/a<u=\sup S$, 故存在 $s\in S$ 使 $s>v/a$, 乘 $a>0$ 得 $as>v$; 故 $v$ 不是上界. 于是 $\sup(aS)=a\sup S$.
  4. (4)(a) 同理 $s\ge w\Rightarrow as\ge aw$, 故 $aw$ 是下界; 若 $v>aw$ 则 $v/a>w=\inf S$, 存在 $s<v/a$, 从而 $as<v$; 故 $\inf(aS)=a\inf S$.
  5. (4)(b) $s\le u$ 且 $b<0$ 给出 $bs\ge bu$, 故 $bu$ 是 $bS$ 的下界. 若 $v>bu$, 因 $b<0$ 除法反向, $v/b<u=\sup S$, 故存在 $s\in S$ 使 $s>v/b$, 乘 $b<0$ 反向得 $bs<v$; 故 $v$ 不是下界. 于是 $\inf(bS)=b\sup S$.
  6. (4)(b) 同理 $s\ge w\Rightarrow bs\le bw$, 故 $bw$ 是上界; 若 $v<bw$ 则 $v/b>w=\inf S$, 存在 $s<v/b$, 乘 $b<0$ 得 $bs>v$; 故 $\sup(bS)=b\inf S$. (要点: 乘负数把「上界」与「下界」互换.)
  7. (19) 由 $u>0$ 与 $x<y$, 除以 $u$ 保号, 得 $x/u<y/u$. 由 $\mathbb{Q}$ 在 $\mathbb{R}$ 中稠密 (推论 4.6), 存在 $r\in\mathbb{Q}$ 使 $x/u<r<y/u$. 再乘 $u>0$ 得 $x<ru<y$.
  8. (19) 特别地取 $u=\sqrt2$ 即得: 任意开区间内含形如 $r\sqrt2$ ($r\in\mathbb{Q}$, $r\neq0$) 的无理数, 这是 $\mathbb{R}\setminus\mathbb{Q}$ 稠密的另一种证法.
- **来源**: 同上 §2.4 Ex 2, 4, 19

### 20. 练习 1.2 唯一性

- **题目**: 用公理证 $0,1,-a,1/a$ 唯一.
- **思路**: 设两个单位元相等.
- **来源**: Lec Ch1 §1

### 21. 练习 1.7

- **题目**: $a^2>0$, $0<1$, $0<a\Rightarrow0<a^{-1}$, $1+1\ne0$; (g) $0<a,b\Rightarrow(a<b\iff a^2<b^2)$.
- **思路**: 三分性; $(b-a)(b+a)$.
- **来源**: Lec Ch1 §2

### 22. $\mathbb{Q}(i)$ 不可有序

- **题目**: 证 $\mathbb{Q}(i)$ (或 $\mathbb{C}$) 不能有序域.
- **思路**: $i^2=-1>0$ 矛盾.
- **来源**: Lec Ch1 Ex 1.10

### 23. $\mathbb{Q}$ 中无 max 例

- **题目**: $S=\{x\in\mathbb{Q}:0\le x<8\}$ 是否有 max?
- **思路**: 有上界无最大元.
- **来源**: Lec Ch1 §3

### 24. $\mathbb{Q}$ 不完备

- **题目**: $S=\{x\in\mathbb{Q}:x^2<2\}$ 在 $\mathbb{Q}$ 中无上确界.
- **思路**: 假设有理 sup 导致 $u^2=2$ 或逼近矛盾.
- **来源**: Lec Ch1 §4

### 25. $\sqrt2$ 存在且无理

- **题目**: 无有理 $x^2=2$; $x=\sup\{y\ge0:y^2<2\}$ 满足 $x^2=2$.
- **思路**: 既约分数; 完备性 + $h$ 构造.
- **来源**: Lec Ch1 定理 4.8–4.9

### 26. 可数性

- **题目**: $\mathbb{Z},\mathbb{N}^2,\mathbb{Q}$ 可数; $[0,1]$ 不可数; 无理不可数.
- **思路**: 对角枚举; Cantor 对角线.
- **来源**: Lec Ch1 §6

### 27. 嵌套区间

- **题目**: 闭区间套, 证交非空.
- **思路**: $c=\sup a_n\in\bigcap$.
- **来源**: Lec Ch1 定理 5.5

### 28. Exercise 1.7(g) 正数条件

- **题目**: 说明 $a<b\iff a^2<b^2$ 需 $a,b>0$.
- **思路**: 反例: $-2<-1$ 但 $4>1$.
- **来源**: Lec Ch1 易错点

### 29. Bartle §2.5 Ex 2 — 有界 $\iff$ 含于某闭有界区间

- **题目**: 设 $S\subseteq\mathbb{R}$ 非空. 证明 $S$ 有界当且仅当存在闭有界区间 $I$ 使 $S\subseteq I$.
- **解答**:
  1. ($\Rightarrow$) 设 $S$ 有界. 因 $S$ 非空有界, 由完备性 $m:=\inf S$ 与 $M:=\sup S$ 都是实数. 令 $I=[m,M]$, 这是闭有界区间.
  2. 对任意 $s\in S$ 有 $m\le s\le M$, 即 $s\in I$. 故 $S\subseteq I$.
  3. ($\Leftarrow$) 设 $S\subseteq I=[a,b]$ ($I$ 闭有界). 则每个 $s\in S$ 满足 $a\le s\le b$, 即 $b$ 是上界、$a$ 是下界, 故 $S$ 有界.
- **来源**: `exercise/Exercise04 extra exercises bartle sec2 solutions.pdf` §2.5 Ex 2

### 30. Bartle §2.5 Ex 3 — 最小包含区间 $I_S$

- **题目**: 设 $S\subseteq\mathbb{R}$ 非空有界, $I_S:=[\inf S,\sup S]$. 证 $S\subseteq I_S$; 且若 $J$ 是任一包含 $S$ 的闭有界区间, 则 $I_S\subseteq J$.
- **解答**:
  1. 任取 $s\in S$. 由于 $\inf S$ 是 $S$ 的下界、$\sup S$ 是 $S$ 的上界, 有 $\inf S\le s\le\sup S$, 即 $s\in I_S$. 故 $S\subseteq I_S$.
  2. 设 $J=[c,d]$ 为闭有界区间且 $S\subseteq J$. 则每个 $s\in S$ 满足 $c\le s\le d$.
  3. 于是 $c$ 是 $S$ 的下界, 而 $\inf S$ 是最大下界, 故 $c\le\inf S$; 同理 $d$ 是上界, 故 $\sup S\le d$.
  4. 合并得 $c\le\inf S\le\sup S\le d$, 即 $[\inf S,\sup S]\subseteq[c,d]$, 也就是 $I_S\subseteq J$. 故 $I_S$ 是包含 $S$ 的**最小**闭有界区间.
- **来源**: 同上 §2.5 Ex 3

### 31. Test 1 (Fall 2026) MCQ 4 — 无理数稠密 / $\mathbb{F}_2$ 不可序 / 平方根

- **题目**: 判断下列陈述 (多选题, 选项 A–H 为「只有 (I)/(II)/(III) 正确」等的组合):
  (I) 任意两个无理数 $a<b$, 存在无理数 $x$ 使 $a<x<b$;
  (II) 两个元素的域是有序域;
  (III) 任意有序域 $F$ 中, 每个正元素都有平方根 (即 $\forall a>0\ \exists b\in F$: $b^2=a$).
- **解答**:
  1. (I) 真. 先由 $\mathbb{Q}$ 稠密取有理数 $r$ 使 $a<r<b$. 则 $b-r>0$ 是有理数, 故 $(b-r)/\sqrt2$ 是无理数, 且 $0<(b-r)/\sqrt2<b-r$ (因 $1/\sqrt2<1$). 令 $x:=r+(b-r)/\sqrt2$, 则 $x$ 为「有理 $+$ 无理」故无理, 且 $r<x<r+(b-r)=b$, 从而 $a<x<b$.
  2. (II) 假. 设 $F=\{0,1\}$ 且 $1+1=0$. 在任何有序域中 $1>0$ (由 $1=1^2>0$ 或由 $1\neq0$ 与三分性), 再由 (O4) 加 $1$ 得 $1+1>1+0=1>0$, 故 $1+1\neq0$, 与 $1+1=0$ 矛盾. 故 $\mathbb{F}_2$ 不能成为有序域.
  3. (III) 假. 取 $F=\mathbb{Q}$ (通常序), 它是有序域; $a=2>0$ 但无 $b\in\mathbb{Q}$ 使 $b^2=2$ (P4: $\sqrt2\notin\mathbb{Q}$). 「正元素有平方根」是完备性 (或实闭性) 的性质, 不是有序公理的推论.
  4. 结论: 只有 (I) 正确, 选 **A**. (官方答案: 4 → A.)
- **来源**: `test&quiz/Test03 Test1 version A.pdf` Q4 / `test&quiz/Test03 Test1 version A sol.pdf` (答案 A)

### 32. Test 1 (Fall 2026) MCQ 5 — sup 与单调收敛

- **题目**: 判断:
  (I) 集合 $\Bigl\{\dfrac{n+3}{2n^2+1}:n\in\mathbb{N}\Bigr\}$ 的上确界为 $\dfrac12$;
  (II) 设 $(x_n)$ 递增且收敛, 则 $\lim\limits_{n\to\infty}x_n=\sup\{x_n:n\in\mathbb{N}\}$;
  (III) 设 $A,B$ 非空有界, $A+\sqrt2B=\{a+\sqrt2b:a\in A,\,b\in B\}$, 则 $\sup(A+\sqrt2B)=\sup A+\sqrt2\sup B$.
- **解答**:
  1. (I) 假. 记 $a_n=\dfrac{n+3}{2n^2+1}$. 则 $a_1=4/3$, $a_2=5/9$, $a_3=6/19$. 对 $n\ge3$ 有
     $$
     \frac{n+3}{2n^2+1}<\frac12\iff 2n+6<2n^2+1\iff 2n^2-2n-5>0,
     $$
     而 $n\ge3$ 时 $2n^2-2n-5\ge18-6-5=7>0$, 故 $a_n<1/2$ 对 $n\ge3$. 因此 $\sup\{a_n\}=\max\{4/3,\,5/9\}=4/3\neq1/2$. ($4/3$ 在 $n=1$ 取到.)
  2. (II) 真. 令 $s=\sup\{x_n\}$ (递增且有界, 故 $s$ 有限). 任给 $\varepsilon>0$, 由上确界判别法存在 $N$ 使 $x_N>s-\varepsilon$. 由递增, $n>N$ 时 $s-\varepsilon<x_n\le s$, 即 $|x_n-s|<\varepsilon$. 故 $x_n\to s$. 这正是 MCT 证明中的一步 (题集02 P4).
  3. (III) 真. 记 $C=\{\sqrt2b:b\in B\}$. 由 $b\mapsto\sqrt2 b$ 保序 ($\sqrt2>0$) 得 $\sup C=\sqrt2\sup B$ (题集01 第 19 题 (4)(a) 的结论). 再由 $\sup(A+C)=\sup A+\sup C$ (对非空有界集, 两边夹: $a+c\le\sup A+\sup C$ 给出上界, 取逼近序列给出最小性), 得 $\sup(A+\sqrt2B)=\sup A+\sqrt2\sup B$.
  4. 结论: (I) 假, (II)(III) 真, 选 **F**. (官方答案: 5 → F.)
- **来源**: `test&quiz/Test03 Test1 version A.pdf` Q5 / `test&quiz/Test03 Test1 version A sol.pdf` (答案 F)
