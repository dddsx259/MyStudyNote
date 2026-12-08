---
name: final-review
description: >-
  Generate a `final-review/` folder for an HKU STEM course: knowledge-point
  digests by lecture/textbook part, technique/archetype banks (each technique
  with a complete worked problem and solution) built from tutorials, slides,
  homework and tests, full Chinese-annotated English solutions for every past
  final paper, and an independent review report. Use when the user asks for
  final review materials, 期末复习资料, final-review, past-paper 中文解析, or to
  apply the final-review workflow to an HKU course.
---

# HKU 理科 Final Review 资料生成

## 0. 适用与边界

**适用**: 工作区内 `HKU {课程代码} .../` 的理科课程, 优先 MATH / COMP; 也支持其他 STEM 课程 (用 generic adapter).

**典型请求**:

- 「用 final-review 给 MATH3603 做期末复习资料」
- 「给 COMP3230 生成 final-review」
- 「只把 MATH3603 的 past paper 做成中文解析」
- 「复查 final-review 里已有文档」

**与 `course-learning` 的分工 (强制)**:

| Skill | 负责 |
|---|---|
| `course-learning` | 课程文件归位, 讲义, 题集, cheatsheet, todo, 课程信息 |
| `final-review` | 只读上述产出; 写课程根 `final-review/` + `inbox/{CODE} final-review todo.md`; 仅在用户点名时加本地 `Final-FR`; 不改 cheatsheet / 题集 / 讲义 |

**不改**: 源 PDF, `Lec/* 讲义.md`, `tut/* 总结.md`, `assignment/* 解答.md`, `题集/`, `cheatsheet.md`. 本地 `HKU courses todo.md` **默认不改**; 用户明确说「给我 todo / 同步 todo」时, 只在 `#### Exams` 下加 `Final-FR` 块. 根 `index.md` / `readme.md` 最多追加一条 `final-review/00 总览` 入口.

**交付**: 生成完复习资料后, **必须**按 [references/todo-export.md](references/todo-export.md) 产出 `inbox/{CODE} final-review todo.md`, 并在对话中给一份可粘贴 MyTodo prompt. 这是 `final-review` 唯一的 todo 写入例外.

**不生成**: PDF, cheat sheet, DSH / apps/web 代码. Final 若闭卷且禁 cheat sheet, 更不应生成 cheat sheet.

---

## 1. 硬性不变量

1. **只写 `final-review/` + 一份 inbox md**: 不覆盖源材料; 已存在的同名生成文件可更新, 未知用户文件不删. 唯一例外: `inbox/{CODE} final-review todo.md`; 用户点名同步时才加本地 `Final-FR`.
2. **先盘点后生成**: 先出 source inventory + Part map + 文件树; 用户未预先批准时先给树, 不直接大规模生成.
3. **一 Part 一 subagent, 一 past paper 一 subagent**; reviewer 不得由 generator 兼任.
4. **覆盖可审计**: 每份文档附 coverage 表; `00` 汇总源材料 → 文档; `99` 审计计数; 不允许 orphan.
5. **不编造**: 陈述必须可追溯; 网上技巧标 `[拓展]` + URL; 读不到的材料标 `未覆盖`; 不伪造官方解答.
6. **MATH**: 知识点文档只写定义 / 定理 / 性质; 每条写清假设, 结论, 证明思路, 用法, 反例 / 易错.
7. **技巧只进题解 (题集)**: 知识点文档不设技巧节; 技巧 / 题型只写在 `题解思路` 文档, 且每个技巧条目必须附一道**完整例题** (题目原文 + 中文翻译 + 完整解析). 只给一句话例子或「简解」视为未完成.
8. **COMP**: 定义 / 算法 / 架构齐全; 写清伪代码, 复杂度, 不变量, 边界; 简答题中英文并列并列出全部可接受变体.
9. **语言**: 中文讲解; 英文术语首次出现加括号; past paper 标准解答用英文.
10. **LaTeX**: `$` / `$$`; 范数用 `\lVert`; **禁止** `\|`.
11. **复查未通过不交付**: S1 必须修复; S2 修复或记录; S3 可选.
12. **生成后必须交付 inbox md, 且逐个文件**: 按 [references/todo-export.md](references/todo-export.md) 写 `inbox/{CODE} final-review todo.md`; 每个 final-review 文件一条子任务; 并在对话给 MyTodo prompt; 不重复既有 `Final` / `Final-KP` / `Final-HW` / `Final-PS`.
13. **30 分钟冲刺**: `full` / `sprint` 必出 `00 考前 30 分钟冲刺.md`; 逐条覆盖 exam_scope 内全部 `D{n}` / `T{n}`, 每条 ≤2 行, 不写证明; 只压缩知识点, 不引入新结论.
14. **同一知识点只写一次**: 一个 Part 内同一知识对象 (某个分布 / 定理 / 过程) 分散在多处时, 在**第一次出现**处整合成完整知识块 (定义 / PDF-PMF-CDF / 矩 / 性质 / 易错); 后续位置只留一句 `见 §1 Dx`, 不重复正文. 典型: 分布的矩与无记忆性不要拆到 §2 的 T 条目.

