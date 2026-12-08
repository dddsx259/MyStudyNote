# Final Review → MyTodo Inbox / Todo 导出（逐个文件）

本文件规定 `final-review` 生成完复习资料后, 如何按 `my-todo-deepseek` 的格式交付一份 **inbox Markdown**, 以及可选的 MyTodo prompt / 本地 `HKU courses todo.md` 同步.

**默认粒度: 一个 final-review 文件 = 一条 todo**; 不按 Part / PP 合并. 只有用户明确说「按 Part 分组」时才合并.

---

## 1. 何时生成

每次 `final-review` 完成以下任一步后:

- `00` 总览 + `99` 复查报告已完成; 或
- 用户明确说「生成完了 / 给我 todo / 给我 inbox md」.

都必须生成:

1. **inbox md**: `{工作区}/inbox/{CODE} final-review todo.md`
2. **对话中的 MyTodo prompt**: 固定壳 + `## 变更` 行 (见 §4)
3. 若用户明确要求同步本地 todo: 在 `HKU courses todo.md` 的 `#### Exams` 下加 `Final-FR` 块 (见 §5)

> 默认只写 inbox md + 给 prompt; **不**自动改 `HKU courses todo.md`. 用户说「给我 3603 review 的 todo」可视为要求本地同步, 此时加 `Final-FR` 块.

---

## 2. 先对照本地完成快照

在 `inbox/catalog/{CODE}-*.md` 中找已有:

- `Final` 事件 (已有则复用 `@id`, 不再新建)
- `Final-KP` / `Final-HW` / `Final-PS` (已有则不要重复 ADD)
- 已完成 `[x]` 的条 (不要重复添加)

**规则**:
- 已有同职责任务 → 用 `UPD` / `SUB` 更新, 不新建.
- 新增复习任务统一用 `Final-FR-*` 前缀.
- 每个文件一条子任务; 标题写文件名 (可加「读」/「过」).
- 新任务第一次可写 `@id`; 写 `@id` 时用稳定 UUID (建议 UUID5) 或从 catalog 取.

---

## 3. Inbox Markdown 格式

路径: `{工作区}/inbox/{CODE} final-review todo.md`
一个文件只放该课; 可反复导入, 导入是合并/更新, 不清空历史.

```md
# {CODE}

- [ ] Final 备考 期末考试 ({date} {time} @ {venue}; {format}) [scope: {exam_scope}] @id({existing_final_id}) @kind(event) @section(Exams) @ddl({YYYY-MM-DD}) @plan({YYYY-MM-DD}T{HH:mm}) @plandur(150) @priority(high)
- [ ] Final-FR 完成 final-review 全量复习 ({exam_scope}; {D} 份文档; 逐个文件) @id({fr_parent_id}) @section(Exams) @plan({YYYY-MM-DD}) @priority(high) @est({sum_est})
  - [ ] Final-FR-00 读 00 总览与复习路线 [scope: {exam_scope}] @plan({YYYY-MM-DD}) @est(30)
  - [ ] Final-FR-01 读 Part01 … 知识点 [scope: {Part01}] @plan({YYYY-MM-DD}) @est(60)
  - [ ] Final-FR-02 读 Part01 … 题解思路 [scope: {Part01}] @plan({YYYY-MM-DD}) @est(45)
  - [ ] ...
  - [ ] Final-FR-{D-1} 读 99 复查报告 [scope: {exam_scope}] @plan({YYYY-MM-DD}) @est(20)
```

### 3.1 硬性规则

- 必须 `# {CODE}` 开头; 每行 `- [ ]`.
- 只能一层子任务 (缩进 2 空格).
- **每个 final-review 文件一条子任务**, 顺序: `00 总览` → `00 冲刺` → 各 Part 知识点/题解 → 跨章 → PP01..PP0M → `99`.
- `00 考前 30 分钟冲刺` 也要一条 (30 min), 不要合并进 `00 总览`.
- `@section(Exams)` 放在父任务; 子任务可省略.
- 标题内用 `[scope: Ch1–Ch4]` 或 `[scope: Ch3]`; 不要另造 `@scope`.
- 日期/时间 ASCII; 一次性事件 `@kind(event)`, `@ddl` 只写日期, 时刻/时长写 `@plan` + `@plandur`.
- `@est` 单位分钟; 父条 `@est` = 子条之和.
- 无考试日期时删掉 `@ddl/@plan/@plandur`, 不编造.
- 不写 HTML, 不写 `*`/`1.` 列表.

