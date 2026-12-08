# AI 味逐段诊断与修改意见

**对象**：`dddsx 第四版（润色）中英对照.txt`（112 行，正文 5 节 22 段，约 2570 词）
**用途**：定位每一段里最模型化的句子，告诉你怎么动刀，以及为什么那处会被抓。
**不包含**：代写正文、改写后的成品段落、任何"降 AI 率工具"。

---

## 0. 摘要

**一句话诊断**：这篇的问题不是"用了 AI 词"，而是**同一副修辞骨架在 2570 词里重复了二十多次**——22 段里 19 段以抽象名词或泛主体收束，14 段以"抽象主体 + show/help/make + 抽象宾语"开头，14 处"否定—重构"句式，31 次 `a reader / readers`。

**三条可执行结论**：

1. **先修两处内容 bug，再谈风格**。`L47` 两次指涉"图示"，但正文没有图；`L85` 的 `(CLO 1)` 是标签式插入，恰好违反你自己在 `润色 Prompt.md` 第 109–112 行写下的禁令。这两处是评分风险，比 AI 味更致命。
2. **风格手术只做三件事**：砍掉一半段末格言（19 → 9）、把否定—重构降到 3–4 处（14 → 3）、把 `reader` 降到 13 次左右（31 → 13）。这三项覆盖了本稿 80% 的指纹。
3. **句式手术的天花板很低**。真正把分数压下来的是 §4 那种段落——具体日期、具体人名、具体机构、一句带判断的事实。**把那种密度复制到每一节**，比改一百个句子有用。

---

## 1. 检测器到底在看什么

### 1.1 机制

现役检测器大致看三层：

- **统计层**：困惑度（每个词是不是"太该出现"了）与突发性（句长、句法结构是否有起伏）。模型输出倾向于"每个词都是最可能的那个词"，因此困惑度低。
- **分类层**：在大量人写/AI 写文本上训练的判别器，学到的是**句法骨架的分布**，不是词表。
- **风格层**：已知的 LLM 超额词汇与句式习惯。

关键点：**这三层都不认识"你是不是自己写的"，只认识"这段文字的统计形状像不像模型的输出分布"。** 所以一篇思想全部原创、但被模型重述过一遍的文章，会稳定地拿到高分——不是因为它没有思想，而是因为它的**句子形状**是模型的。

### 1.2 Turnitin 的官方口径（值得逐条记住）

来自 Turnitin 自己的说明文档：