---

## 2. 输入与输出

### 2.1 输入

```text
course_root : HKU {CODE} .../ 路径 (可由课程代码定位)
exam_scope  : 可选, 如 "Ch1-Ch4"; 以课程信息 / 用户声明为准
scope       : full | sprint | knowledge | problems | papers | review
parts       : 可选, 只生成指定 Part
past_papers : 可选, 只生成指定 PP
```

- `exam_scope` 优先于「整门课」: 只生成范围内 Part; 范围外章节在 00 标 `范围外`, 默认不生成.
- `full` (默认): 知识点 + **30 分钟冲刺** + 题解思路 + 跨章 + past papers + 00 + 99.
- `sprint`: 只生成 `00 考前 30 分钟冲刺.md` + 00 (依赖既有 4 份知识点文档).
- `knowledge`: 知识点 + 00.
- `problems`: 题解思路 + 跨章 + 00.
- `papers`: past papers + 00.
- `review`: 只复查既有文档 + 99.

### 2.2 输出树

```text
{课程根}/final-review/
├── 00 总览与复习路线.md
├── 00 考前 30 分钟冲刺.md
├── Part{NN} {Unit} 知识点.md
├── Part{NN} {Unit} 题解思路.md
├── Part{N+1} 跨章综合技巧与二级结论.md
├── PP{NN} {YYYY-MM-DD} Final 中文解析.md
└── 99 复查报告.md
```

- `Part{NN}` 是输出顺序编号; 标题保留源章 / Lec 官方编号.
- `PP{NN}` 按考试日期升序; 文件名带 `YYYY-MM-DD`.
- `00 总览` 与 `00 考前 30 分钟冲刺` 排最前 (前者是入口, 后者是考前 30 min 速览), 99 排最后.
- 具体骨架见 [references/document-templates.md](references/document-templates.md).

### 2.3 Inbox / Todo 输出

复习资料完成后, 在**课程根外**再写一份 MyTodo 可导入 Markdown:

```text
{工作区}/inbox/{CODE} final-review todo.md
```

- 内容: `# {CODE}` + `Final-FR` 父条 + **每个 final-review 文件一条子条** (`00 总览` → `00 冲刺` → 各 Part 知识点/题解 → 跨章 → PP → `99`).
- 复用 `inbox/catalog/{CODE}-*.md` 中已有 `Final` / `Final-KP` / `Final-HW` / `Final-PS` 的 `@id`; 不重复创建.
- 同时在对话给一份 MyTodo prompt (固定壳 + `## 变更`).
- 用户明确要求同步本地 todo 时, 才在 `HKU courses todo.md` 的 `#### Exams` 下加 `Final-FR` 块.
- 完整格式与 MATH3603 示例见 [references/todo-export.md](references/todo-export.md).

---

## 3. 工作流

