# 题集 — Ch05 Poisson Processes

> 对齐: `Lec/Lec05 probability theory lecture notes Ch05 讲义.md`.
> 含: (1) 课件证明 P1–P21 (2) 练习题 1–9. 本轮对齐重写后的 Ch05 讲义: 补足两定义等价、间隔/到达、稀疏与叠加、Poisson 化优惠券、恰一次类型、达标竞赛、条件次序统计量、NHPP 四件套 (时变稀疏/叠加/受控构造/多类型) 与时间变换.

## 课件证明

### P1. 指数尾概率与矩 (Exp moments)

- **陈述**: **假设** $X\sim\mathrm{Exp}(\lambda)$; **结论** $P(X>x)=e^{-\lambda x}$, $EX=1/\lambda$, $\mathrm{Var}(X)=1/\lambda^2$, $M(u)=\lambda/(\lambda-u)$ ($u<\lambda$).
- **证明**: 对 $x\ge0$，$P(X>x)=\int_x^\infty\lambda e^{-\lambda u}du=e^{-\lambda x}$。非负变量尾积分给 $EX=\int_0^\infty e^{-\lambda x}dx=1/\lambda$；分部积分得 $EX^2=\int_0^\infty x^2\lambda e^{-\lambda x}dx=2/\lambda^2$，故方差为 $2/\lambda^2-(1/\lambda)^2=1/\lambda^2$。最后 $M(u)=\int_0^\infty\lambda e^{-(\lambda-u)x}dx=\lambda/(\lambda-u)$，仅当 $u<\lambda$ 有限。
- **来源**: `Lec/Lec05 probability theory lecture notes Ch05 讲义.md` §5.1

### P2. 指数无记忆

- **陈述**: **结论** $P(X>s+t\mid X>s)=P(X>t)$.
- **证明**: 指数尾函数给 $P(X>s+t)=e^{-\lambda(s+t)}$、$P(X>s)=e^{-\lambda s}>0$，故
  $$P(X>s+t\mid X>s)=\frac{e^{-\lambda(s+t)}}{e^{-\lambda s}}=e^{-\lambda t}=P(X>t).$$
- **来源**: 同上 §5.1

### P3. 泊松过程边际 $N(t)\sim\mathrm{Poisson}(\lambda t)$

- **陈述**: **假设** 定义 A (独立增量, $N(s+t)-N(s)\sim\mathrm{Poisson}(\lambda t)$); **结论** $EN(t)=\mathrm{Var}(N(t))=\lambda t$.
- **证明**: 在定义 $N(s+t)-N(s)\sim\operatorname{Poisson}(\lambda t)$ 中取 $s=0$，得 $N(t)\sim\operatorname{Poisson}(\lambda t)$。$\operatorname{Poisson}(\theta)$ 的均值与方差均为 $\theta$，代入 $\theta=\lambda t$ 即得。
- **来源**: 同上 §5.2

### P4. 两定义等价 (Thm. 5.2.6)

- **陈述**: 定义 A (Poisson 增量) 与定义 B (无穷小) 等价.
- **证明**: A$\Rightarrow$B: $N(h)\sim\operatorname{Poisson}(\lambda h)$，所以 $P(N(h)=1)=\lambda h e^{-\lambda h}=\lambda h+o(h)$，且 $P(N(h)\ge2)=1-e^{-\lambda h}(1+\lambda h)=o(h)$。反向令 $p_k(t)=P(N(t)=k)$。由小区间独立增量，$p_0(t+h)=p_0(t)(1-\lambda h)+o(h)$，从而 $p'_0=-\lambda p_0$、$p_0(0)=1$，解得 $p_0=e^{-\lambda t}$。对 $k\ge1$，
  $$p_k(t+h)=p_k(t)(1-\lambda h)+p_{k-1}(t)\lambda h+o(h),$$
  因而 $p'_k=-\lambda p_k+\lambda p_{k-1}$、$p_k(0)=0$。归纳解此线性微分方程，得到 $p_k(t)=e^{-\lambda t}(\lambda t)^k/k!$。平稳独立增量已在假设中，故满足定义 A。
- **来源**: 同上 §5.2

### P5. 间隔时间 i.i.d. Exp($\lambda$) (Thm. 5.3.1)

