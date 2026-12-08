# Lec04 New Math — 新的数学面貌

- **来源**: `Lec/Lec04 New Math/` (`slides-new-math-part1` … `part4`, `Lec01 slides funny.pdf`)
- **对应 notes**: `notes/Lec/Lec04 New Math 讲义.md`
- **序号说明**: 材料无 Lec03; 学习顺序为 Lec01 → 02 → **04**, 故 notes 序号为 `03-`.

> 本讲以概念叙述为主; 出现的数学命题处已附证明/思路.

---

## 本节在课程中的位置

在数 (Numbers) 之后扩展「数学世界」: 无穷, 数论, 空间几何/拓扑, 博弈论; 并穿插「数学有趣面」. 继续强调 **把问题搬到另一数学框架** 的文化策略.

---

## 核心论点 / 主题

### Part 1: 无穷 (Infinity)

- 无穷 **不是普通的数**. (概念陈述; 若把 $\infty$ 当实数则四则运算无良定义, 故不作实数运算.)
- 古希腊: 接受 **潜无穷** (potential infinity, 任意大的有限 $N$), 对 **实无穷** (actual infinity, 「全体自然数」) 更谨慎. (历史/哲学立场, 非定理.)
- 芝诺 (Zeno) 悖论: 阿喀琉斯 (Achilles) 与龟; 二分法 (运动须先到中点…).
  - **证明思路** (现代消解, 文化课层面): 二分法把路程写成级数 $\sum_{n=1}^\infty 1/2^n=1$; 无穷多项「步骤」之和可以是有限时间/距离. 关键是: 「可数无穷步」≠「无法完成」若每步耗时减半.
- 中国: 惠施「一尺之棰, 日取其半, 万世不竭」(*庄子·天下*). 与上同型: 剩余长度 $1/2^n\to 0$ 但永不取尽全部 (潜无穷表述).
- 伽利略 (Galileo): 完全平方数与自然数可一一对应, 却又「似乎更少」.

**命题** (伽利略悖论的集合论表述): 映射 $n\mapsto n^2$ 是 $\mathbb{N}\to\{1,4,9,\ldots\}$ 的双射, 故两集合等势 (cardinality 相同), 尽管平方数是自然数的真子集.

**证明思路**: 单射显然 ($n\neq m\Rightarrow n^2\neq m^2$). 满射: 每个完全平方恰有一个非负整数根. 故存在双射 $\Leftrightarrow$ 等势. 「真子集却等势」正是无穷集的特征之一 (Dedekind 意义下的无穷).

- 康托尔 (Cantor): 集合论, 基数 (cardinality) (等势); 希尔伯特旅馆 (Hilbert hotel) 视频; 当时教会与学界抗拒, 希尔伯特 (Hilbert) 称「康托尔创造的乐园无人能驱我们出去」.

**证明思路** (希尔伯特旅馆, 客满仍可再住一人): 房间已由客人占满, 编号 $1,2,3,\ldots$. 令原住 $n$ 号者移至 $n+1$ 号; 则 $1$ 号空出. 映射 $n\mapsto n+1$ 是 $\mathbb{N}\to\{2,3,\ldots\}$ 的双射, 故「客满的可数无穷旅馆」仍可再接待一位客人. (可数无穷的基数 $\aleph_0$ 满足 $\aleph_0+1=\aleph_0$.)

### Part 2: 数论 (Number Theory)

- 埃拉托色尼 (Eratosthenes) 筛法; 素数无穷; 素数定理 $\#\{p\le N\}/N \approx 1/\ln N$ (课件提及逼近质量与百万美元问题线索).

**定理** (欧几里得): 素数有无穷多个.

**证明**: 设素数仅有限个 $p_1,\ldots,p_k$. 令 $N=p_1\cdots p_k+1$. 则 $N>1$, 故有素因子 $q$. 但 $q$ 不能等于任一 $p_i$ (否则 $p_i\mid N$ 且 $p_i\mid p_1\cdots p_k$, 从而 $p_i\mid 1$). 矛盾. 故素数无穷.

