# 题集 — Lec04 Nonsmooth

> 对齐: `Lec/Lec04 nonsmooth slides 讲义.md` (slides 24 页).
> 含: (1) 练习题 (课件例 + Tut09 + Tut10 的题面与思路) (2) 课件证明 (slides 内可证结论的多行分步证明).
> 来源标注: 课件页 → `Lec04 p.{n}`; Tutorial → `Tut09 Q{k}` / `Tut10 Q{k}`.
> 更新: 2026-11-20 (新建).

---

## 练习题

### 1. $\lvert t\rvert$ 的次微分 (课件例)

- **题目**: 对 $F(t)=\lvert t\rvert$, 求每个 $t$ 的 $\partial F(t)$.
- **思路**: 按定义 $F(v)\ge F(t)+s(v-t)$ 对一切 $v$ 验证. $t>0$ 时取 $v=t\pm\varepsilon$ 夹出 $s=1$; $t<0$ 对称; $t=0$ 时取 $v=\pm1$ 得 $s\in[-1,1]$.
- **答案**: $\{1\}$ ($t>0$), $[-1,1]$ ($t=0$), $\{-1\}$ ($t<0$).
- **来源**: `Lec04 p.5` (讲义 §2.2) → **[scope: Lec04]**

### 2. $\ell_1$ 范数的次微分 (课件例)

- **题目**: 写出 $\lVert x\rVert_1=\sum_j\lvert x_j\rvert$ 的次微分, 并求 $x=(2,0,-1)^T$ 处的 $\partial\lVert x\rVert_1$.
- **思路**: 逐坐标用一维结果 ($x_j\neq0$ 取 $\mathrm{sign}(x_j)$; $x_j=0$ 取 $[-1,1]$), 再拼起来. 逐坐标变化可证反向: 只让第 $j$ 个坐标动, 定义式即给出一维包含.
- **答案**: 坐标条件如上; 在 $(2,0,-1)^T$ 处是 $\{(1,t,-1)^T: t\in[-1,1]\}$.
- **来源**: `Lec04 p.7` (讲义 §2.4) → **[scope: Lec04]**

### 3. 一维 hinge loss (课件例)

- **题目**: $\ell(x)=\max\{0,1-x\}$, 求 $\partial\ell(x)$; 再解 $\min_x\frac12x^2+2\ell(x)$.
- **思路**: $x<1$ 时 $\ell=1-x$, $x>1$ 时 $\ell=0$; $x=1$ 处取 $v>1$ 得 $s\le0$, 取 $v<1$ 得 $s\ge-1$. 复合目标用 $0\in\partial F$: $x>1$ 不可能, $x<1$ 的驻点 $x=2$ 不在区域, $x=1$ 处 $1+2[-1,0]=[-1,1]\ni0$.
- **答案**: $\partial\ell=\{ -1\}$ ($x<1$), $[-1,0]$ ($x=1$), $\{0\}$ ($x>1$); 极小 $x^\star=1$.
- **来源**: `Lec04 p.8` (讲义 §2.5) → **[scope: Lec04]**

### 4. Lasso 的最优性条件与一维手算 (课件)

- **题目**: 写出 Lasso 的 KKT 型最优性条件; 对 $n=2$, $A=(1,1)^T$, $y=(1,3)^T$ 求 $x^\star(\lambda)$, 并给出「解全为零」的 $\lambda$ 阈值.
- **思路**: $0\in\nabla f+\lambda\partial\lVert\cdot\rVert_1$ 按坐标拆开. 一维时 $\nabla f(x)=x-2$: 零解条件 $\lvert\nabla f(0)\rvert\le\lambda$, 即 $\lambda\ge2$; $0<\lambda<2$ 时 $x^\star=2-\lambda>0$ 满足 $\nabla f=-\lambda\,\mathrm{sign}(x^\star)$.
- **答案**: 条件 $\nabla_jf(x^\star)=-\lambda\,\mathrm{sign}(x^\star_j)$ ($x^\star_j\neq0$), $\lvert\nabla_jf(x^\star)\rvert\le\lambda$ ($x^\star_j=0$); 本例 $\lambda\ge2$ 时 $x^\star=0$, $0<\lambda<2$ 时 $x^\star=2-\lambda$; $\lambda=1$ 时 $x^\star=1$, $F=2$. 通用阈值 $\lambda\ge\frac1n\lVert A^Ty\rVert_\infty$.
- **来源**: `Lec04 p.9` (讲义 §3.2) → **[scope: Lec04]**

### 5. 次梯度法在 $\lvert t\rvert$ 上的常步长循环 (课件例)

