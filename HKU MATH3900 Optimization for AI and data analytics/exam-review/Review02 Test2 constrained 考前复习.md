# MATH3900 Test2 考前复习 (Constrained)

> Scope: constrained optimization; 无约束知识假定可用. 材料: constrained slides; Tut **4–8**; Assignments **2–3**. HW4 仅作选做, 答案也写在第 6 节末.
> 时间: **2026-11-17 Tue 09:00–09:50 @ KK101**. 闭卷; **1×A4** cheat sheet; 可计算器.
> **本文件自足**: 一级陈述, 二级结论, 方法论, 题型, 代数变形, 真题数字与判定都在这里. 明天复习不必再打开 cheatsheet, 讲义, Tut 总结或作业解答.

## 今晚只看本文件

1. 第 0 节一级陈述 (约 25 分钟). 这就是可带进考场的定理层.
2. 第 1 节二级结论, 直接往 A4 空白上补 (约 10 分钟).
3. 第 2 节方法: 投影, PGD, KKT, 对偶, ALM, Armijo (约 30 分钟).
4. 第 6 节真题对照做前 5 道, 做完再翻答案 (约 25 分钟). 第 3, 4, 5 节是索引和变形, 卡住时回查.

---

## 0. 一级陈述 (考场定理层)

范数一律是欧氏范数. 下面每条都是假设加结论, 证明不在这里 (考场引用名称即可).

### 0.1 可行方向与变分不等式

- **可行方向**: 存在 $\bar t>0$, 使 $t\in[0,\bar t]$ 时 $x+ts\in C$. 局部极小且 $f$ 可微 $\Rightarrow$ $\nabla f(x^\star)^Ts\ge 0$ 对一切可行方向 $s$.
- **凸集 VI**: $C$ 非空凸, $f$ 可微, $x^\star\in C$. 局部极小 $\Rightarrow$ $\nabla f(x^\star)^T(v-x^\star)\ge 0$ 对一切 $v\in C$. 再设 $f$ 凸 $\Rightarrow$ 这是全局极小的充要条件.
- **内点**: 若 $x$ 是 $C$ 的内点, VI 退化成 $\nabla f(x)=0$.

### 0.2 欧氏投影

- **定义**: $C$ 非空闭凸, $P_C(u)=\arg\min_{x\in C}\frac12\lVert x-u\rVert^2$. 存在且唯一.
- **刻画**: $z=P_C(u)$ $\Leftrightarrow$ $(u-z)^T(v-z)\le 0$ 对一切 $v\in C$.
- **非扩张**: $\lVert P_C(u)-P_C(v)\rVert\le\lVert u-v\rVert$.
- **闭式**:
  - 列正交 $Q$ 的列空间: $P(u)=QQ^Tu$.
  - 单位球: $\lVert u\rVert\le 1$ 时为 $u$, 否则 $u/\lVert u\rVert$.
  - 概率单纯形: $(P(u))_i=\max\{u_i-\tau,0\}$, $\tau$ 使投影后恰有 $r$ 个正坐标, $\tau=(\sum_{i=1}^r u_{(i)}-1)/r$, 且 $u_{(r)}>\tau\ge u_{(r+1)}$.
  - 半空间 $a^Tx\le b$: 已满足则不动, 否则 $u-\frac{a^Tu-b}{\lVert a\rVert^2}a$.
  - 超平面 $a^Tx=b$: 同一减法公式 (必落在超平面上).
  - 盒 $[\ell,u]$: 待投影点 $v$ 的第 $i$ 坐标 $\mathrm{median}(\ell_i,v_i,u_i)$.
- **幂等**: $P_A(P_A(u))=P_A(u)$ (恒真).
- **嵌套 (假)**: $A\subseteq B$ 非空闭凸 **推不出** $P_A(P_B(u))=P_A(u)$; 反例 $A=\{(t,t):t\ge0\}$, $B=\{x_2\ge0\}$, $u=(2,-1)$: $P_A(u)=(1/2,1/2)$ 但 $P_A(P_B(u))=(1,1)$. 仅在 $u\in B$ 或 $P_B(u)\in A$ 时成立 (HW3 官方解; 旧笔记误记为真).
- **射线**: $z=P_C(u)$ $\Rightarrow$ 对一切 $t\ge 0$, $P_C(z+t(u-z))=z$; $t>0$ 时逆亦真.

### 0.3 梯度映射与 PGD

- **定义**: $G_\alpha(x)=\frac1\alpha\bigl(x-P_C(x-\alpha\nabla f(x))\bigr)$. 无约束时 $G_\alpha=\nabla f$. $G_\alpha(x)=0$ $\Leftrightarrow$ 凸集上的 VI.
- **算法**: $x_{k+1}=P_C(x_k-\alpha\nabla f(x_k))$.
- **一步下降** ($f$ 为 $L$-光滑, $C$ 非空闭凸): $z=P_C(x-\alpha\nabla f)$ 时
  $$f(z)\le f(x)-\Bigl(\frac1\alpha-\frac L2\Bigr)\lVert z-x\rVert^2.$$
  $\alpha\in(0,2/L)$ 时右边系数为正. $\alpha\ge 2/L$ 不能声称严格下降.
- **凸速率**: 再设 $f$ 凸且极小 $x^\star$ 存在, $\alpha=1/L$, 则 $k\ge 1$ 时
  $$f(x_k)-f^\star\le\frac{L\lVert x_0-x^\star\rVert^2}{2k}.$$
  同一假设下, 对任意 $y\in C$,
  $$f(x_{k+1})-f(y)\le\frac L2\bigl(\lVert x_k-y\rVert^2-\lVert x_{k+1}-y\rVert^2\bigr).$$
- **非凸**: 只保证梯度映射. $F$ 为 $L$-光滑且在闭凸 $D$ 上下有界, $0<\alpha<2/L$, 则
  $$\min_{0\le k<N}\lVert G_\alpha(x_k)\rVert^2\le\frac{B}{N},\quad B=\frac{F(x_0)-\inf_D F}{\alpha(1-\alpha L/2)}.$$
  不要写成 $f(x_k)-f^\star=O(1/k)$.

### 0.4 KKT, LICQ, Lagrange, 二阶

- **Lagrangian** (不等式 $g_i\le 0$, 等式 $h_j=0$): $L=f+\sum\lambda_i g_i+\sum\nu_j h_j$, $\lambda\ge 0$, $\nu$ 自由.
- **KKT 四条**: $\nabla_x L=0$; 原可行; $\lambda\ge 0$; $\lambda_i g_i=0$.
- **LICQ**: 主动不等式梯度与全部等式梯度线性无关. 局部极小 + LICQ $\Rightarrow$ 存在乘子. LICQ 在该 KKT 点上还推出乘子唯一. LICQ 失败不等于「不是局部极小」.
- **主动乘子不必 $>0$**. 把 $g\le 0$ 换成 $g^3\le 0$ 可行集不变, 但边界上 $\nabla(g^3)=0$, KKT 点集可以变.
- **凸充分**: $f,g_i$ 凸可微, $h$ 仿射, 且 $(x,\lambda,\nu)$ 是 KKT $\Rightarrow$ $x$ 全局极小. 这一条不再需要 LICQ.
- **只有等式**: KKT 就是 Lagrange 乘子规则. 假设 $\mathrm{rank}\,J_h(x^\star)=p$, $f,h\in C^1$, 局部极小 $\Rightarrow$ 存在 $\nu$ 使 $\nabla f+J_h^T\nu=0$.
- **正则水平集**: $\mathrm{rank}\,J_h(x)=p$ 时, 切空间 $T_x=\ker J_h(x)$, 每个切向量都是某条 $C^1$ 可行曲线的速度. 切向量不必是直线段可行方向 (圆上非零直线可行方向只有 $0$).
- **二阶** (等式, 已在 KKT 点, 正则): $H=\nabla_{xx}^2 L$. 局部极小 $\Rightarrow$ $s^THs\ge 0$ 对一切 $s\in T_x$. 若对一切非零切向量 $s^THs>0$, 则局部极小. 全空间正定强于切空间正定; 切向负曲率就不是局部极小.
- **Farkas (满行秩)**: $A,B$ 的行合在一起线性无关, 且 $As\le 0$, $Bs=0$ $\Rightarrow$ $c^Ts\ge 0$. 则存在 $\lambda\ge 0$, $\nu$ 使 $c+A^T\lambda+B^T\nu=0$. 这是 LICQ 下 KKT 必要性的线性代数核心.

### 0.5 对偶

- **对偶函数**: $\lambda\ge 0$ 时 $q(\lambda,\nu)=\inf_x L(x,\lambda,\nu)$ (可取 $-\infty$). $q$ 对 $(\lambda,\nu)$ 凹, 但可以在最优点不可微.
- **弱对偶** (不必凸): 原可行 $x$ 与对偶可行 $(\lambda,\nu)$ 满足 $q(\lambda,\nu)\le d^\star\le p^\star\le f(x)$.
- **Slater**: $f,g_i$ 凸, $h$ 仿射, $p^\star$ 有限, 且存在点使不等式严格 $<$ 且等式成立 $\Rightarrow$ $d^\star=p^\star$ 且对偶可达. 加一条恒为 $0$ 的不等式可以毁掉 Slater, 即使可行集不变.
- **间隙**: 对偶最优乘子下, $L$ 的全局极小点不必原可行. 典型: $\min(x^2-1)^2$ s.t. $x=0$, 则 $p^\star=1$, $d^\star=0$, $L(\cdot,0)$ 的极小在 $x=\pm 1$.

### 0.6 惩罚, 障碍, ALM

- **二次惩罚**: $Q_\rho=f+\frac\rho2\lVert h\rVert^2$. $\rho_k\to\infty$, 迭代有界, 子问题取到全局极小 $\Rightarrow$ $\lVert h(x_k)\rVert\to 0$, $f(x_k)\to f(x^\star)$. 极小点唯一则 $x_k\to x^\star$.
- **有限 $\rho$**: 在可行点 $\nabla Q_\rho=\nabla f$. 若 $\nabla f(x^\star)\ne 0$, 该可行极小不是任何有限 $\rho$ 的驻点.
- **ALM**: $L_\rho=f+\nu^Th+\frac\rho2\lVert h\rVert^2$, $\nu\leftarrow\nu+\rho h(x)$. $\rho$ 可固定. 在 KKT 对上, 对每个有限 $\rho>0$ 都有 $\nabla_x L_\rho(x^\star,\nu^\star)=0$.
- **全局收敛**: $f$ 凸 $C^1$, $h(x)=Bx-c$, 存在 KKT 对, 内层精确 $\Rightarrow$ 可行性残差 $\to 0$, $f(x_k)\to f(x^\star)$.
- **局部收敛**: LICQ + 二阶充分, $\rho$ 够大且 $\nu_0$ 够近, 内层取 $x^\star$ 附近的局部极小 $\Rightarrow$ $(x_k,\nu_k)\to(x^\star,\nu^\star)$.
- **一步精确**: 若 $z$ 全局极小化 $L_\rho(\cdot,\nu)$ 且 $h(z)=0$, 则 $z$ 是原问题全局极小 (不必凸). 一般 ALM 有限步并不自动 $h=0$.
- **绝对值精确惩罚**: $P_\rho=f+\rho\sum|h_j|$. 若 $q(\nu^\star)=f(x^\star)$ 且 $\rho>\lVert\nu^\star\rVert_\infty$, 则 $P_\rho$ 的全局极小集等于原问题全局极小集. $\rho=\lVert\nu^\star\rVert_\infty$ 一般不够 (反例 $f(t)=-t$, $h(t)=t$, $\nu^\star=1$, $P_1$ 的极小集是 $[0,\infty)$).

### 0.7 Projected Newton

- **正确更新**: 在 $C$ 上极小化模型 $\nabla f(x_k)^T(z-x_k)+\frac12(z-x_k)^TH_k(z-x_k)$.
- **刻画**: $y=x_{k+1}$ $\Leftrightarrow$ $\bigl(\nabla f(x_k)+H_k(y-x_k)\bigr)^T(v-y)\ge 0$ 对一切 $v\in C$. 不动点 $\Leftrightarrow$ 原问题极小 (强凸时).
- **局部二次**: $f$ 为 $\mu$-强凸, Hessian $\rho$-Lipschitz $\Rightarrow$ $\lVert e_{k+1}\rVert\le(\rho/(2\mu))\lVert e_k\rVert^2$, 半径量级 $r=2\mu/\rho$.
- **警告**: $P_C(x-H^{-1}\nabla f)$ 一般不是模型极小, 可以停在非最优点.

