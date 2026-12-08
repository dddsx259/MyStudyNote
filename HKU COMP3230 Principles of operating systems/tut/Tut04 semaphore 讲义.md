# Tutorial 4 — Semaphore: 讲义

- **来源**: `tut/Tut04 semaphore.pdf` (31 页; Tutor: Mingyan Gao; 26/10/2026)
- **课程**: COMP3230B Principles of Operating Systems
- **对齐**: `Lec/Lec08 synchronization/Lec08 synchronization`; OSTEP Ch.31; Programming Assignment 2 (Jacobi)
- **短摘要**: 同目录 `Tut04 semaphore 总结.md`

---

## 0. 本 Tut 要解决什么

从 Tut3 的 mutex / (即将对比的) CV, 进入 **POSIX 信号量 (semaphore)**, 弄清「记不记历史状态」, 并为 PA2 的 master–worker 同步打样.

| Part | 内容 |
|---|---|
| Recap | pthread / race / mutex |
| I | `sem_init` / wait / post / destroy; trywait / getvalue / named |
| II | vs CV; lost signal; 共享 record + `while` |
| III | PA2 Jacobi: 数值背景 + 并行协调 + 提交要求 |

编译: `#include <semaphore.h>`, 链接 **`-pthread`**.

---

## 1. Recap Tutorial 3

### 1.1 Pthread 生命周期

```c
void *thr_func(void *arg);
pthread_create(&id, NULL, thr_func, arg);
pthread_exit(exit_val);          // 或从 thr_func return
pthread_join(id, &exit_val);
```

课件问答:

| 问 | 答 |
|---|---|
| `void` vs `void*` | `void` 无值; `void*` 泛型指针 |
| `pthread_t` | POSIX 线程标识类型 |
| `pthread_exit((void*)a)` 且 `a` 为 int | 把整数当指针; 不安全不可移植 |

### 1.2 谁共享谁私有

| 共享 | 每线程独立 |
|---|---|
| globals, heap, 可触及的栈数据 | stack, registers, TLS |

参数经 `void *arg` 传入; 结果经 `return` / `pthread_exit` 由 `join` 收取.

### 1.3 Race 与 mutex

两线程各 `counter++` 一百万次, 期望 2000000, 无锁常更少. 解法: 临界区互斥.

```c
pthread_mutex_t lock;
pthread_mutex_init(&lock, NULL);
pthread_mutex_lock(&lock);    // 可能阻塞
pthread_mutex_trylock(&lock); // 立即返回
pthread_mutex_unlock(&lock);
pthread_mutex_destroy(&lock);
```

---

## 2. Part I — Semaphore API

### 2.1 Unnamed: init / destroy

```c
sem_t sem;
int sem_init(sem_t *sem, int pshared, unsigned int value);
int sem_destroy(sem_t *sem);
```

- `pshared=0`: 仅本进程内线程共享
- `pshared=1`: 进程间共享 (需放在共享内存)
- `value`: 初值
- 成功返回 0

### 2.2 Wait / Post (原子)

课件语义 (与 Lec08 / OSTEP 一致的教学模型):

**`sem_wait` (P / down)**:

1. `sem -= 1`
2. 若结果 $\ge 0$, 返回
3. 若结果 $< 0$, 阻塞直到被唤醒且条件满足

**`sem_post` (V / up)**:

1. `sem += 1`
2. 若有等待者, 唤醒一个; 否则直接返回

(实现上 Linux 等常使计数值不低于 0, 等待者另计; 考试按课件/OSTEP 模型说明即可.)

### 2.3 额外 API (p.14)

| API | 要点 |
|---|---|
| `sem_getvalue` | 写入当前值快照; **不**获取许可; **不要**用它决定是否 `wait` (TOCTOU) |
| `sem_trywait` | 能减则减并返回 0; 否则 -1, `errno=EAGAIN` |
| `sem_open` / `sem_close` / `sem_unlink` | 命名信号量; 多进程同名同步 |

平台注: macOS 上 `sem_open` 支持较好; `sem_init` / `sem_getvalue` 可能 deprecated.

文档: `man` / man7.org; 极端行为可查 glibc 实现.

---

## 3. Part II — Semaphore vs Condition Variable

### 3.1 表面相似

