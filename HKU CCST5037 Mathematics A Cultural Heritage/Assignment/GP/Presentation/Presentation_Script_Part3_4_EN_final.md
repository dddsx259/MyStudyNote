# CCST5037 GP Presentation Script: Part 3 & Part 4 (成稿)

> **用途**: 上台口述终稿 (已按修订意见改完).
> **语速**: 约 140 词/分; Part 3 ≈ 3:05, Part 4 ≈ 3:20, 合计 ≈ 6:25; 含翻页/指屏约 **7:00**.
> **读法约定**: 所有数学式在英文稿中已展开为口语读法 (如 `pi r squared`, `for all`, `epsilon greater than zero`). 中文对照仅供备忘, 上台以英文为准.

| 部分 | 时长 · 约词数 |
| :--- | :---: |
| **Part 3** (Slides 11–18) | **3:05 · ~425** |
| **Part 4** (Slides 19–24) | **3:20 · ~461** |
| **合计** | **6:25 · ~886** |

---

## Part 3: Verification and Explanation (Slides 11–18)

### Slide 11
6s

Hi everyone, I'm Tim. Let me walk you through some mathematical examples to ground our argument. (Press)

*大家好, 我是 Tim. 让我用几个数学例子来支撑我们的论点.*

---

### Slide 12
10s

We first consider a centuries-old problem: approximating **pi**, a key constant throughout the history of mathematics. (Press)

*我们先看一个有数千年历史的问题: 计算 pi——圆的周长与直径之比, 也是整个数学史上极为重要的常数.*

---

### Slide 13
35s

Thousands of years ago, (Press)Zu Chongzhi in China and (Press) Archimedes in Greece both noticed that (Press) as a polygon's sides increase, its shape approaches a circle. (Press) They used an inscribed and a circumscribed polygon to trap the circle's area from below and above (Press) which gives upper and lower bounds for **pi**. This method of exhaustion vividly displays the geometric relation between polygons and the circle in the limit — tedious to compute, but beautifully elegant. (Press)

*数千年前, 中国的祖冲之和古希腊的阿基米德都注意到, 多边形边数越多, 形状就越接近圆. 他们用内接与外切多边形从上下两侧夹住圆的面积; 由于圆面积是 pi r squared, 由此可得 pi 的上下界. 这种穷竭法直观展示了极限意义下多边形与圆的几何关系——计算虽繁, 却极为优雅.*

---

### Slide 14
40s

In more recent times,(Press) Ramanujan discovered (Press) seven infinite series, that each converge to **pi** with extraordinary efficiency. These are not random inspiration but the fruit of deep research in analytical number theory. The most famous, and the one that baffles outsiders, is this equation. (Press) It contains numbers that look arbitrary and strange like 9801, 1103. Studied carefully, they're roots of certain modular equations. Colloquially "lacking elegance" — yet that doesn't diminish the profound mathematics within it. (Press)

*近代, 拉马努金发现了七个无穷级数——对无穷序列的求和——每个都以极高效率收敛到 pi. 这些并非灵机一动, 而是他解析数论深研的成果. 其中最著名, 也最令外行困惑的, 就是这个方程. 其中有许多看似随意而奇怪的数字: 九千八百零一, 一千一百零三. 仔细研究可知, 它们是某些模方程的根. 通俗地说"缺乏美感"——但这并不妨碍它内在深刻的数学.*

---

### Slide 15
12s

Consider another problem: are there infinitely many primes? Primes have wide-ranging uses, but their distribution is irregular — so people naturally asked whether the supply is infinite. (Press)

*再看另一个问题: 素数是否有无穷多个? 素数只能被一和它本身整除. 素数用途广泛, 但分布不规律——于是人们自然会问: 素数是否无穷.*

---

### Slide 16
20s

(Press) Euclid gave a remarkably elegant proof by (Press) contradiction. Assume only finitely many primes exist, we can (Press) construct a new prime, which is a contradiction to the assumption. When I studied olympiad maths in primary school, this proof appeared in almost every number theory textbook, which shows how elegant and simple it is. (Press)