- **题目**: 对 $F(t)=\lvert t\rvert$ 跑 $t_{k+1}=t_k-\alpha\,\mathrm{sign}(t_k)$. (a) $\alpha=0.5$, $t_0=0.2$; (b) $\alpha=0.2$, $t_0=0.1$. 证明迭代不收敛.
- **思路**: 直接迭代得 (a) $0.2\to-0.3\to0.2\to\cdots$; (b) $0.1\to-0.1\to0.1\to\cdots$. 一般地, 若 $\lvert t_k\rvert<\alpha$ 则 $\lvert t_{k+1}\rvert=\alpha-\lvert t_k\rvert$, 于是 $\lvert t_{k+2}\rvert=\lvert t_k\rvert$: 进入区间后必为二周期; 每个 $a\in(0,\alpha)$ 给出循环 $\{a,-(\alpha-a)\}$. 目标值只在两个数之间切换.
- **答案**: 两个序列都只循环; 减小常步长只减小振幅 (从 $0.2\leftrightarrow0.3$ 到 $0.1\leftrightarrow0.1$), 不能使迭代收敛. 从 $0.8$ 出发时循环是 $0.3\leftrightarrow-0.2$.
- **来源**: `Lec04 p.11` (讲义 §4.2) → **[scope: Lec04]**

### 6. 次梯度法的收敛界与步长 (课件定理 + 推论)

- **题目**: 设 $F$ 凸, $\lVert x_0-x^\star\rVert\le R$, $\lVert s_j\rVert\le G$. 证 $F(x_k^{\text{best}})-F(x^\star)\le\frac{R^2+G^2\sum\alpha_j^2}{2\sum\alpha_j}$; 取 $\alpha_j=R/(G\sqrt k)$ 导出 $RG/\sqrt k$.
- **思路**: 展开 $\lVert x_{j+1}-x^\star\rVert^2$, 用次梯度不等式把 $-2\alpha_js_j^T(x_j-x^\star)$ 换成 $-2\alpha_j(F(x_j)-F(x^\star))$, 再望远镜求和; 用正权重平均放大成最小项. 代入常步长算两个和.
- **答案**: 见讲义 §4.3–4.4; 推论给出 $O(1/\sqrt k)$, 且常步长类中该 $\alpha$ 使界最小.
- **来源**: `Lec04 p.12` (讲义 §4.3–4.4) → **[scope: Lec04]**

### 7. PPA 与次梯度法在 $\lvert t\rvert$ 上 (课件例)

- **题目**: 同一 $\alpha=0.5$, 从 $t_0=0.8$ 出发, 比较 PPA 与次梯度法.
- **思路**: PPA 的更新是 $\mathrm{sign}(t_k)\max\{\lvert t_k\rvert-\alpha,0\}$ (由软阈值型公式). 次梯度法照 §5 的循环.
- **答案**: PPA: $0.8\to0.3\to0\to0$ (两步到零); 次梯度: 持续在 $0.3\leftrightarrow-0.2$ 间跳, 目标值 $0.2$ 与 $0.3$ 来回.
- **来源**: `Lec04 p.16` (讲义 §6.2) → **[scope: Lec04]**

### 8. 为什么 PPA 解不了 Lasso (课件例)

- **题目**: 对 $F(u)=\frac1{2n}\lVert Au-y\rVert^2+\lambda\lVert u\rVert_1$, 说明 $\operatorname{prox}_{\alpha F}(x_k)$ 一般没有闭式.
- **思路**: 写出子问题最优性条件 $\frac1nA^T(Au-y)+\lambda\partial\lVert u\rVert_1+\frac1\alpha(u-x_k)\ni0$. 若 $A^TA$ 有非零非对角元, 每个坐标方程都含别的坐标, 不能逐坐标解; 逐坐标软阈值只在 $A^TA$ 对角时成立.
- **答案**: 一般无闭式, 每步仍是一个非光滑问题; 这引出 $F=f+r$ 的拆分.
- **来源**: `Lec04 p.17` (讲义 §6.3) → **[scope: Lec04]**

### 9. 软阈值手算与 ISTA 一步 (课件定理)

- **题目**: (a) 取 $\lambda=1$, $\alpha=0.5$, 求 $\operatorname{prox}_{\alpha\lambda\lvert\cdot\rvert}(z)$ 在 $z=2,-0.3,0.4$ 的值. (b) 写出 Lasso 的 ISTA 更新, 并用题 4 的 $A=(1,1)^T$, $y=(1,3)^T$, $\lambda=1$, $\alpha=0.5$ 从 $x_0=0$ 做一步.
- **思路**: (a) 阈值 $\tau=\alpha\lambda=0.5$, 用 $\mathrm{sign}(z)\max\{\lvert z\rvert-\tau,0\}$. (b) 更新 $x^+=S_{\alpha\lambda}\bigl(x-\frac\alpha nA^T(Ax-y)\bigr)$; 从 $x_0=0$ 出发, 梯度步给 $\alpha A^Ty/n=0.5\cdot2=1$, 再做阈值.
- **答案**: (a) $1.5$, $0$, $0$. (b) $x_1=S_{0.5}(1)=0.5$; 与题 4 的解析解 $x^\star=2-\lambda=1$ 方向一致, 一步只走到 $0.5$.
- **来源**: `Lec04 p.20` (讲义 §5.4, §8.1) → **[scope: Lec04]**

### 10. 邻近梯度的停机判据 (课件命题)

