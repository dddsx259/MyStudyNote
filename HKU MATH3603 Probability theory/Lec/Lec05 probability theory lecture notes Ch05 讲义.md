# Chapter 5: 泊松过程 (Poisson Processes)

- **来源**: `Lec/Lec01 probability theory lecture notes.pdf`, Chapter 5, PDF pp.87–104 (页脚 86–103); 全章编号陈述 Def 5.1.1–Def 5.7.6, Prop 5.1.3–Prop 5.7.5, Thm 5.2.6–Thm 5.7.7, Cor 5.7.4, Rem 5.1.5, Rem 5.6.5, Ex 5.4.2, Ex 5.7.8
- **课程**: MATH3603, Zhigang Bao
- **本章问题**: 若事件在连续时间里随机发生, 但单位时间的平均速率稳定, 如何描述"到 $t$ 时刻来了多少次""下一次何时来""来的是哪一类""已知总共来了 $n$ 次时它们落在哪里"?
- **学习路线**: 先吃透指数分布 (单次等待) → 用两种等价定义刻画泊松计数过程 (到了几次) → 用间隔时间与到达时间把"计数"和"等待"接起来 → 稀疏/叠加/指数竞赛处理分类与竞争 → 条件均匀性回答"已知总数看位置" → 最后把速率换成随时间变化的 $\lambda(t)$.
- **记号**: $N(t)$ 是 $(0,t]$ 内的事件数 (计数过程); $S_n$ 是第 $n$ 次到达时刻, $S_0=0$; $T_n=S_n-S_{n-1}$ 是第 $n$ 个到达间隔; $N(s,t]:=N(t)-N(s)$ 表示 $(s,t]$ 内的事件数; $\lambda$ 是速率 (rate), 单位是"每单位时间的事件数", 因此平均等待时间是 $1/\lambda$.
- **读者提示**: 本章几乎所有题目先问一句话 — "现在固定的是时间还是次数?" 固定时间就给 Poisson 计数; 固定次数就看第 $n$ 次到达时刻 (Gamma), 或条件在 $N(t)=n$ 上看均匀次序统计量. 分清这两类问题, 大部分公式就不必死记.

---

## 5.0 从离散时间到连续时间: 本章到底在算什么

第 4 章的马氏链只在整数时刻 $n=0,1,2,\ldots$ 上观察系统. 现实中事件可以在任意时刻发生: 顾客进店、电话呼入、放射性粒子衰变、网站请求到达. 把时刻连续化以后, 有一对互补的描述:

1. **计数描述**: 对每个 $t\ge0$, 数一数 $t$ 之前发生了多少次, 得到随机过程 $\{N(t):t\ge0\}$.
2. **等待描述**: 记录每次事件发生的时刻 $0<S_1<S_2<\cdots$, 或等价地记录间隔 $T_n=S_n-S_{n-1}$.

这两种描述是同一件事的两面, 它们之间的换算是

$$S_n=T_1+\cdots+T_n,\qquad N(t)=\sum_{n\ge1}1_{\{S_n\le t\}},\qquad \{S_n\le t\}=\{N(t)\ge n\}.$$

最后那个等式看起来平凡, 却是本章大量计算的枢纽: 把"第 $n$ 次到达早于 $t$"翻译成"到 $t$ 为止至少来了 $n$ 次", 就可以在计数分布 (Poisson) 与等待时间 (Gamma) 之间自由切换.

本章的核心模型是**齐次泊松过程 (homogeneous Poisson process)**: 事件以恒定速率 $\lambda$ 随机发生, 不同时间区间里的发生情况相互独立. 全章围绕三件事展开:

- **单次等待**: 指数分布, 无记忆性, 常数风险率 (§5.1);
- **计数结构**: 两种等价定义, 独立增量与平稳增量 (§5.2), 间隔与到达时间的分布 (§5.3);
- **结构与条件化**: 分类 (稀疏)、合并 (叠加)、竞赛、优惠券收集 (§5.4–5.5), 已知总数时的位置分布 (§5.6), 以及速率随时间变化的情形 (§5.7).

**与第 2 章的区别 (易混)**: 第 2 章的 Poisson 分布 $\operatorname{Poisson}(\lambda)$ 是"固定时间内的次数"这个**单一随机变量**; 本章的泊松过程是**一整个随机过程** $\{N(t)\}$, 它额外规定了不同时间区间之间的相依结构 (独立增量). 只知道每个 $N(t)$ 的边缘分布是 Poisson, 并不足以确定一个泊松过程.

---

## 5.1 指数分布: 等待时间的无记忆性

### 定义 5.1.1: 指数分布

对速率参数 (rate parameter) $\lambda>0$, 若非负随机变量 $X$ 的密度为

$$f_X(x)=\lambda e^{-\lambda x}1_{[0,\infty)}(x),$$

则称 $X$ 服从参数为 $\lambda$ 的**指数分布 (exponential distribution)**, 记 $X\sim\operatorname{Exp}(\lambda)$. 它的累积分布函数 (c.d.f.) 与生存函数 (survival function) 为

$$F_X(x)=\begin{cases}0,&x<0,\\ 1-e^{-\lambda x},&x\ge0,\end{cases}\qquad \bar F_X(x):=P(X>x)=e^{-\lambda x},\quad x\ge0.$$

以下四个量在整章反复使用, 这里一次算清.

**期望**: 用非负随机变量的尾积分公式 (tail integral formula; 这是 Ch2 的结论, 因为 $EX=\int_0^\infty P(X>x)\,dx$),

$$EX=\int_0^\infty P(X>x)\,dx=\int_0^\infty e^{-\lambda x}\,dx=\frac1\lambda .$$

等价的直接算法是分部积分: $\int_0^\infty x\lambda e^{-\lambda x}dx=[-xe^{-\lambda x}]_0^\infty+\int_0^\infty e^{-\lambda x}dx=1/\lambda$.

**二阶矩**: 同样用尾积分或直接积分,

$$EX^2=\int_0^\infty 2xP(X>x)\,dx=\int_0^\infty 2xe^{-\lambda x}dx=\frac{2}{\lambda^2}.$$

**方差**: $\operatorname{Var}(X)=EX^2-(EX)^2=2/\lambda^2-1/\lambda^2=1/\lambda^2$.

**矩母函数 (moment generating function, MGF)**: 对 $u<\lambda$,

$$M_X(u)=E[e^{uX}]=\int_0^\infty\lambda e^{-(\lambda-u)x}dx=\frac{\lambda}{\lambda-u}.$$

被积函数可积当且仅当 $\lambda-u>0$, 所以这个公式只在 $u<\lambda$ 成立 — 做题时若要"在 $0$ 处求导得矩", 需要 $0$ 落在收敛区间内, 这里确实满足.

**读法**: $\lambda$ 是速率而不是均值. 均值是 $1/\lambda$, 标准差也是 $1/\lambda$. 若把指数分布写成尺度参数 (scale parameter) 形式, 则尺度 $\theta=1/\lambda$, 密度为 $\theta^{-1}e^{-x/\theta}$. 题目里"平均每 10 分钟来一个"意味着 $1/\lambda=10$, 从而 $\lambda=1/10$ 每分钟.

### 定义 5.1.2: 无记忆随机变量

非负随机变量 $X$ 若对一切使条件概率有定义的 $s,t\ge0$ 满足

$$P(X>s+t\mid X>t)=P(X>s),$$

则称 $X$ 是**无记忆的 (memoryless)**.

直觉: 已经等了 $t$ 个单位时间, 剩余等待 $X-t$ 的条件分布与一开始的 $X$ 同分布. 过去的等待不提供关于未来的信息. 注意原文写法是"给定 $X>t$ 后, 再等 $s$ 仍存活", 等价写法 $P(X>s+t\mid X>s)=P(X>t)$ 把 $s,t$ 互换即可, 两者都对, 但抄公式时不要与条件写串.

### 命题 5.1.3: 指数等待时间无记忆

若 $X\sim\operatorname{Exp}(\lambda)$, 则 $X$ 无记忆.

**证明**: 对 $s,t\ge0$, 分母 $P(X>t)=e^{-\lambda t}>0$, 直接相除:

$$P(X>s+t\mid X>t)=\frac{P(X>s+t)}{P(X>t)}=\frac{e^{-\lambda(s+t)}}{e^{-\lambda t}}=e^{-\lambda s}=P(X>s).$$

**注 (为什么这很重要)**: 泊松过程在任意一个到达时刻"重新开始"的性质, 本质上就来自指数分布的无记忆性: 到站之后, 下一段等待与之前已等多久无关, 也与整段历史无关. §5.3 证明间隔独立同分布时会再次用到.

### 命题 5.1.4: 常数短时速率刻画指数律

记 $o(h)$ 表示满足 $o(h)/h\to0$ ($h\downarrow0$) 的量. 设 $X$ 是非负等待时间且 $P(X>0)=1$. 则

$$X\sim\operatorname{Exp}(\lambda)$$

当且仅当对每个 $t\ge0$,

$$P(t<X\le t+h\mid X>t)=\lambda h+o(h)\qquad(h\downarrow0).$$

**证明 (充分性)**: 若 $X\sim\operatorname{Exp}(\lambda)$, 由无记忆性 (命题 5.1.3),

$$P(t<X\le t+h\mid X>t)=1-P(X>t+h\mid X>t)=1-e^{-\lambda h}=\lambda h+o(h),$$

最后一步来自 Taylor 展开 $e^{-\lambda h}=1-\lambda h+O(h^2)$.

**证明 (必要性)**: 记 $g(t)=P(X>t)$, 则 $g(0)=1$, $g$ 非增. 题设等价于

$$P(X>t+h\mid X>t)=1-\lambda h+o(h).$$

由 $\{X>t+h\}\subseteq\{X>t\}$, 条件概率定义给

$$g(t+h)=P(X>t+h\mid X>t)g(t)=\bigl(1-\lambda h+o(h)\bigr)g(t).$$

移项并除以 $h$:

$$\frac{g(t+h)-g(t)}{h}=-\lambda g(t)+\frac{o(h)}{h}g(t)\longrightarrow-\lambda g(t)\qquad(h\downarrow0).$$

于是 $g$ 的右导数存在且满足 $g'(t)=-\lambda g(t)$, 初值 $g(0)=1$. 这个线性常微分方程的解唯一:

$$g(t)=e^{-\lambda t},$$

正是 $\operatorname{Exp}(\lambda)$ 的生存函数. 因此 $F_X(t)=1-e^{-\lambda t}$, 即 $X\sim\operatorname{Exp}(\lambda)$.

**读法**: 命题 5.1.4 把"分布假设"换成了"局部行为假设": 只要在任意时刻 $t$, 未来极短 $h$ 内出事的机会都近似 $\lambda h$ (与 $t$ 无关), 分布就被强制成指数. 这也解释了为什么泊松过程可以用无穷小定义 (定义 5.2.5) 来刻画.

**易错**: 命题里是条件概率 $P(t<X\le t+h\mid X>t)\approx\lambda h$, 不是无条件概率 $P(t<X\le t+h)\approx\lambda h$. 后者对指数分布是 $\approx\lambda h e^{-\lambda t}$, 会随时间指数衰减.

### 注 5.1.5: 风险率解释

对密度为 $f$、生存函数为 $\bar F$ 的非负随机变量, 定义**风险率 (hazard rate)**

$$r(t)=\frac{f(t)}{\bar F(t)}=\lim_{h\downarrow0}\frac{P(t<X\le t+h\mid X>t)}{h}.$$

命题 5.1.4 说: 指数分布的 $r(t)\equiv\lambda$ 是常数. 反过来, 常数风险率也唯一确定指数分布. 直观上,"零件已用了 $t$ 年, 下一瞬间坏掉的速率"不随年龄变化, 这就是无记忆; 若 $r(t)$ 递增, 则是"老化"模型 (如 Weibull 分布), 不属于本章.

**由风险率反解分布**: 由 $r(t)=f(t)/\bar F(t)=-\frac{d}{dt}\log\bar F(t)$ 得 $\bar F(t)=\exp(-\int_0^tr(u)du)$, 这是生存分析中的基本公式; 取 $r\equiv\lambda$ 就得到 $e^{-\lambda t}$.

