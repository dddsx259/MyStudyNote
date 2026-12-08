# Stochastic Optimization: 随机优化

- **来源**: `Lec/Lec05 stochastic slides.pdf` (**18 页**; Moodle `_handout` = 原 slides)
- **核对**: `Lec/Lec05 stochastic withnotes.pdf` (59 帧). 逐帧比对: 它是同一 18 页的**渐进展开版** (每帧多露出一条 bullet), 文本层与 slides 逐句一致, 没有额外手写公式、新定理或新例题; 其中多露出的强调句 (「更频繁地更新」「小 batch 的代价」「$\beta=0.9$ 时新 batch 权重 $0.1$」「AdamW 是 LLM 的默认优化器」「与 SGD 同阶, 仍有改进空间」) 已并入下文对应位置, 并标注 (withnotes 强调)
- **课程**: MATH3900, Prof. Lexiao Lai, 2026–27 S1
- **位置**: 承接 Lec02 (光滑无约束 GD), Lec03 (投影梯度), Lec04 (次梯度与邻近梯度). 那三讲的每一次迭代都要求**完整**梯度 $\nabla F(x_k)$ 或完整次梯度; 本讲去掉这条前提, 每步只用 $b$ 个样本估计梯度
- **说明**: 每个定理 / 命题 / 推论 / 带保证的公式后面紧跟 **证明** 或 **证明思路**. 范数一律欧氏范数 (Euclidean norm) $\lVert\cdot\rVert$. 期望 $\mathbb{E}$ 都相对 batch 的抽样; 条件期望 $\mathbb{E}[\,\cdot\mid x_k]$ 表示「历史 $x_0,\dots,x_k$ 已定, 只对第 $k$ 步的 batch 求期望」
- **引用约定**: 下降引理 ($L$-光滑 $\Rightarrow$ 二次上界) 与 $L$-光滑 / $\mu$-强凸 / 条件数 $\kappa=L/\mu$ 的原始陈述见 **Lec02 §4 与 §6**; 投影的变分刻画见 **Lec03 §A.8**, 梯度映射与 PGD 的下降引理见 **§A.13–A.15**; 次梯度法的 $O(1/\sqrt k)$ 与「噪声信息只给 $1/\sqrt k$」的对照见 **Lec04 §4.3–4.4**. 上述结论下文直接引用并点名小节号, 可回查

---

## 这一讲在回答什么

有限和 (finite-sum) 目标 $F(x)=\frac1n\sum_{i=1}^n\ell_i(x)$ 的一次全梯度步要算 $n$ 个样本梯度. p.3 把代价摆出来: FineWeb 的 18.5 万亿 token 一次过网络, 光残差流就要 265 PB 显存; DeepSeek-V4-Pro 的权重本身 3.2 TB. 全梯度 GD 在神经网络上**不可行**, 不是「慢一点」而是「做不了」.

于是把梯度换成 mini-batch 估计 $g_k=\frac1b\sum_{i\in B_k}\nabla\ell_i(x_k)$, 每步只看 $b$ 个样本. 这一讲补四件事:

1. **估计的统计性质.** 无偏 ($\mathbb{E}[g_k\mid x_k]=\nabla F(x_k)$) 与方差 ($\mathbb{E}\lVert g_k-\nabla F\rVert^2=\sigma^2/b$) 是两个必须分开看的东西; 三种抽样方案 (有放回 / 无放回 / 随机重排) 只有前两个给**条件**无偏.
2. **噪声下的收敛保证.** 非凸时得到 $\frac1K\sum\mathbb{E}\lVert\nabla F(x_k)\rVert^2=O(1/\sqrt K+\sigma^2/(b\sqrt K))$; 凸时平均迭代 $\bar x_K$ 的**损失间隙** (excess loss) 也是 $O(1/\sqrt K)$. 两个界都显示: 噪声项不随 $K$ 消失, 只被平均掉.
3. **动量与加速.** 重球动量 (heavy-ball) 与 Nesterov 动量只差「梯度在 $x_k$ 还是在前瞻点 $y_k$ 取」, 但在 $L$-光滑 $\mu$-强凸下 Nesterov 有 $2(1-1/\sqrt\kappa)^k$ 的保证, 比 GD 的 $(1-1/\kappa)^k$ 好一个 $\sqrt\kappa$.
4. **自适应预条件.** 全矩阵 Newton 要 $O(d^2)$ 存储 / $O(d^3)$ 求解; 只留对角的 $h_{k,j}$ 就变成 AdaGrad (累积平方) 与 Adam (两个 EMA + 偏差修正), 再往上是 AdamW (解耦正则) 与 Muon (矩阵参数的谱归一化).

一句话对照: Lec02--04 的算法都在问「方向怎么取」, 这一讲多问一层「方向本身是估的, 估错了会怎样」. 记号: $b$ batch 大小, $g_k$ batch 梯度, $\sigma^2(x_k)$ 单样本梯度方差, $\alpha$ 步长, $\kappa=L/\mu$ 条件数, $m_k/v_k$ 一阶 / 二阶 EMA, $\beta$ 动量系数, $\mathrm{msign}$ 矩阵符号函数.

---

## 1. 有限和问题: 为什么不能用全梯度 (p.2–3)

### 1.1 问题形式 (p.2)

问题 $\min_{x\in\mathbb{R}^d}F(x)$, $F(x)=\frac1n\sum_{i=1}^n\ell_i(x)$, 其中 $\ell_i:\mathbb{R}^d\to\mathbb{R}$ 是第 $i$ 个样本上的可微损失. 神经网络 $h$ 在输入 $a_i$、目标 $y_i$ 上贡献 $\ell_i(x)=L(h(a_i;x),y_i)$; 参数 $x$ 是全网络权重, 所以 $d$ 是参数量.

全梯度 GD 是 Lec02 的算法: $x_{k+1}=x_k-\alpha_k\nabla F(x_k)$, $\nabla F(x_k)=\frac1n\sum_i\nabla\ell_i(x_k)$. 每步代价 $\Theta(nd)$ (一次前向 + 一次反向传播遍历 $n$ 个样本). 问题: 「能不能用 GD 训练神经网络?」答案是不能直接用, 因为每步都要把整个数据集过一遍.

### 1.2 一次全梯度步的代价 (p.3)

| 数据集 | 规模 | 模型 | 参数量 |
|---|---|---|---|
| ImageNet-1K | 128 万张图 | ResNet-50 | 2560 万 |
| FineWeb | $>18.5$ 万亿 token | DeepSeek-V4-Pro | 1.6 万亿 |
| RedPajama-V2 子集 | $\approx30.4$ 万亿 token | Kimi K3 | 2.8 万亿 |

三个可复算的换算 (顺带练习数量级感):

- 每 token ID 4 字节: $1.85\times10^{13}\times4=7.4\times10^{13}$ B $=74$ TB, 只是输入.
- 每参数 16 bit: $1.6\times10^{12}\times2=3.2\times10^{12}$ B $=3.2$ TB, 只是权重.
- 把 FineWeb 一次过完, 隐宽 $7168$, 残差流每值 2 字节: $1.85\times10^{13}\times7168\times2\approx2.65\times10^{17}$ B $=265$ PB.

**梯度累积 (gradient accumulation) 不够.** 分小块处理省显存, 但**更新之前仍要过完整个数据集**, 所以时间上仍是每步一次全量遍历. 真正要省的是「更新前看到的样本数」, 于是问题变成: 能不能只用几个样本估梯度, 然后更频繁地更新? (withnotes 强调: 这句是本讲的出发点.)

**代价的实质.** 全梯度的代价是 $\Theta(n)$ 次「单样本梯度」; 我们想把它降到 $b\ll n$ 次. 这不是近似计算, 是**用随机量替换确定量**, 因此后面所有结论都只能是期望意义、且带一个不随 $K$ 消失的方差项.

---

## 2. Mini-batch SGD: 算法、抽样与方差 (p.4–6)

### 2.1 算法 (p.4)

**算法 (mini-batch SGD, 小批量随机梯度下降).** 输入: $x_0\in\mathbb{R}^d$, batch 大小 $b\ge1$, 正步长 $\alpha_k$.

1. 对 $k=0,1,2,\ldots$:
2. 抽一个 batch $B_k=\{i_1,\dots,i_b\}\subseteq\{1,\dots,n\}$, $\lvert B_k\rvert=b$
3. 在当前点算平均梯度 $g_k=\frac1b\sum_{i\in B_k}\nabla\ell_i(x_k)$
4. 走一步 $x_{k+1}=x_k-\alpha_kg_k$

两点要注意: batch 内所有梯度都在**同一个点** $x_k$ 求值 (不是逐样本更新); 神经网络里 $g_k$ 由**对 batch 做一次反向传播**得到, 所以一步的实际代价是 $\Theta(bd)$ 而不是 $b$ 次独立的前向. $b=1$ 是纯 SGD, $b=n$ 退回 GD.

**batch 大小的取舍 (p.4 表).**

| | 小 batch | 大 batch |
|---|---|---|
| 输入与激活的显存 | 少 | 多 |
| $g_k$ 的方差 | 高 | 低 |
| 同样样本数下的更新次数 | 多 | 少 |

三行互相牵制: 固定样本预算 $S$, 更新次数是 $S/b$, 每步方差是 $\sigma^2/b$. 第 3.4 小节会把这个权衡算成一个最优 $b^\star$.

### 2.2 三种抽样方案, 谁给了无偏 (p.5)

p.5 用 4 个样本 $A,B,C,D$ 画了两批抽样, 三种规则:

- **有放回均匀 (uniform with replacement)**: 每个下标独立均匀地抽, 所以同一批里可能出现重复 (图中 batch 1 有 $A,A$).
- **无放回均匀 (uniform without replacement)**: 每步抽一个 $b$ 元子集, 批内不重复.
- **随机重排 (random reshuffling)**: 每个 epoch 把 $n$ 个下标随机排列, 再切成 $n/b$ 个 batch, 一个 epoch 内每个样本恰好用一次.

**命题 (前两种方案的 (条件) 无偏性).** 设 $x_k$ 给定. 若 $B_k$ 是 $b$ 个下标的有放回均匀样本, 或均匀的 $b$ 元子集, 则 $\mathbb{E}[g_k\mid x_k]=\nabla F(x_k)$.

**证明.** 有放回: 每个 $i_t$ 独立且 $\mathbb{P}(i_t=j)=1/n$, 故

$$
\mathbb{E}[g_k\mid x_k]=\frac1b\sum_{t=1}^b\mathbb{E}\bigl[\nabla\ell_{i_t}(x_k)\bigr]
=\frac1b\sum_{t=1}^b\frac1n\sum_{j=1}^n\nabla\ell_j(x_k)=\nabla F(x_k).
$$

无放回: 每个下标被选中的概率是 $b/n$ (位置对称: 选中总数恒为 $b$, 故 $n$ 个下标概率相等且和为 $b$). 于是

