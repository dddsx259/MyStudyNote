# 数学之美与直觉的边界 — GP 详细规划 (provisional)

> 日期: 2026-10-27
> 状态: **换题邮件已发, 尚待 Kane 批准**. 本文供组内现在开始制作 slides / 修订 Essay Plan; Kane 回信后只做定向微调, 不推倒重来.
> 对准: CLO 1 (beauty, utility, and the "Way")
> 组员: Dai Yuxuan, Tim (3036292116); Ryan Zhao (3036297398)
> Tutorial: Toby Lai, Group 01, Wednesday 10:00–10:50 a.m.
> 相关底稿: `GP/essay-plan/第二版/数学之美与直觉的边界.md`, `给Kane换题信-修改意见.md`, `与教授写信对话.txt`

---

## 0. 使用说明

| 用途 | 怎么用本文 |
|---|---|
| 修订 Essay Plan (DDL 2026-10-29 16:55) | 直接改写 §5 英文稿; Kane 回信后按 §9 微调 |
| 制作 slides (DDL 2026-11-01 16:55) | 按 §6 逐页做; 口述稿按每页「核心句」展开 |
| 现场 presentation (12 + 3 min) | 按 §6 时间表 + §8 Q&A |
| Kane 回信后 | 只改 §9 清单里的条目, 不动主线假设 |

硬约束回顾:

- Essay Plan: 200–400 words; 标题 + 姓名 UID tutorial + 资源 + theme↔CLO
- Presentation: 12 min + 3 min Q&A; 非数学听众; 视频合计 ≤1 min; 每人须开口
- Essay (以后): 2000–3000 words; 同一 hypothesis

---

## 1. 中心假设 (只留一句)

邮件里两个问句 (直觉一定对吗? 数学一定美吗?) 必须收成**一句**:

**中文工作假设**

> 几何直觉与数学审美 (对称, 优美化简, 短证明) 是有价值的人类启发式, 也常是文化偏好; 它们不是数学正确性, 功用或成功的必要条件. 违背熟悉直觉或审美理想的构造与方法, 仍可自洽, 有用, 并在数学上成功.

**英文 (Essay Plan / slides 用)**

> What often counts as good mathematical taste or as reliable intuition — geometric intuition, symmetry, elegant simplification — often marks a human and cultural preference, not a necessary feature of mathematical success.

标题暂定:

- EN: *Where Mathematical Beauty and Intuition Stop Being Reliable Guides*
- ZH: 数学之美与直觉的边界

「边界」= 这两条签发「这才像好数学」的信号开始失效之处.

---

## 2. 论证链: 五个案例如何各打一小步

统一逻辑: **标准在放宽**, 不是三则/五则科普并列.

| 顺序 | 案例 | 打的是哪一句 | 分量 | 对 hypothesis 的精确贡献 |
|---|---|---|---|---|
| 1 | 非欧几何 | 日常几何直觉 | **主干** | 偏离熟悉直觉 ≠ 错; 欧氏未推翻 |
| 2 | 空间填充曲线 | 曲线「该长什么样」的直觉 | **短旁证** | 构造成立且反直觉; 不谈「consistent」, 不谈「不美」 |
| 3 | Hardy 美的标准 | (树立被挑战的标准) | **对照轴** | 给出共同体常夸的 beauty 判据, 供后文检验 |
| 4 | Ramanujan $1/\pi$ | 「常数必须一眼自然」 | **限定短例** | 只说结构被看出前可显得突兀; **不**说公式不美或不短 |
| 5a | 四色定理 (1976) | 「证明须被人逐步品味」 | **前史桥** | 机器分情形仍可成为数学; 托住当代 AI |
| 5b | 2026 AI 数学 (e.g. OpenAI) | 「优美推导是唯一路径」 | **当代对照** | 可核验结果 vs 对人是否好看; 不作「已成立 advances」全称 |
| 6 | Transformer | 设计品味的同类转移 | **一句类比** | 可扩展训练可压过「优美先验」; 可删 |

