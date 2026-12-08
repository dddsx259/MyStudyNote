# 给 Kane 换题信: 修改意见

> 范围: 只标严重语病, 用词不当, 逻辑错误, 事实错误.
> 不评语气, 篇幅, 要不要删例子, 或怎么组织全文.
> 日期: 2026-10-27

---

## 1. 主题句

原文:

> centred on the boundary of the beauty of mathematics and intuition

问题: 用词不当. `the boundary of the beauty of mathematics and intuition` 读不出主题. `boundary of` 挂在 `beauty` 上, `intuition` 又接在后面, 既不是「美的边界」, 也不是「直觉的边界」.

可改为:

> centred on where mathematical beauty and mathematical intuition stop being reliable guides

---

## 2. 假设句的搭配

原文:

> may reflect limits of human cognition and cultural preference, rather than a necessary feature of mathematics itself

问题: 搭配不当. `limits of A and B` 会把后半读成 `limits of cultural preference`. 文化偏好本身不是一种 limit.

可改为:

> may reflect limits of human cognition, and cultural preferences, rather than a necessary feature of mathematics itself

---

## 3. 假设把两类东西收成「品味」

原文:

> what often counts as "good mathematical taste" — geometric intuition, symmetry, elegant simplification

问题: 用词不当, 并带到后面的逻辑. `taste` 通常指审美判断. 几何直觉不是品味的一种. 破折号里第一项和后两项不是同一类.

可改为:

> what often counts as good mathematical taste or as reliable intuition — geometric intuition, symmetry, elegant simplification

后面每则例子只应对上其中一类. 见第 6, 7 节.

---

## 4. AI 数学: 做法被说错

原文:

> Recent AI work in mathematics (e.g. OpenAI-related results this year). Many advances appear to rely on large-scale algebraic search and brute-force computation, rather than the symmetry arguments and elegant reductions that human mathematicians often prize.

问题: 事实错误, 用词也不当.

- `brute-force` 指穷举. `algebraic search` 也不是 OpenAI 对这批结果的说法.
- OpenAI 在 2026 年 10 月 26 日公开的目录, 自己的说明是: 未发布的内部模型, 每个结果平均约三小时的 thinking compute, 大约 4000 道题, 收成 721 篇手稿, 373 个 family. 约 42% 的主要结果有 Lean 形式化. 他们把这些手稿称为 raw research data, 并写明未形式化的结果里可能有问题. 其中还有人为可读性改过的文本.
- 因此现在不能把这批输出写成已经成立的 `advances`, 也不能写成靠代数暴力搜索, 并且避开了对称论证. 目录里就有以对称猜想为对象的条目.

`this year` 和把 OpenAI 当作例子, 这两点可以留.

可改为:

> Recent AI work in mathematics, for example the manuscripts released from an OpenAI model in October 2026. OpenAI reports that an internal model produced them by extended reasoning, about three hours of thinking compute for a typical result, not by brute-force or algebraic search. Not all of the results have been formally checked, and OpenAI describes the manuscripts as raw research data. We would use this case to ask whether a result must come from a short, elegant reduction in order to count as mathematics worth checking.

---

## 5. Transformer: 「暴力」和「整个领域已经转向」

原文:

> the field has moved away from building models around elegant mathematical priors, and toward large-scale, "brute-force" training on big data

问题: 事实说过满, `brute-force` 用词不当.

- 训练不是穷举. 目标函数, 数据, 优化和架构仍是人选定的.
- Transformer 不是把数学先验拿掉了. attention, 缩放, 位置编码, 残差都是设计过的结构.
- `the field has moved away` 把一件仍在使用强先验的领域写成了整体转向. 能说的是: 一条现在很强的路线, 用大规模训练代替手写的, 针对具体任务的先验.

可改为:

> Briefly, one dominant line of work now trains large models on a great deal of data, instead of writing a strong prior for each task by hand. This is not brute force: the architecture, the objective, and the data are still chosen, and attention itself is a designed structure. We would use it to ask whether a design must encode an elegant prior in order to work.

---

## 6. Ramanujan: 语病, 以及 396 的身份

原文:

> His 1914 series for 1/π depends on large, "strange" coefficients, such as 1103 and 396, which is not conform to our mathematical intuition.

问题:

- 严重语病. `which` 若指 `coefficients`, 动词要用复数. `conform` 是动词, 不能放在 `is not` 后面. `is not conform to` 不成立.
- 事实错误. 1914 年的级数是
  $$\frac{1}{\pi}=\frac{2\sqrt{2}}{9801}\sum_{n=0}^{\infty}\frac{(4n)!}{(n!)^4}\frac{1103+26390n}{396^{4n}}.$$
  1103 是 $1103+26390n$ 里的常数项. 396 不是系数, 而是分母的底 $396^{4n}$. 26390 才是 $n$ 的系数.
- 逻辑错误. 这是一条很短的公式, 不能用来说明成果「不像短论证」. 1103 和 396 看起来突兀, 但它们来自模方程, 是高度特殊的常数, 不是直觉上不成立的数学. 这条级数后来被当作深刻而且漂亮的公式, 不能充当「违反审美理想仍然成功」的例子. 它只够支持更弱的一句: 常数可以在结构被看出之前显得奇怪.

可改为:

> Ramanujan. His 1914 series for $1/\pi$ is a short formula, but constants in it, such as 1103 and the base 396, look strange before their modular origin is known. The series was still deep and successful. We would use it to ask whether a result must display its structure in a form that immediately looks natural.

前一句 `do not look like the short, symmetric arguments` 建议删掉. 这则例子正好是短公式.

---

## 7. 空间填充曲线: `consistent`, 以及 `taste`

原文:

> They are consistent and are now a standard part of analysis. They offer a compact case in which a construction can succeed while violating both ordinary intuition and the taste for what a curve "should" look like.

问题:

- 用词不当. `consistent` 用于公理系统是否自洽. Peano (1890) 和 Hilbert (1891) 给出的是严格构造出来的连续满射. 这里该说构造成立, 不是系统 consistent.
- 逻辑错误. `what a curve should look like` 是「曲线应当是细的一维痕迹」这条直觉, 不是假设里的对称或优美化简. 这则例子支持「违反日常直觉不一定错」. 它没有支持「不美也可以成功」. `taste` 把两件事写成了一件.
- `pass through every point of a square`, `received as monsters`, `standard part of analysis` 可以留. `monster` 有 Mandelbrot 等人的用法, 不算事实错误.

可改为:

> They are rigorously constructed and are now a standard part of analysis. They offer a compact case in which a construction can succeed while violating the intuition that a curve is a thin one-dimensional trace.

---

## 不改的部分

- 非欧几何那一段: `seem false in ordinary experience`, 以及「过直线外一点可以有不止一条平行线」, 范围是对的. 没有把平行线说成会相交.
- 署名, CLO 1 的三项名称, 以及「先问方向、技术从简」这几句, 没有上述两类错误.
