# Subagent 编排与 Prompt 契约

本文件是 `final-review` skill 的执行手册. 目标: 让 lead 用尽量少的上下文, 把每份文档交给一个自包含的 subagent, 并让产出可审计.

---

## 1. Lead 的职责

Lead 不写全部正文, 只做:

1. 课程定位, 元信息读取, source inventory.
2. Part map 与源题映射.
3. 出文件树, 获取用户确认.
4. 为每个 subagent 生成精确 prompt (文件路径 + 页码 / 章节 + 覆盖清单).
5. 收 coverage 表, 检查缺失, 发回补写.
6. 汇总 00 总览.
7. 汇总 reviewer issue, 修复或派回, 写 99.
8. 最终验收与汇报.

**Lead 不把整个仓库丢给 subagent**. 每个 subagent 只读自己 Part 的材料; 这样才省上下文, 也减少跑题.

---

## 2. 批次与并发

| 批次 | 内容 | 依赖 | 并发建议 |
|---|---|---|---|
| 1 | K1–Kn 知识点; P1–Pm past papers | inventory + part map | 生成最多 3 |
| 2 | S1–Sn 题解思路; SP 冲刺 | 对应 K 文档 / 全部 K 文档 | 生成最多 3 |
| 3 | S_cross 跨章; 00 总览 | S / PP 完成 | 生成最多 2 |
| 4 | 99 复查报告 | 全部文档 + reviewer issue | lead 主写 |

- 先出 PP + 知识点, 用户可立即开始复习.
- S 文档依赖 K 文档; 不要让 S subagent 在没有 K 文档时猜 Part 结构.
- 冲刺只读 4 份 K 文档, 与 S 同批并行; 它不依赖 PP / 题解.
- Reviewer 可在批次 1 完成后就开始复查 K/PP, 与批次 2 并行.

---

## 3. 生成 subagent 的通用契约

每个生成 prompt 必须包含以下六段. 缺一段就容易出现漏覆盖或改错文件.

```text
[角色]
你是 {course_code} final-review 的 {doc_type} 作者. 你只写 {output_path}; 不改其他文件.

[只读范围]
必须读:
- {source_1} (pp.{a}-{b})
- {source_2} (Chapter {n})
- {existing_summary} (仅交叉核对)
不要读:
- 整个仓库
- 与本 Part 无关的 past papers
- 其他人的 final-review 文档 (除非明确要求 cross-ref)

[考试范围]
exam_scope: {exam_scope}
范围外章节 / 题目不写正文; 若必须提及, 标 "[范围外]" 并只给一句说明.

[任务]
按 {template_path} 生成 {output_path}.
本 Part 必须覆盖:
- {item_1}
- {item_2}
...
源题清单:
- {problem_id_1}
- {problem_id_2}
...

[规则]
- 以原始 PDF 为准; 讲义 / cheatsheet 只作交叉核对.
- 保留原文编号 (Def / Prop / Thm / Cor / Ex).
- 不编造; 网上技巧标 [拓展] + URL; 未覆盖标 "未覆盖".
- 中文讲解; 英文术语首次出现加括号.
- 数学公式用 $ / $$; 范数用 \lVert; 禁止 \|.
- 不改源文件; 不写 output_path 以外的文件.

[返回]
1. coverage 表: | source | item | doc section | status |
2. 计数: 定义 / 定理 / 性质 / 技巧条目 (A) / 源题 / past paper 小问
3. open questions / risks
4. 自检: 是否覆盖全部 items; 是否有未覆盖; 是否有不确定的原文
```

---

## 4. 知识点文档 prompt (K)

在通用契约上补充:

```text
[文档要求]
- 只覆盖 exam_scope 内章节; 范围外章节不写.
- 按章 / Lec 顺序组织, 不要按题型重排.
- 每个定义: 原文编号 + 英文名 + 定义 + 公式/矩/性质 + 直觉 + 易错.
- 每个定理 / 性质: 假设 + 结论 + 证明思路 (3–6 步) + 用法 / 识别信号 + 反例 / 易错.
- 同一知识对象 (分布 / 定理 / 过程) 在 Part 内多处出现时, 第一次出现处写全; 后续位置只写 `见 §1 Dx`, 不重复结论 (证明可留在 T 条目).
- 不写技巧节: 技巧 / 完整例题全部归题解文档; 定理的「用法」行可指向 A 编号.
- 必背表: 只列考试要写的式子; 不抄整段证明.
- 与 past paper 的对应: 只写题号 + 考点, 不写完整解答.
- 末尾 coverage 附录: 源章节 / 编号 → 本文小节.
```

**MATH 额外**:
- 证明思路必须能复现; 不能只写「用全期望」.
- 常见二级结论若在 notes 出现, 标来源; 若为拓展, 标 `[拓展]`.