### 0.8 无约束工具 (Tut04, HW2)

- **Newton**: $H_k p_k=-\nabla f(x_k)$. $H_k\succ 0$ 时这是二次模型的唯一极小. 正定二次型 $\frac12 x^TQx-b^Tx$ 从任意点一步到 $Q^{-1}b$.
- **仿射不变**: $a>0$ 时 $af+b$ 不改变满 Newton 方向. $F(z)=f(Az+b)$ 且 $A$ 可逆时, $x_+=Az_++b$.
- **局部二次收敛**: $\nabla f(x^\star)=0$, $\nabla^2f(x^\star)\succ 0$, 海森局部 Lipschitz, $x_0$ 够近, 满步 $\Rightarrow$ $\lVert x_{k+1}-x^\star\rVert\le C\lVert x_k-x^\star\rVert^2$.
- **Armijo**: $f(x+\alpha p)\le f(x)+c_A\alpha\nabla f^Tp$, $c_A\in(0,1)$. 回溯从 $\bar\alpha$ 起试 $\bar\alpha,\eta\bar\alpha,\ldots$, $\eta\in(0,1)$. 下降方向上必在有限步终止.
- **精确线搜索**: $\alpha^\star>0$ 极小化 $\alpha\mapsto f(x+\alpha p)$ $\Rightarrow$ $\nabla f(x+\alpha^\star p)^Tp=0$.
- **带回溯的全局收敛**: $f$ 有下界且 $L$-光滑; $\nabla f^Tp_k\le-\sigma\lVert\nabla f\rVert^2$ 且 $\lVert p_k\rVert\le\beta\lVert\nabla f\rVert$. 则接受步长有与 $k$ 无关的正下界, 且 $\min_{j<k}\lVert\nabla f(x_j)\rVert^2=O(1/k)$, $\lVert\nabla f\rVert\to 0$. 仅「某个很小的 $\alpha_k$ 满足 Armijo」没有这个下界, 推不出梯度趋于 $0$.
- **Newton 方向的一致下降** ($\mu$-强凸且 $L$-光滑): $\nabla f^Tp\le-\frac1L\lVert g\rVert^2$, $\lVert p\rVert\le\frac1\mu\lVert g\rVert$. 再加回溯, $\bar\alpha=1$, $c_A<1/2$, 海森局部 Lipschitz: 最终接受满步并恢复局部二次收敛.
- **角条件** (HW2): $-\nabla f^Tp\ge a\lVert\nabla f\rVert\lVert p\rVert$ 且 $\lVert p\rVert\ge b\lVert\nabla f\rVert$. 回溯给出
  $$\delta=\min\Bigl\{\bar\alpha b,\ \frac{2\eta(1-c_A)a}{L}\Bigr\},\qquad f(x_+)\le f(x)-c_A a\delta\lVert\nabla f\rVert^2.$$
- **Inexact Newton**: $Hp=-g+r$. $\mu$-强凸, $L$-光滑, $\lVert r\rVert\le\theta\lVert g\rVert$ 且 $\theta<\mu/L$ 时方向满足角条件. $\theta$ 不够小则 $p$ 可以不是下降方向 (即使 $\lVert r\rVert<\lVert g\rVert$).
- **GD 速率** ($\alpha=1/L$): 有下界 + $L$-光滑 $\Rightarrow$ $\min_{j<k}\lVert\nabla f\rVert^2=O(1/k)$; 再凸 $\Rightarrow$ $f-f^\star=O(1/k)$; 再 $\mu$-强凸 $\Rightarrow$ $(1-\mu/L)^k$.
- **软绝对值**: $f(t)=\sqrt{1+t^2}$, $f'=t/\sqrt{1+t^2}$, $f''=(1+t^2)^{-3/2}$, 极小 $t^\star=0$, 满 Newton $t_+=-t^3$. $|t_0|<1$ 时阶为 $3$ 且极限比 $=1$; $|t_0|>1$ 发散.

---

## 1. 二级结论 (可直接誊上 cheatsheet)

### 投影与可行方向

- 待投影点已在集合里 $\Rightarrow P_C(u)=u$; 先做这个判断再套闭式
- 半空间 $a^Tx\le b$: 若 $a^Tu\le b$ 则 $P(u)=u$; 否则
  $$P(u)=u-\frac{a^Tu-b}{\lVert a\rVert^2}a$$
  (Tut05)
- 一条超平面 $a^Tx=b$:
  $$P(u)=u-\frac{a^Tu-b}{\lVert a\rVert^2}a$$
  (HW3)
- 盒 $[\ell,u]$: 逐坐标截到区间端点; 把待投影点记为 $v$ 时 $x_i=\mathrm{median}(\ell_i,v_i,u_i)$
- 单纯形找 $\tau$: 先把 $u$ 降序排列 $u_{(1)}\ge\cdots\ge u_{(d)}$, 试正分量个数 $r$, 取
  $\tau=\bigl(\sum_{i=1}^r u_{(i)}-1\bigr)/r$, 检查 $u_{(r)}>\tau\ge u_{(r+1)}$ ($r=d$ 时略去右半)
- 弯曲边界上的切向量通常不是可行方向 (单位圆盘边界例) (Tut05)
- 非扩张不保平均: $\frac12\bigl(P(u)+P(v)\bigr)$ 不必等于 $P\bigl(\frac{u+v}{2}\bigr)$ (Tut05, $C=[0,1]$, $u=0$, $v=2$)

### 最优性套到点上

- $x$ 是凸集内点且 VI 成立 $\Rightarrow\nabla f(x)=0$
- VI 成立但缺 $f$ 凸 $\Rightarrow$ 不能断言全局极小; 反例: $f=-x^2$, $C=[-1,1]$, $x=0$ 满足 VI 但非极小
- 盒上坐标三分: 下端 $\partial_if\ge 0$, 上端 $\partial_if\le 0$, 内部 $\partial_if=0$; 端点乘子 $|\partial_if|$
- 不等式不多时 $2^m$ 支: 先丢不可行, 再解 $\lambda$, 最后查 $\lambda\ge 0$; 空主动集是 $\nabla f=0$ 再查可行
- 只有等式时 KKT 退化为 Lagrange; 二阶只对 $\ker J_h$ 算 $s^TH_Ls$; 切向负曲率 $\Rightarrow$ 不是局部极小
- LICQ 失败只能写「不能用必要性推出乘子存在」, 不能写「因此不是局部极小」

### 对偶惩罚停机

- 任取 $\lambda\ge 0$ 与自由 $\nu$, 算出 $q(\lambda,\nu)\Rightarrow p^*\ge q$ (认证下界全部步骤)
- $H\succ 0$ 且 $L$ 对 $x$ 为二次时, 内层极小由 $\nabla_x L=0$ 得 $x(\lambda,\nu)=-H^{-1}c(\lambda,\nu)$, 再 $q=L(x,\ldots)$
- 找 Slater 点时: 不等式必须严格 $<$ (不能只 $\le$), 等式处取等号
- $f$ 凸且 $L$-光滑, $\alpha=1/L$ 可求和形式 (Tut06):
  $$f(x_{k+1})-f(y)\le\frac L2\bigl(\lVert x_k-y\rVert^2-\lVert x_{k+1}-y\rVert^2\bigr)$$
  $y=x_k$ 单调; $y=x^*$ 求和得 $O(1/k)$
- $\alpha\ge 2/L$ 时下降引理右边系数 $\le 0$, 不能声称 (严格) 下降
- $f$ 非凸时只写梯度映射率 $\min_{k<N}\lVert G_\alpha\rVert^2=O(1/N)$, 不写 $f-f^*=O(1/k)$
- ALM 内层精确并完成乘子更新后, 平稳残差自动为 $0$, 报告只留 $\lVert h\rVert$
- 对偶只剩 $\alpha\ge 0$ 时投影是逐坐标 $\max\{\alpha_i,0\}$; 再加 $1^T\alpha=1$ 用单纯形 $\tau$

### 无约束工具箱