- **题目**: 对 $F=f+r$ 与 $\alpha>0$, 证明 $x=\operatorname{prox}_{\alpha r}(x-\alpha\nabla f(x))$ $\iff$ $x\in\arg\min F$; 由此说明 $\varepsilon=0$ 的停机返回的是全局极小.
- **思路**: 用邻近刻画: 固定点 $\iff -\nabla f(x)\in\partial r(x)$; 再用和规则与 $0\in\partial F(x)$. 停机条件 $\lVert x_k-u_k\rVert/\alpha\le\varepsilon$ 就是 $\lVert G_\alpha(x_k)\rVert\le\varepsilon$.
- **答案**: 见讲义 §9.2; $\varepsilon=0$ 时停机点满足 $0\in\partial F(x_k)$, 由凸性即全局极小.
- **来源**: `Lec04 p.22` (讲义 §9.2) → **[scope: Lec04]**

### 11. Tut09 Q1 — 绝对值损失的线性回归

- **题目**: 用直线 $y=b+wt$ 拟合 $(-1,0),(0,4),(1,2)$. 写出平均绝对损失 $F(b,w)$, 求全部平稳点 $0\in\partial F(b,w)$, 给出最优直线与损失.
- **思路**:
  1. $3F=\lvert b-w\rvert+\lvert b-4\rvert+\lvert b+w-2\rvert$; 凸 (绝对值的仿射复合之和).
  2. 固定 $w$, 对 $b$ 的分段点是 $b=w$, $b=4$, $b=2-w$, 即参数平面上三条直线. 每段斜率是三个 $\pm1$ 之和 (奇数), 不能为 $0$, 所以平稳点必落在三条线上.
  3. 在 $w=b$ 或 $w=2-b$ 上, 代入得 $3F=2\lvert b-1\rvert+\lvert b-4\rvert$, 在 $b=1$ 取唯一极小 $F=1$.
  4. 在 $b=4$ 上, $3F=\lvert w+2\rvert+\lvert w-4\rvert$, 最小值 $F=2$ 在 $w\in[-2,4]$ 取到.
  5. 比较: $(1,1)$ 唯一全局极小, 也唯一平稳.
- **答案**: $F(b,w)=\frac13(\lvert b-w\rvert+\lvert b-4\rvert+\lvert b+w-2\rvert)$; 唯一平稳点 $(b,w)=(1,1)$; 最优直线 $y=1+t$, 平均绝对损失 $1$.
- **来源**: `Tut09 Q1` (见 `tut/Tut09 sol.pdf`) → **[scope: Lec04]**

### 12. Tut09 Q2 — 邻近极小点的存在唯一

- **题目**: $r:\mathbb{R}^d\to\mathbb{R}$ 凸, $z\in\mathbb{R}^d$, $\alpha>0$, $P(x)=r(x)+\frac1{2\alpha}\lVert x-z\rVert^2$. (a) 用 $z$ 处的次梯度证 $m=\inf P$ 有限. (b) 证 $P(\frac{u+v}2)\le\frac{P(u)+P(v)}2-\frac{\lVert u-v\rVert^2}{8\alpha}$, 并证 $P(u_n)\le m+1/n$ 的序列是 Cauchy. (c) 证极限达到 $m$, 并证唯一.
- **思路**:
  1. (a) 取 $s\in\partial r(z)$, 配方: $P(x)\ge r(z)-\frac\alpha2\lVert s\rVert^2+\frac1{2\alpha}\lVert x-z+\alpha s\rVert^2\ge r(z)-\frac\alpha2\lVert s\rVert^2$; 又 $m\le P(z)=r(z)$.
  2. (b) 用恒等式 $\lVert\frac{u+v}2-z\rVert^2=\frac{\lVert u-z\rVert^2+\lVert v-z\rVert^2}2-\frac{\lVert u-v\rVert^2}4$ 加 $r$ 的凸性.
  3. (b) 由 $P(\text{中点})\ge m$ 得 $\lVert u_n-u_\ell\rVert^2\le8\alpha\bigl(\frac{P(u_n)+P(u_\ell)}2-m\bigr)\le4\alpha(\frac1n+\frac1\ell)$.
  4. (c) 完备性给 $u_n\to\bar u$; 取 $\bar s\in\partial r(\bar u)$, 次梯度不等式使 $P(u_n)$ 的下界趋于 $P(\bar u)$, 夹出 $P(\bar u)=m$. 若 $u,v$ 都达 $m$, (b) 给 $m\le m-\frac{\lVert u-v\rVert^2}{8\alpha}$, 故 $u=v$.
- **答案**: 三步结论均成立; 这条就是 slides p.13 定理的完整证明.
- **来源**: `Tut09 Q2` → **[scope: Lec04]**

### 13. Tut09 Q3 — 步长阶与界的锐性

