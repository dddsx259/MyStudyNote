# MATH3603 金标准示例

本文件是 `final-review` 的首个 worked example. 用于:

- dry-run 时对比 Part 划分与文件树;
- pilot 时验证模板;
- 后续课程复用命名, 分工, 验收计数.

---

## 1. 课程画像

| 项目 | 内容 |
|---|---|
| 课程 | MATH3603 Probability Theory |
| 类型 | MATH (proof + computation) |
| Final | 2026-12-08 Tue 18:30–21:00, Library Ext Rm 8/9, 闭卷, approved calculator |
| 权重 | Final 50% (Scheme 1) / 90% (Scheme 2) |
| **Final 范围** | **Ch1–Ch4**; Ch5 Poisson Processes **不在本次 final 范围** |
| 主源 | `Lec/Lec01 probability theory lecture notes.pdf` (105 页) + Ch01–Ch04 讲义; Ch05 讲义存在但不生成 |
| 题源 | Tut01–11, HW1–05, Test01/02, Quiz, 4 份 past finals |
| 既有总结 | `cheatsheet.md`, `题集/题集01–04`, `exam-review/Review01–02`, `定义定理摘录.md`, `good idea.md` |

---

## 2. 源材料盘点

| 类别 | 文件 | 用途 |
|---|---|---|
| Lec notes | `Lec/Lec01 probability theory lecture notes.pdf` | 主源 (Ch1–Ch4; Ch5 范围外) |
| 讲义 | `Lec/Lec01 … Ch01 讲义.md` … `Lec/Lec04 … Ch04 讲义.md` | 交叉核对 / 证明细节 |
| 目录 | `Lec/Lec01 … 目录索引.md` | 章节页码; 以 PDF 实际页码为准 |
| handout | `Lec/handout/*.pdf` | 手写 / 扫描; OCR 噪声大, 仅交叉核对 |
| Tut | `tut/Tut01–11.pdf` + `Tut01–11 sol.pdf` | 题源 |
| HW | `assignment/Homework01–05.pdf`; official sol 1–4 | 题源; HW5 无官方解 |
| Test/Quiz | `docs/archives/previous/test&quiz/Test01.pdf`, `Test01 with solution.pdf`, `Test02 with solution.pdf`, `Test02.heic` | 题源; HEIC 用既有 `Quiz02 范围内往年真题 题目考点解答.md` 交叉核对 |
| Past finals | `exam-review/exambase_158694.pdf`, `163277`, `164537`, `165797` | PP 文档 |
| 既有 | `cheatsheet.md`, `题集/`, `Review01/02`, `定义定理摘录.md`, `good idea.md` | 交叉核对, 不替代源 PDF |

**注意**:
- **Final 只覆盖 Ch1–Ch4**; Ch5 的讲义 / 题集 / past paper 题不作为必做内容.
- **页码注**: 既有 `目录索引` 写 Ch1 p.6–25, 但 PDF 印刷页 21 已进入 Ch2; 以 PDF 实际页为准 (Ch1 约印刷页 6–20 / 物理 PDF 7–21), 在 00 与 Part01 注明.
- **编号注**: PDF / cheatsheet 用 §1.2 条件概率 / §1.3 独立性; 既有 Ch01 讲义标题写成 §1.3 / §1.4, 以 PDF / cheatsheet 原编号为准.
- 4 份 finals 只有题面, 无官方解; 解析标「独立解答, 非官方」.
- 手写 handout 不作为主源; 若某考点仅在 handout 出现, 在 99 标 gap.
- 2019 PDF 为 ClearScan, 2021–2023 为 Tesseract OCR; 符号可能乱码, 需渲染页面校正.

---

## 3. Part map

| Part | 源单元 | 知识点主源 | 题目主源 |
|---|---|---|---|
| Part01 | Ch1 Foundations | Lec notes Ch1 + Ch01 讲义 | Tut01–02; HW1; Test01 Q1; Test01-with-sol Q3; Ch1 slides 例 |
| Part02 | Ch2 RVs / Distributions / Limit Theorems | Ch02 讲义 | Tut03–06; HW2; HW3 Q1–Q3; Test01 Q2–Q3; Test01-with-sol Q1/Q6; Quiz1; Ch2 slides 例 |
| Part03 | Ch3 Conditional / Transformations | Ch03 讲义 | Tut07–08; HW3 Q4–Q5; HW4 Q1; Test01-with-sol Q4–Q5; Test02 Q2; Test02.heic Q1/Q3; Quiz2; Ch3 slides 例 |
| Part04 | Ch4 Markov Chains | Ch04 讲义 | Tut09–11; HW4 Q2–Q7; HW5; Test02 Q1; Ch4 slides 例 |
| Part05 | 跨章 | K01–K04 汇总 | 全部 Part 的 archetype 与 PP 考点表 |