- $a>0$ 时 $af+b$ 不改变满 Newton 方向 (HW2)
- 精确线搜索 $\alpha^*>0\Rightarrow\nabla f(x+\alpha^*p)^Tp=0$
- 方向换成 $sp$ 后同一套 Armijo 候选一般换落点
- 「存在某个 $\alpha_k>0$ 满足 Armijo」推不出 $\lVert\nabla f\rVert\to 0$
- $f''>0$ 且处处满 Newton 一步到极小 $\Rightarrow f'''=0$ (二次)
- $\lVert Hp+g\rVert\le\theta\lVert g\rVert$: $\theta$ 要够小才有角条件; $\theta$ 大时 $p$ 可不下降
- $f(t)=\sqrt{1+t^2}$ 满 Newton $t_+=-t^3$; $|t_0|<1$ 阶 $3$ 收敛, $|t_0|>1$ 发散

---

## 2. 方法论详解

### 方法选择流程图

```mermaid
flowchart TD
  startNode[读约束形状] --> projCheap{闭凸且投影有闭式}
  projCheap -->|是| pgdNode[VI 或 PGD]
  projCheap -->|否| hasIneq{有不等式}
  hasIneq -->|主动集少| kktNode[KKT 穷举]
  hasIneq -->|否 只有等式| curvNode{要一阶还是去掉约束}
  curvNode -->|一阶或二阶| lagNode[Lagrange 加切空间]
  curvNode -->|数值方法| almNode[二次惩罚或 ALM]
  kktNode --> wantBound{要下界或约束变简单}
  wantBound -->|是| dualNode[对偶函数 再查 Slater]
```

投影便宜走 PGD, 主动集少走 KKT, 等式难投影走惩罚或 ALM.

---

### 2.1 可行方向 / VI

**何时用.** 可行集 $C$ 非空闭凸, $f$ 可微; 要检验候选点是否一阶最优, 或说明「普通梯度步会穿出 $C$」.

**输入输出.**
- 入: $C$, $f$, 候选 $x\in C$.
- 出: 可行方向锥 / VI 是否成立; 若 $f$ 凸则是否全局极小.

**逐步做法.**
1. 用直线段定义可行方向: 存在 $\bar t>0$ 使 $x+ts\in C$ ($t\in[0,\bar t]$).
2. 局部极小 $\Rightarrow$ $\nabla f(x)^Ts\ge 0$ 对一切可行方向 $s$ (必要时).
3. $C$ 凸时, 一切 $v\in C$ 给出可行方向 $v-x$, 故一阶条件写成 VI:
   $$\nabla f(x)^T(v-x)\ge 0\quad\forall v\in C.$$
4. **充分性** 还需 $f$ 凸: VI $\Rightarrow$ 全局极小. 仅凸可行集不够.

**小例 (Tut05 单纯形型二次).**
$$
\min_{x\in C}f(x)=\tfrac12\bigl((x_1-3)^2+(x_2-1)^2\bigr),\quad
C=\{x:x_1\ge 0,\,x_2\ge 0,\,x_1+x_2\le 2\},
$$
候选 $x^\star=(2,0)^T$. 主动集 $A(x^\star)=\{2,3\}$ (即 $-x_2$ 与 $x_1+x_2-2$). 可行方向满足 $s_2\ge 0$ 且 $s_1+s_2\le 0$. $\nabla f(x^\star)=(-1,-1)^T$. 对任意 $v\in C$,
$$\nabla f(x^\star)^T(v-x^\star)=-(v_1-2)-(v_2)\ge 0$$
可由 $v_1+v_2\le 2$ 与 $v_2\ge 0$ 读出; 再加强凸得唯一全局极小. 普通梯度步 $(2+\alpha,\alpha)^T$ 立刻离开 $C$, 故需投影 / PGD.

**对接定理.** 凸集上一阶最优性 (slides p.6): $C$ 凸 $\Rightarrow$ 必要性用线段; $f$ 凸 $\Rightarrow$ VI 充分. Tut05 T/F: $f=-x^2$, $C=[-1,1]$, $x=0$ 满足 VI 但非极小.

**常见漏写.**
- 只写「$\nabla f=0$」却不在内点.
- 缺 $f$ 凸就宣称全局极小.
- 把切向当成可行方向 (圆盘边界切向立刻穿出).

---

### 2.2 闭式投影

**何时用.** $C$ 非空闭凸且投影有显式公式; PGD / 对偶投影 / 验证点是否已在集内.

**输入输出.**
- 入: 点 $u$, 集合 $C$.
- 出: $z=P_C(u)=\arg\min_{x\in C}\frac12\lVert x-u\rVert^2$; 常同时写投影 VI 刻画.

**逐步做法 (永远先查是否已在集内).**
1. 若 $u\in C$, 则 $P_C(u)=u$, **停**.
2. 否则套对应闭式; 必要时用刻画 $(u-z)^T(v-z)\le 0$ ($\forall v\in C$) 验证.

常用闭式:
| 集合 | 公式 |
|---|---|
| 子空间 $C=\mathrm{span}\{q_1,\ldots,q_r\}$, $Q$ 列正交 | $P(u)=QQ^Tu$ |
| 超平面 $a^Tx=b$ | $P(u)=u-\dfrac{a^Tu-b}{\lVert a\rVert^2}a$ |
| 半空间 $a^Tx\le b$ | 若 $a^Tu\le b$ 则 $u$; 否则同上减去法向 |
| 欧氏单位球 $\lVert x\rVert\le 1$ | $\lVert u\rVert\le 1$ 则 $u$; 否则 $u/\lVert u\rVert$ |
| 单纯形 $\Delta_d$ | $(P(u))_i=\max\{u_i-\tau,0\}$, $\sum_i\max\{u_i-\tau,0\}=1$ (排降序试正分量个数 $r$ 定 $\tau$) |
| 盒 $[\ell,u]$ | 逐坐标截断到区间端点 (HW3) |

**小例 (Tut05 Q3 半空间).** $C=\{x:x_1+2x_2\le 2\}$, $u=(2,2)^T$, $a=(1,2)^T$. $\hat z=(0,1)$ 可行但取 $v=(1,1/2)$ 破坏刻画, 故不是投影. 边界候选 $z=u-ta$ 且 $a^Tz=2$ $\Rightarrow$ $t=4/5$, $z=(6/5,2/5)^T$, $\lVert u-z\rVert^2=16/5$.

**对接定理.** 投影存在唯一 (闭凸); 变分刻画; 非扩张 $\lVert P(u)-P(v)\rVert\le\lVert u-v\rVert$ (slides p.8–12).

**常见漏写.**
- 半空间外才减, 却忘记「已在半空间内则不动」.
- 单纯形 $\tau$ 未按降序分量试 $r$, 或忘记投影后正坐标对应 $u$ 的前 $r$ 个最大分量.
- 用几何直觉猜点却不写刻画验证 (Tut05 $\hat z$ 陷阱).

---

### 2.3 PGD (投影梯度)

**何时用.** $C$ 闭凸且投影便宜; $f$ 可微 ($L$-光滑). 凸时要 $O(1/k)$ 函数间隙; 非凸时用梯度映射残差 $O(1/N)$.

**输入输出.**
- 入: $C$, $x_0\in C$, 步长 $\alpha>0$ (常用 $\alpha=1/L$), 容差 $\varepsilon$.
- 出: 迭代 $x_{k+1}=P_C(x_k-\alpha\nabla f(x_k))$; 停机看 $\lVert G_\alpha(x_k)\rVert\le\varepsilon$.

梯度映射:
$$
G_\alpha(x)=\frac1\alpha\Bigl(x-P_C\bigl(x-\alpha\nabla f(x)\bigr)\Bigr).
$$

**逐步做法.**
1. 算 $\nabla f(x_k)$, 试探点 $x_k-\alpha\nabla f(x_k)$, 投影得 $x_{k+1}$.
2. 不动点 $x=P_C(x-\alpha\nabla f(x))$ $\Leftrightarrow$ $G_\alpha(x)=0$ $\Leftrightarrow$ VI.
3. 再加 $f$ 凸 $\Rightarrow$ 全局极小.
4. 凸 + $\alpha=1/L$ (Tut06): 下降
   $$f(x_{k+1})-f(y)\le\frac L2\bigl(\lVert x_k-y\rVert^2-\lVert x_{k+1}-y\rVert^2\bigr),$$
   取 $y=x_k$ 单调; 取 $y=x^\star$ 求和得
   $$f(x_k)-f(x^\star)\le\frac{L\lVert x_0-x^\star\rVert^2}{2k}\quad(k\ge 1).$$
5. 非凸: 只用 $0<\alpha<2/L$ 时关于 $\lVert G_\alpha\rVert^2$ 的充分下降, 得 $\min_{k<N}\lVert G_\alpha(x_k)\rVert^2=O(1/N)$ (HW3 Q4).

**小例 (HW3 Q4, 超平面上不定二次).** $C=\{x:x_1+x_2=1\}$, $f$ 的 Hessian $\mathrm{diag}(4,-1)$ 不定 (全空间非凸), 限制到直线后唯一极小 $x^\star=(-1/3,4/3)^T$. 投影
$$P_C(u)=u-\frac{u_1+u_2-1}{2}\begin{pmatrix}1\\1\end{pmatrix}.$$
$\alpha=1/2$, $x_0=(0,1)^T$: 两步得
$$x_1=(-1/4,5/4)^T,\quad x_2=(-5/16,21/16)^T,$$
函数值 $-1/2$, $-21/32$, $-341/512$.

**对接定理.** 梯度映射 $\Leftrightarrow$ VI (p.14); PGD 下降与凸 $O(1/k)$ (p.16–17 / Tut06); 非凸梯度映射平均 $O(1/N)$ (HW3).

**常见漏写.**
- 固定点只写「$\nabla f=0$」, 漏投影 / VI.
- 非凸却抄 $f-f^\star=O(1/k)$.
- $\alpha\ge 2/L$ 仍声称充分下降.

---

### 2.4 KKT 穷举 (主动集)

**何时用.** 不等式条数 $m$ 小 ($2^m$ 可枚举), 或加上少量等式; 要全部 KKT 候选点.

**输入输出.**
- 入: $f$, $g_i\le 0$, $h_j=0$.
- 出: 全部通过可行性 / $\lambda\ge 0$ / 互补的 $(x,\lambda,\nu)$; 再另证是否极小.

**逐步做法.**
1. 写成标准形 $g_i\le 0$; 写 $L=f+\lambda^Tg+\nu^Th$.
2. 枚举主动集 $A\subseteq\{1,\ldots,m\}$: $i\in A$ 令 $g_i(x)=0$; $i\notin A$ 令 $\lambda_i=0$.
3. 解平稳 + 主动等式 + 全部 $h=0$.
4. 检查: 原可行; 宣布不主动的 $g_i(x)<0$ (或 $\le$ 且注意边界); $\lambda_A\ge 0$.
5. 凸目标 + 凸不等式 + 仿射等式时, KKT $\Rightarrow$ 全局极小 (不必 LICQ).

**盒约束捷径 (HW3).** 不要对 $2d$ 条界约束跑 $2^{2d}$. 用坐标符号: 内部 $\partial_i F=0$; 下端 $\partial_i F\ge 0$; 上端 $\partial_i F\le 0$. 这与 VI / 界约束 KKT 逐坐标等价.

**小例 (Tut07 Q1).**
$$\min x_2-3x_1\quad\text{s.t.}\quad x_1^2-x_2\le 0,\ x_1+x_2-2\le 0.$$
四支: 空主动集矛盾; 仅 $g_1$ 得 $(3/2,9/4)$ 但 $g_2>0$; 仅 $g_2$ 乘子矛盾; 两者交点中仅 $(1,1)$ 给出 $\lambda=(4/3,1/3)\ge 0$. 唯一 KKT: $x^\star=(1,1)^T$, $\lambda^\star=(4/3,1/3)^T$.

**预算例分支逻辑 (slides p.27–30).** $\min e^{-x_1}+e^{-x_2}$ s.t. $x_1+x_2\le 2$, $x_i\ge 0$. 三条不等式, 任意两条梯度线性无关且三角形上最多两条主动, 故处处 LICQ. 八个主动集走完, 唯一 KKT 是 $x^\star=(1,1)^T$, $\lambda^\star=(e^{-1},0,0)^T$ (只有预算约束主动).

**对接定理.** KKT 定义 (p.24); LICQ 下必要性 (p.25); 凸问题充分性 (p.32).

**常见漏写.**
- 主动集解出后不查 $\lambda\ge 0$ 或不主动不等式是否仍可行.
- 盒约束傻枚举 $2^{2d}$.
- 把「互补」写成「主动 $\Rightarrow\lambda_i>0$」 (主动可为零乘子).

---

### 2.5 等式 Lagrange + 二阶

**何时用.** 只有等式 $h(x)=0$, 且要一阶候选 / 切空间二阶判别; 或投影困难的流形约束.

**输入输出.**
- 入: $f$, $h:\mathbb{R}^d\to\mathbb{R}^p$.
- 出: 乘子规则下的驻点; 在 $T_{x}=\ker J_h(x)$ 上检验 $s^THs$.

**逐步做法.**
1. 确认正则 / LICQ: $\mathrm{rank}(J_h(x))=p$ (约束梯度线性无关).
2. 一阶: $\nabla f(x)+J_h(x)^T\nu=0$, $h(x)=0$.
3. 二阶: $H=\nabla^2f+\sum\nu_i\nabla^2 h_i$; 必要 $s^THs\ge 0$ ($\forall s\in T_x$); 充分 $s^THs>0$ ($\forall s\in T_x\setminus\{0\}$).
4. 记住: 圆上等式上**没有**非零直线可行方向, 改用切空间 / 曲线速度.

**小例 (slides p.21–22, 圆上线性目标).** $\min x_1+x_2$ s.t. $x_1^2+x_2^2-2=0$. 驻点 $(1,1)$ ($\nu=-1/2$, $f=2$) 与 $(-1,-1)$ ($\nu=1/2$, $f=-2$). $H=2\nu I$, 切空间 $\{s:s_1+s_2=0\}$. 于 $(-1,-1)$ 有 $s^THs=\lVert s\rVert^2>0$ $\Rightarrow$ 局部 (实为全局) 极小; 于 $(1,1)$ 有 $s^THs=-\lVert s\rVert^2<0$ $\Rightarrow$ 非局部极小.

**KKT 不必局部极小 (HW3 Q3).** 弧约束上两个 KKT 点中, $(\sqrt2,0,\sqrt2)^T$ 是弧上最大值, 每个可行邻域内 $f$ 更小, 故非局部极小.

**平方约束破坏 LICQ (Tut06 Q3(c)).** $\tilde h=h^2$ 与 $h=0$ 同可行集, 但 $\nabla\tilde h=0$ 于全体可行点; 全局极小处 $\nabla f+\tilde\lambda\nabla\tilde h=\nabla f\neq 0$, 乘子不存在. 最优点仍在, 只是乘子定理假设失败.

**对接定理.** Lagrange 乘子规则 (p.20); 等式二阶必要 / 充分 (p.22).

**常见漏写.**
- 二阶只看 $\nabla^2f$, 漏 $\sum\nu_i\nabla^2 h_i$.
- 曲率在全空间验, 不限制到切空间.
- LICQ 失败就写「因此不是局部极小」.

---

### 2.6 对偶

**何时用.** 要原问题下界; 或对偶约束更简单 (例如只剩 $\lambda\ge 0$) 再套 PGD; 凸问题查 Slater 要强对偶.

**输入输出.**
- 入: $L(x,\lambda,\nu)=f+\lambda^Tg+\nu^Th$, $\lambda\ge 0$.
- 出: $q(\lambda,\nu)=\inf_x L$; 对偶 $\sup_{\lambda\ge 0,\nu} q$; 弱对偶 $d^\star\le p^\star$; Slater 时 $d^\star=p^\star$ 且对偶可达.

**逐步做法.**
1. 对固定乘子做内层 $\inf_x L$ (常配平方得闭式 $x(\lambda)$).
2. 任意可行乘子给出下界 $q\le p^\star$.
3. 查 Slater: $f,g_i$ 凸, $h_j$ 仿射, 存在 $\bar x$ 使 $g_i(\bar x)<0$ 且 $h(\bar x)=0$.
4. 强对偶成立时, 用 $x(\lambda^\star)$ 恢复原最优并查可行性 / 互补.

**小例 (Tut08 Q1 QP).**
$$\min\tfrac12 x_1^2+x_2^2\quad\text{s.t.}\quad 4-x_1-x_2\le 0,\ 3-x_1\le 0,\ -x_2\le 0.$$
Slater 点例: $\bar x=(4,2)^T$. 内层
$$x(\lambda)=(\lambda_1+\lambda_2,\ (\lambda_1+\lambda_3)/2)^T,$$
$$q(\lambda)=4\lambda_1+3\lambda_2-\tfrac12(\lambda_1+\lambda_2)^2-\tfrac14(\lambda_1+\lambda_3)^2\quad(\lambda\ge 0).$$
对偶极大于 $\lambda^\star=(2,1,0)^T$, $d^\star=11/2$; $x^\star=x(\lambda^\star)=(3,1)^T$ 可行且 $f=q$, 故全局最优.

**SVM 对偶骨架 (slides p.36–38, 仅骨架).** 硬间隔 SVM 对偶只剩 $\lambda\ge 0$:
$$q(\lambda)=\mathbf{1}^T\lambda-\tfrac12\lambda^TQ\lambda,\quad Q_{ij}=y_iy_ja_i^Ta_j,$$
等价 $\min_{\lambda\ge 0}\varphi(\lambda)=\tfrac12\lambda^TQ\lambda-\mathbf{1}^T\lambda$. 投影是逐坐标截断 $[\cdot]_+$; PGD:
$$\lambda_{k+1}=\bigl[\lambda_k-\eta(Q\lambda_k-\mathbf{1})\bigr]_+,\quad\eta=1/L_Q.$$
(**选做 / 非 Test2 必考**: Assignment 4 与 slides C–D / Tut08 有题型重合, 但不在公告必考材料里. 其中 $v/\lVert v\rVert^2$ 型几何论证 **不是** slides 定理, 考前勿当课件结论默写; 时间不够可整份跳过.)

**对接定理.** 弱对偶; Slater 强对偶 (p.35); SVM 对偶公式与非负象限 PGD (p.36–38).

**常见漏写.**
- 未排除使 $q=-\infty$ 的乘子区域就最大化.
- 无 Slater 却写 $d^\star=p^\star$.
- 对偶最优乘子处 $L$ 的极小点未必原可行 (有对偶间隙时尤然).

---

### 2.7 二次惩罚

**何时用.** 等式 $h(x)=0$ 难投影 / 难直接解; 愿意让 $\rho\to\infty$ 压可行性.

**输入输出.**
- 入: $f$, $h$, 罚序列 $\rho_k\uparrow\infty$.
- 出: 子问题 $\min_x Q_{\rho}(x)$, 其中
  $$Q_\rho(x):=f(x)+\frac\rho2\lVert h(x)\rVert^2.$$

**逐步做法.**
1. 解 (或近似解) $x_{k+1}\in\arg\min Q_{\rho_k}$.
2. 若 $\lVert h(x_{k+1})\rVert$ 够小则停; 否则 $\rho\leftarrow\gamma\rho$ ($\gamma>1$).
3. 记住: 条件数常随 $\rho$ 变坏; 有限 $\rho$ 下可行最优点通常**不是** $Q_\rho$ 驻点.

**小例 (slides p.43–44).** $\min\frac12\bigl((x_1-2)^2+x_2^2\bigr)$, $x_1=0$. 闭式 $x_\rho=(2/(1+\rho),0)^T$, 违反量 $2/(1+\rho)>0$. Hessian $\mathrm{diag}(1+\rho,1)$, 条件数 $1+\rho$. $\rho=1,9,99$ 时违反量与 $\kappa$ 同向恶化.

**对接定理.** 二次惩罚法收敛 (连续 + $\rho_k\to\infty$ + 迭代有界 $\Rightarrow$ 可行性与最优值, p.42); 有限 $\rho$ 在可行点 $\nabla Q_\rho=\nabla f$ (p.45).

**常见漏写.**
- 有限 $\rho$ 就宣称精确可行 / 已达约束最优.
- 忽略病态, 却对很大 $\rho$ 盲目做牛顿.
- 把 $\nabla Q_\rho(x^\star)=0$ 写成对一切有限 $\rho$ 成立 ($\nabla f(x^\star)\neq 0$ 时失败).

---

### 2.8 ALM (增广 Lagrange)

**何时用.** 等式约束; 想固定 $\rho$ 仍改进可行性 (对照纯二次惩罚). 凸 + 仿射等式可引全局定理; 非线性等式用局部定理.

**输入输出.**
- 入: $\nu_0$, 固定 $\rho>0$,
  $$L_\rho(x,\nu)=f(x)+\nu^Th(x)+\frac\rho2\lVert h(x)\rVert^2.$$
- 出: $x_{k+1}\in\arg\min_x L_\rho(x,\nu_k)$, 更新
  $$\nu_{k+1}=\nu_k+\rho h(x_{k+1}).$$
  内层精确时, $(x_{k+1},\nu_{k+1})$ 自动平稳; 停机主要看 $\lVert h\rVert$.

**逐步做法.**
1. 对当前 $\nu_k$ 精确 (或近似) 极小化 $L_\rho(\cdot,\nu_k)$.
2. $\nu\leftarrow\nu+\rho h(x_+)$.
3. 报告可行性残差 $\lVert h\rVert$ 与 (若内层不精确) 平稳残差.

**小例 (slides p.51, $\rho=1$ 三步).** 同二次惩罚例 $h(x)=x_1$, $\nu_0=0$:
$$x_{k+1}=\Bigl(\frac{2-\nu_k}{2},\ 0\Bigr)^T,\quad\nu_{k+1}=\frac{\nu_k+2}{2}.$$

| $k$ | $x_{k+1}$ | $\nu_{k+1}$ | $\lVert h(x_{k+1})\rVert$ |
|---:|---|---:|---:|
| $0$ | $(1,0)^T$ | $1$ | $1$ |
| $1$ | $(1/2,0)^T$ | $3/2$ | $1/2$ |
| $2$ | $(1/4,0)^T$ | $7/4$ | $1/4$ |

违反量每步减半, $\rho$ 不动. 同 $\rho=1$ 的纯二次惩罚停在 $(1,0)^T$, 违反量恒为 $1$.

**Tut08 对照 (易混名).** Tut08 Q2 标题「精确 ALM」= 内层对 $L_\rho(\cdot,\nu_k)$ **精确极小化**, **不是**「一步就可行 / 外层一步结束」. 固定 $\rho=2$ 有闭式 $\nu_k=2(1-4^{-k})$, $h(x_k)=3\cdot 4^{-k}$ ($k\ge 1$); 更新后平稳但**有限步一般不可行**. 「有限 $\rho$ 与原约束问题同全局极小集」是绝对值**精确惩罚** (2.9 / Tut08 Q3), 不要与一般 ALM 混成「总会一步结束」.

**对接定理.** ALM 全局收敛: 凸 $f$ + 仿射等式 (p.49); 局部收敛: LICQ + 二阶充分 + $\rho$ 够大且 $\nu_0$ 够近 (p.50).

**常见漏写.**
- 把 ALM 写成必须 $\rho\to\infty$.
- 内层精确后还去「再检查平稳」, 却漏报 $\lVert h\rVert$.
- 把 Tut08「精确 ALM」读成「一步可行」, 或声称一般 ALM 有限步必可行.

---

### 2.9 绝对值 / 精确惩罚

**何时用.** 想把等式变成无约束, 且希望**有限** $\rho$ 就与原约束问题同极小集 (对照二次惩罚要 $\rho\to\infty$).

**输入输出.**
- 入: $P_\rho(x)=f(x)+\rho\sum_j|h_j(x)|$; 假设存在 $\nu^\star$ 使 $q(\nu^\star)=f(x^\star)$.
- 出: 阈值结论: $\rho>\lVert\nu^\star\rVert_\infty$ 时 $P_\rho$ 的全局极小集 = 原问题全局极小集.

**逐步做法 (Tut08 Q3 阈值).**
1. 由 $f(x^\star)=q(\nu^\star)\le f(x)+(\nu^\star)^Th(x)$ 与 $|(\nu^\star)^Th|\le\lVert\nu^\star\rVert_\infty\sum|h_j|$ 得
   $$P_\rho(x)\ge f(x^\star)+(\rho-\lVert\nu^\star\rVert_\infty)\sum|h_j(x)|.$$
2. $\rho>\lVert\nu^\star\rVert_\infty$ $\Rightarrow$ 极小必须 $h=0$, 且与原最优同集.
3. **等号不够**: $f(t)=-t$, $h(t)=t$, $\nu^\star=1$; $\rho=1$ 时 $P_1(t)=-t+|t|$ 的极小集是 $[0,\infty)$, 含不可行点.
4. 近似极小还有有限误差界: 违反量 $\le\varepsilon/(\rho-\lVert\nu^\star\rVert_\infty)$.

**对接定理.** Tut08 精确绝对值惩罚; slides p.40 表中有绝对值项但主推二次惩罚 / ALM.

**常见漏写.**
- 写 $\rho\ge\lVert\nu^\star\rVert_\infty$ 就精确.
- 与 ALM「固定 $\rho$ 几何收敛」混为一谈.

---

### 2.10 Projected Newton

**何时用.** $C$ 闭凸, $f$ 强凸光滑, 想比 PGD 更快的局部二次收敛; 或辨析「投影 Newton 步」与「模型在 $C$ 上极小」不是一回事.

**输入输出.**
- 正确迭代: $x_{k+1}\in\arg\min_{z\in C}\bigl(\nabla f(x_k)^T(z-x_k)+\frac12(z-x_k)^TH_k(z-x_k)\bigr)$, $H_k=\nabla^2f(x_k)$.
- 错误捷径: $\tilde x=P_C\bigl(x-H^{-1}\nabla f(x)\bigr)$ (一般 $\neq$ 模型极小).

**逐步做法.**
1. 模型在 $C$ 上强凸 $\Rightarrow$ 唯一极小 $\Leftrightarrow$ 模型 VI:
   $$\bigl(\nabla f(x_k)+H_k(y-x_k)\bigr)^T(v-y)\ge 0\quad\forall v\in C.$$
2. 不动点 $y=x_k$ $\Leftrightarrow$ 原问题 VI $\Leftrightarrow$ (强凸下) $x_k=x^\star$.
3. 局部二次: 设 $\mu$-强凸, Hessian $\rho$-Lipschitz, 则靠近 $x^\star$ 时
   $$\lVert x_{k+1}-x^\star\rVert\le K\lVert x_k-x^\star\rVert^2,\quad K=\rho/(2\mu),$$
   吸引半径量级 $r=2\mu/\rho$.

**小例 (HW3 Q5).** $C=\{x_1\le 1,x_2\le 2\}$, $x_0=(0,0)^T$. 无约束 Newton 点 $(2,1)\notin C$. 简单投影得 $\tilde x_1=(1,1)^T$, $f=2$; 真正模型极小 $x_1=(1,2)^T$, $f=1$ (亦为全局极小). 从 $(1,1)$ 反复做 $P_C(x-H^{-1}\nabla f)$ 卡在 $(1,1)$, **不**收敛到极小.

**对接定理.** HW3 Q5 模型 VI 与局部二次假设; 对照 PGD 的「投影二次模型」只用对角 $I/\alpha$ (slides p.13).

**常见漏写.**
- 把 $P_C(x-H^{-1}\nabla f)$ 当成 projected Newton 定义.
- 局部分析漏 $\mu$ / Hessian Lipschitz / 初始点够近.

---

### 2.11 无约束工具箱 (Tut04 / HW2)

**何时用.** 子问题已是无约束 (惩罚 / ALM 内层, 或原本无约束); 需要 Newton / 线搜索 / 不精确牛顿的书写真相.

**输入输出.** 方向 $p$, 步长规则, 接受 / 拒绝记录; 仿射重参数化后的 Newton 点.

**要点与逐步做法.**
1. **Newton 仿射不变性**: $F(z)=f(Az+b)$ ($A$ 可逆) 时, 满 Newton 满足 $x_+=Az_++b$ (HW2 Q3).
2. **Armijo 记录格式**: 固定 $\bar\alpha$, $\eta\in(0,1)$, $c_A\in(0,1)$; 试 $\alpha=\bar\alpha,\bar\alpha\eta,\ldots$, 接受当
   $$f(x+\alpha p)\le f(x)+c_A\alpha\nabla f(x)^Tp.$$
   表头建议: 试探 $\alpha$ / 试探点 / $f$ / Armijo 右端 / 是否接受.
3. **角条件**: 下降方向满足 $-\nabla f^Tp\ge a\lVert\nabla f\rVert\lVert p\rVert$ 且 $\lVert p\rVert\ge b\lVert\nabla f\rVert$ 等, 配合 Armijo 得充分下降 $f(x_+)\le f(x)-C\lVert\nabla f\rVert^2$.
4. **Inexact Newton**: $H_kp_k=-\nabla f(x_k)+r_k$; 残差须够小才保证下降 / 局部收敛 (HW2 Q5).

**小例 ($f=\sqrt{1+t^2}$, HW2 / Assignment02 解答).** 满 Newton: $t_+=-t^3$. $t_0=2$, $f(2)=\sqrt5$, $p=-10$, 线性项 $f'p=-4\sqrt5$; $\bar\alpha=1$, $\eta=1/2$, $c_A=1/4$:

| 试探 $\alpha$ | 试探点 | $f$ | Armijo 右端 $f+c_A\alpha f'p$ | 接受? |
|---:|---:|---:|---:|:---:|
| $1$ | $-8$ | $\sqrt{65}$ | $\sqrt5+c_A(-4\sqrt5)=0$ | 否 |
| $1/2$ | $-3$ | $\sqrt{10}$ | $\sqrt5-\frac12\sqrt5=\frac12\sqrt5$ | 否 |
| $1/4$ | $-1/2$ | $\sqrt5/2$ | $\sqrt5-\frac14\sqrt5=\frac34\sqrt5$ | 是 |

故 $t_1=-1/2$. 下一步满 Newton 方向 $p=5/8$, 满步 $\alpha=1$ 接受, $t_2=1/8$.

**对接定理.** Armijo 回溯与角条件下的全局收敛框架 (HW2 Q4); Newton 仿射不变; inexact Newton 残差条件 (HW2 Q5).

**常见漏写.**
- Armijo 表不写右端数值, 只写「接受」.
- 把方向改成 $sp$ 仍声称回溯得到同一点 (一般假).
- 任意满足 Armijo 的过小步长序列仍写 $\lVert\nabla f\rVert\to 0$ (无一致步长下界时假).

---

## 3. 题型与真题索引

每类四行: 题面信号 / 标准步骤 / 代表题 / 不要多做的事. 完整数字与判定在第 6 节, 不必打开别的文件.

### 3.1 T/F (投影 / VI / KKT 改写 / Newton–Armijo)

- **题面信号**: True/False; 嵌套投影 $A\subseteq B$; 射线 $z+t(u-z)$; 投影非扩张; 是否保平均; 「VI $\Rightarrow$ 全局极小」; 主动乘子是否必 $>0$; LICQ 与乘子唯一; $g^3\le 0$ 替换 $g\le 0$; $af+b$ 下 Newton 方向; 方向换成 $sp$ 后 Armijo 落点; 「某步碰巧满足 Armijo」是否推 $\lVert\nabla f\rVert\to 0$.
- **标准步骤**: 先写 True/False; 一句定理名或一行最小反例 (点/集合/函数); 涉及 KKT 改写时核对边界上 $\nabla(g^3)=0$, 涉及 Armijo 时写清试探序列 $\bar\alpha,\eta\bar\alpha,\ldots$ 是否同一落点.
- **代表题**: `assignment/Assignment03` Q1(a)–(e) (嵌套/射线/主动乘子/LICQ/$g^3$); `tut/Tut05` Q1 (切向$\ne$可行方向; 投影非扩张; 不保平均; VI 缺凸); `assignment/Assignment02` Q1(a)(c)(d) (Newton 仿射, Armijo 非尺度不变, 过小 GD 步).
- **不要多做的事**: 不要写完整证明链; 不要把「LICQ $\Rightarrow$ 乘子唯一」写成「LICQ $\Rightarrow$ 乘子存在」; 不要把「主动」写成「乘子必 $>0$」; 不要用「投影非扩张」推出「保凸组合平均」.

### 3.2 描述可行方向 / 主动集

- **题面信号**: 给定多面体 $C$ 与点 $x^\star$; 问 $A(x^\star)$ 或「$s$ 是可行方向 $\Leftrightarrow$ …」; 或验证一阶 VI / 说明普通梯度步离开 $C$.
- **标准步骤**: 写出 $g_i$; 标主动集 $A(x^\star)=\{i:g_i(x^\star)=0\}$; 对主动不等式写 $\nabla g_i^T s\le 0$ (等式写 $=0$), 得到 $s$ 的线性不等式组; 需要时算 $\nabla f(x^\star)$ 并检验 $\nabla f(x^\star)^T(v-x^\star)\ge 0$ ($\forall v\in C$).
- **代表题**: `tut/Tut05` Q2 (单纯形型 $C$, $x^\star=(2,0)^T$, $A=\{2,3\}$).
- **不要多做的事**: 不要把切向量当成直线段可行方向; 不要对非主动约束写可行方向不等式; 不要展开完整 PGD 迭代.

### 3.3 算投影

- **题面信号**: 求 $P_C(u)$ 或验证某候选是否投影; $C$ 为半空间 / 超平面 / 子空间 / 欧氏球 / 概率单纯形 / 盒.
- **标准步骤**: 先判 $u\in C$ 则 $P_C(u)=u$; 否则套闭式: 半空间/超平面 $u-\dfrac{a^Tu-b}{\lVert a\rVert^2}a$; 子空间用正交投影; 球内不动否则拉回球面; 单纯形对 $u$ 降序试 $r$, 求 $\tau$ 使 $\sum_i(u_i-\tau)_+=1$; 盒逐坐标截断. 用 VI $(u-z)^T(v-z)\le 0$ ($\forall v\in C$) 验一次即可.
- **代表题**: `tut/Tut05` Q3 (半空间); `assignment/Assignment03` Q4(a) (超平面); slides p.11–12 (子空间 / 单位球 / 单纯形水位 $\tau$).
- **不要多做的事**: 不要对单纯形穷举全部置换; 不要把不等式半空间公式误用到等式超平面时漏掉「必在边界」; 不要证明非扩张全文.

### 3.4 手算 PGD 1–2 步 + 不动点

- **题面信号**: $x_+=P_C(x-\alpha\nabla f(x))$; 给定 $\alpha$ (常 $1/L$ 或具体数); 问一步/两步数值, 或证不动点 $\Leftrightarrow$ VI ($\Leftrightarrow$ 凸时全局极小).
- **标准步骤**: 算 $\nabla f(x_k)$; 无约束试探 $x_k-\alpha\nabla f$; 投影得 $x_{k+1}$; 记录 $f(x_{k+1})$. 理论支: 投影 VI $\Rightarrow$ 一阶 VI; 再加 $f$ 凸才写全局极小. $\alpha=1/L$ 时用第 0.3 节的可求和不等式, 对 $y=x^\star$ 求和得 $O(1/k)$. 展开见第 6.2 节.
- **代表题**: `tut/Tut06` Q1 (不动点 / 下降 / $O(1/k)$); `assignment/Assignment03` Q4(b) (超平面上两步 PGD, $\alpha=1/2$).
- **不要多做的事**: 非凸时不要写「不动点 $=$ 全局极小」; 不要把 $\alpha\ge 2/L$ 仍声称函数值下降; 不要展开完整收敛证明除非明确要求.

### 3.5 梯度映射平均率

- **题面信号**: $G_\alpha(x)=(x-P_C(x-\alpha\nabla f(x)))/\alpha$; 问 $\min_{k<N}\lVert G_\alpha(x_k)\rVert^2$ 或平均 $O(1/N)$; $f$ 仅 $L$-光滑 (可非凸).
- **标准步骤**: 用 $L$-光滑下降引理 + 投影刻画推出一步充分下降 $F(x_{k+1})\le F(x_k)-c\alpha\lVert G_\alpha(x_k)\rVert^2$; $F$ 下有界则对 $k=0,\ldots,N-1$ 求和得 $\min_{k<N}\lVert G_\alpha\rVert^2\le B/N$.
- **代表题**: `assignment/Assignment03` Q4(c).
- **不要多做的事**: 不要写成 $f(x_k)-f^\star=O(1/k)$ (那是凸 + $\alpha=1/L$ 的结论); 不要省略「$F$ 下有界」假设.

### 3.6 KKT 穷举或盒坐标 KKT

- **题面信号**: 不等式个数少 ($m\le 3$) 的 KKT; 或盒 $[\ell,u]^d$ / 界约束二次; 课件预算分配类「主动集分支」.
- **标准步骤**: 写 $L$, 四组条件 (平稳 / 原可行 / $\lambda\ge 0$ / 互补). 少不等式: 按 $2^m$ 主动集穷举 — 先丢原不可行, 再解乘子, 最后查 $\lambda\ge 0$. 盒约束改坐标三分: 下端 $\partial_i f\ge 0$, 上端 $\partial_i f\le 0$, 内部 $=0$; 乘子取对应 $|\partial_i f|$, 不穷举 $2^{2d}$.
- **代表题**: slides p.27–30 (budget, 至多 8 个主动集分支); `tut/Tut06` Q2 (单纯形型二次 KKT); `tut/Tut07` Q1 (两不等式穷举, 唯一点 $(1,1)$); `assignment/Assignment03` Q2 (盒坐标 KKT).
- **不要多做的事**: 盒上不要按 $2^{2d}$ 穷举; 不要漏查乘子符号; 空主动集支必须先写 $\nabla f=0$ 再查可行; 不要把「找到一个 KKT」直接写成「唯一全局极小」除非已用凸性/严格凸.

### 3.7 切空间 / 正则性 / 二阶 / KKT 非局部极小

- **题面信号**: 等式流形 (圆 $\|x\|^2=1$ 等); 问直线可行方向 vs 切空间; 平方约束 $\tilde h=h^2$; 二阶充分/必要只在 $\ker J_h$; 或「KKT 点是否局部极小」.
- **标准步骤**: 切空间 $T_x=\{s:J_h(x)s=0\}$; 曲线速度不必是直线段可行方向. 正则/LICQ: $\nabla h\neq 0$ (或主动梯度线性无关). Lagrange: $\nabla f+\sum\nu_j\nabla h_j=0$. 二阶只对 $s\in\ker J_h$ 看 $s^T\nabla_{xx}^2 L\, s$. 若题给切向负曲率或参数化显示该点是极大, 判「KKT 但非局部极小」. 平方写法使 $\nabla\tilde h=0$ 于可行集 $\Rightarrow$ 乘子必要性失败, 但最优点仍可存在.
- **代表题**: slides p.21–22 (圆上线性目标, 一对极大/极小); `tut/Tut06` Q3 (切空间 vs 可行方向, 平方约束破正则); `assignment/Assignment03` Q3 (弧端点 KKT 非局部极小).
- **不要多做的事**: 不要把「LICQ 失败」写成「因此不是局部极小」; 不要在全空间要求 $H_L\succ 0$; 不要把切向量默认成可行方向.

### 3.8 对偶函数闭式 / 对偶问题 / 间隙反例

- **题面信号**: 求 $q(\lambda,\nu)=\inf_x L$; 写出对偶 $\sup q$; 或构造对偶间隙 / 对偶在最优点不可微.
- **标准步骤**: 写 $L$; 对 $x$ 无约束极小 (配平方或令 $\nabla_x L=0$); 标出 $q=-\infty$ 的乘子区域 (线性项未配平). 对偶域上最大化得 $d^\star$. 弱对偶: 任取可行乘子有 $q\le p^\star$. 间隙题分开报 $p^\star$ 与 $d^\star$, 并检查 $q$ 在最优乘子处是否可微.
- **代表题**: `tut/Tut07` Q2 (闭式 $q$ + 对偶最优); `tut/Tut07` Q3 (间隙 $p^\star-d^\star=1$, $q$ 在 $0$ 不可微); `tut/Tut08` Q1(b)–(d) (QP 对偶闭式与恢复 $x^\star$).
- **不要多做的事**: 不要在 $q=-\infty$ 区域硬算驻点; 不要把弱对偶写成强对偶; 无 Slater/凸假设时不要声称 $d^\star=p^\star$.

### 3.9 Slater 验证

- **题面信号**: 「验证强对偶」/「找严格可行点」/「Slater 是否成立」; 约束为凸不等式 (+ 仿射等式).
- **标准步骤**: 确认 $f$ 凸, $g_i$ 凸, $h_j$ 仿射; 给出一点 $\bar x$ 满足 $g_i(\bar x)<0$ (全体不等式严格) 且 $h(\bar x)=0$; 写「Slater $\Rightarrow$ $d^\star=p^\star$ 且对偶可达」. 需要时附一个可行值上界 $p^\star\le f(\bar x)$.
- **代表题**: `tut/Tut08` Q1(a) (例 $\bar x=(4,2)^T$).
- **不要多做的事**: 不要用 $g_i(\bar x)\le 0$ 冒充严格可行; 不要在非凸约束上套 Slater; 不要把整段对偶求解抄进「仅验证 Slater」的空.

### 3.10 惩罚条件数 / 有限 $\rho$ 不可行

- **题面信号**: 二次惩罚 $Q_\rho=f+\frac\rho2\lVert h\rVert^2$; 问子问题 Hessian 条件数随 $\rho$ 如何变; 或「有限 $\rho$ 的无约束驻点是否可行」.
- **标准步骤**: 写出 $\nabla Q_\rho$, $\nabla^2 Q_\rho$ (含 $\rho\nabla h\nabla h^T$ 项); 读特征值比 $\kappa(\rho)$ (课件例 $\kappa=1+\rho$). 有限 $\rho$: 在可行最优点若 $\nabla f\neq 0$ 且 $h=0$, 则 $\nabla Q_\rho=\nabla f\neq 0$, 故驻点必不可行.
- **代表题**: slides p.43–45 (闭式惩罚子问题条件数; 有限 $\rho$ 够不到可行驻点).
- **不要多做的事**: 不要把该例的 $\kappa=1+\rho$ 写成一切惩罚问题的通式; 不要与 ALM「有限 $\rho$ 可配平」混为一谈; 不要开始做外层加大 $\rho$ 的完整算法表除非题目要求.

### 3.11 ALM 一步或三步

- **题面信号**: 增广 Lagrangian $L_\rho=f+\nu^Th+\frac\rho2\lVert h\rVert^2$; 固定 $\rho$, 更新 $\nu_+\leftarrow\nu+\rho h(x_+)$; 手算 1–3 步或闭式递推.
- **标准步骤**: 对当前 $\nu_k$ 精确极小 $L_\rho(\cdot,\nu_k)$ 得 $x_{k+1}$; 令 $\nu_{k+1}=\nu_k+\rho h(x_{k+1})$; 报告 $\lVert h(x_{k+1})\rVert$ (精确内层后平稳残差自动为 0). 对照: 同 $\rho$ 的纯二次惩罚可能停在不可行驻点, ALM 靠乘子继续压残差.
- **代表题**: slides p.51 (固定 $\rho=1$ 三步); `tut/Tut08` Q2 (等式 QP, $\rho=2$, 前三步与闭式递推).
- **不要多做的事**: 不要每步加大 $\rho$ (那是惩罚法); 不要声称有限步必可行; 不要把「精确绝对值惩罚」与一般 ALM 混成「总会一步结束」.

### 3.12 精确绝对值惩罚

- **题面信号**: $P_\rho=f+\rho\sum|h_j|$; 问有限 $\rho$ 是否与原约束问题同极小集; 或阈值 $\rho>\lVert\nu^\star\rVert_\infty$ / 等号是否够; 近似极小的可行性误差界.
- **标准步骤**: 假定存在 $\nu^\star$ 使 $q(\nu^\star)=f(x^\star)$; 用弱对偶 + $|(\nu^\star)^Th|\le\lVert\nu^\star\rVert_\infty\sum|h_j|$ 推出 $P_\rho$ 下界; 断言仅当 $\rho>\lVert\nu^\star\rVert_\infty$ 时全局极小集与原问题一致; 等号用一维反例说明可含不可行点; 需要时写 $\sum|h|\le\varepsilon/(\rho-\lVert\nu^\star\rVert_\infty)$.
- **代表题**: `tut/Tut08` Q3 (阈值 sharpness; 等号反例; 有限误差界).
- **不要多做的事**: 不要写 $\rho\ge\lVert\nu^\star\rVert_\infty$ 就精确; 不要与二次惩罚「$\rho\to\infty$」或 ALM「固定 $\rho$ 几何压残差」混用结论; 不要展开完整对偶求解除非题目要求.

### 3.13 Newton + Armijo / inexact Newton

- **题面信号**: 满 Newton $p=-H^{-1}g$ + Armijo 回溯记录; 或残差 $\|Hp+g\|\le\theta\|g\|$ 的 inexact Newton; 仿射变换下 Newton 不变.
- **标准步骤**: 算 $g,H,p$; 从 $\bar\alpha$ 起试 $\alpha,\eta\alpha,\ldots$, 每次检查 $f(x+\alpha p)\le f+c_A\alpha g^Tp$, 记接受/拒绝表与下一点. Inexact: 先验证角条件所需的 $\theta$ 阈值, 再套全局/局部收敛结论. 仿射题用 $F(z)=f(Az+b)$ 证明 $x_+=Az_++b$.
- **代表题**: `tut/Tut04` Q1 (Newton+Armijo 全局/满步/二次), Q3 (二次型试步表); `assignment/Assignment02` Q2 (Armijo 记录), Q3 (仿射不变), Q5 (inexact Newton).
- **不要多做的事**: 不要把回溯当成「最大可接受步长」; 不要在 $\theta$ 过大时仍称 $p$ 为下降方向; 不要把 Test1 的纯 GD 证明整段重抄.

### 3.14 Projected Newton 反例

- **题面信号**: 迭代 $\tilde x=P_C\bigl(x-H^{-1}\nabla f(x)\bigr)$ (先 Newton 再投影); 问是否下降 / 是否收敛到约束极小; 或对比「在 $C$ 上极小化局部二次模型」.
- **标准步骤**: 在给定 $x_0$ 算 $g,H$, 无约束 Newton 点, 再投影得 $\tilde x$; 比较 $f(\tilde x)$ 与 $f(x_0)$. 指出该映射一般**不是** $\arg\min_{y\in C}$ 二次模型; 正确子问题用模型 + 投影/VI. 用作业数值说明重复该错误步可卡在非最优点.
- **代表题**: `assignment/Assignment03` Q5.
- **不要多做的事**: 不要把「投影 Newton 启发式」写成课件正式算法保证; 不要省略与「模型在 $C$ 上的极小」的对比句; 不要改做普通 PGD 两步交差.

### 3.15 选做 (公告未列) — HW4 重合题型

> **选做**: Assignment 4 **不在** Test2 公告材料列表 (Slides constrained; Tut 4–8; HW2–3) 中; 与 slides C–D / Tut08 题型有重合, 时间不够可跳过. **不得**当作必考 / 必做范围.

- **题面信号**: 硬间隔 SVM ($0\notin K$, $v=P_K(0)$) / 指数等式的二次惩罚与 log-barrier / 仿射等式上 ALM 的矩阵闭式递推; 另有选做 T/F (复合保 KKT, 冗余约束破 Slater 等).
- **标准步骤**: (Q2) 判 $0\notin K$ 可行性; 用 $v=P_K(0)$ 写 $x^\star=v/\lVert v\rVert^2$ 与对偶 KKT (勿当课件通式默写). (Q3) 查 LICQ; 对固定 $\rho$ 或 $\tau$ 分析 $Q_\rho$ / $B_\tau$ 凸性与中心路径, 再讨论 $\rho\to\infty$ 或 $\tau\downarrow 0$. (Q4) 内层闭式 / 乘子仿射更新 $M\nu+c$, 讨论残差是否几何衰减与有限步可行性.
- **代表题**: `assignment/Assignment04` Q1 (选做 T/F); Q2 (SVM), Q3 (penalty/barrier), Q4 (affine ALM closed form).
- **不要多做的事**: 不要把 HW4 特有数值 (如 $v/\lVert v\rVert^2$ 类结论) 写成课件定理; 不要挤占公告范围内 Tut4–8 / HW2–3 的复习时间; 加权中位数 (HW4 Q5) 更次要, 默认跳过.

---

## 4. 代数变形手册

用来看二级结论怎么变出来, 不建议再抄进 cheatsheet.

### 4.1 投影 VI $\Rightarrow$ 非扩张

设 $p=P_C(u)$, $q=P_C(v)$. 投影刻画分别代入对方:
$$
(u-p)^T(q-p)\le 0,\qquad (v-q)^T(p-q)\le 0.
$$
两式相加得 $(u-v-(p-q))^T(q-p)\le 0$, 即
$$
\lVert p-q\rVert^2\le(u-v)^T(p-q)\le\lVert u-v\rVert\,\lVert p-q\rVert.
$$
$\lVert p-q\rVert=0$ 时结论直接成立; 否则两边除以 $\lVert p-q\rVert$, 得到
$\lVert P_C(u)-P_C(v)\rVert\le\lVert u-v\rVert$.

### 4.2 超平面 / 半空间 / 子空间投影

对超平面 $C=\{x:a^Tx=b\}$ ($a\neq 0$), 令 $z=u-ta$ 并强制 $a^Tz=b$:
$$
a^Tu-t\lVert a\rVert^2=b\quad\Rightarrow\quad t=\frac{a^Tu-b}{\lVert a\rVert^2},
$$
故
$$
P_C(u)=u-\frac{a^Tu-b}{\lVert a\rVert^2}a.
$$
半空间 $a^Tx\le b$: 若 $a^Tu\le b$ 则 $P_C(u)=u$; 否则同一闭式 (Tut05 / 与 01 半空间条同形).

对列正交子空间 $C_1=\mathrm{span}\{q_1,\ldots,q_r\}$, $Q=[q_1\ \cdots\ q_r]$, $Q^TQ=I$: 取 $z=QQ^Tu$, 则对任意 $w=Qa$ 有 $(u-z)^Tw=0$, 故 $P_{C_1}(u)=QQ^Tu$.

### 4.3 单位球投影

$C_2=\{x:\lVert x\rVert\le 1\}$. 若 $\lVert u\rVert\le 1$ 则 $u\in C_2$, 故 $P_{C_2}(u)=u$.
若 $\lVert u\rVert>1$, 取 $z=u/\lVert u\rVert$. 对任意 $\lVert v\rVert\le 1$,
$$
(u-z)^T(v-z)=\Bigl(1-\frac1{\lVert u\rVert}\Bigr)u^Tv-(\lVert u\rVert-1).
$$
因 $u^Tv\le\lVert u\rVert\,\lVert v\rVert\le\lVert u\rVert$, 第一项 $\le\lVert u\rVert-1$, 故上式 $\le 0$, 从而 $P_{C_2}(u)=u/\lVert u\rVert$.

### 4.4 单纯形投影定 $\tau$

单纯形投影的 KKT 给出 $(P_{\Delta_d}(u))_i=\max\{u_i-\tau,0\}$, 且 $\sum_i\max\{u_i-\tau,0\}=1$.
把 $u$ 降序排成 $u_{(1)}\ge\cdots\ge u_{(d)}$. 设投影后恰有 $r$ 个正坐标, 则
$$
\sum_{i=1}^r(u_{(i)}-\tau)=1\quad\Rightarrow\quad\tau=\frac{\sum_{i=1}^r u_{(i)}-1}{r},
$$
并检查 $u_{(r)}>\tau\ge u_{(r+1)}$ ($r=d$ 时略去右半边).

### 4.5 盒约束: 坐标三分与乘子

以 $D=[0,1]^d$ 为例 (一般盒 $[\ell,u]$ 的投影是逐坐标截断; 这里推 KKT 三分). 写 $g_i=-x_i$, $\tilde g_i=x_i-1$, 乘子 $\lambda_i,\mu_i\ge 0$. 平稳式:
$$
\partial_i f(x)-\lambda_i+\mu_i=0,\qquad\lambda_ix_i=0,\qquad\mu_i(x_i-1)=0.
$$
$x_i\in(0,1)\Rightarrow\lambda_i=\mu_i=0\Rightarrow\partial_i f=0$; $x_i=0\Rightarrow\mu_i=0\Rightarrow\partial_i f=\lambda_i\ge 0$; $x_i=1\Rightarrow\lambda_i=0\Rightarrow\partial_i f=-\mu_i\le 0$.
反过来取 $\lambda_i=\max\{\partial_i f,0\}$, $\mu_i=\max\{-\partial_i f,0\}$ 即得可行乘子 (端点乘子为 $|\partial_i f|$).

### 4.6 互补分支代入 $\nabla_x L=0$

互补 $\lambda_i g_i(x)=0$ 把每条不等式分成两支: $\lambda_i=0$ 或 $g_i(x)=0$.
不主动 ($g_i(x)<0$) 强制 $\lambda_i=0$, 该 $\nabla g_i$ 从平稳式消失;
主动则保留 $\lambda_i\ge 0$ 为未知数, 与 $g_i=0$ 及全部等式一起解
$$
\nabla f(x)+\sum_{i\in A}\lambda_i\nabla g_i(x)+\sum_j\nu_j\nabla h_j(x)=0.
$$
解完后回查: 宣布不主动的须 $g_i<0$, 主动乘子须 $\lambda_i\ge 0$.

### 4.7 正定二次补全平方取 $\inf$

对固定乘子, 设 $L(x)=\frac12 x^THx+c(\lambda,\nu)^Tx+\mathrm{const}$, $H\succ 0$. 配方:
$$
L(x)=\frac12\bigl(x+H^{-1}c\bigr)^TH\bigl(x+H^{-1}c\bigr)-\frac12 c^TH^{-1}c+\mathrm{const}.
$$
第一项 $\ge 0$, 在 $x=-H^{-1}c(\lambda,\nu)$ 取 $0$, 故
$$
q=\inf_x L=-\frac12 c(\lambda,\nu)^TH^{-1}c(\lambda,\nu)+\mathrm{const}.
$$

### 4.8 $H_L$ 只在切空间上检验

等式 Lagrangian 的海森
$$
H_L=\nabla^2f(x)+\sum_j\nu_j\nabla^2h_j(x)
$$
(不等式主动时再加 $\sum\lambda_i\nabla^2g_i$). 可行曲线速度满足 $\nabla h_j(x)^Ts=0$ 对一切 $j$, 即 $s\in\ker J_h(x)$.
二阶必要/充分只对这类 $s$ 看 $s^TH_Ls$ 的符号; 法向分量已被约束钉住, 不必对全空间检验.

### 4.9 惩罚海森条件数随 $\rho$ 变坏

等式二次惩罚 $Q_\rho=f+\frac\rho2\lVert h\rVert^2$. 对仿射 $h(x)=a^Tx-b$ (或线性化),
$$
\nabla^2Q_\rho=\nabla^2f+\rho\,aa^T
$$
(一般情形主导项含 $\rho\nabla h\nabla h^T$). 沿 $\nabla h$ 方向特征值多出量级 $\rho$, 而切向特征值大致不动, 故条件数随 $\rho$ 恶化 (Lec03 例: $\kappa=1+\rho$; 非万能公式).

### 4.10 ALM 内层精确 $\Rightarrow$ 乘子更新后平稳

$L_\rho(x,\nu)=f(x)+\nu^Th(x)+\frac\rho2\lVert h(x)\rVert^2$. 若 $x_+\in\arg\min_x L_\rho(x,\nu)$, 则
$$
\nabla f(x_+)+J_h(x_+)^T\bigl(\nu+\rho h(x_+)\bigr)=0.
$$
定义 $\nu_+=\nu+\rho h(x_+)$, 上式即 $\nabla f(x_+)+J_h(x_+)^T\nu_+=0$ (平稳残差自动清零; 停机看 $\lVert h(x_+)\rVert$).

### 4.11 梯度映射与 Tut06 的 $\alpha=1/L$ 下降

定义 $G_\alpha(x)=\frac1\alpha\bigl(x-P_C(x-\alpha\nabla f(x))\bigr)$, 故 $x_{k+1}=x_k-\alpha G_\alpha(x_k)$.
取 $\alpha=1/L$, $z=x_{k+1}$. 对任意 $y\in C$, 投影 VI 给出 $\nabla f(x_k)^T(z-y)\le L(x_k-z)^T(z-y)$.
再用光滑上界减凸下界, 并展开
$2(x_k-z)^T(z-y)=\lVert x_k-y\rVert^2-\lVert z-y\rVert^2-\lVert x_k-z\rVert^2$, 平方步长相消得
$$
f(x_{k+1})-f(y)\le\frac L2\bigl(\lVert x_k-y\rVert^2-\lVert x_{k+1}-y\rVert^2\bigr).
$$

### 4.12 Armijo 与 Newton 正数缩放不变

Armijo: 固定 $c_A\in(0,1)$ 与下降方向 $p$ ($\nabla f^Tp<0$), 接受 $\alpha>0$ 当且仅当
$$
f(x+\alpha p)\le f(x)+c_A\alpha\nabla f(x)^Tp.
$$
Newton 方程 $Hp=-g$. 若同时把 $H\mapsto aH$, $g\mapsto ag$ ($a>0$), 新方程 $(aH)\tilde p=-(ag)$ 与原式同解, 故 $\tilde p=p$ (即 $af+b$ 不改变满 Newton 方向).

---

## 5. 考场工具

本文是 Test2 (50 min) 的考场策略. 定理在第 0 节, 二级结论在第 1 节, 真题全文在第 6 节.

### 50 分钟策略

- 优先做闭式解 / 可枚举的计算题 (KKT 主动集, 投影闭式); 证明与长符号推导靠后.
- T/F: 先写 verdict, 再一行反例或定理名.
- 证明题: 先写清假设 (凸性, 可微, 约束资格等), 再推结论.
- 计算器用在: PGD / 投影手算, Armijo 试步表, ALM 前几步数值; 其余尽量留符号.

### 抢分骨架

卡住时先把骨架写完再补细节:

- **KKT**: 写全四条 — stationarity, primal feasibility, dual feasibility ($\lambda \ge 0$), complementarity.
- **投影**: 写成 VI (变分不等式) 形式.
- **对偶**: 写出弱对偶 $q \le p^*$.
- **ALM**: $x_+\in\arg\min_x L_\rho(\cdot,\nu)$; $\nu_+\leftarrow\nu+\rho h(x_+)$; 报告 $\lVert h(x_+)\rVert$ (精确内层后平稳残差为 0).

### 8 道限时题 (先做, 再对第 6 节)

每题约 6–8 分钟. 答案就在下一节, 不要翻别的笔记.

1. Tut07 Q1: 两个不等式的 KKT 穷举. 对答案见第 6.3 节.
2. Tut06 Q1: 从下降不等式推出 $O(1/k)$. 对答案见第 6.2 节.
3. Tut08 Q1: 写出对偶函数并求出 $d^\star$. 对答案见第 6.4 节.
4. HW3 Q4: 超平面上两步 PGD. 对答案见第 6.6 节.
5. HW3 Q3: 指出哪个 KKT 点不是局部极小. 对答案见第 6.6 节.
6. 单纯形投影: 对 $u=(1,1,1)^T$ 求 $P_{\Delta_3}(u)$. 对答案见第 6.7 节.
7. HW2: $f(t)=\sqrt{1+t^2}$, $t_0=2$ 的 Armijo 记录. 过程已在第 2.11 节, 结论 $t_1=-1/2$, $t_2=1/8$.
8. Tut08 Q2: $\rho=2$ 的 ALM 前三步. 对答案见第 6.4 节.

### 选做 (公告未列 HW4, 答案仍在第 6.8 节)

- HW4 Q2: 硬间隔 SVM, $0\notin K$ 时 $x^\star=v/\lVert v\rVert^2$.
- HW4 Q4: 仿射等式 ALM, $x^\star=(0,1,1)^T$, $\nu^\star=(0,-1)^T$.

---

## 6. 真题解答 (本文件内对照)

### 6.1 Tut05

**Q1 T/F.**
- (a) False. 单位圆盘边界 $(1,0)$, $s=(0,1)$: $\lVert x+ts\rVert^2=1+t^2>1$, 切向不是直线可行方向.
- (b) True. $u\in C\Rightarrow P_C(u)=u$, 再加非扩张.
- (c) False. $C=[-1,1]$, $f=-x^2$, $x=0$ 满足 VI 但不是极小. 充分性要 $f$ 凸.
- (d) False. $C=[0,1]$, $u=0$, $v=2$: $P(u)=0$, $P(v)=1$, 平均 $1/2$, 而 $P(1)=1$.

**Q2.** $f=\frac12((x_1-3)^2+(x_2-1)^2)$, $C=\{x_1\ge 0,x_2\ge 0,x_1+x_2\le 2\}$, $x^\star=(2,0)^T$.
- 主动集 $A=\{2,3\}$ ($g_2=-x_2$, $g_3=x_1+x_2-2$).
- 可行方向: $s_2\ge 0$ 且 $s_1+s_2\le 0$.
- $\nabla f(x^\star)=(-1,-1)^T\neq 0$. 对 $v\in C$, $\nabla f^T(v-x^\star)=-(v_1-2)-v_2\ge 0$. $f$ 强凸 $\Rightarrow$ 唯一全局极小. 梯度步 $(2+\alpha,\alpha)^T$ 立刻离开 $C$.

**Q3.** $C=\{x_1+2x_2\le 2\}$, $u=(2,2)^T$.
- $\hat z=(0,1)$ 不是投影: 取 $v=(1,1/2)$ 破坏 VI.
- 真投影 $z=(6/5,2/5)^T$, $\lVert u-z\rVert^2=16/5$.
- 展开 $\lVert u-v\rVert^2=\lVert u-z\rVert^2+\lVert v-z\rVert^2-2(u-z)^T(v-z)\ge 16/5$, 故唯一最近.

**Q4.** $d_T=(1/5,-1/10)^T$ 切向, $d_N=(1/10,1/5)^T$ 法向, 二者范数都是 $\sqrt{1/20}$.
- $P_C(u+d_T)=z+d_T$ (界取等).
- $P_C(u+d_N)=z$ (法向被压回, 界松).

### 6.2 Tut06

**Q1.** $C$ 非空闭凸, $f$ 可微凸, $\nabla f$ 为 $L$-Lipschitz, $x_{k+1}=P_C(x_k-L^{-1}\nabla f(x_k))$.
- 不动点 $\Leftrightarrow$ VI $\Leftrightarrow$ 全局极小. ($\Rightarrow$) 用凸下界; ($\Leftarrow$) 极小推出 VI, 再由投影刻画得不动点.
- 对任意 $y\in C$: $f(x_{k+1})-f(y)\le\frac L2(\lVert x_k-y\rVert^2-\lVert x_{k+1}-y\rVert^2)$.
- $y=x_k$ 得单调; $y=x^\star$ 对 $j=0,\ldots,k-1$ 求和, 再用单调性 $f(x_{j+1})\ge f(x_k)$, 得
  $$f(x_k)-f^\star\le\frac{L\lVert x_0-x^\star\rVert^2}{2k},\qquad k\ge 1.$$

**Q2.** $f=\frac12[(x_1-2)^2+2(x_2-1)^2+(x_3+1)^2]$, $x_1+x_2+x_3=1$, $x_i\ge 0$.
- 试 $x_3=0$, $x_1,x_2>0$ $\Rightarrow$ $\mu_1=\mu_2=0$, $\nu=4/3$, $\mu_3=7/3$.
- $x^\star=(2/3,1/3,0)^T$, $f^\star=11/6$. $\nabla^2 f=\mathrm{diag}(1,2,1)\succ 0$, 唯一全局极小.

**Q3.** $f=x_1+2x_2$, $h=x_1^2+x_2^2-1$.
- 圆上没有非零直线可行方向 ($x^Ts=0$ 且 $\lVert s\rVert=0$). 切空间 $\{s:x^Ts=0\}$ 非平凡.
- $\nabla h=2x\neq 0$, LICQ 成立. 驻点 $x=\pm(1,2)^T/\sqrt5$, $f=\pm\sqrt5$, $\lambda=\mp\sqrt5/2$.
- $\tilde h=h^2$ 可行集不变, 但 $\nabla\tilde h=0$ 在整个圆上. 极小处不存在乘子.

### 6.3 Tut07

**Q1.** $\min x_2-3x_1$ s.t. $g_1=x_1^2-x_2\le 0$, $g_2=x_1+x_2-2\le 0$.
- 空集: $\lambda=0$ 与平稳矛盾.
- 仅 $g_1$: $(3/2,9/4)$ 但 $g_2>0$.
- 仅 $g_2$: $\lambda_2$ 同时要等于 $3$ 和 $-1$.
- 两者: 交点 $(1,1)$ 与 $(-2,4)$; 只有 $(1,1)$ 给出 $\lambda=(4/3,1/3)\ge 0$.
- 唯一 KKT: $x^\star=(1,1)^T$, $\lambda^\star=(4/3,1/3)^T$, $f^\star=-2$. 可行域上 $f+2=(x_2-x_1^2)+(x_1-1)(x_1+2)\ge 0$.

**Q2.** $\min\frac12(x_1-2)^2+x_2$ s.t. $3-x_1-x_2\le 0$, $x_1-x_2\le 0$. 乘子 $\lambda,\mu\ge 0$.
- $q$ 有限当且仅当 $\lambda+\mu=1$, 此时 $q=2+3\lambda-\frac12(2+\lambda-\mu)^2$.
- 在 $\lambda\in[0,1]$ 上极大: $(\lambda^\star,\mu^\star)=(1/4,3/4)$, $d^\star=13/8$.
- 最优乘子处 $L$ 的极小集是 $\{(3/2,t)^T\}$. 原可行且达到 $13/8$ 的只有 $x^\star=(3/2,3/2)^T$.

**Q3.** $\min(x^2-1)^2$ s.t. $x=0$. $q(0)=0$, $q(\nu)\le-|\nu|$, $p^\star=1$, $d^\star=0$, 间隙 $1$. $q$ 在 $\nu=0$ 不可微. $L(\cdot,0)$ 的极小在 $\pm 1$, 都不可行.

### 6.4 Tut08

**Q1.** $\min\frac12 x_1^2+x_2^2$ s.t. $4-x_1-x_2\le 0$, $3-x_1\le 0$, $-x_2\le 0$.
- Slater: $\bar x=(4,2)^T$, $g<0$. $0\le p^\star\le 12$.
- $x(\lambda)=(\lambda_1+\lambda_2,\ (\lambda_1+\lambda_3)/2)^T$,
  $$q=4\lambda_1+3\lambda_2-\frac12(\lambda_1+\lambda_2)^2-\frac14(\lambda_1+\lambda_3)^2.$$
- $\lambda^\star=(2,1,0)^T$, $d^\star=11/2$, $x^\star=(3,1)^T$ 唯一.

**Q2.** $\min\frac12(x_1-3)^2+(x_2-3)^2$ s.t. $x_1+x_2=3$, $\rho=2$, $\nu_0=0$.
- KKT: $x^\star=(1,2)^T$, $\nu^\star=2$, $p^\star=3$.
- $x_{k+1}=\bigl((6-\nu_k)/4,\ (18-\nu_k)/8\bigr)^T$, $h=(3/8)(2-\nu_k)$, $\nu_{k+1}=(\nu_k+6)/4$.
- 前三步 $(\nu,h)$: $(3/2,3/4)$, $(15/8,3/16)$, $(63/32,3/64)$.
- 闭式: $\nu_k=2(1-4^{-k})$, $h(x_k)=3\cdot 4^{-k}$ ($k\ge 1$). 有限步不可行, 残差乘 $1/4$.

**Q3.** $\rho>\lVert\nu^\star\rVert_\infty$ 时绝对值惩罚精确. $\rho$ 取等号不够: $f(t)=-t$, $h=t$, $\nu^\star=1$, $P_1$ 极小集 $[0,\infty)$.

### 6.5 Tut04 / HW2

**HW2 Q1.**
- (a) True: $a>0$ 时 $af+b$ 不改 Newton 方向.
- (b) True: 精确线搜索 $\alpha^\star>0$ $\Rightarrow$ $\nabla f(x+\alpha^\star p)^Tp=0$.
- (c) False: 方向换成 $sp$ 后候选步长集不随 $s$ 缩放. 反例 $f=\frac12 t^2$, $x=1$, $p=-1$, $s=1/2$, $\bar\alpha=1$, $c_A=1/4$: 原方向落到 $0$, 新方向落到 $1/2$.
- (d) False: 步长 $\alpha_k=1/(k+1)^2$ 可以每步满足 Armijo, 但梯度不必 $\to 0$.
- (e) True: $f''>0$ 且处处一步满 Newton 到达极小 $\Rightarrow$ $f'''=0$.

