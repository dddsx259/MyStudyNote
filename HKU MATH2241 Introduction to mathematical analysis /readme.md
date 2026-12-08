# MATH2241 Introduction to Mathematical Analysis

> 最后更新: 2026-12-01 — 结构参考: 课内 `docs/文件结构参考.md` + 工作区根总览 (Assignment06 解答入库)

## 结构规范

- 本课: [`docs/文件结构参考.md`](docs/文件结构参考.md)
- 五门总览 (协作): [`../文件结构参考.md`](../文件结构参考.md)

## 目录结构

| 路径 | 用途 |
|---|---|
| `Lec/` | lecture / syllabus / slides |
| `Lec/textbook/` | Optional 参考书 (独立编号) |
| `assignment/` | 计分作业 HW |
| `exercise/` | 选做/补充练习 |
| `docs/.sync-cache.json` | Agent 同步缓存 |
| `docs/` | cache / 结构参考 / 官网 HTML·webarchive |
| `docs/archives/previous/` | 往年讲义, tutorial, 试卷 (不与本学期混用) |
| `课程信息.md` | 全课唯一课程信息 (课程根) |
| `Lec/` (同目录讲义) | 中文讲义 |
| `assignment/` (同目录笔记) | 作业题目理解、解答 |
| `exercise/` (同目录笔记) | 练习题目理解 |
| `cheatsheet.md` | 词条/公式/定理速查 |
| `index.md` | AI md 跳转索引 |
| `readme.md` | 本文件 |

(`tut/` / `lab/` / `test&quiz/` 等有文件时再创建.)

## 产出索引

| 文件 | 原始材料 | 说明 |
|---|---|---|
| `课程信息.md` | syllabus + 参考书入库记录 | 课程信息、评分、进度 |
| `Lec/Lec02 chapter1 real numbers 讲义.md` | `Lec/Lec02 chapter1 real numbers.pdf` | 第 1 章实数 |
| `Lec/Lec05 chapter2 sequences part1 讲义.md` | `Lec/Lec05 chapter2 sequences part1.pdf` | 第 2 章序列 Part1 |
| `Lec/Lec06 chapter2 sequences part2 讲义.md` | `Lec/Lec06 chapter2 sequences part2.pdf` | 第 2 章序列 Part2 (子列/BW/Cauchy) |
| `Lec/Lec07 chapter2 sequences part3 讲义.md` | `Lec/Lec07 chapter2 sequences part3.pdf` | 第 2 章序列 Part3 (级数) |
| `tut/Tut01 总结.md` | `tut/Tut01.pdf` (+ sol) | Tutorial 1 |
| `tut/Tut02 总结.md` | `tut/Tut02.pdf` (+ sol) | Tutorial 2 (序列极限) |
| `assignment/Assignment01 dedekind cuts 题目理解.md` | `assignment/Assignment01 dedekind cuts.pdf` | Assignment 1 (Dedekind) |
| `assignment/Assignment01 dedekind cuts 解答.md` | 同上 | 证明提纲 |
| `assignment/Assignment01 official solution.pdf` | (官方) | Assignment 1 官方解答 (扫描) |
| `assignment/Assignment02 题目理解.md` | `assignment/Assignment02.pdf` | Assignment 2 (due 09-28) |
| `assignment/Assignment02 解答.md` | 同上 | 完整解答 |
| `assignment/Assignment03 题目理解.md` | `assignment/Assignment03.pdf` | Assignment 3 (due 10-05) |
| `assignment/Assignment03 解答.md` | 同上 | 完整解答 |
| `assignment/Assignment06 题目理解.md` | `assignment/Assignment06.pdf` | Assignment 6 (due 12-01 22:00; Taylor 级数 + $L^n$ 范数) |
| `assignment/Assignment06 解答.md` | 同上 | 完整中英对照解答 (Q1a–c, Q2, 多解) |
| `assignment/Assignment03-Dai Yuxuan-3036292116.pdf` | (提交稿) | Assignment 3 已交 |
| `exercise/Exercise01 extra bartle 题目理解.md` | `exercise/Exercise01 extra bartle.pdf` | Bartle 建议题 |
| `exam-review/Review02 往年试卷考点分析.md` | `docs/archives/previous/test&quiz/` | Test 1 范围内的往年题 |
| `exam-review/Review03 Test01 2025 解答.md` | `Test01 2025.pdf` 第 11 页 | 2025 Test 1 自写解答 (无官方 sol) |
| `exam-review/Review04 Sample Test01 解答.md` | `Sample Test01.pdf` | Sample Test 1 自写解答 |
| `exam-review/Review05 Test01 2020-10-09 解答.md` | `Test01 2020-10-09.pdf` | 2020-10-09 Test 1 自写解答 |
| `题集/题集04 ch04 differentiation.md` | Bartle §6.1–6.2 + Test1 Q | 微分练习题 (新建) |
| `Lec/handout/Handout01–09 …` | `老师手写章讲义 Ch1–Ch5` | **仅归位**, handwritten_handout, 不生成 AI 讲义 |
| `exercise/Exercise04–09 … bartle sec{2,3,4,5,6,9} solutions.pdf` | `Bartle extra exercises 分节解` | 题集补充来源 (选做) |
| `test&quiz/Test03 Test1 version A/B.pdf (+ A sol)` | `2026 Fall Test 1` | 仅归档, 不自动列备考 |