收束句 (每段结尾都回到这里):

> 直觉与美是强有力的人类导航, 不是数学成功的定义.

### 2.1 各例「只证明这一小步」

**非欧**

- 过直线外一点: 欧氏恰好 1 条平行; 双曲可有不止 1 条.
- 结论: *seem false in ordinary experience* 仍可成自洽几何, 且有用 (导航; 弯曲空间模型).
- 不证明: 「数学可以完全不要美」.

**空间填充曲线 (Peano 1890, Hilbert 1891)**

- 连续曲线可经过正方形每一点; 当时常被当 monster.
- 结论: 违反「曲线是细的一维痕迹」的直觉, 构造仍严格成立, 现为分析标准内容.
- 不证明: 它们「不美」; 也不说系统 consistent (那是公理系统用语).

**Hardy**

- 用 *A Mathematician's Apology* 中关于美 / 风格 / 经济性的段落, 作**被检验的文化声音**, 不是本文结论.
- 作用: 让听众先听见「美 = 好数学」的传统说法, 再看反例.

**Ramanujan (1914 $1/\pi$ 级数)**

- 公式本身短. 常数如 1103, 26390, 底 396, 以及 9801 等, 在模结构被看出前显得「怪」.
- 结论: 结果不必以「立刻显得自然的常数」示人.
- 不说: 不像短对称论证; 不美仍成功. Kane 专长区附近 — 写错会被抓; 宁可弱写.

**四色 → AI**

- 四色: Appel–Haken 大量分情形交给计算机; 争议是「人读不完每一步还算证明吗」.
- AI: 以 OpenAI 2026-10 公开手稿等为**例子** (extended reasoning / thinking compute; 部分 Lean 形式化; 自称为 raw research data). 问的是: 是否必须来自短而优美的化简才值得核验.
- 不说: 代数暴力搜索; 纯 brute-force; 今年突破都是 OpenAI; 美的本质已被推翻.

**Transformer (briefly)**

- 一条强势路线: 大规模数据训练, 相对「为每个任务手写强先验」.
- 不是没有数学: attention, 缩放, 位置编码, 残差都是设计.
- 若 Kane 嫌偏: 整段降成 AI 页的一句类比, 或删.

---

## 3. CLO 1 三项落地 (不是结尾贴标签)

| CLO 1 项 | 本文怎么落地 | 主要证据 |
|---|---|---|
| **Beauty** | 对称 / 化简 / 短证明是品味标准, 不是正确性条件 | Hardy 对照; 四色 / AI 路径可以不「好看」 |
| **Utility** | 反直觉或不「优美」的仍可有用 / 可核验 | 非欧应用; 机器证明与 AI 可检查产出 |
| **Way** | 抽象方式可变: 换公理; 换寻找证明的程序 | 非欧从「唯一空间」抽出; 搜索从「人一眼看出」抽出 |

不主动扩到 CLO 2/3/4 (康托尔—神学, AI 产业史, 文明角色), 以免冲淡主线.

---

## 4. Provisional 文献框架 (主书已默认选定)

> Kane 回信前按此准备; 若他点名换书, 只换 §4 与 Essay Plan 资源段.

### 4.1 Primary resource (主作品)

**Henri Poincaré, *Science and Hypothesis* (英译 *Science and Hypothesis*)**

- 用途: 几何/约定论相关章节 — 「几何公理是什么」「欧氏是否唯一」的思想读本, 作非欧叙事骨干.
- Plan / slides 只引用可核对的具体章/节 (交稿前打开原书填页码; 勿凭记忆编页).

### 4.2 Aesthetic对照

**G. H. Hardy, *A Mathematician's Apology* (1940)**

- 用途: 美 / 风格 / 纯数学辩护 — 被挑战的「美」声音.
- 课内 Lec11 已出现; 本文**不**把主线改成「纯数学是否有用」.