- **陈述**: **假设** 齐次泊松速率 $\lambda$; **结论** $T_1,T_2,\ldots$ i.i.d. $\sim\mathrm{Exp}(\lambda)$.
- **证明**: 首次间隔满足 $P(T_1>t)=P(N(t)=0)=e^{-\lambda t}$，故 $T_1\sim\operatorname{Exp}(\lambda)$。对后续间隔，把过程从确定的时刻 $s$ 往后观察：增量过程 $N(s+u)-N(s)$ 与 $s$ 前的过程独立，且因平稳增量具有同一分布。因此，给定过去至第 $n-1$ 次到达的全部信息，下一间隔的尾概率仍为 $e^{-\lambda t}$，不依赖过去。递归应用条件分布因子化，得所有 $T_n$ 独立且同分布为 Exp($\lambda$)。
- **来源**: 同上 §5.3

### P6. 到达时间 Gamma 与计数等价

- **陈述**: **结论** $S_n\sim\mathrm{Gamma}(n,\lambda)$, $\{S_n\le t\}=\{N(t)\ge n\}$.
- **证明**: 因 $S_n$ 为 $n$ 个 i.i.d. Exp($\lambda$) 变量之和，其分布为 Gamma；卷积归纳可得密度 $f_{S_n}(t)=\lambda^nt^{n-1}e^{-\lambda t}/(n-1)!$。另一方面，第 $n$ 次事件不晚于 $t$ 当且仅当截至 $t$ 已发生至少 $n$ 次，即 $\{S_n\le t\}=\{N(t)\ge n\}$。
- **来源**: 同上 §5.3

### P7. 泊松叠加

- **陈述**: **假设** 独立速率 $\lambda_1,\lambda_2$ 的泊松过程; **结论** 和过程速率 $\lambda_1+\lambda_2$, 合并点来自源 1 的概率 $\lambda_1/(\lambda_1+\lambda_2)$.
- **证明**: 在任意长度 $t$ 区间内，独立计数 $N_1(t),N_2(t)$ 的和有 PGF
  $$E[s^{N_1(t)+N_2(t)}]=e^{\lambda_1t(s-1)}e^{\lambda_2t(s-1)}=e^{(\lambda_1+\lambda_2)t(s-1)},$$
  故总数为 $\operatorname{Poisson}((\lambda_1+\lambda_2)t)$。不相交区间上的总增量由独立变量组成且仍独立，合并过程遂为速率和的泊松过程。短区间中来源 1 单次发生概率为 $\lambda_1dt+o(dt)$，总单次概率为 $(\lambda_1+\lambda_2)dt+o(dt)$；相除并令 $dt\to0$，来源概率为 $\lambda_1/(\lambda_1+\lambda_2)$。
- **来源**: 同上 §5.4

### P8. 指数竞赛

- **陈述**: **假设** $X_i\sim\mathrm{Exp}(\lambda_i)$ 独立; **结论** $\min_i X_i\sim\mathrm{Exp}(\sum_i\lambda_i)$, $P(X_i=\min)=\lambda_i/\sum_j\lambda_j$.
- **证明**: 独立性给出
  $$P(\min_iX_i>t)=P(X_1>t,\ldots,X_m>t)=\prod_i e^{-\lambda_it}=e^{-t\sum_i\lambda_i},$$
  所以最小值是速率和的指数变量。两变量时，
  $$P(X_1<X_2)=\int_0^\infty f_{X_1}(x)P(X_2>x)dx=\int_0^\infty\lambda_1e^{-(\lambda_1+\lambda_2)x}dx=\frac{\lambda_1}{\lambda_1+\lambda_2}.$$
  因此一般 $i$ 的胜出概率为 $P(X_i=\min_jX_j)=\lambda_i/\sum_j\lambda_j$。
  对 $m$ 个变量，把其余 $m-1$ 个的最小值视为速率 $\sum_{j\ne i}\lambda_j$ 的指数变量，与 $X_i$ 作两钟比较即可。
- **来源**: 同上 §5.5

### P9. 条件 $N(t)=1$ 时 $S_1$ 均匀