$$
\mathbb{E}[g_k\mid x_k]=\frac1b\sum_{j=1}^n\mathbb{P}(j\in B_k)\nabla\ell_j(x_k)
=\frac1b\cdot\frac bn\sum_{j=1}^n\nabla\ell_j(x_k)=\nabla F(x_k).
$$

**随机重排为什么不在命题里.** 重排后每个下标在**整个 epoch 内**的入选概率仍是 $1/n$, 把期望对「整个随机排列」取, 边际 (marginal) 仍无偏. 但在 epoch 内部, 第二批的条件分布已经知道第一批用掉了谁 (p.5 原话: 用完 $A,B$ 后只剩 $C,D$, 它们的平均梯度可以和全梯度不同), 所以 $\mathbb{E}[g_k\mid x_k,B_0,\dots,B_{k-1}]\neq\nabla F(x_k)$ 在 epoch 内部一般不成立. 第 3 节的定理假设的正是**条件**无偏, 严格来说随机重排不满足; 实践中它仍广泛使用, 因为「一个 epoch 内不重复」降低了批间相关性, 实测常常更快. 读定理时要知道这个缝在哪.

### 2.3 方差: 单样本梯度与 batch 梯度 (p.6)

在 $x_k$ 处定义**单样本梯度方差** (mean squared error of one uniformly sampled gradient) $\sigma^2(x_k)=\frac1n\sum_{i=1}^n\lVert\nabla\ell_i(x_k)-\nabla F(x_k)\rVert^2$, 它衡量「一个样本的梯度」离全梯度多远, 与 $b$ 无关.

**命题 (mini-batch 梯度的方差).** 给定 $x_k$, 若 $B_k$ 的 $b$ 个下标**独立均匀有放回**地取自 $\{1,\dots,n\}$, 则

$$
\mathbb{E}[g_k\mid x_k]=\nabla F(x_k),\qquad
\mathbb{E}\bigl[\lVert g_k-\nabla F(x_k)\rVert^2\mid x_k\bigr]=\frac{\sigma^2(x_k)}{b}.
$$

**证明.** 令 $Z_t=\nabla\ell_{i_t}(x_k)-\nabla F(x_k)$. 独立同分布, $\mathbb{E}Z_t=0$, $\mathbb{E}\lVert Z_t\rVert^2=\sigma^2(x_k)$, 且 $t\neq s$ 时 $\mathbb{E}\langle Z_t,Z_s\rangle=\langle\mathbb{E}Z_t,\mathbb{E}Z_s\rangle=0$ (独立性). 又 $g_k-\nabla F(x_k)=\frac1b\sum_t Z_t$, 展开:

$$
\mathbb{E}\Bigl\lVert\frac1b\sum_{t=1}^bZ_t\Bigr\rVert^2
=\frac1{b^2}\sum_{t=1}^b\mathbb{E}\lVert Z_t\rVert^2+\frac1{b^2}\sum_{t\neq s}\mathbb{E}\langle Z_t,Z_s\rangle
=\frac1{b^2}\cdot b\,\sigma^2(x_k)=\frac{\sigma^2(x_k)}{b}.
$$

**推论 (无放回的方差更小, 自拟).** 若 $B_k$ 是均匀 $b$ 元子集 ($b\le n$), 则在同设定下

$$
\mathbb{E}\bigl[\lVert g_k-\nabla F(x_k)\rVert^2\mid x_k\bigr]=\frac{\sigma^2(x_k)}{b}\cdot\frac{n-b}{n-1}\ \le\ \frac{\sigma^2(x_k)}{b},
$$

$b=n$ 时方差为 $0$.

**证明.** 记 $Z_j=\nabla\ell_j(x_k)-\nabla F(x_k)$, 则 $\sum_{j=1}^nZ_j=0$ 且 $\frac1n\sum_j\lVert Z_j\rVert^2=\sigma^2$. 对 $j\neq l$,

$$
\sum_{j\neq l}\langle Z_j,Z_l\rangle=\Bigl\lVert\sum_jZ_j\Bigr\rVert^2-\sum_j\lVert Z_j\rVert^2=-n\sigma^2
\ \Longrightarrow\
\frac1{n(n-1)}\sum_{j\neq l}\langle Z_j,Z_l\rangle=-\frac{\sigma^2}{n-1}.
$$

这个平均值就是「抽到的一对**不同**下标的协方差」. 于是

$$
\mathbb{E}\Bigl\lVert\frac1b\sum_{i\in B}Z_i\Bigr\rVert^2
=\frac1{b^2}\Bigl[b\,\sigma^2+b(b-1)\cdot\Bigl(-\frac{\sigma^2}{n-1}\Bigr)\Bigr]
=\frac{\sigma^2}{b}\Bigl(1-\frac{b-1}{n-1}\Bigr),
$$

即 $\frac{\sigma^2}{b}\cdot\frac{n-b}{n-1}$. 因子 $\frac{n-b}{n-1}$ 叫**有限总体修正 (finite population correction)**, 在 $b=n$ 时归零.

**小例 (可手算, $n=4,b=2$).** 设 $x_k$ 处四个单样本梯度是 $1,1,-1,-1$ (一维). 则 $\nabla F=0$, $\sigma^2=\frac14(1+1+1+1)=1$.

- 有放回, $b=2$: 均方误差 $=\sigma^2/b=1/2$, 均方根误差 $=1/\sqrt2\approx0.707$.
- 无放回, $b=2$: 修正因子 $\frac{4-2}{4-1}=\frac23$, 均方误差 $=2/3\approx0.667$.

**读法.** 均方根误差是 $\sigma(x_k)/\sqrt b$: 要把误差减半, $b$ 要**乘 4**. 这是「大方差换小方差」的平方根代价, 也是 3.4 节最优 $b$ 的来源.

---

## 3. Mini-batch SGD 的收敛 (p.7)

### 3.1 定理 (p.7)

**定理 (mini-batch SGD 的收敛).** 设 $F$ 为 $L$-光滑, 下界 $F_{\inf}$. 从 $x_0$ 出发跑 $K\ge1$ 步, 取常步长 $\alpha=1/(L\sqrt K)$, 且

$$
\mathbb{E}[g_k\mid x_k]=\nabla F(x_k),\qquad
\mathbb{E}\bigl[\lVert g_k-\nabla F(x_k)\rVert^2\mid x_k\bigr]\le\frac{\sigma^2}{b}.
$$

则:

- **(平稳性, stationary)** $F$ 可以非凸:

$$
\frac1K\sum_{k=0}^{K-1}\mathbb{E}\bigl\lVert\nabla F(x_k)\bigr\rVert^2
\le\frac{2L\bigl(F(x_0)-F_{\inf}\bigr)+\sigma^2/b}{\sqrt K}.
$$

- **(超额损失, excess loss)** 若 $F$ 还凸, 极小点 $x^\star$, 则平均迭代 $\bar x_K=\frac1K\sum_{k=0}^{K-1}x_k$ 满足

$$
\mathbb{E}[F(\bar x_K)]-F(x^\star)\le\frac{L\lVert x_0-x^\star\rVert^2+\sigma^2/(Lb)}{2\sqrt K}.
$$

两个界都是 $O(1/\sqrt K)$, 只差在「量什么」: 前者量梯度范数的平方均值 (非凸也能用), 后者量函数值间隙 (要凸性把梯度信息换成函数值信息). **证明.** 第一式见 3.2 (完整证明, 常数为可复算的紧形式), 第二式见 3.3 (证明思路, 常数略松).

### 3.2 证明: 平稳性 (p.7 第一式)

**证明.** 三步.

**第一步: 下降引理, 但方向是估的.** 由 Lec02 §4 的下降引理 ($F$ 为 $L$-光滑), 取 $u=x_k$, $v=x_{k+1}=x_k-\alpha g_k$:

$$
F(x_{k+1})\le F(x_k)-\alpha\langle\nabla F(x_k),g_k\rangle+\frac{L\alpha^2}{2}\lVert g_k\rVert^2 .
$$

**第二步: 取条件期望, 无偏性与方差各用一次.** 给定 $x_k$, $g_k$ 的均值是 $\nabla F(x_k)$, 所以

$$
\mathbb{E}\bigl[\langle\nabla F(x_k),g_k\rangle\mid x_k\bigr]=\lVert\nabla F(x_k)\rVert^2,
$$

$$
\mathbb{E}\bigl[\lVert g_k\rVert^2\mid x_k\bigr]
=\lVert\nabla F(x_k)\rVert^2+\mathbb{E}\bigl[\lVert g_k-\nabla F(x_k)\rVert^2\mid x_k\bigr]
\le\lVert\nabla F(x_k)\rVert^2+\frac{\sigma^2}{b}.
$$

(交叉项 $\mathbb{E}\langle\nabla F_k,g_k-\nabla F_k\rangle=0$ 因为 $\nabla F_k$ 在条件下是常数.) 代入第一步:

$$
\mathbb{E}[F(x_{k+1})\mid x_k]\le F(x_k)-\Bigl(\alpha-\frac{L\alpha^2}{2}\Bigr)\lVert\nabla F(x_k)\rVert^2+\frac{L\alpha^2\sigma^2}{2b}.
$$

**第三步: 步长系数与望远镜求和.** $\alpha=1/(L\sqrt K)$ 时

$$
\alpha-\frac{L\alpha^2}{2}=\frac1{L\sqrt K}-\frac1{2LK}=\frac{2\sqrt K-1}{2LK}\ \ge\ \frac1{2L\sqrt K}\qquad(K\ge1),
$$

右边用了 $2\sqrt K-1\ge\sqrt K$. 于是

$$
\frac1{2L\sqrt K}\mathbb{E}\lVert\nabla F(x_k)\rVert^2\le\mathbb{E}[F(x_k)]-\mathbb{E}[F(x_{k+1})]+\frac{\sigma^2}{2Lb},
$$

最后一项来自 $K$ 个 $L\alpha^2\sigma^2/(2b)=L\sigma^2/(2L^2Kb)=\sigma^2/(2LKb)$ 的和: $K\cdot\sigma^2/(2LKb)=\sigma^2/(2Lb)$. 对 $k=0,\dots,K-1$ 求和, 左边望远镜只剩 $\mathbb{E}F(x_0)-\mathbb{E}F(x_K)\le F(x_0)-F_{\inf}$:

$$
\frac1{2L\sqrt K}\sum_{k=0}^{K-1}\mathbb{E}\lVert\nabla F(x_k)\rVert^2
\le F(x_0)-F_{\inf}+\frac{\sigma^2}{2Lb}.
$$

两边乘 $2L\sqrt K$ 再除以 $K$ ($\sqrt K/K=1/\sqrt K$) 即得.

**注 (为什么是 $1/\sqrt K$ 而不是 $1/K$).** 若 $\sigma=0$ 且取 $\alpha=1/L$, 同一条推导给的是 $\frac1K\sum\lVert\nabla F(x_k)\rVert^2\le 2L(F(x_0)-F_{\inf})/K$, 正是 Lec02 的 $O(1/K)$. 这里退化成 $1/\sqrt K$ 纯粹因为**为了抗噪把步长压到了 $1/(L\sqrt K)$**: 步长小了 $\sqrt K$ 倍, 每步的下降就小了 $\sqrt K$ 倍. 速率损失不是 SGD 的 intrinsic 性质, 是「噪声未知 + 常步长」的代价.