### 4.3 其他证据 (secondary / works)

| 用途 | 候选 (交稿前核版本与页码) |
|---|---|
| 非欧史旁证 | 课堂 Lec07; 可选一部非欧简史章节 |
| 空间填充曲线 | Peano 1890 / Hilbert 1891 的标准二次叙述 (教材或分析史短章即可) |
| 四色 | Appel–Haken 相关综述或权威二次文献 (争议焦点: surveyability) |
| AI 数学 | OpenAI 2026-10 公开说明 / 目录页 (核日期, 措辞: raw research data, Lean 比例); 宜再备一个非 OpenAI 例子 (e.g. DeepMind 几何/竞赛系统) 供问答 |
| Transformer | Vaswani et al., "Attention Is All You Need" (2017) — 只作「设计可扩展」一句, 不讲公式 |

### 4.4 引用纪律

- 2026 新闻不作「已成立数学 breakthrough」全称.
- AI 参考文献常假: 必须打开原文核对作者, 年份, 系统名.
- Essay Plan 资源段写清: 主书 + Hardy + 2–4 条 secondary.

---

## 5. Essay Plan 英文稿骨架 (目标 200–400 words)

> 提交时只交英文. 下方为可粘贴工作稿; **Kane 批准前不要当最终交稿**. 标 `[Kane]` 处是回信后优先改的位置.
> 字数 (2026-10-27 计词): `PROPOSED CENTRAL THEME AND ESSAY CONTENT` 两段约 **318 words**, 落在 200–400 要求内. `MAIN WORK` 是资源列表, 通常不计入该 200–400; 若 Moodle 把全文糊在一起计词, 先删 Explanation 与压缩 MAIN WORK 的 secondary 列举. 定稿前再用 Word 复核.

```text
TENTATIVE TITLE
Where Mathematical Beauty and Intuition Stop Being Reliable Guides

Explanation (optional, 1–2 sentences)
We ask where two familiar signals of "good mathematics" — geometric intuition and elegant form — cease to be necessary guides to mathematical success.

GROUP MEMBERS AND TUTORIAL
Ryan Zhao (UID 3036297398); Dai Yuxuan, Tim (UID 3036292116).
Toby Lai, Group 01, Wednesday 10:00–10:50 a.m.

MAIN WORK AND REFERENCES
Primary: Henri Poincaré, Science and Hypothesis (geometry chapters). [Kane: confirm chapters/pages]
Aesthetic foil: G. H. Hardy, A Mathematician's Apology (passages on mathematical beauty and style).
Other evidence: standard accounts of non-Euclidean geometry and space-filling curves; the Appel–Haken four-colour proof as a historical case of machine-checked casework; selected 2026 AI-mathematics releases (e.g. OpenAI) treated as raw, partly formalised research data rather than settled advances; briefly, the shift toward large-scale training in Transformer-based models.

PROPOSED CENTRAL THEME AND ESSAY CONTENT
Our hypothesis is that what often counts as good mathematical taste or as reliable intuition — geometric intuition, symmetry, and elegant simplification — often marks a human and cultural preference, not a necessary feature of mathematical success. Cases that violate familiar intuition or aesthetic ideals can still be coherent, useful, and mathematically successful.

The essay keeps technical detail light. It first uses Poincaré on geometry to show that systems built on assumptions that seem false in ordinary experience (for example, more than one parallel through a point not on a given line) can still form consistent geometries with applications; Euclidean geometry is not "overthrown," but ceases to be the only legitimate description of space. Space-filling curves (Peano, Hilbert) briefly reinforce that a rigorously constructed continuous curve may violate the intuition of a thin one-dimensional trace. Hardy then supplies the traditional voice that prizes beauty and economy. Against that standard we place a limited reading of Ramanujan's 1914 series for 1/π: the formula is short, yet constants such as 1103 and the base 396 can look strange before their modular origin is known. We then turn from "must a proof be surveyable and elegant for humans?" to the four-colour theorem's computer casework and to recent AI work in mathematics, asking whether a result must arise from a short elegant reduction in order to count as mathematics worth checking. A brief closing analogy notes that one dominant line of machine learning trains large models at scale rather than writing a strong elegant prior for each task; this is not "no mathematics," but a shift in design criteria.

This addresses CLO 1. Beauty: symmetry and short proofs are treated as taste, not as conditions of correctness. Utility: counter-intuitive or "ugly" methods can still yield usable or checkable mathematics. The "Way": mathematics advances by changing axioms and by changing procedures for finding proofs, not only by refining human aesthetic habits.
```