**HW2 Q2.** $f=\sqrt{1+t^2}$, $t_+=-t^3$, $t^\star=0$. $t_0=2$, $p=-10$: $\alpha=1,-8$ 拒; $\alpha=1/2,-3$ 拒; $\alpha=1/4$ 接受, $t_1=-1/2$. 下一步 $p=5/8$, 满步接受, $t_2=1/8$. $|t_0|<1$ 阶 $3$; $|t_0|>1$ 发散. 试探表在第 2.11 节.

**HW2 Q4 角条件.** $-\,g^Tp\ge a\lVert g\rVert\lVert p\rVert$, $\lVert p\rVert\ge b\lVert g\rVert$. 回溯下界
$$\delta=\min\Bigl\{\bar\alpha b,\ \frac{2\eta(1-c_A)a}{L}\Bigr\},$$
充分下降常数 $C=c_A a\delta$. 强凸时间隙 $\le\lVert g\rVert^2/(2\mu)$, 几何率 $q=1-\mu C$ (按作业里的改写即可). 精确线搜索不差于回溯接受步, 同一 $C$.

**HW2 Q5.** $f=\frac12 x_1^2+2x_2^2$, $x=(1,1/4)^T$, $r=(5/4,1/4)^T$.
- $\nabla f=(1,1)^T$, $p=(1/4,-3/16)^T$.
- $\lVert r\rVert=\sqrt{26}/4<\sqrt2=\lVert\nabla f\rVert$, 但 $g^Tp=1/16>0$, **不是下降方向**.
- 定理要求 $\theta<\mu/L$ 才有角条件; 仅 $\lVert r\rVert<\lVert g\rVert$ 不够. 此时可取
  $$a=\frac{\mu/L-\theta}{1+\theta},\qquad b=\frac{1-\theta}{L}.$$

