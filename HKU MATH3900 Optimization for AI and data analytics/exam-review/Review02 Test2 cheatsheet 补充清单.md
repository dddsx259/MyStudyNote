# Test 2 A4 Cheatsheet 补充清单

> **怎么用**: 看不到你手上的 A4, 所以这份是**候选池 + 自检问题**, 不是"你缺了什么".
> 顺序: ① 先做 §1 自检 (答不出的那条 → 必须上 A4) → ② 用 §2 高优先级池补空 → ③ 用 §3 的"反击条"填判断题 → ④ 有余量再看 §4 → ⑤ 按 §5 的空间策略删减.
> 原则: A4 只放**记不住、推不快、推错代价大**的东西; 能 30 秒现场推出来的一律不写.

---

## 1. 自检 12 问 (答不出 $\Rightarrow$ 必须上 A4)

| # | 问题 | 若答不出, 写什么 |
|---|---|---|
| 1 | 投影的五个闭式能默写吗 (子空间/球/半空间/超平面/盒/单纯形)? | §2.1 |
| 2 | VI 与"投影不动点"的等价式, $\alpha$ 有限制吗? | §2.1 |
| 3 | 梯度映射 $G_\alpha$ 的定义, 以及 $G_\alpha=0$ 等价于什么? | §2.2 |
| 4 | PGD 一步下降的系数是什么? | §2.2 |
| 5 | $O(1/N)$ 里的 $B$ 怎么写? | §2.2 |
| 6 | 凸 + $\alpha=1/L$ 时的**可求和形式**? | §2.2 |
| 7 | KKT 四条件与乘子符号? 盒约束的三行符号条件? | §2.3 |
| 8 | LICQ 的定义, 以及它额外给出什么? | §2.3 |
| 9 | Slater 的四个前提 (缺一不可)? | §2.5 |
| 10 | 弱对偶的不等式链? 影子价格公式? | §2.5 |
| 11 | ALM 的 $L_\rho$ 与 $\nu$ 更新? 精确惩罚的 $\rho$ 阈值? | §2.6 |
| 12 | Projected Newton 的 $K$ 与半径 $r$? 误差界里哪一项不能删? | §2.7 |

**用法**: 12 问里答不出的, 对应的那一行直接抄上 A4; 全答得出的, §2 对应小节可以整块跳过.

---

## 2. 高优先级候选池 (按主题; 每条都给"最省字写法")

### 2.1 投影与 VI (4 行)

- **五式**: 子空间 $QQ^Tu$; 球 $u/\lVert u\rVert$; 半空间/超平面 $u-\frac{a^Tu-b}{\lVert a\rVert^2}a$; 盒截断; 单纯形 $(u-\tau)_+$, $\tau=\frac{\sum_{i\le r}u_{(i)}-1}{r}$.
- **刻画**: $z=P_C(u)\iff(u-z)^T(v-z)\le0\ \forall v\in C$ (充要, 用来"验证"最省事).
- **VI $\iff$ 不动点**: $x=P_C(x-\alpha\nabla f(x))$ 对**任意** $\alpha>0$ (写"任意"两个字, 防被问"$\alpha$ 要多大").
- **非扩张** $\lVert P_C(u)-P_C(v)\rVert\le\lVert u-v\rVert$; **不保平均** (反例 $[0,1]$, $0,2$).

### 2.2 PGD 与梯度映射 (4 行)

- $G_\alpha=\frac1\alpha\bigl(x-P_C(x-\alpha\nabla f)\bigr)$, $x_{k+1}=x_k-\alpha G_\alpha(x_k)$.
- 一步下降: $f(x_{k+1})\le f(x_k)-\alpha\bigl(1-\frac{\alpha L}{2}\bigr)\lVert G_\alpha\rVert^2$ (记住 $0<\alpha<2/L$).
- $O(1/N)$: $\min_{k<N}\lVert G_\alpha\rVert^2\le\frac{F(x_0)-F_{\inf}}{\alpha(1-\alpha L/2)N}$.
- Tut6 可求和 (凸, $\alpha=1/L$): $f(x_{k+1})-f(y)\le\frac L2\bigl(\lVert x_k-y\rVert^2-\lVert x_{k+1}-y\rVert^2\bigr)$ ⇒ 取 $y=x^\star$ 求和得 $O(1/k)$.

> 这四行是"证明题万能起手", 强烈建议上 A4. 第 2、3 行的常数 (没有 $2$、有 $1-\alpha L/2$) 最容易记错.

### 2.3 KKT 与 CQ (5 行)

- **四条件符号化**: $\nabla f+\sum\lambda_i\nabla g_i+\sum\nu_j\nabla h_j=0$; $g\le0,\ h=0$; $\lambda\ge0$; $\lambda_ig_i=0$.
- **盒三行**: $\partial_if\ge0$ ($x_i=0$), $=0$ (内部), $\le0$ ($x_i=1$) —— **不需要 $f$ 凸**.
- **LICQ**: $\{\nabla g_i\}_{i\in A}\cup\{\nabla h_j\}$ 线性无关 ⇒ 必要 + 乘子**唯一**.
- **CQ 层级**: 正则点 / LICQ $\Rightarrow$ MFCQ $\Rightarrow$ 乘子存在; Slater 走对偶侧.
- **充分性**: $f,g_i$ 凸 + $h$ 仿射 + KKT ⇒ 全局极小 (不需要 LICQ).

