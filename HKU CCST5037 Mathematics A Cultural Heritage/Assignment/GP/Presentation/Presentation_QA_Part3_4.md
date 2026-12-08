# CCST5037 Part 3 & 4 答辩问答 (Kane)

> 用途: 上台问答. 官方整场约 3 分钟, 所以通常只说得完 1–2 条主答.
> 主答: 英文口语 1–2 分钟 (约 140–280 词, 按 140 词/分钟). 中文备忘同一事实, 同一长度.
> 提问者: Professor Ben Kane. 必背只收他的题.
> 结构: 第一句先给判断; 中间一个例子; 最后一句回到主论点.
> 追问: 另备 20–40 秒, 不并进主答.
> 状态: 第 1–8 轮完成. 必背 Q1–Q18 + F1–F12 + 术语表可用.
> 不改演讲稿. 不改 `vocabulary.txt`.

听众是全班加老师, 不要假设高深数学. Kane 的问题可以尖, 用词仍要让非专业同学听懂.

---

## 上台禁句

这些句子不要出现在回答里. 事实状态在各轮核查后改.

| 禁句 | 换成 |
| :--- | :--- |
| Ramanujan 的公式冗长, 丑陋, 不美, mathematically ugly | 初看缺乏几何直观; 常数显得突兀. 专家觉得美, 是因为已经看见模形式里的结构 |
| Ramanujan discovered **seven** infinite series | 1914 年论文记下 **17** 条 $1/\pi$ 级数; 最有名的是最后一条 |
| 9801 和 1103 是模方程的根 / roots of modular equations | 来自 CM 点上经典椭圆模不变量的特殊值 ($N=58$); 9801 较透明, 1103 更深, 这里不推导 |
| 两个常数都是 class invariant / 都来自 Heegner / class number 1 / $u_{29}$ 是 singular modulus | 不要和 $d=-163$ (Chudnovsky) 或 Heegner 混装. $u_{29}$ 是实二次域单位, 不是 singular modulus |
| Ramanujan used modular forms (现代词说满) | 他用的是 modular equations / elliptic modular theory; modular forms 是后设语言 |
| Analytic number theory begins with Euler 1737 (无 hedge) | 学科常定在 Dirichlet 1837; Euler 是解析先驱; Riemann 1859 是后来转折 |
| Exactly eight digits per term | About eight; $\log_{10}(396^4/256)\approx 7.98$ |
| Chudnovsky is the same as Ramanujan's 1103 series | 同属 Ramanujan-type 族, 更晚, 对应 $d=-163$ |
| Euclid 构造出了一个新素数; $N$ 必定是素数 | $N$ 可以是合数; 它的素因子不在原名单里. 例: $2\cdot3\cdot5\cdot7\cdot11\cdot13+1=30031=59\times509$ |
| 祖冲之和阿基米德都用内接加外切多边形夹面积 | Archimedes 用内接和外切正 96 边形夹住圆周; 祖冲之的上下界有记载, 作法随《缀术》失传 |
| Euler 创立了解析数论 / first gave rise to the field | 欧拉证明素数倒数和发散; 后来的领域还依赖 Dirichlet 和 Riemann |
| 超过三层量词人脑就处理不了 (当成定理) | 这是帮助听众感受嵌套的比方, 不是算术层级定理, 也不是认知科学定律 |
| 港大例子严格等于 $\Pi^0_1,\Pi^0_2,\Pi^0_3$ | 量词跑在人身上, 后两句也没有真正交替; 不是 $\Pi^0_n$ |
| $\varepsilon$-$\delta$ 就是算术层级的第 3 层 | 量词形状相同, 但变元是实数, 不是 $\Pi^0_3$ |
| 2026 年 6 月证伪单位距离猜想 | **2026-05-20** 公布的是对 $n^{1+o(1)}$ 上界猜想的反例 |
| Bloom / Gowers / Alon / Litt 三人共用同一句评语 | Bloom: original proof completely valid; Gowers: milestone in AI mathematics; Alon: elegant and clever (方法); Litt: quite clever and natural |
| TCS 复杂度三大基石基本都被 OpenAI 和 Anthropic 攻下 | 10 月那一批是数学 / 计算机 / 物理三个领域的声称, 不是复杂度三根柱子. ETH 仍在审查, 也不解决 P vs NP |
| ETH 已被证明为假 / 已结案 | OpenAI 与 Anthropic 贴出带 Lean 稿的反驳声称; Impagliazzo: not 100% certain |
| 对几百 B 的 LLM 来说证明只是 attention / 矩阵乘法 | 网络可生成候选论证; 接受还得由人或证明检查器核验. 参数量未核到, 不说 thousands of billions |
| AI 用暴力穷举做数学 | 不把方法说成暴力搜索, 也不把模型说成在做形式证明 |
| Honestly I want to surrender to AI (无转折) | The results are tempting, but I will not surrender judgment: beauty and the Way still need human checking, rewriting, and critique |
| Miller 7±2 / 三层量词 = 认知科学已证明人脑上限 | 有限工作记忆只作课堂类比; 不是已证定理, 也不强制 "所以必须优雅" |
| Rota p.xxx 原文三分法 contribution / presentation / understanding | 课堂合成: Rota 区分 elegant presentation 与 beauty / enlightenment; contribution 是我们用 AI 案例补的一格 |
| October batch = 复杂度三大基石倒下 | 十月一批是 math / CS / physics 三个领域; 细粒度里 "three pillars" 常指 SETH / 3SUM / APSP, 不是本场口号 |

---

## 必背短名单

第 1–4 轮锁定 (Kane 高概率; 备用标出):

1. 拉马努金: 第一眼怪 vs 专家觉深; CM / $N=58$; 不要说 roots / Heegner 混装
2. 欧几里得的 $N$ 不一定是素数 (例 $30031=59\times509$)
3. 欧拉: $\sum 1/p$ 发散; 学科常定在 Dirichlet 1837
4. 祖冲之 vs 阿基米德: 一边传世证明, 一边数字记录
5. 港大例句与 $\varepsilon$-$\delta$ 都不是算术层级; 三层不是思维定理
6. 单位距离 2026-05-20; ETH 仍在审查; 不说三大基石倒了
7. 专家美 vs 外行第一眼 (Rota enlightenment) — Q7
8. 被追到 singular moduli 时只命名 $N=58$, 拒绝推导 — Q8
9. 十七条不是七条; 1914 QJM 45:350–372 — Q9
10. (备用) Hardy economy: 短证明 ≠ 更深 — Q11
11. (备用) 不是 "定义上优雅"; Chudnovsky 同族更晚 — Q12
12. ETH 仍在审查; 不说三支柱; 不解决 P vs NP — Q13
13. attention ≠ 证明; surrender 改 temptation — Q14
14. 陈述复杂度 ≠ 证明复杂度 (Fermat) — Q15
15. cognitive compression 是文化主张 — Q16
16. CLO 1: 谈人如何给美赋值 — Q17
17. 未核 AI 草稿 = 候选 contribution, 不是 understanding — Q18

---

## 问答

> 第 1 轮草稿: [Kane Q&A round 1](e4e76054-bfe1-4201-9c18-da04cb673505). Q1 的 "modular equations / roots" 已按事实底稿改成 special values of elliptic modular functions.

### Q1. Ramanujan's constants
- 优先级: 必背
- 背景: 数论
- EN question: You called Ramanujan's series colloquially lacking elegance, and you said that 9801 and 1103 are roots of modular equations. People who work with these formulas often find them beautiful. What did you mean, and how much of that word "roots" can you stand behind?
- 中文问题: 你说拉马努金这个级数用口语讲是缺乏优雅, 又说 9801 和 1103 是某些模方程的根. 做这行的人常常觉得它美. 你到底指什么, "根" 这句话你能说到哪一步?
- EN answer: Those constants look strange at first sight, with no obvious link to a circle; people who know the structure often find the depth beautiful, and I will not call 1103 a root I can circle on the slide. On the slide, 9801 and 1103 sit in a series for pi. Someone who has just watched polygons close in on a circle can get stuck, because nothing in those integers looks round. When I said colloquially, I meant only an outsider's first glance, not a verdict on the mathematics. Those integers come from special values of classical elliptic modular invariants at a CM point, the N equals 58 case; 9801 is the transparent piece, and 1103 sits deeper in the coefficients. I am not calling the bare digit string elegant by itself. The series also adds about eight decimal digits per term, since log base ten of 396 to the four over 256 is about 7.98. Beauty for a reader who can see the theory sits in that structure and in that speed. Elegant presentation can help understanding, but it is not a sufficient basis for judging mathematical depth.
(词数: 188)
- 中文备忘: 这些常数第一眼看起来就很怪, 跟圆没有明显的联系; 知道结构的人常常觉得深刻处是美的, 而 1103 也不是我能在幻灯片上随手圈出来的根. 幻灯片里, 9801 和 1103 坐在一个算圆周率的级数中. 刚刚看完多边形一步步贴近圆的人, 会在这里卡住, 因为这两个整数看上去一点也不圆. 我说 colloquially 的时候, 只是指外行的第一眼, 不是对数学下判决. 这些整数来自 CM 点上经典椭圆模不变量的特殊值, 这里是 $N=58$; 9801 比较透明, 1103 更深. 我并不是说那串表面数字本身就优雅. 这个级数大约每多一项就多出八位, 因为 $\log_{10}(396^4/256)\approx 7.98$. 看得见结构的人觉得美, 美在结构, 也美在速度. 优雅的呈现可以帮助理解, 但它不足以用来判断数学的深度.
- 不要说: 不要说级数又长又难看. 不要把 lacking elegance 说成内行结论. 不要说是模方程的根. 不要说两个常数都是 class invariant. 不要和 Heegner / class number 1 / $d=-163$ / $u_{29}$ 是 singular modulus 混装. 不要说 Ramanujan used modular forms (后设语言). 不要说只有七条.
- 事实状态: 必须加限定. $N=58$ 与约八位/项可说; "就是那个根" 与 Heegner 混装禁止.
- 若被追问: Yes. I take "lacking elegance" back as a judgment on the mathematics. To experts the depth is the modular or CM structure; I am not calling the bare integers elegant. I cannot derive 1103 on the board, and I will not mash this with the Chudnovsky discriminant minus 163 story.
  中文: 我收回 "不优雅" 作为对数学的评价; 对专家, 深刻处在模/CM 结构, 不是那串数字本身; 也不和 $d=-163$ 那套混谈.