### 5.1 Plan 自检表

- [ ] 字数 200–400 (定稿计词)
- [ ] 有 hypothesis 一句
- [ ] 有至少一份 primary resource (Poincaré)
- [ ] 显式写 CLO 1 三项如何对接
- [ ] 技术从简; 非书评
- [ ] Ramanujan / AI 措辞已按 §7 红线
- [ ] Tutorial 行已填实

---

## 6. Slides 逐页方案 (约 12 页, 严格 12 分钟)

听众: 非数学专业. 每页 ≤5 行要点; 大图优先. 视频合计 ≤1 min (建议不用, 或非欧示意图 GIF ≤20s).

### 6.1 时间与分工总表

| 页 | 标题 | 讲者 | 秒 | 累计 |
|---|---|---|---|---|
| 1 | Title / Hook | Tim | 45 | 0:45 |
| 2 | Hypothesis + definitions | Tim | 60 | 1:45 |
| 3 | Non-Euclidean geometry | Tim | 105 | 3:30 |
| 4 | Space-filling curves | Tim | 45 | 4:15 |
| 5 | Hardy's beauty standard | Tim → Ryan | 50 | 5:05 |
| 6 | Ramanujan (limited) | Ryan | 50 | 5:55 |
| 7 | Four colour theorem | Ryan | 70 | 7:05 |
| 8 | AI mathematics 2026 | Ryan | 80 | 8:25 |
| 9 | Transformer (brief) | Ryan | 35 | 9:00 |
| 10 | Synthesis + limits | Tim | 70 | 10:10 |
| 11 | CLO 1 + takeaway | Tim | 50 | 11:00 |
| 12 | Thanks / Q&A prompt | Both | 60 | 12:00 |

缓冲: 排练若超时, **先砍页 9, 再压缩页 6**. 非欧与四色→AI 不可砍.

### 6.2 逐页内容

#### Slide 1 — Title / Hook (Tim, 45s)

- **目的**: 抛出日常信任, 立刻收窄到我们的问法.
- **核心句**: We trust intuition and "elegant" proofs. Should we?
- **屏上**: 标题; 组员姓名 UID; 一张熟悉的欧氏平行线简图.
- **口述**: 两句问句 → 「我们把它们收成一个假设」.
- **图**: 直线外一点, 「恰好一条平行?」

#### Slide 2 — Hypothesis (Tim, 60s)

- **目的**: 钉死唯一中心句; 定义本文中的 intuition / beauty.
- **核心句**: 见 §1 英文假设.
- **屏上**: 假设一句 (大字); 两栏: Intuition | Beauty (对称, 化简, 短证明).
- **口述**: 我们不说美无价值; 我们说它不是必要条件.
- **图**: 无, 或简单图标.

#### Slide 3 — Non-Euclidean (Tim, 105s)

- **目的**: 主证据 (直觉轴).
- **核心句**: Departing from familiar intuition need not mean being wrong.
- **屏上**: Playfair 对照表 — Euclidean: 1 parallel; Hyperbolic: more than 1; (可选) Elliptic: none.
- **证据**: Poincaré 论几何约定 / 欧氏非唯一; 点出应用一句 (地球大圆; 弯曲空间模型).
- **红线口述**: 不说平行线相交; 不说欧氏被推翻; 说 *seem false in ordinary experience*.
- **图**: 一张平行线示意图 (课内 Lec07 风格).

