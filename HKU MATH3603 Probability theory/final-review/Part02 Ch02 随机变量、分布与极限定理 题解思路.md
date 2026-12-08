# Part02 Ch02 随机变量、分布与极限定理 题解思路

> 生成: final-review skill | 课程: MATH3603 | 单元: Part02 (Ch02 Random Variables, Distributions, and Limit Theorems) | 源: `tut/Tut03.pdf`–`Tut06.pdf` (+ sol), `assignment/Homework02.pdf` + official solution, `assignment/Homework03.pdf` Q1–Q3 + official solution, `test&quiz/Test01 past paper.pdf` Q2–Q3 (与 `docs/archives/previous/test&quiz/Test01.pdf` 同一文件, md5 相同), `docs/archives/previous/test&quiz/Test01 with solution.pdf` Q1/Q2/Q6, `test&quiz/Quiz01 备考 往年Test01.md` + `Quiz01 往年Test01 解答.md`, `Lec/Lec02 probability theory lecture notes Ch02 讲义.md` 的 Ex 2.x, `final-review/PP01 2019-12-09 Final 中文解析.md` Q1–Q3
> 最后更新: 2026-12-06
> 覆盖: 技巧 / 题型 A1–A17 (每个配一道完整例题) + 证明 P1–P14; 附录逐题索引
> 考试范围: Ch1–Ch4; Ch5 Poisson 过程 `[范围外]`
> 性质说明: 本文是**技巧库 + 完整例题集**: 每个 A 条目 = 一个可迁移技巧 + 一道完整例题 (题目原文 / 中文翻译 / 逐步解析 / 为什么用这个技巧), 可以照着写进答卷; 同型题只在「变体」登记题号与一句话差异. 需要其余同型题的官方解答时看 `tut/* sol.pdf`, `assignment/Homework0* official solution.pdf`, 或 [PP01 2019-12-09 Final 中文解析](<PP01 2019-12-09 Final 中文解析.md>)

**编号约定**: `A{k}` = 一个技巧 / 题型条目, 每条 = 识别信号 + 技巧要点 + 核心步骤 + 一道完整例题; 同型题全部进 `变体`, 不重复解答. `P{k}` = 证明 archetype. `§1 D{n}` / `§2 T{n}` / `§3 A–C 表` 指配套文档 [Part02 Ch02 随机变量、分布与极限定理 知识点](<Part02 Ch02 随机变量、分布与极限定理 知识点.md>) 的定义 / 定理编号与必背公式表 (该文档已不设技巧节, 原 K1–K12 全部并入本文 §1 的 A1–A17, 对照见附录 B). `Def 2.x.y` / `Prop 2.x.y` / `Thm 2.x.y` / `Ex 2.x.y` 是源 PDF 原文编号. 源题 ID 统一写成 `Tut03 Q1` / `HW02 Q4` / `Test01 Q2(i)` / `Ex 2.6.7` 形式; `Test01(sol)` 指 `docs/archives/previous/test&quiz/Test01 with solution.pdf`.

**为什么按 archetype 而不是按题号**: 本章在 final 的出题结构极其稳定 —— **一个联合密度或一个计数 + 若干小问**, 小问之间只换工具不换模型. 把 46 道源题压成 17 + 14 个套路后, 考场上要做的事只有一件: 认出这一问属于哪个 archetype, 然后照完整例题的第一步动笔.

---

## 0. 使用方法

### 0.1 三条读法

1. **先看识别信号, 再限时做完整例题**. 每个 A{k} 的「完整例题」是唯一需要完整手算到答案的题, 含题目原文、中文翻译、逐步解析与「为什么用这个技巧」, 可当答卷模板; 变体只扫题号与关键第一步, 用于确认「我认得出它」.
2. **证明题只走 `P{k}`**. 若某定理在讲义给了证明 (Prop 2.1.7 / 2.2.7 / 2.3.4 / 2.3.8 / 2.3.9 / 2.4.5 / 2.4.8 / 2.6.4 / 2.7.2 / 2.8.1 / 2.8.2 / 2.8.4 / 2.8.7), 按 P{k} 的「关键步骤」复述即可; 讲义只给 sketch 的标了「sketch」.
3. **组合题先拆成 2–3 个 archetype**. 本章没有一道真题只用一个工具, 见 §0.4.

### 0.2 题干信号 → archetype 速查

| 题干出现 | 先想 | 去 |
|---|---|---|
| 给 $F(x)$ / $f(x)$ / $p(k)$, 问 "is it a valid ..." | 三载体互查 (非降 / 归一 / 右连续) | A1 |
| $f(x)=c\,h(x)$, 求 $c$、$P(a<X<b)$、$E$、$\mathrm{Var}$ | 分段积分的归一化 | A2 |
| "find the distribution / density of $g(X)$", $g$ 非单调; $\lvert\cdot\rvert$, $X(1-X)$, $XY$, $Z^2$ | 先写 $F_Y$, 事件化区间, 再求导 | A3 |
| 只要 $E[g(X)]$, 不求分布 | LOTUS | A4 |
| 点名分布族, 要 $E$、$\mathrm{Var}$ 或反解 $n$ | 矩表 + 线性性 + 独立可加 | A5 |
| "expected number of ...", "score", 计数 | 指示变量之和 + 线性性 | A6 |
| 同上的**方差**, 或 "number of pairs" | 二阶矩 / 协方差展开 | A7 |
| 给 $f(x,y)$ / $p(x,y)$, 求常数、边缘、事件概率 | 画 support, 切片 | A8 |
| "are they independent?", "find $\mathrm{Cov}$", 求 $\mathrm{Var}(X+Y)$ | 协方差双线性 + 不相关判据 | A9 |
| "distribution of $X+Y$", 独立和的 PMF / PDF | 卷积 (限由 support 定) | A10 |
| MGF, "show $Z\sim$ ...", 和的分布 | 乘积 + 唯一性识别 | A11 |
| "use Chebyshev", "estimate", "how large $n$" | Markov / Chebyshev + 事件包含 | A12 |
| "approximately", $n$ 大, $\sum X_i$ 的超尾概率 | 标准化 + $\Phi$ | A13 |
| coupon, "collect all types", "distinct types", occupancy | 指示 (种类数) / 几何分段 (集齐) / 容斥 | A14 |
| 文字场景要你**选分布**: "until the $r$-th success", "rare events" | 建模判据表 | A15 |
| $\min$, $\max$, "both", "at least one", $(\min,\max)$ 联合 | 尾部事件 + 次序统计量 | A16 |
| "generate random numbers from $F$", "prove $F^{-1}(U)$ has the same distribution" | 广义逆 + 等价式 $F^{-1}(u)\le x\iff u\le F(x)$ | A17 |

### 0.3 与知识点文档、Ch3/Ch4 的分工

| 内容 | 本文 | 主文档 |
|---|---|---|
| CDF / PMF / PDF、分布族、LOTUS、方差、协方差、卷积、min/max、MGF、Markov / Chebyshev / WLLN / CLT、逆变换采样 | A1–A17, P1–P14 | 本文 + 知识点 Ch2 |
| 条件密度、条件期望、全期望 / 全方差、Jacobian 与二维变换 | 只作 cross-ref (涉及 PP01 Q1(f)、HW03 Q3(ii)–(iv)、Test01-with-sol Q4/Q6) | **Part03** |
| 事件独立性、条件概率、容斥的证明 | 只引用 (Tut03 Q3 的容斥、Test01 Q1) | **Part01** |
| 分支过程、Markov 链 | 不涉及 | **Part04** |

### 0.4 真题都是组合题: 先拆再写

| 真题 | 拆成 | 备注 |
|---|---|---|
| PP01 Q1 | A16 (min/max) → A8 (联合密度 / 面积) → A1 (求导得 PDF); (f) 交 Part03 | 一图定全题: $(X,Y)$ 在三角形上密度 2 |
| PP01 Q2 | A6 (a) → A15 (b)(c) → A7 (d) → A12 (e) → A14 (f) | 20 分, 全在 Ch2 |
| PP01 Q3 | A15 + A8 (a) → Part03 (b) | multinomial + 单纯形先验 |
| Test01 Q2 | A3 (i)(ii) → A4 (iii) | 断棍, 纯 Ch2 |
| Test01 Q3 | A6 + A7 | 指示变量 + 二阶矩, 不用 §2.6 |
| HW02 Q4 | A6 + A7 | 生日, 与 PP01 Q2(d) 同构 |
| Test01(sol) Q2 | A13 (+ P8 的 CLT 陈述) | 10 个均匀之和, CLT 近似 |

---

## 1. 技巧与题型 (每个技巧一道完整例题)

### A1. 载体识别: c.d.f. / p.m.f. / p.d.f. 三选一 (identify the carrier)

- **技巧要点**: 题面只给 "distribution function $F$" / "density $f$" / "mass function $p$", 或给一张分段函数 / 一张表时用. 先按 support 的形状判载体 (有限 / 可数点集 ⇒ 离散, 区间 ⇒ 连续), 再走各自的合法性检查: 给 $f$ 就查 $f\ge0$ 且 $\int f=1$ 并积分出 $F$; 给 $F$ 就查非降、两端极限、右连续并求导出 $f$; 给 $p$ 就查 $p\ge0$ 且 $\sum p=1$ 并累加成阶梯. 定常数与求 CDF 用的是同一个积分, 一次算完.
- **识别信号**: 题目给 "distribution function $F$" / "density $f$" / "mass function $p$", 或给一张分段函数 / 一张表; 问 "is it a valid c.d.f./density", "find the c.d.f.", "find $P(a<X\le b)$".
- **第一步**: 看 **support** 的形状 —— 有限 / 可数点集 ⇒ 离散 (用 $p$); 区间 ⇒ 连续 (用 $f$); 只给 $F$ 则两者都可能.
- **核心步骤**:
  1. 若给 $F$: 查 (i) 非降, (ii) $F(-\infty)=0$, $F(+\infty)=1$, (iii) **右连续**; 跳跃高度 $=P(X=x)$; 可微处 $F'=f$.
  2. 若给 $f$: 查 $f\ge0$ 且 $\int f=1$; 积分得 $F$; 区间概率 $=\int_{[a,b]}f$ (端点无影响).
  3. 若给 $p$: 查 $p\ge0$ 且 $\sum p=1$; 累加得阶梯 $F$.
  4. 换算只用三条: $P(a<X\le b)=F(b)-F(a)$; $P(X=x)=F(x)-F(x-)$; $F'_+=f$ (可微处).
- **完整例题** (`Test01(sol) Q1(a)(b)`):
  - **题目** (原文): "1. Let the probability density function of $X$ be given by
    $$f(x)=\begin{cases}c(1-x^2),&-1<x<1,\\0,&\text{otherwise.}\end{cases}$$
    (a) What is the value of $c$? (b) What is the cumulative distibution function of $X$?"
  - **中文翻译**: "设 $X$ 的概率密度函数由上式给出. (a) $c$ 的值是多少? (b) $X$ 的累积分布函数是什么?"
  - **解析**:
    1. 先看 support: 密度只在 $(-1,1)$ 上非零, 且该区间上 $1-x^2>0$; 要 $f\ge0$ 就必须 $c>0$. 这是第一个检查, 它保证后面归一化不会给出负的 $c$.
    2. 归一化定 $c$: 密度必须积分为 1,
       $$\int_{-1}^{1}c(1-x^2)\,dx=c\Bigl[x-\frac{x^3}{3}\Bigr]_{-1}^{1}=c\Bigl[\Bigl(1-\frac13\Bigr)-\Bigl(-1+\frac13\Bigr)\Bigr]=c\cdot\frac43 .$$
       令其 $=1$, 得 $c=\frac34$, 与 $c>0$ 相容.
    3. 由 $F(x)=\int_{-\infty}^{x}f(y)\,dy$ 分三段积分. 当 $x\le-1$ 时被积函数为 0, 故 $F(x)=0$. 当 $-1<x<1$ 时
       $$F(x)=\int_{-1}^{x}\frac34(1-y^2)\,dy=\frac34\Bigl[y-\frac{y^3}{3}\Bigr]_{-1}^{x}=\frac34\Bigl(x-\frac{x^3}{3}+\frac23\Bigr)=\frac{3x-x^3+2}{4}.$$
       当 $x\ge1$ 时把整块 support 积完, $F(x)=1$.
    4. 写出完整分段:
       $$F(x)=\begin{cases}0,&x\le-1,\\[2pt] \dfrac{3x-x^3+2}{4},&-1<x<1,\\[6pt] 1,&x\ge1.\end{cases}$$
    5. 四查 (这就是 A1 的收尾): (i) 非降 —— 在 $(-1,1)$ 上 $F'=\frac34(1-x^2)\ge0$; (ii) 两端 $F(-1)=(-3+1+2)/4=0$, $F(1)=(3-1+2)/4=1$; (iii) 右连续 —— 在 $x=-1$ 处 $F(-1)=0=F(-1+)$, 在 $x=1$ 处 $F(1)=1=F(1+)$; (iv) 可微处 $F'=f$, 与题给密度一致.
    - 答案: (a) $\boxed{c=\dfrac34}$; (b) $\boxed{F(x)=\begin{cases}0,&x\le-1,\\ \dfrac{3x-x^3+2}{4},&-1<x<1,\\ 1,&x\ge1.\end{cases}}$
  - **为什么用这个技巧**: 题目只给密度的函数形式与 support, 却同时问常数与 CDF —— 这正好是「载体识别」的两步: 归一化给常数, 同一次积分给 CDF. 若把 $f(x)$ 当成 $P(X=x)$, 或漏掉 support 外的两段常数, (b) 必错.
- **变体**:
  - `HW02 Q1` ($X=2H-n$ 的取值与 PMF — 先定 support 再列 PMF), `Ex 2.1.8` (阶梯 $F$), `Ex 2.1.3` / `Ex 2.1.5` (PMF), `PP01 Q1(a)` ($\mathrm{Unif}(0,1)$ 的 $F$), `HW02 Q5(i)` (定 $C$ 时同时用到 $f\ge0$ 与归一).
  - `HW02 Q2(a)(b)` 走同一条「归一化 + 积分」路线, 但整题考的是「定常数 + 区间概率 + 矩」, 见 A2; `Test01(sol) Q1(a)` 单独看就是 A2 的第一步.
- **易错**:
  - 分段点归属写错, 破坏右连续; 标准写法是每段左闭右开, 最后一段 $x\ge$ 端点.
  - 把 $f(x)$ 当 $P(X=x)$; 密度可以 $>1$ (如 $\mathrm{Unif}[0,1/2]$ 的密度 2).
  - 只验非降不验右连续 —— 两者独立, 缺一不可 (`§2 T1` 的反例).
  - 忘记检查 $f\ge0$: 若归一化给出的 $c<0$, 该 $f$ 根本不是密度.
  - 积分限用错 (support 外密度为 0, 上限不能一律代 $+\infty$).
- **关联**: `§1 D1–D3, D10`; `§2 T1, T3`.

### A2. 定常数 + 区间概率 + 矩 (normalize, then integrate)

- **技巧要点**: 题面为 $f(x)=c\,h(x)$ 在某个区域, 三连问「求 $c$ → 求 $P(a<X<b)$ → 求 $E$ / $\mathrm{Var}$」时用. 先画 support 并确认 $h\ge0$ (否则 $c<0$, 不是密度), 用 $\int_{\text{support}}h=1/c$ 定出 $c$; 之后区间概率与 $E[X^k]$ 全部是同一个 $f$ 在 support 上的积分, 最后用 $\mathrm{Var}=E[X^2]-(EX)^2$ 收尾. 三步共用同一个 $f$, 不要重新定常数.
- **识别信号**: $f(x)=c\,h(x)$ 在某个区域, 三连问: 求 $c$ → 求 $P(a<X<b)$ → 求 $E$ / $\mathrm{Var}$.
- **第一步**: 画 support; 把 $\int_{\text{support}}f=1$ 写成分段积分; 顺手确认 $h\ge0$ 在 support 上 (否则 $c<0$, 不是密度).
- **核心步骤**:
  1. 解 $\int_{\text{support}}h=1/c$ 得 $c$.
  2. 区间概率 $=\int_{[a,b]\cap\text{support}}f$ (端点开放不影响).
  3. $E[X]=\int xf$, $E[X^2]=\int x^2f$, $\mathrm{Var}=E[X^2]-(EX)^2$ (`§2 T8`).
- **完整例题** (`HW02 Q2(a)(b)(c)`):
  - **题目** (原文): "2. Let the probability density of $X$ be given by $f(x)=c(4x-2x^2)$ for $0<x<2$, and 0 otherwise. (a) What is the value of $c$? (b) Compute $P(1/2<X<3/2)$ (c) Compute $E(X)$ and $\mathrm{Var}(X)$."
  - **中文翻译**: "设 $X$ 的概率密度为: 当 $0<x<2$ 时 $f(x)=c(4x-2x^2)$, 其余情形为 0. (a) $c$ 的值是多少? (b) 计算 $P(1/2<X<3/2)$. (c) 计算 $E(X)$ 与 $\mathrm{Var}(X)$."
  - **解析**:
    1. 先因式分解 support 上的部分: $4x-2x^2=2x(2-x)$. 当 $0<x<2$ 时 $x>0$ 且 $2-x>0$, 故 $h\ge0$; 于是由 $f\ge0$ 得 $c>0$, 归一化不会出问题.
    2. 归一化:
       $$\int_0^2(4x-2x^2)\,dx=\Bigl[2x^2-\frac{2x^3}{3}\Bigr]_0^2=8-\frac{16}{3}=\frac83,\qquad c\cdot\frac83=1\ \Rightarrow\ c=\frac38 .$$
    3. 区间概率: $[1/2,3/2]$ 完整落在 support $(0,2)$ 内, 直接积:
       $$P\Bigl(\frac12<X<\frac32\Bigr)=\frac38\int_{1/2}^{3/2}(4x-2x^2)\,dx=\frac38\Bigl[2x^2-\frac{2x^3}{3}\Bigr]_{1/2}^{3/2}.$$
       上端 $x=\frac32$: $2\cdot\frac94-\frac23\cdot\frac{27}{8}=\frac92-\frac94=\frac94$; 下端 $x=\frac12$: $2\cdot\frac14-\frac23\cdot\frac18=\frac12-\frac1{12}=\frac5{12}$. 相减得 $\frac94-\frac5{12}=\frac{22}{12}=\frac{11}{6}$, 故
       $$P\Bigl(\frac12<X<\frac32\Bigr)=\frac38\cdot\frac{11}{6}=\frac{33}{48}=\frac{11}{16}=0.6875 .$$
    4. 一阶矩 (LOTUS, `§2 T7`):
       $$E[X]=\frac38\int_0^2x(4x-2x^2)\,dx=\frac38\int_0^2(4x^2-2x^3)\,dx=\frac38\Bigl[\frac{4x^3}{3}-\frac{x^4}{2}\Bigr]_0^2=\frac38\Bigl(\frac{32}{3}-8\Bigr)=\frac38\cdot\frac83=1 .$$
       与密度关于 $x=1$ 对称 (因 $4x-2x^2=2x(2-x)$ 在 $x\mapsto2-x$ 下不变) 一致.
    5. 二阶矩:
       $$E[X^2]=\frac38\int_0^2x^2(4x-2x^2)\,dx=\frac38\int_0^2(4x^3-2x^4)\,dx=\frac38\Bigl[x^4-\frac{2x^5}{5}\Bigr]_0^2=\frac38\Bigl(16-\frac{64}{5}\Bigr)=\frac38\cdot\frac{16}{5}=\frac65 .$$
    6. 方差:
       $$\mathrm{Var}(X)=E[X^2]-(EX)^2=\frac65-1^2=\frac15 .$$
       自查: $\mathrm{Var}>0$, 且 $X\in(0,2)$ 故 $\mathrm{Var}\le\frac{(2-0)^2}{4}=1$, 数值合理.
    - 答案: (a) $\boxed{c=\dfrac38}$; (b) $\boxed{\dfrac{11}{16}}$; (c) $\boxed{E[X]=1,\ \mathrm{Var}(X)=\dfrac15}$
  - **为什么用这个技巧**: 常数只能由「密度积分为 1」定出; 定出之后, 区间概率与两个矩都是同一个 $f$ 的不同被积函数. 把三步串成一次积分流程, 既不会重复定常数, 也不会在 $\mathrm{Var}$ 处把 $(EX)^2$ 与 $E[X^2]$ 混掉.
- **变体**:
  - `Test01(sol) Q1(a)` ($c=3/4$), `HW02 Q5(i)` (圆盘 $C=1/\pi$), `Tut04 Q1` (归一性本身就是被考的对象), `Tut05 Q1` (离散版: 用部分分式与 $\sum$ 定 $C=2$).
  - `2023-12-11 Q2` ($f=c\,x^2y\,\mathbf{1}_{(0,1)^2}$: 定常数后同一条流程求边缘与变换), `2022-12-15 Q2(a)` (多项计数的边缘, 定常数后直接读 $Y_i\sim\mathrm{Bin}(n,p_i)$).
- **易错**:
  - 积分限不写 support 外为 0; 忘记验证 $f\ge0$.
  - $\mathrm{Var}$ 里把 $(EX)^2$ 写成 $E[X^2]$.
  - 区间概率积到 support 之外 (如算 $P(X>1.5)$ 时忘了 $f$ 在 $2$ 以后是 0).
- **关联**: `§1 D10`; `§2 T3, T8`.

### A3. 变量替换 / CDF 法 (change of variable, CDF method)