- **陈述**: **结论** $S_1\mid(N(t)=1)\sim\mathrm{Unif}[0,t]$.
- **证明**: 事件 $\{S_1\le s,N(t)=1\}$ 等价于 $(0,s]$ 内恰有一次且 $(s,t]$ 内没有事件。独立增量给其概率为 $(\lambda s e^{-\lambda s})e^{-\lambda(t-s)}$；分母 $P(N(t)=1)=\lambda t e^{-\lambda t}$。相除得 $P(S_1\le s\mid N(t)=1)=s/t$，这是 $\operatorname{Unif}[0,t]$ 的 c.d.f.
- **来源**: 同上 §5.6

### P10. 次序统计量联合密度

- **陈述**: **假设** i.i.d. 密度 $f$; **结论** 有序样本 $(Y_{(1)},\ldots,Y_{(n)})$ 联合密度 $n!\prod f(y_i)$ (有序区域).
- **证明**: 对任意严格递增 $y_1<\cdots<y_n$，有序样本等于某一排列的原始样本。原始向量的联合密度为 $\prod_if(y_i)$；$n!$ 个排列互斥且每个置换的 Jacobian 绝对值为 $1$。将 $n!$ 个密度相加得 $n!\prod_if(y_i)$。连续性保证重复值集合概率为零；有序区域外密度为 $0$。
- **来源**: 同上 §5.6

### P11. 条件到达 = 均匀次序统计 (Thm. 5.6.4)

- **陈述**: **假设** 齐次 Poisson; **结论** 给定 $N(t)=n$, $(S_1,\ldots,S_n)$ 同分布于 $n$ 个 i.i.d. $\mathrm{Unif}[0,t]$ 的次序统计量.
- **证明**: 对 $0<s_1<\cdots<s_n<t$，相邻到达间隔为 $s_1,s_2-s_1,\ldots,s_n-s_{n-1}$，末次到达后还需 $t-s_n$ 无事件。指数间隔密度与末段无事件概率相乘，得到无条件联合密度并要求 $N(t)=n$：$\lambda^ne^{-\lambda t}$。再除以 $P(N(t)=n)=e^{-\lambda t}(\lambda t)^n/n!$，条件密度为 $n!/t^n$。而 $n$ 个 Unif[0,t] 的次序统计量密度正是此式，故两者同分布。
- **来源**: 同上 §5.6

### P12. 非齐次均值函数

- **陈述**: **假设** 强度 $\lambda(t)$, $m(t)=\int_0^t\lambda(s)\,ds$; **结论** $N(t)-N(s)\sim\mathrm{Poisson}(m(t)-m(s))$, $EN(t)=m(t)$.
- **证明**: 令 $m(t)=\int_0^t\lambda(u)du$。小区间无事件概率为 $1-\lambda(t)h+o(h)$、恰一次为 $\lambda(t)h+o(h)$，多次为 $o(h)$；独立增量给出 $p'_0=-\lambda p_0$ 和 $p'_k=-\lambda p_k+\lambda p_{k-1}$。解得 $p_0=e^{-m(t)}$；将 $p_k=e^{-m(t)}m(t)^k/k!$ 代入其微分方程可验证，并满足初值，因此为唯一解。任意区间 $(s,t]$ 由独立增量以 $s$ 为起点，参数即 $m(t)-m(s)$。
- **来源**: 同上 §5.7

### P13. 泊松稀疏 (Thm. 5.4.1)

- **陈述**: **假设** $N$ 为速率 $\lambda$ 的泊松过程, 每个事件独立地以概率 $p$ 标为类型 1、$1-p$ 为类型 2; **结论** $N_1,N_2$ 是相互独立的泊松过程, 速率分别为 $\lambda p$ 与 $\lambda(1-p)$.
- **证明**:
  第一步 (局部行为): 在长度 $h$ 的区间内, "类型 1 恰一个"要求原过程恰一个且标签为 1, 故
  $$P(N_1(h)=1)=p\bigl(\lambda h+o(h)\bigr)+O\bigl(P(N(h)\ge2)\bigr)=p\lambda h+o(h),$$
  而 $P(N_1(h)\ge2)\le P(N(h)\ge2)=o(h)$.
  第二步 (结构): 标签逐事件独立, 且与过程本身独立, 所以 $N_1$ 继承独立增量与平稳增量; 由定义 5.2.5 与定理 5.2.6, $N_1$ 是速率 $\lambda p$ 的泊松过程. 同理 $N_2$ 的速率为 $\lambda(1-p)$.
  第三步 (独立性): 固定 $t$, 给定 $N(t)=m+n$ 时标签计数服从二项分布 $\binom{m+n}{m}p^m(1-p)^n$; 乘上 $P(N(t)=m+n)$ 后
  $$P(N_1(t)=m,N_2(t)=n)=e^{-\lambda pt}\frac{(\lambda pt)^m}{m!}\cdot e^{-\lambda(1-p)t}\frac{(\lambda(1-p)t)^n}{n!},$$
  联合分布因子分解, 故两计数独立. 对任意不相交区间重复同一因子分解 (区间增量独立、标签独立), 得两个过程的联合分布分解, 即过程相互独立.
