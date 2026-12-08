# 《dddsx 第三版 2.0》修改报告

## 修改范围与原则

- 以《dddsx 第三版 草稿.txt》为底稿，保留论文的五节结构、核心论点、主要例证与参考文献。
- 第 1–3 节：仅将原英文正文中夹杂的中文补写为英文，并处理明显的拼写、搭配和指代问题；没有把中文翻译当作独立论据来源。原有完整英文句子原则上保留，仅为衔接、准确性和段落连贯性作少量调整。
- 第 4–5 节：参照《AI味逐段诊断与修改意见.md》重写部分句式，减少重复的抽象总结、否定—重构、成对排比和泛指读者表达，尽量让论证落在具体步骤、数字和场景上。并非机械执行诊断稿中每条建议，而是以保留原意和学术语气为准。
- 每段英文正文之后均附相应中文翻译；标题、正文、章节标题和译文均予以整理。

## 按章节记录

### 标题及第 1 节

- 清理标题和章节标题的中英文排列，统一段落后紧接对应中文译文。
- 将首段插入的中文翻为英文：交代边长每增加一，添入下一个奇数，并说明 Figure 1 对奇数和与方砖阵列关系的呈现。相应中文译文也同步调整。
- 第 1 节第 2 段将原中文插句译为“连续奇数之和等于正方形阵列中的方砖数”，作为棋盘格与 L 形边框对照的具体落点。
- 将引言段中的中文插入转成英文，补足对优雅呈现、数学价值、理解效果及 Hardy、Rota 两种观点的区分。
- 处理了首段“下一个奇数”的表达，使之指明是添上的方砖数；译文对应更新。

### 第 2 节

- 保留 Hardy、Rota 的论述和引文位置；将中文译文调整为与英文逐句相应。
- 对 Hardy 段落原有重复收尾作轻度压缩，避免重复说明乘积加一排除表中素数；保留“新数可能是合数”的重要限定。
- 将关于“推理经济性不等于篇幅简短”的中文插句融入英文，明确指出删去余数说明虽能缩短文字，却可能遮蔽证明为何只需一步；调整两种语言的段末表述以一致对应。
- 把讲师介绍符号时机的中文插入整理为英文的两种课堂情境，并保留“同一路线、同一结果”的对照。
- 调整 Rota 关于数学启蒙的译文与表述，保留其对学生和讲师视角差异的说明。
- 部分去除抽象过渡与“我们认为分歧在于……”式元评论，改为直接承接 Hardy 与 Rota 对惊奇的分歧；避免改动相关页码和章节号。

### 第 3 节

- 把关于 π 的两种方法、素数无穷证明的两种路径等中文插入改写为完整英文，补充它们揭示不同数学内容这一比较框架。
- 按已有插图规划修正图号：方砖图为 Figure 1；多边形与 Ramanujan 对照图为 Figure 2。相应更新正文中多边形段和 Ramanujan 段的图号及中文翻译。
- 保留阿基米德 96 边形界限、刘徽和祖冲之等事实与原引文；删除草稿中对尚未实际展示之图示的悬空指涉，不再声称不存在的图能直接说明极限过程。
- 将 Ramanujan 段落中文插入译为英文，表述其数值效率与理解结构所需代数知识之间的区别。依草稿 TODO，在正文采用一条具体收束句；见下文备选句。
- 将欧几里得段落的中文插入转成英文，并将中文译文改成相应表达，保留“表外素因子”结论，避免暗示 N 本身一定是素数。
- 将“重写总阶段”改为正式段落：用多边形界限、欧几里得余数与 Ramanujan、Euler 方法的联系作具体比较，作为第 3 节收束。删除草稿中的编辑 TODO。

### 第 4 节

- 将开篇抽象的工作记忆描述落到欧几里得余数与 Euler 证明实际需要同时跟踪的对象上。
- 保留量词交替及 ε-δ 的技术内容，另加学生可能为每个 x 分别选 δ 的具体错误示例，并说明 δ 必须对所有满足条件的 x 通用。
- 依诊断意见重写原先关于“优雅是认知工具”的抽象段落，以 Weyl 课堂和欧几里得余数说明符号引入时机、先讲主意及补充解释的作用。
- 保留黎曼猜想的两项声称、人物、机构、报道时间与来源，并维持“刚见报时尚未核验”的限定；将结尾改成具体的阅读工作，而非抽象总结其深度与可及性。
- 新增一段（原稿中文见 `dddsx 第三版 草稿.txt` 第 84–85 行的 TODO 块），放在第 4 节最后一段之前。按原稿语序依次交代：展开成可读文本的页数、Lean 代码行数与文件数、读不完的估计、邓煜对可读性的评论、Lean 社区的独立核验、AI 处理冗长信息的能力，以及“数学价值是否由人的理解能力决定”的提问。
- 页数口径按最新核实结果改写：不再把 25 万页写成“数学步骤版的页数”，而写成“把论证展开成人可阅读的散文所需篇幅”，并明确这是 Alpöge 的说法。Lean 代码记为约 1700 万行、175,187 个文件，且说明其同时涵盖黎曼猜想与对狄利克雷 L 函数的推广。
- 因新增段落说明形式核验已完成，前一段的“未能核验”改为时间限定表述（“刚见报时”），并把“因此不能确立”改为“单凭这些文稿还不能把问题确定下来”，避免与后文冲突。
- 改写原收尾段开头，使其承接“核验已完成”：机器能确认每一步是否成立，但不能说明是哪些想法使证明成立，也不能判断这些想法能否用于别的问题。保留“核查”与“说出核心想法成就”的区分。
- 中文译文按原稿语序逐句对应，未增删论点。

### 第 5 节

