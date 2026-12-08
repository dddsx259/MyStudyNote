# Homework 5 — 解答

- **来源**: `assignment/Homework05.pdf` (MATH 3603–Homework 5, Due 3-Dec-2026)
- **课程**: MATH3603 Probability Theory
- **读法**: 每题先 **解析** (中文: 思路、为什么这样做、易错点), 后 **答案** (English: 完整推导, 可直接誊写). 文末附 **答案速查**.
- **记号**:
  - $p_{ij}=P(X_{n+1}=j\mid X_n=i)$ (时齐), $p_{ij}^{(n)}=P(X_n=j\mid X_0=i)$;
  - $P_i(\cdot)=P(\cdot\mid X_0=i)$;
  - $T_j^+=\inf\{n\ge1:X_n=j\}$, $f_{ij}=P_i(T_j^+<\infty)$. 因此 $f_{jj}$ 是"时刻 $0$ 之后**回到** $j$"的概率, 不是 $1$;
  - $s_{ij}=E_i\bigl[\sum_{n\ge0}\mathbf{1}_{\{X_n=j\}}\bigr]$, 即从 $i$ 出发访问 $j$ 的期望次数, **含时刻 $0$**; 暂态子矩阵 $Q$, 基本矩阵 $S=(I-Q)^{-1}$ (讲义记 $G_T$).

---

## 1. Periods of the three chains

**解析**: 周期是 $d(i)=\gcd\{n\ge1:p_{ii}^{(n)}>0\}$, 即**所有回返步数的最大公约数**, 不是最小回返步数. 两条判据:

1. 要证 $d=1$, 只需找到两个互素的回返步数 (如 $2$ 与 $3$);
2. 要证 $d=3$, 必须两手都做: 构造"层函数" $\varphi$, 说明每条正转移都让 $\varphi$ 增加 $1\pmod 3$ (于是所有回返步数都是 $3$ 的倍数), 再找出一个长度恰为 $3$ 的回返 (于是 gcd 恰为 $3$).

周期是**类性质**, 每个互通类只算一个状态. 三个矩阵分别用 (1)、(2)、自环. 易错: 由 $p_{ii}=0$ 就断言"周期 $>1$"; 把"最短回返时间"当周期; 漏掉 $P_3$ 的暂态 $2$ (它有自环 $p_{22}=1/2$, 周期同样是 $1$).

**答案**:

> Label the states $1,2,\ldots$ in the order of the rows. For a state $i$,
> $$
> d(i)=\gcd\{n\ge1:\ p_{ii}^{(n)}>0\}.
> $$
> The period is a class property, so it suffices to compute $d$ for one state in each communicating class.
>
> **Chain $P_1$.**
> $$
> P_1=\begin{pmatrix}
> 0&1/3&2/3\\
> 1/2&0&1/2\\
> 1/4&3/4&0
> \end{pmatrix}.
> $$
> Every off-diagonal entry is positive, so $1\leftrightarrow2\leftrightarrow3$ and the chain is irreducible. Two return times to state $1$ are
> $$
> p_{11}^{(2)}\ \ge\ p_{12}p_{21}=\frac13\cdot\frac12=\frac16>0
> \qquad(1\to2\to1),
> $$
> $$
> p_{11}^{(3)}\ \ge\ p_{12}p_{23}p_{31}=\frac13\cdot\frac12\cdot\frac14=\frac1{24}>0
> \qquad(1\to2\to3\to1).
> $$
> Hence $d(1)$ divides both $2$ and $3$, so $d(1)=1$. By the class property every state has period $1$.
>
> **Chain $P_2$.**
> $$
> P_2=\begin{pmatrix}
> 0&0&0&1\\
> 0&0&0&1\\
> 1/3&2/3&0&0\\
> 0&0&1&0
> \end{pmatrix}.
> $$
> The positive transitions are $1\to4$, $2\to4$, $3\to1$, $3\to2$, $4\to3$; therefore the chain is irreducible. Define
> $$
> \varphi(1)=\varphi(2)=0,\qquad \varphi(4)=1,\qquad \varphi(3)=2 .
> $$
> On each of the five positive transitions, $\varphi$ increases by $1$ modulo $3$:
> $$
> 1\to4:\ 0+1=1,\quad 2\to4:\ 0+1=1,\quad 4\to3:\ 1+1=2,\quad 3\to1:\ 2+1\equiv0,\quad 3\to2:\ 2+1\equiv0 .
> $$
> Hence a walk that returns to $i$ after $n$ steps satisfies $\varphi(i)+n\equiv\varphi(i)\pmod3$, so $3\mid n$; thus $3\mid d(i)$ for every $i$. Conversely $1\to4\to3\to1$ gives
> $$
> p_{11}^{(3)}\ \ge\ 1\cdot1\cdot\frac13=\frac13>0,
> $$
> so $d(1)\mid3$. Therefore $d(1)=3$, and by the class property all four states have period $3$. Equivalently, the chain cycles through the three layers $\{1,2\}\to\{4\}\to\{3\}\to\{1,2\}$, one layer per step.
>
> **Chain $P_3$.**
> $$
> P_3=\begin{pmatrix}
> 1/2&0&1/2&0&0\\
> 1/4&1/2&1/4&0&0\\
> 1/3&0&2/3&0&0\\
> 0&0&0&2/3&1/3\\
> 0&0&0&1/2&1/2
> \end{pmatrix}.
> $$
> The communicating classes are $\{1,3\}$ and $\{4,5\}$ (both closed) and $\{2\}$ (transient). Every state has a positive self-loop:
> $$
> p_{11}=\tfrac12,\quad p_{22}=\tfrac12,\quad p_{33}=\tfrac23,\quad p_{44}=\tfrac23,\quad p_{55}=\tfrac12 ,
> $$
> so $1\in\{n\ge1:p_{ii}^{(n)}>0\}$ and $d(i)=1$ for every state. In particular the transient state $2$ also has period $1$.
>
> **Summary.**
>
> | Chain | Classes | Period of every state |
> |---|---|---|
> | $P_1$ | $\{1,2,3\}$ | $1$ |
> | $P_2$ | $\{1,2,3,4\}$ | $3$ |
> | $P_3$ | $\{1,3\}$, $\{4,5\}$, $\{2\}$ | $1$ |

---

## 2. The DNA nucleotide chain

**解析**: 矩阵写成 $(1-4\alpha)I_4+\alpha J_4$ 之后, 一切靠一个恒等式 $J_4^{\,k}=4^{k-1}J_4$ ($k\ge1$): 因为 $J_4$ 的每行每列都是 $1$, 所以 $J_4^2=4J_4$, 归纳即得. $I_4$ 与 $J_4$ 交换, 故可用二项式定理. 把含 $J_4$ 的项凑成 $\bigl[(1-4\alpha)+4\alpha\bigr]^n-(1-4\alpha)^n$, 一步合并. (b) 只需 $|1-4\alpha|<1$, 它由 $0<\alpha<1/3$ 保证; 再用"有限 + 不可约 + 非周期 ⇒ 遍历"把极限与平稳分布联系起来. 易错: 把 $J_4^n$ 写成 $4^nJ_4$; 二项式展开漏掉 $k=0$ 项.

**答案**:

> With states $1,2,3,4$,
> $$
> P=\begin{pmatrix}
> 1-3\alpha&\alpha&\alpha&\alpha\\
> \alpha&1-3\alpha&\alpha&\alpha\\
> \alpha&\alpha&1-3\alpha&\alpha\\
> \alpha&\alpha&\alpha&1-3\alpha
> \end{pmatrix}=(1-4\alpha)I_4+\alpha J_4,
> $$
> where $J_4$ is the $4\times4$ all-ones matrix. Since $J_4^2=4J_4$, induction gives $J_4^{\,k}=4^{k-1}J_4$ for $k\ge1$. As $I_4$ commutes with $J_4$, the binomial theorem applies:
> $$
> \begin{aligned}
> P^n&=\sum_{k=0}^{n}\binom nk(1-4\alpha)^{n-k}\alpha^k J_4^{\,k}\\
> &=(1-4\alpha)^nI_4+\sum_{k=1}^{n}\binom nk(1-4\alpha)^{n-k}\alpha^k\,4^{k-1}J_4\\
> &=(1-4\alpha)^nI_4+\frac14\left[\sum_{k=1}^{n}\binom nk(1-4\alpha)^{n-k}(4\alpha)^k\right]J_4\\
> &=(1-4\alpha)^nI_4+\frac14\Bigl[(1-4\alpha+4\alpha)^n-(1-4\alpha)^n\Bigr]J_4\\
> &=(1-4\alpha)^nI_4+\frac{1-(1-4\alpha)^n}{4}\,J_4 .
> \end{aligned}
> $$
> Therefore
> $$
> p_{ii}^{(n)}=(1-4\alpha)^n+\frac{1-(1-4\alpha)^n}{4}=\frac14+\frac34(1-4\alpha)^n,
> $$
> and for $i\ne j$,
> $$
> p_{ij}^{(n)}=\frac{1-(1-4\alpha)^n}{4}=\frac14-\frac14(1-4\alpha)^n .
> $$
> In particular
> $$
> p_{11}^{(n)}=\frac14+\frac34(1-4\alpha)^n .
> $$
> Checks: $n=0$ gives $\frac14+\frac34=1$, and $n=1$ gives $\frac14+\frac34(1-4\alpha)=1-3\alpha$.
>
> **(b)** Since $0<\alpha<\frac13$, we have $-1<1-4\alpha<1$, so $(1-4\alpha)^n\to0$ and hence
> $$
> p_{ij}^{(n)}\longrightarrow\frac14\qquad(n\to\infty)
> $$
> for all $i,j$. The chain is finite, irreducible (all entries of $P$ are positive) and aperiodic ($p_{ii}=1-3\alpha>0$), hence ergodic; therefore the limiting distribution is the unique stationary distribution and coincides with the long-run proportions. Thus the long-run proportion of time in each state is
> $$
> \pi=\Bigl(\frac14,\frac14,\frac14,\frac14\Bigr).
> $$
> *Check.* $P$ is doubly stochastic: each column also has one entry $1-3\alpha$ and three entries $\alpha$, so $\mathbf{1}^{\top}P=\mathbf{1}^{\top}$; hence the uniform distribution is stationary, and by uniqueness it is the limiting one.

---

## 3. Three urns

**解析**: 状态必须取"**上一次抽到的球的颜色**", 而不是"瓮的颜色" — 因为规则是"从与上次球同色的瓮里抽", 所以下一个瓮由上次球的颜色决定, 而转移概率就是该瓮内的颜色比例. 初始从红瓮抽, 只决定初始分布; 长期比例与它无关 (有限不可约非周期). 解方程时先做代数化简 (白方程直接给出 $\pi_W=\frac79\pi_B$), 比硬消元快. 易错: 把白瓮的红、蓝比例写成 $1/7$; 只解两个方程忘记归一化.

**答案**:

> Let the state be the colour of the ball drawn at the previous stage: $R$ (red), $W$ (white), $B$ (blue). The next ball is drawn from the urn of that colour, so the transition probabilities are the colour frequencies inside that urn:
> $$
> P=\begin{pmatrix}
> 1/5&0&4/5\\
> 2/7&3/7&2/7\\
> 1/3&4/9&2/9
> \end{pmatrix},
> \qquad\text{rows/columns ordered }R,W,B .
> $$
> For instance, from $R$ the draw is from the red urn, which holds $1$ red and $4$ blue balls, so $p_{RR}=1/5$, $p_{RB}=4/5$, $p_{RW}=0$.
>
> The chain is finite, irreducible and aperiodic ($p_{RR}=1/5>0$), hence ergodic, so the long-run proportions are the unique stationary distribution $\pi=(\pi_R,\pi_W,\pi_B)$ solving $\pi=\pi P$ and $\pi_R+\pi_W+\pi_B=1$:
> $$
> \pi_R=\frac15\pi_R+\frac27\pi_W+\frac13\pi_B,\qquad
> \pi_W=\frac37\pi_W+\frac49\pi_B,\qquad
> \pi_B=\frac45\pi_R+\frac27\pi_W+\frac29\pi_B .
> $$
> The second equation gives $\frac47\pi_W=\frac49\pi_B$, i.e.
> $$
> \pi_W=\frac79\pi_B .
> $$
> Substituting into the first equation,
> $$
> \frac45\pi_R=\frac27\cdot\frac79\pi_B+\frac13\pi_B=\frac29\pi_B+\frac39\pi_B=\frac59\pi_B,
> \qquad\text{so}\qquad \pi_R=\frac{25}{36}\pi_B .
> $$
> Normalising,
> $$
> \Bigl(\frac{25}{36}+\frac79+1\Bigr)\pi_B=\frac{25+28+36}{36}\pi_B=\frac{89}{36}\pi_B=1,
> $$
> hence $\pi_B=\frac{36}{89}$, $\pi_W=\frac{28}{89}$, $\pi_R=\frac{25}{89}$. Therefore in the long run
> $$
> \pi_R=\frac{25}{89}\approx0.281,\qquad
> \pi_W=\frac{28}{89}\approx0.315,\qquad
> \pi_B=\frac{36}{89}\approx0.404 .
> $$
> *Check.* The $R$-component of $\pi P$ is $\frac15\cdot\frac{25}{89}+\frac27\cdot\frac{28}{89}+\frac13\cdot\frac{36}{89}=\frac{5+8+12}{89}=\frac{25}{89}=\pi_R$.