- **来源**: `Lec/Lec05 … Ch05 讲义.md` §5.4

### P14. 优惠券收集的期望 (Poissonization)

- **陈述**: **假设** 每次抽到类型 $j$ 的概率为 $p_j>0$, $\sum_{j=1}^mp_j=1$; $K$ 为集齐全部 $m$ 种所需次数; **结论**
  $$EK=\int_0^\infty\Bigl[1-\prod_{j=1}^m\bigl(1-e^{-p_jt}\bigr)\Bigr]dt .$$
- **证明**:
  第一步 (连续化): 取速率 $1$ 的泊松钟, 每次钟响独立抽一张券. 令 $M_j(t)$ 为到 $t$ 时刻类型 $j$ 的张数. 由稀疏定理, $M_1,\ldots,M_m$ 是相互独立的泊松过程, 速率分别为 $p_1,\ldots,p_m$.
  第二步 (首达时间): 令 $X_j=\inf\{t:M_j(t)\ge1\}$ 为类型 $j$ 首次出现的时刻. 由定理 5.3.1, $X_j\sim\mathrm{Exp}(p_j)$; 又不同 $j$ 对应独立过程, 故 $X_1,\ldots,X_m$ 相互独立.
  第三步 (集齐时刻): 集齐时刻 $X=\max_jX_j$, 故
  $$P(X\le t)=\prod_{j=1}^m\bigl(1-e^{-p_jt}\bigr),\qquad EX=\int_0^\infty P(X>t)dt=\int_0^\infty\Bigl[1-\prod_{j=1}^m\bigl(1-e^{-p_jt}\bigr)\Bigr]dt .$$
  第四步 (回到次数): 设地面过程间隔为 $T_1,T_2,\ldots$, 则 $X=\sum_{i=1}^KT_i$; 类型序列与 $(T_i)$ 独立, 故 $K\perp\!\!\!\perp(T_i)$. 于是 $E[X\mid K]=K\,ET_1=K$ (因 $ET_1=1$), 取期望得 $EX=EK$.
  第五步 (检验): $m=1$ 时积分为 $\int_0^\infty e^{-t}dt=1$; 等概率 $p_j=1/m$ 时换元 $t=mu$ 并用二项展开, 得 $EK=m\sum_{k=1}^m\binom mk(-1)^{k+1}/k=mH_m$.
- **来源**: 同上 §5.5.1

### P15. 恰好出现一次的类型数

- **陈述**: **假设** 同上, $I_i$ 表示类型 $i$ 在集齐时恰好出现一次; **结论**
  $$P(I_i=1)=\int_0^\infty\Bigl[\prod_{j\ne i}\bigl(1-e^{-p_jx}\bigr)\Bigr]p_i^2xe^{-p_ix}\,dx,\qquad E\Bigl[\sum_{i=1}^mI_i\Bigr]=\sum_{i=1}^mP(I_i=1).$$
- **证明**:
  第一步 (事件刻画): 设 $S_i^{(2)}$ 为类型 $i$ 的第二张券到达时刻. 若存在 $j\ne i$ 使 $X_j>S_i^{(2)}$, 则集齐时刻 $\max_kX_k\ge X_j>S_i^{(2)}$, 集齐前类型 $i$ 至少出现两次; 反之若所有 $X_j<S_i^{(2)}$ ($j\ne i$), 则集齐时刻 $\max(X_i,\max_{j\ne i}X_j)<S_i^{(2)}$, 集齐时类型 $i$ 只出现第一张. 故 $\{I_i=1\}=\bigcap_{j\ne i}\{X_j<S_i^{(2)}\}$.
  第二步 (密度): $S_i^{(2)}\sim\mathrm{Gamma}(2,p_i)$, 密度 $p_i^2xe^{-p_ix}$.
  第三步 (积分): $X_j$ ($j\ne i$) 与 $S_i^{(2)}$ 独立, 对 $S_i^{(2)}$ 的密度积分即得单个概率; 期望的线性性给出求和公式.
  第四步 (检验): 等概率 $p_j=1/m$ 时, 令 $x=mu$ 得 $P(I_i=1)=\int_0^\infty(1-e^{-u})^{m-1}ue^{-u}du=H_m/m$, 与 $EK=mH_m$ 相容 (期望比例为 $1/m$).