### 6.6 HW3

**Q1.**
- (a) True: $A\subseteq B$ 闭凸 $\Rightarrow$ $P_A\circ P_B=P_A$.
- (b) True: 射线 $z+t(u-z)$, $t\ge 0$, 投影仍是 $z$.
- (c) False: $\min x^2$ s.t. $x\le 0$, 在 $0$ 处 $\lambda=0$ 但仍主动.
- (d) True: 固定 KKT 点处 LICQ $\Rightarrow$ 乘子唯一.
- (e) False: $\min -x$ s.t. $x\le 0$ 的 KKT 点 $x=0$, $\lambda=1$; 换成 $x^3\le 0$ 后边界梯度为 $0$, 平稳式变成 $-1=0$.

**Q2.** $C=[0,1]^2$, $\nabla f=(2x_1+x_2-3,\ x_1+2x_2+1)^T$, Hessian $\begin{pmatrix}2&1\\1&2\end{pmatrix}\succ 0$.
- 无约束驻点 $(7/3,-5/3)\notin C$. 唯一全局极小 $x^\star=(1,0)^T$, $f=-2$.
- 唯一 KKT 乘子 $\mu=(0,1,2,0)$ (主动的是 $x_1\le 1$ 与 $-x_2\le 0$).
- 一般盒: 内部 $\partial_i f=0$, 下端 $\partial_i f\ge 0$, 上端 $\partial_i f\le 0$, 与界约束 KKT 等价.