- **技巧要点**: 要 $Y=g(X)$ 的分布而 $g$ **非单调** ($\lvert\cdot\rvert$, $X^2$, $U(1-U)$, $\min$, $\max$) 时用. 先写 $F_Y(y)=P(g(X)\le y)$, 把 $\{g(X)\le y\}$ 化成关于 $X$ 的区间或区间并 —— 非单调按支讨论, $\min$/$\max$ 一律改用尾部事件 $\{M\le x\}=\bigcap_i\{X_i\le x\}$, $\{m>x\}=\bigcap_i\{X_i>x\}$ —— 再用 $F_X$ 或 $\int f_X$ 表示, 最后对 $y$ 求导得 $f_Y$ 并写 support.
- **识别信号**: "find the distribution / density / c.d.f. of $Y=g(X)$", 且 $g$ **非单调**: $\lvert 2U-1\rvert$, $U(1-U)$, $X^2$, $\min$, $\max$; 或给了一个不认识的量 $XY$、$Z^2$.
- **第一步**: 写 $F_Y(y)=P(g(X)\le y)$, 把 $\{g(X)\le y\}$ 化成关于 $X$ 的**区间或区间并** (这一步是全部难点).
- **核心步骤**:
  1. 定 $Y$ 的 support (由 $g$ 在 $X$ 的 support 上的值域).
  2. 解不等式 $g(x)\le y$; 非单调时**按支**讨论 (如 $X^2\le y\iff -\sqrt y\le X\le\sqrt y$).
  3. 用 $F_X$ 或 $\int f_X$ 表示.
  4. 对 $y$ 求导得 $f_Y$, 分段写出, 并用 $\int f_Y=1$ 自查.
- **完整例题** (`Test01 Q2(i)(ii)`):
  - **题目** (原文): "2. A stick of length 1 is broken at a point uniformly chosen along its length. Let $X$ be the absolute difference between the lengths of the two resulting pieces, and let $Y$ be the product of the lengths of the two pieces. (i) Find the distribution of $X$. (ii) Find $P\bigl(Y<\frac18\bigr)$. (iii) Find $\mathrm{Var}(X)$ and $\mathrm{Var}(Y)$."
  - **中文翻译**: "一根长度为 1 的棍子在其长度上均匀选取的一点处折断. 令 $X$ 为折断后两段长度之差的绝对值, $Y$ 为两段长度之积. (i) 求 $X$ 的分布. (ii) 求 $P(Y<1/8)$. (iii) 求 $\mathrm{Var}(X)$ 与 $\mathrm{Var}(Y)$."
  - **解析**:
    1. 建模: 设断点 $U\sim\mathrm{Unif}(0,1)$, 两段长为 $U$ 与 $1-U$. 于是
       $$X=\bigl\lvert U-(1-U)\bigr\rvert=\lvert 2U-1\rvert,\qquad Y=U(1-U).$$
       这一步把几何语言翻成 $g(U)$ 的形式, 之后全是 CDF 法.
    2. (i) 定 support: $U\in(0,1)$ ⇒ $2U-1\in(-1,1)$ ⇒ $X\in[0,1]$. 对 $0\le x\le1$, 用等价式
       $$\lvert2U-1\rvert\le x\iff \frac{1-x}{2}\le U\le\frac{1+x}{2},$$
       绝对值的两支自动拼成一个区间, 不必分类相加:
       $$F_X(x)=P\Bigl(\frac{1-x}{2}\le U\le\frac{1+x}{2}\Bigr)=\frac{1+x}{2}-\frac{1-x}{2}=x .$$
    3. 补两端: $x<0$ 时 $F_X(x)=0$; $x\ge1$ 时 $F_X(x)=1$. 故
       $$F_X(x)=\begin{cases}0,&x<0,\\ x,&0\le x\le1,\\ 1,&x>1,\end{cases}\qquad f_X(x)=\begin{cases}1,&0<x<1,\\ 0,&\text{otherwise},\end{cases}$$
       即 $X\sim\mathrm{Unif}[0,1]$. 直观解释: 断点离中点越远, 两段之差越大, 而 $U$ 在 $(0,1)$ 上均匀 ⇒ 差在 $[0,1]$ 上均匀 (断棍的「长度差」与断点同分布).
    4. (ii) 先化不等式: $\{Y<\frac18\}=\{U(1-U)<\frac18\}$. 乘 8 移项:
       $$U(1-U)<\frac18\iff 8U^2-8U+1>0 .$$
       判别式 $64-32=32>0$, 两根
       $$u_{\pm}=\frac{8\pm\sqrt{32}}{16}=\frac{8\pm4\sqrt2}{16}=\frac{2\pm\sqrt2}{4},$$
       且 $0<u_-=\frac{2-\sqrt2}{4}\approx0.146<u_+=\frac{2+\sqrt2}{4}\approx0.854<1$.
    5. 二次项系数 $8>0$, 抛物线开口向上, 故 $8U^2-8U+1>0$ 在两根**之外**, 即 $U<u_-$ 或 $U>u_+$. 用 $U\sim\mathrm{Unif}(0,1)$ 的长度比:
       $$P\Bigl(Y<\frac18\Bigr)=P(U<u_-)+P(U>u_+)=u_-+(1-u_+)=1-(u_+-u_-)=1-\frac{2\sqrt2}{4}=1-\frac{\sqrt2}{2}\approx0.2929 .$$
       自查: 也可写 $Y=\frac14-(U-\frac12)^2$, 则 $Y<\frac18\iff (U-\frac12)^2>\frac18$, 得同样两根 $\frac12\pm\frac{\sqrt2}{4}$.
    - 答案: (i) $\boxed{X\sim\mathrm{Unif}[0,1]}$; (ii) $\boxed{P\bigl(Y<\frac18\bigr)=1-\frac{\sqrt2}{2}}$
  - **为什么用这个技巧**: $g$ 是二次函数 / 绝对值, 不单调, 没有现成公式可直接代入; 但 $\{g(U)\le y\}$ 总能解成 $U$ 的区间 (或两个区间), 而 $U$ 的区间概率就是长度. 注意 (i) 里绝对值的两支恰好拼成一个区间, 不必分两支相加 —— 这是「按支讨论」的常见简化.
- **变体**:
  - `PP01 Q1(d)(e)` (min 的 CDF → 求导), `HW02 Q3` (一般 $n$ 的 max / min), `Tut05 Q2` (同上, $n=2$), `Tut05 Q3` ($W=XY$ 用卷积 / 条件化, $T=Z^2$ 用 CDF 法), `Ex 2.1.4` (剪绳 $L\sim\mathrm{Unif}[0,1/2]$).
  - `HW02 Q3` 的答案就是顺序统计量公式 $F_{\max}=F^n$, $F_{\min}=1-(1-F)^n$, 是 A16 的例题来源; 非 i.i.d. 时把 $F^n$ 换成 $\prod_iF_i$.
- **易错**:
  - 非单调漏支 (只算一支 ⇒ 密度少一半, 归一化立刻暴露).
  - 忘写 support; 分段点 ($g$ 的转折点) 漏讨论.
  - $Y=U(1-U)$ 这类二次函数: 判断「两根之间 / 之外」要看二次项系数符号.
  - 直接把密度相乘当 $g(X)$ 的密度 (只有 $g$ 单调且用 Jacobian 才对); $\min$/$\max$ 的密度不是 $f^n$.
- **关联**: `§1 D2, D10`; `§2 T1, T3, T4`.

### A4. LOTUS: 不求出分布直接算矩 (law of the unconscious statistician)

- **技巧要点**: 只要 $E[g(X)]$ 或 $E[g(X,Y)]$, 而**不要求** $g(X)$ 的分布时用. 写出 $X$ (或 $(X,Y)$) 的 PMF / PDF 与 support, 直接把 $g$ 代进 $\sum g(x)p_X(x)$ 或 $\int g(x)f_X(x)dx$ (二维用联合 LOTUS), 需要方差再加 $\mathrm{Var}=E[X^2]-(EX)^2$. 先验证期望存在, 能用已知矩 / 对称性就先化简再积.
- **识别信号**: 只要 $E[g(X)]$ 或 $E[g(X,Y)]$, 不要求 $g(X)$ 的分布; 典型 $E[X^2]$, $E[U^k]$, $E[XY]$, $E[\max]$, $E[\mathbf{1}_{\{X<Y\}}]$, $E[1/X]$.
- **第一步**: 写出 $X$ (或 $(X,Y)$) 的 PMF / PDF 与 support, 确认要算的期望**存在**.
- **核心步骤**:
  1. 直接代 $g$: $E[g(X)]=\int g(x)f_X(x)dx$ (或 $\sum g(x)p_X(x)$); 二维用 $f_{X,Y}$.
  2. 需要方差时再加 `§2 T8`: $\mathrm{Var}=E[X^2]-(EX)^2$.
  3. 能用对称性 / 已知矩时先用, 减少积分.
- **完整例题** (`Test01 Q2(iii)`):
  - **题目** (原文): "2. A stick of length 1 is broken at a point uniformly chosen along its length. Let $X$ be the absolute difference between the lengths of the two resulting pieces, and let $Y$ be the product of the lengths of the two pieces. (iii) Find $\mathrm{Var}(X)$ and $\mathrm{Var}(Y)$."
  - **中文翻译**: "一根长度为 1 的棍子在其长度上均匀选取的一点处折断. 令 $X$ 为两段长度之差的绝对值, $Y$ 为两段长度之积. (iii) 求 $\mathrm{Var}(X)$ 与 $\mathrm{Var}(Y)$."
  - **解析**:
    1. 设定与 A3 相同: 断点 $U\sim\mathrm{Unif}(0,1)$, $X=\lvert2U-1\rvert$, $Y=U(1-U)$. 本问的关键是**不**去求 $f_Y$: 直接用 $U$ 的密度把 $E[Y]$、$E[Y^2]$ 算出来.
    2. 备好 $U$ 的幂矩 (一次算好, 反复使用):
       $$E[U^k]=\int_0^1u^k\,du=\frac{1}{k+1},\qquad k=1,2,3,4 .$$
    3. $\mathrm{Var}(X)$: 由 A3(i) 已知 $X\sim\mathrm{Unif}[0,1]$, 直接查均匀分布的方差
       $$\mathrm{Var}(X)=\frac{(1-0)^2}{12}=\frac1{12}.$$
       若坚持从 LOTUS 算: $E[X^2]=\int_0^1x^2dx=\frac13$, $(EX)^2=\bigl(\frac12\bigr)^2=\frac14$, 差同样为 $\frac1{12}$.
    4. $E[Y]$: 线性性 + 幂矩,
       $$E[Y]=E[U-U^2]=E[U]-E[U^2]=\frac12-\frac13=\frac16 .$$
    5. $E[Y^2]$: 把 $Y^2=U^2(1-U)^2$ 展开成幂函数, 逐项用幂矩,
       $$Y^2=U^2(1-2U+U^2)=U^2-2U^3+U^4,$$
       $$E[Y^2]=E[U^2]-2E[U^3]+E[U^4]=\frac13-2\cdot\frac14+\frac15=\frac13-\frac12+\frac15=\frac{10-15+6}{30}=\frac1{30}.$$
    6. 相减:
       $$\mathrm{Var}(Y)=E[Y^2]-(EY)^2=\frac1{30}-\Bigl(\frac16\Bigr)^2=\frac1{30}-\frac1{36}=\frac{6-5}{180}=\frac1{180}.$$
    7. 自查: $Y\in[0,\frac14]$, 方差不可能超过 $\frac{(1/4)^2}{4}=\frac1{64}\approx0.0156$, 而 $\frac1{180}\approx0.0056$, 合理; 且 $\frac1{180}\ll\frac1{12}$, 说明「乘积」比「长度差」集中得多.
    - 答案: $\boxed{\mathrm{Var}(X)=\dfrac1{12},\quad \mathrm{Var}(Y)=\dfrac1{180}}$
  - **为什么用这个技巧**: 求 $f_Y$ 要先做 A3 型的 CDF 法 (二次不等式的两支), 再用 $f_Y$ 积两个积分; LOTUS 把这一切压成「对 $U$ 积 $g$ 与 $g^2$」, 三次幂函数积分即可. 这是 LOTUS 的全部价值: 期望只依赖 $X$ 的分布, 不依赖 $g(X)$ 的分布.
- **变体**:
  - `HW02 Q2(c)` ($E[X]$, $E[X^2]$), `Ex 2.4.10` (正态方差 $\int t^2\varphi(t)dt$), `Tut06 Q2(a)(b)` (样本均值), `Tut05 Q3` ($E$ 类计算).
  - `Ex 2.5.10` 的 $EY_i=1/p_i$、`Tut05 Q3` 的 $E[XY]$ 都是「先写联合 / 边缘, 直接代 $g$」的同型用法.
- **易错**:
  - $E[g(X)]=g(EX)$ —— 只有仿射 $g$ 成立.
  - LOTUS 要求期望存在: 本题 $Y=U(1-U)$ 可取 0, $E[1/Y]=\int_0^1\tfrac{du}{u(1-u)}=\infty$ **不存在**, 不能套.
  - 二维时积分区域必须与 support 一致 (`§2 T10`).
  - 先求 $g(X)$ 的分布再算期望通常更慢且更易错; 若 $g$ 非线性, 不能把期望推进去.
- **关联**: `§2 T7, T8, T10`.

### A5. 期望 / 方差的代数运算与分布族矩表 (expectation & variance algebra)

- **技巧要点**: 题面点名分布族要 $E$、$\mathrm{Var}$, 或要 $E[aX+b]$、$\mathrm{Var}(aX+b)$、$E[\bar X]$、$\mathrm{Var}(\sum X_i)$ 时用. 第一步认参数化 (Geom 从 1 起 / $\mathrm{Exp}(\lambda)$ 以 $\lambda$ 为速率 / $\mathrm{Gamma}(\alpha,\lambda)$ 先 shape 后 rate / $N(\mu,\sigma^2)$ 第二个参数是方差), 再查 §1 D4–D14 的「矩」栏. 线性性 $E[\sum a_iX_i]=\sum a_iEX_i$ 不需要独立, 而 $\mathrm{Var}(\sum)=\sum\mathrm{Var}$ 需要两两不相关 (独立即够); 平移不改方差、缩放要平方.
- **识别信号**: 点名分布族要 $E$、$\mathrm{Var}$; 或 $E[aX+b]$、$\mathrm{Var}(aX+b)$、$E[\bar X]$、$\mathrm{Var}(\bar X)$、$\mathrm{Var}(\sum X_i)$.
- **第一步**: 认出族与**参数化** (Geom 从 1 起; $\mathrm{Exp}(\lambda)$ 以 $\lambda$ 为速率; $\mathrm{Gamma}(\alpha,\lambda)$ 先 shape 后 rate; $N(\mu,\sigma^2)$ 第二个参数是方差).
- **核心步骤**:
  1. 查 §1 D4–D14 的「矩」栏; 需要推导时走该条目的公式 (或本例题 (a)–(f)).
  2. 线性性: $E[\sum a_iX_i]=\sum a_iEX_i$ — **不需要独立**.
  3. 方差: $\mathrm{Var}(aX+b)=a^2\mathrm{Var}(X)$; $\mathrm{Var}(\sum X_i)=\sum\mathrm{Var}(X_i)$ 需两两不相关 (独立即够).
- **完整例题** (`Tut04 Q2(a)–(f)`):
  - **题目** (原文): "2. Find the expected value and variance of a random variable $X$ when (a) $X\sim\mathrm{Geom}(p)$; (b) $X\sim\mathrm{NB}(r,p)$; (c) $X\sim\mathrm{Poisson}(\lambda)$; (d) $X\sim U[a,b]$; (e) $X\sim\mathrm{Exp}(\lambda)$; (f) $X\sim\mathrm{Gamma}(\alpha,\lambda)$."
  - **中文翻译**: "求随机变量 $X$ 的期望值与方差, 当 (a) $X\sim\mathrm{Geom}(p)$; (b) $X\sim\mathrm{NB}(r,p)$; (c) $X\sim\mathrm{Poisson}(\lambda)$; (d) $X\sim U[a,b]$; (e) $X\sim\mathrm{Exp}(\lambda)$; (f) $X\sim\mathrm{Gamma}(\alpha,\lambda)$."
  - **解析**:
    1. (a) $\mathrm{Geom}(p)$: 本课约定从 1 起, $P(X=k)=(1-p)^{k-1}p=:q^{k-1}p$, $k\ge1$, $q=1-p$. 用几何级数 $\sum_{k\ge1}x^{k-1}=\frac1{1-x}$ 及其求导 $\sum_{k\ge1}k\,x^{k-1}=\frac1{(1-x)^2}$ ($\lvert x\rvert<1$):
       $$E[X]=\sum_{k\ge1}k\,q^{k-1}p=\frac{p}{(1-q)^2}=\frac{p}{p^2}=\frac1p .$$
    2. (a) 续: 二阶阶乘矩, 对几何级数求两次导 ($\sum_{k\ge2}k(k-1)x^{k-2}=\frac{2}{(1-x)^3}$):
       $$E[X(X-1)]=\sum_{k\ge2}k(k-1)q^{k-1}p=pq\sum_{k\ge2}k(k-1)q^{k-2}=pq\cdot\frac{2}{(1-q)^3}=\frac{2q}{p^2}.$$
       于是 $E[X^2]=E[X(X-1)]+E[X]=\frac{2q}{p^2}+\frac1p=\frac{2q+p}{p^2}=\frac{2-p}{p^2}$, 故
       $$\mathrm{Var}(X)=\frac{2-p}{p^2}-\frac1{p^2}=\frac{1-p}{p^2}=\frac{q}{p^2}.$$
    3. (b) $\mathrm{NB}(r,p)$: 由 D8, $X$ 是「第 $r$ 次成功所需次数」, 可写成 $r$ 个独立 $\mathrm{Geom}(p)$ 之和 $X=\sum_{j=1}^rG_j$. 用线性性 (不需独立) 与独立时的方差可加:
       $$E[X]=\sum_{j=1}^rE[G_j]=\frac rp,\qquad \mathrm{Var}(X)=\sum_{j=1}^r\mathrm{Var}(G_j)=r\cdot\frac{q}{p^2}=\frac{r(1-p)}{p^2}.$$
       参数化核对: $r=1$ 时退回 (a), 两式一致.
    4. (c) $\mathrm{Poisson}(\lambda)$: $P(X=k)=e^{-\lambda}\lambda^k/k!$. 先算 $E[X]$ (提出 $\lambda$, 剩下的是 Poisson 的全概率和):
       $$E[X]=\sum_{k\ge1}k\,e^{-\lambda}\frac{\lambda^k}{k!}=\lambda e^{-\lambda}\sum_{k\ge1}\frac{\lambda^{k-1}}{(k-1)!}=\lambda e^{-\lambda}e^{\lambda}=\lambda .$$
    5. (c) 续: 阶乘矩更快:
       $$E[X(X-1)]=\sum_{k\ge2}k(k-1)e^{-\lambda}\frac{\lambda^k}{k!}=\lambda^2e^{-\lambda}\sum_{k\ge2}\frac{\lambda^{k-2}}{(k-2)!}=\lambda^2,$$
       故 $E[X^2]=\lambda^2+\lambda$, $\mathrm{Var}(X)=(\lambda^2+\lambda)-\lambda^2=\lambda$. 结论: Poisson 的均值与方差都等于 $\lambda$.
    6. (d) $U[a,b]$: 密度 $\frac{1}{b-a}$ 在 $[a,b]$ 上. 直接积分:
       $$E[X]=\int_a^b\frac{x}{b-a}dx=\frac{1}{b-a}\cdot\frac{b^2-a^2}{2}=\frac{a+b}{2},$$
       $$E[X^2]=\int_a^b\frac{x^2}{b-a}dx=\frac{1}{b-a}\cdot\frac{b^3-a^3}{3}=\frac{a^2+ab+b^2}{3},$$
       故
       $$\mathrm{Var}(X)=\frac{a^2+ab+b^2}{3}-\Bigl(\frac{a+b}{2}\Bigr)^2=\frac{4(a^2+ab+b^2)-3(a^2+2ab+b^2)}{12}=\frac{(b-a)^2}{12}.$$
    7. (e) $\mathrm{Exp}(\lambda)$: 密度 $\lambda e^{-\lambda x}$ ($x\ge0$). 用 $\int_0^\infty x^ne^{-\lambda x}dx=\frac{n!}{\lambda^{n+1}}$ (分部积分 / 对 $\int_0^\infty e^{-\lambda x}dx=\frac1\lambda$ 求导):
       $$E[X]=\int_0^\infty x\lambda e^{-\lambda x}dx=\frac{1}{\lambda},\qquad E[X^2]=\int_0^\infty x^2\lambda e^{-\lambda x}dx=\frac{2}{\lambda^2},$$
       故 $\mathrm{Var}(X)=\frac{2}{\lambda^2}-\frac1{\lambda^2}=\frac1{\lambda^2}$.
    8. (f) $\mathrm{Gamma}(\alpha,\lambda)$: 密度 $\frac{\lambda^\alpha}{\Gamma(\alpha)}x^{\alpha-1}e^{-\lambda x}$ ($x>0$). 换元 $u=\lambda x$ 化为 $\Gamma$ 积分:
       $$E[X]=\frac{\lambda^\alpha}{\Gamma(\alpha)}\int_0^\infty x^{\alpha}e^{-\lambda x}dx=\frac{\lambda^\alpha}{\Gamma(\alpha)}\cdot\frac{\Gamma(\alpha+1)}{\lambda^{\alpha+1}}=\frac{\alpha}{\lambda},$$
       $$E[X^2]=\frac{\lambda^\alpha}{\Gamma(\alpha)}\int_0^\infty x^{\alpha+1}e^{-\lambda x}dx=\frac{\lambda^\alpha}{\Gamma(\alpha)}\cdot\frac{\Gamma(\alpha+2)}{\lambda^{\alpha+2}}=\frac{\alpha(\alpha+1)}{\lambda^2},$$
       其中用 $\Gamma(\alpha+1)=\alpha\Gamma(\alpha)$ 与 $\Gamma(\alpha+2)=(\alpha+1)\alpha\Gamma(\alpha)$. 故
       $$\mathrm{Var}(X)=\frac{\alpha(\alpha+1)}{\lambda^2}-\frac{\alpha^2}{\lambda^2}=\frac{\alpha}{\lambda^2}.$$
       $\alpha=1$ 时退回 (e); $\alpha=n$ 与「$n$ 个独立 $\mathrm{Exp}(\lambda)$ 之和」的矩一致.
    - 答案:
      - (a) $\boxed{EX=\dfrac1p,\quad \mathrm{Var}(X)=\dfrac{1-p}{p^2}}$
      - (b) $\boxed{EX=\dfrac rp,\quad \mathrm{Var}(X)=\dfrac{r(1-p)}{p^2}}$
      - (c) $\boxed{EX=\lambda,\quad \mathrm{Var}(X)=\lambda}$
      - (d) $\boxed{EX=\dfrac{a+b}{2},\quad \mathrm{Var}(X)=\dfrac{(b-a)^2}{12}}$
      - (e) $\boxed{EX=\dfrac1\lambda,\quad \mathrm{Var}(X)=\dfrac1{\lambda^2}}$
      - (f) $\boxed{EX=\dfrac{\alpha}{\lambda},\quad \mathrm{Var}(X)=\dfrac{\alpha}{\lambda^2}}$
  - **为什么用这个技巧**: 六个分布的矩是全章一切计算的「常数表」, 逐个从头积分既慢又容易在指数 / 系数上出错. 认出参数化后走「几何级数求导 / 拆独立和 / 阶乘矩 / 直接积分 / $\Gamma$ 递推」五条最短入口, 再用 $\mathrm{Var}=E[X^2]-(EX)^2$ 统一收尾, 是最省时的做法. (几何的递推 $EX=1+q\,EX$ 由无记忆性而来, 可完全避开求导.)