### 3.0 定位课程与读取元信息

- 用户给课程代码时, 找 `HKU {CODE} *`.
- 读 `课程信息.md` (考试日期 / 形式 / 权重 / **范围**), `readme.md`, `index.md`, `docs/文件结构参考.md`, `docs/.sync-cache.json`.
- **先确定 exam scope**: 用户明确声明优先 (如「final 仅覆盖 Ch1–Ch4」); 否则以课程信息 / 考纲为准. 范围外章节不生成 Part, 在 00 标 `范围外`.
- 读既有 `cheatsheet.md`, `题集/index.md`, 既有 `exam-review/` / `Review*.md`, `good idea.md` (若有).
- 判断课程类型: MATH / COMP / generic STEM. 不确定时按 generic, 并在 00 注明.

### 3.1 盘点 source

建立 inventory, 每项标 `primary` / `secondary` / `not-extractable`:

| 类别 | 要找什么 |
|---|---|
| Lec | typed slides / lecture notes / 目录索引; 教材对应章节 |
| handout | 手写 / 扫描 handout; 可提取文本则 secondary; 噪声大则仅交叉核对 |
| tut | 题面 + 官方 sol + 既有总结 |
| assignment | 题面 + official solution + 既有解答 |
| test & quiz | Test / Quiz 题面 + sol; `docs/archives/previous/` |
| past papers | `exam-review/` / `docs/archives/previous/` 的 final 卷; 记录日期, 题数, 是否有官方解 |
| 既有总结 | 讲义, 题集, cheatsheet, Review, 定义定理摘录, good idea |

**禁止**: 只凭文件名判断内容; 读首页 / 目录 / 标题确认.

### 3.2 建 Part map

输出一张表:

```text
| Part | 源单元 | 知识点主源 | 题目主源 | 备注 |
```

- Part map **只覆盖 exam_scope**; 范围外章节不建 Part, 在 00 标 `范围外`.
- 把范围内每道 Tut / HW / slides 例 / Test / Quiz 题映射到 Part; 跨章题按主要考点归一个 Part, 在另一个 Part cross-ref.
- 记录 past paper 题号 → Part 的映射; 范围外题标 `[范围外]`, 供 `00` 考点热度与题解文档 cross-ref.

### 3.3 出计划树 (plan-first gate)

- 计算文件清单, Part 数, past paper 数.
- 在对话里给出树 + 数量 + 生成顺序.
- 若用户尚未批准, 用 `ask_user_question` 给选项:
  1. 按此生成
  2. 调整 Part 划分
  3. 只生成某一类 (knowledge / problems / papers)
- 用户已明确说「直接生成, 不用问」时跳过.

### 3.4 生成知识点文档 (K subagents)

- 一个 Part 一个 subagent.
- 输入: 该 Part 的 exact source 文件 + 页码 / 章节 + 既有讲义 / cheatsheet.
- 输出: `Part{NN} {Unit} 知识点.md` + coverage 表.
- 要求: 覆盖该 Part 全部定义 / 定理 / 性质; 保留原文编号; 每条有假设 / 结论 / 证明思路 / 用法 / 易错.
- 同一知识对象 (分布 / 定理 / 过程) 在 Part 内多处出现时, 第一次出现处整合全部内容 (定义 / 公式 / 矩 / 性质); 后续只写 `见 §1 Dx`, 不重复.
- 不设技巧节: 反复使用的方法只在「用法 / 识别信号」里点一句, 完整技巧与例题指向题解文档 `§1 A{k}`.

### 3.5 生成 past paper 解析 (P subagents)

- 一份 past paper 一个 subagent; 可与 K 并行.
- 范围内题: 每道题必须包含中文题目翻译, 考点解析, 分小问简略思路, 完整标准英文解答.
- 范围外题 (如 final 不考 Ch5): 保留题号, 标 `[范围外]`, 只给一句考点; 不写完整解答, 除非用户明确要全卷详解.
- 简答题: 中文简答 + English short answer + 全部可接受变体.
- 有官方解: 对照并标注差异; 无官方解: 标「独立解答, 非官方」.
- OCR 乱码: 渲染页面为 PNG, 用 `read_image` 目视校正; 文首写「题面校正说明」.