### Q2. Euclid's number N
- 优先级: 必背
- 背景: 数论
- EN question: Tim, you said Euclid's proof constructs a new prime. Take the first six primes, multiply them, and add one. Is that number prime, and if it is not, where is the contradiction?
- 中文问题: Tim, 你说欧几里得的证明构造出一个新素数. 取前六个素数, 相乘再加一. 这个数是素数吗? 如果不是, 矛盾在哪里?
- EN answer: The number in Euclid's argument can fail to be prime, and the proof still shows that no finite list of primes is complete. Take the first six primes, multiply them, and add one. You get 30031, and 30031 is 59 times 509, so it is not prime. The proof still stands. A prime factor of 30031 cannot be any prime on the original list, because dividing by any listed prime leaves remainder one. In this example both 59 and 509 are new, so the new prime showed up in the factorization, not as the number written on the board. The tidy classroom sentence, "we construct a new prime," collapses two cases. Sometimes the big number is itself prime. Sometimes, as here, it is not, and a factor of it is the new prime. Euclid's argument already keeps both cases. The short sentence helps a beginner see the idea, and it hides that distinction. Elegant presentation can help understanding, but it is not a sufficient basis for judging mathematical depth.
(词数: 175)
- 中文备忘: 欧几里得那个式子里的数可以不是素数, 证明照样说明任何有限的素数表都不完整. 取前六个素数, 乘起来再加一, 得到 $30031$. $30031=59\times 509$, 所以它不是素数. 证明仍然成立. $30031$ 的素因子不可能是原来表上的任何一个素数, 因为用表里的素数去除, 余数都是一. 这个例子里 59 和 509 都是新的, 所以新素数出现在分解里, 不是黑板上那个数本身. 课堂里那句很整齐的话, "我们构造出一个新素数", 把两种情形压成了一种. 有时那个大数自己就是素数. 有时像这里一样它不是, 新素数只是它的一个因子. 欧几里得自己的论证两种情形都留着. 短句子帮初学者看见想法, 也把这个区别藏了起来. 优雅的呈现可以帮助理解, 但它不足以用来判断数学的深度.
- 不要说: 不要说 Euclid constructs a new prime. 不要说 $N$ 一定是素数. 不要把 $30031$ 改口说成素数.
- 事实状态: 可直接说.
- 若被追问: The contradiction is not "this number is prime." The list was supposed to contain every prime, and a prime factor outside the list breaks that. If the big number is prime, the factor is the number itself. If not, as with 30031, the factor is still outside. It does not name the next prime in order, or the gaps.
  中文: 矛盾不是 "这个数是素数", 而是表外还有素因子; $30031$ 不是素数也没关系, 而且这不给出下一个素数, 也不给出间隔.

### Q3. What Euler adds
- 优先级: 必背
- 背景: 数论
- EN question: Euclid already shows that the primes never run out. You said Euler's product also gives a property of their distribution, and that this proof gives rise to analytic number theory. What is the extra property, and do you still want the founding claim?
- 中文问题: 欧几里得已经说明素数列不完. 你说欧拉的乘积还给出了它们分布的一个性质, 并且这则证明催生了解析数论. 多出来的性质是什么? 创立这门学问的说法, 你还保留吗?
- EN answer: Euler shows that the sum of one over each prime grows without bound, and that extra fact is not the founding of a whole field. Euclid shows only that the primes never run out. An infinite list can still be sparse. The squares go on forever, but the sum of one over each square settles to a finite value. Euler's product, a product with one factor for each prime, is what sees the difference. Expand it, using unique factorization into primes, and the factors rebuild the sum of the reciprocals of all positive integers. That sum grows without bound, and from this Euler concludes that the primes are too numerous for the sum of their own reciprocals to settle. I would call Euler a major analytic precursor. Historians often date the field as a discipline to Dirichlet in 1837, and Riemann in 1859 later transformed it with the complex zeta function. Elegant presentation can help understanding, but it is not a sufficient basis for judging mathematical depth.
(词数: 178)
- 中文备忘: 欧拉证明的是素数倒数和会无限变大; 这不是一门学问的创立. 欧几里得只说明素数永远列不完. 平方数永远有下一个, 可是平方数倒数和会停在有限值. 欧拉乘积用唯一分解把全体正整数的倒数和拼回来, 再逼出素数倒数和也发散. 我会把欧拉称作重要的解析先驱. 史学上常把学科定在 1837 年的 Dirichlet; 1859 年的 Riemann 又用复 zeta 做了转折. 优雅的呈现可以帮助理解, 但它不足以用来判断数学的深度.
- 不要说: 不要说 Euler founded analytic number theory, 也不要说 begins with Euler 1737 (无 hedge).
- 事实状态: 必须加限定. 倒数和发散可说; 创立学科禁止.
- 若被追问: I keep the extra property, sum of one over p diverges. I drop any founding claim. Often dated as a discipline to Dirichlet 1837; Euler is a precursor; Riemann 1859 is a later transformation.
  中文: 我保留素数倒数和发散; 学科常定在 Dirichlet 1837, Euler 是先驱, Riemann 是后来转折.

### Q4. Zu and Archimedes
- 优先级: 必背
- 背景: 课程要求
- EN question: You presented Zu Chongzhi and Archimedes as one story: an inscribed polygon, a circumscribed polygon, and the method of exhaustion, elegantly trapping pi. How much of that is a method we can still read, and how much is a later retelling?
- 中文问题: 你把祖冲之和阿基米德讲成同一个故事: 内接多边形, 外切多边形, 穷竭法, 优雅地夹住圆周率. 这里面有多少是我们还能读到的方法, 有多少只是后来的转述?
- EN answer: Archimedes left a polygon proof we can still read; Zu Chongzhi left sharper numbers whose method we cannot read. Archimedes sets a 96-sided polygon inside the circle against a 96-sided polygon outside it. The bounds come from comparing their perimeters, and they pin pi between 223 over 71 and 22 over 7. A history compiled after Zu's death places pi between 3.1415926 and 3.1415927, and it gives the fraction 355 over 113. Those figures are solid. The steps are not, because no write-up of his procedure survives. I should not have put both men under one method of exhaustion, as if both write-ups were in our hands. One side is a surviving argument, and the other is a surviving numerical record. What I can honestly compare is a shared idea: more sides bring a polygon closer to a circle, and a lower bound can stand next to an upper bound. Elegant presentation can help understanding, but it is not a sufficient basis for judging mathematical depth.
(词数: 168)
- 中文备忘: 阿基米德留下了我们现在还能读到的多边形证明; 祖冲之留下了更尖的数字, 方法却读不到. 阿基米德在圆里面放一个 96 边的多边形, 在圆外面再放一个 96 边的多边形. 上下界来自比较这两条周长, 于是圆周率被夹在 $223/71$ 和 $22/7$ 之间. 祖冲之去世以后编成的史书, 把圆周率放在 $3.1415926$ 和 $3.1415927$ 之间, 并且记下分数 $355/113$. 这些数字是站得住的. 步骤站不住, 因为他的具体做法没有传下来. 我不该把两个人说成共用同一种穷竭法, 好像两份原稿都在手里. 一边是还在的论证, 另一边是还在的数字记录. 我能够诚实放在一起的, 只是一个共同想法: 边越多, 多边形越像圆, 下界旁边可以有一个上界. 优雅的呈现可以帮助理解, 但它不足以用来判断数学的深度.
- 不要说: 不要说两人用的是同一套内接加外切. 不要编祖冲之的边数. 不要说谁抄了谁.
- 事实状态: 必须加限定.
- 若被追问: Archimedes is third century BCE and Zu is fifth century CE. The earlier Chinese method I can still read is Liu Hui's: a polygon inside the circle, sides doubled, and an estimate of the gap. That is not Archimedes' pair, and it is not Zu's lost book. 355 over 113 is much sharper, and 22 over 7 is only a coarser value beside it.
  中文: 两人相隔大约七个世纪; 能读到的更早中文方法是刘徽的内接加倍, 不是阿基米德的内外一对, 也不是祖冲之没传下来的写法; $355/113$ 更尖, $22/7$ 只是较粗的值.