#### Slide 4 — Space-filling curves (Tim, 45s)

- **目的**: 压缩旁证, 强化「反直觉仍可严格」.
- **核心句**: A continuous curve can fill a square and still be rigorous mathematics.
- **屏上**: Hilbert 曲线迭代 2–3 步示意图; 「monster → textbook」.
- **红线**: 说 rigorously constructed; 不说 consistent; 不说「不美」.

#### Slide 5 — Hardy (Tim 开场 → Ryan 接, 50s)

- **目的**: 树立被挑战的审美标准.
- **核心句**: Hardy voices the ideal of beautiful, economical mathematics — our foil, not our conclusion.
- **屏上**: 1–2 条 Hardy 判据关键词 (e.g. economy, unexpectedness) + 书名.
- **交接**: Tim 说完「这是传统标准」; Ryan 说「下面看看起来不那么『自然』的式子 / 不可逐步品味的证明」.

#### Slide 6 — Ramanujan limited case (Ryan, 50s)

- **目的**: 弱证据, 防 Kane 追问.
- **核心句**: A short formula can still look strange before its structure is known.
- **屏上**: 只展示结构示意, **不要**大段抄级数; 可标 1103, 26390n, $396^{4n}$, 9801 等「看起来怪」的常数身份 (常数项 / 系数 / 底).
- **红线**: 不说公式不短或不美; 不说 396 是系数.

#### Slide 7 — Four colour (Ryan, 70s)

- **目的**: 前史桥 — 「证明必须被人逐步读完吗」.
- **核心句**: Machine-checked casework forced a cultural question: is surveyability required?
- **屏上**: 1976 Appel–Haken; 争议气泡: "Can we call it a proof if no human reads every case?"
- **口述**: 这不是说美无用; 是说可核验性可以压过「一步步好看」.

#### Slide 8 — AI mathematics (Ryan, 80s)

- **目的**: 当代对照.
- **核心句**: Must a result come from a short elegant reduction to be worth checking?
- **屏上**: e.g. OpenAI Oct 2026 — extended reasoning; partly Lean-checked; raw research data. 并列一句: other labs also exist.
- **红线**: 不说 brute-force / algebraic search; 不说已全部成立的 advances; 保持 *e.g.*.

#### Slide 9 — Transformer brief (Ryan, 35s)

- **目的**: 设计品味的同类转移; 可删.
- **核心句**: One dominant design criterion became "trains at scale," not "encodes an elegant prior for each task."
- **屏上**: Prior by hand → large-scale training (箭头); 脚注: architecture still mathematical.
- **红线**: 不说没有数学 / 纯暴力.

#### Slide 10 — Synthesis + limits (Tim, 70s)

- **目的**: 三层放宽合成; 主动写限度.
- **核心句**: Preference ≠ necessity. Beauty still helps memory, teaching, and spotting errors.
- **屏上**: 三行递进: Intuition fails as guarantee → Beauty fails as sole path → Design taste can shift.
- **口述**: 承认反方 — 脏证明常被改写得更概念化; 直觉可被训练改变.

#### Slide 11 — CLO 1 takeaway (Tim, 50s)

- **目的**: 显式对接评分点.
- **屏上**: Beauty | Utility | Way 三栏各一句 (用 §3).
- **核心句**: The Way here means changing axioms and search procedures, not abandoning mathematics.

#### Slide 12 — Thanks / Q&A (Both, 60s)

- **屏上**: Thank you; 2–3 预告问题 (见 §8); 不放参考文献长列表 (可附最后隐藏页给老师要).

### 6.3 视觉与制作备忘

- 统一模板: 深底浅字或浅底深字择一; 公式尽量少.
- 必做图: (1) 平行线对照; (2) Hilbert 曲线 2–3 步; (3) 「taste ≠ necessity」总结图.
- 文件名建议: `CCST5037-GP-Beauty-Intuition-Zhao-Dai.pptx`
- 上传格式: ppt / pptx / pdf; Moodle **2026-11-01 16:55**