- **题目**: 给定 $F$ 凸, $\lVert x_0-x^\star\rVert\le R$, $\lVert s_j\rVert\le G$, 界为 $B_k=\frac{R^2+G^2\sum_{j<k}\alpha_j^2}{2\sum_{j<k}\alpha_j}$. (a) $\alpha_j=\Theta(\sqrt{j+1})$ 时求各和的阶与 $B_k$, 问是否保证收敛. (b) $F(t)=\max\{0,\lvert t\rvert-1/4\}$, $x_0=1/2$, $\alpha_j=\sqrt{j+1}$, 证最好间隙恒为 $1/4$. (c) $\alpha_j=\Theta(1/\sqrt{j+1})$ 时得到什么速率.
- **思路**:
  1. (a) $\sum_{j<k}\sqrt{j+1}=\Theta(k^{3/2})$, $\sum(j+1)=\Theta(k^2)$, 故 $B_k=\Theta(\sqrt k)$, 界发散, 不保证收敛 (但最好点含 $x_0$, 间隙仍 $\le F(x_0)-F^\star$).
  2. (b) $F$ 的最小值为 $0$, 在 $[-1/4,1/4]$ 取到; 区间外次梯度唯一, 为 $\mathrm{sign}(t)$. $x_1=1/2-1=-1/2$. 归纳证 $\frac12\le\lvert x_j\rvert<\alpha_j$: 每步跨过零, $\lvert x_{j+1}\rvert=\alpha_j-\lvert x_j\rvert$, $\lvert x_{j+2}\rvert=\lvert x_j\rvert+\alpha_{j+1}-\alpha_j\ge\frac12$, 且 $<\alpha_{j+2}$. 所以 $F(x_j)\ge1/4$, 而 $F(x_0)=1/4$.
  3. (c) $\sum_{j<k}\alpha_j=\Theta(\sqrt k)$, $\sum_{j<k}\alpha_j^2=\Theta(\log k)$, 故 $B_k=\Theta(\log k/\sqrt k)$.
- **答案**: (a) $\Theta(k^{3/2})$, $\Theta(k^2)$, $B_k=\Theta(\sqrt k)$, 不保证收敛; (b) 最好间隙 $=1/4$ 对所有 $k$; (c) $O(\log k/\sqrt k)$.
- **来源**: `Tut09 Q3` → **[scope: Lec04]**

### 14. Tut10 Q1 — 分段线性函数的邻近算子与 PPA

- **题目**: $r(t)=\max\{-2t,t\}$. (a) 用邻近点条件导出 $\operatorname{prox}_{\alpha r}(z)$. (b) 用 $t_0=-5$, $\alpha=1$ 跑 PPA, 算 $t_1,t_2,t_3$, 指出第一个极小点.
- **思路**:
  1. $\partial r(u)=\{-2\}$ ($u<0$), $[-2,1]$ ($u=0$), $\{1\}$ ($u>0$).
  2. 逐情形解 $u=z-\alpha s$ 并要求 $s$ 属于该情形的次微分: $u<0$ 时 $u=z+2\alpha$ (需 $z<-2\alpha$); $u>0$ 时 $u=z-\alpha$ (需 $z>\alpha$); $u=0$ 时需 $-2\alpha\le z\le\alpha$.
  3. (b) 逐步查表: $-5<-2\Rightarrow t_1=-3$; $-3<-2\Rightarrow t_2=-1$; $-1\in[-2,1]\Rightarrow t_3=0$.
- **答案**: (a) $\operatorname{prox}_{\alpha r}(z)=z+2\alpha$ ($z<-2\alpha$), $0$ ($-2\alpha\le z\le\alpha$), $z-\alpha$ ($z>\alpha$). (b) $t_1=-3$, $t_2=-1$, $t_3=0$; 第一个极小点是 $t_3$.
- **来源**: `Tut10 Q1` (见 `tut/Tut10 sol.pdf`) → **[scope: Lec04]**

### 15. Tut10 Q2 — 两步 ISTA 与不动点

- **题目**: $F(x)=f(x)+\lVert x\rVert_1$ 于 $\mathbb{R}^2$, $f(x)=\frac32x_1^2-x_1x_2+\frac32x_2^2-4x_2$, 取 $\alpha=1/4$. (a) 从 $x^{(0)}=(-2,0)^T$ 算前两步 ISTA. (b) 找形如 $(0,a)^T$ 的邻近梯度不动点, 并说明它是唯一极小.
- **思路**:
  1. $\nabla f=(3x_1-x_2,\,-x_1+3x_2-4)$, $\nabla^2f=\begin{pmatrix}3&-1\\-1&3\end{pmatrix}$ 特征值 $2,4$: 强凸且 $4$-光滑, 所以 $\alpha=1/4=1/L$ 合法.
  2. 更新 $x^+=S_{1/4}\bigl(x-\frac14\nabla f(x)\bigr)$.
  3. 第一步: $\nabla f(-2,0)=(-6,-2)$, $x-\frac14\nabla f=(-1/2,1/2)$, 软阈值得 $(-1/4,1/4)$.
  4. 第二步: $\nabla f(-1/4,1/4)=(-1,-3)$, $x-\frac14\nabla f=(0,1)$, 软阈值得 $(0,3/4)$.
  5. (b) 在 $(0,a)$ 处阈值前向量是 $(a/4,\,1+a/4)$. 第一坐标要过阈值后为 $0$ 需 $\lvert a\rvert\le1$; 该区间内第二坐标 $>1/4$, 更新为 $3/4+a/4$. 不动点方程 $a=3/4+a/4$ 给 $a=1$, 满足 $\lvert a\rvert\le1$.