### 3.2 逐文件任务顺序 (通用)

设 Part 数 `N`, PP 数 `M`, 文档总数 `D = 2 + 2N + 1 + M + 1` (两个 `00` + 知识点 + 题解 + 跨章 + PP + 99).

| 序号 | 文件 | 建议 est |
|---|---|---|
| `FR-00` | `00 总览与复习路线` | 30 |
| `FR-01` | `00 考前 30 分钟冲刺` | 30 |
| `FR-02..0(N+1)` | 每个 Part 的 `知识点` | 60–90 / Part |
| `FR-0(N+2)..0(2N+1)` | 每个 Part 的 `题解思路` | 45–60 / Part |
| `FR-0(2N+2)` | `Part{N+1} 跨章综合技巧与二级结论` | 60 |
| `FR-0(2N+3)..` | 每份 `PP` 中文解析 | 60–90 / 份 |
| `FR-{D-1}` | `99 复查报告` | 20 |

- 每个文件一条; 不合并同类.
- 计划日期按 00 的 3 天/7 天路线分配.
- 父条 `Final-FR` 只是容器; 子条才是可勾选单位.

---

## 4. 对话中的 MyTodo prompt

用 `my-todo-deepseek` 固定壳, 不要只写散文:

```text
MyTodo
skills: {CODE} — Todo Agent 参考
catalog: yes
propose: yes

## 变更
ADD | list={CODE} | section=Exams | title=Final-FR 完成 final-review 全量复习 ({exam_scope}; {D} 份文档; 逐个文件) | plan={YYYY-MM-DD} | priority=high | est={sum_est}
SUB | list={CODE} | parent_title=Final-FR 完成 final-review 全量复习 ({exam_scope}; {D} 份文档; 逐个文件) | add=Final-FR-00 读 00 总览与复习路线 [scope: {exam_scope}]; Final-FR-01 读 Part01 … 知识点 [scope: {Part01}]; ...
```

- 若 `Final-FR` 已存在, 用 `UPD` / `SUB` 而不是重复 `ADD`.
- 若旧版是按 Part 分组, 用 `SUB ... del=旧子条...` 删旧条, 再加逐文件条.
- `skills` 写 `{CODE} — Todo Agent 参考`; 无规则写 `-`.
- 提醒用户: 复制到 My Todo → AI 助手 (`Cmd+Shift+A`) → 看确认列表 → 同意并执行 → 再导出更新本地快照.

---

## 5. 本地 `HKU courses todo.md` 同步 (可选)

仅在用户明确说「给我 todo / 同步到 HKU courses todo」时做.

位置: `{工作区}/HKU courses todo.md` → `### {CODE} ...` → `#### Exams`.

在 `#### Exams` 顶部插入:

```md
- [ ] **Final-FR** 完成 final-review 全量复习 ({exam_scope}; {D} 份文档; 逐个文件)
  - [ ] **Final-FR-00** 读 00 总览与复习路线 [scope: {exam_scope}]
  - [ ] **Final-FR-01** 读 Part01 … 知识点 [scope: {Part01}]
  - [ ] ...
  - [ ] **Final-FR-{D-1}** 读 99 复查报告 [scope: {exam_scope}]
```

- 同时更新文首「截止日期总览」的 Final 行备注 (scope + final-review 已生成), 若该表存在.
- 不改已完成 `[x]` 条; 不删除既有 `Final-KP` / `Final-HW` / `Final-PS`.
- 若已有 `Final-FR`, 用逐文件子条替换旧的按 Part 分组子条; 不重复父条.
- 不触发 course-learning 全量扫描; 只做这一处插入.

---

## 6. 自检