**Q3.** $h_1=x_1^2+x_2^2-2$, $h_2=x_3-x_1$. 可行集是紧圆, 处处 LICQ.
- 无不等式时全局极小值 $2$, 在 $(0,\pm\sqrt2,0)^T$. 另两个驻点 $x_1=\pm\sqrt2$, $x_2=0$ 处 $f=20/3$.
- 再加上 $x_1\ge 1$, $x_2\ge 0$: KKT 点为 $(1,1,1)^T$ ($\lambda=(3,0)$, $\nu=(-1,0)$) 与 $(\sqrt2,0,\sqrt2)^T$ ($\lambda=(0,0)$, $\nu=(-10/9,0)$).
- 弧上 $f$ 随 $x_1^2$ 递增. 全局极小是 $(1,1,1)$, 值 $6$. $(\sqrt2,0,\sqrt2)$ 是弧上最大值, **不是局部极小**.

**Q4.** $C=\{x_1+x_2=1\}$, $f=2x_1^2-\frac12 x_2^2$, Hessian $\mathrm{diag}(4,-1)$ 不定. 限制到 $C$ 后 $\psi''=3>0$, 唯一极小 $x^\star=(-1/3,4/3)^T$, $f^\star=-2/3$.
$$P_C(u)=u-\frac{u_1+u_2-1}{2}\begin{pmatrix}1\\1\end{pmatrix}.$$
$\alpha=1/2$, $x_0=(0,1)^T$, $f=-1/2$.
- $x_1=(-1/4,5/4)^T$, $f=-21/32$.
- $x_2=(-5/16,21/16)^T$, $f=-341/512$.
- 非凸速率: $\min_{k<N}\lVert G_\alpha\rVert^2\le B/N$, $B=(F(x_0)-\inf F)/(\alpha(1-\alpha L/2))$, 要求 $0<\alpha<2/L$.