- **答案**: (a) $(-1/4,1/4)^T$, 再 $(0,3/4)^T$. (b) $(0,1)^T$ 是不动点, 由 §9.2 是全局极小; $f$ 强凸 + $\ell_1$ 凸给唯一性.
- **来源**: `Tut10 Q2` → **[scope: Lec04]**

### 16. Tut10 Q3 — 邻近梯度线性收敛的两步论证

- **题目**: $f$ 为 $\mu$-强凸且 $L$-光滑, $r$ 凸, $F=f+r$, $x^\star$ 极小, $\alpha=1/L$, $x^+$ 是从 $x$ 的一步. (a) 证对一切 $y$, $F(x^+)\le F(y)+\frac{L-\mu}2\lVert y-x\rVert^2$. (b) 取 $y=(1-\theta)x+\theta x^\star$, $\theta=\mu/L$, 证 $F(x^+)-F(x^\star)\le(1-\mu/L)(F(x)-F(x^\star))$, 并写出 $k$ 步界.
- **思路**:
  1. (a) $F(x^+)\le Q_{1/L}(x^+;x)\le Q_{1/L}(y;x)$; 用强凸的一阶下界把 $f(x)+\nabla f(x)^T(y-x)$ 换成 $f(y)-\frac\mu2\lVert y-x\rVert^2$.
  2. (b) $F$ 是 $\mu$-强凸, 故 $F(y)\le(1-\theta)F(x)+\theta F(x^\star)-\frac{\mu\theta(1-\theta)}2\lVert x-x^\star\rVert^2$; 又 $\lVert y-x\rVert^2=\theta^2\lVert x-x^\star\rVert^2$.
  3. 距离项系数 $\frac{(L-\mu)\theta^2-\mu\theta(1-\theta)}2=\frac{\theta(L\theta-\mu)}2=0$ (因 $\theta=\mu/L$).
  4. 迭代 $k$ 次.
- **答案**: (a)(b) 均成立; $F(x^{(k)})-F(x^\star)\le(1-\mu/L)^k(F(x^{(0)})-F(x^\star))$.
- **来源**: `Tut10 Q3` → **[scope: Lec04]**

---

## 课件证明

### P1. 次微分非空, 凸, 紧 (Lec04 p.4)

- **陈述**: $F:\mathbb{R}^d\to\mathbb{R}$ 凸. 则每个 $u$ 处 $\partial F(u)$ 非空, 凸, 紧; $F$ 在 $u$ 可微时 $\partial F(u)=\{\nabla F(u)\}$.
- **证明**:
  1. 非空. $\mathrm{epi}\,F$ 凸且有非空内部. 支撑超平面给非零 $(a,\beta)$ 使 $a^Tx+\beta t\ge a^Tu+\beta F(u)$ 在 $\mathrm{epi}\,F$ 上成立.
  2. $\beta\ge0$ ($t$ 可任意大); 若 $\beta=0$ 则 $a^T(x-u)\ge0$ 对一切 $x$, 取 $x=u-a$ 得 $-\lVert a\rVert^2\ge0$, 故 $a=0$, 矛盾. 所以 $\beta>0$.
  3. 除以 $\beta$, 令 $s=-a/\beta$, 取 $t=F(v)$ (注意 $(v,F(v))\in\mathrm{epi}\,F$), 得 $F(v)\ge F(u)+s^T(v-u)$.
  4. 凸. $\partial F(u)=\bigcap_v\{s: s^T(v-u)\le F(v)-F(u)\}$ 是闭半空间之交.
  5. 有界. $F$ 局部有界: 取 $\rho>0$, $M$ 使 $\lVert e\rVert=1$ 时 $F(u+\rho e)\le M$. 对 $s\in\partial F(u)$, 分别取 $v=u\pm\rho e$ 得 $\lvert s^Te\rvert\le\frac{M-F(u)}{\rho}$, 故 $\lVert s\rVert\le\frac{M-F(u)}{\rho}$.
  6. 可微时. $\nabla F(u)\in\partial F(u)$ 是凸性的一阶刻画; 若 $s\in\partial F(u)$, 则对任意 $h$ 与 $t>0$, 展开后除以 $t$ 令 $t\downarrow0$ 得 $\nabla F(u)^Th\ge s^Th$, 换 $h\to-h$ 得等号, 故 $s=\nabla F(u)$.
- **来源**: `Lec04 p.4` / 讲义 §2.1

### P2. 次微分的和规则与正数倍 (Lec04 p.6)