### 3.6 生成题解思路 + 跨章 (S subagents)

- 一个 Part 一个 subagent; 依赖对应 K 文档 + 该 Part 源题.
- 按技巧 / 题型组织: 一个 `A{k}` = 一个可迁移技巧; 先写识别信号 / 做法, 再给**一道完整例题** (题目 + 完整解析); 同一技巧只详写一次, 其余同型题进变体.
- 完整例题优先取 Tut / HW / slides 例; 若取 PP 题, 解析必须自足, 不能只写「见 PP 文档」; 无合适源题时自拟一道并标 `(自拟)`.
- 定理证明若 slides 给了思路 / 证明 / 要求掌握: 写证明 archetype (陈述 / 思路 / 关键步骤 / 考法).
- 附录逐题登记全部源题 (Tut / HW / slides 例 / Test / Quiz) → archetype; 另附技巧覆盖表 (技巧 → A → 完整例题).

### 3.7 生成 00 考前 30 分钟冲刺 (lead 或 1 个 subagent)

- 依赖全部 Part 知识点文档完成; 只读这些知识点 (不读 PP / 题解).
- 逐条覆盖 exam_scope 内全部 `D{n}` / `T{n}`; 每条一行, 不写证明; 详见 §5.2 与模板.
- 输出: `00 考前 30 分钟冲刺.md` + 覆盖对照 (D/T 计数).
- 与 00 总览互相链接: 00 文件地图第一行放冲刺; 冲刺开头链回 00.

### 3.8 生成 00 总览 (lead)

- 考试信息, 3 天 / 7 天复习路线, 文件地图, 考点热度, Top 必背, 覆盖矩阵, 风险 / 未覆盖.
- 链接其余全部文档; 路径含空格时用 `<...>`.

### 3.9 独立复查 (R subagents)

- reviewer 使用独立上下文, 只报告不编辑.
- 按 [references/review-checklist.md](references/review-checklist.md) 检查.
- 输出 issue 表; lead 或原 generator 修复; 复查变更部分.
- 汇总为 `99 复查报告.md`.

### 3.10 验收

- 文件数 / 文件名符合树; 00 链接全部可达 (含冲刺).
- 冲刺文档逐个 D/T 编号覆盖, 计数与 4 份知识点一致; 时间盒合计 30 min.
- 覆盖表无 orphan; past paper 题数与题面一致.
- 无未解决 S1; S2 修复或记录.
- 源文件未改 (`git status` 只多 `final-review/` 与可选根入口).
- 抽查 3 条知识点 + 3 道 past paper 小问, 对照源 PDF.

### 3.11 生成 inbox md + MyTodo prompt

- 读 `inbox/catalog/{CODE}-*.md` 的完成快照, 复用 `Final` / `Final-KP` / `Final-HW` / `Final-PS` 的 `@id`.
- 写 `{工作区}/inbox/{CODE} final-review todo.md`; 结构见 [references/todo-export.md](references/todo-export.md).
- **逐个文件**: `00 总览` → `00 冲刺` → 各 Part 知识点/题解 → 跨章 → 每份 PP → `99`; 一个文件一条 `Final-FR-*`, 不按 Part / PP 合并.
- 对话给一份 `MyTodo` 壳 + `## 变更` 行; 提醒用户粘贴到 AI 助手并「同意并执行」.
- 用户明确要求同步本地 todo 时, 才在 `HKU courses todo.md` 的 `#### Exams` 下加 `Final-FR`.
- 不声称已改 MyTodo 数据; 不写 `DEL` 清已完成条.

---

## 4. Part 划分规则

### 4.1 MATH

