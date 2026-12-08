# Homework 4 — 解答

- **来源**: `assignment/Homework04.pdf`
- **课程**: MATH3603 Probability Theory
- **Due**: 2026-11-20
- **说明**: 完整解答稿; 中文=说明, English=Answer (可交). 交稿前自行核对.
- **状态编号**: 转移矩阵的行, 列按书写顺序记为状态 $0,1,2,\ldots$.

---

## 1. Joint density of $U=XY$, $V=X/Y$

**说明**: $X,Y$ 独立 $\mathrm{Uniform}(0,1)$, 联合密度在开正方形上为 $1$. 变换 $T(x,y)=(xy,x/y)$ 在 $(0,1)^2$ 上一一, 逆映射为 $x=\sqrt{uv}$, $y=\sqrt{u/v}$. 正向雅可比绝对值为 $2v$, 故密度为 $1/(2v)$. 支撑是 $v>0$ 且 $0<u<\min(v,1/v)$. 该密度在支撑上积分为 $1$, 可作自检.

**Answer**:
> Let $X,Y$ be i.i.d. $\mathrm{Uniform}(0,1)$, so
> $$
> f_{X,Y}(x,y)=1,\qquad 0<x<1,\ 0<y<1,
> $$
> and $f_{X,Y}=0$ otherwise. Set $U=XY$ and $V=X/Y$. The map
> $$
> T(x,y)=\Bigl(xy,\frac{x}{y}\Bigr)
> $$
> is one-to-one from $(0,1)^2$ onto
> $$
> D=\bigl\{(u,v):v>0,\ 0<u<\min(v,1/v)\bigr\}.
> $$
> The inverse is
> $$
> x=\sqrt{uv},\qquad y=\sqrt{u/v}.
> $$
> Indeed $x\in(0,1)$ and $y\in(0,1)$ if and only if $uv<1$, $u/v<1$, and $u,v>0$, which is exactly $(u,v)\in D$.
>
> The forward Jacobian is
> $$
> J_T(x,y)=\det\begin{pmatrix} y & x \\ 1/y & -x/y^2 \end{pmatrix}
> =-\frac{x}{y}-\frac{x}{y}=-2v.
> $$
> Thus $|J_T|=2v$. On $D$,
> $$
> f_{U,V}(u,v)=\frac{1}{|J_T|}=\frac{1}{2v},
> $$
> and $f_{U,V}(u,v)=0$ for $(u,v)\notin D$.
>
> (Check: $\int_0^\infty\min(v,1/v)/(2v)\,dv=\int_0^1\frac12\,dv+\int_1^\infty\frac{1}{2v^2}\,dv=1$.)

---

## 2. Markov property with inequalities in the conditioning

**说明**: 题给定义同时包含马尔可夫性和时齐性: 把过去钉死在一条具体路径上时, 下一步只依赖当前状态, 且与时刻无关. (a) 把当前状态钉成 $X_k=i$, 过去只是一个不等式事件. 有限状态空间上, 该事件是若干路径的并, 每条路径的下一步概率都是 $p_{ij}$, 所以未来仍只依赖 $i$. 再对步数归纳, 得到 $n-k$ 步转移. (b) 当前状态没有被钉死, 等式一般不成立. 下面给一个三状态反例: 左边被具体历史强迫成 $X_1=1$, 右边却把起点混在 $\{1,2\}$ 上.

### (a)