- **变体**:
  - `Tut06 Q2(a)(b)` ($E\bar X=\mu$, $\mathrm{Var}(\bar X)=\sigma^2/n$), `Test01 Q3(ii)` ($T=\sum X_i$, $\mathrm{Var}=n\cdot\tfrac{35}{12}$), `Tut03 Q1` ($\mathrm{Bin}$ 尾概率), `Ex 2.4.2`–`2.4.4`, `HW02 Q1`.
  - `Test01(sol) Q6` (Poisson 混合: $EX=6.6$, $P(X=0)=0.6e^{-9}+0.4e^{-3}$; 方差分解 cross-ref **Part03** 全方差), `Test01 Q3(ii)` 的 $\mathrm{Var}(\sum X_i)=\sum\mathrm{Var}(X_i)$ 正是「独立 ⇒ 方差可加」.
- **易错**:
  - 参数化: 若 Geom 改成"首次成功前失败次数", 均值变 $(1-p)/p$; 若 $\mathrm{Exp}$ 用均值 $\beta=1/\lambda$ 参数化, 公式差倒数.
  - $\mathrm{Var}(aX)=a^2\mathrm{Var}(X)$; 平移不改方差.
  - $\mathrm{Var}(\sum)=\sum\mathrm{Var}$ 只在两两不相关时成立; 有协方差时补 $2\sum_{i<j}\mathrm{Cov}$.
- **关联**: `§1 D4–D14`; `§2 T9, T14`; `§3 A 表`.

### A6. 指示变量 + 线性性: 计数型期望 (indicator method, mean)

- **技巧要点**: "expected number of ...", "score", "how many" 这类计数型期望用. 把计数写成 $X=\sum_iI_i$, $I_i=\mathbf{1}_{A_i}$, 想清楚下标 $i$ 跑哪个集合 (对数 / 天数 / 人 / 种类); 逐个算 $P(A_i)$ (常用补事件 $1-(1-p)^n$ 或容斥), 再用 $EX=\sum_iP(A_i)$ —— **不要求 $I_i$ 独立**; 最后数清下标个数 (常是 $\binom n2$ 而不是 $n(n-1)$).
- **识别信号**: "expected number of ...", "score", "how many", 计数的对象是 **pairs / groups / distinct types / fixed points / matches**.
- **第一步**: 把计数写成 $X=\sum_{i}I_i$, $I_i=\mathbf{1}_{A_i}$; 想清楚下标 $i$ 跑什么集合 (对数? 天数? 人?).
- **核心步骤**:
  1. 对每个 $i$ 算 $P(A_i)$; 常用补事件 ($1-(1-p)^n$) 或容斥.
  2. 用 $EX=\sum_i P(A_i)$ —— **不需要 $I_i$ 独立**.
  3. 数清下标个数 (常是 $\binom{n}{2}$ 而不是 $n(n-1)$).
- **完整例题** (`HW02 Q4`):
  - **题目** (原文): "4. Suppose that one year has 365 days. There are 100 people in a group, whose birthdays are independent, and each birthday is equally likely to be any day of a year. Let $X$ be the total number of the distinct birthdays in this group. Compute $EX$ and $\mathrm{Var}(X)$. (Hint: write $X$ as a sum of random variables.)"
  - **中文翻译**: "假设一年有 365 天. 一个群体中有 100 个人, 他们的生日相互独立, 且每个生日等可能地是一年中的任何一天. 令 $X$ 为该群体中不同生日的总数. 计算 $EX$ 与 $\mathrm{Var}(X)$. (提示: 把 $X$ 写成随机变量之和.)"
  - **解析**:
    1. 本问先做 $EX$ (方差在 A7 的「变体」里给完整数值与思路). 提示已经点名做法: 把「不同生日的个数」写成指示变量之和. 对每一天 $j\in\{1,\dots,365\}$ 令
       $$I_j=\mathbf{1}_{\{\text{第 }j\text{ 天至少有一人的生日}\}},$$
       则 $X=\sum_{j=1}^{365}I_j$. 注意求和跑的是**天**, 不是人 —— 这是本题最容易走偏的地方.
    2. 算单点概率: 用补事件「第 $j$ 天没有任何人生日」. 每个人的生日都独立且等可能, 故 100 个人全都避开第 $j$ 天的概率是 $\bigl(\frac{364}{365}\bigr)^{100}$, 于是
       $$P(I_j=1)=1-P(I_j=0)=1-\Bigl(\frac{364}{365}\Bigr)^{100}.$$
       这个值对 365 个 $j$ 完全相同 (对称性), 不必逐天算.
    3. 用线性性 (关键: $I_j$ 之间**不独立**, 但线性性不需要独立):
       $$E[X]=\sum_{j=1}^{365}E[I_j]=\sum_{j=1}^{365}P(I_j=1)=365\Bigl[1-\Bigl(\frac{364}{365}\Bigr)^{100}\Bigr].$$
    4. 数值: $\bigl(\frac{364}{365}\bigr)^{100}=\exp\bigl(100\ln(1-\frac1{365})\bigr)\approx e^{-0.27435}\approx0.7601$, 故
       $$E[X]\approx365\,(1-0.7601)=365\times0.2399\approx87.58 .$$
    5. 合理性自查: 若 100 人的生日全不同, $X=100$; 实际只有 $\approx87.6$, 因为碰撞 (同一天生日) 让不同天数变少; 又 $X\le100$, 上界满足. 若把「不同天数」误写成「没出现的天数」, 会得到 $365\times0.7601\approx277.4$, 与题意量级完全不符.
    - 答案: $\boxed{E[X]=365\Bigl[1-\bigl(\tfrac{364}{365}\bigr)^{100}\Bigr]\approx87.58}$
  - **为什么用这个技巧**: 「不同生日的个数」没有简单的分布 (要容斥), 但它是 365 个「这一天是否被命中」指示变量之和; 每个指示变量的期望就是一天被命中的概率, 用补事件一步算出. 线性性把 365 个高度相关的指示变量直接求和, 完全绕开联合分布 —— 这是本章最高频的一招.
- **变体**:
  - `Ex 2.5.9` (coupon 不同种类数), `PP01 Q2(a)` (30 张券的不同类型数, $\approx28.838$), `Tut06 Q1` (hat check 的 $EM=1$), `Test01 Q3(i)(ii)` (骰子得分), `Tut06 Q2(a)` (样本均值 = 线性性).
  - `HW02 Q4` 的方差部分见 A7 (生日方差 $\approx8.66$, 此处 $\mathrm{Cov}\ne0$); `2022-12-15 Q2(a)` 的 $EY_i=np_i$ 也是「计数 = 指示之和」的退化版.
- **易错**:
  - 把"不同种类数的期望"写成"未出现种类数的期望" (后者是 $365(1-\tfrac1{365})^{100}$).
  - 以为必须独立才能用线性性 (不需要, 这是本章最高频误判).
  - 有序对 / 无序对混淆 ⇒ 期望与方差整体翻倍.
  - 指示变量平方式 $I_i^2=I_i$ 只用来算 $\mathrm{Var}(I_i)$; 期望只需 $P(A_i)$ (方差见 A7).
- **关联**: `§1 D5`; `§2 T11, T12`.

### A7. 指示变量 + 二阶矩: 计数型方差 (indicator method, variance)

- **技巧要点**: 同一个计数要求**方差**时用. 用 $I_i^2=I_i$ 得 $\mathrm{Var}(I_i)=p_i(1-p_i)$, 再对 $i\ne j$ 算 $E[I_iI_j]=P(A_i\cap A_j)$ (分成「共索引 / 不共索引」两种情形), 代入 $\mathrm{Var}(X)=\sum_ip_i(1-p_i)+2\sum_{i<j}\bigl(P(A_i\cap A_j)-p_ip_j\bigr)$; 若每个 $P(A_i\cap A_j)=p_ip_j$, 交叉项全消, 方差退化为 $\sum p_i(1-p_i)$. 别「见 $\mathrm{Var}$ 就加交叉项」, 先算联合概率.
- **识别信号**: 同上, 但问 $\mathrm{Var}(X)$; 或题目里出现 "variance of the total score / number of pairs".
- **第一步**: 决定走哪条路: **(i) 二阶矩** $E[X^2]$ 展开 (指示变量只有两种取值的联合概率要算), 或 **(ii) 协方差** $\sum\mathrm{Var}(I_i)+2\sum_{i<j}\mathrm{Cov}(I_i,I_j)$.
- **核心步骤**:
  1. $I_i^2=I_i\Rightarrow \mathrm{Var}(I_i)=p_i(1-p_i)$.
  2. 对 $i\ne j$ 算 $E[I_iI_j]=P(A_i\cap A_j)$; 分"共索引 / 不共索引"两种情形.
  3. $\mathrm{Var}(X)=\sum_i p_i(1-p_i)+2\sum_{i<j}\bigl(P(A_i\cap A_j)-p_ip_j\bigr)$.
  4. 若发现 $P(A_i\cap A_j)=p_ip_j$ 对一切 $i\ne j$ 成立, 则交叉项全为 0, 方差退化为 $\sum p_i(1-p_i)$.
- **完整例题** (`Tut06 Q1`):
  - **题目** (原文): "1. At a party $N$ men throw their hats into the center of a room. The hats are mixed up and each man randomly selects one. Let $M$ be the number of men who select their own hat. Find $E[M]$ and $\mathrm{Var}(M)$."
  - **中文翻译**: "在一个聚会上, $N$ 位男士把帽子扔到房间中央. 帽子被混在一起, 每位男士随机挑选一顶. 令 $M$ 为选中自己帽子的男士人数. 求 $E[M]$ 与 $\mathrm{Var}(M)$."
  - **解析**:
    1. 建模为随机排列: 「谁的帽子被谁拿到」是一个均匀随机的排列 $\pi$, 男士 $i$ 拿到自己帽子 $\iff\pi(i)=i$. 令
       $$I_i=\mathbf{1}_{\{\text{男士 }i\text{ 拿到自己的帽子}\}},\qquad M=\sum_{i=1}^NI_i .$$
    2. 一阶: 由对称性, 男士 $i$ 拿到自己帽子的概率是 $\frac1N$ (他的帽子在 $N$ 顶中等可能), 故 $p_i=P(I_i=1)=\frac1N$, 线性性给
       $$E[M]=\sum_{i=1}^Np_i=N\cdot\frac1N=1 .$$
       这个答案与 $N$ 无关, 是本题最漂亮的一点.
    3. 方差: 先算单个. $I_i^2=I_i$ 且 $E[I_i^2]=E[I_i]=\frac1N$, 故
       $$\mathrm{Var}(I_i)=E[I_i^2]-(E[I_i])^2=\frac1N-\frac1{N^2}.$$
    4. 交叉项: 对 $i\ne j$, $\{I_i=1\}\cap\{I_j=1\}$ 要求 $\pi(i)=i$ 且 $\pi(j)=j$; 固定这两顶帽子后, 剩下 $N-2$ 顶任意排列, 故
       $$E[I_iI_j]=P(I_i=1,I_j=1)=\frac{(N-2)!}{N!}=\frac{1}{N(N-1)}.$$
       于是
       $$\mathrm{Cov}(I_i,I_j)=\frac{1}{N(N-1)}-\frac1N\cdot\frac1N=\frac{N-(N-1)}{N^2(N-1)}=\frac{1}{N^2(N-1)} .$$
       对**任意** $i\ne j$ 都一样 (这里每个下标就是一位男士, 不存在「共点 / 不共点」的区分).
    5. 代入方差公式, 数清对数 $\binom N2=\frac{N(N-1)}2$:
       $$\mathrm{Var}(M)=N\Bigl(\frac1N-\frac1{N^2}\Bigr)+2\cdot\frac{N(N-1)}{2}\cdot\frac{1}{N^2(N-1)}=\Bigl(1-\frac1N\Bigr)+\frac{1}{N}=1 .$$
       两组项刚好抵消.
    6. 自查: $\mathrm{Var}(M)=1$ 与 $N$ 无关; $N=2$ 时 $M\in\{0,2\}$ 各 $\frac12$, 方差 $=\frac{(0-1)^2+(2-1)^2}{2}=1$, 与公式一致. ($N=1$ 时 $M\equiv1$, 方差 0, 但交叉项公式含 $N-1$ 分母, 需单独看.)
    - 答案: $\boxed{E[M]=1,\quad \mathrm{Var}(M)=1}$
  - **为什么用这个技巧**: $M$ 的分布要容斥 (恰好 $k$ 个固定点的概率), 直接求 $E[M^2]$ 很繁; 但 $M$ 是指示变量之和, 一阶只要 $\frac1N$, 二阶只要「两个指定的人都拿到自己帽子」的联合概率 $\frac{1}{N(N-1)}$, 一个组合计数就够. 注意本题交叉项**不为 0** ($I_i,I_j$ 不独立), 但求和后抵消 —— 这正是「先算联合概率, 再看要不要留交叉项」的示范.
- **变体**:
  - `Test01 Q3(i)` (骰子同值配对数, 得 $\tfrac{5n(n-1)}{72}$ — 关键: 共点与不共点两种情形概率都是 $\tfrac1{36}$, 交叉项全 0), `HW02 Q4` (生日方差 $\approx8.66$, 此处 $\mathrm{Cov}\ne0$), `PP01 Q2(d)` (重复对个数, 协方差恰为 0), `Tut06 Q2(c)` ($\mathrm{Cov}(\bar X,X_i-\bar X)=0$).
  - `Ex 2.5.9` / `Ex 2.5.10` 的 coupon 题里, 指示变量是 A6 的用法; 若要方差, 走本条的联合概率.
- **易错**:
  - 忘记交叉项; 但也不能"见 $\mathrm{Var}$ 就加交叉项" —— 先算 $P(A_i\cap A_j)$ 看是否为 $p_ip_j$.
  - 共索引的联合概率算错: 三张同型 $=365\cdot(1/365)^3=1/365^2$ (= 两个边际之积).
  - 把 $\binom{n}{2}$ 写成 $n(n-1)$.
  - $\mathrm{Var}(I_i)=p_i(1-p_i)$ 不要写成 $p_i$ 或 $p_i^2$.
- **关联**: `§1 D5`; `§2 T14`.

### A8. 联合 → 边缘 → 区域概率 (joint and marginal distributions)

- **技巧要点**: 给 $f(x,y)$ 或 $p(x,y)$, 求常数、边缘、$P((X,Y)\in B)$ 或联合 CDF 时用. 先**画 support** (圆盘 / 三角形 / 第一象限 / 单位正方形), 用 $\iint_{\text{support}}f=1$ 定常数; 边缘 $f_X(x)=\int f(x,y)dy$ 的积分限取 support 在固定 $x$ 处的**截面**; 区域概率在 $B\cap\text{support}$ 上积, 均匀分布优先用面积比. 条件密度 $f_{Y\mid X}=f_{X,Y}/f_X$ 属 Part03, 本章只到「联合 → 边缘」.
- **识别信号**: 给 $f(x,y)$ 或 $p(x,y)$, 求常数、边缘、$P((X,Y)\in B)$、联合 CDF; 或给一个几何区域 "uniformly distributed within ...".
- **第一步**: **画 support** (圆盘 / 三角形 / 第一象限 / 单位正方形); 边缘与区域概率的限全由它决定.
- **核心步骤**:
  1. 归一: $\iint_{\text{support}}f=1$ 定常数.
  2. 边缘: $f_X(x)=\int f(x,y)dy$ — 对固定 $x$, $y$ 的限是 support 的**截面**.
  3. 区域概率: $\iint_B f$; 能用面积法 (均匀分布) 时优先.
  4. 联合 CDF 只在题目问 "joint c.d.f." 时算, 且二维容斥符号是 $+-+-$.
- **完整例题** (`HW02 Q5(i)(ii)`):
  - **题目** (原文): "5. A point $(X,Y)$ is uniformly distributed within the disk of radius 1. That is, its density is
    $$f(x,y)=\begin{cases}C,&0\le x^2+y^2\le1,\\0,&\text{otherwise.}\end{cases}$$
    (i) What is the value of $C$? (ii) Compute the marginal probability density of $X$."
  - **中文翻译**: "点 $(X,Y)$ 在半径为 1 的圆盘内均匀分布. 即其密度为上式. (i) $C$ 的值是多少? (ii) 计算 $X$ 的边缘概率密度."
  - **解析**:
    1. 画 support: 单位圆盘 $\{x^2+y^2\le1\}$, 面积 $\pi\cdot1^2=\pi$. 密度在 support 上是常数 $C$, 故
       $$1=\iint_{\text{disk}}C\,dx\,dy=C\cdot\pi\ \Rightarrow\ C=\frac1\pi .$$
       $C>0$ 同时保证 $f\ge0$.
    2. 定 $X$ 的 support: $(x,y)$ 在圆盘内 ⇒ $\lvert x\rvert\le1$. 固定 $x\in[-1,1]$, 圆盘的截面是 $y$ 从 $-\sqrt{1-x^2}$ 到 $\sqrt{1-x^2}$ (这段长度就是圆盘在 $x$ 处的竖直弦长). 于是
       $$f_X(x)=\int_{-\infty}^{\infty}f(x,y)\,dy=\int_{-\sqrt{1-x^2}}^{\sqrt{1-x^2}}\frac1\pi\,dy=\frac{2\sqrt{1-x^2}}{\pi},\qquad \lvert x\rvert\le1,$$
       而 $\lvert x\rvert>1$ 时 $f_X(x)=0$.
    3. 归一自查: 后一个积分是半圆面积 $\frac\pi2$ 的 $2/\pi$ 倍,
       $$\int_{-1}^{1}\frac{2\sqrt{1-x^2}}{\pi}dx=\frac2\pi\cdot\frac\pi2=1 .$$
       端点 $x=\pm1$ 处 $f_X=0$, 与 $\sqrt{1-x^2}$ 的极限一致, 不影响积分.
    4. 形状检查: $f_X$ 在 $x=0$ 取最大值 $\frac2\pi\approx0.637$ (密度可以小于 1, 这里合理), 向两端递减到 0 —— 圆盘中间「竖直切片」最长, 边缘密度应中间大两端小, 与 $\sqrt{1-x^2}$ 一致.
    - 答案: (i) $\boxed{C=\dfrac1\pi}$; (ii) $\boxed{f_X(x)=\dfrac{2\sqrt{1-x^2}}{\pi}\ (\lvert x\rvert\le1),\quad 0\ (\lvert x\rvert>1)}$
  - **为什么用这个技巧**: 圆盘题的全部难点在**积分限**: 边缘不是「把 $y$ 代成某个值」, 而是沿 support 的截面切片积分; 一旦画出圆并把弦长写成 $2\sqrt{1-x^2}$, 常数与边缘都是一行积分. 区域概率 (如 $P(X^2+Y^2\le r^2)$) 则直接用面积比 $\frac{\pi r^2}{\pi}=r^2$, 连积分都不必.
- **变体**:
  - `HW03 Q3(i)` ($f=1/x$ on $0\le y\le x\le1$ ⇒ $f_X(x)=\tfrac1x\int_0^xdy=1$, 即 $X\sim\mathrm{Unif}[0,1]$), `Tut05 Q1` (联合 PMF, 定 $C=2$ 并切片求 $U=X+Y$、$V=X-Y$), `PP01 Q1(g)` (面积减法), `2021 Q1(a)(b)` (联合密度求边缘; 见 PP02 §1).
  - `HW03 Q3(ii)` 的条件密度与 `2022-12-15 Q1` 的 $E[X\mid Y]$ 都是本条的下游, 主文档在 **Part03**; 本章只要求会把联合除以边缘.
- **易错**:
  - 圆盘的限含 $\pm\sqrt{1-x^2}$; 三角形的限随 $x$ 变.
  - "边缘"不是"把另一个变量代成某值"; 边缘密度 $\ne$ 联合密度.
  - 边缘**不决定**联合 (`§1 D18` 的 `Ex 2.5.2`、`§1 D21` 的 `Rem 2.5.6`).
  - 条件密度在 $f_X(x)=0$ 处无定义.
- **关联**: `§1 D18–D21`; `§2 T10`.

### A9. 独立 / 协方差 / 不相关 (independence vs uncorrelated)

