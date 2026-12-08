# Problem Set #2 — 题目理解

- **来源**: `assignment/PS02 problem set 2.pdf`
- **Due**: 2026-10-30 10:29 am
- **分值**: 课程分 6 pts (题面虚拟分 100 → 映射 6)
- **版本**: 1.0
- **完整解答**: [`PS02 problem set 2 解答.md`](PS02%20problem%20set%202%20解答.md)
- **对齐**: Lec08 Synchronization / Lec09 Deadlock; Tut3 mutex·cond; OSTEP Ch.28 / Ch.30 / Ch.32

---

## 总览

| 题 | 虚拟分 | 主题 | scope |
|---|---|---|---|
| Q1 | 35 | 双账户 `transfer` 死锁 (mutex 顺序) | Lec08 / Lec09 |
| Q2 | 30 | Readers–Writers: 信号量不公平; CV 方案 fairness | Lec08 / OSTEP Ch.30–31 |
| Q3 | 35 | 五进程七资源: 安全调度轨迹 / 死锁环 / abort 后恢复 | Lec09 |

---

## Question 1 — Mutex Lock (35)

**设定**: 每个 `Account` 自带 `pthread_mutex_t lock`. `transfer(from,to,amount)` 先锁 `from` 再锁 `to`.

场景: Thread1 `transfer(A→B,100)` 与 Thread2 `transfer(B→A,50)` 并发.

### (a) (5%) 何种同步失败?

**理解**: 典型 **死锁 (deadlock)** — 双方各持一把锁再等对方的锁 (循环等待).

### (b) (10%) 给出触发序列 (含线程切换)

**理解**: 写出交错: T1 锁住 A 后被切换 → T2 锁住 B → 双方再申请对方锁并永久阻塞.

### (c) (20%) 改写 `transfer` 彻底避免该问题且保持线程安全

**理解**: 常用做法:

1. **统一加锁顺序** (按 `id` 从小到大先锁)
2. 或 **`trylock` + 失败则释放重试**
3. 或 **一把全局锁** (正确但并行度差)

交稿需给出完整函数 + 为何打破死锁四条件之一 (通常破循环等待 / 占有并等待).

---

## Question 2 — Synchronization Control (30)

### (a) (10%) 课堂信号量 Readers–Writers 的 fairness 问题

**理解**: 经典「第一读者写者」: 读者可连续进入; 写者等 `semMutex` 时, 新读者可反复把 `readcount` 抬高 → **写者饥饿 (writer starvation)**.

### (b) 学生 CV 方案

伪代码用 `waiting_writers` / `writerIn` / `numReader` + `OkRead` / `OkWrite`.

注意题面里 `EndRead` / `EndWrite` 排版交错 — 按语义理解:

- `EndWrite`: 清 `writerIn`; 若有等待写者则 `signal(OkWrite)`, 否则 `broadcast(OkRead)`
- `EndRead`: `numReader--`; 若降到 0 则 `signal(OkWrite)`

#### (b)(i) (10%) 是否解决 (a) 的问题?

**理解**: `StartRead` 在 `waiting_writers>0` 时也 wait → 有写者在等时新读者不进 → **消除写者被读者饿死**. 回答 yes, 并点出关键条件.

#### (b)(ii) (10%) 评论该方案 fairness

**理解**: 写者优先倾向; 可能 **读者饥饿** (连续写者/`waiting_writers` 一直非零). 也不是严格 FIFO. 讨论即可.

---

## Question 3 — Deadlock (35)

| Process | Allocated | Request 1 | Request 2 |
|---|---|---|---|
| P1 | E | F | A |
| P2 | None | A | B |
| P3 | B | C | D |
| P4 | C | D | E |
| P5 | D | E | (F,G) atomically |

初始 Available = `{A, F, G}`.

**调度规则**: 每步选「当前请求可立即满足 **且** 将来不会导致死锁」的进程; 多个则 **最小 PID**. 选中后一直跑到再要资源或结束并释放全部持有资源.

### 3.1 (15%) 安全执行轨迹

题面已给 Step1: P1 获得 F, Available `{A,F,G}→{A,G}`. 按规则填完整表 (空白行可多于实际步数).

### 3.2 (5%) 若第一步选 P2 → 死锁环

从该坏步起: 能满足的请求就给, 平局最小 PID. 写出 `Process -> Resource -> Process -> ...` 环.

### 3.3 abort 后恢复

死锁中 **最小 PID** 进程 abort, 释放全部资源并重启; 重启须 **先拿回 startup allocation**, 再 Request1/2. 之后仍用安全选择规则.

- (a) (5%) 谁被 abort? abort 后 Available?
- (b) (10%) abort 后完整轨迹表

---

## 建议做题顺序

Q1 概念最快 → Q2 读伪代码 → Q3 手动画资源持有图 (最耗时, 分也最多).