**Answer**:
> Let $S=\{0,1,\ldots,l\}$ and write
> $$
> p_{ij}:=P(X_1=j\mid X_0=i).
> $$
> The given definition says that whenever a concrete path has positive probability,
> $$
> P(X_{n+1}=j\mid X_n=i,X_{n-1}=i_{n-1},\ldots,X_0=i_0)=p_{ij}.
> $$
> If $k=0$, the event in (a) is just $\{X_0=i\}$, and the identity is immediate. Now assume $k\ge 1$ and set
> $$
> A=\{X_{k-1}\ne i_{k-1},\ldots,X_0\ne i_0\}.
> $$
> The conditional probability below is claimed only when it is defined, i.e. when $P(X_k=i,A)>0$.
>
> **Lemma.** Let $t\ge 0$, let $r\in S$, and let $B\in\sigma(X_0,\ldots,X_{t-1})$ (take $B$ to be the whole space if $t=0$) satisfy $P(X_t=r,B)>0$. Then
> $$
> P(X_{t+1}=j\mid X_t=r,B)=p_{rj}.
> $$
>
> **Proof of the lemma.** Since $S$ is finite, $\{X_t=r\}\cap B$ is a finite disjoint union of cylinders
> $$
> C_x=\{X_0=x_0,\ldots,X_{t-1}=x_{t-1},X_t=r\}
> $$
> with $P(C_x)>0$. The given definition yields $P(X_{t+1}=j\mid C_x)=p_{rj}$ on each such cylinder, so
> $$
> P(X_{t+1}=j,X_t=r,B)=p_{rj}\,P(X_t=r,B).
> $$
>
> **Induction.** We claim that for every $m\ge 1$,
> $$
> P(X_{k+m}=j\mid X_k=i,A)=P(X_m=j\mid X_0=i).
> $$
> For $m=1$, the lemma with $t=k$, $r=i$ and $B=A$ gives the left side equal to $p_{ij}$.
>
> Assume the claim holds at step $m-1\ge 1$, for every target state. Partition on $X_{k+m-1}$:
> $$
> \begin{aligned}
> &P(X_{k+m}=j\mid X_k=i,A)\\
> &\qquad=\sum_{r\in S}P(X_{k+m}=j\mid X_{k+m-1}=r,X_k=i,A)\,P(X_{k+m-1}=r\mid X_k=i,A).
> \end{aligned}
> $$
> For each $r$ with positive conditional probability, the lemma at time $t=k+m-1$ applies to the past event $\{X_k=i\}\cap A\in\sigma(X_0,\ldots,X_{k+m-2})$, and gives
> $$
> P(X_{k+m}=j\mid X_{k+m-1}=r,X_k=i,A)=p_{rj}.
> $$
> The induction hypothesis gives
> $$
> P(X_{k+m-1}=r\mid X_k=i,A)=P(X_{m-1}=r\mid X_0=i).
> $$
> Therefore the sum equals $\sum_r p_{rj}P(X_{m-1}=r\mid X_0=i)$. The same one-step decomposition started from $X_0=i$ shows that this is exactly $P(X_m=j\mid X_0=i)$.
>
> Take $m=n-k$. This is (a).

### (b)

**说明**: 答案是否定. 反例不唯一; 交稿写下面这一个即可. 两状态链里 $X_k\ne i$ 会把当前状态钉死, 所以反例至少要三个状态.

**Answer**:
> No. The identity does not hold in general.
>
> Let $S=\{0,1,2\}$, let the initial distribution be uniform,
> $$
> P(X_0=0)=P(X_0=1)=P(X_0=2)=\frac13,
> $$
> and let
> $$
> P=\begin{pmatrix} 0&1&0\\ 1&0&0\\ 0&0&1 \end{pmatrix}.
> $$
> Thus $0\to 1$, $1\to 0$, and $2\to 2$. This is a time-homogeneous Markov chain, so it satisfies the definition in the problem. Take
> $$
> n=2,\quad k=1,\quad i=0,\quad j=2,\quad i_0=0.
> $$
>
> **Left side.** Given $X_0=0$, one has $X_1=1$ almost surely, so
> $$
> \{X_1\ne 0,X_0=0\}=\{X_0=0\}.
> $$
> On this event $X_2=0$ almost surely, hence
> $$
> P(X_2=2\mid X_1\ne 0,X_0=0)=0.
> $$
>
> **Right side.**
> $$
> P(X_1=2\mid X_0\ne 0)=\frac{P(X_0=2)}{P(X_0\ne 0)}=\frac{1/3}{2/3}=\frac12,
> $$
> since $X_0=2$ forces $X_1=2$, while $X_0=1$ forces $X_1=0$.
>
> The two sides are $0$ and $1/2$, so they are not equal.
>
> The mechanism is that $\{X_k\ne i\}$ does not specify the current state. Here the history $X_0=0$ forces $X_1=1$, whereas $\{X_0\ne 0\}$ mixes the starts $1$ and $2$.

---

## 3. $E[X_3]$ for the three-state chain

**说明**: 状态空间 $\{0,1,2\}$, 所以 $P(X_0=2)=1-1/4-1/4=1/2$. 用行向量 $\mu_{n+1}=\mu_n P$ 迭代三次, 再算 $E[X_3]=P(X_3=1)+2P(X_3=2)$. 结果是 $7/8$.

