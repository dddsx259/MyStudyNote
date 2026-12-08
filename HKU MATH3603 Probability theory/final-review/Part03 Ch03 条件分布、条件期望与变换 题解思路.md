# Part03 Ch03 条件分布、条件期望与变换 题解思路

> 生成: final-review skill | 课程: MATH3603 | 单元: Part03 (Ch03 Conditional Distributions, Conditional Expectation, and Transformations) | 源: `tut/Tut07.pdf` + `tut/Tut07 sol.pdf`, `tut/Tut08.pdf` + `tut/Tut08 sol.pdf`, `assignment/Homework03.pdf` Q4–Q5 + `Homework03 official solution.pdf`, `assignment/Homework04.pdf` Q1 + `Homework04 official solution.pdf`, `docs/archives/previous/test&quiz/Test01 with solution.pdf` Q4–Q5, `Test02 with solution.pdf` Q2, `Test02.heic` Q1/Q3 (sips 转 PNG 后目视校对), `test&quiz/Quiz02 范围内往年真题 题目考点解答.md` (仅交叉核对), `Lec/Lec01 probability theory lecture notes.pdf` Ch3 (印刷页 44–56 = 物理页 45–57) 与 `Lec/Lec03 probability theory lecture notes Ch03 讲义.md` 的 Ex 3.1.3–Ex 3.5.6 / Rem 3.5.5 / §3.4 / 拓展练习 T1–T4, `final-review/PP01 2019-12-09 Final 中文解析.md` Q1(f)(h), `exam-review/exambase_158694.pdf` / `163277` / `164537` / `165797` 的 Ch3 题面
> 交叉核对: `final-review/Part03 Ch03 条件分布、条件期望与变换 知识点.md` (节号 `§1 D*` / `§2 T*` 以它为准; 原知识点 §3 K1–K12 已整节删除, 全部并入本文 A1–A14, 映射见附录 B); `cheatsheet.md` Ch3; `题集/题集03 ch03 conditional transformations.md` (仅覆盖对照)
> 最后更新: 2026-12-06
> 覆盖: 技巧 / 题型 A1–A14 (每个配一道完整例题) + 证明 P1–P7; 附录逐题索引
> 考试范围: Ch1–Ch4; Ch5 Poisson 过程 `[范围外]`
> 性质说明: 本文是**技巧库 + 完整例题集**: 每个 `A{k}` = 一个可迁移技巧 + 一道完整例题 (识别信号 / 技巧要点 / 核心步骤 / 题目原文 / 中文翻译 / 逐步解析 / 为什么用这个技巧), 解析可照着写进答卷; 同型题只在「变体」登记题号与一句话差异, 不重复解答. 需要其余同型题的官方解答时看 `tut/* sol.pdf`, `assignment/Homework0* official solution.pdf`, 或对应 PP 文档.

**编号约定**: `A{k}` = 一个技巧 / 题型条目, 每条 = 识别信号 + 技巧要点 + 核心步骤 + 一道完整例题; 同型题全部进 `变体`, 不重复解答. `P{k}` = 证明 archetype. `知识点 §x Dn` / `知识点 §x Tn` / `知识点 §x En` 指配套知识点文档 [Part03 Ch03 条件分布、条件期望与变换 知识点](<Part03 Ch03 条件分布、条件期望与变换 知识点.md>) 的定义 / 定理 / 例题编号 (该文档已不设技巧节). `Def 3.x.y` / `Prop 3.x.y` / `Thm 3.x.y` / `Ex 3.x.y` / `Rem 3.5.5` 是源 PDF 原文编号. 源题 ID 统一写成 `Tut07 Q1(a)` / `HW03 Q4(b)` / `Test01(sol) Q4(a)` / `Test02 Q2(b)` / `Quiz2 Q1(c)` / `Ex 3.5.1` 形式. `Test01(sol)` 专指 `docs/archives/previous/test&quiz/Test01 with solution.pdf` (带官方解); `Test02(sol)` 同理.

**为什么按 archetype 而不是按题号**: Ch3 的真题结构是"**给一个条件描述 / 一个联合密度 / 一个策略, 三问往下推**", 三问只换工具不换模型 (2021 Q1 是边缘→条件密度→两个条件期望; 2022 Q1 是条件密度→条件期望; 2023 Q3 是求 $E[Y\mid X]$→用性质算混合矩). 把 31 道课程题 + 21 个真题小问压成 14 + 7 个套路后, 考场上只剩一件事: **认出这一问属于哪个 archetype, 照完整例题的第一步动笔**.

---

## 0. 使用方法

### 0.1 四条读法

1. **先看识别信号, 再限时做完整例题**. 每个 A{k} 的「完整例题」是唯一需要完整手算到答案的题 (题目原文 + 中文翻译 + 逐步解析 + 为什么用这个技巧), 就是这种题的答卷模板; 变体只扫题号与关键第一步, 不重复做同类.
2. **技巧要点只读 3 秒**. 每个 A 开头的「技巧要点」用 2–4 句给出「什么时候用 + 怎么做」; 认不出题型时先读这一句, 再决定要不要展开「核心步骤」.
3. **证明题只走 `P{k}`**. 本章讲义给了完整证明的有 `Prop 3.1.2` / `Prop 3.2.4` / `Thm 3.2.6` / `Prop 3.2.8` / `Prop 3.5.2` / §3.5.3 Jacobian / `Prop 3.3.4`; 讲义只给结论或只给数值的有 §3.4 最佳奖品、条件方差、随机和方差 (后两条由 Tut08 补足) —— 后一类按 `P{k}` 的「关键步骤」自己补全, 不要只背结论.
4. **组合题先拆成 2–3 个 archetype**. 本章真题没有一道只用一个工具, 见 §0.4.

### 0.2 题干信号 → archetype 速查

| 题干出现 | 先想 | 去 |
|---|---|---|
| 联合 PMF 表 / 离散 $(X,Y)$, 问 "given $X=x$" | 除以边缘 PMF, 列表 | A1 |
| 联合 PDF, 问 $f_X$, $f_Y$, $f_{X\mid Y}$, $f_{Y\mid X}$ | 支撑 → 边缘 → 相除 (三步) | A2 |
| "find $E[Y\mid X=x]$" / "compute $E[X\mid Y]$" | 先定条件律, 或读结构 (对称 / 线性 / 独立) | A3 |
| 求 $EY$ / $P(A)$, 但有一个自然的中间变量 (参数 / 阶段 / 个数 / 和) | 分层: 先条件, 再对层指标平均 | A4 |
| "$X\mid p\sim\mathrm{Bin}(n,p)$", $p\sim\mathrm{Unif}$; $X\sim B(1,e^{-Y})$, $Y\sim\mathrm{Exp}$ | 层级模型: 条件律 + 参数分布 | A5 |
| 求 $\mathrm{Var}$, 且有层次或迭代结构 | 全方差两项; 或 $E[X_n^2]=E[\mathrm{Var}(X_n\mid X_{n-1})]$ | A6 |
| $S=\sum_{i=1}^{N}X_i$, $N$ 随机 | 条件于 $N$: $N\mu$, $N\sigma^2$, 再用全期望 / 全方差 | A7 |
| "best predictor", "minimize $E[(Y-h(X))^2]$", "without integration, using properties" | $E[Y\mid X]$ 是投影: 提出 + 正交 | A8 |
| "bivariate normal", 给 $\rho$ | 标准化后配方, 读条件均值 / 方差 | A9 |
| "回到起点", "until ...", 求 $E[N]$ / $E[T]$ | 自指方程 (first-step) | A10 |
| "density of $g(X)$", $g$ 非一一 (平方 / 绝对值 / $\min,\max$) | 写 $F_Y$, 解不等式分片 | A11 |
| $g$ 单调, 或 $(U,V)=(g,h)(X,Y)$ 求联合密度 | 反解 + Jacobian (正向取倒数) | A12 |
| 逐个到达, 只能选一个, 拒绝不可召回, 最大化选最佳 | 条件于最佳位置 $I$ | A13 |
| $\mathbb{P}(Y\in A\mid X=s)$, 而 $X$ 连续 ($\mathbb{P}(X=s)=0$) | 条件密度比 / $h\downarrow0$ 极限 | A14 |

### 0.3 与 知识点文档、其他 Part 的分工

| 内容 | 本文 | 主文档 |
|---|---|---|
| 条件 PMF / PDF / CDF、条件期望、全期望 / 全概率 / 全方差、随机和、均方预测、二元正态条件律、一维 / 二维变换、最佳奖品、零概率条件 | A1–A14, P1–P7 | 本文 + K Ch3 |
| 联合分布 → 边缘、卷积、MGF、LOTUS、独立 / 协方差、min / max 的边缘 | 只引用 (A2 的边缘步骤, A11 的 min/max) | **Part02** |
| 事件条件概率、独立性、Bayes | 只引用 (A4 的离散版, A14 的动机) | **Part01** |
| 首步分析 / 吸收概率 / 期望吸收时间 / Markov 性 | A10 只给"条件期望版"的引子 | **Part04** |
| Poisson 过程、泊松稀疏、条件到达时刻、复合分布递推 | 只在 A1 / A5 / A7 里一句 cross-ref, 一律 `[范围外]` | **Ch5 `[范围外]`** |

### 0.4 真题都是组合题: 先拆再写

| 真题 | 拆成 | 一句话 |
|---|---|---|
| PP01 Q1(f) | A14 + A2 | 零概率事件 → 条件密度 → 积分 |
| PP01 Q1(h) | A11 + A12 | $\min/\max$ 二对一, 两支各加一次 |
| PP02 Q1(a)–(d) | A2 → A3 | 一个联合密度出四个答案 |
| PP02 Q3(a)–(d) | A5 + A1 | 固定 $p$ 用 $\mathrm{Bin}(n,p)$; 给定 $p$ 时 $X\perp\!\!\!\perp Y$; 随机 $p$ 再积一次 |
| PP03 Q1(a)–(b) | A2 → A3 | 对称性直接给 $E[X\mid Y]=0$ |
| PP03 Q2(a)–(c) | A3 + A4 | 多项分布降维: 条件于 $Y_2=0$ 变成 $k-1$ 类 |
| PP03 Q3 | A5 | 条件于 $U$, 积分得 $1/(n+1)$ |
| PP04 Q2(c) | A12 | $V=XY$, $W=X/Y$ 的 Jacobian |
| PP04 Q3(a)–(b) | A2 → A8 | 先求 $E[Y\mid X]$, 再用性质算 $E[Y(X^2+2)]$ |
| PP04 Q4(a)–(b) | A5 + A14 | 求 PMF 是积分; 条件 CDF 要分清正概率 / 零概率 |
| Test01(sol) Q4 | A4 → A6 | 同一模型先一阶矩再二阶矩 |
| Test01(sol) Q5 | A6 + A10 | 条件矩读出 → 线性递推 |
| Test02(sol) Q2(a)(b) | A7 | 随机和的两条公式连着用 |

---

## 1. 技巧与题型 (每个技巧一道完整例题)

### A1. 离散条件律: 除以边缘 (conditional PMF, discrete)

- **技巧要点**: 离散情形的"条件化"只有一个动作 —— **除以边缘**: $p_{Y\mid X}(y\mid x)=p_{X,Y}(x,y)/p_X(x)$, 分母永远是 $p_X$ 而不是联合. 拿到题先写支撑、再算 $p_X$、最后相除并重写支撑; 若条件是"已知和 / 已知总数", 就把和当条件变量, 分子写成联合质量. 结果一般落进二项 / 几何 / Poisson / 超几何族, 认出族就直接抄该族的均值方差.
- **识别信号**: 联合 PMF 以表格 / 公式给出, $X,Y$ 离散; 题目说 "given that $X=x$", "conditional distribution of $Y$ given $X=x$", "已知总数为 $n$"; 或者给出"独立 + 和"的结构.
- **第一步**: 把**联合** PMF 写全 (含支撑), 再算**边缘** $p_X(x)=\sum_y p_{X,Y}(x,y)$; 分母永远是边缘, 不是联合.
- **核心步骤**:
  1. 写支撑 $\{(x,y):p_{X,Y}>0\}$.
  2. 对每个要用的 $x$ 算 $p_X(x)$, 顺手检查 $\sum_x p_X(x)=1$.
  3. 相除: $p_{Y\mid X}(y\mid x)=p_{X,Y}(x,y)/p_X(x)$, 并**重新写支撑** ($x$ 固定后 $y$ 的取值范围).
  4. 认出结果属于哪个分布族 (二项 / 几何 / Poisson / 超几何), 直接抄该族的均值方差.
  5. 验算: $\sum_y p_{Y\mid X}(y\mid x)=1$ (对固定 $x$).
- **完整例题** (`Ex 3.1.3`):
  - **题目** (原文): Let $X\sim\mathrm{Poisson}(\lambda_1)$, $Y\sim\mathrm{Poisson}(\lambda_2)$, $X\perp\!\!\!\perp Y$. For $0\le k\le n$, find $P(X=k\mid X+Y=n)$.
  - **中文翻译**: 设 $X\sim\mathrm{Poisson}(\lambda_1)$, $Y\sim\mathrm{Poisson}(\lambda_2)$, 且 $X$ 与 $Y$ 相互独立. 对 $0\le k\le n$, 求已知 $X+Y=n$ 时 $X=k$ 的条件概率.
  - **解析**:
    1. **先算分母** (条件事件的概率): 由 Poisson 可加性 (Ch2 `Ex 2.7.6`, cross-ref Part02), 独立 Poisson 之和满足 $X+Y\sim\mathrm{Poisson}(\lambda_1+\lambda_2)$, 故
       $$P(X+Y=n)=e^{-(\lambda_1+\lambda_2)}\frac{(\lambda_1+\lambda_2)^{n}}{n!}>0 .$$
       分母是**和的边缘质量**, 与 $k$ 无关.
    2. **分子是联合质量**: 把事件展开成联合事件
       $$\{X=k\}\cap\{X+Y=n\}=\{X=k,\ Y=n-k\},$$
       再由独立性把联合质量拆成两个边缘质量之积:
       $$P(X=k,\ Y=n-k)=P(X=k)\,P(Y=n-k)=e^{-\lambda_1}\frac{\lambda_1^{k}}{k!}\cdot e^{-\lambda_2}\frac{\lambda_2^{\,n-k}}{(n-k)!}.$$
    3. **相除并整理**: $e^{-\lambda_1-\lambda_2}$ 上下相消, 用 $\binom nk=\dfrac{n!}{k!\,(n-k)!}$ 把 $\dfrac{1}{k!(n-k)!}$ 配成二项系数, 再把 $(\lambda_1+\lambda_2)^n$ 分成两块:
       $$p_{X\mid X+Y}(k\mid n)=\frac{e^{-(\lambda_1+\lambda_2)}\lambda_1^{k}\lambda_2^{\,n-k}/\bigl(k!\,(n-k)!\bigr)}{e^{-(\lambda_1+\lambda_2)}(\lambda_1+\lambda_2)^{n}/n!}=\binom nk\Bigl(\frac{\lambda_1}{\lambda_1+\lambda_2}\Bigr)^{k}\Bigl(\frac{\lambda_2}{\lambda_1+\lambda_2}\Bigr)^{n-k}.$$
    4. **重写支撑**: 固定 $n$ 之后, 只有 $0\le k\le n$ 时 $Y=n-k$ 才是 Poisson 的合法取值; $k<0$ 或 $k>n$ 时分子为 $0$. 故条件 PMF 只在这 $n+1$ 个点上非零.
    5. **认族, 直接抄矩**: 上式正是 $\mathrm{Bin}(n,p)$ 的 PMF, $p=\dfrac{\lambda_1}{\lambda_1+\lambda_2}$. 于是不必再求和就得到
       $$E[X\mid X+Y=n]=np,\qquad \mathrm{Var}(X\mid X+Y=n)=np(1-p),$$
       这两条在 A3 与 `Ex 3.2.3` 里直接使用.
    6. **验算 (三条)**: (i) 归一: $\sum_{k=0}^{n}\binom nk p^{k}(1-p)^{n-k}=(p+1-p)^{n}=1$; (ii) 退化: $n=0$ 时只剩 $k=0$, 条件概率 $1$; (iii) 取期望回原值: $E\bigl[p(X+Y)\bigr]=p(\lambda_1+\lambda_2)=\lambda_1=EX$ ✓ (这就是 K12 自检里"条件期望再取期望回 $EY$"的那一条, 已并入 A4).
    - 答案: $\boxed{X\mid(X+Y=n)\sim\mathrm{Bin}\Bigl(n,\ \dfrac{\lambda_1}{\lambda_1+\lambda_2}\Bigr),\qquad 0\le k\le n}$
  - **为什么用这个技巧**: 条件于"和"只泄漏一个总量, 于是分子里只剩 $k$ 一个自由指标, 二项系数自然出现; 若不做这一步而去硬拆二维求和, 计算量翻倍而结果相同.
- **变体**:
  - `Ex 3.2.3` / 题集03 练习 2: 同一模型求 $E[X\mid X+Y=n]$ 与 $E[X\mid X+Y]$ (→ A3).
  - `PP02 Q3(c)`: $X=\sum_{k=1}^{n}X_{2k-1}$, $Y=\sum_{k=1}^{n}X_{2k}$ 取自**互不相交**的下标集, 故 $X\perp\!\!\!\perp Y$ (都 $\sim\mathrm{Bin}(n,p)$), 于是 $P(X=k_1\mid Y=k_2)=P(X=k_1)=\binom{n}{k_1}p^{k_1}(1-p)^{n-k_1}$ —— 本题考的就是"认出独立 ⇒ 条件化什么都不做", 不要去算分子分母 (→ A5).
  - `PP03 Q2(b)`: 多项分布 $E[Y_1\mid Y_2=0]$ —— "条件于某类不出现"把 $k$ 类压成 $k-1$ 类 (→ A3/A4).
  - `Test02.heic Q2(a)`: Markov 性把"条件于具体历史"放宽到"条件于子集" —— 结构上也是"条件律不依赖被积掉的部分" (→ cross-ref Part04).
  - 题集03 练习 1: 同一题的纯计算版.
- **易错**:
  - 分母写成 $P(Y=n-k)$ 或写成联合; 分子漏乘 $\lambda_2^{n-k}/(n-k)!$.
  - 忘了**条件化会改变参数**: 条件于和之后不再是 Poisson, 而是二项; 不要在条件分布上继续用 Poisson 的均值 $\lambda_1$.
  - 支撑写错: $P(X=k\mid X+Y=n)$ 只在 $0\le k\le n$ 非零, 别写成 $k\ge0$.
  - 条件 PMF 与联合 PMF 混写 ($p_{Y\mid X}$ 少除一个 $p_X$).
  - 约分之后没有回到 $\sum_k p_{Y\mid X}(k\mid x)=1$ 检查归一, 也没写清"固定 $x$ 后 $y$ 的新支撑".
- **关联**: `§1 D1`, `§2 T1`; 边缘与可加性 cross-ref `Part02`.

### A2. 连续条件密度: 支撑 → 边缘 → 相除 (density ratio, three steps)

- **技巧要点**: 给联合 PDF (常带指示函数 / 分段) 求 $f_X$, $f_Y$, $f_{Y\mid X}$ 或 $E[Y\mid X]$ 时, 固定走三步: **支撑 → 边缘 → 相除**. 条件密度就是联合密度在截面 $X=x$ 上的一条曲线除以常数 $f_X(x)$, 相当于把截面重标定成面积为 1 的密度. 全题唯一容易错的是**固定 $x$ 后 $y$ 的积分限** (由支撑截面决定, 不是"看起来像 0 到 $\infty$") 与**条件密度的支撑重写**; 支撑翻译一律用不等式, 不凭图形猜 (这条与 A12 共用).
- **识别信号**: 给联合 PDF $f_{X,Y}$ (常带指示函数或分段), 问 "find the p.d.f. of $X$ / of $Y$", "find the conditional p.d.f. $f_{Y\mid X}$", 或紧接着问 $E[Y\mid X]$; support 是三角形 / 带状 / 第一象限.
- **第一步**: **先写支撑的不等式**, 并对固定的 $x$ 求 $y$ 的积分限 —— 这是全题唯一容易错的地方 (`0<x<y<∞` 时 $\int_x^\infty$, 不是 $\int_0^\infty$).
- **核心步骤**:
  1. 支撑: 从指示函数 / 分段条件读成不等式组, 画一眼草图.
  2. 边缘: $f_X(x)=\int f_{X,Y}(x,y)\,dy$, 积分限由支撑在固定 $x$ 处的截面决定; 检查 $\int f_X=1$.
  3. 相除: $f_{Y\mid X}(y\mid x)=f_{X,Y}(x,y)/f_X(x)$, 对 $f_X(x)>0$ 的点; **重新写支撑**.
  4. 若还要 $f_{X\mid Y}$, 重做一次 (分母换成 $f_Y$), 不要张冠李戴.
  5. 验算: $\int f_{Y\mid X}(y\mid x)\,dy=1$; 或 $\int f_{Y\mid X}(y\mid x)f_X(x)\,dx$ 应回到 $f_Y(y)$.
