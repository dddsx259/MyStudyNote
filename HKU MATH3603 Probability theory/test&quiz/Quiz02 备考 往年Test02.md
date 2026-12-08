# Quiz2 备考 — 往年 Test2 / 相关卷 精读与对标

- **本学期考试**: Quiz 2, 2026-11-11 Wed 12:00–12:50 @ CYPP4
- **本学期 scope**: **Ch2 §2.6–Ch3** (即 §2.6 独立/协方差/和 起至 Ch3 全部); 闭卷, **无 cheat sheet**
- **往年材料** (均在 `docs/archives/previous/test&quiz/`):
  - [`Test02 with solution.pdf`](../docs/archives/previous/test&quiz/Test02%20with%20solution.pdf) — 一套 Test 2, **带官方解答**
  - [`Test02.heic`](../docs/archives/previous/test&quiz/Test02.heic) — 另一套 (卷面印 Quiz 2), **无官方文字解答**; 扫描
- **用途**: 练题型与手感; **非**本学期原卷. 标「Quiz2」列按 **本学期 scope** 判断
- **一份齐全稿 (题目+考点+解答)**: [`Quiz02 范围内往年真题 题目考点解答.md`](Quiz02%20范围内往年真题%20题目考点解答.md)
- 分卷解答草稿仍见 [`Quiz02 往年Test02 解答.md`](Quiz02%20往年Test02%20解答.md)

> 往年完整归档见 [`docs/archives/previous/readme.md`](../docs/archives/previous/readme.md).  
> Quiz1 时代的考点对照仍见 [`exam-review/Review02 往年试卷考点分析.md`](../exam-review/Review02%20往年试卷考点分析.md) (当时整份 Test2 标「不考」).

---

## 1. 两份「Test2」题型 vs Quiz2 scope

### A. `Test02 with solution.pdf` (官方 sol)

| 题 | 主题 | 知识点范围 (讲义) | Quiz2 |
|---|---|---|---|
| Q1(a) | 加权图 → 转移阵 $P_{ij}=w_{ij}/\sum_k w_{ik}$ | **Ch4** Markov 转移 | **不考** |
| Q1(b) | 求 $xP=x$ (平稳/不变测度型) | **Ch4** 平稳分布 | **不考** |
| Q1(c) | 「先达 2 再达 4」→ 改吸收 + 基本矩阵 $(I-P_T)^{-1}$ | **Ch4** 吸收概率 / 暂态 | **不考** |
| Q1(d) | $N=\min\{n\ge1:X_n>2\}$, $E[N]$ (暂态占用) | **Ch4** 平均吸收时间 | **不考** |
| Q1(e) | Metropolis 型接受率 $\alpha_{ij}$, 使长期均匀访问 | **Ch4** / MCMC 思想 | **不考** |
| Q2(a) | 随机和 $S=\sum_{i=1}^N Y_i$, $E[S]$ | **Ch3** Prop 3.2.8 | **必练** |
| Q2(b) | $\mathrm{Var}(S)$ (全方差 / 随机和方差公式) | **Ch3** 全方差 + Prop 3.2.8 拓展 | **必练** |
| Q2(c)(d) | $P(S=0)$, $P(S=1)$ (复合 Poisson 小 $k$) | **Ch3** 全概率 + 几何 PMF | **必练** |
| Q2(e)(f) | $P(S=2),P(S=4)$ (复合 Poisson 递推) | **Ch3** / HW3 Q4 型递推 | **必练** (若时间紧可会到 $k=1$) |

### B. `Test02.heic` (扫描卷, 印 Quiz 2)

| 题 | 主题 | 知识点范围 (讲义) | Quiz2 |
|---|---|---|---|
| Q1(a) | $E[aY+bZ\mid X]=aE[Y\mid X]+bE[Z\mid X]$ | **Ch3 §3.2** CE 线性性 | **必练** |
| Q1(b) | $X\perp Y\Rightarrow E[Y\mid X]=EY$ | **Ch3 §3.2.3** | **必练** |
| Q1(c) | $E[X\mid X]=X$ | **Ch3 §3.2.3** | **必练** |
| Q1(d) | 全期望 $EY=E[E[Y\mid X]]$ | **Ch3** Thm 3.2.6 | **必练** |
| Q2(a)(b) | Markov 性质的等价形式 / 跳过一步的条件 | **Ch4** Markov 定义 | **不考** |
| Q3(a) | 标准二元正态: $f_{Y\mid X}(y\mid x)$ | **Ch3 §3.3.3** Prop 3.3.4 | **必练** |
| Q3(b) | $Z=(Y-\rho X)/\sqrt{1-\rho^2}$ 与 $X$ 独立且皆 $N(0,1)$ | **Ch3** 二元正态配方 / 变换 | **必练** |

### C. 同归档里对 Quiz2 也很有用的「Test1 with solution」(不是 Test2, 但 Ch3/CLT 在 scope)