---

## 4. Running shoes

**解析**: 这题的关键是**选对状态**. 若取"出发门处的鞋数", 转移有四种等可能的去向, 验证双随机要分很多段讨论, 既啰嗦又易错. 改取

$$
A_n=\text{第 }n\text{ 天早上前门处的鞋对数}\in\{0,\ldots,k\},
$$

立刻干净: 给定 $A_n=a$, 前门有 $a$ 双、后门有 $k-a$ 双, 配置完全确定, 所以 $\{A_n\}$ 是马氏链. 早上以 $1/2$ 从前/后门出发, 晚上以 $1/2$ 回前/后门, 两次选择独立, 于是 $A_n$ 是一个**反射边界的 lazy 随机游走**: 内部 $a\to a\pm1$ 各 $\frac14$、$a\to a$ 概率 $\frac12$; 边界 $0$ 与 $k$ 则"原地不动"$\frac34$、"向里走一步"$\frac14$. 这个链对**均匀分布满足细致平衡** ($p_{a,a+1}=p_{a+1,a}=1/4$), 所以 $\pi_a=1/(k+1)$ 一步可得, 不必验证列和. 最后, 赤脚当且仅当"从前门出发且前门无鞋"或"从后门出发且后门无鞋", 所以概率是 $\frac12\pi_0+\frac12\pi_k$.

若坚持用"出发门处的鞋数"建模, 也能得到同一答案: 该链同样双随机, 只是"出发门"每天都在换, 四种去向的列和要对小 $k$ 分段讨论, 不如上面的细致平衡干净.

易错: 忘记"出发门是每天重新抛的公平硬币", 从而把状态取成"前门鞋数"却仍以出发门为参照; 忘记 $k=0$ 的退化情形.

**答案**:

> Let $A_n$ be the number of pairs of shoes at the front door at the beginning of day $n$ (before he leaves). Then $A_n\in\{0,1,\ldots,k\}$, and $\{A_n\}$ is a Markov chain: given $A_n=a$, the front and back doors hold $a$ and $k-a$ pairs, and the future depends only on this configuration.
>
> **Transition probabilities.** On day $n$ he leaves from the front or the back door with probability $1/2$ each; on returning he enters (and leaves his shoes) by the front or the back door with probability $1/2$ each; the two choices are independent.
>
> - If $1\le a\le k-1$: departing from the front leaves $a-1$ pairs at the front and $k-a+1$ at the back; returning to the front restores $a$, returning to the back gives $a-1$. Departing from the back leaves $a+1$ at the front and $k-a-1$ at the back; returning to the front gives $a+1$, returning to the back gives $a$. Hence
> $$
> p_{a,a}=\frac12,\qquad p_{a,a-1}=\frac14,\qquad p_{a,a+1}=\frac14 .
> $$
> - If $a=0$: departing from the front he runs barefoot and nothing moves; departing from the back he takes a pair, and returning to the front gives $1$, returning to the back gives $0$. Hence
> $$
> p_{0,0}=\frac34,\qquad p_{0,1}=\frac14 .
> $$
> - If $a=k$: symmetrically,
> $$
> p_{k,k}=\frac34,\qquad p_{k,k-1}=\frac14 .
> $$
>
> **Stationary distribution.** For every $0\le a\le k-1$ we have $p_{a,a+1}=p_{a+1,a}=\frac14$, so the uniform distribution satisfies detailed balance:
> $$
> \frac{1}{k+1}\,p_{a,a+1}=\frac{1}{k+1}\,p_{a+1,a}.
> $$
> Hence it is stationary. The chain is irreducible (from any state one can move step by step to $0$ and to $k$) and aperiodic ($p_{aa}>0$), so the uniform distribution is the unique stationary distribution and the limiting one; by the ergodic theorem the long-run proportion of days with $A_n=a$ is $1/(k+1)$.
>
> **Barefoot days.** He runs barefooted on day $n$ exactly when he departs from the front and $A_n=0$, or departs from the back and $A_n=k$. Given $A_n=a$, this has probability $\frac12\mathbf{1}_{\{a=0\}}+\frac12\mathbf{1}_{\{a=k\}}$. Therefore the long-run proportion of barefoot days is
> $$
> \frac12\pi_0+\frac12\pi_k=\frac12\cdot\frac{1}{k+1}+\frac12\cdot\frac{1}{k+1}=\frac{1}{k+1}.
> $$
> (For $k=0$ he owns no shoes and is always barefooted, consistent with $1/(k+1)=1$.)

---

## 5. Gambler who quits at $+n$ or $-m$

**解析**: 题面的"赢 $n$ 或输 $m$"以**净收益**计. 令 $S_k$ 为净收益, 停止时刻 $T=\inf\{k:S_k\in\{-m,n\}\}$. 平移 $Y_k=S_k+m$, 就从 $Y_0=m$ 出发、在 $\{0,\ldots,m+n\}$ 上做吸收边界为 $0$ 与 $m+n$ 的随机游走 — 正是经典赌徒破产, 初始财富 $m$、上界 $m+n$. 易错: 把赢 $n$ 对应的上界写成 $n$ (应为 $m+n$); 把 $m,n$ 互换; $p=1/2$ 时直接代含 $q/p$ 的商式.

**答案**:

> Let $S_k$ be the net gain after $k$ plays, $S_0=0$, and let $T=\inf\{k:S_k\in\{-m,n\}\}$. Put $Y_k=S_k+m$; then $Y_0=m$ and $Y$ is the simple random walk on $\{0,1,\ldots,m+n\}$ with absorbing barriers $0$ and $m+n$, moving up with probability $p$ and down with probability $q=1-p$. The gambler quits a winner exactly when $Y_T=m+n$. Write $N=m+n$ and
> $$
> u_i=P_i(Y\text{ reaches }N\text{ before }0),\qquad 0\le i\le N .
> $$
> Conditioning on the first step gives $u_0=0$, $u_N=1$ and
> $$
> u_i=pu_{i+1}+qu_{i-1},\qquad 1\le i\le N-1 .
> $$
> Rewriting $p(u_{i+1}-u_i)=q(u_i-u_{i-1})$ and setting $\delta_i=u_i-u_{i-1}$, we get $\delta_{i+1}=(q/p)\delta_i$. If $p\ne q$, then $\delta_i=\delta_1(q/p)^{i-1}$ and
> $$
> u_i=\sum_{k=1}^{i}\delta_k=\delta_1\,\frac{1-(q/p)^i}{1-q/p},
> $$
> and $u_N=1$ fixes $\delta_1$, giving
> $$
> u_i=\frac{1-(q/p)^i}{1-(q/p)^N}.
> $$
> If $p=q=\frac12$, all $\delta_i$ are equal and $u_N=1$ gives $\delta_i=1/N$, so $u_i=i/N$.
>
> *Justification that $T<\infty$ a.s.* In any block of $N$ consecutive plays the walk moves in one direction throughout with probability at least $\min(p,q)^N>0$, which drives it into a barrier; hence $P(T>kN)\le\bigl(1-\min(p,q)^N\bigr)^k\to0$.
>
> *Alternative derivation (martingale).* If $p\ne q$, then $M_k=(q/p)^{Y_k}$ is a martingale:
> $$
> E[M_{k+1}\mid Y_k]=M_k\Bigl(p\frac qp+q\frac pq\Bigr)=M_k .
> $$
> Since $0\le Y_{k\wedge T}\le N$, the stopped martingale is bounded and optional stopping gives
> $$
> \Bigl(\frac qp\Bigr)^{m}=E[M_T]=u_m\Bigl(\frac qp\Bigr)^{N}+(1-u_m),
> $$
> which is the same formula. For $p=q=\frac12$, $Y_k$ itself is a martingale and $m=E[Y_T]=u_mN$.
>
> **Conclusion.** With $i=m$ and $N=m+n$,
> $$
> \boxed{\;
> P(\text{quits a winner})=
> \begin{cases}
> \dfrac{1-(q/p)^{m}}{1-(q/p)^{m+n}}, & p\ne\dfrac12,\\[6pt]
> \dfrac{m}{m+n}, & p=\dfrac12,
> \end{cases}
> \;}
> $$
> where $q=1-p$.

