# COMP3230 Principles of Operating Systems

> 最后更新: 2026-12-04 — Final 考场资料包 (`Final/`, 17 手册 + 00–04 总表) + 2021 卷解析

## 结构规范

本课以 [`docs/文件结构参考.md`](docs/文件结构参考.md) 为准; 五门总览 (协作): [`../文件结构参考.md`](../文件结构参考.md); 命名见 skill `reference-naming.md`.

## 目录结构

| 路径 | 用途 |
|---|---|
| `Lec/Lec{NN} {topic}/` | 该讲 slides + 对齐 OSTEP + 同夹讲义 (+ 可选 `code example/`) |
| `Lec/textbook/ostep/` | OSTEP 全书仓 (不进 todo) |
| `assignment/` | Problem Set / Programming Assignment |
| `tut/` | Tutorial slides + 讲义 + 总结 |
| `lab/Mini-lab/` | Mini-Lab 题面 + starter `.c` + 题目理解 |
| `lab/Mini-lab/submission/` | 已提交稿 (`lab*_3036292116.c`) |
| `题集/` | 按章节练习题 + 课件证明 |
| `docs/` | cache / 官网 HTML·webarchive / Final 生成约定 |
| `课程信息.md` | 全课唯一课程信息 (课程根) |
| `cheatsheet.md` | 词条速查 |
| `index.md` | AI md 跳转索引 |
| `readme.md` | 本文件 |

## 产出索引