### 3.3 证明思路: 凸情形的超额损失 (p.7 第二式)

**证明思路.** 换一个出发点: 不量函数值, 先量到 $x^\star$ 的距离. 展开

$$
\lVert x_{k+1}-x^\star\rVert^2=\lVert x_k-x^\star\rVert^2-2\alpha\langle g_k,x_k-x^\star\rangle+\alpha^2\lVert g_k\rVert^2 .
$$

**第一步 (凸性把梯度内积换成间隙).** $\mathbb{E}[\langle g_k,x_k-x^\star\rangle\mid x_k]=\langle\nabla F(x_k),x_k-x^\star\rangle\ge F(x_k)-F(x^\star)$, 后者是 Lec02 的凸性一阶条件. 取期望并对 $k$ 求和, 左边望远镜 (再用 $\lVert x_K-x^\star\rVert^2\ge0$):

$$
2\alpha\sum_{k=0}^{K-1}\bigl(\mathbb{E}F(x_k)-F(x^\star)\bigr)
\le\lVert x_0-x^\star\rVert^2+\alpha^2\sum_{k=0}^{K-1}\mathbb{E}\lVert g_k\rVert^2 .
$$

**第二步 (控制 $\sum\mathbb{E}\lVert g_k\rVert^2$).** 借用 3.2 第二步的一步不等式并取 $\alpha-\frac{L\alpha^2}2\ge\frac\alpha2$ ($K\ge1$): $\mathbb{E}\lVert\nabla F(x_k)\rVert^2\le\frac2\alpha(\mathbb{E}F(x_k)-\mathbb{E}F(x_{k+1}))+\frac{L\alpha\sigma^2}{b}$. 求和得 $\sum_k\mathbb{E}\lVert\nabla F(x_k)\rVert^2\le\frac{2\Delta}{\alpha}+\frac{L\alpha K\sigma^2}{b}$, 其中 $\Delta:=F(x_0)-F(x^\star)$. 又 $\mathbb{E}\lVert g_k\rVert^2=\mathbb{E}\lVert\nabla F(x_k)\rVert^2+\sigma^2/b$, 所以

$$
\sum_{k=0}^{K-1}\mathbb{E}\lVert g_k\rVert^2\le\frac{2\Delta}{\alpha}+\frac{L\alpha K\sigma^2}{b}+\frac{K\sigma^2}{b}.
$$

**第三步 (Jensen 换成平均迭代).** $F$ 凸 $\Rightarrow F(\bar x_K)\le\frac1K\sum_kF(x_k)$. 代入第一步并除以 $2\alpha K$, 用 $\alpha=1/(L\sqrt K)$, 记 $R=\lVert x_0-x^\star\rVert$:

$$
\mathbb{E}[F(\bar x_K)]-F(x^\star)
\le\underbrace{\frac{LR^2}{2\sqrt K}}_{\text{初始化项}}
+\underbrace{\frac{\Delta}{K}+\frac{\sigma^2}{Lb\sqrt K}}_{\text{低阶项与噪声项}}.
$$

**与定理写法的差别.** 定理印的是 $\dfrac{LR^2+\sigma^2/(Lb)}{2\sqrt K}$. 本推导多出一个 $\Delta/K$ 和一个 $\frac12$ 的系数差: $\Delta/K\le\Delta/\sqrt K$, 而 $\Delta\le\frac L2R^2$ (下降引理取 $u=x^\star$, $v=x_0$), 所以两者只差常数, 速率 $1/\sqrt K$ 与对 $b$ 的依赖 $1/b$ 完全一致. 要记住的是结构: **初始化项 $\propto R^2$ 与 $b$ 无关, 噪声项 $\propto\sigma^2/b$**.

### 3.4 读法: 步长、batch、以及最优 batch 大小

**(a) 步长依赖预算.** $\alpha=1/(L\sqrt K)$ 里的 $K$ 是**总步数预算**, 要在开跑前定. 它比 Lec02 的 $1/L$ 小 $\sqrt K$ 倍: 噪声逼你把步长压小, 否则 $g_k$ 的误差被 $\alpha$ 放大. 实务里用衰减步长 $\alpha_k\propto1/\sqrt k$ 代替, 效果等价而不必预知 $K$.

**(b) 界是「平均」不是「最后」.** 平稳性界量的是 $\frac1K\sum_k$ (梯度范数的平均), 凸界量的是 $\bar x_K$ (迭代平均). 想从实际轨迹里取一个点, 要**均匀随机抽一个 $x_k$** (p.16 对 Adam 明说了这一点), 取最后一个 $x_{K-1}$ 没有保证.

**(c) 噪声不消失.** 平稳性界里 $\sigma^2/b$ 在分子、$1/\sqrt K$ 在分母, 所以 $K\to\infty$ 时界 $\to0$; 但对固定 $K$, 增大 $b$ 只把噪声项按 $1/b$ 压. 这就是「SGD 在常步长下只能收敛到最优点附近的一个邻域」的定量版本; 要精确收敛得让 $\alpha_k\to0$.

**(d) 最优 batch 大小 (自拟).** 固定**样本预算** $S=bK$ (总反向传播次数 $\propto S$), 把 $K=S/b$ 代进 3.3 的界:

$$
\mathbb{E}[F(\bar x_K)]-F(x^\star)\ \lesssim\ \frac{LR^2}{2}\sqrt{\frac bS}+\frac{\sigma^2}{L\sqrt{bS}}
=A\sqrt b+\frac{B}{\sqrt b},\qquad A=\frac{LR^2}{2\sqrt S},\ B=\frac{\sigma^2}{L\sqrt S}.
$$

由 $A-\frac{B}{2b^{3/2}}=0$ 得 $b^\star=(\frac{B}{2A})^{2/3}=(\frac{\sigma^2}{L^2R^2})^{2/3}$, 与 $S$ 无关. 两项的物理含义: 第一项随 $b$ **增大** (大 batch 每步更准, 但同样样本数下更新次数少, 统计效率下降, 这是「大方差的平方根代价」的另一面); 第二项随 $b$ **减小** (批内平均). 噪声大就该用大 batch, 而**盲目把 batch 加到超过 $b^\star$ 只会浪费样本**. 这也解释了 p.4 表格里「同样样本数下更新次数」为什么要单列一行.

---

## 4. 动量: 重球与 Nesterov (p.8–11)

### 4.1 重球动量 (p.8)

p.8 的图: 同一个二次型 (狭长山谷), GD 沿谷底方向进展极慢, 因为最慢方向的特征值小、$\alpha$ 被最大特征值卡住 (Lec02 §6: $\alpha\le1/L$, 收敛因子 $1-\mu/L$). 重球 (heavy-ball) 动量把上一步的**位移**带一部分过来: 取 $x_{-1}=x_0$, $\alpha>0$, $0\le\beta<1$,

$$
x_{k+1}=x_k-\alpha\nabla F(x_k)+\beta\,(x_k-x_{k-1}).
$$

同起点同步长下, 蓝色轨迹摆动更小、沿谷走得更远. 直觉: 在方向一致的坐标上, 动量把连续几步累加成更大的有效步长; 在来回摆动的坐标上, 前后两步相消, 摆动被压掉. 这正是「加速慢方向、抑制快方向」的分工, 但注意它是**线性**滤波, 不区分有用信号与噪声.

**小例 (二维二次型, 可手算).** $f(x)=\frac12(x_1^2+100x_2^2)$, 即 $\mu=1$, $L=100$, $\kappa=100$, $x^\star=0$.

- GD, $\alpha=1/L=0.01$: 两个方向各按 $1-0.01\lambda_i$ 收缩, 即 $0.99$ 与 $0$. 最慢因子 $1-1/\kappa=0.99$, 把间隙减半要 $\log0.5/\log0.99\approx69$ 步.
- 重球, 经典最优取 $\alpha=\frac{4}{(\sqrt L+\sqrt\mu)^2}=0.03306$, $\beta=\bigl(\frac{\sqrt L-\sqrt\mu}{\sqrt L+\sqrt\mu}\bigr)^2=0.6694$: 对 $\lambda\in[1,100]$ 逐个算迭代矩阵 $\begin{pmatrix}1-\alpha\lambda+\beta&-\beta\\1&0\end{pmatrix}$ 的谱半径, 最坏值恰为 $\sqrt\beta=0.8182$ (在 $\lambda\approx1.9$ 处取到), 减半约 $4$ 步.

也就是说, 在**无噪声的二次型**上重球快了一个量级. 但重球没有对**任意** $L$-光滑 $\mu$-强凸函数的证明, 而且对噪声不稳健: 噪声在动量里按 $\beta$ 累积, 稳态误差 $\propto\sigma/(1-\beta)$, $\beta\to1$ 时被放大. 这就是 p.9--10 转向 Nesterov 的原因.

### 4.2 重球 vs Nesterov: 只差前瞻点 (p.9)

令 $d_k=x_k-x_{k-1}$ 为上一步位移, 把 $\beta d_k$ 前推得到**前瞻点 (look-ahead point)**

$$
y_k=x_k+\beta d_k .
$$

- **重球**: 用**当前点** $x_k$ 的梯度, $x_{k+1}=y_k-\alpha\nabla F(x_k)$.
- **Nesterov**: 用**前瞻点** $y_k$ 的梯度, $x_{k+1}=y_k-\alpha\nabla F(y_k)$.

两者几何上只差「红色箭头从哪点出发」, 但 Nesterov 的梯度在「动量已经走到的地方」求值, 相当于**先用动量预测、再看预测点的坡度修正**, 是一个带预测的负反馈; 重球则是「先按旧坡度走, 再把动量加上去」. 这一点差别让 Nesterov 在强凸下有可证明的加速, 而重球在一般 $L$-光滑 $\mu$-强凸下没有同等的保证.

**(自拟) 重球的 EMA 视角**见 4.4: 两种动量的迭代都可写成「梯度的指数移动平均 + 按 $\alpha/(1-\beta)$ 的步长」, 区别只在 EMA 取在 $x_k$ 还是 $y_k$.

### 4.3 强凸下 Nesterov 的加速 (p.10)

**定理 (强凸下 Nesterov 的加速率).** 设 $F:\mathbb{R}^d\to\mathbb{R}$ 为 $L$-光滑且 $\mu$-强凸, $0<\mu\le L$, 极小点 $x^\star$, $\kappa=L/\mu$. 从 $x_{-1}=x_0$ 出发, 取步长 $\alpha=1/L$, 动量

$$
\beta=\frac{\sqrt\kappa-1}{\sqrt\kappa+1},
$$

则对每个 $k\ge1$,

$$
F(x_k)-F(x^\star)\le2\Bigl(1-\frac1{\sqrt\kappa}\Bigr)^k\bigl(F(x_0)-F(x^\star)\bigr).
$$

对照 Lec02 §6 的 GD: 同样的 $\alpha=1/L$ 只有 $F(x_k)-F(x^\star)\le(1-1/\kappa)^k(F(x_0)-F(x^\star))$.