### Q5. Three layers of "for all"
- 优先级: 必背
- 背景: 分析
- EN question: You placed the epsilon-delta definition of a limit on level three of Kleene's arithmetical hierarchy, next to those sentences about HKU students, and you concluded that past three layers people cannot really handle the logic. Are those the same kind of statement, and is that conclusion a theorem?
- 中文问题: 你把极限的 epsilon-delta 定义放进克林的算术层级的第三层, 和那些港大学生的句子放在一起, 并说超过三层人就处理不了. 这些是同一类语句吗? 这个结论是一条定理吗?
- EN answer: The student sentences and the limit definition are classroom pictures of nested words, not entries in that classification, and three layers are not a theorem about human thought. Take the epsilon-delta definition. In words it says: for every tolerance, there exists a threshold, such that for every input close enough to the point in question, the output stays inside the tolerance. That is three nested layers, and they range over real numbers, not over the counting numbers. The classification I cited organizes statements about the counting numbers. Borrowing its way of counting layers does not move a definition from analysis onto that list. In class we hide the three layers under the single word "limit," and that packaging is why a person can work with the idea every week. The unpacked sentence really is awkward. The awkwardness is not a proved ceiling on thought. Elegant presentation can help understanding, but it is not a sufficient basis for judging mathematical depth.
(词数: 165)
- 中文备忘: 那些关于学生的句子和极限定义, 都只是课堂上用来展示词语一层层套住的图景, 不是我引用的那种分类里的条目, 而三层也不是一条关于人的思维的定理. 就拿 epsilon-delta 定义来说. 用嘴说出来是: 对每一个容忍度, 都存在一个门槛, 使得每一个离目标足够近的输入, 算出来的值都落在容忍度里面. 这是三层嵌套, 管的是实数, 不是数数目用的自然数. 我引用的分类, 整理的是关于自然数的语句. 借来它数层次的办法, 并不能把分析里的定义搬进那张清单. 上课的时候, 我们把这三层藏进 "极限" 这一个词, 所以人每个星期都用得动. 把句子完全拆开, 听上去确实别扭. 所以三层只说明这句话拆开以后难念, 不说明思维有一条已经证明的上限. 优雅的呈现可以帮助理解, 但它不足以用来判断数学的深度.
- 不要说: 不要说港大例句就是 $\Pi^0_1$, $\Pi^0_2$, $\Pi^0_3$. 不要说 epsilon-delta 是算术层级里的语句. 不要说超过三层人就不能思考, 并把它说成定理.
- 事实状态: 可直接说.
- 若被追问: The third HKU sentence shows the gap. "All of them" has no clear owner, so it is not a clean third layer. A statement in that classification talks about the counting numbers. The limit definition talks about real numbers. Packing them into the word "limit" helps. That is exposition, not a law that thought stops at three.
  中文: 第三句里的 "all of them" 没有主人; 那种分类管自然数, 极限定义管实数, 三层只是讲解, 不是思维停在三层的定律.

### Q6. The 2026 claims
- 优先级: 必背
- 背景: 计算机
- EN question: You dated a disproof of the unit distance conjecture to June, then said that in October the exponential time hypothesis fell, and that three pillars of complexity have essentially fallen. Which of those claims can you still defend in this room?
- 中文问题: 你把单位距离猜想的反证说成六月, 又说十月指数时间假设倒了, 于是复杂度的三根支柱基本上倒了. 这些话里面, 哪几句你现在还能在这间教室里辩护?
- EN answer: The distance result I can defend was made public in May, not June; the October hardness claim is still under review; and the three-pillars slogan has to come out. The unit distance conjecture, the long-standing guess that if you place n points in the plane you get only slightly more than n pairs at one fixed distance, was met on 20 May 2026 by a construction with many more such pairs, for infinitely many n. The construction uses ideas from algebraic number theory rather than a prettier drawing. It does not finish every question about distances in the plane. External mathematicians checked the argument and wrote it out more clearly. Gowers called the result "a milestone in AI mathematics." Bloom wrote that the original proof was valid, and that humans still digested and improved it. I will not stretch that checked piece of geometry into a separate October announcement. A claim still being examined is not a theorem, and one assumption about hard puzzles is not a set of pillars. The model's private arithmetic is not the proof. The proof is the argument a mathematician can check. Elegant presentation can help understanding, but it is not a sufficient basis for judging mathematical depth.
(词数: 205)
- 中文备忘: 我能辩护的距离结果是五月公开的, 不是六月; 十月那条关于难度的宣称还在审查; "三根支柱" 的口号必须拿掉. 单位距离猜想是一个放了很久的猜测: 平面上放 n 个点, 处在同一个固定距离上的点对, 只会比 n 略多一点. 2026 年 5 月 20 日的一个构造, 对无穷多个 n, 给出了多得多的这种点对. 构造用到的是代数数论, 不是把图画得更漂亮. 它没有把平面上的距离问题全部做完. 外部的数学家把论证核对过, 并且写得更清楚. Gowers 称这个结果为 "a milestone in AI mathematics". Bloom 则写道, 最初那份证明是成立的, 同时人类仍然把它消化并改进了. 我不会把这件已经核对过的几何结果, 撑成另一则十月的消息. 还在受审的宣称不是定理, 关于难题的一个假设也不是一整排支柱. 模型私下里的运算不是证明. 证明是数学家能核对的那份论证. 优雅的呈现可以帮助理解, 但它不足以用来判断数学的深度.
- 不要说: 不要说六月. 不要说三根支柱已经倒下. 不要说 attention 或矩阵乘法就是证明. 不要说 AI 靠暴力搜索. 不要说平面距离问题已被全部做完. 不要说 ETH 已结案.
- 事实状态: 必须加限定.
- 若被追问: The October claim still needs a hedge. OpenAI, and separately Anthropic, announced that the exponential time hypothesis had failed, with machine-checked write-ups. I have not seen a public certification from the people asked to examine it. I will not call that a fallen pillar. Even if it holds, it does not settle P versus NP.
  中文: 十月只是 OpenAI 和 Anthropic 各自宣布指数时间假设失败, 有机器核对的文本, 但我没看到审查者的公开认定; 这不是支柱倒下, 也不解决 P 对 NP.


### Q7. Expert beauty vs outsider glance
- 优先级: 必背
- 背景: 数论
- EN question: Tim, outsiders stare at 9801 and 1103 and call the series opaque, while people who work with these formulas often find them beautiful. Are you using a Rota-style gap between enlightenment and first glance, or are you still calling the mathematics inelegant?
- 中文问题: Tim, 外行盯着 9801 和 1103 觉得级数难懂, 做这行的人却常常觉得它美. 你是在用 Rota 那种 "看懂结构后的 enlightenment" 和 "第一眼" 的差别, 还是仍在说数学本身不优雅?
- EN answer: Experts who see the modular or CM structure often find the depth of Ramanujan's one-over-pi series beautiful; outsiders mainly notice integers that look unrelated to a circle. That is a Rota-style gap between enlightenment for someone who already knows the theory and a first glance for someone who does not. Take 9801 and 1103 on the slide. They are not measuring radii; they come from special values of classical elliptic modular invariants at a CM point, the N equals 58 case. 9801 is the transparent piece; 1103 sits deeper. Once that determination is visible, the constants stop looking random. The same series adds about eight digits of pi per term. I will not call the mathematics ugly, long, or lacking beauty, and I am not calling the bare digit string elegant by itself. When mathematicians speak of elegance here, they often mean that the theory has already fixed those numbers and that the convergence matches the theory. Elegant presentation can help understanding, but it is not a sufficient basis for judging mathematical depth.
(词数: 186)
- 中文备忘: 看得见模 / CM 结构的人常常觉得拉马努金 $1/\pi$ 级数的深刻处美; 外行主要看见跟圆无关的整数. 这是 Rota 式的差别: 一边是已经懂理论的人的 enlightenment, 一边是第一眼. 9801 和 1103 来自 CM 点上经典椭圆模不变量的特殊值, 这里是 $N=58$; 9801 较透明, 1103 更深. 大约每项八位. 我不会说数学又丑又长, 也不是说那串表面数字本身就优雅. 这里说优雅, 多半是指理论钉住常数, 并且收敛与理论匹配. 优雅的呈现可以帮助理解, 但它不足以用来判断数学的深度.
- 不要说: 不要说级数 ugly / long / mathematically not beautiful. 不要说裸数字串本身 elegant. 不要说是模方程的根. 不要和 Heegner / $d=-163$ 混装.
- 事实状态: 必须加限定.
- 若被追问: Enlightenment here means seeing why the theory forces those integers and that speed. I keep the outsider glance. I withdraw any verdict that the mathematics itself lacks beauty.
  中文: enlightenment 是看见理论为何钉住常数和速度; 我只留外行第一眼, 收回数学本身不美的判决.

### Q8. Singular moduli under pressure
- 优先级: 必背
- 背景: 数论
- EN question: You retreated from "roots of modular equations" to "special values." If I press you on singular moduli and class invariants, what are you actually prepared to say in front of this class?
- 中文问题: 你已经从 "模方程的根" 退到 "特殊值". 如果我继续追问 singular moduli 和 class invariants, 你在这间教室里到底准备说到哪一步?
- EN answer: Past "special values," the safest classroom line is a name, not a derivation: those integers are tied to the N equals 58 CM and class-invariant story. I cannot unpack class-field theory on this slide. What I will not say is that 1103 or 9801 is simply a root of a modular equation I can circle for the class, that both constants are the same class invariant, or that this is the Heegner class-number-one package with discriminant minus 163. That last package belongs to the later Chudnovsky series. The point for our talk is smaller. The constants look arbitrary to someone who has just watched polygons trap a circle, and they look determined to someone who already lives in that theory. About eight digits per term is the classroom-safe payoff I can state without deriving the functions. If you ask me to compute a class invariant here, I should stop. Elegant presentation can help understanding, but it is not a sufficient basis for judging mathematical depth.
(词数: 165)
- 中文备忘: 若再往 "特殊值" 后面追, 我能守住的是名称, 不是推导: 这些整数连着 $N=58$ 的 CM / class-invariant 故事. 我不能在幻灯片上拆开类域论. 我不会说 1103 或 9801 就是某个模方程的根, 不会说两个常数是同一个 class invariant, 也不会说这是 Heegner / class number 1 / $d=-163$ 那一套 (那是更晚的 Chudnovsky). 对我们的讲题, 重点更小: 刚看完多边形夹圆的人会觉得常数任意, 已经住在那套理论里的人会觉得它被定死. 大约每项八位是我能不推导就说的收益. 若要我现场算, 我应当停. 优雅的呈现可以帮助理解, 但它不足以用来判断数学的深度.
- 不要说: 不要说它们就是模方程的根. 不要混装 Heegner / $u_{29}$ is a singular modulus / class number 1. 不要现场推导.
- 事实状态: 必须加限定. 名称级 $N=58$ 可说; 推导与混装禁止.
- 若被追问: I can name the N equals 58 CM story and refuse the derivation. For this talk, determination plus rapid digits is enough; computing them is not.
  中文: 我只命名 $N=58$ 的 CM 故事并拒绝推导; 课堂只说到被定死加上快速出位.