- **技巧要点**: 问「是否独立 / 是否不相关」, 或要算 $\mathrm{Var}(X+Y)$ 时用. 先算 $\mathrm{Cov}(X,Y)=E[XY]-EX\,EY$: 非 0 立即得**不独立** (逆否); 为 0 也**不能**反推独立, 要回到定义找一对 $A,B$ 使 $P(X\in A,Y\in B)\ne P(X\in A)P(Y\in B)$ (或看出 $Y=g(X)$ 且 $g$ 非线性). 要证独立就查 $p_{X,Y}=p_Xp_Y$ / $f_{X,Y}=f_Xf_Y$ a.e. 或联合 MGF 因子化; 最后用 $\mathrm{Var}(X+Y)=\mathrm{Var}X+\mathrm{Var}Y+2\mathrm{Cov}(X,Y)$ 收口.
- **识别信号**: "are $X$ and $Y$ independent?", "find $\mathrm{Cov}(X,Y)$", "show they are uncorrelated but dependent", 或要算 $\mathrm{Var}(X+Y)$.
- **第一步**: 先算 $\mathrm{Cov}(X,Y)=E[XY]-EX\,EY$; 若 $\ne0$ 立即得"不独立".
- **核心步骤**:
  1. $\mathrm{Cov}\ne0\Rightarrow$ 不独立 (逆否).
  2. $\mathrm{Cov}=0$ 时**不能**下独立结论; 找一对 $A,B$ 使 $P(X\in A,Y\in B)\ne P(X\in A)P(Y\in B)$, 或看出 $Y=g(X)$ 且 $g$ 非线性.
  3. 若要证独立: 离散查 $p(x,y)=p_X(x)p_Y(y)$, 连续查 $f(x,y)=f_X(x)f_Y(y)$ a.e., 或证联合 MGF 因子化.
  4. $\mathrm{Var}(X+Y)=\mathrm{Var}X+\mathrm{Var}Y+2\mathrm{Cov}(X,Y)$.
- **完整例题** (`Ex 2.6.6`):
  - **题目** (原文): "Example 2.6.6 (Dependent but uncorrelated). Let $P(X=-1)=P(X=0)=P(X=1)=\frac13$, and define $Y=\mathbf{1}_{\{X=0\}}$. Then $EX=0$, $EY=\frac13$, $E[XY]=0$, so $\mathrm{Cov}(X,Y)=0$. Nevertheless, $Y$ is a deterministic function of $X$, and hence the variables are dependent. For example, $P(X=0,Y=0)=0\ne P(X=0)P(Y=0)=\frac13\cdot\frac23$."
  - **中文翻译**: "例 2.6.6 (相依但不相关). 设 $P(X=-1)=P(X=0)=P(X=1)=\frac13$, 并定义 $Y=\mathbf{1}_{\{X=0\}}$. 则 $EX=0$, $EY=\frac13$, $E[XY]=0$, 故 $\mathrm{Cov}(X,Y)=0$. 然而 $Y$ 是 $X$ 的确定性函数, 因此两变量相依. 例如 $P(X=0,Y=0)=0\ne P(X=0)P(Y=0)=\frac13\cdot\frac23$."
  - **解析**:
    1. 列出 $(X,Y)$ 的联合质量. 因为 $Y=\mathbf{1}_{\{X=0\}}$ 完全由 $X$ 决定, 三个点各带概率 $\frac13$:
       $$(X,Y)=(-1,0),\ (0,1),\ (1,0),\qquad \text{各概率}\ \frac13 .$$
       于是 $Y=0$ 对应 $X=\pm1$ 两点, $P(Y=0)=\frac23$; $Y=1$ 对应 $X=0$ 一点, $P(Y=1)=\frac13$.
    2. 一阶矩:
       $$E[X]=(-1)\cdot\frac13+0\cdot\frac13+1\cdot\frac13=0,\qquad E[Y]=0\cdot\frac23+1\cdot\frac13=\frac13 .$$
    3. 乘积矩: $XY$ 在三个点上分别取 $(-1)\cdot0=0$, $0\cdot1=0$, $1\cdot0=0$, 故 $E[XY]=0$. 因此
       $$\mathrm{Cov}(X,Y)=E[XY]-EX\,EY=0-0\cdot\frac13=0 .$$
       即 $X$ 与 $Y$ **不相关**.
    4. 但不独立: 取 $A=\{0\}$, $B=\{0\}$, 则 $\{X=0\}\cap\{Y=0\}=\varnothing$ (因为 $X=0$ 时必有 $Y=1$), 故
       $$P(X=0,Y=0)=0\ne\frac13\cdot\frac23=P(X=0)P(Y=0).$$
       独立性的定义要求对**一切** $A,B$ 乘积成立, 一对反例就足以否定.
    5. 结构解释: $Y$ 是 $X$ 的确定性函数 (非线性), 知道 $X$ 就完全知道 $Y$, 依赖是极强的; 但协方差只探测**线性**关联, 而 $Y$ 与 $X$ 的关系是「$X$ 是否等于 0」, 在 $X$ 的对称三点分布下线性项恰好抵消.
    - 答案: $\boxed{\mathrm{Cov}(X,Y)=0\ \text{但}\ X,Y\ \text{不独立}}$
  - **为什么用这个技巧**: 题目要你「举一个不相关但不独立的例子」, 标准模板就是取 $X$ 为对称三点分布、$Y=\mathbf{1}_{\{X=0\}}$: 对称性保证 $E[XY]=0$ (从而不相关), 而 $Y$ 是 $X$ 的函数保证不独立. 记住这个模板, 考场上直接改数字即可.
- **变体**:
  - `Tut05 Q4` ($X+Y$ 与 $X-Y$ 独立: 联合 MGF 因子化, **同方差**是关键), `Tut06 Q2(c)` (一般情形下零协方差不蕴含独立; 对 i.i.d. 正态, $\bar X$ 与 $X_i-\bar X$ 联合正态且协方差 0, 实际独立, 需另判), `PP01 Q1(h)` (min/max 不独立: 三角形 support), `Test01 Q3(i)` (pair 指示变量零协方差).
  - `2023-12-11 Q1(d)` ($X$ 与 $\mathbf{1}_{(2,4)}(X)$ 的独立性判定) 是同型的「指示变量 + 分段分布」反例题.
- **易错**:
  - "不相关 ⇒ 独立" 只在**联合正态**族内成立.
  - $E[XY]=EX\,EY$ 是独立的**必要**条件, 用它证独立是方向错.
  - 用边缘分布判断独立 (必须用联合).
  - 把「联合正态 + 零协方差 ⇒ 独立」这一额外条件漏掉.
- **关联**: `§1 D22–D24`; `§2 T13, T14`.

### A10. 卷积: 独立 (或一般) 和的分布 (convolution)

- **技巧要点**: "find the distribution / density / mass function of $X+Y$", 或给联合密度要求和分布时用. 写 $f_{X+Y}(z)=\int f_X(z-y)f_Y(y)dy$ (独立), 不独立换成 $f_{X,Y}(z-y,y)$, 离散把 $\int$ 换成 $\sum$; 再解「$y\in\mathrm{supp}(Y)$ 且 $z-y\in\mathrm{supp}(X)$」定出**随 $z$ 变化**的积分限, 按 $z$ 分段算, 最后用 $\int f_{X+Y}=1$ 与端点值自查. 若一眼能认出参数化 (Gamma, NegBin), 用 A11 的 MGF 更快.
- **识别信号**: "find the distribution / density / mass function of $X+Y$"; 两个独立变量之和, 或给联合密度求和的分布.
- **第一步**: 写公式 —— 独立: $f_{X+Y}(z)=\int f_X(z-y)f_Y(y)dy$; 一般: $f_{X+Y}(z)=\int f_{X,Y}(z-y,y)dy$; 离散把 $\int$ 换 $\sum$.
- **核心步骤**:
  1. 找出使被积函数非零的 $y$ 范围: 同时要求 $y\in\text{supp}(Y)$ 与 $z-y\in\text{supp}(X)$ —— **这一步决定限, 也是唯一会错的地方**.
  2. 按 $z$ 的取值分段 (交集的形状会变).
  3. 算出闭式; 用 $\int f_{X+Y}=1$ 与"极限情形"自查 ($z\to$ 端点).
  4. 若能一眼认出参数化 (如 $\mathrm{Gamma}(n,\lambda)$、$\mathrm{NegBin}$), 用 MGF (A11) 更快.
- **完整例题** (`HW03 Q2`):
  - **题目** (原文): "2. Find the probability density function of $X+Y$ when $X$ and $Y$ have joint probability density function
    $$f(x,y)=\begin{cases}\frac12(x+y)e^{-(x+y)},&x,y\ge0,\\0,&\text{otherwise.}\end{cases}$$"
  - **中文翻译**: "求 $X+Y$ 的概率密度函数, 其中 $X$ 与 $Y$ 的联合概率密度函数为上式."
  - **解析**:
    1. 先看用哪条公式: 题给的是**联合**密度, 没有说独立, 所以不能用边缘乘积, 必须用一般卷积
       $$f_{X+Y}(z)=\int_{-\infty}^{\infty}f(z-y,y)\,dy .$$
       (若误用 $f_X(z-y)f_Y(y)$, 要先求两个边缘, 而且结果不对 —— 本题 $X,Y$ 不独立.)
    2. 定积分限: support 是 $y\ge0$ 且 $x=z-y\ge0$, 即
       $$0\le y\le z .$$
       同时 $f(z-y,y)\ne0$ 还要求 $z\ge0$; 若 $z<0$ 则交集为空, $f_{X+Y}(z)=0$. 这就是「积分限随 $z$ 变」的实例: 上限是 $z$, 不是常数.
    3. 代入: $x+y=(z-y)+y=z$, 故
       $$f(z-y,y)=\frac12\bigl((z-y)+y\bigr)e^{-((z-y)+y)}=\frac12z\,e^{-z},$$
       指数部分与 $y$ 无关, 可以提出积分号:
       $$f_{X+Y}(z)=\int_0^z\frac12z\,e^{-z}\,dy=\frac12z\,e^{-z}\int_0^zdy=\frac{z^2}{2}e^{-z},\qquad z\ge0 .$$
       若 $z<0$ 则 $f_{X+Y}(z)=0$.
    4. 认出分布: $\frac{z^2}{2}e^{-z}=\frac{1^3}{\Gamma(3)}z^{3-1}e^{-1\cdot z}$, 即 $X+Y\sim\mathrm{Gamma}(3,1)$, 参数 $(\alpha,\lambda)=(3,1)$.
    5. 归一自查:
       $$\int_0^\infty\frac{z^2}{2}e^{-z}dz=\frac{\Gamma(3)}{2}=\frac{2}{2}=1 .$$
       端点自查: $z=0$ 处 $f_{X+Y}(0)=0$, 与 support 左端连续; $z\to\infty$ 时 $z^2e^{-z}\to0$, 密度衰减, 形状合理.
    - 答案: $\boxed{f_{X+Y}(z)=\dfrac{z^2}{2}e^{-z}\ (z\ge0),\quad 0\ (z<0);\ \text{即}\ X+Y\sim\mathrm{Gamma}(3,1)}$
  - **为什么用这个技巧**: 题给的是联合密度而非边缘, 卷积的**一般形式** $\int f_{X,Y}(z-y,y)dy$ 正好只需要联合密度; 而 $x+y=z$ 让被积函数变成一个与 $y$ 无关的常数, 积分退化为「常数 $\times$ 区间长度 $z$」—— 这就是为什么结果是 $\frac{z^2}{2}e^{-z}$ 而不是更复杂的东西. 定限 (先 $0\le y\le z$, 再补 $z<0$ 为 0) 是本题唯一的失分点.
- **变体**:
  - `HW03 Q1` (两个独立 $\mathrm{Geom}(\alpha)$、$\mathrm{Geom}(\beta)$ 之和: $\alpha\ne\beta$ 时 $P(X+Y=n)=\dfrac{\alpha\beta\bigl((1-\alpha)^{n-1}-(1-\beta)^{n-1}\bigr)}{\beta-\alpha}$; $\alpha=\beta=p$ 时化归 $\mathrm{NegBin}(2,p)$), `Ex 2.6.7` (两个 $\mathrm{Unif}[0,1]$ 之和 ⇒ 三角形密度 $z$ / $2-z$), `Tut06 Q3(a)(b)` (归纳法证 Poisson / Gamma 可加), `Tut05 Q1` ($U=X+Y$ 的 PMF), 讲义拓展 T4 (两个独立 $\mathrm{Exp}(\lambda)$ 之和 ⇒ $\lambda^2ze^{-\lambda z}$).
  - `Ex 2.6.7` 的三角密度是「分段限」的原型: $0\le z\le1$ 与 $1<z\le2$ 两段积分限不同, 这正是本条最易错处.
- **易错**:
  - 积分限写死 (最常见); 必须"$0\le y\le z$"这种随 $z$ 变的形式.
  - 不独立时用边缘乘积 (HW03 Q2 就是这种陷阱: 必须用 $f_{X,Y}(z-y,y)$).
  - 离散几何从 $k=1$ 起, 卷积下限是 $1$ 不是 $0$.
  - **官方 sol 笔误**: HW03 Q1 官方解写 "since $X$ and $Y$ are dependent", 应为 **independent**; 后续计算按独立做, 结论正确.
- **关联**: `§2 T15`.

### A11. MGF: 识别分布 + 求矩 + 证独立 (moment generating function)

- **技巧要点**: 题面出现 "moment generating function"、"show $Z$ has the ... distribution"、"find the distribution of $\sum X_i$", 或给 $M_X(t)$ 求 $E$、$\mathrm{Var}$ 时用. 独立和先拆 $M_{\sum}(t)=\prod_iM_{X_i}(t)$ 并各自写清**存在域**; 把乘积合并指数、配方成某已知分布的 MGF 形状, 再由唯一性 (含 0 的开区间上有限且一致) 断言同分布; 求矩则用 $EX=M'(0)$、$\mathrm{Var}=M''(0)-[M'(0)]^2$.
- **识别信号**: "moment generating function", "show $Z$ has the ... distribution", "find the distribution of $\sum X_i$", 给 $M_X(t)$ 求 $E$、$\mathrm{Var}$.
- **第一步**: 写 $M_Z(t)=E[e^{tZ}]$; 若是独立和, 立刻拆成 $\prod_iM_{X_i}(t)$ (`§2 T17`).
- **核心步骤**:
  1. 逐因子写出 MGF (查 `§3 B 表`), 注意**存在域** (如 $\mathrm{Exp}$ 要 $t<\lambda$).
  2. 合并指数 / 配方, 整理成某已知分布的 MGF 形状.
  3. 引用**唯一性** (`§2 T18`) 断言同分布 —— 前提是含 0 的开区间上有限且一致.
  4. 求矩: $EX=M'(0)$, $\mathrm{Var}=M''(0)-[M'(0)]^2$ (`§2 T19`).
- **完整例题** (`Tut06 Q3(a)`):
  - **题目** (原文): "3. (a) Let $X_1,X_2,\dots,X_n$ be i.i.d. Poisson random variables with parameters $\lambda_1,\lambda_2,\dots,\lambda_n$, respectively. Prove that the sum $Y=X_1+X_2+\cdots+X_n$ is a Poisson random variable with parameter $\lambda=\lambda_1+\lambda_2+\cdots+\lambda_n$."
  - **中文翻译**: "3. (a) 设 $X_1,X_2,\dots,X_n$ 是相互独立的 Poisson 随机变量, 参数分别为 $\lambda_1,\lambda_2,\dots,\lambda_n$. 证明和 $Y=X_1+X_2+\cdots+X_n$ 是参数为 $\lambda=\lambda_1+\lambda_2+\cdots+\lambda_n$ 的 Poisson 随机变量."
  - **解析**:
    1. 记号说明: 题面写 "i.i.d." 但各 $X_i$ 的参数不同, 应读作「相互**独立**, 各自参数 $\lambda_i$」; 证明只需要独立 (同分布用不到).
    2. 逐因子 MGF: 对 $X_i\sim\mathrm{Poisson}(\lambda_i)$,
       $$M_{X_i}(t)=E[e^{tX_i}]=\sum_{k\ge0}e^{tk}e^{-\lambda_i}\frac{\lambda_i^k}{k!}=e^{-\lambda_i}\sum_{k\ge0}\frac{(\lambda_ie^{t})^k}{k!}=e^{-\lambda_i}\exp(\lambda_ie^{t})=\exp\bigl(\lambda_i(e^{t}-1)\bigr),$$
       对一切 $t\in\mathbb{R}$ 有限 (指数级数处处收敛). 这一步用了 $e^{\lambda_ie^t}=\sum_k(\lambda_ie^t)^k/k!$.
    3. 独立和的 MGF (`§2 T17`): 由 $e^{tY}=\prod_ie^{tX_i}$ 与独立性 (期望因子化, `§2 T13`),
       $$M_Y(t)=E\Bigl[\prod_{i=1}^ne^{tX_i}\Bigr]=\prod_{i=1}^nE[e^{tX_i}]=\prod_{i=1}^n\exp\bigl(\lambda_i(e^t-1)\bigr).$$
       存在域: 每个因子对一切 $t$ 有限, 交集仍是 $\mathbb{R}$, 故唯一性条件满足.
    4. 合并指数:
       $$M_Y(t)=\exp\Bigl(\sum_{i=1}^n\lambda_i(e^t-1)\Bigr)=\exp\bigl(\lambda(e^t-1)\bigr),\qquad \lambda:=\sum_{i=1}^n\lambda_i .$$
    5. 认出: $\exp(\lambda(e^t-1))$ 正是 $\mathrm{Poisson}(\lambda)$ 的 MGF. 由唯一性 (`§2 T18`, 两侧在含 0 的开区间 $\mathbb{R}$ 上有限且一致) 得
       $$Y\sim\mathrm{Poisson}\Bigl(\sum_{i=1}^n\lambda_i\Bigr).$$
    6. 顺带求矩 (以 $n=1$ 为例, 即 `Ex 2.7.5`): 记 $M(t)=e^{\lambda(e^t-1)}$, 则 $M'(t)=\lambda e^tM(t)$, $M''(t)=\lambda e^tM(t)+\lambda^2e^{2t}M(t)$; 在 $t=0$ 用 $M(0)=1$:
       $$M'(0)=\lambda,\qquad M''(0)=\lambda+\lambda^2,$$
       故 $EN=\lambda$, $\mathrm{Var}(N)=M''(0)-[M'(0)]^2=\lambda+\lambda^2-\lambda^2=\lambda$. 与 A5(c) 的阶乘矩路线一致.
    - 答案: $\boxed{M_Y(t)=\exp\bigl(\lambda(e^t-1)\bigr)\ \Rightarrow\ Y\sim\mathrm{Poisson}\Bigl(\sum_{i=1}^n\lambda_i\Bigr)}$
  - **为什么用这个技巧**: 「和的分布」若走卷积要算 $n$ 重和 / 归纳, 而 MGF 把**独立和变成乘积**, 乘积又立刻合并成同一个指数形式, 一行认出 Poisson. 唯一性把这句「MGF 形状相同」合法化为「分布相同」, 前提只是含 0 的开区间上有限 —— Poisson 的 MGF 处处有限, 条件自动满足.
- **变体**:
  - `Ex 2.7.5` (Poisson 矩), `Ex 2.7.6` (Poisson 和), `Ex 2.7.7` (正态和), `Tut05 Q4` (二维 MGF 因子化 ⇒ 独立), `Tut06 Q3(b)` (Gamma: $(\lambda/(\lambda-t))^n$), 讲义拓展 T2 (由 MGF 求几何矩).
  - `Tut05 Q4` 是「MGF 也能证独立」的用法: 联合 MGF 等于两个边缘 MGF 之积 ⇒ 独立; 同方差是 $X+Y$ 与 $X-Y$ 不相关的关键.
- **易错**:
  - 忘写存在域; 或把 $M_{X+Y}=M_XM_Y$ 用于不独立.
  - 写成 $M_X+M_Y$; 漏掉二项 / 负二项的指数 $n$、$r$.
  - 唯一性条件记错: 单点相等无效, 必须含 0 的开区间.
  - 把 $M'(0)=\lambda$ 直接当方差 (忘了 $\mathrm{Var}=M''(0)-[M'(0)]^2$).
- **关联**: `§1 D25`; `§2 T17–T19`; `§3 B 表`.

### A12. Markov / Chebyshev 估尾概率 (tail bounds)

- **技巧要点**: "use Chebyshev's inequality to bound"、"estimate the probability that ..."、"how large should $n$ be" 时用. 只有均值走 Markov, 有方差走 Chebyshev; 关键是先把目标事件**装进** $\{\lvert X-\mu\rvert\ge a\}$ 并写出事件包含关系 (不能跳过), 再代 $\mathrm{Var}(X)/a^2$; 若问样本量, 反解 $\sigma^2/(n\varepsilon^2)\le\delta\iff n\ge\sigma^2/(\delta\varepsilon^2)$.
- **识别信号**: "use Chebyshev's inequality to bound", "estimate the probability that ...", "how large should $n$ be".
- **第一步**: 若只有均值 ⇒ Markov; 有方差 ⇒ Chebyshev. 算 $\mu$ (与 $\sigma^2$).
- **核心步骤**:
  1. 把目标事件**装进** $\{\lvert X-\mu\rvert\ge a\}$: 这一步要写事件包含关系 (如 $\{X=0\}\subseteq\{\lvert X-\mu\rvert\ge\mu\}$), 不能跳过.
  2. 套 $P(\lvert X-\mu\rvert\ge a)\le\mathrm{Var}(X)/a^2$.
  3. 反解 $n$: $\sigma^2/(n\varepsilon^2)\le\delta\iff n\ge\sigma^2/(\delta\varepsilon^2)$.