| CV | Semaphore |
|---|---|
| `pthread_cond_wait` | `sem_wait` |
| `pthread_cond_signal` | `sem_post` |

概括: **semaphore ≈ condition variable + 一个整数状态**.

### 3.2 Lost signal 案例 (p.11–12)

场景: parent 等 child 「完成」信号. 初值 / 初始条件为 0. 两种调度次序:

**Wait 先 (Main → Child)** — 两者都正常:

1. Main wait / `cond_wait` 进入等待
2. Child post / signal → Main 醒来完成

**Notify 先 (Child → Main)**:

| Semaphore | 仅 CV (无共享完成标志) |
|---|---|
| Child `post`: $0\to 1$ | Child `signal`: 队列空 → **信号丢失** |
| Main `wait`: $1\to 0$, **不阻塞** 直接过 | Main `wait`: 永久等 (若无后续 signal) |

结论: **独立 CV 的 signal 不记历史**; semaphore 的计数 **记住** 已经发生的 post.

课件注明: 此为示意次序; 省略虚假唤醒与完整 mutex 协议.

### 3.3 给 CV 补上「记录」(p.13)

共享整数 `record`, 读写都在同一 mutex 下:

- 完成方 (持锁): `record = 1;` 然后 `pthread_cond_signal`
- 等待方 (持锁): `while (record != 1) pthread_cond_wait(&cv, &mutex);`

即使用 Mesa 语义 / 先 signal 后 wait, `record` 仍为真, `while` 不会误等.

---

## 4. Part III — Programming #2 (Jacobi)

### 4.1 任务

写多线程计算密集程序: **Jacobi 迭代**求二维区域稳态温度分布.

同步方式 **二选一**:

- Option A: 信号量
- Option B: mutex + condition variables

目标对齐 ILO 4 (实践) / ILO 2 (同步原理).

### 4.2 数值背景

- 初值: 上边界 1000°C; 内部 25°C; 左/右/下 0°C
- 有限差分: 每内点新值 = 四邻域旧值平均
- 停止: 步数上限, 或 $\max|w-u|\le\varepsilon$ ($\varepsilon=0.001$)
- 双缓冲: `u` 旧值, `w` 新值; 每步后 **swap 指针**

顺序基线 `jacobi_seq.c`: `./jacobi_seq [rows columns]`; 默认可 200×200; `-O3 -lm`.

### 4.3 并行设计

1. **按行划分** `u`/`w`, 每 worker 负责若干行
2. 每时间步一个协调周期:

| 阶段 | Master (main) | Worker |
|---|---|---|
| Init | 创建并分配行 | 识别自己的行 |
| Compute | 等所有 worker 完成; 汇总全局 max diff | 更新自己的内点行; 报告本地 max diff 与完成 |
| Decide | swap; 判收敛/上限; 通知 CONTINUE 或 STOP | 等 master 决定再开下一轮 |
| Finish | `pthread_join` 全部 worker; 打印统计 | 交执行统计后退出 |

课件开放问题: 谁 swap? 谁判误差? → 表中由 **master** 做.

模板三段: (1) 共享状态变量 (2) `thr_func` (3) `find_steady_state` 创建与主控.

### 4.4 Benchmark / 提交 / 评分 (摘要)

- 跑不同 worker 数 (2–16) 与网格; 约 500 词解释线程数/规模与同步时间、墙钟时间关系
- `diff` 顺序与并行 `.dat` 应无输出 (结果一致)
- 本地 Linux/WSL/Docker 开发; **Workbench2** 为评分环境
- 文件: `jacobi_sema_学号.c` 或 `jacobi_cond_学号.c` + `report_学号.*`
- 课件 DDL: **2026-11-13 10:59 AM** (HKU)
- 评分块: 文档 (-1) / 报告 (1) / 正确并行实现 (12) — 细节以官方 PA 文档为准

---

## 5. 与 Lec08 / Final 的连接

- 「sem 记计数, cond 不记历史信号」→ 2023 Final 判断题同类
- 有界缓冲 / Jacobi 栅栏式同步都要用 `while` + 状态, 或用 semaphore 编码「已完成人数」
- PA2 实现时: worker 完成与 master 决策之间避免死锁 (持锁顺序; 广播/逐个 signal 语义要一致)