### 6.4 口述风格

- 禁止 verbatim 念网页/书; paraphrase + 自己的 interpretation.
- 提示卡可用; 勿低头念满页.
- 每人开口; 交接用一句过渡 (Slide 5).

---

## 7. 措辞红线 (slides / plan / 问答共用)

| 禁止说 | 应说 |
|---|---|
| 平行线可以相交 | 双曲: 过线外一点可有不止一条平行线 |
| 非欧假设在现实中显然假 / 欧氏被推翻 | *seem false in ordinary experience*; 欧氏仍自洽, 只是不再唯一 |
| AI = 代数暴力搜索 / brute-force advances | extended reasoning / large compute; raw research data; partly formalised |
| 今年数学突破都是 OpenAI | e.g. OpenAI; 准备至少一个其他实验室例子 |
| Transformer 没有数学 / 纯暴力 | 架构仍是设计; 判据从「优美先验」转向「可大规模训练」 |
| Ramanujan 公式不像短论证 / 不美仍成功 | 短公式; 常数在结构清楚前显得怪 |
| 396 是系数 | 396 是 $396^{4n}$ 的底; 26390 才是 $n$ 的系数 |
| 空间填充曲线是 consistent system / 证明「不美也可成功」 | rigorously constructed; 只支持反直觉 |
| 美毫无价值 / 美不是数学本质 (全称) | 美不是成功的**必要条件**; 仍有教学与交流价值 |

---

## 8. Q&A 题库 (3 分钟)

| 可能问题 | 建议答法 (15–25s) |
|---|---|
| 欧氏几何是不是错了? | 没有. 它仍自洽有用; 非欧说明「只有这一种空间描述」不成立. |
| AI 不就是暴力穷举吗? | 不是穷举. 有目标, 规则, 检验器或题库; 人定义何谓做出来. 我们问的是路径是否必须好看. |
| 机器学习是不是跑题? | 只作短类比: 同一品味转移出现在相邻领域; 主线仍是数学里的直觉与美. 若老师嫌偏, 我们可删. |
| Ramanujan 明明很美? | 同意. 我们只用更弱的一点: 常数在被理解前可以显得不自然. |
| 那美还有什么用? | 记忆, 教学, 找错, 交流. 我们否认的是「必要条件」, 不是「有用」. |
| 主文献为什么是 Poincaré? | 他直接讨论几何公理与欧氏是否唯一, 适合 CLO 1 的 Way + 直觉轴; Hardy 负责美的对照. |
| 和你们旧题无穷/宗教的关系? | 已换题. 旧题偏技术史/教义; 新题直接谈文化标准 (什么叫显然, 什么叫优美). |

---

## 9. Kane 回信后的定向微调清单

收到邮件后, **只做匹配项**, 不要重写整份 slides.

| 若 Kane 说… | 我们怎么改 |
|---|---|
| 方向 OK / CLO 1 清楚 | 按本文交修订 plan; slides 继续做满 |
| 例子太多 / 收窄 | 优先级: **保留非欧 + 四色→AI**; Transformer 删; Ramanujan 删或并入一句; 空间填充可并入非欧页脚注 |
| AI / ML 太偏或不熟 | 删 Slide 9; Slide 8 改成「计算机证明史」为主, AI 仅一句当代延伸 |
| 要更贴 human culture | 加强 Hardy 与「显然曾是文化权威」(高斯迟发, 鲍耶「新世界」) 各 20s; 技术再减 |
| 主书不妥 | 换非欧思想史读本为 primary; Poincaré 降为 secondary; 改 Essay Plan 资源段 |
| 点名 Ramanujan 风险 / 写浅了 | **直接删 Ramanujan**; 美学轴全交给 Hardy + 四色 |
| 仍希望保留无穷/宗教一点 | 最多半句旁证「直觉在无穷处也失效」, **不**回康托尔—神学主线 |
| 明确拒绝换题 | 停做本主题 slides; 回到第二版宗教收焦稿 (另开文件) |

