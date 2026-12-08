# Review06 Test2 Revision Slides — 总结

- **源**: `exam-review/Review06 Test2 revision slides.pdf` (STA Xue Yingcong, 2026-11-16, 54 页)
- **配套**: `exercise/Exercise03 review2 worksheet.pdf` (+ sol); 题解见 `exercise/Exercise03 review2 worksheet 解答.md`
- **用途**: Test 2 前复习课大纲 (Review Session 2)

---

## Basic Info / Scope

- 覆盖 Test 2 范围:
  - **Chapter 3**: Limits and Continuity
  - **Chapter 4**: Differentiation (**到 Darboux Theorem 为止**)
- **不含**: Taylor Series
- 流程: Key Concepts 提纲 → Practice Questions → Bonus interesting question

## 结构

1. **Basic Information**: 范围如上
2. **Chapter 3**: 聚点 / $\varepsilon$-$\delta$ 极限 / 序列准则 / 代数与 Squeeze / 单侧与无穷 / 连续 / 间断类型 / EVT / EVT+IVT / 一致连续
3. **Chapter 4**: 导数定义 / 运算法则与 Chain / 相对极值 / Rolle + MVT / 单调 / Darboux
4. **Summary**: 反例清单 + Key Takeaways
5. **Practice Q1–Q9**: 与 worksheet 同题; slides 后半为 Suggested Solutions
6. **Bonus**: $f$ 可微但 $f'$ 不连续

---

## Key Concepts 大纲 (Ch3)

| 主题 | 要点 |
|---|---|
| Cluster point | 每邻域有异于 $c$ 的点; $\Leftrightarrow$ 存在 $a_n\to c$, $a_n\neq c$ |
| $\varepsilon$-$\delta$ 极限 | 唯一性; 有极限 $\Rightarrow$ 某去心邻域有界 |
| Sequential criterion | 证极限用一切序列; **否证用两序列不同极限** |
| 代数 / Squeeze | 和差积商; 夹逼 (如 $x^2\sin(1/x)$) |
| 单侧 / $\infty$ | 双侧 $\Leftrightarrow$ 两侧相等; $\mathrm{sgn}$ 反例 |
| 连续 | 聚点: $\lim f=f(c)$; 孤立点自动连续; 序列准则 |
| 间断类型 | 两侧极限不同 / 极限$\neq f(c)$ / 两侧极限都不存在 |
| EVT / IVT | 闭有界连续 $\Rightarrow$ 有界达极值; IVT / 求根 / $f(I)$ 为区间 |
| 一致连续 | $\delta$ 不依赖点; 闭有界连续 $\Rightarrow$ UC; Lip$\Rightarrow$UC (逆假: $\sqrt x$); UC$\Leftrightarrow$端点极限存在 (开区间) |

## Key Concepts 大纲 (Ch4)

| 主题 | 要点 |
|---|---|
| 导数 | 差商极限; 可微$\Rightarrow$连续 (逆假: $|x|$) |
| 运算法则 | 线 / 积 / 商 / Chain |
| 相对极值 | 内点极值 $\Rightarrow$ $f'=0$ (逆假: $x^3$) |
| Rolle / MVT | 常数函数, 不等式 ($\lvert\sin x-\sin y\rvert\le\lvert x-y\rvert$ 等) |
| 单调 | $f'\ge0\Leftrightarrow$ 增 (需连续闭区间设定); $f'(c)>0$ 不保证邻域增 |
| Darboux | $f'$ 有介值性 (即使 $f'$ 不连续); 有跳跃的函数不能是导数 |

## 关键反例 (slides 汇总)

**Ch3**: $\mathrm{sgn}$; 可去间断; $\sin(1/x)$; $1/x$ 在 $(0,1)$; $x^2$ 非 UC; $\sqrt x$ UC 非 Lip.

**Ch4**: $|x|$; $x^3$; $x+2x^2\sin(1/x)$; 阶跃型函数违反 Darboux.

## Summary / 考试策略

- Ch3: $\varepsilon$-$\delta$ + 序列准则 (两序列否证); 闭有界连续 $\Rightarrow$ 有界 / 极值 / UC; IVT.
- Ch4: 可微$\Rightarrow$连续; 内点极值$\Rightarrow f'=0$; Rolle/MVT; Darboux.
- 先认清考哪个定理; 否证极限/连续用两序列; **定理逆命题常假, 准备标准反例**.

---

## 与 worksheet 对应

| Worksheet | 主题 |
|---|---|
| P1 | IVT 逆命题假 (取值充满但可不连续) |
| P2 | Cauchy 方程 / 乘法方程: 一点连续 $\Rightarrow$ 处处连续 |
| P3 | Dirichlet 型 $g$ 不能是导数 (Darboux) |
| P4 | $f'(0)<0$, $f'(1)<0$ $\Rightarrow$ 两个不同临界点 |
| P5 | $f'>g'>0$: 有锚点 $f(a)=g(a)$ 则真; 无锚点则假 |
| P6 | 积/复合可微性: 三句皆假 (反例) |
| P7 | 仅在 $0$ 可微, 无邻域处处可微 |
| P8 | $f'g\neq fg'$ $\Rightarrow$ $f$ 两根之间有 $g$ 的根 (Rolle on $f/g$) |
| P9 | Lip $\Leftrightarrow$ $f'$ 有界 (可微设定下) |
| Bonus | $x^2\sin(1/x)$: 可微但 $f'$ 在 $0$ 不连续 |

考前优先: 自己合上书做 `Exercise03 review2 worksheet`, 再对 sol / `Exercise03 … 解答.md`; slides 当「哪里卡了就翻」.