- 将第一段改成老师要求学生画四乘四方阵下一圈边框的课堂场景，保留两臂各四块、共享拐角一块的计数细节；删除 `(CLO 1)` 标签式插入。
- 将研究段落从抽象过渡改成审稿人读已知定理第二种证明的具体情境，并给出长证明可能值得发表的条件。
- 重写结尾，去掉 Hardy/Rota 对偶式开场和“数学作为文化实践”的套语，保留“呈现帮助理解，数学价值还要看论证做到了什么”的主旨，并落实到首次证明与可复用步骤。

## 第 3 节 Ramanujan 段收束句备选

正文当前采用：

> A numerical check can confirm the digits, while the derivation is where those apparently arbitrary constants begin to make sense.

另外两种可选写法（如需替换正文收尾）：

1. **更简洁**：`The digits are easy to check; explaining the series takes the algebra.`
2. **突出读者能做与不能做之事**：`You can check the digits without the derivation; you cannot explain the constants that way.`

## 新增参考文献

- Alpöge, L. (2026, November 20). *Note on the proof of the Riemann hypothesis* [remark.pdf]. https://alpo.ge/remark.pdf
- Lean FRO & Mathlib Initiative. (2026, November 21). *Lean verification of the Riemann hypothesis*. https://leanprover-community.github.io/blog/posts/riemann-hypothesis/
- Red Star News. (2026, November 22). AI证明黎曼猜想？邓煜：在可读版本出现以前，不评论. https://dzrb.dzng.com/general/0/NEWS3834762ZPUKXAKKZXRYO
- Rubinstein, M. (2026). *The Alpöge–Claude proof of the generalized Riemann hypothesis: verification record and exposition* (version 2, working draft). https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/
- 知乎用户. (2026, November 19). 黎曼猜想真被 Claude 证明了？陶哲轩邓煜等菲尔兹奖得主回应！[Screenshot of a WeChat conversation]. 知乎. https://zhuanlan.zhihu.com/p/2107378049335547833

## 保留的内容与待人工确认事项

- 英文正文约 2,467 词（不含标题与参考文献），加上本节新增段落后仍在 3,000 词以内。
- 参考文献条目及原有出版信息、页码、章节号和网址均予以保留；图号修正仅涉及正文中指向两张不同图的编号。
- 草稿中的 `[B层待补]` 个人经历标记并未出现在本次指定母本中，故未凭空添加个人经历或新来源。
- 第 4 节所述 2026 年新闻事实及其引文沿用母本；正式提交前仍建议核对来源与最新状态。
- “Figure 1”“Figure 2”按插图建议文件的规划使用。请在最终排版时确认图确实插入、编号与左右 panel 标注一致。

### 页数口径的说明

正文采用“展开成人可阅读的散文会超过 25 万页”，依据是 Alpöge 公布时的说明及科技日报的转述；这是对完整文字版篇幅的估计，不是已发表论文的页数。另有两点供提交前判断：Alpöge 后来在社交平台称“25 万页+”是自己开的玩笑，但同一串回复又说页数并非凭空编造，只是不宜当作正式文稿；Rubinstein 的 265 页讲解草稿则是目前最接近“可读版”的材料，但仍依赖 Lean 代码。

### 邓煜引语

正文分两句，各配一个来源，因为两者能支持的引语并不相同：

1. 采访原话，按红星新闻 2026 年 11 月 22 日报道译出：“页数多少倒无所谓，重点是可读性，25 万页是不可能可读的”，以及“在可读版本出现以前，不会作任何评论”。夹注为 (Red Star News, 2026)。
2. 网上流传的微信截图，按知乎条目格式引用：“至少拿出 500 页版本前看都不看。”该文自己写明截图是“疑似”邓煜的聊天记录，故英文用 “attributed to him” 保留这一限定，夹注为 (Zhihu user, 2026)，中文译文作（知乎用户, 2026）。

这样处理的原因是：知乎那篇只载有截图，不含红星新闻的采访原话；若把采访原话挂到知乎条目下，来源与引文就对不上。两句并置也正好体现“公开表态”与“私下措辞”的差别。

参考文献条目（APA 第 7 版，截图作为图片材料；中文题名附英译）：

> 知乎用户 [Zhihu user]. (2026, November 19). 黎曼猜想真被 Claude 证明了？陶哲轩邓煜等菲尔兹奖得主回应！[Has the Riemann hypothesis really been proved by Claude? Responses from Terence Tao, Yu Deng and other Fields Medalists] [Screenshot of a WeChat conversation]. 知乎. https://zhuanlan.zhihu.com/p/2107378049335547833

英文正文取简化后的两句，避免在同一处堆叠“页数与可读性”的重复说明：

> Yu Deng, a 2026 Fields Medalist, said 250,000 pages could not possibly be readable and that he would wait for a readable version (Red Star News, 2026). A circulating WeChat screenshot attributed to him was blunter: he would not look until a version of 500 pages or less existed (Zhihu user, 2026).

英文夹注用 (Zhihu user, 2026)，避免在中英混排的句子中直接插入汉字；中文译文保留“知乎用户”。若原帖作者名可查，应替换为作者名；若该截图只是文章转引、并非作者本人发布，更严谨的写法是二次引用：正文写（Deng, as cited in Zhihu user, 2026），条目只列知乎文章。

### 是否补入 265 页讲解草稿

Rubinstein 的第 2 版讲解草稿共 265 页，只处理经典黎曼猜想，且部分关键步骤仍以 Lean 代码为依据。若希望正文体现“已有人类可读材料、但仍不是独立完整的文字证明”，可在新段落页数之后加一句：

> A 265-page exposition draft now covers the classical hypothesis, but it still takes some of its key inputs from the Lean code (Rubinstein, 2026).

当前正文未加此句，以保持原稿的论证节奏。