**证明思路.** 完整证明用估计序列 (estimate sequence), 见 Nesterov《Introductory Lectures on Convex Optimization》Thm 2.2.2--2.2.3; 这里给出可复算的骨架.

**第一步 (一步下降, 在 $y_k$ 处).** $\alpha=1/L$ 且 $F$ 为 $L$-光滑, 把下降引理用在 $y_k$: $F(x_{k+1})=F(y_k-\tfrac1L\nabla F(y_k))\le F(y_k)-\frac1{2L}\lVert\nabla F(y_k)\rVert^2$.

**第二步 (强凸给下界).** 强凸定义取 $v=x^\star$ 并移项: $F(y_k)-F(x^\star)\le\langle\nabla F(y_k),y_k-x^\star\rangle-\frac\mu2\lVert y_k-x^\star\rVert^2$.

**第三步 (配平方成能量函数).** 目标是找一个「第三序列」$v_k$ 与正的权 $A_k$, 使

$$
A_{k+1}\bigl(F(x_{k+1})-F(x^\star)\bigr)+\frac12\lVert v_{k+1}-x^\star\rVert^2
\le A_k\bigl(F(x_k)-F(x^\star)\bigr)+\frac12\lVert v_k-x^\star\rVert^2 .
$$

把第一、二步代入并把 $y_k=x_k+\beta(x_k-x_{k-1})$ 展开, 会出现 $\lVert x_k-x^\star\rVert^2$、$\langle x_k-x^\star,x_{k-1}-x_k\rangle$、$\lVert x_k-x_{k-1}\rVert^2$ 三类项; 取 $v_{k+1}=x_k+\frac1\beta(x_{k+1}-x_k)$ (标准的第三序列) 并令 $\lVert x_k-x_{k-1}\rVert^2$ 的**总系数非负**, 即得该不等式.

**第四步 (两个条件定出 $\alpha,\beta$).** 系数非负 $\iff\beta\ge\frac{\sqrt\kappa-1}{\sqrt\kappa+1}$ (等号时收缩最紧); 同时要求 $A_k$ 以 $(1-1/\sqrt\kappa)^{-k}$ 增长. 把能量不等式从头乘到 $k$ 并除以 $A_k$:

$$
F(x_k)-F(x^\star)\le A_k^{-1}\bigl[\text{初始能量}\bigr]\le2\Bigl(1-\frac1{\sqrt\kappa}\Bigr)^k\bigl(F(x_0)-F(x^\star)\bigr).
$$

因子 $2$ 来自 $x_{-1}=x_0$: 第一步 $y_0=x_0$ 且动量项为零, 初始能量被「算了两遍」.

**为什么是 $\sqrt\kappa$.** $\beta=\frac{\sqrt\kappa-1}{\sqrt\kappa+1}$ 给出的收缩 $1-\frac1{\sqrt\kappa}$ 与重球在二次型上的最优 $\sqrt\beta\approx1-\frac2{\sqrt\kappa}$ 同量级; 区别在于 Nesterov 的论证对**所有** $L$-光滑 $\mu$-强凸函数成立, 重球的最优性只在二次型上可证.

**推论 (减半所需的步数).** GD 要 $k\approx\kappa\log2\approx0.69\kappa$ 步, Nesterov 要 $k\approx\sqrt\kappa\log4\approx1.39\sqrt\kappa$ 步: $O(\kappa)$ 对 $O(\sqrt\kappa)$.

**证明.** 解 $(1-1/\kappa)^k\le\frac12$ 得 $k\ge\frac{\log2}{-\log(1-1/\kappa)}\approx\kappa\log2$; 解 $2(1-1/\sqrt\kappa)^k\le\frac12$ 得 $k\ge\frac{\log4}{-\log(1-1/\sqrt\kappa)}\approx\sqrt\kappa\log4$.

**小例 ($\kappa=100$).** $\sqrt\kappa=10$, $\beta=9/11\approx0.818$.

| 方法 | 每步因子 | 减半所需步数 |
|---|---|---|
| GD ($\alpha=1/L$) | $0.99$ | $\log0.5/\log0.99\approx69$ |
| Nesterov ($\alpha=1/L$, $\beta=0.818$) | $2(0.9)^k$ | $\log0.25/\log0.9\approx14$ |
| 重球 (二次型, 最优 $\alpha,\beta$) | $0.818$ | $\approx4$ (仅此二次型) |

**注意三者的可比性.** Nesterov 的界是**函数值**且是**确定性**的 (全梯度), 不是平均迭代; 一旦换成 mini-batch 梯度, 4.4 的 EMA 形式里噪声按 $\beta$ 累积, 加速会被噪声吃掉一部分, 实践中的补救是「动量 + 步长衰减」或 warm restart.

### 4.4 mini-batch + 动量, 以及 EMA 形式 (p.11)

**算法 (带动量的 mini-batch SGD).** 输入 $x_{-1}=x_0\in\mathbb{R}^d$, $b\ge1$, 固定 $\alpha>0$, $0\le\beta<1$.

1. 对 $k=0,1,2,\ldots$:
2. 抽 batch $B_k$, 算 $g_k=\frac1b\sum_{i\in B_k}\nabla\ell_i(x_k)$
3. 更新 $x_{k+1}=x_k-\alpha g_k+\beta(x_k-x_{k-1})$

p.11 的两个问题: $x_{k+1}-x_k$ 与**之前各批**的梯度是什么关系? 答案是它在做指数移动平均 (exponential moving average, EMA).

**命题 (动量 = 梯度的 EMA).** 令

$$
m_k:=-\frac{1-\beta}{\alpha}\,(x_k-x_{k-1}),\qquad m_0=0 .
$$

则重球更新等价于

$$
m_{k+1}=\beta m_k+(1-\beta)g_k,\qquad x_{k+1}=x_k-\frac{\alpha}{1-\beta}m_{k+1}.
$$

且展开后

$$
m_{k+1}=(1-\beta)\sum_{j=0}^{k}\beta^{k-j}g_j+\beta^{k+1}m_0 .
$$

**证明.** 先验证 $m_0=0$: $x_{-1}=x_0$ 故 $x_0-x_{-1}=0$. 再算位移:

$$
x_{k+1}-x_k=-\alpha g_k+\beta(x_k-x_{k-1})
=-\alpha g_k+\beta\Bigl(-\frac{\alpha}{1-\beta}m_k\Bigr)
=-\frac{\alpha}{1-\beta}\bigl[(1-\beta)g_k+\beta m_k\bigr],
$$

方括号正是 $m_{k+1}$ 的定义, 所以 $x_{k+1}=x_k-\frac{\alpha}{1-\beta}m_{k+1}$. 展开式对 $k$ 归纳: $k=0$ 时 $m_1=(1-\beta)g_0$. 若 $m_k=(1-\beta)\sum_{j=0}^{k-1}\beta^{k-1-j}g_j+\beta^km_0$, 则

$$
m_{k+1}=\beta m_k+(1-\beta)g_k=(1-\beta)\sum_{j=0}^{k}\beta^{k-j}g_j+\beta^{k+1}m_0 .
$$

**三个推论.**

1. **权重和为 $1-\beta^{k+1}$**, 不是 $1$: $m_{k+1}$ 是梯度的**有偏**平均, 起步时被系统性低估. 这正是 p.15 Adam 要做偏差修正 (bias correction) 的同一个问题的连续版本 (Adam 的 $m_k$ 用同一递推, 修正因子 $1/(1-\beta_1^{k+1})$).
2. **等效步长是 $\frac{\alpha}{1-\beta}$**, 不是 $\alpha$. $\beta=0.9$ 时是 $10\alpha$: 两套写法里的 $\alpha$ 差 10 倍, 混用会直接发散. 反过来说, 梯度平滑了 $1/(1-\beta)$ 步.
3. **符号相反的梯度会相消** (p.11 原话): 若连续几步 $g_j\approx+\!c,-c,+c,\ldots$, 则 $m_{k+1}\approx0$, 更新的是一个**去噪后的共识方向**, 净位移接近零. 这是动量在噪声下稳的原因, 也是它在方向真变时滞后的原因. $\beta=0.9$ 意味着新 batch 只占权重 $0.1$ (withnotes 强调).

**噪声下的稳态误差 (自拟).** 若 $g_k=\nabla F(x)+e_k$, $\mathbb{E}e_k=0$, $\mathbb{E}\lVert e_k\rVert^2=\sigma^2/b$, 则 $\mathbb{E}m_{k+1}\to\nabla F(x)$ 但 $\mathrm{Var}(m)\to\frac{1-\beta}{1+\beta}\cdot\frac{\sigma^2}{b}$, 于是位移 $x_{k+1}-x_k$ 的噪声幅度是 $\frac{\alpha}{1-\beta}\sqrt{\frac{1-\beta}{1+\beta}}\frac{\sigma}{\sqrt b}=\frac{\alpha\sigma}{\sqrt{b(1-\beta^2)}}$, 比纯 SGD 的 $\alpha\sigma/\sqrt b$ 大 $1/\sqrt{1-\beta^2}$ 倍 ($\beta=0.9$ 时约 $2.3$ 倍). **证明思路**: $m$ 是独立零均值噪声的线性滤波, 方差按 $\sum_j(1-\beta)^2\beta^{2(k-j)}\to\frac{(1-\beta)^2}{1-\beta^2}=\frac{1-\beta}{1+\beta}$ 求和; 再乘 $(\alpha/(1-\beta))^2$. 所以动量**不是免费的**: 它压低了方向噪声的相关性, 但放大了幅度, 必须配合更小步长.

---

## 5. 预条件: 把各向异性的曲率除掉 (p.12)

### 5.1 预条件的一般形式 (p.12)

**定义 (预条件, preconditioning).** 用

$$
d_k=-H_k^{-1}\nabla F(x_k),\qquad H_k\in\mathbb{R}^{d\times d}
$$

当更新方向, 其中 $H_k$ 估计 $F$ 在 $x_k$ 的曲率; 更新 $x_{k+1}=x_k+\alpha d_k$. (定义, 无需证明.)

**命题 (正定即下降方向).** 若 $H_k\succ0$ 且 $\nabla F(x_k)\neq0$, 则 $d_k$ 是下降方向.

**证明.** $\langle\nabla F(x_k),d_k\rangle=-\nabla F(x_k)^TH_k^{-1}\nabla F(x_k)<0$, 因为 $H_k^{-1}\succ0$ 且 $\nabla F\neq0$. 由可微性, 沿 $d_k$ 走足够小的一步函数值严格下降.

**读法.** 预条件 = 在**换过坐标的度量**下做 GD: 令 $u=H^{1/2}x$, 则 $d=-H^{-1}\nabla F$ 就是 $u$ 坐标下的负梯度. 所以 $H_k$ 的作用是把「椭圆」拉成「圆」, 每个方向的有效步长变成 $\alpha/h_{k,j}$. Lec02 §6 的 $\kappa=L/\mu$ 正是「最圆」与「最扁」之比, 好的 $H_k$ 让 $\kappa(H^{-1/2}\nabla^2F H^{-1/2})\to1$.

