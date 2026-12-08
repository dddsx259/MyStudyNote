# Presentation Script Part 3 & 4 — 修订成稿 v2

> **基础**: 以 `Presentation_Script_Part3_4_EN_final.md` 为底稿, 综合 GPT Astra 审阅意见与本轮自评修订.
> **主要改动**:
> - Part 3: 修正 π 的夹逼对象(周长而非面积)、拉马努金级数为 1/π、欧几里得构造的是新素因子而非新素数、弱化欧拉证明对素数分布的论断; 祖冲之改为放在刘徽割圆术传统下, 不与阿基米德并列为"独立相同发现".
> - Part 4: 删除算术层级正式框架与"三层阈值"断言, ε–δ 改为"依赖关系"的例子; 删除未经核实的 2026 AI 具体案例, AI 改为开放性问题与一般性陈述; 整段主题从"AI 已突破人类认知边界"改为"证明改写如何使数学可理解、可交流、可传承".
> **语速**: 约 140 词/分; Part 3 ≈ 3:10, Part 4 ≈ 3:00, 合计 ≈ 6:10.

| 部分 | 时长 · 约词数 |
| :--- | :---: |
| **Part 3** (Slides 11–18) | **3:10 · ~430** |
| **Part 4** (Slides 19–24) | **3:00 · ~340** |
| **合计** | **6:10 · ~770** |

---

## Part 3: Verification and Explanation (Slides 11–18)

### Slide 11 · [开场 · 6s]

Hi everyone, I'm Tim. I'll now use two pairs of mathematical examples to make our argument more concrete.

---

### Slide 12 · [π 的问题 · 10s]

We first consider the long-standing problem of approximating pi — the ratio between a circle's circumference and its diameter.

---

### Slide 13 · [阿基米德与中国割圆术 · 35s]

More than two thousand years ago in Greece, and later in China, mathematicians used inscribed and circumscribed polygons to estimate pi. Archimedes showed that the perimeters of these polygons bracket the circumference of the circle. Since the circumference is two pi r, these bounds give lower and upper bounds for pi. Doubling the number of sides tightens the bounds. The calculations are laborious, but the geometric idea is transparent: the gap between the two bounds measures the remaining uncertainty. In China, Liu Hui developed related polygonal methods, and Zu Chongzhi extended them to obtain pi accurate to seven decimal places.

---

### Slide 14 · [拉马努金级数 · 40s]

Ramanujan later found rapidly convergent series for one over pi. The formula on the screen is one of them: keeping just its first term already gives pi correct to six decimal places. The constants in the formula — 1103, 26390, 396 — look arbitrary if we only see the final expression. Their meaning becomes clearer only through the theory of modular equations and elliptic functions behind the formula. It may not look elegant in the same immediate, geometric sense as the polygon method, but its unusual appearance does not make it mathematically shallow.

---

### Slide 15 · [素数问题 · 12s]

We next turn to a classical question in number theory: are there infinitely many primes? Their irregular distribution makes the question natural, even though their importance extends far beyond pure mathematics.

---

### Slide 16 · [欧几里得 · 22s]

Euclid gave a proof by contradiction. Assume the primes are p1 through pn, and form N as their product plus one. No prime on the list divides N, so N has a prime divisor outside the list — contradicting the assumption that the list was complete. When I first met this proof in school, its recurrence in every number theory textbook struck me: it communicates a deep idea with almost no machinery.

---

### Slide 17 · [欧拉 · 30s]

Euler used the Euler product not only to prove that there are infinitely many primes, but to connect prime factorisation with the harmonic series. Unique prime factorisation lets us organise the reciprocals of integers through an infinite product over the primes. If there were only finitely many primes, this product would stay bounded, but the harmonic series diverges — a contradiction. The proof is less immediate than Euclid's, but it reveals a new connection between number theory and analysis, the kind of connection that later became central to analytic number theory.

---

### Slide 18 · [Part 3 小结 · 20s]

These two pairs of examples show that concise presentation can make an idea easier to grasp, but mathematical depth does not always appear in a concise or immediately beautiful form. Elegance of presentation and depth of content are distinct qualities. The question is therefore not only whether a proof looks elegant, but what its form helps us understand.