> 若只写一行, 写"盒三行" —— 它是 HW3 Q2 与所有盒约束题的答案模板.

### 2.4 二阶与"非局部极小" (2 行)

- **只对临界锥验**: $s^TH_Ls>0$ ($0\ne s\in\mathcal C$); 只有等式时 $\mathcal C=\ker J_h$.
- **非局部极小的判法**: 沿可行弧参数化 $\phi(t)$, 看 $\phi'$ 的符号变化 (比算 $H_L$ 快).

### 2.5 对偶 (4 行)

- $q(\lambda,\nu)=\inf_xL\le d^\star\le p^\star\le f(x)$; $q$ **永远凹**.
- **Slater 四前提**: 凸 $f,g_i$ + 仿射 $h$ + $p^\star\in\mathbb R$ + 严格可行点 ($g_i<0$ 且 $h=0$).
- **配方**: $L=\frac12x^THx+c^Tx+\text{const}$ ⇒ $q=-\frac12c^TH^{-1}c+\text{const}$.
- **影子价格**: $\partial p^\star/\partial b_i=-\lambda_i^\star$ (凸 + 可微时).

> $q$ 永远凹这条, 判断题很爱考 (问"$q$ 是否凸"就是送分).

### 2.6 惩罚 / ALM / 精确惩罚 (4 行)

- 二次惩罚: $Q_\rho=f+\frac\rho2\lVert h\rVert^2$; $\nabla^2Q_\rho=\nabla^2f+\rho J_h^TJ_h$ ⇒ $\kappa\sim\rho$; 违反量 $\sim1/\rho$ (课程算例 $\kappa=1+\rho$, $\lvert h\rvert=\frac{2}{1+\rho}$).
- ALM: $L_\rho=f+\nu^Th+\frac\rho2\lVert h\rVert^2$, $\nu_+=\nu+\rho h$; 有限 $\rho$ 可精确; 停机看 $\lVert h\rVert$ + 平稳残差.
- 精确 $\ell_1$: $P_\rho=f+\rho\sum\lvert h_j\rvert$, $\rho>\lVert\nu^\star\rVert_\infty$ (取等可能失效).
- **精确性的前提**: 内层取到全局极小 + $h(z)=0$ (无凸性也成立); 精确惩罚另需"无对偶间隙".

### 2.7 Projected Newton (3 行)

- 模型 VI: $y=x_{k+1}\iff(\nabla f(x_k)+H_k(y-x_k))^T(v-y)\ge0$.
- 误差界: $\lVert e_{k+1}\rVert\le\lVert H_k^{-1}\rVert\lVert H_ke_k-\nabla f(x_k)+\nabla f(x^\star)\rVert$ (**不能**设 $\nabla f(x^\star)=0$).
- $K=\frac{\rho}{2\mu}$, $r=\frac{\mu}{\rho}$ ($Kr=\frac12$); 模型极小 $\ne P_C(x-H^{-1}\nabla f)$.

### 2.8 无约束残留 (Test1 内容, 4 行)

- 四条件: $\nabla f=0$ / $\nabla^2f\succeq0$ / $\nabla^2f\succ0$ / 凸时 $\nabla f=0\iff$ 全局.
- 三率: $O(1/k)$ (非凸 $\min\lVert\nabla f\rVert^2$); $O(1/k)$ (凸 $f-f^\star$); $(1-\mu/L)^k$ (强凸).
- 强凸: $f-f^\star\le\frac{1}{2\mu}\lVert\nabla f\rVert^2$, $\lVert\nabla f\rVert\ge\mu\lVert x-x^\star\rVert$.
- Armijo: $f(x+\alpha p)\le f(x)+c_A\alpha\nabla f^Tp$; 牛顿方向角条件 $\sigma=1/L$, $\beta=1/\mu$.

> 公告说 "unconstrained 假定可用", 所以这 4 行不是"复习", 是"防突然考".

---

## 3. 中优先级: 判断题"反击条" (10 条, 每条 ≤ 2 行)

> 写法: 左边一句错误命题, 右边一个反例或一句纠正. 判断题是 50 分钟里最划算的分, 这 10 条几乎覆盖 Test2 的 T/F 套路.