**素数定理** (陈述): $\pi(N)/N\sim 1/\ln N$, 其中 $\pi(N)=\#\{p\le N: p\text{ 素数}\}$.

**证明思路**: 完整证明属解析数论 (Hadamard / de la Vallée Poussin, 经素数定理等价于 Riemann zeta 在 $\mathrm{Re}\,s=1$ 无零点). 文化课只需: 素数「密度」渐近为 $1/\ln N$, 比「素数无穷」更精细; 与「百万美元问题」线索相关的是 Riemann 假设 (更强零点分布), 非本课证明范围.

- 拉马努金 (Ramanujan) / 哈代 (Hardy): 分割数 $p(n)$; $p(5)=7$, $p(200)$ 极大; 渐近公式.

**定义**: $p(n)=$ 将 $n$ 写成正整数无序和的方式数. (定义, 无需证明.) 例: $5=5=4+1=3+2=3+1+1=2+2+1=2+1+1+1=1+1+1+1+1$, 共 $7$ 种, 故 $p(5)=7$.

**证明思路** (Hardy–Ramanujan 渐近, 仅思路): $p(n)\sim\dfrac{1}{4n\sqrt{3}}\exp\bigl(\pi\sqrt{2n/3}\bigr)$. 来自圆法 / 模形式生成函数的奇点分析; 文化点是「分割数增长极快」, 不要求推导指数常数.

- 1729 = 哈代–拉马努金数 (Hardy–Ramanujan number) (两种立方和).

**核对**: $1729=1^3+12^3=9^3+10^3$. (直接计算验证, 无需另证.)