**Q5.** $C=\{x_1\le 1,x_2\le 2\}$, $x_0=(0,0)^T$, $\nabla f(x_0)=(-10,-6)^T$.
- 捷径 $\tilde x_1=P_C(x_0-H^{-1}\nabla f)=(1,1)^T$, $f=2$.
- 模型在 $C$ 上的真极小 $x_1=(1,2)^T$, $f=1$, 这才是 $f$ 在 $C$ 上的全局极小.
- 从 $(1,1)$ 重复 $P_C(x-H^{-1}\nabla f)$ 停在 $(1,1)$, 不到极小.

### 6.7 课件上要能手算的三例

**单纯形.** $u=(1,1,1)^T$, $d=3$. 降序后全是 $1$, 试 $r=3$: $\tau=(3-1)/3=2/3$, 且 $1>2/3$. 故
$$P_{\Delta_3}(u)=\Bigl(\frac13,\frac13,\frac13\Bigr)^T.$$

**圆上线性函数 (slides p.21).** $\min x_1+x_2$ s.t. $x_1^2+x_2^2=2$. 驻点 $(1,1)^T$ ($\nu=-1/2$, $f=2$) 与 $(-1,-1)^T$ ($\nu=1/2$, $f=-2$). 全局极小是 $(-1,-1)^T$. 切空间上再用 $s^THs$ 区分局部极小与极大.