- **陈述**: $f,r$ 凸, $f$ 可微 $\Rightarrow$ $\partial(f+r)(x)=\nabla f(x)+\partial r(x)$; $\lambda>0$ $\Rightarrow$ $\partial(\lambda r)=\lambda\partial r$.
- **证明**:
  1. $\supseteq$: $f$ 与 $r$ 的次梯度不等式相加.
  2. $\subseteq$: 设 $w\in\partial(f+r)(x)$, 记 $g(v)=f(v)-f(x)-\nabla f(x)^T(v-x)$, 则 $g$ 凸, $g\ge0$, $g(x)=0$, $\nabla g(x)=0$, 且 $g(v)+r(v)\ge r(x)+(w-\nabla f(x))^T(v-x)$.
  3. 取 $v_t=x+t(v-x)$, 用 $r$ 的凸性得 $r(v)-r(x)\ge(w-\nabla f(x))^T(v-x)-g(v_t)/t$.
  4. $g(v_t)=o(t)$ (因 $g(x)=0$, $\nabla g(x)=0$), 令 $t\downarrow0$ 得 $w-\nabla f(x)\in\partial r(x)$.
  5. 正数倍: $s\in\partial(\lambda r)(x)$ $\iff$ $r(v)\ge r(x)+(s/\lambda)^T(v-x)$ $\iff$ $s/\lambda\in\partial r(x)$.
- **来源**: `Lec04 p.6` / 讲义 §2.3

### P3. $\ell_1$ 范数的次微分 (Lec04 p.7)

- **陈述**: $s\in\partial\lVert x\rVert_1$ $\iff$ 每个 $j$ 有 $s_j\in\partial\lvert x_j\rvert$.
- **证明**:
  1. ($\Leftarrow$) 对每个 $j$ 用一维不等式, 求和: $\lVert v\rVert_1\ge\lVert x\rVert_1+s^T(v-x)$.
  2. ($\Rightarrow$) 固定 $j$, 取 $v$ 只改第 $j$ 个坐标. 则 $\lVert v\rVert_1=\lVert x\rVert_1-\lvert x_j\rvert+\lvert v_j\rvert$, 定义式化为 $\lvert v_j\rvert\ge\lvert x_j\rvert+s_j(v_j-x_j)$ 对一切 $v_j$, 即 $s_j\in\partial\lvert x_j\rvert$.
  3. 一维情形: $x_j\neq0$ 时 $\partial\lvert x_j\rvert=\{\mathrm{sign}(x_j)\}$; $x_j=0$ 时取 $v=\pm1$ 得 $s_j\in[-1,1]$.
- **来源**: `Lec04 p.7` / 讲义 §2.4

### P4. 非光滑最优性条件 (Lec04 p.9)

- **陈述**: $F$ 凸, 则 $x^\star\in\arg\min F$ $\iff$ $0\in\partial F(x^\star)$.
- **证明**:
  1. ($\Leftarrow$) 次梯度定义取 $s=0$: $F(v)\ge F(x^\star)$ 对一切 $v$.
  2. ($\Rightarrow$) $F(v)\ge F(x^\star)=F(x^\star)+0^T(v-x^\star)$ 对一切 $v$, 按定义 $0\in\partial F(x^\star)$.
  3. 复合情形: 由和规则 $0\in\nabla f+\partial r$ $\iff$ $-\nabla f\in\partial r$.
- **来源**: `Lec04 p.9` / 讲义 §3.1

### P5. 次梯度法的收敛界与 $O(1/\sqrt k)$ (Lec04 p.12)

- **陈述**: 见练习题 6.
- **证明**:
  1. 展开: $\lVert x_{j+1}-x^\star\rVert^2=\lVert x_j-x^\star\rVert^2-2\alpha_js_j^T(x_j-x^\star)+\alpha_j^2\lVert s_j\rVert^2$.
  2. 次梯度定义在 $x_j$ 处取 $v=x^\star$: $s_j^T(x_j-x^\star)\ge F(x_j)-F(x^\star)$.
  3. 于是 $2\alpha_j(F(x_j)-F(x^\star))\le d_j^2-d_{j+1}^2+\alpha_j^2G^2$; 对 $j<k$ 求和并折叠, 右边 $\le R^2+G^2\sum\alpha_j^2$.
  4. 用 $\sum\alpha_j(F(x_j)-F^\star)\ge(\sum\alpha_j)\min_j(F(x_j)-F^\star)$ 并把 $\min_j$ 换成历史最好点.
  5. 推论: 常步长 $R/(G\sqrt k)$ 给 $\sum\alpha_j=R\sqrt k/G$, $\sum\alpha_j^2=R^2/G^2$, 代入得 $RG/\sqrt k$.
  6. 最优性: $B(\alpha)=\frac{R^2}{2k\alpha}+\frac{G^2\alpha}2$ 在 $\alpha=R/(G\sqrt k)$ 取极小, 值 $RG/\sqrt k$.
- **来源**: `Lec04 p.12` / 讲义 §4.3–4.4

### P6. 邻近极小点的存在唯一 (Lec04 p.13)

