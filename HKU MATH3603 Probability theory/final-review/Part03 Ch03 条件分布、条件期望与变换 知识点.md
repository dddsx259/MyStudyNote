# Part03 Ch03 条件分布、条件期望与变换 知识点

> 生成: final-review skill | 课程: MATH3603 | 单元: Part03 (Ch03 Conditional Distributions, Conditional Expectation, and Transformations) | 源: `Lec/Lec01 probability theory lecture notes.pdf` Ch3
> 交叉核对: `Lec/Lec03 probability theory lecture notes Ch03 讲义.md`; `cheatsheet.md` (Ch3 条目); `题集/题集03 ch03 conditional transformations.md` (仅覆盖对照)
> 最后更新: 2026-12-06
> 覆盖: §3.1–§3.5 全部编号条目 (6 Def + 5 Prop + 1 Thm + 1 Rem + 8 Ex) + 章末 Summary 全部公式块 + 3 个原文未编号的定义 (原像 / 正向 Jacobian / 前推测度) + 课程要求但原文未编号的 6 条 (条件方差 / 全方差 / 随机和方差 / 线性与提出 / 正交性 / 条件化算概率)
> 范围: Ch1–Ch4; **Ch5 Poisson 为 `[范围外]`**, 本文只在跨章备注中一句带过并标注

**页码说明 (page conflict)**: `Lec/Lec01 probability theory lecture notes 目录索引.md` 与章标题写 "p.44–56", 用的是**印刷页码** (页脚 "44 of 104" 起算); PDF 物理页整体偏移 $+1$, 即 **印刷页 44–56 = 物理 PDF 第 45–57 页** (共 13 页). 本文引用一律写 "§节号 + 印刷页"; 要到 PDF 里定位时把页码 $+1$.

**编号约定**: 本文条目编号 `D{n}` / `T{n}` / `E{n}` 是本文自己的序号, 紧随其后的 `Def 3.1.1` / `Prop 3.2.4` 等才是原文编号. 技巧条目不在此编号, 见配套题解文档 §1 的 `A{k}`. `(自拟)` = 原文没有独立编号、由讲义或课程题补充的条目; `[拓展]` = 正文未单列、但课程 (Tut / HW / Quiz) 要求会用的结论. 二者都**可能考**, 不要因为标了 `(自拟)` 就跳过.

## 0. 本章地图

**本章在考试中的位置**

- Ch3 是 final 的**高频计算章** (近四年每年占 8%–30% 的分值), 也是 Ch4 首步分析 (first-step analysis) 的语言基础. 它的题不是"送分定义题", 而是"给一个联合密度 / 一个条件描述, 要你把条件律、条件期望、变换后的密度都算出来".
- 近四年 final 的命中情况 (按题面分值粗算, 含与 Ch2 混合的小问):

| 试卷 | Ch3 直接相关题号 | 约占分 | 形态 |
|---|---|---|---|
| PP01 2019-12-09 | Q1(f) 3%, Q1(h) 5% | 8% | 条件于零概率事件求条件密度; min/max 的二维变换 |
| PP02 2021-12-09 | Q1 (15%), Q3 (10%) | 25% | 联合密度 → 边缘 + 两个条件密度 + 两个条件期望; 条件于随机参数 $p$ 的 Bernoulli 混合 |
| PP03 2022-12-15 | Q1 (10%), Q2 (10%), Q3 (10%) | 30% | 条件密度 + $E[X\mid Y]$; 多项分布的条件期望; 条件于连续 $U$ 的二项 |
| PP04 2023-12-11 | Q2(c) (约 4%), Q3 (10%), Q4 (12%) | 26% | 二维 Jacobian; $E[Y\mid X]$ + 用性质算 $E[Y(X^2+2)]$; 随机参数的 Bernoulli + 条件 CDF |

- 结论: **Ch3 每年都有直接考点**; 2021–2023 每年至少一道 10–15 分的独立大题, 且都把"条件密度 / 条件期望"放在 Q1–Q3 的靠前位置. 这部分丢分, 后面 Ch4 的首步分析也会跟着塌.

**三条主线**

1. **条件律 (conditional law) = 缩样本空间 + 重新归一** (§3.1, §3.3). 离散时除以 $p_X(x)$, 连续时除以 $f_X(x)$. 输出: 条件 PMF / 条件 PDF、条件 CDF、条件概率.
2. **条件期望 (conditional expectation) = 在条件律上求平均, 再把它看成 $X$ 的函数** (§3.2). 输出: 全期望、全方差、均方最优预测、随机和 (random sum).
3. **变换 (transformation) = 把分布 $\mu_X$ 沿 $g$ 推过去** (§3.5). 输出: 原像法 (preimage)、一维单调公式、二维 Jacobian、前推测度 (pushforward measure). 外加一个最优停时 (optimal stopping) 的独立应用 (§3.4).

- 技巧与完整例题: 见 [Part03 题解思路](<Part03 Ch03 条件分布、条件期望与变换 题解思路.md>) §1 A1–A14; 本文不写技巧。

**与前后章关系**

| 关系 | 内容 |
|---|---|
| 前接 Ch2 | 联合 PMF / PDF、边缘化、LOTUS 与联合 LOTUS、独立性、MGF 可加性是本章全部推导的零件 |
| 本章内部 | §3.1 条件律 → §3.2 条件期望 → §3.3 连续版 + 二元正态 → §3.4 应用 → §3.5 变换 |
| 启 Ch4 | 全期望定律 (Thm 3.2.6) 就是首步分析; "给定当前状态"就是条件期望; 条件独立 = Markov 性 |
| Ch5 `[范围外]` | 泊松稀疏 / 条件到达时刻 = 本章条件二项与条件密度的连续时间版; 本次 final 不考, 不要花时间 |

**建议阅读顺序**

第一遍 (约 2 h): §1 D1–D6 → §2 T1–T11 → §2 末的 E1–E4 (条件律 + 条件期望两条主线).
第二遍 (约 1.5 h): §1 D7–D11 → §2 T12–T18 → §2 末的 E5–E9 (二元正态 + 变换 + 最佳奖品).
第三遍 (约 40 min): §3 必背表 + §5.1 失分点 + §5.2 自检.

**一句话**: 本章只有两个动作 —— **"除以边缘"得到条件律, "对条件律求平均"得到条件期望**; 其余 (最优预测、随机和、二元正态、变换、秘书问题) 都是这两个动作的推论.

**关于例题**: 教材本章**没有**独立编号的 `Exercise` 环境, 只有 8 个 `Example` (`Ex 3.1.3` / `3.2.3` / `3.2.5` / `3.2.7` / `3.5.1` / `3.5.3` / `3.5.4` / `3.5.6`) 与 1 个 `Remark` (`Rem 3.5.5`). 这 9 条就是"可考的课堂例题", 本文全部展开 (§2 E1–E9).

---

## 1. 定义

### D1. 离散情形的条件分布 (conditional distribution: discrete case) — `Def 3.1.1`

- **定义**: 设 $X,Y$ 联合离散 (jointly discrete), 联合 PMF 为 $p_{X,Y}$. 对任一满足 $p_X(x)=P(X=x)>0$ 的取值 $x$, 定义**条件分布**为概率规则
  $$A\longmapsto P(Y\in A\mid X=x)=\frac{P(Y\in A,\;X=x)}{P(X=x)}.$$
  三个配套对象:
  $$F_{Y\mid X}(y\mid x):=P(Y\le y\mid X=x),\qquad
  p_{Y\mid X}(y\mid x):=P(Y=y\mid X=x)=\frac{p_{X,Y}(x,y)}{p_X(x)},$$
  $$F_{Y\mid X}(y\mid x)=\sum_{v\le y}p_{Y\mid X}(v\mid x),\qquad
  p_{Y\mid X}(y\mid x)=F_{Y\mid X}(y\mid x)-F_{Y\mid X}(y-\mid x)\ \ (\text{在支撑点上}).$$
  对每个固定的**容许 (admissible)** $x$, $F_{Y\mid X}(\cdot\mid x)$ 是 $y$ 的**普通 CDF**, $p_{Y\mid X}(\cdot\mid x)$ 是**普通 PMF**.
- **三条自洽性质** (对固定 $x$): (i) $p_{Y\mid X}(y\mid x)\ge0$ 且 $\sum_y p_{Y\mid X}(y\mid x)=1$; (ii) $F$ 是 $p$ 的累积和; (iii) 反之 $p$ 是 $F$ 的跳跃. 归一化: $\sum_y p_{X,Y}(x,y)=p_X(x)$, 故比值求和为 1.
- **直觉**: 把样本空间**缩到**事件 $\{X=x\}$ 内, 再用 $1/p_X(x)$ **重新归一**. 这与 Ch1 的 $P(A\mid B)$ 是同一个动作, 只是条件事件从一般事件 $B$ 换成了 $\{X=x\}$.
- **为什么"固定 $x$ 后是普通分布"很重要**: 固定 $B$ 后 $Q(A):=P(A\mid B)$ 满足三条概率公理 (Ch1 `Prop 1.2.2`), 所以 Ch1–Ch2 关于分布、期望、LOTUS 的一切结论都可以逐条搬到条件律上, 不需要重新证明.
- **易错**:
  - 分母必须是 $p_X(x)>0$. 连续情形 $P(X=x)=0$, 这个定义**直接失效**, 不能写 $P(Y\le y, X=x)/P(X=x)$ (见 D5).
  - 条件 PMF 是 **$y$ 的函数**, $x$ 只是参数. 不要把 $p_{Y\mid X}(y\mid x)$ 与 $p_{X\mid Y}(x\mid y)$ 混写 —— 分子相同 (联合 PMF), **分母不同** ($p_X(x)$ vs $p_Y(y)$), 这是最高频的抄错.
  - "对每个固定 $x$ 是分布"不等于"对一切 $x$ 同时是某个联合分布的版本"; 后者需要正则条件分布, 本课不考存在性 `[拓展]`.

### D2. 给定 $X=x$ 的条件期望: 离散情形 (conditional expectation given $X=x$) — `Def 3.2.1`

- **定义**: 设 $X,Y$ 联合离散, $p_X(x)>0$. 定义
  $$E[Y\mid X=x]:=\sum_y y\,p_{Y\mid X}(y\mid x),$$
  只要该和式**绝对收敛** (absolutely convergent). 记
  $$m(x):=E[Y\mid X=x].$$
- **直觉**: 条件分布的均值, 也就是"在 $X=x$ 的那一层里对 $Y$ 求平均". 它是 $x$ 的一个确定函数, 不含任何随机性.
- **易错**: 绝对收敛不是形式条件 —— 若 $\sum_y \lvert y\rvert p_{Y\mid X}(y\mid x)=\infty$, 条件期望**不存在**, 不能通过重排求和"算出"一个值.
- **用途**: 全期望 (T5) 的加项; 分层计算 (先固定 $x$ 算 $m(x)$, 再乘 $p_X(x)$ 求和).

### D3. 给定随机变量的条件期望 (conditional expectation given a random variable) — `Def 3.2.2`

- **定义**: 条件期望 $E[Y\mid X]$ 是**随机变量**
  $$E[Y\mid X]:=m(X),\qquad m(x)=E[Y\mid X=x].$$
- **直觉**: 它是 $X$ 的函数, 因此**只包含能从 $X$ 读出的信息**. 观测到 $X$ 之后, 我们对 $Y$ 的"最佳猜测"就是这个数; 观测前它是随机的.
- **记号纪律 (高频扣分点)**:
  - $E[Y\mid X=x]$ 是一个**数** (对每个固定 $x$);
  - $E[Y\mid X]$ 是一个**随机变量** (随 $X$ 变化);
  - 二者由 $E[Y\mid X]=m(X)$ 联系. 写完 $E[Y\mid X]=$ 某个东西时, 右边必须是 $X$ 的函数 (或常数, 常数也是 $X$ 的退化函数).
- **易错**: 把 $E[Y\mid X]$ 写成常数 (除非已证独立, 见 T2); 在全期望里把内外层对象搞混, 如写成 $E[E[Y\mid X]\mid Y]$.

### D4. 一般事件上的条件期望 $E[Y\mid A]$ — `§3.2.1` (原文未编号)

- **定义**: 对事件 $A$ 且 $P(A)>0$, 离散情形
  $$E[Y\mid A]=\sum_y y\,P(Y=y\mid A).$$
  连续情形若 $A$ 有正概率, 同理用 $P(Y\in\cdot\mid A)$ 的分布求平均; 若 $A=\{X=x\}$ 是零概率事件, 则改用 D6 的条件密度.
- **直觉**: D2 是 $A=\{X=x\}$ 的特例. 一般事件的条件期望是"在 $A$ 上重新归一后的均值".
- **用途**: 条件于"哪条隧道""是否下雨""$M=X$ 还是 $M=Y$"这类**事件**时用它 (Test01 Q4, Test01 Q6, 2022 Q8 `[范围外]`).
- **易错**: 不要与"条件于随机变量"混用. $E[Y\mid \{X\in B\}]$ 是数; $E[Y\mid X]$ 是随机变量, 且 $E[Y\mid X]$ 在 $\{X\in B\}$ 上的平均**不等于** $E[Y\mid X\in B]$ (二者差一个加权).

### D5. 连续情形的条件 CDF 与 PDF (conditional CDF and PDF: continuous case) — `Def 3.3.1`