- **完整例题** (`PP02 Q1(a)–(c)`, 2021-12-09, 15%; 本题无官方解, 以下为独立解答):
  - **题目** (原文): Let $(X,Y)$ have joint probability density function
    $$f_{X,Y}(x,y)=x(y-x)e^{-y},\qquad 0\le x\le y<\infty .$$
    (a) Find the probability density function of $X$. (b) Find the probability density function of $Y$. (c) Find the conditional probability density functions $f_{X\mid Y}(x\mid y)$ and $f_{Y\mid X}(y\mid x)$.
    > 题面校正: 卷面 OCR 文本层把本题读成 `f(@,y) =xy—azje" / "OS BS Y< ow`, 数学记号系统性损坏. 上式按区域 $0\le x\le y<\infty$ 与归一化 $\int_0^\infty y^3e^{-y}/6\,dy=1$ 反推, 并经 170 dpi 渲染目视复核 (见知识点 §附录 D 第 4 条).
  - **中文翻译**: 设 $(X,Y)$ 的联合概率密度函数为 $f_{X,Y}(x,y)=x(y-x)e^{-y}$, $0\le x\le y<\infty$. (a) 求 $X$ 的概率密度函数; (b) 求 $Y$ 的概率密度函数; (c) 求条件概率密度函数 $f_{X\mid Y}(x\mid y)$ 与 $f_{Y\mid X}(y\mid x)$.
  - **解析**:
    1. **支撑**: $0\le x\le y<\infty$ 是角形区域 (对角线 $y=x$ 的上方). 先做归一检查, 确认题面抄对:
       $$\int_0^\infty\!\!\int_0^y x(y-x)e^{-y}\,dx\,dy=\int_0^\infty e^{-y}\Bigl[y\cdot\frac{y^{2}}{2}-\frac{y^{3}}{3}\Bigr]dy=\int_0^\infty\frac{y^{3}}{6}e^{-y}dy=\frac{3!}{6}=1\ ✓ .$$
    2. **边缘 $f_X$** (固定 $x$, 截面是 $y\in[x,\infty)$, 不是 $[0,\infty)$):
       $$f_X(x)=\int_x^\infty x(y-x)e^{-y}dy\overset{u=y-x}{=}x\int_0^\infty u\,e^{-(u+x)}du=xe^{-x}\int_0^\infty u\,e^{-u}du=xe^{-x},\quad x\ge0,$$
       即 $X\sim\mathrm{Gamma}(2,1)$.
    3. **边缘 $f_Y$** (固定 $y$, 截面是 $x\in[0,y]$):
       $$f_Y(y)=\int_0^y x(y-x)e^{-y}dx=e^{-y}\Bigl[y\cdot\frac{y^{2}}{2}-\frac{y^{3}}{3}\Bigr]=\frac{y^{3}}{6}e^{-y},\quad y\ge0,$$
       即 $Y\sim\mathrm{Gamma}(4,1)$.
    4. **两个条件密度** (分子都是同一个 $f_{X,Y}$; 分母分别是 $f_Y$ 与 $f_X$), 同时**重写支撑**:
       $$f_{X\mid Y}(x\mid y)=\frac{x(y-x)e^{-y}}{y^{3}e^{-y}/6}=\frac{6x(y-x)}{y^{3}},\quad 0\le x\le y;\qquad
       f_{Y\mid X}(y\mid x)=\frac{x(y-x)e^{-y}}{xe^{-x}}=(y-x)e^{-(y-x)},\quad y\ge x .$$
    5. **验算 (归一)**: $\int_0^y\dfrac{6x(y-x)}{y^{3}}dx=\dfrac{6}{y^{3}}\Bigl(\dfrac{y^{3}}{2}-\dfrac{y^{3}}{3}\Bigr)=1$ ✓; 第二个令 $u=y-x$ 得 $\int_0^\infty ue^{-u}du=1$ ✓ (它是 $\mathrm{Gamma}(2,1)$ 的平移).
    6. **顺带读出结构** (下一题 A3 直接用): $f_{Y\mid X}$ 只通过 $y-x$ 依赖 $x$, 故 $Y-X\mid X=x\sim\mathrm{Gamma}(2,1)$ 且 $Y-X\perp\!\!\!\perp X$, 于是 $E[Y\mid X]=X+2$; 而 $6x(y-x)/y^{3}$ 关于 $x\leftrightarrow y-x$ 对称, 故 $E[X\mid Y]=Y/2$. 交叉验算: $E[Y]=E[X+2]=2+2=4$, 与 $\mathrm{Gamma}(4,1)$ 的均值 $4$ 一致 ✓ (与 [PP02 文档](<PP02 2021-12-09 Final 中文解析.md>) 一致).
    - 答案: $\boxed{f_X(x)=xe^{-x}\ (x\ge0);\qquad f_Y(y)=\dfrac{y^{3}}{6}e^{-y}\ (y\ge0)}$; $\boxed{f_{X\mid Y}(x\mid y)=\dfrac{6x(y-x)}{y^{3}}\ (0\le x\le y);\qquad f_{Y\mid X}(y\mid x)=(y-x)e^{-(y-x)}\ (y\ge x)}$
  - **为什么用这个技巧**: 三个小问共用同一次"支撑翻译" —— 固定 $x$ 后 $y\in[x,\infty)$, 固定 $y$ 后 $x\in[0,y]$; 把这两条不等式写对, 两个边缘与两个条件密度就都只是机械的积分与相除, 不需要任何额外技巧.
- **变体**:
  - `HW03 Q3(i)(ii)` $f=1/x$ on $0\le y\le x\le1$: $f_X=1$, $f_{Y\mid X}=1/x$ (条件均匀) —— 最短的一道三步题.
  - `讲义 T2` (自拟): 三角形 $\{0<x<y<1\}$ 上均匀, $f_{Y\mid X}=\frac{1}{1-x}$.
  - `Test01(sol) Q4`: 反向给条件分布 ($X\mid Y=y\sim\mathrm{Unif}(0,y)$) 与 $Y\sim\mathrm{Unif}(0,1)$, 要自己写出 $f_{X\mid Y}$ 再积分 (→ A4 / A6).
  - `PP03 Q1(a)`: $f=\frac18(y^2-x^2)e^{-y}$ on $-y<x<y$; $f_{X\mid Y}(x\mid y)=\frac{3(y^2-x^2)}{4y^3}$.
  - `PP01 Q1(f)`: 同一公式用在零概率事件上 (→ A14).
  - `PP04 Q3(a)`: $f=\frac25(x^3y+2x)$ on $(0,1)\times(0,2)$; $f_{Y\mid X}(y\mid x)=\frac{x^2y+2}{2(x^2+2)}$ (先算 $f_X=\frac45(x^3+2x)$; 完整用法见 A8).
  - 题集03 练习 9.
- **易错**:
  - 边缘积分限不随 $x$ 变 (最致命): $0\le x\le y<\infty$ 时 $f_X(x)=\int_x^\infty$; 若误写 $\int_0^\infty$ 会得到 $x(1-x)$, 在 $x>1$ 处为负, 立刻暴露.
  - 忘记写条件密度的支撑 (固定 $x$ 后 $y\in[x,\infty)$ / 固定 $y$ 后 $x\in[0,y]$).
  - 条件密度可以 $>1$ (如 $\mathrm{Unif}[x,x+0.5]$ 的密度 2), 不要因为"密度大于 1"而改答案.
  - 把 $f_{X\mid Y}$ 与 $f_{Y\mid X}$ 的分母弄反: 分子都是 $f_{X,Y}(x,y)$, 分母分别是 $f_Y(y)$ 与 $f_X(x)$.
  - 支撑靠"看图猜": 多变量时要把不等式**逐条**翻译再取交集, 不能照形状印象写 (例: 菱形写成矩形, 见 A12).
- **关联**: `§1 D5`, `§2 T11`; 边缘化本身 cross-ref `Part02` (Def 2.5.5).

### A3. 条件期望: 数还是随机变量 (conditional expectation)

- **技巧要点**: 离散、取值不多, 或条件律已认出是熟分布时, 用**列表法**: 对每个 $x$ 算一个数 $m(x)=E[Y\mid X=x]$, 再用指示函数拼回随机变量 $E[Y\mid X]=\sum_x m(x)\mathbf{1}_{\{X=x\}}$. 只写 $m(x)$ 而不写随机变量会扣分; 拼完用全期望 $E[m(X)]=EY$ 自查. 若条件律属于熟分布族, 直接抄该族均值, 列表只剩"认族"一步.
- **识别信号**: "find $E[Y\mid X=x]$" / "compute $E[Y\mid X]$" / "what is the expected ... given that ..."; 或条件期望本身只是中间步 (下一步要全期望).
- **第一步**: 判断走哪条路 —— (i) **列表法** (离散, 取值不多); (ii) **条件密度积分** (连续, 接 A2); (iii) **结构读出** (对称性给 0、线性给 $a+bx$、独立给 $EY$). 三条路里, (iii) 最快但要能说清理由.
- **核心步骤**:
  1. 明确要的是 $E[Y\mid X=x]$ (数) 还是 $E[Y\mid X]=m(X)$ (随机变量); 题目两个都问时**先算数再"把 $x$ 换成 $X$"**.
  2. 列表法: 对每个 $x$ 算 $m(x)$; 再用指示函数拼 $E[Y\mid X]=\sum_x m(x)\mathbf{1}_{\{X=x\}}$.
  3. 积分法: $m(x)=\int y\,f_{Y\mid X}(y\mid x)dy$ (支撑内), 再化简成 $x$ 的显式函数.
  4. 结构法: 对称 ⇒ $m(x)=$ 对称中心; 若已知 $Y\mid X=x$ 属于某族, 直接抄该族均值.
  5. 验算: $E[m(X)]=EY$ (K12 自检, 见 A4).
- **完整例题** (`Ex 3.2.5`):
  - **题目** (原文): Roll a fair die. Let $Y$ be the number shown and let $X=\mathbf{1}_{\{Y\text{ is even}\}}$. (i) Without any extra information, what is the best constant prediction of $Y$? (ii) If we are told whether the outcome is even or odd, what are $E[Y\mid X=1]$ and $E[Y\mid X=0]$? (iii) What is $E[Y\mid X]$?
    > 说明: 讲义 `Ex 3.2.5` 以"设定 + 解答"形式写出, 这里把设定抄成题面, 问题 (i)(ii)(iii) 对应原文的三个结论.
  - **中文翻译**: 掷一枚公平的骰子. 令 $Y$ 为掷出的点数, 令 $X=\mathbf{1}_{\{Y\text{ 为偶数}\}}$. (i) 没有任何额外信息时, 对 $Y$ 的最优常数预测是多少? (ii) 若被告知点数的奇偶性, $E[Y\mid X=1]$ 与 $E[Y\mid X=0]$ 分别是多少? (iii) $E[Y\mid X]$ 是什么?
  - **解析**:
    1. **模型与分层**: 骰子公平, $P(Y=j)=\frac16$, $j=1,\dots,6$. $X$ 只报告奇偶, 把 6 个结果分成两层:
       $$\{X=1\}=\{2,4,6\},\qquad \{X=0\}=\{1,3,5\},$$
       每层 3 个结果, 层内等可能 (因为 $X$ 是 $Y$ 的函数, 给定 $X=1$ 后 $Y$ 在 $\{2,4,6\}$ 上均匀). 这一"分层"就是条件化.
    2. **(i) 无信息的最优常数**: 由 `Prop 3.2.4` 的一维版 (T3),
       $$E[(Y-c)^{2}]=\mathrm{Var}(Y)+(EY-c)^{2},$$
       故最小化 $c$ 的是 $c=EY$, 而
       $$EY=\frac{1+2+3+4+5+6}{6}=\frac{21}{6}=\frac72 .$$
    3. **(ii) 列表**: 在 $\{X=1\}$ 这层里只有 $2,4,6$ 三个值, 等可能, 故
       $$E[Y\mid X=1]=\frac{2+4+6}{3}=4;\qquad E[Y\mid X=0]=\frac{1+3+5}{3}=3 .$$
       分母是**层内结果数 3**, 不是 $6$ —— 每个值带层内权重 $\frac13$.
    4. **(iii) 拼成随机变量** (指示函数): 用 $\mathbf{1}_{\{X=1\}}=X$ 与 $\mathbf{1}_{\{X=0\}}=1-X$,
       $$E[Y\mid X]=4\,\mathbf{1}_{\{X=1\}}+3\,\mathbf{1}_{\{X=0\}}=4X+3(1-X)=3+X .$$
       这就是 `Def 3.2.2` 的 $m(X)$: $4=m(1)$, $3=m(0)$, 拼起来才是随机变量.
    5. **验算 (两条)**: (i) 全期望: $E[3+X]=3+\frac12=\frac72=EY$ ✓; (ii) 代回: $X=1$ 时 $3+X=4$, $X=0$ 时 $3+X=3$ ✓.
    6. **边界**: 本题 $E[Y\mid X]$ 恰是 $X$ 的**线性**函数, 这是"指示变量只有两个取值, 任何函数都线性"的巧合; 一般 $E[Y\mid X]$ 不必线性 (见 A8).
    - 答案: (i) $\boxed{\dfrac72}$; (ii) $\boxed{4}$ 与 $\boxed{3}$; (iii) $\boxed{E[Y\mid X]=3+X}$
  - **为什么用这个技巧**: 骰子只有 6 个结果, 条件期望在每层就是一个算术平均; 列表法把"随机变量"的风险降到零 —— 先算数、再用指示函数拼, 不会犯"在 $E[Y\mid X=x]$ 的式子里写 $X$"这类错.
- **变体**:
  - `Ex 3.2.3`: $E[X\mid X+Y=n]=np$, 再写成 $E[X\mid X+Y]=p(X+Y)$ —— "数 → 随机变量"的标准示范.
  - `PP02 Q1(d)`: $E[X\mid Y]=Y/2$, $E[Y\mid X]=X+2$ (条件密度已知, 直接积分 / 读族).
  - `PP03 Q1(b)`: $E[X\mid Y]=0$ —— 条件密度 $\frac{3(y^2-x^2)}{4y^3}$ 关于 $x$ 是偶函数, 对称直接给 0, **不用积分**.
  - `PP03 Q2(a)(b)`: $E[Y_1]=np_1$, $E[Y_1\mid Y_2=0]=np_1/(1-p_2)$ (条件化后 $n$ 次试验在 $k-1$ 类上重新归一).
  - `PP04 Q3(a)`: $E[Y\mid X]=\dfrac{4X^2/3+2}{X^2+2}$ (由 A2 的条件密度积分).
  - `Test01(sol) Q5(a)`: 由题面直接读出 $E[X_n\mid X_{n-1}]=0$, $\mathrm{Var}(X_n\mid X_{n-1})=\beta X_{n-1}^2$.
  - `Test01(sol) Q6(a)`: 混合泊松 $X\mid\{\text{rain}\}\sim\mathrm{Poisson}(9)$, 否则 $\mathrm{Poisson}(3)$: $E[X\mid Y]=9\mathbf{1}_{\{\text{rain}\}}+3\mathbf{1}_{\{\text{sun}\}}$, 列表只有两行 (→ A4 / A5).
  - 题集03 练习 7.
- **易错**:
  - 把 $E[Y\mid X]$ 写成常数 (只有独立时才退化为 $EY$, `§2 T2`).
  - 写出 $m(x)$ 却不写"故 $E[Y\mid X]=m(X)$"这一句 —— 题目问的是随机变量时会被扣分.
  - $E[Y\mid X=x]$ 与 $E[Y\mid X]$ 混用; 在 $E[Y\mid X=x]$ 的式子里出现 $X$ 是错的.
  - 用 $E[Y\mid X\in B]$ 代替 $E[Y\mid X]$ 在 $B$ 上的平均 (`§1 D4` 易错).
  - 指示函数的和写漏某一项 —— 凡 $p_X(x)>0$ 的 $x$ 都要列进列表, 漏一个就等于改了随机变量.
- **关联**: `§1 D2, D3, D4`, `§2 T2, T3`.

### A4. 全期望与全概率: 分层求平均 (law of total expectation / total probability)

- **技巧要点**: 只要求 $EY$ 或 $P(A)$, 而题面有一个"先发生 / 先给定"的中间量 (随机参数、阶段、个数、和、通道编号), 就先分层再对层指标加权: 全期望 $EY=E[E[Y\mid X]]$ 求一阶矩, 全概率 $P(A)=E[P(A\mid X)]$ 求概率 / 分布, 全方差 (A6) 求二阶中心矩. 条件变量选得好, 剩下的就是一维和 / 积分; 选得不好就要退回二维. 算完必须验算: 条件期望两边取期望应回到 $EY$; 条件密度对 $y$ 积分为 1、乘 $f_X(x)$ 再对 $x$ 积分为 1; 联合密度二重积分为 1 (这三条自检已从 K12 并入本条与 A8).
- **识别信号**: 求 $EY$ 或 $P(A)$ 时, 题面里有一个"先发生 / 先给定"的量 (天气、参数、阶段、个数、和、通道编号); 关键词 "condition on", "given $Y=y$", "with probability $0.6$".
- **第一步**: **选条件变量** —— 问自己"给定什么之后, 剩下的问题变成一维 / 变成已知分布?" 选得对, 一面积分就完; 选错就要做二维积分 (四类常见选择见 A5 技巧要点).
- **核心步骤**:
  1. 写出 $E[Y\mid X=x]$ (或 $P(A\mid X=x)$) 作为 $x$ 的函数; 这一步通常就是 A1–A3.
  2. 全期望: $EY=\sum_x E[Y\mid X=x]p_X(x)$ 或 $\int E[Y\mid X=x]f_X(x)dx$; 全概率: $P(A)=E[P(A\mid X)]$.
  3. 算一维和 / 积分 (别退回二维).
  4. 验算: 用另一条路算同一个量 (例如先算 $E[X^2]$ 再算 $\mathrm{Var}$).
- **完整例题** (`Test01(sol) Q4(a)`):
  - **题目** (原文): Suppose $Y$ is uniformly distributed on $(0,1)$, and that the conditional distribution of $X$ given that $Y=y$ is uniform on $(0,y)$. Find (a) $E[X]$.
  - **中文翻译**: 设 $Y$ 在 $(0,1)$ 上均匀分布, 且给定 $Y=y$ 时 $X$ 的条件分布是 $(0,y)$ 上的均匀分布. 求 (a) $E[X]$. (同一题的 (b) 求 $\mathrm{Var}(X)$, 见 A6 的完整例题.)
  - **解析**:
    1. **层级写清**: 上层 $Y\sim\mathrm{Unif}(0,1)$, 即 $f_Y(y)=1$, $0<y<1$; 下层 $X\mid Y=y\sim\mathrm{Unif}(0,y)$, 即
       $$f_{X\mid Y}(x\mid y)=\frac1y,\qquad 0<x<y .$$
       注意支撑随 $y$ 动 (上端是 $y$, 不是 $1$).
    2. **先算数**: 对固定 $y\in(0,1)$,
       $$E[X\mid Y=y]=\int_0^y x\cdot\frac1y\,dx=\frac1y\cdot\frac{y^{2}}{2}=\frac y2 .$$
    3. **升级为随机变量**: 把 $y$ 换成 $Y$, 得 $E[X\mid Y]=\dfrac{Y}{2}$ (`Def 3.2.2`).
    4. **全期望** (连续版, 别漏 $f_Y(y)dy$):
       $$E[X]=E\bigl[E[X\mid Y]\bigr]=\int_0^1\frac y2\cdot 1\,dy=\frac14 .$$
    5. **验算一 (K12 的"取期望回原值")**: 用联合密度独立复核. 由 $f_{X,Y}(x,y)=f_{X\mid Y}(x\mid y)f_Y(y)=\dfrac1y$ ($0<x<y<1$),
       $$E[X]=\int_0^1\!\!\int_0^y x\cdot\frac1y\,dx\,dy=\int_0^1\frac y2\,dy=\frac14\ ✓;\qquad \int_0^1\!\!\int_0^y\frac1y\,dx\,dy=\int_0^1 1\,dy=1\ ✓ .$$
    6. **验算二 / 全概率版**: 概率同样能分层 (`§2 T11`):
       $$P\Bigl(X>\frac14\Bigr)=E\Bigl[P\Bigl(X>\frac14\mid Y\Bigr)\Bigr]=\int_{1/4}^{1}\frac{y-\frac14}{y}\,dy=\Bigl[y-\frac14\ln y\Bigr]_{1/4}^{1}=\frac34-\frac{\ln 4}{4},$$
       其中 $y\le\frac14$ 时条件概率为 $0$ (该层的支撑整段落在阈值以下), 这一步顺便说明"全概率 = 全期望作用在指示函数上".
    - 答案: $\boxed{E[X]=\dfrac14}$
  - **为什么用这个技巧**: 题面给的是"两层分布"而不是联合密度, 于是"先条件、再对 $y$ 平均"是唯一自然的顺序; 一次一维积分就代替了二维积分, 而同一模型在 (b) 里换成全方差之后仍然只做一维积分 (A6).
- **变体**:
  - `Test01(sol) Q6(a)(b)`: 泊松混合 $X\mid\{\text{rain}\}\sim\mathrm{Poisson}(9)$, 否则 $\mathrm{Poisson}(3)$; $EX=6.6$, $P(X=0)=0.6e^{-9}+0.4e^{-3}$.
  - `PP02 Q3(b)(d)`: 随机 $p$ 下的 $P(X=k)$ —— $\int_0^1$ 把参数积掉 (→ A5).
  - `PP03 Q3`: 条件于 $U=u$ 后 $X\mid U=u\sim\mathrm{Bin}(n,u)$, $P(X=i)=\int_0^1\binom ni u^i(1-u)^{n-i}du=\frac{1}{n+1}$.
  - `PP04 Q4(a)`: $P(X=1)=E[e^{-Y}]=\frac{\lambda}{\lambda+1}$.
  - `HW03 Q3(iv)`: $P(X^2+Y^2\le1)=\int_0^1 P(X^2+Y^2\le1\mid X=x)f_X(x)dx=\ln(\sqrt2+1)$.
  - `Ex 3.2.7` (矿工): 全期望给出**含未知量自身**的方程 (→ A10).
  - `Test01(sol) Q5(b)`: $E[X_n]=E[E[X_n\mid X_{n-1}]]=0$.
  - 题集03 练习 2 / 4.
- **易错**:
  - 连续情形漏乘 $f_X(x)dx$, 写成"对 $x$ 求和".
  - 内外层对象搞混: 写 $E[E[Y\mid X]\mid Y]$ 或 $E[Y\mid E[X]]$.
  - 层次不清: 不要在一次计算里既对 $X$ 条件化又对 $Y$ 条件化; 需要多重条件时先用 tower 合并 $E[Y]=E[E[Y\mid X,Z]]$, 或逐层进行 (`§2 T5` 易错).
  - 用条件期望的平均值代替条件期望本身 (例如在 $E[Y\mid X]$ 的表达式里代 $EX$).
  - 算完就走, 不验算 —— final 里一个因子 2 的错就丢 3–5 分; 三条自检 (条件期望取期望回 $EY$、条件密度积分为 1、联合密度二重积分为 1) 至少做一条.
- **关联**: `§2 T5, T11`; 离散全概率的 Ch1 版本 cross-ref `Part01`.

### A5. 随机参数 / 层级模型 (random parameter, hierarchical model)

- **技巧要点**: 题面把**参数本身**写成随机变量 ($X\mid p\sim\mathrm{Bin}(n,p)$ 而 $p\sim\mathrm{Unif}$; $X\sim B(1,e^{-Y})$ 而 $Y\sim\mathrm{Exp}$) 时, 条件变量就是那个参数: 先写条件律, 再用全概率把参数积掉 (离散参数求和). 常见条件变量共四类 —— 随机参数 (本条)、随机个数 $N$ (→ A7)、已知和 / 总数 (→ A1)、分阶段与可重启 (→ A10); 选错条件变量会把一维积分变成二维积分. 二元情形 $P(X=k_1\mid Y=k_2)$ 分子分母都要积; 认出 Beta 积分 $\int_0^1p^{a}(1-p)^{b}dp=\frac{a!\,b!}{(a+b+1)!}$ 直接套.
- **识别信号**: 题目写 "$X\mid p\sim\mathrm{Bin}(n,p)$ 而 $p$ 服从某分布"; "$X\sim B(1,e^{-Y})$ 其中 $Y\sim\mathrm{Exp}(\lambda)$"; "with probability $P$ (random)"; "p is a random variable uniformly distributed in $(0,1)$" —— 即**参数本身是随机变量**.
- **第一步**: 把层级写清楚: (i) 参数的分布 $f_P$ (或 $p_P$); (ii) 条件律 $X\mid P=p$; (iii) 目标量是 $P(X=k)$ 还是 $E[X]$ 还是 $P(X=k_1\mid Y=k_2)$.
- **核心步骤**:
  1. 写 $P(X=k\mid P=p)$ (用条件律, 通常是一个熟分布).
  2. 全概率把参数积掉: $P(X=k)=\int P(X=k\mid P=p)f_P(p)dp$ (离散参数则求和).
  3. 二元情形: $P(X=k_1\mid Y=k_2)=\dfrac{\int P(X=k_1,Y=k_2\mid p)f_P(p)dp}{\int P(Y=k_2\mid p)f_P(p)dp}$ —— 分子分母都带积分, **先约掉 $p$ 的因子再积**.
  4. 认出 Beta / 二项积分: $\int_0^1 p^{a}(1-p)^{b}dp=\frac{a!\,b!}{(a+b+1)!}$ (整数情形).
  5. 验算: $\sum_k P(X=k)=1$; 或 $E[X]=E[E[X\mid P]]$.