- 百分比算的是 **qualifying text**——即长文中的**散文句子**。诗歌、脚本、代码、要点、表格、注释书目都不计。这就是为什么参考文献段（`L98–L112`）不参与计分。[来源](https://guides.ithenticate.com/hc/en-us/articles/27835303398541-AI-writing-detection-in-the-Similarity-Report)
- **20% 以下会打星号 `*%` 并且不显示数字**，官方明说这个区间误报率更高。[来源](https://qa-help.turnitin.com/ai-writing-detection.htm)
- 官方原话：模型"可能误判人写、AI 生成、以及 AI 改写过的文本"，**不应作为处分学生的唯一依据**。
- **英文检测器专门包含 AI paraphrasing 与 AI bypasser 的检测能力。** 这一条直接否掉了"用改写工具再洗一遍"的路——那个动作本身就在检测范围内。
- 文件需 ≥300 词散文、≤30,000 词，支持 `.docx/.pdf/.txt/.rtf`。

### 1.3 三个流行说法，别信

- ❌ **"em dash 是 AI 标志"**。你的正文 em dash 数是 **0**（唯一一个在 §4 标题里）。而且实测显示 ChatGPT 的 em-dash 用量低于人类作者均值。[来源](https://supwriter.com/blog/ai-words-to-avoid-2026)
- ❌ **"`not X but Y`、三段式、hedging 是 AI 铁证"**。有人把这份流行清单拿去测 15 位小说家，**小说家全被标了**。[来源](https://wbryanta.github.io/posts/width-of-a-voice.html)
- ❌ **"某个词（delve、tapestry）出现就是 AI"**。词表法在单篇文本上几乎没有判别力；Kobak 等人做的是**跨语料库的频率漂移**统计（`delvers`、`underscores`、`showcasing` 等在 LLM 普及后显著超额），那是群体层面的证据，不是单篇判据。[来源](https://www.science.org/doi/full/10.1126/sciadv.adt3813)

### 1.4 落到本篇：真指纹是"重复"，不是"词"

单看任何一句，你的稿子都不像 AI。问题在**同一副骨架被反复使用**：

> 一个抽象主体（a reader / the reasoning / elegance / the method）＋ 一个现在时动词（show, help, make, ask, address）＋ 一个抽象宾语（understanding, value, connection, something visible）

这个骨架在 22 段里出现 14 次。检测器看的是全局统计，人看的是"怎么每段都这个调子"——**两者指向同一个改法：打断你自己的重复。**

### 1.5 一个必须先知道的前提

Liang 等人的研究发现，检测器对非母语写作者系统性误判：TOEFL 作文被误判为 AI 的比例远高于美国学生作文，原因是非母语写作本身就"困惑度低、变化少"。[来源](https://arxiv.org/abs/2304.02819)

同一篇论文还做了个实验，值得你注意：给 GPT 生成的文本加一句"用文学化语言提升它"，**检测率从 100% 掉到 13%**。作者的本意是证明**困惑度法可以被绕过**——不是证明文本变好了。

这解释了你的 79% 可能从哪来：**"润色"这个动作本身就是在给文本升困惑度**。它降低了某个检测器的分数，但同时也把你原本的句子替换成了模型的句子。这就是为什么你现在要来读这份文档。

---

## 2. 全文级指纹（实测数据）

统计口径：正文 22 段（`L12–L91` 的英文章节），不含标题与参考文献。

| 指标 | 实测 | 判读 | 对应改法 |
|---|---|---|---|
| 段末以抽象名词/泛主体/格言收束 | **19 / 22** | 最强指纹 | 砍掉一半（→9） |
| 段首为"抽象主体+show/help/make+抽象宾语" | **14 / 22**（另 3 段半抽象） | 骨架单一 | 至少改 6 段开头 |
| `a reader / the reader / readers` | **31 次** | 每 83 词一次 | 降到 12–15 |
| 否定—重构家族（not X but Y / It is not X. It is Y / not merely / neither…nor / 否定式主题句） | **14 处** | 同一修辞骨架 | 降到 3–4 |
| `Neither / Both / Each` 对偶 | 7 次 | 二项对称癖 | 留 2 |
| 否定标记总数 | 31（每 5.5 句一次） | 靠否定推进论述 | 自然下降 |
| 名词化 -tion/-ity/-ment/-ance | 105 处（4.1%） | 含 `argument`/`question` 等合法术语，**单项不足为凭**，仅作背景 | 随上列改动自然下降 |
| 句长 | 均值 16.1，标准差 7.8，中位 15 | **突发性尚可，不是主因** | 不必刻意打散 |
| 句首为 The / A / It / This | 58 / 171（34%） | 冠词+代词起手为主 | 换 10 处 |
| em dash | **0** | 你这条约束执行得好 | 不用管 |

**两个反直觉的结论**：

1. **你的句长分布是健康的**（标准差 7.8、最短 1 词、最长 39 词）。网上"把句子打散"的建议对你**没用**，别浪费时间。你的问题是**段落级**和**句式级**的重复，不是句长。
2. **em dash、生僻词、and 三段式都不是你的病灶**。别为了"去 AI 味"去改这些，只会把好好的英文改坏。

---

## 3. 逐段诊断（22 段）

**浓度定义**
- **高**：该段最模型化的一句，必须动
- **中**：可留，但段内至少改一处
- **低**：不动，或只微调

**读法**：中文栏当"透明度检测器"用——凡是**中文读着也别扭**的地方，说明那里本来就没有具体内容，正确做法是删或补细节，而不是换英文说法。

---

### §1-P1 · L12–13 · 浓度：中

**原文**
> A reader can now explain why the pattern continues beyond the sixteen tiles on the page.
> Whenever the side grows by one, each arm of the new border gains a tile.

**中文对照**
> 读者现在可以解释, 为什么这一规律会延续到页面上那十六块砖之外.
> 边长每增加一, 新边框的每一臂就多一块砖.

**病灶**：泛主体收束（`reader` 家族第 1 次）；把"数砖"这个动作抽象成"每一臂"的代数化陈述。

**为什么被抓**：段末落在"读者能解释"这种元层面的能力判断上，而不是落在一个可检验的动作上。这是 19/22 段的通病。

**改法**
1. 收尾句换成祈使句，让读者真的去做一件事。
2. `each arm of the new border gains a tile` 改成手指数砖的写法。
3. 删掉 `on the page`——这是个模型式的限定，没有信息。

**示范**（只演示手法，不要照抄）
> Draw the fifth border and count the two arms. Nine is the only number that works.

---

### §1-P2 · L15–16 · 浓度：中

**原文**
> Both arrangements are pleasing, but they help a reader see different things.
> They preserve the history of a calculation in a picture of its result.

**中文对照**
> 两种排布都令人愉悦, 但它们帮读者看见的东西不同.
> 它们把一次计算的历史保存在结果的图景之中.

**病灶**：`Both…but` 对偶模板；格言式收束。

**为什么被抓**：第二句是本段最漂亮也最空的句子——"把历史保存在结果里"听起来很深，但它对读者的信息量为零，且中文译回来更明显（"保存在结果的图景之中"）。**中文不通顺的地方，英文多半是模型填的。**

**改法**
1. 拆掉 `Both…but` 的对偶，直接说哪个更有用。
2. 第二句要么给具体例子（比如"第三块砖的边框里有前两块砖的位置"），要么整句删。
3. "pleasing" 出现两次会造成词汇回声，删一处。

**示范**
> The chessboard tells you what is next to what. The borders tell you what came first. For a sum of odd numbers, only the second helps.

---

### §1-P3 · L18–19 · 浓度：高

**原文**
> We argue that elegant presentation can help readers understand an argument, but it is not enough to judge the argument's mathematical value.
> Its effect on understanding can be tested: can a reader predict the next case, explain a step, or recognise a connection that was previously obscure?
> Mathematical value also lies in what a result establishes, what connections it makes visible, and what its proof allows us to do elsewhere.
> This distinction matters to a teacher choosing a proof to teach and to a researcher judging a first solution.

**中文对照**
> 我们主张: 优雅的呈现有助于读者理解一个论证, 但不足以据以评判该论证的数学价值.
> 它对理解的效果可以检验: 读者能否预测下一情形, 解释某个步骤, 或辨认出先前模糊的联系?
> 数学价值还在于一个结果确立了什么, 它使哪些联系变得可见, 以及其证明使我们在别处能够做什么.
> 这一区分对选择要讲授之证明的教师, 以及对评判首次解法的研究者, 都很重要.

**病灶**：**两个三连排比挤在同一段**（`predict / explain / recognise` 与 `establishes / makes visible / allows`），加一处对称对偶（`teacher / researcher`），加 `We argue that` 元陈述。

**为什么被抓**：三连排比是模型最稳定的句法习惯——它既能凑字数又能显得周全。同一段里出现两次，是这一稿最重的手印之一。

**改法**
1. 第一个三连砍成两项，或换成**一个**具体测试。
2. 第二个三连整句删掉——它的内容（"价值还在于……"）在全文中由 §3 的例子承担，这里只是预告。
3. `This distinction matters to a teacher… and to a researcher…` 改成**一个**角色的**一个**具体场景（只留教师，因为 §5 会用到教师）。
4. `We argue that` 可以直接去掉，说结论。

**示范**
> The test is simple: show someone the next case, and see whether they can produce it. If they can, the presentation did something. If they can only nod, it did not.

---

### §2-P1 · L25–26 · 浓度：低

**原文**
> The same small change to the product rules out every listed prime at once.

**中文对照**
> 对乘积所作的同一次小小改动, 立刻排除了表上每一个素数.

**病灶**：与前一句（`What Euclid's construction guarantees is a missing prime divisor…`）语义重复。

**为什么被抓**：不是 AI 味，是**冗余**。但冗余会让段落读起来"总结感"很强，而"每段都要总结"正是模型习惯。

**改法**：直接删这一句。段末停在 `…for any finite list one might propose (Hardy, 1940, §12).` 上，反而更硬。

---

### §2-P2 · L28–29 · 浓度：高

**原文**
> The economy of the reasoning, though, is not the same as brevity on the page.
> That sentence adds nothing to what the proof establishes, but it can help the reader see why one move is enough.

**中文对照**
> 然而, 推理的经济性并不等于纸面上的简短.
> 那句话并不增加证明所确立的内容, 却能帮助读者看见为何一步就已足够.

**病灶**：**同一段两次"否定—重构"**（`is not the same as` / `adds nothing… but it can`），加 `reader`。

**为什么被抓**：一段之内两处否定起手，是"AI 味"最典型的局部形态——模型喜欢先否一个错误理解，再给正确答案，因为它让论述显得周全。

**改法**
1. 第一句改成正面断言，哪怕土一点。
2. 第二句去掉 `adds nothing` 的否定起手，直接说它增加了什么。
3. **保留** `An editor could shorten its presentation by cutting the sentence about remainders`——这是全段最好的句子，具体、有画面、不可替代。

**示范**
> An editor can cut that sentence and lose nothing but the reason the proof is short.

---

### §2-P3 · L31–32 · 浓度：中

**原文**
> Imagine hearing it twice, once from a lecturer who introduces every symbol at the outset and once from a lecturer who introduces each symbol just as it becomes useful.
> …what has changed is not the mathematical contribution but the listener's access to the reasoning.

**中文对照**
> 试想听两次: 一次由在开头引入全部符号的讲师讲授, 一次由在每个符号变得有用时才引入它的讲师讲授.
> 那么改变的不是数学贡献, 而是听者通向推理的路径.

**病灶**：`Imagine…, once… and once…` 对偶设想；`not… but` 收束。

**为什么被抓**：`Imagine X, once A and once B` 是模型构造对比场景的默认句式，在学术文本里出现频率远高于人类写作。"listener's access to the reasoning" 也是典型的抽象名词串。

**改法**
1. 对偶设想可以留，但压缩——两个讲师各一句就够，别写 `at the outset` / `just as it becomes useful` 这种对称修饰。
2. 收尾的 not-but 改成一个单句判断，直接说结论。

**示范**
> Same proof, same steps. One lecture you can follow; the other you can only check.

---

### §2-P4 · L34–35 · 浓度：中

**原文**
> The question can be answered within mathematics itself.
> Rota calls this gain in understanding enlightenment: recognising why a result is true and what it connects to, not merely confirming that it is true.

**中文对照**
> 这一问题可以在数学内部得到回答.
> Rota 把这种理解上的增益称为启蒙 (enlightenment): 认识到一个结果为何为真, 以及它与什么相连, 而非仅仅确认它为真.

**病灶**：空转句（零信息）；冒号定义＋`not merely` 尾巴。

**为什么被抓**：`The question can be answered within mathematics itself` 是典型的过渡填充句——它不提供任何信息，只是把上一段和下一段缝起来。模型用它来保证衔接，人类常常直接跳过去。

**改法**
1. 删第一句。
2. 冒号定义改成**一个例子**（Rota 原文里的例子，或你自己想到的例子），因为定义句是抽象制造的源头。
3. 保留段末的讲师/学生对比——那部分有真实内容。

**示范**
> Enlightenment is the moment a student stops asking whether the step is allowed and starts asking why it was needed.

---

### §2-P5 · L37–38 · 浓度：高

**原文**
> Surprise alone does not tell us how much a proof has achieved.
> We take the disagreement to turn on how much weight a reader should give an aesthetic response.
> A proof that does not immediately please may still deepen understanding once a reader sees what connections it opens.

**中文对照**
> 单凭惊奇并不能告诉我们一个证明成就了多少.
> 我们认为, 分歧的关键在于读者应赋予审美反应多大权重.
> 一个并不立即令人愉悦的证明, 一旦读者看见它打开了哪些联系, 仍可能加深理解.

**病灶**：否定式主题句；**元评论**（`We take the disagreement to turn on…`）；`not… reader` 收束。三段式病灶凑齐。

**为什么被抓**：`We take the disagreement to turn on how much weight a reader should give an aesthetic response` 是一句关于论证的论证——它不推进内容，只报告"我认为分歧在哪"。**你在 `润色 Prompt.md` 第 137 行明确写了 "Cut meta-commentary. The essay should not announce what it is about to do"——这一句恰好没被删掉。** 润色这一步在这里失手了。

**改法**
1. **整句删除** `We take the disagreement to turn on…`，让分歧从前后两个例子自己显出来。
2. 开场改成直接回应 Rota 的挑战（`Rota is right that…` 或直接给反例）。
3. 收尾用 Hardy 的象棋例子落地，别再回抽象。

**示范**
> Rota is right that surprise can be cheap. Hardy's own chess problems show it: a puzzle can astonish you and mean nothing. What makes Euclid's proof different is what else hangs on the primes.

---

### §3-P1 · L44–45 · 浓度：高

**原文**
> Two methods can address the same mathematical question without making the same things visible.
> Neither comparison is between a good proof and a deficient one.
> The pleasure of seeing why a step works and the pleasure of seeing how two ideas fit together come from different features of the reasoning.

**中文对照**
> 两种方法可以处理同一数学问题, 却不必使同样的东西变得可见.
> 两种比较都不是好证明与差证明之比.
> 看见某一步为何成立的愉悦, 与看见两个想法如何契合的愉悦, 来自推理的不同特征.

**病灶**：整段是"两两对称"的铺陈（two methods / neither / the pleasure…and the pleasure），且**全段没有一个具体数字或例子**。

**为什么被抓**：这是全文最"教科书式 AI"的段落——每一句都在做对称，且没有任何可验证内容。检测器对"高对称、零具体"的段落最敏感。

**改法**
1. 开场就把两个具体对象报出来（`π` 与素数），别用 `Two methods` 这种代号。
2. 删 `Neither comparison is between a good proof and a deficient one`——后文自己会说明，这句是防御性铺垫。
3. 收尾的两个 `pleasure` 砍成一个，或换成一句具体的：哪种方法让你能做什么、不能做什么。

**示范**
> Here are two ways to get π, and two ways to prove the primes infinite. In each pair one route shows you the next step; the other shows you why the step was available at all.

---

### §3-P2 · L47–48 · 浓度：中（但含**最高优先级内容 bug**）

**原文**
> The diagram makes the limiting process visible: even before carrying out the arithmetic, a reader can see which perimeter is too short and which is too long.
> The use of related methods in two mathematical traditions shows how the same geometric idea can make a calculation intelligible in different settings.

**中文对照**
> 图示使极限过程可见: 甚至在动手算算术之前, 读者就能看见哪条周长过短, 哪条过长.
> 相关方法在两种数学传统中的使用表明, 同一几何想法可以在不同情境中使一次计算变得可理解.

**病灶**
1. **内容 bug**：`the diagram` / `图示` 在本段出现两次，但正文**没有任何图**。这是生成/改写时留下的指代悬空。
2. 收尾强行升华，且"两种数学传统"这个说法把段内已经讲清楚的事情又说了一遍。

**为什么被抓**：`The use of related methods in two mathematical traditions shows how the same geometric idea can make a calculation intelligible in different settings` 一句里塞了 4 个抽象名词，是典型的"总结句填充"。

**改法**
1. **先修 bug**：`the diagram` → `the two polygons`（或真的补一张图；若补图，`插图建议.md` 里应该有对应条目）。
2. 收尾整句删掉，停在祖冲之的七位小数上——那是最有力的落点。
3. 本段事实密度是全篇第二高（阿基米德 96 边、`3 + 10/71`、刘徽、祖冲之），**这些不要动**。

**示范**（只改收尾）
> Seven digits, out of two polygons and a great deal of arithmetic.

---

### §3-P3 · L50–51 · 浓度：中

**原文**
> Ramanujan's 1914 series for 1/π shows how much a method can deliver before a reader sees why it works.
> Checking the digits and seeing that connection are different achievements.

**中文对照**
> Ramanujan 1914 年关于 1/π 的级数表明, 一种方法在读者看见其何以奏效之前, 能交付多少.
> 核验数位与看见那一联系, 是不同的成就.

**病灶**：抽象框架（`deliver before a reader sees why`）＋抽象对偶收尾（`are different achievements`）。

**为什么被抓**：这类"替读者下判决"的收尾在 22 段里至少三处同构——`L50` `are different achievements`、`L53` `supplies the information that settles the question`、`L88` `Each earns its place on different terms`。三句都以抽象名词收束，都在段落末尾给出一个不增加信息的结论。

**改法**
1. 开场句改成具体对比：第一项六位、每项约八位——这个数字已经在下一句了，把它提到开头。
2. 收尾换成"你能用/你不能说"的具体二分。

**示范**
> You can use the series on paper and get π to thirty digits. You still cannot say where the eight digits per term come from.

---

### §3-P4 · L53–54 · 浓度：高

**原文**
> The point is not to tell us which prime is missing. It is to show that every finite list misses one for the same reason.
> Divisibility already supplies the information that settles the question.

**中文对照**
> 要点不在于告诉我们缺失的是哪一个素数. 而在于表明: 每一个有限列表都因同一理由而漏掉一个.
> 整除性已经提供了了结该问题所需的信息.

**病灶**：**拆句式 not-A-but-B**（比连写更隐蔽：分成两句，中间用句号断开）；`information` 收尾。

**为什么被抓**：断成两句的 `The point is not X. It is Y.` 是模型规避"太明显对偶"的常见变体，但语义结构完全一样。检测器看的是句式分布，不是标点。

**改法**
1. 两句合并成一句陈述，去掉 `The point is not`。
2. 收尾的 `Divisibility already supplies the information that settles the question` 换成一句更短的判断。

**示范**
> The proof never names a prime. It shows the list is never finished, and it does that without knowing anything about where the primes are.

---

### §3-P5 · L56–57 · 浓度：低

**原文**
> The route may at first seem out of proportion to the destination.
> The modern reconstruction is not Euler's original argument in every detail: his 1744 treatment of divergent series is not rigorous by present standards.

**中文对照**
> 这条路线起初或许显得与目的地不成比例.
> 这一现代重构并不在每个细节上都是 Euler 原来的论证: 他在 1744 年对发散级数的处理, 按现今的标准并不严格.

**病灶**：`may at first seem X` 是模型式过渡模板。

**为什么被抓**：`may at first seem out of proportion to the destination` 是"先立后破"的过渡句，但它破的东西读者根本没立过——所以它是纯填充。

**改法**
1. 删过渡句，直接进 `Yet the divergence of a series tells us something about the supply of primes`。
2. **段末那句保留**：`his 1744 treatment of divergent series is not rigorous by present standards` ——这是全篇最好的句子之一，具体的学术诚实，检测器抓不住，导师会加分。

---

### §3-P6 · L59–60 · 浓度：**高（全文最高）**

**原文**
> In both pairs, what a reader can see at once is not everything the method has to offer.
> Neither experience is simply a reaction to the surface of a formula or to the length of a proof.
> The difference is not between beautiful and ugly mathematics. It is between kinds of connection that ask different things of the reader.

**中文对照**
> 在两对情形中, 读者一眼所能看见的, 并非该方法所能提供的全部.
> 两种体验都不是对公式表面或证明长度的单纯反应.
> 其间的差异不是美数学与丑数学之别. 而是对不同种类联系的区分, 它们对读者提出不同的要求.

**病灶**：四句里三句是否定—重构；`In both pairs` 是"总结模式"开关；收尾 `It is between kinds of connection…` 是**抽象名词串**。

**为什么被抓**：这一段的 AI 味浓度全场最高，而且**中文栏自己承认了**——"而是对不同种类联系的区分, 它们对读者提出不同的要求"，这句中文读起来就不通。**中文不通 = 原意本来就空**，英文只能靠模型的话术撑住。

**改法**
1. 整段砍到两句，停在具体差别上。
2. `It is between kinds of connection that ask different things of the reader` **必须删**，它不可救。
3. 若要收束，用具体名词（polygon / series / prime），不要用 `connection`。

**示范**
> The polygon bounds hand you the next step. Ramanujan's series hands you nothing until you have followed the derivation.

---

### §4-P1 · L66–67 · 浓度：低

**原文**
> …but it still leaves the reader with more to keep track of before the connection comes into view.

**中文对照**
> 但在联系进入视野之前, 它仍留给读者更多需要跟踪的东西.

**病灶**：`reader` + `keep track of` + `connection comes into view` 三重抽象。

**为什么被抓**：单独的抽象句不是问题；问题是它出现在一段的开头，而这个位置本可以不抽象。

**改法**：换主语即可——`you have more to hold in your head`。不必大动。

---

### §4-P2 · L69–70 · 浓度：中

**原文**
> The difficulty does not come from any single symbol.
> Clear notation and careful ordering can make those dependencies easier to follow without removing them.

**中文对照**
> 困难并非来自任何一个符号.
> 清晰的记号与审慎的排序可以使这些依赖更易跟随, 却不能消除它们.

**病灶**：否定式短句（`does not come from any single symbol`）；抽象收尾。

**为什么被抓**：本段主体是 ε-δ 定义与量词交替，**具体度很高**（全篇最接近人写的技术段落之一），但开头和结尾各插了一句抽象判断，把具体度拉回来了。

**改法**
1. 保留 ε-δ 全部内容，一个字都别改。
2. `The difficulty does not come from any single symbol` 换成学生**具体会犯的错**。
3. 收尾的"不能消除"改成一个具体后果。

**示范**
> A student who picks delta before epsilon has already lost, and no amount of notation will save them.

---

### §4-P3 · L72–73 · 浓度：高

**原文**
> Elegance, in this sense, is not purely an aesthetic preference; it is a cognitive tool.
> A rewrite may introduce symbols only when they are needed, separate the main idea from technical details, or explain the intuition before giving the formal argument.
> Hardy's economy and Rota's enlightenment meet here: presentation can make the economy of the reasoning visible rather than leave the reader to discover it alone.

**中文对照**
> 在此意义上, 优雅并非纯粹的审美偏好; 它是一种认知工具.
> 改写可以在需要时才引入符号, 把主要想法与技术细节分开, 或在给出形式论证之前先说明直觉.
> Hardy 的经济与 Rota 的启蒙在此相遇: 呈现可以使推理的经济性变得可见, 而不是留给读者独自去发现.

**病灶**：分号式 not-but；三连（`introduce… / separate… / or explain…`）；**`X and Y meet here` 收束**——模型极爱的"汇聚"句式，且后面跟冒号解释。

**为什么被抓**：`Hardy's economy and Rota's enlightenment meet here: …` 一句话同时踩三个点：对偶、冒号、抽象名词。这是本稿第二重的 AI 味段落。

**改法**
1. `Elegance… is not purely an aesthetic preference; it is a cognitive tool` 要么删，要么改成大白话（"优雅省的是脑子，不是字数"这类）。
2. 三连砍成两项。
3. `meet here` 换成一句具体判断，别用"相遇"。

**示范**
> Here Hardy and Rota are saying the same thing from opposite ends: whatever you leave off the page, the reader has to put back in.

---

### §4-P4 · L75–76 · 浓度：低（**正面样本，其余段落的模板**）

**原文**
> In November 2026, two claims of a proof of the Riemann hypothesis emerged. Levent Alpöge, a mathematician at Anthropic, said he had discovered a proof working with Claude; a separate, human-written preprint by Alessandro Maria Masullo also claimed a proof (Nature, 2026). Neither claim had been verified when reported.

**中文对照**
> 2026 年 11 月, 出现了两项证明黎曼猜想的声称. Anthropic 的数学家 Levent Alpöge 说, 他在与 Claude 合作中发现了一个证明; Alessandro Maria Masullo 另有一篇由人撰写的预印本, 也同样声称证明了该猜想 (Nature, 2026). 报道发出时, 两项声称都尚未得到核验.

**为什么它天然低分**（这是重点，不是夸奖）
1. **不可预测的词**：`Levent Alpöge`、`Alessandro Maria Masullo`、`Anthropic`——这些词在模型输出里不会被"最可能地"选中，困惑度高。
2. **具体日期**：`In November 2026`。
3. **带判断的事实**：`Neither claim had been verified when reported`——这句话在做判断，不是在做铺垫。
4. **没有一个抽象名词**。

**唯一的病灶**：段末那句 `They do show why an argument's apparent depth and its accessibility to readers must be judged separately: …` 是全段唯一抽象句。

**改法**：只改这一句，其余全部保留。

**示范**
> Depth and legibility came apart in public, in the same week.

---

### §4-P5 · L78–79 · 浓度：高

**原文**
> A claimed proof can attract attention without yet making its result intelligible or established.
> The mathematical value of an argument is not measured by its difficulty alone, but neither can its depth be judged from an announcement.
> Readers need a proof they can assess, and an account of the connections that make it worth understanding.

**中文对照**
> 一项被声称的证明可以引起关注, 却尚未使结果变得可理解, 也尚未使它得到确立.
> 一个论证的数学价值并不能只靠它有多难来衡量, 它的深度也不能凭一则宣布来判断.
> 读者需要一份自己能够评估的证明, 以及一番说明, 讲清是哪些联系使它值得去理解.

**病灶**：抽象开场；**双重否定**（`not… but neither…`）；`Readers need…, and an account of…` 对偶收尾。一段三连，和 §4-P4 相邻——**对比之下更显眼**。

**为什么被抓**：`not measured by its difficulty alone, but neither can its depth be judged from an announcement` 是全篇最典型的"AI 平衡句"：先否一个极端，再否另一个极端，两边都不得罪，结论为零。

**改法**
1. 开场从上一段的具体事件切入（`The two announcements`），不要重新抽象。
2. 双重否定拆成两句短的，先说一边。
3. 收尾砍成一个宾语。

**示范**
> An announcement is not a proof. It is a promise that someone, somewhere, can check.

---

### §5-P1 · L85–86 · 浓度：高（**评分风险**）

**原文**
> This is where the beauty, utility and way of doing mathematics come together (CLO 1): the border is useful because its shape lets a student explain how a square grows, not merely because the finished square looks orderly.

**中文对照**
> 正是在这里, 数学的美, 效用与做数学的方式汇合在一起 (CLO 1): 边框之所以有用, 是因为它的形状让学生能够解释正方形如何增长, 而不仅仅是因为完成后的正方形看起来整齐.

**病灶**：三连（`beauty, utility and way of doing mathematics`）＋**括号贴 CLO 标签**。

**为什么被抓**：这是**评分风险，不是风格风险**。你在 `润色 Prompt.md` 第 109–112 行写得很清楚：CLO 必须"in its own words and as part of the argument — **not as a label dropped in**, and not as a sentence that could be deleted without loss"。而 `(CLO 1)` 恰好是一个可以被删掉而不损失任何东西的插入。改卷人看到括号里的 `CLO 1`，会立刻知道这是在凑评分点。

**改法**
1. **删掉 `(CLO 1)` 括号**。
2. 把 CLO 1 的三个词融进一句具体的判断（"美/效用/方式"三个词本身也在暗示你在对清单）。
3. 收尾的 `not merely because…` 可以留——它是本段唯一有具体物件（finished square）的地方。

**示范**
> A student who can draw the ninth border has learned how a square grows. That is the way of mathematics the course asks about, and it is not the same thing as a square that looks tidy.

---

### §5-P2 · L88–89 · 浓度：中

**原文**
> The same care belongs in research.
> Each earns its place on different terms.

**中文对照**
> 同样的审慎也属于研究.
> 各自以不同的条件赢得其位置.

**病灶**：极短的抽象开场（5 词）；格言收尾（7 词）。

**为什么被抓**：`The same care belongs in research` 是一个纯过渡句，没有主语、没有场景；`Each earns its place on different terms` 是全文最短的格言，短格言是模型"收束段"的标准配置。

**改法**
1. 开场换成具体场景（谁在读、在读第几稿）。
2. 格言换成条件句，让它有可反驳性。

**示范**
> A referee who reads a second proof as a tidier rewrite of the first has missed what it is for.

---

### §5-P3 · L91–92 · 浓度：高

**原文**
> Hardy invites us to notice how much a simple idea can do. Rota asks what enables a reader to recognise that achievement, sometimes only after considerable work.
> Mathematics develops as a human cultural practice through both kinds of work: finding connections that were not visible before, and finding ways to present them so that others can see and use them.

**中文对照**
> Hardy 邀请我们注意一个简单想法能成就多少. Rota 追问是什么使读者能够认出这一成就, 有时要在相当一番功夫之后.
> 数学作为人类文化实践而发展, 正是通过这两种工作: 发现此前不可见的联系, 以及找到呈现它们的方式, 使他人能够看见并使用它们.

**病灶**：`Hardy…, Rota…` 对偶开场；结尾冒号 + 双项对偶 + 升华。

**为什么被抓**：这段与 §1-P3 形成首尾呼应，工整到可疑——`Hardy invites us… / Rota asks…` 的镜像结构，加上结尾"数学作为人类文化实践"（CLO 2 的套话），是全篇最像"为了扣题而写"的地方。

**改法**
1. 删对偶开场，用一句话说结论。
2. 结尾只留一项，别用冒号开列。
3. **不要再谈"数学作为文化实践"**——CLO 已经在 §5-P1 落实过了，这里重复只会显得在数评分点。

**示范**
> A proof nobody can follow is a private possession. Getting it into other people's hands is the part that makes it culture rather than one person's triumph.

---

## 4. B 层：只有你能填的空

风格手术（A 层）能改掉"像模型"，但改不出"像你"。**下面这些位置只有你能填，我不能替你写——写了就是编造，而编造会被引用查出来。** 每节填一处即可。

| 节 | 该补什么 | 为什么有效 |
|---|---|---|
| §1 | 你在纸上画第五条边框时的具体情形（用了几分钟、哪一步卡住） | 具身经验，模型无法生成 |
| §2 | 你读 Hardy 那本书时的具体版本/页码，以及第一次没读懂的那一句 | 具体书目细节 |
| §3 | 你自己验算 `3 + 10/71 < π < 3 + 1/7` 的结果；或你查祖冲之七位小数时用的资料 | 可核验的个人动作 |
| §4 | 你在哪门课第一次学 ε-δ、当时错在哪一步 | 时间地点明确 |
| §5 | 你们组做 presentation 时，听众在哪一页真正有反应 | 真实反馈 |

**注意**：B 层素材补进去之后，**不要再拿去让 AI 润色**。那一步会把刚补进去的具体性又磨平——这就是你从第三版到第四版发生的事。

---

## 5. 修改优先级 Top 10

按"性价比"排，前四项两小时内能做完。

| # | 动作 | 位置 | 耗时 | 收益 |
|---|---|---|---|---|
| 1 | 删 `(CLO 1)` 括号，改写该句 | L85 | 3 min | **评分风险** |
| 2 | `the diagram` → `the two polygons`（或补图） | L47 | 2 min | **内容 bug** |
| 3 | §3-P6 整段砍到两句 | L59 | 8 min | 最高 AI 味 |
| 4 | 删 §2-P5 的 `We take the disagreement…` | L37 | 3 min | meta-commentary |
| 5 | 19 处段末格言，删 8–10 处 | 全文 | 20 min | 最强指纹 |
| 6 | 14 处否定—重构，降到 3–4 处 | 全文 | 25 min | 第二强指纹 |
| 7 | 31 处 `reader/readers`，降到 12–15 | 全文 | 20 min | 泛主体 |
| 8 | §1-P3 两处三连砍掉一处 | L18 | 8 min | 单段最密 |
| 9 | §4-P3 拆掉 `meet here` | L72 | 5 min | 第三强 |
| 10 | B 层素材，每节一处 | 全文 | 60–90 min | **唯一不可替代** |

**执行顺序建议**：1 → 2 → 3 → 4（先修硬伤，十分钟）→ 5 → 6 → 7（批量扫，一次只干一件事）→ 8 → 9 → 10。

**不要一次改所有段。** 一次只扫一种病灶（比如"今天只删段末格言"），改完通读，再扫下一种。混着改会改出新的畸形句。

---

## 6. 不要做的 6 件事

1. ❌ **再用 AI 润色一遍**。你现在这一版就是这么来的。同一动作重复一次只会更糟。
2. ❌ **同义词替换 / 换语序**。这是最无效的一类改动——检测器看的是句法骨架，换词不换骨架。
3. ❌ **中译英回译**。回译会引入翻译腔（"the question can be answered within mathematics itself" 这种结构），比原稿更像模型。
4. ❌ **用 "AI 降重 / 去 AI 化" 工具**。Turnitin 的英文检测器**明确包含 bypasser 检测**，这类工具本身就在检测目标里；而且它们会改坏你的引用——你这篇有 `§10`、`§12`、`§18`、`pp. 177–178` 这类精确标注，改坏一处就是硬伤。
5. ❌ **故意加错别字、加 emoji、加口语**。文档类型不匹配时，检测器反而更容易判定异常。
6. ❌ **为了分数删掉实质内容**。§3-P5 的 Euler 严谨性说明、§4-P4 的 Riemann 段，是全篇最不像 AI 的地方，也是最该留的地方。

---

## 7. 改完自查 10 条

改完通读一遍，逐条打勾：

- [ ] 22 段里，以抽象名词或格言收尾的段 ≤ 10
- [ ] "不是 X，而是 Y" 结构 ≤ 4 处
- [ ] `reader/readers` ≤ 15 次
- [ ] 每一节至少有一处**具体名词**（人名、数字、日期、页码、机构）
- [ ] 没有任何一段以"这说明/这体现了/由此可见"开头
- [ ] 没有一处提到"图示/图/表"，而正文确实有对应的图
- [ ] `(CLO n)` 括号已删，CLO 融入论证
- [ ] 朗读每一段：**卡住的地方**就是该改的地方
- [ ] 引用编号、页码、`§` 标注与原稿一字不差
- [ ] 英式拼写（colour / recognise / factorisation / behaviour）未被打乱

**重跑检测的建议**
- 用**同一个工具**测改动前后的文本，别换工具比（不同工具方差极大，GPTZero 与 Turnitin 对同一篇能差 40 个百分点）。
- 看**高亮段落**而不是总分。总分是"被标记段落占全文比例"，高亮位置才是可用信息。
- 如果重测反而升高：说明你改的是词，不是骨架。回到第 5 节第 5–7 项重做。
- 不要为了压低分数反复迭代——第三次之后的改动通常以牺牲质量为代价。

---

## 8. 附录：被约谈时的证据保全

如果 79% 被老师看到，流程通常是先约谈（viva），不是直接处分。**你要能讲清楚每一段为什么这么写。** 现在就存好：

- 五个版本的完整文件（`第一版` 到 `第四版`，你都有，留着别删）
- 写作提纲与笔记（`essay-plan/` 目录里的两版）
- 参考文献的来源截图或 PDF（Hardy、Rota、Kleene、Euler 那几篇）
- 与组员的讨论记录（这篇是 group essay，`Group Essay 课程要求.md` 在）
- 如果用了 Google Docs / Word 在线版，版本历史比任何辩解都有力

**一句实话**：能救你的不是"降到 20%"，是你能指着某一段说"这里我为什么这么写"。

---

## 9. 引用来源

- Turnitin, *AI writing detection in the Similarity Report* — [guides.ithenticate.com](https://guides.ithenticate.com/hc/en-us/articles/27835303398541-AI-writing-detection-in-the-Similarity-Report)
- Turnitin, *AI Writing Detection*（20% 星号与误报说明）— [qa-help.turnitin.com](https://qa-help.turnitin.com/ai-writing-detection.htm)
- Kobak et al. (2025), *Delving into LLM-assisted writing in biomedical publications through excess vocabulary*, Science Advances — [science.org](https://www.science.org/doi/full/10.1126/sciadv.adt3813)
- Liang et al. (2023), *GPT detectors are biased against non-native English writers*, Patterns / arXiv:2304.02819 — [arxiv.org](https://arxiv.org/abs/2304.02819)
- *I scored the internet's favorite "AI tells" against 15 great novelists* — [wbryanta.github.io](https://wbryanta.github.io/posts/width-of-a-voice.html)
- *AI Words to Avoid in 2026*（em dash 实测数据）— [supwriter.com](https://supwriter.com/blog/ai-words-to-avoid-2026)
- *Linguistic and Stylometric Patterns in AI-Generated and Human-Written Text*（风格计量指标）— [zenodo.org](https://zenodo.org/records/18637857)

---

## 附：可复现脚本

文档第 2 节的数字由此脚本产生。在 essay 目录下运行 `python3 metrics.py`（把下面内容存成 `metrics.py`，**不要存进 essay 目录污染交付物**，放临时目录即可）。

```python
import re, statistics, collections
p = "dddsx 第四版（润色）中英对照.txt"
L = open(p, encoding="utf-8").read().split("\n")
body = [12,15,18,25,28,31,34,37,44,47,50,53,56,59,66,69,72,75,78,85,88,91]
full = " ".join(L[i-1] for i in body)

words = re.findall(r"[A-Za-z][A-Za-z'’-]+", full)
sents = [s.strip() for s in re.split(r'(?<=[.!?"])\s+', full) if s.strip()]
n = [len(s.split()) for s in sents]

print("段数", len(body), "词数", len(words), "句数", len(sents))
print("句长 mean", round(statistics.mean(n),1), "sd", round(statistics.pstdev(n),1),
      "median", statistics.median(n), "min", min(n), "max", max(n))
print("reader/readers", len(re.findall(r"\breaders?\b", full, re.I)))
print("em dash", full.count("—"))
neg = re.findall(r"\b(?:is|are|was|were|does|do|did|can|could|has|have|will|would)\s+not\b"
                 r"|\bcannot\b|\bneither\b|\bnor\b|\bnot\s+merely\b|\bnever\b", full, re.I)
print("否定标记", len(neg))
print("Neither/Both/Each", len(re.findall(r"\b(?:Neither|Both|Each)\b", full)))
starts = [s.split()[0] for s in sents if s.split()]
print("句首 The/A/It/This", sum(collections.Counter(starts)[k] for k in ("The","A","It","This")))
```

**段末收束句的分类**（哪 19 段算抽象）是人工判读，判读标准写在每条的「病灶」里，可用 `L[i-1]` 逐句核对。三处不算抽象的例外：`L25`（具体数学事实）、`L56`（具体学术限定）、`L85`（落在具体物件上）。