回信到了以后: 在本文文首「状态」行改成 `Kane 已回复: (一句话摘要) + 日期`, 并在本节勾选已执行项.

---

## 10. 从现在到交 slides 的日程

| 日期 | 动作 | 负责人 (建议) |
|---|---|---|
| 10-27 ~ 10-28 | 按 §6 搭 12 页空壳 + 平行线/Hilbert 草图; 填 Poincaré/Hardy 页码 | Tim 图; Ryan 文献核 |
| 等 Kane 回信 (随时) | 执行 §9; 同步改 Essay Plan | 两人 |
| **10-29 16:55** | 上传修订 Essay Plan (若已批准或仍按反馈窗口交 provisional) | 一人提交 |
| 10-29 ~ 10-30 | 写满每页口述要点 (提示卡); 删/留 Transformer | 各写各页 |
| 10-31 | 合练 2 次, 计时; 超时砍页 9→6 | 两人 |
| **11-01 16:55** | Moodle 上传 slides | 一人提交 |
| 11-03/04 或 11-10/11 | 现场; 提前到场防迟到扣 5/15 | 两人 |

### 10.1 排练检查项

- [ ] 总时长 11:00–12:00 (略短优于超时)
- [ ] 每人开口 ≥4 分钟实质内容
- [ ] 无 verbatim 大段念稿
- [ ] 红线词未出现 (§7)
- [ ] Q&A 三人抢答分配: Tim 管非欧/CLO; Ryan 管 AI/Ramanujan/四色
- [ ] 视频 ≤1 min 或不用

---

## 11. Essay 远期骨架 (2000–3000 words, 非本次交稿)

供 12 月 essay 复用同一假设:

1. 引入两问 → 立刻收成 §1 中心句 (短)
2. 界定 intuition / beauty; 引出 Hardy (中)
3. 非欧 + Poincaré (最长)
4. 空间填充曲线 (短)
5. Ramanujan 限定段 (短; 或按 Kane 意见删)
6. 四色 → AI (中)
7. Transformer 一小段 (短; 可删)
8. 结论: 偏好 ≠ 必要条件; 承认美的教学/交流功能; Way = 换公理与换程序 (短)

---

## 12. 文件与版本

| 文件 | 角色 |
|---|---|
| `GP/plan/数学之美与直觉的边界-GP详细规划.md` | **本文**: slides / plan 总控 |
| `GP/essay-plan/第二版/数学之美与直觉的边界.md` | 换题想法详述 (论证更深) |
| `GP/essay-plan/第二版/给Kane换题信-修改意见.md` | 事实与语病红线源 |
| `GP/essay-plan/第二版/与教授写信对话.txt` | 已发邮件存档 |
| `GP/CCST5037-GP-汇总.md` | 截止与评分硬规则 |

制作 slides 时建议另存:

- `GP/plan/slides-outline-notes.md` (可选, 把 §6 扩成逐页讲稿)
- 最终 pptx 与本目录或 `GP/presentation/` 并列存放

---

## 13. 一页纸总结 (给组员打印)

1. **一句话**: 直觉与美是人类偏好/启发式, 不是数学成功的必要条件.
2. **主线**: 非欧 (+空间填充) → Hardy → (Ramanujan 弱) → 四色 → AI → (Transformer 一句).
3. **主书**: Poincaré *Science and Hypothesis*; 对照 Hardy *Apology*.
4. **CLO 1**: 美=品味标准; 用=反直觉仍可有用; 道=换公理/换找证明程序.
5. **现在就做 slides 空壳**; Kane 回信只做 §9 小改.
6. **DDL**: Plan 修订 10-29; Slides 11-01; 现场 11 月初.