- 一章一个 Part; 标题保留 `Ch01` / `Ch02` 等.
- 单章 > 约 1500 行, 或含 2 个以上教材章, 拆 `A/B`: `Part02A Ch02 …`, `Part02B Ch02 …`.
- 证明类内容可放在知识点文档 (思路) 与题解文档 (证明 archetype); 完整证明若已在题集 / 讲义, cross-ref, 不重复抄.

### 4.2 COMP

- 一个模块 / 2–4 个 Lec 一个 Part; 保证算法, 架构, 协议成组.
- 知识点: 定义, 算法步骤, 伪代码, 复杂度, 不变量, 架构图 / 协议流程.
- 题解: 算法 trace, 设计, 正确性, 复杂度, 边界; 简答题中英文并列.

### 4.3 跨章

- 统一放 `Part{N+1} 跨章综合技巧与二级结论.md`.
- 内容: 反复出现的技巧, 二级结论, 常用代数变形, 跨章模板; 每条给推导 / 证明或 cross-ref.
- 跨章文档是索引, 不是题集: 完整例题放题解 / PP, 这里只写题号 + 一句话结论, 不重复解答.

---

## 5. 文档规格 (摘要)

完整骨架见 [references/document-templates.md](references/document-templates.md).

### 5.1 知识点文档

- 本章地图; 定义; 定理 / 性质; 必背公式表; past paper 对应; 自检; 覆盖附录. **不设技巧节**.
- 技巧与完整例题全部在题解文档; 本章地图或定理的「用法」行给一句指针 (`题解 §1 A1–An`), 不重复正文.
- **整合原则**: 同一知识对象在 Part 内多处出现时, 第一次出现处写全 (定义 / 公式 / 矩 / 性质 / 易错), 后续只写 `见 §1 Dx`; 不得把同一分布的 PDF / 矩 / 无记忆性拆到 §2 的不同 T 条目.
- 每条定义 / 定理保留原文编号 (如 `Def 2.1.1`); 自拟条目标 `(自拟)`.
- MATH: 证明思路至少 3–6 步; 不空降结论.
- COMP: 算法给伪代码 / 步骤 + 复杂度 + 正确性要点 + 边界.

### 5.2 30 分钟冲刺文档

- 用途: 考前 / 路上 30 min 重复过一遍; 只读这一份也能回忆起全部定义 / 定理 / 公式.
- 逐条覆盖 exam_scope 内全部 `D{n}` / `T{n}`: 每条 1 行 (最多 2 行) = 编号 + 名称 + 一句话结论或公式 + 关键条件 / 易错.
- 不写证明; 不引入新结论; 不复制知识点正文; `★` 标高频, `⚠` 标易错.
- 时间盒: 各章合计 30 min (示例 Ch1 5 / Ch2 8 / Ch3 8 / Ch4 9), 开头用表写清.
- 结尾: 易错 20 条 + 进考场前 60 秒; 附录给 D/T 计数对照.
- 公式 `$`; 手机可读, 不用宽表; 文件名固定 `00 考前 30 分钟冲刺.md`.

### 5.3 题解思路文档

- 题解文档就是 final-review 的**题集部分**; 技巧只在这里出现.
- `A{k}` 技巧 / 题型: 识别信号, 技巧要点, 做法, **完整例题** (题目 + 中文翻译 + 完整解析), 变体, 易错, 关联.
- 每个技巧必须有完整例题; 只有一句话例子 / 「简解」的条目不合格; 同一技巧只写一个完整例题.
- `P{k}` 证明: 陈述, 证明思路, 关键步骤, 考法.
- 附录: 源题索引; 全部 Tut / HW / slides 例 / Test / Quiz 逐题登记; 技巧覆盖表 (技巧 → A → 完整例题).

### 5.4 Past paper 文档

- 卷面信息 + 考前浏览表.
- 每题: 中文翻译, 考点解析, 分小问简略思路, 完整标准英文解答, 评分点 / 易错 / 关联 Part.
- 简答题: 中文简答 + English short answer + 可接受变体.
- 卷末: 考点统计.

### 5.5 00 总览