- **完整例题** (`PP01 Q2(e)`):
  - **题目** (原文): "2. Suppose there are 365 different types of coupons and suppose that each time one obtains a coupon, it is equally likely to be any one of the 365 types. Let $X_n=j$ if the coupon obtained at time $n$ is of type $j\in\{1,\dots,365\}$. We assume that $X_1,\dots,X_n,\dots$ are independent with each other. For any two positive integers $n<m$, let $Y_{n,m}=1$ if the coupon obtained at time $n$ is of the same type as the coupon obtained at time $m$, and $Y_{n,m}=0$ otherwise. Denote
    $$X=\sum_{1\le n<m\le30}Y_{n,m}.$$
    (e) (5%) Use Chebyshev inequality to give an upper bound of $\mathbb{P}(X=0)$."
    (OCR 校正: 源 PDF 文本层把 $\mathbb{P}$ 读成 `JP>`、`same type` 读成 `sam type`; 此处按 PP01 §0.3 / §1.0 的校正抄录.)
  - **中文翻译**: "假设有 365 种不同的优惠券, 每次取得的券等可能地是这 365 种中的任意一种. 若第 $n$ 次取得的券属于类型 $j\in\{1,\dots,365\}$, 记 $X_n=j$. 假设 $X_1,\dots,X_n,\dots$ 相互独立. 对任意正整数 $n<m$, 若第 $n$ 次与第 $m$ 次取得的券属于同一类型, 令 $Y_{n,m}=1$, 否则 $Y_{n,m}=0$. 记 $X=\sum_{1\le n<m\le30}Y_{n,m}$. (e) (5%) 用 Chebyshev 不等式给出 $\mathbb{P}(X=0)$ 的一个上界."
  - **解析**:
    1. 先算 $E[X]$: $X$ 是 30 张券中「重复对」的个数, 下标是**无序对** $(n,m)$, $1\le n<m\le30$, 共 $\binom{30}{2}=435$ 个. 对每一对, 两次取得同型的概率是 $\frac{1}{365}$ (第一次任意, 第二次须与它相同):
       $$E[Y_{n,m}]=\sum_{j=1}^{365}P(X_n=X_m=j)=365\cdot\Bigl(\frac1{365}\Bigr)^2=\frac1{365},$$
       线性性给
       $$\mu:=E[X]=435\cdot\frac{1}{365}=\frac{87}{73}\approx1.1918>0 .$$
    2. 再算 $\mathrm{Var}(X)$: 每个 $Y_{n,m}\sim\mathrm{Bernoulli}(\frac1{365})$, 故
       $$\mathrm{Var}(Y_{n,m})=\frac1{365}\Bigl(1-\frac1{365}\Bigr)=\frac{364}{365^2}.$$
       交叉项分两种情形. 若两对 $e=\{n,m\}$, $f=\{n,l\}$ **共用一个下标**, 则
       $$P(Y_e=Y_f=1)=P(X_n=X_m=X_l)=\sum_{j=1}^{365}\Bigl(\frac1{365}\Bigr)^3=365\cdot\frac1{365^3}=\frac1{365^2},$$
       恰等于 $E[Y_e]E[Y_f]$; 若两对**不共下标** (四个下标互异), 两组券所在的时刻不相交, 两个事件独立 (各自只约束组内同型, 类型可以不同), 故同样 $P(Y_e=Y_f=1)=\frac1{365^2}$. 两种情形协方差都为 0, 于是
       $$\mathrm{Var}(X)=\sum_{n<m}\mathrm{Var}(Y_{n,m})=435\cdot\frac1{365}\cdot\frac{364}{365}=\frac{31668}{26645}\approx1.1885 .$$
    3. 关键一步 (事件包含, 不能跳): $X$ 非负, 故
       $$\{X=0\}\subseteq\{X\le0\}=\{\mu-X\ge\mu\}\subseteq\{\lvert X-\mu\rvert\ge\mu\}.$$
       其中第一个包含是 $\{X=0\}\subseteq\{X\le0\}$; 第二个是 $\{X\le0\}\iff\{\mu-X\ge\mu\}$ 且 $\mu>0$; 第三个是绝对值不小于本身.
    4. 对 $\{\lvert X-\mu\rvert\ge\mu\}$ 用 Chebyshev (`§2 T21`, 取 $a=\mu$):
       $$P(X=0)\le P(\lvert X-\mu\rvert\ge\mu)\le\frac{\mathrm{Var}(X)}{\mu^2}=\frac{435\cdot\frac{1}{365}\cdot\frac{364}{365}}{\bigl(\frac{435}{365}\bigr)^2}=\frac{364}{435}\approx0.8368 .$$
       化简: 分子 $435\cdot364/365^2$, 分母 $435^2/365^2$, 相除即 $364/435$.
    5. 合理性: 真值 $P(X=0)=\prod_{k=0}^{29}(1-\frac{k}{365})\approx0.2937$, 界 $0.837$ 很松但不违反; 且 $0.837\le1$, 量纲正确.
    - 答案: $\boxed{\mathbb{P}(X=0)\le\dfrac{364}{435}\approx0.837}$
  - **为什么用这个技巧**: 题目只说「用 Chebyshev」, 没给 $X$ 的任何分布细节, 所以胜负全在**事件包含**这一步: 必须把 $\{X=0\}$ 放进一个以 $\mu$ 为中心的偏离事件, 才能把已知的 $\mu,\sigma^2$ 代进 Chebyshev. 一旦写成 $\{\lvert X-\mu\rvert\ge\mu\}$, 剩下的只是 $\sigma^2/\mu^2$. 注意 $\mu>0$ 是这一步成立的前提.
- **变体**:
  - 讲义拓展 T3 ($\mathrm{Bin}(n,\tfrac12)$ 定 $n\ge2000$), `§2 T21` 的常见形式 $P(\lvert X-\mu\rvert<\varepsilon)\ge1-\sigma^2/\varepsilon^2$.
  - `PP01 Q2(f)` 用同一题的 $X$ 给出更紧的界 $P(X=0)\le e^{-E[X]}$ (逐因子 $1-x\le e^{-x}$), 与本条形成「一阶矩 + 指数放缩」vs「二阶矩 + Chebyshev」的对照.
- **易错**:
  - 不写事件包含就套公式 (PP01 Q2(e) 的评分点之一).
  - $a$ 与 $\mu$ 必须同量纲; 忘记减 $\mu$.
  - 需有限方差; 界通常很松 (本题真值 $\approx0.294$, 界 $0.837$).
  - 用 Markov 时 $X$ 必须非负 (本题 $X\ge0$ 成立); 若不非负要先取 $\lvert X\rvert$.
- **关联**: `§2 T20, T21`.

### A13. WLLN / CLT 数值近似 (limit theorems in computation)

- **技巧要点**: 出现 "approximately"、"$n$ large"、"estimate $P(\sum X_i>c)$" 或 i.i.d. 序列的样本均值时用. 先算 $\mu$ 与 $\sigma^2$, 把事件标准化成 $Z=(\sum X_i-n\mu)/(\sigma\sqrt n)$ 的区间 (或 $\frac{\bar X-\mu}{\sigma/\sqrt n}$), 再查 $\Phi$ 并用 $\Phi(-z)=1-\Phi(z)$. 若问「需要多大 $n$」而不是概率, 走 A12 的 Chebyshev; 答案要标明是近似.
- **识别信号**: "approximately", "$n$ large", "estimate $P(\sum X_i>c)$", i.i.d. 序列的样本均值 / 和.
- **第一步**: 算 $\mu$ 与 $\sigma^2$; 写标准化 $Z=\dfrac{\sum X_i-n\mu}{\sigma\sqrt n}\approx N(0,1)$, 或 $\dfrac{\bar X-\mu}{\sigma/\sqrt n}$.
- **核心步骤**:
  1. 把事件化成 $\{Z>z\}$ 或 $\{Z\le z\}$.
  2. 查 $\Phi$; 用 $\Phi(-z)=1-\Phi(z)$.
  3. 若题目问"需要多大 $n$"且用 Chebyshev, 走 A12; 若问"近似概率", 走 CLT.
  4. 写答案时标明这是**近似** (CLT 不是等式).
- **完整例题** (`Test01(sol) Q2`):
  - **题目** (原文): "2. Let $X_i$, $i=1,2,\dots$, be independent random variables, each being uniformly distributed over $(0,1)$. Estimate $P\bigl(\sum_{i=1}^{10}X_i>7\bigr)$."
  - **中文翻译**: "设 $X_i$, $i=1,2,\dots$ 是相互独立的随机变量, 每个都在 $(0,1)$ 上均匀分布. 估计 $P\bigl(\sum_{i=1}^{10}X_i>7\bigr)$."
  - **解析**:
    1. 算单个的均值与方差 (均匀分布, 直接用 A5 的表):
       $$\mu=E[X_i]=\int_0^1x\,dx=\frac12,\qquad \sigma^2=\mathrm{Var}(X_i)=\frac{(1-0)^2}{12}=\frac1{12}.$$
       (也可以按定义 $\int_0^1(x-\frac12)^2dx=\frac1{12}$.)
    2. 和 $S_{10}=\sum_{i=1}^{10}X_i$ 的均值与方差 (独立 ⇒ 方差可加):
       $$E[S_{10}]=10\mu=5,\qquad \mathrm{Var}(S_{10})=10\sigma^2=\frac{10}{12}=\frac56,\qquad \sigma_{S}=\sqrt{5/6}.$$
    3. 标准化并套 CLT (`§2 T23`): $\dfrac{S_{10}-5}{\sqrt{5/6}}\xrightarrow{d}N(0,1)$, 近似地
       $$P(S_{10}>7)=P\Bigl(\frac{S_{10}-5}{\sqrt{5/6}}>\frac{7-5}{\sqrt{5/6}}\Bigr)\approx1-\Phi\Bigl(\frac{2}{\sqrt{5/6}}\Bigr).$$
    4. 算数值: $\sqrt{5/6}=\sqrt{0.8333}\approx0.9129$, 故
       $$z=\frac{2}{0.9129}\approx2.1909 .$$
       查标准正态表 $\Phi(2.19)\approx0.98574$, 于是
       $$P(S_{10}>7)\approx1-0.98574=0.01426 .$$
    5. 合理性: $7$ 比均值 $5$ 高约 $2.19$ 个标准差, 尾概率应在 $1\%$ 量级, $0.014$ 合理; 又 $S_{10}\in(0,10)$, 事件 $\{S_{10}>7\}$ 非空但很小. 注意这是**近似** (CLT 不是等式), 且 $n=10$ 不算大, 精度有限.
    - 答案: $\boxed{P\bigl(\sum_{i=1}^{10}X_i>7\bigr)\approx1-\Phi(2.19)\approx0.0143}$
  - **为什么用这个技巧**: 10 个均匀变量之和的精确分布是 Irwin–Hall 多项式, 手算要分段积分十次; 而题目只说 "estimate", 正是 CLT 的信号: 只要 $\mu,\sigma^2$ 与 $n$, 标准化后查一次 $\Phi$. 记住分母是 $\sigma\sqrt n$ (和的尺度), 不是 $\sigma n$ 也不是 $\sigma$.
- **变体**:
  - 讲义拓展 T3 (同一题用 Chebyshev 给 $n\ge2000$, 与 CLT 的 $\approx385$ 对比, 说明界松), `§2 T23` 的两种等价陈述.
  - `PP01 Q2` 这类计数题若 $n$ 大, 也可用 CLT 近似, 但 $n=30$ 偏小, 本科考试更常用精确的指示变量法 (A6/A7).
- **易错**:
  - 分母写成 $\sigma n$ (应为 $\sigma\sqrt n$); 分子忘减 $n\mu$.
  - $\sigma^2$ 与 $\sigma$ 混用.
  - 用 CLT 算远离中心的尾概率 (精度差); 用 WLLN 的结论当"逐点收敛".
- **关联**: `§2 T22, T23`.

### A14. coupon collector / 占据问题 (coupon collector & occupancy)

- **技巧要点**: coupon、"collect all types"、"distinct types"、"until each outcome has occurred at least once"、occupancy 题用. 先分清问的是哪一量: 出现多少种 ⇒ 指示变量 + 线性性 (A6); 集齐时间 ⇒ 按「已见 $i$ 种」分段 $T=\sum_{i=0}^{N-1}Y_i$, $Y_i\sim\mathrm{Geom}\bigl(\frac{N-i}{N}\bigr)$; 尾概率 $P(X>n)$ ⇒ 对「第 $i$ 种一次都没出现」容斥. 段与段不必独立, 求期望只需线性性.
- **识别信号**: coupon、"collect all types"、"distinct types"、"until each outcome has occurred at least once"、occupancy、"365 天 / 365 种"、排列.
- **第一步**: 分清问的是哪一个量: **(i) 已出现的种类数** ($\Rightarrow$ 指示变量, A6) 还是 **(ii) 集齐所需时间** ($\Rightarrow$ 几何分段) 还是 **(iii) 尾概率 $P(X>n)$** ($\Rightarrow$ 容斥).
- **核心步骤**:
  1. 种类数: $D=\sum_j\mathbf{1}_{\{N_j\ge1\}}$, $ED=\sum_j\bigl(1-(1-p_j)^n\bigr)$.
  2. 集齐时间: $T=\sum_{i=0}^{N-1}Y_i$, $Y_i\sim\mathrm{Geom}\bigl(\tfrac{N-i}{N}\bigr)$, $ET=N\sum_{j=1}^N\tfrac1j=NH_N$.
  3. 尾概率: $A_i=\{\text{前 }n\text{ 次无第 }i\text{ 种}\}$, $P(A_i)=(1-p_i)^n$, 再用容斥; $P(X=n)=P(X>n-1)-P(X>n)$.
  4. "$X=0$ / 全不同" 型: 写成 $\prod_{k=0}^{n-1}(1-\tfrac{k}{N})$ 并逐因子放缩.
- **完整例题** (`Tut03 Q3(a)(b)(c)`):
  - **题目** (原文): "3. Suppose that independent trials, each of which results in any of $m$ possible outcomes with respective probabilities $p_1,\dots,p_m$, $\sum_{i=1}^mp_i=1$, are continually performed. Let $X$ denote the number of trials needed until each outcome has occurred at least once. (a) If $m=2$, show that for any $n\ge1$, we have $P(X>n)=(1-p_1)^n+(1-p_2)^n$. (b) Find $P(X>n)$ for general $m\ge2$. (c) Find $P(X=n)$. Hint: You may use the result in Homework 1 Question 1."
  - **中文翻译**: "3. 假设独立重复进行试验, 每次试验以概率 $p_1,\dots,p_m$ 产生 $m$ 种可能结果之一, $\sum_{i=1}^mp_i=1$. 令 $X$ 表示直到每种结果都至少出现一次所需的试验次数. (a) 若 $m=2$, 证明对任意 $n\ge1$ 有 $P(X>n)=(1-p_1)^n+(1-p_2)^n$. (b) 对一般的 $m\ge2$ 求 $P(X>n)$. (c) 求 $P(X=n)$. 提示: 可用 Homework 1 Question 1 的结论."
  - **解析**:
    1. 统一记号: 对 $i=1,\dots,m$ 令
       $$A_i=\{\text{前 }n\text{ 次试验中结果 }i\text{ 一次都没出现}\}.$$
       由各次试验独立, $P(A_i)=(1-p_i)^n$. 「$n$ 次后仍未集齐」= 至少有一种结果没出现, 即 $\{X>n\}=\bigcup_{i=1}^mA_i$. 这是全题的框架: 把「集齐」翻译成「并」, 再用容斥.
    2. (a) $m=2$: 此时 $A_1=\{\text{前 }n\text{ 次全是结果 }2\}$, $A_2=\{\text{前 }n\text{ 次全是结果 }1\}$. 因 $n\ge1$, 两者不能同时发生: 每次试验只能是 $1$ 或 $2$, 不可能「全是 $2$」又「全是 $1$」, 故 $A_1\cap A_2=\varnothing$ (也可算 $P(A_1\cap A_2)=(1-p_1-p_2)^n=0^n=0$). 于是
       $$P(X>n)=P(A_1\cup A_2)=P(A_1)+P(A_2)=(1-p_1)^n+(1-p_2)^n .$$
    3. (b) 一般 $m$: 对指标集 $I\subseteq\{1,\dots,m\}$, $\lvert I\rvert=k$, $\bigcap_{i\in I}A_i$ = 前 $n$ 次都避开了这 $k$ 种结果, 每次的概率是 $1-\sum_{i\in I}p_i$, 故
       $$P\Bigl(\bigcap_{i\in I}A_i\Bigr)=\Bigl(1-\sum_{i\in I}p_i\Bigr)^n .$$
       对 $\bigcup_iA_i$ 用容斥 (对称形式, 按 $k$ 分组):
       $$P(X>n)=\sum_{k=1}^m(-1)^{k+1}\sum_{\lvert I\rvert=k}\Bigl(1-\sum_{i\in I}p_i\Bigr)^n .$$
    4. (b) 化简: $k=m$ 时 $\sum_{i\in I}p_i=\sum_{i=1}^mp_i=1$, 该项为 $0^n=0$ ($n\ge1$), 可以去掉, 于是
       $$P(X>n)=\sum_{k=1}^{m-1}(-1)^{k+1}\sum_{1\le i_1<\cdots<i_k\le m}\Bigl(1-\sum_{\ell=1}^kp_{i_\ell}\Bigr)^n .$$
       (这就是官方解的最终形式; $k=m$ 项为 0 是它只写到 $m-1$ 的理由.)
    5. (c) 用差: $\{X>n\}\subseteq\{X>n-1\}$ 且 $\{X=n\}=\{X>n-1\}\setminus\{X>n\}$, 故
       $$P(X=n)=P(X>n-1)-P(X>n).$$
       把 (b) 的式子逐项相减. 记 $s_I=\sum_{i\in I}p_i$, 则对每一项用恒等式
       $$(1-s_I)^{n-1}-(1-s_I)^{n}=s_I\,(1-s_I)^{n-1},$$
       得
       $$P(X=n)=\sum_{k=1}^{m-1}(-1)^{k+1}\sum_{1\le i_1<\cdots<i_k\le m}\Bigl(\sum_{\ell=1}^kp_{i_\ell}\Bigr)\Bigl(1-\sum_{\ell=1}^kp_{i_\ell}\Bigr)^{n-1}.$$
       注意 $X\ge m\ge2$, 故这个式子实际只在 $n\ge m$ 时取非零值; 对 $n<m$ 它算出来是 0, 与 $P(X=n)=0$ 相容.
    6. 自查 ($m=2$): 公式给 $P(X=n)=p_1(1-p_1)^{n-1}+p_2(1-p_2)^{n-1}$ ($n\ge2$), 正是「前 $n-1$ 次全是结果 2 且第 $n$ 次是结果 1」与「前 $n-1$ 次全是结果 1 且第 $n$ 次是结果 2」两种互斥情形之和. 归一性:
       $$\sum_{n\ge2}p_1(1-p_1)^{n-1}=p_1\cdot\frac{1-p_1}{1-(1-p_1)}=1-p_1,$$
       同理第二项 $=1-p_2$, 相加得 $2-(p_1+p_2)=1$ ✓.
    - 答案: (a) $\boxed{P(X>n)=(1-p_1)^n+(1-p_2)^n}$; (b) $\boxed{P(X>n)=\sum_{k=1}^{m-1}(-1)^{k+1}\sum_{\lvert I\rvert=k}\bigl(1-\sum_{i\in I}p_i\bigr)^n}$; (c) $\boxed{P(X=n)=\sum_{k=1}^{m-1}(-1)^{k+1}\sum_{\lvert I\rvert=k}\bigl(\sum_{i\in I}p_i\bigr)\bigl(1-\sum_{i\in I}p_i\bigr)^{n-1}}$
  - **为什么用这个技巧**: 「集齐」= 「没有任何一种缺席」, 它的补是「至少一种缺席」, 于是尾概率 $P(X>n)$ 天然写成 $m$ 个事件的并 —— 容斥是唯一能精确处理这种并的工具. 一旦拿到 $P(X>n)$, 单点概率 $P(X=n)$ 就靠 $\{X>n-1\}\setminus\{X>n\}$ 差分, 并把 $(1-s)^{n-1}-(1-s)^n=s(1-s)^{n-1}$ 用上. 这条路线不用几何分段, 也能得到精确式; 若要**期望**, 则几何分段 $ET=NH_N$ 更快 (见变体).
- **变体**:
  - `Ex 2.5.9` / `Ex 2.5.10` (双结论: 种类数期望 / 集齐时间期望 $NH_N$), `PP01 Q2(a)` (30 张券不同种类数), `PP01 Q2(f)` ($X=0$ 的乘积形式 + $1-x\le e^{-x}$), `PP01 Q3(a)` (365 张覆盖 365 种 = 排列, 概率 $365!\prod_ip_i$).
  - `Ex 2.5.10` 的几何分段: 已见 $i$ 种时下一次抽到新种类的概率 $p_i=\frac{N-i}{N}$, 故 $Y_i\sim\mathrm{Geom}(p_i)$, $ET=\sum_{i=0}^{N-1}\frac{N}{N-i}=NH_N\approx N\log N$; 各段不必独立, 期望用线性性即可.
- **易错**:
  - 阶段概率写成 $\tfrac{i}{N}$ (应为 $\tfrac{N-i}{N}$).
  - 容斥漏项 / 把 $k=m$ 的项写进去 (它是 0); **官方 sol 在 $k=m$ 那一行的 $(1-\sum p)$ 漏了指数 $n$ (排版笔误), 该项仍为 0, 结果不受影响**.
  - 把 $T$ 当成单个几何; 认为各段必须独立才能用线性性 (不必).
  - $P(X=n)$ 用 $P(X>n)-P(X>n+1)$ 与用 $P(X>n-1)-P(X>n)$ 方向搞反.
- **关联**: `§1 D5`; `§2 T12`.

### A15. 分布族辨识与建模 (choosing the right family)

