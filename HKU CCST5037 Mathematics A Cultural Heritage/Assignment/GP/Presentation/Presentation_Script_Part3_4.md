# CCST5037 GP Presentation Script: Part 3 & Part 4

## Part 3: Verification and Explanation (Slides 11–18)

### Slides 11

Hello every, I'm Tim. 现在由我为大家举证一些数学上的例子. 

### SLides 12

We first consider a centuried problem: How to approxmate the value of PI, the ratio of the circumference of a circle to its diameter. Which is a very very very important constant in 数学史.

### SLides 13

数千年前, 不同地区的数学家祖冲之和阿基米德都注意到, 随着边数的增加, 多边形的形状越来越逼近圆. 于是他们想到了, 用内外两个多边形来逼近圆的面积, 而圆的面积是pi乘以r的平方是熟知的, 因此可以计算出pi的上下界. 这种割圆法很直观的展示了在无穷意义下, 正多边形和圆的几何关系, 虽然具体的计算过程略微繁琐, 但却很好的展示了数学之美.

### Slides 14
而在近代, 来自印度的数学家拉马努金同时注意到了7个可以以极高的效率收敛到pi的无穷级数, 无穷级数就是对于一个无穷序列的求和. 当然这只是一个玩笑, 这些公式都是拉马努金对解析数论研究的成果, 并非一拍脑门就想出来的. 其中最著名的, 也是让大部分没接触过解析数论的人所困惑和不解的, 就是这个方程. 这个方程上有许多看似没有意义, 奇怪的数字, 9801, 1103. 当然如果我们仔细的研究其背后的数学原理, 这些数字都是某些模方程的根, 或者具有其他的性质. 但是通俗意义上来说, 这个方程可以说是”缺乏美感的“. 但这并不妨碍这个公式背后深刻的数学意义.

Slides15

Let's consider another problem. Is there infinitely many primes? 素数是不能被除了自己外大于一的数整除的数字. 在数学上素数有广泛的用途, 我们不多赘述. 由于其分布不规律, 人们就在考虑素数是否有无穷多个.

16 
欧几里得给出了一个很优雅的反证法构造. 我们假设素数有限, 那么一定存在最大的素数. 那么我们就可以通过所有的素数来构造出一个新的更大的素数. 在我小学学奥数的时候, 几乎在每本和数论相关的教材上都能看到这个证法, 足以说明起优雅与简单.

17
而欧拉则通过欧拉积和调和级数的发散性, 不仅证明了素数有无穷多个, 还给出了素数密度的一个性质, 也即不严谨的说, 素数比平方数更多, 事实上性质比这还要严, 但和我们的主题关系不大了. 也是借由这份证明, 欧拉首次把数论和分析学联系起来, 最终产生了解析数论这一领域. 但是这份证明的推导事实上相当繁琐, 并且需要相当多的数学背景知识, 深刻但缺少数学美感.

18 
联系我们的论点, 如上的两个例子很好的说明了, 优雅而简洁的数学形式能很好的帮助我们理解数学原理, 同时节约了思考. 但是同样的有许多蕴含着深刻数学本质的数学形式, 看起来却没有美感, 也不简洁. 因此, 表达的优雅与内容的深度是两种不同的品质——一个证明可以在其中一方面出色, 而在另一方面受限. 这也引出了我们接下来要探讨的更深层问题: 如果优雅并不是数学深度的可靠指标, 为何人类仍然如此渴望它?

19
这就引出了一个问题, 为什么人们常常crave elegance? 我们将通过Arithmetical Hierarchy的定义和Cognitive Limits 的讨论来说明我们的理解.

20
Arithmetical Hierarchy是Stephen Cole Kleene于1943年提出的, 用来描述一个命题在逻辑上的复杂度的. 不准确的, 简要的说, 算数层级通过命题前的量词的交替出现次数衡量命题的逻辑复杂程度. layer1 (读作Pi-zero-one, 即$\Pi^0_1$)指的是, 带有单一全称量词的命题, 也就是单个for all. 例如, For all student in HKU, they are excellent! 这种命题很轻松的就能理解. layer2 ($\Pi^0_2$)是for all balabalabala, there exist balabala, 例如, For all student in HKU, there exist someone who like play games. Still not hard, right? For layer 3 ($\Pi^0_3$), For all student in HKU, there exist someone who like play games, all of them use HK servers. A little complex. 

21
Here is another example of Arithmetical hierarchy. Here is part of a slide from MATH2241 Introduction to math analysis, I'm learning this semester. The sigma-delta definition is layer 3 whill it's 量词交替出现.

必须要说明的是, 算数层级的完整定义远远比这复杂, 我们仅粗略的介绍一小部分定义, 用于接下来的论述.

22
Since 我们用算数层级描述命题的复杂度, 通常来说, 对于超过3层的逻辑潜逃, 比如sigma-delta definition, 人们就会比较难处理. 我们之前举的hku gamer的例子好理解是因为用了太多的简略词, 不精确的说, 这也是各种数学语言定义的本质. 这就是为什么人类pursue brevity and elegance, 毕竟过于复杂的命题对于大部分人来说难于思考, 甚至难于理解. 

但是, it’s not a problem for AI.说真的, 我现在真的想向ai投降了haha.

23
对于ai来说, 在处理数学问题上, 有两个engine: Engine A是AI具有广泛的跨领域知识背景. 现代LLM的训练集是一个人几万年都不能看完的数量级, AI天生就能记住并运用多个领域的知识. Engine B是AI能处理更更复杂的逻辑, 一长串量词的命题对人类来说难以看懂, 但是对于几百B参数的LLM来说却并不困难, 计算一下注意力的事.

而今年, 有关ai的数学成果井喷式出现. 以今年6月openai证伪了Unit-Distance问题为例. 在知识背景上, ai Imported algebraic number theory into a planar geometry problem 被数学家Alon & Litt 认为是 "clever"的. 而在复杂逻辑推理上, ai维持了深度的推理链条, 构建出一个被Bloom确认为"valid"、被Gowers称为"milestone"的证明. 而在上个月, openai一举放出了722篇数学论文, 宣称解决了三百多个数学问题. 接着10.26 openai宣布证伪ETH(Exponential Time Hypothesis, 指数时间假设), 至此我比较喜欢的TCS(Theoretical Computer Science, 理论计算机科学)的复杂度分析领域的三大基石基本都被openai和A社(Anthropic)攻克了.

24
回到我们的论点, 人们追求优雅, 简洁的表示, 是因为人们更倾向于处理不复杂的逻辑了, 但是复杂的逻辑, 命题同样有深刻的数学意义. ai的数学成果说明了复杂的意义.

接下来有Ryan为我们的研究做一个总结.