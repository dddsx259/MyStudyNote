# MATH3900 Optimization for AI and Data Analytics

> 最后更新: 2026-11-20 — 扫描: 新增讲义/题集/解答 (见下表)

## 结构规范

本课使用 [`docs/文件结构参考.md`](docs/文件结构参考.md).

**Moodle 后缀**: `_handout` → 原 slides (`Lec/Lec{NN} … slides.pdf`, AI 讲义主源); `_withnotes` → 老师讲义+手写 (`Lec/Lec{NN} … withnotes.pdf`).

## 目录结构

| 路径 | 用途 |
|---|---|
| `Lec/` | slides / slides-long / withnotes (同讲共享 NN) + AI 讲义 |
| `Lec/textbook/` | Optional 大部头教材 (独立编号) |
| `tut/` | Tutorial 题面 / 官方 sol / 总结 |
| `assignment/` | 计分作业 + 题目理解 / 解答 |
| `题集/` | 按 slides 讲次的题库 |
| `docs/` | cache / 结构参考 / webarchive |
| `课程信息.md` / `cheatsheet.md` / `index.md` | 课程信息 / 速查 / 索引 |

## 产出索引

| 文件 | 原始材料 | 说明 |
|---|---|---|
| `Lec/Lec01 introduction slides 讲义.md` | `Lec01 … slides.pdf` | 导论; 对照 `… withnotes.pdf` |
| `Lec/Lec02 unconstrained slides 讲义.md` | `Lec02 … slides.pdf` | 无约束 |
| `Lec/Lec03 constrained slides 讲义.md` | `Lec03 … slides.pdf` (53p) | 约束; 分段 A–D |
| `Lec/Lec03 constrained slides 目录索引.md` | 同上 | 页码对照 |
| `assignment/Assignment02 题目理解.md` / `解答.md` | `Assignment02.pdf` | due 2026-10-20 |
| `assignment/Assignment02-Dai Yuxuan-3036292116.pdf` | 手写扫描 | 本地交稿; Gradescope 为准 |
| `assignment/Assignment03 解析.md` | `Assignment03.pdf` + `official solution.pdf` | 逐题详细中文解析 (含官方解对照 / 易错 / 变式) |
| `assignment/Assignment03 题目理解.md` / `解答.md` | `Assignment03.pdf` | **due 2026-11-11 23:59** |
| `assignment/Assignment04 题目理解.md` / `解答.md` | `Assignment04.pdf` | due 2026-12-01 23:59 |
| `题集/题集03 constrained.md` | Lec03 + Tut5–8 + HW3–4 | 约束题集 |
| `tut/Tut01`…`Tut08 总结.md` | 对应 Tut PDF | |
| `test&quiz/Test01 sol 解析.md` | `Test01 sol.pdf` | Test1 官方解答整理 |
| `exam-review/Review02 Test2 constrained 考前复习.md` | Lec03 + Tut4–8 + HW2–3 | Test2 考前复习 (二级结论 / 方法论 / 题型 / 代数 / 考场工具) |
| `exam-review/Review02 Test2 全考点手册.md` | Lec01–03 + Tut4–8 + HW2–3 | **Test2 系统手册** (定理假设+结论 / 辨析 20 组 / 12 类 playbook / 18 条代数技巧 / 公式卡 / 自测) |
| `exam-review/Review02 Test2 cheatsheet 补充清单.md` | 同上 | **A4 增补候选池** (12 问自检 / 高优先级 8 组 / 12 条判断题反击 / 空间策略) |
| `Lec/Lec04 nonsmooth slides 讲义.md` | `Lec/Lec04 nonsmooth slides.pdf` | Nonsmooth: subgradient / prox / proximal gradient |
| `Lec/Lec05 stochastic slides 讲义.md` | `Lec/Lec05 stochastic slides.pdf` (18 页) + `withnotes` 对照 | Stochastic: finite-sum / SGD / 抽样与方差 / $O(1/\sqrt K)$ / heavy ball / Nesterov / 预条件 / AdaGrad / Adam / AdamW / Muon; 结论配证明或思路 |
| `题集/题集04 nonsmooth.md` | `Lec/Lec04 nonsmooth slides.pdf + tut/Tut09/10` | 练习题 + 课件证明 (nonsmooth) |

## 使用说明

- 打开 [`index.md`](index.md) 跳转 AI 讲义
- 同讲 `slides` / `slides long` / `withnotes` **共享** `Lec{NN}`
- Boyd 在 `Lec/textbook/`, **不**占课件序号; 默认不出讲义