**Answer**:
> The state space is $\{0,1,2\}$ and
> $$
> P=\begin{pmatrix}
> 1/2 & 1/3 & 1/6\\
> 0 & 1/3 & 2/3\\
> 2/3 & 0 & 1/3
> \end{pmatrix}.
> $$
> The initial distribution is the row vector
> $$
> \mu_0=\Bigl(\frac14,\frac14,\frac12\Bigr).
> $$
> Compute $\mu_{n+1}=\mu_n P$.
>
> $$
> \begin{aligned}
> \mu_1
> &=\Bigl(
> \tfrac14\cdot\tfrac12+\tfrac12\cdot\tfrac23,\ 
> \tfrac14\cdot\tfrac13+\tfrac14\cdot\tfrac13,\ 
> \tfrac14\cdot\tfrac16+\tfrac14\cdot\tfrac23+\tfrac12\cdot\tfrac13
> \Bigr)\\
> &=\Bigl(\frac{11}{24},\frac16,\frac38\Bigr).
> \end{aligned}
> $$
>
> $$
> \begin{aligned}
> \mu_2
> &=\Bigl(
> \tfrac{11}{24}\cdot\tfrac12+\tfrac38\cdot\tfrac23,\ 
> \tfrac{11}{24}\cdot\tfrac13+\tfrac16\cdot\tfrac13,\ 
> \tfrac{11}{24}\cdot\tfrac16+\tfrac16\cdot\tfrac23+\tfrac38\cdot\tfrac13
> \Bigr)\\
> &=\Bigl(\frac{23}{48},\frac{5}{24},\frac{5}{16}\Bigr).
> \end{aligned}
> $$
>
> $$
> \begin{aligned}
> \mu_3
> &=\Bigl(
> \tfrac{23}{48}\cdot\tfrac12+\tfrac{5}{16}\cdot\tfrac23,\ 
> \tfrac{23}{48}\cdot\tfrac13+\tfrac{5}{24}\cdot\tfrac13,\ 
> \tfrac{23}{48}\cdot\tfrac16+\tfrac{5}{24}\cdot\tfrac23+\tfrac{5}{16}\cdot\tfrac13
> \Bigr)\\
> &=\Bigl(\frac{43}{96},\frac{11}{48},\frac{31}{96}\Bigr).
> \end{aligned}
> $$
> Each row sums to $1$. Therefore
> $$
> E[X_3]=0\cdot\frac{43}{96}+1\cdot\frac{11}{48}+2\cdot\frac{31}{96}
> =\frac{22}{96}+\frac{62}{96}=\frac{84}{96}=\frac78.
> $$

---

## 4. Which coin is used three days later

**说明**: 状态是当天使用的硬币. 今天出正面则明天用硬币 1, 出反面则明天用硬币 2. 所以从硬币 1 转到硬币 1 的概率是 $0.7$, 从硬币 2 转到硬币 1 的概率是 $0.6$. "initial flip 之后的第三天" 是再走 3 步, 不是初始那天. 递推得 $1333/2000$. 同一答案也可用不动点 $2/3$ 的闭式.

### Method A — one-step recursion

**Answer**:
> Let $X_n$ be the coin used on day $n$, where day $0$ is the initial flip, and let state $1$ (resp. $2$) mean coin 1 (resp. coin 2). The selection rule gives the transition probabilities
> $$
> P(X_{n+1}=1\mid X_n=1)=0.7,\qquad P(X_{n+1}=1\mid X_n=2)=0.6.
> $$
> The coin used on the third day after the initial flip is $X_3$. Let $p_n=P(X_n=1)$. Then $p_0=1/2$ and
> $$
> p_{n+1}=0.7p_n+0.6(1-p_n)=0.6+0.1p_n.
> $$
> Hence
> $$
> \begin{aligned}
> p_1&=0.6+0.1\cdot\frac12=\frac{13}{20},\\
> p_2&=0.6+0.1\cdot\frac{13}{20}=\frac{133}{200},\\
> p_3&=0.6+0.1\cdot\frac{133}{200}=\frac{1333}{2000}.
> \end{aligned}
> $$
> So the required probability is $1333/2000=0.6665$.

### Method B — closed form

**说明**: 与 Method A 是同一数值, 交稿任选一种即可.

