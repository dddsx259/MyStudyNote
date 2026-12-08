# MATH3603 Probability Theory

> 最后更新: 2026-11-20 — 扫描: 新增讲义/题集/解答 (见下表)

## 目录结构

| 路径 | 用途 |
|---|---|
| `Lec/` | lecture notes + 同目录 AI 讲义/目录索引 |
| `Lec/handout/` | 课堂手写 handout (**不** AI 提取) |
| `tut/` | Tutorial 题面 / 官方解答 / 总结 |
| `assignment/` | Homework 题面 / 题目理解 / 解答提示 |
| `test&quiz/` | Quiz/Test 备考笔记 |
| `docs/` | cache / 结构参考 / 官网 HTML·webarchive |
| `docs/archives/previous/` | **本课往年资料的唯一文件夹** (HW 题面+解答 / Tut sol / Test / 旧笔记) |
| `课程信息.md` | 全课唯一课程信息 |
| `cheatsheet.md` | 词条速查 |
| `index.md` | AI md 跳转索引 |
| `readme.md` | 本文件 |

## 产出索引

| 文件 | 原始材料 | 说明 |
|---|---|---|
| `课程信息.md` | lecture notes | 课程信息与评分 |
| `Lec/Lec01 probability theory lecture notes 目录索引.md` | lecture notes | 全 notes 目录 |
| `Lec/Lec01 … Ch01 讲义.md` | lecture notes Ch.1 | Ch.1 讲义 |
| `Lec/Lec02 … Ch02 讲义.md` | lecture notes Ch.2 (p.21–43) | **全量**: Def 2.1.1–2.8.6, Prop 2.1.7–2.7.4, Thm 2.6.8–2.8.7, Ex 2.1.3–2.7.7 逐条 + 证明 (含 Thm 2.6.8 卷积证明的配平方/高斯积分 6 步展开、Thm 2.7.3 的符号化表述与 agree/equal 辨析) + Chapter 2 Summary + 配套练习 |
| `Lec/Lec03 … Ch03 讲义.md` | lecture notes Ch.3 (p.44–56) | **全量**: Def 3.1.1–3.3.3, Prop 3.1.2–3.5.2, Thm 3.2.6, Ex 3.1.3–3.5.6 + Rem 3.5.5 + 最佳奖品 + Jacobian + Chapter 3 Summary + 配套练习 |
| `Lec/Lec04 … Ch04 讲义.md` | lecture notes Ch.4 (PDF p.58–86) | **全量重写**: Def 4.1.1–4.10.1, Prop 4.3.3–4.11.1, Thm 4.2.4–4.12.1, Cor 4.12.2, Rem 4.6.8/4.8.2, Ex 4.1.4–4.10.6 逐条 + 证明 (C-K、常返判据、类性质、Pólya、遍历定理骨架+耦合、赌徒破产解、基本矩阵、命中概率、分支过程矩与灭绝分类、PGF 阶乘矩/复合和、返回生成函数); 含 §4.13 方法总结与 §4.14 误区 |
| `Lec/Lec05 … Ch05 讲义.md` | lecture notes Ch.5 (PDF p.87–104) | **全量重写**: Def 5.1.1–5.7.6, Prop 5.1.3–5.7.5, Thm 5.2.6–5.7.7, Cor 5.7.4, Rem 5.1.5/5.6.5, Ex 5.4.2/5.7.8 逐条 + 证明 (两定义等价含 ODE/Laplace、联合密度法证间隔 i.i.d.、Gamma 三种证法、稀疏/叠加、Poisson 化 coupon 与恰一次类型、达标竞赛、条件次序统计量、NHPP 时变稀疏/叠加/受控构造/多类型); 另含时间变换等拓展 |
| `tut/Tut01 总结.md` | Tutorial 1 | 题意摘要 |
| `tut/Tut02 总结.md` | Tutorial 2 | 条件概率 / 经典悖论 |
| `tut/Tut03 总结.md` | Tutorial 3 | 二项 / 负二项 / coupon / 无记忆 |
| `tut/Tut04 总结.md` | Tutorial 4 | 混合密度 / 矩 / 逆变换; **已有官方 sol** |
| `tut/Tut05 总结.md` | `tut/Tut05.pdf` | 联合质量 / max·min / 变换; **已有官方 sol** |
| `tut/Tut06 总结.md` | `tut/Tut06.pdf` | 帽子配对 / 样本均值 / 可加性 |
| `assignment/Homework01 题目理解.md` | HW1 | 题意 |
| `assignment/Homework01 解答.md` | HW1 | 完整解答 (+ 链至官方 sol) |
| `assignment/Homework02 题目理解.md` | HW2 | 题意 (due 10-08) |
| `assignment/Homework02 解答.md` | HW2 | 完整解答 |
| `assignment/Homework03 题目理解.md` | HW3 | 题意 (due 11-03) |
| `assignment/Homework03 解答.md` | HW3 | 完整解答 (中英对照) |
| `assignment/Homework04 题目理解.md` | HW4 | 题意 (due 11-20; 源 PDF `Homework04.pdf`) |
| `assignment/Homework04 解答.md` | HW4 | 完整解答 (中英对照, English=可交) |
| `assignment/Homework03-Dai Yuxuan-3036292116.pdf` | HW3 | 手写提交稿 (5 页 iOS 扫描: p1 题面 + p2–5 手写解答); 2026-11-03 归档, 不生成讲义 |
| `tut/Tut07 总结.md` | Tutorial 7 | 条件期望 / Poisson 和 / 停时币; **已有官方 outline sol** |
| `tut/Tut08 总结.md` | Tutorial 8 | 全方差 / 随机和 / Unif 首降 / coupon; **已有官方 sol** |
| `tut/Tut09 总结.md` | Tutorial 9 | 有限马氏链常返 / 类划分 / DNA (尚无 sol) |
| `assignment/Homework01-Dai Yuxuan-3036292116.pdf` | HW1 | 已提交稿 (不生成讲义) |
| `assignment/Homework02-Dai Yuxuan-3036292116.pdf` | HW2 | 已提交稿 (不生成讲义) |
| `exam-review/Review01 Quiz1 Ch1-2.5 考前复习.md` | lecture notes Ch1 + §2.1–2.5 | Quiz1 知识点全整理 |
| `exam-review/Review02 往年试卷考点分析.md` | 往年 Test1 两套 + Test2 | **Quiz1** 时代对标 (整份 Test2 当时标不考) |
| `exam-review/定义定理摘录.md` (+ `.pdf`) | Ch1–§2.5 速查 | 用户自用定义/定理摘录; PDF 由 md 导出 |
| `test&quiz/Quiz01 备考 往年Test01.md` | 往年 Test1 | Quiz1 对标解答 + 刷题顺序 |
| `test&quiz/Quiz02 备考 往年Test02.md` | 往年 Test2 两套 + Test1-with-sol 相关题 | Quiz2 scope 标注 + 刷题顺序 |
| `test&quiz/Quiz02 范围内往年真题 题目考点解答.md` | 范围内 7 题 | **题目 + 考点 + 解答** 合一 |
| `test&quiz/Quiz02 往年Test02 解答.md` | 同上 | 分卷解答草稿 (Markov 跳过) |
| `docs/archives/previous/readme.md` | 往年解压文件 | 往年材料索引 |
| `Lec/handout/Handout02 in class notes 2 random variables.pdf` | `课堂手写 2` | 仅归位 (handwritten, 不生成讲义) |
| `Lec/handout/Handout03 in class notes 3 conditional distributions.pdf` | `课堂手写 3` | 仅归位 (handwritten) |
| `Lec/handout/Handout04 notes 4 markov chains.pdf` | `手写 Notes 4` | Markov 链手写稿 (仅归位) |
| `tut/Tut10 总结.md` | `tut/Tut10.pdf (+ Tut10 sol.pdf)` | Tutorial 10 (2026-11-17) |
| `tut/Tut11 总结.md` | `tut/Tut11.pdf` | Tutorial 11 (2026-11-24; 页眉误写 Tut10) |
| `assignment/Homework05 题目理解.md` | `assignment/Homework05.pdf` | HW5 题意 (due 2026-12-03) |
| `assignment/Homework05 解答.md` | `assignment/Homework05.pdf` | HW5 完整解答 (中英对照) |

## 使用说明

- 复习优先看 `Lec/* 讲义.md` 与 `cheatsheet.md`
- **Quiz1**: 知识点看 `exam-review/Review01`; 刷题顺序看 `exam-review/Review02 往年试卷考点分析.md`; 先做 `docs/archives/previous/test&quiz/Test01.pdf`
- **Quiz2**: 优先读 `test&quiz/Quiz02 范围内往年真题 题目考点解答.md` (7 道范围内真题); 对标表见 `Quiz02 备考 往年Test02.md`; Markov 题跳过
- **编号约定**: `Lec02/Lec03` 讲义与 `cheatsheet.md` 一律沿用教材原编号 (`Def 2.1.6` / `Prop 2.1.7` / `Thm 2.8.7` / `Ex 2.7.5`), 三处可互相检索; 教材无编号的整理项标 `(自拟)`
- AI md 与源 PDF 同目录; **无** `notes/` 文件夹; 往年材料**不**混入本学期 `tut/`/`assignment/`
