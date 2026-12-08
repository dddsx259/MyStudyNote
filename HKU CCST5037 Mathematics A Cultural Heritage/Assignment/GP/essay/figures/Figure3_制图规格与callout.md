# Figure 3 — Euclid / Euler 两路线图：制图规格与正文 callout

配套：`euclid_euler_final.png / .svg / .pdf`，生成脚本 `make_figure_euclid_euler.py`（改文字后重跑即可再导出）。

---

## 0. 定位

- **一张图替掉原来的两张**：旧 F2（欧几里得 P+1 机制图）与旧 F4（两路线对比图）合并为本图。机制与对比在同一张图里完成，避免"欧几里得被画两遍"。
- **位置**：§3 第 5 段（Euler 段，末句 "…not rigorous by present standards."）之后，第 6 段（"In both pairs…"）之前。
- **编号**：按正文出现顺序重排后为 **Figure 3**（见 §6）。

---

## 1. 画布与栅格

| 项 | 规格 |
|---|---|
| 画布 | 160 × 112 mm（A4 正文宽 160 mm，图高约 7 cm） |
| 左右边距 | 8 mm |
| 列宽 / 列距 | 68 mm / 8 mm |
| 顶部问句 | 9.5 pt 斜体，居中；下方 0.6 pt 细线 |
| 列标题 | 9.5 pt，居中 |
| 脊线 | 0.8 pt 实线，自第一个节点至结论条 |
| 节点 | 直径 2.3 mm 圆点，白底 0.8 pt 描边 |
| 关键节点 | 实心 `#C46A1B`（暖橙），同尺寸 |
| 节点文字 | 8 pt Times New Roman，行距 1.4，左对齐，距脊线 5.5 mm |
| 结论条 | 高 7 mm，填充 `#E9E9E9`，0.75 pt 边框，8.5 pt 粗体 |
| 导出 | 300 dpi PNG（Word/PDF 用）+ SVG/PDF（矢量） |

**不要**加阴影、渐变、圆角、图标、跨列箭头。

---

## 2. 节点文字（逐字）与正文出处

| 节点 | 图上文字 | 对应正文 |
|---|---|---|
| E1 | Assume p₁, p₂, …, pₙ is a complete list of the primes | §3 ¶4 "Suppose the primes are p₁ through pₙ" |
| E2 | N = p₁p₂⋯pₙ + 1. No prime on the list divides N.（N itself need not be prime.） | §3 ¶4 "let N be their product plus one… No prime on the list divides N"；括注对应 §2 ¶1 / §3 ¶4 "The new number might itself be composite" |
| E3 | N has a prime factor not on the list, so the list was not complete | §3 ¶4 "N has a prime divisor outside the list" |
| U1 | Start from 1 + 1/2 + 1/3 + ⋯ | §3 ¶5 "It starts with the sum 1 + 1/2 + 1/3 + 1/4 + …" |
| U2 | Every positive integer has a unique prime factorisation | §3 ¶5 "every positive integer has a unique prime factorisation" |
| U3 | For each prime p: 1 + 1/p + 1/p² + ⋯ = p/(p−1) | §3 ¶5 "expanding the product of a geometric series for each prime" |
| U4 | The product over all primes equals 1 + 1/2 + 1/3 + ⋯ | §3 ¶5 "produces every reciprocal exactly once" |
| U5 | Finitely many primes give a finite product, but the series diverges | §3 ¶5 "If there were only finitely many primes… Their product would be finite, but the partial sums of the harmonic series grow without bound" |

结论条：**There are infinitely many primes.**（两列共用）

> 规则：图上每一句都必须在正文里找得到对应句。找不到，就是引入了新内容。

---

## 3. 视觉编码（每个选择都要能解释）

1. **圆点 = 一步**；同一列内圆点间距 = 这一步"跨"多大。
   左列间距 **18.5 mm**，右列 **9.5 mm**，刻意不等：欧几里得是三次大跨越，欧拉是五次小步。
2. **橙色实心 = 该路线的关键一步**：左边是 "+1"，右边是"乘积 = 级数"。
3. **两条脊线汇入同一灰条 = 同一结论**；**不画跨列箭头**，避免"谁包含谁 / 谁优于谁"。
4. 不写 "shortcut / faster / better / elegant"，不在图上作评价。

> 关于"左列三个点、正文却说 one move"：左列三点分别是**前提 / 关键一步（橙）/ 结果**，只有中间那个点是"移动"。若担心读者按点计数，可在图注第二句写成 "Euclid's route reaches the conclusion through a single construction"，与图上唯一的橙点严格对应。

---

## 4. 图注

> **Figure 3.** Two proofs that there are infinitely many primes. Euclid's route reaches the conclusion in one move that rules out every prime on a finite list; Euler's reaches it only after prime factorisation has been joined to an infinite series. The spacing of the steps shows how much each route asks the reader to carry, not which proof is better.

三句：①图是什么 ②两列各做了什么 ③图的读法限定。图注不计入正文字数，但不要用它补正文没有的论证。

---

## 5. 正文 callout

### 推荐版（33 词，放在 §3 ¶5 末句之后）

> Figure 3 shows why the two proofs cannot be ranked on a single scale: Euclid reaches the conclusion in one move, Euler only after prime factorisation has been joined to an infinite series.

然后接第 6 段原文 "In both pairs, what a reader can see at once is not everything the method has to offer."，不需要改。

- 词数：2,838 + 33 = **2,871**，仍在 3,000 内。
- 三件事齐备：先提图号 → 说图显示了什么关系 → 这句本身就在论证，不是"见下图"。

### 中性短版（28 词，若不想在段末先下判断）

> Figure 3 sets the two proofs side by side: Euclid reaches the conclusion in one move, Euler only after prime factorisation has been joined to an infinite series.

### 不要这样写

- "See Figure 3." / "As shown in the figure below."（图号不带论证）
- "Figure 3 shows the beauty of mathematics."（图不承担这个）
- 把图注原句抄进正文（图注与正文重复，等于浪费字数）

---

## 6. 编号与全套图

| 方案 | 构成 |
|---|---|
| **四图（默认）** | F1 方阵读法 / **F2 两条 π 路** / **F3 本图** / F4 宣称→核验 |
| 三图（省版面） | F1 方阵 / **F2 本图** / F3 宣称→核验 |

注意：旧方案里 π 图是 Figure 3、本图是 Figure 4；合并后 **π 图改为 F2，本图改为 F3，黎曼图改为 F4**，旧稿中的图号与 `插图建议.md` 的表格要同步改。

---

## 7. 禁止事项

- 把 N 写成素数（或让箭头指向 "N is a new prime"）。
- 跨列箭头、红/绿对照、"better/worse" 字样。
- 3D、阴影、渐变、PPT 图标。
- 引入正文没有的 ζ 函数、解析数论细节、"Euler product" 之类未解释术语。
- 在图上写评价词（beautiful / elegant / deep）。

---

## 8. 交稿前自检

- [ ] 图上每句都能在正文找到对应句
- [ ] 正文先出现 "Figure 3"，图紧随其后，图注在图下
- [ ] 黑白打印：橙点变灰点，仍与白点区分
- [ ] 图宽 = 正文栏宽，不跨页
- [ ] 图注 ≤ 3 句，含"不用于排名"的限定
- [ ] 图号、图注编号与正文一致（F2/F3/F4 已重排）