### 5.2 为什么不能直接用 Newton (p.12)

$H_k=\nabla^2F(x_k)$ 就是 Newton 法 (Lec02 §7). 在 $d$ 很大时不可行:

- 存储: 稠密 $d\times d$ Hessian 要 $O(d^2)$ 内存. $d=10^9$ 时 $10^{18}$ 个元素, 完全不可能.
- 求解: 解 $H_kd_k=-\nabla F(x_k)$ 要 $O(d^3)$ 运算.
- 还有: $H_k$ 未必正定 (非凸), 且 Hessian 本身是随机的 (batch 上的 Hessian 方差更大).

### 5.3 对角预条件 (p.12)

只留对角: $H_k=\operatorname{diag}(h_k)$, $h_k\in\mathbb{R}^d$, 更新逐坐标 $x_{k+1,j}=x_{k,j}-\frac{\alpha}{h_{k,j}}g_{k,j}$, $j=1,\dots,d$. 第 $j$ 个坐标的有效步长是 $\alpha/h_{k,j}$; 存储与每步运算都是 $O(d)$. 剩下唯一的问题是: **$h_{k,j}$ 取什么?** p.13--15 给两个答案: AdaGrad 用累积平方的平方根, Adam 用平方的 EMA. 经验法则 (自拟): $h_{k,j}$ 应正比于「第 $j$ 个坐标的梯度典型幅度」, 这样 $\alpha g_{k,j}/h_{k,j}$ 与梯度的绝对尺度无关, 各坐标位移被拉到同一量级 -- 这也是自适应方法对学习率不敏感、且对**尺度差异大**的问题 (稀疏特征、embedding) 特别有效的原因.

---

## 6. AdaGrad (p.13–14)

### 6.1 算法 (p.13)

先记 Hadamard 积 (Hadamard product): 对 $u,v\in\mathbb{R}^d$, $(u\odot v)_j=u_jv_j$.

**算法 (AdaGrad).** 输入 $x_0$, 累加器 $v_0=0$, 基础步长 $\alpha>0$, $\varepsilon>0$.

1. 对 $k=0,1,2,\ldots$:
2. 算 $x_k$ 处的 $g_k$
3. 累积坐标平方: $v_{k+1}=v_k+g_k\odot g_k$, 即 $v_{k+1,j}=\sum_{t\le k}g_{t,j}^2$
4. 逐坐标 $x_{k+1,j}=x_{k,j}-\dfrac{\alpha}{\sqrt{v_{k+1,j}}+\varepsilon}g_{k,j}$

对角预条件就是 $h_{k,j}=\sqrt{v_{k+1,j}}+\varepsilon$.

**三句话读懂.** (i) $v_{k,j}$ 是**累积**平方 (单调增), 所以每个坐标的步长**单调减**: 梯度一直大的坐标步长迅速变小, 梯度一直小的坐标保留较大步长. (ii) $\varepsilon$ 保证分母非零, 并给步长一个上界 $\alpha/\varepsilon$. (iii) 有效步长 $\alpha/\sqrt{\text{累积平方}}$ 使 $\alpha$ 近似**无量纲**: 这是 AdaGrad 不必按问题尺度调 $\alpha$ 的原因.

**小例 (可手算).** 一维, $\alpha=0.1$, $\varepsilon=0$, $x_0=1$, 梯度恒为 $g=2$: $v_1=4$, $h_0=2$, $x_1=1-0.1=0.9$; 再 $v_2=8$, $h_1=2\sqrt2\approx2.83$, $x_2=0.9-0.2/2.83=0.8293$; 再 $v_3=12$, $h_2=2\sqrt3\approx3.46$, $x_3=0.8293-0.0577=0.7716$.

位移按 $1/\sqrt{k+1}$ 衰减, 累加的位移 $\propto\sum_k1/\sqrt k\approx2\sqrt K$: **即使梯度恒定, 总位移也只以 $\sqrt K$ 增长**. 这与 3.4 的 $1/\sqrt K$ 是同一件事的两面.

### 6.2 收敛 (p.14)

**定理 (AdaGrad 的收敛).** 设 $F$ 凸, 有极小点 $x^\star$. 固定 $\alpha,\varepsilon>0$ 跑 AdaGrad, 每步抽新 batch 且 $\mathbb{E}[g_k\mid x_k]=\nabla F(x_k)$. 假设对每个 $k$: $\mathbb{E}\lVert g_k\rVert^2\le G^2$ 且 $\lVert x_k-x^\star\rVert\le R$ (几乎必然). 则对 $\bar x_K=\frac1K\sum_{k=0}^{K-1}x_k$ 与每个 $K\ge1$,

$$
\mathbb{E}[F(\bar x_K)]-F(x^\star)\le\frac{C}{\sqrt K},
$$

其中 $C>0$ 与 $K$ 无关 (可依赖 $\alpha,\varepsilon,d,R,G$). p.14 强调: 与凸 SGD 一样, 保证在**平均迭代**上; 但这里的**基础步长 $\alpha$ 可以固定**, 不随 $K$ 变.

**证明思路.** 核心是把「步长自适应」翻译成两件可算的事: 累积平方是 $O(\sqrt K)$ 级的, 而距离项被 $R$ 与 $h$ 的增长控制住.

**第一步 (一步距离恒等式).** 记 $H_k=\operatorname{diag}(h_k)$, $h_{k,j}=\sqrt{v_{k+1,j}}+\varepsilon$, 则 $x_{k+1}=x_k-\alpha H_k^{-1}g_k$, 展开

$$
\lVert x_{k+1}-x^\star\rVert_{H_k}^2
=\lVert x_k-x^\star\rVert_{H_k}^2-2\alpha\langle g_k,x_k-x^\star\rangle+\alpha^2\lVert g_k\rVert_{H_k^{-1}}^2 .
$$

**第二步 (凸性).** 条件期望下 $\mathbb{E}\langle g_k,x_k-x^\star\rangle\ge\mathbb{E}[F(x_k)-F(x^\star)]$. 取期望并对 $k$ 求和:

$$
2\alpha\sum_{k=0}^{K-1}\bigl(\mathbb{E}F(x_k)-F(x^\star)\bigr)
\le\underbrace{\sum_{k=0}^{K-1}\bigl(\lVert x_k-x^\star\rVert_{H_k}^2-\lVert x_{k+1}-x^\star\rVert_{H_k}^2\bigr)}_{(\text{i})}
+\alpha^2\underbrace{\sum_{k=0}^{K-1}\mathbb{E}\lVert g_k\rVert_{H_k^{-1}}^2}_{(\text{ii})}.
$$

**第三步 (逐坐标望远镜引理).** 设 $a_k\ge0$, $h_k\ge0$ 且 $h_k$ 单调不减, 则

$$
\sum_{k=0}^{K-1}h_k(a_k-a_{k+1})\le h_{K-1}\max_{0\le k\le K}a_k .
$$

**证明 (分部求和, Abel).**

$$
\sum_{k=0}^{K-1}h_k(a_k-a_{k+1})
=h_0a_0+\sum_{k=1}^{K-1}(h_k-h_{k-1})a_k-h_{K-1}a_K
\le h_{K-1}\max_ka_k,
$$

最后一步用了 $a_K\ge0$ 与 $h_0+\sum_{k\ge1}(h_k-h_{k-1})=h_{K-1}$.

**第四步 (估 (i)).** 逐坐标用第三步, $a_{k,j}=(x_{k,j}-x^\star_j)^2\le R^2$:

$$
(\text{i})\le R^2\sum_{j=1}^d h_{K-1,j}\le R^2\sqrt d\,\sqrt{\sum_j h_{K-1,j}^2}\le R^2\sqrt d\,\sqrt{KG^2+d\varepsilon^2}=O\bigl(R^2G\sqrt{dK}\bigr),
$$

两个不等号分别是 Cauchy--Schwarz 与 $\sum_j v_{K,j}=\sum_{k<K}\lVert g_k\rVert^2\le KG^2$ (把 $\varepsilon$ 并进常数).

**第五步 (估 (ii), 关键的 $1/\sqrt v$ 求和引理).** 记 $a_k=g_{k,j}^2\ge0$, $S_k=\sum_{t\le k}a_t$. 则 $\sum_{k<K}a_k/\sqrt{S_k}\le2\sqrt{S_{K-1}}$.

**证明.** 由 $\sqrt{S_k}+\sqrt{S_{k-1}}\le2\sqrt{S_k}$, $2(\sqrt{S_k}-\sqrt{S_{k-1}})=\frac{2a_k}{\sqrt{S_k}+\sqrt{S_{k-1}}}\ge\frac{a_k}{\sqrt{S_k}}$; 对 $k$ 求和, 左边望远镜成 $2\sqrt{S_{K-1}}$. 于是

$$
(\text{ii})=\sum_{k,j}\frac{g_{k,j}^2}{h_{k,j}}\le\sum_j2\sqrt{v_{K,j}}\le2\sqrt{d\sum_jv_{K,j}}\le2G\sqrt{dK}.
$$

**第六步 (合并).** 把第四、五步代回第二步并用 Jensen $F(\bar x_K)\le\frac1K\sum_kF(x_k)$:

$$
\mathbb{E}[F(\bar x_K)]-F(x^\star)\le\frac{R^2G\sqrt d\,\sqrt K+2\alpha^2G\sqrt{dK}}{2\alpha K}
=\frac{G\sqrt d}{2\alpha\sqrt K}\bigl(R^2+2\alpha^2\bigr)\le\frac{C}{\sqrt K},
$$

$C=\frac{G\sqrt d}{2\alpha}(R^2+2\alpha^2)$ 与 $K$ 无关.

**读法 (为什么 $\alpha$ 能固定).** 第三步的 $h_{K-1}$ 出现在分子, 但它只 $\propto\sqrt K$, 与 $K$ 相除后正好给出 $1/\sqrt K$; 也就是说「累积」这一步**自动**承担了 SGD 里「把 $\alpha$ 压到 $1/\sqrt K$」的角色. 这是 AdaGrad 的卖点: 不需要预知 $K$, 也不需要调衰减日程. 代价是 $C$ 里有 $\sqrt d$, 且 $v$ 单调增会让后期的步长过小 (Adam 用 EMA 修这一点).

---

## 7. Adam (p.15–16)

### 7.1 算法: 两个 EMA + 偏差修正 (p.15)

p.15 的问题: 能不能用两个 EMA 同时估梯度 (一阶矩) 和它的预条件 (二阶矩)?

**算法 (Adam).** 输入 $x_0$, $m_0=v_0=0$, 步长 $\alpha_k>0$, 衰减 $\beta_1,\beta_2\in[0,1)$, $\varepsilon>0$.