**COMP 额外**:
- 算法: 输入 / 输出 / 步骤或伪代码 / 复杂度 / 正确性要点 / 边界.
- 架构: 组件 / 数据流 / 关键路径 / 权衡.
- 定义: 术语英文全称 + 课程用语.

---

## 5. 题解思路文档 prompt (S)

```text
[文档要求]
- 只覆盖 exam_scope 内章节 / 题目; 范围外题不写正文, 只在附录标 "[范围外]".
- 按技巧 / 题型组织, 不按题号流水账.
- 每个 A{k} = 一个技巧: 识别信号 / 技巧要点 / 做法 / 完整例题 (题目原文 + 中文翻译 + 完整解析) / 变体 / 易错 / 关联.
- 完整例题必须自足: 不能只写一句话例子或 "见 PP..."; 结果用 \boxed{}.
- 同一技巧只详写一个完整例题; 其余全部进 "变体" 列表.
- 每个 P{k}: 定理陈述 / 证明思路 / 关键步骤 / 考法.
- 附录必须逐题登记所有范围内源题:
  | 来源 | 题号 | 主题 | archetype | 备注 |
- 附录另附技巧覆盖表: 技巧 → A → 完整例题.
- 不允许 orphan: 每道范围内 Tut / HW / slides 例 / Test / Quiz 题必须出现一次.
- 若某题在别的 Part 更合适, 在附录标 cross-ref, 不重复全文.
```

---

## 6. 冲刺文档 prompt (SP)

```text
[角色]
你是 {CODE} 的 30 分钟冲刺作者. 只写:
final-review/00 考前 30 分钟冲刺.md

[只读]
- 全部 Part 知识点 (Dn/Tn 编号与内容以它们为准; 本课为 4 份)
- 不读 PP / 题解 / cheatsheet; 不引入新结论

[文档要求]
- 逐条覆盖 exam_scope 内全部 D{n} / T{n}; 缺一条即失败.
- 每条 1–2 行: 编号 + 名称 + 一句话结论 / 公式 + 条件 / 易错.
- 不写证明; 不写完整例题; 例题只写「见题解 A{k}」.
- ★ 标高频, ⚠ 标易错; 开头给 30 min 时间盒 (各章分钟数).
- 结尾: 易错 20 条 + 进考场前 60 秒.
- 附录: 按 Part 列 D/T 计数, 合计必须与 4 份知识点一致.

[返回]
1. 各 Part 的 D/T 计数与本文覆盖计数
2. 缺失 / 存疑条目
3. 时间盒合计 (应 = 30 min)
```

---

## 7. Past paper prompt (P)

```text
[文档要求]
- 每份卷开头: 考试日期 / 时长 / 题数 / 分值 / 闭卷或开卷 / 计算器 / exam_scope.
- 范围内题:
  1. 中文题目翻译 (保留记号; OCR 乱码先校正)
  2. 考点解析 (关联 Part)
  3. 分小问简略思路
  4. 完整标准英文解答 (按小问)
  5. 评分点 / 易错
- 范围外题: 保留题号 + 标 "[范围外]" + 一句考点; 不写完整解答, 除非用户明确要全卷.
- 简答题: 中文简答 + English short answer + 全部可接受变体.
- 卷末: 考点统计表; 范围外题单列.
- 有官方解: 对照, 标差异; 无官方解: 标 "独立解答, 非官方".
- 不把中文思路塞进英文解答; 英文解答要能直接作为答卷.
```

**数学题英文解答标准**:
- 证明: `Proof.` + 逻辑链; 引用定理写全名.
- 计算: 写出积分 / 求和 / 条件期望 / 方程; 不只给答案.
- 求分布: 写 support + PMF / PDF / CDF.
- 最终答案用 `\boxed{}` 或明确 "Therefore ...".

---

## 8. Reviewer prompt

```text
[角色]
你是独立 reviewer. 你不编辑文件, 只找错.
不要相信文档; 以原始 PDF 为准, 独立重算 / 重证.

[只读]
- 源文件: {source list}
- 待审文档: {doc_path}
- 检查清单: references/review-checklist.md

[任务]
1. 覆盖审计: 源材料 / 题目是否全部出现; 计数是否一致.
2. 正确性: 逐条检查定义 / 定理 / 公式; 对关键题独立重解.
3. 语言 / 格式: 中文, 英文解答, LaTeX, 链接, 文件名.
4. 输出 issue 表: | severity | file | location | issue | evidence | fix | status |
5. 给出 verdict: pass / pass-with-S2 / fail (S1).

[禁止]
- 不改文件.
- 不只做 "看起来没问题" 的泛泛评价; 每条 issue 要有 evidence.
```

---

## 9. Coverage 表规范

每份文档末尾:

```markdown
## 附录: 覆盖对照

| source | item | doc section | status |
|---|---|---|---|
| Lec notes Ch2 §2.3 | Def 2.3.1 | §1 D3 | covered |
| Tut04 Q2 | 逆变换采样 | A4 | covered |
| Test01 Q3 | 奇偶递推 | A7 | cross-ref Part01 |
```