### 拓展 (讲义外补充): 连续型中指数分布是唯一的无记忆分布

结论: 若 $X\ge0$ 满足 $P(X>t)>0$ 对一切 $t\ge0$, 生存函数 $g(t)=P(X>t)$ 右连续, 且对一切 $s,t\ge0$ 有 $P(X>s+t\mid X>t)=P(X>s)$, 则存在 $\lambda\ge0$ 使 $g(t)=e^{-\lambda t}$.

**证明思路**: 无记忆性等价于函数方程

$$g(s+t)=g(s)g(t),\qquad s,t\ge0,$$

(因为 $P(X>s+t)=P(X>s+t\mid X>t)P(X>t)=g(s)g(t)$.) 这是 Cauchy 型指数方程. 由 $g$ 非增、$g(0)=1$、$g$ 右连续, 可先对正整数 $n$ 得 $g(n)=g(1)^n$, 对有理数 $q=m/n$ 得 $g(q)=g(1)^q$, 再用单调性对实数取上下确界, 得 $g(t)=g(1)^t$ 对一切 $t\ge0$. 因 $g$ 非增且 $g(t)\in[0,1]$, 可写 $g(1)=e^{-\lambda}$ 且 $\lambda\ge0$; 由 $g(1)>0$ (即 $P(X>1)>0$) 知 $\lambda<\infty$. 于是 $g(t)=e^{-\lambda t}$, 即 $X\sim\operatorname{Exp}(\lambda)$ (当 $\lambda>0$). 离散情形对应的唯一无记忆分布是几何分布, 可对照记忆.

### 例 (拓展): 指数分布的基本计算

设某客服中心的来电间隔服从均值 $10$ 分钟的指数分布, 即 $\lambda=1/10$ (每分钟).

1. $P(X>15)=e^{-15/10}=e^{-1.5}\approx0.223$.
2. 已知已经 $10$ 分钟没来电, 再等 $15$ 分钟以上仍未来电的概率: 由无记忆性 $P(X>25\mid X>10)=P(X>15)=e^{-1.5}$.
3. **错误算法**: 把"再等 $15$ 分钟"算成 $P(10<X\le25)=e^{-1}-e^{-2.5}$ — 这算的是"从头开始等, 总等待落在 $(10,25]$"的无条件概率, 与条件概率不同.

---

## 5.2 计数过程与齐次泊松过程

### 定义 5.2.1: 计数过程

随机过程 $\{N(t):t\ge0\}$ 若 $N(t)$ 表示到时刻 $t$ 为止 (含 $t$) 已发生的事件总数, 则称为**计数过程 (counting process)**. 它满足:

- $N(t)\ge0$, 且取整数值;
- 若 $0\le s<t$, 则 $N(s)\le N(t)$ (非降);
- $N(t)-N(s)$ 是区间 $(s,t]$ 内的事件数.

因此样本路径 (sample path) $t\mapsto N(t)$ 是一条非降的阶梯函数, 每次跳跃高度为 $1$, 跳跃位置就是到达时刻 $S_1,S_2,\ldots$. 例如 $N(t)$ 可以是到 $t$ 时刻为止进店的顾客数、记录的出生数、收到的请求数.

**注**: 计数过程本身没有规定"跳跃有多随机". 泊松过程是给跳跃时刻加上独立性与平稳性的一个特定模型.

### 定义 5.2.2: 独立增量

计数过程具有**独立增量 (independent increments)**, 若对任意 $0\le t_1<t_2<\cdots<t_n$, 增量

$$N(t_2)-N(t_1),\;N(t_3)-N(t_2),\;\ldots,\;N(t_n)-N(t_{n-1})$$

相互独立. 也就是: 不相交时间区间里发生的事情互不影响.

### 定义 5.2.3: 平稳增量

计数过程具有**平稳增量 (stationary increments)**, 若 $N(s+t)-N(s)$ 的分布只依赖区间长度 $t$, 不依赖起点 $s$. 即对一切 $s,t\ge0$,

$$N(s+t)-N(s)\overset{d}{=}N(t)-N(0)=N(t).$$

**注意**: 一般的计数过程没有这两个性质. 例如早高峰的地铁到站计数, 同样长度的区间 $7{:}00$–$8{:}00$ 与 $11{:}00$–$12{:}00$ 的分布不同, 平稳性失效; 又如排队系统在繁忙时段的事件互相影响, 独立性也可能失效. 这两个假设是额外结构, 不是计数过程的定义的一部分.

### 定义 5.2.4: 泊松过程的第一种定义 (增量分布定义)

计数过程 $\{N(t):t\ge0\}$ 称为速率 $\lambda>0$ 的**泊松过程 (Poisson process)**, 若

1. $N(0)=0$;
2. 具有独立增量;
3. 对一切 $s,t\ge0$,

$$N(s+t)-N(s)\sim\operatorname{Poisson}(\lambda t).$$

条件 3 已经蕴含平稳增量 (分布只依赖 $t$). 取 $s=0$ 得

$$N(t)\sim\operatorname{Poisson}(\lambda t),$$

即

$$P(N(t)=k)=e^{-\lambda t}\frac{(\lambda t)^k}{k!},\qquad k=0,1,2,\ldots,$$

并且

$$EN(t)=\operatorname{Var}(N(t))=\lambda t.$$

**矩母函数**: 由 Poisson 分布的 MGF (或直接求和),

$$E\bigl[e^{uN(t)}\bigr]=\exp\bigl\{\lambda t(e^u-1)\bigr\},\qquad u\in\mathbb{R}.$$

**读法**: 平均每单位时间来 $\lambda$ 个, 所以"到 $t$ 时刻的平均个数"是 $\lambda t$; 方差也等于 $\lambda t$, 说明波动幅度是 $\sqrt{\lambda t}$ 的量级 — 时间越长, 相对波动 $1/\sqrt{\lambda t}$ 越小.

### 定义 5.2.5: 泊松过程的第二种定义 (无穷小定义)

计数过程 $\{N(t)\}$ 称为速率 $\lambda>0$ 的泊松过程, 若

1. $N(0)=0$;
2. 具有平稳增量与独立增量;
3. 当 $h\downarrow0$ 时

$$P(N(h)=1)=\lambda h+o(h);$$

4. 当 $h\downarrow0$ 时

$$P(N(h)\ge2)=o(h).$$

由 $1=P(N(h)=0)+P(N(h)=1)+P(N(h)\ge2)$ 立刻得到

$$P(N(h)=0)=1-\lambda h+o(h).$$

直观: 极短时间 $h$ 内"来一个"的概率与 $h$ 成正比, 系数是速率; "来两个或更多"的概率比 $h$ 还小 (高阶小量). 因此同一瞬间不可能挤进两个事件 — 这就是泊松过程路径"跳跃高度恒为 1"的来源.

**为什么第 4 条不能省**: 若只有第 3 条, 过程仍可能在极小概率下一次跳好多级 (复合泊松型), 那样计数分布就不再是 Poisson$(\lambda t)$, 而是复合泊松. 第 4 条排除了这种可能.

### 定理 5.2.6: 两种定义等价

增量分布定义 (定义 5.2.4) 与无穷小定义 (定义 5.2.5) 刻画的是同一类计数过程.

**证明 (定义 5.2.4 ⇒ 定义 5.2.5)**: 若 $N(h)\sim\operatorname{Poisson}(\lambda h)$, 则

$$P(N(h)=1)=\lambda h\,e^{-\lambda h}=\lambda h\bigl(1+O(h)\bigr)=\lambda h+o(h),$$

而

$$P(N(h)\ge2)=1-e^{-\lambda h}-\lambda he^{-\lambda h}=o(h),$$

其中用了展开 $e^{-\lambda h}=1-\lambda h+\frac{(\lambda h)^2}{2}+O(h^3)$ 与 $\lambda he^{-\lambda h}=\lambda h-\lambda^2h^2+O(h^3)$, 相减后主项是 $\frac{\lambda^2h^2}{2}+O(h^3)$, 确实是 $o(h)$. 独立增量、平稳增量已由定义 5.2.4 的条件给出.

**证明 (定义 5.2.5 ⇒ 定义 5.2.4)**: 只需证 $N(t)\sim\operatorname{Poisson}(\lambda t)$, 再由平稳增量得一般区间的分布.

对 $u\le0$, 记

$$g(t,u)=E\bigl[e^{uN(t)}\bigr].$$

因为 $N(t+h)=N(t)+\bigl(N(t+h)-N(t)\bigr)$ 且 $N(t)$ 由 $[0,t]$ 上的增量决定, 与 $(t,t+h]$ 上的增量独立 (独立增量), 所以

$$g(t+h,u)=g(t,u)\,E\bigl[e^{uN(h)}\bigr].$$

对 $E[e^{uN(h)}]$, 把 $N(h)=0,1,\ge2$ 三种情况分开:

$$E\bigl[e^{uN(h)}\bigr]=P(N(h)=0)+e^uP(N(h)=1)+\sum_{k\ge2}e^{uk}P(N(h)=k).$$

当 $u\le0$ 时 $e^{uk}\le1$, 故尾项被 $P(N(h)\ge2)=o(h)$ 控制, 于是

$$E\bigl[e^{uN(h)}\bigr]=\bigl(1-\lambda h+o(h)\bigr)+e^u\bigl(\lambda h+o(h)\bigr)+o(h)=1+\lambda h(e^u-1)+o(h).$$

代回:

$$\frac{g(t+h,u)-g(t,u)}{h}=\lambda(e^u-1)g(t,u)+o(1).$$

令 $h\downarrow0$, 得

$$\frac{\partial}{\partial t}g(t,u)=\lambda(e^u-1)g(t,u),\qquad g(0,u)=1,$$

解此常微分方程:

$$g(t,u)=\exp\bigl\{\lambda t(e^u-1)\bigr\}.$$

这正是 $\operatorname{Poisson}(\lambda t)$ 的 MGF (把 $u\le0$ 改记为 $u=-s$, $s\ge0$, 就是 Laplace 变换; 非负整值随机变量的 Laplace 变换在 $s>0$ 上唯一确定分布). 所以 $N(t)\sim\operatorname{Poisson}(\lambda t)$. 再由平稳增量, 对 $0\le s<t$,

$$N(t)-N(s)\sim\operatorname{Poisson}\bigl(\lambda(t-s)\bigr),$$

这正是定义 5.2.4 的条件 3.

**证明要点回顾**: 正向是 Taylor 展开; 反向的核心是"独立增量 ⇒ MGF 关于时间相乘 ⇒ 得到指数型 MGF". 这一手法在第 4 章的分支过程 (PGF 迭代) 里已经出现过, 只是这里把离散步数换成了连续时间.

### 例 (拓展): 泊松计数的典型计算

某呼叫中心来电按速率 $\lambda=5$ 次/小时 的泊松过程到达.

1. 未来 $2$ 小时内来电数 $N(2)\sim\operatorname{Poisson}(10)$, 故

$$P(N(2)=3)=e^{-10}\frac{10^3}{3!}=\frac{500}{3}e^{-10}.$$

2. 前 $1$ 小时与后 $1$ 小时的事件数独立 (独立增量), 所以"前一小时恰 $2$ 次、后一小时恰 $3$ 次"的概率是

$$P(N(1)=2)\,P(N(2)-N(1)=3)=\Bigl(e^{-5}\frac{5^2}{2}\Bigr)\Bigl(e^{-5}\frac{5^3}{6}\Bigr)=e^{-10}\frac{5^5}{12}.$$

3. 未来 $1$ 小时内至少 $1$ 次的概率是 $1-P(N(1)=0)=1-e^{-5}$; 期望次数是 $5$, 方差也是 $5$.

---

## 5.3 间隔时间与到达时间

### 5.3.1 到达时刻与间隔 (对应定义 5.3.2)

设 $S_n$ 是第 $n$ 次事件发生的时刻, 约定 $S_0=0$; 称 $S_n$ 为第 $n$ 个**到达时刻 (arrival time)**, 也称"等到第 $n$ 次事件的等待时间". 定义第 $n$ 个**到达间隔 (interarrival time)**