- **来源**: 同上 §5.5.2

### P16. 两个泊松过程谁先达标

- **陈述**: **假设** $N_1,N_2$ 独立, 速率 $\lambda_1,\lambda_2$, $p=\lambda_1/(\lambda_1+\lambda_2)$; **结论**
  $$P\bigl(S_n^{(1)}<S_m^{(2)}\bigr)=\sum_{k=n}^{n+m-1}\binom{n+m-1}{k}p^k(1-p)^{n+m-1-k}=P\bigl(\mathrm{Bin}(n+m-1,p)\ge n\bigr).$$
- **证明**:
  第一步 (叠加): 合并过程 $N_1+N_2$ 是速率 $\lambda_1+\lambda_2$ 的泊松过程, 每个合并事件独立地以概率 $p$ 来自过程 1.
  第二步 (等价刻画): 设 $A$ 为前 $n+m-1$ 个合并事件中类型 1 的个数. 若 $A\ge n$, 第 $n$ 个类型 1 出现在序号 $k\le n+m-1$ 处, 此前类型 2 只有 $k-n\le m-1$ 个, 故 $S_n^{(1)}<S_m^{(2)}$; 若 $A\le n-1$, 前 $n+m-1$ 个中类型 2 至少 $m$ 个, 故 $S_m^{(2)}$ 已发生而第 $n$ 个类型 1 未发生, 即 $S_m^{(2)}<S_n^{(1)}$. 两种情形互补.
  第三步 (二项): $A\sim\mathrm{Bin}(n+m-1,p)$, 求和即得.
  第四步 (特例): $n=m=1$ 给 $p$; $n=2,m=1$ 给 $p^2$; $n=m,p=1/2$ 由对称性给 $1/2$.
- **来源**: 同上 §5.5.4

### P17. 条件于第 $n$ 次到达时刻

- **陈述**: **假设** 齐次泊松过程, $P(S_n=t)=0$ 处取正则条件密度; **结论** 给定 $S_n=t$ 时 $(S_1,\ldots,S_{n-1})$ 同分布于 $n-1$ 个独立 $\mathrm{Unif}[0,t]$ 的次序统计量, 条件密度 $(n-1)!/t^{n-1}$.
- **证明**:
  第一步: 由 Thm 5.3.1 的联合密度, 在 $0<s_1<\cdots<s_n$ 上 $f_{S_1,\ldots,S_n}(s_1,\ldots,s_n)=\lambda^ne^{-\lambda s_n}$.
  第二步: $S_n\sim\mathrm{Gamma}(n,\lambda)$, 密度 $f_{S_n}(t)=\lambda^nt^{n-1}e^{-\lambda t}/(n-1)!$.
  第三步: 条件密度 = 联合密度 / 边缘密度, 在 $s_n=t$ 处相除:
  $$\frac{\lambda^ne^{-\lambda t}}{\lambda^nt^{n-1}e^{-\lambda t}/(n-1)!}=\frac{(n-1)!}{t^{n-1}} .$$
  第四步: 这正是 $n-1$ 个 $\mathrm{Unif}[0,t]$ 次序统计量的密度 (Prop 5.6.3), 故同分布.
- **来源**: 同上 §5.6.4

### P18. NHPP 的时变稀疏与叠加