1. 对 $k=0,1,2,\ldots$:
2. 算 $g_k$; 一阶矩 $m_{k+1}=\beta_1m_k+(1-\beta_1)g_k$; 二阶矩 $v_{k+1}=\beta_2v_k+(1-\beta_2)(g_k\odot g_k)$
3. 偏差修正 $\hat m_{k+1}=\dfrac{m_{k+1}}{1-\beta_1^{k+1}}$, $\hat v_{k+1}=\dfrac{v_{k+1}}{1-\beta_2^{k+1}}$
4. $x_{k+1}=x_k-\alpha_k\dfrac{\hat m_{k+1}}{\sqrt{\hat v_{k+1}}+\varepsilon}$

与 AdaGrad 的关键差别: $v_k$ 是**指数移动平均**, 不再单调增 (withnotes 强调); 所以步长不会单调衰减到零. 常用起点 $\beta_1=0.9$, $\beta_2=0.999$; 后者对应约 $1000$ 步的窗口, 是「二阶矩要平均更久」的经验.

**命题 (偏差修正 = 除以权重的和).** 若 $g_k$ 的条件均值为 $\nabla F(x_k)$ 且各步噪声零均值, 则递推 $m_{k+1}=\beta_1m_k+(1-\beta_1)g_k$, $m_0=0$ 给出

$$
\mathbb{E}[m_{k+1}]=\bigl(1-\beta_1^{k+1}\bigr)\nabla F(x_{k+1})
$$

(把 $\nabla F$ 在附近视为不变), 因此 $\mathbb{E}[\hat m_{k+1}]=\nabla F(x_{k+1})$: 修正后是**无偏**的; 同理 $\mathbb{E}[\hat v_{k+1}]$ 是二阶矩的无偏估计.

**证明.** 展开递推 (与 4.4 的引理同构):

$$
m_{k+1}=(1-\beta_1)\sum_{j=0}^{k}\beta_1^{k-j}g_j+\beta_1^{k+1}m_0,\qquad
(1-\beta_1)\sum_{j=0}^{k}\beta_1^{k-j}=1-\beta_1^{k+1}.
$$

取期望并把 $\mathbb{E}g_j\approx\nabla F$ 提出: $\mathbb{E}m_{k+1}=(1-\beta_1^{k+1})\nabla F$. 除以 $1-\beta_1^{k+1}$ 即得. $v$ 的递推对 $g\odot g$ 逐坐标做同一个计算.

**为什么非修不可 (可手算).** $\beta_1=0.9$: $k=0$ 时 $m_1=0.1g_0$, $\hat m_1=g_0$: 不修正的话第一步只有应有大小的 $1/10$. $\beta_2=0.999$: $v_1=0.001g_0^2$, $\sqrt{v_1}=0.0316\lvert g_0\rvert$, 不修正的话第一步是 $\alpha\frac{0.1g_0}{0.0316\lvert g_0\rvert}=3.16\alpha\,\mathrm{sign}(g_0)$, 比正确的 $\alpha\,\mathrm{sign}(g_0)$ **大 3.16 倍**; $k=0$ 处修正最要紧, 之后 $\beta^{k+1}$ 衰减, 修正自动趋近于 $1$. 这就是「修正项在起步时是 $O(1)$、后期可忽略」的含义.

**$\varepsilon$ 的位置.** 它加在**分母**里且在外面 ($\sqrt{\hat v}+\varepsilon$, 不是 $\sqrt{\hat v+\varepsilon}$): 所以 $\hat v$ 很小时步长被 $\varepsilon$ 限制在 $\alpha/\varepsilon$ 以内, 相当于给了一个最大步长. 两种写法在文献里都出现, 数值上不同, 读代码时要看清.

### 7.2 收敛 (p.16)

**命题 (Adam 的收敛, 有界梯度).** 设 $F$ 为 $L$-光滑, 有下界, $L>0$. 每步抽新 batch; 给定之前所有 batch, $g_k$ 的均值为 $\nabla F(x_k)$ 且 $\lVert g_k\rVert\le G$ 几乎必然. 固定 $\varepsilon>0$, $\beta_2\in[0,1)$, 在 $K\ge1$ 步的运行中取

$$
\beta_1=1-\frac1{\sqrt K},\qquad\alpha=\frac{\varepsilon}{2L\sqrt K},
$$

则

$$
\frac1K\sum_{k=0}^{K-1}\mathbb{E}\lVert\nabla F(x_k)\rVert^2\le\frac{C}{\sqrt K},
$$

$C$ 与 $K$ 无关. p.16 补充: 跑完后在 $x_0,\dots,x_{K-1}$ 里**均匀随机取一个**, 它的期望平方梯度范数不超过 $C/\sqrt K$ (与 SGD 同样的读法).

**证明思路.** 三个观察, 每个都可单独验.

**第一步 (更新方向被「归一化」了).** 逐坐标, $\hat m_j$ 与 $\hat v_j^{1/2}$ 都是各自权重 $\{(1-\beta_1)\beta_1^{k-j}\}$、$\{(1-\beta_2)\beta_2^{k-j}\}$ 下的加权平均; 由 Cauchy--Schwarz ($w_j\ge0$, $\sum w_j=1$ 时 $(\sum w_jg_j)^2\le\sum w_jg_j^2$):

$$
\lvert\hat m_j\rvert\le\Bigl(\sum_jw_jg_j^2\Bigr)^{1/2}
\ \Longrightarrow\
\frac{\lvert\hat m_j\rvert}{\sqrt{\hat v_j}+\varepsilon}\le1 .
$$

于是 $\lVert x_{k+1}-x_k\rVert\le\alpha\sqrt d$: **有效步长有上界**, Adam 像一个「逐坐标限幅的 SGD」.

**第二步 (下降引理 + 交叉项).** 由 $L$-光滑, $\mathbb{E}F(x_{k+1})\le F(x_k)-\alpha\,\mathbb{E}\langle\nabla F(x_k),\hat m_{k+1}/(\sqrt{\hat v_{k+1}}+\varepsilon)\rangle+\frac{L\alpha^2d}{2}$. 分母把方向按坐标缩放, 使该内积的期望可下界为 $\Theta(\lVert\nabla F\rVert^2)$ 量级: 无偏性给 $\mathbb{E}\hat m=\nabla F$, 但分母由**同一批**梯度决定, 两者相关 -- 这是 Adam 分析比 SGD 麻烦的唯一地方.

**第三步 (定 $\beta_1,\alpha$).** 取 $\beta_1=1-1/\sqrt K$ 让一阶 EMA 的窗口正好是 $\sqrt K$ 步 (窗口太长会在非凸情形累积偏差, 太短则噪声压不住); 取 $\alpha=\varepsilon/(2L\sqrt K)$ 让 $\alpha\sqrt d$ 的位移与 $1/\sqrt K$ 匹配. 合并得每步 $\mathbb{E}\lVert\nabla F(x_k)\rVert^2$ 的界, 求和除以 $K$ 即 $C/\sqrt K$.

**为什么「与 SGD 同阶」(p.16 原话, withnotes 强调).** Adam 的 $1/\sqrt K$ 与 3.1 的 SGD 完全同阶, 常数还多依赖 $d$ 与 $\varepsilon$. 也就是说**理论上** Adam 不比 SGD 快, 它的优势是**常数与鲁棒性**: 对步长不敏感、对坐标尺度不敏感、调参便宜. 这个「理论与实践的落差」是本讲最值得记住的一条: 收敛**阶**由噪声结构决定, 预条件只改常数; 而实践中常数差几个量级就够了.

---

## 8. Weight decay 与 AdamW (p.17)

### 8.1 weight decay 是什么 (p.17)

**定义 (weight decay, 权重衰减).** 每步把参数按比例缩小: $x_{k+1}\leftarrow x_k-\lambda_kx_k=(1-\lambda_k)x_k$, $\lambda_k\ge0$. 它是**正则化** (regularization): 惩罚大的参数, 把模型往原点拉. (定义, 无需证明.)

**命题 (weight decay = $\ell_2$ 惩罚的梯度步).** 若在损失梯度步上叠加 weight decay, 即 $x_{k+1}=x_k-\alpha\nabla F(x_k)-\lambda x_k$ ($\lambda_k\equiv\lambda$), 则它恰是 $\min_xF(x)+\frac{\lambda}{2\alpha}\lVert x\rVert^2$ 的步长为 $\alpha$ 的梯度下降.

**证明.** 目标 $G(x)=F(x)+\frac{\lambda}{2\alpha}\lVert x\rVert^2$ 的梯度是 $\nabla F(x)+\frac\lambda\alpha x$, 于是 $G$ 的 GD 步是 $x-\alpha\nabla F(x)-\lambda x$, 与上式相同.

**注意 (不是 prox).** weight decay 的位移是 $-\lambda x$, 而 $\operatorname{prox}_{\alpha\cdot\frac{\lambda}{2}\lVert\cdot\rVert^2}(z)=z/(1+\alpha\lambda)$ 的**收缩因子**是 $1/(1+\alpha\lambda)$ (解 $u+\alpha\lambda u=z$). 两者一阶相同 ($1-\alpha\lambda$ 对 $1/(1+\alpha\lambda)$), 但不等: weight decay 是**显式**梯度步, prox 是**隐式**步. 别把 Lec04 的邻近算子语言套到这里.

### 8.2 AdamW: 把衰减解耦 (p.17)

**算法 (AdamW).** 与 Adam 相同, 但最后一步换成 $x_{k+1}=x_k-\alpha_k\dfrac{\hat m_{k+1}}{\sqrt{\hat v_{k+1}}+\varepsilon}-\lambda_kx_k$. 即 AdamW 把 weight decay **直接作用在权重上**, 不经过 $m,v$ 的预条件. p.17: AdamW 是训练大语言模型的默认优化器.

**命题 ($\ell_2$ 版 Adam 与 AdamW 不同, 自拟).** 把 $\ell_2$ 惩罚写进梯度 (即用 $g_k+\lambda x_k$ 代替 $g_k$) 与 AdamW 的逐步更新**一般不同**, 差别在衰减项是否被 $1/\sqrt{\hat v}$ 缩放.

**证明 (单坐标可算例).** 取 $d=1$, $\varepsilon\to0$, 稳态 ($m,v$ 已收敛), 单个坐标 $x=1$, $\lambda=0.1$, $\alpha=0.1$; 记该坐标的损失梯度为 $g$.

- **Adam + $\ell_2$** (惩罚进梯度): 更新量 $=-\alpha\dfrac{g+\lambda x}{\lvert g+\lambda x\rvert}$, 其中**属于衰减的部分**是 $\alpha\dfrac{\lambda x}{\lvert g+\lambda x\rvert}$.
- **AdamW**: 更新量 $=-\alpha\dfrac{g}{\lvert g\rvert}-\lambda x$, 衰减部分恒为 $\lambda x=0.1$.

| $\lvert g\rvert$ | Adam + $\ell_2$ 的衰减量 $\alpha\frac{\lambda x}{\lvert g\rvert+\lambda x}$ | AdamW 的衰减量 $\lambda x$ |
|---|---|---|
| $0.001$ (梯度极小) | $0.1\cdot\frac{0.1}{0.101}\approx0.099$ | $0.1$ |
| $100$ (梯度很大) | $0.1\cdot\frac{0.1}{100.1}\approx0.0001$ | $0.1$ |