- **陈述**: $r$ 凸, $\alpha>0$, $z\in\mathbb{R}^d$ $\Rightarrow$ $\min_x\{r(x)+\frac1{2\alpha}\lVert x-z\rVert^2\}$ 有唯一解.
- **证明**:
  1. 取 $s\in\partial r(z)$, 配方得 $P(x)\ge r(z)-\frac\alpha2\lVert s\rVert^2+\frac1{2\alpha}\lVert x-z+\alpha s\rVert^2$, 故 $P$ 强制, $m=\inf P$ 有限且被某点取到.
  2. $P$ 是 $r$ 加 $\frac1{2\alpha}\lVert\cdot\rVert^2$, 后者 Hessian $\frac1\alpha I\succ0$, 故 $P$ 强凸.
  3. 强凸 $\Rightarrow$ 严格凸 $\Rightarrow$ 极小点至多一个; 结合存在性得唯一.
  4. (初等替代) 中点不等式给出 $\lVert u-v\rVert^2\le8\alpha\bigl(\frac{P(u)+P(v)}2-m\bigr)$, 用于 Cauchy 与唯一性 (Tut09 Q2).
- **来源**: `Lec04 p.13` / 讲义 §5.1

### P7. 邻近点的刻画, 标量绝对值与不动点 (Lec04 p.14)

- **陈述**: (i) $u=\operatorname{prox}_{\alpha r}(z)$ $\iff$ $\frac{z-u}\alpha\in\partial r(u)$; (ii) $\operatorname{prox}_{\alpha\lambda\lvert\cdot\rvert}(z)=\mathrm{sign}(z)\max\{\lvert z\rvert-\alpha\lambda,0\}$; (iii) $x=\operatorname{prox}_{\alpha r}(x)$ $\iff$ $x\in\arg\min r$.
- **证明**:
  1. (i) $u$ 极小化 $P=r+\frac1{2\alpha}\lVert\cdot-z\rVert^2$; $P$ 凸, 故 $0\in\partial P(u)=\partial r(u)+\frac{u-z}\alpha$, 移项即得.
  2. (ii) 由 (i), 条件为 $0\in\lambda\partial\lvert u\rvert+\frac{u-z}\alpha$. 分 $z>\alpha\lambda$ (取 $u=z-\alpha\lambda>0$), $z<-\alpha\lambda$ (取 $u=z+\alpha\lambda<0$), $\lvert z\rvert\le\alpha\lambda$ (取 $u=0$, 需 $\lvert z\rvert\le\alpha\lambda$) 三情形; 由唯一性即答案.
  3. (iii) 在 (i) 中取 $z=x$: 条件成为 $0\in\partial r(x)$, 由 P4 等价于 $x$ 极小 $r$.
- **来源**: `Lec04 p.14` / 讲义 §5.3–5.5

### P8. 邻近点算法的单调性与 $O(1/k)$ (Lec04 p.15)

- **陈述**: $F$ 凸, 固定 $\alpha>0$, $\Rightarrow$ $F(x_{k+1})\le F(x_k)$ 且 $F(x_k)-F(x^\star)\le\frac{\lVert x_0-x^\star\rVert^2}{2\alpha k}$.
- **证明**:
  1. 由 P7(i), $s_j=\frac{x_j-x_{j+1}}\alpha\in\partial F(x_{j+1})$.
  2. 次梯度定义取 $v=x_j$: $F(x_j)\ge F(x_{j+1})+\frac{\lVert x_j-x_{j+1}\rVert^2}\alpha$, 即单调下降且步长可估.
  3. 取 $v=x^\star$: $F(x_{j+1})-F(x^\star)\le\frac1\alpha(x_j-x_{j+1})^T(x_{j+1}-x^\star)$.
  4. 用恒等式 $\lVert x_j-x^\star\rVert^2-\lVert x_{j+1}-x^\star\rVert^2=\lVert x_j-x_{j+1}\rVert^2+2(x_j-x_{j+1})^T(x_{j+1}-x^\star)$, 得 $F(x_{j+1})-F(x^\star)\le\frac1{2\alpha}(\lVert x_j-x^\star\rVert^2-\lVert x_{j+1}-x^\star\rVert^2)$.
  5. 记 $\varepsilon_j=F(x_j)-F^\star$, 它不增, 故 $k\varepsilon_k\le\sum_{j=1}^k\varepsilon_j\le\frac{\lVert x_0-x^\star\rVert^2}{2\alpha}$.
- **来源**: `Lec04 p.15` / 讲义 §6.1

### P9. 二次上界与配平方 (Lec04 p.18–19)

- **陈述**: (i) $0<\alpha\le1/L$ $\Rightarrow$ $F(u)\le Q_\alpha(u;x)$; (ii) $\nabla f(x)^T(u-x)+\frac1{2\alpha}\lVert u-x\rVert^2=\frac1{2\alpha}\lVert u-(x-\alpha\nabla f(x))\rVert^2-\frac\alpha2\lVert\nabla f(x)\rVert^2$.
- **证明**:
  1. (i) 下降引理: $f(u)\le f(x)+\nabla f(x)^T(u-x)+\frac L2\lVert u-x\rVert^2$; 加 $r(u)$, 再用 $L\le1/\alpha$.
  2. (i) 的推论: $Q_\alpha(x;x)=F(x)$, 且 $Q_\alpha(\cdot;x)\ge F$, 故极小化 $Q_\alpha$ 使 $F$ 不增.
  3. (ii) 展开右端: $\frac1{2\alpha}\lVert u-x\rVert^2+\nabla f(x)^T(u-x)+\frac\alpha2\lVert\nabla f\rVert^2-\frac\alpha2\lVert\nabla f\rVert^2$, 即左端.
  4. 由 (ii), $Q_\alpha(u;x)$ 与 $r(u)+\frac1{2\alpha}\lVert u-(x-\alpha\nabla f(x))\rVert^2$ 只差与 $u$ 无关的常数, 故极小点是 $\operatorname{prox}_{\alpha r}(x-\alpha\nabla f(x))$.