$$T_n=S_n-S_{n-1},\qquad n\ge1,$$

即第 $n-1$ 次与第 $n$ 次事件之间经过的时间. 于是

$$S_n=T_1+\cdots+T_n.$$

计数与到达时刻的换算为

$$N(t)=\sum_{n\ge1}1_{\{S_n\le t\}},\qquad \{S_n\le t\}=\{N(t)\ge n\}.$$

第二个等式是后面所有"等待时间 ⇄ 计数"换算的根据: 第 $n$ 次到达不晚于 $t$, 等价于到 $t$ 为止至少来了 $n$ 次.

### 定理 5.3.1: 间隔时间表示

对速率 $\lambda$ 的泊松过程, $T_1,T_2,\ldots$ 独立同分布, 且每个 $T_n\sim\operatorname{Exp}(\lambda)$.

**证明 (联合密度法, 最干净)**: 先处理 $T_1$: $\{T_1>t\}=\{N(t)=0\}$, 故

$$P(T_1>t)=P(N(t)=0)=e^{-\lambda t},$$

即 $T_1\sim\operatorname{Exp}(\lambda)$.

再看前 $n$ 个到达时刻的联合分布. 取 $0<s_1<\cdots<s_n$ 与充分小的 $h>0$, 使区间 $[s_i,s_i+h]$ 两两不交. 事件"在每个 $[s_i,s_i+h]$ 内恰发生一次, 而在 $[0,s_n]$ 的其余部分不发生事件"由独立增量与平稳增量给出概率

$$\prod_{i=1}^n\bigl(\lambda he^{-\lambda h}\bigr)\cdot e^{-\lambda(s_n-nh)}=\lambda^nh^ne^{-\lambda s_n},$$

其中"其余部分"的总长度是 $s_n-nh$. 除以 $h^n$ 并令 $h\downarrow0$, 得 $(S_1,\ldots,S_n)$ 在区域 $0<s_1<\cdots<s_n$ 上的联合密度

$$f_{S_1,\ldots,S_n}(s_1,\ldots,s_n)=\lambda^ne^{-\lambda s_n}.$$

现在换元到间隔 $t_1=s_1,\;t_2=s_2-s_1,\;\ldots,\;t_n=s_n-s_{n-1}$, 该线性变换的 Jacobian 绝对值为 $1$, 且 $s_n=t_1+\cdots+t_n$. 因此 $(T_1,\ldots,T_n)$ 在 $(0,\infty)^n$ 上有密度

$$f_{T_1,\ldots,T_n}(t_1,\ldots,t_n)=\lambda^ne^{-\lambda(t_1+\cdots+t_n)}=\prod_{i=1}^n\lambda e^{-\lambda t_i}.$$

联合密度分解成 $n$ 个 $\operatorname{Exp}(\lambda)$ 密度之积, 故 $T_1,\ldots,T_n$ 独立同分布为 $\operatorname{Exp}(\lambda)$. 由于 $n$ 任意, 结论对整列成立.

**证明 (直观版本 / 强马氏性)**: 每次到达之后, 未来增量与到达之前的历史独立, 且分布与从 $0$ 开始一样 — 这正是"过程在到达时刻重新开始". 因此 $T_1$ 的分布无记忆地复制给每个 $T_n$, 且各段相互独立. 严格化这一步就是泊松过程的强马氏性 (strong Markov property): 对停时 (stopping time) $\tau$, $\{N(\tau+t)-N(\tau):t\ge0\}$ 仍是速率 $\lambda$ 的泊松过程且与 $\tau$ 之前的历史独立. 上一种"联合密度"证法不需要引用强马氏性, 建议考试时用前者.

**逆命题 (构造)**: 反过来, 若 $T_1,T_2,\ldots$ 独立同分布为 $\operatorname{Exp}(\lambda)$, 令 $S_n=T_1+\cdots+T_n$, $N(t)=\sum_{n\ge1}1_{\{S_n\le t\}}$, 则 $\{N(t)\}$ 是速率 $\lambda$ 的泊松过程. **证明思路**: 先由卷积 (或命题 5.3.3 的 Gamma 密度, 那里只用到 $n$ 个独立指数之和) 得 $S_n\sim\operatorname{Gamma}(n,\lambda)$, 于是

$$P(N(t)=n)=P(S_n\le t<S_{n+1})=P(S_n\le t)-P(S_{n+1}\le t)=e^{-\lambda t}\frac{(\lambda t)^n}{n!}.$$

再用指数分布的无记忆性 (而不是引用泊松过程本身的结论) 说明: 给定 $s$ 时刻之前的历史, 若下一个到达在 $s$ 之后, 则剩余等待仍服从 $\operatorname{Exp}(\lambda)$ — 由此得独立增量与平稳增量, 从而满足定义 5.2.4. 这一步是把"由间隔构造计数"严格化的关键.

**读法**: 定理 5.3.1 是本章的"建模入口": 泊松过程 $\iff$ 间隔是 i.i.d. 指数. 因此一切"等待第 $n$ 次"的问题都化为"$n$ 个独立指数之和"; 一切"给定时间内的次数"的问题都化为 Poisson 计数. 另外 $EN(t)=\lambda t=t/ET_1$, 即"平均个数 = 时间 ÷ 平均间隔", 与直觉一致, 但注意这是期望层面的恒等式, 不是路径层面的.

### 命题 5.3.3: 到达时间的 Gamma 分布

对 $n\ge1$,

$$S_n\sim\operatorname{Gamma}(n,\lambda),$$

更具体地,

$$P(S_n\le t)=P(N(t)\ge n)=1-e^{-\lambda t}\sum_{k=0}^{n-1}\frac{(\lambda t)^k}{k!},\qquad t\ge0,$$

且密度为

$$f_{S_n}(t)=\lambda e^{-\lambda t}\frac{(\lambda t)^{n-1}}{(n-1)!}=\frac{\lambda^n}{(n-1)!}t^{n-1}e^{-\lambda t},\qquad t>0.$$

**证明 (分布函数法)**: $\{S_n\le t\}=\{N(t)\ge n\}$, 而 $N(t)\sim\operatorname{Poisson}(\lambda t)$, 故

$$P(S_n\le t)=P(N(t)\ge n)=1-\sum_{k=0}^{n-1}e^{-\lambda t}\frac{(\lambda t)^k}{k!}.$$

对 $t$ 求导即得密度 (注意求和项求导后望远镜相消):

$$f_{S_n}(t)=\lambda e^{-\lambda t}\frac{(\lambda t)^{n-1}}{(n-1)!}.$$

**证明 (卷积归纳)**: $S_n$ 是 $n$ 个独立 $\operatorname{Exp}(\lambda)$ 之和. 设 $S_n$ 的密度为上式, 则

$$f_{S_{n+1}}(t)=\int_0^tf_{S_n}(s)\,\lambda e^{-\lambda(t-s)}ds=\frac{\lambda^{n+1}e^{-\lambda t}}{(n-1)!}\int_0^ts^{n-1}ds=\frac{\lambda^{n+1}}{n!}t^ne^{-\lambda t},$$

正是 $n+1$ 的形式; 基例 $n=1$ 就是指数密度. 故结论对一切 $n$ 成立.

**证明 (局部法, 补充直觉)**: 对充分小的 $h>0$,

$$P(t<S_n\le t+h)=P\bigl(N(t)=n-1,\;N(t+h)-N(t)=1\bigr)+o(h)$$

(右边第一项之外的情形要么 $N(t)\ne n-1$, 要么区间内来了两次以上, 总概率 $o(h)$). 由独立增量,

$$=\Bigl[e^{-\lambda t}\frac{(\lambda t)^{n-1}}{(n-1)!}\Bigr]\bigl(\lambda h+o(h)\bigr)+o(h),$$

除以 $h$ 取极限即得密度.

**注 (参数约定)**: 本课 $\operatorname{Gamma}(n,\lambda)$ 指形状参数 $n$、速率参数 $\lambda$ 的 Gamma 分布, 即 $n$ 个独立 $\operatorname{Exp}(\lambda)$ 之和; 若用形状–尺度约定, 尺度为 $1/\lambda$. 考试写密度时以 $\frac{\lambda^n t^{n-1}e^{-\lambda t}}{(n-1)!}$ 为准, 可避免约定混淆.

### 5.3.4 计数与等待的对偶, 以及典型计算

把定理 5.3.1 与命题 5.3.3 合起来, 得到三组常用等价:

| 问题 | 计数语言 | 等待语言 |
|---|---|---|
| 第 $n$ 次已发生 | $N(t)\ge n$ | $S_n\le t$ |
| $t$ 内一次都没有 | $N(t)=0$ | $S_1>t$ (且 $T_1>t$) |
| 第 $n$ 次恰在 $t$ 附近 | $N(t)=n-1$ 且 $(t,t+dt]$ 内一次 | $S_n\in(t,t+dt]$ |

**例 (拓展)**: 电话按速率 $\lambda=0.5$ 次/分钟的泊松过程呼入.

1. 平均等到第 $3$ 次的时间是 $E S_3=3/\lambda=6$ 分钟.
2. $6$ 分钟内已来至少 $3$ 次的概率:

$$P(S_3\le6)=P(N(6)\ge3)=1-e^{-3}\Bigl(1+3+\frac{3^2}{2}\Bigr)=1-\frac{17}{2}e^{-3}\approx0.5768.$$

3. **易错**: 不要算成 $P(S_3\le6)=P(\text{三个间隔都}\le2)$; 间隔之和小于 $6$ 不等于每个间隔都小于 $2$ (例如 $1,1,3$).
4. 第 $3$ 次到达时刻的密度在 $t$ 处为 $\frac{0.5^3}{2}t^2e^{-0.5t}$, 其众数 (mode) 是 $t=4$ 分钟, 但均值是 $6$ 分钟 — 右偏分布中"最可能"与"平均"不同.

---

## 5.4 稀疏与叠加

现实中的到达往往带标签: 保险索赔分"小事故/大事故", 网络包分"正常/恶意", 顾客分"只看不买/下单". 本节回答两个对偶问题:

- **一个过程分成几类**: 每个事件独立贴标签, 各类还是泊松过程吗? 相互独立吗? (稀疏 / thinning / splitting)
- **几个过程合成一个**: 若干独立泊松过程合并, 合并后还是泊松过程吗? 某个事件来自哪一路? (叠加 / superposition)

### 定理 5.4.1: 泊松稀疏 (Poisson splitting / thinning)

设 $\{N(t)\}$ 是速率 $\lambda$ 的泊松过程. 每个事件独立地以概率 $p$ 归为类型 I, 以概率 $1-p$ 归为类型 II, 与事件时刻及其他事件的标签都无关. 令 $N_1(t)$、$N_2(t)$ 分别为到 $t$ 时刻为止类型 I、类型 II 的事件数, 则

$$N(t)=N_1(t)+N_2(t),$$

且 $\{N_1(t):t\ge0\}$ 与 $\{N_2(t):t\ge0\}$ 是**相互独立**的泊松过程, 速率分别为 $\lambda p$ 与 $\lambda(1-p)$.

**证明 (第一步: 分别验证两个子过程是泊松过程)**: 贴标签的操作逐事件独立, 且标签与计数过程本身独立, 因此 $N_1$ 仍具有平稳增量与独立增量 (不相交区间上的标签互不影响, 区间长度相同则分布相同). 再看局部行为: 在长度 $h$ 的区间内,

$$P(N_1(h)=1)=p\,P(N(h)=1)+O\bigl(P(N(h)\ge2)\bigr)=p\lambda h+o(h),$$

其中 $O(P(N(h)\ge2))=o(h)$; 而

$$P(N_1(h)\ge2)\le P(N(h)\ge2)=o(h).$$

所以 $N_1$ 满足定义 5.2.5, 从而是速率 $\lambda p$ 的泊松过程 (定理 5.2.6). 同理 $N_2$ 是速率 $\lambda(1-p)$ 的泊松过程.

**证明 (第二步: 两个子过程相互独立)**: 固定 $t$, 先条件在总数 $N(t)=m+n$ 上. 给定总共有 $m+n$ 个事件, 每个独立贴标签, 故