*欧几里得给出了一个非常优雅的反证法. 假设素数有限, 把它们全乘起来再加一. 这个新数必然含有不在原列表中的素因子——矛盾. 我小学学奥数时, 几乎每本数论教材都有这个证法. 足见其优雅与简单.*

---

### Slide 17
30s

(Press) Euler used the (Press) Euler product not only prove that primes are infinite, but also give some property of their distribution. (Press) Through this proof Euler first linked number theory with analysis, giving rise to analytical number theory. The derivation is cumbersome and needs substantial background — profound, but not conventionally elegant. (Press)

*欧拉用欧拉积与调和级数的发散性, 不仅证明了素数无穷, 还给出了素数密度的性质——不严谨地说, 素数比平方数更多. 正是借由这份证明, 欧拉首次把数论与分析学联系起来, 催生了解析数论. 其推导繁琐, 且需大量背景知识——深刻, 但按传统标准并不优雅.*

---

### Slide 18
20s
Connecting back to our argument: these two examples show that elegant, concise forms help understanding, but many forms carry profound essence, yet look neither beautiful nor concise. Elegance of presentation and depth of content are distinct qualities — a proof can do well at one while limited in the other. (Press)

*回到我们的论点: 这两个例子说明, 优雅简洁的形式能帮助理解, 节约思考. 但同样有许多形式蕴含深刻本质, 看起来却既不美也不简. 表达的优雅与内容的深度是两种不同的品质——一个证明可以在一方面出色, 而在另一方面受限. *

---

## Part 4: Why Humans Crave Elegance — Arithmetical Hierarchy & Cognitive Limits (Slides 19–24)

### Slide 19 · [3:05–3:15 · ~10s · Part 4 开场]

Our next question: if elegance isn't a reliable indicator of depth, why do humans still crave it so strongly? We'll use the Arithmetical Hierarchy and Cognitive Limits to explain. (Press)

*那么下一个问题是: 如果优雅不是深度的可靠指标, 为何人类仍如此渴望它? 我们将用算术层级和认知边界来解释.*

---

### Slide 20 · 算术层级三层例子

**[3:15–3:30 · ~15s · 定义引入]**

The Arithmetical Hierarchy (Press), introduced by Stephen Cole Kleene in nineteen forty-three, describes the logical complexity of a proposition. Roughly, it counts how many times the logical quantifiers **"for all"** and **"there exists"** alternate.

*算术层级由 Stephen Cole Kleene 于一九四三年提出, 用于描述命题的逻辑复杂度. 粗略地说, 它通过量词"对所有"与"存在"的交替次数来衡量复杂度.*

**[3:30–3:40 · ~10s · 第 1 层]**

Layer one (Press), **Pi-zero-one**, is a single **"for all."** For example: "For all students in HKU, they are all excellent!" — easy to understand.

*第 1 层, Pi-zero-one, 是单个"对所有". 例如: "对港大所有学生, 他们都很优秀!"——一眼即懂.*

**[3:40–3:50 · ~10s · 第 2 层]**

Layer two (Press), **Pi-zero-two**, is **"for all… there exists…":** "For all students in HKU, there exists someone who likes playing games." Still not hard, right?

*第 2 层, Pi-zero-two, 是"对所有……存在……": "对港大所有学生, 都存在一个喜欢打游戏的人." 还不难, 对吧?*

**[3:50–4:00 · ~10s · 第 3 层]**

Layer three (Press), **Pi-zero-three**, adds one more nesting: "For all students in HKU, there exists someone who likes playing games, and all of them use HK servers." A little more complex. (Press)

*第 3 层, Pi-zero-three, 再加一层嵌套: "对港大所有学生, 都存在一个喜欢打游戏的人, 而他们全都用香港服务器." 开始有点复杂了.*

---

### Slide 21 · ε-δ 实例

**[4:00–4:15 · ~15s · ε-δ 实例]**

Here is another example, (Press) from MATH twenty-two forty-one Introduction to Mathematical Analysis, which I'm taking this semester. The **epsilon-delta** definition of a limit (Press) is Layer three. (Press)

*这里还有一个例子, 来自我这学期在上的 MATH2241 数学分析导论. 极限的 epsilon-delta 定义是第 3 层——三个交替的量词: "对所有 epsilon 大于零, 存在 delta 大于零, 对所有满足……的 x".*