### Q9. Seventeen series and the 1914 paper
- 优先级: 必背
- 背景: 数论
- EN question: Your script said Ramanujan discovered seven infinite series for pi. People who know the 1914 paper usually say seventeen series for one over pi. Which count are you defending, and which paper do you mean if I ask you to name it?
- 中文问题: 你的讲稿说拉马努金发现了七条算圆周率的无穷级数. 知道 1914 年那篇的人通常说有十七条 $1/\pi$ 级数. 你现在守哪一个数目? 若我问是哪篇论文, 你指哪一篇?
- EN answer: The careful count is seventeen series for one over pi in Ramanujan's 1914 paper, not seven; "seven" on the script was my compression, and I withdraw it as a count. The paper is Modular Equations and Approximations to pi, in the Quarterly Journal of Mathematics, volume 45, pages 350 to 372. Near the end he records seventeen series of that type; the last is the famous rapidly convergent one that people usually quote. I am not claiming I can reproduce all seventeen from memory in this room. What I can stand behind for the talk is narrower: the famous series involves integers such as 9801 and 1103, they come from CM special values at N equals 58, and one gets roughly eight digits of pi per term. If you ask which paper, that 1914 note is the one I mean; later work in the same family, including the Chudnovsky series with discriminant minus 163, belongs after Ramanujan. Elegant presentation can help understanding, but it is not a sufficient basis for judging mathematical depth.
(词数: 178)
- 中文备忘: 仔细数是 1914 年论文里十七条 $1/\pi$ 级数, 不是七条; 讲稿上的 "七" 我收回. 论文是 Modular Equations and Approximations to $\pi$, Quart. J. Math. 45 (1914), 350–372. 文末十七条; 最后一条最有名. 我不能默写全部十七条. 讲题里能守住的更窄: 最有名那条含 9801 与 1103, 来自 $N=58$ 的 CM 特殊值, 大约每项八位. Chudnovsky 更晚同族, 对应 $d=-163$, 不是那十七条之一. 优雅的呈现可以帮助理解, 但它不足以用来判断数学的深度.
- 不要说: 不要再坚持 seven. 不要把 Chudnovsky 算进 1914 的十七条.
- 事实状态: 可直接说 seventeen 与书目; 默写十七条禁止.
- 若被追问: Seventeen is the count in that 1914 paper; seven was slide shorthand. Chudnovsky is later, same family, not one of the seventeen.
  中文: 十七条是 1914 那篇的数目; 七只是幻灯片缩写; Chudnovsky 更晚同族.

### Q10. "Giving rise" to analytic number theory
- 优先级: 必背
- 背景: 数论
- EN question: You said Euler's product linked number theory with analysis and gave rise to analytic number theory. In a common-core talk, what may "giving rise" mean, and where do Dirichlet and Riemann sit if I refuse the founding story?
- 中文问题: 你说欧拉乘积把数论与分析连起来, 并催生了解析数论. 在一门共同核心课上, "催生" 最多能说到哪一步? 若我不接受创立故事, Dirichlet 和 Riemann 放在哪里?
- EN answer: Euler supplies an early analytic link to the primes; I should not call that the founding of analytic number theory. What he shows with the Euler product is that the sum of one over each prime diverges. That is more than Euclid's infinitude alone, because an infinite set can still be sparse, as the squares show. In a common-core talk, "giving rise" can only mean that infinite sums and primes were already talking to each other in the eighteenth century. It cannot mean that one argument opened the modern field by itself. Historians often date the field as a discipline to Dirichlet's 1837 work on primes in arithmetic progressions, and Riemann's 1859 memoir as the move that puts the zeta function into the complex plane. I keep Euler's divergence fact as a precursor link. I drop any claim that he founded the later subject single-handedly. Elegant presentation can help understanding, but it is not a sufficient basis for judging mathematical depth.
(词数: 161)
- 中文备忘: 欧拉提供的是与素数的早期分析联系; 我不该称之为解析数论的创立. 欧拉乘积多给出素数倒数和发散. 在共同核心课上, "催生" 最多表示十八世纪里无穷和与素数已经在对话. 史学上常把学科定在 Dirichlet 1837; Riemann 1859 把 zeta 放进复平面. 我保留发散事实, 丢掉他独自创立的说法. 优雅的呈现可以帮助理解, 但它不足以用来判断数学的深度.
- 不要说: 不要说 Euler founded analytic number theory / begins with Euler 1737 无 hedge.
- 事实状态: 必须加限定.
- 若被追问: "Giving rise" means an early bridge only. Often dated as a discipline to Dirichlet 1837; Euler is a precursor; Riemann 1859 is a later transformation.
  中文: "催生" 只是早期桥梁; 学科常定在 1837, Euler 是先驱, Riemann 是后来转折.

### Q11. Hardy's economy: Euclid or Euler?
- 优先级: 备用
- 背景: 数论
- EN question: Hardy's taste often rewards economy of means. Is that better satisfied by Euclid's short proof than by Euler's product argument, and if so, does that damage your claim that elegance of presentation is not enough to judge depth?
- 中文问题: Hardy 的口味常常奖励手段上的节省. 欧几里得的短证明是否比欧拉乘积更满足这一点? 若是, 这会不会伤到你 "呈现是否优雅不足以判断深度" 的论点?
- EN answer: Yes, Hardy's demand for economy of means is better satisfied by Euclid's short argument than by Euler's product, and that contrast supports our thesis rather than hurting it. Euclid shows that no finite list of primes is complete, in a proof short enough for a primary-school olympiad book. Euler needs an infinite product, unique factorization, and a comparison with the harmonic series to reach the stronger statement that the sum of one over each prime diverges. If elegance meant only short presentation, Euclid would look deeper than Euler, which is the wrong ranking for content. The extra depth in Euler is exactly the distribution fact, not a prettier page. Hardy's economy rewards clean means; it does not certify that the shortest write-up measures mathematical depth. Our claim was never that Euclid is shallow. It was that an elegant packaging can help a beginner see an idea, while a heavier packaging can still carry a stronger theorem. Elegant presentation can help understanding, but it is not a sufficient basis for judging mathematical depth.
(词数: 176)
- 中文备忘: 是的, Hardy 对手段节省的要求, 欧几里得比欧拉更满足, 而这个对照支持我们的论点. 欧几里得短到能进小学奥数书. 欧拉需要无穷乘积才能得到素数倒数和发散. 若优雅只等于篇幅短, 就会按内容排错序. 欧拉多出来的深度正是分布事实. Hardy 的节省奖励干净的手段, 并不证明最短写法就能度量深度. 我们从未说欧几里得浅. 优雅的呈现可以帮助理解, 但它不足以用来判断数学的深度.
- 不要说: 不要说 Euclid is shallow. 不要说 Euler founded the field.
- 事实状态: 可直接说.
- 若被追问: Economy favors Euclid's write-up; depth of content favors Euler's extra distribution fact. That split is why presentation elegance is not a depth meter.
  中文: 手段节省偏向欧几里得, 内容深度偏向欧拉多出的分布事实; 这正说明呈现优雅不是深度计.

### Q12. Why 396, and elegant by definition?
- 优先级: 备用
- 背景: 数论
- EN question: If those constants come from modular forms, is the series elegant by definition? And while we are there: why does 396 appear, and how should I place the later Chudnovsky series relative to Ramanujan?
- 中文问题: 若这些常数来自模形式, 这个级数是否因此就 "定义上优雅"? 顺便问: 为什么会出现 396? 更晚的 Chudnovsky 级数相对拉马努金应怎么放?
- EN answer: The series is not elegant merely because the words modular forms can be attached to it; elegance still depends on whether the listener can see the determination, and later Chudnovsky work sits in the same broad family without rewriting Ramanujan's count. Ramanujan wrote modular equations and elliptic modular theory; modular forms is later language. On the famous series, 396 helps set the size of each term; a rough digit count is about eight digits per term, since log base ten of 396 to the four over 256 is about 7.98. I will not derive that on the board. The Chudnovsky brothers later gave a related, even faster series associated with discriminant minus 163; calling it the same family is fair, calling it one of Ramanujan's seventeen is not. Modular or CM structure explains why experts often find depth; it does not turn the outsider's bafflement into a mathematical defect, and it does not make elegant by definition a free pass. Elegant presentation can help understanding, but it is not a sufficient basis for judging mathematical depth.
(词数: 182)
- 中文备忘: 级数并不会因为能贴上 "模形式" 就自动优雅; 优雅仍取决于听者是否看得见常数被定死. 拉马努金写的是模方程 / 椭圆模理论; modular forms 是后设语言. 396 帮助定出每项大小; 约八位来自 $\log_{10}(396^4/256)\approx 7.98$. Chudnovsky 更晚同族, 对应 $d=-163$, 不是 1914 十七条之一. 模 / CM 结构解释专家为何常觉深; 它不会把外行的卡住变成数学缺陷, 也不会让 "定义上优雅" 变成免死金牌. 优雅的呈现可以帮助理解, 但它不足以用来判断数学的深度.
- 不要说: 不要说有模形式就必然优雅. 不要说 Ramanujan used modular forms (说满). 不要把 Chudnovsky 算进十七条.
- 事实状态: 必须加限定.
- 若被追问: Modular origin explains expert taste; it does not grant elegance by definition. 396 helps set the term size behind the eight-digits rule of thumb. Chudnovsky is later, same family, discriminant minus 163.
  中文: 模来源解释专家口味, 不自动授予优雅; 396 帮助定出约八位; Chudnovsky 更晚同族, $d=-163$.