**Ch5 Poisson Processes 不在 final 范围**: 不生成 Part05 Ch5 知识点 / 题解. Past paper 中的 Ch5 题在 PP 文档标 `[范围外]`, 只给题号 + 一句考点; 若用户明确要全卷详解再补. 跨章题按主要考点归入一个 Part, 在另一个 Part 的索引中 cross-ref, 不重复全文. 精确到小问的映射由盘点结果写入各题解文档附录.

---

## 4. Past finals

| PP | 源 PDF | 日期 | 题数 |
|---|---|---|---|
| PP01 | `exam-review/exambase_158694.pdf` | 2019-12-09 | 5 |
| PP02 | `exam-review/exambase_163277.pdf` | 2021-12-09 | 8 |
| PP03 | `exam-review/exambase_164537.pdf` | 2022-12-15 | 9 |
| PP04 | `exam-review/exambase_165797.pdf` | 2023-12-11 | 7 |

合计 29 题. **Final 只考 Ch1–Ch4**; 逐题盘点后, 属于 Ch5 的题标 `[范围外]` (只给题号 + 一句考点, 不写完整解答, 除非用户要求全卷). PP 文档仍保留全卷题号, 以保持原卷结构; 范围内题必须四段齐全.

---

## 5. 金标准文件树 (16 份, Ch1–Ch4)

```text
HKU MATH3603 Probability theory/final-review/
├── 00 总览与复习路线.md
├── 00 考前 30 分钟冲刺.md
├── Part01 Ch01 概率论基础 知识点.md
├── Part02 Ch02 随机变量、分布与极限定理 知识点.md
├── Part03 Ch03 条件分布、条件期望与变换 知识点.md
├── Part04 Ch04 离散时间马尔可夫链 知识点.md
├── Part01 Ch01 概率论基础 题解思路.md
├── Part02 Ch02 随机变量、分布与极限定理 题解思路.md
├── Part03 Ch03 条件分布、条件期望与变换 题解思路.md
├── Part04 Ch04 离散时间马尔可夫链 题解思路.md
├── Part05 跨章综合技巧与二级结论.md
├── PP01 2019-12-09 Final 中文解析.md
├── PP02 2021-12-09 Final 中文解析.md
├── PP03 2022-12-15 Final 中文解析.md
├── PP04 2023-12-11 Final 中文解析.md
└── 99 复查报告.md
```

计数: 1 + 1 + 4 + 4 + 1 + 4 + 1 = 16. **不生成 Ch5 Poisson 的 Part.**

---

## 6. Subagent 分工

| Subagent | 产出 | 依赖 |
|---|---|---|
| K1–K4 | Part01–04 知识点 | 盘点完成 |
| P1–P4 | PP01–04 中文解析 | 盘点完成; 可与 K 并行 |
| S1–S4 | Part01–04 题解思路 | 对应 K 文档 |
| S5 | Part05 跨章综合 | K01–K04 + PP 考点表 |
| SP1 | `00 考前 30 分钟冲刺` | K01–K04 全部完成 |
| R1 | 复查 K01–K02 | K 完成 |
| R2 | 复查 K03–K04 + Part05 跨章 | K/S 完成 |
| R3 | 复查 S01–S05 | S 完成 |
| R4 | 复查 PP01–PP04, 逐题重解范围内题 | PP 完成 |
| Lead | 00, 99, 最终修复 | 全部完成 |

---

## 7. 验收计数

| 项目 | 目标 |
|---|---|
| 文档数 | 16 |
| 知识点文档 | 4 (Ch1–Ch4) |
| 冲刺文档 | 1; 65 D + 87 T 逐条覆盖; 时间盒 30 min |
| 题解思路文档 | 4 (Ch1–Ch4) |
| 技巧条目 | 每个 A 条目有完整例题 (题目 + 解析); 技巧覆盖表齐全 |
| 知识点整合 | 同一对象只在第一次 `D` 条目写全 (如 Part02 的 D4–D14 分布卡); 后续 `T` 只 cross-ref, 不重复矩 / 无记忆性 |
| 跨章文档 | 1 |
| Past paper 文档 | 4 |
| Past paper 题数 | 29 (5 + 8 + 9 + 7); Ch5 题标 `[范围外]` |
| 范围内 PP 题 | 四段齐全; 0 缺 |
| Tut 题 | 01–11 全部进入题解附录; Ch5 相关题标 `范围外` |
| HW 题 | 01–05 全部进入题解附录; Ch5 相关题标 `范围外` |
| Slides 例 | 以 Ch01–Ch04 讲义的 Example / 例 编号为清单 |
| Test / Quiz | 全部进入对应 Part 题解附录; Ch5 题标 `范围外` |
| 未解决 S1 | 0 |
| 源文件改动 | 0 |