**[4:15–4:25 · ~10s · 学术免责]**

The full definition of Arithmetical Hierarchy is far more complex; we've only sketched enough to support the argument that follows.(Press)

*完整定义远比这复杂, 我们只粗略介绍了足以支撑后续论述的部分.*

---

### Slide 22 · 回到论点 + AI 钩子

**[4:25–4:50 · ~25s · 回到论点]**

Once logical nesting exceeds three layers (Press) — like the **epsilon-delta** definition — it becomes very hard for people to handle. Our HKU gamer example was manageable only because it used informal shorthand; in an imprecise sense, that's also the essence of mathematical definitions.  This is why humans pursue brevity and elegance: overly complex propositions are hard to think through, let alone understand.

*一旦逻辑嵌套超过 3 层——比如 epsilon-delta 定义——人们就很难处理了. "港大游戏玩家"的例子之所以好懂, 只因用了大量简略词; 不精确地说, 这也是数学定义的本质. 这就是为什么人类追求简洁与优雅: 过于复杂的命题, 多数人难于思考, 更难于理解.*

**[4:50–5:00 · ~10s · 转折钩子]**

But — it's not a problem for AI. (Press) Honestly, right now I really do want to surrender to AI.

*但是, 对 AI 来说, 这根本不是问题. 说真的, 我现在真的想向 AI 投降了.*

---

### Slide 23 · 双引擎 + 2026 实证

**[5:00–5:30 · ~30s · 双引擎]**

For AI on mathematical problems, there are two engines. (Press)
Engine A: (Press) vast cross-disciplinary knowledge — modern LLMs train on data a human couldn't read in thousands of years, and can recall and apply knowledge across fields. 
Engine B: (Press) handling far more complex logic. A long chain of quantifier-stacked propositions is hard for humans to handle, but for a hundreds-of-billions-parameter LLM, it's just a matter of computing attention, just some matrix multiplications. (Press)

*对于 AI 做数学, 有两个引擎. 引擎 A: 广博的跨学科知识——现代 LLM 的训练数据一个人几万年都读不完, 能跨领域调用知识. 引擎 B: 处理更复杂的逻辑. 一长串量词叠加的命题对人类很难, 但对几百 B 参数的 LLM 来说, 只是算一下注意力的事.*

**[5:30–6:10 · ~40s · 2026 实证案例]**

This year, AI results have burst forth. (Press) Take OpenAI's disproof of the Unit Distance Conjecture in June this year.
(Press) On the knowledge side, AI imported algebraic number theory into a planar geometry problem. 
(Press) On the logic side, it sustained deep reasoning chains to establish what Bloom called "valid" and Gowers called a "milestone." 

Then on October, OpenAI disproved the Exponential Time Hypothesis, or **E-T-H**. Three pillars of complexity analysis in Theoretical Computer Science — a field I'm fond of — have now essentially fallen to OpenAI and Anthropic. (Press)

*今年 AI 的数学成果井喷. 以二零二六年六月 OpenAI 证伪单位距离猜想为例: 知识上, AI 把代数数论引入平面几何问题, Alon 和 Litt 称其 "clever"; 逻辑上, AI 维持深度推理链, Bloom 确认 "valid", Gowers 称为 "milestone". 接着十月二十六日, OpenAI 证伪了指数时间假设 (E-T-H). 至此, 我喜欢的理论计算机科学 (T-C-S) 复杂度分析的三大基石, 基本都被 OpenAI 和 Anthropic 攻下.*

---

### Slide 24 · [6:10–6:25 · 回扣 + 交接]

**[6:10–6:20 · ~10s · 回扣论点]**

Returning to our argument: humans pursue elegant, concise representations because we handle only less complex logic. But complex propositions can equally embody profound meaning — and AI's mathematical achievements demonstrate exactly that.

*回到论点: 人类追求优雅简洁的表达, 是因为我们只能处理不太复杂的逻辑. 但复杂的命题同样能蕴含深刻意义——AI 的数学成就正是明证.*

**[6:20–6:25 · ~5s · 交接 Ryan]**

Next, Ryan will give a conclusion of our research. (Press) 

*接下来由 Ryan 为我们的研究做总结.*

---