### Q13. ETH, three pillars, what remains
- 优先级: 必背
- 背景: 计算机
- EN question: Tim, you said October knocked down the exponential time hypothesis and that three pillars of complexity had essentially fallen. With a CS ear in the room: what can you still defend, and what do you withdraw?
- 中文问题: Tim, 你说十月把指数时间假设打掉了, 复杂度的三根支柱基本上倒了. 这间教室里有人听过计算机: 你还能守住什么, 又收回什么?
- EN answer: I can still defend the May unit-distance announcement as a checked piece of geometry; I cannot defend the October ETH claim as a settled theorem, and the three-pillars slogan has to come out. OpenAI on 17 and 25 October 2026, and Anthropic around 26 October, posted claimed refutations of the exponential time hypothesis with Lean write-ups. Impagliazzo has said he is not one hundred percent certain. That remains a claim under review, not a classroom theorem. The October batch mixed mathematics, computer science, and physics headlines; it was not three pillars of complexity theory falling together. Even if ETH failed, that would not settle P versus NP. What I will keep is narrower: a network can generate candidate text by attention and matrix multiplication, but acceptance still needs a human reader or a proof checker. The model's private arithmetic is not the proof itself. Elegant presentation can help understanding, but it is not a sufficient basis for judging mathematical depth.
(词数: 160)
- 中文备忘: 我还能守住五月单位距离作为已核对的几何结果; 十月 ETH 不能当已结案定理, "三根支柱" 必须拿掉. OpenAI 在 2026-10-17/25, Anthropic 约 10-26, 贴出带 Lean 稿的反驳声称. Impagliazzo 说 not 100% certain. 仍在审查. 十月那一批是数学 / 计算机 / 物理标题混在一起, 不是复杂度三根柱子一起倒. 就算 ETH 失败, 也不解决 P vs NP. 网络可用 attention 和矩阵乘法生成候选文本, 接受仍需人或证明检查器. 优雅的呈现可以帮助理解, 但它不足以用来判断数学的深度.
- 不要说: ETH 已结案; 三根支柱倒下; 解决了 P vs NP.
- 事实状态: 必须加限定.
- 若被追问: Lean checked the labs' own formal statements; that is not yet public certification that textbook ETH is false. I will not say three pillars fell.
  中文: Lean 核的是实验室自己的形式陈述, 不等于教科书 ETH 已假; 不说三支柱倒下.

### Q14. Attention, matrix multiplication, and "surrender to AI"
- 优先级: 必背
- 背景: 计算机
- EN question: Your script said nested logic is just attention and matrix multiplication, and then you said you wanted to surrender to AI. Does that mean an accepted proof is only network arithmetic?
- 中文问题: 你的讲稿说嵌套逻辑对模型来说只是 attention 和矩阵乘法, 接着又说想向 AI 投降. 这是不是等于说, 被接受的证明只是网络算术?
- EN answer: Attention and matrix multiplication generate candidate text; they do not by themselves make an accepted proof. The surrender line was a temptation, not a theorem, and I will not surrender judgment. In the script I said that for a language model a long chain of nested logic is just computing attention, just some matrix multiplications. That describes how the network runs while it writes. It does not describe what the mathematical community accepts. A proof is an argument a person can check, or a formal text a checker such as Lean can verify. Candidate output can look fluent and still be wrong. So when I said I wanted to surrender, I meant the results are tempting when nesting feels heavy for humans. Beauty, utility, and the Way in this course still need human checking, rewriting, and critique. I will not quote an unverified parameter count. Elegant presentation can help understanding, but it is not a sufficient basis for judging mathematical depth.
(词数: 172)
- 中文备忘: attention 和矩阵乘法生成候选文本, 本身不等于被接受的证明. "投降" 是诱惑, 不是定理, 我不会交出判断. 讲稿那句描述网络怎么写字, 不是共同体接受什么. 证明是人能核对的论证, 或 Lean 能核验的形式文本. 候选输出可以很顺仍然错. 我说想投降, 是指嵌套对人很重时结果很诱人. 本课的美, 用处, 与 Way 仍要人类核对, 改写与批判. 参数量未核到, 不说. 优雅的呈现可以帮助理解, 但它不足以用来判断数学的深度.
- 不要说: attention = 证明; hundreds of billions; 无转折的 surrender.
- 事实状态: 必须加限定. 已按第 6 轮核查改口.
- 若被追问: Temptation to lean on machine drafts is real. Acceptance still needs a human reader or Lean. Attention is not the published argument.
  中文: 想靠机器草稿的诱惑是真的; 接受仍要人或 Lean; attention 不是已发表论证.

### Q15. Epsilon-delta, hierarchy, statement vs proof complexity
- 优先级: 必背
- 背景: 分析
- EN question: Press harder than the three-layers slide. Is epsilon-delta literally on the arithmetical hierarchy, and are you confusing how hard a statement is to write with how hard it is to prove? Think of Fermat if you need a contrast.
- 中文问题: 比三层那页再压紧一点. epsilon-delta 真的落在算术层级上吗? 你是不是把 "陈述写起来多难" 和 "证明起来多难" 混了? 需要对照的话可以想 Fermat.
- EN answer: Epsilon-delta really has nested quantifiers over real numbers; that does not place it on Kleene's arithmetical hierarchy as a Pi-zero-three sentence, and statement complexity is not the same as proof complexity. The classroom limit definition has three nested layers over reals. The hierarchy organizes statements about the counting numbers, so borrowing its layer count does not move a definition from analysis onto that list. The HKU student sentences were informal pictures; they are not literal Pi-zero-n entries. Calling three layers a cognitive ceiling was only an analogy, not a theorem, and not Miller's magical number either. A separate cut matters for depth talk: Fermat's last theorem can be stated briefly, while its known proof is enormous. So a short surface statement need not mean a short proof, and a packed word like limit can hide hard nesting without measuring how deep the mathematics is. Elegant presentation can help understanding, but it is not a sufficient basis for judging mathematical depth.
(词数: 160)
- 中文备忘: epsilon-delta 有实数上的嵌套量词, 但不是算术层级里的 $\Pi^0_3$. 陈述复杂度 ≠ 证明复杂度. 港大例句不是字面 $\Pi^0_n$. 三层是比方, 不是思维定理, 也不是 Miller 7±2. Fermat 最后定理可以陈述很短, 已知证明却极大. 优雅的呈现可以帮助理解, 但它不足以用来判断数学的深度.
- 不要说: 港大例句 = $\Pi^0_n$; $\varepsilon$-$\delta=\Pi^0_3$; 认知科学已证明三层上限.
- 事实状态: 可直接说量词类比与 Fermat 对照.
- 若被追问: Statement complexity counts how a claim is written; proof complexity asks how hard it is to establish. Three layers remains an analogy, not a law of thought.
  中文: 陈述看写法, 证明看建立有多难; 三层只是类比.

### Q16. Why still crave elegance
- 优先级: 必背
- 背景: 课程要求
- EN question: If elegance of presentation is not a reliable meter of depth, why do humans still crave it so strongly? Are you smuggling in a brain science claim under "cognitive compression"?
- 中文问题: 若呈现是否优雅不是可靠的深度计, 人为什么还这么渴求优雅? 你说的 "cognitive compression" 是不是偷运了一条脑科学定理?
- EN answer: Humans still chase elegance because short packaging helps shared understanding, but that craving is a cultural claim about compression, not a neuroscience theorem that elegance equals depth. Once nesting gets awkward, people reach for a compact label. The word limit packs three layers so a class can work with the idea every week. That is cognitive compression as a story about how a community talks: we prefer forms we can rehearse, teach, and check together. It does not prove that brains stop at three quantifiers, and Miller's seven plus or minus two is not a theorem that forces elegance. Ramanujan's series looks opaque at a glance and deep once the structure is visible; Euclid's short proof is elegant in means while Euler's heavier product carries an extra distribution fact. So we keep craving elegance as a tool for understanding, while refusing to use it as a depth meter. Elegant presentation can help understanding, but it is not a sufficient basis for judging mathematical depth.
(词数: 168)
- 中文备忘: 人仍追优雅, 因为短包装帮助共同理解; 这是文化主张, 不是神经科学定理. "极限" 把三层装进去是教学压缩. 它不证明脑子停在三层, Miller 7±2 也不是强制优雅的定理. 拉马努金第一眼难, 看见结构后深; 欧几里得手段省, 欧拉更重却多出分布事实. 优雅的呈现可以帮助理解, 但它不足以用来判断数学的深度.
- 不要说: cognitive compression = 已证明的脑定理; 最短证明最深.
- 事实状态: 必须加限定.
- 若被追问: Compression explains why we still crave elegant packaging after we deny that elegance measures depth. It is not a neuroscience theorem, and it does not rank theorems by page length.
  中文: 压缩解释渴求, 不是脑定理, 也不按页数排名.