- **技巧要点**: 文字场景、没有显式给分布, 要你写出「分布名 + 参数 + PMF/PDF」或比较两个方案时用. 先答三问 —— (i) 试验次数固定还是成功次数固定? (ii) 是计数还是等待时间? (iii) 离散还是连续? —— 再查选族表定族与参数; 比较方案时把问题化成尾概率 (如 $P(X_4\ge2)$) 再作差 / 比大小, 最后写清 support 与归一.
- **识别信号**: 文字场景, 没有显式给分布; 要你写出 "分布名 + 参数 + PMF/PDF" 或比较两个方案.
- **第一步**: 回答三个问题 —— (i) 试验次数固定还是成功次数固定? (ii) 是计数还是等待时间? (iii) 是离散还是连续?
- **核心步骤**:
  1. 用下方「选族表」选族 (先判离散 / 连续, 再判"固定 $n$"还是"固定成功次数").
  2. 写出 support 与 PMF/PDF (含归一).
  3. 比较方案时把问题化归为尾概率 (如 $P(X\ge\tfrac n2)$) 再比.

**选族表**:

| 场景关键词 | 族 | 参数 |
|---|---|---|
| $n$ 次独立试验中的成功次数 | $\mathrm{Bin}(n,p)$ | 试验数、成功概率 |
| 首次成功所需次数 | $\mathrm{Geom}(p)$ | 从 1 起 |
| 第 $r$ 次成功所需次数 | $\mathrm{NegBin}(r,p)$ | 从 $r$ 起 |
| 稀有事件计数 (区间 / 时间 / 张数) | $\mathrm{Poisson}(\lambda)$ | 均值 = 方差 |
| 区间上等可能 | $\mathrm{Unif}[a,b]$ | 长度比 |
| 无记忆等待 | $\mathrm{Exp}(\lambda)$ | 速率 |
| $n$ 个独立 $\mathrm{Exp}(\lambda)$ 之和 / 第 $n$ 次到达 | $\mathrm{Gamma}(n,\lambda)$ | shape $n$, rate $\lambda$ |
| 大量独立小量之和 | $N$ (CLT 近似) | 均值、方差 |

- **完整例题** (`Tut03 Q1`):
  - **题目** (原文): "1. Suppose that an airplane engine will fail, when in flight, with probability $1-p$ independently from engine to engine. Assume that the airplane will make a successful flight if at least 50 percent of its engines remain operative. For what values of $p$ are a four-engine plane preferable to a two-engine plane?"
  - **中文翻译**: "假设飞机发动机在飞行中失效的概率为 $1-p$, 且各发动机之间相互独立. 假定当至少 50% 的发动机保持运转时, 飞机能成功飞行. 对哪些 $p$ 值, 四引擎飞机比两引擎飞机更可取?"
  - **解析**:
    1. 选族: 引擎数 $n$ 固定 ($n=4$ 或 $2$), 每个引擎独立地以概率 $p$ 运转 —— 这正是「$n$ 次独立试验的成功次数」, 故
       $$X_n=\text{运转的引擎数}\sim\mathrm{Bin}(n,p),\qquad P(X_n=k)=\binom nk p^k(1-p)^{n-k},\ k=0,\dots,n .$$
       这一步是 A15 的核心: 先答「试验次数固定 ⇒ 二项」, 再写参数.
    2. 翻译「至少 50% 运转」: 四引擎要 $X_4\ge2$, 两引擎要 $X_2\ge1$. 分别展开:
       $$P(X_4\ge2)=\binom42p^2(1-p)^2+\binom43p^3(1-p)+\binom44p^4=6p^2(1-p)^2+4p^3(1-p)+p^4,$$
       $$P(X_2\ge1)=\binom21p(1-p)+\binom22p^2=2p(1-p)+p^2 .$$
    3. 比较: 四引擎更可取 $\iff P(X_4\ge2)\ge P(X_2\ge1)$. 作差并因式分解:
       $$6p^2(1-p)^2+4p^3(1-p)+p^4-2p(1-p)-p^2 .$$
       逐项展开: $6p^2(1-2p+p^2)=6p^2-12p^3+6p^4$; $4p^3(1-p)=4p^3-4p^4$; 加上 $p^4$ 得 $6p^2-8p^3+3p^4$; 再减 $2p(1-p)+p^2=2p-p^2$:
       $$=3p^4-8p^3+7p^2-2p=p\,(3p^3-8p^2+7p-2)=p\,(3p-2)(p-1)^2 .$$
       (验证: $(3p-2)(p^2-2p+1)=3p^3-6p^2+3p-2p^2+4p-2=3p^3-8p^2+7p-2$.)
    4. 定号: $p\in[0,1]$, 故 $p\ge0$ 且 $(1-p)^2\ge0$; 符号完全由 $3p-2$ 决定. 于是
       $$P(X_4\ge2)\ge P(X_2\ge1)\iff 3p-2\ge0\iff p\ge\frac23 .$$
    5. 端点 / 直观自查: $p=1$ 时两种飞机都必然成功, 差为 0 (公式给 $1\cdot(1)^2\cdot1=0$ ✓); $p=\frac23$ 时恰好相等; $p<\frac23$ 时四引擎反而更差 (引擎越多, 失效的机会越多). 与「至少一半」这个 50% 门槛一致.
    - 答案: $\boxed{p\ge\dfrac23}$ (即 $\frac23\le p\le1$ 时四引擎更可取)
  - **为什么用这个技巧**: 题面全是文字 (失效、运转、至少 50%), 没有任何 $P(X=k)$ 的提示; 先把它翻译成「固定 $n$ 次独立试验的成功次数」就锁定 $\mathrm{Bin}(n,p)$, 之后 $\ge$ 门槛变成尾概率, 比较两个方案变成作差因式分解. 若族选错 (如用几何 / Poisson), 后面的式子全无意义.
- **变体**:
  - `Tut03 Q2` (负二项 PMF 的组合解释), `HW02 Q1` ($X=2H-n$: 先定 support $\{-3,-1,1,3\}$, 再列 PMF $\tfrac18,\tfrac38,\tfrac38,\tfrac18$), `PP01 Q2(b)` ($N_1\sim\mathrm{Bin}(30,\tfrac1{365})$), `Test01 with solution Q6` (Poisson 混合: $E X=6.6$, $P(X=0)=0.6e^{-9}+0.4e^{-3}$, $\mathrm{Var}=15.24$; 方差分解主文档 **Part03** 全方差), `Tut03 Q4` (Geom / Exp 无记忆性: 条件概率计算 cross-ref **Part01**).
  - `HW03 Q1` (两个几何之和 = 负二项) 与 `Tut06 Q3(b)` (指数之和 = Gamma) 是「族的可加性」例子, 说明选族之后还要知道族对加法封闭.
- **易错**:
  - "至少一半"对四发是 $\ge2$ 不是 $\ge3$; 对两发是 $\ge1$.
  - 参数化 (rate vs scale; 从 0 起 vs 从 1 起).
  - 独立性 / 同一 $p$ 缺一不可; Poisson 极限的条件是 $np_n\to\lambda$.
  - 把「失效概率 $1-p$」当成成功概率 $p$ 代入.
- **关联**: `§1 D4–D14`; `§2 T2`; `§1 D7, D12`.

### A16. min / max 与次序统计量 (order statistics)

- **技巧要点**: $M=\max$, $m=\min$, "both / at least one / the larger / the smaller", 或 $(\min,\max)$ 的联合分布时用. 一律从**尾部事件**走: $\{M\le x\}=\bigcap_i\{X_i\le x\}$, $\{m>x\}=\bigcap_i\{X_i>x\}$; i.i.d. 时 $F_M=F^n$, $F_m=1-(1-F)^n$, 求导得 $f_M=nF^{n-1}f$, $f_m=n(1-F)^{n-1}f$; 联合分布用二对一变换 (两支 $\lvert\det J\rvert$ 相加) 或先算联合 CDF 再混合偏导.
- **识别信号**: $\min$, $\max$, "both", "at least one", "the larger / smaller of", 或 $(\min,\max)$ 的联合分布.
- **第一步**: 用**尾部事件**, 不要直接对密度下手.
- **核心步骤**:
  1. $\{M\le x\}=\bigcap_i\{X_i\le x\}$, $\{m>x\}=\bigcap_i\{X_i>x\}$.
  2. i.i.d. 时 $F_M=F^n$, $F_m=1-(1-F)^n$; 非 i.i.d. 时 $F_M=\prod_iF_i$.
  3. 求导: $f_M=nF^{n-1}f$, $f_m=n(1-F)^{n-1}f$.
  4. $(\min,\max)$ 的联合: 二维变换 (二对一映射) 或先算联合 CDF 再混合偏导; 或直接在正方形上做**面积法**.
- **完整例题** (`PP01 Q1(d)(e)(h)`):
  - **题目** (原文): "1. Let $U_1$ and $U_2$ be two independent uniform random variables in $(0,1)$. Denote $X=\min(U_1,U_2)$ and $Y=\max(U_1,U_2)$. Let $0<s<t<1$.
    (d) (3%) What is $\mathbb{P}(X<s)$?
    (e) (3%) What is the probability density function of $X$?
    (h) (5%) What is the joint probability density function of $X$ and $Y$?"
    (OCR 校正: 源 PDF 文本层把 $\mathbb{P}$ 读成 `JP>`、$0<s<t<1$ 读成 `O < s < t < l`; 此处按 PP01 §1.0 的校正抄录.)
  - **中文翻译**: "设 $U_1$ 与 $U_2$ 是 $(0,1)$ 上两个相互独立的均匀随机变量. 记 $X=\min(U_1,U_2)$, $Y=\max(U_1,U_2)$. 设 $0<s<t<1$. (d) (3%) 求 $\mathbb{P}(X<s)$. (e) (3%) 求 $X$ 的概率密度函数. (h) (5%) 求 $X$ 与 $Y$ 的联合概率密度函数."
  - **解析**:
    1. 尾部事件 (min 的标准入口): $\{X\ge s\}=\{U_1\ge s\}\cap\{U_2\ge s\}$. 由独立,
       $$P(X\ge s)=P(U_1\ge s)P(U_2\ge s)=(1-s)^2 .$$
    2. (d) 取补:
       $$P(X<s)=1-P(X\ge s)=1-(1-s)^2=2s-s^2,\qquad 0<s<1 .$$
       (分布连续, $\ge$ 与 $>$ 无差别, 所以直接用 $\{X\ge s\}$ 的补即可.)
    3. (e) 写成 CDF: 对 $0\le x\le1$,
       $$F_X(x)=P(X\le x)=1-P(X>x)=1-(1-x)^2=2x-x^2 ;$$
       而 $x<0$ 时 $F_X=0$, $x>1$ 时 $F_X=1$. 求导:
       $$f_X(x)=F_X'(x)=2-2x=2(1-x),\qquad 0<x<1,$$
       其余为 0. 自查: $\int_0^12(1-x)dx=2\bigl[x-\frac{x^2}{2}\bigr]_0^1=2\cdot\frac12=1$ ✓.
    4. (h) 用二对一变换: 映射 $\Phi(u_1,u_2)=(\min,\max)$ 把正方形 $(0,1)^2$ (去掉对角线) 映到三角形 $0<x<y<1$, 且是**二对一**: 给定 $(x,y)$ 有两个原像 $(x,y)$ 与 $(y,x)$. 每个分支的 Jacobian 行列式为 $\pm1$, 故 $\lvert\det J\rvert=1$; 两支相加:
       $$f_{X,Y}(x,y)=f_U(x)f_U(y)+f_U(y)f_U(x)=1\cdot1+1\cdot1=2,\qquad 0<x<y<1,$$
       其余为 0.
    5. (h) 联合 CDF 交叉验证: 对 $0<x<y<1$,
       $$P(X\le x,\ Y\le y)=P(Y\le y)-P(X>x,\ Y\le y)=y^2-(y-x)^2=2xy-x^2 .$$
       这里 $P(Y\le y)=y^2$ (两个都在 $(0,y]$ 内), $P(X>x,Y\le y)$ = 两个都在 $(x,y]$ 内 $=(y-x)^2$. 于是
       $$\frac{\partial^2}{\partial x\,\partial y}(2xy-x^2)=2,$$
       与上面的 $f_{X,Y}=2$ 一致.
    6. 边缘自查: 对 $0<x<1$,
       $$f_X(x)=\int_x^12\,dy=2(1-x),$$
       正是 (e) 的答案; 同理 $f_Y(y)=\int_0^y2\,dx=2y$. 又 $f_{X,Y}=2\ne 2(1-x)\cdot2y=f_Xf_Y$, 故 $X,Y$ **不独立** (support 是三角形, 不是正方形).
    - 答案: (d) $\boxed{P(X<s)=2s-s^2}$; (e) $\boxed{f_X(x)=2(1-x)\ (0<x<1),\ 0\ \text{otherwise}}$; (h) $\boxed{f_{X,Y}(x,y)=2\ (0<x<y<1),\ 0\ \text{otherwise}}$
  - **为什么用这个技巧**: min / max 的分布若直接对密度下手, 会陷入「谁大谁小」的分类; 而 $\{X\ge s\}$ 与 $\{Y\le y\}$ 都是**交**事件, 独立性让它们直接乘出 $(1-s)^2$ 与 $y^2$. 联合分布则用「二对一变换两支相加」, 一步得常数密度 2; 用联合 CDF 的 $y^2-(y-x)^2$ 交叉验证, 可以确认没有漏掉一支或写错 support.
- **变体**:
  - `HW02 Q3` (一般 $n$: $F_{\max}=F^n$, $F_{\min}=1-(1-F)^n$), `Tut05 Q2` ($n=2$ 的密度), `PP01 Q1(g)` ($P(X<s,Y<t)$ 用面积减法: $t^2-(t-s)^2$).
  - `Ex 2.1.4` 的剪绳 $L=\min\{U,1-U\}$ 也是 min 型, 但 support 变为 $[0,\frac12]$, 用尾部事件同样两行.
- **易错**:
  - 把 $f_M$ 写成 $f^n$ 或 $f_{X,Y}=f_Xf_Y$ (min/max 不独立).
  - 忘 $\lvert\det J\rvert$ 的"两支相加" ⇒ 密度少一半, 归一化暴露.
  - support 写成正方形 (应为三角形 $0<x<y<1$).
  - 非 i.i.d. 时 $F_M=\prod_iF_i$ 而不是 $F^n$; 不独立时 $\{M\le x\}$ 不能因子化.
- **关联**: `§1 D21`; `§2 T10, T15`; `Part03` 二维变换.

### A17. 逆变换采样 (inverse transform sampling)

- **技巧要点**: 「如何用均匀随机数生成分布 $F$ 的样本」或「证明 $F^{-1}(U)$ 与 $X$ 同分布」时用. 取**广义逆** $F^{-1}(u)=\inf\{x:F(x)\ge u\}$ (连续严格增时就是通常反函数), 全部证明压在等价式 $F^{-1}(u)\le x\iff u\le F(x)$ 上: 「$\Leftarrow$」用 $F$ 单调, 「$\Rightarrow$」用 $F$ 右连续. 于是 $P(F^{-1}(U)\le x)=P(U\le F(x))=F(x)$, 分布相同; 不需要 $F$ 连续或可微.
- **识别信号**: "how to generate random numbers from distribution $F$", "prove $F^{-1}(U)$ has the same distribution as $X$", 或题目出现 $\inf\{x:F(x)\ge u\}$.
- **做法** (来自 K11):
  1. 写出目标 CDF $F$ (连续严格增时用通常反函数; 否则用广义逆 $\inf\{x:F(x)\ge u\}$).
  2. 令 $X=F^{-1}(U)$, $U\sim\mathrm{Unif}[0,1]$.
  3. 验算 $P(X\le x)=P(U\le F(x))=F(x)$.
- **完整例题** (`Tut04 Q3`):
  - **题目** (原文): "3. Prove the Inverse transform sampling for general random variable $X$. i.e. For any random variable $X$ (with c.d.f $F$) and $U\sim U[0,1]$, the random variable $F^{-1}(U)$ has the same distribution as $X$, where $F^{-1}:[0,1]\to\mathbb{R}$ is defined as
    $$F^{-1}(u)=\inf\{x\mid F(x)\ge u\}.$$"
  - **中文翻译**: "3. 对一般的随机变量 $X$ 证明逆变换采样. 即: 对任意随机变量 $X$ (其累积分布函数为 $F$) 与 $U\sim U[0,1]$, 随机变量 $F^{-1}(U)$ 与 $X$ 同分布, 其中 $F^{-1}:[0,1]\to\mathbb{R}$ 定义为 $F^{-1}(u)=\inf\{x\mid F(x)\ge u\}$."
  - **解析**:
    1. 先确认 $F^{-1}$ 良定义: 对 $u\in(0,1)$, 集合 $A_u=\{x:F(x)\ge u\}$ 非空 (因 $F(x)\to1$ 当 $x\to+\infty$) 且下有界 (因 $F(x)\to0$ 当 $x\to-\infty$), 故 $\inf$ 是有限实数. 又 $F$ 单调不降, $A_u$ 是右半直线 $[F^{-1}(u),\infty)$, 所以 $F^{-1}(u)$ 就是 $A_u$ 的左端点.
    2. 关键引理 1: $F\bigl(F^{-1}(u)\bigr)\ge u$. 证明用**右连续**: 取 $y_n=F^{-1}(u)+\frac1n\downarrow F^{-1}(u)$. 因 $y_n>F^{-1}(u)=\inf A_u$, 存在 $x_n\in A_u$ 使 $x_n<y_n$ (否则 $\inf A_u\ge y_n$); 由单调性 $F(y_n)\ge F(x_n)\ge u$. 令 $n\to\infty$, 由右连续 $F(F^{-1}(u))=\lim_nF(y_n)\ge u$.
    3. 关键引理 2 (**等价式**): 对任意 $x\in\mathbb{R}$, $u\in(0,1)$,
       $$F^{-1}(u)\le x\iff u\le F(x).$$
       「$\Leftarrow$」: 若 $u\le F(x)$, 则 $x\in A_u$, 故 $\inf A_u\le x$, 即 $F^{-1}(u)\le x$.
       「$\Rightarrow$」: 若 $F^{-1}(u)\le x$, 由 $F$ 单调得 $F(F^{-1}(u))\le F(x)$; 再由引理 1 得 $u\le F(F^{-1}(u))\le F(x)$.
       两个方向都只用 $F$ 单调 + 右连续, 没有用到连续性或严格增.
    4. 分布相同: 记 $Z=F^{-1}(U)$. 对任意 $x\in\mathbb{R}$,
       $$F_Z(x)=P(Z\le x)=P\bigl(F^{-1}(U)\le x\bigr)=P\bigl(U\le F(x)\bigr),$$
       最后一步用引理 2 的等价式.
    5. 用 $U\sim\mathrm{Unif}[0,1]$: 对 $t\in[0,1]$, $P(U\le t)=t$ (端点不影响); 而 $F(x)\in[0,1]$, 故
       $$F_Z(x)=P\bigl(U\le F(x)\bigr)=F(x).$$
       即 $Z$ 与 $X$ 的 CDF 处处相等, 故同分布.
    6. 边界说明: $u=0$ 时 $A_0=\mathbb{R}$, $\inf=-\infty$, 但 $P(U=0)=0$, 可任取 $F^{-1}(0)$ (如取 $-\infty$ 或任意分位点) 而不影响分布; $u=1$ 时 $F^{-1}(1)=\inf\{x:F(x)=1\}$ 是支撑的右端点, 同样只在零概率点上有别. 故只需对 $u\in(0,1)$ 证明.
    7. 特例对照: 若 $F$ 连续且严格增, $F^{-1}$ 就是通常反函数, 引理 2 的「$\Rightarrow$」直接由 $F^{-1}(u)\le x\iff u\le F(x)$ (两边同施 $F$) 得到, 证明退化为两行 —— 这正是 `Prop 2.3.4` 的连续严格增版; 广义逆版覆盖了跳跃型 (离散) CDF, 所以对**任意**随机变量都成立.
    - 答案: $\boxed{P\bigl(F^{-1}(U)\le x\bigr)=F(x)\ \text{对一切}\ x,\ \text{故}\ F^{-1}(U)\overset{d}{=}X}$
  - **为什么用这个技巧**: 要证「同分布」, 只需证 CDF 相等; 而 $F^{-1}(U)$ 的 CDF 里唯一的信息是事件 $\{F^{-1}(U)\le x\}$, 把它换成 $\{U\le F(x)\}$ 之后, 均匀分布立刻给出 $F(x)$. 整个证明只有一个技术点 —— 等价式中「$\Rightarrow$」需要 $F(F^{-1}(u))\ge u$, 而这正是右连续提供的; 这也解释了为什么定义里必须用 $\inf$ 的广义逆, 而不能用通常反函数 (跳跃点会漏).
- **变体**:
  - `Prop 2.3.4` (连续严格增版): 证明只需 $F^{-1}(U)\le x\iff U\le F(x)$, 两行完成; 是本条的特例.
  - `Tut04 Q3` (广义逆版, 即本条的完整例题); 若要生成具体分布: $\mathrm{Exp}(\lambda)$ 取 $F^{-1}(u)=-\frac1\lambda\ln(1-u)$, $\mathrm{Unif}[a,b]$ 取 $a+(b-a)u$.
- **易错**:
  - 反函数写错 (先解 $F(x)=u$ 再验端点); 忘记 $F$ 的值域是 $[0,1]$.
  - 跳跃型 CDF 用通常反函数会漏点 (必须用广义逆 $\inf$).
  - 把 $P(U\le F(x))$ 写成 $P(U\le x)$ (自变量是 $F(x)$ 不是 $x$).
  - 忘记验证 $F(F^{-1}(u))\ge u$ —— 这一步是「$\Rightarrow$」的全部依据.
- **关联**: `§1 D10, D11`; `§2 T4`.

## 2. 证明 archetypes

### P1. c.d.f. 的基本性质 (basic properties of a c.d.f.)