- **陈述**: **假设** (a) $\tilde N$ 为速率 $\Lambda$ 的齐次泊松过程, 时刻 $t$ 的事件独立以概率 $p(t)$ 保留; (b) $N,M$ 为独立 NHPP, 强度 $\lambda(t),\mu(t)$; **结论** (a) 保留过程为强度 $\Lambda p(t)$ 的 NHPP; (b) $N+M$ 为强度 $\lambda(t)+\mu(t)$ 的 NHPP, 且在时刻 $t$ 的合并事件来自 $N$ 的概率为 $\lambda(t)/(\lambda(t)+\mu(t))$.
- **证明**:
  (a) 在 $(t,t+h]$ 内, 地面过程恰一个事件的概率为 $\Lambda h+o(h)$; 该事件被保留的概率为 $p(t)+o(1)$ (设 $p$ 连续). 故 $P(N(t+h)-N(t)=1)=\Lambda p(t)h+o(h)$, 而两个以上被保留的事件概率为 $o(h)$. 独立增量由地面过程增量独立与保留决定独立继承, 故保留过程满足定义 5.7.1.
  (b) 在 $(t,t+h]$ 内, "一个 $N$-事件且无 $M$-事件"的概率为 $(\lambda(t)h+o(h))(1-\mu(t)h+o(h))=\lambda(t)h+o(h)$, 对称地 $M$ 贡献 $\mu(t)h+o(h)$, 其余情形 $o(h)$; 相加得合并强度 $\lambda(t)+\mu(t)$, 独立增量由两过程独立性继承. 来源概率是两项一阶系数之比.
- **来源**: 同上 §5.7.2–5.7.3

### P19. 受控过程构造与 NHPP 增量分布

- **陈述**: **假设** $N$ 为强度 $\lambda(t)$ 的 NHPP, $\lambda(t)\le\Lambda$, $M$ 独立且强度为 $\Lambda-\lambda(t)$; **结论** $N^*=N+M$ 是速率 $\Lambda$ 的齐次泊松过程, 从 $N^*$ 按概率 $\lambda(t)/\Lambda$ 保留得回 $N$; 并且 $N(t)-N(s)\sim\mathrm{Poisson}\bigl(\int_s^t\lambda(u)du\bigr)$, $EN(t)=\mathrm{Var}(N(t))=\int_0^t\lambda$.
- **证明**:
  第一步 (叠加): 由 Prop 5.7.3, $N^*$ 是强度 $\Lambda$ 的 NHPP.
  第二步 (常数强度即齐次): 常数强度 $\Lambda$ 的 NHPP 满足 $N^*(t)-N^*(s)\sim\mathrm{Poisson}(\Lambda(t-s))$ 且独立增量, 故由定义 5.2.4 是齐次泊松过程.
  第三步 (保留): 由 Prop 5.7.2, 以 $p(t)=\lambda(t)/\Lambda$ 保留即得强度 $\Lambda\cdot\lambda(t)/\Lambda=\lambda(t)$ 的 NHPP.
  第四步 (增量分布): 固定 $[s,t]$, 取 $\Lambda\ge\sup_{[s,t]}\lambda$. 给定 $N^*(t)-N^*(s)=n$ 时, 保留数服从 $\mathrm{Bin}(n,\bar p)$, $\bar p=\frac1{t-s}\int_s^tp$; 与 $\mathrm{Poisson}(\Lambda(t-s))$ 混合后仍为 Poisson, 参数 $\Lambda(t-s)\bar p=\int_s^t\lambda$. 期望与方差等于该参数.
- **来源**: 同上 §5.7.4, §5.7.6

### P20. 多个时变类型的分类

- **陈述**: **假设** $N$ 为速率 $\Lambda$ 的齐次泊松过程, 事件时刻 $s$ 归为类型 $i$ 的概率为 $p_i(s)$, $\sum_ip_i(s)=1$, 给定时刻后条件独立; **结论** $N_1,\ldots,N_k$ 相互独立, 均为 NHPP, 强度 $\Lambda p_i(s)$, 且 $N_i(t)\sim\mathrm{Poisson}\bigl(\Lambda\int_0^tp_i(s)ds\bigr)$.
- **证明**:
  第一步: 由 Thm 5.6.4, 给定 $N(t)=n$ 时 (无序的) $n$ 个时刻是 $n$ 个独立 $\mathrm{Unif}[0,t]$ 变量, 故任一事件归为类型 $i$ 的概率为 $P_i(t)=\frac1t\int_0^tp_i(s)ds$.
  第二步: 条件独立假设给类型计数的多项分布
  $$P\bigl(N_1=n_1,\ldots,N_k=n_k\mid N(t)=n\bigr)=\frac{n!}{n_1!\cdots n_k!}\prod_iP_i(t)^{n_i}.$$
  第三步: 乘 $P(N(t)=n)=e^{-\Lambda t}(\Lambda t)^n/n!$, 并用 $\sum_iP_i(t)=1$, 得
  $$P\bigl(N_1=n_1,\ldots,N_k=n_k\bigr)=\prod_{i=1}^ke^{-\Lambda tP_i(t)}\frac{(\Lambda tP_i(t))^{n_i}}{n_i!},$$
  即独立 Poisson 之积, 参数为 $\Lambda tP_i(t)=\Lambda\int_0^tp_i(s)ds$.
  第四步: 对不相交区间重复, 得各类增量独立且为 Poisson, 故各 $N_i$ 是强度 $\Lambda p_i(s)$ 的 NHPP 且互相独立.