**预算 / ALM 三步 (slides, $\rho=1$).** 与第 2.8 节同一张表: $x$ 依次 $(1,0)$, $(1/2,0)$, $(1/4,0)$; $\nu$ 依次 $1$, $3/2$, $7/4$; 违反量 $1$, $1/2$, $1/4$. 同 $\rho$ 的纯二次惩罚停在违反量 $1$.

### 6.8 选做 HW4 (公告未列入)

**Q1 判定.** (a) True, $\phi'>0$ 时 KKT 点集不变, 乘子除以 $\phi'$. (b) False, 恒 $0$ 不等式毁掉 Slater. (c) False, 见第 6.3 节 Q3. (d) True, $h(z)=0$ 且 $z$ 极小化 $L_\rho$ $\Rightarrow$ 全局原极小. (e) False, 障碍路径极限可以落在内部, 没有主动不等式.

**Q2 SVM.** $K=\mathrm{conv}\{b_i\}$, $v=P_K(0)$. 可行 $\Leftrightarrow$ $0\notin K$. 此时 $x^\star=v/\lVert v\rVert^2$ 唯一极小, $p^\star=1/(2\lVert v\rVert^2)$. 若 $B\alpha=v$, $1^T\alpha=1$, $\alpha\ge 0$, 则 $\lambda^\star=\alpha/\lVert v\rVert^2$ 对偶最优.

**Q4 ALM.** $x^\star=(0,1,1)^T$, $\nu^\star=(0,-1)^T$, $p^\star=1$. $\rho=1$ 时
$$x^{(k+1)}=(I+A^TA)^{-1}A^T(b-\nu^{(k)}),\qquad \nu^{(k+1)}=M\nu^{(k)}+c,$$
$$M=\begin{pmatrix}3/8&-1/8\\-1/8&3/8\end{pmatrix},\qquad c=\begin{pmatrix}-1/8\\-5/8\end{pmatrix}.$$