- **完整例题** (`PP02 Q3(b)`, 2021-12-09, 10%):
  - **题目** (原文): Given $p\in(0,1)$, let $X_1,\dots,X_{2n}$ be independent Bernoulli random variables with same parameter $p$. Denote
    $$X=\sum_{k=1}^{n}X_{2k-1}=X_1+X_3+\cdots+X_{2n-1},$$
    and
    $$Y=\sum_{k=1}^{n}X_{2k}=X_2+X_4+\cdots+X_{2n}.$$
    Let $k_1,k_2$ be two nonnegative integers smaller than $n$. (b) If instead $p$ is a random variable uniformly distributed in $(0,1)$, what is $P(X=k)$? Hint: condition on $p$.
    > 题面校正: 卷面 OCR 把下标读坏 (`X1,··· ,Xo,` 与 `Xy + Ag + ··· + Aon`), 上式按 (a)–(d) 共用记号与 $X,Y$ 的定义校正; 题干中 $X,Y$ 的定义为全题共用, 这里一并抄出.
  - **中文翻译**: 给定 $p\in(0,1)$, 设 $X_1,\dots,X_{2n}$ 是相互独立、参数同为 $p$ 的 Bernoulli 随机变量. 记 $X=\sum_{k=1}^{n}X_{2k-1}=X_1+X_3+\cdots+X_{2n-1}$, $Y=\sum_{k=1}^{n}X_{2k}=X_2+X_4+\cdots+X_{2n}$. 设 $k_1,k_2$ 是小于 $n$ 的非负整数. (b) 若 $p$ 改为 $(0,1)$ 上均匀分布的随机变量, $P(X=k)$ 是多少? 提示: 对 $p$ 条件化.
  - **解析**:
    1. **固定 $p$ 的条件律** (这一步就是 (a) 的答案): $X$ 是 $n$ 个独立 $\mathrm{Bernoulli}(p)$ (下标 $1,3,\dots,2n-1$) 之和, 故
       $$X\mid p\sim\mathrm{Bin}(n,p),\qquad P(X=k\mid p)=\binom nk p^{k}(1-p)^{n-k},\quad k=0,1,\dots,n .$$
    2. **参数随机化**: 题面说 $p\sim\mathrm{Unif}(0,1)$, 即 $f_P(p)=1$ ($0<p<1$). 由全概率 (连续参数版, `§2 T11`):
       $$P(X=k)=\int_0^1P(X=k\mid p)\,f_P(p)\,dp=\int_0^1\binom nk p^{k}(1-p)^{n-k}\,dp .$$
       关键: $p$ 必须在**分子里积掉**; 代 $Ep=\frac12$ 得到的是 $E[P(X=k\mid p)]$ 的错值.
    3. **Beta 积分**: 对整数 $k,\,n-k\ge0$,
       $$\int_0^1p^{k}(1-p)^{n-k}dp=B(k+1,\,n-k+1)=\frac{\Gamma(k+1)\Gamma(n-k+1)}{\Gamma(n+2)}=\frac{k!\,(n-k)!}{(n+1)!}.$$
       (也可用分部积分 $n-k$ 次或归纳证明; 记住指数 $p^{k}(1-p)^{n-k}$ 对应参数 $(k+1,\,n-k+1)$.)
    4. **相乘化简**: 二项系数与阶乘恰好相消,
       $$P(X=k)=\binom nk\cdot\frac{k!\,(n-k)!}{(n+1)!}=\frac{n!}{k!\,(n-k)!}\cdot\frac{k!\,(n-k)!}{(n+1)!}=\frac{n!}{(n+1)!}=\frac{1}{n+1}.$$
    5. **读结论**: 随机 $p\sim\mathrm{Unif}(0,1)$ 把二项分布**摊平**成 $\{0,1,\dots,n\}$ 上的均匀分布 —— 这是 Beta–binomial 分布 (参数 $(k+1,n-k+1)$) 在均匀先验下的特例.
    6. **验算 (三条)**: (i) 共 $n+1$ 个取值, 每个 $\frac{1}{n+1}$, 总和 $1$ ✓; (ii) 取期望: $E[X]=E[E[X\mid p]]=E[np]=\frac n2$, 而 $\{0,\dots,n\}$ 上均匀分布的均值正是 $\frac n2$ ✓ (K12 自检); (iii) $n=1$ 时 $P(X=0)=P(X=1)=\frac12$, 与 $X\sim\mathrm{Bernoulli}(\frac12)$ 一致 ✓.
    - 答案: $\boxed{P(X=k)=\dfrac{1}{n+1},\qquad k=0,1,\dots,n}$
  - **为什么用这个技巧**: 参数随机时"二项"这个结构只在**给定 $p$** 时成立, 所以必须先把 $p$ 积掉; 一旦写成"条件律 × 参数密度"的一维积分, Beta 函数就直接给出常数 $\frac{1}{n+1}$, 比任何级数展开都快.
- **变体**:
  - `PP03 Q3` (条件于连续 $U$): $P(X=i)=\int_0^1\binom ni u^i(1-u)^{n-i}du=\frac{1}{n+1}$.
  - `PP04 Q4(a)`: $P(X=1)=E[e^{-Y}]=\int_0^\infty e^{-y}\lambda e^{-\lambda y}dy=\frac{\lambda}{\lambda+1}$, $P(X=0)=\frac{1}{\lambda+1}$.
  - `Test01(sol) Q6`: 离散参数 (雨天 / 晴天两个 $\lambda$), 用加权和代替积分.
  - `PP02 Q3(d)`: 随机 $p$ 下的 $P(X=k_1\mid Y=k_2)$ —— 给定 $p$ 时 $X\perp\!\!\!\perp Y$ (下标互斥), 故分子可拆成两个二项核之积再对 $p$ 积分, 分母是 $Y$ 的 Beta–binomial 边缘; 两个积分都用同一条 Beta 公式.
  - `PP02 Q3(c)`: 同一模型固定 $p$ 时的 $P(X=k_1\mid Y=k_2)$ —— 独立 ⇒ 条件化不改变分布, 一行 (→ A1).
  - `Test02 Q2(c)(d)`: $P(S=0)=P(N=0)$, $P(S=1)=P(N=1)P(Y_1=1)$ —— 复合分布的"小 $k$"版 `[范围外]` 递推只在 (e)(f).
- **易错**:
  - 把 $P(X=k)$ 写成 $\binom nk p^k(1-p)^{n-k}$ 却把 $p$ 当常数 (忘了积掉).
  - 分子分母只积一个 (求条件概率时两个都要积).
  - 把 $p$ 的积分限写成 $0..n$ (应为 $0..1$); 用 Beta 函数时指数写错一位 ($p^k(1-p)^{n-k}$ 对应 $(k+1,n-k+1)$).
  - 把"参数随机"与"变量随机"混为一谈: $E[X\mid p]=np$ 仍是 $p$ 的函数, 不要直接代 $Ep$.
  - 条件变量选得不好会把简单题做复杂: 本该对"和 / 总数"或"随机参数"条件化, 却去做二维积分.
- **关联**: `§2 T5, T11`; Beta 积分与二项核 cross-ref `Part02`.

### A6. 全方差与二阶矩递推 (law of total variance, second-moment recursion)

- **技巧要点**: 求方差而题面有层次 ("$X\mid Y=y\sim\ldots$") 或模型是迭代的 ($X_n$ 由 $X_{n-1}$ 生成) 时, 用全方差拆成"层内 + 层间": $\mathrm{Var}(Y)=E[\mathrm{Var}(Y\mid X)]+\mathrm{Var}(E[Y\mid X])$. 两件东西 (条件均值与条件方差) 必须都写出来, 缺一个就算不下去. 迭代型若 $E[X_n\mid X_{n-1}]=0$, 则 $E[X_n^2]=E[\mathrm{Var}(X_n\mid X_{n-1})]$, 化为二阶矩的线性递推. 备选路线: 先全期望求 $EY$, 再对 $(Y-EY)^2$ 分层, 但注意 $E[(Y-c)^2]=\mathrm{Var}(Y)+(EY-c)^2$.
- **识别信号**: 求 $\mathrm{Var}$, 且题面有层次 ("$X\mid Y=y\sim\ldots$"), 或模型是迭代的 ($X_n$ 由 $X_{n-1}$ 生成); 也用于随机和的方差.
- **第一步**: 写两件东西 —— $E[Y\mid X]$ 与 $\mathrm{Var}(Y\mid X)$ (或等价的 $E[Y^2\mid X]$). 缺一个就算不下去.
- **核心步骤**:
  1. 层内: 算 $\mathrm{Var}(Y\mid X=x)$ (常由条件分布的族给出, 如 $\mathrm{Unif}(0,y)$ 的 $y^2/12$).
  2. 层间: 算 $\mathrm{Var}(E[Y\mid X])$ (先求 $E[Y\mid X]$ 的表达式, 再用 Ch2 的方差公式).
  3. 相加: $\mathrm{Var}(Y)=E[\mathrm{Var}(Y\mid X)]+\mathrm{Var}(E[Y\mid X])$.
  4. 备选 (官方常用): 先求 $EY$ (用全期望), 再写 $\mathrm{Var}(Y)=E[(Y-EY)^2]$ 并对 $(Y-EY)^2$ **再分层**一次. 注意恒等式 $E[(Y-c)^2]=\mathrm{Var}(Y)+(EY-c)^2$, 所以 $c\ne EY$ 时必须减去 $(EY-c)^2$, 不能直接把 $E[(Y-c)^2]$ 当方差.
  5. 迭代型: 若 $E[X_n\mid X_{n-1}]=0$, 则 $E[X_n^2]=E[\mathrm{Var}(X_n\mid X_{n-1})]$, 得到 $E[X_n^2]$ 的线性递推.
- **完整例题** (`Test01(sol) Q4(b)`):
  - **题目** (原文): Suppose $Y$ is uniformly distributed on $(0,1)$, and that the conditional distribution of $X$ given that $Y=y$ is uniform on $(0,y)$. Find (b) $\mathrm{Var}(X)$.
  - **中文翻译**: 设 $Y$ 在 $(0,1)$ 上均匀分布, 且给定 $Y=y$ 时 $X$ 的条件分布是 $(0,y)$ 上的均匀分布. 求 (b) $\mathrm{Var}(X)$. ((a) 求 $E[X]$ 见 A4 的完整例题.)
  - **解析**:
    1. **两件东西都写出来** ($0<y<1$): $X\mid Y=y\sim\mathrm{Unif}(0,y)$, 故
       $$E[X\mid Y=y]=\frac y2,\qquad \mathrm{Var}(X\mid Y=y)=\frac{(y-0)^{2}}{12}=\frac{y^{2}}{12}.$$
       (条件均值在 A4 已算; 均匀分布 $[0,y]$ 的方差是长度的平方除以 12.)
    2. **层内项** (对 $y$ 取平均, $f_Y(y)=1$):
       $$E\bigl[\mathrm{Var}(X\mid Y)\bigr]=\int_0^1\frac{y^{2}}{12}\,dy=\frac{1}{12}\cdot\frac13=\frac1{36}.$$
    3. **层间项**: $E[X\mid Y]=Y/2$, 故
       $$\mathrm{Var}\bigl(E[X\mid Y]\bigr)=\mathrm{Var}\Bigl(\frac Y2\Bigr)=\frac14\mathrm{Var}(Y)=\frac14\cdot\frac1{12}=\frac1{48},$$
       其中用了 $\mathrm{Var}(aY)=a^{2}\mathrm{Var}(Y)$ 与 $\mathrm{Unif}(0,1)$ 的方差 $\frac1{12}$.
    4. **相加**:
       $$\mathrm{Var}(X)=E\bigl[\mathrm{Var}(X\mid Y)\bigr]+\mathrm{Var}\bigl(E[X\mid Y]\bigr)=\frac1{36}+\frac1{48}=\frac{4}{144}+\frac{3}{144}=\frac{7}{144}.$$
    5. **官方另一条路** (同一模型, 必须也会): 直接对 $(X-EX)^2$ 分层. 由 (a) $EX=\frac14$, 故
       $$E\Bigl[\Bigl(X-\frac14\Bigr)^{2}\Bigm| Y=y\Bigr]=\int_0^y\frac1y\Bigl(x-\frac14\Bigr)^{2}dx=\frac{1}{y}\Bigl[\frac{x^{3}}{3}-\frac{x^{2}}{4}+\frac{x}{16}\Bigr]_{0}^{y}=\frac{y^{2}}{3}-\frac y4+\frac1{16},$$
       (等价写法: $\mathrm{Var}(X\mid Y=y)+\bigl(\frac y2-\frac14\bigr)^{2}=\frac{y^{2}}{12}+\bigl(\frac y2-\frac14\bigr)^{2}$, 展开后同式). 再对 $y$ 积分:
       $$\mathrm{Var}(X)=E\Bigl[\Bigl(X-\frac14\Bigr)^{2}\Bigr]=\int_0^1\Bigl(\frac{y^{2}}{3}-\frac y4+\frac1{16}\Bigr)dy=\frac19-\frac18+\frac1{16}=\frac{16-18+9}{144}=\frac{7}{144}.$$
       两条路同值; 注意 $E[(X-\frac14)^2]=\mathrm{Var}(X)$ 只在 $c=EX$ 时成立, 取别的 $c$ 必须减去 $(EX-c)^2$.
    6. **验算**: 层内 $\frac1{36}\approx0.0278$, 层间 $\frac1{48}\approx0.0208$, 合计 $0.0486=\frac{7}{144}$ ✓; 且 $\mathrm{Var}(X)\ge E[\mathrm{Var}(X\mid Y)]$ 必然成立 (第二项非负, 见 `P2` 第 6 步).
    - 答案: $\boxed{\mathrm{Var}(X)=\dfrac{7}{144}}$
  - **为什么用这个技巧**: 题面只给了"给定 $y$ 时 $X$ 的分布", 没有联合密度, 全方差正好把这层结构直接用上; 两项各自是一次一维积分与一次方差公式, 不必先求 $f_X$ 再算 $E[X^2]$.
- **变体**:
  - `Tut08 Q1(a)`: 全方差公式本身的证明 (→ P2).
  - `Test01(sol) Q5(c)`: $E[X_n^2]=E[\mathrm{Var}(X_n\mid X_{n-1})]=\beta E[X_{n-1}^2]\Rightarrow \mathrm{Var}(X_n)=\beta^n x_0^2$.
  - `Test02 Q2(b)`: 随机和的方差 (→ A7).
  - `Test01(sol) Q6(c)`: 混合泊松的 $\mathrm{Var}=15.24$ (全方差: $E[\lambda_Y]+\mathrm{Var}(\lambda_Y)$).
  - `讲义 T1` (自拟): $N\sim\mathrm{Poisson}(\lambda)$ 时 $\mathrm{Var}(S_N)=\lambda E[X_1^2]$ —— 两项合并的漂亮特例.
- **易错**:
  - 只写 $E[\mathrm{Var}(Y\mid X)]$, 漏掉 $\mathrm{Var}(E[Y\mid X])$ (最常见).
  - 把 $\mathrm{Var}(Y\mid X)$ 当数, 忘记外面再取期望.
  - 两项含义搞反 (层内 / 层间).
  - 用法二里取 $c\ne EY$ 却忘记减去 $(EY-c)^2$, 把 $E[(Y-c)^2]$ 当成方差.
- **关联**: `§1 D8`, `§2 T9`; 方差代数 cross-ref `Part02`.

### A7. 随机和: 条件于个数 (random sums)

- **技巧要点**: 看到 $S=\sum_{i=1}^{N}X_i$ 且 $N$ 随机, 第一步不是求分布而是**条件于个数**: 给定 $N=n$ 后 $S$ 是固定个数的独立和, 故 $E[S\mid N=n]=n\,EX_1$, $\mathrm{Var}(S\mid N=n)=n\,\mathrm{Var}(X_1)$; 再把 $n$ 换成 $N$, 用全期望 / 全方差得 $E[S]=EN\,EX_1$ 与 $\mathrm{Var}(S)=EN\,\mathrm{Var}(X_1)+\mathrm{Var}(N)(EX_1)^2$. 用之前逐条核对 $N\perp\!\!\!\perp\{X_i\}$ 与矩条件; 要 $P(S=k)$ 时也先条件于 $N$ 再求和.
- **识别信号**: $S=\sum_{i=1}^{N}X_i$, $N$ 是非负整值随机变量 ("total claims", "total number of ...", "compound"); 或题面明说 "if $N=0$ then $S=0$".
- **第一步**: 逐条核对三个假设 —— $N\perp\!\!\!\perp\{X_i\}$, $EN<\infty$, $E\lvert X_1\rvert<\infty$ (方差版再加 $\mathrm{Var}(N)<\infty$, $EX_1^2<\infty$). 少一条公式就不成立, 写答案前先写这句.
- **核心步骤**:
  1. 条件于 $N=n$: $E[S\mid N=n]=n\mu$, $\mathrm{Var}(S\mid N=n)=n\sigma^2$ (独立和).
  2. 升级为随机变量: $E[S\mid N]=N\mu$, $\mathrm{Var}(S\mid N)=N\sigma^2$.
  3. 全期望 / 全方差: $E[S]=EN\cdot EX_1$; $\mathrm{Var}(S)=EN\,\mathrm{Var}(X_1)+\mathrm{Var}(N)(EX_1)^2$.
  4. 要分布时: $P(S=k)=\sum_n P(S=k\mid N=n)P(N=n)$ (小 $k$ 直接枚举; 大 $k$ 用 Ch5 递推 `[范围外]`).
  5. 验算: 令 $N$ 退化 ($N\equiv n$) 应回到普通和; 令 $X_i\equiv1$ 应得 $E[S]=EN$.
- **完整例题** (`Test02(sol) Q2(a)(b)`):
  - **题目** (原文): Suppose that the number of accidents $N$ per week at an industrial plant is a Poisson random variable with mean 4. Denote by $Y_i$ the number of workers injured in the $i$th accident. Suppose that $\{Y_1,\dots,Y_i,\dots\}$ are i.i.d. geometric random variables with mean 2, and are independent with $N$. Denote by $S$ the total number of workers injured in one week:
    $$S=\sum_{i=1}^{N}Y_i .$$
    Note that if $N=0$ then $S=0$. (a) What is $E[S]$? (b) What is $\mathrm{Var}(S)$?
  - **中文翻译**: 设某工厂每周的事故数 $N$ 是均值为 4 的 Poisson 随机变量. 记 $Y_i$ 为第 $i$ 次事故中的受伤人数. 设 $\{Y_1,\dots,Y_i,\dots\}$ 是独立同分布的几何随机变量, 均值为 2, 且与 $N$ 独立. 记 $S$ 为一周内的受伤总人数: $S=\sum_{i=1}^{N}Y_i$; 约定 $N=0$ 时 $S=0$. (a) 求 $E[S]$; (b) 求 $\mathrm{Var}(S)$.
  - **解析**:
    1. **核对假设**: (i) $N\perp\!\!\!\perp\{Y_i\}$ —— 题面明说 "independent with $N$"; (ii) $EN=4<\infty$; (iii) $E\lvert Y_1\rvert=2<\infty$; 方差版再加 $\mathrm{Var}(N)=4<\infty$ 与 $EY_1^2<\infty$. 三条全满足, 两条公式都可用.
    2. **把两个分布的矩写全**: $N\sim\mathrm{Poisson}(4)$ ⇒
       $$EN=\mathrm{Var}(N)=4 .$$
       $Y_1\sim\mathrm{Geom}$ 且 $EY_1=2$ ⇒ 参数 $p=\frac{1}{2}$ (几何分布均值 $\frac1p$), 故
       $$\mathrm{Var}(Y_1)=\frac{1-p}{p^{2}}=\frac{1/2}{1/4}=2 .$$
    3. **(a)** 条件于 $N=n$: 此时 $S=\sum_{i=1}^{n}Y_i$ 是**固定 $n$ 个** i.i.d. 变量之和, 故 $E[S\mid N=n]=n\,EY_1=2n$ (由 $N\perp\!\!\!\perp\{Y_i\}$, 条件化不改变 $Y_i$ 的分布). 把 $n$ 换成 $N$ 得 $E[S\mid N]=2N$, 再全期望:
       $$E[S]=E\bigl[E[S\mid N]\bigr]=E[2N]=2\cdot4=8 .$$
    4. **(b)** 同样条件于 $N=n$: 独立和方差可加, $\mathrm{Var}(S\mid N=n)=n\,\mathrm{Var}(Y_1)=2n$, 故 $\mathrm{Var}(S\mid N)=2N$. 套全方差:
       $$\mathrm{Var}(S)=E\bigl[\mathrm{Var}(S\mid N)\bigr]+\mathrm{Var}\bigl(E[S\mid N]\bigr)=E[2N]+\mathrm{Var}(2N)=2\cdot4+4\cdot4=8+16=24 .$$
       第二项也可写 $\mathrm{Var}(N)(EY_1)^{2}=4\cdot4=16$, 与公式一致.
    5. **验算 (两条)**: (i) 令 $Y_i\equiv1$ 则 $S=N$, 公式给 $\mathrm{Var}(S)=EN\cdot0+\mathrm{Var}(N)\cdot1^{2}=4=\mathrm{Var}(N)$ ✓; (ii) 令 $N\equiv n$ 退化, 公式给 $n\,\mathrm{Var}(Y_1)$ ✓.
    6. **若要分布** (同一模型 (c)(d) 的做法): 也条件于 $N$, $P(S=k)=\sum_nP(S=k\mid N=n)P(N=n)$; 于是 $P(S=0)=P(N=0)=e^{-4}$, $P(S=1)=P(N=1)P(Y_1=1)=4e^{-4}\cdot\frac12=2e^{-4}$.
    - 答案: (a) $\boxed{E[S]=8}$; (b) $\boxed{\mathrm{Var}(S)=24}$
  - **为什么用这个技巧**: 随机和的分布 (复合 Poisson) 很难直接写, 但"给定 $N$"之后就是普通的独立和; 于是均值与方差各只需一次条件化, 完全不必碰 $S$ 的 PMF.
- **变体**:
  - `Prop 3.2.8` (slides 原文): 期望版的完整证明 (→ P3).
  - `Tut08 Q1(b)`: 一般 $\mu,\sigma^2$ 下的 $\mathrm{Var}(S)=\sigma^2EN+\mu^2\mathrm{Var}(N)$ (→ P3).
  - `HW03 Q4(b)`: $E[Sg(S)]=\lambda E[X_0g(X_0+S)]$ ($N\sim\mathrm{Poisson}(\lambda)$) —— 复合和的 size-bias 恒等式 (→ P3).
  - `讲义 T1` (自拟): 同一公式在 $N\sim\mathrm{Poisson}(\lambda)$ 下化简为 $\lambda E[X_1^2]$.
  - `Test02 Q2(c)(d)`: $P(S=0)=P(N=0)=e^{-4}$; $P(S=1)=P(N=1)P(Y_1=1)=2e^{-4}$.
  - 题集03 练习 4.
- **易错**:
  - 漏独立性 (若 $N$ 是"首次超过阈值"的时刻, 公式失效).
  - 方差漏第二项, 或把 $\mathrm{Var}(N)(EX_1)^2$ 写成 $\mathrm{Var}(N)E[X_1^2]$.
  - 把 $EN$ 与 $E[N^2]$ 混; $N=0$ 的空和没约定.
  - 只验 $EN<\infty$ 就套方差公式 (还需二阶矩).