- **来源**: 同上 §5.7.5

### P21. 时间变换与 NHPP 条件到达密度 (拓展)

- **陈述**: **假设** NHPP 强度 $\lambda(t)$, $m(t)=\int_0^t\lambda$ 严格递增且 $m(t)\to\infty$; **结论** $M(u)=N(m^{-1}(u))$ 是速率 $1$ 的齐次泊松过程; 并且给定 $N(t)=n$, 有序到达时刻的联合密度为 $n!\prod_i\lambda(s_i)/m(t)$.
- **证明**:
  第一步: 对 $u_1<u_2$,
  $$M(u_2)-M(u_1)=N\bigl(m^{-1}(u_2)\bigr)-N\bigl(m^{-1}(u_1)\bigr)\sim\mathrm{Poisson}(u_2-u_1),$$
  不相交 $u$-区间对应不相交 $t$-区间, 增量仍独立, 故 $M$ 满足定义 5.2.4.
  第二步: $M$ 在 $[0,m(t)]$ 内的 $n$ 个到达时刻是均匀次序统计量, 密度 $n!/m(t)^n$.
  第三步: 逐点变换 $s=m^{-1}(u)$, Jacobian $du/ds=m'(s)=\lambda(s)$, 故 $N$ 的条件密度为 $n!\prod_i\lambda(s_i)/m(t)^n$; 由此子区间 $A$ 内计数服从 $\mathrm{Bin}\bigl(n,\int_A\lambda/m(t)\bigr)$.
- **来源**: 同上 §5.7 拓展

## 练习题

### 1. 两定义互通

- **题目**: 用小 $h$ 展开验证 Poisson 过程 infinitesimal 定义与独立增量 + Poisson 计数等价.
- **解题**: 从计数定义，用 $e^{-\lambda h}=1-\lambda h+o(h)$ 展开 $P(N(h)=0),P(N(h)=1)$，并验证 $P(N(h)\ge2)=o(h)$。反向对 $p_k(t)=P(N(t)=k)$ 写小区间递推，除以 $h$ 取极限得到微分方程，逐个解出 Poisson 概率。关键是 $N(h)\ge2$ 的项确实为 $o(h)$，否则递推的一阶系数不成立。
- **来源**: Lec Ch05 Thm 5.2.6

### 2. 移民 Poisson 计数

- **题目**: (讲义) 4 周每周平均 10 人, 每人以概率 $1/12$ 属 English descent; 求此类移民数与零到达概率。
- **解答**: 类型标记独立，稀疏后的速率为 $10(1/12)=5/6$ 人/周。因此四周计数为 $\operatorname{Poisson}((5/6)4)=\operatorname{Poisson}(10/3)$，零到达概率 $P(K=0)=e^{-10/3}$。
- **来源**: Lec Ch05 Ex 5.4.2

### 3. 指数竞赛

- **题目**: 独立 Exp 率 $\lambda_i$, 求类型 $i$ 最先完成概率.
- **解答**: 令其他时钟最小值 $Y=\min_{j\ne i}X_j$。由独立性，$Y\sim\operatorname{Exp}(\sum_{j\ne i}\lambda_j)$，且与 $X_i$ 独立。两指数竞争积分给 $P(X_i<Y)=\lambda_i/(\lambda_i+\sum_{j\ne i}\lambda_j)$。
- **来源**: Lec Ch05 §5.5

### 4. 条件到达均匀