差 $1000$ 倍. 结论: $\ell_2$ 版的衰减强度 $\propto1/\lvert g\rvert$, **梯度越大的坐标被衰减得越少**, 且衰减率随 $\alpha$ 变; AdamW 的衰减率只由 $\lambda$ 定, 与梯度、与 $\alpha$ 都解耦. 这就是「decoupled weight decay」中 decoupled 的确切含义. 一句话总结: 对**普通 SGD**, weight decay 与 $\ell_2$ 正则等价 (相差系数 $\lambda/\alpha$, 见 8.1); 对**自适应方法**, 二者不等价, 且 $\ell_2$ 版的强度被预条件扭曲, 所以要用 AdamW.

---

## 9. Muon: 矩阵参数的谱归一化 (p.18)

### 9.1 问题与算法 (p.18)

神经网络里很多参数是**矩阵** (权重 $W\in\mathbb{R}^{p\times q}$). 有限和问题变成

$$
\min_{W\in\mathbb{R}^{p\times q}}F(W),\qquad F(W)=\frac1n\sum_{i=1}^n\ell_i(W).
$$

**算法 (Muon).** 输入 $W_0$, $M_{-1}=0$, batch 大小 $b$, 步长 $\alpha_k>0$, 动量 $\beta\in[0,1)$.

1. 对 $k=0,1,2,\ldots$:
2. 抽 batch $B_k$, 算 $G_k=\frac1b\sum_{i\in B_k}\nabla\ell_i(W_k)$
3. 动量 $M_k\leftarrow\beta M_{k-1}+(1-\beta)G_k$
4. $W_{k+1}=W_k-\alpha_k\operatorname{msign}(M_k)$

其中 $\operatorname{msign}$ (**矩阵符号函数, matrix sign**) 由紧奇异值分解 (compact SVD) $M_k=U_r\Sigma_rV_r^T$ (秩 $r$) 定义:

$$
\operatorname{msign}(M_k)=U_rV_r^T .
$$

实践用 Newton--Schulz 迭代近似 $\operatorname{msign}$ (9.3). Muon 用在网络里**矩阵形状**的权重上 (向量/标量参数通常仍用 Adam).

### 9.2 msign 的三个刻画 (p.18)

**命题 (msign 是谱范数单位球上的线性泛函极大点).** 设 $M=U_r\Sigma_rV_r^T$ 为紧 SVD, $\sigma_1\ge\cdots\ge\sigma_r>0$. 则

$$
\operatorname{msign}(M)=\arg\max_{\lVert X\rVert_{\mathrm{op}}\le1}\langle M,X\rangle,
$$

极大值 $=\sum_{i=1}^r\sigma_i=\lVert M\rVert_*$ (核范数, nuclear norm).

**证明.** 记 $M=\sum_{i=1}^r\sigma_iu_iv_i^T$. 对任意 $\lVert X\rVert_{\mathrm{op}}\le1$,

$$
\langle M,X\rangle=\operatorname{tr}(M^TX)=\sum_{i=1}^r\sigma_i\,u_i^TXv_i\le\sum_{i=1}^r\sigma_i\lVert X\rVert_{\mathrm{op}}\le\sum_{i=1}^r\sigma_i,
$$

第一个不等号用了 $u_i,v_i$ 是单位向量: $u_i^TXv_i\le\lVert X\rVert_{\mathrm{op}}$. 取 $X=U_rV_r^T$: 此时 $u_i^TXv_i=1$ 对每个 $i\le r$, 上界被取到, 且 $\lVert U_rV_r^T\rVert_{\mathrm{op}}=1$ (它的非零奇异值全是 $1$). 故极大点就是 $U_rV_r^T$.

**推论 (三条等价读法).**

1. **谱范数下的最速下降.** $\operatorname{msign}(M)$ 是 $\langle M,\Delta\rangle$ 在「谱范数信赖域」$\lVert\Delta\rVert_{\mathrm{op}}\le1$ 上的极小方向取反: Muon 的一步是
   $$W_{k+1}=W_k+\alpha_k\arg\min_{\lVert\Delta\rVert_{\mathrm{op}}\le1}\langle M_k,\Delta\rangle .$$
   所以 Muon = 在**谱范数**几何下对动量做最速下降 (与 Lec03 的投影梯度同源: 都是「先取方向再投影/限幅」).
2. **矩阵版的 sign.** $\operatorname{msign}$ 把所有非零奇异值压成 $1$: $\operatorname{msign}(M)$ 的非零奇异值全是 $1$, 所以 $\lVert W_{k+1}-W_k\rVert_{\mathrm{op}}=\alpha_k$ 恒定. 对 $1\times1$ 矩阵就是 $\operatorname{sign}$; 对 $q=1$ 的列向量, $M=w$ 的紧 SVD 给 $U=w/\lVert w\rVert$, $V=\pm1$, 于是 $\operatorname{msign}(w)=w/\lVert w\rVert$ (**归一化梯度下降**, normalized GD). 所以 Muon 是 sign-SGD 在矩阵上的推广.
3. **核范数的梯度.** $M$ 满秩时核范数在 $M$ 可微, $\nabla\lVert M\rVert_*=U V^T$; 一般地 $\operatorname{msign}(M)\in\partial\lVert M\rVert_*$ (即 $\partial\lVert\cdot\rVert_*$ 在 $M$ 的一个次梯度). Muon 的更新方向就是**动量矩阵的核范数次梯度**, 与 Lec04 §2.2 的 $\partial\lvert t\rvert=\operatorname{sign}$ 完全平行.

**证明思路.** (1) 就是命题的 argmax 刻画取负 (信赖域半径 $\alpha_k$ 时极小点唯一为 $-\alpha_k\operatorname{msign}(M_k)$); (2) 由定义 $U_rV_r^T$ 的奇异值全为 $1$; (3) 对满秩 $M$ 写 $M=\sum_i\sigma_iu_iv_i^T$, 核范数在奇异值非零处可微, 逐项求导得 $\nabla\lVert M\rVert_*=\sum_iu_iv_i^T=UV^T$.

**为什么要这样做 (自拟).** Adam 逐坐标把梯度归一化 (每坐标位移 $\le\alpha$), 相当于在 $\ell_\infty$ 型几何下走; 矩阵参数的自然几何是谱几何 (奇异值是「尺度」), 所以把**所有奇异值拉平**比逐元素拉平更合适: 大奇异值方向 (主导学习的方向) 与小的方向得到同样的步长, 避免少数方向垄断更新. 代价是丢掉了奇异值大小携带的「置信度」信息, 这也是 Muon 常与「谱范数约束 / 权重归一化」一起用的原因.

### 9.3 Newton--Schulz 迭代 (p.18)

SVD 太贵 ($O(\min(p,q)pq)$), 实践中用迭代逼近 $\operatorname{msign}$:

$$
X_{t+1}=\frac12X_t\bigl(3I-X_t^TX_t\bigr).
$$

**命题 (标量情形: 二次收敛到 $\operatorname{sign}$).** 取 $p=q=1$, 上式即 $x_{t+1}=\frac12x_t(3-x_t^2)$. 若 $0<\lvert x_0\rvert<\sqrt3$, 则 $x_t\to\operatorname{sign}(x_0)$, 且误差按平方收敛.

**证明.** 不动点满足 $x(3-x^2)=2x$, 即 $x(x^2-1)=0$, 故只有 $0,\pm1$. 令 $x_t=1-e_t$ (取正号情形), 展开 $x_{t+1}=\frac12(1-e_t)(3-(1-e_t)^2)=\frac12(1-e_t)(2+2e_t-e_t^2)=1-e_t^2+\frac12e_t^3$, 所以 $e_{t+1}=e_t^2-\frac12e_t^3\approx e_t^2$: 误差平方级下降. $\lvert x_0\rvert<\sqrt3$ 保证 $x_1$ 与 $x_0$ 同号且 $\lvert x_1\rvert$ 更接近 $1$ (否则映射把 $x$ 送过 $-\sqrt3$, 符号翻转: $x_0=2$ 给 $x_1=-1$).

**小例 (可手算).** $x_0=0.5$: $0.5\to0.6875\to0.8690\to0.9753\to0.99970$, 错了两位后一步到位, 可见平方收敛.

**推论 (矩阵情形要怎么用).** 对 $M$ 先缩放 $X_0=M/\lVert M\rVert_F$ (使所有奇异值落在 $(0,1]\subset(0,\sqrt3)$), 再迭代 $t$ 次; 因所有奇异值同时按 $e\mapsto e^2$ 收敛, $t=O(\log\log(1/\text{精度}))$ 步就够. **证明思路**: $X_t$ 与 $M$ 有相同的左右奇异向量 (迭代是矩阵多项式), 所以 $X_t=U\Sigma_tV^T$, 逐奇异值就是标量迭代 $\sigma\mapsto\frac12\sigma(3-\sigma^2)$; 对上式逐 $\sigma_i$ 用标量结论即得. 这个「逐奇异值解耦」正是 Newton--Schulz 便宜的原因: 不需要 SVD, 只需几次矩阵乘法.

---

## 10. 全讲对照

### 10.1 六个方法一览

| 方法 | 每步更新 | 假设 | 保证 | 每步代价 |
|---|---|---|---|---|
| GD (Lec02) | $x-\alpha\nabla F$ | $L$-光滑 | 凸 $O(1/k)$; 强凸 $(1-1/\kappa)^k$ | $\Theta(nd)$ |
| mini-batch SGD (p.4) | $x-\alpha g_k$ | $L$-光滑, 条件无偏, 方差 $\le\sigma^2/b$ | 非凸 $O(1/\sqrt K)$; 凸平均迭代 $O(1/\sqrt K)$ | $\Theta(bd)$ |
| 重球 (p.8) | $x-\alpha\nabla F+\beta\Delta x$ | 二次型最优 | 二次型 $\sqrt\beta$; 一般情形无证明, 噪声放大 | $\Theta(nd)$ |
| Nesterov (p.10) | 前瞻点 + $\alpha=1/L$, $\beta=\frac{\sqrt\kappa-1}{\sqrt\kappa+1}$ | $L$-光滑 $\mu$-强凸 | $2(1-1/\sqrt\kappa)^k$ (确定性) | $\Theta(nd)$ |
| AdaGrad (p.13) | $\alpha g_k/(\sqrt{v_{k+1}}+\varepsilon)$ | 凸, $\mathbb{E}\lVert g\rVert^2\le G^2$, $\lVert x-x^\star\rVert\le R$ | $C/\sqrt K$, $\alpha$ 可固定 | $O(d)$ |
| Adam / AdamW (p.15–17) | 两个 EMA + 偏差修正 (+ 解耦衰减) | $L$-光滑, 有界梯度 | $C/\sqrt K$ (与 SGD 同阶) | $O(d)$ |
| Muon (p.18) | $W-\alpha\operatorname{msign}(M)$ | 矩阵变量, 有界梯度 | 无印出速率; 谱范数信赖域步 | SVD 或 Newton--Schulz |

### 10.2 手算小例汇总