- **关联**: `§2 T6, T10`; Poisson 可加性 cross-ref `Part02`.

### A8. 均方最优预测与"用性质不积分" (mean-square prediction and properties)

- **技巧要点**: 题目说"不许积分 / 用条件期望性质"或要算 $E[Y\cdot g(X)]$ 时只有一条路: **提出已知量** $E[g(X)Y\mid X]=g(X)E[Y\mid X]$, 再取期望 $E[g(X)Y]=E[g(X)E[Y\mid X]]$; 若题目要"证明 $\psi(X)=E[Y\mid X]$ 由某等式刻画", 就对 $X$ 取条件让 $E[Y-\psi(X)\mid X]=0$ (正交性). 目标里常故意放一个能约掉 $E[Y\mid X]$ 分母的多项式, 认出它就不用做二维积分. 算完用 $g\equiv1$ (应回 $EY$) 与 $g(X)=X$ (应回 $E[XY]$) 自检 —— 这是 K12 的"取期望回原值"在混合矩上的版本.
- **识别信号**: 三种问法 —— (i) "best predictor of $Y$ based on $X$" / "minimize $E[(Y-h(X))^2]$"; (ii) "by using properties of conditional expectation, **without integration**, express ..."; (iii) 要算 $E[\psi(X)g(X)]$ 型或 $E[Y\cdot(\text{$X$ 的多项式})]$.
- **第一步**: 认出答案是 $E[Y\mid X]$ (均方投影). 若已经拿到 $E[Y\mid X]$ 的显式式子, 就把目标写成 $E\bigl[g(X)E[Y\mid X]\bigr]$ —— **先提出 $g(X)$, 再取期望**, 不要展开二维积分.
- **核心步骤**:
  1. 均方预测: 展开 $(Y-h)=(Y-m)+(m-h)$, 交叉项 $2E[(Y-m(X))(m(X)-h(X))]=0$ (对 $X$ 取条件, 提出 $m-h$), 得
     $$E[(Y-h(X))^2]=E[(Y-m(X))^2]+E[(m(X)-h(X))^2]\ge E[(Y-m(X))^2].$$
  2. 提出已知量: $E[g(X)Y\mid X]=g(X)E[Y\mid X]$; 两边再取期望得 $E[g(X)Y]=E[g(X)E[Y\mid X]]$.
  3. "不积分"路线: 把 $g(X)E[Y\mid X]$ 化到 $E[X]$, $E[X^2]$ (即 $\mu,\sigma^2$) 的组合; 常用 $E[X^2]=\sigma^2+\mu^2$.
  4. 若条件均值线性 ($E[Y\mid X]=a+bX$), 用 $b=\mathrm{Cov}(X,Y)/\mathrm{Var}(X)$ 定系数.
  5. 验算: 取 $g\equiv1$ 应回到 $EY$; 取 $g(X)=X$ 应回到 $E[XY]$.
- **完整例题** (`PP04 Q3(b)`, 2023-12-11, 10%):
  - **题目** (原文): Let $X$ and $Y$ be jointly continuous random variables with joint probability density function
    $$f(x,y)=\frac25\bigl(x^{3}y+2x\bigr)\mathbf{1}_{(0,1)}(x)\mathbf{1}_{(0,2)}(y).$$
    (a) Find $E(Y\mid X)$ (the conditional expectation of $Y$ given $X$). (b) By using properties of conditional expectation, without integration, express $E\bigl(Y(X^{2}+2)\bigr)$ in terms of $\mu=E(X)$ and $\sigma^{2}=\mathrm{Var}(X)$.
    > 题面校正: 卷面 OCR 读作 `f(z,y) = 5 (xy + 22) 1 (0,1) x (0,2)`, 按归一化 ($\iint f=1$) 与 $X$ 的三次项校为 $\frac25(x^{3}y+2x)$; 同卷 Q2(c) 的 $W$ 也是按渲染图校正过的 ($W=X/Y$, 无因子 4).
  - **中文翻译**: 设 $X$ 与 $Y$ 是联合连续的随机变量, 联合概率密度函数为 $f(x,y)=\frac25(x^{3}y+2x)\mathbf{1}_{(0,1)}(x)\mathbf{1}_{(0,2)}(y)$. (a) 求 $E[Y\mid X]$; (b) 使用条件期望的性质 (不做积分), 把 $E\bigl[Y(X^{2}+2)\bigr]$ 表成 $\mu=E(X)$ 与 $\sigma^{2}=\mathrm{Var}(X)$ 的函数.
  - **解析**:
    1. **先备好 (a) 的结果** (用 A2 的三步; 固定 $x\in(0,1)$ 时 $y\in(0,2)$):
       $$f_X(x)=\int_0^2\frac25(x^{3}y+2x)\,dy=\frac25\Bigl(x^{3}\cdot\frac{4}{2}+2x\cdot2\Bigr)=\frac45\bigl(x^{3}+2x\bigr),$$
       $$f_{Y\mid X}(y\mid x)=\frac{\frac25(x^{3}y+2x)}{\frac45(x^{3}+2x)}=\frac{x^{3}y+2x}{2(x^{3}+2x)}=\frac{x^{2}y+2}{2(x^{2}+2)},\qquad 0<y<2 .$$
       (最后一步分子分母同除 $x\neq0$; 只是把式子整理成便于积分的形式.)
    2. **算 $m(x)=E[Y\mid X=x]$**:
       $$m(x)=\int_0^2 y\cdot\frac{x^{2}y+2}{2(x^{2}+2)}\,dy=\frac{1}{2(x^{2}+2)}\Bigl[x^{2}\cdot\frac{2^{3}}{3}+2\cdot\frac{2^{2}}{2}\Bigr]=\frac{1}{2(x^{2}+2)}\Bigl(\frac{8x^{2}}{3}+4\Bigr)=\frac{4x^{2}+6}{3(x^{2}+2)} .$$
       (第一项 $\int_0^2y^{2}dy=\frac83$, 第二项 $\int_0^2y\,dy=2$.)
    3. **关键观察**: (b) 的目标里乘的正是 $(X^{2}+2)$ —— $m(X)$ 的分母. 于是**先提出 $g(X)=X^{2}+2$, 再取期望** (`§2 T7`):
       $$E\bigl[Y(X^{2}+2)\bigr]=E\Bigl[(X^{2}+2)\,E[Y\mid X]\Bigr]=E\Bigl[(X^{2}+2)\cdot\frac{4X^{2}+6}{3(X^{2}+2)}\Bigr]=E\Bigl[\frac{4X^{2}+6}{3}\Bigr].$$
       这一步只用了"提出 $X$ 的函数 + 全期望"两句话, 已经把二维积分完全避开.
    4. **化成 $\mu,\sigma^{2}$**: 由 $E[X^{2}]=\sigma^{2}+\mu^{2}$,
       $$E\Bigl[\frac{4X^{2}+6}{3}\Bigr]=\frac43E[X^{2}]+2=\frac43\bigl(\mu^{2}+\sigma^{2}\bigr)+2 .$$
    5. **为什么这算"不积分"**: 题目要的是"用性质"而非"算二重积分"; 若硬算 $\iint\frac25y(x^{2}+2)(x^{3}y+2x)\,dx\,dy$ 结果相同, 但要处理 $x$ 的四次项与 $y$ 的二阶矩, 慢且易错. 判分点是"有没有提出 $g(X)$", 不是最后的代数.
    6. **验算**: 令 $X\equiv c$ 退化, 则 $Y$ 的均值应为 $m(c)=\dfrac{4c^{2}+6}{3(c^{2}+2)}$; 而把 (b) 的答案除以 $(c^{2}+2)$ 得 $\dfrac{\frac43c^{2}+2}{c^{2}+2}=\dfrac{4c^{2}+6}{3(c^{2}+2)}$ ✓, 两式一致. 另外取 $g\equiv1$: $E[Y]=E[m(X)]$, 与 A2 的 $f_Y$ 计算互为保险.
    - 答案: $\boxed{E\bigl[Y(X^{2}+2)\bigr]=\dfrac43\bigl(\mu^{2}+\sigma^{2}\bigr)+2}$
  - **为什么用这个技巧**: 题目特意在 $Y$ 旁边乘 $(X^{2}+2)$, 就是给"提出 $X$ 的函数"留的接口; 提出后 $E[Y\mid X]$ 的分母被约掉, 剩下的只是 $X$ 的二阶矩, 而 $\mu,\sigma^{2}$ 恰好给了它.
- **变体**:
  - `HW03 Q5`: 证明 $\psi(X)=E[Y\mid X]$ 由 $E[\psi(X)g(X)]=E[Yg(X)]$ ($\forall g$) 刻画 —— 反方向 (→ P5).
  - `Tut07 Q1(a)(b)`: $\mathrm{Cov}(X,Y)=\mathrm{Cov}(X,E[Y\mid X])$; 线性条件均值时 $b=\mathrm{Cov}/\mathrm{Var}$ (→ P5).
  - `Ex 3.2.5`: 无信息时的最优常数预测是 $EY$, 最小均方误差 $\mathrm{Var}(Y)$ (T3 的"零信息"特例; 完整例题见 A3).
  - `PP01 Q1(b)(c)`: 判断"条件事件与所求事件是否同一个变量"—— 与"能否提出"同源 (cross-ref Part01).
  - 题集03 练习 7.
- **易错**:
  - 把 $Y$ 的函数提出条件期望 (只能提出 $X$ 的函数).
  - 提出 $g(X)$ 后忘了**再取期望**, 答案停在 $g(X)E[Y\mid X]$.
  - 把 $E[g(X)Y]$ 写成 $g(EX)\,EY$.
  - 均方预测需要 $EY^2<\infty$; 只说"期望存在"不够.
  - 一般分布下 $E[Y\mid X]$ **未必线性**; 只有二元正态 / 题设线性时才可用斜率公式.
  - 算完不验算: 令 $g\equiv1$ 应回到 $EY$、令 $g(X)=X$ 应回到 $E[XY]$ —— 这两个值都能从边缘快速算出, 是最后的保险 (K12 自检的混合矩版).
- **关联**: `§2 T3, T4, T7, T8`.

### A9. 二元正态: 配方读条件律 (bivariate normal conditional)

- **技巧要点**: 题面出现 "bivariate normal" 与 $\rho$ 时, 全部结论都来自一个配方 $u^{2}-2\rho uv+v^{2}=(u-\rho v)^{2}+v^{2}(1-\rho^{2})$ (对 $u$ 配) 或 $=(v-\rho u)^{2}+u^{2}(1-\rho^{2})$ (对 $v$ 配); 把联合密度写成"边缘 × 条件核", 条件均值与条件方差直接读出 (条件方差与 $y$ 无关). 要证独立就再做一次线性变换把条件核标准化, 联合密度即变成两个标准正态密度之积. 注意 $\sigma$ 的上下位置: 条件 $X\mid Y$ 的斜率是 $\rho\sigma_X/\sigma_Y$.
- **识别信号**: 题面出现 "bivariate normal" + $\rho$ (常给标准形 $\mu=0,\sigma=1$); 问 $f_{Y\mid X}$, $E[X\mid Y]$, $\mathrm{Var}(X\mid Y)$, 或"证明 $X$ 与某线性组合独立".
- **第一步**: 标准化 $u=(x-\mu_X)/\sigma_X$, $v=(y-\mu_Y)/\sigma_Y$; 然后**配方**——要条件于 $X=x$ 就对 $v$ 配, 要条件于 $Y=y$ 就对 $u$ 配:
  $$u^2-2\rho uv+v^2=(v-\rho u)^2+u^2(1-\rho^2)=(u-\rho v)^2+v^2(1-\rho^2).$$
- **核心步骤**:
  1. 把联合密度写成"**边缘 × 条件核**": $f_{X,Y}=\frac{1}{\sqrt{2\pi}\sigma_X}e^{-u^2/2}\cdot\frac{1}{\sqrt{2\pi(1-\rho^2)}\sigma_Y}\exp\bigl(-\frac{(v-\rho u)^2}{2(1-\rho^2)}\bigr)$.
  2. 读出条件律: $Y\mid(X=x)\sim N\bigl(\mu_Y+\rho\frac{\sigma_Y}{\sigma_X}(x-\mu_X),\ \sigma_Y^2(1-\rho^2)\bigr)$.
  3. 抄均值方差: $E[Y\mid X]=\mu_Y+\rho\frac{\sigma_Y}{\sigma_X}(X-\mu_X)$, $\mathrm{Var}(Y\mid X)=\sigma_Y^2(1-\rho^2)$ (与 $x$ 无关 —— 同方差).
  4. 若要证独立: 作正交化变换 $Z=(Y-\rho X)/\sqrt{1-\rho^2}$ (标准形), 用 Jacobian 把联合密度写成两个 $N(0,1)$ 密度之积.
  5. 验算: $\rho=0$ 时条件律应退化为边缘; $\rho\to\pm1$ 时条件方差 $\to0$.