- **题目**: 齐次 Poisson, $N(t)=n$ 条件下 $n$ 个到达时刻分布.
- **解答**: 有序区域 $0<s_1<\cdots<s_n<t$ 上条件联合密度为 $n!/t^n$，恰等于 $n$ 个独立 $\operatorname{Unif}[0,t]$ 样本的次序统计量密度。因此整组到达时刻同分布于该次序统计量向量；单独 $S_k$ 一般不是均匀分布。
- **来源**: Lec Ch05 Thm 5.6.4

### 5. 非齐次均值

- **题目**: 强度 $\lambda(s)$, 求 $E[N(t)-N(s)]$.
- **解答**: NHPP 的区间参数为累计强度 $\Lambda_{s,t}=\int_s^t\lambda(u)du$，故 $N(t)-N(s)\sim\operatorname{Poisson}(\Lambda_{s,t})$，其期望等于该参数。若强度分段，按分段端点拆积分；只有常数强度时才化为 $\lambda(t-s)$。
- **来源**: Lec Ch05 Thm 5.7.7

### 6. 等概率优惠券收集

- **题目**: $m$ 种券等概率, 求集齐期望次数; 取 $m=3$ 给数值.
- **解题**: 由 P14 的公式, $p_j=1/m$, 换元 $t=mu$ 得
  $$EK=m\int_0^\infty\Bigl[1-\bigl(1-e^{-u}\bigr)^m\Bigr]du=m\sum_{k=1}^m\binom mk\frac{(-1)^{k+1}}{k}=mH_m .$$
  取 $m=3$: $EK=3(1+1/2+1/3)=11/2=5.5$.
  检验: $m=1$ 给 $1$; $m=2$ 给 $2(1+1/2)=3$, 与"先抽到一种, 再等另一种"的平均 $1+2=3$ 一致.
- **来源**: Lec Ch05 §5.5.1; 题集 P14

### 7. 两个泊松过程谁先达标

- **题目**: 速率 $\lambda_1=2,\lambda_2=3$ 的两个独立泊松过程, 求 $P(S_2^{(1)}<S_1^{(2)})$.
- **解题**: 叠加后 $p=2/(2+3)=2/5$. 由 P16, $n=2,m=1$ 时只需前 $n+m-1=2$ 个合并事件全是类型 1:
  $$P\bigl(S_2^{(1)}<S_1^{(2)}\bigr)=p^2=\frac4{25}.$$
  一般 $n,m$ 用二项和 $\sum_{k=n}^{n+m-1}\binom{n+m-1}{k}p^k(1-p)^{n+m-1-k}$.
- **来源**: Lec Ch05 §5.5.4; 题集 P16

### 8. 条件均匀性的三个小问

- **题目**: 已知 $[0,1]$ 内恰有 $3$ 次到达, 求 (a) 全在前半段的概率; (b) 恰有 $1$ 次在前半段的概率; (c) $E[S_2]$.
- **解题**: 由 Thm 5.6.4, 三个位置是 $3$ 个独立 $\mathrm{Unif}[0,1]$ 的次序统计量.
  (a) 每个点以 $1/2$ 落入 $[0,1/2]$, 故概率 $(1/2)^3=1/8$.
  (b) 二项计数 $N(1/2)\mid N(1)=3\sim\mathrm{Bin}(3,1/2)$, 故 $P=\binom31(1/2)^3=3/8$.
  (c) 均匀次序统计量的期望 $E[S_k]=k/(n+1)$, 故 $E[S_2]=2/4=1/2$; 而 $E[S_3]=3/4$.
- **来源**: Lec Ch05 §5.6; 题集 P11, P17

### 9. 分段强度的积分

- **题目**: 热狗摊强度 $\lambda(t)=5+5t$ ($0\le t\le3$), $20$ ($3<t\le5$), $20-2(t-5)$ ($5<t\le9$). 求 (a) $[0,4]$ 的平均顾客数; (b) $[3,5]$ 无顾客概率.
- **解题**: (a) $\int_0^3(5+5t)dt=37.5$, $\int_3^420dt=20$, 合计 $57.5$.
  (b) $\int_3^520dt=40$, 故 $[3,5]$ 计数 $\sim\mathrm{Poisson}(40)$, 无顾客概率 $e^{-40}$.
  注意: 不能把端点强度乘长度当参数; 分段边界要拆开积分.
- **来源**: Lec Ch05 Ex 5.7.8
