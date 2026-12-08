# Programming Assignment Two — 解答 / 设计稿 (Jacobi)

- **来源**: `assignment/PA02/PA02 programming assignment 2.pdf`
- **Due**: 2026-11-13 10:59 AM; 13 pts
- **提交**: `jacobi_cond_{UID}.c` 或 `jacobi_sema_{UID}.c` + `report_{UID}.*`
- **可提交文件 (2026-11-13)**: `jacobi_cond_3036292116.c` + `report_3036292116.txt`, 打包为 `PA02_3036292116.zip` (zip 内只有这两个文件). Moodle 交这个 zip.
- **说明**: 中文 = 设计说明; **Answer** = 英文规格 / 伪代码. 上面的 `.c` 是按 Answer A (mutex + condition variable) 写的完整程序, 已在本机与 `jacobi_seq` 做 `diff`.

---

## 0. 文首注释

**说明**: 缺文档扣 1 分.

**Answer**:

```c
/*
 * File: jacobi_cond_3036292116.c   // or jacobi_sema_...
 * Name: ...
 * UID: 3036292116
 * Platform: workbench2.cs.hku.hk (dev on WSL2/Docker, final test on workbench2)
 * Remark: row-block Jacobi; mutex+CV barrier; stats via getrusage
 */
```

---

## 1. 数据划分

**说明**: `M` 行里内部行是 `1..M-2`. 将这 `M-2` 行尽量均分给 `thr_count` 个 worker; 余数分给前几个线程. 每个 worker 只写自己的行区间到 `w`, 读 `u` 的邻行 (邻行可能属别的块, 只读旧值, Jacobi 安全).

**Answer**:

```text
interior rows: [1, M-2]
for thread t:
  start_row[t], end_row[t]  // inclusive-exclusive or inclusive range
  for i in [start_row, end_row):
    for j in 1..N-2:
      w[i][j] = 0.25 * (u[i-1][j] + u[i+1][j] + u[i][j-1] + u[i][j+1])
      local_diff = max(local_diff, fabs(w[i][j] - u[i][j]))
```

---

## 2. 同步骨架 (mutex + CV) — 推荐与 template 对齐

**说明**: 需要两阶段 barrier 语义: (1) workers 完成计算并上报 `local_diff`; (2) master 归约 / swap / 判停后放行. 也可用两套 semaphore 计数. **谓词必须 `while`**.

**Answer A** (mutex + condition variables):

```text
shared:
  mutex m
  cond worker_go, master_go
  int finished_workers          // how many finished this phase
  int phase_continue            // 1 = do another Jacobi iter, 0 = exit
  double global_diff
  bool workers_released_for_iter

master in find_steady_state:
  create thr_count workers
  loop:
    // wait until finished_workers == thr_count
    reduce global_diff = max of locals (or workers wrote into array)
    swap u <-> w   // pointer swap
    its++
    if global_diff <= EPSILON or its >= max_its:
      phase_continue = 0
      broadcast worker_go
      break
    else:
      phase_continue = 1
      finished_workers = 0
      broadcast worker_go
      // optionally wait again for next round completion
  join all workers
  print per-thread rusage lines
  print find_steady_state rusage

worker:
  loop:
    wait until master says "start this iteration" (while predicate)
    compute my rows; store local_diff
    lock; finished_workers++; signal master_go; unlock
    wait until master decided continue/exit
    if not phase_continue:
      getrusage → pass stats to master slot[t]
      return
```

**Answer B** (semaphores): same two-phase counting with `sem_wait`/`sem_post` on `workers_done` and `start_next`; initialize carefully (often `start_next` posts `thr_count` each round).

---

## 3. 正确性检查清单

**说明**:

| 检查 | 做法 |
|---|---|
| 数值一致 | `diff jacobi_seq_200_200.dat jacobi_cond_200_200_2.dat` 应无输出 |
| 线程数 | 实际 `pthread_create` 次数 = 参数 |
| 无数据竞争 | 写 `w` 分区不重叠; swap 仅 master 在 barrier 后做 |
| 终止 | worker 看到 `phase_continue==0` 才 `getrusage` 并返回 |
| join | master 必须 join 完全部 worker 再打印汇总 |

**Answer**:

> Correctness means bit-identical (or course-accepted identical) steady-state dump versus `jacobi_seq` for the same `M,N`, with exactly `thr_count` worker threads participating each iteration under a barrier, and clean termination with per-thread `getrusage` statistics printed after joins.

---

## 4. Report 要点 (~500 words)

**说明**: 用你真实测到的表说话.

**Answer** (outline to expand):

> Platform: workbench2 (or personal CPU model / core count).
> Method: wall-clock of `find_steady_state`; vary threads 2–16 and grids 200–1000.
> Expected trends: (1) small grids → sync/barrier overhead dominates, speedup saturates or slows; (2) large grids → more compute per barrier, better scaling until memory bandwidth / false sharing; (3) context-switch counts rise with threads; (4) compare user time sum vs elapsed (parallel efficiency).
> Conclude with the sweet spot you observed and any anomalies (e.g., hyperthreading, load).

---

## 5. 与课内概念的对应

**说明**: barrier ≈ CV broadcast + counter; 或 semaphore rendezvous. 勿在持锁时做重计算. Jacobi 双缓冲避免读自家本轮写入.

**Answer**: Map your primitives to lecture: mutex protects shared counters/`global_diff`; CV/semaphores implement the inter-iteration barrier; workers never swap `u`/`w` themselves.