---

## Part 4: Why Presentation Matters — and What AI Changes (Slides 19–24)

### Slide 19 · [问题引入 · 10s]

Our next question is this: if elegance is not a reliable measure of mathematical depth, why does presentation still matter so much?

---

### Slide 20 · [可压缩性与可理解性 · 18s]

One reason is that a proof has to be understood by someone other than its author. A short proof may be easy for an expert to remember, but difficult for a beginner to reconstruct. Adding an intermediate step may make a proof longer while making its central idea clearer.

---

### Slide 21 · [ε–δ 作为依赖关系的例子 · 30s]

The epsilon-delta definition of a limit illustrates this. Its difficulty does not come from any one symbol. The reader has to keep track of several dependencies at once: for every positive epsilon, we choose a positive delta, and this delta controls which values of x are allowed. Clear notation and careful ordering help the reader manage these dependencies. This is not a claim that people can understand only a fixed number of logical layers — it is a claim about how exposition supports understanding.

---

### Slide 22 · [改写证明的作用 · 28s]

This is also why rewriting a proof matters. A rewrite may introduce symbols only when they are needed, separate the main idea from technical details, or explain the intuition before giving the formal argument. It may not change the theorem, but it can change who is able to understand and reuse it. Hardy's economy and Rota's enlightenment meet here: the same mathematics, presented differently, reaches different readers.

---

### Slide 23 · [AI 作为开放问题 · 36s]

AI makes this question even more interesting. AI systems can sometimes help search across different areas of mathematics, or maintain long symbolic derivations. But a long derivation is not automatically a correct proof, and a surprising connection is not automatically a significant one. Human mathematicians still need to verify the argument, explain its key idea, and judge what it contributes. This fits our earlier distinction: a system may supply a contribution, but turning that contribution into something a reader can understand still requires the work of presentation.

---

### Slide 24 · [回扣与交接 · 22s]

Returning to our argument: elegance is valuable because it makes mathematical relationships easier to see, communicate, and remember. But it is not a substitute for correctness, depth, or significance. A proof may be difficult to appreciate at first and still reveal an important connection. Next, Ryan will bring these points together in our conclusion.

---

# 插图指南

## 总原则

1. **一图一概念**: 每张图只承载一个核心论点, 避免装饰性插图.
2. **自含(self-contained)**: 图上标注充分, 不听演讲也能看懂.
3. **风格统一**: 全组 slides 用同一色系(建议中性灰 + 一个强调色)、同一字体族、同一描边粗细. 线条图优先, 避免照片式渲染干扰数学内容.
4. **高对比**: 投影环境下浅色背景 + 深色线条最稳; 关键量(如 π 的夹逼区间)用强调色高亮.
5. **来源**: 非原创图必须标注出处(作者/年份/链接); 改绘自经典文献的图写 "after Archimedes, redrawn".
6. **尺寸**: 图占 slide 宽度不超过 60%, 两侧留白放口述要点; 数学符号在图内至少 24pt.

## 逐 Slide 插图建议

### Slide 12 — π 的定义
- **建议**: 一张极简图——一个圆, 标注 circumference C 与 diameter d, 中间写 π = C/d.
- **作用**: 把 π 锚定为周长与直径之比, 为 Slide 13 用多边形周长夹逼圆周长铺路.
- **风格**: 单色线稿, 仅圆与直径两条线 + 两个标签.

### Slide 13 — 多边形夹逼 ★核心图
- **建议主图**: 同心圆 + 内接正六边形 + 外切正六边形, 三者用不同线型(实线/虚线/点线)区分; 用强调色填充内接与外切之间的"夹逼区域", 直观显示"gap = 剩余不确定度".
- **建议辅图(可选, 同 slide 右侧并排)**: 把同一构造画两次——6 边形版与 12 边形版, 让"边数翻倍 → gap 缩小"一眼可见.
- **避免**: 不要画面积填充式(把多边形涂实), 会与"周长夹逼"的叙述冲突.
- **历史**: 不需要把阿基米德与祖冲之画像并列; 若要体现跨文化, 用一条小时间轴(阿基米德 公元前3世纪 — 刘徽 3世纪 — 祖冲之 5世纪), 三行字即可, 不喧宾夺主.