| 文件 | 原始材料 | 说明 |
|---|---|---|
| `课程信息.md` | Overview + Moodle HTML | 评分 / ILO / 政策 / due |
| `Lec/Lec01 course overview/Lec01 course overview 讲义.md` | `Lec/Lec01 course overview/Lec01 course overview.pdf` | 导论 |
| `Lec/Lec02 c programming/Lec02 c programming 讲义.md` | `Lec/Lec02 c programming/Lec02 c programming.pdf` | C 预备 |
| `Lec/Lec03 introduction/Lec03 introduction 讲义.md` | `Lec/Lec03 introduction/Lec03 introduction.pdf` | OS 导论 / 架构 |
| `Lec/Lec03 introduction/OSTEP 2 introduction 讲义.md` | `Lec/Lec03 introduction/OSTEP 2 introduction.pdf` | OSTEP Ch.2 必读 |
| `Lec/Lec04 process abstraction/Lec04 process abstraction 讲义.md` | `Lec/Lec04 process abstraction/Lec04 process abstraction.pdf` | 进程 / 信号 |
| `Lec/Lec04 process abstraction/OSTEP 4 process 讲义.md` | `Lec/Lec04 process abstraction/OSTEP 4 process.pdf` | OSTEP Ch.4 |
| `Lec/Lec04 process abstraction/OSTEP 5 process api 讲义.md` | `Lec/Lec04 process abstraction/OSTEP 5 process api.pdf` | OSTEP Ch.5 |
| `Lec/Lec05 virtualize cpu/Lec05 virtualize cpu 讲义.md` | `Lec/Lec05 virtualize cpu/Lec05 virtualize cpu.pdf` | LDE / 中断 |
| `Lec/Lec05 virtualize cpu/OSTEP 6 limited direct execution 讲义.md` | `Lec/Lec05 virtualize cpu/OSTEP 6 limited direct execution.pdf` | OSTEP Ch.6 |
| `Lec/Lec06 scheduling/Lec06 scheduling 讲义.md` | `Lec/Lec06 scheduling/Lec06 scheduling.pdf` | FIFO/SJF/RR/MLFQ/… |
| `Lec/Lec06 scheduling/OSTEP 7 scheduling 讲义.md` | `Lec/Lec06 scheduling/OSTEP 7 scheduling.pdf` | OSTEP Ch.7 |
| `Lec/Lec06 scheduling/OSTEP 8 mlfq 讲义.md` | `Lec/Lec06 scheduling/OSTEP 8 mlfq.pdf` | OSTEP Ch.8 |
| `Lec/Lec06 scheduling/OSTEP 9 lottery 讲义.md` | `Lec/Lec06 scheduling/OSTEP 9 lottery.pdf` | OSTEP Ch.9 |
| `Lec/Lec07 thread concept/Lec07 thread concept 讲义.md` | `Lec/Lec07 thread concept/Lec07 thread concept.pdf` | 线程 / 竞态 |
| `Lec/Lec08 synchronization/Lec08 synchronization 讲义.md` | `Lec/Lec08 synchronization/Lec08 synchronization.pdf` | 锁 / CV / 信号量 / 生产者-消费者 / 读者-写者 |
| `Lec/Lec09 deadlock/Lec09 deadlock 讲义.md` | `Lec/Lec09 deadlock/Lec09 deadlock.pdf` | 死锁四条件 / 预防 / 避免 / 银行家 / 检测恢复 |
| `Lec/Lec07 thread concept/OSTEP 26 threads intro 讲义.md` | `Lec/Lec07 thread concept/OSTEP 26 threads intro.pdf` | OSTEP Ch.26 |
| `Lec/Lec07 thread concept/OSTEP 27 threads api 讲义.md` | `Lec/Lec07 thread concept/OSTEP 27 threads api.pdf` | OSTEP Ch.27 |
| `Lec/Lec08 synchronization/OSTEP 28 locks 讲义.md` | `Lec/Lec08 synchronization/OSTEP 28 locks.pdf` | OSTEP Ch.28 (锁硬件实现) |
| `Lec/Lec08 synchronization/OSTEP 30 condition variables 讲义.md` | `Lec/Lec08 synchronization/OSTEP 30 condition variables.pdf` | OSTEP Ch.30 (CV + join/生产者-消费者) |
| `Lec/Lec08 synchronization/OSTEP 31 semaphores 讲义.md` | `Lec/Lec08 synchronization/OSTEP 31 semaphores.pdf` | OSTEP Ch.31 (信号量 + 读者-写者/哲学家) |
| `Lec/Lec09 deadlock/OSTEP 32 common concurrency problems 讲义.md` | `Lec/Lec09 deadlock/OSTEP 32 common concurrency problems.pdf` | OSTEP Ch.32 (并发 bug 模式 + 死锁) |
| `Lec/Lec10 process address space/Lec10 process address space 讲义.md` | `Lec/Lec10 process address space/Lec10 process address space.pdf` | 地址空间 / base-bounds |
| `Lec/Lec10 process address space/OSTEP 13 address spaces 讲义.md` | `Lec/Lec10 process address space/OSTEP 13 address spaces.pdf` | OSTEP Ch.13 |
| `Lec/Lec10 process address space/OSTEP 14 memory api 讲义.md` | `Lec/Lec10 process address space/OSTEP 14 memory api.pdf` | OSTEP Ch.14 (malloc/free; Required Readings) |
| `Lec/Lec10 process address space/OSTEP 15 address translation 讲义.md` | `Lec/Lec10 process address space/OSTEP 15 address translation.pdf` | OSTEP Ch.15 |
| `Lec/Lec11 segmentation paging/Lec11 segmentation paging 讲义.md` | `Lec/Lec11 segmentation paging/Lec11 segmentation paging.pdf` | 分段 / 空闲策略 / 分页 |
| `Lec/Lec11 segmentation paging/OSTEP 16 segmentation 讲义.md` | `Lec/Lec11 segmentation paging/OSTEP 16 segmentation.pdf` | OSTEP Ch.16 |
| `Lec/Lec11 segmentation paging/OSTEP 17 free space management 讲义.md` | `Lec/Lec11 segmentation paging/OSTEP 17 free space management.pdf` | OSTEP Ch.17 (§17.1/17.3) |
| `Lec/Lec11 segmentation paging/OSTEP 18 paging 讲义.md` | `Lec/Lec11 segmentation paging/OSTEP 18 paging.pdf` | OSTEP Ch.18 |
| `Lec/Lec12 improve paging/Lec12 improve paging 讲义.md` | `Lec/Lec12 improve paging/Lec12 improve paging.pdf` | TLB / 多级页表 / 倒排 |
| `Lec/Lec12 improve paging/OSTEP 19 tlbs 讲义.md` | `Lec/Lec12 improve paging/OSTEP 19 tlbs.pdf` | OSTEP Ch.19 |
| `Lec/Lec12 improve paging/OSTEP 20 smaller tables 讲义.md` | `Lec/Lec12 improve paging/OSTEP 20 smaller tables.pdf` | OSTEP Ch.20 |
| `assignment/PS01 problem set 1 题目理解.md` | PS1 | due 2026-10-09 10:29; 6 pts |
| `assignment/PS01 problem set 1 解答.md` | PS1 | 完整解答 (中文说明 + 英文 Answer; 多解全列) |
| `assignment/PA01 programming assignment 1 题目理解.md` | PA1 yash | due 2026-10-16 10:29; 15 pts |
| `assignment/PA01 programming assignment 1 解答.md` | PA1 | 设计/伪代码解答 (中文说明 + 英文 Answer; 多实现并列) |
| `tut/Tut01 warmup 讲义.md` | Tut1 | Warm Up (详解) |
| `tut/Tut02 processes 讲义.md` | Tut2 | Processes + PA1 对照 (详解) |
| `tut/Tut03 pthread 讲义.md` | Tut3 | Pthread create/join · mutex · cond (详解) |
| `tut/Tut04 semaphore 讲义.md` | Tut4 | Semaphore API · vs CV · PA2 Jacobi |
| `tut/Tut04 semaphore 总结.md` | Tut4 | 短摘要 |
| `lab/Mini-lab/Lab0x … 题目理解.md` | Lab0–4 | Mini-labs |
| `Lec/Lec13 finding free page frame/Lec13 finding free page frame 讲义.md` | `Lec/Lec13 finding free page frame/Lec13 finding free page frame.pdf` | Paging: 找空闲页框 / 页替换 (对齐 Final Q3) |
| `Lec/Lec14 files and directories/Lec14 files and directories 讲义.md` | `Lec/Lec14 files and directories/Lec14 files and directories.pdf` | 文件与目录 (对齐 Final Q7) |
| `Lec/Lec15 final wrap up/Lec15 final wrap up 讲义.md` | `Lec/Lec15 final wrap up/Lec15 final wrap up.pdf` | Final 串讲: 考试形式 / 全课总表 / 计算模板 / 易错 (新) |
| `Lec/Lec13 finding free page frame/OSTEP 21 beyond physical memory 讲义.md` | `Lec/Lec13 finding free page frame/OSTEP 21 beyond physical memory.pdf` | OSTEP Ch.21 (swap 机制) |
| `Lec/Lec13 finding free page frame/OSTEP 22 beyond physical memory policies 讲义.md` | `Lec/Lec13 finding free page frame/OSTEP 22 beyond physical memory policies.pdf` | OSTEP Ch.22 (页替换策略) |
| `Lec/Lec14 files and directories/OSTEP 39 files and directories 讲义.md` | `Lec/Lec14 files and directories/OSTEP 39 files and directories.pdf` | OSTEP Ch.39 (文件/目录) |
| `Lec/Lec14 files and directories/OSTEP 40 file system implementation 讲义.md` | `Lec/Lec14 files and directories/OSTEP 40 file system implementation.pdf` | OSTEP Ch.40 (FS 实现; FAT/bitmap) |
| `assignment/PS03 problem set 3 题目理解.md` | `assignment/PS03 problem set 3.pdf` | PS3 题意 (due 2026-12-01 19:59) |
| `assignment/PS03 problem set 3 解答.md` | `assignment/PS03 problem set 3.pdf` | PS3 完整解答 (中英对照) |