$$P\bigl(N_1(t)=m,N_2(t)=n\mid N(t)=m+n\bigr)=\binom{m+n}{m}p^m(1-p)^n .$$

于是

$$\begin{aligned}
P\bigl(N_1(t)=m,N_2(t)=n\bigr)
&=\binom{m+n}{m}p^m(1-p)^n\,e^{-\lambda t}\frac{(\lambda t)^{m+n}}{(m+n)!}\\
&=e^{-\lambda pt}\frac{(\lambda pt)^m}{m!}\cdot e^{-\lambda(1-p)t}\frac{\bigl(\lambda(1-p)t\bigr)^n}{n!}.
\end{aligned}$$

最后一步只是把 $(\lambda t)^{m+n}p^m(1-p)^n$ 拆成 $(\lambda pt)^m\bigl(\lambda(1-p)t\bigr)^n$, 并用 $e^{-\lambda t}=e^{-\lambda pt}e^{-\lambda(1-p)t}$. 右端恰是两个 Poisson 概率之积, 说明 $N_1(t)$ 与 $N_2(t)$ 在时刻 $t$ 独立且各自服从相应 Poisson 分布. 对任意多个不相交区间重复同一计算 (每个区间的标签独立, 区间增量也独立), 即得两个**过程**的联合分布因子分解, 故它们相互独立.

**注 (联合分布的直接公式)**: 上面的计算也可写成: 对 $m,n\ge0$,

$$P\bigl(N_1(t)=m,N_2(t)=n\bigr)=e^{-\lambda pt}\frac{(\lambda pt)^m}{m!}e^{-\lambda(1-p)t}\frac{(\lambda(1-p)t)^n}{n!},$$

即两个计数**联合**独立, 且各自的参数只由"总速率 × 该类概率"给出. 注意一个容易误判的点: 若把总数 $N(t)$ 固定为 $n$, 两类计数服从二项分布, 是负相关的 (一类多则另一类少); 但总数本身随机且服从 Poisson 时, 两者恰好独立 — "随机总数"把这份负相关抵消掉了. 所以"给定总数时负相关"与"无条件独立"并不矛盾.

### 例 5.4.2: 移民来源分类

某地区移民按速率 $10$ 人/周 的泊松过程到达. 每个移民独立地以概率 $1/12$ 为英国后裔 (English descent), 与其他移民无关. 则 $4$ 周内英国后裔移民数服从

$$\operatorname{Poisson}\Bigl(4\cdot10\cdot\frac1{12}\Bigr)=\operatorname{Poisson}\Bigl(\frac{10}{3}\Bigr).$$

因此这一个月内一个英国后裔都没有的概率是

$$e^{-10/3}\approx0.0357,$$

期望人数为 $10/3\approx3.33$. **要点**: 先对类型做稀疏得到新速率 $10/12$, 再乘观察时长 $4$; 两个因子不要混 — 速率带"每单位时间", 时长无量纲, 乘完才是 Poisson 参数.

**拓展 (三类及多类)**: 若每个事件独立地以概率 $p_1,\ldots,p_k$ ($\sum_ip_i=1$) 归为 $k$ 类, 则 $N_1,\ldots,N_k$ 是相互独立的泊松过程, 速率为 $\lambda p_i$; 固定 $t$ 时给定 $N(t)=n$, 各类计数服从多项分布 $\operatorname{Multinomial}(n;p_1,\ldots,p_k)$. 证明与两类情形逐字相同, 只需把二项式换为多项式.

### 命题 5.4.3: 齐次泊松过程的叠加

设 $N_1,N_2$ 是相互独立的泊松过程, 速率分别为 $\lambda_1,\lambda_2$. 则

$$N(t):=N_1(t)+N_2(t)$$

是速率 $\lambda_1+\lambda_2$ 的泊松过程; 并且给定合并过程在某一时刻发生了一个事件, 它来自过程 1 的概率为

$$p=\frac{\lambda_1}{\lambda_1+\lambda_2},$$

来自过程 2 的概率为 $1-p$; 各事件的来源标签相互独立.

**证明**: 两个独立过程的和仍有独立增量 (两个独立增量族之和仍独立) 与平稳增量 (各自平稳). 对每个 $t$,

$$N(t)=N_1(t)+N_2(t)\sim\operatorname{Poisson}\bigl((\lambda_1+\lambda_2)t\bigr),$$

因为独立 Poisson 变量之和仍是 Poisson, 参数相加. 于是 $N$ 满足定义 5.2.4, 是速率 $\lambda_1+\lambda_2$ 的泊松过程.

标签概率: 在长度 $h$ 的小区间内, "来自过程 1 的一个事件且过程 2 无事件"的概率为 $(\lambda_1h+o(h))(1-\lambda_2h+o(h))=\lambda_1h+o(h)$; 同理过程 2 贡献 $\lambda_2h+o(h)$; 总的一事件概率为 $(\lambda_1+\lambda_2)h+o(h)$; 两个以上事件为 $o(h)$. 相除并令 $h\downarrow0$,

$$P(\text{来源 1}\mid\text{合并过程在 }t\text{ 附近有一个事件})=\frac{\lambda_1h+o(h)}{(\lambda_1+\lambda_2)h+o(h)}\longrightarrow\frac{\lambda_1}{\lambda_1+\lambda_2}.$$

标签的逐事件独立性来自两个过程在不相交区间上的增量独立.

**注 (稀疏与叠加互逆)**: 定理 5.4.1 说"一个泊松过程按比例拆成两个独立泊松过程", 命题 5.4.3 说"两个独立泊松过程合成一个泊松过程, 且合成后按比例贴回标签". 两句话互为逆操作, 因此很多题目可以任选一个方向做: 要算"某一类的计数"用稀疏, 要算"谁先到"用叠加.

**推广**: 若 $N_1,\ldots,N_m$ 独立, 速率 $\lambda_1,\ldots,\lambda_m$, 则 $\sum_iN_i$ 是速率 $\sum_i\lambda_i$ 的泊松过程, 合并事件来自 $i$ 的概率为 $\lambda_i/\sum_j\lambda_j$.

### 例 (拓展): 两个客服队列合并

队列 A 每小时来 $3$ 个电话, 队列 B 每小时来 $2$ 个电话, 两个泊松过程独立.

1. 合并后每小时平均 $5$ 个, 合并过程是速率 $5$ 的泊松过程.
2. 下一个来电来自 A 的概率是 $3/5$. 这同时是 $P(S_1^{(A)}<S_1^{(B)})$ (见 §5.5.3 的指数竞赛).
3. 合并后 $1$ 小时内恰有 $4$ 个电话的概率为 $e^{-5}5^4/4!$, 与来源如何分配无关; 若要问"其中恰有 $3$ 个来自 A", 则再乘 $\binom43(3/5)^3(2/5)$.

---

## 5.5 应用: 优惠券、指数竞赛与谁先达标

### 5.5.1 优惠券收集的 Poisson 化 (Poissonization)

有 $m$ 种优惠券, 每次抽取独立地以概率 $p_j$ 得到类型 $j$, 其中 $p_j>0$, $\sum_{j=1}^mp_j=1$. 令 $K$ 为"集齐全部 $m$ 种"所需的抽取次数. 直接求 $K$ 的分布很麻烦 (需要容斥), 但用泊松过程可以把它化成"独立指数时钟取最大"的问题.

构造: 取一个独立的速率 $1$ 的泊松钟 (ground process), 在每次钟响时刻独立地抽一张优惠券, 类型分布为 $(p_1,\ldots,p_m)$. 令 $M_j(t)$ 为到 $t$ 时刻已收集到的类型 $j$ 张数. 由稀疏定理 (定理 5.4.1), $M_1,\ldots,M_m$ 是相互独立的泊松过程, 速率分别为 $p_1,\ldots,p_m$.

令

$$X_j=\inf\{t:M_j(t)\ge1\}$$

为类型 $j$ 第一次出现的时刻. 由定理 5.3.1, $X_j\sim\operatorname{Exp}(p_j)$, 且 $X_1,\ldots,X_m$ 相互独立. 集齐全部类型的时刻是

$$X=\max_{1\le j\le m}X_j .$$

于是

$$P(X\le t)=\prod_{j=1}^mP(X_j\le t)=\prod_{j=1}^m\bigl(1-e^{-p_jt}\bigr),$$

再由尾积分公式,

$$EX=\int_0^\infty P(X>t)\,dt=\int_0^\infty\Bigl[1-\prod_{j=1}^m\bigl(1-e^{-p_jt}\bigr)\Bigr]dt.$$

**把 $EX$ 与 $EK$ 联系起来**: 令 $T_1,T_2,\ldots$ 为速率 $1$ 的地面过程 (ground process) 的间隔时间. 抽到的类型序列与这些间隔时间独立 (类型是独立抽取的, 与钟响时刻无关), 所以 $K$ 与 $(T_i)_{i\ge1}$ 独立, 并且

$$X=\sum_{i=1}^K T_i .$$

由于 $ET_1=1$, 用条件期望 (随机和的期望; 本质是 Wald 恒等式),

$$EX=E\bigl[E[X\mid K]\bigr]=E\bigl[K\cdot ET_1\bigr]=EK.$$

因此

$$EK=\int_0^\infty\Bigl[1-\prod_{j=1}^m\bigl(1-e^{-p_jt}\bigr)\Bigr]dt.$$

**证明要点回顾**: ① 稀疏把"抽券"变成 $m$ 条独立泊松流; ② 首达时间独立指数; ③ 集齐时刻是最大值, 其分布由 CDF 乘积给出; ④ 用尾积分与随机和期望把 "时间" 换回 "次数".

**拓展 (合理性检验)**: 取 $m=1$, 公式给

$$EK=\int_0^\infty\bigl(1-(1-e^{-t})\bigr)dt=\int_0^\infty e^{-t}dt=1,$$

符合"只有一种券, 抽一次就集齐". 取等概率 $p_j=1/m$, 则

$$EK=\int_0^\infty\Bigl[1-\bigl(1-e^{-t/m}\bigr)^m\Bigr]dt=m\int_0^\infty\Bigl[1-\bigl(1-e^{-u}\bigr)^m\Bigr]du .$$

把被积函数按二项式展开: $1-(1-e^{-u})^m=\sum_{k=1}^m\binom mk(-1)^{k+1}e^{-ku}$, 逐项积分得

$$EK=m\sum_{k=1}^m\binom mk\frac{(-1)^{k+1}}{k}=mH_m,\qquad H_m=1+\frac12+\cdots+\frac1m .$$

这正是经典的"等概率优惠券收集期望 $mH_m$". 这里用中间量 $X$ (连续时间) 证出了离散计数 $K$ 的期望 — 这就是"Poisson 化"的威力: 把离散的"第几次"换成连续的"第几时刻", 独立性与指数无记忆性就都能用上.

### 5.5.2 恰好出现一次的类型

沿用上面的设定: 在集齐的时刻, 令 $I_i$ 为"类型 $i$ **恰好出现一次**"的示性变量, 则

$$E\Bigl[\sum_{i=1}^mI_i\Bigr]=\sum_{i=1}^mP(I_i=1),$$

即"恰好出现一次的类型数"的期望等于逐个类型算概率再相加 (期望的线性性, 不需要独立性).

设 $S_i^{(2)}$ 为类型 $i$ 的第二张券的到达时刻. 由于 $M_i$ 是速率 $p_i$ 的泊松过程, $S_i^{(2)}\sim\operatorname{Gamma}(2,p_i)$, 密度为

$$f_{S_i^{(2)}}(x)=p_i^2xe^{-p_ix},\qquad x>0 .$$

关键观察: **类型 $i$ 恰好出现一次, 当且仅当在类型 $i$ 的第二张券到达之前, 其他每一种类型都已经出现过**:

$$\{I_i=1\}=\bigcap_{j\ne i}\bigl\{X_j<S_i^{(2)}\bigr\}.$$

**理由**: 若存在 $j\ne i$ 使 $X_j>S_i^{(2)}$, 则集齐时刻 $X=\max_kX_k\ge X_j>S_i^{(2)}$, 所以在集齐之前类型 $i$ 的第一、第二张券都已到达, 类型 $i$ 至少出现两次. 反之, 若对一切 $j\ne i$ 都有 $X_j<S_i^{(2)}$, 则 $X=\max\bigl(X_i,\max_{j\ne i}X_j\bigr)<S_i^{(2)}$, 即在集齐时刻类型 $i$ 的第二张券还没到, 期间只出现第一张, 故类型 $i$ 恰出现一次.