### Slide 14 — 拉马努金公式
- **建议**: 公式本身大字居中排版(不必配图). 若要可视化收敛速度, 用一张极简对比表:
  - 多边形法: 96 边 → π ≈ 3.14 (2 位小数)
  - 拉马努金级数: 1 项 → π ≈ 3.14159273 (8 位), 2 项 → 17 位
- **作用**: 数字差距本身比任何图都更有冲击力, 直接支撑"效率极高".
- **避免**: 不要画椭圆曲线/模形式示意图——技术细节超出本 slide 40 秒的承载力, 反而让听众失焦.

### Slide 15 — 素数问题
- **建议**: 一条数轴, 素数位置用强调色点标出(2,3,5,7,11,13,17,19,...), 直观显示"分布不规则". 不需要图也行, 若 slide 已有标题足够.

### Slide 16 — 欧几里得构造
- **建议**: 一个极小的"列表 → N → 新素因子"流程示意:
  - 列表: {2,3,5,7,11,13}
  - N = 2·3·5·7·11·13 + 1 = 30031
  - 30031 = 59 × 509 → 59, 509 不在列表中
- **作用**: 用具体数字落实"N 不一定是素数, 但必有不在列表中的素因子"这一关键修正.
- **避免**: 不要写 "N 是素数" 这类常见错误表述.

### Slide 17 — 欧拉乘积
- **建议**: 公式大字居中: 调和级数 = ∏_p (1/(1-1/p)). 可选辅图: 把调和级数按 1/3+1/4 ≥ 1/2, 1/5~1/8 ≥ 1/2, 1/9~1/16 ≥ 1/2 ... 分组, 用括号逐组框出, 标注 "每组 ≥ 1/2", 直观显示发散.
- **作用**: 把"为何调和级数发散"做成可视, 让"若素数有限则乘积有限 → 矛盾"的逻辑链听众能跟得上.

### Slide 18 — Part 3 小结
- **建议**: 一张 2×2 矩阵图——
  - 横轴: 呈现透明度(左: 透明 / 右: 不透明)
  - 纵轴: (上: 即时理解 / 下: 结构深度)
  - 四格填入: 阿基米德(透明/即时)、拉马努金(不透明/结构深度)、欧几里得(透明/即时)、欧拉(不透明/结构深度)
- **作用**: 一图收束 Part 3 的全部对照, 并自然引出 Part 4 的"为何仍需透明呈现".

### Slide 19 — 问题引入
- **建议**: 无需图, 或仅一句大字问题居中. 让听众的注意力全在问题上.

### Slide 20 — 可压缩 vs 可理解
- **建议**: 同一证明的两种排版对照(左右两栏):
  - 左栏"专家版": 3 行紧凑推导
  - 右栏"初学者版": 6 行, 每步加一句解释
- **标注**: 两栏标 "same theorem, different readers".
- **作用**: 把"短≠优雅、长≠不优雅"做成可视对照.

### Slide 21 — ε–δ ★核心图
- **建议**: 经典 ε–δ 示意图——
  - 函数曲线 f(x) 趋近极限 L
  - y 轴上画 L 的 ε-带(强调色填充)
  - x 轴上画 a 的 δ-带
  - 用箭头标出依赖关系: ε → δ → 允许的 x 范围
- **关键**: 在图上用三个标注箭头显式画出"ε 决定 δ, δ 决定 x"的依赖链, 这正是口述要强调的"dependencies".
- **避免**: 不要标"Layer 3 / Π³₀"这类算术层级符号——已从讲稿删除, 图上也不能残留.

### Slide 22 — 改写的作用
- **建议**: 一条三步流程箭头:
  - 原始证明 → "引入符号只在需要时" → "分离主思想与技术细节" → "先直觉后形式" → 改写版
  - 标注: "theorem unchanged; readers changed"