| 错误命题 | 反击 (写这个就够) |
|---|---|
| $A\subseteq B\Rightarrow P_A\circ P_B=P_A$ | ✗ $A$ 射线, $B$ 上半平面, $u=(2,-1)$: $(1/2,1/2)\ne(1,1)$ |
| 投影非扩张 ⇒ 保平均 | ✗ $C=[0,1]$, $u=0,v=2$: $\frac12\ne1$ |
| 主动约束 ⇒ 乘子 $>0$ | ✗ $\min t^2$ s.t. $t\ge0$: 在 $0$ 处 $\lambda=0$ |
| KKT ⇒ 局部极小 | ✗ $\min\frac{10x_1^2}{1+x_1^2}+(x_1-x_3)^2+x_2^2$ 的 $(\sqrt2,0,\sqrt2)$ |
| 凸 ⇒ 强对偶 | ✗ 还要 Slater (严格可行点) |
| 有限 $\rho$ 惩罚可精确可行 | ✗ 违反量 $\sim1/\rho$; 要 ALM |
| $\alpha=2/L$ 仍严格下降 | ✗ 系数 $1-\alpha L/2=0$ |
| LICQ 失效 ⇒ 无乘子 | ✗ 只说明"不能用必要性"; 可能仍有乘子 |
| 模型极小 $=P_C(x-H^{-1}\nabla f)$ | ✗ HW3 Q5(a) 卡在 $(1,1)$ |
| 误差界里可设 $\nabla f(x^\star)=0$ | ✗ 最优在边界时 $\nabla f(x^\star)\ne0$ |
| 严格凸 ⇒ 强凸 | ✗ $e^t$ (或 $t^4$) |
| 对偶间隙必为 0 | ✗ 非凸可出间隙; 凸但无 Slater 也可能 |

> 建议把这张表压成 6–8 行 (只留你最容易记反的), 用箭头 + ✗ 的速记法, 不写整句.

---

## 4. 低优先级 (有余量再写)

- **证明骨架三行版**:
  - 非扩张: 两个 VI 相加 → $\lVert p-q\rVert^2\le(u-v)^T(p-q)$ → 除;
  - $O(1/N)$: 一步下降 → 求和 → $\min\le$ 平均;
  - 二次收敛: FTC $\Rightarrow$ $\lVert\cdot\rVert\le\frac\rho2\lVert e\rVert^2$ ⇒ $K=\frac{\rho}{2\mu}$.
- **具体数值例子** (HW3 Q3(c) 的 $(1/2,1/2)\ne(1,1)$; $\kappa=1+\rho$): 只在"怕临场算错"时写.
- **一般二阶条件的完整写法** ($\mathcal C$ 的三种约束 + $H_L$): 若你已经背下 §2.4 的两行, 可不写.
- **障碍法/中心路径细节**: Test2 大概率不考计算, 最多一句话.

---

## 5. 空间策略 (1 页 A4)

**三栏分工建议**:

| 栏 | 放什么 | 理由 |
|---|---|---|
| 左 | 投影五式 + VI + 梯度映射 + PGD 四行 | 计算/验证题 30 秒内要查 |
| 中 | KKT 四条件 + 盒三行 + LICQ + 二阶两行 | 解方程题的主战场 |
| 右 | 对偶 + 惩罚/ALM + 三条率 + 判断题反击条 | 证明题与 T/F 的"开关" |

**省字三招**:

1. **符号化**: "KKT: $\nabla L=0\mid g\le0,h=0\mid\lambda\ge0\mid\lambda g=0$" 一行搞定四条件;
2. **箭头化**: 把"因为…所以…"压成 "$\Rightarrow$"; 把反例写成"集合 + 点 + 两个值";
3. **只写差异**: 半空间与超平面共用一条公式, 只注明"超平面必在面上".

**颜色** (若用双色笔):

- 黑 = 定理/闭式; 红 = **方向性**(必要/充分, $\ge$/$\le$, 不能设 $=0$); 蓝 = 常数 ($K,r,B,\kappa$).

> 红笔只标"记反就错"的地方: 盒的 $\ge0/\le0$、$0<\alpha<2/L$、$\rho>$ 阈值、$\lambda\ge0$.

**若超页, 删除顺序**: ① 定义 (凸性/投影/KKT 的定义你一定会写) → ② 证明骨架 → ③ 具体数值例子 → ④ 只在最后保留"判断题反击条".

**最小核心 10 条** (只剩半页时留这些):

1. 投影刻画 + 五式;
2. VI $\iff$ 投影不动点 ($\forall\alpha>0$);
3. PGD 下降 + $B$;
4. Tut6 可求和式;
5. KKT 四条件符号化;
6. 盒三行;
7. LICQ 定义 + 乘子唯一;
8. Slater 四前提 + 弱对偶链;
9. ALM 更新 + 精确惩罚阈值;
10. Projected Newton 的 $K,r$ + 误差界.

---

## 6. 判断"该不该上 A4"的三问

1. **考场上 30 秒内能自己推出来吗?** 能 → 不写 (写了也不用).
2. **推错/记反的代价大吗?** 大 (整题崩) → 写, 并用红笔标方向.
3. **占几行?** 超过 3 行 → 换符号 / 换例子 / 删解释.

> 一句话: A4 上应该全是"**常数、方向、闭式、反例**", 不该有"定义、故事、推导".