- **完整例题** (`Quiz2 Q3(a)`):
  - **题目** (原文): Let $X$ and $Y$ have bivariate normal density function
    $$f(x,y)=\frac{1}{2\pi\sqrt{1-\rho^{2}}}\exp\Bigl\{-\frac{1}{2(1-\rho^{2})}\bigl(x^{2}-2\rho xy+y^{2}\bigr)\Bigr\}.$$
    (a) Compute the conditional probability density function of $Y$ given $X=x$.
    > 来源与校对: 卷面为 `Test02.heic` (Quiz 2, 2026-11-11, Q3(a), 10'); 已按 heic 渲染图逐符号核对 (双线体 $\mathbb{E}$ / 条件竖线在图像上清晰, 无 OCR 歧义).
  - **中文翻译**: 设 $X$ 与 $Y$ 具有二元正态密度 $f(x,y)=\frac{1}{2\pi\sqrt{1-\rho^{2}}}\exp\bigl\{-\frac{1}{2(1-\rho^{2})}(x^{2}-2\rho xy+y^{2})\bigr\}$. (a) 求给定 $X=x$ 时 $Y$ 的条件概率密度函数.
  - **解析**:
    1. **配方** (对 $y$ 配, 因为要条件于 $X=x$):
       $$x^{2}-2\rho xy+y^{2}=(y-\rho x)^{2}+x^{2}(1-\rho^{2}).$$
    2. **分解成"边缘 × 条件核"**:
       $$f(x,y)=\underbrace{\frac{1}{\sqrt{2\pi}}e^{-x^{2}/2}}_{f_X(x)}\cdot\underbrace{\frac{1}{\sqrt{2\pi(1-\rho^{2})}}\exp\Bigl(-\frac{(y-\rho x)^{2}}{2(1-\rho^{2})}\Bigr)}_{f_{Y\mid X}(y\mid x)} .$$
       合法性: 第二个因子对 $y$ 积分为 1 (它是正态核), 故第一个因子必须就是 $f_X(x)$ —— 顺带读出 $X\sim N(0,1)$.
    3. **相除并读核**:
       $$f_{Y\mid X}(y\mid x)=\frac{f(x,y)}{f_X(x)}=\frac{1}{\sqrt{2\pi(1-\rho^{2})}}\exp\Bigl(-\frac{(y-\rho x)^{2}}{2(1-\rho^{2})}\Bigr),$$
       这是均值为 $\rho x$、方差为 $1-\rho^{2}$ 的正态密度, 即
       $$Y\mid(X=x)\sim N\bigl(\rho x,\ 1-\rho^{2}\bigr).$$
    4. **顺带写出条件矩**: $E[Y\mid X]=\rho X$, $\mathrm{Var}(Y\mid X)=1-\rho^{2}$ (与 $x$ 无关, 这是二元正态的同方差性).
    5. **验算 (三条)**: (i) 归一: $\int f_{Y\mid X}dy=1$ ✓; (ii) $\rho=0$ 时条件密度退化为 $N(0,1)$ 密度, 恰等于 $f_Y$, 与"$\rho=0\iff$ 独立"一致 ✓; (iii) $\rho\to\pm1$ 时条件方差 $\to0$ ✓ (条件分布退化为集中在直线上的点质量).
    - 答案: $\boxed{f_{Y\mid X}(y\mid x)=\dfrac{1}{\sqrt{2\pi(1-\rho^{2})}}\exp\Bigl(-\dfrac{(y-\rho x)^{2}}{2(1-\rho^{2})}\Bigr),\qquad Y\mid(X=x)\sim N\bigl(\rho x,\,1-\rho^{2}\bigr)}$
  - **为什么用这个技巧**: 二元正态的指数是 $x,y$ 的二次型, 配方把它拆成"只含 $x$"与"只含 $y-\rho x$"两块, 前者被约掉、后者就是条件核; 不配方就只能硬积高斯积分, 既慢又容易丢 $1-\rho^{2}$.
- **变体**:
  - `Quiz2 Q3(b)`: 同上, 再证 $X\perp\!\!\!\perp Z$, $Z=(Y-\rho X)/\sqrt{1-\rho^2}$ (→ P7, 两种证法).
  - `讲义 T4` (自拟): 一般参数 $\mu_X=0,\mu_Y=1,\sigma_X=2,\sigma_Y=1,\rho=\frac12$: $E[X\mid Y]=Y-1$, $\mathrm{Var}(X\mid Y=3)=3$.
  - `§2 T13` 的对称版: $X\mid(Y=y)\sim N\bigl(\mu_X+\rho\frac{\sigma_X}{\sigma_Y}(y-\mu_Y),\sigma_X^2(1-\rho^2)\bigr)$ —— 注意 $\sigma_X$ 在上.
  - 题集03 `P11`/`P12`: 边缘与条件律的完整推导.
  - `Ch2 Ex 2.6.6` 对照: 一般分布下 $\rho=0$ 推不出独立 (cross-ref Part02).
- **易错**:
  - 方向搞反: 条件 $Y\mid X$ 的均值斜率是 $\rho\frac{\sigma_Y}{\sigma_X}$, 分母是**条件变量**的标准差.
  - 条件方差写成 $\sigma_Y^2(1-\rho)$ (漏平方) 或 $\sigma_Y^2-\rho\sigma_X\sigma_Y$.
  - 忘记 $(x-\mu_X)$ 是"减均值后"再乘; 标准形里就是 $\rho x$.
  - 把"条件方差与 $x$ 无关"当成一般规律 (一般分布可以依赖 $x$).
- **关联**: `§1 D7`, `§2 T12, T13`.

### A10. 自指方程 / 首步分析 (self-referential equation, first-step)

- **技巧要点**: 题面含"回到起点 / 重新开始 / until / 首次"且求 $E[N]$ 时, 目标量满足一个**自指方程**: 设 $f(x)$ (或常数 $e$) 为目标, 对第一步的结果完全分类, 每类写"已花费 + 之后还要多少", 若之后重新开始就把目标量本身写进去, 再用全期望列方程. 连续状态得积分方程, 两边求导化成微分方程, **边值必须由原方程定** (不能只用导数方程). 若能算尾概率, 也可用 $E[N]=\sum_{k\ge0}P(N>k)$ 绕开方程.
- **识别信号**: 题面含 "回到起点 / 重新开始", "until ...", "首次 (first time) ...", "the process restarts", 求 $E[N]$ 或 $E[T]$; 或模型是 $f(x)$ 满足一个含自身积分 / 求和的方程.
- **第一步**: 设未知量为 $e$ (常数) 或 $f(x)$ (状态函数); **对第一步的结果做完全分类**, 每一类写出"已花费 + 之后还要多少".
- **核心步骤**:
  1. 分类: 第一步有 $m$ 种可能, 概率 $p_1,\dots,p_m$.
  2. 每一类写出条件期望: 若导致"重新开始", 就写"代价 + 目标量本身"; 若进入新状态 $y$, 就写"代价 + $f(y)$".
  3. 用全期望列方程: $e=\sum_i p_i(\text{代价}_i+\cdots)$, 或 $f(x)=1+\int_x^1 f(y)dy$ 这类积分方程.
  4. 解方程: 线性方程直接解; 积分方程两边求导化为微分方程, **边值由原方程定** (如 $x=1$ 时积分为空 ⇒ $f(1)=1$).
  5. 验算: 代回原方程; 检查 $f$ 单调 (应递增) 与边界值.
  6. 另法 (尾和): $E[N]=\sum_{k\ge0}P(N>k)$, 若能算 $P(N>k)$ 就不必解方程.
- **完整例题** (`Tut08 Q2(a)–(e)`):
  - **题目** (原文): Let $X_0=x$ and $X_i$ ($i\ge1$) be independent uniform $(0,1)$ random variables. Define $N$ by
    $$N=\min\{n:\ X_n<X_{n-1}\}.$$
    Let $f(x)=E[N]$. (a) Derive an integral equation for $f(x)$ by conditioning on $X_1$. (b) Differentiate both sides of the equation derived in part (a) to obtain a differential equation for $f$. (c) Solve the resulting equation obtained in part (b). (d) For a second approach to determine $f(x)$, argue that
    $$P(N>k)=\frac{(1-x)^{k}}{k!}.$$
    (e) Use part (d) to obtain $f(x)$.
  - **中文翻译**: 设 $X_0=x$, 且 $X_i$ ($i\ge1$) 是相互独立的 $(0,1)$ 上均匀随机变量. 定义 $N=\min\{n:X_n<X_{n-1}\}$ (首次下降的时刻). 令 $f(x)=E[N]$. (a) 对 $X_1$ 条件化, 导出 $f(x)$ 满足的积分方程; (b) 对 (a) 的方程两边求导, 得到 $f$ 的微分方程; (c) 解出 (b) 的方程; (d) 用第二种方法: 论证 $P(N>k)=\frac{(1-x)^k}{k!}$; (e) 用 (d) 求 $f(x)$.
  - **解析**:
    1. **(a) 对 $X_1$ 条件化并完全分类**: $X_1\sim\mathrm{Unif}(0,1)$, 只有两种情形:
       - $X_1<x$: 第一次就下降, $N=1$, 贡献期望 $1$;
       - $X_1=y\ge x$: 已经花掉 $1$ 步; 之后的过程以 $y$ 为新起点, 且由于 $(X_i)$ i.i.d.、$N$ 只看相邻比较, 剩余期望恰为 $f(y)$, 合计 $1+f(y)$.
       全期望 ($X_1$ 的密度为 1):
       $$f(x)=\int_0^{x}1\,dy+\int_x^{1}\bigl(1+f(y)\bigr)dy=1+\int_x^{1}f(y)\,dy .$$
       这就是自指方程: 目标量 $f$ 出现在自己右端的积分里.
    2. **(b) 求导**: 右端 $1+\int_x^1f(y)dy$ 对 $x$ 求导得 $-f(x)$ (上限为常数, 下限 $x$ 带负号), 左端为 $f'(x)$, 故
       $$f'(x)=-f(x).$$
    3. **(c) 解微分方程**: 通解 $f(x)=Ce^{-x}$. 常数由**原积分方程**定: $x=1$ 时积分 $\int_1^1=0$, 故 $f(1)=1$, 于是 $C=e$, 
       $$f(x)=e^{1-x}.$$
       (只用 $f'=-f$ 定不出 $C$; 必须回到原方程取边值 —— 这是本题最容易漏的一步.)
    4. **(d) 尾概率**: $N>k$ 意味着前 $k+1$ 个变量满足
       $$x<X_1<X_2<\cdots<X_k ,$$
       即"从 $X_1$ 起连续 $k$ 次都上升". 分解成两件独立的事: ① $X_1,\dots,X_k$ 的相对次序有 $k!$ 种等可能, 其中只有"严格递增"一种, 概率 $\frac{1}{k!}$; ② $X_1>x$ (递增则全部 $>x$) 的概率为 $(1-x)^{k}$. 相对次序与具体数值无关, 故相乘:
       $$P(N>k)=\frac{(1-x)^{k}}{k!}.$$
    5. **(e) 尾和**: $N$ 取正整数值, 故
       $$E[N]=\sum_{k\ge0}P(N>k)=\sum_{k\ge0}\frac{(1-x)^{k}}{k!}=e^{1-x},$$
       与 (c) 完全一致 ✓.
    6. **验算**: $x=1$ 时 $f=1$ (任何 $X_1<1$ 都算下降, 第一步必停) ✓; $x=0$ 时 $f=e\approx2.718$ (最差起点, 平均要 $e$ 步) ✓; $f$ 关于 $x$ 递减 ($f'=-e^{1-x}<0$) —— 起点越低越容易遇到下降, 合理 ✓.
    - 答案: $\boxed{f(x)=e^{1-x},\qquad 0<x<1}$
  - **为什么用这个技巧**: "首次下降"之后的过程与从新起点重新开始**同分布**, 所以第一步的每种结果都能把问题折算回同一个未知函数 $f$; 这条自指结构把无穷多条路径压成一个方程, 比直接枚举停时分布快得多, 而 (d) 的尾和正是它的独立校验.
- **变体**:
  - `Tut07 Q4`: 抛到"最近三次中两次正面", $E[N]=\dfrac{1/p+2-p}{1-(1-p)^2}=\dfrac{1+2p-p^2}{p^2(2-p)}$; 官方做法是**条件于首次正面的位置 $X$**, 再对第 $x+1,x+2$ 次分类, 其中 $TT$ 一类写 $x+2+E[N]$. 验算: $p=\frac12$ ⇒ $\frac{14}{3}$ (与"状态 = 最近两次"的马尔可夫链解一致, 见题集03 练习 12).
  - `Ex 3.2.7` (矿工): $ET=\frac13\bigl(3+(5+ET)+(7+ET)\bigr)\Rightarrow ET=15$; 延迟改为 $a,b$ 时 $ET=3+a+b$.
  - `Test01(sol) Q5(c)`: 线性递推版 $E[X_n^2]=\beta E[X_{n-1}^2]$ (→ A6).
  - `Tut08 Q2` 的积分上限随状态 $x$ 移动是本题特有; 若第一步只有有限多种结果, 方程退化成线性方程组, 解法相同.
  - 题集03 练习 3 / 12.
- **易错**:
  - 漏常数项 ("已经花掉的那一步"), 写成 $f(x)=\int_x^1 f(y)dy$.
  - 漏自指项: 矿工题写成 $ET=\frac13(3+5+7)$, 或 Tut07 Q4 的 $TT$ 一类只写 $x+2$.
  - 积分方程求导后忘了用**原方程**定边值 (只用 $f(1)=1$ 不够时, 要把 $x$ 代回原式).
  - 把"重启"当成"独立重来"却没说明 (需要 $X_i$ 独立 / 无记忆).
- **关联**: `§2 T5`; 首步分析的马尔可夫版 (吸收概率 / 期望吸收时间) 见 `Part04`.

### A11. 变换 I: CDF 法 / 原像法 (non-monotone transformations)

- **技巧要点**: 求 $Y=g(X)$ 的分布时先看 $g$ 是否一一: **严格单调**就用一维变量替换 $f_Y=f_X(g^{-1})\lvert(g^{-1})'\rvert$ (A12); **非一一** (平方、绝对值、$\min/\max$、二次) 只能用 CDF / 原像法 —— 写 $F_Y(y)=P(g(X)\le y)$, 把 $\{g(x)\le y\}$ 解成 $x$ 的区间**并**, 再用 $F_X$ 或 $\int f_X$ 写出来, 最后求导分片. 若题目只要 $E[g(X)]$, 直接用 LOTUS, 根本不必求密度. 判断依据是"$g$ 在每个支上单调吗", 不是"看起来像不像单调".
- **识别信号**: "find the distribution / density / c.d.f. of $Y=g(X)$", 而 $g$ **非一一**: $X^2$, $\lvert X\rvert$, $U(1-U)$, $\min,\max$, 二次函数; 或 $g$ 分段.
- **第一步**: 写 $F_Y(y)=P(g(X)\le y)$, 把 $\{g(X)\le y\}$ 翻译成关于 $X$ 的**区间或区间并** (这一步是全部难点).
- **核心步骤**:
  1. 定 $Y$ 的支撑 = $g$ 在 $X$ 支撑上的值域.
  2. 解不等式 $g(x)\le y$: 单调段直接用逆; 非单调按支讨论 ($X^2\le y\iff-\sqrt y\le X\le\sqrt y$).
  3. 用 $F_X$ 或 $\int f_X$ 写出 $F_Y(y)$.
  4. 对 $y$ 求导得 $f_Y$; **分段写**, 并在每段注明 $y$ 的范围.
  5. 验算: $\int f_Y=1$; 在 $g$ 的转折点处 $f_Y$ 可能有 $1/\sqrt{y}$ 型奇点 (可积).
- **完整例题** (`Ex 3.5.1`):
  - **题目** (原文): Let $X\sim N(0,1)$ and $Y=X^{2}$. Find $F_Y(y)$ and $f_Y(y)$.
    > 说明: 讲义 `Ex 3.5.1` 以"设定 + 推导"形式给出 (原文直接写出 $y<0$ 时 $F_Y(y)=0$); 这里把结论前的部分抄成题面.
  - **中文翻译**: 设 $X\sim N(0,1)$, 令 $Y=X^{2}$. 求 $Y$ 的分布函数 $F_Y(y)$ 与密度 $f_Y(y)$.
  - **解析**:
    1. **支撑**: $Y=X^{2}\ge0$, 故 $y<0$ 时 $F_Y(y)=0$, $f_Y(y)=0$; 只需处理 $y\ge0$.
    2. **原像**: 对 $y\ge0$,
       $$\{Y\le y\}=\{X^{2}\le y\}=\{-\sqrt y\le X\le\sqrt y\},$$
       这是两支的并 (非一一变换的典型形态); 于是
       $$F_Y(y)=P\bigl(-\sqrt y\le X\le\sqrt y\bigr)=\Phi(\sqrt y)-\Phi(-\sqrt y)=2\Phi(\sqrt y)-1,$$
       最后一步用对称性 $\Phi(-a)=1-\Phi(a)$.
    3. **求导 (链式法则, 别漏 $\frac{1}{2\sqrt y}$)**:
       $$f_Y(y)=\varphi(\sqrt y)\cdot\frac{1}{2\sqrt y}+\varphi(-\sqrt y)\cdot\frac{1}{2\sqrt y}=\frac{1}{\sqrt y}\varphi(\sqrt y)=\frac{1}{\sqrt{2\pi y}}e^{-y/2},\qquad y>0,$$
       其中两支的导数相同 (因 $\varphi$ 是偶函数), 所以是两项**相加**而不是相减.
    4. **认族**: 这正是自由度 1 的卡方分布 $\chi^{2}_1$ 的密度.
    5. **验算 (归一)**: 令 $u=\sqrt y$, $dy=2u\,du$,
       $$\int_0^\infty\frac{1}{\sqrt{2\pi y}}e^{-y/2}dy=\frac{2}{\sqrt{2\pi}}\int_0^\infty e^{-u^{2}/2}du=2\cdot\frac12=1\ ✓ .$$
    6. **边界行为**: $y\downarrow0$ 时 $f_Y(y)\sim\frac{1}{\sqrt{2\pi y}}\to\infty$ (可积奇点), 这是两支在 $0$ 处合并造成的; 不要因为密度发散就以为算错.
    - 答案: $\boxed{F_Y(y)=2\Phi(\sqrt y)-1\ (y\ge0);\qquad f_Y(y)=\dfrac{1}{\sqrt{2\pi y}}e^{-y/2}\ (y>0)}$
  - **为什么用这个技巧**: $X^{2}$ 在 $x<0$ 与 $x>0$ 上各自单调但整体非一一, 硬套单调公式只算一支、密度就少一半; 原像法把"$Y\le y$"翻译成"$X$ 落在两个区间里", 一次写对.
- **变体**:
  - `讲义 T3` (自拟): $X\sim\mathrm{Unif}[-1,1]$, $Y=X^2$ ⇒ $f_Y(y)=\frac{1}{2\sqrt y}$ on $(0,1)$ —— 与 Ex 3.5.1 对照, 同变换不同 $f_X$.
  - `PP01 Q1(d)(e)`: $X=\min(U_1,U_2)$: $F_X(s)=1-(1-s)^2$, $f_X=2(1-s)$ (补事件法).
  - `PP01 Q1(h)`: $\min/\max$ 的联合密度 —— 非一一变换的二维版 (→ A12).
  - `Test01 Q2(i)(ii)`: $X=\lvert2U-1\rvert$, $Y=U(1-U)$ (二次不等式).
  - 题集03 `P14`, `P19`, 练习 6.
- **易错**:
  - 对非单调 $g$ 硬套单调公式 (只算一支 ⇒ 密度少一半, 归一化立刻暴露).
  - 漏支: $X^2$ 有两支, 若两支的导数不同 (如 $g$ 是二次), 必须分别写再相加.
  - 忘记 $Y$ 的支撑 (如 $Y\ge0$), 把 $F_Y$ 写成对所有 $y$ 同一式子.
  - 求导时漏链式因子 $1/(2\sqrt y)$.
  - 方法选错: 只需期望却去求密度 (浪费 15 分钟), 或对多维问题套一维公式 —— 先按"$g$ 是否一一 / 维度"选路 (A12 的技巧要点给完整选择树).
- **关联**: `§1 D9`.

### A12. 变换 II: 单调公式 / 二维 Jacobian / 前推测度 (monotone, Jacobian, pushforward)

- **技巧要点**: 二维变换只有一条流水线: **反解 → 算 Jacobian → 代入密度 → 翻译支撑**; 一维单调是它的特例. Jacobian 有两条等价路线 (正向 $J_T$ 取倒数, 或逆 Jacobian 直接乘), 选计算量小的那条, 算完用另一条核对 (两者互为倒数). 支撑翻译一律用不等式逐条转换再取交集, 面积 × 密度常数必须等于 1. 前推测度 $\mu_{g(X)}=\mu_X\circ g^{-1}$ 是同一件事的测度语言, 一行到底, 不需要密度.
- **识别信号**: (i) $g$ 严格单调 (线性 / 幂 / 指数 / logit) 求密度; (ii) 给 $(U,V)=(g,h)(X,Y)$ 求**联合**密度 ("find the joint p.d.f. of $V$ and $W$"); (iii) 问"支撑 / range"; (iv) 证 $\mu_{g(X)}=\mu_X\circ g^{-1}$.
- **第一步**: **反解** $(x,y)=(a(u,v),b(u,v))$; 然后算 Jacobian —— 两条等价路线: 正向 $J_T=\det\partial(g,h)/\partial(x,y)$ 取倒数, 或逆 Jacobian $\det\partial(a,b)/\partial(u,v)$ 直接乘. 只选一条, 算完用另一条核对.
- **核心步骤**:
  1. 反解 (一维: $x=g^{-1}(y)$; 二维: 解线性 / 幂方程组).
  2. 算 $J$: 一维 $\lvert (g^{-1})'\rvert$; 二维 $\lvert J_T\rvert$ 取倒数, 或直接 $\lvert\det\partial(a,b)/\partial(u,v)\rvert$.
  3. 代密度: $f_Y(y)=f_X(g^{-1}(y))\lvert(g^{-1})'(y)\rvert$; $f_{U,V}(u,v)=f_{X,Y}(a,b)/\lvert J_T(a,b)\rvert$.
  4. **翻译支撑**: 把 $x,y$ 的不等式逐条换成 $u,v$ 的不等式, 再取交集 (不要凭"形状"猜).
  5. 验算: 支撑面积 × 密度常数 = 1; 或用正逆 Jacobian 互逆核对 (`§2 T16`).
  6. 前推测度: $\mu_{g(X)}(B)=P(g(X)\in B)=P(X\in g^{-1}(B))=\mu_X(g^{-1}(B))$ —— 一行到底, 不需要密度.
- **完整例题** (`HW04 Q1`):
  - **题目** (原文): Let $X$ and $Y$ be independent Uniform(0,1) random variables with joint probability density function
    $$f_{X,Y}(x,y)=\begin{cases}1,&0<x<1,\ 0<y<1,\\[2pt]0,&\text{otherwise.}\end{cases}$$
    Define
    $$U=XY,\qquad V=\frac XY .$$
    Find the joint probability density function $f_{U,V}(u,v)$, including its support.
  - **中文翻译**: 设 $X$ 与 $Y$ 是相互独立的 $(0,1)$ 上均匀随机变量, 联合概率密度函数为 $f_{X,Y}(x,y)=1$ ($0<x<1$, $0<y<1$), 其余为 $0$. 定义 $U=XY$, $V=\frac XY$. 求联合概率密度函数 $f_{U,V}(u,v)$, 包括其支撑.
  - **解析**:
    1. **反解**: 由 $u=xy$, $v=x/y$ 得 $uv=x^{2}$, $u/v=y^{2}$; 在 $x,y>0$ 上开方:
       $$x=\sqrt{uv},\qquad y=\sqrt{u/v}.$$
    2. **正向 Jacobian**:
       $$J_T=\det\begin{pmatrix}\partial u/\partial x&\partial u/\partial y\\ \partial v/\partial x&\partial v/\partial y\end{pmatrix}=\det\begin{pmatrix}y&x\\ 1/y&-x/y^{2}\end{pmatrix}=y\cdot\Bigl(-\frac{x}{y^{2}}\Bigr)-x\cdot\frac1y=-\frac{2x}{y}=-2v,$$
       故 $\lvert J_T\rvert=2v$, 逆变换的因子是 $\dfrac{1}{2v}$.
    3. **支撑翻译** (把四条不等式逐条换成 $u,v$, 再取交集):
       - $x>0\iff uv>0\iff u>0,\ v>0$ (因 $u,v$ 同号且 $x^{2}=uv>0$);
       - $x<1\iff uv<1\iff v<\dfrac1u$;
       - $y>0\iff u/v>0\iff u>0$ (已含);
       - $y<1\iff \dfrac uv<1\iff v>u$ (因 $v>0$).
       合并 (并用 $u=xy<1$ 自动成立): 
       $$0<u<1,\qquad u<v<\frac1u .$$
       (等价写法 $0<u<\min\{v,\,1/v\}$; 与官方答案一致.)
    4. **代密度**: 支撑上 $f_{X,Y}\equiv1$, 故
       $$f_{U,V}(u,v)=\frac{1}{2v},\qquad 0<u<1,\ u<v<\frac1u,$$
       其余处为 $0$.
    5. **验算一 (总积分为 1, 即"面积 × 密度"的连续版)**:
       $$\int_0^1\!\!\int_u^{1/u}\frac{1}{2v}\,dv\,du=\int_0^1\frac12\Bigl(\ln\frac1u-\ln u\Bigr)du=\int_0^1\Bigl(-\ln u\Bigr)du=1\ ✓ .$$
    6. **验算二 (正逆互逆, `§2 T16`)**: 逆映射 $x=\sqrt{uv}$, $y=\sqrt{u/v}$ 的 Jacobian 为
       $$\det\begin{pmatrix}\dfrac{\sqrt v}{2\sqrt u}&\dfrac{\sqrt u}{2\sqrt v}\\[8pt]\dfrac{1}{2\sqrt{uv}}&-\dfrac{\sqrt u}{2v^{3/2}}\end{pmatrix}=-\frac{1}{4v}-\frac{1}{4v}=-\frac{1}{2v},$$
       绝对值 $\dfrac{1}{2v}=\dfrac{1}{\lvert J_T\rvert}$ ✓, 与 `§2 T16` 的互逆关系一致.
    - 答案: $\boxed{f_{U,V}(u,v)=\dfrac{1}{2v}\ \text{当}\ 0<u<1,\ u<v<\dfrac1u;\qquad 0\ \text{其余}}$
  - **为什么用这个技巧**: 本题唯一难点是支撑 —— 单位正方形被 $u=xy$, $v=x/y$ 映成一条弯曲的"带", 不是矩形; 只要坚持把四条不等式逐条翻译再取交集, 就不会写出 $0<u,v<1$ 这种错答案, 而 Jacobian 只是机械的 $2\times2$ 行列式.
- **变体**:
  - `Ex 3.5.3`: 和差 $Y_1=X_1+X_2$, $Y_2=X_1-X_2$: $\lvert J_T\rvert=2$, $f_{Y_1,Y_2}=\frac12f_{X_1,X_2}\bigl(\frac{y_1+y_2}{2},\frac{y_1-y_2}{2}\bigr)$.
  - `Ex 3.5.4`: 两个独立 $N(0,1)$ 的和差 ⇒ 独立 $N(0,2)$ (密度分解 + 联合正态零相关两条路).
  - `Ex 3.5.6`: 均匀正方形 → 菱形, 密度常数 $\frac12$, 支撑 $0\le y_1+y_2\le2$, $0\le y_1-y_2\le2$ (面积 2 × $\frac12$ = 1).
  - `Rem 3.5.5`: $Z=rO X$ ($O$ 正交): Jacobian $r^2$ (逆 $1/r^2$), 范数不变 ⇒ 仍是独立 $N(0,r^2)$.
  - `PP04 Q2(c)`: $V=XY$, $W=X/Y$ 的联合密度 (可不写支撑) —— 与 HW04 Q1 同型, $f_{X,Y}=6x^2y$.
  - `PP01 Q1(h)`: $\min/\max$ 的二对一映射: 两支各 $\lvert\det\rvert=1$, 相加得 $f=2$.
  - 题集03 练习 8 / 13, `P15`–`P19`.
- **易错**:
  - 用了正向 $J_T$ 却**没取倒数** (答案差常数因子); 或既取倒数又乘逆 Jacobian (差平方).
  - 支撑翻译错: 把菱形写成矩形; 忘记 $u,v$ 的正负; 忘记"翻转"($g$ 递减时区间反向).
  - 变换非全局一一却不分片 (二维要和"每个 $(u,v)$ 有几个原像").
  - 一维时漏绝对值 (减函数直接得负密度).
  - 写完不核对: 用正逆 Jacobian 互逆、支撑面积 × 密度 = 1、或令某个变量退化看是否回到一维结果 —— 这三条 30 秒自检能抓住绝大多数因子错误.
- **关联**: `§1 D10, D11`, `§2 T14–T17`; 前推测度的测度论背景 `[拓展]`.

### A13. 秘书 / 最佳奖品 (secretary, best-prize problem)

- **技巧要点**: $n$ 个对象按随机顺序逐个到达、只能接受一个、拒绝不可召回、要最大化"选中最佳"的概率时, 条件变量是**最佳对象的真实位置 $I$**: 位置均匀, 于是 $P(B)=\sum_iP(I=i)P(B\mid I=i)$. 成功条件要翻译成"前 $i-1$ 个中的最优者落在前 $k$ 个"这种**相对次序**事件 (概率 $\frac{k}{i-1}$), 不是"连续 $i-1$ 次都落进前 $k$". 最后对 $k/n$ 做积分近似求最优, 并用小 $n$ 枚举验算.
- **识别信号**: $n$ 个对象按**均匀随机顺序**逐个到来, 只能接受一个, 拒绝后不可召回; 目标是最大化"选中全局最佳"的概率; 常见问法: "find the optimal strategy", "the probability of choosing the best prize", "as $n\to\infty$".
- **第一步**: 定义事件 $B=\{\text{选中最佳}\}$, $I=$ 最佳对象的真实位置; **条件于 $I$**. 策略形状固定: 先拒绝前 $k$ 个, 之后接受第一个优于前 $k$ 个的.
- **核心步骤**:
  1. 位置均匀: $P(I=i)=1/n$.
  2. $i\le k$: 最佳被扔进拒绝区, $P(B\mid I=i)=0$.
  3. $i>k$: 成功 $\iff$ 前 $i-1$ 个里的最优者落在前 $k$ 个位置; 由对称性, 该最优者的位置在 $1,\dots,i-1$ 上均匀, 概率 $\frac{k}{i-1}$.
  4. 全概率: $P_k(B)=\sum_{i=k+1}^{n}\frac1n\cdot\frac{k}{i-1}=\frac{k}{n}\sum_{j=k}^{n-1}\frac1j$.
  5. 渐近: $\sum_{j=k}^{n-1}\frac1j\approx\ln\frac nk$; 令 $x=k/n$, $f(x)=x\ln\frac1x$, $f'(x)=-\ln x-1=0\Rightarrow x=e^{-1}$; $f(e^{-1})=e^{-1}$, 故 $k\approx n/e$, 成功率 $\approx1/e\approx0.368$.
  6. 验算: $k=n$ 时公式给 0 (全部拒绝) ✓; $k$ 增大时成功率单峰.
- **完整例题** (`Lec Ch3 §3.4`, 原文未编号):
  - **题目** (原文): Suppose $n$ distinct prizes are presented one at a time in uniformly random order. Only one prize may be accepted, and a rejected prize cannot be recalled. Consider the strategy: 1. Reject the first $k$ prizes. 2. Afterward, accept the first prize that is better than all of the first $k$ prizes. Let $B$ be the event that this strategy selects the overall best prize, and let $I$ be the true position of the best prize. Find $P_k(B)$, and find the $k$ that maximizes it as $n\to\infty$.
    > 说明: 讲义 §3.4 以"设定 + 推导"形式给出, 没有 `Example` 编号; 题面抄自原文, 最后一句(求 $P_k(B)$ 与渐近最优 $k$)是本节的推导目标.
  - **中文翻译**: 设有 $n$ 个互不相同的奖品, 按均匀随机的顺序逐个呈现. 只能接受一个奖品, 且被拒绝的奖品不可召回. 考虑策略: 1. 拒绝前 $k$ 个奖品; 2. 此后接受第一个优于前 $k$ 个的奖品. 令 $B$ 为该策略选中全局最佳奖品的事件, $I$ 为最佳奖品的真实位置. 求 $P_k(B)$, 以及 $n\to\infty$ 时使概率最大的 $k$.
  - **解析**:
    1. **位置均匀**: 顺序均匀随机 ⇒ 最佳奖品的位置 $I$ 在 $\{1,\dots,n\}$ 上均匀:
       $$P(I=i)=\frac1n,\qquad i=1,\dots,n .$$
    2. **$i\le k$ 必败**: 最佳奖品落在"拒绝区"被扔掉, 故 $P(B\mid I=i)=0$.
    3. **$i>k$ 时的成功条件**: 策略在第 $i$ 个到达时会接受它 $\iff$ 第 $k+1,\dots,i-1$ 个之中没有"优于前 $k$ 个"的奖品. 这等价于: 前 $i-1$ 个里的**最优者落在前 $k$ 个位置** (若它在第 $j$ 位且 $k<j<i$, 策略早在 $j$ 就接受了, 必失败; 若它在前 $k$ 位, 则第 $k+1$ 到 $i-1$ 位都劣于它, 故都不被接受). 由对称性, 前 $i-1$ 个中每个位置"是其中最优者"等可能, 故
       $$P(B\mid I=i)=\frac{k}{i-1}.$$
       (注意不是 $(k/n)^{i-1}$ —— 只需要"最大者在拒绝区", 不需要每个都落进去.)
    4. **对 $I$ 用全概率**:
       $$P_k(B)=\sum_{i=k+1}^{n}\frac1n\cdot\frac{k}{i-1}=\frac kn\sum_{i=k+1}^{n}\frac1{i-1}=\frac kn\sum_{j=k}^{n-1}\frac1j .$$
    5. **渐近 ($n$ 大, $k=xn$)**: 调和和被积分逼近,
       $$\sum_{j=k}^{n-1}\frac1j\approx\int_k^{n}\frac{dt}{t}=\ln\frac nk,$$
       故 $P_k(B)\approx\dfrac kn\ln\dfrac nk=x\ln\dfrac1x=:f(x)$.
    6. **最优化**: $f'(x)=-\ln x-1=0\Rightarrow x=e^{-1}$; $f''(x)=-\dfrac1x<0$, 故为最大值, $f(e^{-1})=e^{-1}$. 于是
       $$k^{\ast}\approx\frac ne,\qquad P_{k^{\ast}}(B)\approx\frac1e\approx0.368 .$$
    7. **小 $n$ 不能直接套渐近** ($n=4$): $k=1$ 得 $P=\frac14\bigl(1+\frac12+\frac13\bigr)=\frac{11}{24}\approx0.458$; $k=2$ 得 $\frac12\bigl(\frac12+\frac13\bigr)=\frac{5}{12}\approx0.417$; $k=3$ 得 $\frac34\cdot\frac13=\frac14$; 故 $k=1$ 最优 (渐近 $n/e\approx1.47$ 也指向 $k=1$, 方向一致).
    8. **验算**: $k=n$ 时和式为空 (下限 $n$ 大于上限 $n-1$), 公式给 $0$ (全部拒绝, 必败) ✓; $P_k(B)$ 关于 $k$ 单峰, $k\approx n/e$ 处取最大 ✓; $P\le1$ ✓.
    - 答案: $\boxed{P_k(B)=\dfrac kn\sum_{j=k}^{n-1}\dfrac1j\approx\dfrac kn\ln\dfrac nk,\qquad k^{\ast}\approx\dfrac ne,\quad P_{k^{\ast}}(B)\approx\dfrac1e}$
  - **为什么用这个技巧**: 直接对"策略是否成功"求概率要处理全部到达序列; 条件于最佳位置 $I$ 之后, 成功与否只取决于前 $i-1$ 个的**相对次序**, 与具体数值无关, 于是 $\frac{k}{i-1}$ 一行写出, 剩下只有调和级数与一个一维最优化.
- **变体**:
  - 题集03 练习 5: 同一题的背诵版.
  - `Tut08 Q3(a)` (coupon 末张对称): "最后一张是 $1..k$ 型之一, 由对称性各 $1/k$" —— **同一种对称性论证**, 只是对象从"位置"换成"类型" (主文档 cross-ref Part02 §2.5.6).
  - `Tut07 Q4` 的官方解也用"位置 + 条件于首次成功"的分解 (→ A10).
- **易错**:
  - 把 $P(B\mid I=i)$ 写成 $(k/n)^{i-1}$ (误以为"连续 $i-1$ 个都落在前 $k$"); 正确事件只是"前 $i-1$ 个的**最大者**落在前 $k$ 位".
  - 求和下界: $\sum_{i=k+1}^{n}\frac{1}{i-1}=\sum_{j=k}^{n-1}\frac1j$ (不是 $\sum_{j=k+1}^{n}$).
  - 求导符号: $f(x)=x\ln(1/x)$ ⇒ $f'=-\ln x-1$, 零点 $x=e^{-1}$ (写成 $x=e$ 就错).
  - 忘写"$n$ 大"这一前提; 小 $n$ 需枚举.
- **关联**: `§2 T18`.

### A14. 条件于零概率事件 (conditioning on a null event)

- **技巧要点**: 题面要 $P(Y\in A\mid X=s)$ 而 $(X,Y)$ 联合连续时, $P(X=s)=0$, 比值 $0/0$ 无定义, 必须改走**条件密度**: 先算 $f_{X,Y}$ 与 $f_X(s)$, 再 $f_{Y\mid X}(y\mid s)=\frac{f_{X,Y}(s,y)}{f_X(s)}$, 最后对 $A$ 积分; 若题目要求"证明合法性", 就走短区间极限 $P(Y\in A\mid s\le X<s+h)\to$ 同一比值. 三个要点: 积分区域 $A$ 可以依赖 $s$; 条件密度可以 $>1$; 若条件事件**有正概率** (如离散 $X$), 要用 Bayes 而不是密度比.
- **识别信号**: $\mathbb{P}(Y\in A\mid X=s)$ 而 $(X,Y)$ 联合连续 (或题目只说"given that $X=x$"却没给条件分布); 题面常带 "$0<s<t<1$" 之类的范围; 也可能问"条件 c.d.f.".
- **第一步**: **明确写出 $\mathbb{P}(X=s)=0$**, 所以 $\mathbb{P}(Y\in A\mid X=s)$ 不能按 $\frac{P(A\cap\{X=s\})}{P(X=s)}$ 算; 改走两条合法路线之一.
- **核心步骤**:
  1. 路线一 (密度比, 推荐): 先求 $f_{X,Y}$ 与 $f_X$, 写 $f_{Y\mid X}(y\mid s)=\frac{f_{X,Y}(s,y)}{f_X(s)}$, 再 $P(Y\in A\mid X=s)=\int_A f_{Y\mid X}(y\mid s)dy$.
  2. 路线二 (极限定义, 可当证明): 对 $h>0$ 算
     $$P(Y\in A\mid s\le X<s+h)=\frac{\int_s^{s+h}\!\!\int_A f_{X,Y}}{\int_s^{s+h}f_X}\xrightarrow[h\downarrow0]{}\frac{\int_A f_{X,Y}(s,y)dy}{f_X(s)} .$$
  3. 检查条件事件与 $A$ 的相对位置 (例如 $t\le s$ 时 $A\cap$ 支撑为空, 条件概率为 0).
  4. 验算: 令 $A=\mathbb{R}$ 应得 1; 对 $s$ 积分再加权应回到无条件概率.
- **完整例题** (`PP01 Q1(f)`, 2019-12-09, 3%):
  - **题目** (原文): Let $U_1$ and $U_2$ be two independent uniform random variables in $(0,1)$. Denote
    $$X=\min(U_1,U_2)\quad\text{and}\quad Y=\max(U_1,U_2).$$
    Let $0<s<t<1$. (f) (3%) What is $\mathbb{P}(Y<t\mid X=s)$?
    > 题面校正: 卷面 OCR 把 $\mathbb{P}$ 读作 `JP>`, 竖线读作 `l` / `1`, $0,1$ 读作 `O,l`; 上式已按 p.2 的 220 dpi 渲染图逐符号校正.
  - **中文翻译**: 设 $U_1$ 与 $U_2$ 是 $(0,1)$ 上两个独立均匀随机变量. 记 $X=\min(U_1,U_2)$, $Y=\max(U_1,U_2)$. 设 $0<s<t<1$. (f) (3%) 求 $\mathbb{P}(Y<t\mid X=s)$.
  - **解析**:
    1. **指出困难**: $(X,Y)$ 联合连续, 故 $P(X=s)=0$; 条件概率不能按 $\frac{P(Y<t,\ X=s)}{P(X=s)}$ 算 (那是 $\frac00$), 必须走条件密度.
    2. **联合密度** (本卷 (h) 的结论, 也可直接算): 映射 $(u_1,u_2)\mapsto(\min,\max)$ 是二对一的, 单位正方形被"对折"到三角形 $T=\{0<x<y<1\}$ 上 (面积 $\frac12$), 总质量 1 铺在面积 $\frac12$ 上, 故
       $$f_{X,Y}(x,y)=2,\qquad 0<x<y<1 .$$
    3. **边缘** (本卷 (e) 的结论): 固定 $x\in(0,1)$, $y$ 从 $x$ 到 $1$,
       $$f_X(x)=\int_x^1 2\,dy=2(1-x)>0 .$$
    4. **条件密度** (相除, 并重写支撑):
       $$f_{Y\mid X}(y\mid s)=\frac{f_{X,Y}(s,y)}{f_X(s)}=\frac{2}{2(1-s)}=\frac{1}{1-s},\qquad s<y<1,$$
       即 $Y\mid X=s\sim\mathrm{Unif}(s,1)$.
    5. **积分** ($t>s$, 故 $[s,t]$ 落在支撑内):
       $$\mathbb{P}(Y<t\mid X=s)=\int_s^{t}\frac{1}{1-s}\,dy=\frac{t-s}{1-s}.$$
    6. **验算一 (短区间极限, 不用 (h))**: 令 $E_h=\{s\le X<s+h,\ Y<t\}$. 在单位正方形里, $X\ge s$ 要求两个坐标都 $\ge s$, $Y<t$ 要求两个坐标都 $<t$, 故 $E_h$ 是 $[s,t)^{2}$ 去掉 $[s+h,t)^{2}$:
       $$P(E_h)=(t-s)^{2}-(t-s-h)^{2}=2h(t-s)-h^{2};$$
       又 $P(s\le X<s+h)=P(X\ge s)-P(X\ge s+h)=(1-s)^{2}-(1-s-h)^{2}=2h(1-s)-h^{2}$. 相除并令 $h\downarrow0$:
       $$\frac{2h(t-s)-h^{2}}{2h(1-s)-h^{2}}\longrightarrow\frac{t-s}{1-s}\ ✓ .$$
    7. **边界与合理性**: $t\le s$ 时 $\{Y<t\}\cap\{X=s\}$ 在支撑内为空 (因 $Y>X=s$), 条件概率为 $0$, 而公式在 $t=s$ 时也给 $0$ ✓; $t\to1$ 时公式给 $1$ ✓; $f_{Y\mid X}=\frac{1}{1-s}$ 在 $s\to1$ 时 $>1$, 再次说明"条件密度不是概率".
    - 答案: $\boxed{\mathbb{P}(Y<t\mid X=s)=\dfrac{t-s}{1-s}}$
  - **为什么用这个技巧**: 条件事件 $\{X=s\}$ 概率为零, 但并不"不可条件化" —— 把条件换成密度比 (或等价的短区间极限), 一维积分立刻给出答案; 硬套 $P(A\cap B)/P(B)$ 只会得到 $\frac00$.
- **变体**:
  - `HW03 Q3(iii)`: $P(X^2+Y^2\le1\mid X=x)$, 集合 $A$ **依赖 $x$**: $x\le1/\sqrt2$ 时为 1, 否则 $\frac{\sqrt{1-x^2}}{x}$ —— 这是"条件概率的积分区域随 $x$ 变"的标准例.
  - `PP04 Q4(b)`: 求 $Y\mid X=1$ 的条件 c.d.f.; 这里 $\{X=1\}$ 有**正概率**, 用 Bayes 而非密度比: $f_{Y\mid X=1}(y)=\frac{e^{-y}\lambda e^{-\lambda y}}{\lambda/(\lambda+1)}=(\lambda+1)e^{-(\lambda+1)y}$, 即 $\mathrm{Exp}(\lambda+1)$ —— 与 A14 的零概率情形对照着记.
  - `PP03 Q1(a)`: 条件密度在 $f_Y(y)>0$ 处直接相除 —— 同样是零概率条件, 但题面已给 $y>0$, 不必再写极限.
  - 题集03 `P8`: 密度比公式的自洽性证明 (→ P4).
- **易错**:
  - 直接写 $\frac{P(Y<t,\,X=s)}{P(X=s)}$ 得 $0/0$; 或把 $\mathbb{P}(X=s)$ 当 $f_X(s)$ 的代数值.
  - 忘记 $A$ 可能依赖 $s$ (圆盘 / 区间端点随 $s$ 动).
  - 把条件密度当概率: $f_{Y\mid X}$ 可以 $>1$ (如 $\frac{1}{1-s}$ 当 $s$ 接近 1).
  - 分不清"零概率条件"(用密度) 与"正概率条件"(用 Bayes), 如 PP04 Q4(b).
- **关联**: `§1 D5`; 严格的测度论版本 (正则条件分布) 标 `[拓展]`.

## 2. 证明 archetypes

> 本章讲义给了完整证明的: `Prop 3.1.2` (独立 ⇒ 条件 = 边缘)、`Prop 3.2.4` (均方预测)、`Thm 3.2.6` (全期望, 离散版)、`Prop 3.2.8` (随机和期望)、`Prop 3.5.2` (单调变换)、§3.5.3 (二维 Jacobian, 检验函数法)、`Prop 3.3.4` (二元正态条件律). 条件方差 / 全方差 / 随机和方差 / 正交刻画这四条在教材里没有独立编号, 但 Tut08 Q1、HW03 Q5、Tut07 Q1 明确要求, 属**必考**证明 (知识点文档标 `(自拟)`).

### P1. 条件期望的基本性质与全期望定律 (basic properties and the tower property)

- **陈述**: 设 $X,Y,Z$ 为离散随机变量 (连续版把 $\sum$ 换成 $\int$), 相关期望存在, $a,b\in\mathbb{R}$. 则
  (i) $E[aY+bZ\mid X]=aE[Y\mid X]+bE[Z\mid X]$;
  (ii) $X\perp\!\!\!\perp Y\Rightarrow E[Y\mid X]=EY$;
  (iii) $E[X\mid X]=X$;
  (iv) $EY=E\bigl[E[Y\mid X]\bigr]=\sum_x E[Y\mid X=x]\,p_X(x)$.
- **证明思路**: **先固定 $x$ 逐点验证, 再把 $x$ 换成 $X$**. 固定 $x$ (只需 $p_X(x)>0$) 后, $P(\cdot\mid X=x)$ 是一个普通概率 (Ch1 `Prop 1.2.2`), 所以 Ch1–Ch2 的期望性质可以逐条搬用; 唯一多出来的一步是"对 $x$ 加权求和"回到无条件期望.
- **关键步骤**:
  1. (i) 写 $E[aY+bZ\mid X=x]=\sum_{y,z}(ay+bz)P(Y=y,Z=z\mid X=x)$, 拆成两个和; 每个和用 $\sum_{z}P(Y=y,Z=z\mid X=x)=P(Y=y\mid X=x)$ 边缘化.
  2. (ii) 用 `Prop 3.1.2`: $P(Y=y\mid X=x)=P(Y=y)$ (这一步**只能**用独立, 不相关不够), 于是 $\sum_y yP(Y=y\mid X=x)=EY$ 与 $x$ 无关.
  3. (iii) 在 $\sum_{x'}x'P(X=x'\mid X=x)$ 中只有 $x'=x$ 一项非零 ($P(X=x\mid X=x)=1$), 得 $x$; 随机化得 $E[X\mid X]=X$.
  4. (iv) 用 $p_{X,Y}(x,y)=P(Y=y\mid X=x)p_X(x)$:
     $$\sum_x E[Y\mid X=x]p_X(x)=\sum_x\sum_y y\,P(Y=y\mid X=x)p_X(x)=\sum_y y\sum_x p_{X,Y}(x,y)=\sum_y y\,p_Y(y)=EY .$$
     交换求和合法性由绝对可积保证.
  5. 连续版: 把 (iv) 的求和换成 $\int E[Y\mid X=x]f_X(x)dx$, 用 $f_{Y\mid X}f_X=f_{X,Y}$ 与联合 LOTUS (cross-ref `Part02`).
  6. 说明"逐点成立 ⇒ 随机变量成立": 每个 $x$ 上两边的数相等, 故作为 $X$ 的函数 (随机变量) 相等.
- **考法**:
  - `Quiz2 Q1(a)–(d)` (20 分) 的题面就是这四条 ("Let $X,Y,Z$ be discrete random variables. Prove ..."), 四条全考, 且 (d) 的 hint 要求写清 $\psi(X)$ 的角色.
  - `Tut07 Q2(a)(b)`: 只要 (i) 与 (ii), 官方解答就是"逐点验证 + 边缘化".
  - 反向使用: 由 $E[Y\mid X]=EY$ **不能**推独立 (T2 易错), 判断题常在这里设陷阱.
- **易错**:
  - (ii) 用"不相关"代替"独立"; 用 $E[XY]=EX\,EY$ 代替条件分布分解.
  - (iii) 把 $E[X\mid X]$ 写成 $EX$.
  - (iv) 忘记"对 $x$ 加权"这一步, 直接写 $E[E[Y\mid X]]=E[Y\mid X]$; 或写成 $E[E[Y\mid X]\mid Y]$.
  - 只证离散不证连续 (题目若只说 "random variables", 交离散版时加一句"连续版同法, 求和换积分").
- **来源**: `Thm 3.2.6`, `Def 3.2.1`/`3.2.2`, `Prop 3.1.2`; 题集03 `P3`/`P6`/`P9`.

### P2. 条件方差与全方差公式 (conditional variance and the law of total variance)

- **陈述**: 设 $\mathrm{Var}(S)<\infty$, 定义 $\mathrm{Var}(S\mid N)=E\bigl[(S-E[S\mid N])^2\mid N\bigr]$. 则
  $$\mathrm{Var}(S)=E\bigl[\mathrm{Var}(S\mid N)\bigr]+\mathrm{Var}\bigl(E[S\mid N]\bigr).$$
- **证明思路**: 先把 $\mathrm{Var}(S\mid N)$ 化成"二阶矩减一阶矩平方", 这一步的关键是**提出已知量** ($E[S\mid N]$ 是 $N$ 的函数, 在给定 $N$ 的条件期望里是常数); 然后两项相加, 中间项 $E[(E[S\mid N])^2]$ 恰好相消.
- **关键步骤**:
  1. 展开: $\mathrm{Var}(S\mid N)=E[S^2\mid N]-2E\bigl[S\,E[S\mid N]\mid N\bigr]+E\bigl[(E[S\mid N])^2\mid N\bigr]$.
  2. 中间项: $E\bigl[S\,E[S\mid N]\mid N\bigr]=E[S\mid N]\cdot E[S\mid N]=(E[S\mid N])^2$ (用 pull-out, `知识点 §2 T7`); 末项同理 $=(E[S\mid N])^2$. 故
     $$\mathrm{Var}(S\mid N)=E[S^2\mid N]-(E[S\mid N])^2 .$$
  3. 取期望: $E[\mathrm{Var}(S\mid N)]=E[S^2]-E[(E[S\mid N])^2]$ (对 $E[S^2\mid N]$ 用全期望).
  4. 第二项: $\mathrm{Var}(E[S\mid N])=E[(E[S\mid N])^2]-\bigl(E[E[S\mid N]]\bigr)^2=E[(E[S\mid N])^2]-(ES)^2$ (再用一次全期望).
  5. 相加: $E[S^2]-(ES)^2=\mathrm{Var}(S)$. $\blacksquare$
  6. 说明两项含义: 第一项 = **层内方差**的平均, 第二项 = **层间**方差; 两者都非负, 故 $\mathrm{Var}(S)\ge E[\mathrm{Var}(S\mid N)]$.
- **考法**:
  - `Tut08 Q1(a)`: 原文就是这条证明 (给了条件方差的定义作提示).
  - 计算型应用: `Test01(sol) Q4(b)` (全方差算 $7/144$)、`Test01(sol) Q5(c)` (条件方差递推)、`Test01(sol) Q6(c)` (混合泊松 $15.24$)、`Test02 Q2(b)` (随机和方差).
  - 也可能反过来问: "show that $\mathrm{Var}(S)\ge E[\mathrm{Var}(S\mid N)]$" (一行: 第二项非负).
- **易错**:
  - 第 2 步不会提 $E[S\mid N]$, 把它当随机变量留在里面, 导致多出一项.
  - 把 $E[(E[S\mid N])^2]$ 与 $(E[E[S\mid N]])^2$ 混 (前者是二阶矩, 后者是 $(ES)^2$).
  - 漏写假设 $\mathrm{Var}(S)<\infty$ (否则两项可能无穷).
- **来源**: `Tut08 Q1(a)`; 题集03 `P20`.

### P3. 随机和与复合和的矩 (moments of random sums)

- **陈述**: 设 $X_1,X_2,\dots$ i.i.d., $N$ 为非负整值且 $N\perp\!\!\!\perp\{X_i\}$, $S=\sum_{i=1}^{N}X_i$ ($S_0=0$). 则
  (i) $E[S]=EN\cdot EX_1$ (需 $EN<\infty$, $E\lvert X_1\rvert<\infty$);
  (ii) $\mathrm{Var}(S)=EN\,\mathrm{Var}(X_1)+\mathrm{Var}(N)(EX_1)^2$ (再加 $\mathrm{Var}(N)<\infty$, $EX_1^2<\infty$);
  (iii) 若 $N\sim\mathrm{Poisson}(\lambda)$, 则对任意使期望存在的 $g$: $E[Ng(N)]=\lambda E[g(N+1)]$, 且 $E[Sg(S)]=\lambda E\bigl[X_0\,g(X_0+S)\bigr]$ ($X_0$ 与 $S$ 独立, $X_0\overset{d}{=}X_1$).
- **证明思路**: 一切都是"**先条件于 $N$, 再用全期望 / 全方差**". 条件于 $N=n$ 后, $S$ 是**固定个数**的独立和, 均值和方差都能直接写; 变回随机变量时把 $n$ 换成 $N$; 最后套 P1(iv) / P2.
- **关键步骤**:
  1. (i) $E[S\mid N=n]=E\bigl[\sum_{i=1}^{n}X_i\bigr]=nEX_1$ (用 $N\perp\!\!\!\perp\{X_i\}$ 把条件去掉), 故 $E[S\mid N]=N\,EX_1$; 全期望得 $EN\cdot EX_1$.
  2. (ii) $\mathrm{Var}(S\mid N=n)=n\mathrm{Var}(X_1)$ (独立和方差可加), 故 $\mathrm{Var}(S\mid N)=N\mathrm{Var}(X_1)$; 套 P2:
     $$\mathrm{Var}(S)=E[N\mathrm{Var}(X_1)]+\mathrm{Var}(N\,EX_1)=EN\,\mathrm{Var}(X_1)+(EX_1)^2\mathrm{Var}(N).$$
  3. (iii) 第一式 (官方写法, 纯级数重指标): $E[Ng(N)]=\sum_{k\ge0}kg(k)\frac{\lambda^ke^{-\lambda}}{k!}=\lambda\sum_{k\ge1}g(k)\frac{\lambda^{k-1}e^{-\lambda}}{(k-1)!}=\lambda\sum_{k'\ge0}g(k'+1)\frac{\lambda^{k'}e^{-\lambda}}{k'!}$; $k=0$ 项为零, 换指标 $k'=k-1$ 即得 $\lambda E[g(N+1)]$.
  4. (iii) 第二式: 先条件于 $N$ 并把 $Sg(S)$ 写成 $\sum_{r=1}^{N}X_rg(S)$; 由 i.i.d., 给定 $N$ 时每一项的条件期望相同, 故 $E[Sg(S)\mid N]=N\,h(N)$, 其中 $h(n)=E[X_1g(\sum_{r=1}^{n}X_r)]$.
  5. 对 $N$ 用 (iii) 的第一式: $E[Sg(S)]=E[Nh(N)]=\lambda E[h(N+1)]=\lambda E\bigl[X_1g\bigl(\textstyle\sum_{r=1}^{N+1}X_r\bigr)\bigr]$; 把 $\sum_{r=1}^{N+1}X_r$ 拆成 $X_1+\sum_{r=2}^{N+1}X_r$, 后者与 $S$ 同分布且与 $X_1$ 独立, 改写为 $\lambda E[X_0g(X_0+S)]$.
  6. 验算: 取 $g\equiv1$ 得 (i); 取 $X_i\equiv1$ 得 $S=N$ 的平凡恒等式; 取 $N\sim\mathrm{Poisson}(\lambda)$ 且 $EX_1=\mu,\mathrm{Var}(X_1)=\sigma^2$, (ii) 化为 $\lambda(\sigma^2+\mu^2)=\lambda E[X_1^2]$ (讲义 T1).
- **考法**:
  - `Tut08 Q1(b)`: (ii) 的原题 ("Find $\mathrm{Var}(S)$ in terms of $E[N]$ and $\mathrm{Var}(N)$").
  - `HW03 Q4(a)`: (iii) 第一式的原题 (逐项重指标).
  - `HW03 Q4(b)`: (iii) 第二式, 分 4 行给分 (条件于 $N$ → 用 i.i.d. → Poisson 恒等式 → 换 $X_0$).
  - `Test02(sol) Q2(a)(b)`: (i)(ii) 的数值应用 ($8$ 与 $24$).
  - `Prop 3.2.8`: (i) 的教材版.
- **易错**:
  - 漏 $N\perp\!\!\!\perp\{X_i\}$: 若 $N$ 是停时 (如"首次超过阈值"), $E[S]\ne EN\,EX_1$.
  - (iii) 第二式里把下标写错 ($\sum_{r=1}^{N}$ 与 $\sum_{r=1}^{N+1}$ 混), 或忘记"$X_0$ 独立于 $S$".
  - 只证 $EN<\infty$ 就套方差公式 (还需 $EX_1^2<\infty$, $\mathrm{Var}(N)<\infty$).
  - (iii) 第一式漏掉 $k=0$ 项为零的说明 (形式上级数从 $k=1$ 起).
- **来源**: `Prop 3.2.8`, `Tut08 Q1(b)`, `HW03 Q4(a)(b)`; 题集03 `P7`, `P21`.

### P4. 条件密度比公式 (the density-ratio formula)

- **陈述**: 设 $(X,Y)$ 联合连续, 密度 $f_{X,Y}$, 边缘 $f_X$. 对满足 $f_X(x)>0$ 的 $x$, 定义
  $$f_{Y\mid X}(y\mid x):=\frac{f_{X,Y}(x,y)}{f_X(x)}.$$
  则 (i) $f_{Y\mid X}(\cdot\mid x)$ 是非负、积分为 1 的密度; (ii) 对任意 Borel 集 $A$,
  $$P(Y\in A\mid X=x)=\int_A f_{Y\mid X}(y\mid x)\,dy;$$
  (iii) 特别地 $F_{Y\mid X}(y\mid x)=\int_{-\infty}^{y}f_{Y\mid X}(v\mid x)dv$, 且 $P(X=x)=0$ 不构成障碍.
- **证明思路**: 零概率事件不能直接相除, 所以走"**短区间条件化 + 取极限**". 短区间 $[s,s+h)$ 有正概率, 其条件分布是良定义的; 令 $h\downarrow0$ 时, 分子分母都 $\approx h\times(\text{密度})$, $h$ 相消, 极限就是密度比. 再用"非负 + 归一"确认极限确实是密度.
- **关键步骤**:
  1. 对 $h>0$ 写 $P(Y\in A\mid s\le X<s+h)=\dfrac{\int_s^{s+h}\!\!\int_A f_{X,Y}(x,y)\,dy\,dx}{\int_s^{s+h}f_X(x)\,dx}$.
  2. 分子 $\approx h\int_A f_{X,Y}(s,y)dy$, 分母 $\approx h f_X(s)$ (用 $f_X$ 与 $x\mapsto\int_A f_{X,Y}(x,y)dy$ 在 $s$ 处的连续性; 严格版用积分中值定理).
  3. 令 $h\downarrow0$: 比值 $\to \dfrac{\int_A f_{X,Y}(s,y)dy}{f_X(s)}=\int_A f_{Y\mid X}(y\mid s)dy$ (要求 $f_X(s)>0$).
  4. 合法性: $f_{Y\mid X}\ge0$; 取 $A=\mathbb{R}$ 得 $\int f_{Y\mid X}(y\mid s)dy=f_X(s)/f_X(s)=1$, 故它是密度.
  5. 自洽性: 取 $A=(-\infty,y]$ 得条件 CDF; 再把 $\int P(Y\in A\mid X=x)f_X(x)dx$ 用 Fubini 还原成 $P(Y\in A)$, 与全概率一致 (这就是 P1(iv) 的连续版).
  6. 说明"版本"问题: $f_X(x)=0$ 的点上条件律可任取, 因这些点概率为 0, 不影响任何积分 `[拓展]`.
- **考法**:
  - `PP01 Q1(f)` 的 Method 2 就是这条证明的具体化 ($A=(0,t)$, 硬算 $2h(t-s)-h^2$ 与 $2h(1-s)-h^2$ 的比值).
  - 也可能直接问 "justify that $f_{Y\mid X}=f_{X,Y}/f_X$ is a density" (归一 + 非负两行).
  - `HW03 Q3(iii)` 用它的积分形式 ($A$ 依赖 $x$).
- **易错**:
  - 直接写 $\frac{P(Y\in A,\,X=x)}{P(X=x)}$ 得 $0/0$.
  - 忘记条件 $f_X(x)>0$ (在 $f_X=0$ 处密度比无意义).
  - 极限过程中漏掉"分子分母同阶 $h$"的论证, 直接宣称"显然".
  - 把条件密度当概率: 它可以大于 1.
- **来源**: `Def 3.3.1`, 讲义 §3.3.1 的动机段; 题集03 `P8`; `PP01 Q1(f)`.

### P5. 均方预测与正交性 (mean-square prediction and orthogonality)

- **陈述**: 设 $EY^2<\infty$, $m(X)=E[Y\mid X]$. 则
  (i) 对任意平方可积的 $h$: $E\bigl[(Y-h(X))^2\bigr]=E\bigl[(Y-m(X))^2\bigr]+E\bigl[(m(X)-h(X))^2\bigr]$, 故 $h=m$ 唯一 (a.s.) 最小化均方误差;
  (ii) **正交性**: 对任意有界 Borel $g$, $E\bigl[(Y-m(X))g(X)\bigr]=0$;
  (iii) **刻画** (HW03 Q5): 若 $\psi(X)$ 可积且对一切 $g$ 有 $E[\psi(X)g(X)]=E[Yg(X)]$, 则 $\psi(X)=m(X)$ a.s.;
  (iv) 推论: $\mathrm{Cov}(X,Y)=\mathrm{Cov}(X,m(X))$; 若 $m(X)=a+bX$ 且 $\mathrm{Var}(X)>0$, 则 $b=\mathrm{Cov}(X,Y)/\mathrm{Var}(X)$, $a=EY-bEX$.
- **证明思路**: (i)(ii) 都是"**展开 + 交叉项为零**"; 交叉项为零的理由只有一句: 给定 $X$ 时 $m(X)-h(X)$ 与 $g(X)$ 都是常数, 可以提出条件期望, 而 $E[Y-m(X)\mid X]=0$. (iii) 是 (ii) 的逆: 用 $g=\operatorname{sign}(\psi(X)-m(X))$ 把 $L^1$ 范数挤成 0.
- **关键步骤**:
  1. (i) 展开: $Y-h=(Y-m)+(m-h)$; 平方后期望为三项, 中间项
     $$2E\bigl[(Y-m(X))(m(X)-h(X))\bigr]=2E\bigl[(m(X)-h(X))\,E[Y-m(X)\mid X]\bigr]=0 .$$
  2. 于是 $E[(Y-h)^2]=E[(Y-m)^2]+E[(m-h)^2]\ge E[(Y-m)^2]$, 等号 $\iff E[(m-h)^2]=0\iff h=m$ a.s.
  3. (ii) $E[(Y-m(X))g(X)]=E\bigl[g(X)E[Y-m(X)\mid X]\bigr]=E[g(X)\cdot0]=0$ (先对 $X$ 取条件, 提出 $g(X)$).
  4. (iii) 令 $g=\operatorname{sign}(\psi(X)-m(X))$ (有界). 由 (ii) $E[(Y-m)g]=0$; 由题设 $E[(Y-\psi)g]=0$; 相减: $E[(\psi-m)g]=E\lvert\psi-m\rvert=0$, 故 $\psi=m$ a.s.
  5. (iv) $\mathrm{Cov}(X,Y)=E[XY]-EX\,EY=E[X\,m(X)]-EX\,E[m(X)]=\mathrm{Cov}(X,m(X))$; 线性时 $\mathrm{Cov}(X,a+bX)=b\mathrm{Var}(X)$.
  6. 官方版 (HW03 Q5) 的等价写法: 离散时把 $E[\psi(X)g(X)]$ 写成 $\sum_x\sum_y yP(Y=y\mid X=x)g(x)p_X(x)$, 再用 $P(Y=y\mid X=x)p_X(x)=P(X=x,Y=y)$ 重组, 得 $E[Yg(X)]$; 连续时把 $f_{Y\mid X}f_X=f_{X,Y}$ 代回双重积分. 两条路都要会 (考试若说 "for any function $g$", 官方那种"直接验证"更稳).
- **考法**:
  - `HW03 Q5` 原题 (最可能直接考): "Show that $\psi(X)=E(Y\mid X)$ satisfies $E(\psi(X)g(X))=E(Yg(X))$."
  - `Tut07 Q1(a)(b)`: (iv) 的原题.
  - `Prop 3.2.4`: (i) 的教材版; 若问 "best predictor", 答 $E[Y\mid X]$ 并给出分解.
  - 也可能问 "is $E[Y\mid X]$ the unique minimizer?" —— 要答 "a.s. 唯一", 并说明为什么不是"逐点唯一".
- **易错**:
  - 交叉项里把 $m(X)-h(X)$ 提出条件期望时没说明"给定 $X$ 是常数".
  - 忘记 $EY^2<\infty$ (否则分解式各项可能无穷, 比较无意义).
  - (iii) 里用 $g=\psi-m$ (无界) 代替 sign 函数, 逻辑上要先证可积性.
  - 把 (ii) 的"正交"误当"独立": 正交只说明不相关型的一阶条件, 不说明 $Y-m(X)$ 与 $X$ 独立.
- **来源**: `Prop 3.2.4`, `HW03 Q5`, `Tut07 Q1`; 题集03 `P5`; cheatsheet "条件期望的正交性 (自拟)".

### P6. 变换公式: 一维单调 / 二维 Jacobian / 前推测度 (change of variables)

- **陈述**: (i) 若 $Y=g(X)$, $g$ 在 $X$ 的支撑上严格单调可微, 则 $f_Y(y)=f_X\bigl(g^{-1}(y)\bigr)\bigl\lvert\frac{d}{dy}g^{-1}(y)\bigr\rvert$ (值域外为 0). (ii) 若 $(U,V)=(g,h)(X,Y)$ 在相关区域一一、偏导连续、$J_T\ne0$, 逆为 $(a,b)$, 则
  $$f_{U,V}(u,v)=f_{X,Y}\bigl(a(u,v),b(u,v)\bigr)\Bigl\lvert\det\frac{\partial(a,b)}{\partial(u,v)}\Bigr\rvert=\frac{f_{X,Y}(a,b)}{\lvert J_T(a,b)\rvert}.$$
  (iii) 对 Borel $B$: $\mu_{g(X)}(B)=\mu_X\bigl(g^{-1}(B)\bigr)$, 即 $\mu_{g(X)}=\mu_X\circ g^{-1}$.
- **证明思路**: 三条都是"**把对 $Y$ 的问题翻译回对 $X$ 的问题**". 一维从 CDF 出发 ($\{g(X)\le y\}$ 解成 $X$ 的区间, 再求导); 二维用"检验函数 + 多变量换元" (对一切 $\varphi$ 验证 $\int\varphi f_{U,V}=\int\varphi\,f_{X,Y}\lvert\det\rvert$); pushforward 只需按定义代一次.
- **关键步骤**:
  1. 一维增: $g(X)\le y\iff X\le g^{-1}(y)$, 故 $F_Y(y)=F_X(g^{-1}(y))$, 链式法则给 $f_Y=f_X(g^{-1})(g^{-1})'$ (导数 $>0$).
  2. 一维减: $g(X)\le y\iff X\ge g^{-1}(y)$, 故 $F_Y(y)=1-F_X(g^{-1}(y))+P(X=g^{-1}(y))$; 求导 (末项 a.e. 导数为 0) 得 $-f_X(g^{-1})(g^{-1})'$, 此时 $(g^{-1})'<0$; 两情形合并即得绝对值公式.
  3. 二维: 对可积 $\varphi$ 写 $E[\varphi(U,V)]=\iint\varphi(g(x,y),h(x,y))f_{X,Y}(x,y)dxdy$; 换元 $dxdy=\lvert\det\partial(a,b)/\partial(u,v)\rvert dudv$ (多变量换元公式).
  4. 得 $E[\varphi(U,V)]=\iint\varphi(u,v)\bigl[f_{X,Y}(a,b)\lvert\det\partial(a,b)/\partial(u,v)\rvert\bigr]dudv$ 对一切 $\varphi$ 成立, 故方括号即 $f_{U,V}$ (密度由积分唯一确定).
  5. 正逆互逆: 逆映射的 Jacobi 矩阵是原矩阵之逆, $\det(A^{-1})=1/\det A$, 故 $\lvert\det\partial(a,b)/\partial(u,v)\rvert=1/\lvert J_T\rvert$ —— 这解释了 (ii) 中两个式子的等价.
  6. pushforward: $\mu_{g(X)}(B)=P(g(X)\in B)=P(X\in g^{-1}(B))=\mu_X(g^{-1}(B))$.
- **考法**:
  - `Ex 3.5.3` / `Ex 3.5.6` / `Rem 3.5.5`: 讲义给的完整推导, 可作为 (ii) 的模板.
  - `Prop 3.5.2`: (i) 的教材版 (增 / 减两情形都写了).
  - 证明型提问: "derive the density of $g(X)$ for strictly monotone $g$"; "prove $\mu_{g(X)}=\mu_X\circ g^{-1}$" (一行).
  - 计算型: `HW04 Q1`, `PP04 Q2(c)`, `PP01 Q1(h)` (非一一, 要分片相加 —— 这是本 P 的边界, 见 A11 / A12).
- **易错**:
  - 一维漏绝对值 (减函数时得到负密度).
  - 二维只写 $\lvert J_T\rvert$ 不取倒数, 或既取倒数又乘逆 Jacobian.
  - 用 (ii) 时没验证一一性; 非一一时必须分片, 每片换元后**相加** (PP01 Q1(h) 两支各 1, 和为 2).
  - 换元后忘记翻译支撑; 忘记 $J_T\ne0$ 的前提.
- **来源**: `Prop 3.5.2`, `§3.5.3`, `§3.5.4`, `Rem 3.5.5`; 题集03 `P15`–`P19`.

### P7. 二元正态: 配方与正交化 (bivariate normal: completing the square and orthogonalization)

- **陈述**: 设 $(X,Y)$ 为标准形二元正态
  $$f_{X,Y}(x,y)=\frac{1}{2\pi\sqrt{1-\rho^{2}}}\exp\Bigl\{-\frac{x^{2}-2\rho xy+y^{2}}{2(1-\rho^{2})}\Bigr\},\qquad\lvert\rho\rvert<1 .$$
  则 (i) $X,Y\sim N(0,1)$; (ii) $Y\mid(X=x)\sim N(\rho x,1-\rho^{2})$; (iii) $Z:=\dfrac{Y-\rho X}{\sqrt{1-\rho^{2}}}$ 与 $X$ 独立, 且 $Z\sim N(0,1)$.
- **证明思路**: 全部靠一个配方
  $$x^{2}-2\rho xy+y^{2}=(y-\rho x)^{2}+x^{2}(1-\rho^{2}),$$
  它把联合密度**分解成"$X$ 的边缘 $\times$ 给定 $X$ 的条件核"**; 要证独立, 再做一次线性变换把条件核变成标准正态核, 联合密度变成两个标准正态密度之积.
- **关键步骤**:
  1. 配方: 指数写成 $-\dfrac{(y-\rho x)^{2}}{2(1-\rho^{2})}-\dfrac{x^{2}}{2}$.
  2. 分解: $f_{X,Y}=\dfrac{1}{\sqrt{2\pi}}e^{-x^{2}/2}\cdot\dfrac{1}{\sqrt{2\pi(1-\rho^{2})}}\exp\Bigl(-\dfrac{(y-\rho x)^{2}}{2(1-\rho^{2})}\Bigr)$; 第一个因子积分为 1, 故 $X\sim N(0,1)$, 第二个因子就是 $f_{Y\mid X}$.
  3. 读出 (ii): 核的形状是 $N(\rho x,1-\rho^{2})$.
  4. (iii) 法一 (条件律): 给定 $X=x$, $Z=\frac{Y-\rho x}{\sqrt{1-\rho^{2}}}$ 是 $N(\rho x,1-\rho^{2})$ 的标准化, 故 $Z\mid X=x\sim N(0,1)$; 条件律不依赖 $x$, 由 `Prop 3.1.2` 的反向使用得 $Z\perp\!\!\!\perp X$.
  5. (iii) 法二 (Jacobian): 变换 $(x,y)\mapsto(x,z)$, $y=\rho x+z\sqrt{1-\rho^{2}}$; $\lvert\det\partial(x,z)/\partial(x,y)\rvert=1/\sqrt{1-\rho^{2}}$, 故 $dxdy=\sqrt{1-\rho^{2}}\,dxdz$. 又
     $$x^{2}-2\rho xy+y^{2}=(1-\rho^{2})(x^{2}+z^{2}),$$
     于是 $f_{X,Z}(x,z)=\frac{1}{2\pi\sqrt{1-\rho^{2}}}e^{-(x^{2}+z^{2})/2}\sqrt{1-\rho^{2}}=\frac{1}{2\pi}e^{-x^{2}/2}e^{-z^{2}/2}$ —— 两个标准正态密度之积, 故独立且各 $N(0,1)$.
  6. 一般参数版本: 令 $u=(x-\mu_X)/\sigma_X$, $v=(y-\mu_Y)/\sigma_Y$ 回到标准形, 得
     $$X\mid(Y=y)\sim N\Bigl(\mu_X+\rho\frac{\sigma_X}{\sigma_Y}(y-\mu_Y),\ \sigma_X^{2}(1-\rho^{2})\Bigr),$$
     且条件方差与 $y$ 无关 (同方差).
- **考法**:
  - `Quiz2 Q3(a)(b)` (10 分): (ii) + (iii), 原文要求 "Compute the conditional p.d.f." 与 "Show that $X$ and $Z$ are independent $N(0,1)$".
  - `Prop 3.3.4`: (ii) 的一般参数版; 讲义给了配方证明.
  - 变体问法: "show that $X$ and $Y-\rho X$ are independent normal" (同一变换, 不除以 $\sqrt{1-\rho^{2}}$ 则方差为 $1-\rho^{2}$).
  - 判断题: "$\rho=0\iff$ independent" —— 只在二元正态族内成立, 要写清.
- **易错**:
  - 配方漏掉 $1-\rho^{2}$ 或把 $\rho$ 与 $\rho^{2}$ 混.
  - Jacobian 写成 $1$ (漏 $\sqrt{1-\rho^{2}}$), 导致密度积不出 1.
  - 忘记说明"联合密度分解为两个标准正态密度之积 ⇒ 独立"这一步; 只算 $\mathrm{Cov}=0$ 不够 (一般分布下零相关不蕴含独立, Ch2 `Ex 2.6.6`).
  - 把标准化后的 $Z$ 方差写成 $1-\rho^{2}$ (除以 $\sqrt{1-\rho^{2}}$ 后才是 1).
- **来源**: `Prop 3.3.4`, `Def 3.3.3`, `Rem 3.5.5`; 题集03 `P11`, `P12`; `Quiz2 Q3`.

---

## 3. 自检清单

### 3.1 最容易失分的 10 个点

| # | 陷阱 | 正确做法 | 出处 |
|---|---|---|---|
| 1 | 把 $E[Y\mid X]$ 当数 | 它是 $m(X)$; 只有 $E[Y\mid X=x]$ 是数 | A3, P1 |
| 2 | 连续情形写 $P(Y\le y,X=x)/P(X=x)$ | 分母为 0; 用密度比或 $h\downarrow0$ 极限 | A14, P4 |
| 3 | 条件密度漏支撑 / 边缘积分限不随 $x$ 变 | 先写联合支撑, 固定 $x$ 后重写 $y$ 的范围 | A2 |
| 4 | 全方差漏一项 | $E[\mathrm{Var}]+ \mathrm{Var}(E[\cdot\mid\cdot])$ 两项都要 | A6, P2 |
| 5 | 随机和方差漏 $\mathrm{Var}(N)(EX_1)^2$ | 两项: $EN\,\mathrm{Var}(X_1)+\mathrm{Var}(N)(EX_1)^2$ | A7, P3 |
| 6 | 单调变换漏绝对值 | $f_Y=f_X(g^{-1})\lvert(g^{-1})'\rvert$ | A11, P6 |
| 7 | 非单调变换硬套单调公式 | 平方 / $\min,\max$ 用原像法或分片 | A11 |
| 8 | Jacobian 正逆混用 / 不取倒数 | 正向 $J_T$ 取 $1/\lvert J_T\rvert$, 或逆 Jacobian 直接乘 | A12, P6 |
| 9 | 二元正态条件方差写成 $\sigma^2(1-\rho)$ | 是 $\sigma^2(1-\rho^{2})$; 均值斜率 $\rho\sigma_Y/\sigma_X$ 别倒 | A9, P7 |
| 10 | 最佳奖品 $P(B\mid I=i)$ 写错 | 是 $k/(i-1)$, 不是 $(k/n)^{i-1}$ | A13 |

补充两条概念性陷阱: (a) "条件期望等于常数" ≠ 独立 (A3); (b) "不相关" ≠ 独立, 除非在二元正态族内 (A9).

### 3.2 考前自检

- [ ] 能默写 A1–A2 的四条定义式 (条件 PMF / 条件 PDF / 条件 CDF / 条件期望), 并说清 $E[Y\mid X]$ 与 $E[Y\mid X=x]$ 的区别.
- [ ] 能在 15 分钟内完整做完一道"联合密度 → 两个边缘 → 两个条件密度 → 两个条件期望"(A2 + A3, 2021 Q1 型).
- [ ] 能不看笔记写出 P1 的四条性质证明 (含连续版的说明), 以及 P2 的两项相消过程.
- [ ] 能默写全期望 / 全方差 / 随机和期望 / 随机和方差四个公式及其**全部**适用条件.
- [ ] 能写 P5 的两条 (分解 + 正交), 并说明 $h=m$ 的等号是 a.s. 唯一.
- [ ] 能复述 P7 的配方与两种独立化证法 (条件律法 / Jacobian 法).
- [ ] 能独立做 `HW04 Q1` (反解 → $J_T=-2v$ → 支撑 $u<v<1/u$ → 密度 $1/(2v)$), 并用面积 / 积分验算.
- [ ] 能在 10 分钟内写完 A13 的六步, 并说清小 $n$ 需枚举.
- [ ] 知道 Ch5 的泊松内容 `[范围外]`, 不把时间花在 `Test02 Q2(e)(f)` 的复合分布递推上.
- [ ] 每算完一个条件分布 / 条件期望都做一次验算 (积分为 1; 取期望回原值).

---

## 附录 A: 源题索引

**登记规则**: 每道 Ch3 课程源题至少一行; 同一题的不同小问若落在不同 archetype, 拆行登记. `cross-ref` 表示主要解法在别的 Part, 本文只索引; `range-out` 只用于 Ch5. 讲义自拟拓展 (T1–T4) 单列并标 `(自拟)`; `HW03 Q3` 不在本轮任务清单内, 但 知识点文档 §4.2 已登记且是 A2/A14 的标准例, 故补登并注明.

### A.1 讲义 slides (`Lec/Lec03 … Ch03 讲义.md`)

| 来源 | 题号 | 主题 | archetype | 备注 |
|---|---|---|---|---|
| Lec Ch3 | `Ex 3.1.3` | 两独立 Poisson 条件于和 ⇒ 二项 | A1 | A1 完整例题 |
| Lec Ch3 | `Ex 3.2.3` | 泊松例再访: $E[X\mid X+Y]$ | A3 | 数 → 随机变量 |
| Lec Ch3 | `Ex 3.2.5` | 骰子与奇偶信息: 列表法 + 常数预测 | A3, A8 | A3 完整例题 |
| Lec Ch3 | `Ex 3.2.7` | 矿工问题: 自指方程 $ET=15$ | A10 | 变体 |
| Lec Ch3 | `Ex 3.5.1` | $Y=X^2\sim\chi^2_1$ (原像法) | A11 | A11 完整例题 |
| Lec Ch3 | `Ex 3.5.3` | 和差变换 (逆变换 + $\lvert J_T\rvert=2$) | A12 | 二维变换母题 |
| Lec Ch3 | `Ex 3.5.4` | 两独立正态的和差独立, $N(0,2)$ | A12 | 独立性 cross-ref Part02 |
| Lec Ch3 | `Ex 3.5.6` | 均匀正方形 → 菱形 (支撑翻译) | A12 | 变体 |
| Lec Ch3 | `Rem 3.5.5` | 标准高斯向量的正交变换 | A12, P6 | 变体 |
| Lec Ch3 | §3.4 (原文未编号) | 最佳奖品 $P_k(B)$; $k\approx n/e$ | A13 | A13 完整例题 |
| 讲义 §拓展练习 | `T1` (自拟) | Poisson 随机和方差 $\lambda E[X_1^2]$ | A7, A6 | 自拟 |
| 讲义 §拓展练习 | `T2` (自拟) | 三角形条件密度 $f_{Y\mid X}=1/(1-x)$ | A2 | 自拟 |
| 讲义 §拓展练习 | `T3` (自拟) | 非单调: $\mathrm{Unif}(-1,1)$ 的平方 | A11 | 自拟 |
| 讲义 §拓展练习 | `T4` (自拟) | 二元正态条件矩 ($E[X\mid Y=3]=2$) | A9 | 自拟 |

### A.2 Tutorials

| 来源 | 题号 | 主题 | archetype | 备注 |
|---|---|---|---|---|
| Tut07 | Q1(a) | $\mathrm{Cov}(X,Y)=\mathrm{Cov}(X,E[Y\mid X])$ | P5 | 正交 / 协方差恒等式 |
| Tut07 | Q1(b) | 线性条件均值的斜率 $b=\mathrm{Cov}/\mathrm{Var}$ | P5, A8 | |
| Tut07 | Q2(a) | 条件期望线性性 | P1 | 官方逐点验证 |
| Tut07 | Q2(b) | 独立 ⇒ $E[Y\mid X]=EY$ | P1 | |
| Tut07 | Q3 | 独立 Poisson 之和为 Poisson | — | cross-ref `Part02` (MGF / 卷积) |
| Tut07 | Q4 | 最近三掷两正: $E[N]=\dfrac{1+2p-p^2}{p^2(2-p)}$ | A10, A4 | 官方条件于首次正面位置 |
| Tut08 | Q1(a) | 条件方差定义 + 全方差 | P2 | P2 完整例题 |
| Tut08 | Q1(b) | 随机和方差 $\sigma^2EN+\mu^2\mathrm{Var}(N)$ | P3, A7 | |
| Tut08 | Q2(a) | 积分方程 $f(x)=1+\int_x^1 f(y)dy$ | A10 | A10 完整例题 |
| Tut08 | Q2(b) | 求导得 $f'=-f$ | A10 | |
| Tut08 | Q2(c) | $f(1)=1$ 定边值, $f=e^{1-x}$ | A10 | |
| Tut08 | Q2(d) | $P(N>k)=(1-x)^k/k!$ | A10 | 对称性 + 独立 |
| Tut08 | Q2(e) | 尾和 $E[N]=\sum_{k\ge0}P(N>k)$ | A10 | |
| Tut08 | Q3(a)–(c) | coupon: 末张对称 / singleton 期望 | — | cross-ref `Part02` §2.5.6 |

### A.3 Homework

| 来源 | 题号 | 主题 | archetype | 备注 |
|---|---|---|---|---|
| HW03 | Q3(i) | 三角形 $f=1/x$: $f_X=1$ | A2 | 补登 (任务清单外) |
| HW03 | Q3(ii) | $f_{Y\mid X}(y\mid x)=1/x$ (条件均匀) | A2 | |
| HW03 | Q3(iii) | $P(X^2+Y^2\le1\mid X=x)$ 分两段 | A14 | 积分区域随 $x$ 变 |
| HW03 | Q3(iv) | $P(X^2+Y^2\le1)=\ln(\sqrt2+1)$ | A4 | 全期望 |
| HW03 | Q4(a) | $E[Ng(N)]=\lambda E[g(N+1)]$ | P3 | 级数重指标 |
| HW03 | Q4(b) | $E[Sg(S)]=\lambda E[X_0g(X_0+S)]$ | P3, A7 | 复合和 / size-bias |
| HW03 | Q5 | $\psi(X)=E[Y\mid X]$ 由 $E[\psi g]=E[Yg]$ 刻画 | P5 | P5 完整例题 |
| HW04 | Q1 | $U=XY$, $V=X/Y$: 联合密度 + 支撑 | A12 | A12 完整例题 |

### A.4 Tests / Quiz

| 来源 | 题号 | 主题 | archetype | 备注 |
|---|---|---|---|---|
| Test01(sol) | Q4(a) | 条件均匀 ⇒ $EX=1/4$ | A4 | A4 完整例题 |
| Test01(sol) | Q4(b) | $\mathrm{Var}(X)=7/144$ | A6 | A6 完整例题 |
| Test01(sol) | Q5(a) | 读出 $E[X_n\mid X_{n-1}]$, $\mathrm{Var}(X_n\mid X_{n-1})$ | A3 | |
| Test01(sol) | Q5(b) | $E[X_n]=0$ (全期望) | A4 | |
| Test01(sol) | Q5(c) | $\mathrm{Var}(X_n)=\beta^n x_0^2$ (二阶矩递推) | A6, A10 | |
| Test02(sol) | Q2(a) | $E[S]=EN\,EY_1=8$ | A7 | A7 完整例题 |
| Test02(sol) | Q2(b) | $\mathrm{Var}(S)=24$ | A7 | |
| Test02(sol) | Q2(c)(d) | $P(S=0)=e^{-4}$, $P(S=1)=2e^{-4}$ | A5 | 小 $k$ 直接枚举 |
| Test02(sol) | Q2(e)(f) | $P(S=2)$, $P(S=4)$: 复合 Poisson 递推 | — | range-out (Ch5) |
| Test02.heic | Q1(a) | $E[aY+bZ\mid X]=aE[Y\mid X]+bE[Z\mid X]$ | P1 | |
| Test02.heic | Q1(b) | 独立 ⇒ $E[Y\mid X]=EY$ | P1 | |
| Test02.heic | Q1(c) | $E[X\mid X]=X$ | P1 | |
| Test02.heic | Q1(d) | 全期望 $EY=E[E[Y\mid X]]$ | P1 | P1 完整例题 |
| Test02.heic | Q2(a)(b) | Markov 性质推广到子集条件 / 两步行 | — | cross-ref `Part04` |
| Test02.heic | Q3(a) | 条件密度 $Y\mid X=x\sim N(\rho x,1-\rho^2)$ | A9 | A9 完整例题 |
| Test02.heic | Q3(b) | $X\perp\!\!\!\perp Z$, $Z=(Y-\rho X)/\sqrt{1-\rho^2}$ | P7 | P7 完整例题 |
| Quiz2 (2026-11-11) | 整卷 | scope Ch2 §2.6–Ch3; 与 Test02.heic Q1/Q3 + Test02(sol) Q2 + Test01(sol) Q4/Q5/Q6 同源 | P1, A9, P7, A7, A4, A6 | 同源, 不重复计数 |

### A.5 计数汇总

| 类别 | 题数 | 小问数 | 备注 |
|---|---|---|---|
| slides `Ex 3.x` + `Rem 3.5.5` + §3.4 | 10 | 17 | 8 个 Example + 1 个 Remark + 1 个正文应用 |
| 讲义 §拓展练习 `T1`–`T4` (自拟) | 4 | 7 | 计入合计; 若只统计教材题, 扣除后为 27 题 / 61 问 |
| Tut07–Tut08 | 7 | 16 | Tut07 4 题 6 问 + Tut08 3 题 10 问 |
| HW03 (Q3–Q5) + HW04 (Q1) | 4 | 9 | HW03 Q3 补登 |
| Test01(sol) + Test02(sol) + Test02.heic | 6 | 19 | Test01 2 题 5 问 + Test02 1 题 6 问 + Test02.heic 3 题 8 问 |
| **合计** | **31** | **68** | 不含 Quiz2 (同源) 与 past papers |

> 口径说明: 31 道中 3 道 (`Tut07 Q3`, `Tut08 Q3`, `Test02.heic Q2`) 是 cross-ref 到 Part02 / Part04, 不在本文求解; 真正 Ch3 题为 28 道. 另有 Test02 Q2(e)(f) 2 小问标 `range-out` (Ch5).

> 计数口径: "题数"按大题计; "小问数"按可独立作答的最小问计, 与 §A.1–§A.4 逐行可核对. 其中 `cross-ref` 3 题 (Tut07 Q3, Tut08 Q3, Test02.heic Q2), `range-out` 2 小问 (Test02 Q2(e)(f), Ch5).

---

## 附录 B: 技巧覆盖表

> 知识点文档原 `## 3. 技巧` 的 K1–K12 已整节删除, 全部改写为本文 §1 的 A1–A14, 每个 A 配一道完整例题. 「变体数」= 该 A 的 `- **变体**:` 下的条目数 (同一 bullet 里并列的多个 source ID 记 1); 一个 K 映射到多个 A 时按 A 顺序列出.
>
> 合并规则: K 的「什么时候用 + 怎么做」压进 A 的 `技巧要点`; K 的「例子」题号并入 A 的 `变体`; K 的「易错」并入 A 的 `易错` (去重). K12「用全期望 / 边缘化验算」没有独立 A —— 三条自检 (取期望回到 $EY$、条件密度积分为 1、联合密度二重积分为 1) 分别写进 A4 与 A8 的 `技巧要点` 与 `易错`.

| 原技巧 | 现 A | 完整例题 | 变体数 | 状态 |
|---|---|---|---|---|
| K1 选对条件变量 | A5, A13 | A5 `PP02 Q3(b)`; A13 `Lec Ch3 §3.4` | 6 / 3 | covered |
| K2 三件套: 全期望 / 全概率 / 全方差 | A4, A5, A6 | A4 `Test01(sol) Q4(a)`; A6 `Test01(sol) Q4(b)` | 8 / 5 | covered |
| K3 自指方程 | A10 | `Tut08 Q2(a)–(e)` | 5 | covered |
| K4 提出已知量 + 正交性 | A8 | `PP04 Q3(b)` | 5 | covered |
| K5 条件密度三步 | A1, A2, A14 | A1 `Ex 3.1.3`; A2 `PP02 Q1(a)–(c)`; A14 `PP01 Q1(f)` | 5 / 7 / 4 | covered |
| K6 支撑翻译 | A2, A12 | A2 `PP02 Q1(a)–(c)`; A12 `HW04 Q1` | 7 / 7 | covered |
| K7 变换方法选择树 | A11, A12 | A11 `Ex 3.5.1`; A12 `HW04 Q1` | 5 / 7 | covered |
| K8 Jacobian 因子核对 | A12 | `HW04 Q1` | 7 | covered |
| K9 配方与标准化 | A9 | `Quiz2 Q3(a)` | 5 | covered |
| K10 指示变量与列表法 | A3 | `Ex 3.2.5` | 8 | covered |
| K11 随机和: 先条件于个数 | A7 | `Test02(sol) Q2(a)(b)` | 6 | covered |
| K12 用全期望 / 边缘化验算 | A4, A8 (合并, 不新增 A) | A4 `Test01(sol) Q4(a)`; A8 `PP04 Q3(b)` | — | merged (合并进 A4/A8) |

**读法**: 12 个原技巧 → 14 个 A, 是多对多的映射. 最常考的三条是 K5 → A1/A2/A14 (条件律三步)、K2 → A4/A5/A6 (分层求矩)、K7 → A11/A12 (变换选路); 考场若只记得一个动作, 记 K5 的"支撑 → 边缘 → 相除", 它覆盖 Ch3 最多的小问. K12 不单独占 A, 而是作为"算完必做"的验算步骤挂在 A4 / A8, 因为它不是一种解题方法, 而是一道检查工序.

---

## 附录 C: past paper 对应 (Ch3 部分)

> 本表的题面依据 `exam-review/exambase_158694.pdf` (2019) / `163277` (2021) / `164537` (2022) / `165797` (2023). 四份卷的完整解答见 [PP01 2019-12-09 Final 中文解析](<PP01 2019-12-09 Final 中文解析.md>)、[PP02 2021-12-09 Final 中文解析](<PP02 2021-12-09 Final 中文解析.md>)、[PP03 2022-12-15 Final 中文解析](<PP03 2022-12-15 Final 中文解析.md>)、[PP04 2023-12-11 Final 中文解析](<PP04 2023-12-11 Final 中文解析.md>); 本表只登记题面与 archetype. 题面已按 PDF 逐题核对 (PP04 Q3 的密度经 170 dpi 渲染确认为 $\frac{2}{5}(x^3y+2x)$; PP04 Q2(c) 确认为 $W=X/Y$); 两处 OCR 陷阱已在 PP03/PP04 文档的校正表中记录 —— **PP03 Q2(c) 是 $E[Y_1\mid Y_2>0]$, 卷面无平方** (600 dpi 复核); 知识点文档 §4.1 的索引已按卷面写作 $Y_2>0$, 两处一致, 以卷面为准.

| 试卷 | 题号 | 分值 | 考点 | archetype | 备注 |
|---|---|---|---|---|---|
| PP01 2019-12-09 | Q1(f) | 3% | 条件于零概率事件: $P(Y<t\mid X=s)=\frac{t-s}{1-s}$ | A14 | A14 完整例题 |
| PP01 2019-12-09 | Q1(h) | 5% | $\min/\max$ 的二对一变换, $f_{X,Y}=2$ | A12, A11 | 分片相加 |
| PP02 2021-12-09 | Q1(a)–(d) | 15% | $f=x(y-x)e^{-y}$: 两边缘 + 两条件密度 + 两条件期望 | A2 → A3 | A2 完整例题 (独立解答) |
| PP02 2021-12-09 | Q3(a)–(d) | 10% | Bernoulli 混合: 固定 $p$ / 随机 $p\sim\mathrm{Unif}$ | A1, A5 | A5 完整例题 |
| PP03 2022-12-15 | Q1(a)(b) | 10% | $f=\frac18(y^2-x^2)e^{-y}$: $f_{X\mid Y}$ 与 $E[X\mid Y]=0$ | A2, A3 | 对称性 |
| PP03 2022-12-15 | Q2(a)–(c) | 10% | 多项分布: $E[Y_1]$, $E[Y_1\mid Y_2=0]$, $E[Y_1\mid Y_2>0]$ | A3, A4 | 条件化降维; (c) 卷面无平方 |
| PP03 2022-12-15 | Q3 | 10% | 条件于 $U\sim\mathrm{Unif}(0,1)$ 的二项 ⇒ $P(X=i)=\frac{1}{n+1}$ | A5 | Beta 积分 |
| PP04 2023-12-11 | Q2(c) | (Q2 共 11 分) | $V=XY$, $W=X/Y$ 的联合密度 (可不写支撑) | A12 | 同 HW04 Q1 |
| PP04 2023-12-11 | Q3(a)(b) | 10% | $E[Y\mid X]$; 用性质 (不积分) 算 $E[Y(X^2+2)]$ | A2 → A8 | A8 完整例题 |
| PP04 2023-12-11 | Q4(a)(b) | 12% | $X\sim B(1,e^{-Y})$: PMF + $Y\mid X=1$ 的条件 CDF | A5, A14 | 正概率 vs 零概率 |

**范围外题** (保留题号与一句考点, 不展开; 均为 Ch5):

| 试卷 | 题号 | 考点 | 原因 |
|---|---|---|---|
| PP02 2021-12-09 | Q7, Q8 | 双服务器排队 / 水库降雨 (Poisson 过程) | Ch5 `[范围外]` |
| PP03 2022-12-15 | Q5 | 泊松到达条件于 $N(1)=2$ 的次序统计量 | Ch5 `[范围外]` |
| PP04 2023-12-11 | Q6 | 两种鸟的 Poisson 过程 / 条件二项 | Ch5 `[范围外]` |

**与 知识点文档的一致性**: 本表与 知识点 §4.1 的映射一致 (PP01 Q1(f)(h), PP02 Q1/Q3, PP03 Q1/Q2/Q3, PP04 Q2(c)/Q3/Q4); 分值取自各卷题面. PP01 的 (f)(h) 分值 (3% / 5%) 取自该卷题面.

---

## 附录 D: 覆盖对照 (source → 本文小节)

| source | item | doc section | status |
|---|---|---|---|
| `Lec/Lec03 … Ch03 讲义.md` | `Def 3.1.1` / `Prop 3.1.2` | A1, P1 | covered |
| 同上 | `Ex 3.1.3` | A1 | covered |
| 同上 | `Def 3.2.1` / `Def 3.2.2` / 一般事件 $E[Y\mid A]$ | A3, A4 | covered |
| 同上 | `Ex 3.2.3` | A3 | covered |
| 同上 | §3.2.2 常值预测 + `Prop 3.2.4` | A8, P5 | covered |
| 同上 | `Ex 3.2.5` | A3 | covered |
| 同上 | `Thm 3.2.6` | P1, A4 | covered |
| 同上 | `Ex 3.2.7` | A10 | covered |
| 同上 | `Prop 3.2.8` | A7, P3 | covered |
| 同上 | `Def 3.3.1` / 短区间极限 | A2, A14, P4 | covered |
| 同上 | `Def 3.3.2` / 连续全期望 / 条件化算方差 | A3, A4, A6 | covered |
| 同上 | `Def 3.3.3` / `Prop 3.3.4` | A9, P7 | covered |
| 同上 | §3.4 最佳奖品 | A13 | covered |
| 同上 | §3.5.1 原像法 / `Ex 3.5.1` | A11 | covered |
| 同上 | `Prop 3.5.2` | A11, P6 | covered |
| 同上 | §3.5.3 Jacobian / `Ex 3.5.3` / `Ex 3.5.4` / `Rem 3.5.5` / `Ex 3.5.6` | A12, P6 | covered |
| 同上 | §3.5.4 前推测度 | A12, P6 | covered |
| 同上 | 拓展练习 `T1`–`T4` (自拟) | A7, A2, A11, A9 | covered |
| `tut/Tut07.pdf` + sol | Q1(a)(b), Q2(a)(b), Q4 | P5, P1, A10 | covered |
| 同上 | Q3 | — | cross-ref Part02 |
| `tut/Tut08.pdf` + sol | Q1(a)(b), Q2(a)–(e) | P2, P3, A10 | covered |
| 同上 | Q3(a)–(c) | — | cross-ref Part02 |
| `assignment/Homework03.pdf` + sol | Q3(i)–(iv) | A2, A14, A4 | covered (补登) |
| 同上 | Q4(a)(b) | P3, A7 | covered |
| 同上 | Q5 | P5 | covered |
| `assignment/Homework04.pdf` + sol | Q1 | A12 | covered |
| `…/Test01 with solution.pdf` | Q4(a)(b), Q5(a)(b)(c) | A4, A6, A3, A10 | covered |
| `…/Test02 with solution.pdf` | Q2(a)–(d) | A7, A5 | covered |
| 同上 | Q2(e)(f) | — | range-out (Ch5) |
| `…/Test02.heic` | Q1(a)–(d) | P1 | covered |
| 同上 | Q3(a)(b) | A9, P7 | covered |
| 同上 | Q2(a)(b) | — | cross-ref Part04 |
| `test&quiz/Quiz02 …` (3 份) | Quiz2 scope 内 Ch3 题 | P1, A9, P7, A7, A4, A6 | covered (与上列同源, 仅交叉核对) |
| `PP01 … Final 中文解析.md` | Q1(f), Q1(h) | A14, A12 | covered |
| `exam-review/exambase_163277` / `164537` / `165797` | Ch3 题面 | 附录 C | covered (解答另见 PP02–PP04) |
| `cheatsheet.md` Ch3 | 全部条目 | 交叉核对 A1–A14, P1–P7 | covered (无冲突) |
| `题集/题集03 …` | `P1`–`P21`, 练习 1–13 | 交叉核对各 A / P | covered (不重复抄录) |

**与 知识点文档的一致性**: 本文 A1–A14 对应 知识点 §1 D1–D11、§2 T1–T18; 原 知识点 §3 的 K1–K12 已整节并入 A1–A14 (K12 并入 A4/A8, 见附录 B); P1–P7 对应 K 的 `Prop 3.1.2` / `Prop 3.2.4` / `Thm 3.2.6` / `Prop 3.2.8` / `Prop 3.3.4` / `Prop 3.5.2` / §3.5.3–§3.5.4 与 K 的 `(自拟)` 条目 (条件方差 / 全方差 / 随机和方差 / 正交性). 引用文号 (Def / Prop / Thm / Ex) 与 知识点文档完全一致, 不与讲义小节号冲突.

**口径差异 (已记录)**: `Test02 Q2(c)–(f)` 在 知识点文档 §4.2 中 (c)(d) 记 covered、(e)(f) 记 `[范围外]` (对应 Ch5 的复合分布递推), 而 `test&quiz/Quiz02 备考 往年Test02.md` 把 (c)–(d) 列为"必练". 本文的处理: (c)(d) 只用条件化 + 几何 PMF, 登记在 A5 变体 (可作一分钟小练); (e)(f) 需要 Prop 23 递推, 登记为 `range-out` (Ch5). 若 reviewer 认为应全部 `range-out`, 只需改附录 A.4 两行的 status, 不影响正文.