- **作用**: 把"改写不改变定理, 改变的是谁能理解"做成一目了然的因果链.

### Slide 23 — AI
- **建议**: 一个抽象的"人机分工"循环图(不要任何 2026 具体案例的标识):
  - AI: 生成长推导 / 跨领域检索(画成一个齿轮或方块)
  - 箭头 → 人类: 验证 / 提炼核心思想 / 判断贡献(画成一个标注框)
  - 人类 → 回到 AI: 反馈与下一轮
- **标注**: "contribution ≠ understanding" 居中.
- **关键纪律**: 不写任何具体年份、机构名、猜想名, 除非你们已逐条核验过来源(论文/作者/状态/链接). 在未核验前, 抽象图比具体案例更安全也更有说服力.

### Slide 24 — 总结
- **建议**: 回扣 Slide 1 的方砖图(由组友 Part 1 已用), 但加两条标注:
  - 一条指向"边框排列"——标注 "elegant presentation → see & share"
  - 一条指向"瓷砖本身的结构"——标注 "depth → what it connects to"
- **作用**: 全篇首尾呼应, 把 Part 3-4 的论点拉回 Part 1 的视觉锚, 听众一图记住全文.

---

# 修订说明(供组内参考, 不上台)

## 我与 GPT Astra 意见一致的修正
1. **欧几里得**: N = p1...pn + 1 不一定本身是素数, 保证的是"存在不在列表中的素因子". 这是教材常见错误, 必须改.
2. **拉马努金**: 公式收敛到 1/π 而非 π; "roots of modular equations" 过度简化, 改为"与模方程、椭圆函数有关".
3. **π 的夹逼对象**: 内接/外切多边形的周长夹逼圆周长, 经 C = 2πr 才得到 π 的界; 不是直接夹逼圆面积或 π 本身.
4. **算术层级**: 原稿对算术层级的使用不正式(它定义在自然数算术公式上, ε–δ 涉及实数与函数, 不能直接归为 Π³₀); "三层以上人类就不能处理"是没有依据的硬阈值. 已删除该框架, ε–δ 改为"依赖关系"的诚实例子.
5. **未核实的 2026 AI 案例**: 在没有正式论文、作者、链接、同行评议状态前, 不应在正式 presentation 中断言"OpenAI 证伪了单位距离猜想/ETH". 已改为一般性陈述. 若组内已掌握可靠来源, 可在核验后酌情加回一个具体案例——但必须能在 Q&A 给出论文题名与链接.

## 我与 Astra 略有不同、采取折中的地方
1. **祖冲之**: Astra 建议弱化为"中国数学家发展了相关方法". 我保留祖冲之的名字但明确放在"刘徽割圆术传统"下, 不与阿基米德并列为"完全独立相同发现"——这样既体现跨文化(回应 CLO 2), 又符合史实(刘徽→祖冲之是传承关系, 中希两传统无已知接触才算"独立").
2. **欧拉与解析数论**: Astra 认为"催生了解析数论"过强. 我改为"the kind of connection that later became central to analytic number theory", 保留历史方向但不当成单证明的直接产物.
3. **AI 主题**: Astra 建议几乎删除 AI. 我保留 AI 作为开放性问题(Slide 23), 因为完全删除会让 Part 4 失去与 2026 年语境的连接, 且"AI 辅助数学"本身是真实且可辩护的; 但严格限制为一般陈述, 不依赖任何具体未核验事件.
4. **"我小学学奥数"**: Astra 说不必删但不应作为美感证据. 我保留为个人体验("its recurrence struck me"), 不作为论证, 维持演讲的人味.

## 仍需你们自行核验的项
- 任何打算加入的具体 AI 案例: 论文题名、作者、预印本编号、是否经同行评议或形式化验证、结果究竟是 proof / disproof / AI-assisted claim.
- 祖冲之多边形边数(24,576)与精度(7 位小数)的来源: 若讲稿中提到具体数字, 幻灯备注里要有可查出处.
- 阿基米德 96 边形与 223/71 < π < 22/7 的出处: 标准, 但备注留 Heath 译本引用.