- **来源**: `Lec04 p.18–19` / 讲义 §7.1–7.2

### P10. 软阈值定理 (Lec04 p.20)

- **陈述**: $r(x)=\lambda\lVert x\rVert_1$ $\Rightarrow$ $\operatorname{prox}_{\alpha r}(z)=S_{\alpha\lambda}(z)$.
- **证明**:
  1. 目标 $\sum_j\lambda\lvert u_j\rvert+\frac1{2\alpha}(u_j-z_j)^2$ 按坐标分离; 由唯一性, 全空间极小点等于各一维极小点的拼装.
  2. 一维问题即 $\min_u\alpha\lambda\lvert u\rvert+\frac12(u-z)^2$, 由 P7(ii) (取步长 $1$, 阈值 $\alpha\lambda$) 得 $\mathrm{sign}(z)\max\{\lvert z\rvert-\alpha\lambda,0\}$.
  3. 逐坐标拼起来就是 $S_{\alpha\lambda}(z)$.
- **来源**: `Lec04 p.20` / 讲义 §8.1

### P11. 邻近梯度的下降引理 (Lec04 p.23)

- **陈述**: $u=x-\alpha G_\alpha(x)$ $\Rightarrow$ $F(u)\le F(x)-\alpha(1-\frac{\alpha L}2)\lVert G_\alpha(x)\rVert^2$.
- **证明**:
  1. 记 $g=\nabla f(x)$, $z=x-\alpha g$, 则 $u=\operatorname{prox}_{\alpha r}(z)$, 且 $\lVert u-x\rVert=\alpha\lVert G_\alpha\rVert$.
  2. 光滑性: $F(u)\le f(x)+g^T(u-x)+\frac L2\lVert u-x\rVert^2+r(u)$.
  3. 邻近刻画给 $\frac{z-u}\alpha\in\partial r(u)$; 取 $v=x$ 得 $r(u)\le r(x)-\frac{(z-u)^T(x-u)}\alpha$.
  4. 代入并用 $z-u=(x-u)-\alpha g$: $-\frac{(z-u)^T(x-u)}\alpha=-\frac{\lVert x-u\rVert^2}\alpha+g^T(x-u)$, 与 $g^T(u-x)$ 抵消.
  5. 结果 $(L/2-1/\alpha)\lVert u-x\rVert^2=-\alpha(1-\frac{\alpha L}2)\lVert G_\alpha\rVert^2$; $\alpha=1/L$ 时系数为 $\frac1{2L}$.
- **来源**: `Lec04 p.23` / 讲义 §9.3

### P12. 强凸下的线性收敛 (Lec04 p.24)

- **陈述**: $f$ 为 $\mu$-强凸且 $L$-光滑, $r$ 凸, $\alpha=1/L$ $\Rightarrow$ $F(x_k)-F(x^\star)\le(1-\mu/L)^k(F(x_0)-F(x^\star))$.
- **证明**:
  1. $F(x^+)\le Q_{1/L}(x^+;x)\le Q_{1/L}(y;x)$ 对任意 $y$.
  2. 强凸一阶下界: $f(x)+\nabla f(x)^T(y-x)\le f(y)-\frac\mu2\lVert y-x\rVert^2$, 故 $F(x^+)\le F(y)+\frac{L-\mu}2\lVert y-x\rVert^2$.
  3. 取 $y=(1-\theta)x+\theta x^\star$, $\theta=\mu/L$; $F$ 为 $\mu$-强凸, 故 $F(y)\le(1-\theta)F(x)+\theta F(x^\star)-\frac{\mu\theta(1-\theta)}2\lVert x-x^\star\rVert^2$.
  4. 距离项系数 $\frac{(L-\mu)\theta^2-\mu\theta(1-\theta)}2=\frac{\theta(L\theta-\mu)}2=0$.
  5. 得 $F(x^+)-F(x^\star)\le(1-\mu/L)(F(x)-F(x^\star))$; 逐次代入.
- **来源**: `Lec04 p.24` / 讲义 §9.4

---

## 与其他题集的对应

- Tut09 Q1 用 **次梯度 + 最优性**, 与 `题集03` 的 KKT 主动集思路互补 (一个用次微分分区, 一个用乘子).
- Tut09 Q2 是 slides p.13 定理的完整证明, 与 `题集03` P2 (投影存在唯一) 同一个「强凸 + 强制」套路.
- Tut10 Q1–Q2 是 **邻近算子 + ISTA** 的手算, 与 `题集03` P3 (PGD 下降引理) 结构相同, 只把投影换成邻近算子.