由 $X_j$ ($j\ne i$) 与 $S_i^{(2)}$ 的独立性, 对 $S_i^{(2)}$ 的密度积分:

$$P(I_i=1)=\int_0^\infty P\bigl(X_j<x\ \forall j\ne i\bigr)f_{S_i^{(2)}}(x)\,dx=\int_0^\infty\Bigl[\prod_{j\ne i}\bigl(1-e^{-p_jx}\bigr)\Bigr]p_i^2xe^{-p_ix}\,dx .$$

因此

$$E\Bigl[\sum_{i=1}^mI_i\Bigr]=\sum_{i=1}^m\int_0^\infty\Bigl[\prod_{j\ne i}\bigl(1-e^{-p_jx}\bigr)\Bigr]p_i^2xe^{-p_ix}\,dx .$$

**拓展 (等概率时的检验)**: 取 $p_j=1/m$, 单个类型的概率为

$$P(I_i=1)=\int_0^\infty\bigl(1-e^{-x/m}\bigr)^{m-1}\frac{x}{m^2}e^{-x/m}dx .$$

令 $x=mu$:

$$P(I_i=1)=\int_0^\infty\bigl(1-e^{-u}\bigr)^{m-1}u\,e^{-u}du=\frac{H_m}{m},$$

最后一个等号可用换元 $v=1-e^{-u}$ 验证 (也可直接展开). 于是恰好出现一次的类型数的期望是 $m\cdot\frac{H_m}{m}=H_m$. 与 $EK=mH_m$ 对照: 两个期望之比为 $\frac{H_m}{mH_m}=\frac1m$, 即平均每张"集齐所需的券"中约有 $1/m$ 张属于"恰好出现一次"的类型. 这个自洽检验说明上面的积分公式没有漏项.

### 5.5.3 独立指数钟的竞赛 (exponential race)

**命题 5.5.1 (两个指数时钟)**: 若 $X_1\sim\operatorname{Exp}(\lambda_1)$, $X_2\sim\operatorname{Exp}(\lambda_2)$ 且相互独立, 则

$$P(X_1<X_2)=\frac{\lambda_1}{\lambda_1+\lambda_2}.$$

**证明**: 对 $X_1$ 的取值积分 (全概率公式的连续版本):

$$P(X_1<X_2)=\int_0^\infty P(X_2>x)\,f_{X_1}(x)\,dx=\int_0^\infty e^{-\lambda_2x}\,\lambda_1e^{-\lambda_1x}\,dx=\frac{\lambda_1}{\lambda_1+\lambda_2}.$$

**注 (不打平)**: 因 $X_1,X_2$ 连续且独立, $P(X_1=X_2)=0$, 故 $P(X_2<X_1)=1-P(X_1<X_2)=\lambda_2/(\lambda_1+\lambda_2)$. 结论只依赖速率之比: 谁快, 谁更可能先响, 概率与速率成正比.

**命题 5.5.2 (最小值与胜者时钟)**: 设 $X_1,\ldots,X_m$ 相互独立, $X_i\sim\operatorname{Exp}(\lambda_i)$. 则

$$X_{\min}:=\min_{1\le i\le m}X_i\sim\operatorname{Exp}\Bigl(\sum_{i=1}^m\lambda_i\Bigr),$$

且

$$P(X_{\min}=X_i)=\frac{\lambda_i}{\sum_{j=1}^m\lambda_j}.$$

**证明 (最小值)**: 对 $x\ge0$, 由独立性,

$$P(X_{\min}>x)=P(X_1>x,\ldots,X_m>x)=\prod_{i=1}^mP(X_i>x)=\prod_{i=1}^me^{-\lambda_ix}=\exp\Bigl\{-x\sum_{i=1}^m\lambda_i\Bigr\},$$

这正是速率 $\sum_i\lambda_i$ 的指数分布的生存函数.

**证明 (胜者)**: 固定 $i$. 令 $Y=\min_{j\ne i}X_j$. 由已证的最小值结论, $Y\sim\operatorname{Exp}\bigl(\sum_{j\ne i}\lambda_j\bigr)$; 又 $Y$ 只依赖 $X_j$ ($j\ne i$), 与 $X_i$ 独立. 对 $X_i$ 与 $Y$ 用命题 5.5.1:

$$P(X_{\min}=X_i)=P(X_i<Y)=\frac{\lambda_i}{\lambda_i+\sum_{j\ne i}\lambda_j}=\frac{\lambda_i}{\sum_{j=1}^m\lambda_j}.$$

**拓展 (最小值与胜者独立)**: 更强的事实是: 事件 $\{X_{\min}=X_i\}$ 与随机变量 $X_{\min}$ 相互独立. **证明**: 对 $t\ge0$,

$$P\bigl(X_{\min}=X_i,\ X_{\min}>t\bigr)=P\bigl(X_i>t,\ X_j>t\ \forall j\ne i,\ X_i<X_j\ \forall j\ne i\bigr).$$

对 $X_i=s\in(t,\infty)$ 积分:

$$\int_t^\infty\Bigl(\prod_{j\ne i}e^{-\lambda_js}\Bigr)\lambda_ie^{-\lambda_is}\,ds=\lambda_i\int_t^\infty e^{-(\sum_j\lambda_j)s}ds=\frac{\lambda_i}{\sum_j\lambda_j}e^{-(\sum_j\lambda_j)t},$$

右端恰为 $P(X_{\min}=X_i)\cdot P(X_{\min}>t)$. 这正是独立性的定义 (对一切 $t$). 这个事实在模拟算法中很有用: 可以先抽"谁赢", 再独立地抽"赢的时间".

**例 (拓展)**: 三个独立的指数钟, 速率分别为 $1,2,3$.

1. 最早响的平均时间 $=1/(1+2+3)=1/6$.
2. 钟 2 最先响的概率 $=2/6=1/3$.
3. 若已知最早响的是钟 2, 它的响时仍服从 $\operatorname{Exp}(6)$ (由上面的独立性).

### 5.5.4 哪个泊松过程先达标

设 $N_1,N_2$ 是独立的泊松过程, 速率 $\lambda_1,\lambda_2$. 记 $S_n^{(1)}$ 为过程 1 的第 $n$ 次事件时刻, $S_m^{(2)}$ 为过程 2 的第 $m$ 次事件时刻. 问: **过程 1 先凑满 $n$ 次, 还是过程 2 先凑满 $m$ 次?**

由叠加 (命题 5.4.3), 合并过程是速率 $\lambda_1+\lambda_2$ 的泊松过程, 且每个合并事件独立地以概率

$$p=\frac{\lambda_1}{\lambda_1+\lambda_2}$$

来自过程 1. 于是"比到达时刻"化成了"数合并序列里的标签":

**断言**: $S_n^{(1)}<S_m^{(2)}$ 当且仅当在合并过程的**前 $n+m-1$ 个**事件中, 至少有 $n$ 个来自过程 1.

**证明**: 设前 $n+m-1$ 个合并事件中类型 1 的个数为 $A$.

- 若 $A\ge n$: 第 $n$ 个类型 1 事件一定出现在前 $n+m-1$ 个合并事件之内. 设它在合并序列中的序号为 $k\le n+m-1$. 在它之前, 类型 2 的个数为 $k-n\le m-1$, 所以第 $m$ 个类型 2 事件尚未发生, 即 $S_n^{(1)}<S_m^{(2)}$.
- 若 $A\le n-1$: 前 $n+m-1$ 个合并事件中类型 2 的个数为 $n+m-1-A\ge m$, 故第 $m$ 个类型 2 事件在序号 $\le n+m-1$ 处已经发生; 而类型 1 的个数不足 $n$, 第 $n$ 个类型 1 事件尚未发生, 故 $S_m^{(2)}<S_n^{(1)}$.

两种情形互补, 且因事件时刻连续, 不可能同时达标 (概率 $0$). 所以

$$P\bigl(S_n^{(1)}<S_m^{(2)}\bigr)=P(A\ge n)=\sum_{k=n}^{n+m-1}\binom{n+m-1}{k}p^k(1-p)^{n+m-1-k},$$

其中 $A\sim\operatorname{Bin}(n+m-1,p)$.

**特例检验**:

- $n=m=1$: 和为 $k=1$ 一项, 得 $p=\lambda_1/(\lambda_1+\lambda_2)$, 与命题 5.5.1 一致.
- $n=2,m=1$: 和为 $k=2$ 一项, 得 $p^2$ — 前两个合并事件必须都来自过程 1, 直观正确.
- $n=m$ 且 $p=1/2$: 由对称性应有 $1/2$; 二项分布对称性给出 $\sum_{k=n}^{2n-1}\binom{2n-1}{k}2^{-(2n-1)}=1/2$, 因为 $\binom{2n-1}{k}$ 关于 $k=n-1/2$ 对称.

**易错**: 不要写成 $\sum_{k=n}^{n+m}\binom{n+m}{k}$ — 只需看前 $n+m-1$ 个事件. 第 $n+m$ 个合并事件不可能影响"谁先达标" (在它之前必有一方已经达标).

---

## 5.6 给定总次数后的到达时刻: 均匀点的次序统计量

本节回答一个非常"反直觉但极有用"的问题: 如果已经知道 $[0,t]$ 内一共来了 $n$ 次, 这些到达时刻落在哪里? 结论是: 它们的位置分布与"在 $[0,t]$ 上独立均匀撒 $n$ 个点再排序"完全相同 — 与速率 $\lambda$ 无关.

### 命题 5.6.1: 区间里恰好一次时, 到达时刻均匀

设 $N$ 是速率 $\lambda$ 的泊松过程, $0\le s\le t$. 给定 $N(t)=1$, 唯一的到达时刻服从 $[0,t]$ 上的均匀分布:

$$S_1\mid\{N(t)=1\}\sim\operatorname{Unif}[0,t].$$

**证明**: 对 $0\le s\le t$,

$$P(S_1\le s\mid N(t)=1)=\frac{P\bigl(N(s)=1,\ N(t)-N(s)=0\bigr)}{P(N(t)=1)}=\frac{\bigl(\lambda se^{-\lambda s}\bigr)\bigl(e^{-\lambda(t-s)}\bigr)}{\lambda te^{-\lambda t}}=\frac{s}{t},$$

其中分子用独立增量把 $(0,s]$ 与 $(s,t]$ 拆开. 右端是 $\operatorname{Unif}[0,t]$ 的累积分布函数. 结论与 $\lambda$ 无关: 速率只影响"有没有一次", 不影响"那一次在哪".

### 定义 5.6.2: 次序统计量

设 $Y_1,\ldots,Y_n$ 是实值随机变量. 把它们从小到大排列为

$$Y_{(1)}\le Y_{(2)}\le\cdots\le Y_{(n)},$$

其中 $Y_{(k)}$ 是 $Y_1,\ldots,Y_n$ 中第 $k$ 小的值, 称为第 $k$ 个**次序统计量 (order statistic)**. 若原样本连续, 则几乎必然没有并列, 可写成严格不等式 $Y_{(1)}<\cdots<Y_{(n)}$.

### 命题 5.6.3: 全部次序统计量的联合密度

设 $Y_1,\ldots,Y_n$ 独立同分布, 密度为 $f$. 则 $(Y_{(1)},\ldots,Y_{(n)})$ 的联合密度为

$$f_{Y_{(1)},\ldots,Y_{(n)}}(y_1,\ldots,y_n)=n!\prod_{i=1}^nf(y_i),\qquad y_1<y_2<\cdots<y_n,$$

在有序区域之外密度为 $0$.