## Final-review 自学与考场反查 (2026-12-07)

> 目录: `final-review/`. 4 卷 **57 节叙事版** (替代旧 Part 知识点词典型) + `02 考场反查总表` + `00 考前 30 分钟冲刺`; 8 小时零基础路线见 `01 8 小时主线学习路线.md`. 考场带: `卷1`–`卷4` + `02` + `00 冲刺` + `Final/03` `Final/04`.

## Final 考场资料 (2026-12-09, open-book)

> 目录: `Final/`. 派生自各讲讲义 + 两套往年卷 + PS1–3; **不替代讲义**, 只做考场翻查层.
> 用法: 先 `00 总速查` 索引 → 该讲手册 §0 一页速查 → 计算题查 `02` 家族 → 判断查 `03` / `04`.

| 文件 | 内容 |
|---|---|
| `Final/00 总速查.md` | 考试信息、17 讲索引、四模块公式墙、12 个答题模板、75 条最高频事实、12 对最易混 |
| `Final/01 术语总表.md` | 约 390 条中英术语 (按讲 + A–Z 索引), 每条含一句话与易混 |
| `Final/02 题型模板与真题映射.md` | 17 个题型家族 + 2021/2023/PS1–3 覆盖矩阵 + 20 条英文句式 |
| `Final/03 T-F 判断题库.md` | 120 条判断 + 理由 + 20 题盲测 |
| `Final/04 全课辨析.md` | 159 条逐讲辨析 + 130 项知识点覆盖表 |
| `Final/Lec01–Lec15 … 考场手册.md` | 每讲 5 节: 一页速查 / 术语 / 机制 / 考点辨析 / 真题接口 |
| `Final/Guest01 error handling 考场手册.md` | 2026 guest lecture: error vs bug、错误路径、检测 |
| `Final/Guest02 kernel data races 考场手册.md` | 2026 advanced: data race、MRP、DCIGSE |

**往年卷**: `test&quiz/Final01 2023-12-13` (已有解析) · `test&quiz/Final02 2021-12-15` (解析同目录). `exambase_165548.pdf` 与 2023 卷同一份 (md5 相同), 不重复解析.

## 备注

- Mini-Lab 在 `lab/Mini-lab/`; 已提交稿在 `submission/`
- **对齐阅读**用 `OSTEP {章}` 文件名, 放进对应 `Lec/Lec{NN} {topic}/`; 与 slides **不共享编号**. 一章对应多讲时只放最早讲次夹
- 写讲义前置约定: `docs/给AI-final考点与生成约定.md`