- [ ] 已读 `inbox/catalog/{CODE}-*.md`, 未重复 `Final` / `Final-KP` / `Final-HW` / `Final-PS`.
- [ ] inbox md 有 `# {CODE}` + `- [ ]` 行; 只有一层子任务.
- [ ] **每个 final-review 文件都有一条 `Final-FR-*` 子任务**, 数量 = 16 (MATH3603).
- [ ] 顺序: 00 → 各 Part 知识点/题解 → 跨章 → PP01..PP0M → 99.
- [ ] 日期 ASCII; 考试事件 `@kind(event)` + `@ddl` 日期 + `@plan` 时刻 + `@plandur`.
- [ ] 标题含 `[scope: ...]`; 不写 `@scope`.
- [ ] 父条 `@est` = 子条之和.
- [ ] MyTodo prompt 用固定壳; 更新用 `UPD`/`SUB`; 未声称已改完.
- [ ] 若同步本地 todo: 插在 `#### Exams`; 未改完成态; 未删既有条.

---

## 7. MATH3603 示例 (2026-12-08 final, 16 个文件 = 16 条)

文件: `inbox/MATH3603 final-review todo.md`

```md
# MATH3603

- [ ] Final 备考 期末考试 (2026-12-08 Tue 18:30–21:00 @ Rm 8 / Rm 9 Library Ext.; 闭卷; 可计算器) [scope: Ch1–Ch4] @id(2708680a-e94f-485b-b311-f6519ccb6d3f) @kind(event) @section(Exams) @ddl(2026-12-08) @plan(2026-12-08T18:30) @plandur(150) @priority(high)
- [ ] Final-FR 完成 final-review 全量复习 (Ch1–Ch4; 16 份文档; 逐个文件) @id({fr_parent_id}) @section(Exams) @plan(2026-12-06) @priority(high) @est(930)
  - [ ] Final-FR-00 读 00 总览与复习路线 [scope: Ch1–Ch4] @plan(2026-12-06) @est(30)
  - [ ] Final-FR-01 读 00 考前 30 分钟冲刺 [scope: Ch1–Ch4] @plan(2026-12-08) @est(30)
  - [ ] Final-FR-02 读 Part01 Ch01 概率论基础 知识点 [scope: Ch1] @plan(2026-12-06) @est(60)
  - [ ] Final-FR-03 读 Part01 Ch01 概率论基础 题解思路 [scope: Ch1] @plan(2026-12-06) @est(45)
  - [ ] Final-FR-04 读 Part02 Ch02 随机变量、分布与极限定理 知识点 [scope: Ch2] @plan(2026-12-06) @est(90)
  - [ ] Final-FR-05 读 Part02 Ch02 随机变量、分布与极限定理 题解思路 [scope: Ch2] @plan(2026-12-06) @est(60)
  - [ ] Final-FR-06 读 Part03 Ch03 条件分布、条件期望与变换 知识点 [scope: Ch3] @plan(2026-12-07) @est(75)
  - [ ] Final-FR-07 读 Part03 Ch03 条件分布、条件期望与变换 题解思路 [scope: Ch3] @plan(2026-12-07) @est(50)
  - [ ] Final-FR-08 读 Part04 Ch04 离散时间马尔可夫链 知识点 [scope: Ch4] @plan(2026-12-07) @est(75)
  - [ ] Final-FR-09 读 Part04 Ch04 离散时间马尔可夫链 题解思路 [scope: Ch4] @plan(2026-12-07) @est(50)
  - [ ] Final-FR-10 读 Part05 跨章综合技巧与二级结论 [scope: Ch1–Ch4] @plan(2026-12-08) @est(60)
  - [ ] Final-FR-11 读 PP01 2019-12-09 中文解析 [scope: Ch1–Ch4] @plan(2026-12-06) @est(90)
  - [ ] Final-FR-12 读 PP02 2021-12-09 中文解析 [scope: Ch1–Ch4] @plan(2026-12-07) @est(75)
  - [ ] Final-FR-13 读 PP03 2022-12-15 中文解析 [scope: Ch1–Ch4] @plan(2026-12-06) @est(60)
  - [ ] Final-FR-14 读 PP04 2023-12-11 中文解析 [scope: Ch1–Ch4] @plan(2026-12-07) @est(60)
  - [ ] Final-FR-15 读 99 复查报告 [scope: Ch1–Ch4] @plan(2026-12-08) @est(20)
```

> `@id` 用 UUID5 稳定生成; 若先导入再导出, 以应用导出的 `@id` 为准. 若已有 `Final` 事件, 复用其 `@id`, 避免重复.