**证明**: 取严格递增的 $y_1<\cdots<y_n$ 与各分量的小邻域. 有序向量落在这些邻域中, 当且仅当原始向量 $(Y_1,\ldots,Y_n)$ 落在这些值的某个排列所对应的邻域中: 共有 $n!$ 个排列, 每个排列对应的原像区域互不相交 (因 $y_i$ 互异). 由于 $Y_i$ 独立同分布, 联合密度为 $\prod_if(y_i)$, 且在每个排列下数值相同; 把 $n!$ 份相等的贡献相加, 得 $n!\prod_if(y_i)$. 连续分布下出现相等坐标的概率为 $0$, 故可以忽略边界.

**特例 (均匀分布)**: 若 $Y_1,\ldots,Y_n$ 独立同分布为 $\operatorname{Unif}[0,t]$, 则 $f\equiv1/t$,

$$f_{Y_{(1)},\ldots,Y_{(n)}}(y_1,\ldots,y_n)=\frac{n!}{t^n},\qquad 0<y_1<\cdots<y_n<t;$$

即有序区域上的密度是常数 — 这解释了为什么后面条件到达时刻的密度也是常数.

### 定理 5.6.4: 给定 $N(t)=n$, 到达时刻是均匀次序统计量

给定 $N(t)=n$, 到达时刻向量

$$(S_1,S_2,\ldots,S_n)$$

与 $n$ 个独立 $\operatorname{Unif}[0,t]$ 随机变量的次序统计量同分布. 等价地, 其条件联合密度为

$$f_{S_1,\ldots,S_n\mid N(t)=n}(s_1,\ldots,s_n)=\frac{n!}{t^n},\qquad 0<s_1<s_2<\cdots<s_n<t,$$

在有序区域之外为 $0$.

**证明**: 取 $0<s_1<\cdots<s_n<t$, 在它们附近各发生一次事件, 且 $(0,t]$ 内其余部分不发生事件. 把到达间隔写出来: $T_1=s_1$, $T_2=s_2-s_1$, $\ldots$, $T_n=s_n-s_{n-1}$, 而 $\{N(t)=n\}$ 还要求 $(s_n,t]$ 内无事件. 于是联合 "密度 × 无事件概率" 为

$$\lambda e^{-\lambda s_1}\cdot\lambda e^{-\lambda(s_2-s_1)}\cdots\lambda e^{-\lambda(s_n-s_{n-1})}\cdot e^{-\lambda(t-s_n)}=\lambda^ne^{-\lambda t}.$$

(指数全部相消, 只剩 $\lambda^ne^{-\lambda t}$.) 除以

$$P(N(t)=n)=e^{-\lambda t}\frac{(\lambda t)^n}{n!},$$

得到

$$f_{S_1,\ldots,S_n\mid N(t)=n}(s_1,\ldots,s_n)=\frac{\lambda^ne^{-\lambda t}}{e^{-\lambda t}(\lambda t)^n/n!}=\frac{n!}{t^n},$$

在有序单纯形 $0<s_1<\cdots<s_n<t$ 上成立. 这正是命题 5.6.3 中 $n$ 个 $\operatorname{Unif}[0,t]$ 的次序统计量的联合密度.

### 注 5.6.5: 有序与无序两种表述

若 $Y_1,\ldots,Y_n$ 独立同分布为 $\operatorname{Unif}[0,t]$, 则

$$(S_1,\ldots,S_n)\mid\{N(t)=n\}\overset{d}{=}\bigl(Y_{(1)},\ldots,Y_{(n)}\bigr);$$

而若只看**无序的集合**,

$$\{S_1,\ldots,S_n\}\mid\{N(t)=n\}\overset{d}{=}\{Y_1,\ldots,Y_n\}.$$

两种说法都对, 但用途不同: 要算"第 $k$ 个到达时刻的分布"用有序版; 要算"在某个位置区间里有几个点"用无序版 (它直接给出二项计数).

**易错**: $(S_1,\ldots,S_n)$ 在条件 $N(t)=n$ 下**不是** $n$ 个独立均匀变量, 而是它们的次序统计量 — 分量之间有严格的大小顺序, 因而强相关. 把 $S_1,\ldots,S_n$ 当成独立同分布均匀变量去乘概率, 是本章最常见的错误.

### 拓展 (由条件均匀性推出的常用结论)

以下都是定理 5.6.4 的直接推论, 考试中很常用.

**(1) 给定总次数, 某子区间的计数是二项分布**: 对 $0<s<t$,

$$N(s)\mid\{N(t)=n\}\sim\operatorname{Bin}\Bigl(n,\frac st\Bigr).$$

**证明**: 由定理 5.6.4, 给定 $N(t)=n$ 时, $n$ 个到达位置是 $n$ 个独立 $\operatorname{Unif}[0,t]$; 每个点落在 $[0,s]$ 的概率为 $s/t$, 落点相互独立, 故落在 $[0,s]$ 的个数服从 $\operatorname{Bin}(n,s/t)$. 也可直接用独立增量验证:

$$P(N(s)=k\mid N(t)=n)=\frac{P(N(s)=k)P(N(t)-N(s)=n-k)}{P(N(t)=n)}=\binom nk\Bigl(\frac st\Bigr)^k\Bigl(1-\frac st\Bigr)^{n-k}.$$

这和第 3 章"给定 Poisson 总数后二项分解"是同一件事, 只是那里讲的是随机变量, 这里讲的是到达位置.

**(2) 次序统计量的期望**: 若 $Y_{(k)}$ 是 $n$ 个 $\operatorname{Unif}[0,t]$ 的第 $k$ 个次序统计量, 则

$$E Y_{(k)}=\frac{kt}{n+1}.$$

**证明思路**: 用"第 $k$ 个次序统计量的分布是 Beta"或对称性: 把 $[0,t]$ 用 $n$ 个点分成 $n+1$ 段, 由对称性各段期望长度相同, 总和 $t$, 故每段平均 $t/(n+1)$, 而 $E Y_{(k)}$ 是前 $k$ 段之和. 于是 $E[S_k\mid N(t)=n]=kt/(n+1)$, 特别地平均最后一个到达时刻是 $nt/(n+1)$ (而不是 $t$).

**(3) 全部落在前半段的概率**: 给定 $N(t)=n$, 全部到达都在 $[0,t/2]$ 的概率为 $(1/2)^n$ (每个点独立地以 $1/2$ 落入前半段).

**(4) 模拟算法 (逆变换 inverse transform + 排序)**: 要生成"给定 $N(t)=n$ 时的到达时刻", 只需生成 $n$ 个独立 $\operatorname{Unif}[0,t]$ 并排序; 若要生成完整泊松过程的路径, 则先抽 $N(t)\sim\operatorname{Poisson}(\lambda t)$, 再按上述方法撒点 — 这与 §5.3 的"指数间隔"生成法给出同分布的路径, 但计算上更简单.

### 命题 5.6.6: 条件于第 $n$ 次到达时刻 $S_n=t$

因为 $P(S_n=t)=0$, "给定 $S_n=t$" 应理解为在 $S_n$ 的密度处的正则条件分布 (regular conditional distribution). 在这个意义下, 给定 $S_n=t$, 向量

$$(S_1,\ldots,S_{n-1})$$

与 $n-1$ 个独立 $\operatorname{Unif}[0,t]$ 的次序统计量同分布, 条件密度为

$$f_{S_1,\ldots,S_{n-1}\mid S_n=t}(s_1,\ldots,s_{n-1})=\frac{(n-1)!}{t^{n-1}},\qquad 0<s_1<\cdots<s_{n-1}<t.$$

**证明**: 由定理 5.3.1 的联合密度 (在 $0<s_1<\cdots<s_n$ 上)

$$f_{S_1,\ldots,S_n}(s_1,\ldots,s_n)=\lambda^ne^{-\lambda s_n},$$

以及 $S_n$ 的密度

$$f_{S_n}(t)=\frac{\lambda^n}{(n-1)!}t^{n-1}e^{-\lambda t},$$

条件密度是联合密度除以边缘密度 (在 $s_n=t$ 处):

$$f_{S_1,\ldots,S_{n-1}\mid S_n=t}(s_1,\ldots,s_{n-1})=\frac{\lambda^ne^{-\lambda t}}{\lambda^nt^{n-1}e^{-\lambda t}/(n-1)!}=\frac{(n-1)!}{t^{n-1}}.$$

这正是 $n-1$ 个 $\operatorname{Unif}[0,t]$ 的次序统计量密度.

**注 (与定理 5.6.4 的区别)**: 定理 5.6.4 是"固定时间窗口, 随机次数"; 命题 5.6.6 是"固定次数, 随机时间窗口" (把最后一点钉在 $t$). 后者相当于前者少一个点: 给定最后一个点在 $t$, 前面的 $n-1$ 个点就是 $[0,t]$ 上的均匀次序统计量. 两句话都不要与"$S_1,\ldots,S_n$ 独立均匀"混淆.

### 例 (拓展): 条件均匀性的典型计算

设到达率 $\lambda$ 任意, 已知 $[0,1]$ 内恰有 $3$ 次到达.

1. 三次都在前半小时的概率: $(1/2)^3=1/8$.
2. 第 $2$ 次到达时刻的期望: $E[S_2\mid N(1)=3]=2\cdot1/(3+1)=1/2$.
3. 最晚一次到达的平均时刻: $3/4$.
4. 恰有 $1$ 次落在前半小时的概率: $\binom31(1/2)^3=3/8$.
5. 已知 $S_3=1$, 则前两次到达的联合密度为 $2!/1^2=2$ ($0<s_1<s_2<1$), 且 $E[S_1\mid S_3=1]=1/4$.

这些答案都**不含** $\lambda$ — 这是条件均匀性最实用的地方: 只要知道总数, 速率就"失效"了.

---

## 5.7 非齐次泊松过程: 速率随时间变化

早高峰的地铁站、午餐时段的餐厅、晚间高峰的网站, 到达速率随时间明显变化. 此时"平稳增量"不再成立, 要把常数 $\lambda$ 换成强度函数 (intensity function) $\lambda(t)$.

### 定义 5.7.1: 非齐次泊松过程

计数过程 $\{N(t):t\ge0\}$ 称为强度函数为 $\lambda(t)\ge0$ 的**非齐次泊松过程 (nonhomogeneous Poisson process, NHPP)**, 若

1. $N(0)=0$;
2. 具有独立增量;
3. 对每个固定 $t$, 当 $h\downarrow0$ 时

$$P\bigl(N(t+h)-N(t)=1\bigr)=\lambda(t)h+o(h);$$

4. 对每个固定 $t$, 当 $h\downarrow0$ 时

$$P\bigl(N(t+h)-N(t)\ge2\bigr)=o(h).$$

当 $\lambda(t)\equiv\lambda$ 为常数时, 退化为齐次泊松过程.

**与齐次定义的区别**: 这里**没有**平稳增量 — 局部概率 $\lambda(t)h$ 依赖 $t$. 独立增量仍然保留. 因此 NHPP 的间隔时间一般不独立同分布 (甚至不独立), 不能直接套用定理 5.3.1.

**注释 (一致性与记号)**: 上面的 $o(h)$ 是对每个固定 $t$ 取的极限. 有些教材要求它在有界时间区间上对 $t$ 一致成立 (更强的局部一致性); 本课按逐点条件理解即可, 这不影响后面所有结论的形式.

### 命题 5.7.2: 时变保留概率的稀疏 (time-dependent thinning)

设 $\tilde N$ 是速率 $\Lambda$ 的**齐次**泊松过程. 设在时刻 $t$ 发生的事件独立地以概率 $p(t)$ 被保留 (retained), 以 $1-p(t)$ 被丢弃, 各事件的保留决定相互独立, 且与过程本身无关. 则保留过程 $\{N(t)\}$ 是强度为

$$\lambda(t)=\Lambda p(t)$$

的非齐次泊松过程.

**证明**: 先看局部行为. 在 $(t,t+h]$ 内, 地面过程 (ground process) 恰有一个事件的概率为 $\Lambda h+o(h)$; 该事件被保留的概率为 $p(t)+o(1)$ (设 $p$ 连续; 事件时刻与 $t$ 的偏差是 $o(1)$, 故保留概率趋于 $p(t)$). 因此

$$P\bigl(N(t+h)-N(t)=1\bigr)=\bigl(\Lambda h+o(h)\bigr)\bigl(p(t)+o(1)\bigr)+o(h)=\Lambda p(t)h+o(h).$$