- **陈述**: $F_X(x)=P(X\le x)$. 则 (i) 非降; (ii) $F_X(-\infty)=0$, $F_X(+\infty)=1$; (iii) 右连续 $F_X(x)=F_X(x+)$; (iv) 左极限存在且 $F_X(x-)=P(X<x)$; (v) $P(X=x)=F_X(x)-F_X(x-)$.
- **证明思路**: 全部化成**单调事件列 + 概率的连续性** (Part01 T14). 关键是"把 $x$ 的极限翻译成事件的极限".
- **关键步骤**:
  1. (i) $a\le b\Rightarrow\{X\le a\}\subseteq\{X\le b\}$, 用概率单调性.
  2. $x_n\downarrow-\infty\Rightarrow\{X\le x_n\}\downarrow\varnothing$; $y_n\uparrow+\infty\Rightarrow\{X\le y_n\}\uparrow S$ ⇒ (ii).
  3. $h_n\downarrow0\Rightarrow\{X\le x+h_n\}\downarrow\{X\le x\}$ ⇒ (iii); 同理 $\{X\le x-h_n\}\uparrow\{X<x\}$ ⇒ (iv).
  4. (v) 用不交分解 $\{X\le x\}=\{X<x\}\dot\cup\{X=x\}$ 相减.
- **考法**: 给一个分段函数问"是否为 c.d.f." (考三段: 单调、端点、右连续); 或要求"用概率连续性证明右连续". 也可作为求 $P(X=x)$ 的依据.
- **来源**: `Prop 2.1.7`; 讲义 §2.1.3 给全证明; `题集02` P1.

### P2. LOTUS

- **陈述**: $E[g(X)]=\int g(x)f_X(x)dx$ (或 $\sum g(x)p_X(x)$), 只要期望存在.
- **证明思路**: 令 $Y=g(X)$; 按 $g$ 的**取值分组** (level sets), 把 $P(Y=y)$ 写成 $\sum_{x:g(x)=y}p_X(x)$, 再交换求和.
- **关键步骤**:
  1. $EY=\sum_y y\,P(Y=y)$.
  2. $P(Y=y)=\sum_{x:g(x)=y}p_X(x)$ (分组要覆盖全部 support).
  3. 代回: $\sum_y y\sum_{x:g(x)=y}p_X(x)=\sum_x g(x)p_X(x)$.
  4. 连续版: 先对简单函数 (指示的线性组合) 验证, 再用单调收敛; 本课只要求会用结论.
- **考法**: "证明 $E[g(X)]$ 可直接用 $f_X$ 计算"; 或作为"为什么不先求 $g(X)$ 的分布"的解释.
- **来源**: `Prop 2.4.5`; `题集02` P9.

### P3. 方差公式与仿射变换

- **陈述**: (i) $\mathrm{Var}(X)=E[X^2]-(EX)^2$ (需 $E[X^2]<\infty$); (ii) $\mathrm{Var}(aX+b)=a^2\mathrm{Var}(X)$.
- **证明思路**: 把 $(X-EX)^2$ 展开, 用线性性; 仿射版先算 $E(aX+b)$, 再看偏差 $a(X-EX)$.
- **关键步骤**:
  1. $(X-EX)^2=X^2-2X\,EX+(EX)^2$.
  2. 逐项取期望 ($EX$ 是常数): $E[X^2]-2(EX)^2+(EX)^2=E[X^2]-(EX)^2$.
  3. 仿射: $aX+b-E(aX+b)=a(X-EX)$; 平方取期望得 $a^2\mathrm{Var}(X)$.
- **考法**: 给 $E[X]$、$E[X^2]$ 求 $\mathrm{Var}$; 或"标准化后方差为 1".
- **来源**: `Prop 2.4.8, 2.4.9`; `题集02` P10.

### P4. 卷积公式

- **陈述**: 独立时 $f_{X+Y}(z)=\int f_X(z-y)f_Y(y)dy$; 一般时 $f_{X+Y}(z)=\int f_{X,Y}(z-y,y)dy$; 离散把积分换成 $\sum_x p_X(x)p_Y(z-x)$.
- **证明思路**: 从 $F_Z(z)=P(X+Y\le z)$ 出发, 在区域 $\{x+y\le z\}$ 上积联合密度, 作换元 $(x,y)\mapsto(s=x+y,\ y)$ (Jacobian 为 1), 把上限变成 $z$, 再对 $z$ 求导.
- **关键步骤**:
  1. $F_Z(z)=\iint_{\{x+y\le z\}}f_X(x)f_Y(y)dxdy$ (独立才可拆).
  2. 换元 $s=x+y$: $F_Z(z)=\int_{-\infty}^{z}\Bigl(\int f_X(s-y)f_Y(y)dy\Bigr)ds$.
  3. 微积分基本定理: 被积函数就是 $f_Z(z)$.
  4. 不独立时把 $f_X(x)f_Y(y)$ 换成 $f_{X,Y}(x,y)$, 得一般式.
- **考法**: 推导卷积; 或直接用 (HW03 Q1/Q2). 常与 A10 连用: P4 给公式, A10 给"定限".
- **来源**: 讲义 §2.6.4; `题集02` P15; `HW03 Q1, Q2`.

### P5. 独立和的 MGF 与唯一性

- **陈述**: 独立时 $M_{X+Y}(t)=M_X(t)M_Y(t)$; 若 $M_X,M_Y$ 在含 0 的开区间上有限且相等, 则 $X\overset{d}{=}Y$.
- **证明思路**: 因子化来自 $e^{t(X+Y)}=e^{tX}e^{tY}$ + 期望因子化 (P12); 唯一性来自"解析延拓 + 恒等定理 + Lévy 唯一性"(讲义只给骨架, `了解`).
- **关键步骤**:
  1. $M_{X+Y}(t)=E[e^{tX}e^{tY}]=E[e^{tX}]E[e^{tY}]$ (需 $t$ 同时落在两个存在域内).
  2. 归纳到 $n$ 项.
  3. 识别: 把乘积整理成已知 MGF 的形状, 由唯一性断言同分布.
  4. 唯一性条件: **含 0 的开区间**上有限且一致 —— 单点相等无效 (否则 $M(0)=1$ 恒成立, 定理成空话).
- **考法**: "证明 $Y=\sum X_i$ 服从某分布"; "证明两个变量同分布"; CLT 的收尾. 若题目只要求"用 MGF 求分布", 写 1–3 步即可.
- **来源**: `Prop 2.7.2`, `Thm 2.7.3`; `Ex 2.7.6, 2.7.7`; `Tut06 Q3`; `题集02` P17.

### P6. Markov → Chebyshev

- **陈述**: $X\ge0,a>0$: $P(X\ge a)\le EX/a$. 若 $EX=\mu$, $\mathrm{Var}(X)<\infty$: $P(\lvert X-\mu\rvert\ge a)\le\mathrm{Var}(X)/a^2$.
- **证明思路**: Markov 来自逐点不等式 $X\ge a\mathbf{1}_{\{X\ge a\}}$; Chebyshev 是 Markov 用于非负变量 $(X-\mu)^2$ 的特例.
- **关键步骤**:
  1. 逐点: 在 $\{X\ge a\}$ 上 $a\le X$; 在补集上 $0\le X$.
  2. 取期望: $EX\ge aP(X\ge a)$; 除以 $a$ 得 Markov.
  3. 取 $X\mapsto(X-\mu)^2$: $\{(X-\mu)^2\ge a^2\}=\{\lvert X-\mu\rvert\ge a\}$, 分子即 $\mathrm{Var}(X)$.
- **考法**: "由 Markov 证 Chebyshev"; "用 Chebyshev 估尾"; 也是 WLLN 的引擎 (P7).
- **来源**: `Thm 2.8.1, 2.8.2`; `题集02` P18.

### P7. 弱大数定律 (WLLN)

- **陈述**: $X_i$ i.i.d., $EX_i=\mu$, $\mathrm{Var}(X_i)=\sigma^2<\infty$. 则 $\bar X_n\xrightarrow{P}\mu$.
- **证明思路**: 算 $\bar X_n$ 的均值与方差, 对 $\bar X_n$ 用 Chebyshev.
- **关键步骤**:
  1. $E\bar X_n=\mu$ (线性性, 不需独立).
  2. $\mathrm{Var}(\bar X_n)=\tfrac{1}{n^2}\sum_i\mathrm{Var}(X_i)=\tfrac{\sigma^2}{n}$ (独立 ⇒ 方差可加).
  3. Chebyshev 取 $a=\varepsilon$: $P(\lvert\bar X_n-\mu\rvert>\varepsilon)\le\dfrac{\sigma^2}{n\varepsilon^2}\to0$.
- **考法**: "证明 WLLN (在有限方差假设下)"; 或问"为什么需要独立" —— 反例 $X_1=\cdots=X_n=X$ 时 $\mathrm{Var}(\bar X_n)=\mathrm{Var}(X)$ 不降 (`Rem 2.8.5`).
- **来源**: `Thm 2.8.4`, `Rem 2.8.5`; `题集02` P19.

### P8. 中心极限定理 (CLT, MGF sketch)

- **陈述**: $X_i$ i.i.d., $EX_i=\mu$, $\mathrm{Var}=\sigma^2\in(0,\infty)$. 则 $\dfrac{\sum_{i\le n}(X_i-\mu)}{\sigma\sqrt n}\xrightarrow{d}N(0,1)$. 讲义在"0 附近 MGF 存在"的**附加假设**下给 sketch.
- **证明思路**: 中心化后把 $X_1$ 的 MGF 在 0 处 Taylor 展开到二阶, 代入 $M_{S_n}(t)=[M_{X_1}(t/\sqrt n)]^n$, 取极限得 $e^{\sigma^2t^2/2}$, 再用唯一性.
- **关键步骤**:
  1. 设 $\mu=0$, $S_n=\tfrac{1}{\sqrt n}\sum X_i$. 由 $EX_1=0$, $E[X_1^2]=\sigma^2$ 得 $M_{X_1}(u)=1+\tfrac{\sigma^2u^2}{2}+o(u^2)$.
  2. 独立 ⇒ $M_{S_n}(t)=\bigl[M_{X_1}(t/\sqrt n)\bigr]^n$.
  3. 代入: $\Bigl[1+\dfrac{\sigma^2t^2}{2n}+o\bigl(\tfrac1n\bigr)\Bigr]^n\to e^{\sigma^2t^2/2}$.
  4. 认出 $N(0,\sigma^2)$ 的 MGF, 由唯一性得结论; 一般 $\mu$ 先中心化.
- **考法**: "用 MGF 证明 CLT"; 或要求说明"经典 CLT 不需要 MGF 存在" (`Rem 2.8.8`). 考试若只引用 CLT, 写 i.i.d. + 有限方差 + 结论即可.
- **来源**: `Thm 2.8.7`, `Rem 2.8.8`; `题集02` P20.

### P9. 正态的仿射变换与独立正态之和

- **陈述**: (i) $X\sim N(\mu,\sigma^2)$, $a\ne0$ ⇒ $aX+b\sim N(a\mu+b,a^2\sigma^2)$; (ii) 独立 $X_i\sim N(\mu_i,\sigma_i^2)$ ⇒ $\sum X_i\sim N(\sum\mu_i,\sum\sigma_i^2)$.
- **证明思路**: (i) 用 CDF 法: 把 $\{aX+b\le y\}$ 化成 $\{X\le\cdot\}$ 或 $\{X\ge\cdot\}$, 求导后**配方**; (ii) 用卷积 (配方) 或 MGF (更快).
- **关键步骤**:
  1. $a>0$: $F_Y(y)=F_X\bigl(\tfrac{y-b}{a}\bigr)$, 求导得 $f_Y(y)=\tfrac1af_X\bigl(\tfrac{y-b}{a}\bigr)$.
  2. 代 $f_X$ 配方, 指数化为 $-\dfrac{(y-(a\mu+b))^2}{2a^2\sigma^2}$, 系数 $\dfrac{1}{\sqrt{2\pi}\lvert a\rvert\sigma}$.
  3. $a<0$: $F_Y(y)=P(X\ge\tfrac{y-b}{a})=1-F_X\bigl(\tfrac{y-b}{a}-\bigr)$, 求导后出现 $\lvert a\rvert$.
  4. (ii) MGF: $\prod_i\exp(\mu_it+\tfrac12\sigma_i^2t^2)=\exp\bigl((\sum\mu_i)t+\tfrac12(\sum\sigma_i^2)t^2\bigr)$, 唯一性收尾.
- **考法**: "求 $aX+b$ 的密度"; "证明正态和仍正态" (MGF 路线最短); 标准化 $\tfrac{X-\mu}{\sigma}\sim N(0,1)$.
- **来源**: `Prop 2.3.9`, `Thm 2.6.8`; `Ex 2.7.7`; `题集02` P8, P16.

### P10. 泊松极限 (Poisson limit of the binomial law)

- **陈述**: $X_n\sim\mathrm{Bin}(n,p_n)$, $np_n\to\lambda\in(0,\infty)$. 则对每个固定 $k\ge0$, $P(X_n=k)\to e^{-\lambda}\lambda^k/k!$.
- **证明思路**: 把 $\binom nk p_n^k(1-p_n)^{n-k}$ 拆成**四个因子**, 逐个取极限.
- **关键步骤** (以 $p_n=\lambda/n$ 为例, 一般 $p_n$ 把 $\lambda$ 换成 $np_n$):
  1. $P(X_n=k)=\dfrac{n(n-1)\cdots(n-k+1)}{n^k}\cdot\dfrac{\lambda^k}{k!}\cdot\Bigl(1-\dfrac\lambda n\Bigr)^{n}\cdot\Bigl(1-\dfrac\lambda n\Bigr)^{-k}$.
  2. 第一因子 $\to1$ ($k$ 个因子, 每个 $\to1$).
  3. 第四因子 $\to1$; 第三因子 $\to e^{-\lambda}$ (标准极限).
  4. 相乘得 $e^{-\lambda}\lambda^k/k!$; 一般 $p_n$ 由 $np_n\to\lambda$ 写成 $p_n=\lambda/n+o(1/n)$, 四因子结论不变.
- **考法**: "证明二项 → 泊松"; "用泊松近似计算稀有事件概率" (此时还要说 $n$ 大、$p$ 小、$np$ 适中).
- **来源**: `Prop 2.2.7`; `题集02` P4; 知识点 §1 D28 (逐点 PMF 收敛与依分布收敛的关系).

### P11. 逆变换采样 (inverse transform sampling)

- **陈述**: $U\sim\mathrm{Unif}[0,1]$, $F$ 为任意 c.d.f., $F^{-1}(u)=\inf\{x:F(x)\ge u\}$. 则 $F^{-1}(U)\overset{d}{=}X$, 即 $P(F^{-1}(U)\le x)=F(x)$.
- **证明思路**: 全部压在一个等价式上: 对任意 $x$ 和 $u\in(0,1)$,
  $$F^{-1}(u)\le x\iff u\le F(x),$$
  它的"$\Leftarrow$"用 $F$ 单调, "$\Rightarrow$"用 $F$ 右连续. 有了它, 证明只有一行.
- **关键步骤**:
  1. 证等价式 (上面).
  2. $P(Y\le x)=P(F^{-1}(U)\le x)=P(U\le F(x))$.
  3. 用 $U\sim\mathrm{Unif}[0,1]$: $P(U\le t)=t$ 对 $t\in[0,1]$, 得 $=F(x)$.
- **补充**: $F$ 连续严格增时 $F^{-1}$ 就是通常反函数, 等价式显然, 证明退化为两行; 一般 CDF 必须用**广义逆**, 否则跳跃点会漏.
- **考法**: "证明 $F^{-1}(U)$ 与 $X$ 同分布"; "如何用均匀随机数生成分布 $F$ 的样本" (答: 生成 $U$, 输出 $F^{-1}(U)$).
- **来源**: `Prop 2.3.4` (连续严格增版), `Tut04 Q3` (广义逆版); `题集02` P6.

### P12. 独立 ⇒ 期望因子化

- **陈述**: $X\perp\!\!\!\perp Y$ ⇒ 对良定义的 $g,h$, $E[g(X)h(Y)]=E[g(X)]\,E[h(Y)]$; 特别 $E[XY]=EX\,EY$.
- **证明思路**: 先在**指示函数**上验证, 再用线性性升到简单函数, 最后用单调收敛 / 正负部分解升到一般可测函数.
- **关键步骤**:
  1. $g=\mathbf{1}_A(X)$, $h=\mathbf{1}_B(Y)$: $E[gh]=P(X\in A,Y\in B)=P(X\in A)P(Y\in B)$ (独立性定义).
  2. 简单函数 (有限个指示的线性组合): 用期望线性性展开.
  3. 一般情形: 非负部分用单调收敛, 再作差.
- **考法**: "证明独立时 $E[XY]=EX\,EY$"; 用于导出"独立 ⇒ 不相关" (取 $g(x)=x-EX$, $h(y)=y-EY$).
- **来源**: `Prop 2.6.2`; `题集02` P13.

### P13. 密度的凸组合与乘积

- **陈述**: $f,g$ 为密度, $0\le\lambda\le1$. 则 $\lambda f+(1-\lambda)g$ 仍是密度; 但 $fg$ **一般不是**密度.
- **证明思路**: 凸组合: 非负性 + 积分为 1 逐条验证; 乘积: 举一个 $\int fg\ne1$ 的反例.
- **关键步骤**:
  1. 非负: $\lambda f+(1-\lambda)g\ge0$.
  2. 归一: $\int\bigl(\lambda f+(1-\lambda)g\bigr)=\lambda\cdot1+(1-\lambda)\cdot1=1$.
  3. 乘积反例 1: $f=g=e^{-x}\mathbf{1}_{x>0}$ ⇒ $\int fg=\int_0^\infty e^{-2x}dx=\tfrac12\ne1$.
  4. 乘积反例 2 (官方 sol): $f(x)=g(x)=x$ on $[0,\sqrt2]$ ⇒ $\int fg=\int_0^{\sqrt2}x^2dx=\tfrac{2\sqrt2}{3}\ne1$.
  5. 若要"把 $fg$ 变成密度", 只能重新归一化 $fg/\int fg$.
- **考法**: 判断题 + 反例; 也可能接着问"混合分布的期望" ($E=\lambda E_f+(1-\lambda)E_g$, 但方差**不是**凸组合).
- **来源**: `Tut04 Q1`; 讲义 §2.3.1 末.

### P14. 高斯密度已归一 (the Gaussian density is normalized)

- **陈述**: $\varphi(x)=\tfrac{1}{\sqrt{2\pi}}e^{-x^2/2}$ 满足 $\int_{\mathbb R}\varphi=1$.
- **证明思路**: 令 $I=\int e^{-x^2/2}dx$, 算 $I^2$ 时用**极坐标**.
- **关键步骤**:
  1. $I^2=\iint_{\mathbb R^2}e^{-(x^2+y^2)/2}dxdy$ (Fubini).
  2. 极坐标 $x=r\cos\theta$, $y=r\sin\theta$, $dxdy=r\,drd\theta$ (**别忘了 Jacobian $r$**).
  3. $I^2=\int_0^{2\pi}\int_0^\infty e^{-r^2/2}r\,drd\theta=2\pi\bigl[-e^{-r^2/2}\bigr]_0^\infty=2\pi$.
  4. $I=\sqrt{2\pi}$, 除以 $\sqrt{2\pi}$ 得 1.
- **考法**: "证明 $\varphi$ 是密度"; 也是正态矩、正态 MGF 计算的最后一步.
- **来源**: `Prop 2.3.8`; `题集02` P7.

---

## 3. 自检清单

- [ ] 能在 5 分钟内写出知识点文档 `§3` 的 A 表 (9 行 PMF/PDF + 均值 + 方差) 与 B 表 (9 行 MGF + 存在域).
- [ ] 能不看笔记复述 14 个 P 的「关键步骤」, 特别是 P1 (概率连续性)、P4 (换元 + 求导)、P5 (唯一性的开区间条件)、P7 (Chebyshev)、P8 (Taylor + 取极限).
- [ ] 能区分 A6 与 A7: 同一个计数, 求期望只需线性性, 求方差必须算二阶联合概率.
- [ ] 能在 30 秒内说出 PP01 Q1 / Q2 / Test01 Q2 / Test01 Q3 各拆成哪几个 archetype (§0.4).
- [ ] 能说出本章与 Ch3 的分界: 条件密度、条件期望、Jacobian 属 Part03; 本文只到"联合 → 边缘"、卷积与 MGF.
- [ ] 能列出本章 5 个最高频失分点: 漏 support / 卷积限不随 $z$ 分段 / 独立 ⇔ 不相关 / $\mathrm{Var}(aX)=a^2\mathrm{Var}$ / CLT 标准化分母 $\sigma\sqrt n$.
- [ ] 能复述两处官方解笔误并说明为何不影响答案: Tut03 Q3(b) 求和式最后一项漏指数 $n$ (该项为 $0^n=0$); HW03 Q1 官方写 "since $X$ and $Y$ are dependent", 应为 **independent**.

---

## 附录 A: 源题索引

**登记规则**: 每道 Ch2 源题至少一行; 同一题的不同小问若落在不同 archetype, 拆行登记. `cross-ref` 表示主要解法在别的 Part, 本文只索引. 讲义自拟拓展 (T1–T4) 单列并标 `(自拟)`. 源题 ID 中 `Test01` 指 `test&quiz/Test01 past paper.pdf` (= `docs/archives/previous/test&quiz/Test01.pdf`, 两文件 md5 相同); `Test01(sol)` 指 `docs/archives/previous/test&quiz/Test01 with solution.pdf`.

### A.1 讲义 slides 例 (`Lec/Lec02 … Ch02 讲义.md`)