- **动机 (为什么不能直接相除)**: 若 $(X,Y)$ 联合连续, 则 $P(X=x)=0$, 比值 $P(Y\le y, X=x)/P(X=x)$ 是 $0/0$, **无定义**. 正确做法是条件于**短区间**再取极限: 对 $\Delta>0$,
  $$P(Y\le y\mid x\le X\le x+\Delta)=\frac{\int_x^{x+\Delta}\!\!\int_{-\infty}^{y}f_{X,Y}(u,v)\,dv\,du}{\int_x^{x+\Delta}f_X(u)\,du}\ \xrightarrow[\Delta\downarrow0]{}\ \frac{\int_{-\infty}^{y}f_{X,Y}(x,v)\,dv}{f_X(x)},$$
  只要 $f_X(x)>0$ 且相关函数足够正则. (分子 $\approx\Delta\int_{-\infty}^{y}f_{X,Y}(x,v)dv$, 分母 $\approx\Delta f_X(x)$, $\Delta$ 相消.)
- **定义**: 对满足 $f_X(x)>0$ 的 $x$,
  $$F_{Y\mid X}(y\mid x):=\int_{-\infty}^{y}\frac{f_{X,Y}(x,v)}{f_X(x)}\,dv,\qquad
  f_{Y\mid X}(y\mid x):=\frac{f_{X,Y}(x,y)}{f_X(x)}.$$
  对可测集 $A$ (可以依赖 $x$):
  $$P(Y\in A\mid X=x)=\int_A f_{Y\mid X}(y\mid x)\,dy.$$
- **自洽性 (归一)**: $\int_{-\infty}^{\infty}f_{Y\mid X}(y\mid x)dy=\frac{1}{f_X(x)}\int f_{X,Y}(x,y)dy=\frac{f_X(x)}{f_X(x)}=1$, 且 $f_{Y\mid X}\ge0$, 故它确实是密度.
- **集合可以依赖 $x$ 的例子**: 若 $c>x^2$, 则
  $$P(X^2+Y^2\le c\mid X=x)=\int_{-\sqrt{c-x^2}}^{\sqrt{c-x^2}}f_{Y\mid X}(y\mid x)\,dy.$$
  再把该条件概率对 $f_X(x)$ 积分即回到无条件概率 (T11).
- **直觉**: 在联合密度的"截面" $X=x$ 上取一条曲线 $y\mapsto f_{X,Y}(x,y)$, 再除以常数 $f_X(x)$ 把它**重标定**成面积为 1 的密度. 所以条件密度 = "截面 + 重标定".
- **易错**:
  - 必须先确认 $f_X(x)>0$; 在 $f_X(x)=0$ 的点条件律未定义 (但那些点 $x$ 的概率为 0, 不影响后续积分).
  - 条件密度**不是概率**: 完全可以 $f_{Y\mid X}(y\mid x)>1$ (例如 $Y\mid X=x\sim\mathrm{Unif}[x,x+0.5]$ 时密度为 2).
  - 写 $f_{Y\mid X}(y\mid x)$ 时不要漏写 $x$ 的条件; 它与 $f_{X,Y}(x,y)$ 差一个因子 $1/f_X(x)$.
  - 严格地说这是正则条件分布 (regular conditional distribution) 的密度; 存在性属于测度论, 本课不考 `[拓展]`.

### D6. 连续情形的条件期望 (conditional expectation: continuous case) — `Def 3.3.2`

- **定义**: 对 $f_X(x)>0$,
  $$E[Y\mid X=x]:=\int_{-\infty}^{\infty}y\,f_{Y\mid X}(y\mid x)\,dy,\qquad
  E[Y\mid X]:=m(X).$$
- **全期望的连续版** (T5): $EY=E[E[Y\mid X]]=\int_{-\infty}^{\infty}E[Y\mid X=x]\,f_X(x)\,dx$.
- **直觉**: 与离散完全平行, 只是求和换成积分, PMF 换成条件密度.
- **易错**: 条件是 $f_X(x)>0$ 且积分绝对收敛; 若题目给的是 $E[X\mid Y]$ 而你在算 $E[Y\mid X]$, 要重新写条件密度, 不能套同一个式子.

### D7. 二元正态密度 (bivariate normal density) — `Def 3.3.3`

- **定义**: 称 $(X,Y)$ 为**二元正态 (bivariate normal)**, 参数为 $\mu_X,\mu_Y\in\mathbb{R}$, $\sigma_X,\sigma_Y>0$, 相关参数 (correlation parameter) $-1<\rho<1$, 若
  $$f_{X,Y}(x,y)=\frac{1}{2\pi\sigma_X\sigma_Y\sqrt{1-\rho^{2}}}\exp\Bigl\{-\frac{1}{2(1-\rho^{2})}\Bigl[u^{2}-2\rho uv+v^{2}\Bigr]\Bigr\},$$
  其中 $u=\dfrac{x-\mu_X}{\sigma_X}$, $v=\dfrac{y-\mu_Y}{\sigma_Y}$.
- **配方恒等式 (一切推导的钥匙)**:
  $$u^{2}-2\rho uv+v^{2}=(u-\rho v)^{2}+v^{2}(1-\rho^{2})=(v-\rho u)^{2}+u^{2}(1-\rho^{2}).$$
- **边缘**: $X\sim N(\mu_X,\sigma_X^2)$, $Y\sim N(\mu_Y,\sigma_Y^2)$ (证明见 T12).
- **独立性**: 在二元正态族**内**, $X\perp\!\!\!\perp Y\iff\rho=0$ (证明见 T12).
- **条件分布**: $X\mid(Y=y)\sim N\bigl(\mu_X+\rho\frac{\sigma_X}{\sigma_Y}(y-\mu_Y),\ \sigma_X^2(1-\rho^2)\bigr)$, 故 $E[X\mid Y]=\mu_X+\rho\frac{\sigma_X}{\sigma_Y}(Y-\mu_Y)$, $\mathrm{Var}(X\mid Y)=\sigma_X^2(1-\rho^2)$; 对称地 $Y\mid(X=x)\sim N\bigl(\mu_Y+\rho\frac{\sigma_Y}{\sigma_X}(x-\mu_X),\ \sigma_Y^2(1-\rho^2)\bigr)$ (证明见 T13).
- **直觉**: 二元正态是"两个标准正态 + 一个相关系数"经过线性变换得到的; $\rho$ 只控制线性相关, 不控制任何非线性结构 (这正是它"条件均值线性、条件方差恒定"的来源).
- **易错**:
  - $\rho$ 是**相关参数**, 在二元正态族内 $\rho$ 就是相关系数 $\mathrm{Corr}(X,Y)$, 但一般分布下"相关系数"与"条件均值线性"无关.
  - $\lvert\rho\rvert<1$ 是定义的一部分; $\rho=\pm1$ 时协方差矩阵退化, 没有联合密度.
  - 看到 "bivariate normal" 不要只想到 $\rho=0$ 的独立情形; 考题通常给 $\rho\neq0$ 让你求条件律.

### D8. 条件方差 (conditional variance) — `(自拟; Tut08 Q1)`

- **定义**: 设 $EY^2<\infty$, 定义
  $$\mathrm{Var}(Y\mid X):=E\bigl[(Y-E[Y\mid X])^{2}\mid X\bigr]=E[Y^{2}\mid X]-\bigl(E[Y\mid X]\bigr)^{2}.$$
  它是 $X$ 的函数, 是**随机变量**.
- **直觉**: 给定 $X$ 之后 $Y$ 还剩余的随机性. 若 $Y$ 是 $X$ 的确定函数, 它为 0; 若 $Y\perp\!\!\!\perp X$, 它退化为常数 $\mathrm{Var}(Y)$.
- **与 $E[\mathrm{Var}(Y\mid X)]$ 的区别**: 后者是一个**数**, 是"剩余随机性"的平均; $\mathrm{Var}(Y)=\underbrace{E[\mathrm{Var}(Y\mid X)]}_{\text{层内方差}}+\underbrace{\mathrm{Var}(E[Y\mid X])}_{\text{层间方差}}$ (T9).
- **易错**: 以为 $\mathrm{Var}(Y\mid X)=\mathrm{Var}(Y)$ (只在独立时成立); 把 $\mathrm{Var}(Y\mid X)$ 与 $\mathrm{Var}(X\mid Y)$ 混写.
- **来源**: 教材正文没有给条件方差的独立定义, 但 Tut08 Q1(a) 明确以它作为出发点, 属**课程要求**, 不是纯拓展.

### D9. 原像 (preimage) — `§3.5.1` (原文未编号)

- **定义**: 对 $g:\mathbb{R}\to\mathbb{R}$ 与 $A\subseteq\mathbb{R}$,
  $$g^{-1}(A):=\{x\in\mathbb{R}:g(x)\in A\}.$$
  这是**集合的原像**, 不是反函数 (即使 $g$ 没有反函数也有定义).
- **用途**: 若 $Y=g(X)$, 则
  $$F_Y(y)=P(g(X)\le y)=P\bigl(X\in g^{-1}((-\infty,y])\bigr),$$
  当 $X$ 有 PDF 时 $F_Y(y)=\int_{g^{-1}((-\infty,y])}f_X(x)\,dx$. 这个方法在 $g$ **不是一一映射**时照样可用.
- **直觉**: "问 $g(X)\le y$" 等价于"问 $X$ 落在哪块区域", 把对 $Y$ 的问题翻译回对 $X$ 的问题.
- **易错**: 非单调时原像可能是两段甚至可数段 (如 $Y=X^2$ 时 $g^{-1}((-\infty,y])=[-\sqrt{y},\sqrt{y}]$); 漏掉一段就漏一半概率.

### D10. 正向 Jacobian (forward Jacobian) — `§3.5.3` (原文未编号)

- **定义**: 设 $U=g(X,Y)$, $V=h(X,Y)$ 在相关区域上一一 (one-to-one)、偏导连续. 定义
  $$J_T(x,y):=\det\begin{pmatrix}\dfrac{\partial g}{\partial x}&\dfrac{\partial g}{\partial y}\\[6pt]\dfrac{\partial h}{\partial x}&\dfrac{\partial h}{\partial y}\end{pmatrix}.$$
- **用途**: 二维密度变换的分母因子 (T15).
- **直觉**: $J_T$ 是映射 $T=(g,h)$ 在点 $(x,y)$ 处的**局部面积伸缩率**; 密度要除以它才能保持总概率为 1.
- **易错**: "正向"是**对 $(x,y)$ 求导**, "逆向"是**对 $(u,v)$ 求导**; 两者互为倒数 (T16), 混用会差一个常数因子.

### D11. 前推测度 (pushforward measure) — `§3.5.4` (原文未编号)

- **定义**: 设 $X:(S,\mathcal{F},P)\to\mathbb{R}$ 是随机变量. 对 Borel 集 $B\subseteq\mathbb{R}$ 定义
  $$\mu_X(B):=P(X\in B)=P\bigl(X^{-1}(B)\bigr).$$
  则 $\mu_X=P\circ X^{-1}$ 称为 $X$ 的**分布**, 或**前推测度**.
- **与 CDF 的关系**: $F_X(x)=\mu_X((-\infty,x])$.
- **该视角总结的关系**: $(S,\mathcal{F},P)\xrightarrow{\ X\ }(\mathbb{R},\mathcal{B}(\mathbb{R}),\mu_X)$.
- **直觉**: 分布就是"把概率测度沿 $X$ 搬到实数轴上". 离散 $X$ 对应可数点质量之和; 连续 $X$ 对应关于 Lebesgue 测度绝对连续的测度 (密度即 Radon–Nikodym 导数); 混合 / 奇异情形也能统一描述.
- **用途**: 变换的统一语言 —— $\mu_{g(X)}=\mu_X\circ g^{-1}$ (T17); 也是 Ch4 转移概率、Ch5 到达时间分布的抽象说法 `[范围外]`.
- **易错**: $\mu_X$ 是**测度**不是函数; 写 $\mu_X(B)$ 时 $B$ 是集合, 不要写成 $\mu_X(x)$.

---

## 2. 定理 / 性质

### T1. 独立性与条件分布 (independence and conditional distributions) — `Prop 3.1.2`

- **假设**: $X\perp\!\!\!\perp Y$ (联合离散或联合连续), $p_X(x)>0$ (连续版 $f_X(x)>0$).
- **结论**: $p_{Y\mid X}(y\mid x)=p_Y(y)$, $F_{Y\mid X}(y\mid x)=F_Y(y)$. 即"知道 $X$ 的取值不改变 $Y$ 的分布".
- **证明思路**:
  1. 由独立性, 联合质量 / 密度分解: $p_{X,Y}(x,y)=p_X(x)p_Y(y)$ (连续版 $f_{X,Y}=f_Xf_Y$).
  2. 代入条件律定义, 约去 $p_X(x)$ (或 $f_X(x)$), 得 $p_{Y\mid X}=p_Y$.
  3. 对 $y$ 求和 (积分) 即得 CDF 版本.
- **用法 / 识别信号**: 题目出现"已知 $X$ 与 $Y$ 独立, 求 $E[Y\mid X]$ / $P(Y\in A\mid X=x)$"时, 直接答 $EY$ / $P(Y\in A)$, 不用积分. 反向也常用: 若算出条件律不依赖 $x$, 则可**判定独立** (Test02.heic Q3(b) 就是这条路).
- **反例 / 易错**: 只对**容许**的 $x$ 成立; 独立是"条件律不随 $x$ 变"的充分条件, 也是 (在正则条件下) 必要条件, 但"不相关"绝不够 (Ch2 `Ex 2.6.6`: 不相关但不独立).