被保留两个及以上事件必须先有两个及以上地面事件, 概率为 $o(h)$. 独立增量: 不相交区间上的地面增量独立, 各事件的保留决定也独立, 故保留过程在不相交区间上的增量独立. 因此保留过程满足定义 5.7.1, 强度为 $\Lambda p(t)$.

**注 (与齐次稀疏的关系)**: 若 $p(t)\equiv p$ 为常数, 就回到定理 5.4.1 的单类情形, 强度为 $\Lambda p$. 时变版本的新意只在于"保留概率随时刻变", 但局部计算完全相同.

**拓展 (保留与丢弃都独立且为 NHPP)**: 设事件以概率 $p(t)$ 保留、以 $1-p(t)$ 丢弃, 则保留过程与丢弃过程是**相互独立**的 NHPP, 强度分别为 $\Lambda p(t)$ 与 $\Lambda(1-p(t))$. 证明与定理 5.4.1 的两类分裂完全平行: 固定 $t$, 给定 $\tilde N(t)=m+n$ 时保留数服从 $\operatorname{Bin}(m+n,\bar p(t))$, 其中 $\bar p(t)=\frac1t\int_0^tp(s)ds$; 乘上 Poisson 概率后因子分解即得独立性与各自的 Poisson 边际; 对区间重复即得过程层面. 原文只陈述保留侧, 这里补全丢弃侧以便对照.

### 命题 5.7.3: 非齐次泊松过程的叠加与来源识别

设 $N,M$ 是相互独立的非齐次泊松过程, 强度分别为 $\lambda(t)$ 与 $\mu(t)$. 则

$$N^*(t):=N(t)+M(t)$$

是强度为 $\lambda(t)+\mu(t)$ 的非齐次泊松过程; 并且给定 $N^*$ 在时刻 $t$ 发生了一个事件, 它来自 $N$ 的概率为

$$\frac{\lambda(t)}{\lambda(t)+\mu(t)}.$$

**证明 (强度相加)**: 在 $(t,t+h]$ 内, "恰有一个 $N$-事件且无 $M$-事件"的概率为

$$\bigl(\lambda(t)h+o(h)\bigr)\bigl(1-\mu(t)h+o(h)\bigr)=\lambda(t)h+o(h);$$

"恰有一个 $M$-事件且无 $N$-事件"贡献 $\mu(t)h+o(h)$; "两边各有一个"或"某一边有两个以上"的总概率为 $o(h)$. 所以

$$P\bigl(N^*(t+h)-N^*(t)=1\bigr)=\bigl(\lambda(t)+\mu(t)\bigr)h+o(h),\qquad P\bigl(N^*(t+h)-N^*(t)\ge2\bigr)=o(h).$$

独立增量由 $N,M$ 的独立增量与相互独立性继承. 故 $N^*$ 是强度 $\lambda+\mu$ 的 NHPP.

**证明 (来源概率)**: 把上面第一个一阶项除以总的一阶项:

$$\frac{\lambda(t)h+o(h)}{(\lambda(t)+\mu(t))h+o(h)}\longrightarrow\frac{\lambda(t)}{\lambda(t)+\mu(t)}\qquad(h\downarrow0).$$

**注**: 与齐次情形 (命题 5.4.3) 相比, 唯一的区别是比例 $\lambda(t)/(\lambda(t)+\mu(t))$ 现在是**时刻的函数**. 因此"每个事件以多大比例来自哪一路"在不同时段可能不同, 这正符合直观.

### 推论 5.7.4: 受控过程构造 (dominating process)

设 $\lambda(t)\le\Lambda$ 对一切 $t\ge0$ 成立 ($\Lambda$ 为常数). 设 $M$ 是与 $N$ 独立的非齐次泊松过程, 强度为 $\Lambda-\lambda(t)$. 则

$$N^*(t)=N(t)+M(t)$$

是速率为 $\Lambda$ 的**齐次**泊松过程; 并且 $N$ 可以从 $N^*$ 通过"在时刻 $t$ 以概率 $\lambda(t)/\Lambda$ 保留事件"得到.

**证明**: 由命题 5.7.3, $N^*$ 是强度为 $\lambda(t)+\bigl(\Lambda-\lambda(t)\bigr)=\Lambda$ 的 NHPP. 强度为常数 $\Lambda$ 的 NHPP 满足: 对 $0\le s<t$,

$$N^*(t)-N^*(s)\sim\operatorname{Poisson}\Bigl(\int_s^t\Lambda\,du\Bigr)=\operatorname{Poisson}\bigl(\Lambda(t-s)\bigr),$$

且独立增量; 这正是定义 5.2.4, 所以 $N^*$ 是速率为 $\Lambda$ 的齐次泊松过程. 再由命题 5.7.2 (取 $p(t)=\lambda(t)/\Lambda$), 从 $N^*$ 保留即得强度 $\Lambda\cdot\frac{\lambda(t)}{\Lambda}=\lambda(t)$ 的 NHPP. 证毕.

**读法**: 这条推论是**模拟 NHPP 的标准算法** (thinning algorithm): 先用一个大速率 $\Lambda$ 生成齐次泊松过程, 再按 $\lambda(t)/\Lambda$ 的概率逐个保留. 它把"变强度"问题转化为"常数强度 + 接受–拒绝".

### 命题 5.7.5: 多个时变类型的分类

设 $N$ 是速率 $\Lambda$ 的齐次泊松过程. 在事件时刻 $s$, 独立地把该事件归为类型 $i\in\{1,\ldots,k\}$ 的概率为 $p_i(s)$, 其中

$$p_i(s)\ge0,\qquad\sum_{i=1}^kp_i(s)=1,$$

且给定各事件时刻后, 各事件的分类决定条件独立. 令 $N_i(t)$ 为到 $t$ 时刻为止类型 $i$ 的事件数. 则 $N_1,\ldots,N_k$ 是相互独立的非齐次泊松过程, 强度为

$$\lambda_i(s)=\Lambda p_i(s).$$

特别地,

$$N_i(t)\sim\operatorname{Poisson}\Bigl(\Lambda\int_0^tp_i(s)\,ds\Bigr),\qquad EN_i(t)=\Lambda\int_0^tp_i(s)\,ds.$$

**证明 (固定 $t$, 先算联合分布)**: 由定理 5.6.4, 给定 $N(t)=n$, $n$ 个事件时刻 (无序地看) 是 $n$ 个独立 $\operatorname{Unif}[0,t]$ 随机变量. 于是"任取一个事件, 它的时刻 $S$ 落在 $[s,s+ds]$ 且被归为类型 $i$"的概率为

$$P\bigl(S\in ds,\ \text{类型 }i\bigr)=\frac{ds}{t}\,p_i(s),$$

对 $s$ 积分得任一事件归为类型 $i$ 的概率

$$P_i(t)=\frac1t\int_0^tp_i(s)\,ds .$$

给定 $N(t)=n$, 各事件的类型相互独立 (条件独立假设), 故类型计数服从多项分布:

$$P\bigl(N_1(t)=n_1,\ldots,N_k(t)=n_k\ \big|\ N(t)=n\bigr)=\frac{n!}{n_1!\cdots n_k!}\prod_{i=1}^kP_i(t)^{n_i},\qquad \sum_in_i=n.$$

再乘上 $P(N(t)=n)=e^{-\Lambda t}(\Lambda t)^n/n!$:

$$\begin{aligned}
P\bigl(N_1(t)=n_1,\ldots,N_k(t)=n_k\bigr)
&=e^{-\Lambda t}\frac{(\Lambda t)^n}{n!}\cdot\frac{n!}{\prod_in_i!}\prod_iP_i(t)^{n_i}\\
&=\prod_{i=1}^k e^{-\Lambda tP_i(t)}\frac{\bigl(\Lambda tP_i(t)\bigr)^{n_i}}{n_i!},
\end{aligned}$$

最后一步用了 $\sum_iP_i(t)=1$, 从而 $\prod_ie^{-\Lambda tP_i(t)}=e^{-\Lambda t}$. 联合分布分解成 $k$ 个 Poisson 概率之积, 说明 $N_1(t),\ldots,N_k(t)$ 相互独立, 且 $N_i(t)\sim\operatorname{Poisson}\bigl(\Lambda tP_i(t)\bigr)=\operatorname{Poisson}\bigl(\Lambda\int_0^tp_i(s)ds\bigr)$.

**证明 (过程层面)**: 把同样的论证用在任意不相交区间的增量上 (每个区间的类型决定条件独立, 且与过程的增量独立), 得各 $N_i$ 的增量独立、且区间 $(s,t]$ 上的计数服从参数为 $\Lambda\int_s^tp_i(u)\,du$ 的 Poisson 分布, 故 $\{N_i\}$ 是强度 $\Lambda p_i(s)$ 的 NHPP, 且互相独立.

**注 (齐次与"部分齐次")**: 若所有 $p_i(s)\equiv p_i$ 为常数, 就回到齐次分裂 (定理 5.4.1): $N_i$ 是速率 $\Lambda p_i$ 的齐次泊松过程. 时变版本只是把每类的"速率"换成随时间的强度 $\Lambda p_i(s)$.

### 定义 5.7.6: 均值函数 (mean-value function)

对强度为 $\lambda(t)$ 的非齐次泊松过程, 定义

$$m(t)=\int_0^t\lambda(s)\,ds,\qquad t\ge0,$$

称为**均值函数 (mean-value function)** 或**累计强度 (cumulative intensity)**. 它单调非降, $m(0)=0$.

### 定理 5.7.7: 非齐次增量的分布

对 $0\le s<t$,

$$N(t)-N(s)\sim\operatorname{Poisson}\bigl(m(t)-m(s)\bigr)=\operatorname{Poisson}\Bigl(\int_s^t\lambda(u)\,du\Bigr).$$

特别地,

$$EN(t)=\operatorname{Var}\bigl(N(t)\bigr)=m(t)=\int_0^t\lambda(s)\,ds .$$

**证明 (受控过程 + 稀疏)**: 固定 $[s,t]$. 设 $\Lambda\ge\sup_{u\in[s,t]}\lambda(u)$ 是常数 (若 $\lambda$ 在紧区间上有界; 对一般可积强度可用局部有界逼近). 由推论 5.7.4, 存在速率 $\Lambda$ 的齐次泊松过程 $N^*$, 使得 $N$ 是 $N^*$ 按 $p(u)=\lambda(u)/\Lambda$ 保留的结果. 于是

$$N(t)-N(s)\ \Big|\ N^* \sim\operatorname{Bin}\Bigl(N^*(t)-N^*(s),\ \bar p\Bigr),\qquad \bar p=\frac1{t-s}\int_s^tp(u)\,du,$$

再对 $N^*(t)-N^*(s)\sim\operatorname{Poisson}(\Lambda(t-s))$ 混合. 用 Poisson 稀疏 (定理 5.4.1) 或直接计算: 给定总数 $N^*(t)-N^*(s)=n$ 时保留数服从 $\operatorname{Bin}(n,\bar p)$, 与 Poisson$(n)$ 混合后仍是 Poisson, 参数为

$$\Lambda(t-s)\cdot\bar p=\Lambda\int_s^tp(u)\,du=\int_s^t\lambda(u)\,du .$$

这就是所需结论. 期望与方差等于 Poisson 参数, 即 $m(t)-m(s)$; 取 $s=0$ 得 $EN(t)=\operatorname{Var}(N(t))=m(t)$.

**证明 (微分方程, 备用)**: 也可直接写前向方程: 记 $p_k(t)=P(N(t)=k)$, 由局部行为与独立增量,

$$p_0(t+h)=p_0(t)\bigl(1-\lambda(t)h+o(h)\bigr),\qquad p_k(t+h)=p_k(t)\bigl(1-\lambda(t)h\bigr)+p_{k-1}(t)\lambda(t)h+o(h).$$

令 $h\downarrow0$ 得 $p_0'=-\lambda(t)p_0$, $p_k'=-\lambda(t)p_k+\lambda(t)p_{k-1}$. 以 $m(t)=\int_0^t\lambda$ 代入可验证 $p_k(t)=e^{-m(t)}m(t)^k/k!$ 满足方程与初值, 由解的唯一性得 $N(t)\sim\operatorname{Poisson}(m(t))$; 区间情形同理. 这条路线不依赖"受控过程"构造, 但需要更多解方程的工作.