### Q17. CLO 1 and cultural focus
- 优先级: 必背
- 背景: 课程要求
- EN question: Looking at CLO 1: beauty, utility, and the Way. In a common-core room with a high-school-level audience, are you doing technical history inside mathematicians' circle, or talking about how humans value beauty?
- 中文问题: 对着 CLO 1: beauty, utility, and the Way. 在共同核心课, 听众可能停在高中数学: 你是在做数学家圈子里的技术史, 还是在谈人如何给美赋值?
- EN answer: For this course we are mainly talking about how humans value beauty, utility, and the Way of mathematics, not delivering a specialist technical history aimed only at other mathematicians. CLO 1 asks us to appreciate and describe those three. Our audience may stop at high-school mathematics, so the point is cultural criticism: when people call a proof elegant, what are they praising, presentation, contribution, or understanding? Those three labels are our classroom synthesis for the talk; Rota's safer core is that elegant presentation is not the same as beauty or enlightenment. Euclid versus Euler, and the outsider glance at Ramanujan, are cases for that distinction. I should stay lighter on founding dates and technical derivations than a seminar would. The May geometry case and the still-under-review ETH claim are contemporary tests of the same habit: do not let a polished story outrun what has been checked. Elegant presentation can help understanding, but it is not a sufficient basis for judging mathematical depth.
(词数: 172)
- 中文备忘: 这门课主要谈人如何给美, 用处, 与 Way 赋值, 不是专家技术史. CLO 1 要 appreciate and describe. 三分法是课堂合成; Rota 更稳的核心是优雅呈现 ≠ 美 / enlightenment. 欧几里得对欧拉, 外行看拉马努金, 是区分案例. 五月几何与仍在审查的 ETH, 提醒别让漂亮故事跑过已核对的东西. 优雅的呈现可以帮助理解, 但它不足以用来判断数学的深度.
- 不要说: 把课说成 specialist technical history; 假页码说 Rota 原文三分法.
- 事实状态: 可直接说 CLO 1; 三分法标明合成.
- 若被追问: CLO 1 is for a broad class. I use cases to illustrate how people assign value, not a full technical history for specialists only.
  中文: CLO 1 面向广班; 史例说明赋值, 不是专家技术史.

### Q18. Brute force vs understanding
- 优先级: 必背
- 背景: 计算机
- EN question: Your script praised deep reasoning for the unit-distance case, yet elsewhere reduced the model to attention. If an AI draft is not rewritten by humans, does that still count as mathematical understanding, or only as a candidate contribution?
- 中文问题: 讲稿一边夸单位距离案例的 deep reasoning, 一边又把模型压成 attention. 若 AI 草稿没有经人改写, 那算数学理解, 还是只算候选贡献?
- EN answer: I will not call the unit-distance method an exhaustive search without structure, and an AI draft without human checking is a candidate contribution, not automatic understanding. The script praised sustained reasoning in the May construction, and Alon called the method elegant and clever; Litt called it quite clever and natural. That is about the mathematical idea after humans could read it. Elsewhere the same script said nested logic is just attention and matrix multiplication. Those lines conflict if I treat both as full theories of what the machine did. What I can keep is smaller. Generation can propose text; Bloom still wrote that the original proof was completely valid while humans digested and improved it. Contribution can begin as machine output. Understanding, for this common-core talk, is what a reader can explain and check. Without that step, I will not say the community has understood. Elegant presentation can help understanding, but it is not a sufficient basis for judging mathematical depth.
(词数: 161)
- 中文备忘: 我不会把单位距离说成暴力搜索; 未经人核对的 AI 草稿是候选 contribution, 不是自动 understanding. Alon: elegant and clever (方法); Litt: quite clever and natural; Bloom: completely valid, 人类仍改进. 生成可提案; 对本课, understanding 是读者能解释并能核对的东西. 优雅的呈现可以帮助理解, 但它不足以用来判断数学的深度.
- 不要说: 暴力穷举; 未核草稿 = 共同体已理解; 评语张冠李戴.
- 事实状态: 必须加限定.
- 若被追问: Deep-reasoning talk describes the checked idea after humans could read it; attention talk describes network arithmetic while candidate text is generated. Neither lets me call the method brute force, or treat an unchecked draft as finished shared understanding.
  中文: deep reasoning 是人读得懂后的想法; attention 是生成时的网络算术; 都不是暴力搜索, 也不是未核即已理解.


## 追问链 (第 7 轮)

> 来源: [Kane follow-up Q chains](dbb0d620-8233-4d07-8bc4-5106255d0660). 假设主答已说完; 每条约 20–40 秒.

### F1. Name N=58, stop the derivation (follows Q8)
- EN: If I ask you to show why 1103 appears on the board, what happens next?
- 中文: 若要你现场说明 1103 为何出现, 怎么办?
- EN reply: Then I stop. I can name the N equals 58 CM and class-invariant story, and I refuse the derivation. I will not circle 1103 as a root, call both constants the same class invariant, or mash this with Heegner class-number-one and discriminant minus 163. That package belongs to later Chudnovsky work. Determination plus about eight digits per term is the classroom-safe line.
- 中文一句: 追到推导就停: 只命名 $N=58$, 不混 Heegner / $d=-163$.

### F2. Where is the new prime in 30031? (follows Q2)
- EN: 30031 is composite. Point to the contradiction without pretending the big number is prime.
- 中文: $30031$ 是合数. 矛盾在哪?
- EN reply: The contradiction is not that 30031 is prime. Any prime factor lies outside the finite list, because dividing by a listed prime leaves remainder one. Here 30031 equals 59 times 509. Euclid already keeps both cases: sometimes N is prime; sometimes a factor of N is the new prime.
- 中文一句: 矛盾是表外还有素因子; $30031=59\times509$.

### F3. Precursor, not founder (follows Q3)
- EN: What does Euler keep, and where does Dirichlet sit?
- 中文: 欧拉留下什么, Dirichlet 放在哪?
- EN reply: Euler keeps that the sum of one over each prime diverges. I call him a major analytic precursor. Historians often date the field as a discipline to Dirichlet in 1837. Riemann in 1859 is a later transformation. I will not say the subject begins with Euler 1737 without that hedge.
- 中文一句: 留下 $\sum 1/p$ 发散; 学科常定在 Dirichlet 1837.

### F4. Lost method, kept numbers (follows Q4)
- EN: If Zu's method does not survive, what are you still comparing?
- 中文: 方法没传下来, 你还在比什么?
- EN reply: A surviving argument versus a surviving numerical record. Archimedes leaves a readable 96-gon proof. Zu's sharper bounds and 355 over 113 are recorded; the steps do not survive. I should not put both under one method of exhaustion.
- 中文一句: 一边可读证明, 一边留下的数字; 不作同一套穷竭法.

### F5. Hierarchy only as analogy (follows Q5)
- EN: Are the HKU sentences and epsilon-delta literally on the arithmetical hierarchy?
- 中文: 它们是字面落在算术层级上吗?
- EN reply: Only a picture of nesting. The hierarchy is about counting numbers; epsilon-delta quantifies over reals. Three layers as a cognitive ceiling was an analogy, not a theorem, and not Miller's magical number.
- 中文一句: 只是嵌套图景, 不是 $\Pi^0_n$, 也不是思维定理.

### F6. May 20, and who said what (follows Q6)
- EN: Date it again, and split the quotes.
- 中文: 再报日期, 并拆开评语.
- EN reply: Public date is 20 May 2026, not June. Bloom: original proof completely valid, humans still improved it. Gowers: milestone in AI mathematics. Alon: elegant and clever method. Litt: quite clever and natural. I will not merge those four lines into one mouth.
- 中文一句: 2026-05-20; 四人评语不并给人.

### F7. ETH still under review (follows Q13)
- EN: Lean checked something. Does that mean ETH is false, or three pillars fell?
- 中文: Lean 核过, 能不能说 ETH 已假或三支柱倒了?
- EN reply: No. Labs posted claimed refutations with Lean; Impagliazzo is not one hundred percent certain. Lean checked the labs' own formal statements. The October batch was math, CS, and physics headlines, not three pillars of complexity. Even if ETH failed, that would not settle P versus NP.
- 中文一句: 仍在审查; Lean ≠ 结案; 不说三支柱; 不解 P vs NP.

### F8. Temptation, not surrender (follows Q14)
- EN: After your main answer, is judgment still yours?
- 中文: 判断权还在你手里吗?
- EN reply: Judgment stays with humans. Surrender named a temptation, not a hand-over of beauty, utility, or the Way. Attention and matrix multiplication generate candidate text; acceptance still needs a human reader or Lean.
- 中文一句: 结果诱人, 但不交出判断; attention ≠ 被接受的证明.

### F9. Short statement, long proof (follows Q15)
- EN: Are you measuring how hard a claim is to write, or how hard it is to prove?
- 中文: 你量的是陈述还是证明?
- EN reply: Different meters. Fermat's last theorem can be stated briefly while its known proof is enormous. Packing three layers into the word limit helps teaching; it does not prove brains stop at three quantifiers.
- 中文一句: 陈述复杂度 ≠ 证明复杂度; 三层仍是类比.

### F10. CLO 1: valuing beauty (follows Q17)
- EN: Specialist history, or how humans assign value?
- 中文: 专家技术史, 还是谈赋值?
- EN reply: How humans value beauty, utility, and the Way for a broad class. Do not let a polished story outrun what has been checked. I stay lighter on founding dates and derivations than a seminar would.
- 中文一句: CLO 1 面向广班: 谈赋值, 不是专家技术史.

### F11. Candidate contribution without rewrite (follows Q18)
- EN: If an AI draft is never checked, is that understanding?
- 中文: 从未核对的 AI 草稿算理解吗?
- EN reply: No. At most a candidate contribution. Understanding is what a reader can explain and check. I will not call the unit-distance method brute-force search.
- 中文一句: 未核草稿最多是候选 contribution, 不是共同体已理解.

### F12. Classroom triad, not Rota page (follows Q17/Q18)
- EN: Can you defend presentation / contribution / understanding without inventing a Rota page number?
- 中文: 不编页码, 怎么守这三分法?
- EN reply: Classroom synthesis, not Rota page citations. Rota's safer core: elegant presentation is not the same as beauty or enlightenment. Contribution is the extra slot we need for AI drafts.
- 中文一句: 三分法是课堂合成; Rota 更稳的是 elegant presentation ≠ beauty / enlightenment.

### 讲稿原句若在问答复读仍高危
1. 两人共用内接外切 / method of exhaustion
2. seven infinite series
3. roots of certain modular equations
4. lacking elegance 当对数学的判决
5. construct a new prime
6. giving rise to analytical number theory (无 hedge)
7. epsilon-delta is Layer three (字面层级)
8. nesting exceeds three layers = 人处理不了 (当定理)
9. surrender to AI (无转折)
10. hundreds-of-billions + attention = proof
11. Unit Distance in June
12. three pillars ... essentially fallen