**Answer**:
> With $p_n$ as in Method A, the recursion $p_{n+1}=3/5+(1/10)p_n$ has fixed point $2/3$, and
> $$
> p_{n+1}-\frac23=\frac1{10}\Bigl(p_n-\frac23\Bigr).
> $$
> Since $p_0-2/3=-1/6$,
> $$
> p_n=\frac23-\frac16\cdot\frac{1}{10^n}.
> $$
> Therefore
> $$
> p_3=\frac23-\frac{1}{6000}=\frac{3999}{6000}=\frac{1333}{2000}.
> $$

---

## 5. Classes, transient states, and recurrent states

**说明**: 互通类按双向可达划分. 有限闭互通类里的状态都常返: 若该类全暂态, 则从类内出发的 $n$ 步概率逐项趋于 $0$, 但它们对类内状态求和恒为 $1$, 矛盾. 能离开且永不返回的状态是暂态. 三个矩阵的结论: $P_1,P_2$ 各只有一个类且全体常返; $P_3$ 有三个类, 只有状态 $1$ 暂态.

**Answer**:
> Label states $0,1,2,\ldots$ in the order of the rows. A finite closed communicating class consists entirely of recurrent states. Reason: the chain restricted to that class is finite and irreducible. If every state there were transient, then $p_{ab}^{(n)}\to 0$ for all states $a,b$ in the class, while $\sum_b p_{ab}^{(n)}=1$, which is impossible for a finite sum. Recurrence is a class property, so the whole class is recurrent. A state that can reach a different closed class, and then cannot return, is transient.
>
> **Chain $P_1$.**
> $$
> P_1=\begin{pmatrix}
> 0 & 1/3 & 2/3\\
> 1/2 & 0 & 1/2\\
> 1/4 & 3/4 & 0
> \end{pmatrix}.
> $$
> The positive transitions are $0\to 1$, $0\to 2$, $1\to 0$, $1\to 2$, $2\to 0$, $2\to 1$. Thus $0\leftrightarrow 1\leftrightarrow 2$. There is one class $\{0,1,2\}$, and it is closed. All three states are recurrent.
>
> **Chain $P_2$.**
> $$
> P_2=\begin{pmatrix}
> 0 & 0 & 0 & 1\\
> 0 & 0 & 0 & 1\\
> 1/3 & 2/3 & 0 & 0\\
> 0 & 0 & 1 & 0
> \end{pmatrix}.
> $$
> The one-step arrows are $0\to 3$, $1\to 3$, $2\to 0$, $2\to 1$, $3\to 2$. Then, for example,
> $$
> 0\to 3\to 2\to 1,\qquad 1\to 3\to 2\to 0,\qquad 0\to 3\to 2,\qquad 2\to 0\to 3.
> $$
> Every ordered pair communicates, so there is one closed class $\{0,1,2,3\}$. All four states are recurrent.
>
> **Chain $P_3$.**
> $$
> P_3=\begin{pmatrix}
> 1/2 & 0 & 1/2 & 0 & 0\\
> 1/4 & 1/2 & 1/4 & 0 & 0\\
> 1/3 & 0 & 2/3 & 0 & 0\\
> 0 & 0 & 0 & 2/3 & 1/3\\
> 0 & 0 & 0 & 1/2 & 1/2
> \end{pmatrix}.
> $$
> - From $\{0,2\}$ the chain stays in $\{0,2\}$, and $0\to 2\to 0$, so $\{0,2\}$ is a closed class. States $0$ and $2$ are recurrent.
> - From $\{3,4\}$ the chain stays in $\{3,4\}$, and $3\leftrightarrow 4$, so $\{3,4\}$ is a closed class. States $3$ and $4$ are recurrent.
> - State $1$ communicates only with itself: $1\to 0$ and $1\to 2$, but neither $0$ nor $2$ can reach $1$. Each step from $1$ moves to $\{0,2\}$ with probability $1/2$ and then never returns. Hence
>   $$
>   f_{11}=P_1(T_1^+<\infty)=\frac12<1,
>   $$
>   so state $1$ is transient. Equivalently, $p_{11}^{(n)}=(1/2)^n$ and $\sum_n p_{11}^{(n)}<\infty$.
>
> Summary:
>
> | Chain | Classes | Recurrent | Transient |
> |---|---|---|---|
> | $P_1$ | $\{0,1,2\}$ | $0,1,2$ | none |
> | $P_2$ | $\{0,1,2,3\}$ | $0,1,2,3$ | none |
> | $P_3$ | $\{0,2\}$, $\{1\}$, $\{3,4\}$ | $0,2,3,4$ | $1$ |