- **费马大定理** (Fermat's Last Theorem): $n>2$ 时 $x^n+y^n=z^n$ 无正整数解; 怀尔斯 (Wiles) (1995); 证明策略线索: 椭圆曲线 / 模形式 (modular forms) — 「搬家」再解.

**证明思路** (文化课层面): 假设存在非平凡解 $\Rightarrow$ 可构造非模的半稳定椭圆曲线 (Frey 曲线) $\Rightarrow$ 与「半稳定椭圆曲线皆模」的猜想 (后由 Wiles 等证明 Taniyama–Shimura 的相关情形) 矛盾. 完整证明远超本课; 记住「把丢番图问题搬到椭圆曲线/模形式再解」即可.

### Part 3: 几何 / 拓扑 (Geometry / Topology)

- 埃及测地, 莫斯科纸草书 (Moscow Papyrus) (截棱锥体积等).
- 欧几里得 (Euclid) 《原本》 (*Elements*) 长期作为西方几何教科书; 柏拉图立体 (Platonic solids).
- 伽利略: 自然之书以几何语言写成.

#### Moscow Papyrus Problem 14 (`Lec04 slides new math part3 geometry topology.pdf` p.4)

- **题**: 求 **截头正四棱锥 (truncated square pyramid)** 体积 (图见 PDF).
- **思路**: 设下底边长 $a$, 上底边长 $b$, 高 $h$. 标准公式
  $$V = \frac{h}{3}(a^2 + ab + b^2).$$
  纸草书用「上下方相乘, 各自乘, 并之, 以高乘之, 三而一」即此 (与《九章》方亭术同型).
- **文化点**: 埃及/中国 **算法—例题** 传统, 非从公理演绎.

- **拓扑** (Topology): 允许连续形变, 不撕不粘; 咖啡杯与甜甜圈「同类」; 柯尼斯堡七桥 (Königsberg) — 欧拉 (Euler) (1735) 判不可能.

**定义** (同胚直觉): 若两空间可通过连续变形互相变换且不撕不粘, 则拓扑等价; 洞的个数 (亏格) 是不变量. (定义/直觉, 严格同胚定义属点集拓扑.)

**命题** (柯尼斯堡七桥): 一次走遍七桥且每桥恰一次不可能.

**证明思路** (欧拉图论): 把陆地当顶点, 桥当边. 一笔画 (Euler 路径) 存在 $\Leftrightarrow$ 奇度顶点个数为 $0$ 或 $2$. 柯尼斯堡图有 **四个** 奇度顶点 $\Rightarrow$ 无 Euler 路径. (充分必要性: 走边时除起终点外每到一顶点必离去, 故中间顶点度数须为偶.)

### Part 4: 博弈论 (Game Theory)

- 田忌赛马 (孙膑策略): 决策而非蛮力. (历史策略叙事; 可视为排列对局中选优势配对, 非形式定理.)
- 冯·诺依曼 (von Neumann): 二人零和完全信息 → 极小极大 (minimax).

**证明思路** (极小极大直觉): 在有限二人零和博弈中, $\max_i\min_j A_{ij}=\min_j\max_i A_{ij}$ (可混策略). 一方最大化最坏收益, 另一方最小化对方最好收益; 鞍点存在时双方最优值相等. (von Neumann 极小极大定理; 完整证明用凸集分离/线性规划对偶.)

#### The Flying Bee Problem (`Lec04 slides new math part4 game theory.pdf` p.7)

- **设定**: 两火车相距 200 km, 各 50 km/h 对开; 蜜蜂 75 km/h 在车头间往返直至相撞.
- **问**: 蜜蜂共飞多远?
- **答**: 相撞时间 $t = 200/(50+50)=2$ h → 距离 $75 \times 2 = \mathbf{150\ km}$. **勿** 对无穷次折返求和 ( von Neumann 式 trick: 只算总时间 × 蜂速).
- **延伸**: 课件接 von Neumann / Nash equilibrium — 与 **博弈论** 主题衔接.

- 纳什均衡 (Nash equilibrium) (1950; 诺贝尔经济学奖 1994).

**定义**: 策略组 $(s_1^\star,\ldots,s_n^\star)$ 为纳什均衡, 若对每个局中人 $i$, 在他人策略固定时 $s_i^\star$ 最大化 $i$ 的收益. (定义, 无需证明.)

- **囚徒困境** (prisoner's dilemma) 收益矩阵 (payoff): 理性个体 vs 集体更优结果.

#### The Prisoner's Dilemma (同 PDF p.9)

- **题**: 两囚徒理性自利, 沉默/背叛 payoff 如 slide — 各应如何选择?
- **讲解**: 无论对方如何, **背叛** 都是 **严格占优** (1 年 vs 3 年; 0 vs 2). 故理性均衡为 (背叛, 背叛) → 2 年, 劣于 (沉默, 沉默) → 1 年. 说明 **个体理性 ≠ 集体最优**, 为 Lec11 社会应用埋伏笔.

典型收益 (越大越好; 数字仅示意, 课件矩阵同构即可):

|  | 对方合作 C | 对方背叛 D |
|---|---|---|
| 己方 C | $(3,3)$ | $(0,5)$ |
| 己方 D | $(5,0)$ | $(1,1)$ |

**命题**: $(D,D)$ 是 (唯一的纯策略) 纳什均衡; 但 $(C,C)$ 对双方都更好 (帕累托更优).

**证明**: 若对方选 C, 己方选 D 得 $5>3$; 若对方选 D, 己方选 D 得 $1>0$. 故 D 是严格占优策略, $(D,D)$ 为唯一纯 NE. 但 $(C,C)$ 双方各得 $3>1$, 故个体理性 $\neq$ 集体最优.

### 有趣一面 (Funny side)

- 「数学很严肃」的刻板印象 vs 笑话/漫画; 苏格兰黑羊笑话: 数学家只敢说「至少有一只羊至少有一侧是黑的」— 精确性的文化形象. (叙事, 无需证明.)

---

## 与课程学习成果 (Course Learning Outcomes, CLO) 的联系

| CLO | 联系 |
|---|---|
| 1 | 无穷之美, 拓扑本质, 笑话中的精确「美」 |
| 2 | 康托尔被拒又被接受; 费马边注神话到怀尔斯 |
| 3 | 博弈论↔经济/军事; 拓扑↔城市桥梁谜题 |
| 4 | 测地/工程几何; 数论日后进入密码学 (Lec11 呼应) |

---

## 关键例子 / 阅读线索

- 希尔伯特无限旅馆 (Hilbert's Infinite Hotel) 视频
- 《一的故事》 (*The Story of 1*) 中埃及测地片段
- 巴里·马祖尔 (Barry Mazur) 论模形式的引文 (课件)
- 田忌赛马 / 囚徒困境课堂讨论

`Lec01 slides funny.pdf` 后半多为图像笑话, **课件提取有限, 详见原 PDF**.

---

## 易错点 / 讨论提示

- 把 $\infty$ 当普通实数做四则运算.
- 混淆潜无穷与实无穷.
- 以为拓扑「杯子=甜甜圈」是玩笑而无数学内容 — 关键是不变量 (洞的个数等).
- 囚徒困境: 「合作更优」并不自动推出理性个体会合作.
- 费马: 文化课重点是「猜想—边注—数百年—搬家证明」, 不必复述完整证明.

---

## Live Discussion

> **来源**: `Lec/Lec04 New Math/Lec04 slides new math live discussion.pdf` (9 页). 本节按 slides 顺序整理**讨论题 + 要点**; 正文 (无穷 / 数论 / 几何拓扑 / 博弈论) 的推导不重复. 末尾 p9 的两道 classwork 给出**可直接交的答案** (题意 + 依据 + 出处页码).

### p1 封面

p1 为标题页: "A Cultural Heritage / Lecture 4 / New Kinds of Math and The Funny Side of Math: Live Discussion" — 本场把「新数学」与「数学的搞笑面」并置, 后者对应 `Lec01 slides funny.pdf` 的笑话段.

### p2 上次课复习

slides 只列三条: ① 玛雅记数系统; ② 「玛雅式」算术; ③ 玛雅历法与「世界末日」. 对应 `Lec03 Mayan Mathematics 讲义`. 复习时抓三个数: $537=1.6.17$, $13\times20+5=365$, $13.0.0.0.0=1\,872\,000$ 天.

### p3 本讲主题: 新的数学

Course Topics — **New Kinds of Math**. 即「数学在 19–20 世纪长出了哪些新分支」: 无穷 (集合论), 数论, 几何与拓扑, 博弈论. 与 Lec01 的「数学是什么」形成对照: 定义随新分支而变.

### p4–p5 「数学是什么?」

**p4 (读物的两个经典定义)**:

- **量的科学** (science of quantity) — 算术 / 代数一侧;
- **空间的科学** (science of space) — 几何一侧.

这正是 Davis–Hersh《数学经验》开篇的「朴素定义」(naive definition): *mathematics is the science of quantity and space*; 书中随即指出这个定义**有历史依据但不够**, 因为现代数学的对象既不是量也不是空间 (如群, 拓扑空间, 算法).

**p5 讨论题**: What do you think? How does it affect your life (or those around you)?

**要点 (答题结构)**:

1. **先承认定义的历史性**: 「量 + 空间」抓住了埃及 / 巴比伦 / 希腊数学的主干 (测量, 天文, 几何).
2. **再举反例**: 群论 (对称性), 概率 (不确定性), 算法 (计算过程), 博弈论 (策略) — 这些既非量也非空间, 却都是数学.
3. **落到「影响生活」**: 手机通信 (编码 / 纠错), 导航 (图论最短路), 推荐系统 (线性代数 + 统计), 疫苗分配 (优化). 关键句: 数学的影响多半**不可见**, 因为它藏在协议与算法里, 而不是以公式的形式出现.
4. **收束**: 定义不是「发现数学的本质」, 而是「为当下的实践划范围」— 这也是本课「数学是文化作品」的一层意思.

### p6 数的家族 (families of numbers)

slides 用「实数系」包含图 (与 Lec02 p9 同一张) 强调 **复数 (complex numbers)** 的位置: 实数只是复平面的一条轴.

**要点**: 从 $\mathbb{R}$ 到 $\mathbb{C}$ 的扩张不是「被迫补一个符号」, 而是**代数闭包**: 在 $\mathbb{C}$ 上, 每个非常数多项式都有根 (代数基本定理), 所以「再开方也不会跑出去」. 这与 Lec02 的「概括 = 放弃性质换封闭性」是同一句话.

### p7 「无穷是什么?」

**讨论题**:

1. Does it exist, or is it something we're always reaching for? (它存在, 还是我们永远在趋近的东西?)
2. Do we have any examples of infinity?

**要点**:

- **潜无穷 (potential infinity)**: 一个**过程**可以无限继续 — 自然数「还可以再加一」; 极限「可以任意接近」. 古希腊更接受这一读法 (亚里士多德).
- **实无穷 (actual infinity)**: 把无穷集合当作**已完成的对象** — 「全体自然数」是一个集合, 有基数 $\aleph_0$. Cantor 把它数学化.
- **例子**: 自然数集; 线段上的点 (不可数); 希尔伯特旅馆 (满房仍能接待新客); $0.999\dots=1$ 的极限过程; 分形 (自相似, 无限细节).
- **为什么难**: 实无穷会破坏熟悉的运算 — $\infty-\infty$, $\infty/\infty$ 都无定义; 所以不能把 $\infty$ 当普通实数. 这正是本讲正文强调的**易错点**.

**可背的一句**: 无穷不是「一个很大的数」, 而是**集合的属性** (基数 / 势) 或**过程的极限**; 两种读法对应两套数学.

### p8 数学笑话好不好笑?

**讨论题**: ① 视频里你最喜欢哪个笑话? ② 好笑吗? 都看懂了吗?

**要点 (为什么「看懂」比「好笑」重要)**: 数学笑话的包袱几乎总是**定义的反常使用**或**术语的双关** — 例如「$\varepsilon<0$」「病态函数」「证明存在但构造不出」. 听不懂往往不是语言问题, 而是**没抓住被违反的那条默认约定**. 把每个笑话的「默认约定是什么」写出来, 就是一次概念复习.

### p9 今日课堂作业 (两道, 附答案)

#### Q1. 福尔摩斯的断言, 与费马当律师

**题 (slides 原文)**: In the reading "What is Mathematics," what assertion does Sherlock Holmes make about himself and his profession? Paralleling this, how might Fermat's interest in mathematics benefitted him as a lawyer?

**出处**: 阅读为 Davis–Hersh–Marchisotto, *The Mathematical Experience* (Study Edition, Birkhäuser, 1995), 第 1 章 "What is Mathematics?", p.6–12 (`Lec01 reading mathematical experience p6 12.pdf`, 扫描件, 需读图).

**答 (第一问)**: 在该章论证「数学是**作出必然结论的科学**」(Peirce: *the science of making necessary conclusions*) 时, 作者引福尔摩斯对华生说的话 (柯南·道尔《四签名》*The Sign of Four*):

> "Detection is, or ought to be, an exact science and should be treated in the same cold and unemotional manner."

即福尔摩斯断言: **侦探术是 (或应当是) 一门精确科学**, 应以冷静、不带情感的方式对待; 换句话说, 他的职业属于「假设 — 演绎 — 结论」的格局, 因而**可以被看作数学的一个分支** (作者随即点明这是柯南·道尔「tongue in cheek」的半开玩笑).

**答 (第二问, 类比)**: 由此可给出三层平行:

1. **方法上**: 律师办案与侦探破案同构 — 从证据 (假设) 出发, 按规则推出结论; 数学训练提供的正是这种**精确演绎**的习惯. 费马 (Pierre de Fermat) 的本职是图卢兹议会的法官 / 法律官员, 其法律论证需要的「定义 — 推理 — 结论」与数学习题同型, 所以数学对他的法律工作是一种**思维训练**.
2. **身份上**: 福尔摩斯自称「consulting detective」(顾问侦探) — 一个**非官方**的专家; 费马也是**业余**数学家 (法律为业, 数学为癖), 二者都是「以专业为生, 以另一门精确学问成名」.
3. **声誉上**: 精确性带来的**权威**可以跨领域迁移 — 福尔摩斯的推理让警方来求教; 费马在数学上的名声也让他在同侪中获得智识威望.

**可交的一句**: Holmes treats detection as an exact science of assumption-and-deduction; likewise Fermat's legal practice was an exercise in exact reasoning, and mathematics was his unofficial second profession — the same "consulting" relation that Holmes has to the police.

#### Q2. 「木匠的线」与「迷宫」: 抽象在做什么?

**题 (slides 原文)**: In the reading "Abstraction," how is the line drawn by a carpenter similar to the maze which the author describes how to solve? What plays the role of the graph in the carpenter's example?

**出处**: 同书第 "Abstraction" 章, p.142–149 (`Lec01 reading abstraction mathematical experience.pdf`, 扫描件).

**答 (第一问: 两者的相似之处 = 都是「理想化」)**:

- 木匠用金属尺在木板上画一条铅笔线: 这条线是**物理对象** — 石墨的沉积, 有宽度与厚度, 会随木板表面的凹凸而起伏、起皱.
- 与它并存的, 是**理想直线**这一心智对象: 一切偶然与缺陷被「奇迹般地」消除; 欧几里得《原本》定义 4 说它「与其上各点平齐」(that which lies evenly with the points on itself), 或说「每一点处都是两点间最短距离」的曲线, 并可向两端无限延长.
- 迷宫也一样: 图 1 是**精确的平面图** (墙的厚度、走廊的长度、拐角都在); 图 2 (「珍珠项链」) 只保留**房间与门的关系**. 作者的论证是: 若只关心**穿越** (traversal), 图 2 就**足够**, 因为它与图 1 共享同一段「从 O 到 A, A 通 B 与 C, …」的**语言描述**.

**所以相似点是**: 二者都是「**为某个目的删去无关细节**」— 木匠要沿直线切, 故只保留「直」; 迷宫要走到中心, 故只保留「连通与相邻」.

**答 (第二问: 什么扮演了「图」的角色)**:

**理想直线** (the ideal straight line) 扮演了图 (graph) 的角色. 具体地说:

- 在迷宫例里, **图 2 = 图 1 的抽象**, 它把「墙 / 距离 / 形状」换成「顶点 + 边」, 保留的只是**关系结构**;
- 在木匠例里, **理想直线 = 铅笔线的抽象**, 它把「宽度 / 起伏 / 材料」换成「满足欧氏定义 4 的点集」, 保留的只是**与切割任务相关的那条性质 (直)**.
- 更准确地说, **尺 (或拉紧的绳) 是物理层面的「保证」**, 而**理想直线是数学层面的「模型」**; 图 2 之于迷宫, 正如理想直线之于铅笔痕: 一个是关系的模型, 一个是形状的模型. 作者随后用「拉伸的弦」(The Stretched String) 一节把这条思路推到极限: 连「弦」也被换成一条满足波动方程的曲线.

**可交的一句**: The carpenter's pencil mark and the maze's floor plan are both concrete instances; the ideal straight line and the graph (the "pearl necklace") are their abstractions. What plays the role of the graph is the ideal straight line: it keeps only the property the task needs (straightness) and discards width, warp and material, just as the graph keeps only adjacency and discards walls and distances.