### 例 5.7.8: 热狗摊的顾客到达

以早上 8:00 为 $t=0$, 以小时为单位. 设顾客到达强度为

$$\lambda(t)=\begin{cases}5+5t,&0\le t\le3,\\ 20,&3<t\le5,\\ 20-2(t-5),&5<t\le9.\end{cases}$$

问: 8:30–9:30 这一小时内顾客数 $N(3/2)-N(1/2)$ 的分布, 以及这一小时没有顾客的概率.

**解**: 8:30 对应 $t=1/2$, 9:30 对应 $t=3/2$, 整个区间落在第一段 $[0,3]$ 内. 该区间的平均到达数为

$$\int_{1/2}^{3/2}(5+5t)\,dt=\Bigl[5t+\frac52t^2\Bigr]_{1/2}^{3/2}=\Bigl(\frac{15}{2}+\frac{45}{8}\Bigr)-\Bigl(\frac52+\frac58\Bigr)=10 .$$

所以 $N(3/2)-N(1/2)\sim\operatorname{Poisson}(10)$, 这一小时无顾客的概率为 $e^{-10}\approx4.54\times10^{-5}$.

**拓展 (分段积分练习)**: 用同一强度求 8:00–12:00 ($t\in[0,4]$) 的平均顾客数:

$$\int_0^3(5+5t)\,dt+\int_3^420\,dt=\Bigl[5t+\frac52t^2\Bigr]_0^3+20=\Bigl(15+\frac{45}{2}\Bigr)+20=\frac{115}{2}=57.5 .$$

全天 $t\in[0,9]$ 的平均顾客数:

$$\int_0^3(5+5t)dt+\int_3^520\,dt+\int_5^9\bigl(20-2(t-5)\bigr)dt=37.5+40+\int_0^4(20-2u)\,du=37.5+40+64=141.5 .$$

**易错**: 变强度区间不能用"区间长度 × 某个端点速率"; 一定要积分. 若问"这一小时至少来 1 个"的概率, 是 $1-e^{-10}$; 若问"期望", 是 $10$; 若问"标准差", 是 $\sqrt{10}$.

### 拓展 (讲义外补充): 时间变换与条件到达密度

**(1) 时间变换 (time change)**: 若 $m(t)=\int_0^t\lambda(s)ds$ 严格递增且 $m(t)\to\infty$ (例如 $\lambda(t)>0$ 连续且有正下界), 记其反函数为 $\tau=m^{-1}$. 定义

$$M(u):=N\bigl(\tau(u)\bigr),\qquad u\ge0 .$$

则 $\{M(u)\}$ 是速率 $1$ 的齐次泊松过程.

**证明**: 对 $0\le u_1<u_2$,

$$M(u_2)-M(u_1)=N\bigl(\tau(u_2)\bigr)-N\bigl(\tau(u_1)\bigr)\sim\operatorname{Poisson}\Bigl(\int_{\tau(u_1)}^{\tau(u_2)}\lambda(s)ds\Bigr)=\operatorname{Poisson}(u_2-u_1),$$

且不相交 $u$-区间的增量对应不相交 $t$-区间的增量, 仍相互独立. 由定义 5.2.4, $M$ 是速率 $1$ 的齐次泊松过程.

**读法**: 把"非齐次时间" $t$ 拉直成"累计强度时间" $m(t)$, 泊松过程就变回齐次的. 这是处理 NHPP 的万能变换: 先拉直, 用齐次结论, 再变回来.

**(2) 条件到达密度**: 给定 $N(t)=n$, 到达时刻 $S_1,\ldots,S_n$ (有序) 的联合密度为

$$f_{S_1,\ldots,S_n\mid N(t)=n}(s_1,\ldots,s_n)=n!\prod_{i=1}^n\frac{\lambda(s_i)}{m(t)},\qquad 0<s_1<\cdots<s_n<t .$$

**证明**: 由时间变换, $M$ 在 $[0,m(t)]$ 内有 $n$ 个到达, 它们在 $[0,m(t)]$ 上是均匀次序统计量 (定理 5.6.4), 密度为 $n!/m(t)^n$. 再逐点变回 $s=\tau(u)$, 变换的 Jacobian 为 $du/ds=m'(s)=\lambda(s)$, 且 $m(t)$ 是常数, 故密度变为 $n!\prod_i\lambda(s_i)/m(t)^n$. 直观上, 每个到达点落在 $[s,s+ds]$ 的"权重"是 $\lambda(s)ds/m(t)$, 归一化后即为上述密度.

**推论**: 给定 $N(t)=n$ 时, 若问"落在区间 $A\subseteq[0,t]$ 的到达数", 它服从 $\operatorname{Bin}\bigl(n,\ \int_A\lambda(s)ds/m(t)\bigr)$ — 齐次情形 $s/t$ 的推广.

---

## 5.8 本章方法总结

### 解题流程 (按题目问法选工具)

1. **问固定时间内的次数**: 齐次 $\Rightarrow$ 参数 $\lambda\times$ 区间长度; 非齐次 $\Rightarrow$ 参数 $\int_s^t\lambda(u)du$; 再用 Poisson 概率公式, 并注意区间之间的独立性.
2. **问"等下一次/第 $n$ 次"**: 单次等待用 $\operatorname{Exp}(\lambda)$ (无记忆); 第 $n$ 次用 $S_n\sim\operatorname{Gamma}(n,\lambda)$ 或 $P(S_n\le t)=P(N(t)\ge n)$; 非齐次时改用 $m(t)$, 或做时间变换.
3. **事件带类型/多个来源**: 独立贴标签用稀疏 (速率乘概率, 各类型独立); 多个独立过程合并用叠加 (速率相加, 来源比例 $\lambda_i/\sum\lambda_j$).
4. **比谁先发生**: 独立指数钟用竞赛公式; "第 $n$ 次 vs 第 $m$ 次"用叠加 + 二项计数 (前 $n+m-1$ 个事件).
5. **已知总共来了 $n$ 次**: 到达时刻是 $n$ 个均匀点排序; 子区间计数是二项; 期望位置用 $kt/(n+1)$.
6. **已知第 $n$ 次在 $t$**: 前 $n-1$ 个是 $[0,t]$ 上均匀次序统计量; 条件密度 $(n-1)!/t^{n-1}$.
7. **速率随时间变化**: 先算 $m$, 把问题翻译成齐次情形; 需要模拟时用受控过程 (thinning).

### 常用公式对照表

| 对象 | 齐次 | 非齐次 |
|---|---|---|
| 区间计数 | $N(t)-N(s)\sim\operatorname{Poisson}(\lambda(t-s))$ | $\operatorname{Poisson}\bigl(\int_s^t\lambda(u)du\bigr)$ |
| 均值 / 方差 | $\lambda(t-s)$ | $m(t)-m(s)$ |
| 到 $t$ 的计数 | $\operatorname{Poisson}(\lambda t)$ | $\operatorname{Poisson}(m(t))$ |
| 单次等待 | $\operatorname{Exp}(\lambda)$ | $P(S_1>t)=e^{-m(t)}$ |
| 第 $n$ 次等待 | $\operatorname{Gamma}(n,\lambda)$ | 通过 $m$ 变换, 一般无简单闭式 |
| 分类后强度 | $\lambda p$ | $\Lambda p(t)$ (从速率 $\Lambda$ 的齐次过程稀疏) |
| 合并后强度 | $\lambda_1+\lambda_2$ | $\lambda_1(t)+\lambda_2(t)$ |

---

## 5.9 常见误区

1. **速率与均值混淆**: $\lambda$ 是"每单位时间多少次", 平均等待是 $1/\lambda$. 见"平均每 10 分钟一次"要写 $\lambda=1/10$, 而不是 $\lambda=10$.
2. **把条件概率写成无条件概率**: 命题 5.1.4 的 $\lambda h$ 是 $P(t<X\le t+h\mid X>t)$, 不是 $P(t<X\le t+h)$.
3. **以为边缘分布是 Poisson 就够了**: 泊松过程的定义还包括独立增量; 只知道 $N(t)\sim\operatorname{Poisson}(\lambda t)$ 不能保证过程是泊松过程.
4. **平稳与独立增量混淆**: 齐次过程两者都有; NHPP 只有独立增量, 没有平稳增量; 因此 NHPP 的间隔不同分布.
5. **稀疏后忘记独立**: 稀疏定理不只说"各类还是泊松", 还说"各类**相互独立**". 少了独立性, 联合概率无法相乘.
6. **把条件到达时刻当独立均匀**: 给定 $N(t)=n$, 有序的 $(S_1,\ldots,S_n)$ 是次序统计量 (强相关); 只有**无序集合**才与 $n$ 个独立均匀样本同分布.
7. **用 $S_n=t$ 做普通条件概率**: $P(S_n=t)=0$, 必须用正则条件密度; 结论是前 $n-1$ 个为 $[0,t]$ 上均匀次序统计量.
8. **"谁先达标"多算一项**: 只需看前 $n+m-1$ 个合并事件; 写成 $n+m$ 会重复计入不可能的情形.
9. **变强度区间用端点速率**: 必须积分 $\int_s^t\lambda(u)du$, 不能写成 $\lambda(t)(t-s)$ 或 $\lambda(s)(t-s)$.
10. **优惠券收集直接算容斥**: 用 Poisson 化的 $X=\max_jX_j$ 与尾积分更快; 但要记得 $EX=EK$ 依赖"类型序列与到达间隔独立".

---

## 5.10 与前后章的联系

- **第 2 章**: 指数分布、Gamma 分布、Poisson 分布分别对应"单次等待""等到第 $n$ 次""固定时间内的次数". 本章把这三种分布串成一个过程, 并给出它们之间的精确换算 ($S_n\le t\iff N(t)\ge n$).
- **第 3 章**: 条件分布与条件期望 (全期望公式) 在本章反复使用: 稀疏的固定时刻分解、优惠券收集的 $EX=E[K]ET_1$、条件均匀性的二项计数, 本质上都是"先条件、再平均".
- **第 4 章**: 第 4 章的稀疏 (Poisson 分裂) 与 PGF 技巧在连续时间重现; 第 4 章的"过程在返回时刻重新开始"与本章的强马氏性/指数无记忆是同一思想; 优惠券收集问题在第 4 章 Tut8 中以离散形式出现过, 本章给出连续时间的统一处理.
- **后续 (若有)**: 连续时间马氏链 (CTMC) 用本章的指数等待 + 嵌入链构造: 在每个状态停留 $\operatorname{Exp}(q_i)$ 时间, 再按转移概率跳转. 本章的"指数竞赛 + 最小值"正是 CTMC 的构造砖块.

---

## 5.11 本章自检清单

- [ ] 能默写指数分布的密度、生存函数、MGF、均值、方差, 并说明 $\lambda$ 的含义.
- [ ] 能证明指数分布无记忆, 并说明"唯一性"的证明思路.
- [ ] 能写出泊松过程的两种定义, 并完整证明其等价 (含微分方程解).
- [ ] 能用联合密度法证明间隔 i.i.d. $\operatorname{Exp}(\lambda)$.
- [ ] 能推导 $S_n\sim\operatorname{Gamma}(n,\lambda)$ (两种方法).
- [ ] 能证明稀疏与叠加, 并算出来源概率.
- [ ] 能写出并证明优惠券收集的 $EK$ 公式; 能验证等概率时退化为 $mH_m$.
- [ ] 能证明指数竞赛的胜率与最小值分布; 能算"第 $n$ 次 vs 第 $m$ 次".
- [ ] 能证明"给定 $N(t)=n$ 时到达时刻为均匀次序统计量", 并推出二项计数与 $E[S_k]$.
- [ ] 能证明"给定 $S_n=t$ 时前 $n-1$ 个为均匀次序统计量".
- [ ] 能写出 NHPP 的定义、时变稀疏、叠加、受控过程与均值函数, 并证明增量分布.
- [ ] 能解释为什么 NHPP 的间隔不独立同分布, 以及如何用时间变换把它拉直.

---