---

## 6. $f_{i3}$ and $s_{i3}$ for $i=1,2,3$

**解析**: 状态 $4$ 吸收, $1,2,3$ 暂态, 所以 $s_{ij}$ 就是基本矩阵 $S=(I-Q)^{-1}$ 的元素, $Q$ 取暂态到暂态的块. 两个约定必须记牢: (i) $s_{ij}$ **含时刻 $0$**, 所以 $s_{jj}\ge1$; (ii) $f_{ij}=P_i(T_j^+<\infty)$ 对 $i=j$ 指"时刻 $0$ 之后**首次返回**", 不是 $1$. 由此 $s_{ij}=f_{ij}s_{jj}$ ($i\ne j$), $s_{jj}=1+f_{jj}s_{jj}$, 合起来
$$
f_{ij}=\frac{s_{ij}-\delta_{ij}}{s_{jj}}.
$$
算完 $s$ 后一行就得 $f$, 再用首步方程独立验证 $f_{13},f_{23}$. 易错: 把 $f_{33}$ 写成 $1$; 把 $Q$ 取成含吸收行; 忘记 $S$ 需要"以概率 $1$ 被吸收" (本题显然).

**答案**:

> States $1,2,3$ are transient and state $4$ is absorbing; from each of $1,2,3$ there is a positive probability of moving to $4$. With $T=\{1,2,3\}$,
> $$
> Q=P_T=\begin{pmatrix}
> 0.4&0.2&0.1\\
> 0.1&0.5&0.2\\
> 0.3&0.4&0.2
> \end{pmatrix}
> =\begin{pmatrix}
> 2/5&1/5&1/10\\
> 1/10&1/2&1/5\\
> 3/10&2/5&1/5
> \end{pmatrix}.
> $$
> **Fundamental matrix.** Write
> $$
> I-Q=\begin{pmatrix}
> 3/5&-1/5&-1/10\\
> -1/10&1/2&-1/5\\
> -3/10&-2/5&4/5
> \end{pmatrix}=\frac1{10}\underbrace{\begin{pmatrix}
> 6&-2&-1\\
> -1&5&-2\\
> -3&-4&8
> \end{pmatrix}}_{=:B}.
> $$
> Expanding along the first row,
> $$
> \det B=6(40-8)-(-2)(-8-6)+(-1)(4+15)=192-28-19=145 .
> $$
> The cofactor matrix of $B$ is
> $$
> \begin{pmatrix}
> 32&14&19\\
> 20&45&30\\
> 9&13&28
> \end{pmatrix},
> \qquad\text{so}\qquad
> \operatorname{adj}B=\begin{pmatrix}
> 32&20&9\\
> 14&45&13\\
> 19&30&28
> \end{pmatrix}.
> $$
> Since $S=(I-Q)^{-1}=10\,B^{-1}=\frac{10}{145}\operatorname{adj}B=\frac{2}{29}\operatorname{adj}B$,
> $$
> S=\begin{pmatrix}
> 64/29&40/29&18/29\\
> 28/29&90/29&26/29\\
> 38/29&60/29&56/29
> \end{pmatrix}.
> $$
> As $s_{ij}$ counts the visit at time $0$,
> $$
> s_{13}=\frac{18}{29},\qquad s_{23}=\frac{26}{29},\qquad s_{33}=\frac{56}{29}.
> $$
> **Hitting probabilities.** For $i\ne j$, the strong Markov property gives $s_{ij}=f_{ij}s_{jj}$; for $i=j$, $s_{jj}=1+f_{jj}s_{jj}$. Hence
> $$
> f_{ij}=\frac{s_{ij}-\delta_{ij}}{s_{jj}},
> $$
> and therefore
> $$
> f_{13}=\frac{18/29}{56/29}=\frac9{28},\qquad
> f_{23}=\frac{26/29}{56/29}=\frac{13}{28},\qquad
> f_{33}=\frac{56/29-1}{56/29}=\frac{27}{56}.
> $$
> *Check via first-step equations.* Let $g_i$ be the probability of ever visiting $3$, so $g_3=1$. Then
> $$
> g_1=0.4g_1+0.2g_2+0.1\cdot1,\qquad
> g_2=0.1g_1+0.5g_2+0.2\cdot1 .
> $$
> The second equation gives $g_2=0.2g_1+0.4$; substituting into the first, $0.6g_1=0.2(0.2g_1+0.4)+0.1$, so $0.56g_1=0.18$ and $g_1=\frac9{28}$, $g_2=\frac{13}{28}$. Also $s_{33}=\frac{1}{1-f_{33}}=\frac{1}{29/56}=\frac{56}{29}$, consistent with $S$.
>
> **Answers.**
> $$
> \boxed{\;f_{13}=\frac9{28},\qquad f_{23}=\frac{13}{28},\qquad f_{33}=\frac{27}{56}\;}
> $$
> $$
> \boxed{\;s_{13}=\frac{18}{29},\qquad s_{23}=\frac{26}{29},\qquad s_{33}=\frac{56}{29}\;}
> $$