### T2. 两个基本恒等式: $E[X\mid X]=X$ 与 $X\perp\!\!\!\perp Y\Rightarrow E[X\mid Y]=EX$ — `§3.2.2` (原文未编号)

- **假设**: 期望存在; 第二式需 $X\perp\!\!\!\perp Y$.
- **结论**: (i) $E[X\mid X]=X$ (作为随机变量相等); (ii) 若 $X\perp\!\!\!\perp Y$, 则 $E[X\mid Y]=EX$ (常值随机变量).
- **证明思路**:
  1. (i) 对固定 $x$: $E[X\mid X=x]=\sum_{x'}x'P(X=x'\mid X=x)=x$ (只有 $x'=x$ 项非零), 故 $E[X\mid X]=X$.
  2. (ii) 由 T1, $p_{X\mid Y}(x\mid y)=p_X(x)$ 对每个 $y$ 成立, 故 $E[X\mid Y=y]=\sum_x x\,p_X(x)=EX$ 与 $y$ 无关.
  3. 于是 $E[X\mid Y]$ 是常数随机变量 $EX$.
- **用法**: 化简条件期望表达式; 判断"条件期望能否退化为常数".
- **易错**: (ii) 的逆不成立 —— $E[X\mid Y]=EX$ 只说明**条件均值**不随 $Y$ 变, 不说明分布不随 $Y$ 变 (可能存在均值不变的高阶依赖). 因此"条件期望等于常数"不能反推独立.

### T3. 常值预测的均方最优性 (optimal constant prediction) — `§3.2.2` (原文未编号)

- **假设**: $EY^2<\infty$, $c\in\mathbb{R}$.
- **结论**: $E[(Y-c)^2]=\mathrm{Var}(Y)+(EY-c)^2$, 故使均方误差最小的常数是 $c=EY$, 最小值为 $\mathrm{Var}(Y)$.
- **证明思路**:
  1. 写 $Y-c=(Y-EY)+(EY-c)$.
  2. 平方取期望: 交叉项 $2(EY-c)E[Y-EY]=0$.
  3. 右端只剩 $(EY-c)^2$ 依赖 $c$, 故 $c=EY$ 唯一最小.
- **用法**: 说明"没有信息时的最优预测是均值"; 也是 T4 的引子 (有 $X$ 的信息时, 最优预测从常数升级为 $E[Y\mid X]$).
- **易错**: 均方误差下的最优是均值; 绝对误差下的最优是中位数 —— 题目没写"mean-square"就不要套这条.

### T4. 均方最优预测 (mean-square prediction) — `Prop 3.2.4`

- **假设**: $EY^2<\infty$; $m(X)=E[Y\mid X]$; $h$ 平方可积.
- **结论**:
  $$E\bigl[(Y-h(X))^{2}\bigr]=E\bigl[(Y-m(X))^{2}\bigr]+E\bigl[(m(X)-h(X))^{2}\bigr].$$
  因此 $h(X)=E[Y\mid X]$ 在一切 $X$ 的函数中最小化均方预测误差 (mean-square prediction error), 且等号成立 $\iff h(X)=m(X)$ a.s.
- **证明思路**:
  1. 展开 $Y-h(X)=(Y-m(X))+(m(X)-h(X))$.
  2. 交叉项 $2E[(Y-m(X))(m(X)-h(X))]$; 用全期望对 $X$ 取条件.
  3. 给定 $X$ 时 $m(X)-h(X)$ 是常数, 可提出条件期望, 而 $E[Y-m(X)\mid X]=E[Y\mid X]-m(X)=0$.
  4. 故交叉项为 0, 得分解式; 第二项非负, 等于 0 $\iff h(X)=m(X)$ a.s.
- **用法 / 识别信号**: 题目出现"best predictor""minimize $E[(Y-h(X))^2]$""projection"时, 答案就是 $E[Y\mid X]$; 证明时只写"展开 + 交叉项为零"两行即可.
- **易错**: 需要 $EY^2<\infty$ (平方可积); 若只说"期望存在"而不说二阶矩, 分解式中的项可能无穷.

### T5. 全期望定律 (law of total expectation / tower property) — `Thm 3.2.6`

- **假设**: 相关期望存在 (绝对可积).
- **结论**:
  $$EY=E\bigl[E[Y\mid X]\bigr];\qquad
  EY=\sum_x E[Y\mid X=x]\,p_X(x)\ \ (\text{离散});\qquad
  EY=\int_{-\infty}^{\infty}E[Y\mid X=x]\,f_X(x)\,dx\ \ (\text{连续}).$$
- **证明思路 (离散)**:
  1. 用 $p_{X,Y}(x,y)=p_{Y\mid X}(y\mid x)p_X(x)$.
  2. $\sum_x E[Y\mid X=x]p_X(x)=\sum_x\sum_y y\,p_{Y\mid X}(y\mid x)p_X(x)=\sum_x\sum_y y\,p_{X,Y}(x,y)$.
  3. 交换求和 (绝对收敛保证合法) 并边缘化 $\sum_x p_{X,Y}(x,y)=p_Y(y)$, 得 $\sum_y y\,p_Y(y)=EY$.
  连续版: 把求和换成积分, 用 $f_{Y\mid X}f_X=f_{X,Y}$ 与联合 LOTUS.
- **用法 / 识别信号**: 一切"分层求平均"的题. 典型三步: 找一个**好条件变量** $X$ → 算 $E[Y\mid X]$ → 再对 $X$ 取期望. 也用于**求概率**: $P(A)=E[\mathbf{1}_A]=E[P(A\mid X)]$ (T11). 下一章的首步分析就是它的 Markov 版.
- **易错**:
  - 写成 $E[E[Y\mid X]\mid Y]$ 之类 (内外层对象搞混).
  - 忘记验证可积性 / 绝对收敛.
  - 连续情形漏乘 $f_X(x)\,dx$ (把它写成"对 $x$ 求和").
  - 只对**一个**随机变量条件化; 多重条件时用 tower: $E[Y]=E[E[Y\mid X,Z]]$, 也可先对 $Z$ 再对 $X$.

### T6. 随机和的期望 (expectation of a random sum) — `Prop 3.2.8`

- **假设**: $N$ 为非负整值随机变量; $X_1,X_2,\ldots$ i.i.d.; $N$ 与所有 $X_i$ 独立; $EN<\infty$, $E\lvert X_1\rvert<\infty$.
- **结论**: 记 $S_N:=\sum_{i=1}^{N}X_i$ ($S_0:=0$), 则
  $$E[S_N]=(EN)(EX_1).$$
- **证明思路**:
  1. 条件于 $N=n$: $E[S_N\mid N=n]=E\bigl[\sum_{i=1}^{n}X_i\mid N=n\bigr]=\sum_{i=1}^{n}EX_i=n\,EX_1$; 第二步用"$N$ 与 $X_i$ 独立 $\Rightarrow$ 条件不改变 $X_i$ 的分布".
  2. 故 $E[S_N\mid N]=N\,EX_1$.
  3. 全期望: $E[S_N]=E[N\,EX_1]=(EN)(EX_1)$; $N=0$ 时空和为 0, 公式仍成立.
- **用法 / 识别信号**: "总索赔额""总受伤人数""复合分布""随机个数求和". 结论形如 **平均项数 × 单项均值**.
- **易错**:
  - 漏掉**独立性**: 若 $N$ 依赖 $X_i$ (例如 $N$ 是首次超过某阈值的时刻), 公式失效.
  - 漏掉 $EN<\infty$ 与 $E\lvert X_1\rvert<\infty$; 有重尾反例.
  - $S_0=0$ 的约定要写, 否则 $N=0$ 时 $\sum_{i=1}^{0}$ 无定义.

### T7. 条件期望的线性性与"提出已知量" (linearity and pulling out known factors) — `(自拟; Tut07 Q2, HW03 Q5, Quiz2 Q1)`

- **假设**: 相关期望存在; $a,b\in\mathbb{R}$; $g$ 为 Borel 可测函数.
- **结论**:
  $$E[aY+bZ\mid X]=aE[Y\mid X]+bE[Z\mid X];$$
  $$E[g(X)Y\mid X]=g(X)\,E[Y\mid X]\quad(\text{提出已知量});$$
  $$E[g(X)Y]=E\bigl[g(X)E[Y\mid X]\bigr]\quad(\text{提出 + 全期望}).$$
- **证明思路**:
  1. 对固定 $x$ 逐点验证: $E[aY+bZ\mid X=x]=\sum_{y,z}(ay+bz)P(Y=y,Z=z\mid X=x)=aE[Y\mid X=x]+bE[Z\mid X=x]$; 换成随机变量即得线性.
  2. 给定 $X$ 时 $g(X)$ 是常数, 从条件期望中提出: $E[g(X)Y\mid X]=g(X)E[Y\mid X]$.
  3. 再对两边取期望, 用 T5 得第三式.
- **用法 / 识别信号**: **证明题第一反应**. 2023 Q3(b) "用条件期望性质、不许积分"就是考这条; HW03 Q5 ($E[\psi(X)g(X)]=E[Yg(X)]$) 也是它.
- **易错**:
  - 提出的是**$X$ 的函数**, 不能提出 $Y$ 的函数.
  - $E[g(X)Y]$ 一般**不等于** $g(EX)\,EY$; 只有提出 $g(X)$ 后对 $Y$ 用全期望才对.
  - 条件期望的线性性不需要独立; 独立性只用来把 $E[Y\mid X]$ 退化成 $EY$.

### T8. 正交性 / 投影 (orthogonality / projection) 与协方差恒等式 — `(自拟; HW03 Q5, Tut07 Q1)`

- **假设**: $EY^2<\infty$; $g(X)$ 平方可积.
- **结论**:
  $$E\bigl[(Y-E[Y\mid X])\,g(X)\bigr]=0\quad(\text{正交性});\qquad
  \mathrm{Cov}(X,Y)=\mathrm{Cov}\bigl(X,E[Y\mid X]\bigr);$$
  若进一步 $E[Y\mid X]=a+bX$ 且 $\mathrm{Var}(X)>0$, 则
  $$b=\frac{\mathrm{Cov}(X,Y)}{\mathrm{Var}(X)},\qquad a=EY-b\,EX.$$
- **证明思路**:
  1. 正交性: $E[(Y-m(X))g(X)]=E\bigl[g(X)E[Y-m(X)\mid X]\bigr]=E[g(X)\cdot0]=0$, 其中 $m(X)=E[Y\mid X]$.
  2. 协方差恒等式: $\mathrm{Cov}(X,Y)=E[XY]-EX\,EY=E[X\,E[Y\mid X]]-EX\,E[E[Y\mid X]]=\mathrm{Cov}(X,E[Y\mid X])$.
  3. 线性情形: 由 (2), $\mathrm{Cov}(X,Y)=\mathrm{Cov}(X,a+bX)=b\,\mathrm{Var}(X)$, 解出 $b$; $a$ 由 $EY=a+bEX$ 定.
- **用法 / 识别信号**: "show that $\psi(X)=E[Y\mid X]$ is characterized by ...", "斜率", "best linear predictor", "回归". 结论 (3) 是简单线性回归的总体斜率.
- **易错**: 一般分布下 $E[Y\mid X]$ **未必线性**; (3) 只在**已知 / 假定条件均值线性**时成立. 一般的最优线性预测是 $EY+\frac{\mathrm{Cov}(X,Y)}{\mathrm{Var}(X)}(X-EX)$, 它等于 $E[Y\mid X]$ 当且仅当条件均值线性 (二元正态是特例).

### T9. 全方差公式 (law of total variance) — `(自拟; Tut08 Q1(a), Test01 Q4)`

- **假设**: $EY^2<\infty$.
- **结论**:
  $$\mathrm{Var}(Y)=E\bigl[\mathrm{Var}(Y\mid X)\bigr]+\mathrm{Var}\bigl(E[Y\mid X]\bigr).$$
- **证明思路**:
  1. 展开第一项: $E[\mathrm{Var}(Y\mid X)]=E[E[Y^2\mid X]]-E[(E[Y\mid X])^2]=E[Y^2]-E[m(X)^2]$, 其中 $m(X)=E[Y\mid X]$.
  2. 展开第二项: $\mathrm{Var}(m(X))=E[m(X)^2]-(E[m(X)])^2=E[m(X)^2]-(EY)^2$.
  3. 相加, 中间项 $-E[m^2]+E[m^2]$ 相消, 得 $E[Y^2]-(EY)^2=\mathrm{Var}(Y)$.
- **等价形式 (原文 §3.3.2 的写法)**: 也可直接写成
  $$\mathrm{Var}(X)=E\bigl[E[X^{2}\mid Y]\bigr]-\Bigl(E\bigl[E[X\mid Y]\bigr]\Bigr)^{2},$$
  它就是 $\mathrm{Var}(X)=E[X^2]-(EX)^2$ 对 $X^2$ 与 $X$ 分别用一次全期望 (T5). 两种写法都要会, 但**全方差形式**更能看出"层内 + 层间"的结构.
- **用法 / 识别信号**: 求方差时"先分层"——层内方差 + 层间方差. Test01 Q4 ($Y\sim\mathrm{Unif}(0,1)$, $X\mid Y=y\sim\mathrm{Unif}(0,y)$) 用它能一步出 $7/144$; 也可改用 $\mathrm{Var}(X)=E[X^2]-(EX)^2$ 配合 T5.
- **易错**:
  - 只写 $E[\mathrm{Var}(Y\mid X)]$, 漏掉 $\mathrm{Var}(E[Y\mid X])$; 或反之.
  - 把 $\mathrm{Var}(Y\mid X)$ 当成数; 它是随机变量, 外面还要取期望.
  - 与 $\mathrm{Var}(Y)=E[\mathrm{Var}(Y\mid X)]+\mathrm{Var}(E[Y\mid X])$ 中两项的顺序 / 含义搞反 (前者层内, 后者层间).

### T10. 随机和的方差 (variance of a random sum) — `(自拟; Tut08 Q1(b), Test02 Q2, 讲义 §3.2.4 拓展)`

- **假设**: $S_N=\sum_{i=1}^{N}X_i$, $X_i$ i.i.d.; $N\perp\!\!\!\perp\{X_i\}$; $EN<\infty$, $\mathrm{Var}(N)<\infty$, $EX_1^2<\infty$.
- **结论**:
  $$\mathrm{Var}(S_N)=EN\cdot\mathrm{Var}(X_1)+\mathrm{Var}(N)\,(EX_1)^{2}.$$
- **证明思路**:
  1. 条件于 $N=n$: $E[S_N\mid N=n]=n\,EX_1$, $\mathrm{Var}(S_N\mid N=n)=n\,\mathrm{Var}(X_1)$ (独立和方差可加).
  2. 故 $E[S_N\mid N]=N\,EX_1$, $\mathrm{Var}(S_N\mid N)=N\,\mathrm{Var}(X_1)$.
  3. 用 T9: $\mathrm{Var}(S_N)=E[N\,\mathrm{Var}(X_1)]+\mathrm{Var}(N\,EX_1)=EN\,\mathrm{Var}(X_1)+(EX_1)^2\mathrm{Var}(N)$.
- **用法 / 识别信号**: 复合分布 / 随机和的二阶矩 (Test02 Q2(b) 就是它); 与 T6 配对记.
- **易错**:
  - 漏掉第二项 (以为 $\mathrm{Var}(S_N)=EN\,\mathrm{Var}(X_1)$).
  - 把 $(EX_1)^2$ 写成 $E[X_1^2]$ (后者会多出 $\mathrm{Var}(X_1)$ 的部分).
  - 需要 $\mathrm{Var}(N)<\infty$; 只有 $EN<\infty$ 不够.

### T11. 条件化算概率与全概率 (conditioning for probabilities) — `§3.3.2` (原文未编号)

- **假设**: 相关条件概率有定义.
- **结论**: 若 $A$ 为事件, 则
  $$P(A)=E\bigl[P(A\mid X)\bigr]=\begin{cases}\sum_y P(A\mid Y=y)\,p_Y(y),\\[2pt] \int_{-\infty}^{\infty}P(A\mid Y=y)\,f_Y(y)\,dy,\end{cases}$$
  且连续情形 $P(Y\in A\mid X=x)=\int_A f_{Y\mid X}(y\mid x)dy$.
- **证明思路**: 取指示函数 $\mathbf{1}_A$, 对 $E[\mathbf{1}_A]=E[E[\mathbf{1}_A\mid X]]$ 用 T5, 即得.
- **用法**: 事件 $A$ 的概率难算、但"给定 $Y=y$ 后 $A$ 变简单"时用. 也用于求混合分布的 PMF / CDF (2023 Q4(a), Test01 Q6).
- **易错**: 连续情形必须乘 $f_Y(y)dy$; 若条件事件是 $\{X=x\}$ (零概率), 要改用条件密度而不是条件概率.

### T12. 二元正态的边缘与独立性 (marginals and independence) — `§3.3.3` (原文正文)

> 边缘 / 独立结论已写入 §1 D7; 本条只保留证明.

- **假设**: $(X,Y)$ 为 D7 的二元正态.
- **结论**: $X\sim N(\mu_X,\sigma_X^2)$, $Y\sim N(\mu_Y,\sigma_Y^2)$; 在二元正态族内 $X\perp\!\!\!\perp Y\iff\rho=0$.
- **证明思路**:
  1. 配方 $u^2-2\rho uv+v^2=(u-\rho v)^2+v^2(1-\rho^2)$, 把联合密度写成
     $$f_{X,Y}=\frac{1}{2\pi\sigma_X\sigma_Y\sqrt{1-\rho^2}}\,e^{-v^2/2}\exp\Bigl(-\frac{(u-\rho v)^2}{2(1-\rho^2)}\Bigr).$$
  2. 对 $x$ (即 $u$) 积分: $\int e^{-(u-\rho v)^2/(2(1-\rho^2))}du=\sqrt{2\pi(1-\rho^2)}$, 系数整理得 $f_Y(y)=\frac{1}{\sqrt{2\pi}\sigma_Y}e^{-v^2/2}$, 即 $N(\mu_Y,\sigma_Y^2)$; $X$ 同理.
  3. $\rho=0$ 时指数分离为 $(u^2+v^2)/2$, 密度分解为两个正态密度之积 $\Rightarrow$ 独立; 反之独立 $\Rightarrow$ $\mathrm{Cov}=0$ $\Rightarrow$ (族内) $\rho=0$.
- **用法**: 读题时先写边缘; 判断独立性时"族内看 $\rho$".
- **易错**: $\rho=0\iff$ 独立**只在二元正态族内**成立; 一般分布下零相关不蕴含独立 (Ch2 `Ex 2.6.6`).

### T13. 二元正态的条件分布 (conditional distribution in a bivariate normal model) — `Prop 3.3.4`

> 条件律已写入 §1 D7; 本条只保留证明.

- **假设**: $(X,Y)$ 二元正态, $\lvert\rho\rvert<1$, $f_Y(y)>0$.
- **结论**:
  $$X\mid(Y=y)\sim N\Bigl(\mu_X+\rho\frac{\sigma_X}{\sigma_Y}(y-\mu_Y),\ \sigma_X^{2}(1-\rho^{2})\Bigr),$$
  从而
  $$E[X\mid Y]=\mu_X+\rho\frac{\sigma_X}{\sigma_Y}(Y-\mu_Y),\qquad \mathrm{Var}(X\mid Y)=\sigma_X^{2}(1-\rho^{2}).$$
- **证明思路**:
  1. 用 T12 的分解 $f_{X,Y}=f_Y(y)\cdot\frac{1}{\sqrt{2\pi(1-\rho^2)}\sigma_X}\exp\bigl(-\frac{(u-\rho v)^2}{2(1-\rho^2)}\bigr)$.
  2. 除以 $f_Y(y)$ 得 $f_{X\mid Y}(x\mid y)=\frac{1}{\sqrt{2\pi(1-\rho^2)}\sigma_X}\exp\bigl(-\frac{(u-\rho v)^2}{2(1-\rho^2)}\bigr)$, 即 $u\mid v\sim N(\rho v,1-\rho^2)$.
  3. 还原 $u=(x-\mu_X)/\sigma_X$: 均值 $\mu_X+\rho\sigma_X v=\mu_X+\rho\frac{\sigma_X}{\sigma_Y}(y-\mu_Y)$, 方差 $\sigma_X^2(1-\rho^2)$.
  4. 正态的均值就是位置参数, 故 $E[X\mid Y=y]=\mu_X+\rho\frac{\sigma_X}{\sigma_Y}(y-\mu_Y)$, 换成随机变量即 $E[X\mid Y]$.
- **对称版本 (自拟)**: $Y\mid(X=x)\sim N\bigl(\mu_Y+\rho\frac{\sigma_Y}{\sigma_X}(x-\mu_X),\ \sigma_Y^2(1-\rho^2)\bigr)$.
- **用法 / 识别信号**: 题目出现"bivariate normal""求 $E[X\mid Y]$""条件密度"时, 先配方再套公式; 若给的是标准形 ($\mu=0,\sigma=1$), 直接 $Y\mid X=x\sim N(\rho x,1-\rho^2)$ (Quiz2 Q3(a) 就是这个特例).
- **注意**:
  - **条件方差与 $y$ 无关** (同方差, homoscedastic), 这是二元正态的特有结构, 一般分布下条件方差可以依赖 $y$.
  - $\rho\to\pm1$ 时条件方差 $\to0$, 条件均值趋于线性关系 $X\approx\mu_X\pm\frac{\sigma_X}{\sigma_Y}(Y-\mu_Y)$ (退化正态).
  - $\rho=0$ 时 $E[X\mid Y]=\mu_X$ 且条件方差 $=\sigma_X^2$, 与独立一致.
- **易错**:
  - 把 $\sigma_X/\sigma_Y$ 写成 $\sigma_Y/\sigma_X$ (条件 $X\mid Y$ 用的是 $\sigma_X$ 在上).
  - 条件方差写成 $\sigma_X^2(1-\rho)$ (漏平方); 或写成 $\sigma_X^2-\rho\sigma_X\sigma_Y$ 之类.
  - 忘记 $X\mid Y=y$ 的均值里 $(y-\mu_Y)$ 是**减均值**后再乘.

### T14. 一维变量替换 (one-dimensional change of variables) — `Prop 3.5.2`

- **假设**: $Y=g(X)$; $g$ 在包含 $X$ 支撑的区间上**严格单调** (strictly monotone) 且可微; 反函数 $g^{-1}$ 可微.
- **结论**: 对 $y$ 属于 $g$ 的值域,
  $$f_Y(y)=f_X\bigl(g^{-1}(y)\bigr)\Bigl\lvert\frac{d}{dy}g^{-1}(y)\Bigr\rvert;$$
  在值域之外 $f_Y(y)=0$.
- **证明思路**:
  1. $g$ 严格增: $g(X)\le y\iff X\le g^{-1}(y)$, 故 $F_Y(y)=F_X(g^{-1}(y))$; 链式法则得 $f_Y=f_X(g^{-1}(y))(g^{-1})'(y)$, 此时导数 $>0$, 绝对值可去掉.
  2. $g$ 严格减: $g(X)\le y\iff X\ge g^{-1}(y)$, 故 $F_Y(y)=1-F_X(g^{-1}(y))+P(X=g^{-1}(y))$; 求导 (末项对 $y$ 几乎处处导数为 0) 得 $-f_X(g^{-1}(y))(g^{-1})'(y)$, 此时导数 $<0$, 取绝对值统一.
  3. 两情形合并即得公式.
- **用法 / 识别信号**: 单调变换 (线性、幂、指数、logit 等) 求密度首选. 记住口诀: **"密度乘 Jacobian"**, 即 $f_Y(y)=f_X(x)\bigl\lvert dx/dy\bigr\rvert$, $x=g^{-1}(y)$.
- **易错**:
  - **漏绝对值**是本题型第一失分点 (减函数时直接得到负密度).
  - $g$ **非单调**时不能用 (如 $Y=X^2$): 退回 D9 原像法或分片求和.
  - 忘记写"值域之外为 0"; 忘记先求 $f_X$ 的支撑.
  - 与"随机变量函数的期望"混淆: 求期望用 LOTUS, **不需要**求 $f_Y$; 只有题目要"分布 / 密度"时才做变换.

### T15. 二维变换与 Jacobian 公式 (two-dimensional transformations and Jacobians) — `§3.5.3` (原文正文)

- **假设**: $(X,Y)$ 有联合 PDF $f_{X,Y}$; $U=g(X,Y)$, $V=h(X,Y)$ 在相关区域上**一一**, 逆为 $X=a(U,V)$, $Y=b(U,V)$, 偏导连续, $J_T\neq0$.
- **结论**:
  $$f_{U,V}(u,v)=f_{X,Y}\bigl(a(u,v),b(u,v)\bigr)\frac{1}{\lvert J_T(a(u,v),b(u,v))\rvert}
  =f_{X,Y}\bigl(a(u,v),b(u,v)\bigr)\Bigl\lvert\det\frac{\partial(a,b)}{\partial(u,v)}\Bigr\rvert.$$
- **证明思路**:
  1. 对可积检验函数 $\varphi$: $E[\varphi(U,V)]=\iint\varphi(g(x,y),h(x,y))f_{X,Y}(x,y)\,dx\,dy$.
  2. 换元 $(u,v)=(g(x,y),h(x,y))$, 由多变量换元公式 $dx\,dy=\bigl\lvert\det\frac{\partial(a,b)}{\partial(u,v)}\bigr\rvert\,du\,dv$.
  3. 得 $E[\varphi(U,V)]=\iint\varphi(u,v)\,f_{X,Y}(a,b)\bigl\lvert\det\frac{\partial(a,b)}{\partial(u,v)}\bigr\rvert\,du\,dv$ 对一切 $\varphi$ 成立, 故括号内即 $f_{U,V}$.
- **用法 / 识别信号**: 题目出现"$U=XY$, $V=X/Y$""$Y_1=X_1+X_2$, $Y_2=X_1-X_2$""求 $(U,V)$ 的联合密度"时用. 步骤固定: **反解 → 算正向 Jacobian → 取倒数 → 代入 → 翻译支撑**.
- **易错**:
  - 用正向 Jacobian 却**没取倒数** (差常数因子).
  - 没检查一一性: 非一一时要分片, 每片分别换元再相加.
  - **支撑翻译**错 (见 题解 §1 A12): 密度的非零区域是原像, 不是"看起来像"的区域.
  - 忘记 $\lvert J_T\rvert$ 取绝对值.

### T16. 逆函数定理与 Jacobian 的互逆 (inverse function theorem) — `§3.5.3` (原文正文)

- **假设**: 同 T15, 变换可逆且偏导连续.
- **结论**:
  $$J_T(x,y)\cdot\det\frac{\partial(a,b)}{\partial(u,v)}=1\quad(\text{在对应点处}),\qquad
  \Bigl\lvert\det\frac{\partial(a,b)}{\partial(u,v)}\Bigr\rvert=\frac{1}{\lvert J_T\rvert}.$$
- **证明思路**: 逆映射的 Jacobi 矩阵是原映射 Jacobi 矩阵的**逆矩阵**; 由 $\det(A^{-1})=1/\det(A)$ 即得.
- **用法 / 识别信号**: 两种写法只差一个倒数, 选计算量小的那个; 算完用另一条核对.
- **易错**: 两式混用 (如写了 $1/\lvert J_T\rvert$ 又乘了逆 Jacobian, 结果差平方).

### T17. 前推测度的变换规则 (pushforward under a map) — `§3.5.4` (原文正文)

- **假设**: $X$ 为随机变量, $g$ Borel 可测.
- **结论**: $\mu_X(B)=P(X^{-1}(B))$; 且
  $$\mu_{g(X)}=\mu_X\circ g^{-1},\qquad\text{即}\quad \mu_{g(X)}(B)=\mu_X\bigl(g^{-1}(B)\bigr).$$
- **证明思路**: 按定义 $\mu_{g(X)}(B)=P(g(X)\in B)=P(X\in g^{-1}(B))=\mu_X(g^{-1}(B))$.
- **用法**: 统一 §3.5.1–§3.5.3 的语言 —— 原像法、单调公式、Jacobian 都是"把 $\mu_X$ 沿 $g$ 推过去"的具体算法. 也解释了为什么"分布"可以不依赖 PMF/PDF 存在.
- **易错**: 把 $\mu_X\circ g^{-1}$ 的次序写反 ($g^{-1}\circ\mu_X$ 无意义); 忘记 $g^{-1}(B)$ 是集合原像.

### T18. 最佳奖品 / 秘书问题 (best-prize / secretary problem) — `§3.4` (原文未编号)

- **设定**: $n$ 个**互不相同**的奖品按**均匀随机顺序**逐个出现; 只能接受一个, 拒绝后不可召回. 策略: 先拒绝前 $k$ 个, 之后接受**第一个优于前 $k$ 个**的奖品.
- **结论**: 令 $B$ = "选中全局最佳", $I$ = 最佳奖品的真实位置, 则
  $$P(I=i)=\frac1n,\qquad
  P(B\mid I=i)=\begin{cases}0,&i\le k,\\[2pt]\dfrac{k}{i-1},&i>k,\end{cases}$$
  $$P_k(B)=\frac{k}{n}\sum_{i=k+1}^{n}\frac{1}{i-1}=\frac{k}{n}\sum_{j=k}^{n-1}\frac1j.$$
  大 $n$ 渐近: $P_k(B)\approx\frac{k}{n}\log\frac{n}{k}$; 令 $x=k/n$ 得 $f(x)=x\log\frac1x$, 在 $x=e^{-1}$ 取最大值, 故
  $$k\approx\frac{n}{e},\qquad P_k(B)\approx\frac1e\approx0.368.$$
- **证明思路**:
  1. 顺序均匀 $\Rightarrow$ 最佳位置 $I$ 在 $\{1,\ldots,n\}$ 上均匀, $P(I=i)=1/n$.
  2. $i\le k$ 时最佳奖品在"拒绝区"被扔掉, $P(B\mid I=i)=0$.
  3. $i>k$ 时, 策略成功 $\iff$ 前 $i-1$ 个中的最优者落在前 $k$ 个位置. 由对称性, 这个最优者的位置在 $1,\ldots,i-1$ 上均匀, 故概率 $k/(i-1)$.
  4. 对 $I$ 用全概率: $P_k(B)=\sum_{i=k+1}^{n}\frac1n\cdot\frac{k}{i-1}$; 换指标 $j=i-1$ 得第二式.
  5. 渐近: $\sum_{j=k}^{n-1}1/j\approx\int_k^n dx/x=\log(n/k)$; 令 $x=k/n$, 则 $P\approx x\log(1/x)$; $f'(x)=-\log x-1=0\Rightarrow x=e^{-1}$, $f''=-1/x<0$ 故为最大值, $f(1/e)=1/e$.
- **用法 / 识别信号**: "逐个到来、只能选一个、拒绝不可召回、最大化选中最佳的概率". 核心技巧是**条件于最佳位置** $I$, 把"策略成功"翻译成"前 $i-1$ 个的相对次序"事件.
- **易错**:
  - 把 $P(B\mid I=i)$ 写成 $(k/n)^{i-1}$ 之类 (误以为要连续 $i-1$ 次都落在前 $k$); 正确事件只是"前 $i-1$ 个的**最大者**落在前 $k$ 位", 概率 $k/(i-1)$.
  - 求和下界写错: $\sum_{i=k+1}^{n}1/(i-1)=\sum_{j=k}^{n-1}1/j$ (不是 $\sum_{j=k+1}^{n}1/j$).
  - 把 $x\log(1/x)$ 的导数算成 $\log(1/x)+1=0\Rightarrow x=e$ (符号错); 正确是 $-\log x-1=0\Rightarrow x=e^{-1}$.
  - 忘写"$n$ 大时"这一前提; $k=n/e$ 是渐近最优, 小 $n$ 需直接枚举.

### 证明思路速查

| 条目 | 一句话核心 |
|---|---|
| T1 | 独立性把联合质量分解, 约去边缘 |
| T2 | 逐点代入; 独立时条件律退化为边缘 |
| T3 | 展开成 $(Y-EY)+(EY-c)$, 交叉项为零 |
| T4 | 展开成 $(Y-m)+(m-h)$, 交叉项条件期望为零 |
| T5 | 交换求和 / 联合 LOTUS, 边缘化 |
| T6 | 条件于 $N=n$, 再用全期望 |
| T7 | 逐点验证 + 给定 $X$ 时 $g(X)$ 是常数 |
| T8 | 对 $X$ 取条件, 提出 $g(X)$ |
| T9 | $\mathrm{Var}$ 定义展开, 中间项相消 |
| T10 | 全方差 + $E[S_N\mid N]$, $\mathrm{Var}(S_N\mid N)$ |
| T11 | 指示函数 + 全期望 |
| T12 | 配方后对 $u$ 积分 (高斯积分) |
| T13 | 联合密度 $\div$ 边缘密度, 读正态核 |
| T14 | 单调性把 $F_Y$ 写成 $F_X(g^{-1})$, 链式法则 |
| T15 | 检验函数 + 多变量换元 |
| T16 | 逆矩阵行列式互为倒数 |
| T17 | pushforward 定义一代到底 |
| T18 | 条件于 $I$, 次序统计量的相对位置 |

### 例题精解 (E1–E9)

#### E1. 两个独立泊松变量在已知和下的条件分布 (two independent Poisson variables conditioned on their sum) — `Ex 3.1.3`

- **题**: $X\sim\mathrm{Poisson}(\lambda_1)$, $Y\sim\mathrm{Poisson}(\lambda_2)$, $X\perp\!\!\!\perp Y$. 对 $0\le k\le n$, 求 $P(X=k\mid X+Y=n)$.
- **解**: 由 Poisson 可加性 (Ch2 `Ex 2.7.6`), $X+Y\sim\mathrm{Poisson}(\lambda_1+\lambda_2)$. 于是
  $$p_{X\mid X+Y}(k\mid n)=\frac{P(X=k,\,Y=n-k)}{P(X+Y=n)}
  =\frac{e^{-\lambda_1}\lambda_1^{k}/k!\cdot e^{-\lambda_2}\lambda_2^{n-k}/(n-k)!}{e^{-(\lambda_1+\lambda_2)}(\lambda_1+\lambda_2)^{n}/n!}
  =\binom{n}{k}\Bigl(\frac{\lambda_1}{\lambda_1+\lambda_2}\Bigr)^{k}\Bigl(\frac{\lambda_2}{\lambda_1+\lambda_2}\Bigr)^{n-k}.$$
  故
  $$X\mid(X+Y=n)\sim\mathrm{Bin}\Bigl(n,\ \frac{\lambda_1}{\lambda_1+\lambda_2}\Bigr).$$
- **验算**: $\sum_{k=0}^{n}\binom{n}{k}p^k(1-p)^{n-k}=1$, $p=\lambda_1/(\lambda_1+\lambda_2)$.
- **直觉**: 已知总数为 $n$ 时, "每个事件来自源 1"独立地以概率 $p=\lambda_1/(\lambda_1+\lambda_2)$ 发生 —— 可加性给"总数", 均匀标记 (thinning) 给"来源比例". (Ch5 的泊松稀疏是它的连续时间版, `[范围外]`.)
- **易错**: 分子必须写 $P(X=k,Y=n-k)$ (联合质量), 分母必须是**和的边缘质量**; 不能把分母写成 $P(X+Y=n\mid X=k)$.

#### E2. 泊松例再访: 条件期望 (the Poisson example revisited) — `Ex 3.2.3`

- **题**: 承接 E1, 求 $E[X\mid X+Y=n]$ 与 $E[X\mid X+Y]$.
- **解**: 由 E1, $X\mid(X+Y=n)\sim\mathrm{Bin}(n,p)$, $p=\lambda_1/(\lambda_1+\lambda_2)$, 二项均值为 $np$, 故
  $$E[X\mid X+Y=n]=n\frac{\lambda_1}{\lambda_1+\lambda_2}.$$
  把常数 $n$ 换成随机变量 $X+Y$:
  $$E[X\mid X+Y]=\frac{\lambda_1}{\lambda_1+\lambda_2}(X+Y).$$
- **验算 (全期望自检)**: 两边取期望, $E[X]=\lambda_1$, 右端 $=\frac{\lambda_1}{\lambda_1+\lambda_2}(\lambda_1+\lambda_2)=\lambda_1$ ✓. 这个"取期望回原值"的核对适用于一切条件期望答案.
- **易错**: 第二问不是"把 $n$ 换成 $X+Y$ 就完事"的形式游戏 —— 正确理由是: 条件期望作为 $X+Y$ 的函数, 在每个值 $n$ 上等于 $n p$, 故整体等于 $p(X+Y)$ (D3).

#### E3. 掷骰子与部分信息 (a die roll and partial information) — `Ex 3.2.5`

- **题**: 掷公平骰子, $Y$ 为点数, $X=\mathbf{1}_{\{Y\text{ 为偶数}\}}$. 求无信息时的最优常数预测、$E[Y\mid X=1]$、$E[Y\mid X=0]$ 与 $E[Y\mid X]$.
- **解**: 无信息时最优常数为
  $$EY=\frac{1+2+3+4+5+6}{6}=\frac72.$$
  被告知奇偶性后:
  $$E[Y\mid X=1]=\frac{2+4+6}{3}=4,\qquad E[Y\mid X=0]=\frac{1+3+5}{3}=3,$$
  $$E[Y\mid X]=4\,\mathbf{1}_{\{X=1\}}+3\,\mathbf{1}_{\{X=0\}}=3+X.$$
- **验算**: $E[3+X]=3+\frac12=\frac72=EY$ ✓.
- **要点**: $E[Y\mid X]$ 是 $X$ 的函数; 本题中它恰好是 $X$ 的**线性**函数, 但一般不是. 求解离散条件期望的稳妥办法是**列表**: 对每个 $x$ 算一个数, 再用指示函数拼成随机变量 (题解 §1 A3).

#### E4. 矿工问题 (the miner problem) — `Ex 3.2.7`

- **题**: 矿工困于三条隧道的矿井, 每次均匀随机选一条. 隧道 1 用 3 h 脱险; 隧道 2 用 5 h 回到起点; 隧道 3 用 7 h 回到起点. 令 $T$ 为脱险总时间, 求 $ET$.
- **解**: 令 $J$ 为首次选择的隧道. 由"回到起点 = 重新开始"的**重启结构**:
  $$E[T\mid J=1]=3,\qquad E[T\mid J=2]=5+ET,\qquad E[T\mid J=3]=7+ET.$$
  由全期望 ($J$ 均匀):
  $$ET=\frac13\bigl(3+(5+ET)+(7+ET)\bigr)=\frac{15+2ET}{3}\ \Longrightarrow\ 3ET=15+2ET\ \Longrightarrow\ ET=15.$$
- **变体**: 若隧道 2、3 的延迟改为 $a,b$, 则 $ET=\frac13(3+a+ET+b+ET)\Rightarrow ET=3+a+b$.
- **要点**: "回到起点"意味着条件期望里**出现目标量 $ET$ 自身**, 于是得到关于 $ET$ 的线性方程. 这是"条件期望解递推"的标准手法 (题解 §1 A10), 下一章的首步分析是同一套路.
- **易错**: 忘记把"失败后重新开始"的期望写成 $5+ET$ 而不是 $5$; 或把方程写成 $ET=\frac13(3+5+7)$ (漏掉自指项).

#### E5. 标准正态变量的平方 (the square of a standard normal variable) — `Ex 3.5.1`

- **题**: $X\sim N(0,1)$, $Y=X^{2}$. 求 $F_Y$ 与 $f_Y$.
- **解**: $y<0$ 时 $F_Y(y)=0$ (因 $Y\ge0$). 对 $y\ge0$,
  $$F_Y(y)=P\bigl(-\sqrt{y}\le X\le\sqrt{y}\bigr)=\Phi(\sqrt{y})-\Phi(-\sqrt{y})=2\Phi(\sqrt{y})-1.$$
  求导 ($y>0$):
  $$f_Y(y)=\varphi(\sqrt{y})\cdot\frac{1}{2\sqrt{y}}+\varphi(-\sqrt{y})\cdot\frac{1}{2\sqrt{y}}=\frac{1}{\sqrt{y}}\varphi(\sqrt{y})=\frac{1}{\sqrt{2\pi y}}e^{-y/2}.$$
  这是**自由度 1 的卡方分布** (chi-squared with one degree of freedom) $\chi^2_1$ 的密度.
- **验算**: 令 $u=\sqrt y$, $dy=2u\,du$, 得 $\frac{2}{\sqrt{2\pi}}\int_0^\infty e^{-u^2/2}du=2\cdot\frac12=1$ ✓.
- **要点**: $g$ 非单调, **不能**用 T14; 必须用原像法 (D9) 或"分片 + 相加". 两个分支的导数相同, 故结果是两项之和.

#### E6. 和与差 (sum and difference) — `Ex 3.5.3`

- **题**: $Y_1=X_1+X_2$, $Y_2=X_1-X_2$. 求逆变换与 $(Y_1,Y_2)$ 的联合密度.
- **解**: 逆变换
  $$X_1=\frac{Y_1+Y_2}{2},\qquad X_2=\frac{Y_1-Y_2}{2}.$$
  正向 Jacobian:
  $$J_T=\det\begin{pmatrix}1&1\\1&-1\end{pmatrix}=-2,\qquad \lvert J_T\rvert=2,$$
  故
  $$f_{Y_1,Y_2}(y_1,y_2)=\frac12 f_{X_1,X_2}\Bigl(\frac{y_1+y_2}{2},\frac{y_1-y_2}{2}\Bigr).$$
- **核对**: 用逆变换的 Jacobian, $\det\begin{pmatrix}1/2&1/2\\1/2&-1/2\end{pmatrix}=-\frac12$, 绝对值 $\frac12$, 与 $1/\lvert J_T\rvert=\frac12$ 一致 ✓ (T16).
- **要点**: 这是二维变换的"母题"; HW04 Q1 ($U=XY$, $V=X/Y$) 与 2023 Q2(c) 是同一流程 (题解 §1 A12), 只是 $\lvert J_T\rvert$ 与支撑不同.

#### E7. 两个独立标准正态的和与差 (sum and difference of two independent standard normals) — `Ex 3.5.4`

- **题**: $X_1,X_2$ i.i.d. $N(0,1)$, 同上定义 $Y_1,Y_2$. 求 $f_{Y_1,Y_2}$ 并判断独立性.
- **解**: 代入 $f_{X_1,X_2}=\frac{1}{2\pi}e^{-(x_1^2+x_2^2)/2}$, 注意
  $$x_1^2+x_2^2=\Bigl(\frac{y_1+y_2}{2}\Bigr)^2+\Bigl(\frac{y_1-y_2}{2}\Bigr)^2=\frac{y_1^2+y_2^2}{2},$$
  故
  $$f_{Y_1,Y_2}(y_1,y_2)=\frac{1}{4\pi}\exp\Bigl(-\frac{y_1^2+y_2^2}{4}\Bigr)=\Bigl(\frac{1}{\sqrt{4\pi}}e^{-y_1^2/4}\Bigr)\Bigl(\frac{1}{\sqrt{4\pi}}e^{-y_2^2/4}\Bigr).$$
  右端是两个 $N(0,2)$ 密度之积, 故
  $$Y_1\perp\!\!\!\perp Y_2,\qquad Y_1,Y_2\sim N(0,2).$$
- **要点**: 为何独立? 两条路 —— (i) 联合密度分解成边缘密度之积 (本题); (ii) $Y_1,Y_2$ 是联合正态的线性变换, 且 $\mathrm{Cov}(Y_1,Y_2)=\mathrm{Var}(X_1)-\mathrm{Var}(X_2)=0$, 联合正态下零相关 $\Rightarrow$ 独立 (T12). 与 Ch2 `Ex 2.6.6` (不相关但不独立) 对照: 一般分布下不成立.
- **易错**: 只算 $\mathrm{Cov}=0$ 就下结论独立 —— 必须先说明"联合正态"这一步; 或只做密度分解却漏写"这是两个 $N(0,2)$ 密度之积"的理由.

#### E8. 把均匀正方形变成菱形 (transforming a uniform square into a diamond) — `Ex 3.5.6`

- **题**: $X_1,X_2$ i.i.d. $\mathrm{Unif}[0,1]$, 仍取 $Y_1=X_1+X_2$, $Y_2=X_1-X_2$. 求 $f_{Y_1,Y_2}$ 的非零区域.
- **解**: 因 $f_{X_1,X_2}=1$ 在单位正方形上, 由 E6 的因子 $\frac12$,
  $$f_{Y_1,Y_2}(y_1,y_2)=\frac12\quad\text{当 } 0\le y_1+y_2\le2,\ 0\le y_1-y_2\le2,$$
  其余处为 0. 该区域是顶点为
  $$(0,0),\quad(1,1),\quad(2,0),\quad(1,-1)$$
  的**菱形** (diamond) —— 单位正方形旋转 $45^\circ$ 并放大 $\sqrt2$ 倍的结果.
- **验算**: 菱形两对角线长均为 2, 面积 $=\frac12\cdot2\cdot2=2$; 密度 $\frac12$, 故 $\iint f=\frac12\cdot2=1$ ✓.
- **要点**: 密度在支撑上是**常数**时, 支撑的确定比密度值更关键. 支撑 = 原像 (D9), 不是"看起来像"的区域 (题解 §1 A12).
- **易错**: 把支撑写成 $0\le y_1\le2$, $-1\le y_2\le1$ 的矩形 (那是菱形之外的正方形); 或漏掉 $\lvert J_T\rvert=\frac12$ 导致积分为 2.

#### E9. 标准高斯向量的正交变换 (orthogonal transformations of a standard Gaussian vector) — `Rem 3.5.5`

- **题**: $X_1,X_2$ i.i.d. $N(0,1)$, $O$ 为 $2\times2$ 正交矩阵 (orthogonal matrix), $r>0$, 令
  $$\begin{pmatrix}Z_1\\Z_2\end{pmatrix}=r\,O\begin{pmatrix}X_1\\X_2\end{pmatrix}.$$
  证明 $Z_1\perp\!\!\!\perp Z_2$, 且各服从 $N(0,r^2)$.
- **证明**: 记 $\mathbf{x}=(X_1,X_2)^{\top}$, 其密度为 $\frac{1}{2\pi}e^{-\lVert\mathbf{x}\rVert^{2}/2}$. 映射 $\mathbf{x}\mapsto\mathbf{z}=rO\mathbf{x}$ 的 Jacobi 矩阵为 $rO$, 故
  $$\Bigl\lvert\det\frac{\partial\mathbf{z}}{\partial\mathbf{x}}\Bigr\rvert=r^{2}\lvert\det O\rvert=r^{2},$$
  逆映射 $\mathbf{x}=\frac1rO^{\top}\mathbf{z}$ 的 Jacobian 绝对值为 $1/r^{2}$. 又正交性保持范数:
  $$\lVert\mathbf{x}\rVert^{2}=\frac{1}{r^{2}}\lVert O^{\top}\mathbf{z}\rVert^{2}=\frac{1}{r^{2}}\lVert\mathbf{z}\rVert^{2}.$$
  于是
  $$f_{\mathbf{Z}}(\mathbf{z})=\frac{1}{2\pi}e^{-\lVert\mathbf{z}\rVert^{2}/(2r^{2})}\cdot\frac{1}{r^{2}}=\frac{1}{2\pi r^{2}}e^{-(z_1^{2}+z_2^{2})/(2r^{2})},$$
  即两个 $N(0,r^{2})$ 密度之积, 故独立且各为 $N(0,r^{2})$. $\blacksquare$
- **要点**: 标准正态密度**旋转不变**; E7 的和–差经重标度 ($r=\sqrt2$) 对应某个特定正交矩阵. 这是"$\chi^2$ 分解、样本均值与残差独立"的几何根源 `[拓展]`.
- **易错**: 忘记 $r$ 的 Jacobian 因子 $r^2$; 把 $\lVert O^{\top}\mathbf z\rVert=\lVert\mathbf z\rVert$ 写成 $=\lVert O\rVert\lVert\mathbf z\rVert$.

---

## 3. 必背公式表

| 名称 | 公式 | 适用条件 | 备注 |
|---|---|---|---|
| 离散条件 PMF | $p_{Y\mid X}(y\mid x)=\dfrac{p_{X,Y}(x,y)}{p_X(x)}$ | 联合离散, $p_X(x)>0$ | 分母是**边缘** |
| 离散条件 CDF | $F_{Y\mid X}(y\mid x)=\sum_{v\le y}p_{Y\mid X}(v\mid x)$ | 同上 | 固定 $x$ 是普通 CDF |
| 独立 ⇒ 条件 = 边缘 | $p_{Y\mid X}(y\mid x)=p_Y(y)$ | $X\perp\!\!\!\perp Y$ | 反向可用于判独立 |
| Poisson 条件二项 | $X\mid(X+Y=n)\sim\mathrm{Bin}\Bigl(n,\dfrac{\lambda_1}{\lambda_1+\lambda_2}\Bigr)$ | $X\sim\mathrm{Poisson}(\lambda_1)$, $Y\sim\mathrm{Poisson}(\lambda_2)$ 独立 | 条件于**和** |
| 连续条件 PDF | $f_{Y\mid X}(y\mid x)=\dfrac{f_{X,Y}(x,y)}{f_X(x)}$ | 联合连续, $f_X(x)>0$ | 由短区间极限合法化 |
| 连续条件概率 | $P(Y\in A\mid X=x)=\int_A f_{Y\mid X}(y\mid x)\,dy$ | 同上 | $A$ 可依赖 $x$ |
| 条件期望 (离散) | $E[Y\mid X=x]=\sum_y y\,p_{Y\mid X}(y\mid x)$ | 绝对收敛 | 记 $m(x)$ |
| 条件期望 (连续) | $E[Y\mid X=x]=\int y\,f_{Y\mid X}(y\mid x)\,dy$ | $f_X(x)>0$ | $E[Y\mid X]=m(X)$ |
| 全期望 | $EY=E[E[Y\mid X]]$ | 期望存在 | 离散求和 / 连续积分 |
| 基本恒等式 | $E[X\mid X]=X$; $\;X\perp\!\!\!\perp Y\Rightarrow E[X\mid Y]=EX$ | 期望存在 | 第二式反之不真 |
| 均方预测 | $E[(Y-h(X))^2]=E[(Y-m(X))^2]+E[(m(X)-h(X))^2]$ | $EY^2<\infty$ | 最小值在 $h=m$ |
| 全方差 | $\mathrm{Var}(Y)=E[\mathrm{Var}(Y\mid X)]+\mathrm{Var}(E[Y\mid X])$ | $EY^2<\infty$ | 层内 + 层间 |
| 随机和期望 | $E\Bigl[\sum_{i=1}^{N}X_i\Bigr]=(EN)(EX_1)$ | $N\perp\!\!\!\perp\{X_i\}$, $EN<\infty$, $E\lvert X_1\rvert<\infty$ | $S_0=0$ |
| 随机和方差 | $\mathrm{Var}(S_N)=EN\,\mathrm{Var}(X_1)+\mathrm{Var}(N)(EX_1)^2$ | 再加 $\mathrm{Var}(N)<\infty$, $EX_1^2<\infty$ | 两项都不能漏 |
| 提出已知量 | $E[g(X)Y\mid X]=g(X)E[Y\mid X]$; $E[g(X)Y]=E[g(X)E[Y\mid X]]$ | 可积 | 证明题主力 |
| 正交性 | $E[(Y-E[Y\mid X])g(X)]=0$ | $EY^2<\infty$ | 投影 / 刻画 |
| 二元正态密度 | $f_{X,Y}=\dfrac{1}{2\pi\sigma_X\sigma_Y\sqrt{1-\rho^2}}\exp\Bigl\{-\dfrac{u^2-2\rho uv+v^2}{2(1-\rho^2)}\Bigr\}$ | $\lvert\rho\rvert<1$ | $u=\frac{x-\mu_X}{\sigma_X}$, $v=\frac{y-\mu_Y}{\sigma_Y}$ |
| 二元正态条件律 | $X\mid(Y=y)\sim N\Bigl(\mu_X+\rho\dfrac{\sigma_X}{\sigma_Y}(y-\mu_Y),\ \sigma_X^2(1-\rho^2)\Bigr)$ | 二元正态 | 条件方差与 $y$ 无关 |
| 一维单调变换 | $f_Y(y)=f_X(g^{-1}(y))\Bigl\lvert\dfrac{d}{dy}g^{-1}(y)\Bigr\rvert$ | $g$ 严格单调可微 | 值域外为 0 |
| 二维 Jacobian | $f_{U,V}(u,v)=f_{X,Y}(a,b)\Bigl\lvert\det\dfrac{\partial(a,b)}{\partial(u,v)}\Bigr\rvert=\dfrac{f_{X,Y}(a,b)}{\lvert J_T(a,b)\rvert}$ | 一一, 偏导连续, $J_T\neq0$ | 正逆互为倒数 |
| 前推测度 | $\mu_X(B)=P(X^{-1}(B))$; $\mu_{g(X)}=\mu_X\circ g^{-1}$ | Borel $B$ | 统一语言 |
| 最佳奖品 | $P_k(B)=\dfrac{k}{n}\sum_{j=k}^{n-1}\dfrac1j\approx\dfrac{k}{n}\log\dfrac nk$; 最优 $k\approx n/e$, $P\approx1/e$ | 随机顺序, 拒绝不可召回 | 条件于最佳位置 |

---

## 4. 与 past paper 的对应

> 只索引题号与考点, 不写解答. 解答见 `PP01`–`PP04` 文档 (4 份均已生成).

### 4.1 Final 卷

| Past paper | 题号 | 考点 | 本文小节 |
|---|---|---|---|
| PP01 2019-12-09 | Q1(f) | 条件于零概率事件 $\{X=s\}$: 条件密度比 + 积分, 得 $P(Y<t\mid X=s)$ | §1 D5; 题解 §1 A14 |
| PP01 2019-12-09 | Q1(h) | $\min/\max$ 的联合密度: 二对一映射的二维变换 (分片 + Jacobian) | §2 T15; 题解 §1 A11, A12 |
| PP01 2019-12-09 | Q3(b) | 条件概率 / 条件分布 | §1 D1; §2 T5 |
| PP02 2021-12-09 | Q1(a)–(d) | 联合密度 $x(y-x)e^{-y}$ ($0\le x\le y$): 两个边缘 + 两个条件密度 + $E[X\mid Y]$, $E[Y\mid X]$ | §1 D5, D6; §2 T11; 题解 §1 A2, A3 |
| PP02 2021-12-09 | Q3(a)–(d) | Bernoulli 混合: 条件于 $p$ 的二项; 随机 $p$ 下的 $P(X=k)$ 与 $P(X=k_1\mid Y=k_2)$ | §2 T5, T11; 题解 §1 A4, A5 |
| PP03 2022-12-15 | Q1(a)–(b) | 联合密度 $\frac18(y^2-x^2)e^{-y}$ ($-y<x<y$): 条件密度 $f_{X\mid Y}$ 与 $E[X\mid Y]$ | §1 D5, D6; 题解 §1 A2, A3 |
| PP03 2022-12-15 | Q2(a)–(c) | 多项分布: $E[Y_1]$, $E[Y_1\mid Y_2=0]$, $E[Y_1\mid Y_2>0]$ (条件化后降维) | §2 T2, T5; 题解 §1 A3, A4 |
| PP03 2022-12-15 | Q3 | 条件于连续 $U$: $X\mid U=u\sim\mathrm{Bin}(n,u)$, 求 $P(X=i)=\int_0^1\cdots du$ | §1 D5; §2 T5; 题解 §1 A5 |
| PP04 2023-12-11 | Q2(c) | $V=XY$, $W=X/Y$ 的联合密度 (二维 Jacobian, 可不写支撑) | §2 T15; 题解 §1 A12 |
| PP04 2023-12-11 | Q3(a)–(b) | $E[Y\mid X]$; 用条件期望性质 (不许积分) 算 $E[Y(X^2+2)]$ | §2 T5, T7, T8; 题解 §1 A8 |
| PP04 2023-12-11 | Q4(a)–(b) | $X\sim B(1,e^{-Y})$, $Y\sim\mathrm{Exp}(\lambda)$: $X$ 的 PMF + $Y\mid X=1$ 的条件 CDF | §1 D4, D5; 题解 §1 A5, A14 |

**范围外题** (保留题号, 一句考点; 不展开):

| 试卷 | 题号 | 考点 | 原因 |
|---|---|---|---|
| PP02 2021-12-09 | Q7, Q8 | 双服务器排队 / 水库降雨 (泊松过程) | Ch5, `[范围外]` |
| PP03 2022-12-15 | Q5 | 泊松到达条件于 $N(1)=2$ 的均匀次序统计量 | Ch5, `[范围外]` |
| PP03 2022-12-15 | Q6 | 两服务台 Poisson 到达 / 指数服务 | Ch5, `[范围外]` |
| PP04 2023-12-11 | Q5 | 指数服务台排队 / 期望等待 | Ch5, `[范围外]` |
| PP04 2023-12-11 | Q6 | 两种鸟的泊松过程 / 条件二项 | Ch5, `[范围外]` |

### 4.2 课程题源 (Tut / HW / Test / Quiz)

| 来源 | 题号 | 考点 | 本文小节 |
|---|---|---|---|
| Tut07 | Q1(a)(b) | $\mathrm{Cov}(X,Y)=\mathrm{Cov}(X,E[Y\mid X])$; 线性条件均值的斜率 | §2 T8; 题解 §1 A8 |
| Tut07 | Q2(a)(b) | 条件期望线性性; 独立 ⇒ $E[Y\mid X]=EY$ | §2 T2, T7 |
| Tut07 | Q3 | 独立 Poisson 之和为 Poisson (E1 的前置) | cross-ref Part02 (MGF / 卷积) |
| Tut07 | Q4 | 最近三掷两正: 停时 $E[N]$ 的状态方程 | §2 T5; 题解 §1 A10 |
| Tut08 | Q1(a)(b) | 条件方差的定义; 全方差; 随机和方差 | §1 D8; §2 T9, T10 |
| Tut08 | Q2(a)–(e) | 首次下降: $f(x)=1+\int_x^1f(y)dy$ 的积分方程 + 尾和 | §2 T5; 题解 §1 A10 |
| Tut08 | Q3(a)–(c) | coupon 末张对称 / singleton 期望 | cross-ref Part02 (§2.5.6) |
| HW03 | Q4(a)(b) | Poisson 恒等式 $E[Ng(N)]=\lambda E[g(N+1)]$; 复合和 $E[Sg(S)]$ | 题解 §1 A7; `[拓展]` §2 T6 备注 |
| HW03 | Q5 | $\psi(X)=E[Y\mid X]$ 的刻画 $E[\psi(X)g(X)]=E[Yg(X)]$ | §2 T7, T8 |
| HW03 | Q3 | 三角形 $f=1/x$: 条件密度 + 圆盘条件概率 | cross-ref §1 D5, 题解 §1 A2, A14 (题源在任务清单外) |
| HW04 | Q1 | $U=XY$, $V=X/Y$ 的联合密度与支撑 | §2 T15, T16; 题解 §1 A12 |
| Test01 | Q4(a)(b) | $Y\sim\mathrm{Unif}(0,1)$, $X\mid Y=y\sim\mathrm{Unif}(0,y)$: $EX$, $\mathrm{Var}(X)$ | §2 T5, T9; 题解 §1 A4, A6 |
| Test01 | Q5(a)–(c) | $E[X_n\mid X_{n-1}]$, $\mathrm{Var}(X_n\mid X_{n-1})$, 迭代求 $\mathrm{Var}(X_n)$ | §2 T5; 题解 §1 A6, A10 |
| Test02 | Q2(a)(b) | 复合 Poisson 随机和: $E[S]$, $\mathrm{Var}(S)$ | §2 T6, T10; 题解 §1 A7 |
| Test02 | Q2(c)(d) | 复合分布: $P(S=0)=e^{-4}$, $P(S=1)=2e^{-4}$ (只用 Poisson 与 $Y_i\ge1$) | §2 T6; 题解 §1 A7 |
| Test02 | Q2(e)(f) | 复合分布递推 (Ch5 命题) | `[范围外]`, 只作了解 |
| Quiz2 (Test02.heic) | Q1(a)–(d) | 条件期望四条: 线性 / 独立 / $E[X\mid X]=X$ / 全期望 | §2 T2, T5, T7 |
| Quiz2 (Test02.heic) | Q3(a)(b) | 二元正态条件密度; $Z=(Y-\rho X)/\sqrt{1-\rho^2}$ 与 $X$ 独立 | §2 T12, T13; 题解 §1 A9 |

---

## 5. 自检清单

### 5.1 最容易失分的 10 个点

| # | 陷阱 | 正确做法 | 出处 |
|---|---|---|---|
| 1 | 把 $E[Y\mid X]$ 当成数 | 它是 $m(X)$, 是随机变量; 只有 $E[Y\mid X=x]$ 才是数 | D3, Quiz2 Q1 |
| 2 | 连续情形写 $P(Y\le y,X=x)/P(X=x)$ | 分母为 0; 必须用密度比 $f_{X,Y}/f_X$ 或短区间极限 | D5, PP01 Q1(f) |
| 3 | 条件密度漏写支撑 / 边缘积分限错 | 先写联合支撑, 固定 $x$ 后重写 $y$ 的范围; $0<x<y$ 时 $f_X(x)=\int_x^\infty$ | 题解 §1 A2, PP02 Q1 |
| 4 | 全方差漏一项 | $\mathrm{Var}=E[\mathrm{Var}(\cdot\mid\cdot)]+\mathrm{Var}(E[\cdot\mid\cdot])$ 两项都要 | T9 |
| 5 | 随机和方差漏 $\mathrm{Var}(N)(EX_1)^2$ | 两项: $EN\,\mathrm{Var}(X_1)+\mathrm{Var}(N)(EX_1)^2$ | T10 |
| 6 | 单调变换漏绝对值 | $f_Y=f_X(g^{-1})\lvert(g^{-1})'\rvert$; 减函数时导数为负 | T14, 题解 §1 A11 |
| 7 | 非单调变换硬套 T14 | 平方 / 绝对值 / $\min,\max$ 用原像法或分片 | D9, E5 |
| 8 | Jacobian 正逆混用 / 不取倒数 | 正向 $J_T$ 取 $1/\lvert J_T\rvert$; 或逆 Jacobian 直接乘; 两者互为倒数 | T15, T16 |
| 9 | 二元正态条件方差写成 $\sigma_X^2(1-\rho)$ | 是 $\sigma_X^2(1-\rho^2)$; 均值里是 $\rho\frac{\sigma_X}{\sigma_Y}(y-\mu_Y)$ | T13 |
| 10 | 最佳奖品 $P(B\mid I=i)$ 写错 | 是 $k/(i-1)$ (前 $i-1$ 个的最大者落在前 $k$ 位), 不是 $(k/n)^{i-1}$ | T18 |

补充两条概念性陷阱:

- **"条件期望等于常数" ≠ 独立.** 只有 $E[Y\mid X]=EY$ 这一条, 不足以推出 $Y$ 的分布不随 $X$ 变 (T2 易错).
- **"不相关" ≠ 独立**, 除二元正态族内 (T12).

### 5.2 自检清单

- [ ] 能默写 D1–D7 的定义式 (含条件 PMF / PDF / CDF / 条件期望), 并说清 $E[Y\mid X]$ 与 $E[Y\mid X=x]$ 的区别.
- [ ] 能复述 T1, T4, T5, T6, T13, T14 的假设与结论.
- [ ] 能独立写出 T5 (离散 + 连续), T9, T10, T13, T14, T15 的证明思路 (每步 1 行).
- [ ] 能默写 §3 表中的全部公式 (至少: 条件 PDF、全期望、全方差、随机和期望/方差、二元正态条件律、一维/二维变换、最佳奖品).
- [ ] 能说出 8 个 Example 的结论 (E1–E8) 与 1 个 Remark 的结论 (E9).
- [ ] 能识别 final 题型: 给联合密度求条件律与条件期望; 条件期望性质证明; 随机和; 变换求密度; 二元正态.
- [ ] 能在 15 分钟内完整做一道"联合密度 → 边缘 → 条件密度 → 条件期望"的题 (2021 Q1 / 2022 Q1 型).
- [ ] 能不看笔记写出 2023 Q3(b) 那种"用性质、不积分"的推导.
- [ ] 知道 Ch5 的泊松内容 `[范围外]`, 不把时间花在 E1 的连续时间版本上.
- [ ] 做完任何题都做一次验算 (条件密度积分为 1 / 条件期望取期望回原值; 见 题解 §1 A4 / A8).

---

## 附录: 覆盖对照

### A. 源 PDF 逐条

| source | item | doc section | status |
|---|---|---|---|
| Lec Ch3 §3.1.1 | Def 3.1.1 离散条件分布 (PMF / CDF / 三条性质) | §1 D1 | covered |
| Lec Ch3 §3.1.1 | 固定 $x$ 后是普通分布 (Ch1 `Prop 1.2.2` 搬用) | §1 D1 | covered |
| Lec Ch3 §3.1.1 | Prop 3.1.2 独立性与条件分布 | §2 T1 | covered |
| Lec Ch3 §3.1.2 | Ex 3.1.3 两独立 Poisson 条件于和 | §2 E1 | covered |
| Lec Ch3 §3.2.1 | Def 3.2.1 条件期望 (给定 $X=x$, 离散) | §1 D2 | covered |
| Lec Ch3 §3.2.1 | Def 3.2.2 条件期望 (给定 $X$, 随机变量) | §1 D3 | covered |
| Lec Ch3 §3.2.1 | 一般事件 $E[Y\mid A]$ | §1 D4 | covered |
| Lec Ch3 §3.2.1 | Ex 3.2.3 泊松例再访 | §2 E2 | covered |
| Lec Ch3 §3.2.2 | 常值预测 $E[(Y-c)^2]=\mathrm{Var}(Y)+(EY-c)^2$ | §2 T3 | covered |
| Lec Ch3 §3.2.2 | Prop 3.2.4 均方最优预测 | §2 T4 | covered |
| Lec Ch3 §3.2.2 | Ex 3.2.5 骰子与部分信息 | §2 E3 | covered |
| Lec Ch3 §3.2.2 | 恒等式 $E[X\mid X]=X$, $X\perp\!\!\!\perp Y\Rightarrow E[X\mid Y]=EX$ | §2 T2 | covered |
| Lec Ch3 §3.2.3 | Thm 3.2.6 全期望 (含离散证明) | §2 T5 | covered |
| Lec Ch3 §3.2.4 | Ex 3.2.7 矿工问题 | §2 E4 | covered |
| Lec Ch3 §3.2.4 | Prop 3.2.8 随机和期望 (含证明) | §2 T6 | covered |
| Lec Ch3 §3.3.1 | 短区间极限动机 (为什么不能直接相除) | §1 D5 | covered |
| Lec Ch3 §3.3.1 | Def 3.3.1 连续条件 CDF / PDF | §1 D5 | covered |
| Lec Ch3 §3.3.1 | $P(Y\in A\mid X=x)=\int_A f_{Y\mid X}$, $A$ 可依赖 $x$ (圆盘例) | §1 D5 | covered |
| Lec Ch3 §3.3.1 | 归一化自洽 | §1 D5 | covered |
| Lec Ch3 §3.3.2 | Def 3.3.2 连续条件期望 | §1 D6 | covered |
| Lec Ch3 §3.3.2 | 连续全期望 | §2 T5 | covered |
| Lec Ch3 §3.3.2 | 条件化算概率 (离散和 / 连续积分) | §2 T11 | covered |
| Lec Ch3 §3.3.2 | 条件化算方差 $\mathrm{Var}(X)=E[E[X^2\mid Y]]-(E[E[X\mid Y]])^2$ | §2 T9 (备注), §1 D8 | covered |
| Lec Ch3 §3.3.3 | Def 3.3.3 二元正态密度 | §1 D7 | covered |
| Lec Ch3 §3.3.3 | 边缘为正态; 族内 $\rho=0\iff$ 独立 (含配方证明) | §2 T12 | covered |
| Lec Ch3 §3.3.3 | Prop 3.3.4 二元正态条件律 (含配方证明) | §2 T13 | covered |
| Lec Ch3 §3.4 | 最佳奖品 / 秘书问题: $P_k(B)$, 积分逼近, $k\approx n/e$, $P\approx1/e$ | §2 T18 | covered |
| Lec Ch3 §3.5.1 | 原像法 $F_Y(y)=P(X\in g^{-1}((-\infty,y]))$ | §1 D9 | covered |
| Lec Ch3 §3.5.1 | Ex 3.5.1 $Y=X^2$, $X\sim N(0,1)$ → $\chi^2_1$ | §2 E5 | covered |
| Lec Ch3 §3.5.2 | Prop 3.5.2 一维变量替换 (含增 / 减两情形证明) | §2 T14 | covered |
| Lec Ch3 §3.5.3 | 正向 Jacobian $J_T$ 定义 | §1 D10 | covered |
| Lec Ch3 §3.5.3 | 二维 Jacobian 公式 (含检验函数证明) | §2 T15 | covered |
| Lec Ch3 §3.5.3 | 逆函数定理: $J_T\cdot\det\partial(a,b)/\partial(u,v)=1$ | §2 T16 | covered |
| Lec Ch3 §3.5.3 | Ex 3.5.3 和与差 (逆变换 + Jacobian $-2$) | §2 E6 | covered |
| Lec Ch3 §3.5.3 | Ex 3.5.4 两独立标准正态的和与差独立, $N(0,2)$ | §2 E7 | covered |
| Lec Ch3 §3.5.3 | Rem 3.5.5 标准高斯向量的正交变换 | §2 E9 | covered |
| Lec Ch3 §3.5.3 | Ex 3.5.6 均匀正方形 → 菱形 | §2 E8 | covered |
| Lec Ch3 §3.5.4 | 前推测度 $\mu_X=P\circ X^{-1}$, $F_X(x)=\mu_X((-\infty,x])$ | §1 D11 | covered |
| Lec Ch3 §3.5.4 | $\mu_{g(X)}=\mu_X\circ g^{-1}$ | §2 T17 | covered |
| Summary Ch3 | 条件律: 离散情形 (4 条) | §3 表 | covered |
| Summary Ch3 | 条件律: 连续情形 (3 条) | §3 表 | covered |
| Summary Ch3 | 条件期望与条件化恒等式 (全期望 / 两恒等式 / 全概率) | §3 表 | covered |
| Summary Ch3 | 随机和与均方预测 | §3 表 | covered |
| Summary Ch3 | 二元正态条件化 | §3 表 | covered |
| Summary Ch3 | 变换 (原像 / 单调 / Jacobian / pushforward) | §3 表 | covered |
| Summary Ch3 | 最佳奖品策略 | §3 表 | covered |

### B. 课程题源与试卷

| source | item | doc section | status |
|---|---|---|---|
| Tut07 Q1(a)(b) | 协方差恒等式 + 线性条件均值斜率 | §2 T8 | covered |
| Tut07 Q2(a)(b) | 线性性 + 独立退化 | §2 T2, T7 | covered |
| Tut07 Q3 | Poisson 可加性 | cross-ref Part02 | cross-ref |
| Tut07 Q4 | 停时 $E[N]$ 状态方程 | §2 T5; 题解 §1 A10 | covered |
| Tut08 Q1(a)(b) | 全方差 + 随机和方差 | §1 D8; §2 T9, T10 | covered |
| Tut08 Q2(a)–(e) | 积分方程 / 首降 | 题解 §1 A10 | covered |
| Tut08 Q3(a)–(c) | coupon 对称 | cross-ref Part02 §2.5.6 | cross-ref |
| HW03 Q4(a)(b) | Poisson 恒等式 + 复合和 | 题解 §1 A7 | covered |
| HW03 Q5 | $\psi(X)=E[Y\mid X]$ 刻画 | §2 T7, T8 | covered |
| HW03 Q3 | 三角形条件密度 | §1 D5; 题解 §1 A14 | cross-ref |
| HW04 Q1 | $U=XY$, $V=X/Y$ | §2 T15, T16; 题解 §1 A12 | covered |
| Test01 Q4(a)(b) | 条件均匀求 $EX$, $\mathrm{Var}(X)$ | §2 T5, T9; 题解 §1 A4, A6 | covered |
| Test01 Q5(a)–(c) | 条件矩迭代 | §2 T5; 题解 §1 A10 | covered |
| Test02 Q2(a)(b) | 复合 Poisson 随机和 | §2 T6, T10; 题解 §1 A7 | covered |
| Test02 Q2(c)(d) | 复合分布: $P(S=0)$, $P(S=1)$ | §2 T6; 题解 §1 A7 | covered |
| Test02 Q2(e)(f) | 复合分布递推 | — | range-out (Ch5) |
| Quiz2 (Test02.heic) Q1(a)–(d) | 条件期望四条性质 | §2 T2, T5, T7 | covered |
| Quiz2 (Test02.heic) Q3(a)(b) | 二元正态条件密度 + 独立化 | §2 T12, T13; 题解 §1 A9 | covered |
| PP01 2019-12-09 Q1(f) | 条件于零概率事件 | §1 D5; 题解 §1 A14 | covered |
| PP01 2019-12-09 Q1(h) | min/max 联合密度 | §2 T15; 题解 §1 A11, A12 | covered |
| PP02 2021-12-09 Q1 | 联合密度 → 条件密度 → 条件期望 | §1 D5, D6; §2 T11; 题解 §1 A2, A3 | covered |
| PP02 2021-12-09 Q3 | 随机 $p$ 的 Bernoulli 混合 | §2 T5, T11; 题解 §1 A4, A5 | covered |
| PP02 2021-12-09 Q7, Q8 | 排队 / 水库 (Poisson) | — | range-out (Ch5) |
| PP03 2022-12-15 Q1 | 条件密度 + $E[X\mid Y]$ | §1 D5, D6; 题解 §1 A2, A3 | covered |
| PP03 2022-12-15 Q2 | 多项分布条件期望 | §2 T2, T5; 题解 §1 A3, A4 | covered |
| PP03 2022-12-15 Q3 | 条件于连续 $U$ 的二项 | §1 D5; 题解 §1 A5 | covered |
| PP03 2022-12-15 Q5 | 泊松条件次序统计量 | — | range-out (Ch5) |
| PP04 2023-12-11 Q2(c) | $V=XY$, $W=X/Y$ | §2 T15; 题解 §1 A12 | covered |
| PP04 2023-12-11 Q3 | $E[Y\mid X]$ + 性质运算 | §2 T5, T7, T8; 题解 §1 A8 | covered |
| PP04 2023-12-11 Q4 | 随机参数 Bernoulli + 条件 CDF | §1 D4, D5; 题解 §1 A5, A14 | covered |
| PP04 2023-12-11 Q6 | 两种鸟的 Poisson 过程 | — | range-out (Ch5) |

### C. 自拟 / 拓展与交叉核对

| item | 类型 | 依据 | doc section |
|---|---|---|---|
| 条件方差 $\mathrm{Var}(Y\mid X)$ 的定义 | (自拟) | Tut08 Q1(a) 的定义 + 教材 §3.3.2 的方差公式 | §1 D8 |
| 全方差公式 | (自拟) | Tut08 Q1(a); 讲义 §3.2.4 拓展 | §2 T9 |
| 随机和方差 | (自拟) | Tut08 Q1(b); Test02 Q2(b); 讲义 §3.2.4 拓展 | §2 T10 |
| 条件期望线性性 / 提出已知量 | (自拟) | Tut07 Q2(a); HW03 Q5; Quiz2 Q1(a) | §2 T7 |
| 正交性与协方差恒等式 | (自拟) | HW03 Q5; Tut07 Q1; 讲义 §3.2.2 推论 | §2 T8 |
| 二元正态条件律的对称版本 $Y\mid X$ | (自拟) | 由 T13 对称交换 $(X,\sigma_X)\leftrightarrow(Y,\sigma_Y)$ | §2 T13 |
| Poisson 恒等式 $E[Ng(N)]=\lambda E[g(N+1)]$ | `[拓展]` | HW03 Q4; 复合和的 size-bias 技巧 | §3 表 (HW03 Q4) |
| 条件密度作为正则条件分布 | `[拓展]` | 测度论; 本课只要求会用公式 | §1 D5 |
| $\chi^2$ 分解 / 样本均值与残差独立 | `[拓展]` | E9 的几何解释; 数理统计 | §2 E9 |
| 交叉核对: 讲义 §3.2.2 推论 (正交性) 与 HW03 Q5 一致 | 核对 | `Lec03 … Ch03 讲义.md` vs `Homework03 解答.md` | §2 T8 |
| 交叉核对: cheatsheet Ch3 条目与本文章节一致 | 核对 | `cheatsheet.md` L163–L186 (Def), L352–L374 (Prop), L568–L573 (自拟补充), L627 (Thm), L735 (Rem), L805–L826 (Ex) | 全文 |
| 交叉核对: 题集03 P1–P21 / 练习 1–13 | 核对 | `题集/题集03 ch03 conditional transformations.md` | 全文 |

### D. 未决 / 需复核

1. **页码冲突**: 章目录写 "p.44–56" (印刷页), PDF 物理页为 45–57 (偏移 $+1$). 本文按印刷页引用; 已在文首注明.
2. **2022 Q1 题面 OCR 损坏**: 文本层读作 `(y' - x*)e*/8`; 按归一化 $\int_{-y}^{y}(y^2-x^2)dx=4y^3/3$, $\int_0^\infty y^3e^{-y}dy=6$ 反推为 $f=\frac18(y^2-x^2)e^{-y}$, 与题面区域 $0<y<\infty$, $-y<x<y$ 自洽 (总积分 1). 建议 reviewer 目视复核 p.2.
3. **2023 Q2(c) OCR 歧义**: 文本层读作 "W =4X/Y", 渲染图确认为 $W=X/Y$ (无因子 4). 本文按 $W=X/Y$ 索引.
4. **2021 Q1 OCR 损坏**: 文本层为 "f(@,y)=xy—azje", 渲染 170 dpi 确认为 $f(x,y)=x(y-x)e^{-y}$, $0\le x\le y<\infty$; 归一化 $\int_0^\infty y^3e^{-y}/6\,dy=1$ ✓.
5. **条件方差 / 全方差 / 随机和方差**在教材中未编号 (只有 §3.3.2 的一个方差恒等式与 §3.2.4 的期望版), 本文按 Tut08 Q1 补为 (自拟) 条目; 若 reviewer 认为超出 "原文编号" 范围, 可降级为 `[拓展]`, 但 Tut08 明确要求掌握.
6. **PP02–PP04 解析文档已生成**; §4 的题号索引已按 PP 文档回填, 链接见各 PP 文档.
7. **Test02 Q2(c)(d)** 用 Poisson + $Y_i\ge1$ 即可, 属 Ch2/Ch3; **Q2(e)(f)** 的复合分布递推属 Ch5, 标 `[范围外]`. 不据此扩展 Ch3 正文.