---

## 术语表

种子来自 `vocabulary.txt`, 该文件不改. 每条: 英文, 中文, 读音, 一句英文口语定义, 用法, 易混, 事实状态.

### method of exhaustion
- 中文: 穷竭法
- 读音: ig-ZAWS-chun
- EN gloss: A Greek style of proof that traps a quantity between two bounds, then shows the gap can be made as small as you like.
- 用法: 主动说, 只用于阿基米德
- 易混: 不是祖冲之传世文本里的方法名
- 事实状态: 阿基米德可直接说; 安到祖冲之头上必须加限定

### inscribed / circumscribed
- 中文: 内接的 / 外切的
- 读音: in-SKRYBD / SUR-kum-skrybd
- EN gloss: Inscribed: polygon inside the circle, corners on the circle. Circumscribed: polygon around the circle, each side touching once.
- 用法: 主动说时只描述阿基米德
- 易混: 方向不要反; 不要未经限定说祖冲之也是内外一对
- 事实状态: 阿基米德 96 边形可直接说

### modular equation / modular form / CM / singular modulus
- 中文: 模方程 / 模形式 / 复乘 / 奇异模
- 读音: MOD-yoo-ler / see-em
- EN gloss: Ramanujan wrote modular equations and elliptic modular theory; modular forms is later language. The 1103 series ties to CM invariants at $N=58$, not to measuring a circle.
- 用法: 他先说再接. 主动最多说到 special values / CM / $N=58$
- 易混: 不要说 "roots of modular equations"; 不要把 1103 与 9801 说成同一个 class invariant; 不要和 Heegner $d=-163$ / class number 1 / "$u_{29}$ is a singular modulus" 混装
- 事实状态: $N=58$ 与约八位/项可说; 混装与 "Ramanujan used modular forms" 说满, 禁止

### Euler product
- 中文: 欧拉乘积
- 读音: OY-ler PROD-ukt
- EN gloss: An infinite product with one factor for each prime, built so that expanding it lists the positive integers by their prime factorizations.
- 用法: 主动说
- 易混: 不是把素数乘起来再加一; 那是欧几里得的 $N$
- 事实状态: 可直接说; 多给出 $\sum 1/p$ 发散

### prime / prime factor
- 中文: 素数 / 素因子
- 读音: prym / prym FAK-ter
- EN gloss: A prime is greater than one and divisible only by one and itself. A prime factor is a prime that divides a whole number evenly.
- 用法: 主动说
- 易混: $N$ 的素因子不一定是 $N$ 自己; 1 不是素数
- 事实状态: 可直接说

### quantifier
- 中文: 量词
- 读音: KWON-tuh-fy-er
- EN gloss: A phrase such as for all or there exists. It tells you how widely a condition is meant to apply.
- 用法: 主动说, 马上用 for all / there exists 解释
- 事实状态: 可直接说

### arithmetical hierarchy
- 中文: 算术层级
- 读音: a-rith-MET-ih-kul HY-uh-rar-kee
- EN gloss: Kleene's classification of statements about the counting numbers, ordered by how often for all and there exists alternate.
- 用法: 他先说再接
- 易混: 不管实数上的 epsilon-delta, 也不管港大学生这种日常句子
- 事实状态: 分类对象可直接说; 把极限或港大例句放进某一层, 禁止说

### epsilon-delta
- 中文: 极限的误差与门槛定义
- 读音: EP-sih-lon DEL-tuh
- EN gloss: The limit definition: for every error tolerance epsilon, some closeness threshold delta works for every nearby input.
- 用法: 主动说
- 易混: 有三层量词, 但量的是实数, 不是算术层级的第三层
- 事实状态: 三层实数量词可说; 说成 $\Pi^0_3$, 禁止

### unit distance conjecture
- 中文: 单位距离猜想
- 读音: YOO-nit DIS-tuns kun-JEK-cher
- EN gloss: The old guess that n points in the plane determine only slightly more than n pairs at one fixed distance.
- 用法: 主动说
- 易混: 公开日期是 2026-05-20, 不是六月; 不是平面距离问题全部结束
- 事实状态: 可直接说 May 20; June 禁止

### Exponential Time Hypothesis
- 中文: 指数时间假设
- 读音: E-T-H
- EN gloss: The guess that a standard family of logic puzzles needs time growing exponentially with the number of variables.
- 用法: 他先说再接
- 易混: 即使它失败, 也不等于 P vs NP 已解决, 更不是三根支柱一起倒下
- 事实状态: 必须加限定; 仍在审查

### attention / matrix multiplication
- 中文: 注意力机制 / 矩阵乘法
- 读音: uh-TEN-shun / MAY-triks
- EN gloss: Steps inside a language model that mix numbers. They belong to how the model runs, not to a published proof.
- 用法: 不要说成证明; 他先说再接
- 事实状态: 作为运算可说; 说成证明, 禁止

### baffle / colloquially / arbitrary
- 中文: 让人一下子卡住 / 用日常口语说 / 看上去像随便选的
- 读音: BAF-ul / kuh-LOH-kwee-uh-lee / AR-bi-trair-ee
- EN gloss: Words for a first impression before the structure is visible. They mark an outsider's glance, not a defect in the theorem.
- 用法: 主动说, 只形容第一眼
- 易混: 不要说成数学家也认为公式不美或不成立
- 事实状态: 可直接说

### Euclid / Euler / Kleene / Ramanujan / Archimedes / Zu Chongzhi
- 中文: 欧几里得 / 欧拉 (OY-ler) / 克林 (KLAY-nee) / 拉马努金 / 阿基米德 / 祖冲之
- EN gloss: Names from the talk. Euclid: no finite list of primes is complete. Euler: primes tied to an infinite product. Kleene: hierarchy over counting numbers. Ramanujan: fast series for pi. Archimedes: surviving 96-gon proof. Zu: sharp recorded bounds, lost method.
- 用法: 主动说 (Kleene 他先说再接亦可)
- 易混: Euler 不要读 YOU-ler; 不要把 Euler 说成创立解析数论; 不要把 Zu 与 Archimedes 说成同一份写法
- 事实状态: 见事实底稿

### conjecture
- 中文: 猜想
- 读音: kun-JEK-cher
- EN gloss: A precise mathematical guess that is not yet a theorem. It may later be proved, disproved, or left open.
- 用法: 主动说
- 易混: ETH 名字里的 hypothesis 在这里也是猜想
- 事实状态: 可直接说

### algebraic (number theory)
- 中文: 代数数论
- 读音: al-juh-BRAY-ik
- EN gloss: In this talk, the study of complicated number systems, used in the unit-distance construction.
- 用法: 他先说再接, 只说到 "复杂的数系"
- 易混: 不是中学代数
- 事实状态: 可直接说到这一句; 不要编具体数域

### analytic number theory
- 中文: 解析数论
- 读音: an-uh-LIT-ik
- EN gloss: The study of whole numbers using infinite sums and other tools from analysis. An early link is not the same as founding it.
- 用法: 他先说再接
- 易混: 不要说由欧拉一则证明创立
- 事实状态: 学科名称可说; 创立者必须加限定

### Gowers / Bloom / Alon / Litt
- 中文: 高尔斯 / 布卢姆 / 阿隆 / 利特
- EN gloss: Mathematicians in the unit-distance companion note. Gowers: milestone in AI mathematics. Bloom: original proof completely valid, humans still improved it. Alon: elegant and clever method. Litt: quite clever and natural.
- 用法: 他先说再接; 评语不要张冠李戴
- 事实状态: 可直接说对上的那一句

### Liu Hui
- 中文: 刘徽
- 读音: lyoh HWAY
- EN gloss: The earlier Chinese mathematician whose surviving method estimates a circle from a polygon drawn inside it.
- 用法: 他先说再接, 只在被追问祖冲之的方法时说
- 易混: 不是阿基米德那种内外一对, 也不是祖冲之丢失的原文
- 事实状态: 可直接说有内接传世方法; 不要把边数说死

### Dirichlet / Riemann / zeta function
- 中文: 狄利克雷 / 黎曼 / zeta 函数
- 读音: dih-RIH-klay / REE-mahn / ZAY-tuh
- EN gloss: Historians often date analytic number theory as a discipline to Dirichlet 1837; Riemann 1859 put zeta into the complex plane; Euler is a precursor.
- 用法: 他先说再接; 用来限定 "Euler founded ANT"
- 易混: 不要说 begins with Euler 1737 无 hedge
- 事实状态: 必须加限定

### special value / class invariant / singular modulus / CM
- 中文: 特殊值 / 类不变量 / 奇异模 / 复乘
- EN gloss: Classroom-safe: the 1103 series ties to CM invariants at $N=58$. 9801 is the transparent piece; 1103 sits deeper. Do not derive.
- 用法: 主动最多说到 special values / CM / $N=58$; singular modulus 他先说再接
- 易混: 不要说 roots; 不要混装 Heegner / class number 1 / $d=-163$ / "$u_{29}$ is a singular modulus"
- 事实状态: 必须加限定

### Chudnovsky
- 中文: 丘德诺夫斯基级数
- 读音: chud-NOV-skee
- EN gloss: A later Ramanujan-type series for pi, associated with discriminant $-163$, used in serious digit computations.
- 用法: 他先说再接
- 易混: 同族但不是 1914 十七条之一; 不要和 $N=58$ 的 1103 级数说成同一条
- 事实状态: 可直接说 later same family, $d=-163$

### economy of means
- 中文: 手段上的节省
- 读音: ih-KON-uh-mee uv meenz
- EN gloss: Hardy's preference for proofs that reach the goal with few, clean ingredients rather than heavy machinery.
- 用法: 他先说再接
- 易混: 短不等于深; 不是已证明的深度度量
- 事实状态: 可直接说为口味 / 标准