`status`:

- `covered`: 本文有对应内容.
- `cross-ref`: 主要解法在别的 Part; 本文只索引.
- `range-out`: 不在 exam_scope; 只登记, 不写正文.
- `missing`: 未覆盖; 必须说明原因.
- `n/a`: 该源不适用于本 Part (如纯定义).

**拒绝接收**: coverage 表有 `missing` 且没有原因; 或源题总数与 inventory 不一致.

---

## 10. 返回格式

生成 subagent 完成后, 用以下结构返回 (不要贴全文):

```markdown
## Output
- path: ...
- lines: ...

## Coverage
| source | item | doc section | status |
...

## Counts
- definitions: ...
- theorems/properties: ...
- techniques: ...
- sprint coverage: {D covered}/{D total} + {T covered}/{T total}
- source problems: ...
- past paper subquestions: ...

## Open questions / risks
- ...

## Self-check
- [ ] all required items covered
- [ ] no fabricated content
- [ ] no source files changed
```

Lead 根据 coverage 与 counts 决定接收 / 发回.

---

## 11. 重试与拆分

| 情况 | 处理 |
|---|---|
| subagent 超时 / 失败 | 重试一次, 缩小范围 (只写一节 / 只写半份) |
| coverage 有 missing | 发回补写 missing 项; 不重写全文 |
| 单份文档过长 | 拆 `Part0kA` / `Part0kB`, 或把附录拆到单独文件? 默认拆 Part, 不拆附录 |
| 原文 OCR 不可读 | 渲染页面 / 换源; 仍不可读则标 `未覆盖` + 99 gap |
| 与既有讲义冲突 | 以原始 PDF 为准; 在 99 记录冲突 |

---

## 12. 交叉一致性

- Part 编号, 标题, 源题 ID 在三类文档中一致.
- 知识点文档的编号 (`Def 2.1.1`) 与题解文档引用一致.
- PP 文档的「关联 Part」必须存在.
- 00 的文件地图必须覆盖全部 Part / PP / 99.
- 术语首次出现标注英文; 同一文件内后续可只用中文.

---

## 13. MATH3603 示例 prompt (K1)

```text
你是 MATH3603 final-review 的 Part01 知识点作者. 只写:
final-review/Part01 Ch01 概率论基础 知识点.md

考试范围: Ch1–Ch4; Ch5 Poisson 不在范围. 本 Part 只写 Ch1.

只读:
- Lec/Lec01 probability theory lecture notes.pdf (Ch1, 印刷页 6–20 / PDF 7–21)
- Lec/Lec01 probability theory lecture notes Ch01 讲义.md (交叉核对)
- cheatsheet.md (Ch1 部分, 交叉核对)
- 题集/题集01 ch01 foundations.md (只作覆盖对照)

必须覆盖:
- 样本空间, 事件, 概率公理, 概率空间
- 条件概率, 乘法法则, 全概率, Bayes
- 两事件独立, 相互独立, 补集封闭, 两两独立 vs 相互独立
- Boole 不等式, 容斥, 计数 / 古典概型
- 不写技巧节; 技巧与完整例题归题解 (S1), 本文只在「用法」行给指针
- 本章全部 Def / Prop / Thm / Ex 编号

返回: coverage 表 + 计数 + open questions.
```

---

## 14. 常见错误

- 把「题解思路」写成完整解答流水账 → 应按 archetype 归类.
- 知识点写技巧节, 或技巧条目只有一句话例子 → 技巧应进题解, 每条配完整题目 + 解析.
- 把 past paper 的中文思路写进英文解答 → 英文解答必须独立成篇.
- 只覆盖大定理, 漏掉证明中用到的引理 / 性质 → coverage 表要按编号逐条.
- 冲刺漏 D/T, 或把冲刺写成第二份知识点 / 带证明 → 逐条压缩成 1–2 行, 缺条即 S1.
- 只写「同上」「略」→ 必须给可复现步骤或明确 cross-ref.
- 把 `\|` 当范数 → 改用 `\lVert`.

---

## 15. Todo 导出 (生成后)

- Lead 在所有文档 + 99 完成后, 读 `inbox/catalog/{CODE}-*.md`.
- 写 `{工作区}/inbox/{CODE} final-review todo.md`; 复用 `Final` / `Final-KP` / `Final-HW` / `Final-PS` 的 `@id`.
- **逐个文件**: 每个 final-review 文件一条 `Final-FR-*`; 顺序 `00` → 各 Part 知识点/题解 → 跨章 → PP → `99`.
- 在对话给 `MyTodo` 壳 + `## 变更` 行; 提醒用户粘贴 → 同意并执行 → 再导出更新快照.
- 用户明确要求同步本地 todo 时, 才在 `HKU courses todo.md` 的 `#### Exams` 加 `Final-FR`; 不改完成态.
- 完整格式见 [todo-export.md](todo-export.md).
