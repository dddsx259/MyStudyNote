# dddsx 第七版 修改建议

对照文件: `dddsx 第七版.docx`
核对日期: 2026-11-30

段落按阅读顺序编号. 「第 n 节第 k 段」只数该节标题下的正文段, 不含图注. 每条都给出可直接替换的英文.

课程不要求参考文献另起一页. 正文约 2465 词 (含节标题, 不含图注和参考文献), 在 2000–3000 以内. 下面的替换不要成段加长.

---

## 必须改: 引文和事实

### 1. 第 3 节第 4 段: Hardy 的引号是合成句

位置: 以 "Euclid's proof shows what a proof can do with one move." 开头.

原文:

> This explains why Hardy said of it (1940 §§12, 18) that "it is of the first rank for unexpectedness, inevitability and economy".

问题: Hardy 没有写过这句. §18 的原话是, 欧几里得证明和 $\sqrt{2}$ 无理性的证明都有 "a very high degree of unexpectedness, combined with inevitability and economy". 「highest class」是他在另一处的评价, 不能和这三个词焊成一句引文. §§12, 18 这个节号也没有对着这句话核对过.

整句换成:

> This is why Hardy can say of this proof, together with the proof that the square root of 2 is irrational, that "there is a very high degree of unexpectedness, combined with inevitability and economy" (1940, §18).

### 2. 第 2 节第 5 段: Rota 的引号不是原文, 素数那句节号也不对

位置: 以 "Surprise by itself does not tell us how much a proof has achieved." 开头.

两处要改.

(a) 引号内 "A result may surprise the mathematician who finds little beauty in it" 不是 Rota 的句子. 他的意思是: 惊人的结果不一定被当成美的, 例子是 Morley 定理. p. 172 没有对着 *Synthese* 纸本核对, 不要留这个页码.

(b) "building blocks of arithmetic (1940 §§14, 18)" 不准确. Hardy 的原话是 primes are "the raw material out of which we have to build arithmetic". 这句话在他陈述欧几里得定理的那一节, 不在 §18. §18 只讲审美.

这一段的前四句换成:

> Surprise by itself does not tell us how much a proof has achieved. Rota rejects Hardy's stress on surprise: a result may astonish mathematicians without anyone counting it as beautiful. His example is Morley's theorem (Rota, 1997). Hardy does grant surprise and ingenuity to chess problems (1940, §11). What sets Euclid's proof apart, on Hardy's account, is partly that the primes are "the raw material out of which we have to build arithmetic" (1940).

后面从 "We take the disagreement..." 到段末可以留下. 若手头的编号版能查出 raw material 那一句的节号, 再把 (1940) 补成 (1940, §x). 查不到就不要写 §§14, 18.

### 3. 第 3 节第 5 段: Euler 那句把因果写反了

位置: 以 "Euler's proof of the same theorem..." 开头.

原文:

> this was later built on analytic number theory.

这句的语法是「这件事建立在解析数论之上」. 要说的是相反的关系.

从 "The road seems..." 到段末换成:

> The route looks out of proportion to the destination at first sight, but the divergence of the series says something about the supply of primes. Analytic number theory was later built on that connection. A modern reconstruction is not Euler's argument in every detail: his 1744 treatment of divergent series is not rigorous by present standards.

### 4. 第 4 节第 4 段: *Nature* 被安上了它没写的话

位置: 以 "A structural connection may be hard to spot..." 开头. 问题在后半, 从 "In November 2026" 起.

原文把两件事都挂在 (Nature, 2026) 上:

- Alpöge 的文稿被称作 "sketchy"
- Masullo 的论文 "was under major revision"

*Nature* 里 Andrew Granville 的用词是 "garbled", 不是 sketchy. "major revision" 是 Brian Conrad 对 *Scientific American* 说的, 不是 *Nature* 的句子. 现有那条 *Scientific American* 条目是 Alpöge 证明的核验报道, 没有核对到 Conrad 这句话, 不要借它来背书.

从 "In November 2026" 到段末换成:

> In November 2026 two claims of a proof of the Riemann hypothesis appeared. Levent Alpöge, a mathematician at Anthropic, said he had found one while working with Claude. Alessandro Maria Masullo circulated a separate draft written by a person (Nature, 2026). Neither claim had been checked through when those first reports appeared. In that article Andrew Granville calls Alpöge's short note "garbled." Masullo's manuscript was released as an unfinished draft, and it has not been certified as a proof. The documents alone did not settle the question: mathematicians reading Alpöge's sketch still had to work out how its steps fit together.

若以后核对到 Conrad 的原话和出处, 可以在 "unfinished draft" 后面加一句, 并在参考文献里单列那一篇. 现在不要加.

### 5. 第 4 节第 5 段: 25 万页被写成了可读证明的篇幅

位置: 以 "To turn the argument into prose..." 开头.

已核对的事实:

- Lean 库约 1700 万行, 175,187 个文件, 范围是 Riemann 猜想和 Dirichlet L-函数的广义 Riemann 猜想 (Alpöge, 2026; Rubinstein, 2026). 这两点可以留.
- 2026-11-21, Lean FRO 与 Mathlib Initiative 的联合声明是 full confidence, 并 certify 陈述和证明都正确. 文中 "very likely correct" 偏弱, 而且和「人类无法理解」接在一起, 好像核验本身仍悬着.
- 脚注里的 250,000 页不是一份已发表的可读论文. Alpöge 后来称这个数字是玩笑, 不能当成正式文稿的篇幅. Rubinstein 在 2026-11-22 有一份约 265 页的工作稿, 其中关键步骤仍指向 Lean 代码, 它不是那 25 万页的缩写定稿.
- 邓煜是 2026 年菲尔兹奖得主. 红星新闻的原意可以留: 25 万页不可能可读, 出现可读版本之前不评论. 500 页那句只是流传的微信截图, "attributed" 必须留着.
- 克雷研究所还没有把这个问题算作已解决. 不必展开, 但不要写成「证明已被数学界读懂」.

这一整段换成:

> Alpöge released the argument as a Lean library of about 17 million lines in 175,187 files, covering the Riemann hypothesis and its generalisation to Dirichlet L-functions (Alpöge, 2026; Rubinstein, 2026). On 21 November the Lean FRO and the Mathlib Initiative certified the statement and the proof (Lean FRO & Mathlib Initiative, 2026). A footnote in his note mentioned a write-up of more than 250,000 pages. That figure is not the length of a paper released for mathematicians to read, and a shorter working exposition still leaves key steps in the Lean code (Rubinstein, 2026). Yu Deng, a 2026 Fields Medalist, told Red Star News that 250,000 pages could not be readable, and that he would not comment until a readable version appeared (Red Star News, 2026). A WeChat screenshot attributed to him was blunter: he would not look until there was a version of 500 pages or less (Zhihu user, 2026). The formal check shows that a machine can certify a very long argument. It does not yet give mathematicians the ideas in a form they can teach or reuse. A proof whose ideas are not yet readable raises the question whether the value of a piece of mathematics depends, at least in part, on our capacity to understand it.

第 4 节第 6 段 ("Even after the formal checks are done...") 论点与改后的第 5 段一致, 可以不改.

---

## 格式

这些不改事实, 但交稿前应改. 课程没有规定字体和另起一页. 正文样式本身是 Times New Roman 12 磅, A4.

### 6. 第 1 节第 3 段末尾: 第 2 节标题粘在正文上

位置: 以 "We say that an elegant presentation..." 开头. 段末现在是:

> ...what these readers have reason to admire.2. What Hardy praises and what Rota asks us to explain

在 admire. 后面分段. 新段只留:

> 2. What Hardy praises and what Rota asks us to explain

这一段用 Heading 1. 前面的正文保持 Normal.

### 7. 大段正文被设成了 Heading 1

下列段落样式改回 Normal, 不要留在 Heading 1 (否则是 14 磅加粗, 和节标题分不开):

- 第 2 节全部五段正文 (从 "In A Mathematician's Apology..." 到 "Surprise by itself...")
- 第 4 节标题以下的正文 (从 "Mathematicians have reasons to be choosy..." 到 "Even after the formal checks...")
- 第 5 节标题以下的正文三段

真正的节标题保持 Heading 1: 第 1, 2, 3, 4, 5 节, 以及 References.