- 考试信息; **考试范围 / 范围外章节**; 复习路线; 文件地图; 考点热度; Top 必背; 覆盖矩阵; 风险 / 未覆盖.
- 范围外题单独列表, 不占复习时间; 00 是唯一入口; 不重复文档正文.

### 5.6 99 复查报告

- 范围与方法; 覆盖审计; 逐文档问题; 正确性抽查; 未解决风险; 验收结论.
- issue 表: `| severity | file | location | issue | evidence | fix | status |`.

---

## 6. Subagent 编排

### 6.1 生成 subagent 契约

```text
角色: 你是 {output_path} 的唯一作者, 不改其他文件.
只读: {精确文件 + 页码/章节}; 不要读整个仓库.
交叉核对: {对应讲义/cheatsheet/题集}, 但以原始 PDF 为准.
写入: 按 {template} 生成, 保留原文编号.
必须: 覆盖 {items}; 不编造; [拓展] 标 URL; 未覆盖标出来.
返回: coverage 表 + 各类计数 + open questions + 自检结果.
```

### 6.2 并发与批次

- 生成最多 3 并发; 复查最多 2 并发.
- 批次 1: K + P 并行; 批次 2: S + 冲刺 (只看 K 文档); 批次 3: 跨章 + 00; 批次 4: 99.
- 每个 subagent 只拿自己 Part 的材料; lead 保留全局 map. 冲刺 subagent 拿全部 Part 的 K 文档.

### 6.3 失败处理

- 重试一次; 仍失败则拆文档或记入 99, 不静默跳过.
- 覆盖表出现 `missing` 时, lead 发回补写; 不接收不完整文档.
- Reviewer 只报告; 修复由 lead 或原 generator 做; 修复后复查变更部分.

### 6.4 交叉一致性

- 同一编号 / 同一结论在不同文档中必须一致.
- 知识点文档与题解文档的 Part 编号, 标题, 源题 ID 必须能互查.
- past paper 的「关联 Part」必须指向存在的 Part 文档.

---

## 7. 复查与验收

### 7.1 复查维度

- **Coverage**: 知识点每章定义 / 定理 / 性质; 冲刺逐个 D/T 编号; 题解每个技巧 / 题型条目及其完整例题; 每道 Tut / HW / slides 例 / Test / Quiz; 每道 past paper 小问.
- **Correctness**: 假设, 边界, 常数, 积分 / 求和, Markov 方程, Poisson 速率, 条件期望; COMP 的算法不变量 / 复杂度 / 边界.
- **Language**: 中文通顺, 英文解答完整, 术语一致, 无机翻痕迹.
- **Format**: 文件名, 链接, LaTeX, 无 `TODO/待补` (除已记录 gap), 无 `\|`.

### 7.2 问题分级

| 级别 | 含义 | 处理 |
|---|---|---|
| S1 | 数学 / 算法错误; 缺 required section; 缺源题; 技巧条目缺完整例题; 冲刺漏 D/T | 必须修复并复查 |
| S2 | 解释不清; 编号 / 结论不一致 | 修复或记录 |
| S3 | 排版 / 笔误 | 可选修复 |

### 7.3 验收

- 无未解决 S1; S2 修复或记录.
- 文件树, 链接, 覆盖计数通过.
- 源文件未改.
- 抽查通过.
- 未通过时不得声称完成.

---

## 8. 失败处理与边界情况

- **OCR 乱码**: 渲染 PDF 页面为 PNG, `read_image` 目视校正; 文首写「题面校正说明」.
- **无官方解答**: 独立推导, 标「独立解答, 非官方」; reviewer 逐题重解.
- **手写 handout**: OCR 噪声大时只作交叉核对; 仅在 99 标 gap.
- **单章过大**: 拆 A/B; 更新 00 与映射.
- **已有 `final-review/`**: 合并; 只覆盖同名生成文件; 不删除未知用户文件.
- **课程类型不明**: generic STEM adapter; 仍不确定再问.
- **考试日期缺失**: 00 不写倒计时, 不编造日期.
- **用户只要某一类**: 按 scope 生成; 00 仍写, 99 仅在 full / review 时写.
- **网上资料**: 只作 `[拓展]` 或交叉核对; 不把未验证解答当官方; 引用 URL.