## 使用说明

- 原始 PDF 勿删; 新文件命名 `{Category}{NN}-{stem}-{类型}.md`
- Assignment / Exercise / Quiz 分目录, 文件名含类型前缀
- 文件夹名末尾有空格 (`...analysis `)

## 备注

- `Lec04 chapter1 real numbers 2026.pdf` 与 `Lec02 chapter1 real numbers.pdf` 高度重叠 → cache 标 duplicate
- `Lec03 slides chapter1 sept1.pdf` 为图像型 Sept 1 课件, 文本无法提取
- `Lec/textbook/Textbook01 bartle …` / `Textbook02 ross …` → `optional_textbook`, 默认不出讲义; **不占**课件序号
- `Assignment01-Dai Yuxuan-3036292116.pdf` → 已提交稿, 不出新讲义
| `tut/Tut03 总结.md` | `tut/Tut03.pdf` (+ sol) | Tutorial 3 |
| `tut/Tut04 总结.md` | `tut/Tut04.pdf` | Tutorial 4 (级数) |
| `tut/Tut04 解答.md` | 同上 | 自写完整解答 (官方 sol 未入库) |
| `exercise/Exercise02 review1 worksheet 题目理解.md` | `exercise/Exercise02 review1 worksheet.pdf` | Review Session 1 (10-05) |
| `exercise/Exercise02 review1 worksheet sol.pdf` | (官方) | Review1 worksheet 官方解答 |
| `exam-review/Review01 slides 总结.md` | `exam-review/Review01 slides.pdf` | STA Review Session 1 slides |
| `exam-review/Summary01 test1 key points 总结.md` | `exam-review/Summary01 test1 key points.pdf` | Test1 官方考点清单 |
| `test&quiz/Test01 practice 解答.md` | `test&quiz/Test01 practice sol.pdf` | Practice 官方解答 |
| `Lec/Lec08 chapter3 limits of functions part1 讲义.md` | typed `… part1.pdf` + slides `… part1 slides.pdf` | Ch3 函数极限 Part1 (Test1 后) |
| `Lec/Lec09 chapter3 limits of functions part2 讲义.md` | `Lec/Lec09 … part2.pdf` | Ch3 Continuity Part2 |

| `Lec/Lec11 chapter5 integration 讲义.md` | `Lec/Lec11 chapter5 integration.pdf` | Chapter 5 Integration |
| `exam-review/Review06 Test2 revision slides 总结.md` | `exam-review/Review06 Test2 revision slides.pdf` | Test2 Review Session 2 |
| `exercise/Exercise03 review2 worksheet 解答.md` | `exercise/Exercise03 review2 worksheet.pdf` (+sol) | Review2 worksheet |
| `test&quiz/Test02 2026 sample 解答.md` | `Test02 2026 sample.pdf` (+sol) | **今年** Sample |
| `test&quiz/Test02 材料说明.md` | — | 今年 vs PP 命名表 |
| `test&quiz/Test02 PP *.pdf` | 自 archives 复制 | **往年** PP (见材料说明) |
| `exam-review/Review07 Test2 PP 范围内详解.md` | 各 `Test02 PP` | 可做题一览 + 中文题解/考点 |
| `tut/Tut08 总结.md` | `tut/Tut08.pdf` + `Tut08 sol.pdf` | Tutorial 8 (官方 sol 2026-11-18) |