### 8. 三条图注缺编号, 第二条还有拼写错误

图都在, 图注样式是 Caption, 但编号丢了, 现在显示成 "Figure " 后面直接接文字.

- 第 1 节图, 图注改为: `Figure 1. The same 4×4 square can be read as nested odd-number borders or as a chessboard. The border representation preserves how the square grows.`
- 第 3 节第一幅图, 图注改为: `Figure 2. Two methods of approximating π.` 删掉 "approxmating PI".
- 第 3 节第二幅图, 图注改为: `Figure 3. Two proofs that there are infinitely many primes.`

正文里的 "Figure 1" "Figure 2, left panel" "Figure 2 right panel" 已经写了编号, 改完图注即可与之对应.

### 9. 参考文献: 不必另起一页; 要补斜体和悬挂缩进

课程只把 bibliography 排除在词数之外, 没有要求另起一页. References 可以紧接第 5 节. 只有组里决定全文按 APA 第 7 版学生论文排版时, 才另起一页.

条目已大致按字母序, 链接和卷期大体能对上. 要补的是版式:

- 书名、期刊名、卷号用斜体. 现在全文几乎没有斜体, 正文里的 *A Mathematician's Apology* 也要斜体. 文章题名不用斜体.
- 每条悬挂缩进 (左缩进约 0.5 英寸, 首行再凸出).
- 正文夹注补逗号, 与 (1940, §10) 对齐:
  - 第 2 节第 2 段: `(1940 §18)` 改为 `(1940, §18)`
  - 第 3 节第 2 段: `(Archimedes, 1897 Proposition 3)` 改为 `(Archimedes, 1897, Proposition 3)`

*Scientific American* 那一条不必改题名. 网页现在的标题就是 "The AI Riemann hypothesis proof is true, independent mathematicians confirm". 网址里的 almost-certainly-true 是旧标题留下的 slug, 保留原网址.

---

## 建议改, 不改也不构成事实错误

### 10. 第 2 节第 3 段: 句子不通

位置: 以 "Rota separates elegance of a lecture..." 开头. 末句:

> ...but the second presentation is easier into the mathematics.

改为:

> ...but the second presentation makes the mathematics easier to follow.

### 11. 口语缩写

学术正文里把这些展开. 不逐句重写, 只替换单词:

| 位置 | 原文 | 改为 |
|---|---|---|
| 第 2 节第 2 段 | doesn't | does not |
| 第 2 节第 5 段 | doesn't | does not |
| 第 3 节第 4 段 | don't | do not |
| 第 3 节第 5 段 | doesn't, isn't | does not, is not |
| 第 4 节第 5 段 (若未按第 5 条整段替换) | couldn't, wouldn't | could not, would not |

---

## 核对后不用改

- 第 1 节: 前四个奇数之和等于 $4^2$; 4×4 外面再加一圈是 9 块.
- Hardy: "Beauty is the first test" (1940, §10); 象棋比较在 §11; unexpectedness / inevitability / economy 在 §18, 但必须用第 1 条里的原句.
- 阿基米德: $3 + 10/71 < \pi < 3 + 1/7$, Heath 1897, Proposition 3.
- 祖冲之的七位小数写成 "later accounts" 是对的, 那是后世记载.
- Ramanujan 1914 级数中的 9801, 26390, 1103; 首项约六位小数, 之后大约每项再加八位.
- Euler, *Commentarii academiae scientiarum Petropolitanae*, 9, 160–188 (1744), E72.
- Kleene, *Transactions of the American Mathematical Society*, 53(1), 41–73 (1943). 文中已说明那三个例子不是在给语句定形式层级.
- Alpöge 在 Anthropic, 与 Claude 合作; 文件数和 Dirichlet L-函数的范围见第 5 条.
- 邓煜, 2026 年菲尔兹奖; 红星新闻与「attributed」的微信截图, 限定语要保留.
- Rota 文中确有: 美与讲课的优雅不是一回事; Weyl 的一致分布证明可以讲得优雅或不优雅; "What is this good for?" 问的是 enlightenment, 不是应用清单; 学会之后会忘掉吃过的苦. 这些论点可以留, 不要替他加引号.