---

## 9. 命名与格式

- 文件名: `{Type}{NN} {Title}.md`; 用空格分词, 不用 `-` 连接英文词; 日期用 `YYYY-MM-DD`.
- Part: `Part{NN} {Unit} 知识点.md` / `Part{NN} {Unit} 题解思路.md`.
- 冲刺: `00 考前 30 分钟冲刺.md` (固定名; 与 `00 总览与复习路线.md` 并列).
- 跨章: `Part{N+1} 跨章综合技巧与二级结论.md`.
- Past paper: `PP{NN} {YYYY-MM-DD} Final 中文解析.md`.
- 00: `00 总览与复习路线.md`; 99: `99 复查报告.md`.
- Inbox: `{工作区}/inbox/{CODE} final-review todo.md` (MyTodo 导入格式; 不在 final-review 文件夹内).
- 元信息头: `> 生成: final-review skill | 课程: {CODE} | 单元: {Part/PP} | 源: {paths}` + `> 最后更新: {YYYY-MM-DD}`.
- Markdown 路径含空格时用 `<...>`; 源材料引用用反引号路径.
- 简体中文, 半角标点; 公式 `$` / `$$`; 范数 `\lVert`.

---

## 10. 自检清单

- [ ] 已读课程元信息与结构参考; 未改源文件.
- [ ] 已确定 exam_scope; Part 只覆盖范围内章节; 范围外已在 00 标注.
- [ ] 已建立 source inventory 与 Part map; 每道题有归属.
- [ ] 已在对话给出文件树; 用户确认 (或已预先批准).
- [ ] 每个 Part 一个 subagent; 每份 past paper 一个 subagent.
- [ ] 知识点文档覆盖全部定义 / 定理 / 性质; 有证明思路; 无技巧节.
- [ ] 冲刺文档逐条覆盖全部 `D{n}` / `T{n}` (计数与知识点一致); 每条 ≤2 行; 时间盒合计 30 min; 00 文件地图有入口.
- [ ] 题解文档每个技巧 / 题型条目都有完整例题 (题目 + 解析); 有变体 + 源题索引 + 技巧覆盖表.
- [ ] past paper 范围内题四段齐全; 范围外题已标 `[范围外]`; 简答题中英文 + 变体.
- [ ] 00 链接全部可达; 99 有覆盖审计与问题表.
- [ ] 已写 `inbox/{CODE} final-review todo.md`; **每个 final-review 文件一条** `Final-FR-*`; 未重复 `Final` / `Final-KP` / `Final-HW` / `Final-PS`; 已在对话给 MyTodo prompt.
- [ ] 用户点名同步时, `HKU courses todo.md` 的 `#### Exams` 已有 `Final-FR`; 未改完成态.
- [ ] 无未解决 S1; 无 `\|`; 无未说明占位.
- [ ] `git status` 只多 `final-review/`、inbox md 与可选根入口.

---

## 11. References

- [references/orchestration.md](references/orchestration.md) — subagent prompt, 批次, coverage contract, 重试.
- [references/document-templates.md](references/document-templates.md) — 知识点 / 题解 / PP / 00 / 99 完整骨架, 命名.
- [references/course-adapters.md](references/course-adapters.md) — MATH / COMP / generic STEM 的写法与验收差异.
- [references/review-checklist.md](references/review-checklist.md) — 覆盖 / 正确性 / 语言 / 格式清单; S1/S2/S3.
- [references/todo-export.md](references/todo-export.md) — `inbox/{CODE} final-review todo.md`、MyTodo prompt、本地 `Final-FR` 同步.
- [references/example-math3603.md](references/example-math3603.md) — MATH3603 金标准: Final Ch1–Ch4, 4+1 Part, 4 PP, 15 文件树, 分工 + todo.