---

## 6. Number of distinct samples is a Markov chain

**说明**: $X_n$ 是前 $n$ 次抽样里不同取值的个数, 状态在 $\{1,\ldots,N\}$. 下一步只可能停在原个数或加 $1$. 给定当前集合的大小是 $i$ 后, 新样本落在集合外的概率恒为 $(N-i)/N$, 与集合具体是哪一个无关, 也与更早的计数无关. 所以 $\{X_n:n\ge 1\}$ 是时齐马氏链.

**Answer**:
> Let $\xi_1,\xi_2,\ldots$ be i.i.d. and uniform on $\{1,\ldots,N\}$, and let
> $$
> X_n=\bigl|\{\xi_1,\ldots,\xi_n\}\bigr|,\qquad n\ge 1.
> $$
> Then $X_1=1$ and $X_n\in\{1,\ldots,N\}$. Also $X_{n+1}\in\{X_n,X_n+1\}$.
>
> Let $A_n=\{\xi_1,\ldots,\xi_n\}$. Conditionally on $A_n=A$ with $|A|=i$, the next sample $\xi_{n+1}$ is independent of $(\xi_1,\ldots,\xi_n)$ and
> $$
> P(\xi_{n+1}\notin A\mid A_n=A)=\frac{N-i}{N},\qquad
> P(\xi_{n+1}\in A\mid A_n=A)=\frac{i}{N}.
> $$
> Both quantities depend on $A$ only through $i=|A|$.
>
> Now fix a history $X_n=i,X_{n-1}=i_{n-1},\ldots,X_1=i_1$ of positive probability. On this event, $|A_n|=i$. Splitting into the finitely many sets of size $i$ compatible with the history, every atom gives the same conditional probability. Therefore
> $$
> \begin{aligned}
> P(X_{n+1}=i+1\mid X_n=i,X_{n-1}=i_{n-1},\ldots,X_1=i_1)&=\frac{N-i}{N},\\
> P(X_{n+1}=i\mid X_n=i,X_{n-1}=i_{n-1},\ldots,X_1=i_1)&=\frac{i}{N},
> \end{aligned}
> $$
> and the conditional probability is $0$ for every other target state. The right-hand sides depend on the past only through $X_n=i$, and they do not depend on $n$. Thus $\{X_n:n\ge 1\}$ is a time-homogeneous Markov chain on $\{1,\ldots,N\}$, with
> $$
> p_{i,i}=\frac{i}{N},\qquad p_{i,i+1}=\frac{N-i}{N}
> \quad(1\le i\le N-1),
> $$
> and $p_{N,N}=1$. For every other pair, $p_{ij}=0$.

---

## 7. Every state of the Ehrenfest chain is recurrent

**说明**: 用讲义例 4.1.6: $r$ 个球, 状态是第一个 urn 里的球数, $p_{k,k-1}=k/r$, $p_{k,k+1}=(r-k)/r$. 这是有限路径图, 不可约. 有限不可约链不能全是暂态, 否则 $n$ 步转移概率趋于 $0$ 但每行和为 $1$. 常返是类性质, 所以全体常返.

**Answer**:
> In the Ehrenfest chain of the lecture notes there are $r$ balls. Let $X_n$ be the number of balls in the first urn. The state space is the finite set $\{0,1,\ldots,r\}$, and
> $$
> p_{k,k-1}=\frac{k}{r}\ (1\le k\le r),\qquad
> p_{k,k+1}=\frac{r-k}{r}\ (0\le k\le r-1).
> $$
>
> The chain is irreducible. If $i<j$, the path $i\to i+1\to\cdots\to j$ has positive probability, because each upward step from $k<r$ has probability $(r-k)/r>0$. If $i>j$, the downward path has positive probability. Thus $i\leftrightarrow j$ for all states, and there is a single communicating class.
>
> This class is recurrent. Suppose, on the contrary, that some state is transient. Recurrence is a class property, so every state is transient. For a transient state $j$ and any start $i$, the expected number of visits to $j$ is finite, hence $p_{ij}^{(n)}\to 0$ as $n\to\infty$. But for each fixed $i$,
> $$
> \sum_{j=0}^{r}p_{ij}^{(n)}=1.
> $$
> The left side is a finite sum of terms tending to $0$, so its limit is $0$, a contradiction.
>
> Therefore every state is recurrent.