**验收抽查**:
- 3 条知识点 (随机抽 Ch1 / Ch3 / Ch4) 对照 notes.
- 3 道 PP 小问 (随机抽 PP01 / PP03 / PP04 的范围内题) 独立重解.
- 00 链接全部可达; 范围外题清单完整.
- `git status` 只多 `final-review/` 与可选根入口.

---

## 8. Pilot 指令

在全量生成前, 只生成:

1. `final-review/Part01 Ch01 概率论基础 知识点.md`
2. `final-review/PP01 2019-12-09 Final 中文解析.md` 的 Q1 (只做 Q1, 标 pilot)

Pilot 检查:

- [ ] 知识点: 定义 / 定理 / 性质齐全; 无技巧节; 有原文编号; 有证明思路; 有 coverage 附录.
- [ ] PP: 中文翻译 / 考点 / 分小问思路 / 完整英文解答齐全.
- [ ] LaTeX 正常; 无 `\|`.
- [ ] 英文解答可直接作为答卷.
- [ ] Reviewer 无 S1.

Pilot 通过后, 再按 K/P → S → 00/99 的顺序全量生成.

---

## 9. 已知风险

- 2019 / 2021–2023 OCR 符号可能错; 需渲染页面校正.
- 手写 handout 未系统提取; 若考点只在 handout, 标 gap.
- HW5 无官方解; 以既有 `Homework05 解答.md` 交叉核对, 但以题面独立推导为准.
- 4 份 finals 无官方解; reviewer 必须逐题重解.
- 时间紧 (考试 3 天内): 先出 PP + 知识点, 再出题解思路; 不因赶时间跳过复查.

---

## 10. 00 总览的特殊内容

- 考试时间 / 地点 / 闭卷 / calculator.
- **明确写: Final 只覆盖 Ch1–Ch4; Ch5 Poisson 不在范围.**
- 3 天路线: PP01–02 + Ch1–2; PP03–04 + Ch3–4; 最后 Top 必背 + 99 gap.
- 考点热度表: 只统计 Ch1–Ch4 范围内题; Ch5 题单列 `范围外`.
- Top 必背: 定义 / 定理 / 公式 / 技巧, 控制在 20–30 条.
- 覆盖矩阵: 源材料 → 文档, 汇总级别即可; 详细在各自 coverage 附录.
- 风险: OCR, handout gap, 无官方解; 范围外题不占复习时间.

---

## 11. Inbox todo (MATH3603)

复习资料完成后额外产出:

```text
My Study Notes/inbox/MATH3603 final-review todo.md
```

- 16 份 `final-review/` 文档之外的第 17 个交付 (不在 final-review 文件夹内).
- 结构: `Final` 事件 + `Final-FR` 父条 + **16 个逐文件子条** (`Final-FR-00..15`).
- 复用 catalog 中 `Final` 的 `@id(2708680a-e94f-485b-b311-f6519ccb6d3f)`; 不重复 `Final-KP` / `Final-HW` / `Final-PS`.
- 任务映射 (一个文件一条):
  - `FR-00`: `00 总览与复习路线`
  - `FR-01`: `00 考前 30 分钟冲刺`
  - `FR-02`: `Part01 Ch01 概率论基础 知识点`
  - `FR-03`: `Part01 Ch01 概率论基础 题解思路`
  - `FR-04`: `Part02 Ch02 随机变量、分布与极限定理 知识点`
  - `FR-05`: `Part02 Ch02 随机变量、分布与极限定理 题解思路`
  - `FR-06`: `Part03 Ch03 条件分布、条件期望与变换 知识点`
  - `FR-07`: `Part03 Ch03 条件分布、条件期望与变换 题解思路`
  - `FR-08`: `Part04 Ch04 离散时间马尔可夫链 知识点`
  - `FR-09`: `Part04 Ch04 离散时间马尔可夫链 题解思路`
  - `FR-10`: `Part05 跨章综合技巧与二级结论`
  - `FR-11`: `PP01 2019-12-09 中文解析`
  - `FR-12`: `PP02 2021-12-09 中文解析`
  - `FR-13`: `PP03 2022-12-15 中文解析`
  - `FR-14`: `PP04 2023-12-11 中文解析`
  - `FR-15`: `99 复查报告`
- 用户点名同步本地 todo 时, 在 `HKU courses todo.md` 的 `#### Exams` 顶部加 `Final-FR` 块; 不改完成态.

完整模板见 [todo-export.md](todo-export.md).