### enlightenment (Rota)
- 中文: 看懂结构后的启发 / 领悟
- 读音: en-LITE-n-ment
- EN gloss: In our talk, seeing why a result matters and how the pieces connect, as opposed to liking a short write-up at first glance.
- 用法: 主动说时马上对比 first glance / presentation
- 易混: 不是说每个初学者都该觉得幻灯片好看
- 事实状态: 可直接说为课堂用法; 不要假装引用了 Rota 的页码除非你核过


### P versus NP / Lean / formal verification
- 中文: P 对 NP / Lean / 形式核验
- EN gloss: ETH failing would not settle P vs NP. Lean checks a formal write-up against stated rules; that is not automatic public certification of the informal textbook claim.
- 用法: 他先说再接
- 易混: Lean 通过 ≠ ETH 结案; ≠ understanding
- 事实状态: 必须加限定

### cognitive compression
- 中文: 认知压缩 (课堂用语)
- EN gloss: Packing awkward nesting into a shorter label so a class can share, teach, and check an idea. Cultural claim, not a neuroscience theorem.
- 用法: 主动说时标明文化 / 教学主张
- 易混: 不是 Miller 7±2 定理; 不是脑子停在三层
- 事实状态: 必须加限定

### CLO / Way
- 中文: 课程学习成果 / 数学之 "道"
- EN gloss: CLO 1: appreciate and describe beauty, utility, and the Way. Aimed at a broad class, not a closed mathematicians' circle.
- 用法: 主动说
- 易混: 不要用未核对的 AI 大话撑 CLO
- 事实状态: 可直接说

### contribution / presentation / understanding
- 中文: 贡献 / 呈现 / 理解
- EN gloss: Classroom synthesis for the talk. Rota's safer core: elegant presentation is not the same as beauty or enlightenment. Contribution can begin as machine output; understanding is what a reader can explain and check.
- 用法: 主动说时标明是课堂三分法
- 易混: 不要假页码说成 Rota 原文专名
- 事实状态: 合成可说; 假页码禁止

### brute force
- 中文: 暴力穷举
- EN gloss: Exhaustive search without a structured mathematical idea. Do not paste this label onto the May unit-distance construction.
- 用法: 只在否定时说
- 事实状态: 肯定贴到该 AI 方法上禁止


### class-field theory
- 中文: 类域论
- EN gloss: Advanced arithmetic of number fields behind class invariants. In this room I name it only to refuse unpacking it.
- 用法: 不要说; 他逼推导时说 I cannot unpack class-field theory here
- 事实状态: 拒绝推导时可提名字

### Impagliazzo
- 中文: 因帕利亚佐
- 读音: im-pal-YAH-tso (约)
- EN gloss: Complexity theorist quoted as not 100% certain about the October ETH claims.
- 用法: 他先说再接; ETH 时用
- 事实状态: 可直接说 not 100% certain 这一转述

### Fermat's last theorem / statement complexity / proof complexity
- 中文: 费马大定理 / 陈述复杂度 / 证明复杂度
- EN gloss: A claim can be short to write and still hard to prove. Statement complexity is not proof complexity.
- 用法: 主动说对照时用
- 易混: 短陈述 ≠ 短证明 ≠ 浅
- 事实状态: 可直接说为课堂对照


## 事实底稿

经 [Fact-check script claims](d5022e67-1950-4bb9-b482-601ba5c920e9) 十条证伪后锁定. 口述不得比这里更满.

- **祖冲之 / 阿基米德.** 判定: 脚本 "两人都用内接加外切夹面积" **不成立**. 阿基米德在 *Measurement of a Circle* 用内接与外切正 96 边形夹住圆周, 得 $223/71 < \pi < 22/7$. 祖冲之的上下界 $3.1415926 < \pi < 3.1415927$ 与密率 $355/113$ 记在《隋书》; 《缀术》失传, 常见复原是沿刘徽内接割圆继续算. "穷竭法" 是后世西文名称, 不能用来把两人说成同一套方法. 上台: Archimedes used both polygons; Zu's bounds are recorded, and his method does not survive.
- **拉马努金级数条数.** 判定: "seven" **不成立**. Ramanujan, *Modular Equations and Approximations to $\pi$*, *Quart. J. Math.* 45 (1914), 350–372. 文末是 17 条 $1/\pi$ 级数 (先 3 条, 再 14 条). 上台: seventeen series, and the last one is the famous very rapidly convergent series.
- **9801 / 1103.** 判定: "roots of modular equations" 说太死 (**部分**); 约 8 位/项 ($\approx 7.98$) 与 Chudnovsky 同族 ($d=-163$, 更晚) **可说**. 来自 CM 点上经典椭圆模不变量 ($N=58$); 9801 较透明, 1103 更深. 不要和 Heegner / class number 1 / "$u_{29}$ 是 singular modulus" 混装. 上台: Those integers come from special values of classical elliptic modular invariants at a CM point (the $N=58$ case), not from digit-hunting. 来源: [Check Ramanujan special values](aecf0a56-1cb4-490b-9b48-abc3c5f06c3f).
- **欧几里得.** 判定: "$N$ 是新素数" **不成立**. *Elements* IX.20: $N$ 要么是素数, 要么有列表外的素因子. 反例 $30031=59\times509$.
- **欧拉 / 解析数论史.** 判定: $\sum 1/p$ 发散 **成立**; "begins with Euler 1737" 无 hedge **不成立**. 学科常定在 Dirichlet 1837; Euler 是解析先驱; Riemann 1859 是后来转折. 上台: Often dated as a discipline to Dirichlet 1837; Euler is a major precursor.
- **算术层级.** 判定: Kleene 1943 **部分成立** (与 Mostowski 独立; 当时未必用这个名字). 港大三例 **不是** $\Pi^0_n$. $\varepsilon$-$\delta$ **不是** $\Pi^0_3$ (实数量词).
- **单位距离.** 判定: **2026-05-20** 公布, 否定 $n^{1+o(1)}$ 上界猜想. Bloom: original proof completely valid. Gowers: milestone in AI mathematics. Alon: elegant and clever (方法). Litt: quite clever and natural. 不要说 June, 不要把四句评语并给人.
- **ETH.** 判定: "三大基石倒了 / 已结案" **不成立**. OpenAI 手稿 10-17/25, 公司页 10-26; Anthropic 10-26; 带 Lean 的声称; Impagliazzo: not 100% certain. 十月一批是 math / CS / physics. 细粒度 "three pillars" 常指 SETH / 3SUM / APSP, 不是本场叙事. 不解决 P vs NP.
- **attention.** 判定: "只是矩阵乘法就处理完证明" **不成立**. 生成候选文本 $\neq$ 接受证明. 参数量未核到, 不说 hundreds of billions.
- **工作记忆 / 三层.** 判定: 作弱类比 **可**; 作认知科学定理 **不成立**. Miller 7±2 不是 "三层量词强制优雅" 的证明. 现代 WM 常报约 3–4 chunks. 上台必须加 "classroom analogy".
- **Rota 三分.** 判定: elegance ≠ beauty / enlightenment **可说**; contribution/presentation/understanding 当原文专名 **不成立** (课堂合成). 不要假页码.
- **surrender to AI.** 判定: 无转折则伤 CLO 1. 改成 temptation + 人类核对 / 改写 / 批判. 来源: [Fact-check AI and hierarchy](3b3593fa-a772-4bb1-96d1-f54ec58a17d5).

## 轮次记录

### 第 1 轮 (完成)
- 出题: [Kane Q&A round 1](e4e76054-bfe1-4201-9c18-da04cb673505) → Q1–Q6 + 术语表已写入.
- 证伪: [Fact-check script claims](d5022e67-1950-4bb9-b482-601ba5c920e9).
- 父代理改口: Q1 去掉 "roots / fixed by modular equations as roots", 改成 special values of elliptic modular functions; 补约八位/项; Q6 写明 20 May 2026; 禁句表与事实底稿对齐.
- 第 2 轮并入第 1 轮证伪, 不另开.

### 第 3–4 轮 (完成)
- 出题: [Kane number theory Q&A](929b1a03-5f71-4dc4-a644-6e23661860a7) → Q7–Q12 + 新术语.
- 证伪: [Check Ramanujan special values](aecf0a56-1cb4-490b-9b48-abc3c5f06c3f).
- 父代理改口: Q7–Q8/Q12 统一为 CM / $N=58$; 禁止 Heegner 混装; modular forms 标为后设语言; Q9 明确 Chudnovsky $d=-163$; Q10 定年 Dirichlet 1837.

### 第 5–6 轮 (完成)
- 出题: [Kane CS analysis CLO Q&A](c161eef2-9a72-4db7-bf48-8675565f56ba) → Q13–Q18.
- 证伪: [Fact-check AI and hierarchy](3b3593fa-a772-4bb1-96d1-f54ec58a17d5).
- 父代理改口: Q14 surrender → temptation + 不交出判断 + CLO 1; Q15/Q16 标明 Miller 只是类比; Q17 三分法标课堂合成.

### 第 7–8 轮 (完成)
- 追问链: [Kane follow-up Q chains](dbb0d620-8233-4d07-8bc4-5106255d0660) → F1–F12.
- 口播审计: [Oral length and consistency](85c944ea-e6f9-4c62-9694-66583c9b4e93).
- 父代理改口: Q8 首句改独立判断; Q10/Q13/Q15/Q18 补到 ≥160 词; Q18 避开 brute-force 字面; 术语表补 class-field / Impagliazzo / Fermat / statement·proof complexity.

### 终稿通读
- 必背主答 1–2 分钟口语; 追问 20–40 秒.
- 禁句表 + 事实底稿 + 讲稿高危原句清单对齐.
- `vocabulary.txt` 未改; 术语表在本文件.