| 来源 | 题号 | 主题 | archetype | 备注 |
|---|---|---|---|---|
| Lec notes Ch2 | `Ex 2.1.3` | 两次抛硬币的正面数 PMF | A1, A15 | 定义性例子 |
| Lec notes Ch2 | `Ex 2.1.4` | 剪绳: $X=\omega$, $L=\min\{\omega,1-\omega\}$ | A3 | $L\sim\mathrm{Unif}[0,1/2]$ |
| Lec notes Ch2 | `Ex 2.1.5` | 两颗骰子: 和 / 3 的个数 | A1, A15 | 离散 PMF |
| Lec notes Ch2 | `Ex 2.1.8` | 两次抛硬币的阶梯 CDF | A1 | 跳跃 = 点质量 |
| Lec notes Ch2 | `Ex 2.4.2` | Bernoulli 均值 | A5 | |
| Lec notes Ch2 | `Ex 2.4.3` | 二项均值 (直接求和) | A5, P2 | LOTUS 的直接版 |
| Lec notes Ch2 | `Ex 2.4.4` | 正态均值 (对称性) | A5 | |
| Lec notes Ch2 | `Ex 2.4.10` | 正态方差 $\int t^2\varphi$ | A4 | LOTUS |
| Lec notes Ch2 | `Ex 2.5.2` | 身高体重: 边缘 $\ne$ 联合 | A8 | |
| Lec notes Ch2 | `Ex 2.5.9` | coupon: 不同种类数的期望 | A6, A14 | |
| Lec notes Ch2 | `Ex 2.5.10` | coupon: 集齐时间的期望 $NH_N$ | A14 | |
| Lec notes Ch2 | `Ex 2.6.6` | 依赖但不相关 | A9 | 标准反例 |
| Lec notes Ch2 | `Ex 2.6.7` | 两个独立均匀之和 ⇒ 三角密度 | A10 | |
| Lec notes Ch2 | `Ex 2.7.5` | Poisson 的均值与方差 (MGF) | A11, P5 | |
| Lec notes Ch2 | `Ex 2.7.6` | 独立 Poisson 之和 | A11, P5 | |
| Lec notes Ch2 | `Ex 2.7.7` | 独立正态之和 (MGF) | A11, P9 | |
| 讲义 §拓展练习 | `T1` (自拟) | 由 CDF 反推密度 / 区间概率 / 分位数 | A1, A2 | 自拟 |
| 讲义 §拓展练习 | `T2` (自拟) | 由 MGF 求几何的 $E$、$\mathrm{Var}$ | A11 | 自拟 |
| 讲义 §拓展练习 | `T3` (自拟) | 用 Chebyshev 定样本量 $n\ge2000$ | A12, A13 | 自拟 |
| 讲义 §拓展练习 | `T4` (自拟) | 两个独立 $\mathrm{Exp}(\lambda)$ 之和 | A10 | 自拟 |

### A.2 Tutorials

| 来源 | 题号 | 主题 | archetype | 备注 |
|---|---|---|---|---|
| Tut03 | Q1 | 四发 vs 两发飞机: $\mathrm{Bin}$ 尾概率比较 | A15, A5 | $p\ge2/3$ |
| Tut03 | Q2 | 负二项 PMF 的组合解释 | A15 | 第 $r$ 次成功 |
| Tut03 | Q3(a) | coupon, $m=2$: $P(X>n)=(1-p_1)^n+(1-p_2)^n$ | A14 | |
| Tut03 | Q3(b) | coupon 一般 $m$: 容斥求 $P(X>n)$ | A14 | 交叉项与 $k=m$ 项 |
| Tut03 | Q3(c) | $P(X=n)=P(X>n-1)-P(X>n)$ | A14 | |
| Tut03 | Q4(a) | 几何无记忆性 | A15 | 条件概率 cross-ref Part01 |
| Tut03 | Q4(b) | 指数无记忆性 | A15 | 同上 |
| Tut04 | Q1 | 密度的凸组合 vs 乘积 | P13 | 官方反例 $x$ on $[0,\sqrt2]$ |
| Tut04 | Q2(a)–(f) | 六族的 $E$ 与 $\mathrm{Var}$ | A5 | 本文 A5 完整例题 |
| Tut04 | Q3 | 逆变换采样 (广义逆) | A17, P11 | A17 完整例题 |
| Tut05 | Q1 | 联合 PMF: 定 $C=2$; $U=X+Y$、$V=X-Y$ 的 PMF | A8, A10 | $V$ 的官方形式为交错和 |
| Tut05 | Q2 | i.i.d. 的 $\max$ / $\min$ 的 CDF 与密度 | A16 | |
| Tut05 | Q3 | $W=XY$、$T=Z^2$ 的联合密度; $P(W<T)=5/9$ | A3, A8 | 官方给联合 CDF 路线 |
| Tut05 | Q4 | $X+Y$ 与 $X-Y$ 独立 (联合 MGF) | A9, A11, P5 | 同方差是关键 |
| Tut06 | Q1 | hat check: $EM=1$, $\mathrm{Var}(M)=1$ | A6, A7 | A7 完整例题 |
| Tut06 | Q2(a) | $E\bar X=\mu$ | A5, A6 | 线性性 |
| Tut06 | Q2(b) | $\mathrm{Var}(\bar X)=\sigma^2/n$ | A5, A7 | 独立 ⇒ 方差可加 |
| Tut06 | Q2(c) | $\mathrm{Cov}(\bar X,X_i-\bar X)=0$ 但不独立 | A9 | |
| Tut06 | Q3(a) | 独立 Poisson 之和 ⇒ Poisson | A11, P5, A10 | 官方给归纳法, MGF 更快 |
| Tut06 | Q3(b) | i.i.d. $\mathrm{Exp}(\lambda)$ 之和 ⇒ $\mathrm{Gamma}(n,\lambda)$ | A10, A11, P5 | 归纳卷积 |
| Tut07 | Q3 | 独立 Poisson 之和为 Poisson (Part03 cross-ref 回填) | A11, P5 | MGF / 卷积 |
| Tut08 | Q3 | coupon 末张 / singleton 期望 (Part03 cross-ref 回填) | A15 | 指示变量 + 对称 |

### A.3 Homework

| 来源 | 题号 | 主题 | archetype | 备注 |
|---|---|---|---|---|
| HW02 | Q1(i) | $X=2H-n$ 的可能取值 | A1, A15 | support $\{n-2t\}$ |
| HW02 | Q1(ii) | $n=3$ 的 PMF | A1, A15 | $\tfrac18,\tfrac38,\tfrac38,\tfrac18$ |
| HW02 | Q2(a) | $f=c(4x-2x^2)$ 定 $c=3/8$ | A2 | |
| HW02 | Q2(b) | $P(1/2<X<3/2)=11/16$ | A2 | |
| HW02 | Q2(c) | $E X=1$, $\mathrm{Var}(X)=1/5$ | A2, A4 | |
| HW02 | Q3 | 一般 $n$ 的 $\max$ / $\min$ 的 CDF | A16 | $F^n$ 与 $1-(1-F)^n$ |
| HW02 | Q4 | 100 人不同生日数的 $E$ 与 $\mathrm{Var}$ | A6, A7 | $EX\approx87.58$, $\mathrm{Var}\approx8.66$ |
| HW02 | Q5(i) | 单位圆盘均匀: $C=1/\pi$ | A2, A8 | |
| HW02 | Q5(ii) | 边缘 $f_X(x)=\tfrac{2}{\pi}\sqrt{1-x^2}$ | A8 | |
| HW03 | Q1 | 两个独立几何之和的 PMF | A10, A15 | $\alpha\ne\beta$ 与 $\alpha=\beta$ 两种情形 |
| HW03 | Q2 | 联合密度 $\tfrac12(x+y)e^{-(x+y)}$ 下 $f_{X+Y}$ | A10, P4 | A10 完整例题 |
| HW03 | Q3(i) | $f=1/x$ on $0\le y\le x\le1$: $f_X=1$ | A8 | |
| HW03 | Q3(ii) | 条件密度 $f_{Y\mid X}(y\mid x)=1/x$ | A8 | 公式主文档 **Part03** (Def 3.3.1) |
| HW03 | Q3(iii) | $P(X^2+Y^2\le1\mid X=x)$ | cross-ref Part03 | 条件概率积分 |
| HW03 | Q3(iv) | $P(X^2+Y^2\le1)=\ln(\sqrt2+1)$ | cross-ref Part03 | 全期望 |
| HW03 | Q4 | Poisson 恒等式 $E[Ng(N)]=\lambda E[g(N+1)]$ | cross-ref Part03 | 条件期望 |
| HW03 | Q5 | $\psi(X)=E[Y\mid X]$ 的刻画 | cross-ref Part03 | 条件期望 |

### A.4 Tests / Quiz

| 来源 | 题号 | 主题 | archetype | 备注 |
|---|---|---|---|---|
| Test01 | Q1(a)–(d) | 补事件的独立 / 相互独立 | cross-ref Part01 | 事件独立性 |
| Test01 | Q2(i) | 断棍: $X=\lvert2U-1\rvert\sim\mathrm{Unif}[0,1]$ | A3 | |
| Test01 | Q2(ii) | $P(Y<1/8)=1-\sqrt2/2$, $Y=U(1-U)$ | A3 | 二次不等式 |
| Test01 | Q2(iii) | $\mathrm{Var}(X)=1/12$, $\mathrm{Var}(Y)=1/180$ | A4 | A4 完整例题 |
| Test01 | Q3(i) | 骰子同值配对数: $E=\tfrac{n(n-1)}{12}$, $\mathrm{Var}=\tfrac{5n(n-1)}{72}$ | A6, A7 | 零协方差 |
| Test01 | Q3(ii) | 重数计分 $T=\sum X_i$: $E=\tfrac{7n}{2}$, $\mathrm{Var}=\tfrac{35n}{12}$ | A6, A5 | 方差靠独立可加 |
| Test01(sol) | Q1(a) | $f=c(1-x^2)$ 定 $c=3/4$ | A2 | |
| Test01(sol) | Q1(b) | $F(x)=\tfrac{3x-x^3+2}{4}$ on $(-1,1)$ | A1 | A1 完整例题 |
| Test01(sol) | Q2 | 10 个 $\mathrm{Unif}(0,1)$ 之和: CLT 估 $P>7$ | A13, P8 | $\approx0.0143$ |
| Test01(sol) | Q3(a)(b) | 有放回抽球: 偶数白球的递推与极限 | cross-ref Part01 | 全概率 + 递推 |
| Test01(sol) | Q4(a)(b) | $Y\sim\mathrm{Unif}(0,1)$, $X\mid Y=y\sim\mathrm{Unif}(0,y)$ | cross-ref Part03 | 全期望 / 全方差 |
| Test01(sol) | Q5(a)–(c) | $E[X_n\mid X_{n-1}]$, $\mathrm{Var}(X_n)=\beta^nx_0^2$ | cross-ref Part03 | 条件方差 |
| Test01(sol) | Q6(a) | Poisson 混合: $EX=6.6$ | A15, A5 | |
| Test01(sol) | Q6(b) | $P(X=0)=0.6e^{-9}+0.4e^{-3}$ | A15, P2 | 全概率 |
| Test01(sol) | Q6(c) | $\mathrm{Var}(X)=15.24$ | A5 | 方差分解主文档 **Part03** |
| Quiz1 (2026-10-07) | 整卷 | scope: Ch1 + §2.1–2.5 | A3, A4, A6, A7 | 与 Test01 Q2–Q3 同源 (`Quiz01 备考` / `Quiz01 往年Test01 解答`); Ch1 部分 cross-ref Part01 |

### A.5 PP01 (2019-12-09) 的 Ch2 题

| 来源 | 题号 | 主题 | archetype | 备注 |
|---|---|---|---|---|
| PP01 | Q1(a) | $P(U_1<t)=t$ | A1 | |
| PP01 | Q1(b)(c) | 条件概率 (可拆 vs 不可拆) | cross-ref Part01 | |
| PP01 | Q1(d) | $P(X<s)=2s-s^2$, $X=\min$ | A16 | |
| PP01 | Q1(e) | $f_X(x)=2(1-x)$, $0<x<1$ | A16 | |
| PP01 | Q1(f) | $P(Y<t\mid X=s)=\tfrac{t-s}{1-s}$ | cross-ref Part03 | 条件密度 / 密度比 |
| PP01 | Q1(g) | $P(X<s,Y<t)=2st-s^2$ | A16, A8 | 面积减法 |
| PP01 | Q1(h) | $f_{X,Y}=2$ on $0<x<y<1$ | A16, A8 | 二对一变换 |
| PP01 | Q2(a) | 30 张券不同种类数: $365[1-(364/365)^{30}]$ | A6, A14 | |
| PP01 | Q2(b) | $N_1\sim\mathrm{Bin}(30,\tfrac1{365})$ | A15 | |
| PP01 | Q2(c) | $P(N_1=3,X_{30}=1)=\tbinom{29}{2}(\tfrac1{365})^3(\tfrac{364}{365})^{27}$ | A15 | 条件在第 30 张 |
| PP01 | Q2(d) | $EX=435/365$, $\mathrm{Var}=435\cdot\tfrac1{365}\cdot\tfrac{364}{365}$ | A7 | 协方差恰为 0 |
| PP01 | Q2(e) | Chebyshev: $P(X=0)\le364/435$ | A12 | A12 完整例题 |
| PP01 | Q2(f) | $P(X=0)\le e^{-EX}$ | A14 | 逐因子 $1-x\le e^{-x}$ |
| PP01 | Q3(a) | $\mathbb{P}(N_1=\cdots=N_{365}=1)=365!\prod_ip_i$ | A15, A8 | multinomial / 排列 |
| PP01 | Q3(b) | 单纯形先验: $365!\,364!/729!$; 条件概率 $1/365$ | cross-ref Part03 | 对称性 + Dirichlet 引理 (讲义外 `[拓展]`) |

### A.6 计数汇总

| 类别 | 题数 | 小问数 | 备注 |
|---|---|---|---|
| slides `Ex 2.x` | 16 | 16 | 另有 4 道讲义自拟拓展 (单列, 不计入) |
| Tut03–Tut06 | 14 | 25 | Tut03 4 题 7 问 + Tut04 3 题 8 问 + Tut05 4 题 4 问 + Tut06 3 题 6 问 |
| HW02 + HW03 (Q1–Q3) | 8 | 15 | HW02 5 题 9 问 + HW03 Q1–Q3 3 题 6 问 |
| Test01 (Q2–Q3) | 2 | 5 | Q1 cross-ref Part01 |
| Test01(sol) (Q1, Q2, Q6) | 3 | 6 | Q3/Q4/Q5 cross-ref |
| PP01 (Q1–Q3) | 3 | 11 | 只计 Ch2 小问; Q1(b)(c) 与 Q1(f) 已 cross-ref |
| **合计** | **46** | **78** | 不含 4 道自拟拓展与 Quiz1 (同源, 不重复计数) |

> 计数口径: "题数"按大题计; "小问数"按可独立作答的最小问计, 与 §A.1–§A.5 逐行可核对. Quiz1 (2026-10-07) 的 Ch2 部分与 Test01 Q2–Q3 同源, 不重复计数; PP01 Q3(b) 与 Q1(b)(c)(f) 主考点在 Part01 / Part03, 也不计入. 末尾 Tut07 Q3 / Tut08 Q3 两行是 Part03 cross-ref 回填, 只作索引, 不计入 46/78.

> **PP02–PP04 (2021 / 2022 / 2023 final) 已生成**; 其中的 Ch2 题见各 PP 文档的「关联 Part02」行 (如 PP02 Q2, PP03 Q2/Q3, PP04 Q1–Q3). 本附录只列本学期课程题源 (Tut/HW/Test/Quiz/slides), 不重复登记 PP 全卷; 覆盖审计以 PP 文档为准.

---

## 附录 B: 技巧覆盖表

**规则**: 原知识点文档 §3 的 K1–K12 已删除, 全部并入本文 A 条目; 一个 K 若拆到多个 A (如 K2 → A1 + A2), 就写多行. 「完整例题」列给出该 A 实际使用的那道题的源 ID. A5 / A15 在原 K 表里没有对应项, 其「技巧要点」由原 A 条目的「核心步骤」提炼.

| 原技巧 | 现 A | 完整例题 | 变体数 | 状态 |
|---|---|---|---|---|
| K1 CDF 法 | A3 | `Test01 Q2(i)(ii)` | 5 | covered |
| K2 定常数 + 分段积分 | A1 | `Test01(sol) Q1(a)(b)` | 8 | covered |
| K2 定常数 + 分段积分 | A2 | `HW02 Q2(a)(b)(c)` | 6 | covered |
| K3 指示变量 + 线性性 | A6 | `HW02 Q4` | 7 | covered |
| K3 指示变量 + 线性性 | A7 | `Tut06 Q1` | 6 | covered |
| K3 指示变量 + 线性性 | A14 | `Tut03 Q3(a)(b)(c)` | 5 | covered |
| K4 LOTUS | A4 | `Test01 Q2(iii)` | 5 | covered |
| K5 卷积 | A10 | `HW03 Q2` | 4 | covered |
| K6 max/min 与次序统计量 | A3 | `Test01 Q2(i)(ii)` | 5 | covered |
| K6 max/min 与次序统计量 | A16 | `PP01 Q1(d)(e)(h)` | 4 | covered |
| K7 MGF | A11 | `Tut06 Q3(a)` | 5 | covered |
| K8 不相关 vs 独立 | A9 | `Ex 2.6.6` | 5 | covered |
| K9 不等式 / CLT | A12 | `PP01 Q2(e)` | 2 | covered |
| K9 不等式 / CLT | A13 | `Test01(sol) Q2` | 2 | covered |
| K10 coupon collector | A14 | `Tut03 Q3(a)(b)(c)` | 5 | covered |
| K11 逆变换采样 | A17 | `Tut04 Q3` | 2 | covered |
| K12 联合 → 边缘 → 条件 | A8 | `HW02 Q5(i)(ii)` | 6 | covered |
| — (无对应 K) | A5 | `Tut04 Q2(a)–(f)` | 7 | covered (技巧要点由原「核心步骤」提炼) |
| — (无对应 K) | A15 | `Tut03 Q1` | 7 | covered (同上) |

**自查**: K1–K12 共 12 个技巧, 全部有 A 归属; 17 个 A 每个都有且只有一道「完整例题」(题目原文 + 中文翻译 + 逐步解析 + 为什么用这个技巧), 无「只有简解」的条目.

---

## 附录 C: 覆盖对照 (source → 本文小节)

| source | item | doc section | status |
|---|---|---|---|
| `Lec/Lec02 … Ch02 讲义.md` | `Ex 2.1.3` / `2.1.4` / `2.1.5` / `2.1.8` | A1, A3, A15 | covered |
| 同上 | `Ex 2.4.2` / `2.4.3` / `2.4.4` / `2.4.10` | A4, A5 | covered |
| 同上 | `Ex 2.5.2` | A8 | covered |
| 同上 | `Ex 2.5.9`, `Ex 2.5.10` | A6, A14 | covered |
| 同上 | `Ex 2.6.6` | A9 | covered |
| 同上 | `Ex 2.6.7` | A10 | covered |
| 同上 | `Ex 2.7.5`–`Ex 2.7.7` | A11, P5, P9 | covered |
| 同上 | §拓展练习 T1–T4 (自拟) | A1, A2, A10, A11, A12, A13 | covered |
| `tut/Tut03.pdf` + sol | Q1–Q4 全部小问 | A5, A14, A15 | covered |
| `tut/Tut04.pdf` + sol | Q1–Q3 全部小问 | A5, A17, P11, P13 | covered |
| `tut/Tut05.pdf` + sol | Q1–Q4 全部小问 | A3, A8, A9, A10, A11, A16, P5 | covered |
| `tut/Tut06.pdf` + sol | Q1–Q3 全部小问 | A5, A6, A7, A9, A10, A11, P5 | covered |
| `assignment/Homework02.pdf` + sol | Q1–Q5 全部小问 | A1, A2, A4, A6, A7, A8, A15, A16 | covered |
| `assignment/Homework03.pdf` + sol | Q1, Q2 | A10, A15, P4 | covered |
| 同上 | Q3(i), Q3(ii) | A8 | covered |
| 同上 | Q3(iii)(iv), Q4, Q5 | — | cross-ref Part03 |
| `test&quiz/Test01 past paper.pdf` | Q2(i)(ii)(iii), Q3(i)(ii) | A3, A4, A5, A6, A7 | covered |
| 同上 | Q1(a)–(d) | — | cross-ref Part01 |
| `…/Test01 with solution.pdf` | Q1(a)(b), Q2, Q6(a)(b)(c) | A1, A2, A5, A13, A15, P2 | covered |
| 同上 | Q3, Q4, Q5 | — | cross-ref Part01 / Part03 |
| `test&quiz/Quiz01 …` (2 份) | Quiz1 scope 内的 Ch2 题 | A3, A4, A6, A7 | covered (与 Test01 Q2–Q3 同源) |
| `PP01 2019-12-09 … 中文解析.md` | Q1(d)(e)(g)(h), Q2, Q3(a) | A6, A7, A8, A12, A14, A15, A16, P2 | covered |
| 同上 | Q1(b)(c) | — | cross-ref Part01 |
| 同上 | Q1(f), Q3(b) | — | cross-ref Part03 |
| `知识点 §2 T22–T23` (WLLN / CLT) | 证明思路 | P7, P8; A13 | covered |
| `cheatsheet.md` Ch2 | 全部条目 | 交叉核对 A1–A17 | covered (无冲突) |
| `题集/题集02 …` | P1–P22 证明归档 | A4–A17, P1–P14 | covered (不重复抄录; P21 → A7, P22 → P1) |

**与知识点文档的一致性**: 本文 A1–A17 覆盖知识点文档 `§1 D1–D28`、`§2 T1–T26` 的全部可考条目, 可逐条互查 (例如知识点的 T5 高斯归一 → P14, T26 密度凸组合 → P13, D28 泊松极限的收敛含义 → P10); 原知识点文档 `§3 K1–K12` 已整体迁入本文 A1–A17, 对照见附录 B. 引用文号 (Def / Prop / Thm / Ex) 与该文档完全一致, 不按讲义里偏移一节的 §2.7 小节号.