1. p.3 三个换算: $74$ TB 输入 / $3.2$ TB 权重 / $265$ PB 残差流.
2. p.6 方差: $n=4$, 梯度 $1,1,-1,-1$, $b=2$ $\Rightarrow$ 有放回 MSE $=1/2$, 无放回 $=2/3$ (2.3).
3. p.8--10 二维二次型 $\kappa=100$: GD 减半 $69$ 步, 重球 $4$ 步, Nesterov 保证 $14$ 步 (4.1, 4.3).
4. p.11 EMA: $\beta=0.9$ $\Rightarrow$ 等效步长 $\alpha/(1-\beta)=10\alpha$, 新 batch 权重 $0.1$; 初始权重和 $1-\beta^{k+1}$ (4.4).
5. p.13 AdaGrad 一维 $g\equiv2$, $\alpha=0.1$: $1\to0.9\to0.8293\to0.7716$ (6.1).
6. p.15 偏差修正: $\beta_1=0.9$ 时 $m_1=0.1g_0$; $\beta_2=0.999$ 时不修正的第一步比正确值大 $3.16$ 倍 (7.1).
7. p.17 单坐标 $\lambda=0.1$, $\alpha=0.1$: $\ell_2$ 版衰减量随 $\lvert g\rvert$ 从 $0.099$ 掉到 $0.0001$, AdamW 恒为 $0.1$ (8.2).
8. p.18 Newton--Schulz: $0.5\to0.6875\to0.869\to0.975\to0.9997$; $x_0=2$ 翻号 (9.3).

---

## 方法总结

1. **一条主线: 把确定量换成估计量, 代价写成「速率 + 残余方差」.** 所有结果都是「$O(1/\sqrt K)$ 的速率项 $+$ 不随 $K$ 消失的 $\sigma^2/b$ 项」. 见到任何 SGD 类保证, 先问这两个位置各自是什么.
2. **两个必须分开的性质: 无偏 与 小方差.** 无偏保证 $\mathbb{E}[g_k\mid x_k]=\nabla F(x_k)$ (定理的假设), 方差决定 $b$ 的收益 ($\propto1/b$, 开根号后是 $1/\sqrt b$). 随机重排只有边际无偏, 不满足条件无偏.
3. **步长是速率与噪声的交换率.** $\alpha\propto1/\sqrt K$ 换来抗噪, 代价是把 $1/K$ 降成 $1/\sqrt K$; 固定 $\alpha$ 只能收敛到一个平台: 由同一推导得 $\frac1K\sum\mathbb{E}\lVert\nabla F(x_k)\rVert^2=O(\alpha\sigma^2/b)$, 压平台只能减小 $\alpha$ 或增大 $b$.
4. **加速改的是 $\kappa$ 的指数.** GD $(1-1/\kappa)^k$ vs Nesterov $(1-1/\sqrt\kappa)^k$: 减半所需从 $O(\kappa)$ 降到 $O(\sqrt\kappa)$. 这是「改条件数」而不是「改噪声」, 所以对 mini-batch 噪声无能为力.
5. **预条件只改常数.** AdaGrad / Adam 的阶与 SGD 相同 (p.16 自己承认), 好处是**不敏感**: 对坐标尺度、对步长、对稀疏性. 别把「实践中快很多」误读成「阶更好」.
6. **三种「归一化」是同一件事的三个几何.** sign (标量/坐标, $\ell_\infty$), Adam (逐坐标 $1/\sqrt{\hat v}$), Muon (矩阵奇异值, 谱范数). 都在把「幅度信息」丢掉、只留「方向信息」, 也都在丢掉幅度携带的置信度.
7. **正则要看清作用在哪个变量上.** weight decay = $\ell_2$ 的梯度步 (对 SGD 等价); 但对自适应方法, 把惩罚放进梯度会被 $1/\sqrt{\hat v}$ 扭曲, 所以要 AdamW 的**解耦**.

---

## 常见误区

1. **「$g_k$ 无偏, 所以每步都下降」.** 错. 无偏只说明平均方向对; 单步可能上升, 3.1 的界也是「平均」的. 这与 Lec04 次梯度法「负次梯度不是下降方向」是同一类现象.
2. **「batch 加倍, 方差减半, 所以快一倍」.** 方差 $\propto1/b$ 没错, 但每步代价 $\propto b$, 且界的噪声项是 $\sigma/\sqrt b$: 同样样本预算下收益是 $\sqrt b$ 级, 3.4 还给出最优 $b^\star$.
3. **「随机重排也满足定理假设」.** 只在边际意义无偏; epoch 内部的条件期望 $\neq\nabla F$. 定理的条件无偏要按「给定历史」读.
4. **「$\alpha=1/(L\sqrt K)$ 就是 Lec02 的 $1/L$」.** 差 $\sqrt K$ 倍. 把 $1/L$ 直接搬到 SGD 上, 噪声项会被放大 $\sqrt K$ 倍.
5. **「收敛保证是最后一个迭代的」.** 不是. 非凸界是 $\frac1K\sum_k$, 凸界是 $\bar x_K$; 要取单点必须**均匀随机**从轨迹里抽 (p.16).
6. **「动量写法里的 $\alpha$ 与无动量时一样」.** 差 $1/(1-\beta)$ 倍; $\beta=0.9$ 时是 $10$ 倍. 两套超参不能混用, 混用直接发散.
7. **「Nesterov 的 $2(1-1/\sqrt\kappa)^k$ 对 SGD 也成立」.** 定理是确定性全梯度的; 加噪声后动量把噪声按 $\beta$ 累积, 稳态误差 $\propto\sigma/\sqrt{b(1-\beta^2)}$ (4.4), 加速会被吃掉一部分.
8. **「AdaGrad 与 Adam 只差一个 EMA」.** 差别在单调性: AdaGrad 的 $v$ 单调增, 步长必然趋于 $0$; Adam 的 $v$ 非单调, 步长不会衰减到零. p.15 特意强调这一点 (withnotes 也强调).
9. **「偏差修正就是除以 $1-\beta$」.** 要除以 $1-\beta^{k+1}$ (逐 $k$ 变), 且 $\beta_1,\beta_2$ **各修各的**; 修正只对 EMA 的权重和负责, 不修正 $g$ 本身的偏差.
10. **「weight decay 是 $\ell_2$ 的 prox 步」.** 不是, 它是显式梯度步: 因子是 $1-\alpha\lambda$ 而不是 $1/(1+\alpha\lambda)$. 只有一阶相同.
11. **「AdamW 只是把 $\lambda$ 换个位置」.** 换位置后衰减不再被 $1/\sqrt{\hat v}$ 缩放, 强度从 $\propto1/\lvert g\rvert$ 变成常数; 单坐标例里差 $1000$ 倍 (8.2).
12. **「$\operatorname{msign}$ 就是逐元素取符号」.** 不是. 它来自 SVD, 把**奇异值**全压成 $1$; 逐元素 sign 是另一回事. 且 Newton--Schulz 必须先缩放, 否则 $\lvert x\rvert>\sqrt3$ 会翻号.

---

## 自检

1. p.4 的 SGD 与 Lec02 的 GD 在 $b=n$ 时是什么关系? 此时 3.1 的界退化为什么? —— 完全相同的更新; $\sigma=0$, 平稳性界变成 $\frac1K\sum\lVert\nabla F\rVert^2\le2L\Delta/\sqrt K$ (注意步长是 $1/(L\sqrt K)$ 而不是 $1/L$, 所以只有 $1/\sqrt K$, 见 3.2 注).
2. 三种抽样方案里, 哪一个不满足 p.7 定理的**条件**无偏? 为什么实践中还用它? —— 随机重排; epoch 内部的条件期望一般不等于全梯度, 但它边际无偏且降低批间相关性.
3. 写出无放回 $b$ 元子集的方差, 并验证 $b=n$ 时为零. —— $\frac{\sigma^2}{b}\cdot\frac{n-b}{n-1}$; $b=n$ 时分子为零.
4. 3.1 的界里 $\sigma^2/b$ 与 3.3 的界里 $\sigma^2/(Lb)$ 位置相同, 但为什么两个界的「量」不同? —— 前者量梯度范数平方的均值 (非凸可用), 后者量函数值间隙, 需要凸性把梯度内积换成 $F(x_k)-F(x^\star)$.
5. 重球与 Nesterov 的更新只差一处, 是哪一处? 这一个差别带来了什么? —— 梯度在 $x_k$ 还是前瞻点 $y_k$ 求值; 使 Nesterov 在 $L$-光滑 $\mu$-强凸下有 $2(1-1/\sqrt\kappa)^k$ 的可证保证.
6. 把重球写成 EMA 形式, 并说明 $\beta=0.9$ 时等效步长是多少. —— $m_{k+1}=\beta m_k+(1-\beta)g_k$, $x_{k+1}=x_k-\frac{\alpha}{1-\beta}m_{k+1}$; 等效步长 $10\alpha$.
7. AdaGrad 的 $h_{k,j}$ 为什么用 $\sqrt{v_{k+1,j}}$ 而不是 $v_{k+1,j}$? —— 量纲: $\alpha g/\sqrt{v}$ 无量纲; 且 $\sum_kg_k^2/\sqrt{v_k}=O(\sqrt K)$ (第五步的引理), 用 $v$ 本身就是 $O(\log K)$ 或更差, 且早期步长被压得太狠. (可从「一步位移 $\alpha g/\sqrt{v}$」直接量纲检验.)
8. Adam 在 $k=0$ 处如果不做偏差修正, 第一步会怎样? 给出 $\beta_1=0.9,\beta_2=0.999$ 的具体倍数. —— $m_1=0.1g_0$, $\sqrt{v_1}=0.0316\lvert g_0\rvert$, 第一步是正确值的 $3.16$ 倍.
9. 为什么 AdamW 要在 $m,v$ 之外单独减 $\lambda x$? 用单坐标算例说明 $\ell_2$ 版何时失效. —— $\ell_2$ 版把 $\lambda x$ 放进梯度后会被 $1/\sqrt{\hat v}$ 归一化, 衰减强度 $\propto1/\lvert g\rvert$; $\lvert g\rvert=100$ 时衰减量只有 $0.0001$ 而 AdamW 是 $0.1$.
10. $\operatorname{msign}(M)$ 与 $\nabla\lVert M\rVert_*$ 什么关系? 与 Lec04 的哪个结论平行? —— $M$ 满秩时 $\operatorname{msign}(M)=\nabla\lVert M\rVert_*=UV^T$, 一般情形属于 $\partial\lVert M\rVert_*$; 与 Lec04 §2.2 的 $\partial\lvert t\rvert=\operatorname{sign}(t)$ (标量) 平行, Muon 是 sign-SGD 的矩阵版.
11. 若把 $K$ 与 $b$ 同时放大 4 倍 (样本预算放大 16 倍), 3.3 的界如何变? —— 初始化项 $\propto1/\sqrt K$ 减半, 噪声项 $\propto1/(b\sqrt K)$ 减到 $1/8$; 所以先增大 $b$ 再增大 $K$ 更划算 (直到 3.4 的 $b^\star$).