| 题 | 主题 | 知识点范围 | Quiz2 |
|---|---|---|---|
| Q2 | $10$ 个 Unif 之和, CLT 估尾 | **Ch2 §2.8** CLT | **可练** |
| Q4 | $Y\sim\mathrm{Unif}(0,1)$, $X\mid Y=y\sim\mathrm{Unif}(0,y)$; $EX,\mathrm{Var}(X)$ | **Ch3** 条件期望 / 全方差思路 | **必练** |
| Q5 | $E[X_n\mid X_{n-1}]=0$, $\mathrm{Var}(X_n\mid X_{n-1})=\beta X_{n-1}^2$; 求矩 | **Ch3** 全期望 / 迭代二阶矩 | **必练** |
| Q6 | 雨晴泊松混合: $EX$, $P(X=0)$, $\mathrm{Var}(X)$ | **Ch2 泊松** + **Ch3** 条件二阶矩 | **必练** (方差用 Ch3) |

路径: [`Test01 with solution.pdf`](../docs/archives/previous/test&quiz/Test01%20with%20solution.pdf).

---

## 2. 建议刷题顺序 (Quiz2 前)

1. **限时先做 scope 内**: `Test02.heic` 的 **Q1 + Q3** (证明题手感) → 对 [`Quiz02 往年Test02 解答.md`](Quiz02%20往年Test02%20解答.md)
2. **`Test02 with solution` 只做 Q2** (随机和整题) → 对官方 sol / 同解答稿
3. **补 `Test01 with solution` 的 Q4, Q5, Q6**, 有余力再做 **Q2 (CLT)**
4. **不要把时间花在**: 两份卷的 **整道 Markov 题** (Ch4; Tut9 对齐, Quiz2 外)
5. 本学期还要过: HW3; Tut5–8; `题集/题集02` (§2.6 起) + `题集/题集03`

---

## 3. 题意提纲 (仅 Quiz2 范围内)

### 3.1 `Test02.heic` Q1 — 条件期望四条性质

$X,Y,Z$ 离散. 证:

(a) 线性性 (a,b 常数)  
(b) 独立 ⇒ $E[Y\mid X]=EY$  
(c) $E[X\mid X]=X$  
(d) 全期望定律  

**对齐**: 讲义 §3.2.3 的两条直接恒等式 + Thm 3.2.6; Tut7 Q2.

**写法提示**: 先证对固定 $x$ 的数 $E[\,\cdot\mid X=x]$, 再换成随机变量 $\psi(X)$.

### 3.2 `Test02.heic` Q3 — 二元正态

联合密度 (均值 0, 方差 1, 相关 $\rho$):
$$
f(x,y)=\frac{1}{2\pi\sqrt{1-\rho^{2}}}\exp\Bigl\{-\frac{x^{2}-2\rho xy+y^{2}}{2(1-\rho^{2})}\Bigr\}.
$$

(a) 求 $f_{Y\mid X}(y\mid x)$  
(b) 证 $X$ 与 $Z=(Y-\rho X)/\sqrt{1-\rho^{2}}$ 独立且皆为 $N(0,1)$

**对齐**: Def 3.3.3 / Prop 3.3.4; 配方 $x^{2}-2\rho xy+y^{2}=(y-\rho x)^{2}+x^{2}(1-\rho^{2})$.

### 3.3 `Test02 with solution` Q2 — 复合 Poisson 随机和

$N\sim\mathrm{Poisson}(4)$; $Y_i$ i.i.d. 几何, **均值 2**, 与 $N$ 独立; $S=\sum_{i=1}^{N}Y_i$ ($N=0\Rightarrow S=0$).

求: $E[S]$, $\mathrm{Var}(S)$, $P(S=0),P(S=1),P(S=2),P(S=4)$.

**对齐**: Prop 3.2.8 + 全方差; 几何从 1 起时 $p=1/2$, $\mathrm{Var}(Y_1)=2$; 复合 Poisson 递推同 HW3 Q4.

**官方答案速记**: $E[S]=8$, $\mathrm{Var}(S)=24$, $P(S=0)=e^{-4}$, $P(S=1)=2e^{-4}$, 更高用递推.

---

## 4. 知识点速查 (按本学期 Quiz2 章)

| 块 | 官方序号 | 往年题落点 |
|---|---|---|
| 独立 / Cov / 和的方差 | Ch2 §2.6 | (本 Test2 未直接出; 看 HW/Tut) |
| MGF | Ch2 §2.7 | (本 Test2 未直接出) |
| WLLN / CLT | Ch2 §2.8 | Test01-with-sol Q2 |
| 条件分布 / CE 定义与性质 | Ch3 §3.1–3.2 | HEIC Q1; Test01-with-sol Q4–Q5 |
| 全期望 / 矿工 / 随机和 | Ch3 §3.2.3–3.2.4 | Test02-sol Q2; HEIC Q1(d) |
| 连续条件密度 / 二元正态 | Ch3 §3.3 | HEIC Q3 |
| 变换 / Jacobian | Ch3 §3.5 | HEIC Q3(b) 可用变换观点 |
| Markov 链 | Ch4 | Test02-sol Q1; HEIC Q2 → **Quiz2 跳过** |

---

## 5. 归档路径速查

| 文件 | 路径 |
|---|---|
| Test2 + 官方 sol | `docs/archives/previous/test&quiz/Test02 with solution.pdf` |
| Test2 / Quiz2 扫描 | `docs/archives/previous/test&quiz/Test02.heic` |
| Test1 + 官方 sol (含 Ch3) | `docs/archives/previous/test&quiz/Test01 with solution.pdf` |
| 本笔记解答 | `test&quiz/Quiz02 往年Test02 解答.md` |