---

## 7. Probability of ultimate extinction

**解析**: 设后代概率生成函数 $G(s)=\sum_kP_ks^k$. 灭绝概率 $\pi_0$ 是 $G(s)=s$ 在 $[0,1]$ 上的**最小**不动点: 因为 $\eta_n=P(Z_n=0)$ 满足 $\eta_{n+1}=G(\eta_n)$, $\eta_0=0$, 且 $\eta_n\uparrow\pi_0$; 任一不动点 $r$ 都满足 $\eta_n\le r$, 故 $\pi_0\le r$. 每小问先算均值 $\mu=G'(1)$ 定类型: $\mu\le1$ (非退化) 则 $\pi_0=1$; $\mu>1$ 则 $\pi_0<1$ 取最小根. 易错: 取了大根 $1$; 临界情形去解"另一个根" (重根); 三次方程分解时符号出错.

**答案**:

> Let $G(s)=E[s^{\xi}]=\sum_{k\ge0}P_ks^k$. The extinction probability is the smallest fixed point of $G$ in $[0,1]$: if $\eta_n=P(Z_n=0)$, then $\eta_0=0$, $\eta_{n+1}=G(\eta_n)$ and $\eta_n\uparrow\pi_0$, so $G(\pi_0)=\pi_0$; and $\eta_n\le r$ for every fixed point $r$ gives $\pi_0\le r$.
>
> **(i)** Here $P_0=\frac14$, $P_2=\frac34$, so
> $$
> G(s)=\frac14+\frac34s^2,\qquad \mu=G'(1)=\frac32>1 .
> $$
> The fixed point equation is
> $$
> \frac14+\frac34s^2=s
> \iff 3s^2-4s+1=0
> \iff (3s-1)(s-1)=0,
> $$
> with roots $\frac13$ and $1$. Since $\mu>1$, the extinction probability is the smaller root:
> $$
> \pi_0=\frac13 .
> $$
> *(Check: $\eta_0=0$, $\eta_1=\frac14$, $\eta_2=\frac{19}{64}\approx0.297$, increasing to $\frac13$.)*
>
> **(ii)** Here $P_0=\frac14$, $P_1=\frac12$, $P_2=\frac14$, so
> $$
> G(s)=\frac14+\frac12s+\frac14s^2=\frac14(1+s)^2,\qquad \mu=\frac12\cdot1+\frac14\cdot2=1 .
> $$
> The equation $G(s)=s$ becomes
> $$
> \frac14(1+s)^2=s
> \iff s^2+2s+1=4s
> \iff (s-1)^2=0,
> $$
> whose only solution is the double root $s=1$. Since $\mu=1$ and $P_0=\frac14>0$, the process is critical and
> $$
> \pi_0=1 .
> $$
> *(Equivalently $G(s)-s=\frac14(s-1)^2\ge0$, so iterating $G$ from $0$ increases to $1$.)*
>
> **(iii)** Here $P_0=\frac16$, $P_1=\frac12$, $P_3=\frac13$, so
> $$
> G(s)=\frac16+\frac12s+\frac13s^3,\qquad \mu=\frac12\cdot1+\frac13\cdot3=\frac32>1 .
> $$
> The equation $G(s)=s$, multiplied by $6$, is
> $$
> 1+3s+2s^3=6s
> \iff 2s^3-3s+1=0 .
> $$
> Since $G(1)=1$, $s=1$ is a root, and polynomial division gives
> $$
> 2s^3-3s+1=(s-1)(2s^2+2s-1).
> $$
> The quadratic factor has roots
> $$
> s=\frac{-2\pm\sqrt{4+8}}{4}=\frac{-1\pm\sqrt3}{2},
> $$
> namely $\frac{\sqrt3-1}{2}\approx0.366$ and $\frac{-\sqrt3-1}{2}<0$. The roots in $[0,1]$ are $1$ and $\frac{\sqrt3-1}{2}$; since $\mu>1$, the extinction probability is the smaller one:
> $$
> \pi_0=\frac{\sqrt3-1}{2}\approx0.366 .
> $$
> *(Check: $\eta_1=\frac16$, $\eta_2\approx0.252$, $\eta_3\approx0.298$, $\eta_4\approx0.324$, increasing to $0.366$.)*
>
> **Summary.**
>
> | Case | Offspring law | $G(s)$ | $\mu$ | Type | $\pi_0$ |
> |---|---|---|---|---|---|
> | (i) | $P_0=\frac14$, $P_2=\frac34$ | $\frac14+\frac34s^2$ | $\frac32$ | supercritical | $\frac13$ |
> | (ii) | $P_0=\frac14$, $P_1=\frac12$, $P_2=\frac14$ | $\frac14(1+s)^2$ | $1$ | critical | $1$ |
> | (iii) | $P_0=\frac16$, $P_1=\frac12$, $P_3=\frac13$ | $\frac16+\frac12s+\frac13s^3$ | $\frac32$ | supercritical | $\frac{\sqrt3-1}{2}$ |

---

## 答案速查

| 题 | 结果 |
|---|---|
| 1 | $P_1$: 全为 $1$; $P_2$: 全为 $3$; $P_3$: 全为 $1$ |
| 2 | $p_{11}^{(n)}=\frac14+\frac34(1-4\alpha)^n$; 长期各状态占 $\frac14$ |
| 3 | $(\pi_R,\pi_W,\pi_B)=\bigl(\frac{25}{89},\frac{28}{89},\frac{36}{89}\bigr)$ |
| 4 | $\frac{1}{k+1}$ |
| 5 | $p\ne\frac12$: $\dfrac{1-(q/p)^m}{1-(q/p)^{m+n}}$; $p=\frac12$: $\dfrac{m}{m+n}$ |
| 6 | $f_{13}=\frac9{28}$, $f_{23}=\frac{13}{28}$, $f_{33}=\frac{27}{56}$; $s_{13}=\frac{18}{29}$, $s_{23}=\frac{26}{29}$, $s_{33}=\frac{56}{29}$ |
| 7 | (i) $\frac13$; (ii) $1$; (iii) $\frac{\sqrt3-1}{2}$ |
