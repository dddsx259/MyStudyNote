# Tutorial 4 — Semaphore 总结

- **来源**: `tut/Tut04 semaphore.pdf` (31 页; 26/10/2026)
- **详细讲义**: [`Tut04 semaphore 讲义.md`](Tut04%20semaphore%20讲义.md)
- **主题**: POSIX semaphore API; 与 condition variable 对比 (lost signal); PA2 Jacobi 同步设计
- **对齐**: `Lec/Lec08 synchronization/Lec08 synchronization` · OSTEP Ch.31 · `assignment/PA02`

---

## 结构

| Part | 内容 |
|---|---|
| Recap | Tut3: pthread create/join; mutex; (CV 本 Tut 对比) |
| I | `sem_init` / `wait` / `post` / `destroy`; unnamed vs named |
| II | Semaphore vs CV; 先 post 后 wait 时 CV 丢信号; 加共享 record + `while` |
| III | PA2: Jacobi 热传导; master/worker; sema 或 mutex+CV 二选一 |

---

## Recap (Tut3)

- `#include <pthread.h>`, 链接 `-pthread`
- 共享: globals / heap; 每线程独立: stack / registers / TLS
- Race: `counter++` 无锁结果偏少; 用 mutex 互斥
- `void*` ≠ `void`; `pthread_exit((void*)a)` 把 int 当指针不安全

---

## Semaphore API

| 调用 | 作用 |
|---|---|
| `sem_init(&sem, pshared, value)` | 初值 `value`; `pshared=0` 进程内, `1` 进程间 |
| `sem_wait` | 原子减 1; $<0$ 则阻塞 (课件语义) |
| `sem_post` | 原子加 1; 有等待者则唤醒一个 |
| `sem_destroy` | 销毁 |
| `sem_trywait` | 非阻塞; 拿不到返回 -1, `EAGAIN` |
| `sem_getvalue` | 只读快照, **不**拿许可; 勿用来决定是否 wait |
| `sem_open` / `close` / `unlink` | 命名信号量 (跨进程) |

口诀: **信号量 ≈ 条件变量 + 一个整数状态**.

macOS: `sem_open` 可用; `sem_init` / `sem_getvalue` 可能 deprecated — 以平台为准.

---

## Lost signal (核心对比)

初值 0, 两种次序:

| 次序 | Semaphore | 仅 CV (无共享状态) |
|---|---|---|
| Main 先 wait | 阻塞 → child post → 醒来 | 同左, 正常 |
| Child 先 post/signal | count $0\to1$; main wait $1\to0$ **不阻塞** | signal 时无人等 → **丢失**; main 再 wait → **可能永久阻塞** |

修复 CV: 共享 `record` + mutex; signal 前 `record=1`; wait 方 `while (record != 1) cond_wait`.

---

## PA2 Jacobi (课件后半)

- 二维热传导, Jacobi 迭代: 读 `u` 写 `w`, 再 swap; 收敛 $\varepsilon=0.001$ 或步数上限
- 并行: 按行划分 worker; **master** 等全员算完 → 汇总 max diff → swap → 通知 CONTINUE/STOP
- 二选一: `jacobi_sema_学号.c` 或 `jacobi_cond_学号.c`
- DDL (课件): 2026-11-13 10:59 AM; 在 Workbench2 验证; 报告约 500 词分析线程数/规模与同步开销

---

## Recap 速查

| 目标 | 用法 |
|---|---|
| 互斥 / 计数资源 | semaphore 初值 = 许可数 |
| 顺序同步 (join 式) | 初值 0; 完成方 `post`, 等待方 `wait` |
| 条件等待且可能先发生 | CV **必须**配共享状态 + `while`; 或直接用 semaphore 记历史 |
